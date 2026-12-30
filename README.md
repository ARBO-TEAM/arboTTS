# ArboTTS

**English** | [Bahasa Indonesia](README-ID.md)

[![Version: v3.3.0](https://img.shields.io/badge/Version-v3.3.0-blue.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![v3 Weights: Apache-2.0](https://img.shields.io/badge/Nina%20v3.0%20%26%20Omar%20v3.1-Apache--2.0%20(Commercial--Clean)-brightgreen.svg)](MODEL_CARD.md)
[![HuggingFace: Nina v3](https://img.shields.io/badge/HF-arbotts--nina--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-nina-v3)
[![HuggingFace: Omar v3](https://img.shields.io/badge/HF-arbotts--omar--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-omar-v3)
[![HuggingFace: Arbo Nano 24k](https://img.shields.io/badge/HF-arbo--nano--sam--24k-ffd21e.svg)](https://huggingface.co/arbo-team/arbo-nano-sam-24k)
[![Arbo Nano Tiny: 0.64 MB .pdn / 0.74 MB cold app br11](https://img.shields.io/badge/Arbo%20Nano%20Tiny-0.64%20MB%20.pdn%20%7C%200.74%20MB%20app%20br11-orange.svg)](#arbo-nano-sam-v3-end-to-end-native-24-khz-gpl-free)
[![WASM Speed: up to 165x RT](https://img.shields.io/badge/WASM%20Speed-59x%E2%80%93165x%20RT%20(TTFA%207.2%E2%80%9335.8%20ms)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Browser Stack: 0.74 MB to 2.79 MB br11](https://img.shields.io/badge/Browser%20Stack-0.74%E2%80%932.79%20MB%20br11-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![MCU Size: 1.55 MB](https://img.shields.io/badge/MCU%20Size-1.55%20MB%20INT8-brightgreen.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Benchmark: ARBO-TTS-Bench-ID](https://img.shields.io/badge/Benchmark-ARBO--TTS--Bench--ID%20(120)-blue.svg)](https://github.com/ARBO-TEAM/arbo-tts-bench-id)
[![Live Demo: GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20(WASM)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)

> **Try it in the browser:** Run bilingual Indonesian and English synthesis locally in WebAssembly at **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)** (source: [ARBO-TEAM/arbotts-demo](https://github.com/ARBO-TEAM/arbotts-demo)). No backend, no API key, and audio stays on the device.

**ArboTTS `v3.3.0`** is a lightweight bilingual (**Indonesian & English**) Text-to-Speech engine built for browsers, CPUs, and microcontrollers. Active releases cover three lines:

1. **Arbo Nano Sam v3 End-to-End** (`Plus`, `Nano`, `Tiny`). Native **24 kHz mono** single-graph `ParadeeE2E` models on a GPL-free browser stack (`arbo-g2p` + `arbo_wasm` v3.3.0 + compressed `.pdn` v1). Cold browser payloads drop to **`0.74 MB`**, **`1.60 MB`**, and **`2.79 MB` br11**, with **`59x–165x RT`** WASM throughput and **`7.2–35.8 ms`** streaming TTFA.
2. **ArboTTS v3 Commercial-Clean**. **Nina v3.0** and **Omar v3.1** (**22.05 kHz**, **Apache-2.0**, FP32 `60.57 MB`), trained from a CC0 base checkpoint on Apache-2.0 bilingual corpora.
3. **MCU Bilingual**. **`1.55 MB` INT8 C99** model (**22.05 kHz**, `1.56M` params) for **ESP32-S3 with zero PSRAM**.

Source code for `arboTTS` and `arbo-g2p` is MIT-licensed. See [MODEL_CARD.md](MODEL_CARD.md) and [SHA256SUMS.txt](SHA256SUMS.txt) for provenance, license boundaries, and release checksums.

---

## Active Models

| Model | Artifact | Size (Raw / br11) | Params | Sample Rate | Speed / Target | License / Provenance |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Wave 3 `2A s5k_utmos`)* | `arbo_nano_sam_plus_int8.onnx` / `.pdn` | **5.26 MB** / **4.48 MB** br11 ONNX; **4.80 MB** / **2.69 MB** br11 `.pdn` (`-43.6%`) | `4.64M` (`4,636,518`) | 24 kHz mono | **44.5x RT** (`RTF 0.0225`, 1t CPU ORT) / **58.84x RT** WASM (`relaxed-simd`*) | Derived from `Paradee-8M v1.1` & `Ekam/Libra-TTS` (Apache-2.0); MIT code |
| **Arbo Nano** *(default, `2B s8k`)* | `arbo_nano_sam_int8.onnx` / `.pdn` | **2.72 MB** / **2.21 MB** br11 ONNX; **2.39 MB** / **1.50 MB** br11 `.pdn` (`-37.8%`) | `2.26M` (`2,263,734`) | 24 kHz mono | **50.3x RT** (`RTF 0.0199`, 1t CPU ORT) / **80.05x RT** WASM (`relaxed-simd`) | Derived from `Paradee-8M v1.1` & `Ekam/Libra-TTS` (Apache-2.0); MIT code |
| **Arbo Nano Tiny** *(`2C s6k`)* | `arbo_nano_sam_tiny_int8.onnx` / `.pdn` | **1.21 MB** / **0.90 MB** br11 ONNX; **0.94 MB** / **0.64 MB** br11 `.pdn` (`-34.2%`) | `0.88M` (`882,678`) | 24 kHz mono | **61.0x RT** (`RTF 0.0164`, 1t CPU ORT) / **164.88x RT** WASM (`relaxed-simd`) | Derived from `Paradee-8M v1.1` & `Ekam/Libra-TTS` (Apache-2.0); MIT code |
| **Nina v3.0** *(`nina` / `nina-v3`)* | `arbotts_v3_nina_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-nina-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.034** (4t CPU) | **Apache-2.0** (CC0 base `lj-med_1000.ckpt` + Apache-2.0 bilingual corpus) |
| **Omar v3.1** *(`omar` / `omar-v3`)* | `arbotts_v3_omar_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-omar-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.033** (4t CPU) | **Apache-2.0** (CC0 base `lj-med_1000.ckpt` + Apache-2.0 bilingual corpus) |
| **MCU Bilingual** *(`mcu` / `bilingual`)* | `mcu_bilingual_arbo_kokoro_745k_q8.bin` | **1.55 MB** (INT8 C99) | `1.56M` | 22.05 kHz | ESP32-S3, zero PSRAM | Embedded distilled student bundle |

*\*`Plus` WASM speed, TTFA, and peak streaming memory were measured on `s10k`, which has an identical `ParadeeE2E` compute graph to `s5k_utmos`.*

---

## Primary Benchmark (`ARBO-TTS-Bench-ID`)

All active models below were evaluated with the same scorer on all `120/120` utterances of **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** using **`faster-whisper large-v3-turbo`** and SpeechMOS **`utmos22_strong`**:

| Model | Artifact & Evaluation Path | Size (br11) | UTMOS | WER | CER | DSP Pass | Speed (CPU / WASM) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nina v3.0 FP32** | `.onnx` FP32 (22.05 kHz, 4t CPU) | `60.57 MB` raw | **3.652** `[3.610, 3.691]` | 6.68% | 1.35% | **120/120** | `RTF 0.034` |
| **Omar v3.1 FP32** | `.onnx` FP32 (22.05 kHz, 4t CPU) | `60.57 MB` raw | **3.241** `[3.199, 3.280]` | 9.13% | 1.98% | **120/120** | `RTF 0.033` |
| **Arbo Nano Plus** *(Wave 3 `s5k_utmos`)* | `.pdn` v1 `q45_ac_q6_head_q7out_f16n` *(PyTorch `.pdn` sim)* | **`2.69 MB`** | **3.202** | **4.34%** | 0.81% | **120/120** | `58.84x RT` WASM* |
| **Arbo Nano Plus** *(Wave 3 `s5k_utmos`)* | `.onnx` `q8` *(1t CPU ORT)* | `4.48 MB` | 3.154 | 4.43% | **0.76%** | **120/120** | `44.5x RT` (`RTF 0.0225`) |
| **Arbo Nano** *(default, `2B s8k`)* | `.pdn` v1 `q5_ac_q6_head_q7out` *(PyTorch `.pdn` sim)* | **`1.50 MB`** | **2.783** | 4.82% | **0.79%** | **120/120** | `80.05x RT` WASM |
| **Arbo Nano** *(default, `2B s8k`)* | `.onnx` `q8` *(1t CPU ORT)* | `2.21 MB` | 2.774 | **4.31%** | 0.80% | **120/120** | `50.3x RT` (`RTF 0.0199`) |
| **Arbo Nano Tiny** *(`2C s6k`)* | `.pdn` v1 `q55_ac_q6_head_q7out_f16n` *(PyTorch `.pdn` sim)* | **`0.64 MB`** | 2.594 | 5.41% | 1.12% | **120/120** | **`164.88x RT`** WASM |
| **Arbo Nano Tiny** *(`2C s6k`)* | `.onnx` `q8` *(1t CPU ORT)* | `0.90 MB` | **2.610** | 5.17% | 0.98% | **120/120** | `61.0x RT` (`RTF 0.0164`) |

> **Measurement disclosure:** `.onnx` rows were measured directly on 1-thread CPU `onnxruntime` (`q8`). Compressed `.pdn` v1 rows (`q45`/`q5`/`q55` fractional alphabets) were scored with a PyTorch quantized simulation matching the exact `.pdn` weight encoding. WASM throughput, TTFA, and peak streaming memory were measured on `arbo_wasm` v3.3.0 (`*` `Plus` WASM uses `s10k`, which has an identical graph shape to `s5k_utmos`).

All three Sam v3 End-to-End models recorded `0%` anomalies, truncations, and hallucinations on `ARBO-TTS-Bench-ID` (`120/120`). Legacy `faster-whisper small` evaluations (Nina v3.0 `16.36%`, Omar v3.1 `20.53%`, Nina v2.6 `18.52%`, Omar v2.7 `24.44%`) remain documented in [MODEL_CARD.md](MODEL_CARD.md).

---

## Arbo Nano Sam v3 End-to-End (Native 24 kHz, GPL-Free)

Sam v3 uses the single-graph **`ParadeeE2E`** architecture, removing the intermediate 80-dim `log_mel` spectrogram and stride-2 `mel_adapter` bottleneck. The acoustic latent `z` flows directly into an 80 fps `Conv1d` bridge and `SourceFilterHead2`.

In **`v3.3.0`**, three changes cut cold browser size by **34% to 44%** and raise WASM speed by **6x to 7x** without breaking the `ARBOPDN1` container format:

1. **Fractional `.pdn` v1 quantization (`ARBOPDN1`, zero format break):** Acoustic layers use compact fractional quantization alphabets (`q45` for `Plus`, `q5` for `Nano`, `q55` for `Tiny`) paired with `q6` head, `q7` output, and `f16` norms on `Plus` and `Tiny`. Because these alphabets store inside the existing `ARBOPDN1` format, Brotli-11 compression drops weight sizes sharply with no container break.
2. **`arbo_wasm` v3.3.0 DSP & SIMD overhaul:** Combines `i16` SIMD kernels, `O(1)` Dirichlet source generation, 2-real-FFT packing, and frame-level streaming (`arbo_stream_*`) for low time-to-first-audio (TTFA) and small peak memory.
3. **Arbo Nano Plus Wave 3 (`s5k_utmos`):** Upgrades `Plus` from `2A s10k` to Wave 3 `s5k_utmos`, lifting UTMOS from `3.097` to **`3.154`** (`.onnx` `q8`) / **`3.202`** (`.pdn` sim) while shrinking `.pdn` br11 from `4.78 MB` to **`2.69 MB` (`-43.6%`)**.

All three tiers emit **native 24 kHz mono** audio without `espeak-ng` and share the same MIT-licensed browser runtime:

- **`arbo-g2p` JS** (MIT): `27,894 B` (`27.9 kB` br11; `arbo_g2p.mjs` `6,577 B`, `arbo_g2p_data.json` `20,731 B`, `tokenizer.json` `586 B`), verified at **`1,080/1,080` parity**. Includes Indonesian acronym expansions (`NIB`, `KUR`, `PIRT`, `BPOM`, `SNI`) and keeps Indonesian `modal` and `model` protected from English G2P promotion.
- **`arbo_wasm` v3.3.0**: `arbo_wasm_relaxed.wasm` `227,003 B` raw / **`71,651 B` (`70.0 kB` br11)** and `arbo_wasm_simd128.wasm` `227,998 B` raw / **`71,660 B` (`70.0 kB` br11)**. Combined WASM + G2P overhead is **`99,545 B` (`99.5 kB` br11)**.

### Tier Breakdown, Streaming TTFA, and Cold Browser Stack (br11)

| Tier | `.pdn` v1 (Raw / gz9 / br11) | Delta vs. `v3.2.0` `.pdn` | Cold App br11 (`+99,545 B`) | WASM Throughput (`relaxed` / `simd128`) | Stream TTFA (Short / Long) | Stream Peak Mem |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(`2A Wave 3 s5k_utmos`, `4.64M`)* | `4,795,840 B` / `2,945,513 B` / **`2,690,439 B`** (`2.69 MB`) | **`-43.6%`** *(vs. `4.77 MB`)* | **`2.79 MB`** (`2,789,984 B`) | **`58.84x RT`** / `58.85x RT`\* | **`35.8 ms`** / `82.4 ms`\* | `20.3 MiB`\* |
| **Arbo Nano** *(default, `2B s8k`, `2.26M`)* | `2,389,936 B` / `1,614,376 B` / **`1,496,823 B`** (`1.50 MB`) | **`-37.8%`** *(vs. `2.41 MB`)* | **`1.60 MB`** (`1,596,368 B`) | **`80.05x RT`** / `80.84x RT` | **`20.5 ms`** / `49.6 ms` | `13.4 MiB` |
| **Arbo Nano Tiny** *(`2C s6k`, `0.88M`)* | `942,448 B` / `683,489 B` / **`636,511 B`** (`0.64 MB`) | **`-34.2%`** *(vs. `0.97 MB`)* | **`0.74 MB`** (`736,056 B`) | **`164.88x RT`** / `158.71x RT` | **`7.2 ms`** / `13.0 ms` | **`7.5 MiB`** |

*\*Measured on `s10k` (identical graph shape to `s5k_utmos`).*

ONNX INT8 (`q8`) CPU artifacts:
- **Plus (`s5k_utmos` `q8`):** `5,261,101 B` raw / `4,481,424 B` (`4.48 MB` br11), `44.5x RT` (`RTF 0.0225`).
- **Nano (`s8k` `q8`):** `2,717,785 B` raw / `2,209,537 B` (`2.21 MB` br11), `50.3x RT` (`RTF 0.0199`).
- **Tiny (`s6k` `q8`):** `1,210,380 B` raw / `898,093 B` (`0.90 MB` br11), `61.0x RT` (`RTF 0.0164`).

### Honest Tradeoffs

- **Plus (`2A Wave 3 s5k_utmos`)** closes most of the gap to `Omar v3.1` (`3.241` UTMOS) at `2.79 MB` cold browser size (`3.202` PyTorch `.pdn` sim / `3.154` ORT `q8`, `WER 4.34%–4.43%`, `CER 0.76%–0.81%`), while still trailing `Nina v3.0` (`3.652` UTMOS, `60.57 MB` FP32).
- **Nano (`2B s8k`, default)** delivers a balanced `1.60 MB` cold browser payload with `20.5 ms` short TTFA and `80.05x RT` WASM speed. Under `q5_ac_q6_head_q7out` `.pdn` sim, UTMOS holds at `2.783` (`+0.305` vs. old Wave 2 `voc11k` `2.478`), while WER shifts from `4.31%` (`q8` ONNX) to `4.82%` (`.pdn` sim).
- **Tiny (`2C s6k`)** brings the entire cold browser app down to **`0.74 MB` br11** (`0.64 MB` weights) with **`7.2 ms`** short TTFA and **`164.88x RT`** WASM speed. Naturalness (`UTMOS 2.594` `.pdn` sim / `2.610` `q8` ONNX) and error rates (`WER 5.41%` / `5.17%`, `CER 1.12%` / `0.98%`) lag behind `Plus` and `Nano`.

*Provenance:* Derived from `Paradee-8M v1.1` and `Ekam/Libra-TTS` (Apache-2.0). `arboTTS`, `arbo-g2p`, and `arbo_wasm` source code are MIT-licensed.

---

## ArboTTS v3 Commercial-Clean (22.05 kHz, Apache-2.0)

Both v3 voices ship as **FP32 ONNX (`60.57 MB` / `63,516,051 B`, `23.66M` params)** under **Apache-2.0**. They are trained from the Public Domain / CC0 base checkpoint `rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt` on dual-filtered Apache-2.0 bilingual Indonesian and ID-EN code-switching corpora.

- **Nina v3.0 (`nina` / `nina-v3`)**: `arbotts_v3_nina_fp32.onnx` ([HuggingFace `arbo-team/arbotts-nina-v3`](https://huggingface.co/arbo-team/arbotts-nina-v3)) • UTMOS `3.652 [3.610, 3.691]` • RTF `0.034` (4t CPU) • defaults: `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`.
- **Omar v3.1 (`omar` / `omar-v3`)**: `arbotts_v3_omar_fp32.onnx` ([HuggingFace `arbo-team/arbotts-omar-v3`](https://huggingface.co/arbo-team/arbotts-omar-v3)) • UTMOS `3.241 [3.199, 3.280]` • RTF `0.033` (4t CPU) • defaults: `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`.

Verify downloaded weights against [SHA256SUMS.txt](SHA256SUMS.txt). Full training lineage is in [MODEL_CARD.md](MODEL_CARD.md).

---

## MCU Bilingual (ESP32-S3, Zero PSRAM)

`mcu_bilingual_arbo_kokoro_745k_q8.bin` packs a distilled Indonesian and English student pipeline (`1.56M` params) into **`1.55 MB` INT8 C99** at **22.05 kHz**. It targets **ESP32-S3 microcontrollers with zero PSRAM** and embedded edge devices. English synthesis defaults to `speed=1.25` for relaxed pacing (`1.0` for Indonesian).

---

## Audio Samples

Listen directly to active 24 kHz and 22.05 kHz WAV samples stored in `examples/audio/`:

| Language | Voice / Prompt | Transcript | Audio |
| :--- | :--- | :--- | :--- |
| **ID** | **Arbo Nano Plus v3 E2E (24 kHz)** *(Greeting, GPL-Free)* | *"Selamat pagi Indonesia. Ini suara Arbo Nano Plus versi tiga, native dua puluh empat kilohertz, berjalan penuh di CPU dan browser tanpa ketergantungan GPL."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v3_24k_greeting.wav"></audio><br>[Play WAV](examples/audio/id_arbo_nano_plus_v3_24k_greeting.wav) |
| **ID-EN** | **Arbo Nano Plus v3 E2E (24 kHz)** *(Code-Switching & UMKM, GPL-Free)* | *"Halo tim, pengajuan NIB, BPOM, dan KUR modal usaha sudah masuk pipeline review, dan siap di-deploy ke production hari ini."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v3_24k_bilingual.wav"></audio><br>[Play WAV](examples/audio/id_arbo_nano_plus_v3_24k_bilingual.wav) |
| **ID-EN** | **Arbo Nano v3 E2E (24 kHz, 1.50 MB br11 `.pdn`)** *(Greeting, GPL-Free)* | *"Halo, ini suara Arbo Nano versi tiga, ukuran 2,4 megabyte di browser dengan WebAssembly dan mesin G2P mandiri."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_v3_24k_greeting.wav"></audio><br>[Play WAV](examples/audio/id_arbo_nano_v3_24k_greeting.wav) |
| **ID-EN** | **Arbo Nano Tiny v3 E2E (24 kHz, 0.64 MB br11 `.pdn`)** *(Greeting, GPL-Free)* | *"Halo, ini suara Arbo Nano Tiny, hanya satu megabyte di browser, cepat dan ringan untuk perangkat Anda."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_tiny_v3_24k_greeting.wav"></audio><br>[Play WAV](examples/audio/id_arbo_nano_tiny_v3_24k_greeting.wav) |
| **ID-EN** | **Nina v3.0 FP32** *(Bilingual Code-Switching, Apache-2.0)* | *"Halo tim, kita meeting sore ini untuk bahas release ke production. Tolong review commit-nya sebelum merge ke branch utama, oke?"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_bilingual_demo.wav"></audio><br>[Play WAV](examples/audio/id_nina_v3_bilingual_demo.wav) |
| **ID** | **Nina v3.0 FP32** *(Greeting, Apache-2.0)* | *"Selamat pagi Indonesia. ArboTTS versi tiga kini hadir dengan suara Nina bilingual dua puluh dua kilohertz yang jernih, alami, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_greeting.wav"></audio><br>[Play WAV](examples/audio/id_nina_v3_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Greeting)* | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Omar dua puluh dua kilohertz yang tegas, jernih, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_greeting.wav"></audio><br>[Play WAV](examples/audio/id_omar_22k_fp32_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Public News)* | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_news.wav"></audio><br>[Play WAV](examples/audio/id_omar_22k_fp32_news.wav) |

*Note: Sample clips above were recorded before the `v3.3.0` `.pdn` fractional compression and `Plus` `s5k_utmos` refresh; listen to live `v3.3.0` synthesis at **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)**.*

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

- **`arbotts.frontend.normalizer`** (`normalize_id_text`, `normalize_id_loanwords`): expands Rupiah amounts (`Rp 750.000`), percentages (`50%`), clock times (`09:30`, `pukul 14.00`), versions (`v2.7.1`), ordinals (`ke-2`), negative numbers (`-5`), phone numbers (`0812-3456-7890`), domain suffixes (`.id`, `.com`), acronyms (`API`, `OTP`, `QR`, `PDF`, `WIB`, `ISBN`, `WA`, `NIB`, `KUR`, `PIRT`, `BPOM`, `SNI`), and common tech loanwords (`email`, `website`, `invoice`, `dashboard`, `update`, `support`).
- **`arbotts.frontend.en_lexicon`**: protects common Indonesian words including `modal` and `model` from being promoted to English G2P during bilingual code-switching.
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

- `GET /` (Web UI Studio)
- `GET /health` (server health check)
- `GET /v1/speakers` (speaker profiles)
- `GET /v1/tiers` (available model tiers)
- `POST /v1/audio/speech` (OpenAI-compatible synthesis endpoint)
- `POST /v1/audio/clone` (reference-audio voice cloning endpoint)
- `GET /v1/audition/list` (audition sample list)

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

- **Source Code (`arbotts/`, `arbo-g2p`, `arbo_wasm`)**: [MIT License](LICENSE).
- **Arbo Nano Sam v3 End-to-End Models**: Derived from `Paradee-8M v1.1` and `Ekam/Libra-TTS` (Apache-2.0); GPL-free browser stack with zero `espeak-ng`.
- **Nina v3.0 & Omar v3.1 Weights (FP32 `60.57 MB`)**: **Apache-2.0** (CC0 base `en/en_US/ljspeech/medium/lj-med_1000.ckpt` + Apache-2.0 bilingual corpora). Mirrors: [arbo-team/arbotts-nina-v3](https://huggingface.co/arbo-team/arbotts-nina-v3), [arbo-team/arbotts-omar-v3](https://huggingface.co/arbo-team/arbotts-omar-v3).
- **Legacy v2.6 Nina & v2.7 Omar Weights**: **CC BY-NC-SA 4.0** (Non-Commercial).
- **External Python Phonemizer (`espeak-ng`)**: **GPL-3.0**, used only as an optional external runtime dependency for the 22.05 kHz VITS tiers.

Maintained by [ARBO-TEAM](https://github.com/ARBO-TEAM).

---

<details><summary>Legacy & Archive Tiers (v1, v2.x, Wave 2 & v3.2.0 Arbo Nano, Kokoro, Studio Clone)</summary>

These earlier tiers remain in the repository for compatibility and historical reference. No files or audio assets have been removed.

### Legacy Model Tiers

| Tier | Model File | Size | Params | Notes & License |
| :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(v3.2.0, `2A s10k`)* | `arbo_nano_sam_plus_int8.{onnx,pdn}` | `4.48 MB` br11 ONNX / `4.78 MB` br11 `.pdn` | `4.64M` | Superseded by `v3.3.0` Wave 3 `s5k_utmos` (`2.69 MB` br11 `.pdn`); UTMOS `3.097`, WER `4.28%`, CER `0.87%` |
| **Arbo Nano Plus v2** *(Wave 2 `s11k`)* | `arbo_nano_sam_plus_w2_ws11k_int8.onnx` | `8.09 MB` ONNX / `7.33 MB` br11 `.pdn` | `7.33M` | Superseded by Sam v3 E2E; UTMOS `3.046`, WER `4.29%`, CER `0.80%` |
| **Arbo Nano 2B** *(Wave 2 `voc11k`)* | `arbo_nano_sam_2b_w2_ws11k_int8.onnx` | `2.71 MB` ONNX / `2.41 MB` br11 `.pdn` | `2.24M` | Superseded by Sam v3 E2E `2B s8k`; UTMOS `2.478`, WER `4.09%`, CER `0.66%` |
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

- Arbo Nano Wave 2 legacy: [id_arbo_nano_plus_v2_24k_greeting.wav](examples/audio/id_arbo_nano_plus_v2_24k_greeting.wav), [id_arbo_nano_plus_v2_24k_bilingual.wav](examples/audio/id_arbo_nano_plus_v2_24k_bilingual.wav), [id_arbo_nano_2b_24k_browser.wav](examples/audio/id_arbo_nano_2b_24k_browser.wav)
- Nina 22.05 kHz legacy: [id_nina_22k_fp32_greeting.wav](examples/audio/id_nina_22k_fp32_greeting.wav), [id_nina_22k_fp32_news.wav](examples/audio/id_nina_22k_fp32_news.wav), [id_nina_22k_int8_summary.wav](examples/audio/id_nina_22k_int8_summary.wav)
- Omar 22.05 kHz INT8 legacy: [id_omar_22k_int8_summary.wav](examples/audio/id_omar_22k_int8_summary.wav)
- Standard v1 samples: [id_halo_pagi.wav](examples/audio/id_halo_pagi.wav), [id_berita_pasar.wav](examples/audio/id_berita_pasar.wav), [en_good_morning.wav](examples/audio/en_good_morning.wav), [en_lightweight.wav](examples/audio/en_lightweight.wav)

### Release History Summary

- **v1.0–v1.2:** Bilingual VITS base fine-tuning, CLI, e-pepet/e-taling lexicon, FastAPI Web UI Studio.
- **v2.0–v2.1:** Seven DSP speaker personas and ToneColorConverter zero-shot voice cloning.
- **v2.3–v2.5:** Kokoro ONNX 24 kHz tier and MCU Bilingual INT8 C99 (`1.55 MB`).
- **v2.6–v2.7:** Legacy Nina and Omar 22.05 kHz VITS tiers (`CC BY-NC-SA 4.0`) plus Indonesian normalizer.
- **v3.0–v3.1:** Commercial-Clean Apache-2.0 Nina v3.0 and Omar v3.1 FP32 weights verified on `ARBO-TTS-Bench-ID`.
- **v3.2.0:** Single-graph `ParadeeE2E` trio (`Plus` `2A s10k`, `Nano` `2B s8k`, `Tiny` `2C s6k`).
- **v3.3.0:** Fractional `.pdn` v1 compression (`-34.2%` to `-43.6%` br11 inside `ARBOPDN1`), `arbo_wasm` v3.3.0 (`i16` SIMD, `O(1)` Dirichlet, 2-real-FFT, frame streaming `arbo_stream_*`, `59x–165x RT`, `7.2–35.8 ms` TTFA), Wave 3 `Plus` `s5k_utmos`, and Indonesian `model` G2P protection.

</details>
