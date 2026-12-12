# Finding 53. TensorFold 1.3.8 against 1.3.7 on four builds, level

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: TensorFold 1.3.8 came out on 2 Dec 2026. I ran it against the 1.3.7 program Homebrew kept, on four TensorFold builds the summary page holds, both releases on one morning. Same prompts, same settings, fans at maximum. The two releases wrote at the same speed and gave the same answers.

**TensorFold 1.3.8 showed no speed change I can call against 1.3.7 on Qwen3.8 27B 4-bit, Qwen3.8 Flash Next 4-bit, Qwen3.8 Flash Next TFQ3 and GLM-5.3 Flash 4-bit. Middle pair ratios sat between 0.94 and 1.07 over 24 tests. The 0.94 was one Qwen3.8 27B test. I ran that test again with six fresh starts, and it read 0.97 with 37 of 90 pairs faster. 1,000 of 1,000 short greedy answers match 1.3.7. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, 3 and 4 Dec 2026.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Qwen3.8 27B, 4-bit**

Replies of 512 tokens.

| Prompt | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,796.8 tok/s<br>Decode: 248.1 tok/s | not run | not run | Prefill: 1,800.6 tok/s<br>Decode: 266.3 tok/s | not run | not run |
| **4K** (`4,096`) | Prefill: 1,887.9 tok/s<br>Decode: 231.1 tok/s<br>n = 10 | Prefill: 1,881.4 tok/s<br>Decode: 200.4 tok/s<br>n = 10 | Prefill: 1,875.0 tok/s<br>Decode: 145.1 tok/s<br>n = 60 | Prefill: 1,865.3 tok/s<br>Decode: 235.9 tok/s<br>n = 10 | Prefill: 1,864.8 tok/s<br>Decode: 204.9 tok/s<br>n = 10 | Prefill: 1,858.1 tok/s<br>Decode: 146.1 tok/s<br>n = 60 |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.7 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,795.5 tok/s<br>Decode: 330.6 tok/s | Prefill: 1,799.5 tok/s<br>Decode: 317.6 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 1,885.4 tok/s<br>Decode: 230.7 tok/s | Prefill: 1,864.4 tok/s<br>Decode: 241.7 tok/s |

**GLM-5.3 Flash, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,149.5 tok/s<br>Decode: 98.1 tok/s | not run | not run | Prefill: 1,154.4 tok/s<br>Decode: 101.7 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 1,145.3 tok/s<br>Decode: 100.7 tok/s | Prefill: 1,145.2 tok/s<br>Decode: 90.4 tok/s | Prefill: 1,142.1 tok/s<br>Decode: 81.7 tok/s | Prefill: 1,152.1 tok/s<br>Decode: 97.7 tok/s | Prefill: 1,148.3 tok/s<br>Decode: 93.5 tok/s | Prefill: 1,148.8 tok/s<br>Decode: 81.5 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.7 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,147.2 tok/s<br>Decode: 102.5 tok/s | Prefill: 1,147.5 tok/s<br>Decode: 102.7 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 1,145.4 tok/s<br>Decode: 101.0 tok/s | Prefill: 1,150.1 tok/s<br>Decode: 103.6 tok/s |

**Qwen3.8 Flash Next, TFQ3**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 2,077.1 tok/s<br>Decode: 168.8 tok/s | not run | not run | Prefill: 2,100.2 tok/s<br>Decode: 163.5 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 3,458.0 tok/s<br>Decode: 162.5 tok/s | Prefill: 3,479.9 tok/s<br>Decode: 165.9 tok/s | Prefill: 3,396.0 tok/s<br>Decode: 118.3 tok/s | Prefill: 3,469.2 tok/s<br>Decode: 160.6 tok/s | Prefill: 3,488.3 tok/s<br>Decode: 155.6 tok/s | Prefill: 3,412.8 tok/s<br>Decode: 118.0 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.7 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,194.3 tok/s<br>Decode: 179.1 tok/s | Prefill: 1,195.0 tok/s<br>Decode: 175.3 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,748.4 tok/s<br>Decode: 163.5 tok/s | Prefill: 2,780.9 tok/s<br>Decode: 165.4 tok/s |

