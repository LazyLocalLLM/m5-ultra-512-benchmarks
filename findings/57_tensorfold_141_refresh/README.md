# Finding 57. TensorFold 1.4.1 against 1.3.8, level on two builds and faster on Flash Next TFQ3

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: TensorFold 1.4.1 came out on 9 Dec 2026. I ran it against the 1.3.8 program Homebrew kept, on three TensorFold builds the summary page holds, both releases on one morning. Same prompts, same settings, fans at maximum. Two builds wrote at the same speed. The TFQ3 build wrote faster. All three gave the same answers.

**TensorFold 1.4.1 wrote Qwen3.8 Flash Next TFQ3 1.04 to 1.14 times as fast as 1.3.8, faster in 111 of 120 pairs. Greedy code at a 1K prompt went from 180.3 to 201.5 tok/s. Qwen3.8 27B 4-bit and Qwen3.8 Flash Next 4-bit showed no change I can call, middle pair ratios 0.97 to 1.07 over 12 tests. 750 of 750 short greedy answers match 1.3.8. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, 9 Dec 2026.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Qwen3.8 27B, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.1 (greedy, code) | TensorFold 1.4.1 (non-greedy, code) | TensorFold 1.4.1 (non-greedy, mixed text) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,791.9 tok/s<br>Decode: 240.1 tok/s | not run | not run | Prefill: 1,789.9 tok/s<br>Decode: 242.8 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 1,885.6 tok/s<br>Decode: 229.2 tok/s | Prefill: 1,884.0 tok/s<br>Decode: 210.0 tok/s | Prefill: 1,878.1 tok/s<br>Decode: 147.0 tok/s | Prefill: 1,883.5 tok/s<br>Decode: 229.3 tok/s | Prefill: 1,881.8 tok/s<br>Decode: 227.2 tok/s | Prefill: 1,877.1 tok/s<br>Decode: 140.2 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.1 (greedy, code) | TensorFold 1.3.8 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,791.8 tok/s<br>Decode: 325.3 tok/s | Prefill: 1,791.7 tok/s<br>Decode: 322.3 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 1,884.5 tok/s<br>Decode: 268.9 tok/s | Prefill: 1,882.0 tok/s<br>Decode: 241.6 tok/s |

**Qwen3.8 Flash Next, TFQ3**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.1 (greedy, code) | TensorFold 1.4.1 (non-greedy, code) | TensorFold 1.4.1 (non-greedy, mixed text) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 2,087.4 tok/s<br>Decode: 189.9 tok/s | not run | not run | Prefill: 2,081.5 tok/s<br>Decode: 161.0 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 3,515.3 tok/s<br>Decode: 169.7 tok/s | Prefill: 3,533.7 tok/s<br>Decode: 175.5 tok/s | Prefill: 3,482.6 tok/s<br>Decode: 124.3 tok/s | Prefill: 3,488.3 tok/s<br>Decode: 154.4 tok/s | Prefill: 3,516.2 tok/s<br>Decode: 152.1 tok/s | Prefill: 3,445.4 tok/s<br>Decode: 120.8 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.1 (greedy, code) | TensorFold 1.3.8 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,256.2 tok/s<br>Decode: 201.5 tok/s | Prefill: 1,202.5 tok/s<br>Decode: 180.3 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,786.2 tok/s<br>Decode: 187.3 tok/s | Prefill: 2,809.5 tok/s<br>Decode: 160.4 tok/s |

**Qwen3.8 Flash Next, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.1 (greedy, code) | TensorFold 1.4.1 (non-greedy, code) | TensorFold 1.4.1 (non-greedy, mixed text) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 2,789.2 tok/s<br>Decode: 193.0 tok/s | not run | not run | Prefill: 2,117.6 tok/s<br>Decode: 187.8 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 3,722.3 tok/s<br>Decode: 193.9 tok/s | Prefill: 3,725.8 tok/s<br>Decode: 191.4 tok/s | Prefill: 4,047.8 tok/s<br>Decode: 152.3 tok/s | Prefill: 3,702.4 tok/s<br>Decode: 206.0 tok/s | Prefill: 3,711.9 tok/s<br>Decode: 195.2 tok/s | Prefill: 3,602.3 tok/s<br>Decode: 157.1 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.1 (greedy, code) | TensorFold 1.3.8 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,878.8 tok/s<br>Decode: 219.6 tok/s | Prefill: 1,235.1 tok/s<br>Decode: 226.3 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,931.6 tok/s<br>Decode: 208.0 tok/s | Prefill: 2,954.1 tok/s<br>Decode: 213.3 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Each build, both releases

