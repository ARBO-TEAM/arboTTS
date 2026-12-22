import importlib.util
import json
import sys
import types
from pathlib import Path
from unittest.mock import MagicMock

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

if importlib.util.find_spec("soundfile") is None:
    sys.modules.setdefault("soundfile", types.ModuleType("soundfile"))

if importlib.util.find_spec("scipy") is None:
    _scipy = types.ModuleType("scipy")
    _scipy_signal = types.ModuleType("scipy.signal")
    _scipy_signal.butter = MagicMock()
    _scipy_signal.sosfilt = MagicMock()
    _scipy.signal = _scipy_signal
    sys.modules.setdefault("scipy", _scipy)
    sys.modules.setdefault("scipy.signal", _scipy_signal)

from arbotts import cli, downloader, synthesizer
from arbotts.frontend import phonemizer


def test_nina_tier_files_registry():
    assert downloader.TIER_FILES["nina"] == {
        "model": "arbotts_v3_nina_fp32.onnx",
        "config": "arbotts_v3_nina_fp32.onnx.json",
        "tag": "v3.0.0",
    }
    assert downloader.TIER_FILES["nina-v3"] == {
        "model": "arbotts_v3_nina_fp32.onnx",
        "config": "arbotts_v3_nina_fp32.onnx.json",
        "tag": "v3.0.0",
    }
    assert downloader.TIER_FILES["nina-v2"] == {
        "model": "arbotts_v2_nina_fp32.onnx",
        "config": "arbotts_v2_nina_fp32.onnx.json",
        "tag": "v2.6.0",
    }
    assert downloader.TIER_FILES["nina-int8"] == {
        "model": "arbotts_v2_nina_int8.onnx",
        "config": "arbotts_v2_nina_int8.onnx.json",
        "tag": "v2.6.0",
    }
    for legacy_tier in ("standard", "small", "tiny"):
        assert downloader.TIER_FILES[legacy_tier].get("tag", downloader.RELEASE_TAG) == "v2.0.0"


def test_nina_download_urls():
    base = "https://github.com/ARBO-TEAM/arboTTS/releases/download"
    assert downloader.get_tier_download_url("nina", "model") == f"{base}/v3.0.0/arbotts_v3_nina_fp32.onnx"
    assert downloader.get_tier_download_url("nina", "config") == f"{base}/v3.0.0/arbotts_v3_nina_fp32.onnx.json"
    assert downloader.get_tier_download_url("nina-v3", "model") == f"{base}/v3.0.0/arbotts_v3_nina_fp32.onnx"
    assert downloader.get_tier_download_url("nina-v3", "config") == f"{base}/v3.0.0/arbotts_v3_nina_fp32.onnx.json"
    assert downloader.get_tier_download_url("nina-v2", "model") == f"{base}/v2.6.0/arbotts_v2_nina_fp32.onnx"
    assert downloader.get_tier_download_url("nina-v2", "config") == f"{base}/v2.6.0/arbotts_v2_nina_fp32.onnx.json"
    assert downloader.get_tier_download_url("nina-int8", "model") == f"{base}/v2.6.0/arbotts_v2_nina_int8.onnx"
    assert downloader.get_tier_download_url("nina-int8", "config") == f"{base}/v2.6.0/arbotts_v2_nina_int8.onnx.json"
    assert downloader.get_tier_download_url("standard", "model") == f"{base}/v2.0.0/arbotts_v1.onnx"