**Qwen3.8 Flash Next, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.8 (non-greedy, code) | TensorFold 1.3.8 (non-greedy, mixed text) | TensorFold 1.3.7 (greedy, code) | TensorFold 1.3.7 (non-greedy, code) | TensorFold 1.3.7 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 2,117.6 tok/s<br>Decode: 211.8 tok/s | not run | not run | Prefill: 2,122.9 tok/s<br>Decode: 189.2 tok/s | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 3,691.9 tok/s<br>Decode: 211.0 tok/s | Prefill: 3,716.3 tok/s<br>Decode: 205.1 tok/s | Prefill: 3,600.7 tok/s<br>Decode: 154.0 tok/s | Prefill: 3,690.9 tok/s<br>Decode: 211.5 tok/s | Prefill: 3,717.4 tok/s<br>Decode: 178.7 tok/s | Prefill: 3,604.0 tok/s<br>Decode: 155.6 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.3.8 (greedy, code) | TensorFold 1.3.7 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,228.9 tok/s<br>Decode: 216.7 tok/s | Prefill: 1,234.0 tok/s<br>Decode: 217.8 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,922.5 tok/s<br>Decode: 221.9 tok/s | Prefill: 2,948.7 tok/s<br>Decode: 202.6 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Each build, both releases

ELI5: A pair is one prompt on one 1.3.8 start against the same prompt on one 1.3.7 start. Two starts a release give 20 pairs a test. The two spread columns show how far two starts of the same release differ, the yardstick for a change.

### Qwen3.8 27B 4-bit, DFlash2

| Test | 1.3.8 | 1.3.7 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.8 | Spread within 1.3.7 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 147.0 | 167.2 | 5 of 20 | 0.94 | - | 0.93 | 1.03 |
| Sampler, new code, 4K, 512 | 200.4 | 204.9 | 9 of 20 | 0.98 | - | 0.97 | 0.99 |
| Greedy code, 1K, 512 | 248.1 | 266.3 | 8 of 20 | 0.98 | - | 1.03 | 1.00 |
| Greedy code, 4K, 512 | 231.1 | 235.9 | 13 of 20 | 1.02 | - | 0.99 | 1.03 |
| Greedy code, 1K, 2,048 | 330.6 | 317.6 | 15 of 20 | 1.02 | 13 pairs, 1.03 | 0.99 | 0.98 |
| Greedy code, 4K, 2,048 | 230.7 | 241.7 | 7 of 20 | 0.99 | 13 pairs, 0.99 | 1.04 | 0.96 |

### Qwen3.8 Flash Next 4-bit, MTP

| Test | 1.3.8 | 1.3.7 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.8 | Spread within 1.3.7 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 154.0 | 155.6 | 9 of 20 | 0.98 | - | 0.93 | 1.03 |
| Sampler, new code, 4K, 512 | 205.1 | 178.7 | 14 of 20 | 1.06 | - | 0.87 | 1.05 |
| Greedy code, 1K, 512 | 211.8 | 189.2 | 17 of 20 | 1.07 | - | 0.99 | 1.00 |
| Greedy code, 4K, 512 | 211.0 | 211.5 | 11 of 20 | 1.01 | - | 1.03 | 1.01 |
| Greedy code, 1K, 2,048 | 216.7 | 217.8 | 10 of 20 | 1.00 | 10 pairs, 1.00 | 1.03 | 1.02 |
| Greedy code, 4K, 2,048 | 221.9 | 202.6 | 18 of 20 | 1.05 | 16 pairs, 1.04 | 1.01 | 1.01 |

### Qwen3.8 Flash Next TFQ3, MTP

| Test | 1.3.8 | 1.3.7 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.8 | Spread within 1.3.7 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 118.3 | 118.0 | 11 of 20 | 1.01 | - | 0.92 | 0.98 |
| Sampler, new code, 4K, 512 | 165.9 | 155.6 | 12 of 20 | 1.07 | - | 1.05 | 1.11 |
| Greedy code, 1K, 512 | 168.8 | 163.5 | 15 of 20 | 1.03 | - | 1.01 | 1.01 |
| Greedy code, 4K, 512 | 162.5 | 160.6 | 10 of 20 | 0.98 | - | 1.00 | 0.94 |
| Greedy code, 1K, 2,048 | 179.1 | 175.3 | 14 of 20 | 1.02 | 8 pairs, 1.01 | 0.97 | 1.01 |
| Greedy code, 4K, 2,048 | 163.5 | 165.4 | 7 of 20 | 0.98 | 18 pairs, 0.98 | 0.97 | 1.00 |

### GLM-5.3 Flash 4-bit, DFlash2