ELI5: A pair is one prompt on one 1.4.1 start against the same prompt on one 1.3.8 start. Two starts a release give 20 pairs a test. The two spread columns show how far two starts of the same release differ, the yardstick for a change.

### Qwen3.8 Flash Next TFQ3, MTP

| Test | 1.4.1 | 1.3.8 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.4.1 | Spread within 1.3.8 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 124.3 | 120.8 | 18 of 20 | 1.04 | - | 0.95 | 1.02 |
| Sampler, new code, 4K, 512 | 175.5 | 152.1 | 17 of 20 | 1.14 | - | 1.12 | 0.98 |
| Greedy code, 1K, 512 | 189.9 | 161.0 | 20 of 20 | 1.12 | - | 0.97 | 1.00 |
| Greedy code, 4K, 512 | 169.7 | 154.4 | 18 of 20 | 1.05 | - | 0.91 | 1.00 |
| Greedy code, 1K, 2,048 | 201.5 | 180.3 | 19 of 20 | 1.13 | 9 pairs, 1.12 | 1.01 | 1.01 |
| Greedy code, 4K, 2,048 | 187.3 | 160.4 | 19 of 20 | 1.13 | 18 pairs, 1.12 | 0.99 | 1.01 |

### Qwen3.8 27B 4-bit, DFlash2

| Test | 1.4.1 | 1.3.8 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.4.1 | Spread within 1.3.8 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 147.0 | 140.2 | 14 of 20 | 1.07 | - | 0.96 | 1.14 |
| Sampler, new code, 4K, 512 | 210.0 | 227.2 | 7 of 20 | 0.97 | - | 0.94 | 1.02 |
| Greedy code, 1K, 512 | 240.1 | 242.8 | 12 of 20 | 1.02 | - | 1.01 | 1.06 |
| Greedy code, 4K, 512 | 229.2 | 229.3 | 7 of 20 | 0.97 | - | 1.06 | 0.97 |
| Greedy code, 1K, 2,048 | 325.3 | 322.3 | 8 of 20 | 0.98 | 14 pairs, 0.97 | 0.99 | 1.01 |
| Greedy code, 4K, 2,048 | 268.9 | 241.6 | 11 of 20 | 1.02 | 13 pairs, 1.00 | 1.00 | 1.06 |

### Qwen3.8 Flash Next 4-bit, MTP

| Test | 1.4.1 | 1.3.8 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.4.1 | Spread within 1.3.8 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 152.3 | 157.1 | 7 of 20 | 0.98 | - | 1.08 | 0.98 |
| Sampler, new code, 4K, 512 | 191.4 | 195.2 | 10 of 20 | 1.00 | - | 0.96 | 0.85 |
| Greedy code, 1K, 512 | 193.0 | 187.8 | 14 of 20 | 1.02 | - | 1.01 | 0.97 |
| Greedy code, 4K, 512 | 193.9 | 206.0 | 9 of 20 | 0.98 | - | 0.99 | 1.01 |
| Greedy code, 1K, 2,048 | 219.6 | 226.3 | 8 of 20 | 0.99 | 12 pairs, 0.98 | 1.02 | 1.05 |
| Greedy code, 4K, 2,048 | 208.0 | 213.3 | 12 of 20 | 1.01 | 16 pairs, 1.00 | 0.95 | 0.96 |

- **1.4.1 and 1.3.8** are the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock.
- **Middle ratio** is the middle of the 20 pair ratios, 1.4.1 over 1.3.8. **Spread within** is the middle ratio of a release's second start over its first, the same prompts.
- **Equal-length pairs.** Long greedy replies changed length from start to start on both releases. That column keeps only pairs where both replies wrote the same number of tokens.
- **The line I set before the run.** A test counts as slower if its middle pair ratio is under 0.95 and at most 5 of 20 pairs are faster. No test of the 18 crossed it.
- **TFQ3, faster.** 18, 17, 20, 18, 19 and 19 of 20 pairs, 111 of 120 in all. The pairs of equal length agree, 1.12 on both long tests. The spread within 1.3.8 was 0.98 to 1.02, so the gain is outside what two starts of one release differ by.
- **Qwen3.8 27B and Flash Next 4-bit, level.** Middle ratios 0.97 to 1.07 and 0.98 to 1.02. The 1.07 is the 27B sampler on mixed text, 14 of 20 pairs, where two 1.3.8 starts differed by 1.14.
- **Reading the prompt.** Level on all three builds, middle ratios 1.00 to 1.01 on 11 of 12 tests. Flash Next 4-bit read 1.06 on one 4K test, 15 of 20 pairs.

