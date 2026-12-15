# Finding 61. Amazon Ergo 1.1T, FITQ 3.31 bpw, on one Mac, 31.1 tok/s on mixed text and up to 51.8 on code

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, a fork with no release.** This page ran botdevhq/tensorfold-fitq-m5, a fork of TensorFold's small engine, at commit f9a2bd71. It is not part of TensorFold and has no release. It may change at any time. To match these figures, build that exact commit.

ELI5: Amazon Ergo is a 1.1 trillion parameter model. Its own files are too big for a 512 GB Mac. botdevhq squeezed it to 426 GiB in a format called FITQ and wrote an engine that reads it. I ran that pack on that engine, on the same harness and prompts as every other model on this page. It is the first of several Ergo packs I am putting through the same tests.

**The FITQ 3.31 bpw pack of Amazon Ergo wrote 31.1 tok/s with the model's own sampler on mixed text and 43.9 to 51.8 tok/s on greedy code, the middle of 10 runs over two starts, on botdevhq's fork of TensorFold's mlx_tf with the DSpark drafter. It read a 4K prompt at about 1,220 tok/s and peaked at 443.0 GiB of memory. Its author publishes a KL divergence of 0.0137 against Amazon's MXFP8 files. Four of 40 greedy code replies ended early with a tool-call finish, and the GPU was throttled for about 3% of each long start with the fans at maximum. Mac Studio M5 Ultra 512 GB, one user, 5 timed runs a cell, 12 Dec 2026.**

