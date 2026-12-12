# Finding 48. TensorFold 1.3.7 against 1.3.5 on four builds, level on Qwen, GLM-5.3 Flash a little faster

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: TensorFold 1.3.7 came out on 28 Nov 2026. I ran it against the 1.3.5 program Homebrew kept, on four TensorFold builds the summary page holds, both releases on one morning. Same prompts, same settings. Three Qwen builds wrote at the same speed. GLM-5.3 Flash wrote a little faster on short replies. The answers matched.

**TensorFold 1.3.7 showed no speed change I can call against 1.3.5 on Qwen3.8 27B 4-bit, Qwen3.8 Flash Next 4-bit and Qwen3.8 Flash Next TFQ3. Middle pair ratios sat between 0.95 and 1.05. GLM-5.3 Flash 4-bit leaned 3 to 7% faster on its four tests with 512-token replies, 66 of 80 pairs, and was level at 2,048 tokens. Each build ran in the order 1.3.7, 1.3.5, 1.3.5, 1.3.7 on 30 Nov 2026, with a fresh server each start. 1,000 of 1,000 short greedy answers match 1.3.5. Mac Studio M5 Ultra 512 GB, one user, 5 timed runs a cell.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Qwen3.8 27B, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) | TensorFold 1.3.5 (greedy, code) | TensorFold 1.3.5 (non-greedy, code) | TensorFold 1.3.5 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,802.9 tok/s<br>Decode: 237.5 tok/s | not run | not run | Prefill: 1,795.9 tok/s<br>Decode: 274.3 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 1,863.6 tok/s<br>Decode: 215.2 tok/s | Prefill: 1,680.1 tok/s<br>Decode: 209.4 tok/s | Prefill: 1,856.4 tok/s<br>Decode: 143.8 tok/s | Prefill: 1,863.9 tok/s<br>Decode: 220.7 tok/s | Prefill: 1,625.8 tok/s<br>Decode: 228.8 tok/s | Prefill: 1,856.7 tok/s<br>Decode: 146.7 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.5 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,790.9 tok/s<br>Decode: 331.4 tok/s | Prefill: 1,800.6 tok/s<br>Decode: 320.2 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 1,861.5 tok/s<br>Decode: 243.3 tok/s | Prefill: 1,724.1 tok/s<br>Decode: 242.0 tok/s |

**GLM-5.3 Flash, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) | TensorFold 1.3.5 (greedy, code) | TensorFold 1.3.5 (non-greedy, code) | TensorFold 1.3.5 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,155.1 tok/s<br>Decode: 103.8 tok/s | not run | not run | Prefill: 1,154.8 tok/s<br>Decode: 100.7 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 1,162.5 tok/s<br>Decode: 104.1 tok/s | Prefill: 1,025.7 tok/s<br>Decode: 92.7 tok/s | Prefill: 1,158.3 tok/s<br>Decode: 82.0 tok/s | Prefill: 1,162.3 tok/s<br>Decode: 96.6 tok/s | Prefill: 1,012.5 tok/s<br>Decode: 89.3 tok/s | Prefill: 1,157.9 tok/s<br>Decode: 81.8 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.5 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,094.0 tok/s<br>Decode: 100.3 tok/s | Prefill: 1,058.8 tok/s<br>Decode: 100.1 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 1,053.8 tok/s<br>Decode: 100.7 tok/s | Prefill: 1,042.3 tok/s<br>Decode: 99.2 tok/s |

**Qwen3.8 Flash Next, TFQ3**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) | TensorFold 1.3.5 (greedy, code) | TensorFold 1.3.5 (non-greedy, code) | TensorFold 1.3.5 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 2,081.7 tok/s<br>Decode: 164.4 tok/s | not run | not run | Prefill: 2,084.8 tok/s<br>Decode: 161.4 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 3,487.6 tok/s<br>Decode: 158.5 tok/s | Prefill: 3,517.1 tok/s<br>Decode: 155.2 tok/s | Prefill: 3,433.7 tok/s<br>Decode: 116.7 tok/s | Prefill: 3,487.2 tok/s<br>Decode: 155.6 tok/s | Prefill: 3,519.4 tok/s<br>Decode: 156.7 tok/s | Prefill: 3,434.5 tok/s<br>Decode: 120.6 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.5 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,198.6 tok/s<br>Decode: 176.0 tok/s | Prefill: 1,205.1 tok/s<br>Decode: 179.8 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,818.9 tok/s<br>Decode: 159.3 tok/s | Prefill: 2,736.5 tok/s<br>Decode: 168.9 tok/s |

