"""Model download and cache utilities for ArboTTS."""

from __future__ import annotations

import os
import urllib.request
from pathlib import Path

DEFAULT_CACHE_DIR = Path(os.environ.get("ARBOTTS_CACHE_DIR", Path.home() / ".cache" / "arbotts"))
RELEASE_TAG = "v2.0.0"
RELEASE_BASE_URL = "https://github.com/ARBO-TEAM/arboTTS/releases/download"
BASE_URL = f"{RELEASE_BASE_URL}/{RELEASE_TAG}"

MODEL_FILES_V2 = {
    "model": "arbotts_v2.onnx",
    "config": "arbotts_v2.onnx.json",
}
MODEL_FILES_V1 = {
    "model": "arbotts_v1.onnx",
    "config": "arbotts_v1.onnx.json",
}
MODEL_FILES = MODEL_FILES_V1

TIER_FILES = {
    "standard": {"model": "arbotts_v1.onnx", "config": "arbotts_v1.onnx.json", "tag": RELEASE_TAG},
    "small": {"model": "arbotts_small.onnx", "config": "arbotts_small.onnx.json", "tag": RELEASE_TAG},
    "tiny": {"model": "arbotts_tiny.onnx", "config": "arbotts_tiny.onnx.json", "tag": RELEASE_TAG},
    "nina": {"model": "arbotts_v3_nina_fp32.onnx", "config": "arbotts_v3_nina_fp32.onnx.json", "tag": "v3.0.0"},
    "nina-v3": {"model": "arbotts_v3_nina_fp32.onnx", "config": "arbotts_v3_nina_fp32.onnx.json", "tag": "v3.0.0"},
    "nina-v2": {"model": "arbotts_v2_nina_fp32.onnx", "config": "arbotts_v2_nina_fp32.onnx.json", "tag": "v2.6.0"},
    "nina-int8": {"model": "arbotts_v2_nina_int8.onnx", "config": "arbotts_v2_nina_int8.onnx.json", "tag": "v2.6.0"},
    "omar": {"model": "arbotts_v3_omar_fp32.onnx", "config": "arbotts_v3_omar_fp32.onnx.json", "tag": "v3.1.0"},
    "omar-v3": {"model": "arbotts_v3_omar_fp32.onnx", "config": "arbotts_v3_omar_fp32.onnx.json", "tag": "v3.1.0"},
    "omar-v2": {"model": "arbotts_v2_omar_fp32.onnx", "config": "arbotts_v2_omar_fp32.onnx.json", "tag": "v2.7.0"},
    "omar-int8": {"model": "arbotts_v2_omar_int8.onnx", "config": "arbotts_v2_omar_int8.onnx.json", "tag": "v2.7.0"},
}

STRICT_TIERS = frozenset({"nina", "nina-v3", "nina-v2", "nina-int8", "omar", "omar-v3", "omar-v2", "omar-int8"})


def get_tier_download_url(tier: str, asset_key: str) -> str:
    """Build the GitHub Release download URL for a tier's model or config asset."""
    tier_files = TIER_FILES.get(tier, TIER_FILES["standard"])
    tag = tier_files.get("tag", RELEASE_TAG)
    filename = tier_files[asset_key]
    return f"{RELEASE_BASE_URL}/{tag}/{filename}"


def get_model_path(model_dir: str | Path | None = None, tier: str = "standard") -> tuple[Path, Path]:
    """Get paths to the ONNX model and config.

    Checks in:
    1. Specified `model_dir`
    2. Local working directory / repository root
    3. User cache directory (~/.cache/arbotts)

    Supports tiers: 'standard', 'small', 'tiny', 'nina', 'nina-v3', 'nina-v2', 'nina-int8', 'omar', 'omar-v3', 'omar-v2', 'omar-int8'.
    """
    candidates = []
    if model_dir is not None:
        candidates.append(Path(model_dir))

    cwd = Path.cwd()
    candidates.append(cwd)
    candidates.append(cwd / "models")
    candidates.append(Path(__file__).resolve().parent.parent)
    candidates.append(DEFAULT_CACHE_DIR)

    tier_info = TIER_FILES.get(tier, TIER_FILES["standard"])
    for base in candidates:
        m_path = base / tier_info["model"]
        c_path = base / tier_info["config"]
        if m_path.is_file() and c_path.is_file():
            return m_path, c_path

    if tier not in STRICT_TIERS:
        for base in candidates:
            m_path = base / MODEL_FILES_V1["model"]
            c_path = base / MODEL_FILES_V1["config"]
            if m_path.is_file() and c_path.is_file():
                return m_path, c_path

        for base in candidates:
            m_path = base / MODEL_FILES_V2["model"]
            c_path = base / MODEL_FILES_V2["config"]
            if m_path.is_file() and c_path.is_file():
                return m_path, c_path

    return download_model(DEFAULT_CACHE_DIR, tier=tier)


def download_model(target_dir: str | Path = DEFAULT_CACHE_DIR, tier: str = "standard") -> tuple[Path, Path]:
    """Download ArboTTS ONNX model and configuration from GitHub Releases."""
    out_dir = Path(target_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    tier_files = TIER_FILES.get(tier, TIER_FILES["standard"])
    m_path = out_dir / tier_files["model"]
    c_path = out_dir / tier_files["config"]

    for key in ("model", "config"):
        filename = tier_files[key]
        dst = out_dir / filename
        if dst.is_file() and dst.stat().st_size > 1000:
            continue

        url = get_tier_download_url(tier, key)
        print(f"[ArboTTS] Downloading {filename} from {url}...")
        try:
            urllib.request.urlretrieve(url, str(dst))
            print(f"[ArboTTS] Saved to {dst}")
        except Exception as e:
            if dst.exists():
                dst.unlink()
            raise RuntimeError(
                f"Failed to download ArboTTS model asset '{filename}' from {url}. "
                f"Error: {e}. You can download it manually and place in {out_dir}."
            ) from e

    return m_path, c_path
