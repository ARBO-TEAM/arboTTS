# ArboTTS (v3.1) 🎙️🇮🇩🇬🇧

**English** | [Bahasa Indonesia](README-ID.md)

[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![v3 Weights: Apache-2.0](https://img.shields.io/badge/Nina%20v3.0%20%26%20Omar%20v3.1-Apache--2.0%20(Commercial--Clean)-brightgreen.svg)](MODEL_CARD.md)
[![HuggingFace: Nina v3](https://img.shields.io/badge/HF-arbotts--nina--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-nina-v3)
[![HuggingFace: Omar v3](https://img.shields.io/badge/HF-arbotts--omar--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-omar-v3)
[![Benchmark: ARBO-TTS-Bench-ID](https://img.shields.io/badge/Benchmark-ARBO--TTS--Bench--ID%20(120)-blue.svg)](https://github.com/ARBO-TEAM/arbo-tts-bench-id)
[![Live Demo: GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20(WASM)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)
[![MCU Size: 1.55 MB](https://img.shields.io/badge/MCU%20Size-1.55%20MB%20INT8-brightgreen.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Nano Size: 8.6 MB](https://img.shields.io/badge/Nano%20Size-8.62%20MB-orange.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Inference: CPU](https://img.shields.io/badge/Inference-Pure%20CPU%20(RTF%200.033x)-purple.svg)](#-verified-benchmark-arbo-tts-bench-id)

> 🌐 **Try it Live (100% Client-Side WebAssembly)**: Experience instant Indonesian TTS in your browser with zero server cost at **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)** (Source: [arbotts-demo](https://github.com/ARBO-TEAM/arbotts-demo)). No backend, no API keys, and complete privacy!

**ArboTTS** is an ultra-lightweight, production-grade bilingual (**Indonesian & English**) Text-to-Speech (TTS) engine powered by **VITS**, **Kokoro**, distilled **Paradee-8M**, and embedded **Piperlite C99 INT8** architectures, optimized for standalone CPU and microcontroller inference.

With **version 3.1**, ArboTTS ships **both Commercial-Clean Bilingual 22.05 kHz voices (`Apache-2.0`, FP32 only, `60.57 MB` / `63,516,051 bytes`)** — **Nina `v3.0.0`** (`nina` / `nina-v3`, [HuggingFace](https://huggingface.co/arbo-team/arbotts-nina-v3)) and **Omar `v3.1.0`** (`omar` / `omar-v3`, [HuggingFace](https://huggingface.co/arbo-team/arbotts-omar-v3)) — trained from a 100% Public Domain / CC0 base checkpoint (`rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt`) on dual-filtered Apache-2.0 bilingual Indonesian + ID-EN code-switching corpora. On the full 120-utterance **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** suite with the `v3.1.0` bilingual frontend, **Nina `v3.0.0`** scores **UTMOS `3.652`**, **WER `16.36%`**, **CER `3.81%`** at **RTF `0.034`**, and **Omar `v3.1.0`** (`ep1085`) scores **UTMOS `3.241`**, **WER `20.53%`**, **CER `5.15%`** at **RTF `0.033`** (held-out 5-sentence CS UTMOS `3.4350`, CPU latency `123–241 ms`), beating legacy `v2.6`/`v2.7` weights on both naturalness and intelligibility. Legacy **Nina `v2.6.0`** (`nina-v2` / `nina-int8`) and **Omar `v2.7.0`** (`omar-v2` / `omar-int8`) remain available under `CC BY-NC-SA 4.0` (Non-Commercial). See [MODEL_CARD.md](MODEL_CARD.md) and [SHA256SUMS.txt](SHA256SUMS.txt) for full weight provenance and checksums. Alongside Nina and Omar, ArboTTS includes the **Bilingual MCU INT8 tier (~1.55 MB, 22.05 kHz)** with zero PSRAM requirements on ESP32-S3, the **Nano Paradee-8M INT8 tier (8.62 MB, 24 kHz)** for browser WASM and edge devices, **Kokoro ONNX 24 kHz tier** with native Indonesian voice packs (`id_arbo`, `id_arba`), **Zero-Shot Voice Cloning on CPU**, **High-Definition Multi-Persona Studio Synthesis**, an interactive browser-based **Web UI Studio**, and an **OpenAI-compatible REST API**.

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
| 🌺 **Nina v3.0 22.05 kHz (FP32)** *(`nina` / `nina-v3`, Apache-2.0)* | `arbotts_v3_nina_fp32.onnx` | **60.57 MB** | **23.66 M** | **Commercial-Clean** Bilingual ID-EN Female VITS (22.05 kHz, **FP32 only**, Bench-ID UTMOS `3.652`, WER `16.36%`, **Apache-2.0**) | **0.034 RTF** (~112–155 ms CPU) | Commercial apps, bilingual ID-EN female voiceover, desktop, server |
| 🎙️ **Omar v3.1 22.05 kHz (FP32)** *(`omar` / `omar-v3`, Apache-2.0)* | `arbotts_v3_omar_fp32.onnx` | **60.57 MB** | **23.66 M** | **Commercial-Clean** Bilingual ID-EN Male VITS (22.05 kHz, **FP32 only**, `ep1085`, Bench-ID UTMOS `3.241`, WER `20.53%`, CS5 UTMOS `3.4350`, **Apache-2.0**) | **0.033 RTF** (~123–241 ms CPU) | Commercial apps, bilingual ID-EN male voiceover, desktop, server |
| 🌺 **Nina Legacy 22.05 kHz (FP32)** *(`nina-v2`, v2.6, CC BY-NC-SA 4.0)* | `arbotts_v2_nina_fp32.onnx` | **60.57 MB** | **23.66 M** | Legacy Indonesian Female VITS (22.05 kHz, FP32, Bench-ID UTMOS `3.373`, WER `18.52%`, Non-Commercial) | 0.034 RTF | Legacy non-commercial compatibility |
| 🌺 **Nina Legacy 22.05 kHz (INT8)** *(`nina-int8`, v2.6, CC BY-NC-SA 4.0)* | `arbotts_v2_nina_int8.onnx` | **18.43 MB** | **23.66 M** | Legacy Indonesian Female VITS (22.05 kHz, INT8 Quantized, `val_mos 3.4751`, 5-clip VO UTMOS `2.94`, Non-Commercial) | ~60–90 ms (0.015x RTF) | Legacy compact non-commercial CPU deployment |
| 🎙️ **Omar Legacy 22.05 kHz (FP32)** *(`omar-v2`, v2.7, CC BY-NC-SA 4.0)* | `arbotts_v2_omar_fp32.onnx` | **60.57 MB** | **23.66 M** | Legacy Indonesian Male VITS (22.05 kHz, FP32, Bench-ID UTMOS `3.019`, WER `24.44%`, Non-Commercial) | 0.037 RTF | Legacy non-commercial compatibility |
| 🎙️ **Omar Legacy 22.05 kHz (INT8)** *(`omar-int8`, v2.7, CC BY-NC-SA 4.0)* | `arbotts_v2_omar_int8.onnx` | **18.43 MB** | **23.66 M** | Legacy Indonesian Male VITS (22.05 kHz, INT8 Quantized, public sample UTMOS mean `2.79` / peak `3.12`, Non-Commercial) | ~60–90 ms (0.015x RTF) | Legacy compact non-commercial CPU deployment |
| 🪶 **Arbo Nano Plus** *(Sam, Stage 2A v1 MP-INT8)* | `paradee_sam_2a_mp_int8.onnx` / `.pdn` | **8.09 MB** ONNX / **7.35 MB** br11 `.pdn` | **7.33 M** | Native 24 kHz mono, Bench-ID (Whisper large-v3-turbo): UTMOS `2.841`, WER `4.12%`, CER `0.76%`, DSP Pass `100.0%` (120/120) | **41.0x RT** (`RTF 0.0244`, 1-thread CPU ORT) | Desktop, server, edge CPU (24 kHz mono) |
| 🪶 **Arbo Nano** *(Sam, Stage 2B step 12,000 MP-INT8)* | `arbo_nano_sam_2b_int8.onnx` / `.pdn` | **2.71 MB** ONNX / **2.42 MB** br11 `.pdn` | **2.24 M** | Native 24 kHz mono, Bench-ID (Whisper large-v3-turbo): UTMOS `2.317`, WER `5.05%`, CER `0.84%`, DSP Pass `100.0%` (120/120) | **49.4x RT** (`RTF 0.0202`, 1-thread CPU ORT) / **8.97x RT** (Node v24 WASM relaxed-simd, 8.15s in 909.1 ms) | Browser WASM (GPL-free, `2.49 MB` br11 cold payload), edge devices |
| 🪶 **Arbo Nano Tiny** *(Stage 2C)* | *Coming Soon* | *`< 1 MB` br11* | *TBD* | Planned ultra-compact native 24 kHz mono tier (not yet trained/released) | *TBD* | Ultra-low-bandwidth web & constrained edge |
| ⚡ **MCU / Bilingual** *(v2.5)* | `mcu_bilingual_arbo_kokoro_745k_q8.bin` | **1.55 MB** | **1.56 M** | Distilled Kokoro + Arbo Student + Piperlite iSTFT (22.05 kHz, C99 INT8) | ~30–45 ms (0.015x RTF) | Microcontrollers (ESP32-S3 zero PSRAM), IoT, embedded edge |
| 🌸 **Kokoro ONNX** *(v2.3)* | `model_quantized.onnx` | **~88 MB** | **82 M** | StyleTTS 2 + iSTFTNet (24 kHz, INT8 Quantized) | ~400 ms (0.05x RTF) | Studio 24 kHz, native Indonesian cadence & zero-shot cloning |
| 🎙️ **Studio Clone** | `Qwen3-SpeechLM` | **~550 MB** | **1.7 B (1.58-bit)** | Autoregressive Neural Codec Speech LM | Sub-second (RTX GPU) / ~1.0x RTF | True zero-shot voice cloning (timbre + prosody) |
| 🚀 **Standard** *(Default)* | `arbotts_v1.onnx` | **60.57 MB** | **23.66 M** | Hidden 192, Filter 768, 6 Layers, ResBlock1 | ~100–140 ms (0.025x RTF) | Studio production, desktop, server |
| ⚡ **Small** | `arbotts_small.onnx` | **31.29 MB** | **8.39 M** | Hidden 128, Filter 512, 4 Layers, ResBlock2 | ~45–65 ms (0.012x RTF) | Fast chatbots, edge apps, lightweight servers |
| 🪶 **Tiny** *(Roadmap)* | `arbotts_tiny.onnx` | *~12.8 MB* | *~3.65 M* | Hidden 96, Filter 256, 3 Layers, ResBlock2 | ~20–30 ms (0.006x RTF) | Raspberry Pi, IoT, wearables, mobile devices |

---

## 📈 Verified Benchmark (`ARBO-TTS-Bench-ID`)

Evaluated across all `120/120` utterances of **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** (`faster-whisper` `small` CUDA, SpeechMOS `utmos22_strong`, CPU `num_threads=4`, 95% bootstrap CI):

| Model | License | UTMOS (95% CI) | WER Best | CER Best | DSP Pass | Anomaly | RTF (CPU) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArboTTS-v3.0-Nina-FP32`** *(v3.1.0 frontend)* | **Apache-2.0** | **3.652 [3.610, 3.691]** | **16.36%** | **3.81%** | **100.0%** | **0.0%** | **0.034** |
| **`ArboTTS-v3.1-Omar-FP32`** *(`ep1085`, v3.1.0 frontend)* | **Apache-2.0** | **3.241 [3.199, 3.280]** | **20.53%** | **5.15%** | **100.0%** | **0.0%** | **0.033** |
| `ArboTTS-v2.6-Nina-FP32` *(Legacy)* | CC BY-NC-SA 4.0 | 3.373 [3.336, 3.413] | 18.52% | 4.68% | 100.0% | 0.0% | 0.034 |
| `ArboTTS-v2.7-Omar-FP32` *(Legacy)* | CC BY-NC-SA 4.0 | 3.019 [2.968, 3.073] | 24.44% | 6.40% | 100.0% | 0.0% | 0.037 |

- **HuggingFace Weights:** [arbo-team/arbotts-nina-v3](https://huggingface.co/arbo-team/arbotts-nina-v3) (`v3.0.0`, FP32 `60.57 MB`) • [arbo-team/arbotts-omar-v3](https://huggingface.co/arbo-team/arbotts-omar-v3) (`v3.1.0`, FP32 `60.57 MB`)

---

## 🪶 Arbo Nano (Native 24 kHz, GPL-Free)

> **Native 24 kHz Mono & GPL-Free Browser Stack:** Every Arbo Nano tier outputs **native 24 kHz mono** audio and runs completely without `espeak-ng`. The browser stack combines **`arbo-g2p` JS** (`19.7 kB` br11 / `19,680 B`, `1,080/1,080` parity test, MIT), **`arbo_wasm`** (`52.0 kB` br11 relaxed-simd / `52.1 kB` br11 simd128), and **`arbo-nano-sam` `.pdn`** (`2.42 MB` br11 / `2,418,668 B`) for a **`2.49 MB` br11** (`2,491,623 B`) cold model + engine + G2P payload.

| Tier | Params | ONNX Size | `.pdn` v1 Size (Raw / br11) | Speed | `ARBO-TTS-Bench-ID` (120 utts, Whisper large-v3-turbo) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Sam, Stage 2A v1 MP-INT8)* | `7.33M` | `8.09 MB` (`paradee_sam_2a_mp_int8.onnx`) | `8.08 MB` raw / **`7.35 MB` br11** (`8,084,944 B` / `7,346,649 B`) | **`41.0x RT`** (`RTF 0.0244`, 1-thread CPU ORT) | UTMOS **`2.841`**, WER **`4.12%`**, CER **`0.76%`**, DSP Pass **`100.0%`** (120/120) | Ready |
| **Arbo Nano** *(Sam, Stage 2B step 12,000 MP-INT8)* | `2.24M` | `2.71 MB` (`arbo_nano_sam_2b_int8.onnx` / local: `arbo_nano_sam_2b_12k_int8.onnx`) | `2.64 MB` raw / **`2.42 MB` br11** (`2,644,640 B` / `2,418,668 B`) | **`49.4x RT`** (`RTF 0.0202`, 1-thread CPU ORT) / **`8.97x RT`** (Node v24 1-thread WASM relaxed-simd, 8.15s in 909.1 ms) | UTMOS **`2.317`**, WER **`5.05%`**, CER **`0.84%`**, DSP Pass **`100.0%`** (120/120) | Ready |
| **Arbo Nano Tiny** *(Stage 2C)* | *TBD* | *TBD* | *`< 1 MB` br11 target* | *TBD* | *TBD* | **Coming Soon** |

*Provenance:* Arbo Nano carries Apache-2.0 provenance credit to `Paradee-8M v1.1` and `Ekam/Libra-TTS`, while `arboTTS` and `arbo-g2p` source code are MIT-licensed. See [MODEL_CARD.md](MODEL_CARD.md) for full details.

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

# Initialize synthesizer (Standard tier by default, or specify tier="nina" / "omar" / "nina-v2" / "omar-v2" / "small")
tts_standard = ArboTTS(tier="standard")  # 60.57 MB - Full Fidelity
tts_small = ArboTTS(tier="small")        # 31.29 MB - Ultra-Fast Distilled

# 🌺 Nina v3.0 22.05 kHz Tier (Apache-2.0 Commercial-Clean Bilingual ID-EN Female, FP32 60.57 MB)
tts_nina = ArboTTS(tier="nina")  # or tier="nina-v3"
tts_nina.speak(
    text="Halo tim, kita meeting sore ini untuk bahas release ke production, oke?",
    output_file="nina_v3_fp32.wav",
    lang="id",
    speed=1.0,
)

# 🎙️ Omar v3.1 22.05 kHz Tier (Apache-2.0 Commercial-Clean Bilingual ID-EN Male, FP32 60.57 MB)
tts_omar = ArboTTS(tier="omar")  # or tier="omar-v3"
tts_omar.speak(
    text="Halo tim, pipeline deployment sudah lulus review dan siap release ke production hari ini.",
    output_file="omar_v3_fp32.wav",
    lang="id",
    speed=1.0,
)

# Legacy v2.6/v2.7 tiers (CC BY-NC-SA 4.0 Non-Commercial): "nina-v2", "nina-int8", "omar-v2", "omar-int8"
tts_omar_v2 = ArboTTS(tier="omar-v2")
tts_omar_v2.speak(
    text="Versi legacy dua koma tujuh tetap tersedia untuk kompatibilitas non-komersial.",
    output_file="omar_v2_fp32.wav",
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

# 🌺 Nina v3.0 22.05 kHz tier (Apache-2.0 Commercial-Clean Bilingual ID-EN Female, FP32 60.57 MB only)
arbotts "Halo tim, kita meeting sore ini untuk bahas release ke production, oke?" --tier nina -s 1.0 -o nina_v3_fp32.wav
arbotts "Halo, ini suara Nina versi tiga bilingual." --tier nina-v3 -s 1.0 -o nina_v3_alias.wav

# 🎙️ Omar v3.1 22.05 kHz tier (Apache-2.0 Commercial-Clean Bilingual ID-EN Male, FP32 60.57 MB only)
arbotts "Halo tim, pipeline deployment siap release ke production hari ini." --tier omar -s 1.0 -o omar_v3_fp32.wav
arbotts "Halo, ini suara Omar versi tiga koma satu bilingual." --tier omar-v3 -s 1.0 -o omar_v3_alias.wav

# Legacy v2.6 Nina & v2.7 Omar tiers (CC BY-NC-SA 4.0 Non-Commercial):
arbotts "Halo, ini suara Nina legacy versi dua koma enam." --tier nina-v2 -s 1.0 -o nina_v2_fp32.wav
arbotts "Halo, ini suara Nina legacy delapan belas megabita." --tier nina-int8 -s 1.0 -o nina_int8.wav
arbotts "Halo, ini suara Omar legacy versi dua koma tujuh." --tier omar-v2 -s 1.0 -o omar_v2_fp32.wav
arbotts "Halo, ini suara Omar legacy delapan belas megabita." --tier omar-int8 -s 1.0 -o omar_int8.wav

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
- [x] v3.1: Commercial-Clean Bilingual Omar FP32 (`arbotts_v3_omar_fp32.onnx`, Apache-2.0, Public Domain base + Apache-2.0 bilingual corpus) + `v3.1.0` bilingual frontend & `ARBO-TTS-Bench-ID` verification.

---

## 📄 License, Model Card & Integrity

ArboTTS clearly separates source code, model weights, and external runtime dependencies. See **[MODEL_CARD.md](MODEL_CARD.md)** for full lineage and **[SHA256SUMS.txt](SHA256SUMS.txt)** for release checksums:

- **Source Code (`arbotts/`)**: [MIT License](LICENSE) (commercial use permitted).
- **Nina `v3.0.0` (`arbotts_v3_nina_fp32.onnx`) & Omar `v3.1.0` (`arbotts_v3_omar_fp32.onnx`) Weights (FP32 `60.57 MB` only)**: **Apache-2.0** (100% Commercial-Clean — Public Domain / CC0 base `en/en_US/ljspeech/medium/lj-med_1000.ckpt` + Apache-2.0 bilingual corpora; mirrors on [HuggingFace Nina v3](https://huggingface.co/arbo-team/arbotts-nina-v3) and [HuggingFace Omar v3](https://huggingface.co/arbo-team/arbotts-omar-v3)).
- **Legacy `v2.6.0` Nina (`nina-v2`, `nina-int8`) & `v2.7.0` Omar (`omar-v2`, `omar-int8`) Weights**: **CC BY-NC-SA 4.0** (Non-Commercial).
- **External Runtime Phonemizer (`espeak-ng`)**: **GPL-3.0** (separate external runtime dependency invoked via `phonemizer`; commercial bundles must follow GPL-3.0 terms or swap the G2P backend).

Developed and maintained by [ARBO-TEAM](https://github.com/ARBO-TEAM). Contributions, issues, and pull requests are warmly welcomed!