**Qwen3.8 Flash Next, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) | TensorFold 1.3.5 (greedy, code) | TensorFold 1.3.5 (non-greedy, code) | TensorFold 1.3.5 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 2,141.5 tok/s<br>Decode: 187.7 tok/s | not run | not run | Prefill: 2,121.2 tok/s<br>Decode: 198.6 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 3,685.2 tok/s<br>Decode: 205.6 tok/s | Prefill: 3,573.6 tok/s<br>Decode: 191.0 tok/s | Prefill: 3,608.3 tok/s<br>Decode: 152.1 tok/s | Prefill: 3,690.9 tok/s<br>Decode: 203.2 tok/s | Prefill: 3,709.1 tok/s<br>Decode: 178.0 tok/s | Prefill: 3,624.7 tok/s<br>Decode: 150.1 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.5 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,237.6 tok/s<br>Decode: 227.5 tok/s | Prefill: 1,231.8 tok/s<br>Decode: 224.4 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,870.1 tok/s<br>Decode: 200.8 tok/s | Prefill: 2,933.1 tok/s<br>Decode: 203.2 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Each build, both releases

ELI5: A pair is one prompt on one 1.3.7 start against the same prompt on one 1.3.5 start. Two starts a release give 20 pairs a test. The two spread columns show how far two starts of the same release differ, the yardstick for a change.

### Qwen3.8 27B 4-bit, DFlash2

| Test | 1.3.7 | 1.3.5 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.7 | Spread within 1.3.5 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 143.8 | 146.7 | 8 of 20 | 0.98 | - | 0.95 | 0.95 |
| Sampler, new code, 4K, 512 | 209.4 | 228.8 | 11 of 20 | 1.01 | - | 0.99 | 0.97 |
| Greedy code, 1K, 512 | 237.5 | 274.3 | 7 of 20 | 0.95 | - | 1.00 | 1.01 |
| Greedy code, 4K, 512 | 215.2 | 220.7 | 5 of 20 | 0.97 | - | 1.01 | 0.98 |
| Greedy code, 1K, 2,048 | 331.4 | 320.2 | 12 of 20 | 1.04 | 12 pairs, 1.04 | 0.97 | 0.99 |
| Greedy code, 4K, 2,048 | 243.3 | 242.0 | 11 of 20 | 1.01 | 12 pairs, 1.01 | 0.98 | 1.04 |

### Qwen3.8 Flash Next 4-bit, MTP

| Test | 1.3.7 | 1.3.5 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.7 | Spread within 1.3.5 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 152.1 | 150.1 | 12 of 20 | 1.03 | - | 1.05 | 0.99 |
| Sampler, new code, 4K, 512 | 191.0 | 178.0 | 13 of 20 | 1.05 | - | 1.03 | 1.04 |
| Greedy code, 1K, 512 | 187.7 | 198.6 | 7 of 20 | 0.96 | - | 0.97 | 1.01 |
| Greedy code, 4K, 512 | 205.6 | 203.2 | 12 of 20 | 1.01 | - | 0.85 | 0.96 |
| Greedy code, 1K, 2,048 | 227.5 | 224.4 | 14 of 20 | 1.02 | 10 pairs, 1.05 | 0.97 | 1.08 |
| Greedy code, 4K, 2,048 | 200.8 | 203.2 | 10 of 20 | 0.98 | 16 pairs, 0.97 | 0.99 | 0.99 |

### Qwen3.8 Flash Next TFQ3, MTP

| Test | 1.3.7 | 1.3.5 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.7 | Spread within 1.3.5 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 116.7 | 120.6 | 7 of 20 | 0.98 | - | 0.98 | 1.00 |
| Sampler, new code, 4K, 512 | 155.2 | 156.7 | 11 of 20 | 1.01 | - | 0.98 | 1.01 |
| Greedy code, 1K, 512 | 164.4 | 161.4 | 13 of 20 | 1.01 | - | 0.99 | 0.97 |
| Greedy code, 4K, 512 | 158.5 | 155.6 | 9 of 20 | 0.98 | - | 1.00 | 1.01 |
| Greedy code, 1K, 2,048 | 176.0 | 179.8 | 13 of 20 | 1.01 | 10 pairs, 1.00 | 0.98 | 1.01 |
| Greedy code, 4K, 2,048 | 159.3 | 168.9 | 5 of 20 | 0.97 | 14 pairs, 0.98 | 1.01 | 0.95 |

