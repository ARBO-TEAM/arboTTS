"""FastAPI REST API server and local Web UI for ArboTTS."""

from __future__ import annotations

import argparse
import io
import json
import re
import tempfile
import time
from pathlib import Path
from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, Query, Response, UploadFile
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
import numpy as np
import soundfile as sf
import uvicorn

import sys
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from arbotts.frontend.normalizer import normalize_id_text
from arbotts.synthesizer import ArboTTS

_NATIVE_22K_TIERS = frozenset({"nina", "nina-v3", "nina-v2", "nina-int8", "omar", "omar-v3", "omar-v2", "omar-int8"})

app = FastAPI(
    title="ArboTTS API",
    description="Ultra-lightweight bilingual (Indonesian & English) Text-to-Speech engine with Commercial-Clean Bilingual Nina v3.0 & Omar v3.1, Native Multi-Speaker VITS, Kokoro 24kHz, Paradee-8M Nano, and In-Context Voice Cloning",
    version="3.1.0",
)


audition_dir = REPO_ROOT / "audition_clone"
audition_dir.mkdir(parents=True, exist_ok=True)
app.mount("/audition", StaticFiles(directory=str(audition_dir)), name="audition")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_ENGINES: dict[str, ArboTTS] = {}
_CONVERTER: Any = None
_BASE_SE: Any = None


def get_engine(tier: str = "standard") -> ArboTTS:
    global _ENGINES
    normalized_tier = tier.lower().strip()
    if normalized_tier not in _ENGINES:
        _ENGINES[normalized_tier] = ArboTTS(tier=normalized_tier)
    return _ENGINES[normalized_tier]


def get_converter() -> Any:
    """Lazy load OpenVoice ToneColorConverter on CPU."""
    global _CONVERTER
    if _CONVERTER is None:
        from arbotts.vc import ToneColorConverter
        _CONVERTER = ToneColorConverter(device="cpu")
    return _CONVERTER


def get_base_se() -> Any:
    """Load pre-extracted Arbo base speaker embedding."""
    global _BASE_SE
    if _BASE_SE is None:
        import torch
        se_path = REPO_ROOT / "checkpoints_vc" / "arbo_base_se.pth"
        if se_path.exists():
            _BASE_SE = torch.load(se_path, map_location="cpu")
    return _BASE_SE


def normalize_indonesian_phonetics(text: str) -> str:
    """Normalize Indonesian text via the unified frontend normalizer."""
    return normalize_id_text(text)


class OpenAISpeechRequest(BaseModel):
    model: str = "arbotts"
    input: str = Field(..., description="The text to generate audio for.")
    voice: str = Field("arbo", description="Speaker profile: arbo, bimo, dimas, danu, arba, sita, maya.")
    response_format: str = Field("wav", description="Audio format (wav).")
    speed: float | None = Field(
        None,
        ge=0.25,
        le=4.0,
        description="Speed factor (default: 1.0 for native 22.05 kHz tiers, 0.85 for legacy tiers).",
    )
    lang: str = Field("id", description="Language code: 'id' or 'en'.")
    tier: str = Field(
        "standard",
        description="Model tier: 'nina', 'nina-v3', 'nina-v2', 'nina-int8', 'omar', 'omar-v3', 'omar-v2', 'omar-int8', 'standard', or 'small'.",
    )


