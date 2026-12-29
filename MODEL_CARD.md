# ArboTTS Model Card and License Provenance

This document records the licensing boundaries, training lineage, evaluation metrics, runtime dependencies, and intended use of ArboTTS source code and published ONNX and `.pdn` v1 weights.

## 1. Licensing Separation

ArboTTS separates **source code licensing** from **model weight licensing** and **runtime phonemizer dependencies**:

| Component | Artifact / Package | License | Commercial Use | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Source Code** | `arbotts/` Python library, CLI, REST API, frontend G2P, `arbo-g2p` JS, tests | **MIT** | **Yes** | Original repository code under [LICENSE](LICENSE). |
| **Arbo Nano Sam v3 End-to-End Trio** (`Plus`, `Nano`, `Tiny`) | `arbo_nano_sam_plus_int8.{onnx,pdn}`, `arbo_nano_sam_int8.{onnx,pdn}`, `arbo_nano_sam_tiny_int8.{onnx,pdn}` ([HuggingFace](https://huggingface.co/arbo-team/arbo-nano-sam-24k)) | **Apache-2.0** (provenance) | **Yes** | Derived from `Paradee-8M v1.1` and `Ekam/Libra-TTS` (`Apache-2.0`). Runs on MIT `arbo-g2p` + `arbo_wasm` with zero `espeak-ng` / GPL runtime dependency in the browser. |
| **Nina 22.05 kHz (`v3.0.0`, `"nina"` / `"nina-v3"`)** | `arbotts_v3_nina_fp32.onnx` (FP32 only, 60.57 MB / 63,516,051 bytes), `arbotts_v3_nina_fp32.onnx.json` ([HuggingFace](https://huggingface.co/arbo-team/arbotts-nina-v3)) | **Apache-2.0** | **Yes (Commercial-Clean)** | **PUBLISHED.** Trained from Public Domain / CC0 base (`en/en_US/ljspeech/medium/lj-med_1000.ckpt`) + 3,426-clip Apache-2.0 bilingual ID + ID-EN corpus (`Ekam/Libra-TTS`, distilled from `Qwen3-TTS` Apache-2.0). Zero `news_tts`, zero `lessac`, zero `CC BY-NC-SA 4.0`. |
| **Omar 22.05 kHz (`v3.1.0`, `"omar"` / `"omar-v3"`)** | `arbotts_v3_omar_fp32.onnx` (FP32 only, 60.57 MB / 63,516,051 bytes), `arbotts_v3_omar_fp32.onnx.json` ([HuggingFace](https://huggingface.co/arbo-team/arbotts-omar-v3)) | **Apache-2.0** | **Yes (Commercial-Clean)** | **PUBLISHED.** Trained from Public Domain / CC0 base (`en/en_US/ljspeech/medium/lj-med_1000.ckpt`) + 3,447-clip Apache-2.0 synthetic bilingual ID + ID-EN corpus (`3.952 hours`: `2,397` ID + `1,050` CS; dual-filtered SpeechMOS UTMOS >= `3.20` + Whisper small CUDA; mean source UTMOS `3.9541`). Zero `news_tts`, zero `lessac`, zero `CC BY-NC-SA 4.0`. |
| **Nina 22.05 kHz Legacy (`v2.6.0`, `"nina-v2"` / `"nina-int8"`)** | `arbotts_v2_nina_fp32.onnx`, `arbotts_v2_nina_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Legacy release fine-tuned from Piper `id_ID-news_tts-medium` (CC BY-NC-SA 4.0) on `Ekam/Libra-TTS` (Apache-2.0). |
| **Omar 22.05 kHz Legacy (`v2.7.0`, `"omar-v2"` / `"omar-int8"`)** | `arbotts_v2_omar_fp32.onnx`, `arbotts_v2_omar_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Legacy release fine-tuned from Piper `id_ID-news_tts-medium` (CC BY-NC-SA 4.0) on `Ekam/Libra-TTS` (Apache-2.0). |
| **Runtime Phonemizer** | `espeak-ng` / `espeakng-loader` | **GPL-3.0** | Subject to GPL-3.0 | Separate external runtime dependency invoked via `phonemizer` for IPA G2P on 22.05 kHz VITS tiers only; not used by Arbo Nano. |

## 2. Published Model Tiers

### Nina 22.05 kHz (`v3.0.0`) — PUBLISHED & COMMERCIAL-CLEAN (Apache-2.0)
- **Tiers:** `"nina"` (default Nina alias) and `"nina-v3"`
- **Hub Mirror:** [arbo-team/arbotts-nina-v3](https://huggingface.co/arbo-team/arbotts-nina-v3)
- **Files:** `arbotts_v3_nina_fp32.onnx` (`63,516,051 bytes` / `60.57 MB`, FP32 only), `arbotts_v3_nina_fp32.onnx.json`
- **SHA-256 (`arbotts_v3_nina_fp32.onnx`):** `27C8D32D25C6AC85AAD9E924533BA3D2FDE307F9AC380EC43B47F2027B312E68`
- **SHA-256 (`arbotts_v3_nina_fp32.onnx.json`):** `47C6130B488D67A73D9E3FE07C46F6909F8EB49973B1EB462B46D3A70474E456`
- **Release Scope:** Published as **FP32 only** (`60.57 MB` / `63,516,051 bytes`).
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** `rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt` (**Public Domain / CC0**; zero `news_tts`, zero `lessac`, zero `CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** 3,426 bilingual Indonesian + ID-EN code-switching clips (`3.863 hours`, `22.05 kHz`; `2,376` Indonesian + `1,050` ID-EN code-switching; mean UTMOS `4.0042`; dual-filtered with SpeechMOS UTMOS >= `3.20` + Whisper small ASR) synthesized with `Ekam/Libra-TTS` (`Apache-2.0`, distilled from `Qwen3-TTS` `Apache-2.0`)
- **Selected Checkpoint & Metrics:** `epoch=1077-val_mos=3.8400.ckpt` (`val_mos 3.8400`, run best `val_mel 0.4117`)
- **Held-Out Benchmark (5-Sentence ID-EN Code-Switching, CPU FP32, `scales=[0.45, 1.0, 0.65]`):** mean UTMOS `4.0728` (up from `3.4853` in `v2.7.2`), CPU latency `112-155 ms`
- **Effective Weight License:** **Apache-2.0** (commercial use permitted)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`

### Omar 22.05 kHz (`v3.1.0`) — PUBLISHED & COMMERCIAL-CLEAN (Apache-2.0)
- **Tiers:** `"omar"` (default Omar alias) and `"omar-v3"`
- **Hub Mirror:** [arbo-team/arbotts-omar-v3](https://huggingface.co/arbo-team/arbotts-omar-v3)
- **Files:** `arbotts_v3_omar_fp32.onnx` (`63,516,051 bytes` / `60.57 MB`, FP32 only), `arbotts_v3_omar_fp32.onnx.json` (`5,774 bytes`)
- **SHA-256 (`arbotts_v3_omar_fp32.onnx`):** `1EEDC8ADF9C65F6847A76E73B27C96D8C5C4377BD1E174DF97FE920513427837`
- **SHA-256 (`arbotts_v3_omar_fp32.onnx.json`):** `5769B555C62BB40F27E24FFFBDA7F2EF87755C5CF4791ED2C343B9CA8FD2959D`
- **Release Scope:** Published as **FP32 only** (`60.57 MB` / `63,516,051 bytes`).
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** `rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt` (**Public Domain / CC0**; zero `news_tts`, zero `lessac`, zero `CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** Apache-2.0 synthetic bilingual Indonesian + ID-EN code-switching corpus (`3,447` clean clips, `3.952 hours`: `2,397` ID + `1,050` CS, dual-filtered SpeechMOS UTMOS >= `3.20` + Whisper small CUDA; mean source UTMOS `3.9541`)
- **Selected Checkpoint:** `epoch=1085-val_mos=3.3377.ckpt` (chosen via 120-utterance `ARBO-TTS-Bench-ID` bakeoff against `epoch=1065` and `epoch=1080`)
- **Held-Out Benchmark (5-Sentence ID-EN Code-Switching, CPU FP32, `scales=[0.50, 1.0, 0.70]`):** mean UTMOS `3.4350`, CPU latency `123–241 ms`
- **Effective Weight License:** **Apache-2.0** (commercial use permitted)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`

### Arbo Nano Sam v3 End-to-End (Native 24 kHz Mono, GPL-Free Browser Stack)

Sam v3 adopts the single-graph **`ParadeeE2E`** architecture. It removes the intermediate 80-dim `log_mel` spectrogram and stride-2 `mel_adapter` bottleneck, routing acoustic latent `z` directly into an 80 fps `Conv1d` bridge and `SourceFilterHead2` inside one `.onnx` / `.pdn` v1 graph. All three tiers emit **native 24 kHz mono** audio and run with the MIT-licensed, zero-`espeak-ng` `arbo-g2p` frontend plus `arbo_wasm`.

| Tier | Canonical Files | Params | ONNX INT8 (Raw / br11) | `.pdn` v1 INT8 (Raw / br11) | Cold Browser Stack (br11) | SHA-256 (ONNX / `.pdn`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** (`2A E2E s10k`) | `arbo_nano_sam_plus_int8.onnx`, `arbo_nano_sam_plus_int8.pdn` | `4,636,518` (`4.64M`) | `5,261,101 B` (`5.26 MB`) / `4,482,741 B` (`4.48 MB`) | `5,256,048 B` (`5.26 MB`) / `4,775,055 B` (`4.78 MB`) | `4.86 MB` (`4,856,468 B`) | ONNX: `51a4e246fba93e6cde13c74816be40a2b1431d62e95a5e2aa702c7848d1d3fe7`<br>`.pdn`: `8c94e706ac3672ed127ce6a1a4428eeff5f15ddf754bc167ff74d475f708e9ce` |
| **Arbo Nano** (`2B E2E s8k`) | `arbo_nano_sam_int8.onnx`, `arbo_nano_sam_int8.pdn` | `2,263,734` (`2.26M`; `2,243,094` in `.pdn`) | `2,717,785 B` (`2.72 MB`) / `2,209,537 B` (`2.21 MB`) | `2,642,048 B` (`2.64 MB`) / `2,406,538 B` (`2.41 MB`) | `2.49 MB` (`2,487,951 B`) | ONNX: `551f9d22dcd3341881dfe8930fbaf5d94b96552dcf404989a79bc9cc15e22ac7`<br>`.pdn`: `5817cb32d6281af5956c21f0d04cca25aba9885de53b1e65f8332271937230fc` |
| **Arbo Nano Tiny** (`2C E2E s6k`) | `arbo_nano_sam_tiny_int8.onnx`, `arbo_nano_sam_tiny_int8.pdn` | `882,678` (`0.88M`) | `1,210,380 B` (`1.21 MB`) / `898,093 B` (`0.898 MB`) | `1,066,400 B` (`1.07 MB`) / `967,835 B` (`0.968 MB`) | `1.05 MB` (`1,049,248 B`) | ONNX: `08dbf07b2bd5b0f49f1862cb9d6c604cc8d4646364f6bba9d28dd40cc28ddb0c`<br>`.pdn`: `4503a83c735599ef75531e869cd3110bf88aea1c211a22cb62f3a21c79c11004` |

- **Shared GPL-Free Browser Stack (br11):**
  - `arbo-g2p`: `27,913 B` (`27.9 kB` br11; `arbo_g2p.mjs` `6,577 B`, `arbo_g2p_data.json` `20,750 B`, `tokenizer.json` `586 B`), verified at `1,080/1,080` parity. Includes Indonesian acronym expansions (`NIB`, `KUR`, `PIRT`, `BPOM`, `SNI`) and keeps Indonesian `modal` protected from English G2P promotion.
  - `arbo_wasm`: `arbo_wasm_relaxed.wasm` `53,500 B` (`53.5 kB` br11), `arbo_wasm_simd128.wasm` `53,490 B` (`53.5 kB` br11).
  - Cold totals (`model .pdn br11 + 53,500 + 27,913`): Plus `4,856,468 B` (`4.86 MB`), Nano `2,487,951 B` (`2.49 MB`), Tiny `1,049,248 B` (`1.05 MB`).
- **Measured Runtime Speed:**
  - **Plus (`2A s10k`):** `43.3x RT` (`RTF 0.0231`, 1t CPU ORT), `9.62x RT` (Node v24 WASM `relaxed-simd`).
  - **Nano (`2B s8k`):** `50.3x RT` (`RTF 0.0199`, 1t CPU ORT), `12.61x RT` (Node v24 WASM `relaxed-simd`), `11.84x RT` (`simd128`).
  - **Tiny (`2C s6k`):** `61.0x RT` (`RTF 0.0164`, 1t CPU ORT), `23.77x RT` (Node v24 WASM `relaxed-simd`).
- **Provenance & Licensing:** Derived from `Paradee-8M v1.1` and `Ekam/Libra-TTS` (`Apache-2.0`); `arboTTS` and `arbo-g2p` source code are MIT-licensed.

### Legacy Non-Commercial Tiers (`CC BY-NC-SA 4.0`)

#### Nina 22.05 kHz Legacy (`v2.6.0`, `"nina-v2"` / `"nina-int8"`)
- **Files:** `arbotts_v2_nina_fp32.onnx` (60.57 MB), `arbotts_v2_nina_int8.onnx` (18.43 MB)
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** Piper `id_ID-news_tts-medium` (`CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** `Ekam/Libra-TTS` Indonesian female voice subset (`Apache-2.0`)
- **Effective Weight License:** `CC BY-NC-SA 4.0` (ShareAlike and Non-Commercial terms propagate from the base checkpoint)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`

#### Omar 22.05 kHz Legacy (`v2.7.0`, `"omar-v2"` / `"omar-int8"`)
- **Files:** `arbotts_v2_omar_fp32.onnx` (60.57 MB), `arbotts_v2_omar_int8.onnx` (18.43 MB)
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** Piper `id_ID-news_tts-medium` (`CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** `Ekam/Libra-TTS` Indonesian male voice subset (`Apache-2.0`)
- **Effective Weight License:** `CC BY-NC-SA 4.0` (ShareAlike and Non-Commercial terms propagate from the base checkpoint)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`

## 3. Verified Benchmark (`ARBO-TTS-Bench-ID`, 120 Utterances)

Evaluated on the full `120/120` utterance suite from [ARBO-TTS-Bench-ID](https://github.com/ARBO-TEAM/arbo-tts-bench-id) (`faster-whisper` `small` CUDA, SpeechMOS `utmos22_strong`, CPU `num_threads=4`, 95% bootstrap CI):

| Model | Weight License | UTMOS (95% CI) | WER Best | CER Best | DSP Pass | Anomaly | RTF (CPU) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArboTTS-v3.0-Nina-FP32`** *(v3.1.0 frontend)* | **Apache-2.0** | **3.652 [3.610, 3.691]** | **16.36%** | **3.81%** | **100.0%** | **0.0%** | **0.034** |
| **`ArboTTS-v3.1-Omar-FP32`** *(`ep1085`, v3.1.0 frontend)* | **Apache-2.0** | **3.241 [3.199, 3.280]** | **20.53%** | **5.15%** | **100.0%** | **0.0%** | **0.033** |
| `ArboTTS-v2.6-Nina-FP32` *(Legacy)* | CC BY-NC-SA 4.0 | 3.373 [3.336, 3.413] | 18.52% | 4.68% | 100.0% | 0.0% | 0.034 |
| `ArboTTS-v2.7-Omar-FP32` *(Legacy)* | CC BY-NC-SA 4.0 | 3.019 [2.968, 3.073] | 24.44% | 6.40% | 100.0% | 0.0% | 0.037 |

### Fair Apples-to-Apples Comparison (`faster-whisper large-v3-turbo`, 120/120)

All models below were scored with the same `faster-whisper large-v3-turbo` ASR evaluator and SpeechMOS `utmos22_strong` on `ARBO-TTS-Bench-ID` (`120/120`):

| Model | Size / Format | Sample Rate / Threads | UTMOS (95% CI) | WER (95% CI) | CER (95% CI) | DSP Pass | Anom/Trunc/Halluc | RTF (CPU) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArboTTS-v3.0-Nina-FP32`** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.652** `[3.610, 3.691]` | 6.68% | 1.35% | `120/120` | `0.0%` | 0.034 |
| **`ArboTTS-v3.1-Omar-FP32`** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.241** `[3.199, 3.280]` | 9.13% | 1.98% | `120/120` | `0.0%` | 0.033 |
| **`Arbo Nano Plus`** *(Sam v3 E2E `2A s10k` INT8)* | `4.78 MB` br11 `.pdn` / `4.48 MB` br11 ONNX | `24 kHz`, 1t CPU | **3.097** `[3.059, 3.134]` | **4.28%** `[3.08, 5.54]` | 0.87% `[0.58, 1.20]` | `120/120` | `0.0%` | 0.0231 (`43.3x RT`) |
| **`Arbo Nano`** *(Sam v3 E2E `2B s8k` INT8)* | `2.41 MB` br11 `.pdn` / `2.21 MB` br11 ONNX | `24 kHz`, 1t CPU | 2.774 `[2.739, 2.810]` | 4.31% `[3.01, 5.60]` | **0.80%** `[0.52, 1.12]` | `120/120` | `0.0%` | 0.0199 (`50.3x RT`) |
| **`Arbo Nano Tiny`** *(Sam v3 E2E `2C s6k` INT8)* | `0.968 MB` br11 `.pdn` / `0.898 MB` br11 ONNX | `24 kHz`, 1t CPU | 2.610 `[2.581, 2.641]` | 5.17% `[3.75, 6.69]` | 0.98% `[0.64, 1.36]` | `120/120` | `0.0%` | **0.0164** (`61.0x RT`) |
| `Arbo Nano Plus v2` *(Wave 2 `s11k`, superseded)* | `7.33 MB` br11 `.pdn` / `8.09 MB` ONNX | `24 kHz`, 1t CPU | 3.046 | 4.29% | 0.80% | `120/120` | `0.0%` | 0.0251 (`39.8x RT`) |
| `Arbo Nano 2B` *(Wave 2 `voc11k`, superseded)* | `2.41 MB` br11 `.pdn` / `2.71 MB` ONNX | `24 kHz`, 1t CPU | 2.478 | 4.09% | 0.66% | `120/120` | `0.0%` | 0.0198 (`50.6x RT`) |

- **Sam v3 E2E gains vs. previous Arbo Nano releases:**
  - `2B E2E s8k`: `+0.299` UTMOS vs. old 2B `ws_voc12k` (`2.475`), `+0.296` vs. old `voc11k` (`2.478`).
  - `2C E2E s6k`: `+0.242` UTMOS vs. old Tiny (`2.369`), `+0.135` vs. old 2B (`2.475`).

## 4. Runtime Dependencies and Compliance Notes

- **Weight vs. Runtime Distinction:** `arbotts_v3_nina_fp32.onnx` and `arbotts_v3_omar_fp32.onnx` model weights are licensed under **Apache-2.0**, the Arbo Nano Sam v3 End-to-End weights carry **Apache-2.0** provenance from `Paradee-8M v1.1` and `Ekam/Libra-TTS`, and ArboTTS / `arbo-g2p` source code is licensed under **MIT**. Commercial deployment of the weights and library is permitted under those licenses.
- **ONNX Runtime (`onnxruntime`), NumPy, SoundFile, SciPy, FastAPI:** Permissively licensed (MIT / BSD).
- **`espeak-ng` (`GPL-3.0`):** Separate external runtime dependency used only for 22.05 kHz VITS Indonesian (`id`) and English (`en-us`) IPA phonemization. Arbo Nano browser and CPU inference using `arbo-g2p` has zero `espeak-ng` dependency.
- **Bilingual Code-Switching Frontend (`arbotts/frontend/en_lexicon.py`):** Self-contained MIT-licensed lexicon and affix splitter paired with a curated BSD-2-Clause CMUdict subset (1,401 English words), while protecting Indonesian words such as `modal`.

## 5. Verification and Integrity

Verify downloaded release ONNX / `.pdn` binaries and configs against [SHA256SUMS.txt](SHA256SUMS.txt) before deployment:

```bash
sha256sum -c SHA256SUMS.txt
```

On Windows PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 arbotts_v3_nina_fp32.onnx, arbotts_v3_omar_fp32.onnx
```

## 6. Limitations and Responsible Use

- **Size vs. Quality Tradeoffs (Sam v3 E2E):** `Plus` (`4.86 MB` cold br11) stays below the `60.57 MB` VITS FP32 voices on UTMOS (`3.097` vs. `3.652` / `3.241`), though its `ARBO-TTS-Bench-ID` WER (`4.28%`) and CER (`0.87%`) are lower. `Nano` (`2.49 MB` cold br11) trades slightly higher WER (`4.31%` vs. `4.09%`) and CER (`0.80%` vs. `0.66%`) for a `+0.296` UTMOS gain over the previous 2B `voc11k` release. `Tiny` (`1.05 MB` cold br11) trades naturalness (`UTMOS 2.610`) and error rates (`WER 5.17%`, `CER 0.98%`) for sub-1 MB model weights (`0.968 MB` br11 `.pdn`) and `23.77x RT` WASM speed.
- Nina `v3.0.0` (`2,376` ID + `1,050` ID-EN clips) and Omar `v3.1.0` (`2,397` ID + `1,050` ID-EN clips) are natively trained on bilingual Indonesian and ID-EN code-switching data; legacy `v2.6.0` / `v2.7.0` tiers rely primarily on Indonesian phonology with English IPA projection.
- Do not use ArboTTS or its voice cloning endpoints to impersonate real individuals without explicit consent.
