import importlib.util
import sys
import types
from pathlib import Path
from unittest.mock import MagicMock

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

if "soundfile" not in sys.modules and importlib.util.find_spec("soundfile") is None:
    sys.modules.setdefault("soundfile", types.ModuleType("soundfile"))

if "scipy" not in sys.modules and importlib.util.find_spec("scipy") is None:
    _scipy = types.ModuleType("scipy")
    _scipy_signal = types.ModuleType("scipy.signal")
    _scipy_signal.butter = MagicMock()
    _scipy_signal.sosfilt = MagicMock()
    _scipy.signal = _scipy_signal
    sys.modules.setdefault("scipy", _scipy)
    sys.modules.setdefault("scipy.signal", _scipy_signal)

from arbotts import downloader, synthesizer
from arbotts.frontend import phonemizer
from arbotts.frontend.normalizer import normalize_id_loanwords, normalize_id_text


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("admin", "ad min"),
        ("basic", "besik"),
        ("cover", "kafer"),
        ("layout", "le-aut"),
        ("detail", "di tel"),
        ("detailnya", "di tel nya"),
        ("WhatsApp", "watsap"),
        ("WA", "watsap"),
        ("dashboard", "dasbor"),
        ("template", "templet"),
        ("tenant", "tenan"),
        ("login", "log in"),
        ("logout", "log aut"),
        ("server", "serfer"),
        ("client", "klaien"),
        ("browser", "brauser"),
        ("update", "apdet"),
        ("upload", "aplod"),
        ("download", "daunlod"),
        ("online", "onlain"),
        ("offline", "oflain"),
        ("workflow", "werkflo"),
        ("workspace", "werkspes"),
        ("cloud", "klaud"),
        ("cache", "kes"),
        ("query", "kueri"),
        ("riskuna.id", "riskuna dot aidi"),
        ("arbo.com", "arbo dot kom"),
        ("ISBN", "i es be en"),
        ("QRCBN", "kiu ar ce be en"),
        ("HAKI", "haki"),
        ("CV", "ceve"),
        ("SSO", "es es o"),
        ("HRMS", "ha er em es"),
        ("banner", "banner"),
    ],
)
def test_normalize_id_text_loanwords_and_acronyms(raw, expected):
    assert normalize_id_text(raw) == expected


def test_normalize_id_text_preserves_punctuation_and_case_guards():
    raw = "Hubungi (admin), cek layout! Paket basic Rp 50.000 di riskuna.id, ISBN, QRCBN, CV, dan banner."
    norm = normalize_id_text(raw)
    assert "(ad min)," in norm
    assert "le-aut!" in norm
    assert "besik lima puluh ribu rupiah" in norm
    assert "riskuna dot aidi," in norm
    assert "i es be en," in norm
    assert "kiu ar ce be en," in norm
    assert "ceve," in norm
    assert "banner." in norm

    assert normalize_id_loanwords("wa cv isbn") == "wa cv isbn"


def test_split_sentences_multi_and_long_clauses():
    assert synthesizer.split_sentences("   ") == []

    multi = "Selamat datang di sistem kami. Silakan login ke dashboard! Ada pertanyaan?"
    assert synthesizer.split_sentences(multi) == [
        "Selamat datang di sistem kami.",
        "Silakan login ke dashboard!",
        "Ada pertanyaan?",
    ]

    long_sentence = (
        "Platform ini membantu tim operasional mengelola dokumen, memantau status layanan secara real time, "
        "serta menyusun laporan bulanan untuk seluruh cabang regional di Indonesia."
    )
    chunks = synthesizer.split_sentences(long_sentence, max_words=18)
    assert len(chunks) >= 2
    assert all(len(c.split()) <= 18 for c in chunks)


def _make_stub_tts(tier: str) -> tuple[synthesizer.ArboTTS, MagicMock]:
    cfg_name = downloader.TIER_FILES.get(tier, downloader.TIER_FILES["nina"])["config"]
    cfg_path = REPO_ROOT / cfg_name

    tts = synthesizer.ArboTTS.__new__(synthesizer.ArboTTS)
    tts.tier = tier
    tts.sampling_rate = 22050
    tts.config_path = cfg_path
    tts.profiles = {"speakers": {}}
    tts.table = phonemizer.load_phoneme_table(cfg_path)
    tts.has_sid = False
    fake_session = MagicMock()
    tts.session = fake_session
    return tts, fake_session


@pytest.mark.parametrize("tier", ["nina", "nina-int8", "omar", "omar-int8"])
def test_native_22k_defaults_and_chunk_stitching(monkeypatch, tier):
    tts, fake_session = _make_stub_tts(tier)

    seen_texts: list[str] = []

    def fake_phonemize(text, table, lang="id"):
        seen_texts.append(text)
        return np.asarray([1, 0, 14, 0, 2], dtype=np.int64)

    monkeypatch.setattr(synthesizer.phonemizer, "text_to_phoneme_ids", fake_phonemize)

    sr = 22050
    lead_silence = np.zeros(int(sr * 0.150), dtype=np.float32)
    t = np.arange(int(sr * 0.200), dtype=np.float32) / sr
    tone = (np.cos(2.0 * np.pi * 440.0 * t) * 0.6).astype(np.float32)
    tail_silence = np.zeros(int(sr * 0.150), dtype=np.float32)
    raw_chunk = np.concatenate([lead_silence, tone, tail_silence])[None, None, :]

    fake_session.run.side_effect = [[raw_chunk.copy()], [raw_chunk.copy()]]

    audio, latency_ms = tts.synthesize("Halo admin. Cek dashboard!", lang="id")
    assert latency_ms >= 0.0
    assert fake_session.run.call_count == 2
    assert seen_texts == ["Halo ad min.", "Cek dasbor!"]

    scales = fake_session.run.call_args_list[0][0][1]["scales"]
    expected_scales = (
        np.asarray([0.45, 1.0, 0.65], dtype=np.float32)
        if tier in ("nina", "nina-int8")
        else np.asarray([0.50, 1.0, 0.70], dtype=np.float32)
    )
    assert np.allclose(scales, expected_scales, atol=1e-5)

    peak = float(np.abs(audio).max())
    assert 0.84 <= peak <= 0.855

    # Trimmed chunk has 0.045s + 0.200s + 0.045s = 0.290s each, plus 0.300s sentence pause
    expected_pause = int(round(sr * 0.300))
    expected_chunk_len = int(round(sr * 0.045)) + len(tone) + int(round(sr * 0.045))
    assert len(audio) == expected_chunk_len * 2 + expected_pause


def test_legacy_tier_preserves_defaults_and_single_pass(monkeypatch):
    tts, fake_session = _make_stub_tts("standard")
    monkeypatch.setattr(
        synthesizer.phonemizer,
        "text_to_phoneme_ids",
        lambda text, table, lang="id": np.asarray([1, 0, 14, 0, 2], dtype=np.int64),
    )
    fake_session.run.return_value = [np.ones((1, 1, 2205), dtype=np.float32) * 0.5]

    audio, _ = tts.synthesize("Kalimat satu. Kalimat dua.", lang="id")
    assert fake_session.run.call_count == 1
    scales = fake_session.run.call_args[0][1]["scales"]
    assert np.allclose(scales, np.asarray([0.667, 1.0 / 0.85, 0.80], dtype=np.float32), atol=1e-5)
    assert audio.shape == (2205,)