| Test | 1.3.8 | 1.3.7 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.3.8 | Spread within 1.3.7 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 81.7 | 81.5 | 9 of 20 | 1.00 | - | 0.91 | 0.98 |
| Sampler, new code, 4K, 512 | 90.4 | 93.5 | 8 of 20 | 0.98 | - | 0.97 | 1.00 |
| Greedy code, 1K, 512 | 98.1 | 101.7 | 6 of 20 | 0.95 | - | 1.03 | 1.06 |
| Greedy code, 4K, 512 | 100.7 | 97.7 | 13 of 20 | 1.02 | - | 0.93 | 0.95 |
| Greedy code, 1K, 2,048 | 102.5 | 102.7 | 9 of 20 | 0.99 | 8 pairs, 0.98 | 1.02 | 0.99 |
| Greedy code, 4K, 2,048 | 101.0 | 103.6 | 6 of 20 | 0.98 | 10 pairs, 0.97 | 0.99 | 0.93 |

- **1.3.8 and 1.3.7** are the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock.
- **Middle ratio** is the middle of the 20 pair ratios, 1.3.8 over 1.3.7. **Spread within** is the middle ratio of a release's second start over its first, the same prompts.
- **Equal-length pairs.** Long greedy replies changed length from start to start on both releases. That column keeps only pairs where both replies wrote the same number of tokens.
- **Leaning fast.** Flash Next 4-bit on greedy code at 1K and 512 tokens (1.07, 17 of 20) and at 4K and 2,048 tokens (1.05, 18 of 20). Its other four tests read 0.98 to 1.06, and the release notes call Flash Next flat on an M5 Ultra, so I call it a lean and not a result.
- **Leaning slow.** GLM-5.3 Flash on greedy code at 1K and 512 tokens (0.95, 6 of 20). Its other five tests read 0.98 to 1.02.
- **Reading the prompt.** Qwen3.8 27B at 4K read about 1% faster, middle ratios 1.01 on the three 4K tests with 512-token replies, 58 of 60 pairs. The other three builds read 0.99 to 1.00.

## The test I ran again

ELI5: I set a line before the run. A test counts as slower if its middle pair ratio is under 0.95 and at most 5 of 20 pairs are faster. One test of 24 crossed it, so I tested that one harder before saying anything.

Qwen3.8 27B with its own sampler on mixed text read 147.0 tok/s on 1.3.8 against 167.2 on 1.3.7, ratio 0.94, 5 of 20 pairs faster. The sampler writes a different reply each run, so this test swings more than the greedy ones. The second test had its own line, set before its first row. Slower is confirmed if the middle ratio is under 0.95 and at most 25% of the pairs are faster.

| Qwen3.8 27B, sampler, mixed, 4K, 512 | Starts a release | 1.3.8 | 1.3.7 | Faster pairs | Middle ratio |
|---|---|---|---|---|---|
| First test, 3 Dec 2026 | 2, 5 runs each | 147.0 | 167.2 | 5 of 20 | 0.94 |
| Second test, cut short, 3 Dec 2026 | 2, 10 runs each | 143.7 | 143.9 | 26 of 40 | 1.04 |
| **Second test in full, 4 Dec 2026, the one that decides** | 3, 10 runs each | 143.7 | 144.0 | 37 of 90 | 0.97 |

- **Not slower by that rule.** 0.97 is over 0.95, and 37 of 90 is 41.1%, over 25%.
- **Starts of one release differ as much.** Over the three starts of the full second test, the same prompts read 0.95 to 1.02 within 1.3.7 and 0.98 to 1.05 within 1.3.8.
- **Why one was cut short.** The Mac crashed at 07:36 SGT on 3 Dec between two starts, in macOS's own backup process, with no model server running. I ran all six starts again the next day. The four finished starts are shown here and did not decide.

## Did the text change

ELI5: The harness's identity test, 250 short greedy replies on the first start of each release, compared text for text.

- **250 of 250 the same** on each of the four builds, 1,000 of 1,000 in all, against the 1.3.7 start of the same morning.

## What the release notes say

ELI5: The author compared the same two releases on an M5 Ultra too, so the two reads can sit side by side.

- **Their reads.** Equal tokens on every model. Writing flat, prompt reading at 8K up a little on Qwen3.8 27B.
- **Mine.** The same direction on every point. My prompts were 1K and 4K, and my GLM-5.3 Flash build is the 4-bit one where theirs is TFQ3.
- **Not here.** The main new thing for a Mac in 1.3.8 is Inkling 2 Mini in EXL3 form. This finding does not cover it.

## The summary page

ELI5: Only a setup I reran moves to 1.3.8. A setup I did not rerun keeps its older line.

