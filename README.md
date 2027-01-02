# M5 Ultra benchmarks

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

**[Which AI model should my Mac run?](https://lazylocalllm.github.io/m5-ultra-512-benchmarks/)** Pick your Mac Studio's memory and get the models worth running.

ELI5: I'm a learner with one Mac Studio M5 Ultra 512 GB, and I time local AI models on it. Each finding is a folder with the report, the charts and every raw row, so you can check my arithmetic.

## Executive summary

Updated 3 Jan 2027 03:13 SGT. Decode speed in tok/s, one user, one Mac.

- **Fastest in daily use.** Qwen4 35B-A3B, oQ4e wrote 207.5 tok/s (reasoning text) on oMLX 0.8.5 with its kernels. Next are Qwen4 35B-A3B, 8-bit at 195.7 (reasoning text) and Qwen3.8 Flash Next, 4-bit at 157.9.
- **Fastest on new code.** Qwen3.8 27B, 4-bit wrote 323.2 tok/s on TensorFold 1.4.2. Next are Qwen4 35B-A3B, 8-bit at 299.1 and Qwen4 35B-A3B, oQ4e at 252.7.
- **Newest finding.** [Muse Glimmer 1.5 30B on eight engines, Splash and mlx-serve write fastest on Meta's own weights](findings/97_muse_glimmer15_eight_engines).
- **Coverage.** 71 model-engine pairs, from 20 models and 20 engines, in 94 findings.

## Best per model

ELI5: The fastest setup in my main test, for each model and size class. Daily use is the model's own settings on mixed text. Code is the same settings while it writes code. Max is the top speed on code with the randomness off.

| Model | Bits | Engine | Daily use | Code | Max | KL | Memory, GiB | Finding |
|---|---|---|---|---|---|---|---|---|
| [Qwen4 35B-A3B](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp) | 4 | oMLX 0.8.5 with its kernels | 207.5* | 212.7 | 252.7 | [0.073](https://github.com/jundot/omlx/releases/tag/v0.8.6rc2) |  | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| [Qwen4 35B-A3B](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality) | 8 | MTPLX 3.0.1 | 195.7* | 175.9* | 299.1 | [0.0213](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality) | 56.5 | [79](findings/79_qwen4_35b_8bit_mtplx_301) |
| [Qwen3.8 Flash Next](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | 3 | Strata 0.2.20 | 126.0 |  | 196.4 | [0.147](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF) |  | [28](findings/28_qwen38_flash_next_strata_0220) |
| [Qwen3.8 Flash Next](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP) | 4 | TensorFold 1.4.1 | 157.9 | 191.9 | 229.8 | none | 125.4, on TensorFold 1.3.7 | [57](findings/57_tensorfold_141_refresh) |
| [Qwen3.8 Flash Next](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-MLX-6bit-MTP) | 6 | TensorFold 1.3.3 | 114.5 |  | 201.3 | none |  | [19](findings/19_tensorfold_133_refresh) |
| [Qwen3.8 Flash Next](https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality) | 8 | MTPLX 3.0.1 | 102.6 | 127.0 | 143.5 | none | 165.4 | [78](findings/78_mtplx_2133_vs_301_flash_next) |
| [Qwen3.8 Flash Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | full | oMLX 0.8.4 with its kernels for daily use, oMLX 0.8.3 with its kernels for max | 34.3 | 45.7 | 54.5 | original |  | [45](findings/45_qwen38_flash_next_omlx_084), [26](findings/26_omlx_083_refresh) |
| [Qwen3.8 27B](https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit) | 4 | TensorFold 1.4.2 | 140.4 | 215.1 | 323.2 | [0.054](https://huggingface.co/nace-ai/Qwen3.8-27B-MLX) | 65.1, on TensorFold 1.3.7 | [59](findings/59_tensorfold_142_refresh) |
| [Qwen3.8 27B](https://huggingface.co/mlx-community/Qwen3.8-27B-bf16) | full | mlx-serve 26.11.3 | 7.1 |  | 6.9 | original |  | [8](findings/08_dsv41_mlxserve_26113) |
| [Inkling 2 Mini](https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp) | 3 | oMLX 0.8.5 with its kernels | 126.7* | 129.6* | 175.3* | [0.0413](https://huggingface.co/Jundot/Inkling-2-Mini-oQ3h-mtp) | 19.0, on oMLX 0.8.4 with its kernels | [55](findings/55_inkling2_mini_omlx_085) |
| [Inkling 2 Mini](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed) | 4 | MTPLX 2.13.3 | 127.0* | 125.4* | 154.8* | [0.0297](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed) | 20.9 | [39](findings/39_inkling2_mini_mtplx_2133), [40](findings/40_code_column) |
| [Inkling 2 Mini](https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit) | 8 | mlx-serve 26.11.4 | 111.9* | 144.8* | 197.5* | [0.0040](https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit) | 23.6 | [46](findings/46_mlxserve_26114) |
| [Inkling 2 Mini](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality) | full | MTPLX 2.13.2 for daily use, MTPLX 2.13.3 for code | 105.6* | 118.9* | 133.8* | none | 25.3 | [29](findings/29_inkling2_mini_mtplx_2132), [40](findings/40_code_column) |
| [Muse Glimmer 1.5 30B](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit) | 6 | oMLX 0.8.9 | 98.6* | 173.6* | 162.0* | [0.0042](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit/blob/main/BENCHMARKS.md) | 30.0 | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| [Muse Glimmer 1.5 30B](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit) | 8 | oMLX 0.8.9 | 91.3* | 132.8* | 109.8* | [0.0012](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit/blob/main/BENCHMARKS.md) | 38.2 | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| [Muse Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) | full | oMLX 0.8.7 | 37.4* | 40.7* | 53.1* | original |  | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| [Mistral 5 Nano Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | full | mlx-serve 26.12.6 | 96.6* | 102.4* | 104.2* | original | 101.5 | [88](findings/88_mistral5_nano_mlxserve_26126) |
| [DeepSeek V4.1 Flash 1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | full | Ciru RCS 0.2.0-beta.34, unreleased build | 86.1 | 97.6 | 115.2 | original | 337.5 | [84](findings/84_dsv41_1214_ciru_rcs_beta34) |
| [GLM-5.3 Flash](https://huggingface.co/TensorFold/GLM-5.3-Flash-MLX-4bit-MTP) | 4 | TensorFold 1.4.2 | 84.7 | 93.7 | 106.5 | [0.119](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera) | 177.8, on TensorFold 1.3.7 | [59](findings/59_tensorfold_142_refresh) |
| [GLM-5.3 Flash](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ6e-mtp) | 6 | oMLX 0.7.3 with its kernels | 57.8* |  |  | none |  | [2](findings/02_ten_models_4k_to_1m) |
| [GLM-5.3 Flash](https://huggingface.co/mlx-community/GLM-5.3-Flash-oQ8-mtp) | 8 | mlx-serve 26.12.4 | 45.1 | 58.4 | 61.7 | none | 328.2 | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| [DeepSeek V4.1 Flash 1017](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp) | 4 | oMLX 0.8.5 with its kernels for daily use, oMLX 0.8.0 with its kernels for max | 62.3 | 69.2 | 86.2 | none | 405.6 | [69](findings/69_dsv41_oq4e_omlx_085), [5](findings/05_dsv41_omlx_080_max_push) |
| [DeepSeek V4.1 Flash 1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | full | TensorFold 1.4.2 | 73.4 | 92.8 | 108.6 | original | 475.3, weights on disk | [62](findings/62_dsv41_tensorfold_142) |
| [Hy4-flash](https://huggingface.co/Jundot/Hy4-flash-oQ4h-mtp) | 4 | oMLX 0.8.5 with its kernels | 59.7 | 75.5 | 86.9 | none | 128.2 | [67](findings/67_hy4_flash_oq4h_omlx_085) |
| [Hy4-flash](https://huggingface.co/TensorFold/Hy4-flash-MLX-8bit-MTP) | 8 | TensorFold 1.3.3 | 44.8* |  | 55.2* | none |  | [19](findings/19_tensorfold_133_refresh) |
| [Inkling 2 Small](https://huggingface.co/mlx-community/Inkling-2-Small-oQ4e) | 4 | oMLX 0.8.2 with its kernels | 41.3* |  | 52.7* | none |  | [16](findings/16_omlx_082_refresh) |
| [GLM-5.3](https://huggingface.co/mlx-community/GLM-5.3-4bit) | 4 | glm53-m5-ultra opt-v8b, my own engine | 39.2 | 43.2 | 51.7 | none | 396.2 | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| [Ergo](https://huggingface.co/botdevhq/Ergo-1.1T-FITQ-3.31bpw) | 3 | botdevhq mlx_tf fork at f9a2bd71 | 35.6* | 45.6 | 52.3 | [0.0137](https://huggingface.co/botdevhq/Ergo-1.1T-FITQ-3.31bpw) | 443.0 | [61](findings/61_ergo_fitq_331) |
| [Hy4](https://huggingface.co/Jundot/Hy4-oQ4h-mtp) | 4 | oMLX 0.8.4 with its kernels | 18.0 | 21.3 | 24.4 | none | 427.9 | [68](findings/68_hy4_oq4h_omlx_085) |

- A blank cell has not been measured. \* means the reply was reasoning text, which is not an answer speed.
- **Not in this table.** Newer tests that use a different script, some of them faster than the rows above. Muse Glimmer 1.5 30B on Meta's own weights ([97](findings/97_muse_glimmer15_eight_engines)), Mistral 5 Nano ([96](findings/96_mistral5_nano_eight_engines)), Mistral 5 Flash 422B ([94](findings/94_mistral5_flash_three_engines)).
- **KL** is how far a pack drifts from the original model, by a published test. Lower is closer, and "original" means the maker's own weights. Testers differ, so do not rank models by it.
- **[Every engine and every setup](benchmark_summary)**, with prefill speeds and how to read the figures.
- **[Search the table](benchmark_summary/summary.csv).** GitHub gives that file a search box.
- **[Pictures and video](benchmark_summary/README.md#pictures-and-video).** 5 models, timed in seconds.

## Findings

ELI5: Each finding is one question and one report. Newest first. The [findings page](findings) has every headline result and chart.

| No. | Finding | Runs |
|---|---|---|
| 97 | [Muse Glimmer 1.5 30B on eight engines, Splash and mlx-serve write fastest on Meta's own weights](findings/97_muse_glimmer15_eight_engines) | 2 Jan 2027 |
| 96 | [Mistral 5 Nano on eight engines, TensorFold 1.5.2 is fastest on Mistral's own weights at 113.8 to 125.2 tok/s](findings/96_mistral5_nano_eight_engines) | 2 Jan 2027 |
| 95 | [Muse Glimmer 1.5 30B at 8 bits writes 67.7 to 141.9 tok/s on oMLX 0.8.9, fast enough to replace the 6-bit copy](findings/95_muse_glimmer15_8bit_omlx_089) | 29 Dec 2026 and 2 Jan 2027 |
| 94 | [Mistral 5 Flash 422B writes 34.6 to 37.1 tok/s on the mlx-serve 27.1.1 pre-release, ahead of botdev-metal and Ciru on exact weights](findings/94_mistral5_flash_three_engines) | 30 and 31 Dec 2026 |
| 93 | [MTPLX 3.2.1 reads Mistral 5 Nano prompts 1.3 to 1.9 times as fast as mlx-serve 26.12.6, and the 3.2.0 memory fault is gone in my tests](findings/93_mistral5_nano_mtplx_320) | 29 and 30 Dec 2026 |
| 92 | [Ciru leads RealMark on DeepSeek V4.1 Flash 1214, six engines doing agent work](findings/92_dsv41_1214_realmark) | 27 to 29 Dec 2026 |
| 91 | [DeepSeek V4.1 Flash 1214 on six engines, cold and warm prompts, and a correction to my Ciru prefill figures](findings/91_dsv41_1214_cold_and_warm) | 27 and 28 Dec 2026 |
| 90 | [SiOQ v0.9.8 writes DeepSeek V4.1 Flash 1214 at 81.2, 80.0 and 78.8 tok/s with 4K, 32K and 128K prompts, second to Ciru RCS at every size](findings/90_dsv41_1214_sioq_098) | 22 Dec 2026 |
| 89 | [TensorFold 1.4.9 reads DeepSeek V4.1 Flash 1214 prompts 2.0 to 2.4 times as fast as 1.4.5, and the unreleased main commit 2f2833be reads a 128K prompt at 4,916.9 tok/s](findings/89_dsv41_1214_tensorfold_149_main) | 24 Dec 2026 |
| 88 | [Mistral 5 Nano writes 96.6 tok/s on mlx-serve 26.12.6, and 55.9 with its drafting switched off](findings/88_mistral5_nano_mlxserve_26126) | 23 Dec 2026 |

<details>
<summary><b>84 older findings</b></summary>

| No. | Finding | Runs |
|---|---|---|
| 87 | [Muse Glimmer 1.5 30B at 6 bits writes 78.4 to 82.5 tok/s on oMLX 0.8.8, where 0.8.7 wrote 56.9 the same hour](findings/87_muse_glimmer15_omlx_088) | 22 Dec 2026 |
| 86 | [Muse Glimmer 1.5 30B at 6 bits writes 58.0 to 69.9 tok/s on oMLX 0.8.7, where Meta's full-size files write 37.4](findings/86_muse_glimmer15_6bit_omlx_087) | 21 Dec 2026 |
| 85 | [Three engine updates on DeepSeek V4.1 Flash 1214. TensorFold 1.4.5 is faster at 128K, and botdevhq's mlx-serve fork with DSpark drafts on writes faster than stock mlx-serve as run without them](findings/85_dsv41_1214_updates_1218) | 18 Dec 2026 |
| 84 | [DeepSeek V4.1 Flash 1214 on Ciru RCS beta.34 with INT8 off, an unreleased build, writes mixed text fastest of five engines](findings/84_dsv41_1214_ciru_rcs_beta34) | 17 Dec 2026 |
| 83 | [SiOQ v0.9.6 on DeepSeek V4.1 Flash 1214, prefill up 1.7 to 2.7 times](findings/83_dsv41_1214_sioq_096) | 16 Dec 2026 |
| 82 | [DeepSeek V4.1 Flash 1214 on four engines, the same lossless weights](findings/82_dsv41_1214_four_engines) | 15 Dec 2026 |
| 79 | [Qwen4 35B-A3B at 8 bits on MTPLX 3.0.1 writes greedy code at up to 299.1 tok/s](findings/79_qwen4_35b_8bit_mtplx_301) | 14 Dec 2026 |
| 78 | [MTPLX 3.0.1 writes Qwen3.8 Flash Next 1.16 to 1.41 times as fast as 2.13.3](findings/78_mtplx_2133_vs_301_flash_next) | 14 Dec 2026 |
| 77 | [Qwen3.8 Flash Next at 8 bits on MTPLX writes mixed text at 93 to 100 tok/s out to a 128K prompt](findings/77_flash_next_8bit_mtplx_301) | 14 Dec 2026 |
| 76 | [GLM-5.3 Flash at 8 bits on mlx-serve writes mixed text at 42 to 45 tok/s out to a 128K prompt](findings/76_glm53_flash_oq8_mlxserve_26124) | 14 Dec 2026 |
| 75 | [GLM-5.3 Flash EXLR8 on Tessera, a closer copy of the model at 67.2 tok/s on greedy code](findings/75_tessera_glm53_flash_exlr8) | 14 Dec 2026 |
| 74 | [Full GLM-5.3 4-bit on my own engine holds 42.8 tok/s at a 128K prompt](findings/74_glm53_own_engine_long_prompts) | 13 Dec 2026 |
| 73 | [Full Hy4 holds about 19 to 21 tok/s out to a 128K prompt on one Mac, with oMLX 0.8.4](findings/73_hy4_long_prompts_omlx_084) | 13 Dec 2026 |
| 72 | [Qwen3.8 Flash Next 4-bit writes about 195 tok/s at a 128K prompt on TensorFold 1.4.2](findings/72_qwen38_flash_next_long_prompts) | 13 Dec 2026 |
| 71 | [GLM-5.3 Flash 4-bit holds its speed out to a 128K prompt, on TensorFold 1.4.2 and on oMLX 0.8.5](findings/71_glm53_flash_long_prompts) | 13 Dec 2026 |
| 70 | [Amazon Ergo 1.1T, SiOQ 3.43 bpw, on one Mac, 49.1 tok/s on greedy code and 22.5 on mixed text at a 4K prompt](findings/70_ergo_sioq_343) | 13 Dec 2026 |
| 69 | [oMLX 0.8.5 writes 1.05 to 1.09 times as fast as 0.8.0 on DeepSeek V4.1 Flash oQ4e, and its first token comes later](findings/69_dsv41_oq4e_omlx_085) | 13 Dec 2026 |
| 68 | [On full Hy4 oQ4h, oMLX 0.8.5 with drafts on wrote one token a reply. 0.8.4 wrote 18.0 tok/s](findings/68_hy4_oq4h_omlx_085) | 12 and 13 Dec 2026 |
| 67 | [oMLX 0.8.5 is 1.08 to 1.14 times as fast as 0.8.3 on Hy4-flash oQ4h, and its greedy answers changed](findings/67_hy4_flash_oq4h_omlx_085) | 12 Dec 2026 |
| 66 | [TensorFold 1.4.2 on GLM-5.3 Flash oQ4e, the pack's own drafts beside the DFlash2 draft model](findings/66_glm53_flash_oq4e_tensorfold_142) | 12 Dec 2026 |
| 65 | [oMLX 0.8.5 writes level with 0.8.3 on GLM-5.3 Flash oQ4e and reads the prompt 1.07 to 1.10 times as fast](findings/65_glm53_flash_oq4e_omlx_085) | 12 Dec 2026 |
| 64 | [oMLX 0.8.5 writes level with 0.8.1 on GLM-5.3 Flash 4-bit and reads the prompt a little faster](findings/64_glm53_flash_omlx_085) | 12 Dec 2026 |
| 63 | [Full GLM-5.3 4-bit, my own engine and oMLX 0.8.5 on the same day](findings/63_glm53_own_engine_vs_omlx_085) | 12 Dec 2026 |
| 62 | [TensorFold 1.4.2 writes level with 1.3.4 on DeepSeek V4.1 Flash, the maker's own files](findings/62_dsv41_tensorfold_142) | 12 Dec 2026 |
| 61 | [Amazon Ergo 1.1T, FITQ 3.31 bpw, on one Mac, 31.1 tok/s on mixed text and up to 51.8 on code](findings/61_ergo_fitq_331) | 12 Dec 2026 |
| 60 | [Full GLM-5.3 4-bit on my own engine, 39.0 tok/s on mixed text and up to 51.9 on code](findings/60_glm53_own_engine_optv8b) | 12 Dec 2026 |
| 59 | [TensorFold 1.4.2 reads GLM-5.3 Flash prompts 1.75 times as fast, and writes level on three builds](findings/59_tensorfold_142_refresh) | 10 and 12 Dec 2026 |
| 58 | [Qwen4-35B-A3B on Magnitude 0.3.24, 81.9 tok/s on mixed text and up to 162.2 on code](findings/58_qwen4_35b_a3b_magnitude_0324) | 10 Dec 2026 |
| 57 | [TensorFold 1.4.1 against 1.3.8, level on two builds and faster on Flash Next TFQ3](findings/57_tensorfold_141_refresh) | 9 Dec 2026 |
| 56 | [Qwen4-35B-A3B on oMLX 0.8.5, 192.2 tok/s on mixed text and up to 251.0 on code](findings/56_qwen4_35b_a3b_omlx_085) | 5 Dec 2026 |
| 55 | [Inkling 2 Mini on oMLX 0.8.5 against 0.8.4, same writing speed, prompt read 2 to 6% faster, same text](findings/55_inkling2_mini_omlx_085) | 4 Dec 2026 |
| 54 | [Amazon Ergo, 1.1 trillion parameters, runs on one M5 Ultra 512 GB](findings/54_ergo_tensorfold_main) | 4 Dec 2026 |
| 53 | [TensorFold 1.3.8 against 1.3.7 on four builds, level](findings/53_tensorfold_138_refresh) | 3 and 4 Dec 2026 |
| 52 | [Inkling 2 Mini on Rapid-MLX 1.1.3, 1.5 times as fast as 1.1.1](findings/52_inkling2_mini_rapidmlx_113) | 2 Dec 2026 |
| 51 | [Peak memory of every best setup, and which Mac Studio holds it](findings/51_peak_memory) | 1 Dec 2026 |
| 50 | [Full Hy4 on one Mac with oMLX 0.8.4, 24.9 tok/s with its built-in drafts](findings/50_hy4_omlx_084) | 30 Nov 2026 |
| 49 | [mlx-lm on MLX 0.32.5 against MLX 0.32.4, same writing speed, prompt read about 16% faster, 60 of 250 short answers differ](findings/49_mlxlm_on_mlx_0325) | 30 Nov and 4 Dec 2026 |
| 48 | [TensorFold 1.3.7 against 1.3.5 on four builds, level on Qwen, GLM-5.3 Flash a little faster](findings/48_tensorfold_137_refresh) | 30 Nov 2026 |
| 46 | [mlx-serve 26.11.4, faster on Inkling 2 Mini and DeepSeek V4.1 Flash](findings/46_mlxserve_26114) | 28 Nov 2026 |
| 45 | [Qwen3.8 Flash Next on oMLX 0.8.4 against 0.8.3, no change I can call](findings/45_qwen38_flash_next_omlx_084) | 28 Nov 2026 |
| 44 | [Inkling 2 Mini on oMLX 0.8.4, 1.4 to 1.6 times as fast as 0.8.3](findings/44_inkling2_mini_omlx_084) | 27 Nov 2026 |
| 43 | [TensorFold 1.3.5's Qwen3.8 Flash Next TFQ3 met its card and wrote 0.73 to 0.83 times the 4-bit build's speed](findings/43_tensorfold_135_tfq3) | 26 and 27 Nov 2026 |
| 42 | [TensorFold 1.3.5 against 1.3.4 on four builds, no change I can call](findings/42_tensorfold_135_refresh) | 26 Nov 2026 |
| 41 | [Inkling 2 Mini on Rapid-MLX 1.1.1, 1.3 times as fast as 1.1.0](findings/41_inkling2_mini_rapidmlx_111) | 25 Nov 2026 |
| 40 | [The code column, 17 models writing new code with their own sampler](findings/40_code_column) | 25 Nov 2026 |
| 39 | [Inkling 2 Mini on MTPLX 2.13.3, the copy task 1.1 times as fast and new code level](findings/39_inkling2_mini_mtplx_2133) | 24 Nov 2026 |
| 38 | [Inkling 2 Mini on Strata 0.2.20, prompts up to 255K tokens, DSpark drafter on and off](findings/38_inkling2_mini_long_prompts_strata) | 24 Nov 2026 |
| 37 | [Inkling 2 Mini on MTPLX 2.13.2, prompts near 1M tokens, draft head on and off](findings/37_inkling2_mini_long_prompts_mtplx) | 24 Nov 2026 |
| 36 | [MiniMax H3 video on h3.c main 8974cc05, antirez's engine in C and Metal, seconds per clip](findings/36_minimax_h3_video_h3c) | 24 Nov 2026 |
| 35 | [MiniMax-H3-Image on mlx-serve 26.11.3, Rapid-MLX 1.1.0 and TensorFold 1.3.4, seconds per picture](findings/35_minimax_h3_image_three_engines) | 24 Nov 2026 |
| 34 | [MiniMax H3 video on mlx-serve 26.11.3, round two, the 4-bit pack and HyperFlow H3 Flash, seconds per clip](findings/34_minimax_h3_video_mlxserve_round2) | 23 to 24 Nov 2026 |
| 33 | [MiniMax H3 video on mlx-serve 26.11.3 and Rapid-MLX 1.1.0, seconds per clip](findings/33_minimax_h3_video_mlxserve_rapidmlx) | 23 Nov 2026 |
| 32 | [mlx-lm 0.32.2 on Qwen3.8-27B 4-bit, the inference-optimisation skill's levers](findings/32_mlxlm_skill_qwen38_27b) | 23 Nov 2026 |
| 31 | [Inkling 2 Mini on Ollama 0.40.17, its drafter 2.3 times as fast, with the thinking hidden](findings/31_inkling2_mini_ollama_04017) | 23 Nov 2026 |
| 30 | [Inkling 2 Mini on Strata 0.2.20, its drafter faster on greedy code and slower on the sampler](findings/30_inkling2_mini_strata_0220) | 23 Nov 2026 |
| 29 | [Inkling 2 Mini on MTPLX 2.13.2, 2.8 times as fast with top-p 0.95](findings/29_inkling2_mini_mtplx_2132) | 23 Nov 2026 |
| 28 | [Strata 0.2.20 on Qwen3.8 Flash Next IQ3_S, level with 0.2.19, and its saved draft table](findings/28_qwen38_flash_next_strata_0220) | 23 Nov 2026 |
| 27 | [TensorFold 1.3.4, Flash Next 4-bit 2% faster on five starts of six, seven settings level](findings/27_tensorfold_134_refresh) | 23 Nov 2026 |
| 26 | [oMLX 0.8.3, Inkling 2 Mini faster and three models level](findings/26_omlx_083_refresh) | 23 Nov 2026 |
| 25 | [Qwen-Image 2.1 and its Turbo on mlx-serve 26.11.3, against Rapid-MLX 1.1.0](findings/25_qwen_image_mlxserve_26113) | 22 and 23 Nov 2026 |
| 24 | [Qwen3.8 Flash Next IQ3_S on Strata 0.2.19, MTP on and off, against llama.cpp on the same files](findings/24_qwen38_flash_next_strata_0219) | 23 Nov 2026 |
| 23 | [Inkling 2 Mini on Rapid-MLX 1.1.0, max and median speed](findings/23_inkling2_mini_rapidmlx_110) | 22 Nov 2026 |
| 22 | [Qwen-Image 2.1 and MiniMax H3 video on Rapid-MLX 1.1.0, time per picture and per clip](findings/22_image_video_rapidmlx_110) | 22 Nov 2026 |
| 21 | [Inkling 2 Mini on MTPLX 2.13.1, three packs, drafts on and off](findings/21_inkling2_mini_mtplx_213) | 22 Nov 2026 |
| 20 | [Inkling 2 Mini on the mlx-serve 26.11.4 pre-release, max and median speed](findings/20_inkling2_mini_mlxserve_pre) | 22 Nov 2026 |
| 19 | [Seven builds on TensorFold 1.3.3, a version refresh](findings/19_tensorfold_133_refresh) | 22 Nov 2026 |
| 18 | [DeepSeek V4.1 Flash on TensorFold 1.3.3, the release](findings/18_dsv41_tensorfold_133) | 22 Nov 2026 |
| 17 | [DeepSeek V4.1 Flash on TensorFold main at 1093b795, now in release 1.3.3](findings/17_dsv41_tensorfold_main_1093b795) | 22 Nov 2026 |
| 16 | [Five models on oMLX 0.8.2, a version refresh](findings/16_omlx_082_refresh) | 21 and 22 Nov 2026 |
| 15 | [GLM-5.3 Flash, an all-4-bit build against a mixed 4-bit and 8-bit build](findings/15_glm53_flash_two_builds) | 21 Nov 2026 |
| 14 | [Inkling 2 Mini on oMLX 0.8.1, max and median speed](findings/14_inkling2_mini_omlx_081) | 21 Nov 2026 |
| 13 | [DeepSeek V4.1 Flash with 1 to 8 users on one Mac, mlx-serve 26.11.3](findings/13_dsv41_mlxserve_several_users) | 21 to 22 Nov 2026 |
| 12 | [Tencent Hy4-flash on oMLX 0.8.1, with thinking off and on](findings/12_hy4_flash_omlx_081) | 21 Nov 2026 |
| 11 | [Three Qwen builds on TensorFold 1.3.2, a version refresh](findings/11_qwen38_tensorfold_132) | 21 Nov 2026 |
| 10 | [Tencent Hy4-flash on TensorFold 1.3.2, max and median speed](findings/10_hy4_flash_tensorfold_132) | 21 Nov 2026 |
| 9 | [Four more models on oMLX 0.8.0, max and median speed](findings/09_omlx_080_four_models) | 20 to 21 Nov 2026 |
| 8 | [DeepSeek V4.1 Flash on mlx-serve 26.11.3, pushing the max](findings/08_dsv41_mlxserve_26113) | 20 Nov 2026 |
| 7 | [Qwen3.8 27B and Flash Next on TensorFold 1.3.0, pushing the max](findings/07_qwen38_tensorfold_130) | 20 Nov 2026 |
| 6 | [DeepSeek V4.1 Flash on TensorFold 1.3.0, pushing the max](findings/06_dsv41_tensorfold_130_max_push) | 20 Nov 2026 |
| 5 | [DeepSeek V4.1 Flash on oMLX 0.8.0, pushing the max](findings/05_dsv41_omlx_080_max_push) | 20 Nov 2026 |
| 4 | [DeepSeek V4.1 Flash on TensorFold 1.3.0 against 1.2.10](findings/04_dsv41_tensorfold_130) | 20 Nov 2026 |
| 3 | [DeepSeek V4.1 Flash on oMLX 0.8.0, max and median speed](findings/03_dsv41_omlx_080) | 20 Nov 2026 |
| 2 | [Ten open-weight models, from 4K to 1M tokens](findings/02_ten_models_4k_to_1m) | 16 to 18 Nov 2026 |
| 1 | [TensorFold with a draft model on Qwen3.8-27B 4-bit](findings/01_tensorfold_qwen38-27b_4bit) | 13 Nov 2026 |

</details>

## How to check it

- **Each folder** has a report, `README.md`, and the raw rows as CSV. The report names the engine, the weights, the settings and the run count.
- **Each figure** is the middle of its runs. Most folders can be rechecked with Python 3.9 or newer.

```bash
python3 tools/summarize.py findings/02_ten_models_4k_to_1m
```

- **The machine.** Mac Studio, Apple M5 Ultra, 80-core GPU, 512 GB, macOS 27.3. Older findings ran on 27.2.
- **Not a ranking of engines.** Each engine runs at the best setup I found for it. If I've set one up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I'll rerun it.
- **Licence.** Data, charts and text under CC BY 4.0. Code under MIT. See [LICENSE.md](LICENSE.md).

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
