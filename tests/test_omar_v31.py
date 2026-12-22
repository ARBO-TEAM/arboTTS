"""Tests for ArboTTS v3.1.0 Commercial-Clean Bilingual Omar FP32 release integration."""

from __future__ import annotations

import hashlib
import importlib.util
import json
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

import arbotts
from arbotts import cli, downloader, synthesizer
from arbotts.frontend import phonemizer

EXPECTED_V3_OMAR_ONNX_SHA256 = "1EEDC8ADF9C65F6847A76E73B27C96D8C5C4377BD1E174DF97FE920513427837"
EXPECTED_V3_OMAR_JSON_SHA256 = "5769B555C62BB40F27E24FFFBDA7F2EF87755C5CF4791ED2C343B9CA8FD2959D"


def test_package_version_is_3_1_0():
    assert arbotts.__version__ == "3.1.0"
    pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'version = "3.1.0"' in pyproject

    pytest.importorskip("fastapi")
    from arbotts import server

    assert server.app.version == "3.1.0"
    assert server.health() == {"status": "ok", "version": "3.1.0"}


def test_omar_v3_config_valid_loadable_and_hash_matches():
    cfg_path = REPO_ROOT / "arbotts_v3_omar_fp32.onnx.json"
    assert cfg_path.is_file(), "Missing arbotts_v3_omar_fp32.onnx.json"
    assert cfg_path.stat().st_size == 5774

    digest = hashlib.sha256(cfg_path.read_bytes()).hexdigest().upper()
    assert digest == EXPECTED_V3_OMAR_JSON_SHA256

    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert data["audio"]["sample_rate"] == 22050
    assert data["espeak"]["voice"] == "id"
    assert data["num_speakers"] == 1
    assert len(data["phoneme_id_map"]) > 100

    table = phonemizer.load_phoneme_table(cfg_path)
    assert table.espeak_voice == "id"
    assert table.id_map["a"] == 14


def test_omar_v3_tier_registry_and_strict_tiers():
    expected_v3 = {
        "model": "arbotts_v3_omar_fp32.onnx",
        "config": "arbotts_v3_omar_fp32.onnx.json",
        "tag": "v3.1.0",
    }
    assert downloader.TIER_FILES["omar"] == expected_v3
    assert downloader.TIER_FILES["omar-v3"] == expected_v3
    assert downloader.TIER_FILES["omar-v2"] == {
        "model": "arbotts_v2_omar_fp32.onnx",
        "config": "arbotts_v2_omar_fp32.onnx.json",
        "tag": "v2.7.0",
    }
    assert downloader.TIER_FILES["omar-int8"] == {
        "model": "arbotts_v2_omar_int8.onnx",
        "config": "arbotts_v2_omar_int8.onnx.json",
        "tag": "v2.7.0",
    }
    assert downloader.TIER_FILES["nina"]["tag"] == "v3.0.0"
    assert downloader.TIER_FILES["nina-v3"]["tag"] == "v3.0.0"
    assert "omar-v3-int8" not in downloader.TIER_FILES

    for tier in ("nina", "nina-v3", "nina-v2", "nina-int8", "omar", "omar-v3", "omar-v2", "omar-int8"):
        assert tier in downloader.STRICT_TIERS


@pytest.mark.parametrize("tier", ["omar", "omar-v3", "omar-v2", "omar-int8"])
def test_omar_v3_strict_non_fallback(tmp_path, monkeypatch, tier):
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


@pytest.mark.parametrize("tier", ["omar", "omar-v3", "omar-v2"])
def test_omar_v3_and_v2_default_scales_and_native_22k(monkeypatch, tier):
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

    audio, latency_ms = tts.synthesize("Halo tim, kita deploy ke production hari ini.", lang="id")
    assert latency_ms >= 0.0
    assert audio.size > 0
    scales = fake_session.run.call_args[0][1]["scales"]
    assert np.allclose(scales, np.asarray([0.50, 1.0, 0.70], dtype=np.float32), atol=1e-5)


def test_sha256sums_contains_v3_omar_and_preserves_nina_and_v2():
    lines = [
        line.strip()
        for line in (REPO_ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert f"{EXPECTED_V3_OMAR_ONNX_SHA256}  arbotts_v3_omar_fp32.onnx" in lines
    assert f"{EXPECTED_V3_OMAR_JSON_SHA256}  arbotts_v3_omar_fp32.onnx.json" in lines
    joined = "\n".join(lines)
    assert "arbotts_v3_nina_fp32.onnx" in joined
    assert "arbotts_v3_nina_fp32.onnx.json" in joined
    assert "arbotts_v2_nina_fp32.onnx" in joined
    assert "arbotts_v2_omar_fp32.onnx" in joined
    assert "arbotts_v2_omar_int8.onnx" in joined


def test_model_card_and_readmes_omar_v3_commercial_clean_disclosure():
    card = (REPO_ROOT / "MODEL_CARD.md").read_text(encoding="utf-8")
    assert "arbotts_v3_omar_fp32.onnx" in card
    assert EXPECTED_V3_OMAR_ONNX_SHA256 in card
    assert EXPECTED_V3_OMAR_JSON_SHA256 in card
    assert "epoch=1085-val_mos=3.3377.ckpt" in card
    assert "3.241" in card and "20.53%" in card and "5.15%" in card
    assert "3.652" in card and "16.36%" in card and "3.81%" in card
    assert "https://huggingface.co/arbo-team/arbotts-nina-v3" in card
    assert "https://huggingface.co/arbo-team/arbotts-omar-v3" in card
    assert "https://github.com/ARBO-TEAM/arbo-tts-bench-id" in card

    for doc_name in ("MODEL_CARD.md", "README.md", "README-ID.md"):
        text = (REPO_ROOT / doc_name).read_text(encoding="utf-8")
        lower = text.lower()
        assert "hybrid int8" not in lower
        assert "v3 int8" not in lower
        assert "arbotts-nina-v3" in text
        assert "arbotts-omar-v3" in text
        assert "arbo-tts-bench-id" in text


def test_cli_and_server_expose_omar_v3_tier(monkeypatch):
    captured: dict[str, str] = {}

    class StubTTS:
        def __init__(self, model_path=None, config_path=None, tier="standard"):
            captured["tier"] = tier

        def speak(self, text, output_file, lang="id", speaker="arbo", speed=None):
            return 1.0

    monkeypatch.setattr(cli, "ArboTTS", StubTTS)
    for tier in ("omar", "omar-v3", "omar-v2", "omar-int8"):
        monkeypatch.setattr(sys, "argv", ["arbotts", "Halo Omar v3", "--tier", tier, "-o", "out.wav"])
        cli.main()
        assert captured["tier"] == tier

    pytest.importorskip("fastapi")
    from arbotts import server

    assert "omar-v3" in server._NATIVE_22K_TIERS
    assert "omar-v2" in server._NATIVE_22K_TIERS
    assert 'data-tier="omar"' in server.WEB_UI_HTML
    assert 'data-tier="omar-v2"' in server.WEB_UI_HTML
    assert "Omar v3.1 FP32" in server.WEB_UI_HTML
