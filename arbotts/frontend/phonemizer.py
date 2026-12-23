"""Bilingual (Indonesian & English) phonemization utilities for ArboTTS."""

from __future__ import annotations

import json
import logging
import re
import unicodedata
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

import numpy as np

from arbotts.frontend.en_lexicon import split_id_en_affix
from arbotts.frontend.lexicon import resolve_indonesian_phonemes

logger = logging.getLogger("arbotts.frontend")

PAD_ID = 0
BOS_ID = 1
EOS_ID = 2

LANG_TO_ESPEAK = {
    "id": "id",
    "indonesia": "id",
    "indonesian": "id",
    "en": "en-us",
    "english": "en-us",
    "en-us": "en-us",
    "en-gb": "en-gb",
}


@dataclass(frozen=True)
class PhonemeTable:
    """Voice phoneme -> token ID mapping."""
    espeak_voice: str
    id_map: dict[str, int]


def load_phoneme_table(config_path: Path | str) -> PhonemeTable:
    """Load phoneme table from *.onnx.json."""
    p = Path(config_path)
    with open(p, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    espeak_voice = (cfg.get("espeak") or {}).get("voice", "id")
    raw_map = cfg.get("phoneme_id_map", {})
    id_map: dict[str, int] = {}
    for k, ids in raw_map.items():
        if ids:
            id_map[k] = ids[0]

    return PhonemeTable(espeak_voice=espeak_voice, id_map=id_map)


class EspeakFrontend:
    """Lazily initialized phonemizer backend supporting multiple languages."""

    def __init__(self) -> None:
        self._backends: dict[str, Any] = {}

    def _get_backend(self, voice: str = "id") -> Any:
        if voice in self._backends:
            return self._backends[voice]

        try:
            import espeakng_loader
            from phonemizer.backend import EspeakBackend
            from phonemizer.backend.espeak.wrapper import EspeakWrapper

            EspeakWrapper.set_library(espeakng_loader.get_library_path())
            EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
            backend = EspeakBackend(
                language=voice,
                preserve_punctuation=True,
                with_stress=True,
                tie=False,
            )
            self._backends[voice] = backend
            return backend
        except Exception:
            pass

        try:
            from phonemizer.backend import EspeakBackend
            backend = EspeakBackend(
                language=voice,
                preserve_punctuation=True,
                with_stress=True,
                tie=False,
            )
            self._backends[voice] = backend
            return backend
        except Exception as e:
            raise RuntimeError(
                f"Could not initialize espeak-ng backend for voice '{voice}': {e}. "
                f"Please ensure 'espeakng-loader' or 'espeak-ng' is installed."
            ) from e

    def phonemize(self, text: str, voice: str = "id") -> str:
        backend = self._get_backend(voice)
        out = backend.phonemize([text], strip=False)
        return out[0].rstrip() if out else ""


_FRONTEND = EspeakFrontend()

# Safe EN-US IPA -> ID-compatible IPA projection preserving affricates and diphthongs
# (tʃ, dʒ, ʃ, iː, uː, eɪ, aɪ, oʊ, aʊ stay intact).
_SAFE_EN_TO_ID_IPA: tuple[tuple[str, str], ...] = (
    ("ɾ", "t"),
    ("ᵻ", "i"),
    ("ð", "d"),
    ("θ", "t"),
    ("ɹ", "r"),
    ("ɚ", "ər"),
    ("ɜː", "əː"),
    ("ɜ", "ə"),
    ("ɒ", "ɔ"),
    ("ɑː", "a"),
    ("ɑ", "a"),
    ("ʌ", "a"),
)

_OUTER_PUNCT_RE = re.compile(r"^([^\w]*)(.*?)([^\w]*)$")
_CLAUSE_SPLIT_RE = re.compile(r"(?<=[,;:.!?])\s+")

_ID_PREFIX_IPA: dict[str, str] = {
    "me": "mə",
    "ke": "kə",
    "pe": "pə",
    "se": "sə",
    "nge": "ŋə",
    "di": "di",
    "ber": "bər",
    "ter": "tər",
    "meng": "məŋ",
    "men": "mən",
    "mem": "məm",
    "meny": "məɲ",
    "peng": "pəŋ",
    "pen": "pən",
    "pem": "pəm",
    "peny": "pəɲ",
}

_EN_CONTEXT_PARTICLES: frozenset[str] = frozenset({
    "in", "on", "to", "of", "as", "at", "by", "bar", "pre",
})


@dataclass(frozen=True)
class _TokenPiece:
    text: str
    is_en: bool
    leading_punct: str = ""
    trailing_punct: str = ""
    join_prev: bool = False


def _project_en_ipa(phonemes: str) -> str:
    """Project English-only IPA symbols into Indonesian-compatible IPA equivalents."""
    out = phonemes
    for src, dst in _SAFE_EN_TO_ID_IPA:
        out = out.replace(src, dst)
    return out


def _no_punct_between(left: _TokenPiece, right: _TokenPiece) -> bool:
    return not left.trailing_punct and not right.leading_punct


def _promote_contextual_en_pieces(pieces: list[_TokenPiece]) -> list[_TokenPiece]:
    """Promote contextual English particles and homographs adjacent to English tokens."""
    n = len(pieces)
    if n < 2:
        return pieces

    promoted = list(pieces)
    for _ in range(2):
        changed = False
        next_pieces = list(promoted)
        for i, piece in enumerate(promoted):
            if piece.is_en:
                continue
            low = piece.text.lower()
            has_left_en = (
                i > 0
                and promoted[i - 1].is_en
                and _no_punct_between(promoted[i - 1], piece)
            )
            has_right_en = (
                i + 1 < n
                and promoted[i + 1].is_en
                and _no_punct_between(piece, promoted[i + 1])
            )

            should_promote = False
            if low in _EN_CONTEXT_PARTICLES and (has_left_en or has_right_en):
                should_promote = True
            elif low == "mode" and has_left_en:
                should_promote = True
            elif (
                low == "top"
                and i + 1 < n
                and promoted[i + 1].text.lower() == "up"
                and _no_punct_between(piece, promoted[i + 1])
            ):
                should_promote = True

            if should_promote:
                next_pieces[i] = replace(piece, is_en=True)
                changed = True

        promoted = next_pieces
        if not changed:
            break

    return promoted


def _tokenize_bilingual(text: str) -> list[_TokenPiece]:
    """Tokenize text into Indonesian and English pieces preserving punctuation and affixes."""
    pieces: list[_TokenPiece] = []
    for raw_tok in text.split():
        match = _OUTER_PUNCT_RE.match(raw_tok)
        if not match or not match.group(2):
            pieces.append(_TokenPiece(text=raw_tok, is_en=False))
            continue
        lead, core, trail = match.group(1), match.group(2), match.group(3)
        parts = split_id_en_affix(core)
        last_idx = len(parts) - 1
        for idx, (part_text, is_en) in enumerate(parts):
            pieces.append(
                _TokenPiece(
                    text=part_text,
                    is_en=is_en,
                    leading_punct=lead if idx == 0 else "",
                    trailing_punct=trail if idx == last_idx else "",
                    join_prev=idx > 0,
                )
            )
    return _promote_contextual_en_pieces(pieces)


def _split_id_segments(text: str) -> list[str]:
    """Split Indonesian text into clause/punctuation-separated segments for alignment recovery."""
    segments: list[str] = []
    for clause in _CLAUSE_SPLIT_RE.split(text):
        clause = clause.strip()
        if not clause:
            continue
        buf: list[str] = []
        for tok in clause.split():
            if not any(ch.isalnum() for ch in tok):
                if buf:
                    segments.append(" ".join(buf))
                    buf = []
                segments.append(tok)
            else:
                buf.append(tok)
        if buf:
            segments.append(" ".join(buf))
    return segments


def _phonemize_id_run(text: str, voice: str = "id") -> str:
    """Phonemize an Indonesian span and always apply lexical pepet/taling resolution."""
    raw_phon = _FRONTEND.phonemize(text, voice)
    words = text.split()
    phon_words = raw_phon.split()
    if not words:
        return raw_phon
    if len(words) == len(phon_words):
        return " ".join(
            resolve_indonesian_phonemes(w, ph)
            for w, ph in zip(words, phon_words)
        )

    # Alignment mismatch (e.g., standalone punctuation or hyphen expansion):
    # recover per-segment and fall back to per-word so lexicon rules are never skipped.
    resolved_segments: list[str] = []
    for seg in _split_id_segments(text):
        seg_words = seg.split()
        if len(seg_words) == 1 and not any(ch.isalnum() for ch in seg_words[0]):
            seg_ph = _FRONTEND.phonemize(seg, voice).strip()
            if seg_ph:
                resolved_segments.append(seg_ph)
            continue

        seg_ph = _FRONTEND.phonemize(seg, voice)
        seg_ph_words = seg_ph.split()
        if len(seg_words) == len(seg_ph_words):
            resolved_segments.append(
                " ".join(
                    resolve_indonesian_phonemes(w, ph)
                    for w, ph in zip(seg_words, seg_ph_words)
                )
            )
            continue

        for w in seg_words:
            w_ph = _FRONTEND.phonemize(w, voice).strip()
            if w_ph:
                resolved_segments.append(resolve_indonesian_phonemes(w, w_ph))

    return " ".join(resolved_segments)


def _phonemize_id_bilingual(text: str, voice: str = "id") -> str:
    """Phonemize Indonesian text with automatic English code-switching support."""
    pieces = _tokenize_bilingual(text)
    if not any(p.is_en for p in pieces):
        return _phonemize_id_run(text, voice)

    runs: list[tuple[str, list[_TokenPiece]]] = []
    n_pieces = len(pieces)
    for idx, piece in enumerate(pieces):
        if piece.is_en:
            kind = "en"
        elif (
            idx + 1 < n_pieces
            and pieces[idx + 1].is_en
            and pieces[idx + 1].join_prev
            and not piece.trailing_punct
            and piece.text.lower() in _ID_PREFIX_IPA
        ):
            kind = "prefix"
        else:
            kind = "id"

        if kind != "prefix" and runs and runs[-1][0] == kind:
            runs[-1][1].append(piece)
        else:
            runs.append((kind, [piece]))

    out_parts: list[str] = []
    for kind, run_pieces in runs:
        if kind == "prefix":
            p = run_pieces[0]
            run_phon = f"{p.leading_punct}{_ID_PREFIX_IPA[p.text.lower()]}"
        else:
            run_text = ""
            for idx, p in enumerate(run_pieces):
                piece_str = f"{p.leading_punct}{p.text}{p.trailing_punct}"
                if idx == 0:
                    run_text = piece_str
                elif p.join_prev:
                    run_text += piece_str
                else:
                    run_text += " " + piece_str

            if kind == "en":
                run_phon = _project_en_ipa(_FRONTEND.phonemize(run_text, "en-us"))
            else:
                run_phon = _phonemize_id_run(run_text, voice)

        if not run_phon:
            continue
        if out_parts and run_pieces[0].join_prev:
            out_parts[-1] = out_parts[-1] + run_phon
        else:
            out_parts.append(run_phon)

    return " ".join(out_parts)


def text_to_phoneme_ids(text: str, table: PhonemeTable, lang: str = "id") -> np.ndarray:
    """Convert text string into phoneme token IDs for ONNX model.

    Supports:
    - 'id' (Indonesian with automatic English code-switching, default)
    - 'en' (English / en-us)
    """
    clean = text.strip()
    if not clean:
        raise ValueError("Text is empty")

    voice = LANG_TO_ESPEAK.get(lang.lower(), table.espeak_voice)
    if lang.lower() in ("id", "indonesia", "indonesian"):
        raw_phon = _phonemize_id_bilingual(clean, voice)
    else:
        raw_phon = _FRONTEND.phonemize(clean, voice)
    phonemes = list(unicodedata.normalize("NFD", raw_phon))

    ids: list[int] = [BOS_ID, PAD_ID]
    for p in phonemes:
        pid = table.id_map.get(p)
        if pid is not None:
            ids.append(pid)
            ids.append(PAD_ID)
    ids.append(EOS_ID)

    return np.asarray(ids, dtype=np.int64)