### GLM-5.3 Flash 4-bit, DFlash2

| Test | 1.3.7 | 1.3.5 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.7 | Spread within 1.3.5 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 82.0 | 81.8 | 15 of 20 | 1.05 | - | 1.01 | 1.00 |
| Sampler, new code, 4K, 512 | 92.7 | 89.3 | 19 of 20 | 1.06 | - | 0.98 | 0.96 |
| Greedy code, 1K, 512 | 103.8 | 100.7 | 15 of 20 | 1.03 | - | 0.94 | 0.99 |
| Greedy code, 4K, 512 | 104.1 | 96.6 | 17 of 20 | 1.07 | - | 0.99 | 0.99 |
| Greedy code, 1K, 2,048 | 100.3 | 100.1 | 8 of 20 | 0.99 | 8 pairs, 1.02 | 0.98 | 1.00 |
| Greedy code, 4K, 2,048 | 100.7 | 99.2 | 11 of 20 | 1.03 | 9 pairs, 1.00 | 0.99 | 1.04 |

- **1.3.7 and 1.3.5** are the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock.
- **Middle ratio** is the middle of the 20 pair ratios, 1.3.7 over 1.3.5. **Spread within** is the middle ratio of a release's second start over its first, the same prompts.
- **The pooled figures and the ratio can disagree.** Qwen3.8 27B on new code with its sampler reads 209.4 against 228.8 pooled, yet the pairs sit at 1.01 with 11 of 20 faster. The sampler writes a different reply each run, so the pair on one prompt is the fairer reading.
- **Equal-length pairs.** Long greedy replies changed length from start to start on both releases, so some 2,048-token pairs are not the same text. That column keeps only pairs where both replies wrote the same number of tokens.
- **GLM-5.3 Flash leans fast on short replies.** Its four 512-token tests read 1.05, 1.06, 1.03 and 1.07, with 15, 19, 15 and 17 of 20 pairs faster, 66 of 80. The same release's two starts differ by 0.94 to 1.01 on those tests. At 2,048 tokens it is level, 0.99 and 1.03. The release notes claim no GLM speed change on Metal, so I call it a lean, not a result.
- **Leaning slow, 3 to 5%.** Qwen3.8 27B greedy code at 1K and 512 tokens (0.95, 7 of 20) and at 4K (0.97, 5 of 20). Flash Next 4-bit greedy code at 1K and 512 tokens (0.96, 7 of 20). TFQ3 greedy code at 4K and 2,048 tokens (0.97, 5 of 20). None passes 5%, and no build leans slow on all its tests.
- **Reading the prompt** was level, middle ratios 1.00 to 1.02 on 15 of 16 cells. The other cell was Flash Next 4-bit on new code with its sampler at 4K, 3,573.6 against 3,709.1 tok/s, ratio 0.95, 4 of 20 pairs faster. Its three other cells on the same build read 1.00.

## Did the text change

ELI5: The harness's identity test, 250 short greedy replies on the first start of each release, compared text for text.

- **250 of 250 the same** on each of the four builds, 1,000 of 1,000 in all, by the harness's identity test against the 1.3.5 start of the same morning.

## What the release notes say

ELI5: The author's own reads for this release, beside mine. Theirs compare 1.3.7 with 1.3.6. Mine compare it with 1.3.5, since 1.3.6 was never installed here.

- **Their reads, on an M5 Ultra against 1.3.6.** Flash Next flat at one stream. Qwen3.8 27B flat, with and without its DFlash 2 drafter. Identical tokens in every cell.
- **Mine, against 1.3.5.** The same on those builds. Level speed and the same text.
- **Not tested here.** The notes' Inkling 2 Mini figures, and Flash Next at four streams. I ran one user.

## The summary page

ELI5: Only a setup I reran moves to 1.3.7. A setup I did not rerun keeps its 1.3.5 line.

