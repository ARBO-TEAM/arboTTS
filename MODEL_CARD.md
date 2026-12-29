# ArboTTS Model Card and License Provenance

This document records the licensing boundaries, training lineage, evaluation metrics, runtime dependencies, and intended use of ArboTTS source code and published ONNX weights.

## 1. Licensing Separation

ArboTTS separates **source code licensing** from **model weight licensing** and **runtime phonemizer dependencies**:

| Component | Artifact / Package | License | Commercial Use | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Source Code** | `arbotts/` Python library, CLI, REST API, frontend G2P, tests | **MIT** | **Yes** | Original repository code under [LICENSE](LICENSE). |
| **Nina 22.05 kHz (`v3.0.0`, `"nina"` / `"nina-v3"`)** | `arbotts_v3_nina_fp32.onnx` (FP32 only, 60.57 MB / 63,516,051 bytes), `arbotts_v3_nina_fp32.onnx.json` ([HuggingFace](https://huggingface.co/arbo-team/arbotts-nina-v3)) | **Apache-2.0** | **Yes (Commercial-Clean)** | **PUBLISHED.** Trained from Public Domain / CC0 base (`en/en_US/ljspeech/medium/lj-med_1000.ckpt`) + 3,426-clip Apache-2.0 bilingual ID + ID-EN corpus (`Ekam/Libra-TTS`, distilled from `Qwen3-TTS` Apache-2.0). Zero `news_tts`, zero `lessac`, zero `CC BY-NC-SA 4.0`. |
| **Omar 22.05 kHz (`v3.1.0`, `"omar"` / `"omar-v3"`)** | `arbotts_v3_omar_fp32.onnx` (FP32 only, 60.57 MB / 63,516,051 bytes), `arbotts_v3_omar_fp32.onnx.json` ([HuggingFace](https://huggingface.co/arbo-team/arbotts-omar-v3)) | **Apache-2.0** | **Yes (Commercial-Clean)** | **PUBLISHED.** Trained from Public Domain / CC0 base (`en/en_US/ljspeech/medium/lj-med_1000.ckpt`) + 3,447-clip Apache-2.0 synthetic bilingual ID + ID-EN corpus (`3.952 hours`: `2,397` ID + `1,050` CS; dual-filtered SpeechMOS UTMOS >= `3.20` + Whisper small CUDA; mean source UTMOS `3.9541`). Zero `news_tts`, zero `lessac`, zero `CC BY-NC-SA 4.0`. |
| **Nina 22.05 kHz Legacy (`v2.6.0`, `"nina-v2"` / `"nina-int8"`)** | `arbotts_v2_nina_fp32.onnx`, `arbotts_v2_nina_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Legacy release fine-tuned from Piper `id_ID-news_tts-medium` (CC BY-NC-SA 4.0) on `Ekam/Libra-TTS` (Apache-2.0). |
| **Omar 22.05 kHz Legacy (`v2.7.0`, `"omar-v2"` / `"omar-int8"`)** | `arbotts_v2_omar_fp32.onnx`, `arbotts_v2_omar_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Legacy release fine-tuned from Piper `id_ID-news_tts-medium` (CC BY-NC-SA 4.0) on `Ekam/Libra-TTS` (Apache-2.0). |
| **Runtime Phonemizer** | `espeak-ng` / `espeakng-loader` | **GPL-3.0** | Subject to GPL-3.0 | Separate external runtime dependency invoked via `phonemizer` for IPA G2P; independent of model weight licensing. |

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

### Arbo Nano (Sam, Native 24 kHz Mono, GPL-Free Browser Stack)

All Arbo Nano models emit **native 24 kHz mono** audio and run with the MIT-licensed, zero-`espeak-ng` `arbo-g2p` frontend plus the custom `arbo_wasm` WebAssembly runtime (no GPL dependency in the browser stack).

| Tier | Artifacts | Params | Size (ONNX / `.pdn` v1) | Speed | `ARBO-TTS-Bench-ID` (120 utts, Whisper large-v3-turbo) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** (Sam, Stage 2A v2 step 11,000 MP-INT8) | `arbo_nano_sam_plus_int8.onnx` (local: `arbo_nano_sam_plus_w2_ws11k_int8.onnx`), `arbo_nano_sam_plus_int8.pdn` | 7.33M | `8.09 MB` ONNX / `8.08 MB` raw (`8,084,944 B`), **`7.33 MB` br11** (`7,332,110 B`) | `39.8x RT` (`RTF 0.0251`, 1-thread CPU ORT) | UTMOS `3.046`, WER `4.29%`, CER `0.80%`, DSP Pass `100.0%` (120/120) | Published (HF `arbo-nano-sam-24k`) |
| **Arbo Nano** (Sam, Stage 2B Wave 2 step 11,000 MP-INT8) | `arbo_nano_sam_int8.onnx` (local: `arbo_nano_sam_2b_w2_ws11k_int8.onnx`), `arbo_nano_sam_int8.pdn` | 2.24M | `2.71 MB` ONNX / `2.64 MB` raw (`2,644,640 B`), **`2.41 MB` br11** (`2,409,897 B`) | `50.6x RT` (`RTF 0.0198`, 1-thread CPU ORT); `11.70x RT` (Node v24 1-thread WASM relaxed-simd, 9.64s in 823.5 ms) | UTMOS `2.478`, WER `4.09%`, CER `0.66%`, DSP Pass `100.0%` (120/120) | Published (HF `arbo-nano-sam-24k`) |
| **Arbo Nano Tiny** (Stage 2C) | TBD | TBD | `< 1 MB` br11 target | TBD | TBD | Coming Soon (not yet trained/released) |

- **GPL-Free Browser Stack Payload:** `arbo-g2p` JS (`27.9 kB` br11 / `27,918 B`, `1,080/1,080` parity test, zero `espeak-ng`) + `arbo_wasm` (`52.0 kB` br11 relaxed-simd / `52.1 kB` br11 simd128) + `arbo-nano-sam` `.pdn` (`2.41 MB` br11 / `2,409,897 B`) = **`2.49 MB` br11** (`2,491,090 B`) cold model + engine + G2P payload.
- **Provenance & Licensing:** Distilled/fine-tuned with Apache-2.0 provenance from `Paradee-8M v1.1` and `Ekam/Libra-TTS` audio data; `arboTTS` and `arbo-g2p` source code are MIT-licensed.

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

All four models below were scored with the same `faster-whisper large-v3-turbo` ASR evaluator and SpeechMOS `utmos22_strong` on `ARBO-TTS-Bench-ID` (120/120):

| Model | Size / Format | Sample Rate / Threads | UTMOS | WER | CER | DSP Pass | RTF (CPU) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArboTTS-v3.0-Nina-FP32`** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.652** | 6.68% | 1.35% | 100.0% | 0.034 |
| **`ArboTTS-v3.1-Omar-FP32`** | `60.57 MB` | `22.05 kHz`, 4t CPU | **3.241** | 9.13% | 1.98% | 100.0% | 0.033 |
| **`Arbo Nano Plus`** (v2 step 11k, MP-INT8) | `7.33 MB` br11 / `8.09 MB` ONNX | `24 kHz`, 1t CPU | **3.046** | **4.29%** | **0.80%** | 100.0% | 0.025 |
| **`Arbo Nano`** (2B Wave 2 step 11k, MP-INT8) | `2.41 MB` br11 / `2.71 MB` ONNX | `24 kHz`, 1t CPU | **2.478** | **4.09%** | **0.66%** | 100.0% | **0.020** |

## 4. Runtime Dependencies and Compliance Notes

- **Weight vs. Runtime Distinction:** `arbotts_v3_nina_fp32.onnx` and `arbotts_v3_omar_fp32.onnx` model weights are licensed under **Apache-2.0** and ArboTTS source code is licensed under **MIT**. Commercial deployment of the weights and library is permitted under those licenses.
- **ONNX Runtime (`onnxruntime`), NumPy, SoundFile, SciPy, FastAPI:** Permissively licensed (MIT / BSD).
- **`espeak-ng` (`GPL-3.0`):** Separate external runtime dependency used for Indonesian (`id`) and English (`en-us`) IPA phonemization. Commercial distributions bundling `espeak-ng` must comply with GPL-3.0 obligations or substitute a permissively licensed G2P backend.
- **Bilingual Code-Switching Frontend (`arbotts/frontend/en_lexicon.py`):** Self-contained MIT-licensed lexicon and affix splitter with zero third-party data dependencies.

## 5. Verification and Integrity

Verify downloaded release ONNX binaries and configs against [SHA256SUMS.txt](SHA256SUMS.txt) before deployment:

```bash
sha256sum -c SHA256SUMS.txt
```

On Windows PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 arbotts_v3_nina_fp32.onnx, arbotts_v3_omar_fp32.onnx
```

## 6. Limitations and Responsible Use

- Nina `v3.0.0` (`2,376` ID + `1,050` ID-EN clips) and Omar `v3.1.0` (`2,397` ID + `1,050` ID-EN clips) are natively trained on bilingual Indonesian and ID-EN code-switching data; legacy `v2.6.0` / `v2.7.0` tiers rely primarily on Indonesian phonology with English IPA projection.
- Do not use ArboTTS or its voice cloning endpoints to impersonate real individuals without explicit consent.
