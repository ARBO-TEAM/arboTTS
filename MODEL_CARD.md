# ArboTTS Model Card and License Provenance

This document records the licensing boundaries, training lineage, evaluation metrics, runtime dependencies, and intended use of ArboTTS source code and published ONNX weights.

## 1. Licensing Separation

ArboTTS separates **source code licensing** from **model weight licensing** and **runtime phonemizer dependencies**:

| Component | Artifact / Package | License | Commercial Use | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Source Code** | `arbotts/` Python library, CLI, REST API, frontend G2P, tests | **MIT** | **Yes** | Original repository code under [LICENSE](LICENSE). |
| **Nina 22.05 kHz (`v3.0.0`, `"nina"` / `"nina-v3"`)** | `arbotts_v3_nina_fp32.onnx` (FP32 only, 60.57 MB / 63,516,051 bytes), `arbotts_v3_nina_fp32.onnx.json` | **Apache-2.0** | **Yes (Commercial-Clean)** | **PUBLISHED.** Trained from Public Domain / CC0 base (`en/en_US/ljspeech/medium/lj-med_1000.ckpt`) + 3,426-clip Apache-2.0 bilingual ID + ID-EN corpus (`Ekam/Libra-TTS`, distilled from `Qwen3-TTS` Apache-2.0). Zero `news_tts`, zero `lessac`, zero `CC BY-NC-SA 4.0`. |
| **Omar 22.05 kHz (`v3.0`, Upcoming)** | Commercial-Clean Omar `v3.0` | **Apache-2.0 (Target)** | **In Training / Upcoming** | Currently in training on the same commercial-clean Public Domain base + Apache-2.0 bilingual pipeline. |
| **Nina 22.05 kHz Legacy (`v2.6.0`, `"nina-v2"` / `"nina-int8"`)** | `arbotts_v2_nina_fp32.onnx`, `arbotts_v2_nina_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Legacy release fine-tuned from Piper `id_ID-news_tts-medium` (CC BY-NC-SA 4.0) on `Ekam/Libra-TTS` (Apache-2.0). |
| **Omar 22.05 kHz (`v2.7.0`, `"omar"` / `"omar-int8"`)** | `arbotts_v2_omar_fp32.onnx`, `arbotts_v2_omar_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Legacy upstream checkpoint lineage (`id_ID-news_tts-medium`); Omar `v3.0` commercial-clean is in training. |
| **Runtime Phonemizer** | `espeak-ng` / `espeakng-loader` | **GPL-3.0** | Subject to GPL-3.0 | Separate external runtime dependency invoked via `phonemizer` for IPA G2P; independent of model weight licensing. |

## 2. Published Model Tiers

### Nina 22.05 kHz (`v3.0.0`) — PUBLISHED & COMMERCIAL-CLEAN (Apache-2.0)
- **Tiers:** `"nina"` (default Nina alias) and `"nina-v3"`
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

### Omar 22.05 kHz (`v3.0`) — In Training / Upcoming (Commercial-Clean)
- **Status:** In Training / Upcoming
- **Upstream Base Checkpoint:** `rhasspy/piper-checkpoints` `en/en_US/ljspeech/medium/lj-med_1000.ckpt` (Public Domain / CC0)
- **Fine-Tuning Corpus:** Permissively licensed `Apache-2.0` Indonesian and ID-EN code-switching male speech corpus
- **Target Effective Weight License:** **Apache-2.0** (commercial use permitted once published)

### Legacy Non-Commercial Tiers (`CC BY-NC-SA 4.0`)

#### Nina 22.05 kHz Legacy (`v2.6.0`, `"nina-v2"` / `"nina-int8"`)
- **Files:** `arbotts_v2_nina_fp32.onnx` (60.57 MB), `arbotts_v2_nina_int8.onnx` (18.43 MB)
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** Piper `id_ID-news_tts-medium` (`CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** `Ekam/Libra-TTS` Indonesian female voice subset (`Apache-2.0`)
- **Effective Weight License:** `CC BY-NC-SA 4.0` (ShareAlike and Non-Commercial terms propagate from the base checkpoint)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`

#### Omar 22.05 kHz Legacy (`v2.7.0`, `"omar"` / `"omar-int8"`)
- **Files:** `arbotts_v2_omar_fp32.onnx` (60.57 MB), `arbotts_v2_omar_int8.onnx` (18.43 MB)
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** Piper `id_ID-news_tts-medium` (`CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** `Ekam/Libra-TTS` Indonesian male voice subset (`Apache-2.0`)
- **Effective Weight License:** `CC BY-NC-SA 4.0` (ShareAlike and Non-Commercial terms propagate from the base checkpoint)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`

## 3. Runtime Dependencies and Compliance Notes

- **Weight vs. Runtime Distinction:** `arbotts_v3_nina_fp32.onnx` model weights are licensed under **Apache-2.0** and ArboTTS source code is licensed under **MIT**. Commercial deployment of the weights and library is permitted under those licenses.
- **ONNX Runtime (`onnxruntime`), NumPy, SoundFile, SciPy, FastAPI:** Permissively licensed (MIT / BSD).
- **`espeak-ng` (`GPL-3.0`):** Separate external runtime dependency used for Indonesian (`id`) and English (`en-us`) IPA phonemization. Commercial distributions bundling `espeak-ng` must comply with GPL-3.0 obligations or substitute a permissively licensed G2P backend.
- **Bilingual Code-Switching Frontend (`arbotts/frontend/en_lexicon.py`):** Self-contained MIT-licensed lexicon and affix splitter with zero third-party data dependencies.

## 4. Verification and Integrity

Verify downloaded release ONNX binaries and configs against [SHA256SUMS.txt](SHA256SUMS.txt) before deployment:

```bash
sha256sum -c SHA256SUMS.txt
```

On Windows PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 arbotts_v3_nina_fp32.onnx
```

## 5. Limitations and Responsible Use

- Nina `v3.0.0` is natively trained on bilingual Indonesian and ID-EN code-switching data (`2,376` ID + `1,050` ID-EN clips); legacy `v2.6.0` / `v2.7.0` tiers rely primarily on Indonesian phonology with English IPA projection.
- Do not use ArboTTS or its voice cloning endpoints to impersonate real individuals without explicit consent.