![Bars of writing speed in tokens per second for Amazon Ergo 1.1T, FITQ 3.31 bpw, on one Mac Studio M5 Ultra 512 GB, thinking off, the middle of 10 runs a bar. Mixed text 31.1. New code with the model's own sampler 44.3. Greedy code at a 1K prompt 43.9 and at 4K 45.2. Greedy code with replies up to 2,048 tokens, 45.4 at 1K and 51.8 at 4K.](chart_write.png)

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | Ergo FITQ 3.31 bpw (greedy, code) | Ergo FITQ 3.31 bpw (non-greedy, code) | Ergo FITQ 3.31 bpw (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,227.7 tok/s<br>Decode: 45.2 tok/s | Prefill: 1,224.4 tok/s<br>Decode: 44.3 tok/s | Prefill: 1,216.0 tok/s<br>Decode: 31.1 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 956.6 tok/s<br>Decode: 43.9 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | Ergo FITQ 3.31 bpw (greedy, code) |
|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,221.6 tok/s<br>Decode: 51.8 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 955.8 tok/s<br>Decode: 45.4 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.

## 4K, 32K and 128K prompts, added 13 Dec 2026

ELI5: The rows above stop at a 4K prompt. A day later I ran the same three tests at 4K, 32K and 128K, with 5 timed runs a cell from one start, to see whether the speed holds when the prompt is long.

Replies of 512 tokens.

| Prompt (`n`) | FITQ 3.31 bpw (greedy, code) | FITQ 3.31 bpw (non-greedy, code) | FITQ 3.31 bpw (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 1,234.5 tok/s<br>Decode: 47.7 tok/s | Prefill: 1,232.7 tok/s<br>Decode: 44.4 tok/s | Prefill: 1,219.6 tok/s<br>Decode: 32.3 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 1,228.2 tok/s<br>Decode: 40.1 tok/s | Prefill: 1,210.2 tok/s<br>Decode: 40.4 tok/s | Prefill: 1,204.0 tok/s<br>Decode: 29.1 tok/s |
| **128K** (`131,072`) `n = 5` | Prefill: 862.6 tok/s<br>Decode: 35.9 tok/s | Prefill: 868.2 tok/s<br>Decode: 37.1 tok/s | Prefill: 875.6 tok/s<br>Decode: 27.6 tok/s |

- Each figure is the middle of 5 timed runs from one start, on 13 Dec 2026. Greedy is temperature 0. Non-greedy is the pack's own sampler. No cell is bold, because there is one setup.
- **The 4K and 32K rows use the README's Recommended Daily Driver,** context 131,072, as the rows above do. **The 128K row uses the README's Extended 256K Context line,** `--max-context 262144`, because this engine's tokenizer counts 140,446 to 158,809 tokens in my 128K prompts.
- **Decode holds most of its speed.** Greedy code wrote 47.7 tok/s at 4K, 40.1 at 32K and 35.9 at 128K, which is 0.75 times the 4K figure. Mixed text wrote 32.3, 29.1 and 27.6.
- **The 4K row agrees with the day before.** 47.7, 44.4 and 32.3 here against 45.2, 44.3 and 31.1 above.
- **Prefill holds at about 1,200 to 1,235 tok/s to 32K, and is about 860 to 876 at 128K.** The first token came at 3.8 s for a 4K prompt, about 30 s for 32K and 165 to 168 s for 128K.
- **Five of 10 code replies at 32K ended early with a tool-call finish,** at 74 to 89 tokens and one at 486. That is the same early stop as on 12 Dec, more often. Every reply at 4K and at 128K ran to its 512-token limit.
- **Memory.** Peak less the use before the start was 448.3 GiB on the first start and 456.0 GiB on the 128K start.
- **The GPU throttled more than on 12 Dec.** 43.3% of the sensor readings on the first start and 78.5% on the 128K start, with the fans at maximum. I cannot tell how much that lowered the long rows. The 4K row was measured first and matches the day before.
- **Beside the SiOQ pack.** The same three sizes on the same day are side by side in [finding 70](../70_ergo_sioq_343).
- **Every row is good.** 54 of 54 speed rows, which is 45 timed runs and 9 warm-ups. Nothing else of the bench ran beside it. Runs `e2f53f62419d` and `529cedff9692`, 16:23 to 17:38 SGT.

## Decode and prefill

ELI5: Every timed request gives two speeds. Prefill is how fast the engine read the prompt. Decode is how fast it wrote the reply. Six tests, each run five times on each of two fresh server starts with thinking off. Each figure is the middle of the ten.

| Test | Decode, start a | Decode, start b | Decode, middle of 10 | Decode, range of 10 | Prefill, middle of 10 | First token |
|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 33.9 | 30.9 | 31.1 | 29.0 to 37.0 | 1,216.0 | 3.9 s |
| Own sampler, new code, 4K prompt, 512-token replies | 41.8 | 45.6 | 44.3 | 34.5 to 145.0 | 1,224.4 | 3.9 s |
| Greedy code, 1K prompt, 512-token replies | 42.0 | 45.8 | 43.9 | 36.2 to 56.0 | 956.6 | 1.1 s |
| Greedy code, 4K prompt, 512-token replies | 39.4 | 47.0 | 45.2 | 36.5 to 51.2 | 1,227.7 | 3.9 s |
| Greedy code, 1K prompt, replies up to 2,048 tokens | 49.8 | 38.0 | 45.4 | 37.4 to 54.3 | 955.8 | 1.1 s |
| Greedy code, 4K prompt, replies up to 2,048 tokens | 51.2 | 52.3 | 51.8 | 36.5 to 54.4 | 1,221.6 | 3.8 s |

- Figures are tok/s. Both speeds come from the same ten requests of each test.
- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens over the time to the first token. It depends on the prompt, not on the reply, so the two 4K code tests agree and so do the two 1K ones.
- **Thinking on,** one start. 35.6 tok/s on mixed text and 31.8 on new code with the model's own sampler. Every one of those 512-token replies was reasoning text.
- **One row read 145.0 tok/s by my clock** and 43.7 by the engine's own count. The reply reached my client in a burst. It does not move the middle value.
- **Two starts differ.** Start b's 1K test with long replies reads 38.0 because two of its five replies were 56 and 94 tokens long. Short replies time poorly, so read that cell with the lengths below.
- **More on prefill,** by start and with what the engine reused between requests, is in the next section.

## More on prefill

ELI5: The table above has prefill for each test. This section breaks it down by start, and says how cold each read was.

| Prompt | Start a | Start b | Start c, thinking on | First token |
|---|---|---|---|---|
| 4K, code | 1,231.2 | 1,217.6 | 1,224.7 | about 3.8 to 3.9 s |
| 4K, mixed text | 1,221.0 | 1,211.0 | 1,214.3 | about 3.9 s |
| 1K, code | 951.1 | 961.4 | not run | about 1.1 s |

- Figures are tok/s, the middle of each start's timed runs at that prompt size, 15 runs for 4K code on starts a and b, 10 for 1K code, 5 for the rest.
- **Method.** The prompt's tokens over the time to the first token. A 4K prompt here is about 4,630 tokens, so 4,634 tokens in 3.88 s is 4,634 / 3.88 = 1,194 tok/s on one run.
- **The summary page shows 1,224.3 tok/s** for this pack, at a 4K code prompt. That is the middle of 19 runs on the two starts the page's lines use, start b and start c.
- **About 1,220 tok/s at 4K and about 956 at 1K.** A longer prompt read faster for each token here, as on most engines on the page.
- **Not always a cold read.** This engine keeps prompt state between requests. A probe request reported 62 of 63 prompt tokens as cached. My timed prompts differ from one another, and each carries a random first line, but a shared opening can still be reused. On start a every timed row reported 43 to 45 reused tokens. On starts b and c all but one row reported none. That is at most 45 tokens out of about 4,630, under 1%. The page's prefill figure leaves out any row that reused more than 16.
- **Long prompts were not run.** Nothing here above 4K, so this finding says nothing about reading at 32K or 64K.

## Reply lengths and early stops

ELI5: How long each greedy reply ran. It matters because a short reply times poorly, and because four replies stopped early for a reason I did not expect. It is not a test of whether the engine repeats itself.

| Greedy test | Start a, tokens written | Start b, tokens written | Same length |
|---|---|---|---|
| Code, 1K prompt, limit 512 | 512, 512, 512, 76, 191 | 512, 512, 512, 512, 512 | 3 of 5 |
| Code, 4K prompt, limit 512 | 512 five times | 512 five times | 5 of 5 |
| Code, 1K prompt, limit 2,048 | 2,048, 2,048, 2,048, 1,084, 2,048 | 1,554, 56, 2,048, 94, 2,048 | 2 of 5 |
| Code, 4K prompt, limit 2,048 | 1,749, 2,048, 1,378, 2,048, 2,048 | 1,913, 2,048, 2,048, 2,048, 1,983 | 2 of 5 |

- **Why this table is here.** It explains the wide ranges in the speed table, and it shows the early stops below. An earlier draft read it as a test of whether the text changes between starts. It cannot be one. My harness puts a random session line ahead of every timed prompt, so the two starts never received the same input.
- **No text comparison was made in this finding.** There is one engine and one release here, so there is nothing to compare its text against.
- **Four of 40 greedy replies ended early with the finish reason `tool_calls`,** at 76, 191, 56 and 94 tokens. My requests declared no tools. I keep timings and not text, so I did not see what the model wrote there.
- **This voids no speed here.** There is no release-against-release ratio in this finding. A long-reply speed is the speed of whatever text that start wrote.
- **Short answers.** The 250-question identity test ran on start a only and every row answered. It was not compared between starts.

## Quality

ELI5: A pack this compressed could have drifted from the real model. Its author measured how far, and I show that figure with what it was measured against.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the pack | 0.0137 against Amazon's MXFP8 files, 22,131 tokens | [the pack's page](https://huggingface.co/botdevhq/Ergo-1.1T-FITQ-3.31bpw), the author's, read 12 Dec 2026 |
| Top-1 agreement | 96.5% | the same page |

- **Lower KL is closer to the original.** I did not measure it.
- **The baseline matters.** MXFP8 is itself a compressed copy of Ergo. Other Ergo packs are measured against BF16, the uncompressed weights, and on a different 65,472-token set. So this figure and theirs are not one scale.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used with nothing loaded.

- **Peak 443.0 GiB.** Used memory rose from 42.5 GiB idle to 485.5 GiB, from the server's start through the 4K mixed test of start b. 485.5 less 42.5 is 443.0. Start a read 442.7 and start c 443.4.
- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The same method as [finding 51](../51_peak_memory).
- **It needs the 512 GB Mac.** The page's rule is peak plus 16 GiB, which is 459.0 GiB.
- **The GPU memory limit** on this Mac was at 495,000 MB, above the 466,944 MB the engine's README asks for. That is an administrator setting.

## Heat

- **Fans were held at maximum** from the first start to the last.
- **The GPU was still throttled for part of each long start.** 3.1% of the sensor readings in start a and 3.4% in start b, beginning about 7 minutes after each start. Start c lasted about 3 minutes and read none.
- This is the first run on this bench where max fans did not keep throttling at zero. The speeds above include it.

## Beside the other Ergo pack on this page

ELI5: The page already had one Ergo line, TensorFold's own TFQ Balanced pack, measured on 4 Dec. It ran on a different engine build with no drafter. I show the two side by side and say what differs.

| | FITQ 3.31 bpw, this finding | TFQ Balanced, [finding 54](../54_ergo_tensorfold_main) |
|---|---|---|
| Own sampler, mixed, 4K | 30.9 | 5.9 |
| Greedy code, 4K, 512 | 47.0 | 6.0 |
| Own sampler, new code, 4K | 45.6 | 5.8 |
| Engine | botdevhq's mlx_tf fork at f9a2bd71 | upstream mlx_tf at main fabe4c2f, 4 Dec |
| Drafter | DSpark, on | none |
| Chat format | the engine's own | a small proxy of mine |
| Context | 131,072 | 16,384 |
| Pack size | 426.1 GiB | 426.4 GiB |
| Author's KL | 0.0137 against MXFP8 | 0.0304 against BF16 |

- Figures are tok/s. The FITQ column is start b, the line the summary page shows.
- **Not like for like.** The TFQ Balanced line had no drafter and an eight-day-older engine. Much of the gap may be the drafter and the newer code, not the pack format. I have not run the TFQ Balanced pack on a current engine with a drafter.

## The setup

- **Engine.** [botdevhq/tensorfold-fitq-m5](https://github.com/botdevhq/tensorfold-fitq-m5), a fork of [TensorFold](https://github.com/ashhart/TensorFold)'s standalone engine `mlx_tf`, at commit `f9a2bd71`, no release. Built here with Zig 0.17.0, `zig build --release=fast`. It prints `TensorFold mlx_tf 0.4.0`.
- **Serve line, the README's "Recommended Daily Driver".** `ERGO_KV_Q8=1 mlx_tf serve MODEL --draft ERGO-DSPARK --max-context 131072 --max-streams 4 --host 127.0.0.1 --port PORT --name NAME`. One user asked at a time.
- **Weights.** [botdevhq/Ergo-1.1T-FITQ-3.31bpw](https://huggingface.co/botdevhq/Ergo-1.1T-FITQ-3.31bpw) at `d0d943d8`, 426.1 GiB, SHA-256 checked. Drafter [Amazon-FMR/Ergo-dspark](https://huggingface.co/Amazon-FMR/Ergo-dspark) at `dd6ea892`, Amazon's own file.
- **A closed box.** I read the fork's changes before building it. The engine was built and run with the internet closed and with no access to my files beyond its own folder and the two model folders. It ran normally that way.
- **Requests.** One user, streamed. Greedy, temperature 0, for the code tests. The pack's own sampler, temperature 1.0 and top-p 0.99, for mixed text and for new code. 5 timed runs a cell after a warm-up. Thinking off for starts a and b, on for start c.
- **The engine adds a default system prompt** when a request has none, as its author ships it. My requests have none.
- **Times.** 12 Dec 2026, 10:25 to 11:16 SGT. Nothing else of the bench ran beside it. A memory logger read `vm_stat` once a second.
- **Runs.** Start a `a4636590f4f1`, start b `45592387ed7c`, start c `db22a3962da9`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompts as every model here.** Each run uses the seed target times 1,000 plus the run number.

## Check it yourself

- `rows.csv` holds every request of the 5 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/61_ergo_fitq_331` prints the median and range of each run.

## What I did not verify

- Whether the answers are right. I read none of them, and the KL figure is the author's.
- What the model wrote in the four replies that ended with a tool-call finish.
- Why greedy replies differ between starts.
- The author's own speed figures. They use the author's prompts, and I did not rerun those.
- More than one user at a time, and a second start at the 32K and 128K prompt sizes.
- The TFQ Balanced pack on a current engine with a drafter, which would be the fair pair for the table above.

## Credit

The FITQ pack and its engine fork are by botdevhq. FITQ is a format by [Morrowmake](https://github.com/Morrowmake/fitq). The engine builds on [TensorFold](https://github.com/ashhart/TensorFold) by [@ashxhart](https://x.com/ashxhart). Ergo and the DSpark drafter are Amazon's. If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
