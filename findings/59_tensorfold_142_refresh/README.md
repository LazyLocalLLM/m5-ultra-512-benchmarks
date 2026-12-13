# Finding 59. TensorFold 1.4.2 reads GLM-5.3 Flash prompts 1.75 times as fast, and writes level on three builds

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: TensorFold 1.4.2 came out on 10 Dec 2026. I ran it against the older TensorFold program the summary page still showed for three builds, both releases on the same day. Same prompts, same settings, fans at maximum. On GLM-5.3 Flash the new release reads the prompt much faster, so the first word arrives sooner. Writing speed did not change on any of the three. All three gave the same answers.

**TensorFold 1.4.2 read a cold 4K prompt on GLM-5.3 Flash 4-bit at 2,034.0 tok/s against 1,159.4 on 1.3.8, 1.41 to 1.75 times as fast, faster in 80 of 80 pairs. Writing speed showed no change I can call on GLM-5.3 Flash, Qwen3.8 27B or Hy4-flash, middle pair ratios 0.94 to 1.04 over 18 tests. One Hy4-flash test read 0.94 while a disk copy of mine ran beside part of the run. 750 of 750 short greedy answers match the older release. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, 10 and 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Hy4-flash, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.4.2 (non-greedy, code) | TensorFold 1.4.2 (non-greedy, mixed text) | TensorFold 1.3.5 (greedy, code) | TensorFold 1.3.5 (non-greedy, code) | TensorFold 1.3.5 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,385.3 tok/s<br>Decode: 60.0 tok/s | not run | not run | Prefill: 1,585.1 tok/s<br>Decode: 59.9 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 1,346.6 tok/s<br>Decode: 57.1 tok/s | Prefill: 1,391.5 tok/s<br>Decode: 47.7 tok/s | Prefill: 1,306.5 tok/s<br>Decode: 45.2 tok/s | Prefill: 1,396.8 tok/s<br>Decode: 60.1 tok/s | Prefill: 1,424.5 tok/s<br>Decode: 48.4 tok/s | Prefill: 1,348.2 tok/s<br>Decode: 46.3 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.3.5 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,446.8 tok/s<br>Decode: 66.1 tok/s | Prefill: 1,654.8 tok/s<br>Decode: 66.7 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 1,389.3 tok/s<br>Decode: 63.0 tok/s | Prefill: 1,424.4 tok/s<br>Decode: 62.4 tok/s |

**GLM-5.3 Flash, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.4.2 (non-greedy, code) | TensorFold 1.4.2 (non-greedy, mixed text) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,603.5 tok/s<br>Decode: 98.5 tok/s | not run | not run | Prefill: 1,156.0 tok/s<br>Decode: 105.5 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 2,035.3 tok/s<br>Decode: 98.2 tok/s | Prefill: 2,035.2 tok/s<br>Decode: 91.2 tok/s | Prefill: 2,034.0 tok/s<br>Decode: 86.6 tok/s | Prefill: 1,159.5 tok/s<br>Decode: 100.1 tok/s | Prefill: 1,164.3 tok/s<br>Decode: 94.3 tok/s | Prefill: 1,159.4 tok/s<br>Decode: 87.2 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.3.8 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,598.8 tok/s<br>Decode: 104.1 tok/s | Prefill: 1,154.9 tok/s<br>Decode: 103.2 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,034.6 tok/s<br>Decode: 105.9 tok/s | Prefill: 1,162.0 tok/s<br>Decode: 102.0 tok/s |

