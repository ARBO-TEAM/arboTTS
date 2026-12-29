# ArboTTS

[English](README.md) | **Bahasa Indonesia**

[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![Bobot v3: Apache-2.0](https://img.shields.io/badge/Nina%20v3.0%20%26%20Omar%20v3.1-Apache--2.0%20(Commercial--Clean)-brightgreen.svg)](MODEL_CARD.md)
[![HuggingFace: Nina v3](https://img.shields.io/badge/HF-arbotts--nina--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-nina-v3)
[![HuggingFace: Omar v3](https://img.shields.io/badge/HF-arbotts--omar--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-omar-v3)
[![HuggingFace: Arbo Nano 24k](https://img.shields.io/badge/HF-arbo--nano--sam--24k-ffd21e.svg)](https://huggingface.co/arbo-team/arbo-nano-sam-24k)
[![Arbo Nano: 2.41 MB br11](https://img.shields.io/badge/Arbo%20Nano-2.41%20MB%20br11-orange.svg)](#arbo-nano-native-24-khz-bebas-gpl)
[![Browser Stack: 2.49 MB br11](https://img.shields.io/badge/Browser%20Stack-2.49%20MB%20br11-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![MCU Size: 1.55 MB](https://img.shields.io/badge/MCU%20Size-1.55%20MB%20INT8-brightgreen.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Benchmark: ARBO-TTS-Bench-ID](https://img.shields.io/badge/Benchmark-ARBO--TTS--Bench--ID%20(120)-blue.svg)](https://github.com/ARBO-TEAM/arbo-tts-bench-id)
[![Live Demo: GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20(WASM)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)

> **Coba langsung di browser:** Jalankan sintesis bilingual Bahasa Indonesia dan Inggris lewat WebAssembly di **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)** (kode sumber: [ARBO-TEAM/arbotts-demo](https://github.com/ARBO-TEAM/arbotts-demo)). Tanpa backend, tanpa API key, dan audio tetap di perangkat Anda.

**ArboTTS** adalah mesin Text-to-Speech bilingual (**Bahasa Indonesia & Inggris**) ringan untuk browser, CPU, dan mikrokontroler. Lini aktif saat ini terdiri dari tiga keluarga:

1. **Arbo Nano** — model **native 24 kHz mono** dengan stack browser bebas GPL (`arbo-g2p` + `arbo_wasm` + `.pdn` v1) berpayload dingin **2.49 MB br11**.
2. **ArboTTS v3 Commercial-Clean** — **Nina v3.0** dan **Omar v3.1** (**22.05 kHz**, **Apache-2.0**, FP32 `60.57 MB`), dilatih dari checkpoint dasar CC0 pada korpus bilingual Apache-2.0.
3. **MCU Bilingual** — model **`1.55 MB` INT8 C99** (**22.05 kHz**, `1.56M` parameter) untuk **ESP32-S3 tanpa PSRAM**.

Kode sumber `arboTTS` dan `arbo-g2p` berlisensi MIT. Lihat [MODEL_CARD.md](MODEL_CARD.md) dan [SHA256SUMS.txt](SHA256SUMS.txt) untuk provenansi, batasan lisensi, dan checksum rilis.

---

## Model Aktif

| Model | Berkas | Ukuran | Parameter | Sample Rate | Kecepatan / Target | Lisensi / Provenansi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Sam, Stage 2A v2 step 11,000 MP-INT8)* | `arbo_nano_sam_plus_int8.onnx` *(lokal: `arbo_nano_sam_plus_w2_ws11k_int8.onnx`)* / `.pdn` | **8.09 MB** ONNX / **8.08 MB** raw, **7.33 MB** br11 `.pdn` | `7.33M` | 24 kHz mono | **39.8x RT** (`RTF 0.0251`, 1t CPU ORT) / **6.62x RT** (Node v24 1t WASM relaxed-simd) | Provenansi Apache-2.0 (`Paradee-8M v1.1`, `Ekam/Libra-TTS`); kode MIT |
| **Arbo Nano** *(Sam, Stage 2B Wave 2 step 11,000 MP-INT8)* | `arbo_nano_sam_int8.onnx` *(lokal: `arbo_nano_sam_2b_w2_ws11k_int8.onnx`)* / `.pdn` | **2.71 MB** ONNX / **2.64 MB** raw, **2.41 MB** br11 `.pdn` | `2.24M` | 24 kHz mono | **50.6x RT** (`RTF 0.0198`, 1t CPU ORT) / **11.70x RT** (Node v24 1t WASM relaxed-simd) | Provenansi Apache-2.0 (`Paradee-8M v1.1`, `Ekam/Libra-TTS`); kode MIT |
| **Arbo Nano Tiny** *(Stage 2C)* | *Segera Hadir* | Target `< 1 MB` br11 | *TBD* | 24 kHz mono | Belum dilatih / dirilis | Terjadwal |
| **Nina v3.0** *(`nina` / `nina-v3`)* | `arbotts_v3_nina_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-nina-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.034** (4t CPU) | **Apache-2.0** (base CC0 `lj-med_1000.ckpt` + korpus bilingual Apache-2.0) |
| **Omar v3.1** *(`omar` / `omar-v3`)* | `arbotts_v3_omar_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-omar-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.033** (4t CPU) | **Apache-2.0** (base CC0 `lj-med_1000.ckpt` + korpus bilingual Apache-2.0) |
| **MCU Bilingual** *(`mcu` / `bilingual`)* | `mcu_bilingual_arbo_kokoro_745k_q8.bin` | **1.55 MB** (INT8 C99) | `1.56M` | 22.05 kHz | ESP32-S3, tanpa PSRAM | Bundel student terdistilasi untuk embedded |

---

## Benchmark Utama (`ARBO-TTS-Bench-ID`)

Seluruh model neural aktif di bawah ini dievaluasi dengan penilai yang sama pada `120/120` kalimat **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** menggunakan **`faster-whisper large-v3-turbo`** dan SpeechMOS **`utmos22_strong`**:

| Model | Ukuran / Format | Sample Rate / Thread | UTMOS | WER | CER | DSP Pass | RTF (CPU) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nina v3.0 FP32** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.652** | 6.68% | 1.35% | **100.0%** | 0.034 |
| **Omar v3.1 FP32** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.241** | 9.13% | 1.98% | **100.0%** | 0.033 |
| **Arbo Nano Plus (v2 step 11k) MP-INT8** | `7.33 MB` br11 / `8.09 MB` ONNX | `24 kHz`, 1t CPU | **3.046** | **4.29%** | **0.80%** | **100.0%** | 0.025 |
| **Arbo Nano (2B Wave 2 step 11k) MP-INT8** | `2.41 MB` br11 / `2.71 MB` ONNX | `24 kHz`, 1t CPU | **2.478** | **4.09%** | **0.66%** | **100.0%** | **0.020** |

*Catatan:* Rentang kepercayaan bootstrap 95% pada `utmos22_strong` adalah `3.652 [3.610, 3.691]` untuk Nina v3.0 dan `3.241 [3.199, 3.280]` untuk Omar v3.1. Evaluasi legacy memakai `faster-whisper small` (Nina v3.0 `16.36%`, Omar v3.1 `20.53%`, Nina v2.6 `18.52%`, Omar v2.7 `24.44%`) tetap terdokumentasi di [MODEL_CARD.md](MODEL_CARD.md).

---

## Arbo Nano (Native 24 kHz, Bebas GPL)

Arbo Nano menghasilkan audio **native 24 kHz mono** tanpa `espeak-ng`. Stack browser menggabungkan tiga komponen:

- **`arbo-g2p` JS** (MIT): `27.9 kB` br11 (`27,918 B`), terverifikasi lewat **uji paritas `1,080/1,080`**.
- **`arbo_wasm`**: `52.0 kB` br11 (`relaxed-simd`) / `52.1 kB` br11 (`simd128`).
- **Bobot `.pdn` v1**: `2.41 MB` br11 (`2,409,897 B`) untuk Arbo Nano.

Total payload dingin browser (model + engine + G2P) adalah **`2.49 MB` br11** (`2,491,090 B`).

| Tier | Parameter | Ukuran ONNX | Ukuran `.pdn` v1 (Raw / br11) | Kecepatan | Bench-ID 120 (`large-v3-turbo`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Sam, Stage 2A v2 step 11,000 MP-INT8)* | `7.33M` | `8.09 MB` (`arbo_nano_sam_plus_int8.onnx` / lokal: `arbo_nano_sam_plus_w2_ws11k_int8.onnx`) | `8.08 MB` raw / **`7.33 MB` br11** (`8,084,944 B` / `7,332,110 B`) | **39.8x RT** (`RTF 0.0251`, 1t CPU ORT) | UTMOS `3.046`, WER `4.29%`, CER `0.80%`, DSP Pass `100.0%` (120/120) | Siap |
| **Arbo Nano** *(Sam, Stage 2B Wave 2 step 11,000 MP-INT8)* | `2.24M` | `2.71 MB` (`arbo_nano_sam_int8.onnx`; lokal: `arbo_nano_sam_2b_w2_ws11k_int8.onnx`) | `2.64 MB` raw / **`2.41 MB` br11** (`2,644,640 B` / `2,409,897 B`) | **50.6x RT** (`RTF 0.0198`, 1t CPU ORT) / **11.70x RT** (Node v24 1t WASM relaxed-simd, 9.64s dalam 823.5 ms) | UTMOS `2.478`, WER `4.09%`, CER `0.66%`, DSP Pass `100.0%` (120/120) | Siap |
| **Arbo Nano Tiny** *(Stage 2C)* | *TBD* | *TBD* | Target `< 1 MB` br11 | *TBD* | *TBD* | Segera Hadir |

*Provenansi:* Arbo Nano memberikan kredit provenansi Apache-2.0 kepada `Paradee-8M v1.1` dan `Ekam/Libra-TTS`. Kode sumber `arboTTS` dan `arbo-g2p` berlisensi MIT.

---

## ArboTTS v3 Commercial-Clean (22.05 kHz, Apache-2.0)

Kedua suara v3 dirilis sebagai **ONNX FP32 (`60.57 MB` / `63,516,051 B`, `23.66M` parameter)** di bawah **Apache-2.0**. Keduanya dilatih dari checkpoint dasar Public Domain / CC0 `rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt` pada korpus bilingual Bahasa Indonesia dan campur-kode ID-EN berlisensi Apache-2.0.

- **Nina v3.0 (`nina` / `nina-v3`)**: `arbotts_v3_nina_fp32.onnx` — [HuggingFace (`arbo-team/arbotts-nina-v3`)](https://huggingface.co/arbo-team/arbotts-nina-v3) • UTMOS `3.652 [3.610, 3.691]` • RTF `0.034` (4t CPU) • bawaan: `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`.
- **Omar v3.1 (`omar` / `omar-v3`)**: `arbotts_v3_omar_fp32.onnx` — [HuggingFace (`arbo-team/arbotts-omar-v3`)](https://huggingface.co/arbo-team/arbotts-omar-v3) • UTMOS `3.241 [3.199, 3.280]` • RTF `0.033` (4t CPU) • bawaan: `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`.

Verifikasi bobot unduhan dengan [SHA256SUMS.txt](SHA256SUMS.txt). Detail silsilah pelatihan tersedia di [MODEL_CARD.md](MODEL_CARD.md).

---

## MCU Bilingual (ESP32-S3, Tanpa PSRAM)

`mcu_bilingual_arbo_kokoro_745k_q8.bin` mengemas model student Bahasa Indonesia dan Inggris terdistilasi (`1.56M` parameter) menjadi **`1.55 MB` INT8 C99** pada **22.05 kHz**. Model ini dirancang untuk **ESP32-S3 tanpa PSRAM** dan perangkat embedded ringan. Sintesis bahasa Inggris memakai `speed=1.25` secara bawaan untuk ritme yang lebih santai (`1.0` untuk Bahasa Indonesia).

---

## Sampel Suara

Dengarkan langsung contoh WAV 24 kHz dan 22.05 kHz aktif di folder `examples/audio/`:

| Bahasa | Suara / Konteks | Teks | Audio |
| :--- | :--- | :--- | :--- |
| **ID** | **Arbo Nano Plus v2 (24 kHz, 7.33 MB br11)** *(Sapaan, Bebas GPL)* | *"Selamat pagi Indonesia. Ini suara Arbo Nano Plus versi dua, native 24 kilohertz, berjalan penuh di CPU dan browser tanpa espeak-ng."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v2_24k_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_arbo_nano_plus_v2_24k_greeting.wav) |
| **ID-EN** | **Arbo Nano Plus v2 (24 kHz, 7.33 MB br11)** *(Campur-Kode, Bebas GPL)* | *"Halo tim, model Arbo Nano Plus sudah tembus UTMOS 3 koma 05 dan WER 4 koma 29 persen. Kode siap di-review dan merge di GitHub."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v2_24k_bilingual.wav"></audio><br>[Putar WAV](examples/audio/id_arbo_nano_plus_v2_24k_bilingual.wav) |
| **ID-EN** | **Arbo Nano 2B (24 kHz, 2.41 MB br11)** *(Demo Browser, Bebas GPL)* | *"Halo, ini suara Arbo Nano ukuran 2,4 megabyte di browser, memakai WebAssembly 52 kilobyte dan mesin G2P mandiri."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_2b_24k_browser.wav"></audio><br>[Putar WAV](examples/audio/id_arbo_nano_2b_24k_browser.wav) |
| **ID-EN** | **Nina v3.0 FP32** *(Campur-Kode Bilingual, Apache-2.0)* | *"Halo tim, kita meeting sore ini untuk bahas release ke production. Tolong review commit-nya sebelum merge ke branch utama, oke?"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_bilingual_demo.wav"></audio><br>[Putar WAV](examples/audio/id_nina_v3_bilingual_demo.wav) |
| **ID** | **Nina v3.0 FP32** *(Sapaan, Apache-2.0)* | *"Selamat pagi Indonesia. ArboTTS versi tiga kini hadir dengan suara Nina bilingual dua puluh dua kilohertz yang jernih, alami, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_nina_v3_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Sapaan)* | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Omar dua puluh dua kilohertz yang tegas, jernih, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_omar_22k_fp32_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Berita Publik)* | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_news.wav"></audio><br>[Putar WAV](examples/audio/id_omar_22k_fp32_news.wav) |

Untuk perbandingan A/B **Nina v3.0** dan **Omar v3.1** serta sintesis langsung **Arbo Nano** di WebAssembly, buka **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)**.

---

## Instalasi

Pasang paket Python dari kode sumber:

```bash
git clone https://github.com/ARBO-TEAM/arboTTS.git
cd arboTTS
pip install -e .
```

Inferensi produksi berjalan di CPU tanpa PyTorch (`onnxruntime`, `numpy`, `soundfile`).

Untuk tier v3 22.05 kHz (`nina`, `omar`), pasang dependensi fonemizer eksternal:

```bash
pip install espeakng-loader phonemizer
```

Stack browser **Arbo Nano** memakai `arbo-g2p` berlisensi MIT dan tidak memerlukan `espeak-ng`.

---

## Mulai Cepat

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

# MCU Bilingual (1.55 MB INT8 C99, 22.05 kHz, ESP32-S3 tanpa PSRAM)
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

### Normalisasi Teks Indonesia dan Kamus Fonetik

Untuk tier native 22.05 kHz (`nina`, `omar`), ArboTTS menormalisasi teks dan memperbaiki pelafalan e-pepet vs. e-taling sebelum sintesis:

- **`arbotts.frontend.normalizer`** (`normalize_id_text`, `normalize_id_loanwords`): memperluas nominal Rupiah (`Rp 750.000`), persentase (`50%`), jam (`09:30`, `pukul 14.00`), versi (`v2.7.1`), ordinal (`ke-2`), angka negatif (`-5`), nomor telepon (`0812-3456-7890`), domain (`.id`, `.com`), singkatan (`API`, `OTP`, `QR`, `PDF`, `WIB`, `ISBN`, `WA`), dan kata serapan teknis (`email`, `website`, `invoice`, `dashboard`, `update`, `support`).
- **`arbotts.frontend.lexicon`** (`resolve_indonesian_phonemes`, `PEPET_ROOTS`, `OPEN_E_EXCEPTIONS`): mengoreksi `espeak-ng` antara e-pepet `/ə/` (`rendam`, `merendam`, `teman`, `sepeda`) dan e-taling akhir kata `/e/` (`sate`, `kafe`, `tempe`), sambil menjaga kata serapan Inggris berakhiran `-e` mati (`website`, `invoice`, `code`).

```python
from arbotts.frontend import normalize_id_text
from arbotts.frontend.lexicon import resolve_indonesian_phonemes

clean = normalize_id_text("Diskon 50% mulai 09:30 WIB, cek invoice di website kami.")
# -> "Diskon lima puluh persen mulai sembilan tiga puluh we i be, cek invois di websait kami."

fixed = resolve_indonesian_phonemes("rendam", "rˈɛndam")
# -> "rˈəndam"
```

### Web UI Studio dan REST API

Jalankan server FastAPI lokal beserta antarmuka browser:

```bash
arbotts serve --port 8000
```

Buka `http://localhost:8000`. Endpoint yang tersedia:

- `GET /` — Web UI Studio
- `GET /health` — pemeriksaan kesehatan server
- `GET /v1/speakers` — daftar profil suara
- `GET /v1/tiers` — daftar tier model
- `POST /v1/audio/speech` — endpoint sintesis kompatibel OpenAI
- `POST /v1/audio/clone` — endpoint kloning suara dari audio referensi
- `GET /v1/audition/list` — daftar sampel audisi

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

## Struktur Repositori

```text
arboTTS/
├── arbotts/                # Paket Python utama
│   ├── cli.py              # CLI runner ('arbotts')
│   ├── downloader.py       # Pengunduh bobot dari GitHub Releases
│   ├── frontend/           # Normalizer, kamus ID/EN, G2P
│   ├── mcu_engine.py       # Wrapper runtime MCU bilingual 1.55 MB INT8 C99
│   ├── morpher.py          # Profil persona DSP
│   ├── paradee_engine.py   # Wrapper runtime ONNX 24 kHz untuk Arbo Nano
│   ├── server.py           # Web UI Studio dan REST API
│   ├── synthesizer.py      # Engine terpadu VITS / tier aktif
│   └── vc/                 # Utilitas konversi suara
├── configs/                # Profil speaker dan resep DSP
├── examples/
│   ├── audio/              # File WAV contoh
│   └── quickstart.py       # Skrip quickstart bilingual
├── tests/                  # Uji unit dan regresi
├── tools/                  # Bantu ekspor ONNX, kuantisasi, dan inferensi
├── training/               # Skrip fine-tuning dan benchmark
├── MODEL_CARD.md           # Provenansi, lisensi, dan arsip benchmark lengkap
├── SHA256SUMS.txt          # Checksum rilis
├── pyproject.toml          # Metadata paket
├── README.md               # Dokumentasi Bahasa Inggris
└── README-ID.md            # Dokumentasi Bahasa Indonesia
```

---

## Lisensi, Model Card, dan Integritas

Lihat [MODEL_CARD.md](MODEL_CARD.md) untuk provenansi lengkap dan [SHA256SUMS.txt](SHA256SUMS.txt) untuk verifikasi hash:

- **Kode Sumber (`arbotts/`, `arbo-g2p`)**: [MIT License](LICENSE).
- **Model Arbo Nano**: kredit provenansi Apache-2.0 ke `Paradee-8M v1.1` dan `Ekam/Libra-TTS`; stack browser bebas GPL tanpa `espeak-ng`.
- **Bobot Nina v3.0 & Omar v3.1 (FP32 `60.57 MB`)**: **Apache-2.0** (base CC0 `en/en_US/ljspeech/medium/lj-med_1000.ckpt` + korpus bilingual Apache-2.0). Mirror: [arbo-team/arbotts-nina-v3](https://huggingface.co/arbo-team/arbotts-nina-v3), [arbo-team/arbotts-omar-v3](https://huggingface.co/arbo-team/arbotts-omar-v3).
- **Bobot Legacy v2.6 Nina & v2.7 Omar**: **CC BY-NC-SA 4.0** (Non-Komersial).
- **Fonemizer Python Eksternal (`espeak-ng`)**: **GPL-3.0**, hanya dipakai sebagai dependensi runtime eksternal opsional untuk tier VITS 22.05 kHz.

Dikelola oleh [ARBO-TEAM](https://github.com/ARBO-TEAM).

---

<details><summary>Legacy & Archive Tiers (v1, v2.x, Kokoro, Studio Clone)</summary>

Tier terdahulu ini tetap disimpan di repositori untuk kompatibilitas dan arsip historis. Tidak ada file atau aset audio yang dihapus.

### Tier Model Legacy

| Tier | Berkas Model | Ukuran | Parameter | Catatan & Lisensi |
| :--- | :--- | :--- | :--- | :--- |
| **Standard v1** *(default CLI)* | `arbotts_v1.onnx` | `60.57 MB` | `23.66M` | VITS base (Hidden 192, Filter 768, 6 layer, ResBlock1), 22.05 kHz |
| **Small v1** | `arbotts_small.onnx` | `31.29 MB` | `8.39M` | VITS terdistilasi (Hidden 128, Filter 512, 4 layer, ResBlock2), 22.05 kHz |
| **Tiny** *(Roadmap)* | `arbotts_tiny.onnx` | `~12.8 MB` | `~3.65M` | Rencana VITS (Hidden 96, Filter 256, 3 layer, ResBlock2) |
| **Nina v2.6** *(`nina-v2` / `nina-int8`)* | `arbotts_v2_nina_fp32.onnx` / `arbotts_v2_nina_int8.onnx` | `60.57 MB` FP32 / `18.43 MB` INT8 | `23.66M` | VITS wanita Indonesia legacy, **`CC BY-NC-SA 4.0` (Non-Komersial)** |
| **Omar v2.7** *(`omar-v2` / `omar-int8`)* | `arbotts_v2_omar_fp32.onnx` / `arbotts_v2_omar_int8.onnx` | `60.57 MB` FP32 / `18.43 MB` INT8 | `23.66M` | VITS pria Indonesia legacy, **`CC BY-NC-SA 4.0` (Non-Komersial)** |
| **Kokoro ONNX** *(v2.3)* | `model_quantized.onnx` | `~88 MB` | `82M` | StyleTTS 2 + iSTFTNet (24 kHz, INT8) |
| **Studio Clone** | `Qwen3-SpeechLM` | `~550 MB` | `1.7B` (1.58-bit) | LM codec suara autoregresif untuk kloning suara zero-shot |

### Persona Suara Studio (v2.0)

Tujuh persona berbasis DSP untuk tier legacy `standard` / `small` lewat opsi `-sp`:

- **Pria:** `arbo` (penyiar berita formal, default), `bimo` (baritone berat), `dimas` (muda kasual), `danu` (narator tenang).
- **Wanita:** `arba` (presenter berita), `sita` (asisten interaktif), `maya` (storyteller tenang).

### Contoh CLI Legacy dan Kloning Suara

```bash
# Legacy Standard v1 / Small v1
arbotts "Halo, selamat datang di ArboTTS!" -o halo_id.wav -l id
arbotts "Proses selesai dalam waktu sekejap." --tier small -o small_out.wav
arbotts "Harga beras medium stabil hari ini." -sp bimo -s 0.85 -o news.wav

# Legacy v2.6 Nina & v2.7 Omar (CC BY-NC-SA 4.0, Non-Komersial)
arbotts "Halo, ini suara Nina legacy versi dua koma enam." --tier nina-v2 -s 1.0 -o nina_v2_fp32.wav
arbotts "Halo, ini suara Nina legacy delapan belas megabita." --tier nina-int8 -s 1.0 -o nina_int8.wav
arbotts "Halo, ini suara Omar legacy versi dua koma tujuh." --tier omar-v2 -s 1.0 -o omar_v2_fp32.wav
arbotts "Halo, ini suara Omar legacy delapan belas megabita." --tier omar-int8 -s 1.0 -o omar_int8.wav

# Kloning suara zero-shot (CLI dan REST API)
arbotts "Halo teman-teman, ini rekaman suara saya sendiri." -ref path/to/suara.wav -o clone_out.wav

curl -X POST http://localhost:8000/v1/audio/clone \
  -F "file=@recordings/user_ref.wav" \
  -F "text=Halo semuanya, ini suara saya hasil kloning dengan ArboTTS!" \
  -F "tier=standard" \
  --output cloned_speech.wav
```

### Sampel Audio Legacy

Semua file WAV lama tetap tersedia di `examples/audio/`:

- Nina 22.05 kHz legacy: [id_nina_22k_fp32_greeting.wav](examples/audio/id_nina_22k_fp32_greeting.wav), [id_nina_22k_fp32_news.wav](examples/audio/id_nina_22k_fp32_news.wav), [id_nina_22k_int8_summary.wav](examples/audio/id_nina_22k_int8_summary.wav)
- Omar 22.05 kHz INT8 legacy: [id_omar_22k_int8_summary.wav](examples/audio/id_omar_22k_int8_summary.wav)
- Sampel Standard v1: [id_halo_pagi.wav](examples/audio/id_halo_pagi.wav), [id_berita_pasar.wav](examples/audio/id_berita_pasar.wav), [en_good_morning.wav](examples/audio/en_good_morning.wav), [en_lightweight.wav](examples/audio/en_lightweight.wav)

### Ringkasan Riwayat Rilis

- **v1.0–v1.2:** Fine-tuning VITS base bilingual, CLI, kamus e-pepet/e-taling, FastAPI Web UI Studio.
- **v2.0–v2.1:** Tujuh persona speaker DSP dan kloning suara zero-shot ToneColorConverter.
- **v2.3–v2.5:** Tier Kokoro ONNX 24 kHz dan MCU Bilingual INT8 C99 (`1.55 MB`).
- **v2.6–v2.7:** Tier VITS legacy Nina dan Omar 22.05 kHz (`CC BY-NC-SA 4.0`) serta normalizer Bahasa Indonesia.
- **v3.0–v3.1:** Bobot FP32 Commercial-Clean Apache-2.0 Nina v3.0 dan Omar v3.1 terverifikasi pada `ARBO-TTS-Bench-ID`.

</details>
