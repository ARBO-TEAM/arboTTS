# ArboTTS (v3.1) 🎙️🇮🇩🇬🇧

[English](README.md) | **Bahasa Indonesia**

[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![Bobot v3: Apache-2.0](https://img.shields.io/badge/Nina%20v3.0%20%26%20Omar%20v3.1-Apache--2.0%20(Commercial--Clean)-brightgreen.svg)](MODEL_CARD.md)
[![HuggingFace: Nina v3](https://img.shields.io/badge/HF-arbotts--nina--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-nina-v3)
[![HuggingFace: Omar v3](https://img.shields.io/badge/HF-arbotts--omar--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-omar-v3)
[![Benchmark: ARBO-TTS-Bench-ID](https://img.shields.io/badge/Benchmark-ARBO--TTS--Bench--ID%20(120)-blue.svg)](https://github.com/ARBO-TEAM/arbo-tts-bench-id)
[![Live Demo: GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20(WASM)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)
[![MCU Size: 1.55 MB](https://img.shields.io/badge/MCU%20Size-1.55%20MB%20INT8-brightgreen.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Nano Size: 8.6 MB](https://img.shields.io/badge/Nano%20Size-8.62%20MB-orange.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Inference: CPU](https://img.shields.io/badge/Inference-Pure%20CPU%20(RTF%200.033x)-purple.svg)](#-benchmark-terverifikasi-arbo-tts-bench-id)

> 🌐 **Coba Langsung (100% Client-Side WebAssembly)**: Dengarkan sintesis suara Bahasa Indonesia instan langsung di browser Anda tanpa server di **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)** (Source: [arbotts-demo](https://github.com/ARBO-TEAM/arbotts-demo)). Tanpa backend, tanpa API key, dan privasi penuh!

**ArboTTS** adalah mesin Text-to-Speech (TTS) bilingual (**Bahasa Indonesia & Bahasa Inggris**) ultra-ringan berbasis arsitektur **VITS**, **Kokoro**, **Paradee-8M**, serta **Piperlite C99 INT8** yang dioptimasi khusus untuk eksekusi CPU standalone dan mikrokontroler.

Pada **versi 3.1**, ArboTTS menghadirkan **kedua suara Bilingual 22.05 kHz Commercial-Clean (`Apache-2.0`, khusus FP32 `60.57 MB` / `63,516,051 byte`)** — **Nina `v3.0.0`** (`nina` / `nina-v3`, [HuggingFace](https://huggingface.co/arbo-team/arbotts-nina-v3)) dan **Omar `v3.1.0`** (`omar` / `omar-v3`, [HuggingFace](https://huggingface.co/arbo-team/arbotts-omar-v3)) — dilatih dari checkpoint dasar 100% Public Domain / CC0 (`rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt`) pada korpus bilingual Indonesia + campur-kode ID-EN berlisensi Apache-2.0. Pada suite penuh 120 kalimat **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** dengan frontend bilingual `v3.1.0`, **Nina `v3.0.0`** mencapai **UTMOS `3.652`**, **WER `16.36%`**, **CER `3.81%`** pada **RTF `0.034`**, sedangkan **Omar `v3.1.0`** (`ep1085`) mencapai **UTMOS `3.241`**, **WER `20.53%`**, **CER `5.15%`** pada **RTF `0.033`** (UTMOS 5 kalimat CS held-out `3.4350`, latensi CPU `123–241 ms`), melampaui bobot legacy `v2.6`/`v2.7` pada kealamian dan kejelasan pelafalan. **Nina legacy `v2.6.0`** (`nina-v2` / `nina-int8`) dan **Omar legacy `v2.7.0`** (`omar-v2` / `omar-int8`) tetap tersedia di bawah lisensi `CC BY-NC-SA 4.0` (Non-Komersial). Lihat [MODEL_CARD.md](MODEL_CARD.md) dan [SHA256SUMS.txt](SHA256SUMS.txt) untuk detail lisensi, silsilah pelatihan, dan verifikasi hash. Selain Nina dan Omar, ArboTTS menyediakan **Tier MCU Bilingual INT8 (~1.55 MB, 22.05 kHz)** tanpa PSRAM pada ESP32-S3, **Tier Nano Paradee-8M INT8 (8.62 MB, 24 kHz)** untuk WebAssembly & IoT, **Tier Kokoro ONNX 24 kHz**, **Zero-Shot Voice Cloning di CPU**, **Sintesis Studio Multi-Persona**, antarmuka **Web UI Studio**, dan endpoint **REST API kompatibel OpenAI**.

Didesain untuk kebutuhan produksi yang efisien, hemat daya, dan dapat berjalan mulus di laptop standar, mini PC, maupun server tanpa GPU.

---

## 🎭 Karakter Profil Suara Studio

ArboTTS v2.0 menyediakan 7 persona suara yang dikalibrasi ke dalam dua kelompok: **Persona Utama Pria** (sangat direkomendasikan untuk resonansi akustik dan ritme paling alami) serta **Persona Tambahan Wanita**:

### ⭐ Persona Utama Pria (Direkomendasikan)
| Persona | Gender | Karakter & Intonasi | Peruntukan Terbaik | Opsi CLI |
| :--- | :--- | :--- | :--- | :--- |
| **Arbo** | 👨 Pria | **Penyiar Berita Formal**<br>Berwibawa, konsonan letup tegas, resonansi dalam | Berita formal, pengumuman resmi, pidato | `-sp arbo` *(default)* |
| **Bimo** | 👨 Pria | **Baritone Berat & Berwibawa**<br>Resonansi dada tebal, berbobot, wibawa matang | Dokumenter, profil perusahaan, voiceover trailer | `-sp bimo` |
| **Dimas** | 👨 Pria | **Pria Muda Kasual & Energik**<br>Tempo dinamis, ramah, artikulasi konsonan letup jernih | Asisten pintar, podcast, video explainer modern | `-sp dimas` |
| **Danu** | 👨 Pria | **Narator Tenang & Santun**<br>Tekstur hangat, tempo lembut, intonasi menenangkan | Audiobook, meditasi, dongeng, pemandu museum | `-sp danu` |

### 👩 Persona Tambahan Wanita
| Persona | Gender | Karakter & Intonasi | Peruntukan Terbaik | Opsi CLI |
| :--- | :--- | :--- | :--- | :--- |
| **Arba** | 👩 Wanita | **Presenter Berita Profesional**<br>Artikulasi jernih, santun, lugas dengan kehangatan mid-range | Siaran berita, video korporat, laporan jurnalis | `-sp arba` |
| **Sita** | 👩 Wanita | **Asisten Interaktif Cerdas**<br>Ceria, bersahabat, tempo percakapan interaktif | Asisten virtual, CS bot, panduan aplikasi | `-sp sita` |
| **Maya** | 👩 Wanita | **Narator Tenang & Storyteller**<br>Lembut, santai, tekstur hangat dengan ritme halus | Audiobook, mediasi, dongeng, dokumenter | `-sp maya` |

---

## ⚡ Tingkatan Arsitektur Model (Model Tiers)

ArboTTS menyediakan tingkatan model untuk menyeimbangkan ketepatan akustik dengan ukuran memori dan latensi komputasi:

| Tier | Berkas Model | Ukuran (ONNX/C99) | Parameter | Konfigurasi Arsitektur & Lisensi | Rata-rata Latensi CPU / RTF | Target Penggunaan |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 🌺 **Nina v3.0 22.05 kHz (FP32)** *(`nina` / `nina-v3`, Apache-2.0)* | `arbotts_v3_nina_fp32.onnx` | **60.57 MB** | **23.66 M** | **Commercial-Clean** VITS Wanita Bilingual ID-EN (22.05 kHz, **khusus FP32**, Bench-ID UTMOS `3.652`, WER `16.36%`, **Apache-2.0**) | **0.034 RTF** (~112–155 ms CPU) | Aplikasi komersial, voiceover wanita bilingual ID-EN, desktop, server |
| 🎙️ **Omar v3.1 22.05 kHz (FP32)** *(`omar` / `omar-v3`, Apache-2.0)* | `arbotts_v3_omar_fp32.onnx` | **60.57 MB** | **23.66 M** | **Commercial-Clean** VITS Pria Bilingual ID-EN (22.05 kHz, **khusus FP32**, `ep1085`, Bench-ID UTMOS `3.241`, WER `20.53%`, CS5 UTMOS `3.4350`, **Apache-2.0**) | **0.033 RTF** (~123–241 ms CPU) | Aplikasi komersial, voiceover pria bilingual ID-EN, desktop, server |
| 🌺 **Nina Legacy 22.05 kHz (FP32)** *(`nina-v2`, v2.6, CC BY-NC-SA 4.0)* | `arbotts_v2_nina_fp32.onnx` | **60.57 MB** | **23.66 M** | VITS Wanita Legacy Indonesia (22.05 kHz, FP32, Bench-ID UTMOS `3.373`, WER `18.52%`, Non-Komersial) | 0.034 RTF | Kompatibilitas legacy non-komersial |
| 🌺 **Nina Legacy 22.05 kHz (INT8)** *(`nina-int8`, v2.6, CC BY-NC-SA 4.0)* | `arbotts_v2_nina_int8.onnx` | **18.43 MB** | **23.66 M** | VITS Wanita Legacy Indonesia (22.05 kHz, INT8 Quantized, `val_mos 3.4751`, 5-clip VO UTMOS `2.94`, Non-Komersial) | ~60–90 ms (0.015x RTF) | Deployment CPU ringan legacy non-komersial |
| 🎙️ **Omar Legacy 22.05 kHz (FP32)** *(`omar-v2`, v2.7, CC BY-NC-SA 4.0)* | `arbotts_v2_omar_fp32.onnx` | **60.57 MB** | **23.66 M** | VITS Pria Legacy Indonesia (22.05 kHz, FP32, Bench-ID UTMOS `3.019`, WER `24.44%`, Non-Komersial) | 0.037 RTF | Kompatibilitas legacy non-komersial |
| 🎙️ **Omar Legacy 22.05 kHz (INT8)** *(`omar-int8`, v2.7, CC BY-NC-SA 4.0)* | `arbotts_v2_omar_int8.onnx` | **18.43 MB** | **23.66 M** | VITS Pria Legacy Indonesia (22.05 kHz, INT8 Quantized, UTMOS sampel publik rata-rata `2.79` / puncak `3.12`, Non-Komersial) | ~60–90 ms (0.015x RTF) | Deployment CPU ringan legacy non-komersial |
| 🪶 **Arbo Nano Plus** *(Sam, Stage 2A v1 MP-INT8)* | `paradee_sam_2a_mp_int8.onnx` / `.pdn` | **8.09 MB** ONNX / **7.35 MB** br11 `.pdn` | **7.33 M** | Native 24 kHz mono, Bench-ID (Whisper large-v3-turbo): UTMOS `2.841`, WER `4.12%`, CER `0.76%`, DSP Pass `100.0%` (120/120) | **41.0x RT** (`RTF 0.0244`, 1-thread CPU ORT) | Desktop, server, edge CPU (24 kHz mono) |
| 🪶 **Arbo Nano** *(Sam, Stage 2B step 12,000 MP-INT8)* | `arbo_nano_sam_2b_int8.onnx` / `.pdn` | **2.71 MB** ONNX / **2.42 MB** br11 `.pdn` | **2.24 M** | Native 24 kHz mono, Bench-ID (Whisper large-v3-turbo): UTMOS `2.317`, WER `5.05%`, CER `0.84%`, DSP Pass `100.0%` (120/120) | **49.4x RT** (`RTF 0.0202`, 1-thread CPU ORT) / **8.97x RT** (Node v24 WASM relaxed-simd, 8.15s in 909.1 ms) | Browser WASM (bebas GPL, payload dingin `2.49 MB` br11), perangkat edge |
| 🪶 **Arbo Nano Tiny** *(Stage 2C)* | *Segera Hadir* | *`< 1 MB` br11* | *TBD* | Tier ultra-kompak native 24 kHz mono yang direncanakan (belum dilatih/dirilis) | *TBD* | Web bandwidth ultra-rendah & edge terbatas |
| ⚡ **MCU / Bilingual** *(v2.5)* | `mcu_bilingual_arbo_kokoro_745k_q8.bin` | **1.55 MB** | **1.56 M** | Distilled Kokoro + Arbo Student + Piperlite iSTFT (22.05 kHz, C99 INT8) | ~30–45 ms (0.015x RTF) | Mikrokontroler (ESP32-S3 zero PSRAM), IoT, perangkat edge tertanam |
| 🌸 **Kokoro ONNX** *(v2.3)* | `model_quantized.onnx` | **~88 MB** | **82 M** | StyleTTS 2 + iSTFTNet (24 kHz, INT8 Quantized) | ~400 ms (0.05x RTF) | Kualitas studio 24 kHz, zero aksen bule & Voice Cloning instan |
| 🎙️ **Studio Clone** | `Qwen3-SpeechLM` | **~550 MB** | **1.7 B (1.58-bit)** | Autoregressive Neural Codec Speech LM | Sub-detik (GPU RTX) / ~1.0x RTF | Kloning suara murni (timbre vokal + intonasi asli) |
| 🚀 **Standard** *(Default)* | `arbotts_v1.onnx` | **60.57 MB** | **23.66 M** | Hidden 192, Filter 768, 6 Layers, ResBlock1 | ~100–140 ms (0.025x RTF) | Produksi studio, desktop, server |
| ⚡ **Small** | `arbotts_small.onnx` | **31.29 MB** | **8.39 M** | Hidden 128, Filter 512, 4 Layers, ResBlock2 | ~45–65 ms (0.012x RTF) | Chatbot interaktif, aplikasi edge, server hemat RAM |
| 🪶 **Tiny** *(Roadmap)* | `arbotts_tiny.onnx` | *~12.8 MB* | *~3.65 M* | Hidden 96, Filter 256, 3 Layers, ResBlock2 | ~20–30 ms (0.006x RTF) | Raspberry Pi, IoT, perangkat wearable & mobile |

---

## 📈 Benchmark Terverifikasi (`ARBO-TTS-Bench-ID`)

Dievaluasi pada seluruh `120/120` kalimat dari **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** (`faster-whisper` `small` CUDA, SpeechMOS `utmos22_strong`, CPU `num_threads=4`, 95% bootstrap CI):

| Model | Lisensi | UTMOS (95% CI) | WER Best | CER Best | DSP Pass | Anomaly | RTF (CPU) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArboTTS-v3.0-Nina-FP32`** *(frontend v3.1.0)* | **Apache-2.0** | **3.652 [3.610, 3.691]** | **16.36%** | **3.81%** | **100.0%** | **0.0%** | **0.034** |
| **`ArboTTS-v3.1-Omar-FP32`** *(`ep1085`, frontend v3.1.0)* | **Apache-2.0** | **3.241 [3.199, 3.280]** | **20.53%** | **5.15%** | **100.0%** | **0.0%** | **0.033** |
| `ArboTTS-v2.6-Nina-FP32` *(Legacy)* | CC BY-NC-SA 4.0 | 3.373 [3.336, 3.413] | 18.52% | 4.68% | 100.0% | 0.0% | 0.034 |
| `ArboTTS-v2.7-Omar-FP32` *(Legacy)* | CC BY-NC-SA 4.0 | 3.019 [2.968, 3.073] | 24.44% | 6.40% | 100.0% | 0.0% | 0.037 |

- **Mirror HuggingFace:** [arbo-team/arbotts-nina-v3](https://huggingface.co/arbo-team/arbotts-nina-v3) (`v3.0.0`, FP32 `60.57 MB`) • [arbo-team/arbotts-omar-v3](https://huggingface.co/arbo-team/arbotts-omar-v3) (`v3.1.0`, FP32 `60.57 MB`)

---

## 🪶 Arbo Nano (Native 24 kHz, Bebas GPL)

> **Native 24 kHz Mono & Stack Browser Bebas GPL:** Seluruh model Arbo Nano menghasilkan audio **native 24 kHz mono** tanpa `espeak-ng`. Stack browser menggabungkan **`arbo-g2p` JS** (`19.7 kB` br11 / `19,680 B`, uji paritas `1,080/1,080`, MIT), **`arbo_wasm`** (`52.0 kB` br11 relaxed-simd / `52.1 kB` br11 simd128), dan **`arbo-nano-sam` `.pdn`** (`2.42 MB` br11 / `2,418,668 B`) dengan total payload dingin model + engine + G2P **`2.49 MB` br11** (`2,491,623 B`).

| Tier | Parameter | Ukuran ONNX | Ukuran `.pdn` v1 (Raw / br11) | Kecepatan | `ARBO-TTS-Bench-ID` (120 kalimat, Whisper large-v3-turbo) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Sam, Stage 2A v1 MP-INT8)* | `7.33M` | `8.09 MB` (`paradee_sam_2a_mp_int8.onnx`) | `8.08 MB` raw / **`7.35 MB` br11** (`8,084,944 B` / `7,346,649 B`) | **`41.0x RT`** (`RTF 0.0244`, 1-thread CPU ORT) | UTMOS **`2.841`**, WER **`4.12%`**, CER **`0.76%`**, DSP Pass **`100.0%`** (120/120) | Siap |
| **Arbo Nano** *(Sam, Stage 2B step 12,000 MP-INT8)* | `2.24M` | `2.71 MB` (`arbo_nano_sam_2b_int8.onnx` / lokal: `arbo_nano_sam_2b_12k_int8.onnx`) | `2.64 MB` raw / **`2.42 MB` br11** (`2,644,640 B` / `2,418,668 B`) | **`49.4x RT`** (`RTF 0.0202`, 1-thread CPU ORT) / **`8.97x RT`** (Node v24 1-thread WASM relaxed-simd, 8.15s in 909.1 ms) | UTMOS **`2.317`**, WER **`5.05%`**, CER **`0.84%`**, DSP Pass **`100.0%`** (120/120) | Siap |
| **Arbo Nano Tiny** *(Stage 2C)* | *TBD* | *TBD* | *Target `< 1 MB` br11* | *TBD* | *TBD* | **Segera Hadir** |

*Provenansi:* Arbo Nano memberikan kredit provenansi Apache-2.0 kepada `Paradee-8M v1.1` dan `Ekam/Libra-TTS`, sedangkan kode sumber `arboTTS` dan `arbo-g2p` berlisensi MIT. Lihat [MODEL_CARD.md](MODEL_CARD.md) untuk rincian lengkap.

---

## 🎧 Sampel Suara (Dengarkan Langsung)

Anda dapat langsung mendengarkan contoh audio hasil sintesis di bawah ini:

| Bahasa | Konteks | Teks Kalimat | Pemutar Audio & Tautan |
| :--- | :--- | :--- | :--- |
| 🇮🇩🇬🇧 **ID-EN** | **Nina v3.0 FP32 (Bilingual Code-Switching, Apache-2.0)** | *"Halo tim, kita meeting sore ini untuk bahas release ke production. Tolong review commit-nya sebelum merge ke branch utama, oke?"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_bilingual_demo.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_nina_v3_bilingual_demo.wav) |
| 🇮🇩 **ID** | **Nina v3.0 FP32 (Sapaan, Apache-2.0)** | *"Selamat pagi Indonesia. ArboTTS versi tiga kini hadir dengan suara Nina bilingual dua puluh dua kilohertz yang jernih, alami, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_greeting.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_nina_v3_greeting.wav) |
| 🇮🇩 **ID** | **Omar 22.05 kHz FP32 (Sapaan)** | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Omar dua puluh dua kilohertz yang tegas, jernih, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_greeting.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_omar_22k_fp32_greeting.wav) |
| 🇮🇩 **ID** | **Omar 22.05 kHz FP32 (Berita Publik)** | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_news.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_omar_22k_fp32_news.wav) |
| 🇮🇩 **ID** | **Omar 22.05 kHz INT8 (Ringan 18.43 MB)** | *"Satu sistem suara yang konsisten dari perangkat ringan hingga layanan server. Lebih jernih, hemat memori, dan siap dikembangkan kapan saja."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_int8_summary.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_omar_22k_int8_summary.wav) |
| 🇮🇩 **ID** | **Nina 22.05 kHz FP32 (Sapaan)** | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Nina dua puluh dua kilohertz yang jernih, ringan, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_22k_fp32_greeting.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_nina_22k_fp32_greeting.wav) |
| 🇮🇩 **ID** | **Nina 22.05 kHz FP32 (Berita Publik)** | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_22k_fp32_news.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_nina_22k_fp32_news.wav) |
| 🇮🇩 **ID** | **Nina 22.05 kHz INT8 (Ringan 18.43 MB)** | *"Satu sistem suara yang konsisten dari perangkat ringan hingga layanan server. Lebih jernih, hemat memori, dan siap dikembangkan kapan saja."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_22k_int8_summary.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_nina_22k_int8_summary.wav) |
| 🇮🇩 **ID** | **Sapaan Pagi (Penyiar Berita)** | *"Halo, selamat pagi, Indonesia. Awali hari Seninmu dengan penuh ceria!"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_halo_pagi.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_halo_pagi.wav) |
| 🇮🇩 **ID** | **Berita Formal** | *"Harga beras medium di pasar tradisional mencapai empat belas ribu rupiah per kilogram hari ini."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_berita_pasar.wav"></audio><br>[🔊 Putar WAV](examples/audio/id_berita_pasar.wav) |
| 🇬🇧 **EN** | **Sapaan Bahasa Inggris** | *"Good morning, and welcome to ArboTTS. Have a wonderful and productive day!"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/en_good_morning.wav"></audio><br>[🔊 Putar WAV](examples/audio/en_good_morning.wav) |
| 🇬🇧 **EN** | **Penjelasan Teknis** | *"ArboTTS is an ultra lightweight text to speech model running entirely on CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/en_lightweight.wav"></audio><br>[🔊 Putar WAV](examples/audio/en_lightweight.wav) |

---

## ✨ Fitur Utama

- 🎭 **Dukungan Multi-Persona Studio (v2.0)**: Beralih instan antar 7 karakter suara terkalibrasi (**Arbo**, **Bimo**, **Dimas**, **Danu**, **Arba**, **Sita**, **Maya**) untuk berita formal, baritone berbobot, kasual, asisten interaktif, dan narasi santai.
- 🧬 **Zero-Shot Voice Cloning di CPU (v2.1)**: Mentransfer warna suara pengguna secara instan dari sampel audio referensi singkat (< 10 detik) dengan ToneColorConverter, mendukung base engine Standard (60 MB) maupun Small (31 MB) secara real-time.
- 🌐 **Web UI Studio & REST API Interaktif**: Studio berbasis web lokal di `http://localhost:8000` dengan tab khusus Voice Cloning serta endpoint streaming `/v1/audio/speech` kompatibel standar OpenAI.
- ⚡ **Ultra-Cepat di CPU (RTF 0.025x)**: Menghasilkan 5 detik audio dalam waktu **~120-140 milidetik** di CPU laptop standar (>35x lebih cepat dari waktu nyata).
- 🪶 **Model Ultra-Kompak (~60 MB)**: Total hanya **23.66 juta parameter** (ukuran file ONNX **60.57 MB**). Hemat penyimpanan dan memori RAM (< 150 MB).
- 🇮🇩🇬🇧 **Dukungan Bilingual (ID + EN)**: Artikulasi fasih bahasa Indonesia berkarakter penyiar serta sintesis bahasa Inggris yang jernih.
- 🎙️ **Karakter Suara Penyiar Berwibawa**: Mengadopsi timbre penyiar berita pria (*broadcast announcer*) dengan intonasi dan ritme suku kata yang tegas dan alami.
- 📦 **Zero-Config Auto Downloader**: Mengunduh bobot model ONNX secara otomatis dari GitHub Releases pada pemanggilan pertama ke folder cache lokal (`~/.cache/arbotts/`).
- 🛡️ **Mandiri Tanpa PyTorch saat Inferensi**: Mode produksi hanya memerlukan pustaka ringan (`onnxruntime`, `numpy`, `soundfile`).
- 🔒 **Aman Lisensi & TOS**: Bobot suara dihasilkan melalui adaptasi morfologis akustik (*acoustic morphing* -2.0 semitone + *transformative vocoder distillation*), bebas dari risiko kloning suara mentah pihak ketiga.

---

## 📊 Spesifikasi Model & Parameter

| Komponen Arsitektur | Jumlah Parameter | Persentase | Fungsi |
| :--- | :--- | :--- | :--- |
| **Normalizing Flow (`flow`)** | 8,076,144 (8.08 M) | 34.1% | Transformasi distribusi representasi laten fonem ke spektrogram mel |
| **Text Encoder (`enc_p`)** | 6,341,760 (6.34 M) | 26.8% | Pemrosesan teks dan representasi fonem multibahasa |
| **HiFi-GAN Vocoder (`dec`)** | 1,664,768 (1.66 M) | 7.0% | Sintesis gelombang suara (*waveform*) beresolusi tinggi (ResBlock2) |
| **Duration Predictor (`dp`)** | 1,317,168 (1.32 M) | 5.6% | Prediksi durasi dan ritme pengucapan suku kata |
| **Total Parameter** | **23,663,792 (23.66 M)** | **100%** | **Arsitektur End-to-End VITS Standalone** |

### Metrik Akustik & Performa
- **Format Model**: Standalone ONNX (Opset 15)
- **Ukuran File**: `63,516,051 bytes` (~60.57 MB)
- **Frekuensi Sampling**: `22,050 Hz` (16-bit PCM Mono)
- **Konsumsi RAM**: `< 150 MB`
- **Latensi Rata-Rata CPU**: `~100–140 ms` per kalimat (RTF 0.025x)

---

## 🚀 Cara Instalasi

### 1. Dari Source
```bash
git clone https://github.com/ARBO-TEAM/arboTTS.git
cd arboTTS
pip install -e .
```

### 2. Kebutuhan Sistem
ArboTTS menggunakan pustaka fonemizer `espeak-ng`. Pastikan `espeakng-loader` atau `espeak-ng` terpasang di sistem:
```bash
pip install espeakng-loader phonemizer
```

---

## 💻 Cara Penggunaan

### Menggunakan Python API
Sintesis suara alami dalam Bahasa Indonesia atau Bahasa Inggris hanya dengan beberapa baris kode:

```python
from arbotts import ArboTTS

# Inisialisasi synthesizer (Tingkat Standard default, atau opsi tier="nina" / "omar" / "nina-v2" / "omar-v2" / "small")
tts_standard = ArboTTS(tier="standard")  # 60.57 MB - Full Fidelity Studio
tts_small = ArboTTS(tier="small")        # 31.29 MB - Distilled Sangat Cepat

# 🌺 Tier Nina v3.0 22.05 kHz (Apache-2.0 Commercial-Clean Bilingual ID-EN Wanita, khusus FP32 60.57 MB)
tts_nina = ArboTTS(tier="nina")  # atau tier="nina-v3"
tts_nina.speak(
    text="Halo tim, kita meeting sore ini untuk bahas release ke production, oke?",
    output_file="nina_v3_fp32.wav",
    lang="id",
    speed=1.0,
)

# 🎙️ Tier Omar v3.1 22.05 kHz (Apache-2.0 Commercial-Clean Bilingual ID-EN Pria, khusus FP32 60.57 MB)
tts_omar = ArboTTS(tier="omar")  # atau tier="omar-v3"
tts_omar.speak(
    text="Halo tim, pipeline deployment sudah lulus review dan siap release ke production hari ini.",
    output_file="omar_v3_fp32.wav",
    lang="id",
    speed=1.0,
)

# Tier legacy v2.6/v2.7 (CC BY-NC-SA 4.0 Non-Komersial): "nina-v2", "nina-int8", "omar-v2", "omar-int8"
tts_omar_v2 = ArboTTS(tier="omar-v2")
tts_omar_v2.speak(
    text="Versi legacy dua koma tujuh tetap tersedia untuk kompatibilitas non-komersial.",
    output_file="omar_v2_fp32.wav",
    lang="id",
    speed=1.0,
)

# 🇮🇩 Sintesis Bahasa Indonesia dengan persona utama
tts_standard.speak(
    text="Halo, selamat pagi, Indonesia. Awali hari Seninmu dengan penuh ceria!",
    output_file="halo_id.wav",
    speaker="arbo",
    lang="id",
    speed=0.85,
)

# ⚡ Sintesis cepat dengan Small tier
tts_small.speak(
    text="Sistem siap melayani permintaan pengguna dengan latensi ultra rendah.",
    output_file="jawaban_cepat.wav",
    speaker="arbo",
    lang="id",
    speed=0.85,
)

# 🪶 Sintesis ultra-kompak 24 kHz dengan Nano Tier (Paradee-8M, ~8.6 MB INT8, zero-dependency)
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
    lang="en",  # Otomatis menyesuaikan tempo speed=1.25 untuk ritme alami
)

# 🌸 Sintesis studio 24 kHz dengan Kokoro ONNX tier (~88 MB, INT8)
tts_kokoro = ArboTTS(tier="kokoro")
tts_kokoro.speak(
    text="Halo, selamat pagi Indonesia. Suara ini sangat jernih dan bebas aksen asing.",
    output_file="kokoro_output.wav",
    speaker="arbo",
)

# 🇬🇧 Sintesis Bahasa Inggris
tts_standard.speak(
    text="Good morning, and welcome to ArboTTS. Have a wonderful and productive day!",
    output_file="welcome_en.wav",
    speaker="arbo",
    lang="en",
    speed=0.85,
)

# 🎙️ Kloning Suara Murni (~550MB Studio Clone Tier)
# Otomatis menyalin warna suara dan intonasi percakapan tanpa perlu memilih persona dasar:
tts = ArboTTS(tier="studio_clone")
audio, latency_ms = tts.clone(
    text="Halo bro, ini hasil kloning suara saya sendiri menggunakan arboTTS.",
    reference="path/to/suara_saya.wav",
)
```

### Normalisasi Teks Indonesia & Kamus Fonetik (`v2.7.2`)
Untuk tier native 22.05 kHz (`nina`, `nina-int8`, `omar`, `omar-int8`), ArboTTS otomatis menjalankan normalisasi teks Indonesia, fonemisasi kalimat utuh, dan perbaikan pelafalan e-pepet vs e-taling sebelum sintesis:

- **`arbotts.frontend.normalizer` (`normalize_id_text`, `normalize_id_loanwords`)**: Mengubah nominal Rupiah (`Rp 750.000`), persentase (`50%`), jam (`09:30`, `pukul 14.00`), versi (`v2.7.1`), ordinal (`ke-2`), angka negatif (`-5`), nomor telepon per digit (`0812-3456-7890`), domain (`.id`, `.com`), singkatan (`API`, `OTP`, `QR`, `PDF`, `WIB`, `ISBN`, `WA`), dan kata serapan teknis (`email`, `website`, `invoice`, `dashboard`, `update`, `support`).
- **`arbotts.frontend.lexicon` (`resolve_indonesian_phonemes`, `PEPET_ROOTS`, `OPEN_E_EXCEPTIONS`)**: Otomatis memperbaiki kesalahan `espeak-ng` antara e-pepet `/ə/` (misalnya `rendam`, `merendam`, `teman`, `sepeda`) dan e-taling akhir kata `/e/` (misalnya `sate`, `kafe`, `tempe`), sambil menjaga kata serapan Inggris berakhiran `-e` mati (`website`, `invoice`, `code`).

Anda juga dapat memanggil atau menguji hasilnya langsung lewat Python:

```python
from arbotts.frontend import normalize_id_text, normalize_id_loanwords
from arbotts.frontend.lexicon import resolve_indonesian_phonemes, PEPET_ROOTS

teks_bersih = normalize_id_text("Diskon 50% mulai 09:30 WIB, cek invoice di website kami.")
# -> "Diskon lima puluh persen mulai sembilan tiga puluh we i be, cek invois di websait kami."

fonem_rapi = resolve_indonesian_phonemes("rendam", "rˈɛndam")
# -> "rˈəndam" (otomatis memakai e-pepet /ə/)
```

### Menggunakan Command Line (CLI)
Setelah terinstal, perintah `arbotts` dapat langsung dipanggil dari terminal / CMD:

```bash
# 🇮🇩 Sintesis Bahasa Indonesia dengan Standard tier (default)
arbotts "Halo, selamat datang di ArboTTS!" -o halo_id.wav -l id

# 🌺 Tier Nina v3.0 22.05 kHz (Apache-2.0 Commercial-Clean Bilingual ID-EN Wanita, khusus FP32 60.57 MB)
arbotts "Halo tim, kita meeting sore ini untuk bahas release ke production, oke?" --tier nina -s 1.0 -o nina_v3_fp32.wav
arbotts "Halo, ini suara Nina versi tiga bilingual." --tier nina-v3 -s 1.0 -o nina_v3_alias.wav

# 🎙️ Tier Omar v3.1 22.05 kHz (Apache-2.0 Commercial-Clean Bilingual ID-EN Pria, khusus FP32 60.57 MB)
arbotts "Halo tim, pipeline deployment siap release ke production hari ini." --tier omar -s 1.0 -o omar_v3_fp32.wav
arbotts "Halo, ini suara Omar versi tiga koma satu bilingual." --tier omar-v3 -s 1.0 -o omar_v3_alias.wav

# Tier legacy v2.6 Nina & v2.7 Omar (CC BY-NC-SA 4.0 Non-Komersial):
arbotts "Halo, ini suara Nina legacy versi dua koma enam." --tier nina-v2 -s 1.0 -o nina_v2_fp32.wav
arbotts "Halo, ini suara Nina legacy delapan belas megabita." --tier nina-int8 -s 1.0 -o nina_int8.wav
arbotts "Halo, ini suara Omar legacy versi dua koma tujuh." --tier omar-v2 -s 1.0 -o omar_v2_fp32.wav
arbotts "Halo, ini suara Omar legacy delapan belas megabita." --tier omar-int8 -s 1.0 -o omar_int8.wav

# 🪶 Sintesis ultra-kompak dengan Nano tier (Paradee-8M ~8.6 MB INT8)
arbotts "Halo, ini suara Paradee delapan megabita ArboTTS." --tier nano -o nano_out.wav

# ⚡ Sintesis ultra-ringan bilingual MCU (~1.55 MB INT8 C99)
arbotts "Halo selamat pagi dunia." --tier mcu -l id -o mcu_id.wav
arbotts "Hello world, bilingual English speech on microcontroller." --tier mcu -l en -o mcu_en.wav

# ⚡ Sintesis cepat dengan Small tier
arbotts "Proses selesai dalam waktu sekejap." --tier small -o small_out.wav

# 🎙️ Zero-Shot Voice Cloning via CLI
arbotts "Halo teman-teman, ini rekaman suara saya sendiri." -ref path/to/suara.wav -o clone_out.wav

# 🇬🇧 Sintesis Bahasa Inggris
arbotts "Good morning, welcome to ArboTTS!" -o welcome_en.wav -l en

# Menyetel tempo bicara dan speaker persona (misal bimo untuk suara baritone)
arbotts "Harga beras medium di pasar tradisional stabil hari ini." -sp bimo -s 0.85 -o berita.wav
```

### 🌐 Web UI Studio & REST API Kompatibel OpenAI
Jalankan studio antarmuka web lokal hanya dengan satu perintah:

```bash
arbotts serve --port 8000
```

Buka `http://localhost:8000` di browser untuk mengetik kalimat, beralih tier model (**Standard 60MB** vs **Small 31MB**), memilih profil suara (**Arbo**, **Bimo**, **Dimas**, **Danu**, **Arba**, **Sita**, **Maya**), menyetel tempo, dan mendengarkan hasil audio langsung.

#### Kompatibilitas Endpoint OpenAI TTS
ArboTTS menyediakan endpoint standar `/v1/audio/speech` yang kompatibel dengan protokol OpenAI Text-to-Speech:

```bash
curl http://localhost:8000/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "input": "Halo, selamat pagi, Indonesia!",
    "voice": "arbo",
    "tier": "small",
    "speed": 0.85
  }' \
  --output pidato.wav
```

#### Endpoint Kloning Suara (Zero-Shot Voice Cloning)
Kloning karakter suara pengguna secara instan dengan mengunggah sampel referensi suara:

```bash
curl -X POST http://localhost:8000/v1/audio/clone \
  -F "file=@recordings/user_ref.wav" \
  -F "text=Halo semuanya, ini suara saya hasil kloning dengan ArboTTS!" \
  -F "tier=standard" \
  --output suara_kloning.wav
```

---

## 💡 Tips Artikulasi & Tempo Bicara

1. **Pengaturan Tempo Bicara (`speed`)**:
   - `speed = 0.85` *(Default)*: Tempo ideal pembawa berita (artikulasi tegas, konsonan letup seperti [g], [b], [d] terdengar sangat jelas).
   - `speed = 1.00`: Tempo percakapan kasual yang cepat (~185 kata per menit).
   - `speed = 0.75`: Tempo narasi tenang / audiobook.
2. **Penggunaan Tanda Baca Alami**:
   - Tambahkan koma `,` pada frasa sapaan atau klausa jeda napas (contoh: *"Halo, selamat pagi, Indonesia."* vs *"Halo selamat pagi Indonesia"*). Koma memberikan jeda akustik alami 250–350 ms yang membuat intonasi terdengar luwes.

---

## 📁 Struktur Repositori

```text
arboTTS/
├── arbotts/                # Pustaka utama Python
│   ├── downloader.py       # Auto-downloader bobot model dari GitHub Releases
│   ├── synthesizer.py      # Engine studio definisi tinggi & ONNX Runtime CPU
│   ├── morpher.py          # Resep transformasi akustik DSP per persona
│   ├── server.py           # Web UI Studio & REST API kompatibel OpenAI
│   ├── cli.py              # CLI runner (perintah 'arbotts')
│   ├── vc/                 # Engine konversi suara ToneColorConverter
│   └── frontend/           # Pemrosesan teks dan pemetaan fonem bilingual
├── configs/
│   └── speakers.json       # Profil speaker & resep DSP terkalibrasi
├── examples/               # Skrip contoh penggunaan
│   ├── audio/              # Sampel WAV hasil generate untuk showcase
│   └── quickstart.py       # Contoh sintesis end-to-end bilingual
├── tools/                  # Script pendukung & kloning suara
│   ├── infer_onnx.py       # Standalone ONNX inference runner
│   ├── eval_voice_conversion.py # Evaluasi konversi suara CPU
│   ├── export_vc_onnx.py   # Eksportir voice converter ke ONNX
│   └── quantize_vc.py      # Skrip kuantisasi dinamis INT8
├── training/               # Skrip pelatihan & transfer learning
│   ├── train_finetune_vits.py # Script fine-tuning VITS dengan anti-NaN clamp
│   └── benchmark_vits_ft.py   # Suite evaluasi metrik akustik broadcast
├── arbotts_v1.onnx.json    # Konfigurasi fonem dan parameter inferensi
├── pyproject.toml          # Konfigurasi build package
├── Makefile                # Shortcut perintah umum pengembang
└── README.md
```

---

## 🗺️ Roadmap Pengembangan

- [x] v1.0: Model VITS Base Fine-Tuning + Standalone ONNX CPU Export (60 MB).
- [x] v1.0: Auto-Downloader dari GitHub Releases & CLI interface.
- [x] v1.0: Showcase Pemutar Audio langsung di README.
- [x] v1.1: Integrasi kamus leksikal e-pepet / e-taling otomatis (akurasi 97.3%).
- [x] v1.2: Antarmuka Web UI Studio lokal & REST API (FastAPI) siap pakai.
- [x] v2.0: Arsitektur Multi-Speaker Studio Resolusi Tinggi (7 Karakter: Arbo, Bimo, Dimas, Danu, Arba, Sita, Maya + Web UI Studio).
- [x] v2.1: Kloning Suara Zero-shot (ToneColorConverter) dengan Base Engine Multi-Tier, Unggah Audio di Web UI Studio, dan Optimasi FP16/INT8 CPU.
- [x] v2.6 / v2.7: Tier VITS Native Indonesia 22.05 kHz (Nina & Omar) + normalizer Indonesia, kamus fonetik, dan frontend bilingual ID-EN.
- [x] v3.0: Nina Bilingual Commercial-Clean FP32 (`arbotts_v3_nina_fp32.onnx`, Apache-2.0, base Public Domain + korpus bilingual Apache-2.0).
- [x] v3.1: Omar Bilingual Commercial-Clean FP32 (`arbotts_v3_omar_fp32.onnx`, Apache-2.0, base Public Domain + korpus bilingual Apache-2.0) + frontend bilingual `v3.1.0` & verifikasi `ARBO-TTS-Bench-ID`.

---

## 📄 Lisensi, Model Card & Integritas

ArboTTS memisahkan secara jelas lisensi kode sumber, bobot model, dan dependensi runtime eksternal. Lihat **[MODEL_CARD.md](MODEL_CARD.md)** untuk detail silsilah lengkap dan **[SHA256SUMS.txt](SHA256SUMS.txt)** untuk verifikasi hash rilis:

- **Kode Sumber (`arbotts/`)**: [MIT License](LICENSE) (penggunaan komersial diizinkan).
- **Bobot Nina `v3.0.0` (`arbotts_v3_nina_fp32.onnx`) & Omar `v3.1.0` (`arbotts_v3_omar_fp32.onnx`) (khusus FP32 `60.57 MB`)**: **Apache-2.0** (100% Commercial-Clean — base Public Domain / CC0 `en/en_US/ljspeech/medium/lj-med_1000.ckpt` + korpus bilingual Apache-2.0; mirror di [HuggingFace Nina v3](https://huggingface.co/arbo-team/arbotts-nina-v3) dan [HuggingFace Omar v3](https://huggingface.co/arbo-team/arbotts-omar-v3)).
- **Bobot Legacy `v2.6.0` Nina (`nina-v2`, `nina-int8`) & `v2.7.0` Omar (`omar-v2`, `omar-int8`)**: **CC BY-NC-SA 4.0** (Non-Komersial).
- **Fonemizer Runtime Eksternal (`espeak-ng`)**: **GPL-3.0** (dependensi runtime terpisah yang dipanggil lewat `phonemizer`; distribusi komersial wajib mematuhi GPL-3.0 atau mengganti backend G2P).

Dikelola dan dikembangkan oleh [ARBO-TEAM](https://github.com/ARBO-TEAM). Kontribusi, perbaikan issue, dan pull request sangat disambut!
