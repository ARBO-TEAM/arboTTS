# ArboTTS

**English** | [Bahasa Indonesia](README-ID.md)

[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![v3 Weights: Apache-2.0](https://img.shields.io/badge/Nina%20v3.0%20%26%20Omar%20v3.1-Apache--2.0%20(Commercial--Clean)-brightgreen.svg)](MODEL_CARD.md)
[![HuggingFace: Nina v3](https://img.shields.io/badge/HF-arbotts--nina--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-nina-v3)
[![HuggingFace: Omar v3](https://img.shields.io/badge/HF-arbotts--omar--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-omar-v3)
[![HuggingFace: Arbo Nano 24k](https://img.shields.io/badge/HF-arbo--nano--sam--24k-ffd21e.svg)](https://huggingface.co/arbo-team/arbo-nano-sam-24k)
[![Arbo Nano: 2.41 MB br11](https://img.shields.io/badge/Arbo%20Nano-2.41%20MB%20br11-orange.svg)](#arbo-nano-native-24-khz-gpl-free)
[![Browser Stack: 2.49 MB br11](https://img.shields.io/badge/Browser%20Stack-2.49%20MB%20br11-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![MCU Size: 1.55 MB](https://img.shields.io/badge/MCU%20Size-1.55%20MB%20INT8-brightgreen.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Benchmark: ARBO-TTS-Bench-ID](https://img.shields.io/badge/Benchmark-ARBO--TTS--Bench--ID%20(120)-blue.svg)](https://github.com/ARBO-TEAM/arbo-tts-bench-id)
[![Live Demo: GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20(WASM)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)

> **Try it in the browser:** Run bilingual Indonesian and English synthesis locally in WebAssembly at **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)** (source: [ARBO-TEAM/arbotts-demo](https://github.com/ARBO-TEAM/arbotts-demo)). No backend, no API key, and audio stays on the device.

**ArboTTS** is a lightweight bilingual (**Indonesian & English**) Text-to-Speech engine built for browsers, CPUs, and microcontrollers. Active releases cover three lines:

1. **Arbo Nano** — native **24 kHz mono** models on a GPL-free browser stack (`arbo-g2p` + `arbo_wasm` + `.pdn` v1) with a **2.49 MB br11** cold payload.
2. **ArboTTS v3 Commercial-Clean** — **Nina v3.0** and **Omar v3.1** (**22.05 kHz**, **Apache-2.0**, FP32 `60.57 MB`), trained from a CC0 base checkpoint on Apache-2.0 bilingual corpora.
3. **MCU Bilingual** — **`1.55 MB` INT8 C99** model (**22.05 kHz**, `1.56M` params) for **ESP32-S3 with zero PSRAM**.

Source code for `arboTTS` and `arbo-g2p` is MIT-licensed. See [MODEL_CARD.md](MODEL_CARD.md) and [SHA256SUMS.txt](SHA256SUMS.txt) for provenance, license boundaries, and release checksums.

---

## Active Models

| Model | Artifact | Size | Params | Sample Rate | Speed / Target | License / Provenance |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Sam, Stage 2A v2 step 11,000 MP-INT8)* | `arbo_nano_sam_plus_int8.onnx` *(local: `arbo_nano_sam_plus_w2_ws11k_int8.onnx`)* / `.pdn` | **8.09 MB** ONNX / **8.08 MB** raw, **7.33 MB** br11 `.pdn` | `7.33M` | 24 kHz mono | **39.8x RT** (`RTF 0.0251`, 1t CPU ORT) / **6.62x RT** (Node v24 1t WASM relaxed-simd) | Apache-2.0 provenance (`Paradee-8M v1.1`, `Ekam/Libra-TTS`); MIT code |
| **Arbo Nano** *(Sam, Stage 2B Wave 2 step 11,000 MP-INT8)* | `arbo_nano_sam_int8.onnx` *(local: `arbo_nano_sam_2b_w2_ws11k_int8.onnx`)* / `.pdn` | **2.71 MB** ONNX / **2.64 MB** raw, **2.41 MB** br11 `.pdn` | `2.24M` | 24 kHz mono | **50.6x RT** (`RTF 0.0198`, 1t CPU ORT) / **11.70x RT** (Node v24 1t WASM relaxed-simd) | Apache-2.0 provenance (`Paradee-8M v1.1`, `Ekam/Libra-TTS`); MIT code |
| **Arbo Nano Tiny** *(Stage 2C)* | *Coming Soon* | `< 1 MB` br11 target | *TBD* | 24 kHz mono | Not yet trained or released | Planned |
| **Nina v3.0** *(`nina` / `nina-v3`)* | `arbotts_v3_nina_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-nina-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.034** (4t CPU) | **Apache-2.0** (CC0 base `lj-med_1000.ckpt` + Apache-2.0 bilingual corpus) |
| **Omar v3.1** *(`omar` / `omar-v3`)* | `arbotts_v3_omar_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-omar-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.033** (4t CPU) | **Apache-2.0** (CC0 base `lj-med_1000.ckpt` + Apache-2.0 bilingual corpus) |
| **MCU Bilingual** *(`mcu` / `bilingual`)* | `mcu_bilingual_arbo_kokoro_745k_q8.bin` | **1.55 MB** (INT8 C99) | `1.56M` | 22.05 kHz | ESP32-S3, zero PSRAM | Embedded distilled student bundle |

---

## Primary Benchmark (`ARBO-TTS-Bench-ID`)

All active neural models below were evaluated with the same scorer on all `120/120` utterances of **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** using **`faster-whisper large-v3-turbo`** and SpeechMOS **`utmos22_strong`**:

| Model | Size / Format | Sample Rate / Threads | UTMOS | WER | CER | DSP Pass | RTF (CPU) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nina v3.0 FP32** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.652** | 6.68% | 1.35% | **100.0%** | 0.034 |
| **Omar v3.1 FP32** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.241** | 9.13% | 1.98% | **100.0%** | 0.033 |
| **Arbo Nano Plus (v2 step 11k) MP-INT8** | `7.33 MB` br11 / `8.09 MB` ONNX | `24 kHz`, 1t CPU | **3.046** | **4.29%** | **0.80%** | **100.0%** | 0.025 |
| **Arbo Nano (2B Wave 2 step 11k) MP-INT8** | `2.41 MB` br11 / `2.71 MB` ONNX | `24 kHz`, 1t CPU | **2.478** | **4.09%** | **0.66%** | **100.0%** | **0.020** |

*Note:* 95% bootstrap CIs on `utmos22_strong` are `3.652 [3.610, 3.691]` for Nina v3.0 and `3.241 [3.199, 3.280]` for Omar v3.1. Legacy `faster-whisper small` evaluations (Nina v3.0 `16.36%`, Omar v3.1 `20.53%`, Nina v2.6 `18.52%`, Omar v2.7 `24.44%`) remain documented in [MODEL_CARD.md](MODEL_CARD.md).

---

## Arbo Nano (Native 24 kHz, GPL-Free)

Arbo Nano emits **native 24 kHz mono** audio and runs without `espeak-ng`. The browser stack combines three components:

- **`arbo-g2p` JS** (MIT): `27.9 kB` br11 (`27,918 B`), verified with a **`1,080/1,080` parity test**.
- **`arbo_wasm`**: `52.0 kB` br11 (`relaxed-simd`) / `52.1 kB` br11 (`simd128`).
- **`.pdn` v1 model weights**: `2.41 MB` br11 (`2,409,897 B`) for Arbo Nano.

Total cold browser payload (model + engine + G2P) is **`2.49 MB` br11** (`2,491,090 B`).

| Tier | Params | ONNX Size | `.pdn` v1 Size (Raw / br11) | Speed | Bench-ID 120 (`large-v3-turbo`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Sam, Stage 2A v2 step 11,000 MP-INT8)* | `7.33M` | `8.09 MB` (`arbo_nano_sam_plus_int8.onnx` / local: `arbo_nano_sam_plus_w2_ws11k_int8.onnx`) | `8.08 MB` raw / **`7.33 MB` br11** (`8,084,944 B` / `7,332,110 B`) | **39.8x RT** (`RTF 0.0251`, 1t CPU ORT) | UTMOS `3.046`, WER `4.29%`, CER `0.80%`, DSP Pass `100.0%` (120/120) | Ready |
| **Arbo Nano** *(Sam, Stage 2B Wave 2 step 11,000 MP-INT8)* | `2.24M` | `2.71 MB` (`arbo_nano_sam_int8.onnx`; local: `arbo_nano_sam_2b_w2_ws11k_int8.onnx`) | `2.64 MB` raw / **`2.41 MB` br11** (`2,644,640 B` / `2,409,897 B`) | **50.6x RT** (`RTF 0.0198`, 1t CPU ORT) / **11.70x RT** (Node v24 1t WASM relaxed-simd, 9.64s in 823.5 ms) | UTMOS `2.478`, WER `4.09%`, CER `0.66%`, DSP Pass `100.0%` (120/120) | Ready |
| **Arbo Nano Tiny** *(Stage 2C)* | *TBD* | *TBD* | `< 1 MB` br11 target | *TBD* | *TBD* | Coming Soon |

*Provenance:* Arbo Nano carries Apache-2.0 provenance credit to `Paradee-8M v1.1` and `Ekam/Libra-TTS`. `arboTTS` and `arbo-g2p` source code are MIT-licensed.

---

## ArboTTS v3 Commercial-Clean (22.05 kHz, Apache-2.0)

Both v3 voices ship as **FP32 ONNX (`60.57 MB` / `63,516,051 B`, `23.66M` params)** under **Apache-2.0**. They are trained from the Public Domain / CC0 base checkpoint `rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt` on dual-filtered Apache-2.0 bilingual Indonesian and ID-EN code-switching corpora.

- **Nina v3.0 (`nina` / `nina-v3`)**: `arbotts_v3_nina_fp32.onnx` — [HuggingFace (`arbo-team/arbotts-nina-v3`)](https://huggingface.co/arbo-team/arbotts-nina-v3) • UTMOS `3.652 [3.610, 3.691]` • RTF `0.034` (4t CPU) • defaults: `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`.
- **Omar v3.1 (`omar` / `omar-v3`)**: `arbotts_v3_omar_fp32.onnx` — [HuggingFace (`arbo-team/arbotts-omar-v3`)](https://huggingface.co/arbo-team/arbotts-omar-v3) • UTMOS `3.241 [3.199, 3.280]` • RTF `0.033` (4t CPU) • defaults: `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`.

Verify downloaded weights against [SHA256SUMS.txt](SHA256SUMS.txt). Full training lineage is in [MODEL_CARD.md](MODEL_CARD.md).

---

## MCU Bilingual (ESP32-S3, Zero PSRAM)

`mcu_bilingual_arbo_kokoro_745k_q8.bin` packs a distilled Indonesian and English student pipeline (`1.56M` params) into **`1.55 MB` INT8 C99** at **22.05 kHz**. It targets **ESP32-S3 microcontrollers with zero PSRAM** and embedded edge devices. English synthesis defaults to `speed=1.25` for relaxed pacing (`1.0` for Indonesian).

---

## Audio Samples

Listen directly to active 24 kHz and 22.05 kHz WAV samples stored in `examples/audio/`:

| Language | Voice / Prompt | Transcript | Audio |
| :--- | :--- | :--- | :--- |
| **ID** | **Arbo Nano Plus v2 (24 kHz, 7.33 MB br11)** *(Greeting, GPL-Free)* | *"Selamat pagi Indonesia. Ini suara Arbo Nano Plus versi dua, native 24 kilohertz, berjalan penuh di CPU dan browser tanpa espeak-ng."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v2_24k_greeting.wav"></audio><br>[Play WAV](examples/audio/id_arbo_nano_plus_v2_24k_greeting.wav) |
| **ID-EN** | **Arbo Nano Plus v2 (24 kHz, 7.33 MB br11)** *(Code-Switching, GPL-Free)* | *"Halo tim, model Arbo Nano Plus sudah tembus UTMOS 3 koma 05 dan WER 4 koma 29 persen. Kode siap di-review dan merge di GitHub."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v2_24k_bilingual.wav"></audio><br>[Play WAV](examples/audio/id_arbo_nano_plus_v2_24k_bilingual.wav) |
| **ID-EN** | **Arbo Nano 2B (24 kHz, 2.41 MB br11)** *(Browser Demo, GPL-Free)* | *"Halo, ini suara Arbo Nano ukuran 2,4 megabyte di browser, memakai WebAssembly 52 kilobyte dan mesin G2P mandiri."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_2b_24k_browser.wav"></audio><br>[Play WAV](examples/audio/id_arbo_nano_2b_24k_browser.wav) |
| **ID-EN** | **Nina v3.0 FP32** *(Bilingual Code-Switching, Apache-2.0)* | *"Halo tim, kita meeting sore ini untuk bahas release ke production. Tolong review commit-nya sebelum merge ke branch utama, oke?"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_bilingual_demo.wav"></audio><br>[Play WAV](examples/audio/id_nina_v3_bilingual_demo.wav) |
| **ID** | **Nina v3.0 FP32** *(Greeting, Apache-2.0)* | *"Selamat pagi Indonesia. ArboTTS versi tiga kini hadir dengan suara Nina bilingual dua puluh dua kilohertz yang jernih, alami, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_greeting.wav"></audio><br>[Play WAV](examples/audio/id_nina_v3_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Greeting)* | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Omar dua puluh dua kilohertz yang tegas, jernih, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_greeting.wav"></audio><br>[Play WAV](examples/audio/id_omar_22k_fp32_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Public News)* | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_news.wav"></audio><br>[Play WAV](examples/audio/id_omar_22k_fp32_news.wav) |

For side-by-side **Nina v3.0** and **Omar v3.1** A/B clips and live **Arbo Nano** WebAssembly synthesis, open **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)**.

---

## Installation

Install the Python package from source:

```bash
git clone https://github.com/ARBO-TEAM/arboTTS.git
cd arboTTS
pip install -e .
```

Production Python inference runs on CPU without PyTorch (`onnxruntime`, `numpy`, `soundfile`).

For the 22.05 kHz v3 tiers (`nina`, `omar`), install the external phonemizer backend:

```bash
pip install espeakng-loader phonemizer
```

The browser **Arbo Nano** stack uses MIT-licensed `arbo-g2p` and does not require `espeak-ng`.

---

## Quickstart

### Python API

```python
from arbotts import ArboTTS

# Nina v3.0 (Apache-2.0, 22.05 kHz FP32)
tts_nina = ArboTTS(tier="nina")  # alias: "nina-v3"
tts_nina.speak(
    text="Halo tim, kita meeting sore ini untuk bahas release ke production, oke?",
    output_file="nina_v3_fp32.wav",
    lang="id",
    speed=1.0,
)

# Omar v3.1 (Apache-2.0, 22.05 kHz FP32)
tts_omar = ArboTTS(tier="omar")  # alias: "omar-v3"
tts_omar.speak(
    text="Halo tim, pipeline deployment sudah lulus review dan siap release ke production hari ini.",
    output_file="omar_v3_fp32.wav",
    lang="id",
    speed=1.0,
)

# Arbo Nano (24 kHz mono)
tts_nano = ArboTTS(tier="nano")
tts_nano.speak(
    text="Halo, ini adalah sintesis suara Arbo Nano dua puluh empat kilohertz.",
    output_file="nano_output.wav",
)

# MCU Bilingual (1.55 MB INT8 C99, 22.05 kHz, ESP32-S3 zero PSRAM)
tts_mcu = ArboTTS(tier="mcu")
tts_mcu.speak(
    text="Halo, ini suara bilingual mikrokontroler ArboTTS.",
    output_file="mcu_id.wav",
    lang="id",
)
tts_mcu.speak(
    text="Hello, this is bilingual English speech synthesis on a microcontroller.",
    output_file="mcu_en.wav",
    lang="en",
)
```

### Command Line Interface (CLI)

```bash
# Nina v3.0 (Apache-2.0, 22.05 kHz FP32)
arbotts "Halo tim, kita meeting sore ini untuk bahas release ke production, oke?" --tier nina -s 1.0 -o nina_v3.wav
arbotts "Halo, ini suara Nina versi tiga bilingual." --tier nina-v3 -s 1.0 -o nina_v3_alias.wav

# Omar v3.1 (Apache-2.0, 22.05 kHz FP32)
arbotts "Halo tim, pipeline deployment siap release ke production hari ini." --tier omar -s 1.0 -o omar_v3.wav
arbotts "Halo, ini suara Omar versi tiga koma satu bilingual." --tier omar-v3 -s 1.0 -o omar_v3_alias.wav

# Arbo Nano (24 kHz mono)
arbotts "Halo, ini suara Arbo Nano dua puluh empat kilohertz." --tier nano -o nano_out.wav

# MCU Bilingual (1.55 MB INT8 C99, 22.05 kHz)
arbotts "Halo selamat pagi dunia." --tier mcu -l id -o mcu_id.wav
arbotts "Hello world, bilingual English speech on a microcontroller." --tier mcu -l en -o mcu_en.wav
```

### Indonesian Text Normalization and Phonetic Lexicon

For native 22.05 kHz tiers (`nina`, `omar`), ArboTTS normalizes text and resolves Indonesian e-pepet vs. e-taling pronunciation before synthesis:

- **`arbotts.frontend.normalizer`** (`normalize_id_text`, `normalize_id_loanwords`): expands Rupiah amounts (`Rp 750.000`), percentages (`50%`), clock times (`09:30`, `pukul 14.00`), versions (`v2.7.1`), ordinals (`ke-2`), negative numbers (`-5`), phone numbers (`0812-3456-7890`), domain suffixes (`.id`, `.com`), acronyms (`API`, `OTP`, `QR`, `PDF`, `WIB`, `ISBN`, `WA`), and common tech loanwords (`email`, `website`, `invoice`, `dashboard`, `update`, `support`).
- **`arbotts.frontend.lexicon`** (`resolve_indonesian_phonemes`, `PEPET_ROOTS`, `OPEN_E_EXCEPTIONS`): corrects `espeak-ng` between e-pepet `/ə/` (`rendam`, `merendam`, `teman`, `sepeda`) and word-final open e-taling `/e/` (`sate`, `kafe`, `tempe`), while preserving silent-e loanwords (`website`, `invoice`, `code`).

```python
from arbotts.frontend import normalize_id_text
from arbotts.frontend.lexicon import resolve_indonesian_phonemes

clean = normalize_id_text("Diskon 50% mulai 09:30 WIB, cek invoice di website kami.")
# -> "Diskon lima puluh persen mulai sembilan tiga puluh we i be, cek invois di websait kami."

fixed = resolve_indonesian_phonemes("rendam", "rˈɛndam")
# -> "rˈəndam"
```

### Web UI Studio and REST API

Start the local FastAPI server and browser UI:

```bash
arbotts serve --port 8000
```

Open `http://localhost:8000`. Available routes:

- `GET /` — Web UI Studio
- `GET /health` — server health check
- `GET /v1/speakers` — speaker profiles
- `GET /v1/tiers` — available model tiers
- `POST /v1/audio/speech` — OpenAI-compatible synthesis endpoint
- `POST /v1/audio/clone` — reference-audio voice cloning endpoint
- `GET /v1/audition/list` — audition sample list

```bash
curl http://localhost:8000/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "input": "Halo tim, kita meeting sore ini untuk bahas release ke production.",
    "tier": "nina",
    "speed": 1.0
  }' \
  --output speech.wav
```

---

## Repository Structure

```text
arboTTS/
├── arbotts/                # Core Python package
│   ├── cli.py              # CLI runner ('arbotts')
│   ├── downloader.py       # GitHub Releases weight downloader
│   ├── frontend/           # Normalizer, Indonesian/English lexicons, G2P
│   ├── mcu_engine.py       # 1.55 MB INT8 C99 MCU bilingual runtime wrapper
│   ├── morpher.py          # DSP persona profiles
│   ├── paradee_engine.py   # 24 kHz ONNX runtime wrapper for Arbo Nano
│   ├── server.py           # Web UI Studio and REST API
│   ├── synthesizer.py      # Unified VITS / active tier engine
│   └── vc/                 # Voice conversion utilities
├── configs/                # Speaker profiles and DSP recipes
├── examples/
│   ├── audio/              # Sample WAV files
│   └── quickstart.py       # Bilingual quickstart script
├── tests/                  # Unit and regression tests
├── tools/                  # ONNX export, quantization, and inference helpers
├── training/               # Fine-tuning and benchmarking scripts
├── MODEL_CARD.md           # Provenance, licenses, and full benchmark records
├── SHA256SUMS.txt          # Release checksums
├── pyproject.toml          # Packaging metadata
├── README.md               # English documentation
└── README-ID.md            # Indonesian documentation
```

---

## License, Model Card, and Integrity

See [MODEL_CARD.md](MODEL_CARD.md) for full provenance and [SHA256SUMS.txt](SHA256SUMS.txt) for checksums:

- **Source Code (`arbotts/`, `arbo-g2p`)**: [MIT License](LICENSE).
- **Arbo Nano Models**: Apache-2.0 provenance credit to `Paradee-8M v1.1` and `Ekam/Libra-TTS`; GPL-free browser stack with zero `espeak-ng`.
- **Nina v3.0 & Omar v3.1 Weights (FP32 `60.57 MB`)**: **Apache-2.0** (CC0 base `en/en_US/ljspeech/medium/lj-med_1000.ckpt` + Apache-2.0 bilingual corpora). Mirrors: [arbo-team/arbotts-nina-v3](https://huggingface.co/arbo-team/arbotts-nina-v3), [arbo-team/arbotts-omar-v3](https://huggingface.co/arbo-team/arbotts-omar-v3).
- **Legacy v2.6 Nina & v2.7 Omar Weights**: **CC BY-NC-SA 4.0** (Non-Commercial).
- **External Python Phonemizer (`espeak-ng`)**: **GPL-3.0**, used only as an optional external runtime dependency for the 22.05 kHz VITS tiers.

Maintained by [ARBO-TEAM](https://github.com/ARBO-TEAM).

---

<details><summary>Legacy & Archive Tiers (v1, v2.x, Kokoro, Studio Clone)</summary>

These earlier tiers remain in the repository for compatibility and historical reference. No files or audio assets have been removed.

### Legacy Model Tiers

| Tier | Model File | Size | Params | Notes & License |
| :--- | :--- | :--- | :--- | :--- |
| **Standard v1** *(CLI default)* | `arbotts_v1.onnx` | `60.57 MB` | `23.66M` | VITS base (Hidden 192, Filter 768, 6 layers, ResBlock1), 22.05 kHz |
| **Small v1** | `arbotts_small.onnx` | `31.29 MB` | `8.39M` | Distilled VITS (Hidden 128, Filter 512, 4 layers, ResBlock2), 22.05 kHz |
| **Tiny** *(Roadmap)* | `arbotts_tiny.onnx` | `~12.8 MB` | `~3.65M` | Planned VITS (Hidden 96, Filter 256, 3 layers, ResBlock2) |
| **Nina v2.6** *(`nina-v2` / `nina-int8`)* | `arbotts_v2_nina_fp32.onnx` / `arbotts_v2_nina_int8.onnx` | `60.57 MB` FP32 / `18.43 MB` INT8 | `23.66M` | Legacy Indonesian female VITS, **`CC BY-NC-SA 4.0` (Non-Commercial)** |
| **Omar v2.7** *(`omar-v2` / `omar-int8`)* | `arbotts_v2_omar_fp32.onnx` / `arbotts_v2_omar_int8.onnx` | `60.57 MB` FP32 / `18.43 MB` INT8 | `23.66M` | Legacy Indonesian male VITS, **`CC BY-NC-SA 4.0` (Non-Commercial)** |
| **Kokoro ONNX** *(v2.3)* | `model_quantized.onnx` | `~88 MB` | `82M` | StyleTTS 2 + iSTFTNet (24 kHz, INT8) |
| **Studio Clone** | `Qwen3-SpeechLM` | `~550 MB` | `1.7B` (1.58-bit) | Autoregressive neural codec speech LM for zero-shot voice cloning |

### Studio Voice Personas (v2.0)

Seven DSP-calibrated personas usable with the legacy `standard` / `small` tiers via `-sp`:

- **Male:** `arbo` (formal broadcast announcer, default), `bimo` (deep baritone), `dimas` (casual young), `danu` (calm narrator).
- **Female:** `arba` (news presenter), `sita` (interactive assistant), `maya` (calm storyteller).

### Legacy CLI and Voice Cloning Examples

```bash
# Legacy Standard v1 / Small v1
arbotts "Halo, selamat datang di ArboTTS!" -o halo_id.wav -l id
arbotts "Proses selesai dalam waktu sekejap." --tier small -o small_out.wav
arbotts "Harga beras medium stabil hari ini." -sp bimo -s 0.85 -o news.wav

# Legacy v2.6 Nina & v2.7 Omar (CC BY-NC-SA 4.0, Non-Commercial)
arbotts "Halo, ini suara Nina legacy versi dua koma enam." --tier nina-v2 -s 1.0 -o nina_v2_fp32.wav
arbotts "Halo, ini suara Nina legacy delapan belas megabita." --tier nina-int8 -s 1.0 -o nina_int8.wav
arbotts "Halo, ini suara Omar legacy versi dua koma tujuh." --tier omar-v2 -s 1.0 -o omar_v2_fp32.wav
arbotts "Halo, ini suara Omar legacy delapan belas megabita." --tier omar-int8 -s 1.0 -o omar_int8.wav

# Zero-shot voice cloning (CLI and REST API)
arbotts "Halo teman-teman, ini rekaman suara saya sendiri." -ref path/to/suara.wav -o clone_out.wav

curl -X POST http://localhost:8000/v1/audio/clone \
  -F "file=@recordings/user_ref.wav" \
  -F "text=Halo semuanya, ini suara saya hasil kloning dengan ArboTTS!" \
  -F "tier=standard" \
  --output cloned_speech.wav
```

### Legacy Audio Samples

All existing WAV files remain in `examples/audio/`:

- Nina 22.05 kHz legacy: [id_nina_22k_fp32_greeting.wav](examples/audio/id_nina_22k_fp32_greeting.wav), [id_nina_22k_fp32_news.wav](examples/audio/id_nina_22k_fp32_news.wav), [id_nina_22k_int8_summary.wav](examples/audio/id_nina_22k_int8_summary.wav)
- Omar 22.05 kHz INT8 legacy: [id_omar_22k_int8_summary.wav](examples/audio/id_omar_22k_int8_summary.wav)
- Standard v1 samples: [id_halo_pagi.wav](examples/audio/id_halo_pagi.wav), [id_berita_pasar.wav](examples/audio/id_berita_pasar.wav), [en_good_morning.wav](examples/audio/en_good_morning.wav), [en_lightweight.wav](examples/audio/en_lightweight.wav)

### Release History Summary

- **v1.0–v1.2:** Bilingual VITS base fine-tuning, CLI, e-pepet/e-taling lexicon, FastAPI Web UI Studio.
- **v2.0–v2.1:** Seven DSP speaker personas and ToneColorConverter zero-shot voice cloning.
- **v2.3–v2.5:** Kokoro ONNX 24 kHz tier and MCU Bilingual INT8 C99 (`1.55 MB`).
- **v2.6–v2.7:** Legacy Nina and Omar 22.05 kHz VITS tiers (`CC BY-NC-SA 4.0`) plus Indonesian normalizer.
- **v3.0–v3.1:** Commercial-Clean Apache-2.0 Nina v3.0 and Omar v3.1 FP32 weights verified on `ARBO-TTS-Bench-ID`.

</details>