- **Moved to 1.3.8,** from each build's latest start on 3 Dec. Qwen3.8 27B with the DFlash2 drafter, run `efba76f30dc3`. Flash Next 4-bit with MTP at 262,144 context and one user, run `d6e636cc4edc`. Flash Next TFQ3 at its card's context, run `4a1bf790a71c`. GLM-5.3 Flash with the DFlash2 draft model, run `2cf642c4040f`.
- **Left as they were, not rerun.** The Flash Next recipe line of 1,048,576 context and two users, Hy4-flash, GLM-5.3 Flash with MTP drafts, and the counting-toy lines.
- **The fans changed too.** The 1.3.7 lines of 30 Nov ran on stock fans and these ran on max fans. So a new summary figure beside an old one is not a release comparison. The pairs above are, since both releases ran on max fans.

| Build | Max, 1.3.8 | Max before | Median, 1.3.8 | Median before | Code, 1.3.8 | Code before |
|---|---|---|---|---|---|---|
| Qwen3.8 27B 4-bit | 333.5 | 329.9 | 146.4 | 140.4 | 216.8 | 210.3 |
| Flash Next 4-bit | 234.3 | 219.6 | 150.2 | 151.7 | 181.6 | 185.0 |
| Flash Next TFQ3 | 180.3 | 175.3 | 116.7 | 116.6 | 166.0 | 157.7 |
| GLM-5.3 Flash 4-bit | 104.2 | 102.5 | 81.9 | 82.1 | 89.0 | 90.9 |

The GLM-5.3 Flash max before was the 1.3.4 line with MTP drafts. All the others were 1.3.7. Figures are tok/s.

## The setup

ELI5: The same builds, serve lines and harness as finding 48, with 1.3.8 from TensorFold's Homebrew tap and 1.3.7 run from the copy Homebrew kept.

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.3.8, published on GitHub 2 Dec 2026 15:56 SGT, not a pre-release, tag `v1.3.8` at commit `fb00ac31`. Installed from the project's Homebrew tap on 3 Dec 2026. The tap's change from 1.3.7, commit `60c71dd9`, is the formula's url and sha256 alone, and the sha256 `fb7a255b` equals the digest GitHub lists for the macOS download.
- **The 1.3.7 program** is the keg Homebrew kept in its Cellar, commit `b3366549`, run by its full path.
- **Serve lines.** Qwen3.8 27B, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 262144 --parallel 1 --drafter DFLASH2`. Flash Next 4-bit and TFQ3, `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 262144 --parallel 1 --vision --prompt-cache-gib 8 --temperature 0 --no-update-check`. GLM-5.3 Flash, the first line with `--context 131072` and its own draft model.
- **Builds.** TensorFold/Qwen3.8-27B-MLX-4bit with the z-lab DFlash2 drafter. TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP and TensorFold/Qwen3.8-Flash-Next-TFQ3 with MTP drafts. TensorFold/GLM-5.3-Flash-MLX-4bit-MTP with the incoai DFlash2 draft model.
- **Thinking** off on every build.
- **Fans** held at maximum from the first start of each job to the last. A sensor log read no throttling in any start.
- **Requests.** One user, streamed. Greedy, temperature 0, for code. Each model's own sampler for mixed text and for new code. 5 timed runs a cell after a warm-up, 10 in the second test.
- **Order.** 1.3.8, 1.3.7, 1.3.7, 1.3.8 on each build, a fresh server each start. The second test ran 1.3.7, 1.3.8, 1.3.8, 1.3.7, 1.3.7, 1.3.8.
- **Times.** 3 Dec 2026, 04:26 to 07:08 SGT, the cut-short second test 07:14 to 07:32 SGT, and the full one 4 Dec 2026, 08:32 to 09:00 SGT.
- **Beside the runs.** From 04:56 to 07:18 SGT on 3 Dec the Mac was also copying another model to an outside drive and then checking the copy. Both releases of Flash Next, TFQ3 and GLM-5.3 Flash ran beside that. The first Qwen3.8 27B test was over by then, and the full second test had nothing beside it.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same prompt on both releases.

## Check it yourself

- `rows.csv` holds every request of the 26 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings. The second test's runs say "confirm" in their settings.
- From the top of the repository, `python3 tools/summarize.py findings/53_tensorfold_138_refresh` prints the median and range of each run.

## What I did not verify

- Hy4-flash, the Flash Next recipe line at 1,048,576 context and two users, and the drafts-off setups on 1.3.8.
- More than one user at a time, and prompts over 4K.
- Whether any reply is a good answer. I read none of them for quality.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
