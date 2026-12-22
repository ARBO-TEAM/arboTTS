# ArboTTS (v3.0) 🎙️🇮🇩🇬🇧

**English** | [Bahasa Indonesia](README-ID.md)

[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![Nina v3.0 Weights: Apache-2.0](https://img.shields.io/badge/Nina%20v3.0%20Weights-Apache--2.0%20(Commercial--Clean)-brightgreen.svg)](MODEL_CARD.md)
[![Live Demo: GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20(WASM)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)
[![MCU Size: 1.55 MB](https://img.shields.io/badge/MCU%20Size-1.55%20MB%20INT8-brightgreen.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Nano Size: 8.6 MB](https://img.shields.io/badge/Nano%20Size-8.62%20MB-orange.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Inference: CPU](https://img.shields.io/badge/Inference-Pure%20CPU%20(RTF%200.025x)-purple.svg)](#-model-specifications--parameter-breakdown)

> 🌐 **Try it Live (100% Client-Side WebAssembly)**: Experience instant Indonesian TTS in your browser with zero server cost at **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)** (Source: [arbotts-demo](https://github.com/ARBO-TEAM/arbotts-demo)). No backend, no API keys, and complete privacy!

**ArboTTS** is an ultra-lightweight, production-grade bilingual (**Indonesian & English**) Text-to-Speech (TTS) engine powered by **VITS**, **Kokoro**, distilled **Paradee-8M**, and embedded **Piperlite C99 INT8** architectures, optimized for standalone CPU and microcontroller inference.

With **version 3.0**, ArboTTS publishes the **Commercial-Clean Bilingual Nina 22.05 kHz tier (`v3.0.0`, Apache-2.0)** in **FP32 (60.57 MB / 63,516,051 bytes, FP32 only)** — trained from a 100% Public Domain / CC0 base checkpoint (`en/en_US/ljspeech/medium/lj-med_1000.ckpt`) on 3,426 dual-filtered bilingual Indonesian and ID-EN code-switching clips (3.863 hours, mean UTMOS `4.0042`, Apache-2.0). Nina `v3.0.0` reaches `val_mos 3.8400` (`val_mel 0.4117`) and scores **mean UTMOS `4.0728`** on the held-out 5-sentence ID-EN code-switching benchmark (up from `3.4853` in `v2.7.2`) at **`112–155 ms`** CPU latency. Commercial-clean **Omar `v3.0`** is currently in training; legacy **Omar `v2.7.0`** (`omar` / `omar-int8`) and legacy **Nina `v2.6.0`** (`nina-v2` / `nina-int8`) remain available under `CC BY-NC-SA 4.0` (Non-Commercial). See [MODEL_CARD.md](MODEL_CARD.md) and [SHA256SUMS.txt](SHA256SUMS.txt) for full weight provenance and checksums. Alongside Nina and Omar, ArboTTS includes the **Bilingual MCU INT8 tier (~1.55 MB, 22.05 kHz)** with zero PSRAM requirements on ESP32-S3, the **Nano Paradee-8M INT8 tier (8.62 MB, 24 kHz)** for browser WASM and edge devices, **Kokoro ONNX 24 kHz tier** with native Indonesian voice packs (`id_arbo`, `id_arba`), **Zero-Shot Voice Cloning on CPU**, **High-Definition Multi-Persona Studio Synthesis**, an interactive browser-based **Web UI Studio**, and an **OpenAI-compatible REST API**.

Engineered for resource-constrained environments, ArboTTS runs smoothly on standard laptops, mini PCs, edge devices, and server instances without requiring a GPU.

---

## 🎭 Studio Voice Personas

ArboTTS v2.0 includes 7 professionally calibrated voice personas, categorized into **Primary Male Personas** (recommended for native acoustic resonance and cadence) and **Additional Female Personas**:

### ⭐ Primary Male Personas (Recommended)
| Persona | Gender | Voice Role & Tone | Best Used For | CLI Option |
| :--- | :--- | :--- | :--- | :--- |
| **Arbo** | 👨 Male | **Formal Broadcast Announcer**<br>Authoritative, crisp plosive consonants, deep resonance | News anchors, official announcements, formal keynotes | `-sp arbo` *(default)* |
| **Bimo** | 👨 Male | **Deep Baritone & Authority**<br>Rich chest resonance, heavy weight, mature timbre | Documentaries, corporate voiceovers, trailers | `-sp bimo` |
| **Dimas** | 👨 Male | **Young & Energetic Casual**<br>Friendly conversational tempo, crisp consonant articulation | Virtual assistants, podcasts, modern explainers | `-sp dimas` |
| **Danu** | 👨 Male | **Calm Storyteller & Narrator**<br>Velvety warmth, gentle pacing, polite cadence | Audiobooks, meditation, bedtime stories, documentaries | `-sp danu` |

### 👩 Additional Female Personas
| Persona | Gender | Voice Role & Tone | Best Used For | CLI Option |
| :--- | :--- | :--- | :--- | :--- |
| **Arba** | 👩 Female | **Professional News Presenter**<br>Articulate, clear, polite, warm mid-range articulation | News broadcasts, corporate explainers, reporting | `-sp arba` |
| **Sita** | 👩 Female | **Smart Interactive Assistant**<br>Bright, cheerful, engaging conversational tempo | Virtual assistants, customer care, interactive bots | `-sp sita` |
| **Maya** | 👩 Female | **Calm Storyteller & Narration**<br>Gentle, relaxed, velvety warmth with soft cadence | Audiobooks, meditation, bedtime stories, documentaries | `-sp maya` |

---

## ⚡ Architectural Tiers (Model Compression)

ArboTTS provides tiered models to balance acoustic fidelity against memory footprint and compute latency:

| Tier | Model File | Size (ONNX/C99) | Parameters | Architecture Config & License | Mean CPU Latency / RTF | Target Platform |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 🌺 **Nina v3.0 22.05 kHz (FP32)** *(`nina` / `nina-v3`, Apache-2.0)* | `arbotts_v3_nina_fp32.onnx` | **60.57 MB** | **23.66 M** | **Commercial-Clean** Bilingual ID-EN VITS (22.05 kHz, **FP32 only**, `val_mos 3.8400`, CS5 UTMOS `4.0728`, **Apache-2.0**) | **112–155 ms** (CPU FP32) | Commercial apps, bilingual ID-EN voiceover, desktop, server |
| 🎙️ **Omar 22.05 kHz (FP32)** *(v2.7, CC BY-NC-SA 4.0)* | `arbotts_v2_omar_fp32.onnx` | **60.57 MB** | **23.66 M** | Native Indonesian Male VITS (22.05 kHz, FP32, `val_mos 3.0345`, public sample UTMOS mean `3.08` / peak `3.43`, Non-Commercial; Omar v3.0 in training) | ~100–140 ms (0.025x RTF) | Non-commercial Indonesian male voiceover, desktop, server |
| 🎙️ **Omar 22.05 kHz (INT8)** *(v2.7, CC BY-NC-SA 4.0)* | `arbotts_v2_omar_int8.onnx` | **18.43 MB** | **23.66 M** | Native Indonesian Male VITS (22.05 kHz, INT8 Quantized, public sample UTMOS mean `2.79` / peak `3.12`, Non-Commercial) | ~60–90 ms (0.015x RTF) | Compact non-commercial CPU deployment, edge servers |
| 🌺 **Nina Legacy 22.05 kHz (FP32)** *(`nina-v2`, v2.6, CC BY-NC-SA 4.0)* | `arbotts_v2_nina_fp32.onnx` | **60.57 MB** | **23.66 M** | Legacy Indonesian Female VITS (22.05 kHz, FP32, `val_mos 3.4751`, 5-clip VO UTMOS `3.14`, Non-Commercial) | ~100–140 ms (0.025x RTF) | Legacy non-commercial compatibility |
| 🌺 **Nina Legacy 22.05 kHz (INT8)** *(`nina-int8`, v2.6, CC BY-NC-SA 4.0)* | `arbotts_v2_nina_int8.onnx` | **18.43 MB** | **23.66 M** | Legacy Indonesian Female VITS (22.05 kHz, INT8 Quantized, `val_mos 3.4751`, 5-clip VO UTMOS `2.94`, Non-Commercial) | ~60–90 ms (0.015x RTF) | Legacy compact non-commercial CPU deployment |
| ⚡ **MCU / Bilingual** *(v2.5)* | `mcu_bilingual_arbo_kokoro_745k_q8.bin` | **1.55 MB** | **1.56 M** | Distilled Kokoro + Arbo Student + Piperlite iSTFT (22.05 kHz, C99 INT8) | ~30–45 ms (0.015x RTF) | Microcontrollers (ESP32-S3 zero PSRAM), IoT, embedded edge |
| 🪶 **Nano / Paradee** *(v2.4)* | `arbo_paradee_8m.onnx` | **8.62 MB** | **8.08 M** | Distilled Albert + iSTFTNet (24 kHz, INT8 Quantized) | ~40–50 ms (0.04x RTF, 24x realtime) | Ultra-compact, IoT, edge devices, zero-dep standalone |
| 🌸 **Kokoro ONNX** *(v2.3)* | `model_quantized.onnx` | **~88 MB** | **82 M** | StyleTTS 2 + iSTFTNet (24 kHz, INT8 Quantized) | ~400 ms (0.05x RTF) | Studio 24 kHz, native Indonesian cadence & zero-shot cloning |
| 🎙️ **Studio Clone** | `Qwen3-SpeechLM` | **~550 MB** | **1.7 B (1.58-bit)** | Autoregressive Neural Codec Speech LM | Sub-second (RTX GPU) / ~1.0x RTF | True zero-shot voice cloning (timbre + prosody) |
| 🚀 **Standard** *(Default)* | `arbotts_v1.onnx` | **60.57 MB** | **23.66 M** | Hidden 192, Filter 768, 6 Layers, ResBlock1 | ~100–140 ms (0.025x RTF) | Studio production, desktop, server |
| ⚡ **Small** | `arbotts_small.onnx` | **31.29 MB** | **8.39 M** | Hidden 128, Filter 512, 4 Layers, ResBlock2 | ~45–65 ms (0.012x RTF) | Fast chatbots, edge apps, lightweight servers |
| 🪶 **Tiny** *(Roadmap)* | `arbotts_tiny.onnx` | *~12.8 MB* | *~3.65 M* | Hidden 96, Filter 256, 3 Layers, ResBlock2 | ~20–30 ms (0.006x RTF) | Raspberry Pi, IoT, wearables, mobile devices |

---

## 🎧 Audio Samples (Listen Directly)

You can listen to generated speech samples directly in your browser:

| Language | Context | Text Transcripts | Audio Player & Links |
| :--- | :--- | :--- | :--- |
| 🇮🇩🇬🇧 **ID-EN** | **Nina v3.0 FP32 (Bilingual Code-Switching, Apache-2.0)** | *"Halo tim, kita meeting sore ini untuk bahas release ke production. Tolong review commit-nya sebelum merge ke branch utama, oke?"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_bilingual_demo.wav"></audio><br>[🔊 Play WAV](examples/audio/id_nina_v3_bilingual_demo.wav) |
| 🇮🇩 **ID** | **Nina v3.0 FP32 (Greeting, Apache-2.0)** | *"Selamat pagi Indonesia. ArboTTS versi tiga kini hadir dengan suara Nina bilingual dua puluh dua kilohertz yang jernih, alami, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_greeting.wav"></audio><br>[🔊 Play WAV](examples/audio/id_nina_v3_greeting.wav) |
| 🇮🇩 **ID** | **Omar 22.05 kHz FP32 (Greeting)** | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Omar dua puluh dua kilohertz yang tegas, jernih, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_greeting.wav"></audio><br>[🔊 Play WAV](examples/audio/id_omar_22k_fp32_greeting.wav) |
| 🇮🇩 **ID** | **Omar 22.05 kHz FP32 (Public News)** | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_news.wav"></audio><br>[🔊 Play WAV](examples/audio/id_omar_22k_fp32_news.wav) |
| 🇮🇩 **ID** | **Omar 22.05 kHz INT8 (Compact 18.43 MB)** | *"Satu sistem suara yang konsisten dari perangkat ringan hingga layanan server. Lebih jernih, hemat memori, dan siap dikembangkan kapan saja."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_int8_summary.wav"></audio><br>[🔊 Play WAV](examples/audio/id_omar_22k_int8_summary.wav) |
| 🇮🇩 **ID** | **Nina 22.05 kHz FP32 (Greeting)** | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Nina dua puluh dua kilohertz yang jernih, ringan, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_22k_fp32_greeting.wav"></audio><br>[🔊 Play WAV](examples/audio/id_nina_22k_fp32_greeting.wav) |
| 🇮🇩 **ID** | **Nina 22.05 kHz FP32 (Public News)** | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_22k_fp32_news.wav"></audio><br>[🔊 Play WAV](examples/audio/id_nina_22k_fp32_news.wav) |
| 🇮🇩 **ID** | **Nina 22.05 kHz INT8 (Compact 18.43 MB)** | *"Satu sistem suara yang konsisten dari perangkat ringan hingga layanan server. Lebih jernih, hemat memori, dan siap dikembangkan kapan saja."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_22k_int8_summary.wav"></audio><br>[🔊 Play WAV](examples/audio/id_nina_22k_int8_summary.wav) |
| 🇮🇩 **ID** | **Morning Greeting (Broadcast Announcer)** | *"Halo, selamat pagi, Indonesia. Awali hari Seninmu dengan penuh ceria!"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_halo_pagi.wav"></audio><br>[🔊 Play WAV](examples/audio/id_halo_pagi.wav) |
| 🇮🇩 **ID** | **Formal News Broadcast** | *"Harga beras medium di pasar tradisional mencapai empat belas ribu rupiah per kilogram hari ini."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_berita_pasar.wav"></audio><br>[🔊 Play WAV](examples/audio/id_berita_pasar.wav) |
| 🇬🇧 **EN** | **English Greeting** | *"Good morning, and welcome to ArboTTS. Have a wonderful and productive day!"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/en_good_morning.wav"></audio><br>[🔊 Play WAV](examples/audio/en_good_morning.wav) |
| 🇬🇧 **EN** | **Technical Explainer** | *"ArboTTS is an ultra lightweight text to speech model running entirely on CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/en_lightweight.wav"></audio><br>[🔊 Play WAV](examples/audio/en_lightweight.wav) |

---

## ✨ Key Features

- 🎭 **Studio Multi-Persona Support (v2.0)**: Switch seamlessly between 7 calibrated personas (**Arbo**, **Bimo**, **Dimas**, **Danu**, **Arba**, **Sita**, **Maya**) covering formal broadcast, deep baritone, casual, interactive assistant, and warm narration.
- 🧬 **Zero-Shot Voice Cloning on CPU (v2.1)**: Instant timbre transfer allowing cloning of user voices from a short reference audio clip (< 10 seconds) with ToneColorConverter, supporting both Standard (60 MB) and Small (31 MB) base synthesis tiers in real-time.
- 🌐 **Interactive Web UI Studio & REST API**: Full browser studio at `http://localhost:8000` with dedicated Voice Cloning tab and drop-in OpenAI-compatible `/v1/audio/speech` streaming endpoint.
- ⚡ **Blazing Fast on CPU (RTF 0.025x)**: Generates 5.0 seconds of speech in just **~120–140 ms** on consumer laptop CPUs (>35x faster than real-time).
- 🪶 **Ultra-Compact Model (~60 MB)**: Total parameter count of only **23.66 million** (standalone ONNX file size **60.57 MB**). Extremely low memory footprint (< 150 MB RAM).
- 🇮🇩🇬🇧 **Bilingual Support (ID + EN)**: Native Indonesian announcer cadence with clear English multilingual synthesis.
- 🎙️ **Authoritative Broadcast Timbre**: Warm, clear male announcer voice tuned for natural prosody, cadence, and syllable rhythm.
- 📦 **Zero-Config Auto Downloader**: Automatically downloads model weights from GitHub Releases on first invocation to a local cache directory (`~/.cache/arbotts/`).
- 🛡️ **PyTorch-Free Production Inference**: Runtime dependencies are strictly minimal (`onnxruntime`, `numpy`, `soundfile`).
- 🔒 **TOS & Licensing Safe**: Synthesized via transformed acoustic weight adaptation (-2.0 semitone morphing + vocoder distillation), free of third-party cloning or re-hosting liabilities.

---

## 📊 Model Specifications & Parameter Breakdown

| Architectural Component | Parameter Count | Percentage | Function |
| :--- | :--- | :--- | :--- |
| **Normalizing Flow (`flow`)** | 8,076,144 (8.08 M) | 34.1% | Transforms latent phoneme representations to mel-spectrogram space |
| **Text Encoder (`enc_p`)** | 6,341,760 (6.34 M) | 26.8% | Text processing and multilingual phoneme representation |
| **HiFi-GAN Vocoder (`dec`)** | 1,664,768 (1.66 M) | 7.0% | High-fidelity waveform synthesis (ResBlock2) |
| **Duration Predictor (`dp`)** | 1,317,168 (1.32 M) | 5.6% | Syllable rhythm and phoneme duration modeling |
| **Total Model Parameters** | **23,663,792 (23.66 M)** | **100%** | **End-to-End Standalone VITS Architecture** |

### Acoustic & Performance Metrics
- **Model Format**: Standalone ONNX (Opset 15)
- **File Size**: `63,516,051 bytes` (~60.57 MB)
- **Sampling Rate**: `22,050 Hz` (16-bit PCM Mono)
- **Peak RAM Usage**: `< 150 MB`
- **Mean CPU Latency**: `~100–140 ms` per sentence (RTF 0.025x)

---

## 🚀 Installation

### 1. From Source
```bash
git clone https://github.com/ARBO-TEAM/arboTTS.git
cd arboTTS
pip install -e .
```

### 2. System Requirements
ArboTTS uses `espeak-ng` for multilingual phonemization. Ensure `espeakng-loader` or `espeak-ng` is available:
```bash
pip install espeakng-loader phonemizer
```

---

## 💻 Quickstart

### Python API
Synthesize natural speech in Indonesian or English with just a few lines:

```python
from arbotts import ArboTTS

# Initialize synthesizer (Standard tier by default, or specify tier="omar" / "omar-int8" / "nina" / "nina-int8" / "small")
tts_standard = ArboTTS(tier="standard")  # 60.57 MB - Full Fidelity
tts_small = ArboTTS(tier="small")        # 31.29 MB - Ultra-Fast Distilled

# 🎙️ Omar 22.05 kHz Tier (v2.7): Native Indonesian Male Voice (FP32 60.57 MB / INT8 18.43 MB)
tts_omar = ArboTTS(tier="omar")
tts_omar.speak(
    text="Halo, selamat pagi! Ini adalah suara Omar dua puluh dua kilohertz dari ArboTTS.",
    output_file="omar_fp32.wav",
    lang="id",
    speed=1.0,
)

tts_omar_int8 = ArboTTS(tier="omar-int8")
tts_omar_int8.speak(
    text="Versi kuantisasi delapan bit ini ringan dan tetap tegas di CPU standar.",
    output_file="omar_int8.wav",
    lang="id",
    speed=1.0,
)

# 🌺 Nina v3.0 22.05 kHz Tier (Apache-2.0 Commercial-Clean Bilingual ID-EN, FP32 60.57 MB)
tts_nina = ArboTTS(tier="nina")  # or tier="nina-v3"
tts_nina.speak(
    text="Halo tim, kita meeting sore ini untuk bahas release ke production, oke?",
    output_file="nina_v3_fp32.wav",
    lang="id",
    speed=1.0,
)

# Legacy v2.6 Nina tiers (CC BY-NC-SA 4.0 Non-Commercial): tier="nina-v2" (FP32) / tier="nina-int8" (INT8 18.43 MB)
tts_nina_int8 = ArboTTS(tier="nina-int8")
tts_nina_int8.speak(
    text="Versi kuantisasi delapan bit legacy ini ringan dan tetap jernih di CPU standar.",
    output_file="nina_int8.wav",
    lang="id",
    speed=1.0,
)

# 🇮🇩 Indonesian synthesis with primary persona
tts_standard.speak(
    text="Halo, selamat pagi, Indonesia. Awali hari Seninmu dengan penuh ceria!",
    output_file="halo_id.wav",
    speaker="arbo",
    lang="id",
    speed=0.85,
)

# ⚡ Small tier fast synthesis
tts_small.speak(
    text="Sistem siap melayani permintaan pengguna dengan latensi ultra rendah.",
    output_file="fast_reply.wav",
    speaker="arbo",
    lang="id",
    speed=0.85,
)

# 🪶 Nano Tier (Paradee-8M): Ultra-compact 24 kHz (~8.6 MB INT8, zero dependencies)
tts_nano = ArboTTS(tier="nano")
tts_nano.speak(
    text="Halo, ini adalah model Paradee delapan megabyte suara Ardi bahasa Indonesia.",
    output_file="nano_output.wav",
)

# ⚡ MCU Bilingual Tier (~1.55 MB INT8): Embedded ESP32-S3 zero-PSRAM (ID + EN)
tts_mcu = ArboTTS(tier="mcu")
tts_mcu.speak(
    text="Halo, ini suara bilingual mikrokontroler ArboTTS.",
    output_file="mcu_id.wav",
    lang="id",
)
tts_mcu.speak(
    text="Hello, this is bilingual English speech synthesis running on microcontroller.",
    output_file="mcu_en.wav",
    lang="en",  # Auto-pacing length_scale = 1.25 for relaxed English cadence
)

# 🌸 Kokoro ONNX tier: 24 kHz Studio Naturalness (~88 MB INT8 Quantized)
tts_kokoro = ArboTTS(tier="kokoro")
tts_kokoro.speak(
    text="Halo, selamat pagi Indonesia. Suara ini sangat ekspresif dan jernih.",
    output_file="kokoro_output.wav",
    speaker="arbo",
)

# 🇬🇧 English synthesis
tts_standard.speak(
    text="Good morning, and welcome to ArboTTS. Have a wonderful and productive day!",
    output_file="welcome_en.wav",
    speaker="arbo",
    lang="en",
    speed=0.85,
)

# 🎙️ True Zero-Shot Voice Cloning (~550MB Studio Clone Tier)
# Automatically clones both vocal timbre and conversational cadence without persona selection:
tts = ArboTTS(tier="studio_clone")
audio, latency_ms = tts.clone(
    text="Halo bro, ini contoh hasil kloning suara menggunakan arboTTS studio clone.",
    reference="path/to/my_voice.wav",
)
```

### Indonesian Text Normalization & Phonetic Lexicon (`v2.7.2`)
For native 22.05 kHz tiers (`nina`, `nina-int8`, `omar`, `omar-int8`), ArboTTS automatically applies Indonesian text normalization, full-sentence phonemization, and lexical e-pepet / e-taling correction before synthesis:

- **`arbotts.frontend.normalizer` (`normalize_id_text`, `normalize_id_loanwords`)**: Expands Rupiah currency (`Rp 750.000`), percentages (`50%`), times (`09:30`, `pukul 14.00`), versions (`v2.7.1`), ordinals (`ke-2`), negative numbers (`-5`), digit-by-digit phone numbers (`0812-3456-7890`), domain suffixes (`.id`, `.com`), acronyms (`API`, `OTP`, `QR`, `PDF`, `WIB`, `ISBN`, `WA`), and common tech/business loanwords (`email`, `website`, `invoice`, `dashboard`, `update`, `support`).
- **`arbotts.frontend.lexicon` (`resolve_indonesian_phonemes`, `PEPET_ROOTS`, `OPEN_E_EXCEPTIONS`)**: Automatically fixes `espeak-ng` mispronunciations between Indonesian e-pepet `/ə/` (e.g. `rendam`, `merendam`, `teman`, `sepeda`) and word-final open e-taling `/e/` (e.g. `sate`, `kafe`, `tempe`), while protecting English silent-e loanwords (`website`, `invoice`, `code`).

You can also inspect or extend the normalization and lexicon directly in Python:

```python
from arbotts.frontend import normalize_id_text, normalize_id_loanwords
from arbotts.frontend.lexicon import resolve_indonesian_phonemes, PEPET_ROOTS

clean_text = normalize_id_text("Diskon 50% mulai 09:30 WIB, cek invoice di website kami.")
# -> "Diskon lima puluh persen mulai sembilan tiga puluh we i be, cek invois di websait kami."

fixed_ph = resolve_indonesian_phonemes("rendam", "rˈɛndam")
# -> "rˈəndam" (e-pepet /ə/)
```

### Command Line Interface (CLI)
Once installed, the `arbotts` command is accessible directly from your terminal:

```bash
# 🇮🇩 Indonesian synthesis with Standard tier (default)
arbotts "Halo, selamat datang di ArboTTS!" -o halo_id.wav -l id

# 🎙️ Omar 22.05 kHz tier (FP32 60.57 MB / INT8 18.43 MB) native Indonesian male voice
arbotts "Halo, ini suara Omar dua puluh dua kilohertz ArboTTS." --tier omar -s 1.0 -o omar_fp32.wav
arbotts "Halo, ini suara Omar versi ringan delapan belas megabita." --tier omar-int8 -s 1.0 -o omar_int8.wav

# 🌺 Nina v3.0 22.05 kHz tier (Apache-2.0 Commercial-Clean Bilingual ID-EN, FP32 60.57 MB only)
arbotts "Halo tim, kita meeting sore ini untuk bahas release ke production, oke?" --tier nina -s 1.0 -o nina_v3_fp32.wav
arbotts "Halo, ini suara Nina versi tiga bilingual." --tier nina-v3 -s 1.0 -o nina_v3_alias.wav
# Legacy v2.6 Nina tiers (CC BY-NC-SA 4.0 Non-Commercial):
arbotts "Halo, ini suara Nina legacy versi dua koma enam." --tier nina-v2 -s 1.0 -o nina_v2_fp32.wav
arbotts "Halo, ini suara Nina legacy delapan belas megabita." --tier nina-int8 -s 1.0 -o nina_int8.wav

# 🪶 Nano tier (Paradee-8M ~8.6 MB INT8) ultra-compact synthesis
arbotts "Halo, ini suara Paradee delapan megabita ArboTTS." --tier nano -o nano_out.wav

# ⚡ MCU tier (~1.55 MB INT8 C99) ultra-lightweight bilingual synthesis
arbotts "Halo selamat pagi dunia." --tier mcu -l id -o mcu_id.wav
arbotts "Hello world, bilingual English speech on microcontroller." --tier mcu -l en -o mcu_en.wav

# ⚡ Small tier fast synthesis
arbotts "Proses selesai dalam waktu sekejap." --tier small -o small_out.wav

# 🎙️ Zero-Shot Voice Cloning via CLI
arbotts "Halo teman-teman, ini rekaman suara saya sendiri." -ref path/to/suara.wav -o clone_out.wav

# 🇬🇧 English synthesis
arbotts "Good morning, welcome to ArboTTS!" -o welcome_en.wav -l en

# Adjust tempo and speaker persona (e.g. bimo for baritone voice)
arbotts "Harga beras medium di pasar tradisional stabil hari ini." -sp bimo -s 0.85 -o news.wav
```

### 🌐 Web UI Studio & OpenAI-Compatible REST API
Launch the interactive browser studio with a single command:

```bash
arbotts serve --port 8000
```

Open `http://localhost:8000` to synthesize audio, toggle model tiers (**Standard 60MB** vs **Small 31MB**), choose speaker personas (**Arbo**, **Bimo**, **Dimas**, **Danu**, **Arba**, **Sita**, **Maya**), adjust tempo, and audition speech directly in your browser.

#### OpenAI TTS Client Compatibility
ArboTTS includes a drop-in `/v1/audio/speech` endpoint compatible with the OpenAI Text-to-Speech API:

```bash
curl http://localhost:8000/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "input": "Halo, selamat pagi, Indonesia!",
    "voice": "arbo",
    "tier": "small",
    "speed": 0.85
  }' \
  --output speech.wav
```

#### Zero-Shot Voice Cloning API
Clone a voice on-the-fly by uploading a reference sample:

```bash
curl -X POST http://localhost:8000/v1/audio/clone \
  -F "file=@recordings/user_ref.wav" \
  -F "text=Halo semuanya, ini suara saya hasil kloning dengan ArboTTS!" \
  -F "tier=standard" \
  --output cloned_speech.wav
```

---

## 💡 Speech Cadence & Articulation Guidelines

1. **Speech Rate (`speed`)**:
   - `speed = 0.85` *(Default)*: Ideal broadcast announcer tempo (firm plosive articulation, crisp consonants like [g], [b], [d]).
   - `speed = 1.00`: Casual fast conversational tempo (~185 WPM).
   - `speed = 0.75`: Relaxed narration / audiobook cadence.
2. **Natural Phrasing Punctuation**:
   - Include commas `,` at natural greeting boundaries and breath pauses (e.g., *"Halo, selamat pagi, Indonesia."* vs *"Halo selamat pagi Indonesia"*). Commas provide natural 250–350 ms acoustic pauses, yielding smooth intonation and distinct syllable transitions.

---

## 📁 Repository Structure

```text
arboTTS/
├── arbotts/                # Core Python package
│   ├── downloader.py       # GitHub Releases automatic weight downloader
│   ├── synthesizer.py      # High-definition studio & standalone ONNX engine
│   ├── morpher.py          # Acoustic DSP persona transformation & recipes
│   ├── server.py           # Web UI Studio & OpenAI-compatible REST API
│   ├── cli.py              # CLI command runner ('arbotts')
│   ├── vc/                 # ToneColorConverter voice conversion engine
│   └── frontend/           # Bilingual phoneme mapping & normalizer
├── configs/
│   └── speakers.json       # Speaker profiles & calibrated DSP recipes
├── examples/               # Example scripts & showcase
│   ├── audio/              # Pre-generated sample WAV files for demo
│   └── quickstart.py       # End-to-end bilingual synthesis demo
├── tools/                  # Utility & voice cloning tools
│   ├── infer_onnx.py       # Direct ONNX runner
│   ├── eval_voice_conversion.py # CPU voice conversion evaluator
│   ├── export_vc_onnx.py   # Voice converter ONNX exporter
│   └── quantize_vc.py      # INT8 dynamic quantization script
├── training/               # Fine-tuning & adaptation scripts
│   ├── train_finetune_vits.py # VITS transfer learning with anti-NaN clamps
│   └── benchmark_vits_ft.py   # Acoustic benchmarking suite
├── arbotts_v1.onnx.json    # Phoneme table and audio configuration
├── pyproject.toml          # Packaging metadata
└── README.md
```

---

## 🗺️ Roadmap

- [x] v1.0: Bilingual VITS Base Fine-Tuning + Standalone ONNX CPU Export (60 MB).
- [x] v1.0: Automatic Model Downloader & CLI Runner.
- [x] v1.0: Pre-generated Audio Showcase for instant evaluation.
- [x] v1.1: Integrated lexical e-pepet / e-taling dictionary (97.3% pronunciation accuracy).
- [x] v1.2: Standalone Local Web UI Studio & REST API (FastAPI) runner.
- [x] v2.0: High-Definition Multi-Speaker Studio Architecture (7 personas: Arbo, Bimo, Dimas, Danu, Arba, Sita, Maya + Web UI Studio).
- [x] v2.1: Zero-shot Voice Cloning (ToneColorConverter) with Multi-Tier Base Synthesis, Web UI Studio Audio Upload, and CPU FP16/INT8 Optimization.
- [x] v2.6 / v2.7: Native 22.05 kHz Indonesian VITS tiers (Nina & Omar) + unified Indonesian normalizer, lexicon, and bilingual ID-EN code-switching frontend.
- [x] v3.0: Commercial-Clean Bilingual Nina FP32 (`arbotts_v3_nina_fp32.onnx`, Apache-2.0, Public Domain base + Apache-2.0 bilingual corpus).
- [ ] v3.0+: Commercial-Clean Bilingual Omar FP32 (In Training).

---

## 📄 License, Model Card & Integrity

ArboTTS clearly separates source code, model weights, and external runtime dependencies. See **[MODEL_CARD.md](MODEL_CARD.md)** for full lineage and **[SHA256SUMS.txt](SHA256SUMS.txt)** for release checksums:

- **Source Code (`arbotts/`)**: [MIT License](LICENSE) (commercial use permitted).
- **Nina `v3.0.0` Weights (`arbotts_v3_nina_fp32.onnx`, FP32 60.57 MB)**: **Apache-2.0** (100% Commercial-Clean — Public Domain / CC0 base `en/en_US/ljspeech/medium/lj-med_1000.ckpt` + Apache-2.0 bilingual corpus).
- **Legacy `v2.6.0` Nina (`nina-v2`, `nina-int8`) & `v2.7.0` Omar (`omar`, `omar-int8`) Weights**: **CC BY-NC-SA 4.0** (Non-Commercial; commercial-clean Omar `v3.0` is currently in training).
- **External Runtime Phonemizer (`espeak-ng`)**: **GPL-3.0** (separate external runtime dependency invoked via `phonemizer`; commercial bundles must follow GPL-3.0 terms or swap the G2P backend).

Developed and maintained by [ARBO-TEAM](https://github.com/ARBO-TEAM). Contributions, issues, and pull requests are warmly welcomed!
