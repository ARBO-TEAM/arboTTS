# ArboTTS

[English](README.md) | **Bahasa Indonesia**

[![Versi: v3.3.0](https://img.shields.io/badge/Version-v3.3.0-blue.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![Bobot v3: Apache-2.0](https://img.shields.io/badge/Nina%20v3.0%20%26%20Omar%20v3.1-Apache--2.0%20(Commercial--Clean)-brightgreen.svg)](MODEL_CARD.md)
[![HuggingFace: Nina v3](https://img.shields.io/badge/HF-arbotts--nina--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-nina-v3)
[![HuggingFace: Omar v3](https://img.shields.io/badge/HF-arbotts--omar--v3-ffd21e.svg)](https://huggingface.co/arbo-team/arbotts-omar-v3)
[![HuggingFace: Arbo Nano 24k](https://img.shields.io/badge/HF-arbo--nano--sam--24k-ffd21e.svg)](https://huggingface.co/arbo-team/arbo-nano-sam-24k)
[![Arbo Nano Tiny: 0.64 MB .pdn / 0.74 MB cold app br11](https://img.shields.io/badge/Arbo%20Nano%20Tiny-0.64%20MB%20.pdn%20%7C%200.74%20MB%20app%20br11-orange.svg)](#arbo-nano-sam-v3-end-to-end-native-24-khz-bebas-gpl)
[![Kecepatan WASM: s.d. 165x RT](https://img.shields.io/badge/WASM%20Speed-59x%E2%80%93165x%20RT%20(TTFA%207.2%E2%80%9335.8%20ms)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Browser Stack: 0.74 MB s.d. 2.79 MB br11](https://img.shields.io/badge/Browser%20Stack-0.74%E2%80%932.79%20MB%20br11-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![MCU Size: 1.55 MB](https://img.shields.io/badge/MCU%20Size-1.55%20MB%20INT8-brightgreen.svg)](https://github.com/ARBO-TEAM/arboTTS/releases)
[![Benchmark: ARBO-TTS-Bench-ID](https://img.shields.io/badge/Benchmark-ARBO--TTS--Bench--ID%20(120)-blue.svg)](https://github.com/ARBO-TEAM/arbo-tts-bench-id)
[![Live Demo: GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20(WASM)-38bdf8.svg)](https://arbo-team.github.io/arbotts-demo/)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)

> **Coba langsung di peramban:** Anda dapat menjalankan sintesis dwibahasa Indonesia dan Inggris secara lokal lewat WebAssembly di **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)** (kode sumber: [ARBO-TEAM/arbotts-demo](https://github.com/ARBO-TEAM/arbotts-demo)). Layanan ini tidak memakai server backend maupun kunci API, sehingga seluruh audio tetap di perangkat Anda.

**ArboTTS `v3.3.0`** adalah mesin *text-to-speech* dwibahasa (bahasa Indonesia dan bahasa Inggris) yang ringan untuk peramban web, CPU, dan mikrokontroler. Saat ini lini aktif ArboTTS terbagi menjadi tiga keluarga model:

1. **Arbo Nano Sam v3 End-to-End** (`Plus`, `Nano`, `Tiny`), yakni model `ParadeeE2E` grafik tunggal **native 24 kHz mono** pada tumpukan peramban bebas GPL (`arbo-g2p`, `arbo_wasm` v3.3.0, dan `.pdn` v1 terkompresi). Ukuran unduhan awal turun menjadi **`0.74 MB`**, **`1.60 MB`**, dan **`2.79 MB` br11**, dengan kecepatan WASM **`59x–165x RT`** serta waktu tunggu audio pertama (*time-to-first-audio*, TTFA) **`7.2–35.8 ms`**.
2. **ArboTTS v3 Commercial-Clean**, yakni **Nina v3.0** dan **Omar v3.1** (**22.05 kHz**, **Apache-2.0**, FP32 `60.57 MB`) yang dilatih dari *checkpoint* dasar CC0 pada korpus dwibahasa berlisensi Apache-2.0.
3. **MCU Bilingual**, yakni model **`1.55 MB` INT8 C99** (**22.05 kHz**, `1.56M` parameter) yang disiapkan untuk **ESP32-S3 tanpa PSRAM**.

Kode sumber `arboTTS` dan `arbo-g2p` dirilis di bawah lisensi MIT. Rincian provenansi, batas lisensi, dan nilai *checksum* rilis dicatat pada [MODEL_CARD.md](MODEL_CARD.md) dan [SHA256SUMS.txt](SHA256SUMS.txt).

---

## Model Aktif

| Model | Berkas | Ukuran (Raw / br11) | Parameter | Sample Rate | Kecepatan / Target | Lisensi / Provenansi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(Wave 3 `2A s5k_utmos`)* | `arbo_nano_sam_plus_int8.onnx` / `.pdn` | **5.26 MB** / **4.48 MB** br11 ONNX; **4.80 MB** / **2.69 MB** br11 `.pdn` (`-43.6%`) | `4.64M` (`4,636,518`) | 24 kHz mono | **44.5x RT** (`RTF 0.0225`, 1t CPU ORT) / **58.84x RT** WASM (`relaxed-simd`*) | Turunan `Paradee-8M v1.1` & `Ekam/Libra-TTS` (Apache-2.0); kode MIT |
| **Arbo Nano** *(bawaan, `2B s8k`)* | `arbo_nano_sam_int8.onnx` / `.pdn` | **2.72 MB** / **2.21 MB** br11 ONNX; **2.39 MB** / **1.50 MB** br11 `.pdn` (`-37.8%`) | `2.26M` (`2,263,734`) | 24 kHz mono | **50.3x RT** (`RTF 0.0199`, 1t CPU ORT) / **80.05x RT** WASM (`relaxed-simd`) | Turunan `Paradee-8M v1.1` & `Ekam/Libra-TTS` (Apache-2.0); kode MIT |
| **Arbo Nano Tiny** *(`2C s6k`)* | `arbo_nano_sam_tiny_int8.onnx` / `.pdn` | **1.21 MB** / **0.90 MB** br11 ONNX; **0.94 MB** / **0.64 MB** br11 `.pdn` (`-34.2%`) | `0.88M` (`882,678`) | 24 kHz mono | **61.0x RT** (`RTF 0.0164`, 1t CPU ORT) / **164.88x RT** WASM (`relaxed-simd`) | Turunan `Paradee-8M v1.1` & `Ekam/Libra-TTS` (Apache-2.0); kode MIT |
| **Nina v3.0** *(`nina` / `nina-v3`)* | `arbotts_v3_nina_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-nina-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.034** (4t CPU) | **Apache-2.0** (dasar CC0 `lj-med_1000.ckpt` + korpus dwibahasa Apache-2.0) |
| **Omar v3.1** *(`omar` / `omar-v3`)* | `arbotts_v3_omar_fp32.onnx` ([HF](https://huggingface.co/arbo-team/arbotts-omar-v3)) | **60.57 MB** (`63,516,051 B`, FP32) | `23.66M` | 22.05 kHz | **RTF 0.033** (4t CPU) | **Apache-2.0** (dasar CC0 `lj-med_1000.ckpt` + korpus dwibahasa Apache-2.0) |
| **MCU Bilingual** *(`mcu` / `bilingual`)* | `mcu_bilingual_arbo_kokoro_745k_q8.bin` | **1.55 MB** (INT8 C99) | `1.56M` | 22.05 kHz | ESP32-S3, tanpa PSRAM | Bundel model hasil distilasi untuk perangkat tertanam |

*\*Kecepatan WASM, TTFA, dan puncak memori streaming `Plus` diukur pada `s10k`, yang memakai struktur grafik `ParadeeE2E` identik dengan `s5k_utmos`.*

---

## Tolok Ukur Utama (`ARBO-TTS-Bench-ID`)

Seluruh model aktif dievaluasi pada `120/120` kalimat **[ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id)** memakai penilai yang sama, yakni **`faster-whisper large-v3-turbo`** dan SpeechMOS **`utmos22_strong`**:

| Model | Berkas & Jalur Pengukuran | Ukuran (br11) | UTMOS | WER | CER | Lolos DSP | Kecepatan (CPU / WASM) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nina v3.0 FP32** | `.onnx` FP32 (22.05 kHz, 4t CPU) | `60.57 MB` raw | **3.652** `[3.610, 3.691]` | 6.68% | 1.35% | **120/120** | `RTF 0.034` |
| **Omar v3.1 FP32** | `.onnx` FP32 (22.05 kHz, 4t CPU) | `60.57 MB` raw | **3.241** `[3.199, 3.280]` | 9.13% | 1.98% | **120/120** | `RTF 0.033` |
| **Arbo Nano Plus** *(Wave 3 `s5k_utmos`)* | `.pdn` v1 `q45_ac_q6_head_q7out_f16n` *(simulasi PyTorch `.pdn`)* | **`2.69 MB`** | **3.202** | **4.34%** | 0.81% | **120/120** | `58.84x RT` WASM* |
| **Arbo Nano Plus** *(Wave 3 `s5k_utmos`)* | `.onnx` `q8` *(1t CPU ORT)* | `4.48 MB` | 3.154 | 4.43% | **0.76%** | **120/120** | `44.5x RT` (`RTF 0.0225`) |
| **Arbo Nano** *(bawaan, `2B s8k`)* | `.pdn` v1 `q5_ac_q6_head_q7out` *(simulasi PyTorch `.pdn`)* | **`1.50 MB`** | **2.783** | 4.82% | **0.79%** | **120/120** | `80.05x RT` WASM |
| **Arbo Nano** *(bawaan, `2B s8k`)* | `.onnx` `q8` *(1t CPU ORT)* | `2.21 MB` | 2.774 | **4.31%** | 0.80% | **120/120** | `50.3x RT` (`RTF 0.0199`) |
| **Arbo Nano Tiny** *(`2C s6k`)* | `.pdn` v1 `q55_ac_q6_head_q7out_f16n` *(simulasi PyTorch `.pdn`)* | **`0.64 MB`** | 2.594 | 5.41% | 1.12% | **120/120** | **`164.88x RT`** WASM |
| **Arbo Nano Tiny** *(`2C s6k`)* | `.onnx` `q8` *(1t CPU ORT)* | `0.90 MB` | **2.610** | 5.17% | 0.98% | **120/120** | `61.0x RT` (`RTF 0.0164`) |

> **Catatan keterbukaan pengukuran:** Baris `.onnx` diukur langsung lewat `onnxruntime` CPU 1-thread (`q8`). Baris `.pdn` v1 terkompresi (`q45`, `q5`, `q55`) dinilai lewat simulasi kuantisasi PyTorch yang mengikuti skema pengodean bobot `.pdn` yang sama. Angka kecepatan WASM, TTFA, dan puncak memori streaming berasal dari `arbo_wasm` v3.3.0 (`*` `Plus` memakai `s10k` karena grafik komputasinya identik dengan `s5k_utmos`).

Ketiga model Sam v3 End-to-End mencatatkan `0%` anomali, pemotongan audio, dan halusinasi pada `ARBO-TTS-Bench-ID` (`120/120`). Hasil evaluasi lama memakai `faster-whisper small` (Nina v3.0 `16.36%`, Omar v3.1 `20.53%`, Nina v2.6 `18.52%`, Omar v2.7 `24.44%`) tetap tersimpan di [MODEL_CARD.md](MODEL_CARD.md).

---

## Arbo Nano Sam v3 End-to-End (Native 24 kHz, Bebas GPL)

Arsitektur `ParadeeE2E` pada seri Sam v3 menghilangkan tahap antara spektrogram `log_mel` 80 dimensi dan penyempitan `mel_adapter` *stride-2*. Representasi laten akustik `z` langsung diarahkan ke jembatan `Conv1d` 80 fps lalu masuk ke `SourceFilterHead2` di dalam satu grafik tunggal.

Pada rilis **`v3.3.0`**, tiga pembaruan memangkas ukuran unduhan peramban sebesar **34% hingga 44%** sekaligus menaikkan kecepatan WASM sebesar **6x hingga 7x** tanpa mengubah format wadah `ARBOPDN1`:

1. **Kompresi `.pdn` v1 beralfabet pecahan (`ARBOPDN1`, kompatibel penuh):** Lapisan akustik memakai alfabet kuantisasi pecahan (`q45` pada `Plus`, `q5` pada `Nano`, `q55` pada `Tiny`), diikuti `q6` pada *head*, `q7` pada keluaran, serta normalisasi `f16` pada `Plus` dan `Tiny`. Karena skema ini tetap berada di dalam wadah `ARBOPDN1` yang sudah ada, ukuran Brotli-11 turun tajam tanpa mematahkan kompatibilitas format.
2. **Optimalisasi `arbo_wasm` v3.3.0 dan streaming per bingkai:** Runtime baru menggabungkan kernel SIMD `i16`, pembangkitan sumber Dirichlet `O(1)`, pengemasan 2-FFT riil, serta API *streaming* per bingkai (`arbo_stream_*`) agar TTFA rendah dan pemakaian memori puncak tetap hemat.
3. **Pembaruan Wave 3 untuk Arbo Nano Plus (`s5k_utmos`):** Model `Plus` berpindah dari `2A s10k` ke `s5k_utmos` sehingga skor UTMOS naik dari `3.097` menjadi **`3.154`** (`.onnx` `q8`) dan **`3.202`** (simulasi `.pdn`), sementara ukuran `.pdn` br11 turun dari `4.78 MB` menjadi **`2.69 MB` (`-43.6%`)**.

Ketiga varian menghasilkan audio **native 24 kHz mono** tanpa `espeak-ng`, dan ketiganya berbagi dua komponen peramban berlisensi MIT:

- **`arbo-g2p` JS** (MIT): `27,894 B` (`27.9 kB` br11; `arbo_g2p.mjs` `6,577 B`, `arbo_g2p_data.json` `20,731 B`, `tokenizer.json` `586 B`), lolos uji kesetaraan `1,080/1,080` terhadap versi Python. Kamus ini mencakup ekspansi akronim usaha dan regulasi Indonesia (`NIB`, `KUR`, `PIRT`, `BPOM`, `SNI`), serta melindungi kata bahasa Indonesia `modal` dan `model` agar tidak terbaca dengan pelafalan bahasa Inggris.
- **`arbo_wasm` v3.3.0**: `arbo_wasm_relaxed.wasm` berukuran `227,003 B` raw atau **`71,651 B` (`70.0 kB` br11)**, sedangkan `arbo_wasm_simd128.wasm` berukuran `227,998 B` raw atau **`71,660 B` (`70.0 kB` br11)**. Total *overhead* WASM dan G2P adalah **`99,545 B` (`99.5 kB` br11)**.

### Rincian Ukuran, TTFA Streaming, dan Payload Awal Peramban (br11)

| Tier | `.pdn` v1 (Raw / gz9 / br11) | Selisih vs. `v3.2.0` `.pdn` | Payload Awal (`+99,545 B`) | Kecepatan WASM (`relaxed` / `simd128`) | TTFA Streaming (Pendek / Panjang) | Puncak Memori |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(`2A Wave 3 s5k_utmos`, `4.64M`)* | `4,795,840 B` / `2,945,513 B` / **`2,690,439 B`** (`2.69 MB`) | **`-43.6%`** *(vs. `4.77 MB`)* | **`2.79 MB`** (`2,789,984 B`) | **`58.84x RT`** / `58.85x RT`\* | **`35.8 ms`** / `82.4 ms`\* | `20.3 MiB`\* |
| **Arbo Nano** *(bawaan, `2B s8k`, `2.26M`)* | `2,389,936 B` / `1,614,376 B` / **`1,496,823 B`** (`1.50 MB`) | **`-37.8%`** *(vs. `2.41 MB`)* | **`1.60 MB`** (`1,596,368 B`) | **`80.05x RT`** / `80.84x RT` | **`20.5 ms`** / `49.6 ms` | `13.4 MiB` |
| **Arbo Nano Tiny** *(`2C s6k`, `0.88M`)* | `942,448 B` / `683,489 B` / **`636,511 B`** (`0.64 MB`) | **`-34.2%`** *(vs. `0.97 MB`)* | **`0.74 MB`** (`736,056 B`) | **`164.88x RT`** / `158.71x RT` | **`7.2 ms`** / `13.0 ms` | **`7.5 MiB`** |

*\*Diukur pada `s10k` karena bentuk grafiknya sama persis dengan `s5k_utmos`.*

Ukuran dan kecepatan berkas ONNX INT8 (`q8`) untuk CPU:
- **Plus (`s5k_utmos` `q8`):** `5,261,101 B` raw / `4,481,424 B` (`4.48 MB` br11), `44.5x RT` (`RTF 0.0225`).
- **Nano (`s8k` `q8`):** `2,717,785 B` raw / `2,209,537 B` (`2.21 MB` br11), `50.3x RT` (`RTF 0.0199`).
- **Tiny (`s6k` `q8`):** `1,210,380 B` raw / `898,093 B` (`0.90 MB` br11), `61.0x RT` (`RTF 0.0164`).

### Batasan dan Kompromi Teknis

- **Plus (`2A Wave 3 s5k_utmos`)** mendekati skor UTMOS `Omar v3.1` (`3.241`) dengan ukuran awal peramban `2.79 MB` (`3.202` simulasi `.pdn` atau `3.154` ORT `q8`, `WER 4.34%–4.43%`, `CER 0.76%–0.81%`). Namun skor UTMOS-nya masih berada di bawah `Nina v3.0` (`3.652`, `60.57 MB` FP32).
- **Nano (`2B s8k`, bawaan)** menjadi titik imbang utama karena payload awalnya hanya `1.60 MB` br11, dengan TTFA pendek `20.5 ms` dan kecepatan WASM `80.05x RT`. Pada simulasi `.pdn` `q5_ac_q6_head_q7out`, UTMOS bertahan di `2.783` (`+0.305` dibanding `voc11k` lama `2.478`), sedangkan WER bergeser dari `4.31%` (`q8` ONNX) menjadi `4.82%` (simulasi `.pdn`).
- **Tiny (`2C s6k`)** menekan seluruh aplikasi peramban dingin hingga **`0.74 MB` br11** (`0.64 MB` bobot model), dengan TTFA pendek **`7.2 ms`** dan kecepatan WASM **`164.88x RT`**. Sebagai gantinya, kealamian (`UTMOS 2.594` simulasi `.pdn` atau `2.610` `q8` ONNX) serta laju galat (`WER 5.41%` / `5.17%`, `CER 1.12%` / `0.98%`) berada di bawah `Plus` dan `Nano`.

*Provenansi:* Model Arbo Nano diturunkan dari `Paradee-8M v1.1` dan data `Ekam/Libra-TTS` (Apache-2.0). Kode sumber `arboTTS`, `arbo-g2p`, dan `arbo_wasm` berlisensi MIT.

---

## ArboTTS v3 Commercial-Clean (22.05 kHz, Apache-2.0)

Kedua suara v3 dirilis sebagai **ONNX FP32 (`60.57 MB` / `63,516,051 B`, `23.66M` parameter)** dengan lisensi **Apache-2.0**. Keduanya dilatih dari *checkpoint* dasar *Public Domain* / CC0 `rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt` pada korpus dwibahasa bahasa Indonesia dan campur-kode ID-EN yang berlisensi Apache-2.0.

- **Nina v3.0 (`nina` / `nina-v3`)**: `arbotts_v3_nina_fp32.onnx` ([HuggingFace `arbo-team/arbotts-nina-v3`](https://huggingface.co/arbo-team/arbotts-nina-v3)) • UTMOS `3.652 [3.610, 3.691]` • RTF `0.034` (4t CPU) • setelan bawaan: `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`.
- **Omar v3.1 (`omar` / `omar-v3`)**: `arbotts_v3_omar_fp32.onnx` ([HuggingFace `arbo-team/arbotts-omar-v3`](https://huggingface.co/arbo-team/arbotts-omar-v3)) • UTMOS `3.241 [3.199, 3.280]` • RTF `0.033` (4t CPU) • setelan bawaan: `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`.

Anda dapat memverifikasi keutuhan berkas unduhan memakai [SHA256SUMS.txt](SHA256SUMS.txt). Silsilah pelatihan lengkapnya dicatat di [MODEL_CARD.md](MODEL_CARD.md).

---

## MCU Bilingual (ESP32-S3, Tanpa PSRAM)

Berkas `mcu_bilingual_arbo_kokoro_745k_q8.bin` mengemas model hasil distilasi dwibahasa Indonesia dan Inggris (`1.56M` parameter) menjadi **`1.55 MB` INT8 C99** pada **22.05 kHz**. Model ini ditujukan bagi **ESP32-S3 tanpa PSRAM** dan perangkat tertanam ringan. Secara bawaan, sintesis bahasa Inggris memakai `speed=1.25` agar temponya tidak terlalu cepat, sedangkan bahasa Indonesia memakai `speed=1.0`.

---

## Sampel Suara

Contoh audio WAV 24 kHz dan 22.05 kHz aktif tersimpan di folder `examples/audio/`:

| Bahasa | Suara / Konteks | Teks | Audio |
| :--- | :--- | :--- | :--- |
| **ID** | **Arbo Nano Plus v3 E2E (24 kHz)** *(Sapaan, Bebas GPL)* | *"Selamat pagi Indonesia. Ini suara Arbo Nano Plus versi tiga, native dua puluh empat kilohertz, berjalan penuh di CPU dan browser tanpa ketergantungan GPL."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v3_24k_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_arbo_nano_plus_v3_24k_greeting.wav) |
| **ID-EN** | **Arbo Nano Plus v3 E2E (24 kHz)** *(Campur-Kode & UMKM, Bebas GPL)* | *"Halo tim, pengajuan NIB, BPOM, dan KUR modal usaha sudah masuk pipeline review, dan siap di-deploy ke production hari ini."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_plus_v3_24k_bilingual.wav"></audio><br>[Putar WAV](examples/audio/id_arbo_nano_plus_v3_24k_bilingual.wav) |
| **ID-EN** | **Arbo Nano v3 E2E (24 kHz, 1.50 MB br11 `.pdn`)** *(Sapaan, Bebas GPL)* | *"Halo, ini suara Arbo Nano versi tiga, ukuran 2,4 megabyte di browser dengan WebAssembly dan mesin G2P mandiri."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_v3_24k_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_arbo_nano_v3_24k_greeting.wav) |
| **ID-EN** | **Arbo Nano Tiny v3 E2E (24 kHz, 0.64 MB br11 `.pdn`)** *(Sapaan, Bebas GPL)* | *"Halo, ini suara Arbo Nano Tiny, hanya satu megabyte di browser, cepat dan ringan untuk perangkat Anda."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_arbo_nano_tiny_v3_24k_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_arbo_nano_tiny_v3_24k_greeting.wav) |
| **ID-EN** | **Nina v3.0 FP32** *(Campur-Kode Dwibahasa, Apache-2.0)* | *"Halo tim, kita meeting sore ini untuk bahas release ke production. Tolong review commit-nya sebelum merge ke branch utama, oke?"* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_bilingual_demo.wav"></audio><br>[Putar WAV](examples/audio/id_nina_v3_bilingual_demo.wav) |
| **ID** | **Nina v3.0 FP32** *(Sapaan, Apache-2.0)* | *"Selamat pagi Indonesia. ArboTTS versi tiga kini hadir dengan suara Nina bilingual dua puluh dua kilohertz yang jernih, alami, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_nina_v3_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_nina_v3_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Sapaan)* | *"Selamat pagi Indonesia. ArboTTS kini hadir dengan suara Omar dua puluh dua kilohertz yang tegas, jernih, dan berjalan penuh di CPU."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_greeting.wav"></audio><br>[Putar WAV](examples/audio/id_omar_22k_fp32_greeting.wav) |
| **ID** | **Omar 22.05 kHz FP32** *(Berita Publik)* | *"Pemerintah daerah menyiapkan layanan digital dan infrastruktur komunikasi yang cepat, aman, serta mudah diakses oleh seluruh masyarakat."* | <audio controls src="https://raw.githubusercontent.com/ARBO-TEAM/arboTTS/main/examples/audio/id_omar_22k_fp32_news.wav"></audio><br>[Putar WAV](examples/audio/id_omar_22k_fp32_news.wav) |

*Catatan: Rekaman di atas diambil sebelum kompresi pecahan `.pdn` `v3.3.0` dan pembaruan `Plus` `s5k_utmos`. Jika ingin mencoba sintesis langsung versi `v3.3.0` di peramban, buka **[arbo-team.github.io/arbotts-demo](https://arbo-team.github.io/arbotts-demo/)**.*

---

## Instalasi

Pasang paket Python dari kode sumber dengan perintah berikut:

```bash
git clone https://github.com/ARBO-TEAM/arboTTS.git
cd arboTTS
pip install -e .
```

Inferensi produksi dapat berjalan di CPU tanpa PyTorch karena hanya memerlukan `onnxruntime`, `numpy`, dan `soundfile`.

Untuk tier v3 22.05 kHz (`nina`, `omar`), pasang juga dependensi *phonemizer* eksternal:

```bash
pip install espeakng-loader phonemizer
```

Tumpukan peramban **Arbo Nano** memakai `arbo-g2p` berlisensi MIT, sehingga tidak membutuhkan `espeak-ng`.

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

Pada tier 22.05 kHz (`nina`, `omar`), ArboTTS menormalkan teks dan memperbaiki pelafalan e-pepet terhadap e-taling sebelum suara disintesis:

- **`arbotts.frontend.normalizer`** (`normalize_id_text`, `normalize_id_loanwords`): menguraikan nominal Rupiah (`Rp 750.000`), persentase (`50%`), jam (`09:30`, `pukul 14.00`), versi (`v2.7.1`), bilangan ordinal (`ke-2`), angka negatif (`-5`), nomor telepon (`0812-3456-7890`), domain (`.id`, `.com`), singkatan (`API`, `OTP`, `QR`, `PDF`, `WIB`, `ISBN`, `WA`, `NIB`, `KUR`, `PIRT`, `BPOM`, `SNI`), serta kata serapan teknis (`email`, `website`, `invoice`, `dashboard`, `update`, `support`).
- **`arbotts.frontend.en_lexicon`**: melindungi kata baku bahasa Indonesia seperti `modal` dan `model` agar tetap dibaca secara Indonesia ketika muncul pada kalimat campur-kode.
- **`arbotts.frontend.lexicon`** (`resolve_indonesian_phonemes`, `PEPET_ROOTS`, `OPEN_E_EXCEPTIONS`): membetulkan keluaran `espeak-ng` antara e-pepet `/ə/` (`rendam`, `merendam`, `teman`, `sepeda`) dan e-taling akhir kata `/e/` (`sate`, `kafe`, `tempe`), dengan tetap menjaga kata serapan Inggris berakhiran `-e` mati (`website`, `invoice`, `code`).

```python
from arbotts.frontend import normalize_id_text
from arbotts.frontend.lexicon import resolve_indonesian_phonemes

clean = normalize_id_text("Diskon 50% mulai 09:30 WIB, cek invoice di website kami.")
# -> "Diskon lima puluh persen mulai sembilan tiga puluh we i be, cek invois di websait kami."

fixed = resolve_indonesian_phonemes("rendam", "rˈɛndam")
# -> "rˈəndam"
```

### Web UI Studio dan REST API

Server FastAPI lokal beserta antarmuka peramban dapat dijalankan lewat perintah berikut:

```bash
arbotts serve --port 8000
```

Buka `http://localhost:8000`. Endpoint yang tersedia adalah sebagai berikut:

- `GET /` (antarmuka Web UI Studio)
- `GET /health` (pemeriksaan status server)
- `GET /v1/speakers` (daftar profil suara)
- `GET /v1/tiers` (daftar tier model)
- `POST /v1/audio/speech` (endpoint sintesis yang kompatibel dengan OpenAI)
- `POST /v1/audio/clone` (endpoint kloning suara dari rekaman referensi)
- `GET /v1/audition/list` (daftar sampel audisi)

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
│   ├── cli.py              # Runner CLI ('arbotts')
│   ├── downloader.py       # Pengunduh bobot dari GitHub Releases
│   ├── frontend/           # Normalizer, kamus ID/EN, G2P
│   ├── mcu_engine.py       # Pembungkus runtime MCU bilingual 1.55 MB INT8 C99
│   ├── morpher.py          # Profil persona DSP
│   ├── paradee_engine.py   # Pembungkus runtime ONNX 24 kHz untuk Arbo Nano
│   ├── server.py           # Web UI Studio dan REST API
│   ├── synthesizer.py      # Mesin terpadu VITS dan tier aktif
│   └── vc/                 # Utilitas konversi suara
├── configs/                # Profil pembicara dan resep DSP
├── examples/
│   ├── audio/              # Berkas WAV contoh
│   └── quickstart.py       # Skrip mulai cepat dwibahasa
├── tests/                  # Uji unit dan regresi
├── tools/                  # Perkakas ekspor ONNX, kuantisasi, dan inferensi
├── training/               # Skrip pelatihan lanjutan dan tolok ukur
├── MODEL_CARD.md           # Provenansi, lisensi, dan arsip tolok ukur lengkap
├── SHA256SUMS.txt          # Checksum rilis
├── pyproject.toml          # Metadata paket
├── README.md               # Dokumentasi bahasa Inggris
└── README-ID.md            # Dokumentasi bahasa Indonesia
```

---

## Lisensi, Model Card, dan Integritas

Keterangan provenansi lengkap tersedia di [MODEL_CARD.md](MODEL_CARD.md) dan daftar hash di [SHA256SUMS.txt](SHA256SUMS.txt):

- **Kode Sumber (`arbotts/`, `arbo-g2p`, `arbo_wasm`)**: [MIT License](LICENSE).
- **Model Arbo Nano Sam v3 End-to-End**: diturunkan dari `Paradee-8M v1.1` dan `Ekam/Libra-TTS` (Apache-2.0), berjalan di peramban bebas GPL tanpa `espeak-ng`.
- **Bobot Nina v3.0 & Omar v3.1 (FP32 `60.57 MB`)**: **Apache-2.0** (dasar CC0 `en/en_US/ljspeech/medium/lj-med_1000.ckpt` ditambah korpus dwibahasa Apache-2.0). Cermin unduhan: [arbo-team/arbotts-nina-v3](https://huggingface.co/arbo-team/arbotts-nina-v3) dan [arbo-team/arbotts-omar-v3](https://huggingface.co/arbo-team/arbotts-omar-v3).
- **Bobot Lama v2.6 Nina & v2.7 Omar**: **CC BY-NC-SA 4.0** (nonkomersial).
- **Fonemizer Python Eksternal (`espeak-ng`)**: **GPL-3.0**, hanya dipakai sebagai dependensi eksternal opsional pada tier VITS 22.05 kHz.

Dikelola oleh [ARBO-TEAM](https://github.com/ARBO-TEAM).

---

<details><summary>Tier Lama & Arsip (v1, v2.x, Wave 2 & v3.2.0 Arbo Nano, Kokoro, Studio Clone)</summary>

Tier terdahulu ini tetap dipertahankan di repositori untuk kebutuhan kompatibilitas dan catatan historis. Tidak ada berkas maupun aset audio yang dihapus.

### Tier Model Lama

| Tier | Berkas Model | Ukuran | Parameter | Catatan & Lisensi |
| :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** *(v3.2.0, `2A s10k`)* | `arbo_nano_sam_plus_int8.{onnx,pdn}` | `4.48 MB` br11 ONNX / `4.78 MB` br11 `.pdn` | `4.64M` | Digantikan oleh `v3.3.0` Wave 3 `s5k_utmos` (`2.69 MB` br11 `.pdn`); UTMOS `3.097`, WER `4.28%`, CER `0.87%` |
| **Arbo Nano Plus v2** *(Wave 2 `s11k`)* | `arbo_nano_sam_plus_w2_ws11k_int8.onnx` | `8.09 MB` ONNX / `7.33 MB` br11 `.pdn` | `7.33M` | Digantikan oleh Sam v3 E2E; UTMOS `3.046`, WER `4.29%`, CER `0.80%` |
| **Arbo Nano 2B** *(Wave 2 `voc11k`)* | `arbo_nano_sam_2b_w2_ws11k_int8.onnx` | `2.71 MB` ONNX / `2.41 MB` br11 `.pdn` | `2.24M` | Digantikan oleh Sam v3 E2E `2B s8k`; UTMOS `2.478`, WER `4.09%`, CER `0.66%` |
| **Standard v1** *(bawaan CLI)* | `arbotts_v1.onnx` | `60.57 MB` | `23.66M` | VITS dasar (Hidden 192, Filter 768, 6 layer, ResBlock1), 22.05 kHz |
| **Small v1** | `arbotts_small.onnx` | `31.29 MB` | `8.39M` | VITS hasil distilasi (Hidden 128, Filter 512, 4 layer, ResBlock2), 22.05 kHz |
| **Tiny** *(Peta jalan)* | `arbotts_tiny.onnx` | `~12.8 MB` | `~3.65M` | Rencana VITS (Hidden 96, Filter 256, 3 layer, ResBlock2) |
| **Nina v2.6** *(`nina-v2` / `nina-int8`)* | `arbotts_v2_nina_fp32.onnx` / `arbotts_v2_nina_int8.onnx` | `60.57 MB` FP32 / `18.43 MB` INT8 | `23.66M` | VITS wanita Indonesia versi lama, **`CC BY-NC-SA 4.0` (nonkomersial)** |
| **Omar v2.7** *(`omar-v2` / `omar-int8`)* | `arbotts_v2_omar_fp32.onnx` / `arbotts_v2_omar_int8.onnx` | `60.57 MB` FP32 / `18.43 MB` INT8 | `23.66M` | VITS pria Indonesia versi lama, **`CC BY-NC-SA 4.0` (nonkomersial)** |
| **Kokoro ONNX** *(v2.3)* | `model_quantized.onnx` | `~88 MB` | `82M` | StyleTTS 2 + iSTFTNet (24 kHz, INT8) |
| **Studio Clone** | `Qwen3-SpeechLM` | `~550 MB` | `1.7B` (1.58-bit) | LM codec suara autoregresif untuk kloning suara *zero-shot* |

### Persona Suara Studio (v2.0)

Tujuh persona berbasis DSP dapat dipakai pada tier lama `standard` dan `small` melalui opsi `-sp`:

- **Pria:** `arbo` (penyiar berita formal, bawaan), `bimo` (bariton berat), `dimas` (muda kasual), `danu` (narator tenang).
- **Wanita:** `arba` (pembawa berita), `sita` (asisten interaktif), `maya` (pencerita tenang).

### Contoh CLI Lama dan Kloning Suara

```bash
# Legacy Standard v1 / Small v1
arbotts "Halo, selamat datang di ArboTTS!" -o halo_id.wav -l id
arbotts "Proses selesai dalam waktu sekejap." --tier small -o small_out.wav
arbotts "Harga beras medium stabil hari ini." -sp bimo -s 0.85 -o news.wav

# Legacy v2.6 Nina & v2.7 Omar (CC BY-NC-SA 4.0, nonkomersial)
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

### Sampel Audio Lama

Seluruh berkas WAV lama tetap tersimpan di `examples/audio/`:

- Arbo Nano Wave 2 lama: [id_arbo_nano_plus_v2_24k_greeting.wav](examples/audio/id_arbo_nano_plus_v2_24k_greeting.wav), [id_arbo_nano_plus_v2_24k_bilingual.wav](examples/audio/id_arbo_nano_plus_v2_24k_bilingual.wav), [id_arbo_nano_2b_24k_browser.wav](examples/audio/id_arbo_nano_2b_24k_browser.wav)
- Nina 22.05 kHz lama: [id_nina_22k_fp32_greeting.wav](examples/audio/id_nina_22k_fp32_greeting.wav), [id_nina_22k_fp32_news.wav](examples/audio/id_nina_22k_fp32_news.wav), [id_nina_22k_int8_summary.wav](examples/audio/id_nina_22k_int8_summary.wav)
- Omar 22.05 kHz INT8 lama: [id_omar_22k_int8_summary.wav](examples/audio/id_omar_22k_int8_summary.wav)
- Sampel Standard v1: [id_halo_pagi.wav](examples/audio/id_halo_pagi.wav), [id_berita_pasar.wav](examples/audio/id_berita_pasar.wav), [en_good_morning.wav](examples/audio/en_good_morning.wav), [en_lightweight.wav](examples/audio/en_lightweight.wav)

### Ringkasan Riwayat Rilis

- **v1.0–v1.2:** Pelatihan lanjutan VITS dasar dwibahasa, CLI, kamus e-pepet/e-taling, dan Web UI Studio FastAPI.
- **v2.0–v2.1:** Tujuh persona suara berbasis DSP dan kloning suara *zero-shot* ToneColorConverter.
- **v2.3–v2.5:** Tier Kokoro ONNX 24 kHz dan MCU Bilingual INT8 C99 (`1.55 MB`).
- **v2.6–v2.7:** Tier VITS lama Nina dan Omar 22.05 kHz (`CC BY-NC-SA 4.0`) beserta normalizer bahasa Indonesia.
- **v3.0–v3.1:** Bobot FP32 Commercial-Clean Apache-2.0 Nina v3.0 dan Omar v3.1 yang terverifikasi pada `ARBO-TTS-Bench-ID`.
- **v3.2.0:** Trio `ParadeeE2E` grafik tunggal (`Plus` `2A s10k`, `Nano` `2B s8k`, `Tiny` `2C s6k`).
- **v3.3.0:** Kompresi pecahan `.pdn` v1 (`-34.2%` sampai `-43.6%` br11 di dalam wadah `ARBOPDN1`), `arbo_wasm` v3.3.0 (SIMD `i16`, Dirichlet `O(1)`, 2-FFT riil, *streaming* per bingkai `arbo_stream_*`, `59x–165x RT`, TTFA `7.2–35.8 ms`), Wave 3 `Plus` `s5k_utmos`, serta perlindungan kata Indonesia `model` pada G2P.

</details>
