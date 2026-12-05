"""Tests for ArboTTS v2.7.2 quality, pronunciation, and studio audio mastering upgrades."""

from __future__ import annotations

import numpy as np
import pytest

from arbotts.frontend.lexicon import resolve_indonesian_phonemes
from arbotts.frontend.normalizer import normalize_id_loanwords, normalize_id_text
from arbotts.frontend.phonemizer import PhonemeTable, text_to_phoneme_ids
from arbotts.synthesizer import _clean_studio_audio_22k, _split_chunks_with_pauses


def test_normalizer_v272_numbers_time_version_phone():
    assert normalize_id_text("-5") == "minus lima"
    assert normalize_id_text("09:30") == "sembilan tiga puluh"
    assert normalize_id_text("pukul 14.00") == "pukul empat belas nol nol"
    assert normalize_id_text("v2.7.1") == "fersi dua titik tujuh titik satu"
    assert normalize_id_text("22.05") == "dua puluh dua titik nol lima"
    assert normalize_id_text("50%") == "lima puluh persen"
    assert normalize_id_text("ke-2") == "kedua"
    assert normalize_id_text("ke-1") == "kesatu"
    assert normalize_id_text("ke-10") == "ke sepuluh"
    assert (
        normalize_id_text("0812-3456-7890")
        == "kosong delapan satu dua, tiga empat lima enam, tujuh delapan sembilan kosong"
    )


def test_normalizer_v272_loanwords_and_acronyms():
    out = normalize_id_loanwords("Kirim email via website, lampirkan invoice dan e-commerce API OTP QR.")
    assert "imel" in out
    assert "websait" in out
    assert "invois" in out
    assert "i komers" in out
    assert "a pe i" in out
    assert "o te pe" in out
    assert "kiu ar" in out


def test_lexicon_silent_e_vs_open_e():
    # English silent-e loanwords must NOT get forced /e/
    assert resolve_indonesian_phonemes("website", "wɛbsaitə") == "wɛbsaitə"
    assert resolve_indonesian_phonemes("invoice", "invɔisə") == "invɔisə"

    # Indonesian open-e words still get forced /e/
    assert resolve_indonesian_phonemes("sate", "sˈatə") == "sˈate"
    assert resolve_indonesian_phonemes("kafe", "kˈafə") == "kˈafe"


def test_full_sentence_phonemizer_preserves_prosody(monkeypatch):
    from arbotts.frontend import phonemizer

    calls: list[str] = []

    def fake_phonemize(text: str, voice: str = "id") -> str:
        calls.append(text)
        return "hˈalo sˈatə"

    monkeypatch.setattr(phonemizer._FRONTEND, "phonemize", fake_phonemize)
    table = PhonemeTable(
        espeak_voice="id",
        id_map={ch: i + 3 for i, ch in enumerate("halosteəˈ ")},
    )
    ids = text_to_phoneme_ids("halo sate", table, lang="id")
    assert calls == ["halo sate"]
    assert ids.dtype == np.int64
    assert len(ids) > 2


def test_clean_studio_audio_22k_removes_dc_and_subsonic():
    sr = 22050
    t = np.arange(sr, dtype=np.float32) / sr
    # DC offset (0.25) + 25 Hz subsonic rumble + 440 Hz voice tone
    signal = 0.25 + 0.4 * np.sin(2.0 * np.pi * 25.0 * t) + 0.5 * np.sin(2.0 * np.pi * 440.0 * t)
    cleaned = _clean_studio_audio_22k(signal.astype(np.float32), sr)

    assert abs(float(np.mean(cleaned))) < 1e-3

    # Measure 25 Hz vs 440 Hz energy via FFT
    freqs = np.fft.rfftfreq(len(cleaned), d=1.0 / sr)
    mag = np.abs(np.fft.rfft(cleaned))
    sub_bin = int(np.argmin(np.abs(freqs - 25.0)))
    voice_bin = int(np.argmin(np.abs(freqs - 440.0)))
    assert mag[sub_bin] < mag[voice_bin] * 0.15


def test_split_chunks_with_pauses_comma_vs_period():
    text = (
        "Pertama kita periksa semua layanan API yang aktif sekarang, "
        "lalu kita lanjutkan pengujian sistem pembayaran otomatis. "
        "Semua berjalan lancar."
    )
    pairs = _split_chunks_with_pauses(text, max_words=10)
    assert len(pairs) >= 3
    comma_pauses = [p for chunk, p in pairs if chunk.endswith(",")]
    period_pauses = [p for chunk, p in pairs if chunk.endswith(".")]
    assert comma_pauses and period_pauses
    assert max(comma_pauses) < min(period_pauses)
    assert comma_pauses[0] == pytest.approx(0.140)
    assert period_pauses[0] == pytest.approx(0.300)
