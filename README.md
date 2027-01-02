# M5 Ultra benchmarks

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

**[Which AI model should my Mac run?](https://lazylocalllm.github.io/m5-ultra-512-benchmarks/)** Pick your Mac Studio's memory and get the models worth running.

ELI5: I'm a learner with one Mac Studio M5 Ultra 512 GB, and I time local AI models on it. This page has the best speed I have measured for each model, then every finding behind it. Each finding is a folder with the report, the charts and every raw row, so you can check my arithmetic.

## Executive summary

ELI5: The page in eight lines. Every figure here is recomputed from the raw rows each time the page is built.

Updated 3 Jan 2027 01:29 SGT. Decode speed in tok/s, one user, one Mac.

- **Fastest on new code.** Qwen3.8 27B, 4-bit wrote 323.2 tok/s on TensorFold 1.4.2. Next are Qwen4 35B-A3B, 8-bit at 299.1 and Qwen4 35B-A3B, oQ4e at 252.7.
- **Fastest in daily use.** Qwen4 35B-A3B, oQ4e wrote 207.5 tok/s (reasoning text) on oMLX 0.8.5 with its kernels. Next are Qwen4 35B-A3B, 8-bit at 195.7 (reasoning text) and Qwen3.8 Flash Next, 4-bit at 157.9.
- **Decode speeds.** Max is greedy at temperature 0 while the model writes new code. Median is the model's own sampler on mixed text, closer to daily use. Code is the model's own sampler on new code, closest to a coding agent, and is being filled in.
- **Prefill too.** The table also has how fast each model read a cold prompt, with the prompt size.
- **Pictures and video.** 5 models timed in seconds per picture or per clip, in their own tables under "Pictures and video".
- **Coverage.** 64 model-engine pairs, from 20 models and 19 engines. A model counts once per engine, whatever the version, settings or weights, and a fork counts as its own engine. The text tables hold 47 model packs and 737 setups. There are 93 findings.
- **Newest finding.** Finding 96, 2 Jan 2027. [Mistral 5 Nano on eight engines, TensorFold 1.5.2 is fastest on Mistral's own weights at 113.8 to 125.2 tok/s](findings/96_mistral5_nano_eight_engines).
- **Check it.** Every figure links to a folder with the rows it came from. If I have set an engine up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues).

## Benchmark summary

ELI5: The fastest setup I found for each model on each engine, one line each. The same tables, with the notes on how to read them, are in [benchmark_summary](benchmark_summary).

- **Filter it.** Open [summary.csv](benchmark_summary/summary.csv). GitHub shows that file as a table with a search box, so you can type a model, an engine or a kind and see only those lines.
- **Unfold it.** Under "Every setup measured" below, click a model to see all of its setups.
- "not run yet" means I have not measured it. A line marked "older release" has been replaced by a newer run.
- **Find the model.** Each model name links to the weights I ran. The row with a draft head joined here links to the base weights, and [finding 9](findings/09_omlx_080_four_models) has the join steps.

### Best per model

The exact setup behind each figure is one click away, under "Every setup measured". "Reply text" says whether the timed replies were the model's answer or its reasoning. A reasoning speed is not an answer speed. Models are grouped by family with the fastest median first, then split by bits, fewest bits first. The bits are those of the main weights, rounded to the nearest class. Compare speeds inside one group, because a pack with fewer bits is smaller and has less to read. Engine rows within a model are ordered by median, then max. Missing figures come last.

- **Prefill** is how fast the engine read a cold prompt, the prompt's tokens divided by the time to the first token. Each figure is the middle of every timed request on one engine release, at one prompt size and one kind of text. The cell names both. Reading speed changes with both, so compare two cells only where they match.
- **Prefill engine.** Each row shows its own engine's best prefill line, on the release of its decode figures where that release has one. The cell names the release if it differs. Every engine's line at every size is in [prefill.csv](benchmark_summary/prefill.csv).
- **Peak memory** is the most memory the engine took while it served one 4K prompt, in GiB. It is the Mac's used memory at its highest from the engine's start to the end of the request, minus its used memory before the engine started. Used memory is what Activity Monitor calls Memory Used, app memory plus wired plus compressed, read from `vm_stat` once a second. Cached files are left out. "not measured yet" means I have not measured that line.
- **Suits Mac Studio** is the smallest Mac Studio, 96 GB, 256 GB or 512 GB, whose memory holds the peak plus 16 GiB for macOS. I worked it out from the peak on my 512 GB Mac and have not run it on a smaller one. Longer prompts need more. Some engines keep caches when memory is free, so a peak can be more than the model needs. A stock Mac lets the GPU use about three quarters of its memory, so a close fit may need that limit raised, as I did on mine.
- **Weights on disk.** Some engines keep only part of the weights in memory and read the rest from disk as they run, which their own logs state. The measure leaves files read from disk out, so for those lines the cell shows the weights' size on disk instead and says "weights on disk".
- **Fans.** "max fans" means a fan tool held both fans at maximum, 3,625 rpm, from the server start to the last timed request. "stock fans" means macOS ran the fans as it does out of the box. On stock fans macOS can lower the GPU's speed during long heavy work, so a stock-fan figure can read lower in a long test or a warm room.
- **Quality.** A faster pack can be a less faithful one, so each row shows a published KL divergence for that pack, with what it was measured against. Lower is closer to the original model. I have not measured any of them. The figure is the pack author's own unless the cell names who measured it. Testers use different text and different references, and the same pack can read several times higher in one test than in another. So compare two figures only where the tester, the reference and the text all match. "none" means I found no published KL for that exact pack. "original weights" means the row is the model maker's own files, the reference itself. "QuantMark" is Kindling AI's open test, which gives every pack of one model the same text and the same reference, so compare its verified figures inside one model only. It checks the weights and not the engine. Kindling AI also makes the EXLR8 packs. I did not rerun its figures.

#### Qwen4 35B-A3B

##### Qwen4 35B-A3B - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [oQ4e](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp) | oMLX 0.8.5 with its kernels | [0.073](https://github.com/jundot/omlx/releases/tag/v0.8.6rc2) against BF16, measured by oMLX's author. That is on FLORES text, with 0.087 on Aya and 0.034 on code, for oMLX's own oQ4e build, 32.80 GiB as this pack is. I have not checked that the files are the same | **252.7** | **207.5** | **212.7** | **10,389.5**, 32K mixed prompt | not measured yet |  | answer for max, reasoning for median, answer for code | max fans | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| [NVFP4 GGUF](https://huggingface.co/magnitudedev/Qwen4-35B-A3B-GGUF) | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve | QuantMark [0.0533](https://kindlingai.github.io/quantmark/models/qwen4/) against BF16, 418,105 tokens, verified | **160.6** | **82.1** | **114.3** | **5,039.3**, 4K code prompt | not measured yet |  | answer | max fans | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |

##### Qwen4 35B-A3B - 8-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [8-bit](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality) | MTPLX 3.0.1 | [0.0213](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality) against BF16, measured by the pack's author. That is on the author's 12K test. The same card gives 0.0094 on 40 coding chats | **299.1** | **195.7** | **175.9** | **10,638.8**, 32K code prompt | **56.5** | 96 GB | answer for max, reasoning for median, reasoning for code | max fans | [79](findings/79_qwen4_35b_8bit_mtplx_301) |

#### Qwen3.8 Flash Next

##### Qwen3.8 Flash Next - 3-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [IQ3_S](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | Strata 0.2.20 | [0.147](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF) against BF16, 51,200 tokens, measured by UkisAI | **196.4** | **126.0** |  | **2,884.2**, 4K code prompt | not measured yet |  | answer | stock fans | [28](findings/28_qwen38_flash_next_strata_0220) |
| [IQ3_S](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | llama.cpp b12359 | [0.147](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF) against BF16, 51,200 tokens, measured by UkisAI | **58.2** | **55.7** |  | **1,403.2**, 4K code prompt | not measured yet |  | answer | stock fans | [24](findings/24_qwen38_flash_next_strata_0219) |
| [TFQ3](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-TFQ3) | TensorFold 1.4.1 | none | **198.5** | **124.2** | **183.4** | **3,488.1**, 4K code prompt | **107.0**, on TensorFold 1.3.7 | 256 GB | answer | max fans | [57](findings/57_tensorfold_141_refresh), [51](findings/51_peak_memory) |

##### Qwen3.8 Flash Next - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [4-bit](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP) | TensorFold 1.4.1 | none | **229.8** | **157.9** | **191.9** | **3,725.9**, 4K mixed prompt | **125.4**, on TensorFold 1.3.7 | 256 GB | answer | max fans | [57](findings/57_tensorfold_141_refresh), [51](findings/51_peak_memory) |

##### Qwen3.8 Flash Next - 6-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [6-bit](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-MLX-6bit-MTP) | TensorFold 1.3.3 | none | **201.3** | **114.5** |  | **3,841.0**, 4K mixed prompt | not measured yet |  | answer | stock fans | [19](findings/19_tensorfold_133_refresh) |

##### Qwen3.8 Flash Next - 8-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [8-bit](https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality) | MTPLX 3.0.1 | none | **143.5** | **102.6** | **127.0** | **4,887.8**, 32K code prompt | **165.4** | 256 GB | answer | max fans | [78](findings/78_mtplx_2133_vs_301_flash_next) |

##### Qwen3.8 Flash Next - Full or maker's precision

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [full](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | oMLX 0.8.3 with its kernels for max, oMLX 0.8.4 with its kernels for median | original weights | **54.5** | **34.3** | **45.7** | **3,291.0**, 4K code prompt, on oMLX 0.8.4 with its kernels | not measured yet |  | answer | stock fans | [26](findings/26_omlx_083_refresh), [45](findings/45_qwen38_flash_next_omlx_084) |

#### Qwen3.8 27B

##### Qwen3.8 27B - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [4-bit](https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit) | TensorFold 1.4.2 | [0.054](https://huggingface.co/nace-ai/Qwen3.8-27B-MLX) against BF16, measured by Nace. Nace measured mlx-community/Qwen3.8-27B-4bit. I compared all 2,180 tensors and this pack is the same, byte for byte | **323.2** | **140.4** | **215.1** | **1,867.5**, 4K code prompt | **65.1**, on TensorFold 1.3.7 | 96 GB | answer | max fans | [59](findings/59_tensorfold_142_refresh), [51](findings/51_peak_memory) |
| [4-bit](https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit) | mlx-lm 0.32.2 on MLX 0.32.5 | [0.054](https://huggingface.co/nace-ai/Qwen3.8-27B-MLX) against BF16, measured by Nace. Nace measured mlx-community/Qwen3.8-27B-4bit. I compared all 2,180 tensors and this pack is the same, byte for byte | **45.3** | **44.8** |  | **2,153.5**, 4K mixed prompt | not measured yet |  | answer | max fans | [49](findings/49_mlxlm_on_mlx_0325) |

##### Qwen3.8 27B - Full or maker's precision

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [full](https://huggingface.co/mlx-community/Qwen3.8-27B-bf16) | mlx-serve 26.11.3 | original weights | **6.9** | **7.1** |  | **1,885.2**, 4K code prompt | not measured yet |  | answer | stock fans | [8](findings/08_dsv41_mlxserve_26113) |

#### Inkling 2 Mini

##### Inkling 2 Mini - 3-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [oQ3e](https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp) | oMLX 0.8.5 with its kernels | [0.0413](https://huggingface.co/Jundot/Inkling-2-Mini-oQ3h-mtp) against BF16, measured by oMLX's author. That is on Aya text, with 0.0042 on code, for oMLX's own oQ3e build. I have not checked that the files are the same | **175.3** | **126.7** | **129.6** | **4,807.8**, 4K code prompt | **19.0**, on oMLX 0.8.4 with its kernels | 96 GB | reasoning | max fans | [55](findings/55_inkling2_mini_omlx_085), [51](findings/51_peak_memory) |

##### Inkling 2 Mini - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Bare Speed](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed) | MTPLX 2.13.3 | [0.0297](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed) against the maker's release, 256 tokens | **154.8** | **127.0** | **125.4** | **4,684.1**, 4K code prompt | **20.9** | 96 GB | reasoning | stock fans | [39](findings/39_inkling2_mini_mtplx_2133), [40](findings/40_code_column), [51](findings/51_peak_memory) |
| [oQ4e](https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp) | oMLX 0.8.5 with its kernels | [0.0049](https://huggingface.co/Jundot/Inkling-2-Mini-oQ4h-mtp) against BF16, measured by oMLX's author. That is on Aya text, with 0.0007 on code, for oMLX's own oQ4e build. I have not checked that the files are the same | **161.9** | **123.8** | **133.8** | **5,113.4**, 4K code prompt | **21.9**, on oMLX 0.8.4 with its kernels | 96 GB | reasoning | max fans | [55](findings/55_inkling2_mini_omlx_085), [51](findings/51_peak_memory) |
| [Optimized Speed](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed) | MTPLX 2.13.2 for max, MTPLX 2.13.3 for code | [0.0195](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed) against the maker's release, 256 tokens | **152.0** | **113.0** | **127.2** | **4,710.3**, 4K code prompt, on MTPLX 2.13.3 | **25.0** | 96 GB | reasoning | stock fans | [29](findings/29_inkling2_mini_mtplx_2132), [40](findings/40_code_column), [51](findings/51_peak_memory) |
| [4-bit](https://huggingface.co/mlx-community/Inkling-2-Mini-4bit) | Rapid-MLX 1.1.3 | [0.0237](https://huggingface.co/barozp/Inkling-2-Mini-MLX-3bit) against the maker's release, 61,240 tokens, measured by barozp. On 35 conversations the model wrote, answers only. The weights are the same files I ran | **70.8** | **70.6** | **74.7** | **3,420.9**, 4K code prompt | **21.4**, on Rapid-MLX 1.1.1 | 96 GB | reasoning | stock fans | [52](findings/52_inkling2_mini_rapidmlx_113), [51](findings/51_peak_memory) |
| [SQ-20](https://huggingface.co/strata-engine/Inkling-2-Mini-Strata) | Strata 0.2.20 | [0.0000](https://huggingface.co/strata-engine/Inkling-2-Mini-Strata) against the original weights. The card gives no token count | **106.1** | **59.3** | **58.6** | **3,386.8**, 4K mixed prompt | **23.0** | 96 GB | answer | stock fans | [30](findings/30_inkling2_mini_strata_0220), [40](findings/40_code_column), [51](findings/51_peak_memory) |

##### Inkling 2 Mini - 8-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [8-bit](https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit) | mlx-serve 26.11.4 | [0.0040](https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit) against the maker's release, 7,318 tokens | **197.5** | **111.9** | **144.8** | **6,551.7**, 4K code prompt | **23.6** | 96 GB | reasoning | stock fans | [46](findings/46_mlxserve_26114), [51](findings/51_peak_memory) |
| [UD-Q8_K_XL](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) | Strata 0.2.20 | [0.0014](https://huggingface.co/kr4ckhe4d/inkling-2-mini-i8-u6e-dflash2-radiance) against BF16, 5,000 tokens, measured by kr4ckhe4d. From the top 20 tokens only | **60.1** | **58.2** | **57.2** | **3,216.4**, 4K mixed prompt | **39.3** | 96 GB | answer | stock fans | [30](findings/30_inkling2_mini_strata_0220), [40](findings/40_code_column), [51](findings/51_peak_memory) |

##### Inkling 2 Mini - Full or maker's precision

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Optimized Quality](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality) | MTPLX 2.13.2 for max, MTPLX 2.13.3 for code | none. Its card calls it the original weights unchanged | **133.8** | **105.6** | **118.9** | **4,676.9**, 4K code prompt, on MTPLX 2.13.3 | **25.3** | 96 GB | reasoning | stock fans | [29](findings/29_inkling2_mini_mtplx_2132), [40](findings/40_code_column), [51](findings/51_peak_memory) |
| [maker's release](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Ollama 0.40.17 | original weights | **82.3** | **61.7** | **67.1** | **2,127.8**, 4K code prompt | **28.3** | 96 GB | reasoning | stock fans | [31](findings/31_inkling2_mini_ollama_04017), [40](findings/40_code_column), [51](findings/51_peak_memory) |

#### Muse Glimmer 1.5 30B

##### Muse Glimmer 1.5 30B - 6-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [6-bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit) | oMLX 0.8.9 | [0.0042](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit/blob/main/BENCHMARKS.md) against BF16, 81,920 tokens, measured by the pack's author. On an NVIDIA GB10, 160 chunks of 512 tokens from WikiText-2, chat and held-out text | **162.0** | **98.6** | **173.6** | **1,963.9**, 4K mixed prompt | **30.0** | 96 GB | reasoning | max fans | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| [6-bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit) | mlx-lm 0.32.2 on MLX 0.32.5 | [0.0042](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit/blob/main/BENCHMARKS.md) against BF16, 81,920 tokens, measured by the pack's author. On an NVIDIA GB10, 160 chunks of 512 tokens from WikiText-2, chat and held-out text | **32.8** | **32.6** | **32.4** | **2,076.5**, 4K mixed prompt | not measured yet |  | answer | max fans | [86](findings/86_muse_glimmer15_6bit_omlx_087) |

##### Muse Glimmer 1.5 30B - 8-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [8-bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit) | oMLX 0.8.9 | [0.0012](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit/blob/main/BENCHMARKS.md) against BF16, 81,920 tokens, measured by the pack's author. On an NVIDIA GB10, 160 chunks of 512 tokens from WikiText-2, chat and held-out text | **109.8** | **91.3** | **132.8** | **1,985.6**, 4K mixed prompt | **38.2** | 96 GB | reasoning | max fans | [95](findings/95_muse_glimmer15_8bit_omlx_089) |

##### Muse Glimmer 1.5 30B - Full or maker's precision

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [maker's files](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) | oMLX 0.8.7 | original weights | **53.1** | **37.4** | **40.7** | **1,545.2**, 4K mixed prompt | not measured yet |  | reasoning | max fans | [86](findings/86_muse_glimmer15_6bit_omlx_087) |

#### Mistral 5 Nano Preview

##### Mistral 5 Nano Preview - Full or maker's precision

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [maker's files](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | mlx-serve 26.12.6 | original weights | **104.2** | **96.6** | **102.4** | **4,189.4**, 4K mixed prompt | **101.5** | 256 GB | reasoning | stock fans | [88](findings/88_mistral5_nano_mlxserve_26126) |

#### DeepSeek V4.1 Flash 1214

##### DeepSeek V4.1 Flash 1214 - Full or maker's precision

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [maker's files](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | Ciru RCS 0.2.0-beta.34, unreleased build | original weights | **115.2** | **86.1** | **97.6** | **4,752.9**, 32K code prompt | **337.5** | 512 GB | answer | max fans | [84](findings/84_dsv41_1214_ciru_rcs_beta34) |
| [maker's files](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | TensorFold main at 2f2833be, unreleased main commit for max, TensorFold 1.4.9 for median | original weights | **105.0** | **81.0** | **99.1** | **2,807.5**, 4K code prompt | **321.1** | 512 GB | answer | max fans | [89](findings/89_dsv41_1214_tensorfold_149_main) |
| [SiOQ L0](https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax) | gilby TensorFold fork, SiOQ v0.9.8 at e0987c7d, a tag on a fork | none. The same bytes as DeepSeek's release, 96,081 of 96,081 tensors, by my check | **105.9** | **81.2** | **103.4** | **2,491.8**, 4K code prompt | **334.6** | 512 GB | answer | max fans | [90](findings/90_dsv41_1214_sioq_098) |
| [Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless) | botdevhq/mlx-serve fork v26.12.4-botdev.4, a fork | none. The same values as DeepSeek's release, 1,832 of 1,832 main tensors, by my check | **99.5** | **64.0** | **85.8** | **3,393.5**, 4K mixed prompt | **323.0** | 512 GB | answer | max fans | [85](findings/85_dsv41_1214_updates_1218) |
| [Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless) | mlx-serve 26.12.4 | none. The same values as DeepSeek's release, 1,832 of 1,832 main tensors, by my check | **89.9** | **63.4** | **73.0** | **3,368.5**, 4K mixed prompt | **309.2** | 512 GB | answer | max fans | [82](findings/82_dsv41_1214_four_engines) |
| [oQ4e-ngram-mtp](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp) | oMLX 0.8.5 with its kernels | none. The same values as the ddalcu pack on 1,832 shared tensors, by my check | **69.0** | **61.6** | **71.7** | **2,851.4**, 4K code prompt | **308.8** | 512 GB | answer | max fans | [82](findings/82_dsv41_1214_four_engines) |

#### GLM-5.3 Flash

##### GLM-5.3 Flash - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [4-bit](https://huggingface.co/TensorFold/GLM-5.3-Flash-MLX-4bit-MTP) | TensorFold 1.4.2 | [0.119](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera) against BF16, 65,504 tokens, measured by Kindling AI<br>QuantMark [0.0585](https://kindlingai.github.io/quantmark/models/glm53/) against BF16, 72,437 tokens, community, a lower bound from the top 20 tokens | **106.5** | **84.7** | **93.7** | **2,034.7**, 4K code prompt | **177.8**, on TensorFold 1.3.7 | 256 GB | answer | max fans | [59](findings/59_tensorfold_142_refresh), [51](findings/51_peak_memory) |
| [4-bit](https://huggingface.co/TensorFold/GLM-5.3-Flash-MLX-4bit-MTP) | oMLX 0.8.5 with its kernels | [0.119](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera) against BF16, 65,504 tokens, measured by Kindling AI<br>QuantMark [0.0585](https://kindlingai.github.io/quantmark/models/glm53/) against BF16, 72,437 tokens, community, a lower bound from the top 20 tokens | **89.4** | **81.7** | **81.0** | **2,344.0**, 4K mixed prompt | **174.8** | 256 GB | reasoning | max fans | [64](findings/64_glm53_flash_omlx_085) |
| [oQ4e](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4e-mtp) | oMLX 0.8.5 with its kernels | [0.069](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4h-mtp) against the maker's FP8 release, measured by the pack's author. That is on FLORES+ text. The same card gives 0.25 on Aya and 0.068 on code. Against BF16, Ciru measured 0.050 and wren6991 measured 0.142, each on its own text | **81.3** | **67.7** | **68.4** | **2,343.7**, 4K mixed prompt | **177.9** | 256 GB | reasoning | max fans | [65](findings/65_glm53_flash_oq4e_omlx_085) |
| [oQ4e](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4e-mtp) | TensorFold 1.4.2 | [0.069](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4h-mtp) against the maker's FP8 release, measured by the pack's author. That is on FLORES+ text. The same card gives 0.25 on Aya and 0.068 on code. Against BF16, Ciru measured 0.050 and wren6991 measured 0.142, each on its own text | **88.1** | **66.8** | **70.4** | **1,975.0**, 4K code prompt | **184.2** | 256 GB | answer | max fans | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| [EXLR8 bit429](https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4) | Tessera 0.7.6 | [0.0439](https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4) against BF16, 65,504 tokens<br>QuantMark [0.0213](https://kindlingai.github.io/quantmark/models/glm53/) against BF16, 412,523 tokens, verified | **83.9** | **53.4** | **70.4** | **1,351.7**, 32K mixed prompt | **179.8** | 256 GB | answer for max, mixed for median, answer for code | max fans | [75](findings/75_tessera_glm53_flash_exlr8) |

##### GLM-5.3 Flash - 6-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [6-bit](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ6e-mtp) | oMLX 0.7.3 with its kernels | none | not run yet | **57.8** |  | **1,858.8**, 4K mixed prompt | not measured yet |  | reasoning | stock fans | [2](findings/02_ten_models_4k_to_1m) |

##### GLM-5.3 Flash - 8-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [oQ8](https://huggingface.co/mlx-community/GLM-5.3-Flash-oQ8-mtp) | mlx-serve 26.12.4 | none | **61.7** | **45.1** | **58.4** | **2,085.5**, 4K code prompt | **328.2** | 512 GB | answer for max, mixed for median, answer for code | max fans | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |

#### DeepSeek V4.1 Flash 1017

##### DeepSeek V4.1 Flash 1017 - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [oQ4e-mtp](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp) | oMLX 0.8.0 with its kernels for max, oMLX 0.8.5 with its kernels for median | none | **86.2** | **62.3** | **69.2** | **2,968.5**, 4K code prompt, on oMLX 0.8.5 with its kernels | **405.6** | 512 GB | answer | stock fans for max, max fans for median, max fans for code | [5](findings/05_dsv41_omlx_080_max_push), [69](findings/69_dsv41_oq4e_omlx_085) |

##### DeepSeek V4.1 Flash 1017 - Full or maker's precision

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [maker's files](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | TensorFold 1.4.2 | original weights | **108.6** | **73.4** | **92.8** | **1,541.0**, 64K code prompt | **475.3**, weights on disk | 512 GB | answer | max fans | [62](findings/62_dsv41_tensorfold_142) |
| [Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1017-MLX-Serve-Lossless) | mlx-serve 26.11.4 | none. Its card calls it a bit-exact repack of the original | **104.5** | **68.8** | **79.4** | **3,316.8**, 4K mixed prompt | not measured yet |  | answer | stock fans | [46](findings/46_mlxserve_26114) |

#### Hy4-flash

##### Hy4-flash - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [oQ4h](https://huggingface.co/Jundot/Hy4-flash-oQ4h-mtp) | oMLX 0.8.5 with its kernels | none | **86.9** | **59.7** | **75.5** | **2,555.5**, 4K mixed prompt | **128.2** | 256 GB | answer | max fans | [67](findings/67_hy4_flash_oq4h_omlx_085) |
| [4-bit](https://huggingface.co/TensorFold/Hy4-flash-MLX-4bit-MTP) | TensorFold 1.3.4 for max, TensorFold 1.4.2 for code | none | **79.0** | **51.6** | **47.6** | **1,658.6**, 1K code prompt | **121.0**, weights on disk, on TensorFold 1.3.7 | 256 GB | reasoning | stock fans for max, stock fans for median, max fans for code | [27](findings/27_tensorfold_134_refresh), [59](findings/59_tensorfold_142_refresh), [51](findings/51_peak_memory) |

##### Hy4-flash - 8-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [8-bit](https://huggingface.co/TensorFold/Hy4-flash-MLX-8bit-MTP) | TensorFold 1.3.3 | none | **55.2** | **44.8** |  | **1,235.8**, 1K code prompt | not measured yet |  | reasoning | stock fans | [19](findings/19_tensorfold_133_refresh) |

#### Inkling 2 Small

##### Inkling 2 Small - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Inkling 2 Small](https://huggingface.co/mlx-community/Inkling-2-Small-oQ4e) | oMLX 0.8.2 with its kernels | none | **52.7** | **41.3** |  | **1,259.3**, 4K code prompt | not measured yet |  | mostly reasoning | stock fans | [16](findings/16_omlx_082_refresh) |

#### GLM-5.3

##### GLM-5.3 - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [4-bit, draft head joined here](https://huggingface.co/mlx-community/GLM-5.3-4bit) | glm53-m5-ultra opt-v8b, my own engine | none | **51.7** | **39.2** | **43.2** | **1,019.2**, 4K code prompt | **396.2** | 512 GB | answer for max, answer for median, mixed for code | max fans | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| [4-bit, draft head joined here](https://huggingface.co/mlx-community/GLM-5.3-4bit) | oMLX 0.8.5 with its kernels | none | **35.3** | **26.1** | **28.7** | **705.5**, 4K code prompt | **402.7** | 512 GB | answer | max fans | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| [4-bit](https://huggingface.co/mlx-community/GLM-5.3-4bit) | oMLX 0.8.0 with its kernels for max, oMLX 0.8.3 with its kernels for code | none | **24.6** | **24.5** | **24.4** | **648.4**, 4K code prompt, on oMLX 0.8.3 with its kernels | **397.5** | 512 GB | reasoning | stock fans | [9](findings/09_omlx_080_four_models), [40](findings/40_code_column), [51](findings/51_peak_memory) |

#### Ergo

##### Ergo - 3-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [FITQ 3.31 bpw](https://huggingface.co/botdevhq/Ergo-1.1T-FITQ-3.31bpw) | botdevhq mlx_tf fork at f9a2bd71 | [0.0137](https://huggingface.co/botdevhq/Ergo-1.1T-FITQ-3.31bpw) against MXFP8, 22,131 tokens. MXFP8 is itself a compressed copy, so this is not on the BF16 scale | **52.3** | **35.6** | **45.6** | **1,224.3**, 4K code prompt | **443.0** | 512 GB | answer for max, reasoning for median, answer for code | max fans | [61](findings/61_ergo_fitq_331) |
| [SiOQ 3.43 bpw](https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax) | gilby mlx_tf sioq branch at 9970dbf9 | [0.0342](https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax) against BF16, 65,472 tokens | **49.1** | **22.5** | **43.9** | **539.6**, 32K mixed prompt | **446.2** | 512 GB | answer | max fans | [70](findings/70_ergo_sioq_343) |
| [TFQ Balanced](https://huggingface.co/TensorFold/Ergo-TFQ-Balanced) | TensorFold mlx_tf, main at fabe4c2f | [0.0304](https://huggingface.co/TensorFold/Ergo-TFQ-Balanced) against BF16, 65,472 tokens. From the card of the build I ran. The page now holds a newer build | **6.1** | **5.9** | **5.8** | **28.4**, 4K mixed prompt | not measured yet |  | answer | max fans | [54](findings/54_ergo_tensorfold_main) |

#### Hy4

##### Hy4 - 4-bit

| Weights | Engine | Quality, published KL | Max decode tok/s, greedy, new code | Median decode tok/s, own sampler, mixed text | Code decode tok/s, own sampler, new code | Prefill tok/s, cold prompt | Peak memory GiB, 4K prompt | Suits Mac Studio | Reply text | Fans | Finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [oQ4h](https://huggingface.co/Jundot/Hy4-oQ4h-mtp) | oMLX 0.8.4 with its kernels | none | **24.4** | **18.0** | **21.3** | **684.0**, 4K code prompt | **427.9** | 512 GB | answer | max fans | [68](findings/68_hy4_oq4h_omlx_085) |


### Ceiling on easy text

ELI5: One test hands the model text it can guess almost perfectly, counting from 1. The speed is far above real work, so I keep it apart from Max.

| Model | Counting toy tok/s | Engine | Finding |
|---|---|---|---|
| [Qwen3.8 Flash Next, 4-bit](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP) | **377.8** | TensorFold 1.3.4 | [27](findings/27_tensorfold_134_refresh) |
| [Qwen3.8 Flash Next, 6-bit](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-MLX-6bit-MTP) | **296.2** | TensorFold 1.3.3 | [19](findings/19_tensorfold_133_refresh) |
| [Qwen3.8 Flash Next, full](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | **51.5** | oMLX 0.8.3 with its kernels | [26](findings/26_omlx_083_refresh) |
| [Qwen3.8 27B, 4-bit](https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit) | **450.6** | TensorFold 1.3.4 | [27](findings/27_tensorfold_134_refresh) |
| [GLM-5.3 Flash, 4-bit](https://huggingface.co/TensorFold/GLM-5.3-Flash-MLX-4bit-MTP) | **114.7** | TensorFold 1.3.4 | [27](findings/27_tensorfold_134_refresh) |
| [GLM-5.3 Flash, oQ4e](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4e-mtp) | **94.9** | TensorFold 1.3.4 | [27](findings/27_tensorfold_134_refresh) |
| [DeepSeek V4.1 Flash 1017, oQ4e-mtp](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp) | **114.0** | oMLX 0.8.0 with its kernels | [5](findings/05_dsv41_omlx_080_max_push) |
| [DeepSeek V4.1 Flash 1017, maker's files](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | **138.3** | TensorFold 1.3.4 | [27](findings/27_tensorfold_134_refresh) |
| [DeepSeek V4.1 Flash 1017, Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1017-MLX-Serve-Lossless) | **121.5** | mlx-serve 26.11.3 | [8](findings/08_dsv41_mlxserve_26113) |
| [Hy4-flash, oQ4h](https://huggingface.co/Jundot/Hy4-flash-oQ4h-mtp) | **94.0** | oMLX 0.8.3 with its kernels | [26](findings/26_omlx_083_refresh) |

### Pictures and video

ELI5: Some models draw pictures or make short videos. Their speed is the seconds one picture or one clip takes, so lower is faster.

- **Seconds, lower is faster.** Each cell is the middle of the timed outputs of one setup, made one at a time, with how many there were. A clip is 124 frames at 24 fps, about 5 seconds.
- **Not a ranking.** The engines read different weights, adapters and step counts, so a gap is not one engine's speed alone. Each line names its weights and steps.
- **Dates.** These ran from 22 Nov 2026 to 24 Nov 2026. Each line names its engine release.
- **Timings only.** The finding folders hold one row per picture or clip, with a hash of each output, not the pictures or clips.
- **Peak memory** is measured as on the text rows, from the engine's start to the end of one output, at the largest size the line ran, which the cell names. "Suits Mac Studio" uses the same rule, the peak plus 16 GiB.
- **Releases.** The Rapid-MLX lines ran on 1.1.0 and the TensorFold line on 1.3.4. They have not been rerun on Rapid-MLX 1.1.1 or TensorFold 1.3.5. h3.c is a main commit with no release.
- **mlx-serve's int8 path** is on by default on this Mac, and lossy. A line says where it was off.

#### [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)

A 5-second clip with sound from a text prompt, seed 42. 1344 by 768 is H3's native size.

| Engine and setting | Weights | Steps | 832 by 480, seconds | 1344 by 768, seconds | Peak memory GiB | Suits Mac Studio | Finding |
|---|---|---|---|---|---|---|---|
| mlx-serve 26.11.3, Turbo | [author's 8-bit pack, Turbo LoRA](https://huggingface.co/ddalcu/MiniMax-H3-FL2VA-MLX-Serve-8bit) | 4 | **35.1**, 3 clips | **135.1**, 4 clips | **80.4**, at 1344 by 768 | 256 GB | [34](findings/34_minimax_h3_video_mlxserve_round2), [51](findings/51_peak_memory) |
| mlx-serve 26.11.3, Turbo | [author's 4-bit pack, Turbo LoRA](https://huggingface.co/ddalcu/MiniMax-H3-FL2VA-MLX-Serve-4bit) | 4 | **35.0**, 3 clips | **136.1**, 4 clips | not measured yet |  | [34](findings/34_minimax_h3_video_mlxserve_round2) |
| mlx-serve 26.11.3, its default | [author's 8-bit pack](https://huggingface.co/ddalcu/MiniMax-H3-FL2VA-MLX-Serve-8bit) | 30, step cache | **109.3**, 2 clips | **471.4**, 1 clip | **89.1**, at 1344 by 768 | 256 GB | [33](findings/33_minimax_h3_video_mlxserve_rapidmlx), [51](findings/51_peak_memory) |
| Rapid-MLX 1.1.0, Turbo LoRA merged | [maker's bf16](https://huggingface.co/MiniMaxAI/MiniMax-H3) | 9 | **116.6**, 2 clips | **446.2**, 2 clips | **125.0**, at 1344 by 768, on Rapid-MLX 1.1.1 | 256 GB | [33](findings/33_minimax_h3_video_mlxserve_rapidmlx), [51](findings/51_peak_memory) |
| h3.c main 8974cc05, 4 steps | [maker's bf16, int8 at load](https://huggingface.co/MiniMaxAI/MiniMax-H3) | 4 | **61.5**, 5 clips | **211.7**, 3 clips | **27.0**, at 1344 by 768 | 96 GB | [36](findings/36_minimax_h3_video_h3c), [51](findings/51_peak_memory) |
| h3.c main 8974cc05, its README's balanced preset | [maker's bf16, int8 at load](https://huggingface.co/MiniMaxAI/MiniMax-H3) | 20, 11 fresh | **103.3**, 2 clips | **413.0**, 2 clips | **25.8**, at 1344 by 768 | 96 GB | [36](findings/36_minimax_h3_video_h3c), [51](findings/51_peak_memory) |
| h3.c main 8974cc05, its defaults | [maker's bf16, int8 at load](https://huggingface.co/MiniMaxAI/MiniMax-H3) | 20 | **170.0**, 3 clips | **749.3**, 1 clip | **28.7**, at 1344 by 768 | 96 GB | [36](findings/36_minimax_h3_video_h3c), [51](findings/51_peak_memory) |

#### [HyperFlow H3 Flash](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash)

A 5-second clip with sound, given a first and a last frame, seed 42.

| Engine and setting | Weights | Steps | 832 by 480, seconds | 1344 by 768, seconds | Peak memory GiB | Suits Mac Studio | Finding |
|---|---|---|---|---|---|---|---|
| mlx-serve 26.11.3, first and last frame | [hancheng-ai's 8-bit pack](https://huggingface.co/hancheng-ai/HyperFlow-H3-Flash-FL2VA-MLX-Serve-8bit) | 6 | **43.5**, 3 clips | **180.4**, 2 clips | not measured yet |  | [34](findings/34_minimax_h3_video_mlxserve_round2) |

#### [MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image)

One picture, 6 steps, seed 42. 2048 by 2048 is the model's own canvas. At 1024 and 2048 the engines were within 0.5 s, too close to rank.

| Engine and setting | Weights | Steps | 1024 by 1024, seconds | 2048 by 2048, seconds | 4096 by 4096, seconds | Peak memory GiB | Suits Mac Studio | Finding |
|---|---|---|---|---|---|---|---|---|
| TensorFold 1.3.4, model kept loaded | [maker's bf16](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) | 6 | **13.4**, 3 pictures | **12.9**, 5 pictures | **76.0**, 2 pictures | not measured yet |  | [35](findings/35_minimax_h3_image_three_engines) |
| Rapid-MLX 1.1.0, 4-bit at load | [maker's weights](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) | 6 | **13.2**, 3 pictures | **13.3**, 5 pictures | refused the size | **37.4**, at 2048 by 2048, on Rapid-MLX 1.1.1 | 96 GB | [35](findings/35_minimax_h3_image_three_engines), [51](findings/51_peak_memory) |
| Rapid-MLX 1.1.0, 8-bit at load | [maker's weights](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) | 6 | **14.8**, 3 pictures | **14.6**, 5 pictures | refused the size | **64.5**, at 2048 by 2048, on Rapid-MLX 1.1.1 | 96 GB | [35](findings/35_minimax_h3_image_three_engines), [51](findings/51_peak_memory) |
| mlx-serve 26.11.3, its default | [author's 4-bit pack](https://huggingface.co/ddalcu/MiniMax-H3-Image-MLX-Serve-4bit) | 6 | **13.1**, 3 pictures | **13.4**, 5 pictures | **51.8**, 2 pictures | not measured yet |  | [35](findings/35_minimax_h3_image_three_engines) |
| mlx-serve 26.11.3, its default | [author's 8-bit pack](https://huggingface.co/ddalcu/MiniMax-H3-Image-MLX-Serve-8bit) | 6 | **14.8**, 3 pictures | **14.9**, 5 pictures | **55.5**, 2 pictures | not measured yet |  | [35](findings/35_minimax_h3_image_three_engines) |

#### [Qwen-Image 2.1](https://huggingface.co/Qwen/Qwen-Image-2.1)

One picture, 20 steps. One pass a step is guidance 1.0, or Rapid-MLX at guidance 3.5 with no negative prompt. Two passes a step is mlx-serve at guidance 3.5, or Rapid-MLX at guidance 3.5 with a negative prompt. Compare lines with the same passes.

| Engine and setting | Weights | Steps | 1024 by 1024, seconds | 2048 by 2048, seconds | Peak memory GiB | Suits Mac Studio | Finding |
|---|---|---|---|---|---|---|---|
| mlx-serve 26.11.3, one pass a step | [author's 8-bit pack](https://huggingface.co/ddalcu/Qwen-Image-2.1-MLX-Serve-8bit) | 20 | **8.3**, 5 pictures | **53.3**, 3 pictures | **28.0**, at 2048 by 2048 | 96 GB | [25](findings/25_qwen_image_mlxserve_26113), [51](findings/51_peak_memory) |
| mlx-serve 26.11.3, one pass a step, int8 path off | [author's 8-bit pack](https://huggingface.co/ddalcu/Qwen-Image-2.1-MLX-Serve-8bit) | 20 | **15.1**, 5 pictures | not run | **24.3**, at 1024 by 1024 | 96 GB | [25](findings/25_qwen_image_mlxserve_26113), [51](findings/51_peak_memory) |
| Rapid-MLX 1.1.0, one pass a step | [maker's bf16](https://huggingface.co/Qwen/Qwen-Image-2.1) | 20 | **17.2**, 3 pictures | **105.4**, 6 pictures | **12.4**, at 2048 by 2048, on Rapid-MLX 1.1.1 | 96 GB | [25](findings/25_qwen_image_mlxserve_26113), [22](findings/22_image_video_rapidmlx_110), [51](findings/51_peak_memory) |
| mlx-serve 26.11.3, two passes a step | [author's 8-bit pack](https://huggingface.co/ddalcu/Qwen-Image-2.1-MLX-Serve-8bit) | 20 | **18.4**, 5 pictures | **111.8**, 3 pictures | **30.5**, at 2048 by 2048 | 96 GB | [25](findings/25_qwen_image_mlxserve_26113), [51](findings/51_peak_memory) |
| Rapid-MLX 1.1.0, two passes a step | [maker's bf16](https://huggingface.co/Qwen/Qwen-Image-2.1) | 20 | **33.4**, 3 pictures | not run | **11.3**, at 1024 by 1024, on Rapid-MLX 1.1.1 | 96 GB | [25](findings/25_qwen_image_mlxserve_26113), [51](findings/51_peak_memory) |

#### [Qwen-Image 2.1 Turbo](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo)

One picture, 8 steps, one pass a step.

| Engine and setting | Weights | Steps | 1024 by 1024, seconds | Peak memory GiB | Suits Mac Studio | Finding |
|---|---|---|---|---|---|---|
| mlx-serve 26.11.3, its default | [author's 8-bit pack](https://huggingface.co/ddalcu/Qwen-Image-2.1-Turbo-MLX-Serve-8bit) | 8 | **3.9**, 5 pictures | **22.1**, at 1024 by 1024 | 96 GB | [25](findings/25_qwen_image_mlxserve_26113), [51](findings/51_peak_memory) |
| Rapid-MLX 1.1.0, its default | [maker's bf16](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo) | 8 | **8.7**, 3 pictures | **13.4**, at 1024 by 1024, on Rapid-MLX 1.1.1 | 96 GB | [25](findings/25_qwen_image_mlxserve_26113), [51](findings/51_peak_memory) |

### Every setup measured

ELI5: Every decode line behind the tables above, including the setups that were not the fastest. Click a model to open its lines. The range is the slowest and fastest single run.

<details>
<summary><b>Qwen4 35B-A3B, oQ4e</b>, 7 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.5 with its kernels, MTP draft on, default depth, thinking switched off, INT8 activation prefill off, start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 252.7 | 241.4 to 260.2 | 5 | 2026-12-05 | `b8c249c9c50c` | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP draft on, default depth, thinking switched off, INT8 activation prefill off, start b, max fans | greedy, temperature 0 | 1K code | 512 | 248.8 | 219.1 to 258.2 | 5 | 2026-12-05 | `b8c249c9c50c` | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP draft on, default depth, thinking switched off, INT8 activation prefill off, start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 228.8 | 215.1 to 242.8 | 5 | 2026-12-05 | `b8c249c9c50c` | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP draft on, default depth, thinking switched off, INT8 activation prefill off, start b, max fans | greedy, temperature 0 | 4K code | 512 | 217.7 | 210.0 to 240.5 | 5 | 2026-12-05 | `b8c249c9c50c` | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| median | oMLX 0.8.5 with its kernels, MTP draft on, default depth, thinking on, reply is reasoning text, INT8 activation prefill off, max fans | temperature 1.0, top-p 0.95, top-k 20 | 4K mixed | 512 | 207.5 | 197.8 to 244.6 | 5 | 2026-12-05 | `0008e5c11959` | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| median | oMLX 0.8.5 with its kernels, MTP draft on, default depth, thinking switched off, INT8 activation prefill off, start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 192.2 | 190.4 to 196.4 | 5 | 2026-12-05 | `b8c249c9c50c` | [56](findings/56_qwen4_35b_a3b_omlx_085) |
| code, own sampler | oMLX 0.8.5 with its kernels, MTP draft on, default depth, thinking switched off, INT8 activation prefill off, start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 212.7 | 199.7 to 224.3 | 5 | 2026-12-05 | `b8c249c9c50c` | [56](findings/56_qwen4_35b_a3b_omlx_085) |

</details>

<details>
<summary><b>Qwen4 35B-A3B, NVFP4 GGUF</b>, 7 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve, its DFlash2 draft model, thinking switched off, context as the engine picks it, start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 160.6 | 151.6 to 183.4 | 5 | 2026-12-10 | `143e70744507` | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |
| max | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve, its DFlash2 draft model, thinking switched off, context as the engine picks it, start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 137.5 | 113.3 to 150.6 | 5 | 2026-12-10 | `143e70744507` | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |
| max | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve, its DFlash2 draft model, thinking switched off, context as the engine picks it, start b, max fans | greedy, temperature 0 | 4K code | 512 | 128.3 | 109.7 to 148.9 | 5 | 2026-12-10 | `143e70744507` | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |
| max | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve, its DFlash2 draft model, thinking switched off, context as the engine picks it, start b, max fans | greedy, temperature 0 | 1K code | 512 | 123.8 | 116.2 to 153.3 | 5 | 2026-12-10 | `143e70744507` | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |
| median | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve, its DFlash2 draft model, thinking switched off, context as the engine picks it, start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 82.1 | 79.3 to 87.3 | 5 | 2026-12-10 | `143e70744507` | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |
| median | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve, its DFlash2 draft model, thinking on, reply is reasoning text, context as the engine picks it, max fans | temperature 1.0, top-p 0.95, top-k 20 | 4K mixed | 512 | 80.8 | 79.3 to 125.0 | 5 | 2026-12-10 | `03d47562c3ab` | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |
| code, own sampler | Magnitude cli 0.3.24, inference program started directly, not through magnitude serve, its DFlash2 draft model, thinking switched off, context as the engine picks it, start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 114.3 | 102.4 to 117.4 | 5 | 2026-12-10 | `143e70744507` | [58](findings/58_qwen4_35b_a3b_magnitude_0324) |

</details>

<details>
<summary><b>Qwen4 35B-A3B, 8-bit</b>, 7 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, DFlash2 draft model loaded, thinking off, one start, max fans | greedy, temperature 0 | 1K code | 2,048 | 299.1 | 270.2 to 335.8 | 5 | 2026-12-14 | `d634e6cba14a` | [79](findings/79_qwen4_35b_8bit_mtplx_301) |
| max | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, DFlash2 draft model loaded, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 2,048 | 291.7 | 221.7 to 314.1 | 5 | 2026-12-14 | `d634e6cba14a` | [79](findings/79_qwen4_35b_8bit_mtplx_301) |
| max | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, DFlash2 draft model loaded, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 243.0 | 198.9 to 280.9 | 5 | 2026-12-14 | `d634e6cba14a` | [79](findings/79_qwen4_35b_8bit_mtplx_301) |
| median | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, DFlash2 draft model, thinking on, reply is reasoning text, one start, max fans | temperature 1.0, top-p 0.95, top-k 20 | 4K mixed | 512 | 195.7 | 159.0 to 220.4 | 5 | 2026-12-14 | `314bfee27d5f` | [79](findings/79_qwen4_35b_8bit_mtplx_301) |
| median | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, built-in draft head because the sampler has a presence penalty, thinking off, one start, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 143.9 | 126.9 to 153.0 | 5 | 2026-12-14 | `d634e6cba14a` | [79](findings/79_qwen4_35b_8bit_mtplx_301) |
| code, own sampler | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, DFlash2 draft model, thinking on, reply is reasoning text, one start, max fans | temperature 1.0, top-p 0.95, top-k 20 | 4K code | 512 | 175.9 | 173.0 to 215.2 | 5 | 2026-12-14 | `314bfee27d5f` | [79](findings/79_qwen4_35b_8bit_mtplx_301) |
| code, own sampler | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, built-in draft head because the sampler has a presence penalty, thinking off, one start, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 165.6 | 157.5 to 171.6 | 5 | 2026-12-14 | `d634e6cba14a` | [79](findings/79_qwen4_35b_8bit_mtplx_301) |

</details>

<details>
<summary><b>Qwen3.8 Flash Next, IQ3_S</b>, 23 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Strata 0.2.19, setup's config with --spec 5, MTP on, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 200.3 | 183.5 to 215.1 | 5 | 2026-11-23 | `ef38b6483d5b` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.20, setup's config with --spec 5, MTP on, thinking off, stock fans | greedy, temperature 0 | 1K code | 2,048 | 196.4 | 192.5 to 211.1 | 5 | 2026-11-23 | `dc88686985f3` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | Strata 0.2.19, setup's config with --spec 4, MTP on, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 193.6 | 172.8 to 211.9 | 5 | 2026-11-23 | `ca9762656ee4` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.20, setup's config with --spec 4, MTP on, thinking off, stock fans | greedy, temperature 0 | 1K code | 2,048 | 189.2 | 187.0 to 208.6 | 5 | 2026-11-23 | `88b41d226df3` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | Strata 0.2.19, setup's config with --spec 4, MTP on, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 188.5 | 186.3 to 196.1 | 5 | 2026-11-23 | `ca9762656ee4` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.20, setup's config with --spec 5, MTP on, thinking off, stock fans | greedy, temperature 0 | 4K code | 2,048 | 186.3 | 162.5 to 195.6 | 5 | 2026-11-23 | `dc88686985f3` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | Strata 0.2.19, setup's config with --spec 5, MTP on, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 185.0 | 176.1 to 200.5 | 5 | 2026-11-23 | `ef38b6483d5b` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.20, setup's config with --spec 4, MTP on, thinking off, stock fans | greedy, temperature 0 | 4K code | 2,048 | 183.6 | 164.5 to 190.6 | 5 | 2026-11-23 | `88b41d226df3` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | Strata 0.2.20, setup's config, MTP on, --spec 3 --spec-min-p 0.5, thinking off, reads its saved table, stock fans | greedy, temperature 0 | 1K code | 2,048 | 181.6 | 178.9 to 188.9 | 5 | 2026-11-23 | `8b55935c332e` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | Strata 0.2.19, setup's config, MTP on, --spec 3 --spec-min-p 0.5, thinking off, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 173.8 | 173.1 to 180.3 | 5 | 2026-11-23 | `7b15a99cb722` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.20, setup's config, MTP on, --spec 3 --spec-min-p 0.5, thinking off, reads its saved table, stock fans | greedy, temperature 0 | 4K code | 2,048 | 173.3 | 169.4 to 194.1 | 5 | 2026-11-23 | `8b55935c332e` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | Strata 0.2.19, setup's config, MTP on, --spec 3 --spec-min-p 0.5, thinking off, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 169.4 | 166.2 to 172.4 | 5 | 2026-11-23 | `7b15a99cb722` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.19, MTP off by setup's own rule, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 100.6 | 99.6 to 101.1 | 5 | 2026-11-23 | `dff5db389042` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.19, MTP off by setup's own rule, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 99.2 | 99.1 to 99.3 | 5 | 2026-11-23 | `dff5db389042` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | Strata 0.2.20, MTP off by setup's own rule, thinking off, stock fans | greedy, temperature 0 | 1K code | 2,048 | 98.7 | 98.0 to 100.3 | 5 | 2026-11-23 | `651e54639f7c` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | Strata 0.2.20, MTP off by setup's own rule, thinking off, stock fans | greedy, temperature 0 | 4K code | 2,048 | 97.7 | 97.4 to 98.2 | 5 | 2026-11-23 | `651e54639f7c` | [28](findings/28_qwen38_flash_next_strata_0220) |
| max | llama.cpp b12359, the same IQ3_S files, defaults, thinking off, stock fans | greedy, temperature 0 | 1K code | 2,048 | 58.2 | 57.7 to 58.6 | 5 | 2026-11-23 | `37c6f64892e9` | [24](findings/24_qwen38_flash_next_strata_0219) |
| max | llama.cpp b12359, the same IQ3_S files, defaults, thinking off, stock fans | greedy, temperature 0 | 4K code | 2,048 | 57.4 | 57.3 to 60.0 | 5 | 2026-11-23 | `37c6f64892e9` | [24](findings/24_qwen38_flash_next_strata_0219) |
| median | Strata 0.2.19, setup's config, MTP on, --spec 3 --spec-min-p 0.5, thinking off, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 136.5 | 127.6 to 139.1 | 5 | 2026-11-23 | `77bb7582fe47` | [24](findings/24_qwen38_flash_next_strata_0219) |
| median | Strata 0.2.20, setup's config, MTP on, --spec 3 --spec-min-p 0.5, thinking off, reads its saved table, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 126.0 | 123.4 to 143.3 | 5 | 2026-11-23 | `8b55935c332e` | [28](findings/28_qwen38_flash_next_strata_0220) |
| median | Strata 0.2.19, MTP off by setup's own rule, thinking off, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 96.4 | 96.2 to 96.4 | 5 | 2026-11-23 | `dff5db389042` | [24](findings/24_qwen38_flash_next_strata_0219) |
| median | Strata 0.2.20, MTP off by setup's own rule, thinking off, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 95.1 | 94.1 to 95.7 | 5 | 2026-11-23 | `651e54639f7c` | [28](findings/28_qwen38_flash_next_strata_0220) |
| median | llama.cpp b12359, the same IQ3_S files, defaults, thinking off, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 55.7 | 55.3 to 55.7 | 5 | 2026-11-23 | `37c6f64892e9` | [24](findings/24_qwen38_flash_next_strata_0219) |

</details>

<details>
<summary><b>Qwen3.8 Flash Next, TFQ3</b>, 25 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.4.1, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 198.5 | 190.5 to 210.5 | 5 | 2026-12-09 | `4856f1a2d317` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.4.1, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 185.7 | 171.0 to 201.1 | 5 | 2026-12-09 | `4856f1a2d317` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.3.5, MTP on, defaults, the card's context 262144, one user, start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 180.7 | 167.7 to 186.3 | 5 | 2026-11-27 | `01a33e97e798` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.8, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans, older release | greedy, temperature 0 | 1K code | 2,048 | 180.3 | 165.8 to 181.7 | 5 | 2026-12-03 | `4a1bf790a71c` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.7, MTP on, defaults, the card's context 262144, one user, same-day start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 175.3 | 168.1 to 186.4 | 5 | 2026-11-30 | `9a64ee8e6ff3` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.5, MTP on, recipe line 1048576 and 2 users, defaults, start b, stock fans | greedy, temperature 0 | 1K code | 2,048 | 174.6 | 159.4 to 185.1 | 5 | 2026-11-26 | `e76b38f9a661` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.5, MTP on, recipe line 1048576 and 2 users, defaults, start b, stock fans | greedy, temperature 0 | 4K code | 2,048 | 173.8 | 149.1 to 191.5 | 5 | 2026-11-26 | `e76b38f9a661` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.5, MTP on, defaults, the card's context 262144, one user, start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 167.2 | 150.2 to 176.7 | 5 | 2026-11-27 | `01a33e97e798` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.7, MTP on, defaults, the card's context 262144, one user, same-day start b, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 167.1 | 127.5 to 214.5 | 5 | 2026-11-30 | `9a64ee8e6ff3` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.8, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans, older release | greedy, temperature 0 | 4K code | 512 | 162.8 | 154.2 to 168.7 | 5 | 2026-12-03 | `4a1bf790a71c` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.7, MTP on, defaults, the card's context 262144, one user, same-day start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 159.5 | 158.1 to 173.2 | 5 | 2026-11-30 | `9a64ee8e6ff3` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.4.1, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 158.4 | 148.7 to 187.8 | 5 | 2026-12-09 | `4856f1a2d317` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.3.8, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans, older release | greedy, temperature 0 | 4K code | 2,048 | 158.4 | 134.4 to 181.4 | 5 | 2026-12-03 | `4a1bf790a71c` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.5, MTP on, defaults, the card's context 262144, one user, start b, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 151.6 | 136.5 to 175.4 | 5 | 2026-11-27 | `01a33e97e798` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.5, MTP on, recipe line 1048576 and 2 users, defaults, start b, stock fans | greedy, temperature 0 | 4K code | 512 | 139.6 | 137.2 to 171.1 | 5 | 2026-11-26 | `e76b38f9a661` | [43](findings/43_tensorfold_135_tfq3) |
| median | TensorFold 1.4.1, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 124.2 | 116.4 to 127.4 | 5 | 2026-12-09 | `4856f1a2d317` | [57](findings/57_tensorfold_141_refresh) |
| median | TensorFold 1.3.8, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 116.7 | 107.6 to 125.3 | 5 | 2026-12-03 | `4a1bf790a71c` | [53](findings/53_tensorfold_138_refresh) |
| median | TensorFold 1.3.7, MTP on, defaults, the card's context 262144, one user, same-day start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 116.6 | 110.1 to 129.1 | 5 | 2026-11-30 | `9a64ee8e6ff3` | [48](findings/48_tensorfold_137_refresh) |
| median | TensorFold 1.3.5, MTP on, defaults, the card's context 262144, one user, start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 115.3 | 113.8 to 119.1 | 5 | 2026-11-27 | `01a33e97e798` | [43](findings/43_tensorfold_135_tfq3) |
| median | TensorFold 1.3.5, MTP on, recipe line 1048576 and 2 users, defaults, start b, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 82.6 | 81.7 to 83.5 | 5 | 2026-11-26 | `e76b38f9a661` | [43](findings/43_tensorfold_135_tfq3) |
| code, own sampler | TensorFold 1.4.1, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 183.4 | 163.7 to 199.9 | 5 | 2026-12-09 | `4856f1a2d317` | [57](findings/57_tensorfold_141_refresh) |
| code, own sampler | TensorFold 1.3.8, MTP on, defaults, the card's context 262144, one user, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 166.0 | 139.3 to 195.1 | 5 | 2026-12-03 | `4a1bf790a71c` | [53](findings/53_tensorfold_138_refresh) |
| code, own sampler | TensorFold 1.3.7, MTP on, defaults, the card's context 262144, one user, same-day start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 157.7 | 145.4 to 170.3 | 5 | 2026-11-30 | `9a64ee8e6ff3` | [48](findings/48_tensorfold_137_refresh) |
| code, own sampler | TensorFold 1.3.5, MTP on, defaults, the card's context 262144, one user, start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 150.2 | 141.3 to 172.6 | 5 | 2026-11-27 | `01a33e97e798` | [43](findings/43_tensorfold_135_tfq3) |
| code, own sampler | TensorFold 1.3.5, MTP on, recipe line 1048576 and 2 users, defaults, start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 89.8 | 88.4 to 95.9 | 5 | 2026-11-26 | `e76b38f9a661` | [43](findings/43_tensorfold_135_tfq3) |

</details>

<details>
<summary><b>Qwen3.8 Flash Next, 4-bit</b>, 45 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.3.8, MTP on, defaults, 262144 context, one user, same-day start b, max fans, older release | greedy, temperature 0 | 4K code | 2,048 | 234.3 | 188.0 to 242.0 | 5 | 2026-12-03 | `d6e636cc4edc` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.4.1, MTP on, defaults, 262144 context, one user, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 229.8 | 199.4 to 281.4 | 5 | 2026-12-09 | `716bdf201b72` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.3.5, MTP on, defaults, 262144 context, one user, start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 223.4 | 208.6 to 270.8 | 5 | 2026-11-27 | `2b3d0041ab7c` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.7, MTP on, defaults, 262144 context, one user, same-day start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 219.6 | 193.6 to 276.9 | 5 | 2026-11-30 | `35249f89771c` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.8, MTP on, defaults, 262144 context, one user, same-day start b, max fans, older release | greedy, temperature 0 | 1K code | 2,048 | 219.0 | 213.9 to 277.8 | 5 | 2026-12-03 | `d6e636cc4edc` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.5, MTP on, defaults, 262144 context, one user, start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 218.4 | 199.5 to 266.8 | 5 | 2026-11-27 | `2b3d0041ab7c` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.5, MTP on, recipe line, defaults, same-night start b, stock fans | greedy, temperature 0 | 1K code | 2,048 | 217.6 | 192.3 to 267.1 | 5 | 2026-11-26 | `dd04a3121fd2` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.8, MTP on, defaults, 262144 context, one user, same-day start b, max fans, older release | greedy, temperature 0 | 4K code | 512 | 214.6 | 169.3 to 245.7 | 5 | 2026-12-03 | `d6e636cc4edc` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.4, MTP on, recipe line, defaults, same-night start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 211.5 | 199.0 to 266.0 | 5 | 2026-11-23 | `51182015de42` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.5, MTP on, defaults, 262144 context, one user, start b, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 210.6 | 194.5 to 249.4 | 5 | 2026-11-27 | `2b3d0041ab7c` | [43](findings/43_tensorfold_135_tfq3) |
| max | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 209.5 | 174.4 to 229.6 | 5 | 2026-11-22 | `58be1ddd40c3` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 206.8 | 192.0 to 263.1 | 5 | 2026-11-22 | `58be1ddd40c3` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 206.8 | 191.7 to 257.5 | 5 | 2026-11-21 | `70284626631f` | [11](findings/11_qwen38_tensorfold_132) |
| max | TensorFold 1.3.7, MTP on, defaults, 262144 context, one user, same-day start b, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 205.5 | 160.1 to 219.9 | 5 | 2026-11-30 | `35249f89771c` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.4, MTP on, recipe line, defaults, same-night start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 205.1 | 176.4 to 232.5 | 5 | 2026-11-23 | `51182015de42` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 204.4 | 176.6 to 247.5 | 5 | 2026-11-20 | `7bf80be3a997` | [7](findings/07_qwen38_tensorfold_130) |
| max | TensorFold 1.3.7, MTP on, defaults, 262144 context, one user, same-day start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 199.7 | 182.0 to 236.5 | 5 | 2026-11-30 | `35249f89771c` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.4.1, MTP on, defaults, 262144 context, one user, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 197.8 | 185.6 to 231.4 | 5 | 2026-12-09 | `716bdf201b72` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.4.1, MTP on, defaults, 262144 context, one user, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 196.1 | 161.1 to 230.4 | 5 | 2026-12-09 | `716bdf201b72` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 194.4 | 169.7 to 217.0 | 5 | 2026-11-20 | `7bf80be3a997` | [7](findings/07_qwen38_tensorfold_130) |
| max | TensorFold 1.3.5, MTP on, recipe line, defaults, same-night start b, stock fans | greedy, temperature 0 | 4K code | 2,048 | 193.1 | 181.2 to 235.6 | 5 | 2026-11-26 | `dd04a3121fd2` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 188.9 | 172.9 to 200.7 | 5 | 2026-11-22 | `58be1ddd40c3` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.5, MTP on, recipe line, defaults, same-night start b, stock fans | greedy, temperature 0 | 4K code | 512 | 187.7 | 179.0 to 211.9 | 5 | 2026-11-26 | `dd04a3121fd2` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.4, MTP on, recipe line, defaults, same-night start, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 185.4 | 167.8 to 205.9 | 5 | 2026-11-23 | `51182015de42` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 179.1 | 176.1 to 183.6 | 5 | 2026-11-21 | `70284626631f` | [11](findings/11_qwen38_tensorfold_132) |
| counting toy | TensorFold 1.3.4, MTP on, recipe line, defaults, counting-check start, stock fans | greedy, temperature 0 | 1K code | 512 | 377.8 | 367.2 to 377.9 | 5 | 2026-11-23 | `dd4ddf3cf8cd` | [27](findings/27_tensorfold_134_refresh) |
| counting toy | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 369.5 | 360.5 to 370.2 | 5 | 2026-11-22 | `58be1ddd40c3` | [19](findings/19_tensorfold_133_refresh) |
| counting toy | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 369.3 | 359.4 to 370.0 | 5 | 2026-11-21 | `70284626631f` | [11](findings/11_qwen38_tensorfold_132) |
| counting toy | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 344.7 | 336.2 to 344.9 | 5 | 2026-11-20 | `7bf80be3a997` | [7](findings/07_qwen38_tensorfold_130) |
| median | TensorFold 1.4.1, MTP on, defaults, 262144 context, one user, same-day start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 157.9 | 145.7 to 179.9 | 5 | 2026-12-09 | `716bdf201b72` | [57](findings/57_tensorfold_141_refresh) |
| median | TensorFold 1.3.7, MTP on, defaults, 262144 context, one user, same-day start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 151.7 | 149.3 to 168.1 | 5 | 2026-11-30 | `35249f89771c` | [48](findings/48_tensorfold_137_refresh) |
| median | TensorFold 1.3.5, MTP on, defaults, 262144 context, one user, start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 150.9 | 144.7 to 158.3 | 5 | 2026-11-27 | `2b3d0041ab7c` | [43](findings/43_tensorfold_135_tfq3) |
| median | TensorFold 1.3.8, MTP on, defaults, 262144 context, one user, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 150.2 | 139.8 to 153.1 | 5 | 2026-12-03 | `d6e636cc4edc` | [53](findings/53_tensorfold_138_refresh) |
| median | TensorFold 1.3.5, MTP on, recipe line, defaults, same-night start b, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 131.2 | 126.8 to 136.9 | 5 | 2026-11-26 | `dd04a3121fd2` | [42](findings/42_tensorfold_135_refresh) |
| median | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 130.9 | 120.7 to 135.4 | 5 | 2026-11-22 | `58be1ddd40c3` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 129.7 | 123.5 to 134.1 | 5 | 2026-11-21 | `70284626631f` | [11](findings/11_qwen38_tensorfold_132) |
| median | TensorFold 1.2.8, MTP on, recipe line, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 129.2 | 123.9 to 139.2 | 5 | 2026-11-17 | `72fae37b87f0` | [2](findings/02_ten_models_4k_to_1m) |
| median | TensorFold 1.3.4, MTP on, recipe line, defaults, same-night start, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 128.4 | 122.7 to 134.1 | 5 | 2026-11-23 | `51182015de42` | [27](findings/27_tensorfold_134_refresh) |
| median | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 126.7 | 115.9 to 131.9 | 5 | 2026-11-20 | `7bf80be3a997` | [7](findings/07_qwen38_tensorfold_130) |
| code, own sampler | TensorFold 1.4.1, MTP on, defaults, 262144 context, one user, same-day start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 191.9 | 172.4 to 212.9 | 5 | 2026-12-09 | `716bdf201b72` | [57](findings/57_tensorfold_141_refresh) |
| code, own sampler | TensorFold 1.3.5, MTP on, defaults, 262144 context, one user, start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 191.1 | 181.7 to 259.6 | 5 | 2026-11-27 | `2b3d0041ab7c` | [43](findings/43_tensorfold_135_tfq3) |
| code, own sampler | TensorFold 1.3.7, MTP on, defaults, 262144 context, one user, same-day start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 185.0 | 172.3 to 223.5 | 5 | 2026-11-30 | `35249f89771c` | [48](findings/48_tensorfold_137_refresh) |
| code, own sampler | TensorFold 1.3.8, MTP on, defaults, 262144 context, one user, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 181.6 | 170.2 to 236.0 | 5 | 2026-12-03 | `d6e636cc4edc` | [53](findings/53_tensorfold_138_refresh) |
| code, own sampler | TensorFold 1.3.5, MTP on, recipe line, defaults, same-night start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 165.5 | 137.6 to 210.0 | 5 | 2026-11-26 | `dd04a3121fd2` | [42](findings/42_tensorfold_135_refresh) |
| code, own sampler | TensorFold 1.3.4, MTP on, recipe line, defaults, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 165.5 | 148.2 to 204.4 | 5 | 2026-11-25 | `2ca592767578` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Qwen3.8 Flash Next, 6-bit</b>, 14 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans | greedy, temperature 0 | 1K code | 2,048 | 201.3 | 182.7 to 208.6 | 5 | 2026-11-22 | `e4b66d27e9cb` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 200.1 | 188.9 to 219.8 | 5 | 2026-11-21 | `51735d12713b` | [11](findings/11_qwen38_tensorfold_132) |
| max | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans | greedy, temperature 0 | 4K code | 2,048 | 197.3 | 176.7 to 217.8 | 5 | 2026-11-22 | `e4b66d27e9cb` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 195.1 | 186.9 to 201.4 | 5 | 2026-11-21 | `51735d12713b` | [11](findings/11_qwen38_tensorfold_132) |
| max | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 193.0 | 178.5 to 212.3 | 5 | 2026-11-21 | `2bc45b1272e8` | [7](findings/07_qwen38_tensorfold_130) |
| max | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 188.2 | 177.9 to 192.6 | 5 | 2026-11-21 | `2bc45b1272e8` | [7](findings/07_qwen38_tensorfold_130) |
| max | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans | greedy, temperature 0 | 1K code | 512 | 181.5 | 158.7 to 192.5 | 5 | 2026-11-22 | `e4b66d27e9cb` | [19](findings/19_tensorfold_133_refresh) |
| counting toy | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 296.4 | 290.2 to 297.1 | 5 | 2026-11-21 | `51735d12713b` | [11](findings/11_qwen38_tensorfold_132) |
| counting toy | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans | greedy, temperature 0 | 1K code | 512 | 296.2 | 290.2 to 297.4 | 5 | 2026-11-22 | `e4b66d27e9cb` | [19](findings/19_tensorfold_133_refresh) |
| counting toy | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 290.0 | 283.9 to 290.3 | 5 | 2026-11-21 | `2bc45b1272e8` | [7](findings/07_qwen38_tensorfold_130) |
| median | TensorFold 1.3.0, MTP on, recipe line, defaults, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 117.4 | 112.0 to 122.0 | 5 | 2026-11-21 | `2bc45b1272e8` | [7](findings/07_qwen38_tensorfold_130) |
| median | TensorFold 1.3.3, MTP on, recipe line, defaults, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 114.5 | 112.7 to 127.1 | 5 | 2026-11-22 | `e4b66d27e9cb` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.2, MTP on, recipe line, defaults, second start, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 114.1 | 110.6 to 121.5 | 5 | 2026-11-21 | `51735d12713b` | [11](findings/11_qwen38_tensorfold_132) |
| median | TensorFold 1.2.8, MTP on, recipe line, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 114.0 | 108.6 to 125.6 | 5 | 2026-11-17 | `ea26b8919e88` | [2](findings/02_ten_models_4k_to_1m) |

</details>

<details>
<summary><b>Qwen3.8 Flash Next, 8-bit</b>, 5 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, MTP drafts, thinking off, second start, max fans | greedy, temperature 0 | 4K code | 2,048 | 143.5 | 135.6 to 152.8 | 5 | 2026-12-14 | `86e71a590cc0` | [78](findings/78_mtplx_2133_vs_301_flash_next) |
| max | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, MTP drafts, thinking off, second start, max fans | greedy, temperature 0 | 1K code | 2,048 | 142.3 | 135.8 to 149.6 | 5 | 2026-12-14 | `86e71a590cc0` | [78](findings/78_mtplx_2133_vs_301_flash_next) |
| max | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, MTP drafts, thinking off, second start, max fans | greedy, temperature 0 | 4K code | 512 | 140.3 | 122.0 to 148.6 | 5 | 2026-12-14 | `86e71a590cc0` | [78](findings/78_mtplx_2133_vs_301_flash_next) |
| median | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, MTP drafts, thinking off, second start, max fans | temperature 1.0, top-p 0.95, top-k 20 | 4K mixed | 512 | 102.6 | 95.3 to 107.4 | 5 | 2026-12-14 | `86e71a590cc0` | [78](findings/78_mtplx_2133_vs_301_flash_next) |
| code, own sampler | MTPLX 3.0.1, Optimized Quality pack, default lossless mode, MTP drafts, thinking off, second start, max fans | temperature 1.0, top-p 0.95, top-k 20 | 4K code | 512 | 127.0 | 120.2 to 137.5 | 5 | 2026-12-14 | `86e71a590cc0` | [78](findings/78_mtplx_2133_vs_301_flash_next) |

</details>

<details>
<summary><b>Qwen3.8 Flash Next, full</b>, 30 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.3 with its kernels, MTP on (built-in head), fixed depth 4, stock fans | greedy, temperature 0 | 1K code | 2,048 | 54.5 | 49.2 to 56.6 | 5 | 2026-11-23 | `780bb9bba309` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.2 with its kernels, MTP on (built-in head), fixed depth 4, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 54.3 | 50.2 to 55.4 | 5 | 2026-11-21 | `8f063cd2f425` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.0 with its kernels, MTP on (built-in head), fixed depth 4, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 54.2 | 47.0 to 60.7 | 5 | 2026-11-21 | `5f6db4faf823` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.2 with its kernels, MTP on (built-in head), fixed depth 4, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 53.6 | 49.2 to 59.2 | 5 | 2026-11-21 | `8f063cd2f425` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.0 with its kernels, MTP on (built-in head), fixed depth 4, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 53.6 | 47.6 to 55.3 | 5 | 2026-11-21 | `5f6db4faf823` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.3 with its kernels, MTP on (built-in head), fixed depth 4, stock fans | greedy, temperature 0 | 4K code | 2,048 | 51.1 | 49.1 to 54.2 | 5 | 2026-11-23 | `780bb9bba309` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.2 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 50.8 | 46.2 to 52.5 | 5 | 2026-11-21 | `fbc94b62491c` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.4 with its kernels, MTP on (built-in head), default depth, same-evening start c, stock fans | greedy, temperature 0 | 1K code | 2,048 | 49.5 | 48.5 to 52.4 | 5 | 2026-11-28 | `ff8a68057a08` | [45](findings/45_qwen38_flash_next_omlx_084) |
| max | oMLX 0.8.0 with its kernels, MTP on (built-in head), default depth, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 49.4 | 46.9 to 52.6 | 5 | 2026-11-21 | `57b0f4425846` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.4 with its kernels, MTP on (built-in head), default depth, same-evening start c, stock fans | greedy, temperature 0 | 4K code | 2,048 | 49.3 | 40.1 to 53.9 | 5 | 2026-11-28 | `ff8a68057a08` | [45](findings/45_qwen38_flash_next_omlx_084) |
| max | oMLX 0.8.3 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 49.1 | 44.1 to 53.5 | 5 | 2026-11-23 | `e741a35f57d5` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.2 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 49.1 | 44.9 to 53.6 | 5 | 2026-11-21 | `fbc94b62491c` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.3 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 49.0 | 45.5 to 51.3 | 5 | 2026-11-23 | `e741a35f57d5` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.0 with its kernels, MTP on (built-in head), default depth, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 48.5 | 45.3 to 51.4 | 5 | 2026-11-21 | `57b0f4425846` | [9](findings/09_omlx_080_four_models) |
| counting toy | oMLX 0.8.0 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 51.5 | 51.1 to 52.6 | 5 | 2026-11-21 | `6542a7f95175` | [9](findings/09_omlx_080_four_models) |
| counting toy | oMLX 0.8.3 with its kernels, MTP on (built-in head), default depth, stock fans | greedy, temperature 0 | 4K code | 512 | 51.5 | 50.7 to 52.4 | 5 | 2026-11-23 | `e741a35f57d5` | [26](findings/26_omlx_083_refresh) |
| counting toy | oMLX 0.8.2 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 51.4 | 50.1 to 52.2 | 5 | 2026-11-21 | `fbc94b62491c` | [16](findings/16_omlx_082_refresh) |
| counting toy | oMLX 0.8.2 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 50.2 | 48.9 to 51.4 | 5 | 2026-11-21 | `fbc94b62491c` | [16](findings/16_omlx_082_refresh) |
| counting toy | oMLX 0.8.3 with its kernels, MTP on (built-in head), default depth, stock fans | greedy, temperature 0 | 1K code | 512 | 49.9 | 48.9 to 50.6 | 5 | 2026-11-23 | `e741a35f57d5` | [26](findings/26_omlx_083_refresh) |
| counting toy | oMLX 0.8.0 with its kernels, MTP on (built-in head), default depth, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 49.5 | 47.6 to 51.8 | 5 | 2026-11-21 | `6542a7f95175` | [9](findings/09_omlx_080_four_models) |
| median | oMLX 0.7.3 with its kernels, MTP on (built-in head), stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 34.9 | 32.2 to 35.9 | 5 | 2026-11-17 | `c4bbe7d3230c` | [2](findings/02_ten_models_4k_to_1m) |
| median | oMLX 0.8.2 with its kernels, MTP on (built-in head), default depth, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 34.6 | 31.6 to 35.1 | 5 | 2026-11-21 | `fbc94b62491c` | [16](findings/16_omlx_082_refresh) |
| median | oMLX 0.8.3 with its kernels, MTP on (built-in head), default depth, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 34.4 | 34.1 to 36.1 | 5 | 2026-11-23 | `e741a35f57d5` | [26](findings/26_omlx_083_refresh) |
| median | oMLX 0.8.4 with its kernels, MTP on (built-in head), default depth, same-evening start c, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 34.3 | 31.9 to 35.6 | 5 | 2026-11-28 | `ff8a68057a08` | [45](findings/45_qwen38_flash_next_omlx_084) |
| median | oMLX 0.8.0 with its kernels, MTP on (built-in head), fixed depth 4, second start, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 33.6 | 31.8 to 40.2 | 5 | 2026-11-21 | `5f6db4faf823` | [9](findings/09_omlx_080_four_models) |
| median | oMLX 0.8.2 with its kernels, MTP on (built-in head), fixed depth 4, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 33.3 | 31.9 to 33.9 | 5 | 2026-11-21 | `8f063cd2f425` | [16](findings/16_omlx_082_refresh) |
| median | oMLX 0.8.0 with its kernels, MTP on (built-in head), default depth, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 33.2 | 31.5 to 34.6 | 5 | 2026-11-21 | `6542a7f95175` | [9](findings/09_omlx_080_four_models) |
| median | oMLX 0.8.3 with its kernels, MTP on (built-in head), fixed depth 4, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 32.4 | 30.2 to 35.0 | 5 | 2026-11-23 | `780bb9bba309` | [26](findings/26_omlx_083_refresh) |
| code, own sampler | oMLX 0.8.4 with its kernels, MTP on (built-in head), default depth, same-evening start c, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 45.7 | 35.4 to 47.5 | 5 | 2026-11-28 | `ff8a68057a08` | [45](findings/45_qwen38_flash_next_omlx_084) |
| code, own sampler | oMLX 0.8.3 with its kernels, MTP on (built-in head), default depth, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 45.2 | 42.2 to 49.5 | 5 | 2026-11-25 | `7b671868eda1` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Qwen3.8 27B, 4-bit</b>, 55 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.3.8, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | greedy, temperature 0 | 1K code | 2,048 | 333.5 | 256.8 to 363.7 | 5 | 2026-12-03 | `efba76f30dc3` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.0, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 331.3 | 245.7 to 342.1 | 5 | 2026-11-20 | `f2d856e22771` | [7](findings/07_qwen38_tensorfold_130) |
| max | TensorFold 1.3.7, DFlash2 drafter (z-lab), defaults, same-day start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 329.9 | 308.8 to 373.7 | 5 | 2026-11-30 | `ea2b6afc0c4d` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.2, DFlash2 drafter (z-lab), defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 328.9 | 301.3 to 349.7 | 5 | 2026-11-21 | `ab1caacd2961` | [11](findings/11_qwen38_tensorfold_132) |
| max | TensorFold 1.3.5, DFlash2 drafter (z-lab), defaults, same-night start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 325.7 | 272.0 to 355.2 | 5 | 2026-11-26 | `2b0a3fd3c45a` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.4, DFlash2 drafter (z-lab), defaults, standard-block start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 323.4 | 264.2 to 347.6 | 5 | 2026-11-23 | `52b0c20da4cb` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.4.2, DFlash2 drafter (z-lab), defaults, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 323.2 | 270.2 to 330.6 | 5 | 2026-12-10 | `89a0572ebd90` | [59](findings/59_tensorfold_142_refresh) |
| max | TensorFold 1.4.1, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | greedy, temperature 0 | 1K code | 2,048 | 318.6 | 276.4 to 338.4 | 5 | 2026-12-09 | `93cfc3308d91` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.3.3, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 315.3 | 286.3 to 366.3 | 5 | 2026-11-22 | `6a8e3b10559e` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.4.1, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | greedy, temperature 0 | 4K code | 2,048 | 284.3 | 236.2 to 308.9 | 5 | 2026-12-09 | `93cfc3308d91` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.4.2, DFlash2 drafter (z-lab), defaults, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 274.1 | 231.0 to 298.8 | 5 | 2026-12-10 | `89a0572ebd90` | [59](findings/59_tensorfold_142_refresh) |
| max | TensorFold 1.3.3, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 264.7 | 225.1 to 300.3 | 5 | 2026-11-22 | `6a8e3b10559e` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.7, DFlash2 drafter (z-lab), defaults, same-day start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 257.0 | 223.9 to 292.3 | 5 | 2026-11-30 | `ea2b6afc0c4d` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.0, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 250.8 | 217.1 to 332.2 | 5 | 2026-11-20 | `f2d856e22771` | [7](findings/07_qwen38_tensorfold_130) |
| max | TensorFold 1.3.5, DFlash2 drafter (z-lab), defaults, same-night start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 249.5 | 227.8 to 285.4 | 5 | 2026-11-26 | `2b0a3fd3c45a` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.3, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 247.7 | 203.6 to 302.4 | 5 | 2026-11-22 | `6a8e3b10559e` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.4, DFlash2 drafter (z-lab), defaults, standard-block start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 246.9 | 212.7 to 299.7 | 5 | 2026-11-23 | `52b0c20da4cb` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.4.1, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | greedy, temperature 0 | 1K code | 512 | 245.0 | 219.4 to 284.5 | 5 | 2026-12-09 | `93cfc3308d91` | [57](findings/57_tensorfold_141_refresh) |
| max | TensorFold 1.3.2, DFlash2 drafter (z-lab), defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 243.6 | 225.6 to 274.1 | 5 | 2026-11-21 | `ab1caacd2961` | [11](findings/11_qwen38_tensorfold_132) |
| max | TensorFold 1.3.5, DFlash2 drafter (z-lab), defaults, same-night start b, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 243.3 | 227.3 to 285.6 | 5 | 2026-11-26 | `2b0a3fd3c45a` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.4.2, DFlash2 drafter (z-lab), defaults, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 241.9 | 222.4 to 298.2 | 5 | 2026-12-10 | `89a0572ebd90` | [59](findings/59_tensorfold_142_refresh) |
| max | TensorFold 1.3.2, DFlash2 drafter (z-lab), defaults, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 241.6 | 223.4 to 298.6 | 5 | 2026-11-21 | `ab1caacd2961` | [11](findings/11_qwen38_tensorfold_132) |
| max | TensorFold 1.3.7, DFlash2 drafter (z-lab), defaults, same-day start b, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 238.0 | 189.0 to 279.0 | 5 | 2026-11-30 | `ea2b6afc0c4d` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.8, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | greedy, temperature 0 | 1K code | 512 | 237.6 | 223.4 to 310.4 | 5 | 2026-12-03 | `efba76f30dc3` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.8, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | greedy, temperature 0 | 4K code | 2,048 | 230.5 | 220.7 to 300.3 | 5 | 2026-12-03 | `efba76f30dc3` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.4, DFlash2 drafter (z-lab), defaults, same-night start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 230.1 | 209.2 to 271.7 | 5 | 2026-11-23 | `2813d10958a6` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.0, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 227.0 | 222.2 to 278.6 | 5 | 2026-11-20 | `f2d856e22771` | [7](findings/07_qwen38_tensorfold_130) |
| max | mlx-lm 0.32.2 on MLX 0.32.5, defaults, the baseline, max fans | greedy, temperature 0 | 1K code | 2,048 | 45.3 | 45.0 to 45.3 | 5 | 2026-12-04 | `b85da2db8798` | [49](findings/49_mlxlm_on_mlx_0325) |
| max | mlx-lm 0.32.2, defaults, the baseline, 20 Nov run, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 45.1 | 45.0 to 45.2 | 5 | 2026-11-20 | `0c5446c7acc1` | [7](findings/07_qwen38_tensorfold_130) |
| counting toy | TensorFold 1.3.0, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 450.8 | 169.0 to 454.8 | 5 | 2026-11-20 | `f2d856e22771` | [7](findings/07_qwen38_tensorfold_130) |
| counting toy | TensorFold 1.3.4, DFlash2 drafter (z-lab), defaults, stock fans | greedy, temperature 0 | 1K code | 512 | 450.6 | 328.3 to 466.4 | 5 | 2026-11-23 | `9466f37f6182` | [27](findings/27_tensorfold_134_refresh) |
| counting toy | TensorFold 1.3.3, DFlash2 drafter (z-lab), defaults, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 449.7 | 146.9 to 453.7 | 5 | 2026-11-22 | `6a8e3b10559e` | [19](findings/19_tensorfold_133_refresh) |
| counting toy | TensorFold 1.3.2, DFlash2 drafter (z-lab), defaults, second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 448.9 | 163.8 to 453.2 | 5 | 2026-11-21 | `ab1caacd2961` | [11](findings/11_qwen38_tensorfold_132) |
| median | TensorFold 1.3.3, DFlash2 drafter (z-lab), defaults, sixth start, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 164.1 | 133.1 to 184.0 | 5 | 2026-11-22 | `e2420150405f` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.2, DFlash2 drafter (z-lab), defaults, second start, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 161.3 | 142.5 to 178.4 | 5 | 2026-11-21 | `ab1caacd2961` | [11](findings/11_qwen38_tensorfold_132) |
| median | TensorFold 1.3.5, DFlash2 drafter (z-lab), defaults, same-night start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 156.9 | 129.4 to 159.8 | 5 | 2026-11-26 | `2b0a3fd3c45a` | [42](findings/42_tensorfold_135_refresh) |
| median | TensorFold 1.2.8, DFlash2 drafter (z-lab), stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 154.2 | 136.9 to 219.4 | 5 | 2026-11-17 | `a798cea8b67e` | [2](findings/02_ten_models_4k_to_1m) |
| median | TensorFold 1.3.4, DFlash2 drafter (z-lab), defaults, standard-block start, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 149.6 | 133.3 to 161.7 | 5 | 2026-11-23 | `52b0c20da4cb` | [27](findings/27_tensorfold_134_refresh) |
| median | TensorFold 1.3.0, DFlash2 drafter (z-lab), defaults, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 148.2 | 128.2 to 178.6 | 5 | 2026-11-20 | `f2d856e22771` | [7](findings/07_qwen38_tensorfold_130) |
| median | TensorFold 1.3.8, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 146.4 | 136.8 to 164.9 | 5 | 2026-12-03 | `efba76f30dc3` | [53](findings/53_tensorfold_138_refresh) |
| median | TensorFold 1.2.7, DFlash2 drafter (z-lab), stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 1K mixed | 512 | 145.7 | 138.4 to 182.9 | 5 | 2026-11-13 | `f6775745e273` | [1](findings/01_tensorfold_qwen38-27b_4bit) |
| median | TensorFold 1.4.1, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 145.4 | 135.9 to 182.8 | 5 | 2026-12-09 | `93cfc3308d91` | [57](findings/57_tensorfold_141_refresh) |
| median | TensorFold 1.3.7, DFlash2 drafter (z-lab), defaults, same-day start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 140.4 | 138.3 to 165.4 | 5 | 2026-11-30 | `ea2b6afc0c4d` | [48](findings/48_tensorfold_137_refresh) |
| median | TensorFold 1.4.2, DFlash2 drafter (z-lab), defaults, same-day start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 140.4 | 124.0 to 146.4 | 5 | 2026-12-10 | `89a0572ebd90` | [59](findings/59_tensorfold_142_refresh) |
| median | TensorFold 1.2.7, no draft model, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 1K mixed | 512 | 48.7 | 48.6 to 48.7 | 5 | 2026-11-13 | `eabffb505d52` | [1](findings/01_tensorfold_qwen38-27b_4bit) |
| median | mlx-lm 0.32.2 on MLX 0.32.5, defaults, the baseline, max fans | temperature 0.7, top-p 0.8, top-k 20 | 1K mixed | 512 | 44.8 | 44.5 to 44.8 | 5 | 2026-12-04 | `b85da2db8798` | [49](findings/49_mlxlm_on_mlx_0325) |
| median | mlx-lm 0.32.2, defaults, the baseline, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 1K mixed | 512 | 44.5 | 44.4 to 44.5 | 5 | 2026-11-13 | `3ad3a150c4d0` | [1](findings/01_tensorfold_qwen38-27b_4bit) |
| median | mlx-lm 0.32.2 on MLX 0.32.5, defaults, the baseline, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 44.0 | 43.6 to 44.1 | 5 | 2026-12-04 | `b85da2db8798` | [49](findings/49_mlxlm_on_mlx_0325) |
| median | mlx-lm 0.32.2, defaults, the baseline, 20 Nov run, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 43.6 | 43.6 to 43.7 | 5 | 2026-11-20 | `0c5446c7acc1` | [7](findings/07_qwen38_tensorfold_130) |
| code, own sampler | TensorFold 1.4.1, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 221.7 | 176.5 to 237.3 | 5 | 2026-12-09 | `93cfc3308d91` | [57](findings/57_tensorfold_141_refresh) |
| code, own sampler | TensorFold 1.3.8, DFlash2 drafter (z-lab), defaults, same-day start b, max fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 216.8 | 164.2 to 267.0 | 5 | 2026-12-03 | `efba76f30dc3` | [53](findings/53_tensorfold_138_refresh) |
| code, own sampler | TensorFold 1.4.2, DFlash2 drafter (z-lab), defaults, same-day start b, max fans | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 215.1 | 169.2 to 263.2 | 5 | 2026-12-10 | `89a0572ebd90` | [59](findings/59_tensorfold_142_refresh) |
| code, own sampler | TensorFold 1.3.7, DFlash2 drafter (z-lab), defaults, same-day start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 210.3 | 195.9 to 251.1 | 5 | 2026-11-30 | `ea2b6afc0c4d` | [48](findings/48_tensorfold_137_refresh) |
| code, own sampler | TensorFold 1.3.5, DFlash2 drafter (z-lab), defaults, same-night start b, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 204.4 | 190.0 to 286.2 | 5 | 2026-11-26 | `2b0a3fd3c45a` | [42](findings/42_tensorfold_135_refresh) |
| code, own sampler | TensorFold 1.3.4, DFlash2 drafter (z-lab), defaults, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K code | 512 | 196.2 | 189.3 to 265.1 | 5 | 2026-11-25 | `dddd7122c281` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Qwen3.8 27B, full</b>, 4 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | mlx-serve 26.11.3, warmup-full, defaults (lossy decode copies engaged, by the log), prompt lookup drafts on, stock fans | greedy, temperature 0 | 4K code | 512 | 6.9 | 6.5 to 7.4 | 5 | 2026-11-20 | `8594b4fe926a` | [8](findings/08_dsv41_mlxserve_26113) |
| median | mlx-serve 26.11.2, defaults, prompt lookup drafts on, stock fans, older release | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 8.8 | 8.3 to 9.8 | 5 | 2026-11-17 | `a30a665ca3ee` | [2](findings/02_ten_models_4k_to_1m) |
| median | mlx-serve 26.11.3, defaults without --warmup-full (lossy decode copies engaged, by the log), prompt lookup drafts on, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 7.1 | 6.6 to 7.6 | 5 | 2026-11-21 | `5619fdacb103` | [8](findings/08_dsv41_mlxserve_26113) |
| median | mlx-serve 26.11.3, warmup-full, defaults (lossy decode copies engaged, by the log), prompt lookup drafts on, stock fans | temperature 0.7, top-p 0.8, top-k 20 | 4K mixed | 512 | 6.8 | 6.8 to 6.9 | 5 | 2026-11-20 | `8594b4fe926a` | [8](findings/08_dsv41_mlxserve_26113) |

</details>

<details>
<summary><b>Inkling 2 Mini, oQ3e</b>, 12 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-evening start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 175.3 | 151.7 to 182.7 | 5 | 2026-12-04 | `fa6130e191c4` | [55](findings/55_inkling2_mini_omlx_085) |
| max | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-morning start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 169.2 | 144.5 to 185.8 | 5 | 2026-11-27 | `2bd52e23895b` | [44](findings/44_inkling2_mini_omlx_084) |
| max | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-morning start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 158.1 | 147.9 to 183.9 | 5 | 2026-11-27 | `2bd52e23895b` | [44](findings/44_inkling2_mini_omlx_084) |
| max | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-evening start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 152.3 | 146.1 to 164.5 | 5 | 2026-12-04 | `fa6130e191c4` | [55](findings/55_inkling2_mini_omlx_085) |
| max | oMLX 0.8.1 with its kernels, DSpark draft on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 105.1 | 92.2 to 111.9 | 5 | 2026-11-21 | `472bfd081962` | [14](findings/14_inkling2_mini_omlx_081) |
| max | oMLX 0.8.1 with its kernels, DSpark draft on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 100.6 | 87.6 to 105.7 | 5 | 2026-11-21 | `472bfd081962` | [14](findings/14_inkling2_mini_omlx_081) |
| median | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-evening start b, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 126.7 | 119.0 to 131.9 | 5 | 2026-12-04 | `fa6130e191c4` | [55](findings/55_inkling2_mini_omlx_085) |
| median | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-morning start b, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 122.1 | 108.7 to 131.9 | 5 | 2026-11-27 | `2bd52e23895b` | [44](findings/44_inkling2_mini_omlx_084) |
| median | oMLX 0.8.1 with its kernels, DSpark draft on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 67.1 | 61.3 to 83.1 | 5 | 2026-11-21 | `472bfd081962` | [14](findings/14_inkling2_mini_omlx_081) |
| code, own sampler | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-morning start b, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 130.7 | 124.9 to 140.3 | 5 | 2026-11-27 | `2bd52e23895b` | [44](findings/44_inkling2_mini_omlx_084) |
| code, own sampler | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, thinking switched off, reply is reasoning text, same-evening start b, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 129.6 | 122.5 to 130.0 | 5 | 2026-12-04 | `fa6130e191c4` | [55](findings/55_inkling2_mini_omlx_085) |
| code, own sampler | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 90.0 | 89.5 to 105.3 | 5 | 2026-11-25 | `273cb2e18022` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, Bare Speed</b>, 19 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 159.7 | 136.3 to 163.1 | 5 | 2026-11-22 | `69e9ae98c9d1` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.3, draft head on, no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 154.8 | 140.2 to 181.4 | 5 | 2026-11-24 | `c879c4240423` | [39](findings/39_inkling2_mini_mtplx_2133) |
| max | MTPLX 2.13.3, draft head on, no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 154.2 | 139.6 to 210.6 | 5 | 2026-11-24 | `c879c4240423` | [39](findings/39_inkling2_mini_mtplx_2133) |
| max | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 153.6 | 129.1 to 202.8 | 5 | 2026-11-22 | `ea4c8fa3bbcf` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 153.0 | 143.1 to 172.7 | 5 | 2026-11-23 | `8ddc9a4f863a` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 152.6 | 128.8 to 162.8 | 5 | 2026-11-22 | `69e9ae98c9d1` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 149.0 | 139.6 to 158.0 | 5 | 2026-11-22 | `ea4c8fa3bbcf` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 140.4 | 137.7 to 149.7 | 5 | 2026-11-23 | `8ddc9a4f863a` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 90.1 | 89.8 to 90.4 | 5 | 2026-11-22 | `a96cb656f07d` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.2, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 89.9 | 89.7 to 90.1 | 5 | 2026-11-23 | `f41fca789e86` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.2, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 88.5 | 88.2 to 89.2 | 5 | 2026-11-23 | `f41fca789e86` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 88.4 | 88.2 to 89.2 | 5 | 2026-11-22 | `a96cb656f07d` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 130.0 | 115.0 to 159.3 | 5 | 2026-11-22 | `0bb9739897e0` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.3, draft head on, no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 127.0 | 116.2 to 167.9 | 5 | 2026-11-24 | `c879c4240423` | [39](findings/39_inkling2_mini_mtplx_2133) |
| median | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 124.7 | 114.1 to 134.7 | 5 | 2026-11-23 | `8ddc9a4f863a` | [29](findings/29_inkling2_mini_mtplx_2132) |
| median | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 120.2 | 114.0 to 176.9 | 5 | 2026-11-22 | `15120ef4588c` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.2, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 78.9 | 78.3 to 79.7 | 5 | 2026-11-23 | `f41fca789e86` | [29](findings/29_inkling2_mini_mtplx_2132) |
| median | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 78.5 | 78.0 to 79.7 | 5 | 2026-11-22 | `a96cb656f07d` | [21](findings/21_inkling2_mini_mtplx_213) |
| code, own sampler | MTPLX 2.13.3, draft head on, no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 125.4 | 117.7 to 165.3 | 5 | 2026-11-25 | `d520fa89d5ec` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, oQ4e</b>, 32 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-morning start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 165.9 | 152.2 to 224.3 | 5 | 2026-11-27 | `8aa06119f472` | [44](findings/44_inkling2_mini_omlx_084) |
| max | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-evening start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 161.9 | 146.8 to 192.7 | 5 | 2026-12-04 | `05d34324be38` | [55](findings/55_inkling2_mini_omlx_085) |
| max | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, thinking switched off, reply mostly reasoning text, same-evening start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 159.8 | 141.4 to 163.9 | 5 | 2026-12-04 | `f8844d1d2069` | [55](findings/55_inkling2_mini_omlx_085) |
| max | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, thinking switched off, reply mostly reasoning text, same-morning start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 153.9 | 143.6 to 168.3 | 5 | 2026-11-27 | `f92fdb3c535b` | [44](findings/44_inkling2_mini_omlx_084) |
| max | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-evening start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 148.9 | 137.6 to 161.7 | 5 | 2026-12-04 | `05d34324be38` | [55](findings/55_inkling2_mini_omlx_085) |
| max | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-morning start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 145.5 | 139.7 to 159.9 | 5 | 2026-11-27 | `8aa06119f472` | [44](findings/44_inkling2_mini_omlx_084) |
| max | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, thinking switched off, reply mostly reasoning text, same-evening start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 141.1 | 136.1 to 161.2 | 5 | 2026-12-04 | `f8844d1d2069` | [55](findings/55_inkling2_mini_omlx_085) |
| max | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, thinking switched off, reply mostly reasoning text, same-morning start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 135.9 | 128.7 to 152.2 | 5 | 2026-11-27 | `f92fdb3c535b` | [44](findings/44_inkling2_mini_omlx_084) |
| max | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 108.1 | 93.7 to 117.8 | 5 | 2026-11-23 | `af8afe759506` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, thinking switched off (effort 0), reply mostly reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 104.2 | 97.3 to 115.0 | 5 | 2026-11-23 | `0f8455f8a46f` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 102.0 | 91.6 to 117.3 | 5 | 2026-11-23 | `af8afe759506` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.1 with its kernels, DSpark draft on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 96.3 | 83.1 to 97.3 | 5 | 2026-11-21 | `a3cf6857c4b5` | [14](findings/14_inkling2_mini_omlx_081) |
| max | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, thinking switched off (effort 0), reply mostly reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 92.8 | 89.0 to 110.1 | 5 | 2026-11-23 | `0f8455f8a46f` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.2 with its kernels, DSpark draft on, default depth, reply is reasoning text, third start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 85.3 | 81.3 to 94.1 | 5 | 2026-11-22 | `a7944f4eab8a` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.1 with its kernels, DSpark draft on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 80.1 | 79.5 to 98.3 | 5 | 2026-11-21 | `a3cf6857c4b5` | [14](findings/14_inkling2_mini_omlx_081) |
| max | oMLX 0.8.2 with its kernels, DSpark draft on, default depth, reply is reasoning text, third start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 78.1 | 73.7 to 87.1 | 5 | 2026-11-22 | `a7944f4eab8a` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.3 with its kernels, DSpark draft off, thinking switched off (effort 0), reply mostly reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 62.4 | 62.2 to 62.5 | 5 | 2026-11-23 | `1e9d52ecfc69` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.3 with its kernels, DSpark draft off, thinking switched off (effort 0), reply mostly reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 61.6 | 61.5 to 61.9 | 5 | 2026-11-23 | `1e9d52ecfc69` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.1 with its kernels, DSpark draft off, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 54.5 | 54.3 to 54.5 | 5 | 2026-11-21 | `fe2a52ddebd0` | [14](findings/14_inkling2_mini_omlx_081) |
| max | oMLX 0.8.1 with its kernels, DSpark draft off, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 53.7 | 53.6 to 53.9 | 5 | 2026-11-21 | `fe2a52ddebd0` | [14](findings/14_inkling2_mini_omlx_081) |
| median | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-evening start b, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 123.8 | 117.1 to 139.3 | 5 | 2026-12-04 | `05d34324be38` | [55](findings/55_inkling2_mini_omlx_085) |
| median | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, thinking switched off, reply mostly reasoning text, same-evening start b, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 118.0 | 95.9 to 125.6 | 5 | 2026-12-04 | `f8844d1d2069` | [55](findings/55_inkling2_mini_omlx_085) |
| median | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-morning start b, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 116.6 | 103.6 to 133.8 | 5 | 2026-11-27 | `8aa06119f472` | [44](findings/44_inkling2_mini_omlx_084) |
| median | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, thinking switched off, reply mostly reasoning text, same-morning start b, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 109.1 | 98.5 to 128.2 | 5 | 2026-11-27 | `f92fdb3c535b` | [44](findings/44_inkling2_mini_omlx_084) |
| median | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 83.3 | 78.6 to 87.6 | 5 | 2026-11-23 | `af8afe759506` | [26](findings/26_omlx_083_refresh) |
| median | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, thinking switched off (effort 0), reply mostly reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 80.1 | 72.5 to 82.3 | 5 | 2026-11-23 | `d066e1456e61` | [26](findings/26_omlx_083_refresh) |
| median | oMLX 0.8.1 with its kernels, DSpark draft on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 65.9 | 59.2 to 67.7 | 5 | 2026-11-21 | `a3cf6857c4b5` | [14](findings/14_inkling2_mini_omlx_081) |
| median | oMLX 0.8.2 with its kernels, DSpark draft on, default depth, reply is reasoning text, third start, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 60.3 | 50.8 to 72.2 | 5 | 2026-11-22 | `a7944f4eab8a` | [16](findings/16_omlx_082_refresh) |
| median | oMLX 0.8.1 with its kernels, DSpark draft off, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 54.4 | 54.3 to 54.6 | 5 | 2026-11-21 | `fe2a52ddebd0` | [14](findings/14_inkling2_mini_omlx_081) |
| code, own sampler | oMLX 0.8.5 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-evening start b, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 133.8 | 131.9 to 173.6 | 5 | 2026-12-04 | `05d34324be38` | [55](findings/55_inkling2_mini_omlx_085) |
| code, own sampler | oMLX 0.8.4 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, same-morning start b, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 122.6 | 116.1 to 129.4 | 5 | 2026-11-27 | `8aa06119f472` | [44](findings/44_inkling2_mini_omlx_084) |
| code, own sampler | oMLX 0.8.3 with its kernels, DSpark draft on, default depth, reply is reasoning text, default thinking effort, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 84.8 | 83.2 to 95.0 | 5 | 2026-11-25 | `7e7d1190cde0` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, Optimized Speed</b>, 13 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 159.0 | 146.7 to 173.2 | 5 | 2026-11-22 | `e8af192bf883` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 152.0 | 141.0 to 184.2 | 5 | 2026-11-23 | `db1ba3d496e1` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 148.0 | 132.8 to 149.7 | 5 | 2026-11-22 | `472c4ceb9644` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 147.2 | 118.1 to 158.0 | 5 | 2026-11-22 | `e8af192bf883` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 143.4 | 135.1 to 164.9 | 5 | 2026-11-22 | `472c4ceb9644` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 136.1 | 134.5 to 154.1 | 5 | 2026-11-23 | `db1ba3d496e1` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 82.4 | 82.1 to 82.6 | 5 | 2026-11-22 | `0f6c20468d28` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 81.5 | 81.3 to 82.4 | 5 | 2026-11-22 | `0f6c20468d28` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 115.1 | 103.2 to 129.9 | 5 | 2026-11-22 | `472c4ceb9644` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 113.0 | 109.1 to 122.6 | 5 | 2026-11-23 | `db1ba3d496e1` | [29](findings/29_inkling2_mini_mtplx_2132) |
| median | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 112.5 | 109.6 to 124.7 | 5 | 2026-11-22 | `e8af192bf883` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 69.4 | 69.4 to 69.8 | 5 | 2026-11-22 | `0f6c20468d28` | [21](findings/21_inkling2_mini_mtplx_213) |
| code, own sampler | MTPLX 2.13.3, draft head on, no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 127.2 | 115.1 to 153.6 | 5 | 2026-11-25 | `661a9c7f093c` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, 4-bit</b>, 11 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Rapid-MLX 1.1.3, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, second start, stock fans | greedy, temperature 0 | 1K code | 2,048 | 70.8 | 70.0 to 73.4 | 5 | 2026-12-02 | `4e5b605b8c73` | [52](findings/52_inkling2_mini_rapidmlx_113) |
| max | Rapid-MLX 1.1.3, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, second start, stock fans | greedy, temperature 0 | 4K code | 2,048 | 69.7 | 63.5 to 72.1 | 5 | 2026-12-02 | `4e5b605b8c73` | [52](findings/52_inkling2_mini_rapidmlx_113) |
| max | Rapid-MLX 1.1.1, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 51.9 | 51.8 to 52.2 | 5 | 2026-11-25 | `da2de99a1514` | [41](findings/41_inkling2_mini_rapidmlx_111) |
| max | Rapid-MLX 1.1.1, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 51.7 | 51.6 to 51.8 | 5 | 2026-11-25 | `da2de99a1514` | [41](findings/41_inkling2_mini_rapidmlx_111) |
| max | Rapid-MLX 1.1.0, the catalog's settings, no drafts, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 39.8 | 39.5 to 40.0 | 5 | 2026-11-22 | `3c2cb9130c7b` | [23](findings/23_inkling2_mini_rapidmlx_110) |
| max | Rapid-MLX 1.1.0, the catalog's settings, no drafts, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 39.5 | 39.4 to 39.5 | 5 | 2026-11-22 | `3c2cb9130c7b` | [23](findings/23_inkling2_mini_rapidmlx_110) |
| median | Rapid-MLX 1.1.3, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, second start, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 70.6 | 68.7 to 72.4 | 5 | 2026-12-02 | `4e5b605b8c73` | [52](findings/52_inkling2_mini_rapidmlx_113) |
| median | Rapid-MLX 1.1.1, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, second start, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 53.6 | 53.2 to 53.8 | 5 | 2026-11-25 | `da2de99a1514` | [41](findings/41_inkling2_mini_rapidmlx_111) |
| median | Rapid-MLX 1.1.0, the catalog's settings, no drafts, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 39.4 | 39.3 to 39.9 | 5 | 2026-11-22 | `3bef921b4076` | [23](findings/23_inkling2_mini_rapidmlx_110) |
| code, own sampler | Rapid-MLX 1.1.3, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 74.7 | 74.4 to 75.0 | 5 | 2026-12-02 | `4e5b605b8c73` | [52](findings/52_inkling2_mini_rapidmlx_113) |
| code, own sampler | Rapid-MLX 1.1.1, the catalog's settings, no drafts, thinking off (effort none), reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 53.2 | 53.0 to 53.5 | 5 | 2026-11-25 | `da2de99a1514` | [41](findings/41_inkling2_mini_rapidmlx_111) |

</details>

<details>
<summary><b>Inkling 2 Mini, SQ-20</b>, 8 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Strata 0.2.20, Strata's own pack, DSpark drafter on, setup's config, engine built from source, thinking off (effort none), reply is answer text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 106.1 | 83.4 to 127.2 | 5 | 2026-11-23 | `acb7355827b4` | [30](findings/30_inkling2_mini_strata_0220) |
| max | Strata 0.2.20, Strata's own pack, DSpark drafter on, setup's config, engine built from source, thinking off (effort none), reply is answer text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 105.8 | 66.0 to 112.7 | 5 | 2026-11-23 | `acb7355827b4` | [30](findings/30_inkling2_mini_strata_0220) |
| max | Strata 0.2.20, Strata's own pack, drafting off, engine built from source, thinking off (effort none), reply is answer text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 61.5 | 60.9 to 62.3 | 5 | 2026-11-23 | `43be61155ecd` | [30](findings/30_inkling2_mini_strata_0220) |
| max | Strata 0.2.20, Strata's own pack, drafting off, engine built from source, thinking off (effort none), reply is answer text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 59.1 | 58.7 to 60.3 | 5 | 2026-11-23 | `43be61155ecd` | [30](findings/30_inkling2_mini_strata_0220) |
| median | Strata 0.2.20, Strata's own pack, drafting off, engine built from source, thinking off (effort none), reply is answer text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 59.3 | 59.0 to 59.4 | 5 | 2026-11-23 | `43be61155ecd` | [30](findings/30_inkling2_mini_strata_0220) |
| median | Strata 0.2.20, Strata's own pack, DSpark drafter on, setup's config, engine built from source, thinking off (effort none), reply is answer text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 37.7 | 35.6 to 40.3 | 5 | 2026-11-23 | `acb7355827b4` | [30](findings/30_inkling2_mini_strata_0220) |
| code, own sampler | Strata 0.2.20, Strata's own pack, drafting off, thinking off (effort none), reply is answer text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 58.6 | 58.2 to 59.1 | 5 | 2026-11-25 | `1191fa929251` | [40](findings/40_code_column) |
| code, own sampler | Strata 0.2.20, Strata's own pack, DSpark drafter on, setup's config, thinking off (effort none), reply is answer text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 45.1 | 39.8 to 59.4 | 5 | 2026-11-25 | `b62f035fb6e4` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, 8-bit</b>, 16 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | mlx-serve 26.11.4, drafts on as the engine picks them, reply is reasoning text, same-night start b, stock fans | greedy, temperature 0 | 1K code | 2,048 | 197.5 | 169.6 to 223.3 | 5 | 2026-11-28 | `a6cc4579db72` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.4, drafts on as the engine picks them, reply is reasoning text, same-night start b, stock fans | greedy, temperature 0 | 4K code | 2,048 | 169.6 | 160.4 to 227.2 | 5 | 2026-11-28 | `a6cc4579db72` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts on as the engine picks them, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 146.8 | 131.4 to 162.8 | 5 | 2026-11-22 | `3f129b289ed7` | [20](findings/20_inkling2_mini_mlxserve_pre) |
| max | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts on as the engine picks them, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 138.7 | 112.5 to 140.2 | 5 | 2026-11-22 | `3f129b289ed7` | [20](findings/20_inkling2_mini_mlxserve_pre) |
| max | mlx-serve 26.11.4, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, same-night start b, stock fans | greedy, temperature 0 | 1K code | 2,048 | 112.5 | 112.1 to 112.7 | 5 | 2026-11-28 | `84213b2ee79a` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.4, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, same-night start b, stock fans | greedy, temperature 0 | 4K code | 2,048 | 109.6 | 109.0 to 109.6 | 5 | 2026-11-28 | `84213b2ee79a` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 107.4 | 106.9 to 107.4 | 5 | 2026-11-22 | `8dddc3d76174` | [20](findings/20_inkling2_mini_mlxserve_pre) |
| max | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 105.6 | 105.4 to 106.0 | 5 | 2026-11-22 | `8dddc3d76174` | [20](findings/20_inkling2_mini_mlxserve_pre) |
| median | mlx-serve 26.11.4, drafts on as the engine picks them, reply is reasoning text, same-night start a, the lower of two starts, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 111.9 | 111.7 to 163.7 | 5 | 2026-11-28 | `784ce734d765` | [46](findings/46_mlxserve_26114) |
| median | mlx-serve 26.11.4, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, same-night start b, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 109.6 | 109.5 to 110.0 | 5 | 2026-11-28 | `84213b2ee79a` | [46](findings/46_mlxserve_26114) |
| median | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 105.2 | 104.8 to 106.0 | 5 | 2026-11-22 | `a76707324154` | [20](findings/20_inkling2_mini_mlxserve_pre) |
| median | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts on as the engine picks them, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 104.5 | 102.9 to 107.3 | 5 | 2026-11-22 | `338b6385675f` | [20](findings/20_inkling2_mini_mlxserve_pre) |
| code, own sampler | mlx-serve 26.11.4, drafts on as the engine picks them, reply is reasoning text, same-night start b, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 144.8 | 137.7 to 154.5 | 5 | 2026-11-28 | `a6cc4579db72` | [46](findings/46_mlxserve_26114) |
| code, own sampler | mlx-serve 26.11.4, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, same-night start b, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 109.5 | 109.2 to 109.6 | 5 | 2026-11-28 | `84213b2ee79a` | [46](findings/46_mlxserve_26114) |
| code, own sampler | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts on as the engine picks them, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 105.2 | 103.9 to 123.0 | 5 | 2026-11-25 | `2e9be2070510` | [40](findings/40_code_column) |
| code, own sampler | mlx-serve 26.11.4-pre-release.1, main at 2fe9be83, drafts off (--no-mtp --no-drafter --no-pld), reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 104.2 | 103.5 to 105.1 | 5 | 2026-11-25 | `efc4664b216c` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, UD-Q8_K_XL</b>, 4 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Strata 0.2.20, Unsloth's GGUF, drafting off (this build refused the DSpark file), engine built from source, thinking off (effort none), reply is answer text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 60.1 | 59.3 to 60.5 | 5 | 2026-11-23 | `c7ce703a276f` | [30](findings/30_inkling2_mini_strata_0220) |
| max | Strata 0.2.20, Unsloth's GGUF, drafting off (this build refused the DSpark file), engine built from source, thinking off (effort none), reply is answer text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 58.4 | 57.4 to 58.7 | 5 | 2026-11-23 | `c7ce703a276f` | [30](findings/30_inkling2_mini_strata_0220) |
| median | Strata 0.2.20, Unsloth's GGUF, drafting off (this build refused the DSpark file), engine built from source, thinking off (effort none), reply is answer text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 58.2 | 58.0 to 59.5 | 5 | 2026-11-23 | `c7ce703a276f` | [30](findings/30_inkling2_mini_strata_0220) |
| code, own sampler | Strata 0.2.20, Unsloth's GGUF, drafting off, thinking off (effort none), reply is answer text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 57.2 | 56.7 to 57.8 | 5 | 2026-11-25 | `488075759a6c` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, Optimized Quality</b>, 13 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 136.5 | 123.4 to 157.8 | 5 | 2026-11-22 | `f0dac5df559b` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 133.8 | 128.3 to 142.5 | 5 | 2026-11-23 | `7ea5b8ae2d9e` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 131.7 | 124.9 to 168.8 | 5 | 2026-11-22 | `b06906a7e390` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 129.7 | 117.0 to 149.8 | 5 | 2026-11-22 | `b06906a7e390` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 127.9 | 115.0 to 146.9 | 5 | 2026-11-22 | `f0dac5df559b` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 121.6 | 113.6 to 134.8 | 5 | 2026-11-23 | `7ea5b8ae2d9e` | [29](findings/29_inkling2_mini_mtplx_2132) |
| max | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 69.6 | 69.4 to 69.7 | 5 | 2026-11-22 | `a28a0a8eae9d` | [21](findings/21_inkling2_mini_mtplx_213) |
| max | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 68.9 | 68.8 to 69.2 | 5 | 2026-11-22 | `a28a0a8eae9d` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.1, draft head on, no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 106.7 | 81.6 to 118.0 | 5 | 2026-11-22 | `f0dac5df559b` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.2, draft head on, no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 105.6 | 93.1 to 129.3 | 5 | 2026-11-23 | `7ea5b8ae2d9e` | [29](findings/29_inkling2_mini_mtplx_2132) |
| median | MTPLX 2.13.0, draft head on, no thinking field, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 104.1 | 97.5 to 109.8 | 5 | 2026-11-22 | `b06906a7e390` | [21](findings/21_inkling2_mini_mtplx_213) |
| median | MTPLX 2.13.1, draft head off (--no-mtp), no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 62.7 | 62.7 to 62.8 | 5 | 2026-11-22 | `a28a0a8eae9d` | [21](findings/21_inkling2_mini_mtplx_213) |
| code, own sampler | MTPLX 2.13.3, draft head on, no thinking field, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 118.9 | 107.2 to 156.5 | 5 | 2026-11-25 | `c03f2fecccd4` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Inkling 2 Mini, maker's release</b>, 4 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Ollama 0.40.17, MTP drafter on, as in Ollama's library model, Ollama's default thinking (no thinking field, effort 0.9), reply is reasoning text, sampler adds Ollama's default top-k 40, stock fans | greedy, temperature 0 | 4K code | 2,048 | 82.3 | 70.6 to 87.7 | 5 | 2026-11-23 | `b5f573f87f3c` | [31](findings/31_inkling2_mini_ollama_04017) |
| max | Ollama 0.40.17, MTP drafter on, as in Ollama's library model, Ollama's default thinking (no thinking field, effort 0.9), reply is reasoning text, sampler adds Ollama's default top-k 40, stock fans | greedy, temperature 0 | 1K code | 2,048 | 76.6 | 71.5 to 88.4 | 5 | 2026-11-23 | `b5f573f87f3c` | [31](findings/31_inkling2_mini_ollama_04017) |
| median | Ollama 0.40.17, MTP drafter on, as in Ollama's library model, Ollama's default thinking (no thinking field, effort 0.9), reply is reasoning text, sampler adds Ollama's default top-k 40, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 61.7 | 51.2 to 68.4 | 5 | 2026-11-23 | `b5f573f87f3c` | [31](findings/31_inkling2_mini_ollama_04017) |
| code, own sampler | Ollama 0.40.17, MTP drafter on, as in Ollama's library model, Ollama's default thinking, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 67.1 | 56.6 to 70.1 | 5 | 2026-11-25 | `46ea0f5249c9` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Muse Glimmer 1.5 30B, 6-bit</b>, 16 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.9, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans | greedy, temperature 0 | 4K code | 512 | 162.0 | 96.3 to 358.9 | 5 | 2027-01-02 | `287f16374f74` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| max | oMLX 0.8.8, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the lower of two starts, max fans | greedy, temperature 0 | 1K code | 2,048 | 109.0 | 105.8 to 233.4 | 5 | 2026-12-22 | `e1c4f20bad14` | [87](findings/87_muse_glimmer15_omlx_088) |
| max | oMLX 0.8.7, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans, older release | greedy, temperature 0 | 1K code | 2,048 | 101.0 | 89.2 to 180.8 | 5 | 2026-12-21 | `88158b330f9b` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| max | oMLX 0.8.8, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the lower of two starts, max fans, older release | greedy, temperature 0 | 4K code | 512 | 100.9 | 81.7 to 150.8 | 5 | 2026-12-22 | `e1c4f20bad14` | [87](findings/87_muse_glimmer15_omlx_088) |
| max | oMLX 0.8.7, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans, older release | greedy, temperature 0 | 4K code | 512 | 100.4 | 67.9 to 141.8 | 5 | 2026-12-21 | `88158b330f9b` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| max | oMLX 0.8.8, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the lower of two starts, max fans | greedy, temperature 0 | 4K code | 2,048 | 89.8 | 73.7 to 124.3 | 5 | 2026-12-22 | `e1c4f20bad14` | [87](findings/87_muse_glimmer15_omlx_088) |
| max | oMLX 0.8.7, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans, older release | greedy, temperature 0 | 4K code | 2,048 | 65.2 | 53.8 to 95.8 | 5 | 2026-12-21 | `88158b330f9b` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| max | mlx-lm 0.32.2 on MLX 0.32.5, Xylolabs 6-bit pack, tier C, mlx-lm defaults, no draft model, reasoning effort xhigh, one start, max fans | greedy, temperature 0 | 4K code | 512 | 32.8 | 32.7 to 32.8 | 5 | 2026-12-21 | `5d88699a9f8a` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| median | oMLX 0.8.9, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 98.6 | 83.9 to 118.8 | 5 | 2027-01-02 | `287f16374f74` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| median | oMLX 0.8.8, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the lower of two starts, max fans, older release | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 78.4 | 65.2 to 98.6 | 5 | 2026-12-22 | `e1c4f20bad14` | [87](findings/87_muse_glimmer15_omlx_088) |
| median | oMLX 0.8.7, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans, older release | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 69.9 | 62.9 to 83.5 | 5 | 2026-12-21 | `88158b330f9b` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| median | mlx-lm 0.32.2 on MLX 0.32.5, Xylolabs 6-bit pack, tier C, mlx-lm defaults, no draft model, reasoning effort xhigh, one start, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 32.6 | 32.4 to 32.7 | 5 | 2026-12-21 | `5d88699a9f8a` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| code, own sampler | oMLX 0.8.9, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K code | 512 | 173.6 | 81.9 to 540.4 | 5 | 2027-01-02 | `287f16374f74` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| code, own sampler | oMLX 0.8.8, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the lower of two starts, max fans, older release | temperature 1.0, top-p 0.95, top-k 64 | 4K code | 512 | 85.6 | 69.0 to 147.2 | 5 | 2026-12-22 | `e1c4f20bad14` | [87](findings/87_muse_glimmer15_omlx_088) |
| code, own sampler | oMLX 0.8.7, Xylolabs 6-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans, older release | temperature 1.0, top-p 0.95, top-k 64 | 4K code | 512 | 74.4 | 60.7 to 112.1 | 5 | 2026-12-21 | `88158b330f9b` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| code, own sampler | mlx-lm 0.32.2 on MLX 0.32.5, Xylolabs 6-bit pack, tier C, mlx-lm defaults, no draft model, reasoning effort xhigh, one start, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K code | 512 | 32.4 | 32.1 to 32.4 | 5 | 2026-12-21 | `5d88699a9f8a` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |

</details>

<details>
<summary><b>Muse Glimmer 1.5 30B, 8-bit</b>, 7 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.9, Xylolabs 8-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the full-test start, five starts wrote 67.7 to 141.9 on mixed text, max fans | greedy, temperature 0 | 1K code | 2,048 | 109.8 | 102.6 to 236.6 | 5 | 2027-01-02 | `9e72f313c5ac` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| max | oMLX 0.8.9, Xylolabs 8-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the full-test start, five starts wrote 67.7 to 141.9 on mixed text, max fans | greedy, temperature 0 | 4K code | 512 | 108.7 | 71.1 to 280.8 | 5 | 2027-01-02 | `9e72f313c5ac` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| max | oMLX 0.8.9, Xylolabs 8-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the full-test start, five starts wrote 67.7 to 141.9 on mixed text, max fans | greedy, temperature 0 | 4K code | 2,048 | 74.2 | 72.0 to 127.8 | 5 | 2027-01-02 | `9e72f313c5ac` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| median | oMLX 0.8.9, Xylolabs 8-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the full-test start, five starts wrote 67.7 to 141.9 on mixed text, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 91.3 | 65.5 to 139.0 | 5 | 2027-01-02 | `9e72f313c5ac` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |
| median | oMLX 0.8.8, Xylolabs 8-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the lower of two starts, max fans, older release | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 48.1 | 47.1 to 68.3 | 5 | 2026-12-22 | `708be6d3e236` | [87](findings/87_muse_glimmer15_omlx_088) |
| median | oMLX 0.8.7, Xylolabs 8-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans, older release | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 46.1 | 36.2 to 61.8 | 5 | 2026-12-21 | `f6f09f3b8244` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| code, own sampler | oMLX 0.8.9, Xylolabs 8-bit pack, tier C, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, the full-test start, five starts wrote 67.7 to 141.9 on mixed text, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K code | 512 | 132.8 | 64.9 to 369.2 | 5 | 2027-01-02 | `9e72f313c5ac` | [95](findings/95_muse_glimmer15_8bit_omlx_089) |

</details>

<details>
<summary><b>Muse Glimmer 1.5 30B, maker's files</b>, 3 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.7, Meta's BF16 files, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans | greedy, temperature 0 | 4K code | 512 | 53.1 | 42.2 to 81.3 | 5 | 2026-12-21 | `6ae62eb30578` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| median | oMLX 0.8.7, Meta's BF16 files, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K mixed | 512 | 37.4 | 33.4 to 47.2 | 5 | 2026-12-21 | `6ae62eb30578` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |
| code, own sampler | oMLX 0.8.7, Meta's BF16 files, DFlash with Meta's assistant draft model, MTP off, INT8 prefill off, reasoning effort xhigh, reply is reasoning text, one start, max fans | temperature 1.0, top-p 0.95, top-k 64 | 4K code | 512 | 40.7 | 33.7 to 70.7 | 5 | 2026-12-21 | `6ae62eb30578` | [86](findings/86_muse_glimmer15_6bit_omlx_087) |

</details>

<details>
<summary><b>Mistral 5 Nano Preview, maker's files</b>, 4 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | mlx-serve 26.12.6, Mistral's own files, every setting at its default, MTP and prompt lookup drafting as shipped, reasoning effort low, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 512 | 104.2 | 97.4 to 113.4 | 5 | 2026-12-23 | `0377cb837e06` | [88](findings/88_mistral5_nano_mlxserve_26126) |
| median | mlx-serve 26.12.6, Mistral's own files, every setting at its default, MTP and prompt lookup drafting as shipped, reasoning effort low, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 96.6 | 91.1 to 100.6 | 5 | 2026-12-23 | `0377cb837e06` | [88](findings/88_mistral5_nano_mlxserve_26126) |
| median | mlx-serve 26.12.6, Mistral's own files, --no-pld --no-mtp, no drafting, reasoning effort low, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 55.9 | 55.6 to 55.9 | 5 | 2026-12-23 | `2301d9313951` | [88](findings/88_mistral5_nano_mlxserve_26126) |
| code, own sampler | mlx-serve 26.12.6, Mistral's own files, every setting at its default, MTP and prompt lookup drafting as shipped, reasoning effort low, reply is reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 102.4 | 95.7 to 116.1 | 5 | 2026-12-23 | `0377cb837e06` | [88](findings/88_mistral5_nano_mlxserve_26126) |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 1214, maker's files</b>, 14 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Ciru RCS 0.2.0-beta.34, unreleased build, Balanced preset, INT8 off (RCS_PREFILL_INT8=0 RCS_IDX_INT8=0), DeepSeek's encoding.py, its own drafts, thinking off, second start, max fans | greedy, temperature 0 | 4K code | 512 | 115.2 | 105.0 to 130.5 | 5 | 2026-12-17 | `c3092a8cf659` | [84](findings/84_dsv41_1214_ciru_rcs_beta34) |
| max | TensorFold main at 2f2833be, unreleased main commit, drafts at defaults (DSpark and copies), thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 105.0 | 99.9 to 126.6 | 5 | 2026-12-24 | `fdfb6797f251` | [89](findings/89_dsv41_1214_tensorfold_149_main) |
| max | TensorFold 1.4.9, drafts at defaults (DSpark and copies), thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 104.0 | 94.4 to 122.8 | 5 | 2026-12-24 | `7f87b4a63c6a` | [89](findings/89_dsv41_1214_tensorfold_149_main) |
| max | TensorFold 1.4.5, drafts at defaults (DSpark and copies), thinking off, one start, max fans, older release | greedy, temperature 0 | 4K code | 512 | 97.6 | 86.9 to 114.9 | 5 | 2026-12-18 | `3f6e60ac864d` | [85](findings/85_dsv41_1214_updates_1218) |
| max | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, one start, max fans, older release | greedy, temperature 0 | 4K code | 512 | 97.1 | 90.8 to 110.1 | 5 | 2026-12-15 | `fa7be18d8342` | [82](findings/82_dsv41_1214_four_engines) |
| median | Ciru RCS 0.2.0-beta.34, unreleased build, Balanced preset, INT8 off (RCS_PREFILL_INT8=0 RCS_IDX_INT8=0), DeepSeek's encoding.py, its own drafts, thinking off, second start, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 86.1 | 85.1 to 91.3 | 5 | 2026-12-17 | `c3092a8cf659` | [84](findings/84_dsv41_1214_ciru_rcs_beta34) |
| median | TensorFold 1.4.9, drafts at defaults (DSpark and copies), thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 81.0 | 70.4 to 82.7 | 5 | 2026-12-24 | `7f87b4a63c6a` | [89](findings/89_dsv41_1214_tensorfold_149_main) |
| median | TensorFold main at 2f2833be, unreleased main commit, drafts at defaults (DSpark and copies), thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 80.7 | 76.6 to 85.3 | 5 | 2026-12-24 | `fdfb6797f251` | [89](findings/89_dsv41_1214_tensorfold_149_main) |
| median | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 75.3 | 69.6 to 78.7 | 5 | 2026-12-15 | `fa7be18d8342` | [82](findings/82_dsv41_1214_four_engines) |
| median | TensorFold 1.4.5, drafts at defaults (DSpark and copies), thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 71.5 | 67.6 to 77.8 | 5 | 2026-12-18 | `3f6e60ac864d` | [85](findings/85_dsv41_1214_updates_1218) |
| code, own sampler | TensorFold 1.4.9, drafts at defaults (DSpark and copies), thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 99.1 | 86.5 to 118.0 | 5 | 2026-12-24 | `7f87b4a63c6a` | [89](findings/89_dsv41_1214_tensorfold_149_main) |
| code, own sampler | Ciru RCS 0.2.0-beta.34, unreleased build, Balanced preset, INT8 off (RCS_PREFILL_INT8=0 RCS_IDX_INT8=0), DeepSeek's encoding.py, its own drafts, thinking off, second start, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 97.6 | 93.1 to 116.8 | 5 | 2026-12-17 | `c3092a8cf659` | [84](findings/84_dsv41_1214_ciru_rcs_beta34) |
| code, own sampler | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 90.2 | 77.3 to 104.5 | 5 | 2026-12-15 | `fa7be18d8342` | [82](findings/82_dsv41_1214_four_engines) |
| code, own sampler | TensorFold 1.4.5, drafts at defaults (DSpark and copies), thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 88.9 | 80.3 to 115.4 | 5 | 2026-12-18 | `3f6e60ac864d` | [85](findings/85_dsv41_1214_updates_1218) |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 1214, SiOQ L0</b>, 12 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | gilby TensorFold sioq-v093 branch at 2f5b8c1e (SiOQ v0.9.6), unreleased branch, the pack card's flags, DSpark drafts, thinking off, one start, max fans, older release | greedy, temperature 0 | 4K code | 512 | 106.9 | 103.0 to 136.3 | 5 | 2026-12-16 | `6b2dd8f003f9` | [83](findings/83_dsv41_1214_sioq_096) |
| max | gilby TensorFold fork, SiOQ v0.9.8 at e0987c7d, a tag on a fork, the pack card's flags, DSpark drafts, streaming pacer at its default, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 105.9 | 102.9 to 142.6 | 5 | 2026-12-22 | `dea7abfb4f02` | [90](findings/90_dsv41_1214_sioq_098) |
| max | gilby TensorFold sioq-v093 branch at 5747778c, unreleased branch, the pack card's flags, DSpark drafts, streaming pacer at its default, thinking off, one start, max fans, older release | greedy, temperature 0 | 4K code | 512 | 103.8 | 100.5 to 135.6 | 5 | 2026-12-18 | `0dd2f036094b` | [85](findings/85_dsv41_1214_updates_1218) |
| max | gilby TensorFold sioq-v093 branch at 651f0b37, the pack card's flags, DSpark drafts, thinking off, one start, max fans, older release | greedy, temperature 0 | 4K code | 512 | 100.5 | 92.6 to 128.1 | 5 | 2026-12-15 | `35bba99bdb12` | [82](findings/82_dsv41_1214_four_engines) |
| median | gilby TensorFold sioq-v093 branch at 5747778c, unreleased branch, the pack card's flags, DSpark drafts, streaming pacer at its default, thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 84.6 | 82.7 to 91.3 | 5 | 2026-12-18 | `0dd2f036094b` | [85](findings/85_dsv41_1214_updates_1218) |
| median | gilby TensorFold sioq-v093 branch at 2f5b8c1e (SiOQ v0.9.6), unreleased branch, the pack card's flags, DSpark drafts, thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 81.3 | 73.5 to 85.2 | 5 | 2026-12-16 | `6b2dd8f003f9` | [83](findings/83_dsv41_1214_sioq_096) |
| median | gilby TensorFold fork, SiOQ v0.9.8 at e0987c7d, a tag on a fork, the pack card's flags, DSpark drafts, streaming pacer at its default, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 81.2 | 70.9 to 83.5 | 5 | 2026-12-22 | `dea7abfb4f02` | [90](findings/90_dsv41_1214_sioq_098) |
| median | gilby TensorFold sioq-v093 branch at 651f0b37, the pack card's flags, DSpark drafts, thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 75.4 | 70.5 to 80.5 | 5 | 2026-12-15 | `35bba99bdb12` | [82](findings/82_dsv41_1214_four_engines) |
| code, own sampler | gilby TensorFold sioq-v093 branch at 5747778c, unreleased branch, the pack card's flags, DSpark drafts, streaming pacer at its default, thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 110.7 | 97.1 to 122.8 | 5 | 2026-12-18 | `0dd2f036094b` | [85](findings/85_dsv41_1214_updates_1218) |
| code, own sampler | gilby TensorFold fork, SiOQ v0.9.8 at e0987c7d, a tag on a fork, the pack card's flags, DSpark drafts, streaming pacer at its default, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 103.4 | 99.4 to 123.4 | 5 | 2026-12-22 | `dea7abfb4f02` | [90](findings/90_dsv41_1214_sioq_098) |
| code, own sampler | gilby TensorFold sioq-v093 branch at 2f5b8c1e (SiOQ v0.9.6), unreleased branch, the pack card's flags, DSpark drafts, thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 102.0 | 87.0 to 133.0 | 5 | 2026-12-16 | `6b2dd8f003f9` | [83](findings/83_dsv41_1214_sioq_096) |
| code, own sampler | gilby TensorFold sioq-v093 branch at 651f0b37, the pack card's flags, DSpark drafts, thinking off, one start, max fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 93.9 | 87.2 to 130.8 | 5 | 2026-12-15 | `35bba99bdb12` | [82](findings/82_dsv41_1214_four_engines) |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 1214, Lossless</b>, 6 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | botdevhq/mlx-serve fork v26.12.4-botdev.4, a fork, the pack card's --prefill-chunk 8192 --dspark, output layer kept as shipped (MLX_SERVE_DSV41_HEAD8=0), KV quant off, drafts at defaults, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 99.5 | 83.1 to 111.3 | 5 | 2026-12-18 | `9a74a6123fed` | [85](findings/85_dsv41_1214_updates_1218) |
| max | mlx-serve 26.12.4, output layer kept as shipped (MLX_SERVE_DSV41_HEAD8=0), drafts at defaults, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 89.9 | 88.2 to 109.8 | 5 | 2026-12-15 | `3a2abf08322b` | [82](findings/82_dsv41_1214_four_engines) |
| median | botdevhq/mlx-serve fork v26.12.4-botdev.4, a fork, the pack card's --prefill-chunk 8192 --dspark, output layer kept as shipped (MLX_SERVE_DSV41_HEAD8=0), KV quant off, drafts at defaults, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 64.0 | 58.2 to 73.9 | 5 | 2026-12-18 | `9a74a6123fed` | [85](findings/85_dsv41_1214_updates_1218) |
| median | mlx-serve 26.12.4, output layer kept as shipped (MLX_SERVE_DSV41_HEAD8=0), drafts at defaults, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 63.4 | 60.3 to 63.5 | 5 | 2026-12-15 | `3a2abf08322b` | [82](findings/82_dsv41_1214_four_engines) |
| code, own sampler | botdevhq/mlx-serve fork v26.12.4-botdev.4, a fork, the pack card's --prefill-chunk 8192 --dspark, output layer kept as shipped (MLX_SERVE_DSV41_HEAD8=0), KV quant off, drafts at defaults, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 85.8 | 77.0 to 99.1 | 5 | 2026-12-18 | `9a74a6123fed` | [85](findings/85_dsv41_1214_updates_1218) |
| code, own sampler | mlx-serve 26.12.4, output layer kept as shipped (MLX_SERVE_DSV41_HEAD8=0), drafts at defaults, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 73.0 | 68.7 to 96.5 | 5 | 2026-12-15 | `3a2abf08322b` | [82](findings/82_dsv41_1214_four_engines) |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 1214, oQ4e-ngram-mtp</b>, 3 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, A8 prefill and fp16 off, lookup tables on the SSD, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 69.0 | 67.5 to 84.8 | 5 | 2026-12-15 | `7d1a6025674e` | [82](findings/82_dsv41_1214_four_engines) |
| median | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, A8 prefill and fp16 off, lookup tables on the SSD, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 61.6 | 59.1 to 65.4 | 5 | 2026-12-15 | `7d1a6025674e` | [82](findings/82_dsv41_1214_four_engines) |
| code, own sampler | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, A8 prefill and fp16 off, lookup tables on the SSD, thinking off, one start, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 71.7 | 63.7 to 80.1 | 5 | 2026-12-15 | `7d1a6025674e` | [82](findings/82_dsv41_1214_four_engines) |

</details>

<details>
<summary><b>GLM-5.3 Flash, 4-bit</b>, 51 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 106.5 | 102.3 to 116.3 | 5 | 2026-12-10 | `3758e0412a99` | [59](findings/59_tensorfold_142_refresh) |
| max | TensorFold 1.3.4, DFlash2 draft model (incoai), thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 104.7 | 100.5 to 111.8 | 5 | 2026-11-23 | `2820399df996` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.4, DFlash2 draft model (incoai), thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 104.2 | 101.8 to 112.3 | 5 | 2026-11-23 | `2820399df996` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.8, DFlash2 draft model (incoai), thinking off, same-day start b, max fans, older release | greedy, temperature 0 | 1K code | 2,048 | 104.2 | 98.5 to 112.9 | 5 | 2026-12-03 | `2cf642c4040f` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 104.2 | 96.6 to 111.5 | 5 | 2026-12-10 | `3758e0412a99` | [59](findings/59_tensorfold_142_refresh) |
| max | TensorFold 1.3.3, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 102.8 | 97.3 to 107.2 | 5 | 2026-11-22 | `3a880091476a` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.4, MTP drafts, thinking off, stock fans | greedy, temperature 0 | 1K code | 2,048 | 102.5 | 97.9 to 104.8 | 5 | 2026-11-23 | `5d827a9f83a1` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.5, DFlash2 draft model (incoai), thinking off, same-night start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 102.3 | 97.0 to 108.5 | 5 | 2026-11-26 | `f3a0f5cee6a0` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.3, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 102.1 | 97.7 to 105.0 | 5 | 2026-11-22 | `3a880091476a` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 102.0 | 95.2 to 108.5 | 5 | 2026-11-21 | `33ba6147e087` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.3.3, DFlash2 draft model (incoai), thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 101.6 | 97.8 to 107.8 | 5 | 2026-11-22 | `1e3c46e52f5f` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 101.4 | 99.6 to 104.4 | 5 | 2026-11-21 | `33ba6147e087` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.3.3, DFlash2 draft model (incoai), thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 101.4 | 100.6 to 108.7 | 5 | 2026-11-22 | `1e3c46e52f5f` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.8, DFlash2 draft model (incoai), thinking off, same-day start b, max fans, older release | greedy, temperature 0 | 4K code | 2,048 | 100.6 | 91.1 to 108.2 | 5 | 2026-12-03 | `2cf642c4040f` | [53](findings/53_tensorfold_138_refresh) |
| max | TensorFold 1.3.7, DFlash2 draft model (incoai), thinking off, same-day start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 99.7 | 92.9 to 102.9 | 5 | 2026-11-30 | `5e2f924abfad` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.4, MTP drafts, thinking off, stock fans | greedy, temperature 0 | 4K code | 2,048 | 99.5 | 94.7 to 105.7 | 5 | 2026-11-23 | `5d827a9f83a1` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.7, DFlash2 draft model (incoai), thinking off, same-day start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 97.2 | 93.5 to 112.3 | 5 | 2026-11-30 | `5e2f924abfad` | [48](findings/48_tensorfold_137_refresh) |
| max | TensorFold 1.3.5, DFlash2 draft model (incoai), thinking off, same-night start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 96.5 | 89.1 to 100.3 | 5 | 2026-11-26 | `f3a0f5cee6a0` | [42](findings/42_tensorfold_135_refresh) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 89.4 | 85.3 to 100.9 | 5 | 2026-12-12 | `1659698636e6` | [64](findings/64_glm53_flash_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 89.1 | 79.8 to 97.0 | 5 | 2026-12-12 | `1659698636e6` | [64](findings/64_glm53_flash_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 85.3 | 78.7 to 88.9 | 5 | 2026-12-12 | `1659698636e6` | [64](findings/64_glm53_flash_omlx_085) |
| max | oMLX 0.8.1 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 85.1 | 79.6 to 87.0 | 5 | 2026-11-21 | `4f9da10c3691` | [15](findings/15_glm53_flash_two_builds) |
| max | oMLX 0.8.1 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 82.3 | 79.4 to 99.7 | 5 | 2026-11-21 | `4f9da10c3691` | [15](findings/15_glm53_flash_two_builds) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 78.9 | 75.9 to 87.6 | 5 | 2026-12-12 | `1659698636e6` | [64](findings/64_glm53_flash_omlx_085) |
| max | TensorFold 1.3.2, no drafts, thinking off, stock fans | greedy, temperature 0 | 1K code | 512 | 73.4 | 72.4 to 73.6 | 5 | 2026-11-21 | `3b571bd4b948` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.3.2, no drafts, thinking off, stock fans | greedy, temperature 0 | 4K code | 512 | 73.1 | 73.0 to 73.2 | 5 | 2026-11-21 | `3b571bd4b948` | [15](findings/15_glm53_flash_two_builds) |
| max | oMLX 0.8.1 with its kernels, MTP off, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 512 | 72.5 | 71.3 to 72.7 | 5 | 2026-11-21 | `5727fcf18ffb` | [15](findings/15_glm53_flash_two_builds) |
| max | oMLX 0.8.1 with its kernels, MTP off, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 512 | 68.9 | 68.8 to 69.0 | 5 | 2026-11-21 | `5727fcf18ffb` | [15](findings/15_glm53_flash_two_builds) |
| counting toy | TensorFold 1.3.4, MTP drafts, thinking off, stock fans | greedy, temperature 0 | 4K code | 512 | 114.7 | 101.7 to 117.1 | 5 | 2026-11-23 | `5d827a9f83a1` | [27](findings/27_tensorfold_134_refresh) |
| counting toy | TensorFold 1.3.3, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 113.6 | 102.5 to 121.9 | 5 | 2026-11-22 | `3a880091476a` | [19](findings/19_tensorfold_133_refresh) |
| counting toy | TensorFold 1.3.2, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 111.1 | 105.5 to 116.1 | 5 | 2026-11-21 | `33ba6147e087` | [15](findings/15_glm53_flash_two_builds) |
| counting toy | TensorFold 1.3.4, MTP drafts, thinking off, stock fans | greedy, temperature 0 | 1K code | 512 | 106.8 | 96.9 to 110.2 | 5 | 2026-11-23 | `5d827a9f83a1` | [27](findings/27_tensorfold_134_refresh) |
| counting toy | TensorFold 1.3.2, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 105.6 | 98.0 to 107.6 | 5 | 2026-11-21 | `33ba6147e087` | [15](findings/15_glm53_flash_two_builds) |
| counting toy | TensorFold 1.3.3, MTP drafts, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 102.3 | 99.4 to 111.0 | 5 | 2026-11-22 | `3a880091476a` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.4, DFlash2 draft model (incoai), thinking off, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 85.9 | 83.9 to 86.2 | 5 | 2026-11-23 | `2820399df996` | [27](findings/27_tensorfold_134_refresh) |
| median | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 84.7 | 79.4 to 86.8 | 5 | 2026-12-10 | `3758e0412a99` | [59](findings/59_tensorfold_142_refresh) |
| median | TensorFold 1.3.3, DFlash2 draft model (incoai), thinking off, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 84.2 | 83.6 to 85.4 | 5 | 2026-11-22 | `1e3c46e52f5f` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.5, DFlash2 draft model (incoai), thinking off, same-night start b, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 83.2 | 72.9 to 91.6 | 5 | 2026-11-26 | `f3a0f5cee6a0` | [42](findings/42_tensorfold_135_refresh) |
| median | TensorFold 1.3.7, DFlash2 draft model (incoai), thinking off, same-day start b, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 82.1 | 81.9 to 88.8 | 5 | 2026-11-30 | `5e2f924abfad` | [48](findings/48_tensorfold_137_refresh) |
| median | TensorFold 1.3.8, DFlash2 draft model (incoai), thinking off, same-day start b, max fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 81.9 | 72.2 to 85.4 | 5 | 2026-12-03 | `2cf642c4040f` | [53](findings/53_tensorfold_138_refresh) |
| median | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 81.7 | 77.0 to 87.4 | 5 | 2026-12-12 | `1659698636e6` | [64](findings/64_glm53_flash_omlx_085) |
| median | TensorFold 1.3.2, MTP drafts, thinking off, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 80.9 | 79.2 to 85.4 | 5 | 2026-11-21 | `33ba6147e087` | [15](findings/15_glm53_flash_two_builds) |
| median | TensorFold 1.3.3, MTP drafts, thinking off, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 79.8 | 72.6 to 89.0 | 5 | 2026-11-22 | `3a880091476a` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.4, MTP drafts, thinking off, stock fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 78.5 | 70.8 to 86.4 | 5 | 2026-11-23 | `5d827a9f83a1` | [27](findings/27_tensorfold_134_refresh) |
| median | oMLX 0.8.1 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 76.8 | 68.9 to 78.3 | 5 | 2026-11-21 | `4f9da10c3691` | [15](findings/15_glm53_flash_two_builds) |
| code, own sampler | TensorFold 1.3.5, DFlash2 draft model (incoai), thinking off, same-night start b, stock fans, older release | temperature 1.0, top-p 0.95 | 4K code | 512 | 93.7 | 87.0 to 98.4 | 5 | 2026-11-26 | `f3a0f5cee6a0` | [42](findings/42_tensorfold_135_refresh) |
| code, own sampler | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 93.7 | 87.7 to 98.4 | 5 | 2026-12-10 | `3758e0412a99` | [59](findings/59_tensorfold_142_refresh) |
| code, own sampler | TensorFold 1.3.7, DFlash2 draft model (incoai), thinking off, same-day start b, stock fans, older release | temperature 1.0, top-p 0.95 | 4K code | 512 | 90.9 | 90.2 to 98.4 | 5 | 2026-11-30 | `5e2f924abfad` | [48](findings/48_tensorfold_137_refresh) |
| code, own sampler | TensorFold 1.3.8, DFlash2 draft model (incoai), thinking off, same-day start b, max fans, older release | temperature 1.0, top-p 0.95 | 4K code | 512 | 89.0 | 84.5 to 93.4 | 5 | 2026-12-03 | `2cf642c4040f` | [53](findings/53_tensorfold_138_refresh) |
| code, own sampler | TensorFold 1.3.4, DFlash2 draft model (incoai), thinking off, stock fans, older release | temperature 1.0, top-p 0.95 | 4K code | 512 | 87.6 | 84.7 to 98.7 | 5 | 2026-11-25 | `df9d5aad61a8` | [40](findings/40_code_column) |
| code, own sampler | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 81.0 | 79.7 to 87.9 | 5 | 2026-12-12 | `1659698636e6` | [64](findings/64_glm53_flash_omlx_085) |

</details>

<details>
<summary><b>GLM-5.3 Flash, oQ4e</b>, 51 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 88.1 | 74.7 to 93.4 | 5 | 2026-12-12 | `1e9a5a0881f3` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 85.0 | 79.2 to 98.6 | 5 | 2026-12-12 | `1e9a5a0881f3` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | TensorFold 1.3.4, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 84.9 | 75.7 to 99.6 | 5 | 2026-11-23 | `785a47562751` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.3, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 84.8 | 80.4 to 85.9 | 5 | 2026-11-22 | `0d05d0d3d24c` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 82.9 | 77.1 to 89.2 | 5 | 2026-11-21 | `787aea383796` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 82.7 | 78.0 to 92.4 | 5 | 2026-12-12 | `1e9a5a0881f3` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | TensorFold 1.4.2, MTP drafts, thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 81.9 | 77.8 to 98.0 | 5 | 2026-12-12 | `bfdbf6842585` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 81.3 | 79.9 to 83.8 | 5 | 2026-12-12 | `c0a84399a0f1` | [65](findings/65_glm53_flash_oq4e_omlx_085) |
| max | TensorFold 1.3.3, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 81.2 | 76.6 to 83.6 | 5 | 2026-11-22 | `0d05d0d3d24c` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 80.7 | 74.5 to 84.5 | 5 | 2026-11-21 | `787aea383796` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.4.2, MTP drafts, thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 80.3 | 76.9 to 89.1 | 5 | 2026-12-12 | `bfdbf6842585` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | oMLX 0.8.0 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 80.2 | 68.4 to 87.6 | 5 | 2026-11-21 | `8f12a00bcc4f` | [9](findings/09_omlx_080_four_models) |
| max | TensorFold 1.4.2, MTP drafts, thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 79.1 | 71.0 to 80.1 | 5 | 2026-12-12 | `bfdbf6842585` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 79.0 | 74.4 to 84.1 | 5 | 2026-12-12 | `1e9a5a0881f3` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | oMLX 0.8.1 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 78.7 | 73.7 to 86.2 | 5 | 2026-11-21 | `421e19a82f36` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.3.4, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 78.3 | 77.3 to 85.3 | 5 | 2026-11-23 | `785a47562751` | [27](findings/27_tensorfold_134_refresh) |
| max | oMLX 0.8.3 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 77.4 | 71.2 to 82.5 | 5 | 2026-11-23 | `42c428b2af1f` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 76.4 | 70.7 to 81.3 | 5 | 2026-12-12 | `c0a84399a0f1` | [65](findings/65_glm53_flash_oq4e_omlx_085) |
| max | TensorFold 1.4.2, MTP drafts, thinking off, a build made for another engine, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 76.2 | 71.0 to 79.9 | 5 | 2026-12-12 | `bfdbf6842585` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| max | oMLX 0.8.2 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 76.0 | 72.9 to 78.8 | 5 | 2026-11-21 | `34ae658e42ba` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.0 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 74.7 | 68.9 to 81.3 | 5 | 2026-11-21 | `8f12a00bcc4f` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.2 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 73.9 | 69.3 to 81.1 | 5 | 2026-11-21 | `34ae658e42ba` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.3 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 73.6 | 66.3 to 77.4 | 5 | 2026-11-23 | `42c428b2af1f` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 73.5 | 70.7 to 82.6 | 5 | 2026-12-12 | `c0a84399a0f1` | [65](findings/65_glm53_flash_oq4e_omlx_085) |
| max | oMLX 0.8.1 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 73.4 | 66.6 to 77.3 | 5 | 2026-11-21 | `421e19a82f36` | [15](findings/15_glm53_flash_two_builds) |
| max | oMLX 0.8.0 with its kernels, MTP on, fixed depth 4, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 71.7 | 66.4 to 80.9 | 5 | 2026-11-21 | `605e0068ff28` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 70.5 | 66.4 to 79.1 | 5 | 2026-12-12 | `c0a84399a0f1` | [65](findings/65_glm53_flash_oq4e_omlx_085) |
| max | oMLX 0.8.0 with its kernels, MTP on, fixed depth 4, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 68.9 | 62.1 to 74.9 | 5 | 2026-11-21 | `605e0068ff28` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.1 with its kernels, MTP off, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 512 | 51.7 | 51.0 to 51.8 | 5 | 2026-11-21 | `9ab8740acc17` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.3.2, no drafts, thinking off, a build made for another engine, stock fans | greedy, temperature 0 | 1K code | 512 | 50.9 | 50.5 to 51.0 | 5 | 2026-11-21 | `06d0073eb3e8` | [15](findings/15_glm53_flash_two_builds) |
| max | TensorFold 1.3.2, no drafts, thinking off, a build made for another engine, stock fans | greedy, temperature 0 | 4K code | 512 | 50.9 | 50.9 to 50.9 | 5 | 2026-11-21 | `06d0073eb3e8` | [15](findings/15_glm53_flash_two_builds) |
| max | oMLX 0.8.1 with its kernels, MTP off, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 512 | 49.3 | 49.3 to 49.4 | 5 | 2026-11-21 | `9ab8740acc17` | [15](findings/15_glm53_flash_two_builds) |
| counting toy | TensorFold 1.3.3, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 96.7 | 86.8 to 97.9 | 5 | 2026-11-22 | `0d05d0d3d24c` | [19](findings/19_tensorfold_133_refresh) |
| counting toy | TensorFold 1.3.2, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 96.3 | 86.7 to 99.5 | 5 | 2026-11-21 | `787aea383796` | [15](findings/15_glm53_flash_two_builds) |
| counting toy | TensorFold 1.3.2, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 95.2 | 83.1 to 96.5 | 5 | 2026-11-21 | `787aea383796` | [15](findings/15_glm53_flash_two_builds) |
| counting toy | TensorFold 1.3.4, MTP drafts, thinking off, a build made for another engine, stock fans | greedy, temperature 0 | 4K code | 512 | 94.9 | 85.9 to 101.5 | 5 | 2026-11-23 | `785a47562751` | [27](findings/27_tensorfold_134_refresh) |
| counting toy | TensorFold 1.3.3, MTP drafts, thinking off, a build made for another engine, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 94.4 | 87.7 to 95.9 | 5 | 2026-11-22 | `0d05d0d3d24c` | [19](findings/19_tensorfold_133_refresh) |
| counting toy | TensorFold 1.3.4, MTP drafts, thinking off, a build made for another engine, stock fans | greedy, temperature 0 | 1K code | 512 | 91.3 | 81.5 to 97.6 | 5 | 2026-11-23 | `785a47562751` | [27](findings/27_tensorfold_134_refresh) |
| median | oMLX 0.8.2 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 70.9 | 64.9 to 73.7 | 5 | 2026-11-21 | `34ae658e42ba` | [16](findings/16_omlx_082_refresh) |
| median | oMLX 0.8.3 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 70.1 | 69.6 to 73.4 | 5 | 2026-11-23 | `42c428b2af1f` | [26](findings/26_omlx_083_refresh) |
| median | oMLX 0.8.1 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 69.7 | 66.9 to 73.3 | 5 | 2026-11-21 | `421e19a82f36` | [15](findings/15_glm53_flash_two_builds) |
| median | oMLX 0.7.3 with its kernels, MTP on, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 68.8 | 61.0 to 76.1 | 5 | 2026-11-17 | `8453ec3a372d` | [2](findings/02_ten_models_4k_to_1m) |
| median | oMLX 0.8.0 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 67.8 | 63.2 to 72.2 | 5 | 2026-11-21 | `8f12a00bcc4f` | [9](findings/09_omlx_080_four_models) |
| median | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 67.7 | 66.3 to 87.9 | 5 | 2026-12-12 | `c0a84399a0f1` | [65](findings/65_glm53_flash_oq4e_omlx_085) |
| median | TensorFold 1.3.2, MTP drafts, thinking off, a build made for another engine, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 67.5 | 64.3 to 70.0 | 5 | 2026-11-21 | `787aea383796` | [15](findings/15_glm53_flash_two_builds) |
| median | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, a build made for another engine, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 66.8 | 65.8 to 67.7 | 5 | 2026-12-12 | `1e9a5a0881f3` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| median | TensorFold 1.3.4, MTP drafts, thinking off, a build made for another engine, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 65.9 | 63.2 to 66.3 | 5 | 2026-11-23 | `785a47562751` | [27](findings/27_tensorfold_134_refresh) |
| median | TensorFold 1.3.3, MTP drafts, thinking off, a build made for another engine, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 64.9 | 64.2 to 69.7 | 5 | 2026-11-22 | `0d05d0d3d24c` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.4.2, MTP drafts, thinking off, a build made for another engine, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 63.5 | 62.0 to 68.8 | 5 | 2026-12-12 | `bfdbf6842585` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| code, own sampler | TensorFold 1.4.2, DFlash2 draft model (incoai), thinking off, a build made for another engine, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 70.4 | 62.8 to 89.4 | 5 | 2026-12-12 | `1e9a5a0881f3` | [66](findings/66_glm53_flash_oq4e_tensorfold_142) |
| code, own sampler | oMLX 0.8.5 with its kernels, MTP on, default depth, reply is reasoning text, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 68.4 | 65.8 to 77.7 | 5 | 2026-12-12 | `c0a84399a0f1` | [65](findings/65_glm53_flash_oq4e_omlx_085) |

</details>

<details>
<summary><b>GLM-5.3 Flash, EXLR8 bit429</b>, 5 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | Tessera 0.7.6, Kindling AI's recipe, profile bit429, DFlash2 drafts, reasoning effort low, one start, max fans | greedy, temperature 0 | 4K code | 2,048 | 83.9 | 76.7 to 89.9 | 5 | 2026-12-14 | `706843deefc6` | [75](findings/75_tessera_glm53_flash_exlr8) |
| max | Tessera 0.7.6, Kindling AI's recipe, profile bit429, DFlash2 drafts, reasoning effort low, one start, max fans | greedy, temperature 0 | 1K code | 2,048 | 82.7 | 79.0 to 94.7 | 5 | 2026-12-14 | `706843deefc6` | [75](findings/75_tessera_glm53_flash_exlr8) |
| max | Tessera 0.7.6, Kindling AI's recipe, profile bit429, DFlash2 drafts, reasoning effort low, one start, max fans | greedy, temperature 0 | 4K code | 512 | 67.2 | 64.6 to 86.8 | 5 | 2026-12-14 | `706843deefc6` | [75](findings/75_tessera_glm53_flash_exlr8) |
| median | Tessera 0.7.6, Kindling AI's recipe, profile bit429, DFlash2 drafts, reasoning effort low, one start, max fans | temperature 0.8, top-p 0.95, top-k 40 | 4K mixed | 512 | 53.4 | 50.9 to 59.5 | 5 | 2026-12-14 | `706843deefc6` | [75](findings/75_tessera_glm53_flash_exlr8) |
| code, own sampler | Tessera 0.7.6, Kindling AI's recipe, profile bit429, DFlash2 drafts, reasoning effort low, one start, max fans | temperature 0.8, top-p 0.95, top-k 40 | 4K code | 512 | 70.4 | 68.6 to 84.9 | 5 | 2026-12-14 | `706843deefc6` | [75](findings/75_tessera_glm53_flash_exlr8) |

</details>

<details>
<summary><b>GLM-5.3 Flash, 6-bit</b>, 1 setup</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| median | oMLX 0.7.3 with its kernels, MTP on, stock fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 57.8 | 55.6 to 69.0 | 5 | 2026-11-17 | `2b64d54e7e5c` | [2](findings/02_ten_models_4k_to_1m) |

</details>

<details>
<summary><b>GLM-5.3 Flash, oQ8</b>, 10 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | mlx-serve 26.12.4, DFlash2 draft model (incoai), reasoning effort low, one start, max fans | greedy, temperature 0 | 1K code | 2,048 | 61.7 | 56.6 to 70.2 | 5 | 2026-12-14 | `41622d5ba573` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| max | mlx-serve 26.12.4, the engine's defaults, MTP drafts, reasoning effort low, one start, max fans | greedy, temperature 0 | 1K code | 2,048 | 60.2 | 56.3 to 62.7 | 5 | 2026-12-14 | `94fb81db29ba` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| max | mlx-serve 26.12.4, the engine's defaults, MTP drafts, reasoning effort low, one start, max fans | greedy, temperature 0 | 4K code | 2,048 | 57.1 | 55.3 to 59.5 | 5 | 2026-12-14 | `94fb81db29ba` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| max | mlx-serve 26.12.4, DFlash2 draft model (incoai), reasoning effort low, one start, max fans | greedy, temperature 0 | 4K code | 512 | 56.9 | 47.0 to 64.2 | 5 | 2026-12-14 | `41622d5ba573` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| max | mlx-serve 26.12.4, DFlash2 draft model (incoai), reasoning effort low, one start, max fans | greedy, temperature 0 | 4K code | 2,048 | 55.7 | 52.0 to 67.9 | 5 | 2026-12-14 | `41622d5ba573` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| max | mlx-serve 26.12.4, the engine's defaults, MTP drafts, reasoning effort low, one start, max fans | greedy, temperature 0 | 4K code | 512 | 53.0 | 51.9 to 57.3 | 5 | 2026-12-14 | `94fb81db29ba` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| median | mlx-serve 26.12.4, the engine's defaults, MTP drafts, reasoning effort low, one start, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 45.1 | 43.7 to 47.4 | 5 | 2026-12-14 | `94fb81db29ba` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| median | mlx-serve 26.12.4, DFlash2 draft model (incoai), reasoning effort low, one start, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 43.4 | 41.7 to 46.7 | 5 | 2026-12-14 | `41622d5ba573` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| code, own sampler | mlx-serve 26.12.4, DFlash2 draft model (incoai), reasoning effort low, one start, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 58.4 | 41.6 to 66.0 | 5 | 2026-12-14 | `41622d5ba573` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |
| code, own sampler | mlx-serve 26.12.4, the engine's defaults, MTP drafts, reasoning effort low, one start, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 54.2 | 51.0 to 59.1 | 5 | 2026-12-14 | `94fb81db29ba` | [76](findings/76_glm53_flash_oq8_mlxserve_26124) |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 1017, oQ4e-mtp</b>, 17 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.0 with its kernels, MTP drafts on, fixed depth 5, stock fans | greedy, temperature 0 | 4K code | 2,048 | 86.2 | 73.8 to 86.8 | 5 | 2026-11-20 | `c15a39cf630a` | [5](findings/05_dsv41_omlx_080_max_push) |
| max | oMLX 0.8.0 with its kernels, MTP drafts on, fixed depth 5, stock fans | greedy, temperature 0 | 1K code | 2,048 | 84.4 | 78.2 to 85.5 | 5 | 2026-11-20 | `c15a39cf630a` | [5](findings/05_dsv41_omlx_080_max_push) |
| max | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 84.0 | 80.0 to 86.1 | 5 | 2026-12-13 | `9890b8a3a521` | [69](findings/69_dsv41_oq4e_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 82.6 | 78.8 to 89.3 | 5 | 2026-12-13 | `9890b8a3a521` | [69](findings/69_dsv41_oq4e_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 79.1 | 70.3 to 81.3 | 5 | 2026-12-13 | `9890b8a3a521` | [69](findings/69_dsv41_oq4e_omlx_085) |
| max | oMLX 0.8.0 with its kernels, MTP drafts on, default depth, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 77.2 | 72.5 to 78.7 | 5 | 2026-11-20 | `7ece67645192` | [5](findings/05_dsv41_omlx_080_max_push) |
| max | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 75.6 | 70.4 to 82.3 | 5 | 2026-12-13 | `9890b8a3a521` | [69](findings/69_dsv41_oq4e_omlx_085) |
| max | oMLX 0.8.0 with its kernels, MTP drafts on, default depth, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 71.2 | 65.7 to 73.1 | 5 | 2026-11-20 | `800dd0f8839c` | [3](findings/03_dsv41_omlx_080) |
| max | oMLX 0.8.0 with its kernels, MTP drafts on, default depth, stock fans, older release | greedy, temperature 0 | 1K code | 128 | 58.2 | 52.4 to 60.1 | 5 | 2026-11-20 | `800dd0f8839c` | [3](findings/03_dsv41_omlx_080) |
| counting toy | oMLX 0.8.0 with its kernels, MTP drafts on, fixed depth 5, stock fans | greedy, temperature 0 | 4K code | 512 | 114.0 | 113.7 to 114.3 | 5 | 2026-11-20 | `b1703d1d52b6` | [5](findings/05_dsv41_omlx_080_max_push) |
| counting toy | oMLX 0.8.0 with its kernels, MTP drafts on, fixed depth 5, stock fans | greedy, temperature 0 | 1K code | 512 | 113.0 | 111.9 to 114.0 | 5 | 2026-11-20 | `b1703d1d52b6` | [5](findings/05_dsv41_omlx_080_max_push) |
| counting toy | oMLX 0.8.0 with its kernels, MTP drafts on, default depth, stock fans | greedy, temperature 0 | 4K code | 512 | 90.6 | 90.4 to 90.8 | 5 | 2026-11-20 | `526b05fc2a44` | [5](findings/05_dsv41_omlx_080_max_push) |
| median | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, thinking off, same-day start b, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 62.3 | 59.3 to 64.2 | 5 | 2026-12-13 | `9890b8a3a521` | [69](findings/69_dsv41_oq4e_omlx_085) |
| median | oMLX 0.8.0 with its kernels, MTP drafts on, default depth, second start, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 57.9 | 53.3 to 59.8 | 5 | 2026-11-20 | `cfff183a181f` | [5](findings/05_dsv41_omlx_080_max_push) |
| median | oMLX 0.8.0 with its kernels, MTP drafts on, default depth, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 56.5 | 55.1 to 58.5 | 5 | 2026-11-20 | `800dd0f8839c` | [3](findings/03_dsv41_omlx_080) |
| median | oMLX 0.8.0 with its kernels, MTP drafts on, fixed depth 5, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 50.5 | 48.1 to 57.3 | 5 | 2026-11-20 | `c15a39cf630a` | [5](findings/05_dsv41_omlx_080_max_push) |
| code, own sampler | oMLX 0.8.5 with its kernels, MTP drafts on, default depth, thinking off, same-day start b, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 69.2 | 13.9 to 75.0 | 5 | 2026-12-13 | `9890b8a3a521` | [69](findings/69_dsv41_oq4e_omlx_085) |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 1017, maker's files</b>, 26 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 108.6 | 95.1 to 113.7 | 5 | 2026-12-12 | `8c19d2dc7672` | [62](findings/62_dsv41_tensorfold_142) |
| max | TensorFold 1.3.3, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 108.0 | 93.6 to 110.4 | 5 | 2026-11-22 | `d690d6b1059b` | [18](findings/18_dsv41_tensorfold_133) |
| max | TensorFold 1.3.4, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 105.7 | 93.7 to 108.4 | 5 | 2026-11-23 | `33d0baeed473` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 103.7 | 101.0 to 106.9 | 5 | 2026-12-12 | `8c19d2dc7672` | [62](findings/62_dsv41_tensorfold_142) |
| max | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 101.9 | 97.2 to 108.4 | 5 | 2026-12-12 | `8c19d2dc7672` | [62](findings/62_dsv41_tensorfold_142) |
| max | TensorFold 1.3.3, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 101.0 | 81.9 to 102.9 | 5 | 2026-11-22 | `d690d6b1059b` | [18](findings/18_dsv41_tensorfold_133) |
| max | TensorFold 1.3.3, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 100.4 | 99.5 to 101.3 | 5 | 2026-11-22 | `d690d6b1059b` | [18](findings/18_dsv41_tensorfold_133) |
| max | TensorFold 1.3.4, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 100.2 | 95.0 to 105.4 | 5 | 2026-11-23 | `33d0baeed473` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.4, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 99.6 | 86.1 to 114.5 | 5 | 2026-11-23 | `33d0baeed473` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.0, drafts at defaults (DSpark and copies), stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 75.2 | 67.7 to 79.4 | 5 | 2026-11-22 | `5b618f8c8234` | [18](findings/18_dsv41_tensorfold_133) |
| max | TensorFold 1.3.0, drafts at defaults (DSpark and copies), stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 74.4 | 67.6 to 82.5 | 5 | 2026-11-22 | `5b618f8c8234` | [18](findings/18_dsv41_tensorfold_133) |
| max | TensorFold 1.3.0, drafts at defaults (DSpark and copies), stock fans, older release | greedy, temperature 0 | 1K code | 512 | 71.0 | 59.2 to 78.5 | 5 | 2026-11-22 | `5b618f8c8234` | [18](findings/18_dsv41_tensorfold_133) |
| max | TensorFold 1.3.0, drafts at defaults (DSpark and copies), stock fans | greedy, temperature 0 | 1K code | 128 | 62.6 | 56.7 to 66.0 | 5 | 2026-11-20 | `778e5c808b88` | [4](findings/04_dsv41_tensorfold_130) |
| counting toy | TensorFold 1.3.4, drafts at defaults (DSpark and copies), second start, stock fans | greedy, temperature 0 | 1K code | 512 | 138.3 | 136.0 to 141.4 | 5 | 2026-11-23 | `33d0baeed473` | [27](findings/27_tensorfold_134_refresh) |
| counting toy | TensorFold 1.3.4, drafts at defaults (DSpark and copies), second start, stock fans | greedy, temperature 0 | 4K code | 512 | 138.2 | 137.0 to 138.4 | 5 | 2026-11-23 | `33d0baeed473` | [27](findings/27_tensorfold_134_refresh) |
| counting toy | TensorFold 1.3.3, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 138.1 | 135.3 to 139.3 | 5 | 2026-11-22 | `d690d6b1059b` | [18](findings/18_dsv41_tensorfold_133) |
| counting toy | TensorFold 1.3.3, drafts at defaults (DSpark and copies), second start, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 137.7 | 136.7 to 138.0 | 5 | 2026-11-22 | `d690d6b1059b` | [18](findings/18_dsv41_tensorfold_133) |
| counting toy | TensorFold 1.3.0, drafts at defaults (DSpark and copies), stock fans, older release | greedy, temperature 0 | 1K code | 512 | 110.0 | 100.2 to 110.7 | 5 | 2026-11-22 | `5b618f8c8234` | [18](findings/18_dsv41_tensorfold_133) |
| counting toy | TensorFold 1.3.0, drafts at defaults (DSpark and copies), stock fans, older release | greedy, temperature 0 | 4K code | 512 | 109.5 | 100.4 to 112.3 | 5 | 2026-11-22 | `5b618f8c8234` | [18](findings/18_dsv41_tensorfold_133) |
| median | TensorFold 1.3.3, drafts at defaults (DSpark and copies), second start, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 74.5 | 71.2 to 75.6 | 5 | 2026-11-22 | `d690d6b1059b` | [18](findings/18_dsv41_tensorfold_133) |
| median | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, same-day start b, max fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 73.4 | 70.8 to 76.2 | 5 | 2026-12-12 | `8c19d2dc7672` | [62](findings/62_dsv41_tensorfold_142) |
| median | TensorFold 1.3.4, drafts at defaults (DSpark and copies), second start, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 69.9 | 68.6 to 76.2 | 5 | 2026-11-23 | `33d0baeed473` | [27](findings/27_tensorfold_134_refresh) |
| median | TensorFold 1.3.0, drafts at defaults (DSpark and copies), stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 45.7 | 44.1 to 47.2 | 5 | 2026-11-22 | `5b618f8c8234` | [18](findings/18_dsv41_tensorfold_133) |
| code, own sampler | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, same-day start c, max fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 92.8 | 85.9 to 103.2 | 5 | 2026-12-12 | `6e96ce7ba440` | [62](findings/62_dsv41_tensorfold_142) |
| code, own sampler | TensorFold 1.3.4, drafts at defaults (DSpark and copies), thinking off, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 90.9 | 86.6 to 105.8 | 5 | 2026-11-25 | `35a1123068ce` | [40](findings/40_code_column) |
| code, own sampler | TensorFold 1.4.2, drafts at defaults (DSpark and copies), thinking off, same-day start b, max fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 88.3 | 78.4 to 102.8 | 5 | 2026-12-12 | `8c19d2dc7672` | [62](findings/62_dsv41_tensorfold_142) |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 1017, Lossless</b>, 20 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | mlx-serve 26.11.4, warmup-full, defaults with --no-decode-attn-quant, drafts on, thinking off, same-night start b, stock fans | greedy, temperature 0 | 1K code | 512 | 104.5 | 82.3 to 107.9 | 5 | 2026-11-28 | `05691f379098` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.4, warmup-full, defaults with --no-decode-attn-quant, drafts on, thinking off, same-night start b, stock fans | greedy, temperature 0 | 1K code | 2,048 | 98.6 | 97.3 to 106.7 | 5 | 2026-11-28 | `05691f379098` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.4, warmup-full, defaults with --no-decode-attn-quant, drafts on, thinking off, same-night start b, stock fans | greedy, temperature 0 | 4K code | 2,048 | 98.2 | 94.4 to 108.4 | 5 | 2026-11-28 | `05691f379098` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.3, warmup-full, defaults with --no-decode-attn-quant, second start, lm head 8-bit by the log, prompt lookup drafts on, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 95.3 | 90.1 to 100.3 | 5 | 2026-11-20 | `4d0f49b9ac43` | [8](findings/08_dsv41_mlxserve_26113) |
| max | mlx-serve 26.11.4, warmup-full, defaults, drafts on, thinking off, same-night start b, stock fans | greedy, temperature 0 | 4K code | 2,048 | 94.9 | 92.4 to 102.8 | 5 | 2026-11-28 | `029ea814f646` | [46](findings/46_mlxserve_26114) |
| max | mlx-serve 26.11.3, warmup-full, defaults, first start, lm head 8-bit by the log, prompt lookup drafts on, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 93.8 | 86.1 to 99.8 | 5 | 2026-11-20 | `ddee83910540` | [8](findings/08_dsv41_mlxserve_26113) |
| max | mlx-serve 26.11.3, warmup-full, defaults with --no-decode-attn-quant, second start, lm head 8-bit by the log, prompt lookup drafts on, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 93.2 | 72.4 to 94.4 | 5 | 2026-11-20 | `4d0f49b9ac43` | [8](findings/08_dsv41_mlxserve_26113) |
| max | mlx-serve 26.11.3, warmup-full, lm head kept dense by the log (MLX_SERVE_DSV41_HEAD8=0), --no-decode-attn-quant, prompt lookup drafts on, stock fans | greedy, temperature 0 | 4K code | 2,048 | 91.6 | 87.7 to 96.7 | 5 | 2026-11-21 | `18b1cdba2631` | [8](findings/08_dsv41_mlxserve_26113) |
| max | mlx-serve 26.11.3, warmup-full, defaults with --no-decode-attn-quant, second start, lm head 8-bit by the log, prompt lookup drafts on, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 91.4 | 83.6 to 98.6 | 5 | 2026-11-20 | `4d0f49b9ac43` | [8](findings/08_dsv41_mlxserve_26113) |
| max | mlx-serve 26.11.3, warmup-full, lm head kept dense by the log (MLX_SERVE_DSV41_HEAD8=0), --no-decode-attn-quant, prompt lookup drafts on, stock fans | greedy, temperature 0 | 1K code | 2,048 | 90.2 | 85.2 to 97.7 | 5 | 2026-11-21 | `18b1cdba2631` | [8](findings/08_dsv41_mlxserve_26113) |
| counting toy | mlx-serve 26.11.3, warmup-full, defaults, first start, lm head 8-bit by the log, prompt lookup drafts on, stock fans | greedy, temperature 0 | 4K code | 512 | 121.5 | 121.3 to 121.9 | 5 | 2026-11-20 | `ddee83910540` | [8](findings/08_dsv41_mlxserve_26113) |
| counting toy | mlx-serve 26.11.3, warmup-full, defaults with --no-decode-attn-quant, second start, lm head 8-bit by the log, prompt lookup drafts on, stock fans | greedy, temperature 0 | 1K code | 512 | 121.5 | 121.2 to 121.9 | 5 | 2026-11-20 | `4d0f49b9ac43` | [8](findings/08_dsv41_mlxserve_26113) |
| median | mlx-serve 26.11.4, warmup-full, defaults with --no-decode-attn-quant, drafts on, thinking off, same-night start b, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 68.8 | 60.4 to 80.0 | 5 | 2026-11-28 | `05691f379098` | [46](findings/46_mlxserve_26114) |
| median | mlx-serve 26.11.4, warmup-full, defaults, drafts on, thinking off, same-night start b, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 64.1 | 58.7 to 69.7 | 5 | 2026-11-28 | `029ea814f646` | [46](findings/46_mlxserve_26114) |
| median | mlx-serve 26.11.2, defaults, prompt lookup drafts on, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 58.3 | 51.3 to 70.6 | 5 | 2026-11-17 | `a227c80d0e61` | [2](findings/02_ten_models_4k_to_1m) |
| median | mlx-serve 26.11.3, warmup-full, lm head kept dense by the log (MLX_SERVE_DSV41_HEAD8=0), --no-decode-attn-quant, prompt lookup drafts on, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 57.9 | 49.7 to 59.2 | 5 | 2026-11-21 | `18b1cdba2631` | [8](findings/08_dsv41_mlxserve_26113) |
| median | mlx-serve 26.11.3, warmup-full, defaults, first start, lm head 8-bit by the log, prompt lookup drafts on, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 57.5 | 50.9 to 65.6 | 5 | 2026-11-20 | `ddee83910540` | [8](findings/08_dsv41_mlxserve_26113) |
| median | mlx-serve 26.11.3, warmup-full, defaults with --no-decode-attn-quant, second start, lm head 8-bit by the log, prompt lookup drafts on, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 56.4 | 52.6 to 61.4 | 5 | 2026-11-20 | `4d0f49b9ac43` | [8](findings/08_dsv41_mlxserve_26113) |
| code, own sampler | mlx-serve 26.11.4, warmup-full, defaults with --no-decode-attn-quant, drafts on, thinking off, same-night start b, stock fans | temperature 1.0, top-p 1.0 | 4K code | 512 | 79.4 | 70.1 to 89.8 | 5 | 2026-11-28 | `05691f379098` | [46](findings/46_mlxserve_26114) |
| code, own sampler | mlx-serve 26.11.3, the median line's arm (mlx-serve-warm-exact), defaults, lm head 8-bit, thinking off, stock fans, older release | temperature 1.0, top-p 1.0 | 4K code | 512 | 69.2 | 59.1 to 89.5 | 5 | 2026-11-25 | `1d2e394c0183` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Hy4-flash, oQ4h</b>, 30 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.5 with its kernels, Lightning MTP on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 86.9 | 77.5 to 88.4 | 5 | 2026-12-12 | `d96075cdbc19` | [67](findings/67_hy4_flash_oq4h_omlx_085) |
| max | oMLX 0.8.5 with its kernels, Lightning MTP on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 82.8 | 80.4 to 86.0 | 5 | 2026-12-12 | `d96075cdbc19` | [67](findings/67_hy4_flash_oq4h_omlx_085) |
| max | oMLX 0.8.2 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 76.8 | 72.5 to 78.4 | 5 | 2026-11-21 | `fab79618854c` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.3 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 76.2 | 67.5 to 78.5 | 5 | 2026-11-23 | `0d2a17ccad56` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 75.6 | 72.7 to 76.8 | 5 | 2026-11-21 | `61f1f5a70d04` | [12](findings/12_hy4_flash_omlx_081) |
| max | oMLX 0.8.2 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 75.1 | 68.0 to 79.3 | 5 | 2026-11-21 | `fab79618854c` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.5 with its kernels, Lightning MTP on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 74.1 | 65.0 to 77.3 | 5 | 2026-12-12 | `d96075cdbc19` | [67](findings/67_hy4_flash_oq4h_omlx_085) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 73.5 | 67.0 to 78.6 | 5 | 2026-11-21 | `61f1f5a70d04` | [12](findings/12_hy4_flash_omlx_081) |
| max | oMLX 0.8.3 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 72.4 | 56.1 to 78.8 | 5 | 2026-11-23 | `0d2a17ccad56` | [26](findings/26_omlx_083_refresh) |
| max | oMLX 0.8.5 with its kernels, Lightning MTP on, default depth, thinking off, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 72.4 | 70.1 to 80.6 | 5 | 2026-12-12 | `d96075cdbc19` | [67](findings/67_hy4_flash_oq4h_omlx_085) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, no thinking setting, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 54.4 | 50.0 to 57.8 | 5 | 2026-11-21 | `7b6ccfb9c907` | [12](findings/12_hy4_flash_omlx_081) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, no thinking setting, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 53.8 | 52.7 to 56.4 | 5 | 2026-11-21 | `7b6ccfb9c907` | [12](findings/12_hy4_flash_omlx_081) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP off, thinking off, stock fans | greedy, temperature 0 | 4K code | 2,048 | 35.5 | 35.4 to 35.5 | 5 | 2026-11-21 | `7a70518485cc` | [12](findings/12_hy4_flash_omlx_081) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP off, no thinking setting, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 35.5 | 35.4 to 35.6 | 5 | 2026-11-21 | `0404d67792d9` | [12](findings/12_hy4_flash_omlx_081) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP off, no thinking setting, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 35.2 | 35.1 to 35.4 | 5 | 2026-11-21 | `0404d67792d9` | [12](findings/12_hy4_flash_omlx_081) |
| max | oMLX 0.8.1 with its kernels, Lightning MTP off, thinking off, stock fans | greedy, temperature 0 | 1K code | 2,048 | 35.1 | 35.0 to 35.4 | 5 | 2026-11-21 | `7a70518485cc` | [12](findings/12_hy4_flash_omlx_081) |
| counting toy | oMLX 0.8.2 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 97.4 | 92.0 to 98.2 | 5 | 2026-11-21 | `fab79618854c` | [16](findings/16_omlx_082_refresh) |
| counting toy | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 512 | 97.4 | 92.1 to 98.9 | 5 | 2026-11-21 | `61f1f5a70d04` | [12](findings/12_hy4_flash_omlx_081) |
| counting toy | oMLX 0.8.3 with its kernels, Lightning MTP on, default depth, thinking off, stock fans | greedy, temperature 0 | 1K code | 512 | 94.0 | 92.6 to 94.0 | 5 | 2026-11-23 | `0d2a17ccad56` | [26](findings/26_omlx_083_refresh) |
| counting toy | oMLX 0.8.3 with its kernels, Lightning MTP on, default depth, thinking off, stock fans | greedy, temperature 0 | 4K code | 512 | 92.6 | 91.9 to 92.7 | 5 | 2026-11-23 | `0d2a17ccad56` | [26](findings/26_omlx_083_refresh) |
| counting toy | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 92.0 | 91.3 to 92.0 | 5 | 2026-11-21 | `61f1f5a70d04` | [12](findings/12_hy4_flash_omlx_081) |
| counting toy | oMLX 0.8.2 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 91.5 | 91.3 to 92.1 | 5 | 2026-11-21 | `fab79618854c` | [16](findings/16_omlx_082_refresh) |
| median | oMLX 0.8.5 with its kernels, Lightning MTP on, default depth, thinking off, same-day start b, max fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 59.7 | 53.0 to 60.6 | 5 | 2026-12-12 | `d96075cdbc19` | [67](findings/67_hy4_flash_oq4h_omlx_085) |
| median | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, no thinking setting, reply is reasoning text, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 54.0 | 50.4 to 57.9 | 5 | 2026-11-21 | `7b6ccfb9c907` | [12](findings/12_hy4_flash_omlx_081) |
| median | oMLX 0.8.1 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 53.7 | 50.8 to 57.5 | 5 | 2026-11-21 | `61f1f5a70d04` | [12](findings/12_hy4_flash_omlx_081) |
| median | oMLX 0.8.2 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 52.1 | 48.2 to 55.8 | 5 | 2026-11-21 | `fab79618854c` | [16](findings/16_omlx_082_refresh) |
| median | oMLX 0.8.3 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 49.8 | 48.4 to 55.2 | 5 | 2026-11-23 | `0d2a17ccad56` | [26](findings/26_omlx_083_refresh) |
| median | oMLX 0.8.1 with its kernels, Lightning MTP off, thinking off, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 35.5 | 35.5 to 35.6 | 5 | 2026-11-21 | `7a70518485cc` | [12](findings/12_hy4_flash_omlx_081) |
| median | oMLX 0.8.1 with its kernels, Lightning MTP off, no thinking setting, reply is reasoning text, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 35.5 | 35.4 to 35.6 | 5 | 2026-11-21 | `0404d67792d9` | [12](findings/12_hy4_flash_omlx_081) |
| code, own sampler | oMLX 0.8.5 with its kernels, Lightning MTP on, default depth, thinking off, same-day start b, max fans | temperature 0.9, top-p 1.0 | 4K code | 512 | 75.5 | 69.6 to 84.9 | 5 | 2026-12-12 | `d96075cdbc19` | [67](findings/67_hy4_flash_oq4h_omlx_085) |

</details>

<details>
<summary><b>Hy4-flash, 4-bit</b>, 30 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.3.4, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 79.0 | 65.5 to 106.5 | 5 | 2026-11-23 | `0263bc06d9cf` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.3, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 73.3 | 63.2 to 77.0 | 5 | 2026-11-22 | `95019a9ea00a` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.3, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 72.8 | 67.3 to 82.7 | 5 | 2026-11-22 | `95019a9ea00a` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.4, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 72.1 | 62.4 to 78.8 | 5 | 2026-11-23 | `0263bc06d9cf` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.2, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 71.5 | 67.4 to 85.9 | 5 | 2026-11-21 | `b09695c3eab1` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.2, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 70.7 | 61.1 to 77.4 | 5 | 2026-11-21 | `b09695c3eab1` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.4.2, DFly2 drafts on, thinking on, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 66.3 | 59.5 to 94.8 | 5 | 2026-12-12 | `416cf503a138` | [59](findings/59_tensorfold_142_refresh) |
| max | TensorFold 1.3.2, DFly2 drafts on, thinking on, reply is reasoning text, third start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 64.6 | 56.4 to 78.8 | 5 | 2026-11-21 | `5498d94e70db` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.3, DFly2 drafts on, thinking on, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 63.8 | 56.8 to 64.6 | 5 | 2026-11-22 | `9e3d9e5dce53` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.4, DFly2 drafts on, thinking on, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 63.8 | 59.9 to 93.4 | 5 | 2026-11-23 | `3523a0e3371d` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.5, DFly2 drafts on, thinking on, reply is reasoning text, same-night start b, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 63.2 | 53.4 to 93.9 | 5 | 2026-11-26 | `163b98382a23` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.3, DFly2 drafts on, thinking on, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 61.8 | 57.3 to 73.0 | 5 | 2026-11-22 | `9e3d9e5dce53` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.4.2, DFly2 drafts on, thinking on, reply is reasoning text, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 60.7 | 56.7 to 65.2 | 5 | 2026-12-12 | `416cf503a138` | [59](findings/59_tensorfold_142_refresh) |
| max | TensorFold 1.3.5, DFly2 drafts on, thinking on, reply is reasoning text, same-night start b, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 60.5 | 55.6 to 79.7 | 5 | 2026-11-26 | `163b98382a23` | [42](findings/42_tensorfold_135_refresh) |
| max | TensorFold 1.3.2, DFly2 drafts on, thinking on, reply is reasoning text, third start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 60.4 | 56.9 to 65.9 | 5 | 2026-11-21 | `5498d94e70db` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.4, DFly2 drafts on, thinking on, reply is reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 60.2 | 53.5 to 62.4 | 5 | 2026-11-23 | `3523a0e3371d` | [27](findings/27_tensorfold_134_refresh) |
| max | TensorFold 1.3.2, drafts off, thinking on, reply is reasoning text, 512-token replies, stock fans | greedy, temperature 0 | 1K code | 512 | 43.0 | 41.1 to 43.0 | 5 | 2026-11-21 | `df5b641735e6` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.2, drafts off, thinking on, reply is reasoning text, 512-token replies, stock fans | greedy, temperature 0 | 4K code | 512 | 42.2 | 42.1 to 42.4 | 5 | 2026-11-21 | `df5b641735e6` | [10](findings/10_hy4_flash_tensorfold_132) |
| median | TensorFold 1.3.3, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 54.5 | 51.6 to 107.8 | 5 | 2026-11-22 | `95019a9ea00a` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.4, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 51.6 | 46.3 to 57.8 | 5 | 2026-11-23 | `0263bc06d9cf` | [27](findings/27_tensorfold_134_refresh) |
| median | TensorFold 1.3.2, DFly2 drafts on, thinking on, reply is reasoning text, third start, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 51.3 | 44.0 to 70.4 | 5 | 2026-11-21 | `5498d94e70db` | [10](findings/10_hy4_flash_tensorfold_132) |
| median | TensorFold 1.3.2, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, second start, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 51.0 | 49.4 to 59.1 | 5 | 2026-11-21 | `b09695c3eab1` | [10](findings/10_hy4_flash_tensorfold_132) |
| median | TensorFold 1.3.4, DFly2 drafts on, thinking on, reply is reasoning text, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 48.0 | 44.0 to 84.0 | 5 | 2026-11-23 | `3523a0e3371d` | [27](findings/27_tensorfold_134_refresh) |
| median | TensorFold 1.3.5, DFly2 drafts on, thinking on, reply is reasoning text, same-night start b, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 46.6 | 39.9 to 56.5 | 5 | 2026-11-26 | `163b98382a23` | [42](findings/42_tensorfold_135_refresh) |
| median | TensorFold 1.4.2, DFly2 drafts on, thinking on, reply is reasoning text, same-day start b, max fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 45.0 | 44.5 to 45.9 | 5 | 2026-12-12 | `416cf503a138` | [59](findings/59_tensorfold_142_refresh) |
| median | TensorFold 1.3.3, DFly2 drafts on, thinking on, reply is reasoning text, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 44.2 | 43.3 to 71.6 | 5 | 2026-11-22 | `9e3d9e5dce53` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.2, drafts off, thinking on, reply is reasoning text, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 41.3 | 41.1 to 41.4 | 5 | 2026-11-21 | `df5b641735e6` | [10](findings/10_hy4_flash_tensorfold_132) |
| code, own sampler | TensorFold 1.3.4, DFly2 drafts on, thinking on, reply is reasoning text, stock fans, older release | temperature 0.9, top-p 1.0 | 4K code | 512 | 47.6 | 44.4 to 52.7 | 5 | 2026-11-25 | `9e81bf39a949` | [40](findings/40_code_column) |
| code, own sampler | TensorFold 1.4.2, DFly2 drafts on, thinking on, reply is reasoning text, same-day start b, max fans | temperature 0.9, top-p 1.0 | 4K code | 512 | 47.6 | 45.6 to 54.1 | 5 | 2026-12-12 | `416cf503a138` | [59](findings/59_tensorfold_142_refresh) |
| code, own sampler | TensorFold 1.3.5, DFly2 drafts on, thinking on, reply is reasoning text, same-night start b, stock fans, older release | temperature 0.9, top-p 1.0 | 4K code | 512 | 46.7 | 43.6 to 50.7 | 5 | 2026-11-26 | `163b98382a23` | [42](findings/42_tensorfold_135_refresh) |

</details>

<details>
<summary><b>Hy4-flash, 8-bit</b>, 15 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold 1.3.3, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 55.2 | 51.6 to 60.6 | 5 | 2026-11-22 | `bfcced24637c` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.3, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 53.8 | 50.4 to 56.5 | 5 | 2026-11-22 | `bfcced24637c` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 53.4 | 51.7 to 57.7 | 5 | 2026-11-21 | `f3e0bbdd9f33` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.2, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 52.0 | 48.1 to 55.3 | 5 | 2026-11-21 | `f3e0bbdd9f33` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.2, DFly2 drafts on, thinking on, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 47.6 | 44.1 to 50.5 | 5 | 2026-11-21 | `a9fe24e89f10` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.2, DFly2 drafts on, thinking on, reply is reasoning text, second start, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 46.8 | 41.8 to 51.3 | 5 | 2026-11-21 | `a9fe24e89f10` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.3, DFly2 drafts on, thinking on, reply is reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 46.7 | 46.3 to 51.9 | 5 | 2026-11-22 | `998afef57c31` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.3, DFly2 drafts on, thinking on, reply is reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 46.2 | 43.4 to 47.7 | 5 | 2026-11-22 | `998afef57c31` | [19](findings/19_tensorfold_133_refresh) |
| max | TensorFold 1.3.2, drafts off, thinking on, reply is reasoning text, 512-token replies, stock fans | greedy, temperature 0 | 1K code | 512 | 34.4 | 33.2 to 34.6 | 5 | 2026-11-21 | `b8e543b952e1` | [10](findings/10_hy4_flash_tensorfold_132) |
| max | TensorFold 1.3.2, drafts off, thinking on, reply is reasoning text, 512-token replies, stock fans | greedy, temperature 0 | 4K code | 512 | 34.0 | 33.9 to 34.2 | 5 | 2026-11-21 | `b8e543b952e1` | [10](findings/10_hy4_flash_tensorfold_132) |
| median | TensorFold 1.3.3, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 44.8 | 39.2 to 49.4 | 5 | 2026-11-22 | `bfcced24637c` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.2, DFly2 drafts on, TF_HY4_DRAFT_BITS=8 (a switch from the source), thinking on, reply is reasoning text, second start, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 40.9 | 40.7 to 44.1 | 5 | 2026-11-21 | `f3e0bbdd9f33` | [10](findings/10_hy4_flash_tensorfold_132) |
| median | TensorFold 1.3.3, DFly2 drafts on, thinking on, reply is reasoning text, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 38.2 | 35.3 to 48.6 | 5 | 2026-11-22 | `998afef57c31` | [19](findings/19_tensorfold_133_refresh) |
| median | TensorFold 1.3.2, DFly2 drafts on, thinking on, reply is reasoning text, second start, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 37.1 | 36.2 to 38.1 | 5 | 2026-11-21 | `a9fe24e89f10` | [10](findings/10_hy4_flash_tensorfold_132) |
| median | TensorFold 1.3.2, drafts off, thinking on, reply is reasoning text, stock fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 33.2 | 33.2 to 33.3 | 5 | 2026-11-21 | `b8e543b952e1` | [10](findings/10_hy4_flash_tensorfold_132) |

</details>

<details>
<summary><b>Inkling 2 Small</b>, 7 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.2 with its kernels, DSpark draft on, default depth, reply is mostly reasoning text, stock fans | greedy, temperature 0 | 1K code | 2,048 | 52.7 | 48.8 to 53.5 | 5 | 2026-11-21 | `fd37c30fd993` | [16](findings/16_omlx_082_refresh) |
| max | oMLX 0.8.0 with its kernels, DSpark draft on, default depth, reply is mostly reasoning text, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 51.6 | 46.9 to 51.9 | 5 | 2026-11-21 | `818c28dbb625` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.0 with its kernels, DSpark draft on, default depth, reply is mostly reasoning text, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 48.6 | 46.0 to 58.7 | 5 | 2026-11-21 | `818c28dbb625` | [9](findings/09_omlx_080_four_models) |
| max | oMLX 0.8.2 with its kernels, DSpark draft on, default depth, reply is mostly reasoning text, stock fans | greedy, temperature 0 | 4K code | 2,048 | 47.6 | 43.6 to 53.2 | 5 | 2026-11-21 | `fd37c30fd993` | [16](findings/16_omlx_082_refresh) |
| median | oMLX 0.8.0 with its kernels, DSpark draft on, default depth, reply is mostly reasoning text, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 42.2 | 39.7 to 46.0 | 5 | 2026-11-21 | `818c28dbb625` | [9](findings/09_omlx_080_four_models) |
| median | oMLX 0.8.2 with its kernels, DSpark draft on, default depth, reply is mostly reasoning text, stock fans | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 41.3 | 39.0 to 42.4 | 5 | 2026-11-21 | `fd37c30fd993` | [16](findings/16_omlx_082_refresh) |
| median | oMLX main 624cff0e with its kernels, DSpark draft on, stock fans, older release | temperature 1.0, top-p 1.0 | 4K mixed | 512 | 41.3 | 38.5 to 42.9 | 5 | 2026-11-17 | `5c4d781c0e3d` | [2](findings/02_ten_models_4k_to_1m) |

</details>

<details>
<summary><b>GLM-5.3, 4-bit, draft head joined here</b>, 20 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 51.7 | 47.4 to 52.6 | 5 | 2026-12-12 | `4f6b39ae20bc` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, start b, max fans, older release | greedy, temperature 0 | 1K code | 512 | 51.1 | 48.0 to 52.6 | 5 | 2026-12-12 | `c926ac236aae` | [60](findings/60_glm53_own_engine_optv8b) |
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 50.6 | 49.1 to 53.6 | 5 | 2026-12-12 | `4f6b39ae20bc` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, start b, max fans, older release | greedy, temperature 0 | 1K code | 2,048 | 50.3 | 48.0 to 53.7 | 5 | 2026-12-12 | `c926ac236aae` | [60](findings/60_glm53_own_engine_optv8b) |
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 50.0 | 48.5 to 54.0 | 5 | 2026-12-12 | `4f6b39ae20bc` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, start b, max fans, older release | greedy, temperature 0 | 4K code | 2,048 | 50.0 | 46.4 to 55.3 | 5 | 2026-12-12 | `c926ac236aae` | [60](findings/60_glm53_own_engine_optv8b) |
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 48.5 | 45.9 to 52.0 | 5 | 2026-12-12 | `4f6b39ae20bc` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, start b, max fans, older release | greedy, temperature 0 | 4K code | 512 | 48.3 | 44.3 to 51.4 | 5 | 2026-12-12 | `c926ac236aae` | [60](findings/60_glm53_own_engine_optv8b) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reasoning effort low, same-day start b, max fans | greedy, temperature 0 | 1K code | 512 | 35.3 | 33.4 to 39.3 | 5 | 2026-12-12 | `8a0f1472e26e` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reasoning effort low, same-day start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 34.7 | 31.2 to 37.6 | 5 | 2026-12-12 | `8a0f1472e26e` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reasoning effort low, same-day start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 29.0 | 28.0 to 31.2 | 5 | 2026-12-12 | `8a0f1472e26e` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | oMLX 0.8.5 with its kernels, MTP on, default depth, reasoning effort low, same-day start b, max fans | greedy, temperature 0 | 4K code | 512 | 27.9 | 27.0 to 30.4 | 5 | 2026-12-12 | `8a0f1472e26e` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| max | oMLX 0.8.0 with its kernels, MTP on, default depth, reply is reasoning text, 512-token replies, stock fans, older release | greedy, temperature 0 | 4K code | 512 | 23.4 | 22.2 to 24.4 | 5 | 2026-11-21 | `1cdf9099760b` | [9](findings/09_omlx_080_four_models) |
| median | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 39.2 | 37.2 to 40.4 | 5 | 2026-12-12 | `4f6b39ae20bc` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| median | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, start b, max fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 38.7 | 38.1 to 39.5 | 5 | 2026-12-12 | `c926ac236aae` | [60](findings/60_glm53_own_engine_optv8b) |
| median | oMLX 0.8.5 with its kernels, MTP on, default depth, reasoning effort low, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 26.1 | 24.4 to 26.4 | 5 | 2026-12-12 | `8a0f1472e26e` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| median | oMLX 0.8.0 with its kernels, MTP on, default depth, reply is reasoning text, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 25.0 | 23.0 to 29.0 | 5 | 2026-11-21 | `1cdf9099760b` | [9](findings/09_omlx_080_four_models) |
| code, own sampler | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, start b, max fans, older release | temperature 1.0, top-p 0.95 | 4K code | 512 | 44.6 | 44.1 to 50.8 | 5 | 2026-12-12 | `c926ac236aae` | [60](findings/60_glm53_own_engine_optv8b) |
| code, own sampler | glm53-m5-ultra opt-v8b, my own engine, MTP drafts, its serve script's defaults, reasoning effort low, context 32768, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 43.2 | 42.4 to 49.5 | 5 | 2026-12-12 | `4f6b39ae20bc` | [63](findings/63_glm53_own_engine_vs_omlx_085) |
| code, own sampler | oMLX 0.8.5 with its kernels, MTP on, default depth, reasoning effort low, same-day start b, max fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 28.7 | 25.3 to 30.2 | 5 | 2026-12-12 | `8a0f1472e26e` | [63](findings/63_glm53_own_engine_vs_omlx_085) |

</details>

<details>
<summary><b>GLM-5.3, 4-bit</b>, 4 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.0 with its kernels, MTP off, reply is reasoning text, 512-token replies, stock fans | greedy, temperature 0 | 4K code | 512 | 24.6 | 24.5 to 24.7 | 5 | 2026-11-20 | `2641f174f97a` | [9](findings/09_omlx_080_four_models) |
| median | oMLX 0.8.0 with its kernels, MTP off, reply is reasoning text, stock fans | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 24.5 | 24.5 to 24.5 | 5 | 2026-11-20 | `2641f174f97a` | [9](findings/09_omlx_080_four_models) |
| median | oMLX 0.7.3 with its kernels, MTP off, stock fans, older release | temperature 1.0, top-p 0.95 | 4K mixed | 512 | 24.3 | 24.2 to 24.3 | 5 | 2026-11-17 | `626f0c1b4ad9` | [2](findings/02_ten_models_4k_to_1m) |
| code, own sampler | oMLX 0.8.3 with its kernels, MTP off, no draft lines in the server log, reply is reasoning text, stock fans | temperature 1.0, top-p 0.95 | 4K code | 512 | 24.4 | 24.3 to 24.5 | 5 | 2026-11-25 | `81b568ace86d` | [40](findings/40_code_column) |

</details>

<details>
<summary><b>Ergo, FITQ 3.31 bpw</b>, 7 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | botdevhq mlx_tf fork at f9a2bd71, DSpark drafter, its README's daily driver line, 4 streams with one user, thinking off, start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 52.3 | 36.5 to 53.1 | 5 | 2026-12-12 | `45592387ed7c` | [61](findings/61_ergo_fitq_331) |
| max | botdevhq mlx_tf fork at f9a2bd71, DSpark drafter, its README's daily driver line, 4 streams with one user, thinking off, start b, max fans | greedy, temperature 0 | 4K code | 512 | 47.0 | 36.5 to 50.6 | 5 | 2026-12-12 | `45592387ed7c` | [61](findings/61_ergo_fitq_331) |
| max | botdevhq mlx_tf fork at f9a2bd71, DSpark drafter, its README's daily driver line, 4 streams with one user, thinking off, start b, max fans | greedy, temperature 0 | 1K code | 512 | 45.8 | 36.2 to 56.0 | 5 | 2026-12-12 | `45592387ed7c` | [61](findings/61_ergo_fitq_331) |
| max | botdevhq mlx_tf fork at f9a2bd71, DSpark drafter, its README's daily driver line, 4 streams with one user, thinking off, start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 38.0 | 37.4 to 54.3 | 5 | 2026-12-12 | `45592387ed7c` | [61](findings/61_ergo_fitq_331) |
| median | botdevhq mlx_tf fork at f9a2bd71, DSpark drafter, its README's daily driver line, 4 streams with one user, thinking on, reply is reasoning text, max fans | temperature 1.0, top-p 0.99 | 4K mixed | 512 | 35.6 | 32.6 to 38.1 | 5 | 2026-12-12 | `db22a3962da9` | [61](findings/61_ergo_fitq_331) |
| median | botdevhq mlx_tf fork at f9a2bd71, DSpark drafter, its README's daily driver line, 4 streams with one user, thinking off, start b, max fans | temperature 1.0, top-p 0.99 | 4K mixed | 512 | 30.9 | 29.0 to 34.5 | 5 | 2026-12-12 | `45592387ed7c` | [61](findings/61_ergo_fitq_331) |
| code, own sampler | botdevhq mlx_tf fork at f9a2bd71, DSpark drafter, its README's daily driver line, 4 streams with one user, thinking off, start b, max fans | temperature 1.0, top-p 0.99 | 4K code | 512 | 45.6 | 34.5 to 145.0 | 5 | 2026-12-12 | `45592387ed7c` | [61](findings/61_ergo_fitq_331) |

</details>

<details>
<summary><b>Ergo, SiOQ 3.43 bpw</b>, 5 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | gilby mlx_tf sioq branch at 9970dbf9, DSpark drafter, its card's production flags, Neural Engine switch on, context 65536, thinking off, one start, max fans | greedy, temperature 0 | 1K code | 2,048 | 49.1 | 49.0 to 52.8 | 5 | 2026-12-13 | `297bba1b492a` | [70](findings/70_ergo_sioq_343) |
| max | gilby mlx_tf sioq branch at 9970dbf9, DSpark drafter, its card's production flags, Neural Engine switch on, context 65536, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 512 | 49.1 | 39.1 to 55.6 | 5 | 2026-12-13 | `297bba1b492a` | [70](findings/70_ergo_sioq_343) |
| max | gilby mlx_tf sioq branch at 9970dbf9, DSpark drafter, its card's production flags, Neural Engine switch on, context 65536, thinking off, one start, max fans | greedy, temperature 0 | 4K code | 2,048 | 49.1 | 38.2 to 52.6 | 5 | 2026-12-13 | `297bba1b492a` | [70](findings/70_ergo_sioq_343) |
| median | gilby mlx_tf sioq branch at 9970dbf9, DSpark drafter, its card's production flags, Neural Engine switch on, context 65536, thinking off, one start, max fans | temperature 1.0, top-p 0.99 | 4K mixed | 512 | 22.5 | 18.6 to 26.6 | 5 | 2026-12-13 | `297bba1b492a` | [70](findings/70_ergo_sioq_343) |
| code, own sampler | gilby mlx_tf sioq branch at 9970dbf9, DSpark drafter, its card's production flags, Neural Engine switch on, context 65536, thinking off, one start, max fans | temperature 1.0, top-p 0.99 | 4K code | 512 | 43.9 | 28.8 to 49.7 | 5 | 2026-12-13 | `297bba1b492a` | [70](findings/70_ergo_sioq_343) |

</details>

<details>
<summary><b>Ergo, TFQ Balanced</b>, 4 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | TensorFold mlx_tf, main at fabe4c2f, not in a release yet, no drafts, thinking off, chat format by a small proxy, start a, max fans | greedy, temperature 0 | 1K code | 512 | 6.1 | 6.0 to 6.3 | 5 | 2026-12-04 | `acc642d11f08` | [54](findings/54_ergo_tensorfold_main) |
| max | TensorFold mlx_tf, main at fabe4c2f, not in a release yet, no drafts, thinking off, chat format by a small proxy, start a, max fans | greedy, temperature 0 | 4K code | 512 | 6.0 | 5.9 to 6.2 | 5 | 2026-12-04 | `acc642d11f08` | [54](findings/54_ergo_tensorfold_main) |
| median | TensorFold mlx_tf, main at fabe4c2f, not in a release yet, no drafts, thinking off, chat format by a small proxy, start a, max fans | temperature 1.0, top-p 0.99 | 4K mixed | 512 | 5.9 | 5.8 to 5.9 | 5 | 2026-12-04 | `acc642d11f08` | [54](findings/54_ergo_tensorfold_main) |
| code, own sampler | TensorFold mlx_tf, main at fabe4c2f, not in a release yet, no drafts, thinking off, chat format by a small proxy, start a, max fans | temperature 1.0, top-p 0.99 | 4K code | 512 | 5.8 | 5.8 to 6.1 | 5 | 2026-12-04 | `acc642d11f08` | [54](findings/54_ergo_tensorfold_main) |

</details>

<details>
<summary><b>Hy4, oQ4h</b>, 15 setups</summary>

| Kind | Engine and setup | Sampler | Prompt | Reply tokens | Decode tok/s | Range | Runs | Date | Run | Finding |
|---|---|---|---|---|---|---|---|---|---|---|
| max | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 1K code | 2,048 | 24.8 | 24.0 to 26.1 | 5 | 2026-11-30 | `30eefa4e2a53` | [50](findings/50_hy4_omlx_084) |
| max | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, same-night start b, max fans | greedy, temperature 0 | 1K code | 2,048 | 24.4 | 23.4 to 26.2 | 5 | 2026-12-13 | `7b97f8298ca7` | [68](findings/68_hy4_oq4h_omlx_085) |
| max | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, same-night start b, max fans | greedy, temperature 0 | 1K code | 512 | 23.5 | 21.4 to 25.0 | 5 | 2026-12-13 | `7b97f8298ca7` | [68](findings/68_hy4_oq4h_omlx_085) |
| max | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | greedy, temperature 0 | 4K code | 2,048 | 22.5 | 20.5 to 23.4 | 5 | 2026-11-30 | `30eefa4e2a53` | [50](findings/50_hy4_omlx_084) |
| max | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, same-night start b, max fans | greedy, temperature 0 | 4K code | 2,048 | 22.5 | 20.6 to 24.1 | 5 | 2026-12-13 | `7b97f8298ca7` | [68](findings/68_hy4_oq4h_omlx_085) |
| max | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, same-night start b, max fans | greedy, temperature 0 | 4K code | 512 | 20.6 | 19.0 to 22.6 | 5 | 2026-12-13 | `7b97f8298ca7` | [68](findings/68_hy4_oq4h_omlx_085) |
| max | oMLX 0.8.5 with its kernels, drafts off, thinking off. Drafts on wrote one token a reply on this release, max fans | greedy, temperature 0 | 1K code | 512 | 13.6 | 13.1 to 13.7 | 5 | 2026-12-13 | `ff5663184e8f` | [68](findings/68_hy4_oq4h_omlx_085) |
| max | oMLX 0.8.4 with its kernels, drafts off, thinking off, stock fans | greedy, temperature 0 | 1K code | 2,048 | 13.2 | 12.8 to 13.2 | 5 | 2026-11-30 | `bb4874202131` | [50](findings/50_hy4_omlx_084) |
| max | oMLX 0.8.5 with its kernels, drafts off, thinking off. Drafts on wrote one token a reply on this release, max fans | greedy, temperature 0 | 4K code | 512 | 12.8 | 12.8 to 12.8 | 5 | 2026-12-13 | `ff5663184e8f` | [68](findings/68_hy4_oq4h_omlx_085) |
| max | oMLX 0.8.4 with its kernels, drafts off, thinking off, stock fans | greedy, temperature 0 | 4K code | 2,048 | 12.7 | 12.7 to 12.7 | 5 | 2026-11-30 | `bb4874202131` | [50](findings/50_hy4_omlx_084) |
| median | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, same-night start b, max fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 18.0 | 17.6 to 18.3 | 5 | 2026-12-13 | `7b97f8298ca7` | [68](findings/68_hy4_oq4h_omlx_085) |
| median | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 18.0 | 16.5 to 19.4 | 5 | 2026-11-30 | `30eefa4e2a53` | [50](findings/50_hy4_omlx_084) |
| median | oMLX 0.8.5 with its kernels, drafts off, thinking off. Drafts on wrote one token a reply on this release, max fans | temperature 0.9, top-p 1.0 | 4K mixed | 512 | 12.8 | 12.8 to 12.8 | 5 | 2026-12-13 | `ff5663184e8f` | [68](findings/68_hy4_oq4h_omlx_085) |
| code, own sampler | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, same-night start b, max fans | temperature 0.9, top-p 1.0 | 4K code | 512 | 21.3 | 19.7 to 23.3 | 5 | 2026-12-13 | `7b97f8298ca7` | [68](findings/68_hy4_oq4h_omlx_085) |
| code, own sampler | oMLX 0.8.4 with its kernels, Lightning MTP on, default depth, thinking off, stock fans, older release | temperature 0.9, top-p 1.0 | 4K code | 512 | 20.2 | 18.6 to 21.7 | 5 | 2026-11-30 | `30eefa4e2a53` | [50](findings/50_hy4_omlx_084) |

</details>

## Findings

ELI5: Each finding is one question, one run of an hour or two, and one report. Newest first. Click a title for the full report and the raw rows.

### 96. [Mistral 5 Nano on eight engines, TensorFold 1.5.2 is fastest on Mistral's own weights at 113.8 to 125.2 tok/s](findings/96_mistral5_nano_eight_engines)

Runs of 2 Jan 2027. On Mistral's own weights and new mixed text, TensorFold 1.5.2 read and wrote fastest of five engines at every prompt size. It wrote Mistral 5 Nano at 125.2, 113.8 and 118.0 tok/s with 4K, 32K and 128K prompts and read them at 6,176.7, 6,782.1 and 5,959.0. MTPLX 3.2.1 wrote second fastest, at 116.2, 102.0 and 96.2. Three more engines ran smaller or changed packs, where Splash 1.9.3 led at 176.3, 181.9 and 161.5 tok/s. The two groups ran different weights, so they are not one race. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 2 Jan 2027.

<details>
<summary>Chart</summary>

![Table chart of Mistral 5 Nano on eight engines, cold prefill and decode at 4K, 32K and 128K, sorted by decode at 128K. TensorFold 1.5.2, prefill 6,176.7, 6,782.1 and 5,959.0 tok/s, decode 125.2, 113.8 and 118.0 tok/s, 65.8 GiB peak memory at 128K. MTPLX 3.2.1, prefill 5,187.2, 5,469.8 and 5,152.4 tok/s, decode 116.2, 102.0 and 96.2 tok/s, 76.2 GiB peak memory at 128K. botdev-metal 0.15.3, prefill 3,737.9, 5,617.8 and 5,668.4 tok/s, decode 94.7, 88.4 and 89.4 tok/s, 76.6 GiB peak memory at 128K. mlx-serve 27.1.1, prefill 4,252.3, 3,861.2 and 3,611.3 tok/s, decode 96.3, 98.7 and 83.5 tok/s, 72.2 GiB peak memory at 128K. Ciru RCS beta.47, prefill 3,501.1, 3,135.4 and 2,246.2 tok/s, decode 95.7, 91.2 and 80.8 tok/s, 80.6 GiB peak memory at 128K. Splash 1.9.3, prefill 7,524.8, 8,164.4 and 8,136.7 tok/s, decode 176.3, 181.9 and 161.5 tok/s, 62.6 GiB peak memory at 128K. Strata 0.2.49, prefill 3,152.8, 3,145.0 and 2,903.9 tok/s, decode 136.6, 135.1 and 124.6 tok/s, 65.4 GiB peak memory at 128K. oMLX 0.8.9, prefill 4,990.4, 5,294.5 and 5,091.4 tok/s, decode 126.2, 129.0 and 121.5 tok/s, 62.8 GiB peak memory at 128K.](findings/96_mistral5_nano_eight_engines/chart_mixed.png)

</details>

### 95. [Muse Glimmer 1.5 30B at 8 bits writes 67.7 to 141.9 tok/s on oMLX 0.8.9, fast enough to replace the 6-bit copy](findings/95_muse_glimmer15_8bit_omlx_089)

Runs of 29 Dec 2026 and 2 Jan 2027. Xylolabs' 8-bit MLX pack of Muse Glimmer 1.5 30B wrote mixed text at 67.7 to 141.9 tok/s over five starts of oMLX 0.8.9, with a 4K prompt and Meta's DFlash-2 draft model. My full test wrote 91.3 tok/s at 4K, 63.8 at 32K and 54.4 at 128K. The author's KL against Meta's BF16 is 0.0012 for this pack and 0.0042 for the 6-bit pack it replaces. Peak memory was 37.3 GiB at 4K and 38.2 GiB at 128K. The middle of 5 runs a cell. Mac Studio M5 Ultra 512 GB, max fans, one user, 29 Dec 2026 and 2 Jan 2027.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 8-bit on oMLX 0.8.9 with DFlash. Prefill on the left is 1,985.6 tok/s at 4K, 2,062.8 at 32K and 1,702.8 at 128K. Decode on the right is 91.3 tok/s at 4K, 63.8 at 32K and 54.4 at 128K. Each side has its own scale.](findings/95_muse_glimmer15_8bit_omlx_089/chart_mixed.png)

</details>

### 94. [Mistral 5 Flash 422B writes 34.6 to 37.1 tok/s on the mlx-serve 27.1.1 pre-release, ahead of botdev-metal and Ciru on exact weights](findings/94_mistral5_flash_three_engines)

Runs of 30 and 31 Dec 2026. With exact weights and new mixed text, mlx-serve 27.1.1 pre-release wrote Mistral 5 Flash 422B at 37.1, 36.0 and 34.6 tok/s with 4K, 32K and 128K prompts. botdev-metal 0.13.4 wrote at 35.6, 33.6 and 30.6 and Ciru RCS beta.41 at 28.8, 30.3 and 27.8. mlx-serve also read 4K and 32K prompts fastest, at 1,574.7 and 1,554.4 tok/s. At 128K botdev-metal read fastest, 1,540.9 against 1,388.9 for mlx-serve and 851.3 for Ciru. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 30 and 31 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text on new prompts, Mistral 5 Flash 422B with exact weights at 4K, 32K and 128K. mlx-serve 27.1.1 pre-release, prefill 1,574.7, 1,554.4 and 1,388.9 tok/s, decode 37.1, 36.0 and 34.6 tok/s. botdev-metal 0.13.4, prefill 988.8, 1,497.2 and 1,540.9 tok/s, decode 35.6, 33.6 and 30.6 tok/s. Ciru RCS beta.41, prefill 1,251.5, 1,148.5 and 851.3 tok/s, decode 28.8, 30.3 and 27.8 tok/s. Each side has its own scale.](findings/94_mistral5_flash_three_engines/chart_mixed.png)

</details>

### 93. [MTPLX 3.2.1 reads Mistral 5 Nano prompts 1.3 to 1.9 times as fast as mlx-serve 26.12.6, and the 3.2.0 memory fault is gone in my tests](findings/93_mistral5_nano_mtplx_320)

Runs of 29 and 30 Dec 2026. On new mixed text, MTPLX 3.2.1 read Mistral 5 Nano prompts at 5,325.3, 5,409.3 and 5,075.0 tok/s with 4K, 32K and 128K prompts, and mlx-serve 26.12.6 at 4,069.7, 3,977.3 and 2,700.4. 5,075.0 / 2,700.4 = 1.9 at 128K. MTPLX wrote at 102.0, 97.5 and 95.0 tok/s and mlx-serve at 98.4, 94.9 and 85.1. None of MTPLX's 63 requests failed. Version 3.2.0 had a memory fault on this model, issue 833, and it is gone in my tests of 3.2.1. MTPLX ran its author's Optimized Quality pack and mlx-serve ran Mistral's own files. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, MTPLX on 30 Dec and mlx-serve on 29 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text on new prompts, Mistral 5 Nano, mlx-serve 26.12.6 against MTPLX 3.2.1. Prefill on the left is 4,069.7 and 5,325.3 tok/s at 4K, 3,977.3 and 5,409.3 at 32K, 2,700.4 and 5,075.0 at 128K. Decode on the right is 98.4 and 102.0 tok/s at 4K, 94.9 and 97.5 at 32K, 85.1 and 95.0 at 128K. Each side has its own scale. MTPLX ran 30 Dec and mlx-serve 29 Dec 2026.](findings/93_mistral5_nano_mtplx_320/chart_mixed.png)

</details>

### 92. [Ciru leads RealMark on DeepSeek V4.1 Flash 1214, six engines doing agent work](findings/92_dsv41_1214_realmark)

Runs of 27 to 29 Dec 2026. Ciru RCS beta.39 scored 2,188.1 overall, then botdevhq's fork of mlx-serve 1,962.7, SiOQ `cc9ffec7` 1,958.4, mlx-serve 26.12.6 1,914.5, TensorFold 1.5.0 1,860.7 and oMLX 0.8.9 1,712.1. With 4 agents Ciru finished 45.9 words a second and the fork 34.1, a 35% lead. These scores are my own cut of RealMark 1.1.0. They leave out repeats where the model slipped or ran out of time. Same weights as DeepSeek's release, 1, 2 and 4 agents, 5 repeats a level. Mac Studio M5 Ultra 512 GB, max fans, thinking off, 27 to 29 Dec 2026.

<details>
<summary>Chart</summary>

![RealMark scores, repeats with a model slip left out. Overall, Ciru RCS beta.39 2,188.1, botdevhq fork 1,962.7, SiOQ 1,958.4, mlx-serve 26.12.6 1,914.5, TensorFold 1.5.0 1,860.7, oMLX 0.8.9 1,712.1. With 4 agents, Ciru 2,529.1, botdevhq fork 2,201.2, SiOQ 2,158.7, mlx-serve 2,114.6, TensorFold 2,041.3, oMLX 1,951.2.](findings/92_dsv41_1214_realmark/realmark.png)

</details>

### 91. [DeepSeek V4.1 Flash 1214 on six engines, cold and warm prompts, and a correction to my Ciru prefill figures](findings/91_dsv41_1214_cold_and_warm)

Runs of 27 and 28 Dec 2026. A correction. The Ciru RCS prefill figures in findings 84, 85, 89 and 90 came from text the Mac had just read. I reran six engines on new text (cold) and on the same text again (warm). At a 32K code prompt, mlx-serve 26.12.6 read 4,673.0 cold and 4,958.7 warm tok/s, botdevhq's fork botdev.12 4,197.9 and 4,323.0, TensorFold 1.4.10 3,819.4 and 3,879.0, SiOQ `cc9ffec7`, an unreleased branch, 3,496.0 and 3,579.1, oMLX 0.8.9 3,469.9 and 3,759.5, and Ciru RCS beta.39 with INT8 off 2,247.5 and 4,768.1. The page also has a table of how each engine reads a prompt. The middle of 5 prompts, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off.

<details>
<summary>Chart</summary>

![Cold prefill in tok/s, six engines, each prompt size sorted fastest first. 4K, mlx-serve 3,589.8, botdevhq fork 3,472.5, TensorFold 2,562.7, SiOQ 2,249.0, oMLX 1,785.5, Ciru 1,464.4. 32K, mlx-serve 4,673.0, botdevhq fork 4,197.9, TensorFold 3,819.4, SiOQ 3,496.0, oMLX 3,469.9, Ciru 2,247.5. 128K, botdevhq fork 4,852.8, mlx-serve 4,817.7, TensorFold 3,977.6, oMLX 3,895.5, Ciru 3,420.3, SiOQ 3,191.7.](findings/91_dsv41_1214_cold_and_warm/slide_cold_prefill.png)

</details>

### 90. [SiOQ v0.9.8 writes DeepSeek V4.1 Flash 1214 at 81.2, 80.0 and 78.8 tok/s with 4K, 32K and 128K prompts, second to Ciru RCS at every size](findings/90_dsv41_1214_sioq_098)

Runs of 22 Dec 2026. On mixed text with DeepSeek's sampler, SiOQ v0.9.8 at `e0987c7d`, a tag on gilby's fork of TensorFold, wrote 81.2, 80.0 and 78.8 tok/s with 4K, 32K and 128K prompts. Ciru RCS beta.34 wrote 86.1, 84.3 and 83.9, and TensorFold main `2f2833be` wrote 80.7, 76.3 and 74.9. 86.1 - 80.7 = 5.4, so 5.4 tok/s covers the top three at 4K. Against SiOQ `5747778c` it is 0.96 times at 4K and 1.07 times at 32K and 128K. Prefill 2,304.8, 3,560.0 and 3,563.2 tok/s. 8 users total 111.5 tok/s. Peak memory 339.8 GiB through the 128K start. Speed only, no answer grading. The middle of 5 runs. Max fans. 22 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, six engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, TensorFold main 2,745.5, oMLX 2,487.6, SiOQ 2,304.8. At 32K Ciru 4,716.6, TensorFold main 4,560.2, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, SiOQ 3,560.0. At 128K TensorFold main 4,916.9, Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, SiOQ 3,563.2. Decode in tok/s. At 4K Ciru 86.1, SiOQ 81.2, TensorFold main 80.7, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, SiOQ 80.0, TensorFold main 76.3, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, SiOQ 78.8, TensorFold main 74.9, botdevhq fork 69.7, oMLX 60.0, mlx-serve 59.6.](findings/90_dsv41_1214_sioq_098/chart_state_mixed.png)

</details>

### 89. [TensorFold 1.4.9 reads DeepSeek V4.1 Flash 1214 prompts 2.0 to 2.4 times as fast as 1.4.5, and the unreleased main commit 2f2833be reads a 128K prompt at 4,916.9 tok/s](findings/89_dsv41_1214_tensorfold_149_main)

Runs of 24 Dec 2026. On mixed text with DeepSeek's sampler, TensorFold 1.4.9 read prompts at 2,358.8, 3,581.1 and 3,639.6 tok/s at 4K, 32K and 128K, against 1,173.6, 1,522.0 and 1,519.4 on 1.4.5 the same night. 3,639.6 / 1,519.4 = 2.4. The unreleased main commit `2f2833be` read them at 2,745.5, 4,560.2 and 4,916.9. Decode at 4K was 80.7 (main), 81.0 (1.4.9) and 71.0 (1.4.5) tok/s, with overlapping ranges. With 8 users the totals were 105.6, 94.4 and 69.4 tok/s. Peak memory through a 128K start was 342.7, 331.5 and 319.9 GiB. DeepSeek's own weights, so no KL. The middle of 5 runs. Max fans. 24 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, seven engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, TensorFold main 2,745.5, oMLX 2,487.6, TensorFold 1.4.9 2,358.8, SiOQ 2,023.6. At 32K Ciru 4,716.6, TensorFold main 4,560.2, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, TensorFold 1.4.9 3,581.1, SiOQ 3,210.4. At 128K TensorFold main 4,916.9, Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, TensorFold 1.4.9 3,639.6, SiOQ 3,255.3. Decode in tok/s. At 4K Ciru 86.1, SiOQ 84.6, TensorFold 1.4.9 81.0, TensorFold main 80.7, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, TensorFold main 76.3, TensorFold 1.4.9 75.7, SiOQ 74.9, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, TensorFold main 74.9, SiOQ 73.5, TensorFold 1.4.9 70.8, botdevhq fork 69.7, oMLX 60.0, mlx-serve 59.6.](findings/89_dsv41_1214_tensorfold_149_main/chart_state_mixed.png)

</details>

### 88. [Mistral 5 Nano writes 96.6 tok/s on mlx-serve 26.12.6, and 55.9 with its drafting switched off](findings/88_mistral5_nano_mlxserve_26126)

Runs of 23 Dec 2026. Mistral's own files of Mistral 5 Nano Preview wrote mixed text at 96.6, 94.3 and 83.3 tok/s on mlx-serve 26.12.6 at its defaults, with 4K, 32K and 128K prompts. With all drafting off, `--no-pld --no-mtp`, they wrote 55.9, 54.0 and 50.9. 96.6 / 55.9 = 1.7. Prefill was the same either way, about 4,200 tok/s at 4K. `--no-pld` alone changed nothing I could measure. The server log shows prompt lookup still drafting inside the MTP path. Peak memory 101.5 GiB through a start. The maker's weights, so no KL. The middle of 5 runs. Stock fans. 23 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Mistral 5 Nano on mlx-serve 26.12.6, no drafting against defaults. Prefill on the left is 4,119.0 and 4,222.6 tok/s at 4K, 3,948.9 and 3,955.7 at 32K, 2,686.5 and 2,685.0 at 128K. Decode on the right is 55.9 and 96.6 tok/s at 4K, 54.0 and 94.3 at 32K, 50.9 and 83.3 at 128K. Each side has its own scale.](findings/88_mistral5_nano_mlxserve_26126/chart_mixed.png)

</details>

### 87. [Muse Glimmer 1.5 30B at 6 bits writes 78.4 to 82.5 tok/s on oMLX 0.8.8, where 0.8.7 wrote 56.9 the same hour](findings/87_muse_glimmer15_omlx_088)

Runs of 22 Dec 2026. Xylolabs' 6-bit MLX pack of Muse Glimmer 1.5 30B wrote mixed text at 82.5 and 78.4 tok/s on two starts of oMLX 0.8.8 at a 4K prompt, with Meta's DFlash-2 draft model. oMLX 0.8.7 wrote 56.9 on the same pack and prompts the same hour. 58.4 at 32K and 52.0 at 128K. The 8-bit pack wrote 48.1 and 63.6 on two 0.8.8 starts, so it does not hold 50. KL 0.0042 and 0.0012 against Meta's BF16 by the packs' author. Peak memory 30.6 GiB at 4K and 35.2 GiB at 128K. The middle of 5 runs. Max fans, no throttling. 22 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 6-bit on oMLX 0.8.8 with DFlash. Prefill on the left is 1,827.9 tok/s at 4K, 1,904.1 at 32K and 1,617.1 at 128K. Decode on the right is 78.4 tok/s at 4K, 58.4 at 32K and 52.0 at 128K. Each side has its own scale.](findings/87_muse_glimmer15_omlx_088/chart_mixed.png)

</details>

### 86. [Muse Glimmer 1.5 30B at 6 bits writes 58.0 to 69.9 tok/s on oMLX 0.8.7, where Meta's full-size files write 37.4](findings/86_muse_glimmer15_6bit_omlx_087)

Runs of 21 Dec 2026. Xylolabs' 6-bit MLX pack of Muse Glimmer 1.5 30B on oMLX 0.8.7 with Meta's DFlash-2 draft model wrote mixed text at 69.9 tok/s at a 4K prompt, 58.0 on a second start, 52.0 at 32K and 49.2 at 128K. Meta's BF16 files wrote 37.4 the same morning and the 8-bit pack 46.1. mlx-lm 0.32.2 wrote 32.6 on the same 6-bit pack with no draft model. KL 0.0042 against Meta's BF16 by the pack's author. Peak memory 30.5 GiB at 4K and 32.4 GiB at 128K. Meta's card gives the model 74.1 on DeepSWE v1.1. The middle of 5 runs. Max fans, no throttling. 21 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 6-bit on oMLX 0.8.7 with DFlash. Prefill on the left is 1,795.3 tok/s at 4K, 1,843.8 at 32K and 1,572.9 at 128K. Decode on the right is 69.9 tok/s at 4K, 52.0 at 32K and 49.2 at 128K. Each side has its own scale.](findings/86_muse_glimmer15_6bit_omlx_087/chart_mixed.png)

</details>

### 85. [Three engine updates on DeepSeek V4.1 Flash 1214. TensorFold 1.4.5 is faster at 128K, and botdevhq's mlx-serve fork with DSpark drafts on writes faster than stock mlx-serve as run without them](findings/85_dsv41_1214_updates_1218)

Runs of 18 Dec 2026. On mixed text with DeepSeek's sampler at a 128K prompt, the six engines wrote, first to last, Ciru RCS beta.34 83.9, SiOQ `5747778c` 73.5, botdevhq/mlx-serve `botdev.4` 69.7, TensorFold 1.4.5 68.3, oMLX 0.8.5 60.0 and mlx-serve 26.12.4 59.6 tok/s. Ciru is an unreleased build from finding 84. The fork, at its pack card's settings with DSpark drafts on, wrote 1.16 times stock mlx-serve on mixed text at 32K and 1.11 to 1.18 times on code at 4K. Stock ran in finding 82 at its defaults, which leave DSpark off, so part of that gap may be DSpark and not the fork's code. The fork read prompts 1.01 to 1.04 times as fast, at up to 4,626.8 tok/s, second only to Ciru. TensorFold 1.4.5 wrote 1.11 to 1.28 times 1.4.2 at 128K and about the same elsewhere. SiOQ `5747778c` matched `2f5b8c1e` within 0.91 to 1.08. The middle of 5 runs. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 18 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, six engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, oMLX 2,487.6, SiOQ 2,023.6, TensorFold 1,173.7. At 32K Ciru 4,716.6, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, SiOQ 3,210.4, TensorFold 1,521.7. At 128K Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, SiOQ 3,255.3, TensorFold 1,519.1. Decode in tok/s. At 4K Ciru 86.1, SiOQ 84.6, TensorFold 71.5, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, SiOQ 74.9, TensorFold 72.7, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, SiOQ 73.5, botdevhq fork 69.7, TensorFold 68.3, oMLX 60.0, mlx-serve 59.6.](findings/85_dsv41_1214_updates_1218/chart_state_mixed.png)

</details>

### 84. [DeepSeek V4.1 Flash 1214 on Ciru RCS beta.34 with INT8 off, an unreleased build, writes mixed text fastest of five engines](findings/84_dsv41_1214_ciru_rcs_beta34)

Runs of 17 Dec 2026. Ciru RCS 0.2.0-beta.34, an unreleased build, wrote mixed text at 86.1, 84.3 and 83.9 tok/s with DeepSeek's sampler at 4K, 32K and 128K prompts, the fastest of five engines at every size. The next best, SiOQ `2f5b8c1e`, wrote 81.3, 75.6 and 73.1. It read those prompts at 3,865.9, 4,716.6 and 4,731.5 tok/s, 1.15, 1.07 and 1.07 times mlx-serve 26.12.4, so its prefill lead is clear only at 4K. With 4 and 8 users at once it had the highest totals, 107.4 and 134.2 tok/s. INT8 was off by the maker's two switches, `RCS_PREFILL_INT8=0` and `RCS_IDX_INT8=0`, on DeepSeek's own FP8 and MXFP4 weights. The middle of 5 runs, the second of two starts. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 17 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, three engines. Prefill on the left, at 4K mlx-serve 3,368.5, SiOQ 2,008.8, Ciru 3,865.9 tok/s. At 32K mlx-serve 4,424.4, SiOQ 3,168.4, Ciru 4,716.6. At 128K mlx-serve 4,420.8, SiOQ 3,205.4, Ciru 4,731.5. Decode on the right, at 4K mlx-serve 63.4, SiOQ 81.3, Ciru 86.1 tok/s. At 32K 59.5, 75.6 and 84.3. At 128K 59.6, 73.1 and 83.9.](findings/84_dsv41_1214_ciru_rcs_beta34/chart_mixed.png)

</details>

### 83. [SiOQ v0.9.6 on DeepSeek V4.1 Flash 1214, prefill up 1.7 to 2.7 times](findings/83_dsv41_1214_sioq_096)

Runs of 16 Dec 2026. SiOQ `2f5b8c1e` reads prompts 1.7 to 2.7 times as fast as `651f0b37`, the version in finding 82. On mixed text with DeepSeek's sampler it read 2,008.8, 3,168.4 and 3,205.4 tok/s at 4K, 32K and 128K prompts, up from 1,161.9, 1,162.8 and 1,308.7. It wrote 81.3, 75.6 and 73.1 tok/s, against 75.4, 73.8 and 73.9 before. Its prefill now ranks third of the four engines in finding 82, behind mlx-serve 26.12.4 and oMLX 0.8.5. With 4 and 8 users at once it had the highest totals of the four, 92.2 and 108.1 tok/s. One of its 40 replies in the 8 user rounds came back empty. The middle of 5 runs from one start at each size. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 16 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user. Grey is 651f0b37 from 15 Dec, colour is 2f5b8c1e from 16 Dec. Prefill on the left, at 4K 1,161.9 and 2,008.8 tok/s, at 32K 1,162.8 and 3,168.4, at 128K 1,308.7 and 3,205.4. Decode on the right, at 4K 75.4 and 81.3 tok/s, at 32K 73.8 and 75.6, at 128K 73.9 and 73.1.](findings/83_dsv41_1214_sioq_096/chart_mixed.png)

</details>

### 82. [DeepSeek V4.1 Flash 1214 on four engines, the same lossless weights](findings/82_dsv41_1214_four_engines)

Runs of 15 Dec 2026. On mixed text with DeepSeek's sampler, SiOQ wrote fastest, at 75.4, 73.8 and 73.9 tok/s at 4K, 32K and 128K prompts. mlx-serve 26.12.4 read prompts fastest, at 3,368.5, 4,424.4 and 4,420.8 tok/s, about 3 to 4 times SiOQ and TensorFold. TensorFold 1.4.2 was second in decode, and oMLX 0.8.5 second in prefill. With 8 users at once, oMLX had the highest total, 91.6 tok/s, and with 4 users mlx-serve did, 81.0 tok/s. SiOQ is an unreleased branch, gilby/TensorFold `sioq-v093` at `651f0b37`. The middle of 5 runs from one start at each size. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 15 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user. Prefill on the left, at 4K mlx-serve 3,368.5, oMLX 2,487.6, TensorFold 1,173.8, SiOQ 1,161.9 tok/s. At 32K mlx-serve 4,424.4, oMLX 3,909.6, TensorFold 1,522.9, SiOQ 1,162.8. At 128K mlx-serve 4,420.8, oMLX 3,973.9, TensorFold 1,519.5, SiOQ 1,308.7. Decode on the right, at 4K SiOQ 75.4, TensorFold 75.3, mlx-serve 63.4, oMLX 61.6 tok/s. At 32K SiOQ 73.8, TensorFold 70.1, oMLX 61.4, mlx-serve 59.5. At 128K SiOQ 73.9, oMLX 60.0, mlx-serve 59.6, TensorFold 59.5.](findings/82_dsv41_1214_four_engines/chart_mixed.png)

</details>

### 79. [Qwen4 35B-A3B at 8 bits on MTPLX 3.0.1 writes greedy code at up to 299.1 tok/s](findings/79_qwen4_35b_8bit_mtplx_301)

Runs of 14 Dec 2026. Qwen4 35B-A3B Optimized Quality, 8-bit, lossless, on MTPLX 3.0.1. Greedy code wrote 299.1 tok/s at a 1K prompt, thinking off. Mixed text wrote 195.7, 173.8 and 174.8 tok/s at 4K, 32K and 128K with thinking on, and 143.9, 140.2 and 125.1 with thinking off, where the sampler's presence penalty switches the DFlash2 draft model off. KL 0.0213 against BF16 by the pack's author. Peak memory 131.0 GiB. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart of greedy code on Qwen4 35B-A3B, replies of up to 2,048 tokens. oMLX 0.8.5 at 4 bits, then MTPLX 3.0.1 at 8 bits. Prefill on the left is 4,436.8 and 4,704.9 tok/s at 1K, 9,881.7 and 8,914.6 at 4K. Decode on the right is 252.7 and 299.1 tok/s at 1K, 228.8 and 291.7 at 4K. Each side has its own scale.](findings/79_qwen4_35b_8bit_mtplx_301/chart_greedy_code.png)

</details>

### 78. [MTPLX 3.0.1 writes Qwen3.8 Flash Next 1.16 to 1.41 times as fast as 2.13.3](findings/78_mtplx_2133_vs_301_flash_next)

Runs of 14 Dec 2026. Qwen3.8 Flash Next Optimized Quality, 8-bit, lossless. MTPLX 3.0.1 wrote mixed text at 98.8, 93.6 and 99.3 tok/s at 4K, 32K and 128K prompts, 2.13.3 at 76.9, 80.5 and 70.6. 3.0.1 was ahead in all 110 decode pairs and read prompts of 4K and longer 1.33 to 1.45 times as fast. Each version stored the n-gram table by its own default. 5 runs a cell on 2.13.3, 10 on 3.0.1. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Qwen3.8 Flash Next 8-bit on one Mac Studio M5 Ultra 512 GB. Prefill on the left, 2.13.3 then 3.0.1, is 3,277.5 and 4,489.6 tok/s at 4K, 3,468.0 and 4,629.5 at 32K, 3,355.5 and 4,568.4 at 128K. Decode on the right is 76.9 and 98.8 tok/s at 4K, 80.5 and 93.6 at 32K, 70.6 and 99.3 at 128K. Each side has its own scale.](findings/78_mtplx_2133_vs_301_flash_next/chart_mixed.png)

</details>

### 77. [Qwen3.8 Flash Next at 8 bits on MTPLX writes mixed text at 93 to 100 tok/s out to a 128K prompt](findings/77_flash_next_8bit_mtplx_301)

Runs of 14 Dec 2026. Qwen3.8 Flash Next Optimized Quality, 8-bit, on MTPLX 3.0.1. Mixed text with the own sampler wrote 97.8, 93.4 and 99.7 tok/s at 4K, 32K and 128K prompts, and greedy code 128.7, 116.1 and 111.8. Prefill about 4,490 to 4,860 tok/s. At temperature 0, 50 of 50 fixed prompts repeated five times out of five. Peak memory 192.0 GiB. No published KL for this pack. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only. Qwen3.8 Flash Next 8-bit on MTPLX 3.0.1, one Mac Studio M5 Ultra 512 GB, the middle of 5 runs a bar. Prefill on the left is 4,509.0 tok/s at 4K, 4,629.1 at 32K and 4,538.2 at 128K. Decode on the right is 97.8, 93.4 and 99.7 tok/s. Each side has its own scale.](findings/77_flash_next_8bit_mtplx_301/chart_mixed.png)

</details>

### 76. [GLM-5.3 Flash at 8 bits on mlx-serve writes mixed text at 42 to 45 tok/s out to a 128K prompt](findings/76_glm53_flash_oq8_mlxserve_26124)

Runs of 14 Dec 2026. GLM-5.3 Flash oQ8, 318.7 GiB, on mlx-serve 26.12.4 with its default MTP drafts. Mixed text with the own sampler wrote 45.1, 44.0 and 42.4 tok/s at 4K, 32K and 128K prompts, and greedy code 53.0, 48.6 and 48.2. Prefill about 1,790 to 2,100 tok/s. At temperature 0, 50 of 50 fixed prompts repeated five times out of five. Peak memory 345.3 GiB. No published KL for this pack. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

### 75. [GLM-5.3 Flash EXLR8 on Tessera, a closer copy of the model at 67.2 tok/s on greedy code](findings/75_tessera_glm53_flash_exlr8)

Runs of 14 Dec 2026. Kindling AI's GLM-5.3 Flash recipe for a 512 GB Mac Studio, EXLR8 bit429 on Tessera 0.7.6. Greedy code wrote 67.2, 62.6 and 71.8 tok/s at 4K, 32K and 128K prompts, and mixed text with the recipe's sampler 53.4, 48.5 and 46.5. Prefill about 1,190 to 1,360 tok/s. Published KL 0.0439 against BF16. At temperature 0, 29 of 50 fixed prompts repeated five times out of five. Peak memory 185.7 GiB. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only. GLM-5.3 Flash EXLR8 bit429 on Tessera 0.7.6, one Mac Studio M5 Ultra 512 GB, the middle of 5 runs a bar. Prefill on the left is 1,211.8 tok/s at 4K, 1,351.7 at 32K and 1,185.5 at 128K. Decode on the right is 53.4, 48.5 and 46.5 tok/s. Each side has its own scale.](findings/75_tessera_glm53_flash_exlr8/chart_mixed.png)

</details>

### 74. [Full GLM-5.3 4-bit on my own engine holds 42.8 tok/s at a 128K prompt](findings/74_glm53_own_engine_long_prompts)

Runs of 13 Dec 2026. glm53-m5-ultra opt-v8b, my own engine, on full GLM-5.3 4-bit at 4K, 32K and 128K prompts. Greedy code wrote 46.9, 44.1 and 42.8 tok/s, and mixed text with the own sampler 38.8, 38.6 and 37.8. Prefill about 1,020 tok/s at 4K and about 860 at 128K, first token of a cold 128K prompt at about 142 s. Peak memory 395.6 GiB at 4K and 406.6 GiB at 128K. The middle of 5 runs from one start. Max fans, with throttling in 69.5% of the start. 13 Dec 2026.

### 73. [Full Hy4 holds about 19 to 21 tok/s out to a 128K prompt on one Mac, with oMLX 0.8.4](findings/73_hy4_long_prompts_omlx_084)

Runs of 13 Dec 2026. Full Hy4 oQ4h at 4K, 32K and 128K prompts on oMLX 0.8.4. Greedy code wrote 21.1, 20.8 and 19.2 tok/s, and mixed text with the own sampler 17.4, 16.6 and 16.2. Prefill about 590 to 690 tok/s, so a cold 128K prompt reached its first token in about 3.5 minutes. Peak memory rose from 427.3 GiB at 4K to 459.7 GiB at 128K. The middle of 5 runs from one start. One reply at 128K broke off. Max fans. 13 Dec 2026.

### 72. [Qwen3.8 Flash Next 4-bit writes about 195 tok/s at a 128K prompt on TensorFold 1.4.2](findings/72_qwen38_flash_next_long_prompts)

Runs of 13 Dec 2026. Qwen3.8 Flash Next 4-bit at 4K, 32K and 128K prompts on TensorFold 1.4.2. Greedy code wrote 203.7, 188.1 and 195.3 tok/s, and mixed text with the own sampler 152.7, 148.8 and 148.8. Prefill about 4,300 to 4,540 tok/s at 32K and 128K, so a cold 128K prompt reached its first token in about 30.4 s. Peak memory 132.7 GiB. The middle of 10 runs over two passes. Max fans, with throttling in both starts. 13 Dec 2026.

### 71. [GLM-5.3 Flash 4-bit holds its speed out to a 128K prompt, on TensorFold 1.4.2 and on oMLX 0.8.5](findings/71_glm53_flash_long_prompts)

Runs of 13 Dec 2026. GLM-5.3 Flash 4-bit at 4K, 32K and 128K prompts on the two engines of its row. TensorFold 1.4.2 with the DFlash2 draft model wrote 100.4, 94.7 and 99.4 tok/s on greedy code. oMLX 0.8.5 wrote 84.3, 80.5 and 75.9, as reasoning text. oMLX read the prompt faster, about 2,300 tok/s against about 2,000, so a cold 128K prompt reached its first token in 52.7 s against 61.2 s. Peak memory 181.7 and 178.2 GiB. The middle of 10 runs over two passes, one beside a 170 MiB/s download, which did not move the figures. Max fans, with throttling in the 128K starts. 13 Dec 2026.

### 70. [Amazon Ergo 1.1T, SiOQ 3.43 bpw, on one Mac, 49.1 tok/s on greedy code and 22.5 on mixed text at a 4K prompt](findings/70_ergo_sioq_343)

Runs of 13 Dec 2026. The SiOQ 3.43 bpw pack of Amazon Ergo on the sioq branch of gilby/TensorFold's mlx_tf with the DSpark drafter and the card's own settings. At a 4K prompt it wrote 49.1 tok/s on greedy code and 22.5 with the model's own sampler on mixed text, the middle of 5 runs from one start, and read the prompt at about 527 tok/s. At 32K it wrote 30.0 and 17.5. At 128K, with a context the card does not list, 18.1 and 9.9. Peak memory 446.2 GiB. Its author's KL is 0.0342 against BF16. Every row good, no throttling, max fans. 13 Dec 2026.

### 69. [oMLX 0.8.5 writes 1.05 to 1.09 times as fast as 0.8.0 on DeepSeek V4.1 Flash oQ4e, and its first token comes later](findings/69_dsv41_oq4e_omlx_085)

Runs of 13 Dec 2026. oMLX 0.8.5 with its kernels on DeepSeek V4.1 Flash 1017 oQ4e-mtp, beside 0.8.0 on the same morning. It wrote 59.9 tok/s on mixed text and 74.4 to 83.7 on greedy code, faster in 105 of 120 pairs, middle pair ratios 1.05 to 1.09 over six tests. Its first token came later, 0.82 s against 0.66 s at a cold 1K prompt and 0.03 to 0.08 s later at 4K. The text changed between releases. Each release repeats its own answers, and the two agree on 1 of 50 fixed short prompts. Every reply was answer text. At a cold 128K prompt 0.8.5 still wrote 75.1 tok/s on greedy code and read the prompt at about 4,040 tok/s. Peak memory 403.4 to 405.6 GiB. Max fans, one user, 13 Dec 2026.

### 68. [On full Hy4 oQ4h, oMLX 0.8.5 with drafts on wrote one token a reply. 0.8.4 wrote 18.0 tok/s](findings/68_hy4_oq4h_omlx_085)

Runs of 12 and 13 Dec 2026. oMLX 0.8.5 and 0.8.4 with their kernels on full Hy4 oQ4h, the oMLX author's own pack, side by side. With Lightning MTP on, 0.8.5 answered every request with one token, 285 of 285 on one start and 34 of 34 on another, and its log printed "[compile] Attempting to compile a function with uncaptured inputs is not allowed" once a request. 0.8.4 with the same settings wrote 18.0 tok/s on mixed text and 20.9 to 24.3 on greedy code. With MTP off both wrote 12.8 tok/s and were level. Hy4-flash and the GLM-5.3 packs draft normally on 0.8.5 here. The page keeps 0.8.4 for this pack, now on max fans. Peak memory 427.9 GiB. Max fans, one user, 12 and 13 Dec 2026.

### 67. [oMLX 0.8.5 is 1.08 to 1.14 times as fast as 0.8.3 on Hy4-flash oQ4h, and its greedy answers changed](findings/67_hy4_flash_oq4h_omlx_085)

Runs of 12 Dec 2026. oMLX 0.8.5 with its kernels on Hy4-flash oQ4h, the oMLX author's own pack, beside 0.8.3 on the same day. It wrote 56.7 tok/s on mixed text and 72.1 to 85.6 on greedy code, faster in 111 of 120 pairs, middle pair ratios 1.08 to 1.14 over six tests. A cold 4K prompt read at 2,479.3 to 2,552.6 tok/s, 1.10 to 1.11 times 0.8.3. The text changed between releases. Each release repeats its own answers, and the two agree on 15 of 50 fixed short prompts. Every reply was answer text. Peak memory 128.2 to 128.3 GiB. Max fans, one user, 12 Dec 2026.

### 66. [TensorFold 1.4.2 on GLM-5.3 Flash oQ4e, the pack's own drafts beside the DFlash2 draft model](findings/66_glm53_flash_oq4e_tensorfold_142)

Runs of 12 Dec 2026. TensorFold 1.4.2 on GLM-5.3 Flash oQ4e, a pack made for oMLX, with the pack's own MTP drafts and with the DFlash2 draft model. It wrote 66.9 to 67.1 tok/s on mixed text and 77.4 to 86.4 on greedy code. DFlash2 was a little faster on greedy code, middle pair ratios 1.05 to 1.08 on three of four tests, and level on the sampler tests. A cold 4K prompt read at about 1,975 tok/s with either. 250 of 250 short greedy answers match between the two. Every reply was answer text. Peak memory 181.1 to 184.2 GiB. TensorFold's lines for this pack move from 1.3.4 on stock fans to 1.4.2 on max fans. Max fans, one user, 12 Dec 2026.

### 65. [oMLX 0.8.5 writes level with 0.8.3 on GLM-5.3 Flash oQ4e and reads the prompt 1.07 to 1.10 times as fast](findings/65_glm53_flash_oq4e_omlx_085)

Runs of 12 Dec 2026. oMLX 0.8.5 with its kernels on GLM-5.3 Flash oQ4e, the oMLX author's own pack, beside 0.8.3 on the same day. It wrote 67.5 tok/s on mixed text and 71.7 to 80.8 on greedy code. Middle pair ratios 0.99 to 1.08 over six tests and 120 pairs, which I read as level. A cold 4K prompt read at 2,258.8 to 2,340.9 tok/s, 1.07 to 1.08 times 0.8.3, and a 1K prompt 1.10 times. 250 of 250 short greedy answers match. Every timed reply was reasoning text on both releases. Peak memory 177.9 to 178.4 GiB. The oMLX lines for this pack move from 0.8.3 on stock fans to 0.8.5 on max fans. Max fans, one user, 12 Dec 2026.

### 64. [oMLX 0.8.5 writes level with 0.8.1 on GLM-5.3 Flash 4-bit and reads the prompt a little faster](findings/64_glm53_flash_omlx_085)

Runs of 12 Dec 2026. oMLX 0.8.5 with its kernels on GLM-5.3 Flash 4-bit, the TensorFold pack, beside 0.8.1 on the same day. It wrote 80.4 tok/s on mixed text and 83.0 to 89.1 on greedy code. Middle pair ratios 0.97 to 1.04 over six tests and 120 pairs, which I read as level. A cold 4K prompt read at 2,183.5 to 2,291.9 tok/s, 1.03 to 1.05 times 0.8.1. 250 of 250 short greedy answers match. Every timed reply was reasoning text on both releases. Peak memory 174.8 to 174.9 GiB. The oMLX lines for this build move from 0.8.1 on stock fans to 0.8.5 on max fans. Max fans, one user, 12 Dec 2026.

### 63. [Full GLM-5.3 4-bit, my own engine and oMLX 0.8.5 on the same day](findings/63_glm53_own_engine_vs_omlx_085)

Runs of 12 Dec 2026. The same-day pair finding 60 lacked. On full GLM-5.3 4-bit with the Inferencer Labs draft head, my engine glm53-m5-ultra opt-v8b wrote 39.5 tok/s on mixed text and 48.0 to 51.7 on greedy code. oMLX 0.8.5 with its kernels wrote 26.0 and 27.9 to 34.9 on the same prompts. Mine was faster in 120 of 120 pairs, middle pair ratios 1.41 to 1.71. Not equal in every setting. Mine is a profile tuned for this model at context 32,768, oMLX ran its release defaults with drafts on. One engine is my own. Max fans, one user, 12 Dec 2026.

### 62. [TensorFold 1.4.2 writes level with 1.3.4 on DeepSeek V4.1 Flash, the maker's own files](findings/62_dsv41_tensorfold_142)

Runs of 12 Dec 2026. TensorFold 1.4.2 against 1.3.4 on DeepSeek V4.1 Flash 1017, the maker's own files, run new, old, old, new at max fans. 1.4.2 wrote 108.6 tok/s on greedy code and 73.4 on mixed text with its own sampler. Middle pair ratios run 1.00 to 1.05 over six tests and 120 pairs, which I read as level. Reading a 4K prompt is level at about 1,170 tok/s, and a 64K prompt reads at 1,541.0 tok/s on 1.4.2. 250 of 250 short greedy answers match. The summary line moves from 1.3.4 on stock fans to 1.4.2 on max fans.

### 61. [Amazon Ergo 1.1T, FITQ 3.31 bpw, on one Mac, 31.1 tok/s on mixed text and up to 51.8 on code](findings/61_ergo_fitq_331)

Runs of 12 Dec 2026. The FITQ 3.31 bpw pack of Amazon Ergo on botdevhq's fork of TensorFold's mlx_tf with the DSpark drafter. It wrote 31.1 tok/s with the model's own sampler on mixed text and 43.9 to 51.8 tok/s on greedy code, the middle of 10 runs over two starts. Peak memory 443.0 GiB. Its author's KL is 0.0137 against Amazon's MXFP8 files. Four of 40 greedy replies ended early with a tool-call finish, and the GPU was throttled about 3% of each long start at max fans. 12 Dec 2026. Added 13 Dec, at 32K and 128K prompts greedy code wrote 40.1 and 35.9 tok/s, the middle of 5 runs.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Amazon Ergo 1.1T, FITQ 3.31 bpw, on one Mac Studio M5 Ultra 512 GB, thinking off, the middle of 10 runs a bar. Mixed text 31.1. New code with the model's own sampler 44.3. Greedy code at a 1K prompt 43.9 and at 4K 45.2. Greedy code with replies up to 2,048 tokens, 45.4 at 1K and 51.8 at 4K.](findings/61_ergo_fitq_331/chart_write.png)

</details>

### 60. [Full GLM-5.3 4-bit on my own engine, 39.0 tok/s on mixed text and up to 51.9 on code](findings/60_glm53_own_engine_optv8b)

Runs of 12 Dec 2026. My own engine for full GLM-5.3 4-bit, glm53-m5-ultra at profile opt-v8b, on the same harness as every other engine here. It wrote 39.0 tok/s with the model's own sampler on mixed text and 47.6 to 51.9 tok/s on greedy code, the middle of 10 runs over two starts. The summary's oMLX lines on the same weights were 23.4 to 25.0 tok/s on older oMLX releases with stock fans, so not like for like. Finding 63 has the same-day pair. Peak memory 396.0 GiB. Max fans, one user, 12 Dec 2026.

### 59. [TensorFold 1.4.2 reads GLM-5.3 Flash prompts 1.75 times as fast, and writes level on three builds](findings/59_tensorfold_142_refresh)

Runs of 10 and 12 Dec 2026. TensorFold 1.4.2 against the release each summary line held, run new, old, old, new at max fans. On GLM-5.3 Flash 4-bit it read a cold 4K prompt at 2,034.0 tok/s against 1,159.4 on 1.3.8, 1.41 to 1.75 times as fast, 80 of 80 pairs. Writing speed showed no change I can call on GLM-5.3 Flash, Qwen3.8 27B or Hy4-flash, with one Hy4-flash test of six at 0.94 beside a disk copy of mine. 750 of 750 short greedy answers match. The summary moves the three builds to 1.4.2 and gains a quality column.

### 58. [Qwen4-35B-A3B on Magnitude 0.3.24, 81.9 tok/s on mixed text and up to 162.2 on code](findings/58_qwen4_35b_a3b_magnitude_0324)

Runs of 10 Dec 2026. Qwen4-35B-A3B NVFP4 wrote 81.9 tok/s with its own sampler on mixed text at a 4K prompt and 162.2 tok/s on greedy code at a 1K prompt with 2,048-token replies, the middle of 10 runs over two starts. It read a 64K prompt in 28.12 s. Magnitude cli 0.3.24 with its inference program started directly, not through magnitude serve, which did not start in my no-internet sandbox. Max fans, thinking off.

### 57. [TensorFold 1.4.1 against 1.3.8, level on two builds and faster on Flash Next TFQ3](findings/57_tensorfold_141_refresh)

Runs of 9 Dec 2026. TensorFold 1.4.1 against the 1.3.8 keg, run new, old, old, new on one morning at max fans. Qwen3.8 Flash Next TFQ3 wrote 1.04 to 1.14 times as fast, 111 of 120 pairs, greedy code at 1K from 180.3 to 201.5 tok/s. Qwen3.8 27B and Flash Next 4-bit showed no change I can call, middle pair ratios 0.97 to 1.07. 750 of 750 short greedy answers match. The summary moves each rerun setup to 1.4.1.

### 56. [Qwen4-35B-A3B on oMLX 0.8.5, 192.2 tok/s on mixed text and up to 251.0 on code](findings/56_qwen4_35b_a3b_omlx_085)

Runs of 5 Dec 2026. Qwen4-35B-A3B oQ4e wrote 192.2 tok/s with its own sampler on mixed text at a 4K prompt and 251.0 tok/s on greedy code at a 1K prompt, the middle of 10 runs over two starts. It read a 64K prompt in 6.76 s. With 8 users at once and drafts off it wrote 388.7 tok/s in total. oMLX 0.8.5, max fans, thinking off.

### 55. [Inkling 2 Mini on oMLX 0.8.5 against 0.8.4, same writing speed, prompt read 2 to 6% faster, same text](findings/55_inkling2_mini_omlx_085)

Runs of 4 Dec 2026. oMLX 0.8.5 against 0.8.4 on Inkling 2 Mini, run new, old, old, new on one evening at max fans. Three setups, oQ4e with no thinking field and with thinking off and oQ3e with thinking off. Writing speed was level, 119 of 240 same-prompt pairs faster and middle ratios 0.97 to 1.04 over 12 tests. The prompt read 2 to 6% faster, 221 of 240 pairs. 100 of 100 short greedy replies match 0.8.4 on each setup. The summary moves each rerun setup to 0.8.5.

### 54. [Amazon Ergo, 1.1 trillion parameters, runs on one M5 Ultra 512 GB](findings/54_ergo_tensorfold_main)

Runs of 4 Dec 2026. Ergo-TFQ-Balanced, 426.4 GiB, wrote 5.9 tok/s and read the prompt at 28.4 tok/s with the model's own sampler on mixed text at a 4K prompt, so the first word took 168.0 s. TensorFold's engines/mlx_tf, main at fabe4c2f, not in a release yet. Max fans, one user, no drafts, thinking off. The first requests of a start fail, and indentation comes back as the character U+2581.

### 53. [TensorFold 1.3.8 against 1.3.7 on four builds, level](findings/53_tensorfold_138_refresh)

Runs of 3 and 4 Dec 2026. TensorFold 1.3.8 against the 1.3.7 keg, run new, old, old, new on one morning at max fans. Qwen3.8 27B, Qwen3.8 Flash Next 4-bit and TFQ3 and GLM-5.3 Flash showed no change I can call, middle pair ratios 0.94 to 1.07 over 24 tests. The 0.94 was one Qwen3.8 27B test. I ran it again with six fresh starts and it read 0.97, 37 of 90 pairs faster. 1,000 of 1,000 short greedy answers match. The summary moves each rerun setup to 1.3.8.

### 52. [Inkling 2 Mini on Rapid-MLX 1.1.3, 1.5 times as fast as 1.1.1](findings/52_inkling2_mini_rapidmlx_113)

Runs of 2 Dec 2026. Rapid-MLX 1.1.3 wrote Inkling 2 Mini 4-bit at 76.5 tok/s against 1.1.1's 51.2, on greedy code at a 1K prompt with 2,048-token replies. It was faster on 20 of 20 same-prompt pairs, middle ratio 1.48. Every test read the same way, 20 of 20 pairs and 1.44 to 1.50 times. The text changed. 10 of 100 short greedy replies match across releases, while each release matches itself across its two starts, 100 of 100.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini 4-bit writing speed on Rapid-MLX 1.1.1 and 1.1.3. Greedy code 51.2 and 76.5 tok/s. Sampled code 51.3 and 76.6. Sampled mixed 52.8 and 76.3.](findings/52_inkling2_mini_rapidmlx_113/chart_write.png)

</details>

### 51. [Peak memory of every best setup, and which Mac Studio holds it](findings/51_peak_memory)

Runs of 1 Dec 2026. Inkling 2 Mini peaked at 19.0 to 39.3 GiB on all ten setups and Qwen3.8 27B 4-bit at 65.1, so a 96 GB Mac Studio holds them. Qwen3.8 Flash Next, Hy4-flash and GLM-5.3 Flash peaked at 107.0 to 177.8 GiB and need 256 GB. GLM-5.3, Hy4 and DeepSeek V4.1 Flash took 397.5 to 475.3 GiB and need 512 GB. Every picture and video line measured fits 256 GB, at 11.3 to 125.0 GiB. Mac Studio M5 Ultra 512 GB, one cold start and one 4K prompt or one output each, 1 Dec 2026.

### 50. [Full Hy4 on one Mac with oMLX 0.8.4, 24.9 tok/s with its built-in drafts](findings/50_hy4_omlx_084)

Runs of 30 Nov 2026. oMLX 0.8.4 wrote full Hy4, 770B with 49B active, at 24.9 tok/s on greedy code at a 1K prompt with its built-in drafts on, and 13.2 with them off, 1.9 times. At 4K it was 22.7 against 12.7. The oMLX author's oQ4h build, 420.9 GiB. The oMLX community board shows the same range on an M5 Ultra 512 GB since 21 Nov.

### 49. [mlx-lm on MLX 0.32.5 against MLX 0.32.4, same writing speed, prompt read about 16% faster, 60 of 250 short answers differ](findings/49_mlxlm_on_mlx_0325)

Runs of 30 Nov and 4 Dec 2026. mlx-lm 0.32.2 with only MLX changed, 0.32.5 against 0.32.4, run new, old, old, new on one afternoon on Qwen3.8 27B 4-bit. Writing speed was level, middle pair ratio 1.00 on all six tests. The prompt read 15 to 18% faster, 116 of 120 pairs, and the first token came 13 to 15% sooner. 190 of 250 short greedy answers match and 60 differ. A second run on the macOS 26 wheels of 0.32.5 read the same and gave the same 250 answers, so the change is the MLX version, not the wheel build. On 4 Dec 2026 the baseline moved to MLX 0.32.5, and the three mlx-lm lines on the summary page are new.

### 48. [TensorFold 1.3.7 against 1.3.5 on four builds, level on Qwen, GLM-5.3 Flash a little faster](findings/48_tensorfold_137_refresh)

Runs of 30 Nov 2026. TensorFold 1.3.7 against the 1.3.5 keg, run new, old, old, new on one morning. Qwen3.8 27B, Qwen3.8 Flash Next 4-bit and Flash Next TFQ3 showed no change I can call, middle pair ratios 0.95 to 1.05. GLM-5.3 Flash leaned 3 to 7% faster on four 512-token tests, 66 of 80 pairs, and level at 2,048 tokens. 1,000 of 1,000 short greedy answers match. The summary moves each rerun setup to 1.3.7.

### 46. [mlx-serve 26.11.4, faster on Inkling 2 Mini and DeepSeek V4.1 Flash](findings/46_mlxserve_26114)

Runs of 28 Nov 2026. mlx-serve 26.11.4 wrote Inkling 2 Mini 8-bit at 200.9 tok/s against the pre-release's 151.6, on greedy code at a 1K prompt with 2,048-token replies, faster on 20 of 20 same-prompt pairs, middle ratio 1.32. With drafts off it was 1.05 to 1.07 times as fast on every pair. DeepSeek V4.1 Flash 1017 wrote 101.6 tok/s against 26.11.3's 90.8 on the same test, middle ratios 1.07 to 1.15 across nine tests on two setups. DeepSeek's greedy text changed, 65 of 250 short answers match across releases.

<details>
<summary>Chart</summary>

![Bar chart of writing speed on mlx-serve 26.11.4 against the release before it. Inkling 2 Mini greedy code 151.6 and 200.9 tok/s. Inkling 2 Mini sampled mixed 102.8 and 122.7. DeepSeek V4.1 Flash greedy code 90.8 and 101.6. DeepSeek V4.1 Flash sampled mixed 61.8 and 69.0.](findings/46_mlxserve_26114/chart_write.png)

</details>

### 45. [Qwen3.8 Flash Next on oMLX 0.8.4 against 0.8.3, no change I can call](findings/45_qwen38_flash_next_omlx_084)

Runs of 28 Nov 2026. oMLX 0.8.4 showed no speed change I can call against 0.8.3 on Qwen3.8 Flash Next, full weights, three starts a release on one evening. Greedy code at a 1K prompt, 49.4 tok/s on both. The model's own sampler on mixed text at 4K, 34.3 against 34.2. Middle pair ratios 1.00 to 1.01 on four tests. The greedy text changed, 44 of 100 short replies match across releases. The summary moves the default-depth setup to 0.8.4.

### 44. [Inkling 2 Mini on oMLX 0.8.4, 1.4 to 1.6 times as fast as 0.8.3](findings/44_inkling2_mini_omlx_084)

Runs of 27 Nov 2026. oMLX 0.8.4 wrote Inkling 2 Mini oQ4e at 165.3 tok/s against 0.8.3's 103.9, on greedy code at a 1K prompt with 2,048-token replies, faster on 20 of 20 same-prompt pairs, middle ratio 1.59. Three setups, oQ4e with no thinking field and with thinking off and oQ3e with thinking off, read the same way, 240 of 240 pairs and middle ratios 1.43 to 1.61. The greedy text changed, 8 to 18 of 100 short replies match across releases.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini oQ4e writing speed on oMLX 0.8.3 and 0.8.4. Greedy code 103.9 and 165.3 tok/s. Sampled code 87.2 and 124.3. Sampled mixed 84.6 and 119.4.](findings/44_inkling2_mini_omlx_084/chart_write.png)

</details>

### 43. [TensorFold 1.3.5's Qwen3.8 Flash Next TFQ3 met its card and wrote 0.73 to 0.83 times the 4-bit build's speed](findings/43_tensorfold_135_tfq3)

Runs of 26 and 27 Nov 2026. On TensorFold 1.3.5, Qwen3.8 Flash Next TFQ3 met its model card's speeds and wrote 0.73 to 0.83 times as fast as TensorFold's 4-bit MLX build at the card's setup. The 4-bit build was faster in 119 of 120 same-prompt pairs. TFQ3's files are 79.0 GiB against 105.5 GiB. Four fresh starts in the order TFQ3, 4-bit, 4-bit, TFQ3 on 27 Nov 2026, and the same order on 26 Nov gave 0.74 to 0.84.

### 42. [TensorFold 1.3.5 against 1.3.4 on four builds, no change I can call](findings/42_tensorfold_135_refresh)

Runs of 26 Nov 2026. TensorFold 1.3.5 showed no speed change I can call against the 1.3.4 keg on Qwen3.8 27B, Qwen3.8 Flash Next, GLM-5.3 Flash and Hy4-flash, all 4-bit, run new, old, old, new on one day. Pair ratios sat between 0.93 and 1.04, inside the spread between two starts of one release. 1,000 of 1,000 short greedy answers match. The summary moves each rerun setup to 1.3.5.

### 41. [Inkling 2 Mini on Rapid-MLX 1.1.1, 1.3 times as fast as 1.1.0](findings/41_inkling2_mini_rapidmlx_111)

Runs of 25 Nov 2026. Rapid-MLX 1.1.1 wrote Inkling 2 Mini 4-bit at 52.0 tok/s against 1.1.0's 40.1, on greedy code at a 1K prompt with 2,048-token replies. It was faster on 20 of 20 same-prompt pairs, middle ratio 1.30. Every test read the same way, 20 of 20 pairs and 1.30 to 1.35 times. The text changed. The 50 short greedy replies of 1.1.1 match none of 1.1.0's, 0 of 100, while each release matches itself across its two starts, 100 of 100.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini 4-bit writing speed on Rapid-MLX 1.1.0 and 1.1.1. Greedy code 40.1 and 52.0 tok/s. Sampled code 39.8 and 53.1. Sampled mixed 39.8 and 53.6.](findings/41_inkling2_mini_rapidmlx_111/chart_write.png)

</details>

### 40. [The code column, 17 models writing new code with their own sampler](findings/40_code_column)

Runs of 25 Nov 2026. A new column on the summary, how fast each model writes new code with its own recommended sampler, the setup closest to a coding agent. Qwen3.8 27B 4-bit on TensorFold 1.3.4 wrote 196.2 tok/s and Qwen3.8 Flash Next 4-bit 165.5. DeepSeek V4.1 Flash wrote 90.9 on TensorFold 1.3.4 and 69.2 on mlx-serve 26.11.3. Inkling 2 Mini wrote 127.2 on MTPLX 2.13.3, as reasoning text. 4K prompt, 512-token replies, middle of 5 runs.

### 39. [Inkling 2 Mini on MTPLX 2.13.3, the copy task 1.1 times as fast and new code level](findings/39_inkling2_mini_mtplx_2133)

Runs of 24 Nov 2026. On the copy task, where Inkling 2 Mini repeats code from its prompt, MTPLX 2.13.3 wrote 272.9 tok/s against 2.13.2's 238.7, at a 1K prompt with reasoning effort low and replies of up to 2,048 tokens. It was faster on 18 of 20 same-prompt pairs, middle ratio 1.12, and on 17 of 20 at a 4K prompt, 1.14. On new code and with the model's own sampler it was level, 154.7 against 153.2 and 127.4 against 124.0. The 50 short greedy replies match, 50 of 50. With thinking switched off it streamed no text, as 2.13.0 and 2.13.1 did.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini writing speed on MTPLX 2.13.2 and 2.13.3. Copy task 238.7 and 272.9 tok/s. New code 153.2 and 154.7. The model's own sampler 124.0 and 127.4.](findings/39_inkling2_mini_mtplx_2133/chart_write.png)

</details>

### 38. [Inkling 2 Mini on Strata 0.2.20, prompts up to 255K tokens, DSpark drafter on and off](findings/38_inkling2_mini_long_prompts_strata)

Runs of 24 Nov 2026. Strata 0.2.20 read a 255,376-token prompt in 207.1 s, 1,234 tok/s, on Inkling 2 Mini with Strata's own SQ-20 pack, and an 18,849-token one in 6.0 s, 3,117 tok/s. With the model's own sampler its DSpark drafter was slower than drafting off at every length, 12.2 against 18.6 tok/s at 242,129 tokens, on 25 of 25 pairs, as finding 30 found at 4K. On greedy code it was faster on 15 of 15 pairs where both replies ran full length, and on 19 of 25 over all replies.

<details>
<summary>Chart</summary>

![Bar chart of writing speed after the prompt for Inkling 2 Mini on Strata 0.2.20 with the model's own sampler on mixed text. At 20K, 40K, 82K, 163K and 242K tokens, drafting off wrote 51.9, 44.8, 34.7, 24.2 and 18.6 tok/s, and the DSpark drafter on wrote 34.1, 30.0, 22.6, 16.6 and 12.2 tok/s.](findings/38_inkling2_mini_long_prompts_strata/chart_write.png)

</details>

### 37. [Inkling 2 Mini on MTPLX 2.13.2, prompts near 1M tokens, draft head on and off](findings/37_inkling2_mini_long_prompts_mtplx)

Runs of 24 Nov 2026. MTPLX 2.13.2 read a 988,698-token prompt in 860.8 s, about 14 minutes, then wrote 29.0 tok/s with Inkling 2 Mini's draft head on. With the head off it read for 908.3 s and wrote 21.9. Greedy code, middle of 3 runs. At 18,852 tokens it read at 4,908 tok/s and wrote 122.3 and 85.3. The draft head was faster on all 56 same-text pairs.

<details>
<summary>Chart</summary>

![Bar chart of writing speed after the prompt for Inkling 2 Mini on MTPLX 2.13.2, greedy code. At 19K, 43K, 84K, 170K, 255K, 514K and 989K tokens, the draft head off wrote 85.3, 79.3, 71.0, 58.4, 49.3, 34.3 and 21.9 tok/s, and the draft head on wrote 122.3, 107.4, 98.6, 85.6, 75.3, 47.6 and 29.0 tok/s.](findings/37_inkling2_mini_long_prompts_mtplx/chart_write.png)

</details>

### 36. [MiniMax H3 video on h3.c main 8974cc05, antirez's engine in C and Metal, seconds per clip](findings/36_minimax_h3_video_h3c)

Runs of 24 Nov 2026. h3.c made a 5-second MiniMax H3 clip at 832 by 480 in 61.5 s at 4 steps, 103.3 s with its README's balanced preset and 170.0 s at its default 20 steps, on the maker's bf16 files. At 1344 by 768 it took 211.7 s at 4 steps, 413.0 s balanced, 749.3 s at 20 steps and 1760.6 s at the 50-step reference. At 4 steps a step cost 6.4 s at 832 by 480 by its own profile, against 6.1 s for mlx-serve 26.11.3 on its author's 8-bit pack. h3.c is at main 8974cc05, with no release.

<details>
<summary>Chart</summary>

![Bars of seconds per 5-second MiniMax H3 clip on h3.c main 8974cc05, lower is faster. At 832 by 480, 4 steps 61.5, the balanced preset 103.3, its 20-step defaults 170.0. At 1344 by 768, 211.7, 413.0 and 749.3.](findings/36_minimax_h3_video_h3c/chart_seconds.png)

</details>

### 35. [MiniMax-H3-Image on mlx-serve 26.11.3, Rapid-MLX 1.1.0 and TensorFold 1.3.4, seconds per picture](findings/35_minimax_h3_image_three_engines)

Runs of 24 Nov 2026. At 2048 by 2048, the model's own canvas, TensorFold 1.3.4 drew a MiniMax-H3-Image picture in 12.9 s, Rapid-MLX 1.1.0 in 13.3 s with 4-bit weights made at load, and mlx-serve 26.11.3 in 13.4 s on its author's 4-bit pack. At 4096 by 4096, mlx-serve took 51.8 s and TensorFold 76.0 s, and Rapid-MLX 1.1.0 refused that size. At 1024 and 2048 the three are within 0.5 s, too close to rank. mlx-serve loads the drawing model again for every picture, 4.8 s of its 13.4 s.

<details>
<summary>Chart</summary>

![Bars of seconds per MiniMax-H3-Image picture, lower is faster. At 1024 by 1024, mlx-serve 26.11.3 with its 4-bit pack 13.1, Rapid-MLX 1.1.0 with 4-bit at load 13.2, TensorFold 1.3.4 with bf16 13.4. At 2048 by 2048, 13.4, 13.3 and 12.9. At 4096 by 4096, mlx-serve 51.8, Rapid-MLX refused the size, TensorFold 76.0.](findings/35_minimax_h3_image_three_engines/chart_seconds.png)

</details>

### 34. [MiniMax H3 video on mlx-serve 26.11.3, round two, the 4-bit pack and HyperFlow H3 Flash, seconds per clip](findings/34_minimax_h3_video_mlxserve_round2)

Runs of 23 to 24 Nov 2026. mlx-serve 26.11.3 made a 5-second MiniMax H3 clip with sound at 832 by 480 in 35.0 s on its author's 4-bit pack and 35.1 s on the 8-bit pack, both with 4-step Turbo, and in 136.1 s and 135.1 s at 1344 by 768. The 4-bit pack is 27.0 GiB smaller and was no faster, with the int8 path on or off. HyperFlow H3 Flash, given a first and a last frame, took 43.5 s at 832 by 480 with its 6 steps.

<details>
<summary>Chart</summary>

![Bars of seconds per 5-second MiniMax H3 clip on mlx-serve 26.11.3, lower is faster, the 8-bit pack against the 4-bit pack. At 832 by 480 with the int8 path on, 35.1 and 35.0. At 1344 by 768 with it on, 135.1 and 136.1. At 832 by 480 with it off, 48.9 and 47.8.](findings/34_minimax_h3_video_mlxserve_round2/chart_seconds.png)

</details>

### 33. [MiniMax H3 video on mlx-serve 26.11.3 and Rapid-MLX 1.1.0, seconds per clip](findings/33_minimax_h3_video_mlxserve_rapidmlx)

Runs of 23 Nov 2026. mlx-serve 26.11.3, on its author's 8-bit pack with its 4-step Turbo, made a 5-second MiniMax H3 clip with sound in 34.9 s at 832 by 480 and 149.4 s at 1344 by 768, H3's native size. Rapid-MLX 1.1.0, on the maker's bf16 weights with its fixed 9-step Turbo LoRA, took 116.6 s and 446.2 s. mlx-serve's own 30-step default took 109.3 s, and 471.4 s on one clip. Different weights, adapters and step counts, so the gaps are not one engine's speed alone. A rerun of mlx-serve's 1344 by 768 clip on 24 Nov took 132.0 s and 138.2 s, in finding 34.

<details>
<summary>Chart</summary>

![Bars of seconds per clip for MiniMax H3 video, lower is faster. At 832 by 480 for 5 seconds, mlx-serve Turbo 4 steps 34.9, mlx-serve default 30 steps 109.3, Rapid-MLX Turbo LoRA 9 steps 116.6. At 1344 by 768 for 5 seconds, 149.4, 471.4 and 446.2. At 832 by 480 for 10 seconds, mlx-serve Turbo 100.7 and Rapid-MLX 293.5, with no mlx-serve default bar.](findings/33_minimax_h3_video_mlxserve_rapidmlx/chart_seconds.png)

</details>

### 32. [mlx-lm 0.32.2 on Qwen3.8-27B 4-bit, the inference-optimisation skill's levers](findings/32_mlxlm_skill_qwen38_27b)

Runs of 23 Nov 2026. mlx-lm 0.32.2, run as its docs show, decoded Qwen3.8-27B 4-bit at 43.9 tok/s for one user sending no seed, at most 70% of this Mac's ceiling, and 45.2 with a seed. None of the skill's levers that mlx-lm 0.32.2 offers on this model raised that. It has no drafting route here, and a larger prefill step showed no change this test could see. With no seed, 8 users together got 114.5 tok/s in all.

<details>
<summary>Chart</summary>

![Bars in tokens per second for mlx-lm 0.32.2 on Qwen3.8-27B 4-bit. Ceiling for one user, at least 63.1. One user decoding with no seed, 43.9. One user with a seed, 45.2. With a seed and prefill step 4096, 45.1. All tokens over wall time with no seed, two users 67.7, four users 99.4, eight users 114.5.](findings/32_mlxlm_skill_qwen38_27b/chart_skill.png)

</details>

### 31. [Inkling 2 Mini on Ollama 0.40.17, its drafter 2.3 times as fast, with the thinking hidden](findings/31_inkling2_mini_ollama_04017)

Runs of 23 Nov 2026. Ollama 0.40.17 decoded Inkling 2 Mini at 76.8 tok/s at its max with its MTP drafter, and 51.0 with the model's own sampler, by Ollama's own count, on the maker's release rebuilt to match Ollama's library model tensor for tensor. With no drafter it decoded 33.6 and 32.4, so the drafter made greedy decoding on code prompts 2.3 times as fast. With thinking off the model still thought at effort 0 and Ollama dropped that thinking from the reply, so 27 of 40 greedy replies to code prompts, capped at 2,048 tokens, came back with no text.

<details>
<summary>Chart</summary>

![Paired bars of decode speed in tokens per second, by Ollama's own count, for Inkling 2 Mini on Ollama 0.40.17, no drafter against the MTP drafter on. Code prompt at 1K, replies capped at 2,048 tokens, 33.6 and 76.8. The same at 4K, 33.2 and 75.8. Code prompt at 1K, capped at 512, 33.2 and 65.6. Mixed text at 4K with the model's own sampler, 32.4 and 51.0.](findings/31_inkling2_mini_ollama_04017/chart_draft.png)

</details>

### 30. [Inkling 2 Mini on Strata 0.2.20, its drafter faster on greedy code and slower on the sampler](findings/30_inkling2_mini_strata_0220)

Runs of 23 Nov 2026. Strata 0.2.20, its Inkling engine built from source, wrote 106.1 tok/s on Inkling 2 Mini at its max with Strata's own SQ-20 pack and its DSpark drafter, and 37.7 with the model's own sampler. With drafting off it wrote 61.5 and 59.3. So the drafter made greedy code 1.7 times as fast and the sampler 0.64 times as fast, and it changes 14 of 100 short greedy replies. This build refused the DSpark drafter file Strata's setup pins for Unsloth's GGUF, so the GGUF ran with drafting off only, at 60.1. Every reply is answer text.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for Inkling 2 Mini on Strata 0.2.20 with Strata's SQ-20 pack, DSpark drafter off against on. Greedy code with replies of up to 2,048 tokens at 1K, 61.5 and 105.8. The same at 4K, 59.1 and 106.1. Greedy code with 512-token replies at 1K, 61.6 and 90.0. The model's own sampler at 4K, 59.3 and 37.7.](findings/30_inkling2_mini_strata_0220/chart_draft.png)

</details>

### 29. [Inkling 2 Mini on MTPLX 2.13.2, 2.8 times as fast with top-p 0.95](findings/29_inkling2_mini_mtplx_2132)

Runs of 23 Nov 2026. MTPLX 2.13.2 writes Inkling 2 Mini 2.8 times as fast as 2.13.1 when a request sets top-p 0.95, as its notes say. On the Bare Speed pack at a 4K prompt it wrote 122.0 tok/s against 42.9, faster on 20 of 20 same-text pairs. Top-p 0.95 cut 2.13.1 to 0.36 of its own top-p 1.0 speed and left 2.13.2 where it was. At the model's own sampler, top-p 1.0, and on greedy code, 2.13.2 shows no change I can call, and all 100 short greedy replies match on all three packs.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for Inkling 2 Mini Bare Speed, MTPLX 2.13.1 against 2.13.2, the middle of 10 runs over two starts each. Long code at 1K, 153.9 and 152.1. Long code at 4K, 148.7 and 147.5. Short code at 1K, 137.4 and 142.7. The model's own sampler at 4K, 120.6 and 123.9.](findings/29_inkling2_mini_mtplx_2132/chart_bare.png)

</details>

### 28. [Strata 0.2.20 on Qwen3.8 Flash Next IQ3_S, level with 0.2.19, and its saved draft table](findings/28_qwen38_flash_next_strata_0220)

Runs of 23 Nov 2026. Strata 0.2.20 writes at the same speed as 0.2.19 on Qwen3.8 Flash Next IQ3_S. Back to back, with each release reading a draft table learned from the same requests, 0.2.20 wrote 181.7 and 181.6 tok/s at the max and 0.2.19 wrote 182.7, middle ratios 0.99 to 1.00 on every greedy test. Strata saves a table of draft costs and later starts read it. The table 0.2.19 saved at 02:28 SGT priced a 3-token check at 29.5 ms, about twice the later tables, and made later 0.2.19 starts 6 to 7% slower on long code. That cost was measured on a slow first request, and a quiet repeat measured 14.9 ms. 0.2.20 changes 2 of 50 short answers.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Qwen3.8 Flash Next IQ3_S, greedy, new code, replies of up to 2,048 tokens, 1K prompt, Strata 0.2.19 against 0.2.20. No table, 180.3 and 183.4. 0.2.19 reading its table from 09:42 SGT and 0.2.20 its table from 08:48 SGT, 182.7 and 181.6. 0.2.19 reading its table from 02:28 SGT and 0.2.20 its table from 08:48 SGT, 169.7 and 181.7.](findings/28_qwen38_flash_next_strata_0220/chart_max.png)

</details>

### 27. [TensorFold 1.3.4, Flash Next 4-bit 2% faster on five starts of six, seven settings level](findings/27_tensorfold_134_refresh)

Runs of 23 Nov 2026. TensorFold 1.3.4 is about 2% faster on Qwen3.8 Flash Next 4-bit and level on the seven other settings I reran. On the counting toy, five of six 1.3.4 starts wrote 377.8 to 379.3 tok/s at 1K, where four 1.3.3 starts wrote 369.4 to 369.8. Three 1.3.4 starts run beside one 1.3.3 start were faster on 30 of 30 counting pairs, middle ratio 1.02. The sixth 1.3.4 start ran partly at each release's speed and came out level. The replies are the same, and the Flash Next server holds 7.2 GiB less. DeepSeek V4.1 Flash, Qwen3.8 27B, GLM-5.3 Flash and Hy4-flash show no speed change I can call.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Qwen3.8 Flash Next 4-bit on the counting toy, greedy, 512-token replies, 1K prompt, four starts of TensorFold 1.3.3 against four of 1.3.4. First start of each release, 369.5 and 378.7. Same night 1, 369.4 and 369.9. Same night 2, 369.8 and 377.9. Check, 369.8 and 377.8.](findings/27_tensorfold_134_refresh/chart_count.png)

</details>

### 26. [oMLX 0.8.3, Inkling 2 Mini faster and three models level](findings/26_omlx_083_refresh)

Runs of 23 Nov 2026. oMLX 0.8.3 wrote 108.1 tok/s on Inkling 2 Mini oQ4e at its max and 83.3 with the model's own sampler, against 85.3 and 60.3 on the last 0.8.2 start. Text by text it was faster on 25 of 25 pairs against each of three 0.8.2 starts, with middle ratios from 1.17 to 1.38. With drafts on and off it now wrote the same short replies, 100 of 100. Hy4-flash gave its first token 1.47 times sooner. GLM-5.3 Flash, Hy4-flash and Qwen3.8 Flash Next wrote at the same speed as on 0.8.2. Switching thinking off did not stop Inkling 2 Mini thinking.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second, oMLX 0.8.2 against 0.8.3, drafts on, median of 5. Max is greedy new code, 2,048-token replies, 1K prompt. Inkling 2 Mini oQ4e max 85.3 against 108.1. Inkling 2 Mini median, own sampler, 4K prompt, 60.3 against 83.3. GLM-5.3 Flash max 76.0 against 77.4. Hy4-flash max 76.8 against 72.4. Qwen3.8 Flash Next max 50.8 against 49.0.](findings/26_omlx_083_refresh/chart_max.png)

</details>

### 25. [Qwen-Image 2.1 and its Turbo on mlx-serve 26.11.3, against Rapid-MLX 1.1.0](findings/25_qwen_image_mlxserve_26113)

Runs of 22 and 23 Nov 2026. With the same passes a step, mlx-serve 26.11.3 made each picture in about half Rapid-MLX 1.1.0's time. A 1024 by 1024 Qwen-Image 2.1 picture at 20 steps took 8.3 s against 17.2 s, and a Turbo picture 3.9 s against 8.7 s. Most of the gap is mlx-serve's lossy int8 path, on by default on this Mac. With it off, a step took 0.71 s against Rapid-MLX's 0.72 s. mlx-serve read its author's 8-bit packs and Rapid-MLX the makers' bf16 weights.

<details>
<summary>Chart</summary>

![Bars of seconds per picture, shorter is faster, the same passes a step on both engines, mlx-serve with its int8 path on. Turbo, 1024 square, 8 steps. Rapid-MLX 8.7, mlx-serve 3.9. Qwen-Image 2.1, 1024 square, 20 steps. Rapid-MLX 17.2, mlx-serve 8.3. The same at 40 steps, Rapid-MLX 34.1, mlx-serve 16.6. 2048 square, 20 steps, Rapid-MLX 105.4, mlx-serve 53.3. 1024 square, 20 steps, two passes a step, Rapid-MLX 33.4, mlx-serve 18.4.](findings/25_qwen_image_mlxserve_26113/chart_seconds.png)

</details>

### 24. [Qwen3.8 Flash Next IQ3_S on Strata 0.2.19, MTP on and off, against llama.cpp on the same files](findings/24_qwen38_flash_next_strata_0219)

Runs of 23 Nov 2026. Strata 0.2.19 wrote 200.3 tok/s on Qwen3.8 Flash Next IQ3_S at its max, with --spec 5. With its setup's own config, MTP on and a 3-token window, it wrote 173.8 on its latest start and 183.3 on the start before. With the model's own sampler it wrote 136.5. llama.cpp b12359 on the same files wrote 58.2 and 55.7, so Strata is 3.4 times llama.cpp at the max and 2.5 times at the median. Setup's config and MTP off wrote the same text on 100 of 100 replies.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Qwen3.8 Flash Next IQ3_S, greedy at temperature 0, new code, replies of up to 2,048 tokens. At a 1K and a 4K prompt. llama.cpp 58.2 and 57.4. Strata with MTP off 100.6 and 99.2. Strata with its setup's config, first start 183.3 and 179.7, second start 173.8 and 169.4. With --spec 4, 193.6 and 188.5. With --spec 5, 200.3 and 185.0.](findings/24_qwen38_flash_next_strata_0219/chart_max.png)

</details>

### 23. [Inkling 2 Mini on Rapid-MLX 1.1.0, max and median speed](findings/23_inkling2_mini_rapidmlx_110)

Runs of 22 Nov 2026. Rapid-MLX 1.1.0 wrote 39.8 tok/s on Inkling 2 Mini at its max, on its latest start, and 39.7 on the start before. With the model's own sampler it wrote 39.4. Every test sat between 39.4 and 40.0, greedy or sampled, 1K or 4K prompt, 512 or 2,048-token replies. The catalog runs this model with no drafts. Replies were reasoning text, 54 of 55 timed replies streaming no answer text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on Rapid-MLX 1.1.0, greedy at temperature 0, new code, replies of up to 2,048 tokens. At a 1K prompt, first start 39.7, second start 39.8. At 4K, 39.5 and 39.5.](findings/23_inkling2_mini_rapidmlx_110/chart_max.png)

</details>

### 22. [Qwen-Image 2.1 and MiniMax H3 video on Rapid-MLX 1.1.0, time per picture and per clip](findings/22_image_video_rapidmlx_110)

Runs of 22 Nov 2026. Rapid-MLX 1.1.0 made a 1024 by 1024 Qwen-Image 2.1 picture in 17.1 s at 20 steps, the same on two starts and ten pictures. The Turbo model made one in 8.7 s at 8 steps. MiniMax H3, its weights not quantized, made a 5-second clip, 124 frames at 24 fps, in 116.5 s at 832 by 480 and 388.9 s at 1280 by 720.

<details>
<summary>Chart</summary>

![Bars of seconds per output on Rapid-MLX 1.1.0, lower is faster. Qwen-Image 2.1 Turbo 1024 square, 8 steps, 8.7. Qwen-Image 2.1 1024 square, 20 steps, 17.1. The same at 40 steps, 34.1. Qwen-Image 2.1 2048 square, 20 steps, 105.4. MiniMax H3 5-second clip at 768 by 448, 92.5. At 832 by 480, 116.5. At 1280 by 720, 388.9.](findings/22_image_video_rapidmlx_110/chart_seconds.png)

</details>

### 21. [Inkling 2 Mini on MTPLX 2.13.1, three packs, drafts on and off](findings/21_inkling2_mini_mtplx_213)

Runs of 22 Nov 2026. MTPLX 2.13.1 wrote 159.7 tok/s on Inkling 2 Mini Bare Speed at its max, on its latest start, and 161.1 on the start before. With the model's own sampler it wrote 130.0. With the draft head off the same pack wrote 90.1 and 78.5, so the drafts gave 1.77 times at the max and 1.66 times at the median. The drafts did not change a reply, 100 of 100 the same text with them on and off, on every pack. Optimized Speed wrote 148.0 and 115.1, and Optimized Quality 136.5 and 106.7. Replies were reasoning text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on MTPLX 2.13.1, greedy at temperature 0, new code, replies of up to 2,048 tokens, 1K prompt. Bare Speed, drafts off 90.1, drafts on 159.7. Optimized Speed, 82.4 and 143.4. Optimized Quality, 69.6 and 136.5.](findings/21_inkling2_mini_mtplx_213/chart_max.png)

</details>

### 20. [Inkling 2 Mini on the mlx-serve 26.11.4 pre-release, max and median speed](findings/20_inkling2_mini_mlxserve_pre)

Runs of 22 Nov 2026. mlx-serve 26.11.4-pre-release.1 wrote 146.8 tok/s on Inkling 2 Mini at its max, on its latest start, and 160.5 on the start before. With the model's own sampler it wrote 104.5. With its drafts off the same pack wrote 107.4 at the max and 105.2 with the sampler. So text by text the drafts were faster on all 10 long code replies, with a middle ratio of 1.32, and level with the sampler. Every reply I read back was reasoning text, though the request switched thinking off.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on the mlx-serve 26.11.4 pre-release, greedy at temperature 0, new code, replies of up to 2,048 tokens. At a 1K prompt, drafts off 107.4, drafts on first start 160.5, drafts on second start 146.8. At 4K, 105.6, 131.3 and 138.7.](findings/20_inkling2_mini_mlxserve_pre/chart_max.png)

</details>

### 19. [Seven builds on TensorFold 1.3.3, a version refresh](findings/19_tensorfold_133_refresh)

Runs of 22 Nov 2026. I see no speed change on TensorFold 1.3.3 on any of these seven builds. Text by text against the latest 1.3.2 start, the middle ratio sits between 0.96 and 1.06 on every test but two, and the replies I checked are the same. One was Qwen3.8 27B with its own sampler, 136.2 tok/s on its first 1.3.3 start against 161.3 on 1.3.2. Run again on one night, the two releases wrote 147.0 and 147.3 over 20 requests each, so that was a low start and not the release. The other is Hy4-flash 8-bit with the draft-bits switch and its own sampler, 1.08, with 1.3.3 faster on only 3 of 5 texts. One thing is new. GLM-5.3 Flash can now draft with a DFlash2 model on a Mac, and it wrote 84.2 tok/s with its own sampler against 79.8 with the built-in MTP drafts, with the same replies.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second, greedy at temperature 0, new code, replies of up to 2,048 tokens, 1K prompt, on TensorFold 1.3.2 and 1.3.3. Qwen3.8 27B 4-bit 328.9 and 315.3. Qwen3.8 Flash Next 4-bit 206.8 and 206.8. GLM-5.3 Flash 4-bit 101.4 and 102.1. GLM-5.3 Flash oQ4e 80.7 and 81.2. Hy4-flash 4-bit 64.6 and 61.8. Qwen3.8 Flash Next 6-bit 200.1 and 201.3. Hy4-flash 8-bit at defaults 47.6 and 46.7.](findings/19_tensorfold_133_refresh/chart_max.png)

</details>

### 18. [DeepSeek V4.1 Flash on TensorFold 1.3.3, the release](findings/18_dsv41_tensorfold_133)

Runs of 22 Nov 2026. TensorFold 1.3.3 wrote 108.0 tok/s on DeepSeek V4.1 Flash at its max and 74.5 with the model's own sampler. TensorFold 1.3.0 wrote 75.2 and 45.7 on the same night, so 1.3.3 is 1.44 and 1.63 times as fast. It was faster on every same-text pair, 58 of 58 and 55 of 55, on two starts. The answers did not change. 250 of 250 short greedy answers match 1.3.0, and so do the replies to the engine author's own 16 prompts, greedy and sampled. The release matches the main-branch build of finding 17 in speed and in text.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for DeepSeek V4.1 Flash, TensorFold 1.3.0 against TensorFold 1.3.3. Greedy code with replies of up to 2,048 tokens at a 4K prompt, 75.2 and 108.0. Greedy code with 512-token replies at 4K, 69.5 and 94.6. Greedy prose at 1K, 53.9 and 74.5. The model's own sampler on mixed text at 4K, 45.7 and 74.5.](findings/18_dsv41_tensorfold_133/chart_133.png)

</details>

### 17. [DeepSeek V4.1 Flash on TensorFold main at 1093b795, now in release 1.3.3](findings/17_dsv41_tensorfold_main_1093b795)

Runs of 22 Nov 2026. Now in a release. TensorFold 1.3.3 holds this change, and finding 18 is the run on the release. As written before the release. TensorFold main at 1093b795, not in a release yet, wrote 105.5 tok/s on DeepSeek V4.1 Flash at its max and 71.2 with the model's own sampler. TensorFold 1.3.0 wrote 74.5 and 44.6 on the same night, so main is 1.42 and 1.60 times as fast. It was faster on every same-text pair, 58 of 58 and 55 of 55, on two starts. The answers did not change. 250 of 250 short greedy answers match 1.3.0, and so do the replies to the author's own 16 prompts, greedy and sampled. On those 16 prompts I measured 102.3 tok/s, within 1% of the pull request's own table.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for DeepSeek V4.1 Flash, TensorFold 1.3.0 against TensorFold main at 1093b795, which is in no release yet. Greedy code with replies of up to 2,048 tokens at a 4K prompt, 74.5 and 105.5. Greedy code with 512-token replies at 4K, 66.5 and 92.1. Greedy prose at 1K, 51.8 and 72.1. The model's own sampler on mixed text at 4K, 44.6 and 71.2.](findings/17_dsv41_tensorfold_main_1093b795/chart_main.png)

</details>

### 16. [Five models on oMLX 0.8.2, a version refresh](findings/16_omlx_082_refresh)

Runs of 21 and 22 Nov 2026. I see no speed change on oMLX 0.8.2 on any of the five models. Text by text against the earlier start, the middle ratio sits between 0.95 and 1.05 in every test. Hy4-flash oQ4h wrote the same text as on 0.8.1 on 100 of 100 short replies, and Qwen3.8 Flash Next full wrote the same answers as on 0.8.0 on 250 of 250. One line moved a lot by my own rule and I do not read it as a change. Inkling 2 Mini's max is 83.5, 88.5 and then 85.3 tok/s on three 0.8.2 starts against 96.3 on the 0.8.1 start, with overlapping ranges.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second, greedy at temperature 0, new code, replies of up to 2,048 tokens, 1K prompt, drafts on at the default depth. On oMLX 0.8.2 against the earlier start. GLM-5.3 Flash oQ4e 76.0 against 78.7. Hy4-flash oQ4h 76.8 against 75.6. Inkling 2 Mini, third start, 85.3 against 96.3. Inkling 2 Small 52.7 against 51.6. Qwen3.8 Flash Next full 50.8 against 49.4.](findings/16_omlx_082_refresh/chart_max.png)

</details>

### 15. [GLM-5.3 Flash, an all-4-bit build against a mixed 4-bit and 8-bit build](findings/15_glm53_flash_two_builds)

Runs of 21 Nov 2026. On TensorFold 1.3.2 with no drafts, TensorFold's all-4-bit build wrote 73.4 tok/s and the oQ4e build, which keeps 290 of its 419 tensors at 8 bits, wrote 50.9. oMLX 0.8.1 gave 72.5 and 51.7. With MTP drafts the all-4-bit build reached 102.0 tok/s at its max on TensorFold and oQ4e 82.9. The oQ4e build predicted fixed text slightly better, 0.4849 against 0.5079 nats a token, lower on 21 of 24 texts.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for two builds of GLM-5.3 Flash, greedy at temperature 0, new code, 512-token replies, 1K prompt. TensorFold with no drafts, 73.4 for the all-4-bit build and 50.9 for oQ4e. TensorFold with MTP drafts, 101.5 and 74.6. oMLX with no drafts, 72.5 and 51.7. oMLX with MTP drafts, 88.9 and 80.7.](findings/15_glm53_flash_two_builds/chart_builds.png)

</details>

### 14. [Inkling 2 Mini on oMLX 0.8.1, max and median speed](findings/14_inkling2_mini_omlx_081)

Runs of 21 Nov 2026. oMLX 0.8.1 wrote 96.3 tok/s on Inkling 2 Mini oQ4e at its max and 65.9 with the model's own sampler, on the day the model came out. With drafts off the same build wrote 54.5 and 54.4, so the drafts gave 1.8 times at the max. The smaller oQ3e build wrote 105.1 and 67.1. Every timed reply was reasoning text, though the request switched thinking off. The server held 16.6 GiB.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on oMLX 0.8.1, greedy at temperature 0, new code, replies of up to 2,048 tokens. oQ4e with drafts on 96.3 at a 1K prompt and 80.1 at 4K. oQ4e with drafts off 54.5 and 53.7. oQ3e with drafts on 100.6 and 105.1.](findings/14_inkling2_mini_omlx_081/chart_max.png)

</details>

### 13. [DeepSeek V4.1 Flash with 1 to 8 users on one Mac, mlx-serve 26.11.3](findings/13_dsv41_mlxserve_several_users)

Runs of 21 to 22 Nov 2026. One Mac wrote 55.5 to 57.4 tok/s for one user on DeepSeek V4.1 Flash at full precision on stock mlx-serve 26.11.3, and 115.0 to 116.2 tok/s in total with 8 users at once, about 15 each. Short open questions, 768-token replies, reasoning effort max, temperature 0, the test of a public two-Mac write-up. Every reply was reasoning text. With several users the drafts hardly landed. Added 22 Nov 2026. On a 3-bit pack, the one I take the write-up to have run on its one Studio, the same Mac wrote 61.1 to 69.8 tok/s for one user and 139.8 to 140.9 in total with 8 users, about 1.2 times the full-precision pack.

<details>
<summary>Chart</summary>

![Paired horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on mlx-serve 26.11.3 on one Mac. With 1 user, 55.5 in total and 56.4 each. With 2 users, 74.1 and 38.1. With 4 users, 97.0 and 25.0. With 8 users, 115.7 and 15.0.](findings/13_dsv41_mlxserve_several_users/chart_users.png)

</details>

### 12. [Tencent Hy4-flash on oMLX 0.8.1, with thinking off and on](findings/12_hy4_flash_omlx_081)

Runs of 21 Nov 2026. oMLX 0.8.1 wrote 75.6 tok/s on Hy4-flash oQ4h on new code with thinking switched off, and 53.7 with the model's own sampler. Those replies are answer text. With no thinking setting the model thinks, and oMLX wrote 54.4 and 54.0. Thinking off built the 46-token prompt the model's own chat template renders for it, and the replies I read back were clean. With drafts off the build wrote about 35 tok/s, so the drafts gave 2.1 to 2.2 times on answer text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Hy4-flash oQ4h on oMLX 0.8.1, greedy at temperature 0, new code, replies of up to 2,048 tokens. With thinking off, 75.6 at a 1K prompt and 73.5 at 4K. With no thinking setting, 53.8 and 54.4.](findings/12_hy4_flash_omlx_081/chart_max.png)

</details>

### 11. [Three Qwen builds on TensorFold 1.3.2, a version refresh](findings/11_qwen38_tensorfold_132)

Runs of 21 Nov 2026. On TensorFold 1.3.2, on two server starts, Qwen3.8 27B 4-bit wrote 315.1 and 328.9 tok/s at its max and 157.4 and 161.3 with its own sampler. Qwen3.8 Flash Next 4-bit wrote 219.4 and 206.8, and the 6-bit build 199.8 and 200.1. On each build 250 of 250 short greedy answers match 1.3.0. On easy text Flash Next 4-bit wrote 7% faster than on 1.3.0 on both starts. The DeepSeek server did not compile at the 1.3.2 tag here, so that line stays on 1.3.0.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second on TensorFold 1.3.2, greedy at temperature 0, new code, replies of up to 2,048 tokens, the second of two server starts. Qwen3.8 27B 4-bit 328.9 at a 1K prompt and 241.6 at 4K. Qwen3.8 Flash Next 4-bit 206.8 and 194.6. Qwen3.8 Flash Next 6-bit 200.1 and 190.2.](findings/11_qwen38_tensorfold_132/chart_max.png)

</details>

### 10. [Tencent Hy4-flash on TensorFold 1.3.2, max and median speed](findings/10_hy4_flash_tensorfold_132)

Runs of 21 Nov 2026. At its defaults TensorFold 1.3.2 wrote 65.3 and then 64.6 tok/s on Hy4-flash 4-bit at its max, on a morning and an evening start, and 50.8 and 47.6 on the 8-bit build, with thinking on. One switch from the engine's source, TF_HY4_DRAFT_BITS=8, was faster on every code text on both builds on two starts each. Against the default start of the same evening it wrote 71.5 against 64.6 on the 4-bit build and 53.4 against 47.6 on the 8-bit build, with the same text on 100 of 100 short replies. With drafts off the builds wrote 42.2 and 34.0 on code. Nearly every timed reply was reasoning text. With thinking switched off through the API the replies went off course on both builds, so there is no thinking-off line.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Hy4-flash on TensorFold 1.3.2, greedy at temperature 0, new code, thinking on, replies of up to 2,048 tokens, at the defaults and with TF_HY4_DRAFT_BITS=8. The 4-bit build writes 64.6 and 71.5 at a 1K prompt, and 60.4 and 70.7 at 4K. The 8-bit build writes 47.6 and 53.4 at 1K, and 46.8 and 52.0 at 4K.](findings/10_hy4_flash_tensorfold_132/chart_max.png)

</details>

### 9. [Four more models on oMLX 0.8.0, max and median speed](findings/09_omlx_080_four_models)

Runs of 20 to 21 Nov 2026. On oMLX 0.8.0, GLM-5.3 Flash 4-bit wrote 80.2 tok/s at its max and 67.8 with its own sampler. Inkling 2 Small wrote 51.6 and 42.2. Qwen3.8 Flash Next at full precision wrote 53.6 with draft depth fixed at 4, 49.4 at the default, and 33.6 and 33.2 with its own sampler. GLM-5.3 4-bit wrote 24.6 and 24.5. Three of the four wrote reasoning text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second on oMLX 0.8.0, greedy at temperature 0, new code, replies of up to 2,048 tokens. GLM-5.3 Flash 4-bit 80.2 at a 1K prompt and 74.7 at 4K. Inkling 2 Small 51.6 and 48.6. Qwen3.8 Flash Next full at the default depth 49.3 and 48.9.](findings/09_omlx_080_four_models/chart_max.png)

</details>

### 8. [DeepSeek V4.1 Flash on mlx-serve 26.11.3, pushing the max](findings/08_dsv41_mlxserve_26113)

Runs of 20 Nov 2026. mlx-serve 26.11.3 wrote 93.8 and 95.3 tok/s on the Lossless pack on two starts, on new code at its defaults with replies of up to 2,048 tokens at a 4K prompt. With the model's own sampler it wrote 57.5. With the output head kept dense, one start wrote 91.6 on the same code test and 57.9 sampled, and 179 of 250 short greedy answers matched the default start. Copying the prompt it wrote 167.0 and counting from 1 it wrote 121.5. The defaults are not bit-exact, by the server log. Qwen3.8 27B full wrote 6.8 tok/s sampled on one start.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on mlx-serve 26.11.3 at its defaults, greedy at temperature 0. At a 1K prompt, 91.9 writing new code, 167.0 copying the prompt and 121.4 counting from 1. At a 4K prompt, 93.8, 162.3 and 121.5.](findings/08_dsv41_mlxserve_26113/chart_tasks.png)

</details>

### 7. [Qwen3.8 27B and Flash Next on TensorFold 1.3.0, pushing the max](findings/07_qwen38_tensorfold_130)

Runs of 20 Nov 2026. TensorFold 1.3.0 wrote 331.3 tok/s on Qwen3.8 27B 4-bit on new code with replies of up to 2,048 tokens at a 1K prompt, 7.3 times `mlx-lm` 0.32.2 on the same weights, and 148.2 with the model's own sampler at 4K, 3.4 times. Copying the prompt it wrote 824.0. Flash Next 4-bit wrote 204.4, 126.7 sampled and 292.2 copying. Flash Next 6-bit wrote 193.0 and 117.4 sampled.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for Qwen3.8 27B 4-bit, greedy at temperature 0. At a 1K prompt, mlx-lm 0.32.2 writes 45.1 on new code, TensorFold 1.3.0 writes 331.3 on new code and 841.0 copying the prompt. At a 4K prompt, 44.2, 250.8 and 659.1.](findings/07_qwen38_tensorfold_130/chart_27b.png)

</details>

### 6. [DeepSeek V4.1 Flash on TensorFold 1.3.0, pushing the max](findings/06_dsv41_tensorfold_130_max_push)

Runs of 20 Nov 2026. At its defaults TensorFold 1.3.0 wrote 76.4 and 75.6 tok/s on two starts on new code with replies of up to 2,048 tokens at a 4K prompt. With 512-token replies at a 1K prompt it wrote 159.1 tok/s copying the prompt and 106.9 counting from 1. None of six draft settings separated from the defaults, with cell medians at 0.95 to 1.06 times.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on TensorFold 1.3.0 with drafts at defaults, greedy at temperature 0. At a 1K prompt, 74.1 writing new code, 159.1 copying the prompt and 106.9 counting from 1. At a 4K prompt, 76.4, 146.3 and 105.3.](findings/06_dsv41_tensorfold_130_max_push/chart_tasks.png)

</details>

### 5. [DeepSeek V4.1 Flash on oMLX 0.8.0, pushing the max](findings/05_dsv41_omlx_080_max_push)

Runs of 20 Nov 2026. With draft depth fixed at 5 and replies of up to 2,048 tokens, oMLX 0.8.0 wrote 84.1 and 81.3 tok/s on new code at a 1K prompt on two starts, against 77.2 and 76.2 at the default depth. With 512-token replies at a 4K prompt the same setting wrote 118.3 tok/s copying the prompt and 114.0 counting from 1. With the model's own sampler fixed depth 5 was slower, 50.5 against 57.9 tok/s.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on oMLX 0.8.0 with draft depth fixed at 5, greedy at temperature 0. At a 1K prompt, 84.1 writing new code, 114.7 copying the prompt and 113.0 counting from 1. At a 4K prompt, 82.7, 118.3 and 114.0.](findings/05_dsv41_omlx_080_max_push/chart_tasks.png)

</details>

### 4. [DeepSeek V4.1 Flash on TensorFold 1.3.0 against 1.2.10](findings/04_dsv41_tensorfold_130)

Runs of 20 Nov 2026. On two server starts each, in both orders, TensorFold 1.3.0 read prompts 3% to 11% faster than 1.2.10 and wrote at the same speed with drafts on, 70.5 against 69.5 tok/s greedy on code. 17 of 68 replies on 1.3.0 held one pause of 0.25 to 0.58 s, and none did on 1.2.10. With drafts off, on one start each, 1.3.0 wrote 40.5 tok/s against 44.7.

<details>
<summary>Chart</summary>

![Horizontal bars of prefill speed in tokens per second for DeepSeek V4.1 Flash on TensorFold at 1K, 4K and 32K prompts. Version 1.2.10 reads 662.0, 986.4 and 1,334.1. Version 1.3.0 reads 707.8, 1,042.4 and 1,379.8.](findings/04_dsv41_tensorfold_130/chart_prefill.png)

</details>

### 3. [DeepSeek V4.1 Flash on oMLX 0.8.0, max and median speed](findings/03_dsv41_omlx_080)

Runs of 20 Nov 2026. oMLX 0.8.0 wrote 71.2 tok/s on DeepSeek V4.1 Flash oQ4e-mtp, greedy on code at its default draft depth, and 56.5 with the model's own sampler on mixed text. Deeper draft settings gave 65.8 to 78.7, inside the noise between server starts.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on oMLX 0.8.0 at 1K, 4K and 32K prompts, greedy at temperature 0 on code. With 128-token replies, 58.2, 61.3 and 55.4. With 512-token replies, 71.2, 69.5 and 69.4.](findings/03_dsv41_omlx_080/chart_decode.png)

</details>

### 2. [Ten open-weight models, from 4K to 1M tokens](findings/02_ten_models_4k_to_1m)

Runs of 16 to 18 Nov 2026. Qwen3.8 Flash Next 4-bit wrote 124.1 tok/s at a 128K prompt and 93.2 at 1M. DeepSeek V4.1 Flash 1017 Lossless wrote 55.0 to 58.3 tok/s at every length from 4K to 1M.

<details>
<summary>Chart</summary>

![Ten small line charts of prefill speed in tokens per second at 4K, 32K, 128K, 512K and 1M prompts. Qwen3.8 Flash Next reads fastest at every size, 4,046.2 at 4K on the 4-bit build and 2,705.6 at 1M on the BF16 build. DeepSeek V4.1 Flash reads 2,851.8 at 4K and 1,642.7 at 1M. GLM-5.3 4-bit reads 645.7 at 4K. The two Qwen3.8 27B builds are shown up to 128K only.](findings/02_ten_models_4k_to_1m/chart_prefill.png)

</details>

### 1. [TensorFold with a draft model on Qwen3.8-27B 4-bit](findings/01_tensorfold_qwen38-27b_4bit)

Runs of 13 Nov 2026. TensorFold 1.2.7 with the DFlash2 draft wrote 145.7 tok/s at a 1K prompt. `mlx-lm` 0.32.2 wrote 44.5 on the same weights. That is 3.3 times.

<details>
<summary>Chart</summary>

![Bar chart of writing speed for Qwen3.8-27B 4-bit on a Mac Studio M5 Ultra 512 GB, one user. At a 1K prompt, mlx-lm 0.32.2 writes 44.5 tokens per second, TensorFold 1.2.7 with no draft model writes 48.7, and TensorFold 1.2.7 with the DFlash2 draft model writes 145.7. At a 32K prompt the three write 39.5, 43.4 and 118.7.](findings/01_tensorfold_qwen38-27b_4bit/card.png)

</details>

## The machine

- Mac Studio, Apple M5 Ultra, 80-core GPU, 512 GB, macOS 27.2.
- One harness for every engine. Engines run with the network closed.

## How to read a finding

- **`README.md`** is the report. It names the engine and its version, the weights and their commit, the settings, the date and the number of runs behind every figure.
- **`rows.csv`** has one line per request, straight from my bench database. **`runs.csv`** has one line per run, with engine, version, settings and sampler.
- **Medians.** Each figure is the middle of its runs. A report gives the range where the runs varied.
- **Not a ranking of engines.** Each engine runs at the best setup I found for it, and a report says which one.

## Check it yourself

From the top of this repository, with Python 3.9 or newer and nothing else installed.

```bash
python3 tools/summarize.py findings/02_ten_models_4k_to_1m
```

It prints the median and range of each run and prompt size from that folder's `rows.csv` and `runs.csv`.

## Corrections

If I've set an engine up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues). I'll rerun it and post the fix.

## Licence

Data, charts and text under CC BY 4.0. Code under MIT. See [LICENSE.md](LICENSE.md).

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