WEB_UI_HTML = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ArboTTS Studio 🎙️</title>
  <style>
    :root {
      --bg: #0d1117;
      --card-bg: #161b22;
      --border: #30363d;
      --accent: #58a6ff;
      --accent-hover: #1f6feb;
      --text: #f0f6fc;
      --text-muted: #8b949e;
      --success: #238636;
      --chip-bg: #21262d;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
    body { background-color: var(--bg); color: var(--text); padding: 24px; min-height: 100vh; display: flex; justify-content: center; align-items: flex-start; }
    .container { width: 100%; max-width: 860px; background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; padding: 28px; box-shadow: 0 8px 24px rgba(0,0,0,0.5); }
    header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 20px; }
    .title-group h1 { font-size: 24px; font-weight: 700; display: flex; align-items: center; gap: 8px; }
    .badge { font-size: 11px; background: rgba(88, 166, 255, 0.15); color: var(--accent); padding: 3px 8px; border-radius: 20px; font-weight: 600; border: 1px solid rgba(88, 166, 255, 0.3); }
    .subtitle { font-size: 13px; color: var(--text-muted); margin-top: 4px; }

    .tabs-nav { display: flex; gap: 8px; margin-bottom: 20px; border-bottom: 1px solid var(--border); padding-bottom: 12px; }
    .tab-btn { background: var(--chip-bg); border: 1px solid var(--border); color: var(--text); font-size: 13px; font-weight: 600; padding: 8px 16px; border-radius: 8px; cursor: pointer; transition: 0.2s; display: flex; align-items: center; gap: 6px; }
    .tab-btn:hover { border-color: var(--accent); }
    .tab-btn.active { background: rgba(88, 166, 255, 0.15); border-color: var(--accent); color: var(--accent); }

    .presets { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; }
    .preset-btn { background: var(--chip-bg); border: 1px solid var(--border); color: var(--text); font-size: 12px; padding: 6px 12px; border-radius: 6px; cursor: pointer; transition: 0.2s; }
    .preset-btn:hover { background: #30363d; border-color: var(--text-muted); }

    textarea { width: 100%; height: 100px; background: #0d1117; border: 1px solid var(--border); border-radius: 8px; color: var(--text); padding: 12px; font-size: 14px; line-height: 1.5; resize: vertical; margin-bottom: 16px; }
    textarea:focus { outline: none; border-color: var(--accent); }

    .control-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 20px; }
    @media (max-width: 600px) { .control-grid { grid-template-columns: 1fr; } }

    .control-card { background: #0d1117; border: 1px solid var(--border); border-radius: 8px; padding: 14px; }
    .control-label { font-size: 12px; font-weight: 600; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 10px; display: flex; justify-content: space-between; }

    .speakers-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; }
    @media (max-width: 600px) { .speakers-row { grid-template-columns: repeat(2, 1fr); } }
    .speaker-btn { background: var(--chip-bg); border: 1px solid var(--border); color: var(--text); padding: 10px 6px; border-radius: 6px; font-size: 12px; text-align: center; cursor: pointer; transition: 0.2s; }
    .speaker-btn:hover { border-color: var(--text-muted); }
    .speaker-btn.active { background: rgba(88, 166, 255, 0.2); border-color: var(--accent); color: var(--accent); font-weight: 600; }
    .speaker-btn .icon { font-size: 16px; display: block; margin-bottom: 2px; }

    .slider-row { display: flex; align-items: center; gap: 12px; }
    input[type="range"] { flex: 1; accent-color: var(--accent); }
    .slider-val { font-size: 13px; font-weight: 600; width: 44px; text-align: right; }

    .lang-row { display: flex; gap: 8px; }
    .lang-btn { flex: 1; background: var(--chip-bg); border: 1px solid var(--border); color: var(--text); padding: 8px; border-radius: 6px; font-size: 12px; cursor: pointer; text-align: center; }
    .lang-btn.active { background: rgba(88, 166, 255, 0.2); border-color: var(--accent); color: var(--accent); font-weight: 600; }

    .action-btn { width: 100%; background: var(--success); border: none; color: #fff; font-size: 15px; font-weight: 600; padding: 14px; border-radius: 8px; cursor: pointer; transition: 0.2s; display: flex; justify-content: center; align-items: center; gap: 8px; }
    .action-btn:hover { background: #2ea043; }
    .action-btn:disabled { opacity: 0.6; cursor: not-allowed; }

    .clone-box { background: #0d1117; border: 1px solid var(--border); border-radius: 8px; padding: 18px; margin-bottom: 16px; }
    .file-dropzone { border: 2px dashed #30363d; border-radius: 8px; padding: 18px; text-align: center; background: rgba(22, 27, 34, 0.5); cursor: pointer; transition: 0.2s; margin-bottom: 14px; }
    .file-dropzone:hover { border-color: var(--accent); background: rgba(88, 166, 255, 0.05); }

    .output-section { margin-top: 24px; padding-top: 20px; border-top: 1px solid var(--border); }
    .audio-player { width: 100%; margin-top: 12px; border-radius: 8px; outline: none; }
    .metrics-row { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 12px; }
    .metric-item { background: #0d1117; border: 1px solid var(--border); border-radius: 6px; padding: 6px 12px; font-size: 12px; }
    .metric-item span { color: var(--text-muted); margin-right: 4px; }
    .metric-item strong { color: var(--accent); }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="title-group">
        <h1>ArboTTS Studio 🎙️ <span class="badge">v3.1 (Commercial-Clean Bilingual & Studio)</span></h1>
        <div class="subtitle">Bilingual Text-to-Speech Indonesia & Inggris • Nina v3.0 & Omar v3.1 Apache-2.0, Multi-Speaker VITS & Voice Cloning</div>
      </div>
    </header>

    <div class="tabs-nav">
      <button id="tabNavStudio" class="tab-btn active" onclick="switchTab('studio')">
        <span>🎭 Studio Karakter Bawaan (7 Persona)</span>
      </button>
      <button id="tabNavClone" class="tab-btn" onclick="switchTab('clone')">
        <span>🎙️ Voice Cloning (Unggah Sampel Suara)</span>
      </button>
    </div>

    <!-- TAB 1: STUDIO KARAKTER BAWAAN -->
    <div id="tabStudio">
      <div style="font-size: 11px; color: var(--text-muted); margin-bottom: 6px; font-weight: 600;">CONTOH KALIMAT (PRESETS)</div>
      <div class="presets" style="margin-bottom: 6px;">
        <span style="font-size: 11px; color: var(--accent); align-self: center; font-weight: 600;">🇮🇩 ID:</span>
        <button class="preset-btn" onclick="setPreset('Halo, selamat pagi, Indonesia. Awali hari Seninmu dengan penuh ceria!', 'id')">🌅 Sapaan Pagi</button>
        <button class="preset-btn" onclick="setPreset('Harga beras medium di pasar tradisional mencapai empat belas ribu rupiah per kilogram hari ini.', 'id')">🌾 Berita Pasar</button>
        <button class="preset-btn" onclick="setPreset('Ibu membeli sate ayam dan tempe bacem di tepi jalan sore hari.', 'id')">🦆 Uji Pepet & Taling</button>
      </div>
      <div class="presets" style="margin-bottom: 14px;">
        <span style="font-size: 11px; color: var(--accent); align-self: center; font-weight: 600;">🇬🇧 EN:</span>
        <button class="preset-btn" onclick="setPreset('Good morning, and welcome to ArboTTS. Have a wonderful and productive day!', 'en')">🇬🇧 English Welcome</button>
        <button class="preset-btn" onclick="setPreset('Breaking news: global tech markets showed positive momentum today following the latest report.', 'en')">🎙️ Broadcast News</button>
        <button class="preset-btn" onclick="setPreset('Certainly! I have scheduled your team meeting for tomorrow morning at nine.', 'en')">🤖 Smart Assistant</button>
        <button class="preset-btn" onclick="setPreset('The old oak tree stood quietly at the edge of the forest, watching generations pass by.', 'en')">📖 Calm Narration</button>
      </div>

      <div class="control-label" style="margin-bottom:6px">PILIH MODEL TIER (UKURAN, LISENSI & KECEPATAN)</div>
      <div class="tier-row" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin-bottom:16px">
        <div class="tier-btn" id="tierNina" data-tier="nina" onclick="setTier('nina')" style="background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">🌺 Nina v3.0 FP32 <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(46,160,67,0.2);color:#3fb950;">Apache-2.0</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Commercial-Clean • Bilingual ID-EN • 60.57 MB</div>
        </div>
        <div class="tier-btn" id="tierOmar" data-tier="omar" onclick="setTier('omar')" style="background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">🎙️ Omar v3.1 FP32 <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(46,160,67,0.2);color:#3fb950;">Apache-2.0</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Commercial-Clean • Bilingual ID-EN • 60.57 MB</div>
        </div>
        <div class="tier-btn" id="tierNinaV2" data-tier="nina-v2" onclick="setTier('nina-v2')" style="background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">🌺 Nina v2.6 FP32 <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(88,166,255,0.2);color:var(--accent);">60.57 MB</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Legacy Female 22.05 kHz (NC)</div>
        </div>
        <div class="tier-btn" id="tierNinaInt8" data-tier="nina-int8" onclick="setTier('nina-int8')" style="background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">🌺 Nina v2.6 INT8 <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(46,160,67,0.2);color:#3fb950;">18.43 MB</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Legacy Compact Female 22.05 kHz (NC)</div>
        </div>
        <div class="tier-btn" id="tierOmarV2" data-tier="omar-v2" onclick="setTier('omar-v2')" style="background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">🎙️ Omar v2.7 FP32 <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(88,166,255,0.2);color:var(--accent);">60.57 MB</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Legacy Male 22.05 kHz (NC)</div>
        </div>
        <div class="tier-btn" id="tierOmarInt8" data-tier="omar-int8" onclick="setTier('omar-int8')" style="background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">🎙️ Omar v2.7 INT8 <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(46,160,67,0.2);color:#3fb950;">18.43 MB</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Legacy Compact Male 22.05 kHz (NC)</div>
        </div>
        <div class="tier-btn active" id="tierStandard" data-tier="standard" onclick="setTier('standard')" style="background:rgba(88,166,255,0.15);border:1px solid var(--accent);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">🚀 Standard Tier <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(88,166,255,0.2);color:var(--accent);">60 MB</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Studio High-Fidelity VITS</div>
        </div>
        <div class="tier-btn" id="tierSmall" data-tier="small" onclick="setTier('small')" style="background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;transition:0.2s;text-align:center;">
          <div style="font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;gap:6px;">⚡ Small Tier <span style="font-size:10px;padding:2px 6px;border-radius:10px;background:rgba(46,160,67,0.2);color:#3fb950;">31 MB</span></div>
          <div style="font-size:11px;color:var(--text-muted);margin-top:2px;">Distilled VITS (Ultra-Low RTF)</div>
        </div>
      </div>

      <textarea id="textInput" placeholder="Ketik kalimat yang ingin diucapkan di sini...">Halo, selamat pagi, Indonesia. Awali hari Seninmu dengan penuh ceria!</textarea>

      <div class="control-grid">
        <div class="control-card">
          <div class="control-label">Pilih Karakter Suara (Speaker)</div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
            <div style="font-size:10px;color:var(--accent);font-weight:700">⭐ PERSONA UTAMA (PRIA - REKOMENDASI):</div>
          </div>
          <div class="speakers-row" style="margin-bottom:10px">
            <div class="speaker-btn active" onclick="setSpeaker('arbo', this)">
              <span class="icon">🎙️</span> Arbo<br><span style="font-size:10px;color:var(--text-muted)">Penyiar (ONNX)</span>
            </div>
            <div class="speaker-btn" onclick="setSpeaker('bimo', this)">
              <span class="icon">📢</span> Bimo<br><span style="font-size:10px;color:var(--text-muted)">Baritone</span>
            </div>
            <div class="speaker-btn" onclick="setSpeaker('dimas', this)">
              <span class="icon">⚡</span> Dimas<br><span style="font-size:10px;color:var(--text-muted)">Kasual</span>
            </div>
            <div class="speaker-btn" onclick="setSpeaker('danu', this)">
              <span class="icon">☕</span> Danu<br><span style="font-size:10px;color:var(--text-muted)">Santun</span>
            </div>
          </div>
          <div style="font-size:10px;color:var(--text-muted);margin-bottom:6px;font-weight:600">👩 PERSONA TAMBAHAN (WANITA):</div>
          <div class="speakers-row" style="grid-template-columns: repeat(3, 1fr)">
            <div class="speaker-btn" onclick="setSpeaker('arba', this)">
              <span class="icon">👩</span> Arba<br><span style="font-size:10px;color:var(--text-muted)">Presenter</span>
            </div>
            <div class="speaker-btn" onclick="setSpeaker('sita', this)">
              <span class="icon">🤖</span> Sita<br><span style="font-size:10px;color:var(--text-muted)">Asisten</span>
            </div>
            <div class="speaker-btn" onclick="setSpeaker('maya', this)">
              <span class="icon">📖</span> Maya<br><span style="font-size:10px;color:var(--text-muted)">Narasi</span>
            </div>
          </div>
        </div>

        <div class="control-card">
          <div class="control-label">
            <span>Tempo Bicara (Speed)</span>
            <span class="slider-val" id="speedVal">0.85x</span>
          </div>
          <div class="slider-row" style="margin-top: 6px;">
            <input type="range" id="speedSlider" min="0.5" max="1.5" step="0.05" value="0.85" oninput="updateSpeed(this.value)">
          </div>

          <div class="control-label" style="margin-top: 14px;">Bahasa (Language)</div>
          <div class="lang-row">
            <div class="lang-btn active" id="langId" onclick="setLang('id')">🇮🇩 Indonesia</div>
            <div class="lang-btn" id="langEn" onclick="setLang('en')">🇬🇧 English</div>
          </div>
        </div>
      </div>

      <button id="genBtn" class="action-btn" onclick="generateSpeech()">
        <span>⚡ Sintesis Suara (Generate Speech)</span>
      </button>
    </div>

    <!-- TAB 2: VOICE CLONING (UNGGAH SUARA SENDIRI) -->
    <div id="tabClone" style="display:none;">
      <div class="clone-box">
        <div style="font-size:13px;font-weight:700;color:var(--accent);margin-bottom:6px;display:flex;align-items:center;gap:6px;">
          <span>🎙️ UNGGAH AUDIO REFERENSI & KLONING SUARA ANDA</span>
        </div>
        <div style="font-size:12px;color:var(--text-muted);margin-bottom:16px;line-height:1.5;">
          Unggah rekaman suara Anda sendiri (.wav, .mp3, .m4a) minimal 5–15 detik. Sistem mengekstrak karakter timbre suara secara in-context. <strong>Privasi terjamin:</strong> Berkas audio diproses sementara di memori lokal komputer dan langsung dihapus dari disk setelah sintesis selesai.
        </div>

        <div style="margin-bottom:14px;">
          <label style="font-size:11px;font-weight:600;color:var(--text-muted);text-transform:uppercase;display:block;margin-bottom:6px;">
            1. Pilih Berkas Rekaman Audio Anda (WAV / MP3 / M4A):
          </label>
          <div class="file-dropzone" onclick="document.getElementById('cloneFileInput').click()">
            <span style="font-size:24px;display:block;margin-bottom:6px;">📁</span>
            <span id="cloneFileName" style="font-size:13px;font-weight:600;color:var(--text);">Klik untuk memilih berkas suara dari komputer...</span>
            <span style="font-size:11px;color:var(--text-muted);display:block;margin-top:4px;">Format yang didukung: .wav, .mp3, .m4a, .ogg</span>
            <input type="file" id="cloneFileInput" accept="audio/*" style="display:none;" onchange="handleFileSelected(this)">
          </div>
        </div>

        <div style="margin-bottom:14px;">
          <label style="font-size:11px;font-weight:600;color:var(--text-muted);text-transform:uppercase;display:block;margin-bottom:6px;">
            2. Teks yang Dibaca pada Rekaman Audio Anda (Opsional / Bila Ada):
          </label>
          <input type="text" id="cloneRefTextInput" placeholder="Contoh: Halo ini rekaman contoh suara saya... (bisa dikosongkan)" style="width:100%;padding:10px 12px;background:#0d1117;border:1px solid var(--border);border-radius:6px;color:var(--text);font-size:13px;">
          <div style="font-size:10px;color:var(--text-muted);margin-top:4px;">Menyertakan teks referensi membantu model mencocokkan fonem dengan lebih presisi.</div>
        </div>

        <div style="margin-bottom:14px;">
          <label style="font-size:11px;font-weight:600;color:var(--text-muted);text-transform:uppercase;display:block;margin-bottom:6px;">
            PILIH BASE ENGINE TIER (UKURAN & LATENSI):
          </label>
          <div style="display:flex;gap:10px;">
            <div id="cloneTierStd" onclick="setCloneTier('standard')" style="flex:1;background:rgba(88,166,255,0.15);border:1px solid var(--accent);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;text-align:center;">
              <div style="font-weight:700;font-size:12px;">🚀 Standard Tier (60 MB)</div>
              <div style="font-size:10px;color:var(--text-muted);margin-top:2px;">Studio High-Fidelity</div>
            </div>
            <div id="cloneTierSml" onclick="setCloneTier('small')" style="flex:1;background:var(--chip-bg);border:1px solid var(--border);color:var(--text);padding:10px;border-radius:8px;cursor:pointer;text-align:center;">
              <div style="font-weight:700;font-size:12px;">⚡ Small Tier (31 MB)</div>
              <div style="font-size:10px;color:var(--text-muted);margin-top:2px;">Ultra-Ringan & Cepat (Optimal VPS)</div>
            </div>
          </div>
        </div>
        <div style="margin-bottom:16px;">
          <label style="font-size:11px;font-weight:600;color:var(--text-muted);text-transform:uppercase;display:block;margin-bottom:6px;">
            3. Kalimat Baru yang Ingin Diucapkan Suara Kloning:
          </label>
          <textarea id="cloneTargetInput" style="height:90px;margin-bottom:0;" placeholder="Ketik kalimat apapun yang ingin disuarakan...">Halo, ini adalah contoh suara saya sendiri hasil uji coba kloning kecerdasan buatan. Bagaimana menurutmu, apakah intonasinya sudah terdengar mirip?</textarea>
        </div>

        <button id="cloneGenBtn" class="action-btn" onclick="generateCloneSpeech()" style="background:#1f6feb;">
          <span>🎙️ Mulai Kloning & Sintesis Suara</span>
        </button>
      </div>
    </div>

    <!-- AUDIO OUTPUT SECTION -->
    <div id="outputSection" class="output-section" style="display:none;">
      <div class="control-label">Hasil Audio Sintesis</div>
      <audio id="audioPlayer" class="audio-player" controls autoplay></audio>
      <div class="metrics-row">
        <div class="metric-item"><span>Mode / Model:</span><strong id="metricTier">-</strong></div>
        <div class="metric-item"><span>Latensi Proses:</span><strong id="metricLatency">-</strong></div>
        <div class="metric-item"><span>Durasi Audio:</span><strong id="metricDuration">-</strong></div>
        <div class="metric-item"><span>Real-Time Factor:</span><strong id="metricRTF">-</strong></div>
        <div class="metric-item"><span>Karakter:</span><strong id="metricSpeaker">-</strong></div>
      </div>
    </div>
  </div>

  <script>
        let currentCloneTier = 'standard';

    function setCloneTier(tier) {
      currentCloneTier = tier;
      const isStd = tier === 'standard';
      const stdEl = document.getElementById('cloneTierStd');
      const smlEl = document.getElementById('cloneTierSml');
      if (stdEl && smlEl) {
        stdEl.style.borderColor = isStd ? 'var(--accent)' : 'var(--border)';
        stdEl.style.background = isStd ? 'rgba(88, 166, 255, 0.15)' : 'var(--chip-bg)';
        smlEl.style.borderColor = !isStd ? '#3fb950' : 'var(--border)';
        smlEl.style.background = !isStd ? 'rgba(63, 185, 80, 0.15)' : 'var(--chip-bg)';
      }
    }
    let activeTab = 'studio';
    let currentTier = 'standard';
    let currentSpeaker = 'arbo';
    let currentLang = 'id';
    let currentSpeed = 0.85;

    function switchTab(tab) {
      activeTab = tab;
      const isStudio = tab === 'studio';
      document.getElementById('tabNavStudio').classList.toggle('active', isStudio);
      document.getElementById('tabNavClone').classList.toggle('active', !isStudio);
      document.getElementById('tabStudio').style.display = isStudio ? 'block' : 'none';
      document.getElementById('tabClone').style.display = isStudio ? 'none' : 'block';
    }

    function handleFileSelected(input) {
      if (input.files && input.files[0]) {
        const file = input.files[0];
        document.getElementById('cloneFileName').innerHTML = `✅ Terpilih: <strong>${file.name}</strong> (${(file.size / 1024).toFixed(1)} KB)`;
      }
    }

    const NATIVE_22K_TIERS = new Set(['nina', 'nina-v3', 'nina-v2', 'nina-int8', 'omar', 'omar-v3', 'omar-v2', 'omar-int8']);

    function setTier(tier) {
      currentTier = tier;
      document.querySelectorAll('.tier-btn').forEach(el => {
        const isActive = el.dataset.tier === tier;
        el.classList.toggle('active', isActive);
        if (isActive) {
          const isCompact = tier.endsWith('-int8') || tier === 'small';
          el.style.borderColor = isCompact ? '#3fb950' : 'var(--accent)';
          el.style.background = isCompact ? 'rgba(46, 160, 67, 0.15)' : 'rgba(88, 166, 255, 0.15)';
        } else {
          el.style.borderColor = 'var(--border)';
          el.style.background = 'var(--chip-bg)';
        }
      });
      const defaultSpeed = NATIVE_22K_TIERS.has(tier) ? 1.0 : 0.85;
      const slider = document.getElementById('speedSlider');
      if (slider) {
        slider.value = defaultSpeed.toFixed(2);
      }
      updateSpeed(defaultSpeed);
    }

    function setPreset(text, lang = 'id') {
      document.getElementById('textInput').value = text;
      setLang(lang);
    }

    function setSpeaker(name, el) {
      currentSpeaker = name;
      document.querySelectorAll('.speaker-btn').forEach(b => b.classList.remove('active'));
      el.classList.add('active');
    }

    function updateSpeed(val) {
      currentSpeed = parseFloat(val);
      document.getElementById('speedVal').textContent = currentSpeed.toFixed(2) + 'x';
    }

    function setLang(lang) {
      currentLang = lang;
      document.getElementById('langId').classList.toggle('active', lang === 'id');
      document.getElementById('langEn').classList.toggle('active', lang === 'en');
    }

    // Ctrl+Enter / Cmd+Enter to generate
    document.getElementById('textInput').addEventListener('keydown', (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        generateSpeech();
      }
    });

    async function generateSpeech() {
      const text = document.getElementById('textInput').value.trim();
      if (!text) return;

      const btn = document.getElementById('genBtn');
      btn.disabled = true;
      btn.innerHTML = '<span>⏳ Memproses di CPU...</span>';

      const t0 = performance.now();
      try {
        const res = await fetch('/v1/audio/speech', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            input: text,
            voice: currentSpeaker,
            lang: currentLang,
            speed: currentSpeed,
            tier: currentTier,
            response_format: 'wav'
          })
        });

        if (!res.ok) throw new Error('Sintesis gagal');

        const tierHeader = res.headers.get('X-Tier');
        const latencyHeader = res.headers.get('X-Latency-Ms');
        const durHeader = res.headers.get('X-Duration-Sec');
        const rtfHeader = res.headers.get('X-RTF');

        const blob = await res.blob();
        const url = URL.createObjectURL(blob);
        const player = document.getElementById('audioPlayer');
        player.src = url;

        document.getElementById('outputSection').style.display = 'block';
        document.getElementById('metricTier').textContent = tierHeader ? tierHeader : currentTier.toUpperCase();
        document.getElementById('metricLatency').textContent = latencyHeader ? `${parseFloat(latencyHeader).toFixed(0)} ms` : `${(performance.now() - t0).toFixed(0)} ms`;
        document.getElementById('metricDuration').textContent = durHeader ? `${parseFloat(durHeader).toFixed(2)} s` : '-';
        document.getElementById('metricRTF').textContent = rtfHeader ? `${parseFloat(rtfHeader).toFixed(3)}x` : '-';
        document.getElementById('metricSpeaker').textContent = currentSpeaker.toUpperCase();
      } catch (err) {
        alert('Gagal menghasilkan suara: ' + err.message);
      } finally {
        btn.disabled = false;
        btn.innerHTML = '<span>⚡ Sintesis Suara (Generate Speech)</span>';
      }
    }

    async function generateCloneSpeech() {
      const fileInput = document.getElementById('cloneFileInput');
      if (!fileInput.files || !fileInput.files[0]) {
        alert('Silakan pilih berkas audio rekaman referensi terlebih dahulu.');
        return;
      }

      const targetText = document.getElementById('cloneTargetInput').value.trim();
      if (!targetText) {
        alert('Silakan isi kalimat yang ingin disuarakan.');
        return;
      }

      const refText = document.getElementById('cloneRefTextInput').value.trim();
      const btn = document.getElementById('cloneGenBtn');
      btn.disabled = true;
      btn.innerHTML = '<span>⏳ Mengkloning & Sintesis di Model... (Mohon tunggu)</span>';

      const formData = new FormData();
      formData.append('file', fileInput.files[0]);
      formData.append('text', targetText);
      formData.append('tier', currentCloneTier);
      if (refText) {
        formData.append('ref_text', refText);
      }

      const t0 = performance.now();
      try {
        const res = await fetch('/v1/audio/clone', {
          method: 'POST',
          body: formData,
        });

        if (!res.ok) {
          const errData = await res.json().catch(() => ({}));
          throw new Error(errData.detail || 'Proses kloning gagal');
        }

        const latencyHeader = res.headers.get('X-Latency-Ms');
        const durHeader = res.headers.get('X-Duration-Sec');

        const blob = await res.blob();
        const url = URL.createObjectURL(blob);
        const player = document.getElementById('audioPlayer');
        player.src = url;

        document.getElementById('outputSection').style.display = 'block';
        const tierHeader = res.headers.get('X-Tier');
        const rtfHeader = res.headers.get('X-RTF');
        document.getElementById('metricTier').textContent = tierHeader || `CLONE (${currentCloneTier.toUpperCase()})`;
        document.getElementById('metricLatency').textContent = latencyHeader ? `${parseFloat(latencyHeader).toFixed(0)} ms` : `${(performance.now() - t0).toFixed(0)} ms`;
        document.getElementById('metricDuration').textContent = durHeader ? `${parseFloat(durHeader).toFixed(2)} s` : '-';
        document.getElementById('metricRTF').textContent = rtfHeader ? `${rtfHeader}x` : 'Real-Time';
        document.getElementById('metricSpeaker').textContent = 'USER CLONE';
      } catch (err) {
        alert('Gagal mengkloning suara: ' + err.message);
      } finally {
        btn.disabled = false;
        btn.innerHTML = '<span>🎙️ Mulai Kloning & Sintesis Suara</span>';
      }
    }
  </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    """Serve ArboTTS Studio Web UI."""
    return HTMLResponse(content=WEB_UI_HTML)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": "3.1.0"}


@app.get("/v1/speakers")
def list_speakers() -> dict[str, Any]:
    engine = get_engine("standard")
    return engine.profiles.get("speakers", {})


@app.get("/v1/tiers")
def list_tiers() -> dict[str, Any]:
    tiers_path = REPO_ROOT / "configs" / "tiers.json"
    if tiers_path.exists():
        with open(tiers_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"tiers": {}}


@app.post("/v1/audio/speech")
def create_speech(req: OpenAISpeechRequest) -> Response:
    """OpenAI-compatible Text-to-Speech endpoint."""
    normalized_tier = req.tier.lower().strip()
    resolved_speed = (
        req.speed
        if req.speed is not None
        else (1.0 if normalized_tier in _NATIVE_22K_TIERS else 0.85)
    )
    engine = get_engine(normalized_tier)
    t0 = time.perf_counter()

    audio, synth_latency_ms = engine.synthesize(
        text=req.input,
        lang=req.lang,
        speaker=req.voice,
        speed=resolved_speed,
    )
    total_time_ms = (time.perf_counter() - t0) * 1000
    duration_sec = len(audio) / engine.sampling_rate
    rtf = (total_time_ms / 1000.0) / max(duration_sec, 1e-4)

    buf = io.BytesIO()
    sf.write(buf, audio, engine.sampling_rate, format="WAV", subtype="PCM_16")
    buf.seek(0)

    headers = {
        "Content-Type": "audio/wav",
        "Content-Disposition": f'inline; filename="{req.voice}_speech.wav"',
        "X-Tier": req.tier.upper(),
        "X-Latency-Ms": f"{total_time_ms:.1f}",
        "X-Duration-Sec": f"{duration_sec:.2f}",
        "X-RTF": f"{rtf:.4f}",
    }
    return Response(content=buf.getvalue(), media_type="audio/wav", headers=headers)


@app.post("/v1/audio/clone")
async def clone_voice_speech(
    file: UploadFile = File(..., description="Reference audio file (.wav, .mp3, .m4a)"),
    text: str = Form(..., description="Target sentence to synthesize"),
    ref_text: str | None = Form(None, description="Optional transcription of the reference audio"),
    tier: str = Form("standard", description="Model tier for base synthesis: standard or small"),
) -> Response:
    """Zero-shot in-context Voice Cloning endpoint."""
    orig_name = file.filename or "reference.wav"
    suffix = Path(orig_name).suffix.lower()
    if not suffix or suffix not in {".wav", ".mp3", ".m4a", ".flac", ".ogg"}:
        suffix = ".wav"

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp_path = Path(tmp.name)
        content = await file.read()
        tmp.write(content)

    try:
        t0 = time.perf_counter()
        selected_tier = tier.lower().strip() if tier else "standard"
        if selected_tier not in {"standard", "small"}:
            selected_tier = "standard"
        engine = get_engine(selected_tier)
        converter = get_converter()
        base_se = get_base_se()

        # 1. Synthesize base speech using fast Indonesian ONNX model
        base_audio, tts_ms = engine.synthesize(text=text, lang="id", speaker="arbo", speed=0.9)

        # 2. Extract speaker embedding from uploaded reference audio
        target_se = converter.extract_se(str(tmp_path))

        # 3. Convert timbre to user target voice
        converted_audio, vc_sec = converter.convert(base_audio, target_se=target_se, source_se=base_se, tau=0.3)

        total_time_ms = (time.perf_counter() - t0) * 1000
        duration_sec = len(converted_audio) / converter.sampling_rate

        max_val = float(np.abs(converted_audio).max())
        if max_val > 0.01:
            converted_audio = converted_audio / max_val * 0.95

        buf = io.BytesIO()
        sf.write(buf, converted_audio, converter.sampling_rate, format="WAV", subtype="PCM_16")
        buf.seek(0)

        rtf = (total_time_ms / 1000.0) / max(duration_sec, 1e-4)
        headers = {
            "Content-Type": "audio/wav",
            "Content-Disposition": 'inline; filename="cloned_speech.wav"',
            "X-Tier": f"{selected_tier.upper()} + VC",
            "X-Latency-Ms": f"{total_time_ms:.1f}",
            "X-Duration-Sec": f"{duration_sec:.2f}",
            "X-RTF": f"{rtf:.3f}",
        }
        return Response(content=buf.getvalue(), media_type="audio/wav", headers=headers)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Kloning suara gagal: {exc}")
    finally:
        tmp_path.unlink(missing_ok=True)



@app.get("/v1/audition/list")
def list_audition_files() -> list[dict[str, Any]]:
    """List pre-rendered cloned voice audition files."""
    audition_dir = REPO_ROOT / "audition_clone"
    files = []
    if audition_dir.exists():
        for p in sorted(audition_dir.glob("*.wav")):
            files.append({
                "name": p.name,
                "url": f"/audition/{p.name}",
                "size_kb": round(p.stat().st_size / 1024, 1),
            })
    return files

def main() -> None:
    parser = argparse.ArgumentParser(description="Start ArboTTS Web UI & REST API server.")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Host interface (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on (default: 8000)")
    parser.add_argument("--model", type=str, default=None, help="Custom ONNX model path")
    parser.add_argument("--config", type=str, default=None, help="Custom config json path")

    args = parser.parse_args()

    # Preload default standard engine and small engine if available
    _ENGINES["standard"] = ArboTTS(model_path=args.model, config_path=args.config, tier="standard")
    try:
        _ENGINES["small"] = ArboTTS(tier="small")
    except Exception as e:
        print(f"[Warning] Small tier engine preload skipped: {e}")

    print(f"\n=======================================================")
    print(f"🎙️  ArboTTS Studio (v3.1) running at: http://{args.host}:{args.port}")
    print(f"📡 OpenAI-compatible endpoint: POST http://{args.host}:{args.port}/v1/audio/speech")
    print(f"🧬 Voice Cloning endpoint: POST http://{args.host}:{args.port}/v1/audio/clone")
    print(f"   Tiers available: Nina v3.0 & Omar v3.1 FP32 (60.57 MB, Apache-2.0), Legacy Nina v2.6 / Omar v2.7, Standard (60 MB), Small (31 MB)")
    print(f"=======================================================\n")
    uvicorn.run(app, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
