# ArboTTS Model Card and License Provenance

This document records the licensing boundaries, training lineage, runtime dependencies, and intended use of ArboTTS source code and published ONNX weights.

## 1. Licensing Separation

ArboTTS separates **source code licensing** from **model weight licensing** and **runtime phonemizer dependencies**:

| Component | Artifact / Package | License | Commercial Use | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Source Code** | `arbotts/` Python library, CLI, REST API, frontend G2P, tests | **MIT** | Yes | Original repository code under [LICENSE](LICENSE). |
| **Nina 22.05 kHz (`v2.6.0`)** | `arbotts_v2_nina_fp32.onnx`, `arbotts_v2_nina_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Fine-tuned from Piper `id_ID-news_tts-medium` (CC BY-NC-SA 4.0) on `Ekam/Libra-TTS` (Apache-2.0). |
| **Omar 22.05 kHz (`v2.7.0`)** | `arbotts_v2_omar_fp32.onnx`, `arbotts_v2_omar_int8.onnx` | **CC BY-NC-SA 4.0** (inherited) | **No** (Non-Commercial) | Same upstream checkpoint and dataset lineage as Nina `v2.6.0`. |
| **Runtime Phonemizer** | `espeak-ng` / `espeakng-loader` | **GPL-3.0** | Subject to GPL-3.0 | External runtime dependency invoked via `phonemizer` for IPA G2P. |
| **Upcoming Commercial-Clean (`v3.0`)** | Planned `v3.0` Indonesian/bilingual weights | **Permissive (Apache-2.0 / MIT target)** | **Yes (Planned)** | Base checkpoint `en_US/ljspeech/medium` (Public Domain) + Apache-2.0 speech corpus. |

## 2. Published Model Tiers

### Nina 22.05 kHz (`v2.6.0`)
- **Files:** `arbotts_v2_nina_fp32.onnx` (60.57 MB), `arbotts_v2_nina_int8.onnx` (18.43 MB)
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** Piper `id_ID-news_tts-medium` (`CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** `Ekam/Libra-TTS` Indonesian female voice subset (`Apache-2.0`)
- **Effective Weight License:** `CC BY-NC-SA 4.0` (ShareAlike and Non-Commercial terms propagate from the base checkpoint)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.45`, `noise_w=0.65`

### Omar 22.05 kHz (`v2.7.0`)
- **Files:** `arbotts_v2_omar_fp32.onnx` (60.57 MB), `arbotts_v2_omar_int8.onnx` (18.43 MB)
- **Architecture:** Single-speaker VITS, 23.66 M parameters, 22,050 Hz mono PCM output
- **Upstream Base Checkpoint:** Piper `id_ID-news_tts-medium` (`CC BY-NC-SA 4.0`)
- **Fine-Tuning Corpus:** `Ekam/Libra-TTS` Indonesian male voice subset (`Apache-2.0`)
- **Effective Weight License:** `CC BY-NC-SA 4.0` (ShareAlike and Non-Commercial terms propagate from the base checkpoint)
- **Default Inference Parameters:** `speed=1.0`, `noise_scale=0.50`, `noise_w=0.70`

### Planned Commercial-Clean Tier (`v3.0`)
- **Upstream Base Checkpoint:** Piper `en_US/ljspeech/medium` (Public Domain / CC0)
- **Fine-Tuning Corpus:** Permissively licensed `Apache-2.0` Indonesian and English-code-switched speech data
- **Goal:** Eliminate all `CC BY-NC-SA 4.0` weight lineage so downstream users can deploy ArboTTS weights in commercial products without NC restrictions.

## 3. Runtime Dependencies and Compliance Notes

- **ONNX Runtime (`onnxruntime`), NumPy, SoundFile, SciPy, FastAPI:** Permissively licensed (MIT / BSD).
- **`espeak-ng` (`GPL-3.0`):** Used at runtime for Indonesian (`id`) and English (`en-us`) IPA phonemization. Commercial distributions bundling `espeak-ng` must comply with GPL-3.0 obligations or substitute a permissively licensed G2P backend.
- **Bilingual Code-Switching Frontend (`arbotts/frontend/en_lexicon.py`):** Self-contained MIT-licensed lexicon and affix splitter with zero third-party data dependencies.

## 4. Verification and Integrity

Verify downloaded release ONNX binaries against [SHA256SUMS.txt](SHA256SUMS.txt) before deployment:

```bash
sha256sum -c SHA256SUMS.txt
```

On Windows PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 arbotts_v2_omar_fp32.onnx
```

## 5. Limitations and Responsible Use

- Native 22.05 kHz tiers (`nina`, `omar`) are trained primarily on Indonesian phonology; automatic English code-switching projects English IPA (`en-us`) into Indonesian-compatible IPA symbols for natural mixed-language speech.
- Do not use ArboTTS or its voice cloning endpoints to impersonate real individuals without explicit consent.