## Did the text change

ELI5: The harness's identity test, 250 short greedy replies on the first start of each release, compared text for text.

- **250 of 250 the same** on each of the three builds, 750 of 750 in all, against the 1.3.8 start of the same morning.

## The summary page

ELI5: Only a setup I reran moves to 1.4.1. A setup I did not rerun keeps its older line.

- **Moved to 1.4.1,** from each build's latest start on 9 Dec. Qwen3.8 27B with the DFlash2 drafter, run `93cfc3308d91`. Flash Next 4-bit with MTP at 262,144 context and one user, run `716bdf201b72`. Flash Next TFQ3 at its card's context, run `4856f1a2d317`.
- **Left as they were, not rerun.** GLM-5.3 Flash stays on its 1.3.8 line. The job ran out of its time before that build. The Flash Next recipe line of 1,048,576 context and two users, Hy4-flash and the counting-toy lines also stay.
- **One start against one start.** The table below sets the latest 1.4.1 start beside the latest 1.3.8 start of 3 Dec. That is not the release comparison. The pairs above are.

| Build | Max, 1.4.1 | Max before | Median, 1.4.1 | Median before | Code, 1.4.1 | Code before |
|---|---|---|---|---|---|---|
| Qwen3.8 27B 4-bit | 318.6 | 333.5 | 145.4 | 146.4 | 221.7 | 216.8 |
| Flash Next 4-bit | 229.8 | 234.3 | 157.9 | 150.2 | 191.9 | 181.6 |
| Flash Next TFQ3 | 198.5 | 180.3 | 124.2 | 116.7 | 183.4 | 166.0 |

Figures are tok/s. All the "before" lines were 1.3.8 on max fans.

## The setup

ELI5: The same builds, serve lines and harness as finding 53, with 1.4.1 from TensorFold's Homebrew tap and 1.3.8 run from the copy Homebrew kept.

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.4.1, published on GitHub 9 Dec 2026 04:28 SGT, not a pre-release, tag `v1.4.1` at release commit `2ff9f5c3`. Installed from the project's Homebrew tap on 9 Dec 2026. The tap's change from 1.3.8, commit `16709aad`, is the formula's url and sha256 alone, and the sha256 `f4dfe671` equals the digest GitHub lists for the macOS download.
- **1.4.0** of 8 Dec 2026 was never installed here. 1.4.1 came out before my job started.
- **The 1.3.8 program** is the keg Homebrew kept in its Cellar, commit `fb00ac31`, run by its full path.
- **Serve lines.** Qwen3.8 27B, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 262144 --parallel 1 --drafter DFLASH2`. Flash Next 4-bit and TFQ3, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 262144 --parallel 1 --vision --prompt-cache-gib 8 --temperature 0 --no-update-check`.
- **Builds.** TensorFold/Qwen3.8-27B-MLX-4bit with the z-lab DFlash2 drafter. TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP and TensorFold/Qwen3.8-Flash-Next-TFQ3 with MTP drafts.
- **Thinking** off on every build.
- **Fans** held at maximum from the first start to the last. A sensor log read no throttling in any of the 12 starts.
- **Requests.** One user, streamed. Greedy, temperature 0, for code. Each model's own sampler for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Order.** 1.4.1, 1.3.8, 1.3.8, 1.4.1 on each build, a fresh server each start.
- **Times.** 9 Dec 2026, 08:54 to 10:30 SGT. Nothing else of the bench ran beside it.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same prompt on both releases.

## Check it yourself

- `rows.csv` holds every request of the 12 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/57_tensorfold_141_refresh` prints the median and range of each run.

## What I did not verify

- Why TFQ3 got faster. The release notes list much Flash Next work and I did not tie the gain to one change.
- GLM-5.3 Flash, Hy4-flash, the Flash Next recipe line at 1,048,576 context and two users, and the drafts-off setups on 1.4.1.
- More than one user at a time, and prompts over 4K.
- Whether any reply is a good answer. I read none of them for quality.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
