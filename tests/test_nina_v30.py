"""Tests for ArboTTS v3.0.0 Commercial-Clean Bilingual Nina FP32 release integration."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import types
import wave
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

from arbotts import cli, downloader, synthesizer
from arbotts.frontend import phonemizer

EXPECTED_V3_ONNX_SHA256 = "27C8D32D25C6AC85AAD9E924533BA3D2FDE307F9AC380EC43B47F2027B312E68"
EXPECTED_V3_JSON_SHA256 = "47C6130B488D67A73D9E3FE07C46F6909F8EB49973B1EB462B46D3A70474E456"


def test_nina_v3_config_valid_loadable_and_hash_matches():
    cfg_path = REPO_ROOT / "arbotts_v3_nina_fp32.onnx.json"
    assert cfg_path.is_file(), "Missing arbotts_v3_nina_fp32.onnx.json"

    digest = hashlib.sha256(cfg_path.read_bytes()).hexdigest().upper()
    assert digest == EXPECTED_V3_JSON_SHA256

    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert data["audio"]["sample_rate"] == 22050
    assert data["espeak"]["voice"] == "id"
    assert data["num_speakers"] == 1
    assert len(data["phoneme_id_map"]) > 100

    table = phonemizer.load_phoneme_table(cfg_path)
    assert table.espeak_voice == "id"
    assert table.id_map["a"] == 14


def test_nina_v3_tier_registry_and_strict_tiers():
    expected_v3 = {
        "model": "arbotts_v3_nina_fp32.onnx",
        "config": "arbotts_v3_nina_fp32.onnx.json",
        "tag": "v3.0.0",
    }
    assert downloader.TIER_FILES["nina"] == expected_v3
    assert downloader.TIER_FILES["nina-v3"] == expected_v3
    assert downloader.TIER_FILES["nina-v2"] == {
        "model": "arbotts_v2_nina_fp32.onnx",
        "config": "arbotts_v2_nina_fp32.onnx.json",
        "tag": "v2.6.0",
    }
    assert downloader.TIER_FILES["nina-int8"]["tag"] == "v2.6.0"
    assert "nina-v3-int8" not in downloader.TIER_FILES

    for tier in ("nina", "nina-v3", "nina-v2", "nina-int8", "omar", "omar-int8"):
        assert tier in downloader.STRICT_TIERS


@pytest.mark.parametrize("tier", ["nina", "nina-v3", "nina-v2"])
def test_nina_v3_strict_non_fallback(tmp_path, monkeypatch, tier):
    (tmp_path / "arbotts_v1.onnx").write_bytes(b"fake-v1-model")
    (tmp_path / "arbotts_v1.onnx.json").write_text("{}", encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(downloader, "__file__", str(tmp_path / "pkg" / "downloader.py"))
    monkeypatch.setattr(downloader, "DEFAULT_CACHE_DIR", tmp_path / "cache")

    called: dict[str, str] = {}

    def fake_download(target_dir=downloader.DEFAULT_CACHE_DIR, tier="standard"):
        called["tier"] = tier
        info = downloader.TIER_FILES[tier]
        return Path(target_dir) / info["model"], Path(target_dir) / info["config"]

    monkeypatch.setattr(downloader, "download_model", fake_download)

    m_path, c_path = downloader.get_model_path(model_dir=tmp_path, tier=tier)
    assert called["tier"] == tier
    assert m_path.name == downloader.TIER_FILES[tier]["model"]
    assert c_path.name == downloader.TIER_FILES[tier]["config"]


@pytest.mark.parametrize("tier", ["nina", "nina-v3", "nina-v2"])
def test_nina_v3_and_v2_default_scales_and_native_22k(monkeypatch, tier):
    assert tier in synthesizer._NATIVE_22K_TIERS

    cfg_path = REPO_ROOT / downloader.TIER_FILES[tier]["config"]
    tts = synthesizer.ArboTTS.__new__(synthesizer.ArboTTS)
    tts.tier = tier
    tts.sampling_rate = 22050
    tts.config_path = cfg_path
    tts.profiles = {"speakers": {}}
    tts.table = phonemizer.load_phoneme_table(cfg_path)
    tts.has_sid = False

    fake_session = MagicMock()
    fake_session.run.return_value = [np.ones((1, 1, 2205), dtype=np.float32) * 0.5]
    tts.session = fake_session

    monkeypatch.setattr(
        synthesizer.phonemizer,
        "text_to_phoneme_ids",
        lambda text, table, lang="id": np.asarray([1, 0, 14, 0, 2], dtype=np.int64),
    )

    audio, latency_ms = tts.synthesize("Halo tim, kita meeting sore ini.", lang="id")
    assert latency_ms >= 0.0
    assert audio.size > 0
    scales = fake_session.run.call_args[0][1]["scales"]
    assert np.allclose(scales, np.asarray([0.45, 1.0, 0.65], dtype=np.float32), atol=1e-5)


def test_sha256sums_contains_v3_nina_at_top_and_preserves_v2():
    lines = [
        line.strip()
        for line in (REPO_ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert lines[0] == f"{EXPECTED_V3_ONNX_SHA256}  arbotts_v3_nina_fp32.onnx"
    assert lines[1] == f"{EXPECTED_V3_JSON_SHA256}  arbotts_v3_nina_fp32.onnx.json"
    joined = "\n".join(lines)
    assert "arbotts_v2_nina_fp32.onnx" in joined
    assert "arbotts_v2_nina_int8.onnx" in joined
    assert "arbotts_v2_omar_fp32.onnx" in joined
    assert "arbotts_v2_omar_int8.onnx" in joined


def test_model_card_commercial_clean_disclosure():
    card = (REPO_ROOT / "MODEL_CARD.md").read_text(encoding="utf-8")
    assert "Apache-2.0" in card
    assert "arbotts_v3_nina_fp32.onnx" in card
    assert EXPECTED_V3_ONNX_SHA256 in card
    assert "63,516,051" in card
    assert "en/en_US/ljspeech/medium/lj-med_1000.ckpt" in card
    assert "4.0728" in card
    assert "3.8400" in card
    assert "espeak-ng" in card and "GPL-3.0" in card
    assert "CC BY-NC-SA 4.0" in card
    assert "hybrid int8" not in card.lower()


def test_nina_v3_demo_wavs_valid():
    for name in ("id_nina_v3_bilingual_demo.wav", "id_nina_v3_greeting.wav"):
        wav_path = REPO_ROOT / "examples" / "audio" / name
        assert wav_path.is_file() and wav_path.stat().st_size > 20_000, f"Missing or empty {name}"
        with wave.open(str(wav_path), "rb") as wf:
            assert wf.getframerate() == 22050
            assert wf.getnchannels() == 1
            assert wf.getnframes() > 22050


def test_cli_and_server_expose_nina_v3_tier(monkeypatch):
    captured: dict[str, str] = {}

    class StubTTS:
        def __init__(self, model_path=None, config_path=None, tier="standard"):
            captured["tier"] = tier

        def speak(self, text, output_file, lang="id", speaker="arbo", speed=None):
            return 1.0

    monkeypatch.setattr(cli, "ArboTTS", StubTTS)
    for tier in ("nina", "nina-v3", "nina-v2"):
        monkeypatch.setattr(sys, "argv", ["arbotts", "Halo Nina v3", "--tier", tier, "-o", "out.wav"])
        cli.main()
        assert captured["tier"] == tier

    pytest.importorskip("fastapi")
    from arbotts import server

    assert "nina-v3" in server._NATIVE_22K_TIERS
    assert "nina-v2" in server._NATIVE_22K_TIERS
    assert 'data-tier="nina"' in server.WEB_UI_HTML
    assert "Apache-2.0" in server.WEB_UI_HTML
    assert "Commercial-Clean" in server.WEB_UI_HTML
