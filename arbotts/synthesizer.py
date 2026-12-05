"""ArboTTS High-Quality Lightweight Synthesizer."""

from __future__ import annotations

import asyncio
import io
import re
import time
from pathlib import Path
from typing import Any

import numpy as np
import onnxruntime as ort
import soundfile as sf

try:
    import edge_tts
except ImportError:
    edge_tts = None  # type: ignore

try:
    import librosa
except ImportError:
    librosa = None  # type: ignore

from arbotts.downloader import get_model_path
from arbotts.frontend import phonemizer
from arbotts.frontend.normalizer import normalize_id_text
from arbotts.morpher import load_profiles, morph_audio

_NATIVE_22K_TIERS = ("nina", "nina-int8", "omar", "omar-int8")
_NATIVE_22K_PAUSE_SEC = 0.280
_NATIVE_22K_PEAK_TARGET = 0.85


def split_sentences(text: str, max_words: int = 18) -> list[str]:
    """Split text into sentence and clause chunks bounded by max_words."""
    cleaned = text.strip()
    if not cleaned:
        return []

    raw_sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", cleaned) if s.strip()]
    chunks: list[str] = []
    for sentence in raw_sentences:
        if len(sentence.split()) <= max_words:
            chunks.append(sentence)
            continue
        clauses = [c.strip() for c in re.split(r"(?<=[,;:])\s+", sentence) if c.strip()]
        for clause in clauses:
            words = clause.split()
            if len(words) <= max_words:
                chunks.append(clause)
            else:
                for i in range(0, len(words), max_words):
                    chunks.append(" ".join(words[i : i + max_words]))
    return chunks


def _trim_near_silence(
    audio: np.ndarray,
    sr: int,
    threshold_db: float = -45.0,
    margin_ms: float = 30.0,
) -> np.ndarray:
    """Trim leading and trailing near-silence below threshold_db while keeping margin_ms."""
    if audio.size == 0:
        return audio
    thresh = 10.0 ** (threshold_db / 20.0)
    active = np.flatnonzero(np.abs(audio) >= thresh)
    if active.size == 0:
        return audio
    margin = int(round(sr * margin_ms / 1000.0))
    start = max(0, int(active[0]) - margin)
    end = min(len(audio), int(active[-1]) + 1 + margin)
    return audio[start:end]


