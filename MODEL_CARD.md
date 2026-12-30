# ArboTTS Model Card and License Provenance

This document records the licensing boundaries, training lineage, evaluation metrics, runtime dependencies, and intended use of ArboTTS source code and published ONNX and `.pdn` v1 weights (through **`v3.3.0`**).

## 1. Licensing Separation

ArboTTS separates **source code licensing** from **model weight licensing** and **runtime phonemizer dependencies**:

| Component | Artifact / Package | License | Commercial Use | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Source Code** | `arbotts/` Python library, CLI, REST API, frontend G2P, `arbo-g2p` JS, `arbo_wasm`, tests | **MIT** | **Yes** | Original repository code under [LICENSE](LICENSE). |
| **Arbo Nano Sam v3 End-to-End Trio** (`Plus`, `Nano`, `Tiny`, `v3.3.0`) | `arbo_nano_sam_plus_int8.{onnx,pdn}`, `arbo_nano_sam_int8.{onnx,pdn}`, `arbo_nano_sam_tiny_int8.{onnx,pdn}` ([HuggingFace](https://huggingface.co/arbo-team/arbo-nano-sam-24k)) | **Apache-2.0** (provenance) | **Yes** | Derived from `Paradee-8M v1.1` and `Ekam/Libra-TTS` (`Apache-2.0`). Runs on MIT `arbo-g2p` + `arbo_wasm` v3.3.0 with zero `espeak-ng` / GPL runtime dependency in the browser. |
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

### Arbo Nano Sam v3 End-to-End (`v3.3.0`, Native 24 kHz Mono, GPL-Free Browser Stack)

Sam v3 adopts the single-graph **`ParadeeE2E`** architecture, removing the intermediate 80-dim `log_mel` spectrogram and stride-2 `mel_adapter` bottleneck. **`v3.3.0`** introduces fractional quantization alphabets (`q45` / `q5` / `q55` acoustic, `q6` head, `q7` output, `f16` norms on `Plus` and `Tiny`) inside the existing **`ARBOPDN1`** container format (zero format break), upgrades `Plus` to **Wave 3 `s5k_utmos`**, and ships **`arbo_wasm` v3.3.0** (`i16` SIMD, `O(1)` Dirichlet source, 2-real-FFT packing, and frame streaming `arbo_stream_*`).

| Tier | Canonical Files | Params | ONNX INT8 `q8` (Raw / br11) | `.pdn` v1 (Profile / Raw / gz9 / br11) | Cold App (br11) | SHA-256 (ONNX / `.pdn`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Arbo Nano Plus** (`2A Wave 3 s5k_utmos`) | `arbo_nano_sam_plus_int8.onnx`, `arbo_nano_sam_plus_int8.pdn` | `4,636,518` (`4.64M`) | `5,261,101 B` / `4,481,424 B` (`4.48 MB`) | `q45_ac_q6_head_q7out_f16n`<br>`4,795,840 B` / `2,945,513 B` / **`2,690,439 B`** (`2.69 MB`, `-43.6%`) | **`2.79 MB`** (`2,789,984 B`) | ONNX: `ca1b31444c3293145edd4dc6f0e25cc70c8818a76cd14032a67a7bd27c8be358`<br>`.pdn`: `a4f8d535f70ac129adf6cf6cffe32a1c0a0ceb349d0a753894d556dd852c407f` |
| **Arbo Nano** (`2B s8k`, default) | `arbo_nano_sam_int8.onnx`, `arbo_nano_sam_int8.pdn` | `2,263,734` (`2.26M`) | `2,717,785 B` / `2,209,537 B` (`2.21 MB`) | `q5_ac_q6_head_q7out`<br>`2,389,936 B` / `1,614,376 B` / **`1,496,823 B`** (`1.50 MB`, `-37.8%`) | **`1.60 MB`** (`1,596,368 B`) | ONNX: `551f9d22dcd3341881dfe8930fbaf5d94b96552dcf404989a79bc9cc15e22ac7`<br>`.pdn`: `aa89ff11fd53ab6e86ef129187ae5e1901ddc0d3838443237f9c6c3ef351a3c1` |
| **Arbo Nano Tiny** (`2C s6k`) | `arbo_nano_sam_tiny_int8.onnx`, `arbo_nano_sam_tiny_int8.pdn` | `882,678` (`0.88M`) | `1,210,380 B` / `898,093 B` (`0.90 MB`) | `q55_ac_q6_head_q7out_f16n`<br>`942,448 B` / `683,489 B` / **`636,511 B`** (`0.64 MB`, `-34.2%`) | **`0.74 MB`** (`736,056 B`) | ONNX: `08dbf07b2bd5b0f49f1862cb9d6c604cc8d4646364f6bba9d28dd40cc28ddb0c`<br>`.pdn`: `8973605d2d0b4f3d75821b10f899ba6b911244a3401404615e86fb660e2194bc` |

- **Shared GPL-Free Browser Stack (br11):**
  - `arbo-g2p`: `27,894 B` (`27.9 kB` br11; `arbo_g2p.mjs` `6,577 B`, `arbo_g2p_data.json` `20,731 B`, `tokenizer.json` `586 B`), verified at `1,080/1,080` parity. Includes Indonesian acronym expansions (`NIB`, `KUR`, `PIRT`, `BPOM`, `SNI`) and keeps Indonesian `modal` and `model` protected from English G2P promotion.
  - `arbo_wasm` v3.3.0 (`i16` SIMD, `O(1)` Dirichlet, 2-real-FFT, frame streaming `arbo_stream_*`):
    - `arbo_wasm_relaxed.wasm`: `227,003 B` raw / `71,651 B` (`70.0 kB` br11) — SHA-256 `7dd7bbd22302fd51d55f8bf62d4e9847ef874732e4bbd4d7a488caccc86bd8bd`
    - `arbo_wasm_simd128.wasm`: `227,998 B` raw / `71,660 B` (`70.0 kB` br11) — SHA-256 `b2db622e85536e045ce4e904ce2428699f57855ffefa037ac7bea7976cd5f0f5`
  - Shared overhead (`71,651 + 27,894`): **`99,545 B` (`99.5 kB` br11)**.
  - Cold totals (`model .pdn br11 + 99,545`): Plus `2,789,984 B` (`2.79 MB`), Nano `1,596,368 B` (`1.60 MB`), Tiny `736,056 B` (`0.74 MB`).
- **Measured Runtime Speed & Streaming (`arbo_wasm` v3.3.0):**
  - **Plus (`s5k_utmos` / `s10k`\*):** `44.5x RT` (`RTF 0.0225`, 1t CPU ORT `q8`); WASM `58.84x RT` (`relaxed-simd`\*), `58.85x RT` (`simd128`\*), TTFA `35.8 ms` short / `82.4 ms` long\*, peak stream mem `20.3 MiB`\*.
  - **Nano (`2B s8k`):** `50.3x RT` (`RTF 0.0199`, 1t CPU ORT `q8`); WASM `80.05x RT` (`relaxed-simd`), `80.84x RT` (`simd128`), TTFA `20.5 ms` short / `49.6 ms` long, peak stream mem `13.4 MiB`.
  - **Tiny (`2C s6k`):** `61.0x RT` (`RTF 0.0164`, 1t CPU ORT `q8`); WASM `164.88x RT` (`relaxed-simd`), `158.71x RT` (`simd128`), TTFA `7.2 ms` short / `13.0 ms` long, peak stream mem `7.5 MiB`.
  - *\*`Plus` WASM measurements were recorded on `s10k`, which has an identical `ParadeeE2E` compute graph to `s5k_utmos`.*
- **Provenance & Licensing:** Derived from `Paradee-8M v1.1` and `Ekam/Libra-TTS` (`Apache-2.0`); `arboTTS`, `arbo-g2p`, and `arbo_wasm` source code are MIT-licensed.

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

All models below were scored with the same `faster-whisper large-v3-turbo` ASR evaluator and SpeechMOS `utmos22_strong` on `ARBO-TTS-Bench-ID` (`120/120`). Notice the explicit separation between **1t CPU ORT `q8` `.onnx`** runs and **PyTorch-simulated compressed `.pdn` v1** runs:

| Model | Artifact / Eval Path | Size (br11) | UTMOS | WER | CER | DSP Pass | Anom/Trunc/Halluc | Speed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArboTTS-v3.0-Nina-FP32`** | `.onnx` FP32 (22.05 kHz, 4t CPU) | `60.57 MB` raw | **3.652** `[3.610, 3.691]` | 6.68% | 1.35% | `120/120` | `0.0%` | `RTF 0.034` |
| **`ArboTTS-v3.1-Omar-FP32`** | `.onnx` FP32 (22.05 kHz, 4t CPU) | `60.57 MB` raw | **3.241** `[3.199, 3.280]` | 9.13% | 1.98% | `120/120` | `0.0%` | `RTF 0.033` |
| **`Arbo Nano Plus`** *(Wave 3 `s5k_utmos`)* | `.pdn` `q45_ac_q6_head_q7out_f16n` *(PyTorch `.pdn` sim)* | **`2.69 MB`** | **3.202** | **4.34%** | 0.81% | `120/120` | `0.0%` | `58.84x RT` WASM* |
| **`Arbo Nano Plus`** *(Wave 3 `s5k_utmos`)* | `.onnx` `q8` *(1t CPU ORT)* | `4.48 MB` | 3.154 | 4.43% | **0.76%** | `120/120` | `0.0%` | `44.5x RT` (`RTF 0.0225`) |
| **`Arbo Nano`** *(default, `2B s8k`)* | `.pdn` `q5_ac_q6_head_q7out` *(PyTorch `.pdn` sim)* | **`1.50 MB`** | **2.783** | 4.82% | **0.79%** | `120/120` | `0.0%` | `80.05x RT` WASM |
| **`Arbo Nano`** *(default, `2B s8k`)* | `.onnx` `q8` *(1t CPU ORT)* | `2.21 MB` | 2.774 | **4.31%** | 0.80% | `120/120` | `0.0%` | `50.3x RT` (`RTF 0.0199`) |
| **`Arbo Nano Tiny`** *(`2C s6k`)* | `.pdn` `q55_ac_q6_head_q7out_f16n` *(PyTorch `.pdn` sim)* | **`0.64 MB`** | 2.594 | 5.41% | 1.12% | `120/120` | `0.0%` | **`164.88x RT`** WASM |
| **`Arbo Nano Tiny`** *(`2C s6k`)* | `.onnx` `q8` *(1t CPU ORT)* | `0.90 MB` | **2.610** | 5.17% | 0.98% | `120/120` | `0.0%` | `61.0x RT` (`RTF 0.0164`) |
| `Arbo Nano Plus` *(v3.2.0 `2A s10k`, superseded)* | `.onnx` `q8` / `.pdn` | `4.48 MB` / `4.78 MB` | 3.097 | 4.28% | 0.87% | `120/120` | `0.0%` | `43.3x RT` (`RTF 0.0231`) |
| `Arbo Nano Plus v2` *(Wave 2 `s11k`, superseded)* | `.onnx` `q8` / `.pdn` | `7.33 MB` `.pdn` / `8.09 MB` ONNX | 3.046 | 4.29% | 0.80% | `120/120` | `0.0%` | `39.8x RT` (`RTF 0.0251`) |
| `Arbo Nano 2B` *(Wave 2 `voc11k`, superseded)* | `.onnx` `q8` / `.pdn` | `2.41 MB` `.pdn` / `2.71 MB` ONNX | 2.478 | 4.09% | 0.66% | `120/120` | `0.0%` | `50.6x RT` (`RTF 0.0198`) |

- **Sam v3 `v3.3.0` size and quality deltas:**
  - `Plus` (`s5k_utmos` vs. `v3.2.0` `s10k`): `.pdn` br11 **`-43.6%`** (`2.69 MB` vs. `4.78 MB`), UTMOS `+0.105` (`.pdn` sim `3.202` vs. `3.097`) / `+0.057` (`q8` ONNX `3.154` vs. `3.097`).
  - `Nano` (`2B s8k`): `.pdn` br11 **`-37.8%`** (`1.50 MB` vs. `2.41 MB`), UTMOS `+0.305` (`.pdn` sim `2.783` vs. Wave 2 `voc11k` `2.478`) / `+0.296` (`q8` ONNX `2.774` vs. `2.478`).
  - `Tiny` (`2C s6k`): `.pdn` br11 **`-34.2%`** (`0.64 MB` vs. `0.97 MB`), UTMOS `+0.225` (`.pdn` sim `2.594` vs. old Tiny `2.369`) / `+0.241` (`q8` ONNX `2.610` vs. `2.369`).

## 4. Runtime Dependencies and Compliance Notes

- **Weight vs. Runtime Distinction:** `arbotts_v3_nina_fp32.onnx` and `arbotts_v3_omar_fp32.onnx` model weights are licensed under **Apache-2.0**, the Arbo Nano Sam v3 End-to-End weights carry **Apache-2.0** provenance from `Paradee-8M v1.1` and `Ekam/Libra-TTS`, and ArboTTS / `arbo-g2p` / `arbo_wasm` source code is licensed under **MIT**. Commercial deployment of the weights and library is permitted under those licenses.
- **ONNX Runtime (`onnxruntime`), NumPy, SoundFile, SciPy, FastAPI:** Permissively licensed (MIT / BSD).
- **`espeak-ng` (`GPL-3.0`):** Separate external runtime dependency used only for 22.05 kHz VITS Indonesian (`id`) and English (`en-us`) IPA phonemization. Arbo Nano browser and CPU inference using `arbo-g2p` has zero `espeak-ng` dependency.
- **Bilingual Code-Switching Frontend (`arbotts/frontend/en_lexicon.py`):** Self-contained MIT-licensed lexicon and affix splitter paired with a curated BSD-2-Clause CMUdict subset (1,401 English words), while protecting Indonesian words such as `modal` and `model`.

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

- **Size vs. Quality Tradeoffs (Sam v3 E2E `v3.3.0`):** `Plus` (`2.79 MB` cold br11) approaches `Omar v3.1` on UTMOS (`3.202` `.pdn` sim / `3.154` `q8` ONNX vs. `3.241`), though it remains below `Nina v3.0` (`3.652`, `60.57 MB` FP32). `Nano` (`1.60 MB` cold br11) trades WER slightly under fractional `.pdn` compression (`4.82%` `.pdn` sim vs. `4.31%` `q8` ONNX) for `-37.8%` weight size and `80.05x RT` WASM speed. `Tiny` (`0.74 MB` cold br11) achieves sub-megabyte total browser delivery and `164.88x RT` WASM speed (`7.2 ms` short TTFA), trading naturalness (`UTMOS 2.594` `.pdn` sim / `2.610` `q8` ONNX) and error rates (`WER 5.41%` / `5.17%`, `CER 1.12%` / `0.98%`).
- **Evaluation Methodology Transparency:** `.pdn` v1 compressed scores reflect PyTorch quantized simulation matching the exact `.pdn` encoding, whereas `.onnx` scores reflect live 1-thread CPU `onnxruntime` (`q8`). `Plus` WASM runtime figures were measured on `s10k` (identical graph shape to `s5k_utmos`).
- Nina `v3.0.0` (`2,376` ID + `1,050` ID-EN clips) and Omar `v3.1.0` (`2,397` ID + `1,050` ID-EN clips) are natively trained on bilingual Indonesian and ID-EN code-switching data; legacy `v2.6.0` / `v2.7.0` tiers rely primarily on Indonesian phonology with English IPA projection.
- Do not use ArboTTS or its voice cloning endpoints to impersonate real individuals without explicit consent.