**Qwen3.8 27B, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.4.2 (non-greedy, code) | TensorFold 1.4.2 (non-greedy, mixed text) | TensorFold 1.4.1 (greedy, code) | TensorFold 1.4.1 (non-greedy, code) | TensorFold 1.4.1 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,780.6 tok/s<br>Decode: 268.4 tok/s | not run | not run | Prefill: 1,766.1 tok/s<br>Decode: 251.2 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 1,877.5 tok/s<br>Decode: 210.7 tok/s | Prefill: 1,859.1 tok/s<br>Decode: 215.2 tok/s | Prefill: 1,867.9 tok/s<br>Decode: 141.6 tok/s | Prefill: 1,858.8 tok/s<br>Decode: 236.8 tok/s | Prefill: 1,856.9 tok/s<br>Decode: 221.2 tok/s | Prefill: 1,853.8 tok/s<br>Decode: 145.2 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.4.1 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,778.3 tok/s<br>Decode: 323.3 tok/s | Prefill: 1,766.0 tok/s<br>Decode: 326.7 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 1,869.0 tok/s<br>Decode: 254.6 tok/s | Prefill: 1,857.1 tok/s<br>Decode: 282.6 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Each build, both releases

ELI5: A pair is one prompt on one 1.4.2 start against the same prompt on one start of the older release. Two starts a release give 20 pairs a test. The two spread columns show how far two starts of the same release differ, the yardstick for a change.

### GLM-5.3 Flash 4-bit, DFlash2, against 1.3.8

| Test | 1.4.2 | 1.3.8 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.4.2 | Spread within 1.3.8 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 86.6 | 87.2 | 9 of 20 | 0.99 | - | 0.96 | 1.04 |
| Sampler, new code, 4K, 512 | 91.2 | 94.3 | 5 of 20 | 0.97 | - | 1.01 | 0.96 |
| Greedy code, 1K, 512 | 98.5 | 105.5 | 6 of 20 | 0.96 | - | 0.97 | 1.04 |
| Greedy code, 4K, 512 | 98.2 | 100.1 | 9 of 20 | 0.99 | - | 1.03 | 0.98 |
| Greedy code, 1K, 2,048 | 104.1 | 103.2 | 7 of 20 | 0.98 | 9 pairs, 0.97 | 0.99 | 1.02 |
| Greedy code, 4K, 2,048 | 105.9 | 102.0 | 15 of 20 | 1.04 | 7 pairs, 1.04 | 1.01 | 0.97 |

Reading the prompt, tok/s, the same requests.

| Prompt | 1.4.2 | 1.3.8 | Faster pairs | Middle ratio |
|---|---|---|---|---|
| Mixed, 4K | 2,034.0 | 1,159.4 | 20 of 20 | 1.75 |
| New code, 4K, sampler | 2,035.2 | 1,164.3 | 20 of 20 | 1.75 |
| Code, 1K | 1,603.5 | 1,156.0 | 20 of 20 | 1.41 |
| Code, 4K | 2,035.3 | 1,159.5 | 20 of 20 | 1.75 |

### Qwen3.8 27B 4-bit, DFlash2, against 1.4.1

| Test | 1.4.2 | 1.4.1 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.4.2 | Spread within 1.4.1 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 141.6 | 145.2 | 8 of 20 | 0.99 | - | 1.00 | 0.99 |
| Sampler, new code, 4K, 512 | 215.2 | 221.2 | 9 of 20 | 0.98 | - | 0.98 | 1.17 |
| Greedy code, 1K, 512 | 268.4 | 251.2 | 14 of 20 | 1.04 | - | 1.08 | 1.10 |
| Greedy code, 4K, 512 | 210.7 | 236.8 | 4 of 20 | 0.95 | - | 1.07 | 0.99 |
| Greedy code, 1K, 2,048 | 323.3 | 326.7 | 12 of 20 | 1.01 | 12 pairs, 1.01 | 1.00 | 1.00 |
| Greedy code, 4K, 2,048 | 254.6 | 282.6 | 7 of 20 | 0.96 | 13 pairs, 0.96 | 0.97 | 0.98 |

### Hy4-flash 4-bit, DFly2, thinking on, against 1.3.5