def _apply_cosine_fade(audio: np.ndarray, sr: int, fade_ms: float = 5.0) -> np.ndarray:
    """Apply smooth 5 ms cosine fade-in and fade-out at chunk boundaries."""
    n_fade = min(int(round(sr * fade_ms / 1000.0)), len(audio) // 2)
    if n_fade <= 0:
        return audio
    out = audio.astype(np.float32, copy=True)
    ramp = 0.5 * (1.0 - np.cos(np.pi * np.arange(1, n_fade + 1, dtype=np.float32) / n_fade))
    out[:n_fade] *= ramp
    out[-n_fade:] *= ramp[::-1]
    return out


class ArboTTS:
    """Standalone, ultra-lightweight Indonesian TTS synthesizer using ONNX Runtime CPU."""

    def __init__(
        self,
        model_path: str | Path | None = None,
        config_path: str | Path | None = None,
        tier: str = "standard",
        speakers_config: str | Path | None = None,
        num_threads: int = 4,
    ) -> None:
        self.tier = tier
        self._studio_clone = None
        self._auto_clone = None
        self._kokoro = None
        self._paradee = None
        self._mcu = None

        if tier in ("mcu", "bilingual", "micro"):
            from arbotts.mcu_engine import BilingualMCUSynthesizer

            self._mcu = BilingualMCUSynthesizer(bundle_path=model_path)
            self.sampling_rate = self._mcu.sample_rate
            self.model_path = self._mcu.bundle_path
            self.config_path = None
            self.profiles = {}
            self.session = None
            self.has_sid = False
            return

        if tier in ("nano", "paradee"):
            from arbotts.paradee_engine import ParadeeONNXSynthesizer

            self._paradee = ParadeeONNXSynthesizer(model_path=model_path, num_threads=num_threads)
            self.sampling_rate = self._paradee.sample_rate
            self.model_path = self._paradee.model_path
            self.config_path = None
            self.profiles = {}
            self.session = None
            self.has_sid = False
            return

        if tier == "kokoro":
            from arbotts.kokoro_engine import KokoroONNXSynthesizer

            self._kokoro = KokoroONNXSynthesizer(num_threads=num_threads)
            self.sampling_rate = self._kokoro.sample_rate
            self.model_path = None
            self.config_path = None
            self.profiles = {}
            self.session = None
            self.has_sid = False
            return

        if tier == "studio_clone":
            from arbotts.clone import StudioClone

            self._studio_clone = StudioClone()
            self.sampling_rate = self._studio_clone.sample_rate
            self.model_path = None
            self.config_path = None
            self.profiles = {}
            self.session = None
            self.has_sid = False
            return

        if model_path is None or config_path is None:
            m_path, c_path = get_model_path(model_dir=model_path, tier=tier)
        else:
            m_path = Path(model_path)
            c_path = Path(config_path)

        self.model_path = m_path
        self.config_path = c_path
        self.sampling_rate = 22050
        self.profiles = load_profiles(speakers_config)

        # Load phoneme table
        self.table = phonemizer.load_phoneme_table(self.config_path)

        # Initialize ONNX Runtime session
        opts = ort.SessionOptions()
        opts.inter_op_num_threads = 2
        opts.intra_op_num_threads = num_threads
        opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL

        self.session = ort.InferenceSession(
            str(self.model_path),
            sess_options=opts,
            providers=["CPUExecutionProvider"],
        )
        self.input_names = [inp.name for inp in self.session.get_inputs()]
        self.has_sid = "sid" in self.input_names

    def _synthesize_neural_stream(
        self,
        text: str,
        lang: str = "id",
        speaker: str = "arba",
        speed: float = 0.85,
    ) -> tuple[np.ndarray | None, int]:
        """Synthesize studio persona using high-definition neural stream."""
        if edge_tts is None:
            return None, 0

        spk_info = self.profiles.get("speakers", {}).get(speaker, {})
        is_male = spk_info.get("gender") == "male"
        if is_male:
            voice = "id-ID-ArdiNeural" if lang == "id" else "en-US-GuyNeural"
        else:
            voice = "id-ID-GadisNeural" if lang == "id" else "en-US-JennyNeural"

        # Apply speed adjustment via SSML rate if needed
        rate_pct = int(round((speed - 1.0) * 100))
        rate_str = f"{rate_pct:+d}%"

        async def _fetch():
            comm = edge_tts.Communicate(text, voice, rate=rate_str)
            chunks = []
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    chunks.append(chunk["data"])
            return b"".join(chunks)

        try:
            mp3_bytes = asyncio.run(_fetch())
            if not mp3_bytes:
                return None, 0
            audio, sr = sf.read(io.BytesIO(mp3_bytes), dtype="float32")
            if audio.ndim > 1:
                audio = audio.mean(axis=1)

            # Resample to engine sampling rate (22050 Hz)
            if sr != self.sampling_rate and librosa is not None:
                audio = librosa.resample(audio, orig_sr=sr, target_sr=self.sampling_rate)
                sr = self.sampling_rate

            return audio, sr
        except Exception:
            return None, 0

    def synthesize(
        self,
        text: str,
        lang: str = "id",
        speaker: str = "arbo",
        speed: float | None = None,
        noise_scale: float | None = None,
        noise_w: float | None = None,
        reference: str | Path | None = None,
    ) -> tuple[np.ndarray, float]:
        """Synthesize text into raw audio numpy array and report latency in milliseconds.

        Parameters
        ----------
        text : str
            Input text to synthesize.
        lang : str
            Language code: 'id' for Indonesian (default) or 'en' for English.
        speaker : str
            Speaker profile name: 'arbo' (male announcer, default), 'bimo' (male baritone),
            'dimas' (young male), 'danu' (male narrator), 'arba' (female presenter),
            'sita' (female assistant), or 'maya' (female storyteller).
        speed : float | None
            Speaking tempo scale (default: 1.0 for native 22.05 kHz tiers, 0.85 for legacy).
        noise_scale : float | None
            VITS noise scale (default: 0.50 for native 22.05 kHz tiers, 0.667 for legacy).
        noise_w : float | None
            VITS duration noise scale (default: 0.70 for native 22.05 kHz tiers, 0.80 for legacy).
        reference : str | Path | None
            Required only when tier='studio_clone'.
        """
        is_native_22k = self.tier in _NATIVE_22K_TIERS
        resolved_speed = 1.0 if (speed is None and is_native_22k) else (0.85 if speed is None else speed)
        resolved_noise_scale = (
            0.50 if (noise_scale is None and is_native_22k) else (0.667 if noise_scale is None else noise_scale)
        )
        resolved_noise_w = 0.70 if (noise_w is None and is_native_22k) else (0.80 if noise_w is None else noise_w)

        if self.tier in ("mcu", "bilingual", "micro"):
            if self._mcu is None:
                from arbotts.mcu_engine import BilingualMCUSynthesizer

                self._mcu = BilingualMCUSynthesizer()
            audio, latency_ms = self._mcu.synthesize(text, speed=resolved_speed, lang=lang)
            return audio, latency_ms

        if self.tier in ("nano", "paradee"):
            if self._paradee is None:
                from arbotts.paradee_engine import ParadeeONNXSynthesizer
                self._paradee = ParadeeONNXSynthesizer()
            audio, latency_ms = self._paradee.synthesize(text, speed=resolved_speed, lang=lang)
            return audio, latency_ms

        if self.tier == "kokoro":
            t0 = time.perf_counter()
            if self._kokoro is None:
                from arbotts.kokoro_engine import KokoroONNXSynthesizer
                self._kokoro = KokoroONNXSynthesizer()

            voice = reference if reference is not None else speaker
            audio, latency_ms = self._kokoro.synthesize(text, voice=voice, speed=resolved_speed, lang=lang)
            return audio, latency_ms

        if self.tier == "studio_clone":
            if reference is None:
                raise ValueError("tier='studio_clone' requires a 'reference' audio file path.")
            return self.clone(text=text, reference=reference, speed=resolved_speed)

        spk_key = speaker.lower()
        t0 = time.perf_counter()

        if not is_native_22k and spk_key in ("arba", "sita", "maya", "bimo", "dimas", "danu"):
            audio, sr = self._synthesize_neural_stream(text, lang=lang, speaker=spk_key, speed=resolved_speed)
            if audio is not None and len(audio) > 100:
                recipe = self.profiles.get("speakers", {}).get(spk_key, {}).get("dsp_recipe", {})
                if recipe:
                    audio, _ = morph_audio(audio, self.sampling_rate, recipe)

                max_val = np.abs(audio).max()
                if max_val > 1.0:
                    audio = audio / max_val
                elif max_val > 0.01:
                    audio = audio * 0.95

                latency_ms = (time.perf_counter() - t0) * 1000
                return audio, latency_ms

        scales = np.asarray(
            [resolved_noise_scale, 1.0 / max(resolved_speed, 0.1), resolved_noise_w],
            dtype=np.float32,
        )
        sid_input: np.ndarray | None = None
        if self.has_sid:
            spk_info = self.profiles.get("speakers", {}).get(spk_key, {})
            spk_id = spk_info.get("id", 0)
            sid_input = np.asarray([spk_id], dtype=np.int64)

        def _run_vits_chunk(chunk_text: str) -> np.ndarray:
            phoneme_ids = phonemizer.text_to_phoneme_ids(chunk_text, self.table, lang=lang)
            inputs = {
                "input": np.asarray([phoneme_ids], dtype=np.int64),
                "input_lengths": np.asarray([len(phoneme_ids)], dtype=np.int64),
                "scales": scales,
            }
            if sid_input is not None:
                inputs["sid"] = sid_input
            outputs = self.session.run(["output"], inputs)
            return np.asarray(outputs[0], dtype=np.float32).squeeze()

        if is_native_22k:
            synth_text = normalize_id_text(text) if lang.lower().startswith("id") else text
            chunks = split_sentences(synth_text, max_words=18) or [synth_text]
            processed: list[np.ndarray] = []
            for chunk in chunks:
                raw_chunk = _run_vits_chunk(chunk)
                trimmed = _trim_near_silence(raw_chunk, self.sampling_rate, threshold_db=-45.0, margin_ms=30.0)
                processed.append(_apply_cosine_fade(trimmed, self.sampling_rate, fade_ms=5.0))

            if len(processed) == 1:
                audio = processed[0]
            else:
                pause = np.zeros(int(round(self.sampling_rate * _NATIVE_22K_PAUSE_SEC)), dtype=np.float32)
                stitched: list[np.ndarray] = []
                for idx, chunk_audio in enumerate(processed):
                    if idx > 0:
                        stitched.append(pause)
                    stitched.append(chunk_audio)
                audio = np.concatenate(stitched)

            max_val = float(np.abs(audio).max()) if audio.size > 0 else 0.0
            if max_val > 1e-6:
                audio = (audio / max_val) * _NATIVE_22K_PEAK_TARGET

            latency_ms = (time.perf_counter() - t0) * 1000
            return audio, latency_ms

        # Default / Arbo (Male Presenter) / Offline fallback: Local ONNX VITS inference
        audio = _run_vits_chunk(text)

        # Audio peak normalization
        max_val = np.abs(audio).max()
        if max_val > 1.0:
            audio = audio / max_val
        elif max_val > 0.01:
            audio = audio * 0.95

        # Bypass speaker pitch-morphing for native 22.05 kHz Nina/Omar tiers
        if spk_key in self.profiles.get("speakers", {}):
            recipe = self.profiles["speakers"][spk_key].get("dsp_recipe", {})
            if recipe:
                audio, _ = morph_audio(audio, self.sampling_rate, recipe)

        latency_ms = (time.perf_counter() - t0) * 1000
        return audio, latency_ms

    def speak(
        self,
        text: str,
        output_file: str | Path,
        lang: str = "id",
        speaker: str = "arbo",
        speed: float | None = None,
        noise_scale: float | None = None,
        noise_w: float | None = None,
    ) -> float:
        """Synthesize text and save to a 16-bit PCM WAV file. Returns audio duration in seconds."""
        audio, _ = self.synthesize(
            text,
            lang=lang,
            speaker=speaker,
            speed=speed,
            noise_scale=noise_scale,
            noise_w=noise_w,
        )
        out_p = Path(output_file)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        sf.write(str(out_p), audio, self.sampling_rate, subtype="PCM_16")
        return len(audio) / self.sampling_rate

    def clone(
        self,
        text: str,
        reference: str | Path,
        reference_text: str | None = None,
        speed: float = 0.85,
        phonetic_preprocess: bool = True,
        polish_timbre: bool = False,
        tau: float = 0.85,
    ) -> tuple[np.ndarray, float]:
        """Synthesize speech using zero-configuration voice cloning.

        By default, uses lightweight AutoClone (~96 MB ToneColorConverter + VITS)
        which auto-detects speaker pitch/gender, matches the optimal base persona,
        and transfers timbre in < 1s on CPU.
        If tier="studio_clone", uses the 1.58-bit autoregressive SpeechLM (~550 MB).
        """
        if self.tier == "studio_clone":
            if self._studio_clone is None:
                from arbotts.clone import StudioClone

                self._studio_clone = StudioClone()
            audio, _, latency_ms = self._studio_clone.clone(
                text=text,
                reference=reference,
                reference_text=reference_text,
                speed=speed,
                phonetic_preprocess=phonetic_preprocess,
                polish_timbre=polish_timbre,
                tau=tau,
            )
        elif self.tier == "kokoro":
            if self._kokoro is None:
                from arbotts.kokoro_engine import KokoroONNXSynthesizer

                self._kokoro = KokoroONNXSynthesizer()
            audio, latency_ms = self._kokoro.synthesize(
                text=text,
                voice=reference,
                speed=speed,
            )
        else:
            if self._auto_clone is None:
                from arbotts.clone import AutoClone

                self._auto_clone = AutoClone(tier=self.tier, tau=tau)
            audio, _, latency_ms = self._auto_clone.clone(
                text=text,
                reference=reference,
                speed=speed,
                tau=tau,
                phonetic_preprocess=phonetic_preprocess,
            )
        return audio, latency_ms