- **Moved to 1.3.7,** from each build's latest start. Qwen3.8 27B with the DFlash2 drafter, run `ea2b6afc0c4d`. Flash Next 4-bit with MTP at 262,144 context and one user, run `35249f89771c`. Flash Next TFQ3 at its card's context, run `9a64ee8e6ff3`. GLM-5.3 Flash with the DFlash2 draft model, run `5e2f924abfad`.
- **Left on 1.3.5, not rerun.** Flash Next 4-bit and TFQ3 at the recipe line of 1,048,576 context and two users, and Hy4-flash. The code column holds one setup a model, so the two recipe-line code lines are retired and the 262,144 setup holds the code cell.
- **Left on 1.3.4, not rerun.** GLM-5.3 Flash with MTP drafts, Hy4-flash with `TF_HY4_DRAFT_BITS=8`, and the counting-toy lines.
- **What a reader sees.** Qwen3.8 27B max 329.9, median 140.4, code 210.3, from 325.7, 156.9 and 204.4. Flash Next 4-bit max 219.6, median 151.7, code 185.0, from 223.4, 150.9 and 191.1. Flash Next TFQ3 max 175.3, median 116.6, code 157.7, from 180.7, 115.3 and 150.2. GLM-5.3 Flash median 82.1 and code 90.9 on 1.3.7, from 83.2 and 93.7, and max 102.5 still from the 1.3.4 MTP-drafts line.
- **The front page order changes.** Flash Next 4-bit at 151.7 now leads the daily-use line and Qwen3.8 27B is second at 140.4. That swap comes from which start is latest, not from the release.
- **A latest start can move a few percent on a level release.** Qwen3.8 27B's median read 156.9 on its latest 1.3.5 start of 26 Nov and 140.4 on this morning's latest 1.3.7 start, against 147.1 on the first. Both releases' second starts read about 5% under their first on that test this morning. The pairs above show no change.

## The setup

ELI5: The same builds, serve lines and harness as findings 42 and 43, with 1.3.7 from TensorFold's Homebrew tap and 1.3.5 run from the copy Homebrew kept.

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.3.7, published on GitHub 28 Nov 2026 06:51 SGT, not a pre-release, tag `v1.3.7` at commit `b3366549`. Installed from the project's Homebrew tap on 30 Nov 2026. The tap's change from 1.3.5, commit `025f99ac`, is the formula's url and sha256 alone, and the sha256 `cdf5b840` equals the digest GitHub lists for `tensorfold-1.3.7-macos-arm64.tar.gz`. `tensorfold-native --version` prints 1.3.7.
- **The 1.3.5 program** is the keg Homebrew kept in its Cellar, run by its full path. It prints 1.3.5. Nothing was installed for it. 1.3.6 was never installed here.
- **Serve lines.** Qwen3.8 27B, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 262144 --parallel 1 --drafter DFLASH2`. Flash Next 4-bit and TFQ3, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 262144 --parallel 1 --vision --prompt-cache-gib 8 --temperature 0 --no-update-check`. GLM-5.3 Flash, the first line with `--context 131072` and its own draft model.
- **Builds.** TensorFold/Qwen3.8-27B-MLX-4bit with the z-lab DFlash2 drafter. TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP and TensorFold/Qwen3.8-Flash-Next-TFQ3 with MTP drafts. TensorFold/GLM-5.3-Flash-MLX-4bit-MTP with the incoai DFlash2 draft model.
- **Thinking** off on every build.
- **Requests.** One user, streamed. Greedy, temperature 0, for code. Each model's own sampler for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Times.** 30 Nov 2026, 08:43 to 10:24 SGT. The settings text in `runs.csv` says "same-night". The runs were in the morning.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same prompt on both releases.

## Check it yourself

- `rows.csv` holds every request of the 16 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/48_tensorfold_137_refresh` prints the median and range of each run.

## What I did not verify

- Hy4-flash, the Flash Next recipe line at 1,048,576 context and two users, and the drafts-off setups on 1.3.7. They were left out for time.
- DeepSeek V4.1 Flash on 1.3.7. Its server is built from source, and that build is not done.
- More than one user at a time, and prompts over 4K.
- Whether any reply is a good answer. I read none of them for quality.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