| Test | 1.4.2 | 1.3.5 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.4.2 | Spread within 1.3.5 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 45.2 | 46.3 | 7 of 20 | 0.98 | - | 0.98 | 1.09 |
| Sampler, new code, 4K, 512 | 47.7 | 48.4 | 8 of 20 | 0.99 | - | 1.06 | 1.03 |
| Greedy code, 1K, 512 | 60.0 | 59.9 | 11 of 20 | 1.01 | - | 0.93 | 1.00 |
| Greedy code, 4K, 512 | 57.1 | 60.1 | 4 of 20 | 0.94 | - | 0.99 | 1.09 |
| Greedy code, 1K, 2,048 | 66.1 | 66.7 | 11 of 20 | 1.02 | 20 pairs, 1.02 | 1.01 | 0.99 |
| Greedy code, 4K, 2,048 | 63.0 | 62.4 | 8 of 20 | 0.98 | 20 pairs, 0.98 | 0.99 | 1.02 |

- **1.4.2 and the older release** are the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock.
- **Middle ratio** is the middle of the 20 pair ratios, 1.4.2 over the older release. **Spread within** is the middle ratio of a release's second start over its first, the same prompts.
- **Equal-length pairs.** Long greedy replies changed length from start to start on two builds. That column keeps only pairs where both replies wrote the same number of tokens.
- **The line I set before the runs.** A test counts as slower if its middle pair ratio is under 0.95 and at most 5 of 20 pairs are faster. One test of the 18 crossed it.
- **That one test.** Hy4-flash, greedy code at 4K with 512-token replies, 0.9424, faster in 4 of 20 pairs. Start by start, 1.4.2 wrote 57.1 and 57.1 tok/s, and 1.3.5 wrote 56.4 and 61.6. The gap is 1.3.5's second start alone. The same prompts with 2,048-token replies read 0.98 over 20 pairs of equal length. I read it as two starts differing, not as the release.
- **A disk copy ran beside part of the Hy4-flash run.** I copied 476 GiB from an external drive from 06:32 to 07:22 SGT on 12 Dec. It overlapped the first start of each release and had ended before the second start of each. That is my setup, not the engine. The GLM-5.3 Flash and Qwen3.8 27B runs had nothing beside them.
- **Qwen3.8 27B at 4K with 512-token replies** read 0.9527, faster in 4 of 20 pairs. It is on the line and not under it. The same prompts at 2,048-token replies read 0.96.
- **GLM-5.3 Flash reading, faster.** 20 of 20 pairs on all four reading tests, 80 of 80 in all. A 4K prompt reached its first token in about 2.0 s against 3.5 s.
- **Reading on the other two builds.** Qwen3.8 27B level, 1.00 to 1.01. Hy4-flash 0.97 at 4K. At a 1K code prompt Hy4-flash read 1,385.3 against 1,585.1 tok/s, 0.87, faster in 1 of 20 pairs, which is 0.60 s against 0.53 s to the first token.

## Quality

ELI5: Speed says nothing about whether a compressed pack still answers like the original. Where someone has published a KL divergence for a pack, I show it beside the speed. Lower is closer to the original model.