@pytest.mark.parametrize("tier", ["nina", "nina-v3", "nina-v2", "nina-int8"])
def test_nina_does_not_fallback_to_v1(tmp_path, monkeypatch, tier):
    (tmp_path / "arbotts_v1.onnx").write_bytes(b"fake-v1-model")
    (tmp_path / "arbotts_v1.onnx.json").write_text("{}", encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(downloader, "__file__", str(tmp_path / "pkg" / "downloader.py"))
    monkeypatch.setattr(downloader, "DEFAULT_CACHE_DIR", tmp_path / "cache")
    called = {}

    def fake_download(target_dir=downloader.DEFAULT_CACHE_DIR, tier="standard"):
        called["tier"] = tier
        info = downloader.TIER_FILES[tier]
        return Path(target_dir) / info["model"], Path(target_dir) / info["config"]

    monkeypatch.setattr(downloader, "download_model", fake_download)

    m_path, c_path = downloader.get_model_path(model_dir=tmp_path, tier=tier)
    assert called["tier"] == tier
    assert m_path.name == downloader.TIER_FILES[tier]["model"]
    assert c_path.name == downloader.TIER_FILES[tier]["config"]


@pytest.mark.parametrize(
    "config_name",
    ["arbotts_v2_nina_fp32.onnx.json", "arbotts_v2_nina_int8.onnx.json"],
)
def test_nina_configs_valid_and_loadable(config_name):
    cfg_path = REPO_ROOT / config_name
    assert cfg_path.is_file(), f"Missing {config_name}"

    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert data["audio"]["sample_rate"] == 22050
    assert data["espeak"]["voice"] == "id"
    assert data["num_speakers"] == 1
    assert len(data["phoneme_id_map"]) > 100

    table = phonemizer.load_phoneme_table(cfg_path)
    assert table.espeak_voice == "id"
    assert table.id_map["a"] == 14


def test_nina_audio_samples_present():
    samples = [
        "id_nina_22k_fp32_greeting.wav",
        "id_nina_22k_fp32_news.wav",
        "id_nina_22k_int8_summary.wav",
    ]
    for name in samples:
        p = REPO_ROOT / "examples" / "audio" / name
        assert p.is_file() and p.stat().st_size > 10_000, f"Missing or empty sample {name}"


@pytest.mark.parametrize("tier", ["nina", "nina-v3", "nina-v2", "nina-int8"])
def test_nina_synthesizer_bypasses_morphing_and_neural_stream(monkeypatch, tier):
    cfg_path = REPO_ROOT / downloader.TIER_FILES[tier]["config"]

    tts = synthesizer.ArboTTS.__new__(synthesizer.ArboTTS)
    tts.tier = tier
    tts.sampling_rate = 22050
    tts.config_path = cfg_path
    tts.profiles = {
        "speakers": {
            "bimo": {"id": 4, "gender": "male", "dsp_recipe": {"pitch_shift_semitones": -1.5}},
        }
    }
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

    def fail_neural(*args, **kwargs):
        raise AssertionError("Nina tiers must not route through _synthesize_neural_stream")

    def fail_morph(*args, **kwargs):
        raise AssertionError("Nina tiers must not apply speaker DSP pitch-morphing")

    monkeypatch.setattr(tts, "_synthesize_neural_stream", fail_neural)
    monkeypatch.setattr(synthesizer, "morph_audio", fail_morph)

    audio, latency_ms = tts.synthesize("Halo Indonesia", lang="id", speaker="bimo", speed=1.0)
    assert tts.sampling_rate == 22050
    assert audio.shape == (2205,)
    assert latency_ms >= 0.0
    fake_session.run.assert_called_once()


def test_cli_accepts_nina_tiers(monkeypatch):
    captured = {}

    class StubTTS:
        def __init__(self, model_path=None, config_path=None, tier="standard"):
            captured["tier"] = tier

        def speak(self, text, output_file, lang="id", speaker="arbo", speed=0.85):
            captured["text"] = text
            return 1.25

    monkeypatch.setattr(cli, "ArboTTS", StubTTS)
    for tier in ("nina", "nina-v3", "nina-v2", "nina-int8"):
        monkeypatch.setattr(sys, "argv", ["arbotts", "Halo Nina", "--tier", tier, "-o", "out.wav"])
        cli.main()
        assert captured["tier"] == tier