| Build | Published KL | Source |
|---|---|---|
| GLM-5.3 Flash 4-bit | 0.119 against BF16, 65,504 tokens | measured by Kindling AI, [Kindling AI's chart](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera), read 14 Dec 2026 |
| Qwen3.8 27B 4-bit | 0.054 against BF16 | measured by [Nace](https://huggingface.co/nace-ai/Qwen3.8-27B-MLX) on `mlx-community/Qwen3.8-27B-4bit`, read 14 Dec 2026. I compared all 2,180 tensors and this pack is the same, byte for byte |
| Hy4-flash 4-bit | none | [the pack's page](https://huggingface.co/TensorFold/Hy4-flash-MLX-4bit-MTP), read 12 Dec 2026 |

- "none" means I found no published KL for that pack. It does not mean the pack is poor.
- Updated 14 Dec 2026. The two figures come from different testers on different text, so they do not rank the two packs.
- A release of the engine does not change the weights. What I can check is whether the answers changed, below.

## Did the text change

ELI5: The harness's identity test, 250 short greedy replies on the first start of each release, compared text for text.

- **250 of 250 the same** on each of the three builds, 750 of 750 in all, against the older release on the same day.

## The summary page

ELI5: Only a setup I reran moves to 1.4.2. A setup I did not rerun keeps its older line.

- **Moved to 1.4.2,** from each build's latest start. GLM-5.3 Flash 4-bit with the DFlash2 draft model, run `3758e0412a99`. Qwen3.8 27B with the DFlash2 drafter, run `89a0572ebd90`. Hy4-flash 4-bit with DFly2 drafts and thinking on, run `416cf503a138`.
- **Left as they were, not rerun.** Qwen3.8 Flash Next 4-bit and TFQ3 stay on 1.4.1. Older Hy4-flash lines at other settings stay where they are.
- **One start against one start.** The table below sets the latest 1.4.2 start beside the line it replaces. That is not the release comparison. The pairs above are.

| Build | Max, 1.4.2 | Max before | Median, 1.4.2 | Median before | Code, 1.4.2 | Code before |
|---|---|---|---|---|---|---|
| GLM-5.3 Flash 4-bit | 106.5 | 104.2 | 84.7 | 81.9 | 93.7 | 89.0 |
| Qwen3.8 27B 4-bit | 323.2 | 318.6 | 140.4 | 145.4 | 215.1 | 221.7 |
| Hy4-flash 4-bit | 66.3 | 63.2 | 45.0 | 46.6 | 47.6 | 46.7 |

Figures are tok/s. The "before" lines were 1.3.8, 1.4.1 and 1.3.5 in that order, all on max fans.

- **The summary page gains a quality column** with this finding. It shows a published KL divergence for each pack and what it was measured against, or "none".

## The setup

ELI5: The same builds, serve lines and harness as findings 42, 53 and 57, with 1.4.2 from TensorFold's Homebrew tap and each older release run from the copy Homebrew kept.

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.4.2, published on GitHub 10 Dec 2026 06:59 SGT, not a pre-release, tag `v1.4.2` at release commit `4781e283`. Installed from the project's Homebrew tap on 10 Dec 2026. The tap's change from 1.4.1, commit `c3e9147a`, is the formula's url and sha256 alone, and the sha256 `07cb4a58` equals the digest GitHub lists for the macOS download.
- **The older programs** are the kegs Homebrew kept in its Cellar, run by their full paths. 1.3.8 at commit `fb00ac31`, 1.4.1 at `2ff9f5c3`, 1.3.5 at `02b324ae`.
- **Serve lines.** GLM-5.3 Flash, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 131072 --parallel 1 --drafter DFLASH2`. Qwen3.8 27B, the same with `--context 262144`. Hy4-flash, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 131072 --parallel 1`, DFly2 drafts on by default.
- **Opt-in switches of 1.4.2** were not set. This is release against release at the summary's settings.
- **Builds.** TensorFold/GLM-5.3-Flash-MLX-4bit-MTP with the incoai DFlash2 draft model. TensorFold/Qwen3.8-27B-MLX-4bit with the z-lab DFlash2 drafter. TensorFold/Hy4-flash-MLX-4bit-MTP.
- **Thinking** off on GLM-5.3 Flash and Qwen3.8 27B. On for Hy4-flash, as its summary line has it, so its reply is reasoning text.
- **Fans** held at maximum from the first start to the last. A sensor log read no throttling in any of the 12 starts.
- **Requests.** One user, streamed. Greedy, temperature 0, for code. Each model's own sampler for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Order.** 1.4.2, older, older, 1.4.2 on each build, a fresh server each start.
- **Times.** GLM-5.3 Flash and Qwen3.8 27B, 10 Dec 2026, 16:05 to 17:24 SGT. Hy4-flash, 12 Dec 2026, 06:38 to 07:51 SGT.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same prompt on both releases.

## Check it yourself

- `rows.csv` holds every request of the 12 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/59_tensorfold_142_refresh` prints the median and range of each run.

## What I did not verify

- Why GLM-5.3 Flash reads faster. The release notes list much work and I did not tie the gain to one change.
- Whether the Hy4-flash test at 0.94 repeats with nothing running beside it.
- Qwen3.8 Flash Next 4-bit and TFQ3 on 1.4.2. That part of the run was stopped before it finished.
- More than one user at a time, and prompts over 4K.
- Whether any reply is a good answer. I read none of them for quality, and the KL figures above are other people's measurements.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
