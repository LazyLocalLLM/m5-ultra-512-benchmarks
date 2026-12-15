# Finding 70. Amazon Ergo 1.1T, SiOQ 3.43 bpw, on one Mac, 49.1 tok/s on greedy code and 22.5 on mixed text at a 4K prompt

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, an unreleased branch of a fork.** This page ran the `sioq` branch of gilby/TensorFold, a fork of TensorFold, at commit 9970dbf9. It is not in TensorFold's main and has no release. The branch has moved since, to 48b2d84d on 14 Dec 2026, and a newer commit may behave differently. To match these figures, build commit 9970dbf9.

ELI5: Amazon Ergo is a 1.1 trillion parameter model. Its own files are too big for a 512 GB Mac. unigilby squeezed it to 441.7 GiB in a format called SiOQ, and a branch of TensorFold's small engine reads it. I ran that pack on that branch with the settings its card gives, on the same harness and prompts as every other model here. It is the second Ergo pack I have put through these tests, after FITQ in [finding 61](../61_ergo_fitq_331). This time each test also ran at 32K and 128K prompts.

**The SiOQ 3.43 bpw pack of Amazon Ergo wrote 49.1 tok/s on greedy code and 22.5 tok/s with the model's own sampler on mixed text at a 4K prompt, the middle of 5 runs from one start, on the `sioq` branch of gilby/TensorFold's mlx_tf with the DSpark drafter and the card's own settings. It read a 4K prompt at about 527 tok/s. At a 32K prompt it wrote 30.0 and 17.5 tok/s. Peak memory was 446.2 GiB. Its author publishes a KL divergence of 0.0342 against the BF16 original. Every row was good and nothing throttled. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off, 13 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens, at the card's context of 65,536.

| Prompt (`n`) | SiOQ 3.43 bpw (greedy, code) | SiOQ 3.43 bpw (non-greedy, code) | SiOQ 3.43 bpw (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 527.3 tok/s<br>Decode: 49.1 tok/s | Prefill: 527.4 tok/s<br>Decode: 43.9 tok/s | Prefill: 509.3 tok/s<br>Decode: 22.5 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 538.4 tok/s<br>Decode: 30.0 tok/s | Prefill: 538.5 tok/s<br>Decode: 28.8 tok/s | Prefill: 539.6 tok/s<br>Decode: 17.5 tok/s |

Replies of up to 2,048 tokens, at the card's context of 65,536.

| Prompt (`n`) | SiOQ 3.43 bpw (greedy, code) |
|---|---|
| **1K** (`1,024`) `n = 5` | Prefill: 375.1 tok/s<br>Decode: 49.1 tok/s |
| **4K** (`4,096`) `n = 5` | Prefill: 523.9 tok/s<br>Decode: 49.1 tok/s |

- Each figure is the middle of 5 timed runs from one start. Greedy is temperature 0. Non-greedy is the pack's own sampler.
- No cell is bold, because there is one setup. The other Ergo pack is compared further down, with what differs.
- The 128K row is in its own section below, because it needs a context the card does not list.

## What the rows say

- **Greedy code holds 49.1 tok/s at a short prompt.** The 1K and 4K prompts with long replies and the 4K prompt with 512-token replies all read 49.1. The spread inside a cell is wide, 38.2 to 55.6.
- **Mixed text is about half of that.** 22.5 tok/s at 4K with the pack's own sampler, 18.6 to 26.6 over the 5 runs.
- **Decode falls as the prompt grows.** Greedy code wrote 49.1 tok/s at 4K and 30.0 at 32K, which is 0.61 times. New code with the own sampler went from 43.9 to 28.8, and mixed text from 22.5 to 17.5.
- **Prefill is steady at about 510 to 540 tok/s** from 4K to 32K. The first token of a 4K prompt came at 9.0 s and of a 32K prompt at 64.6 to 69.6 s. Every timed run counted 0 cached tokens.
- **This engine's tokenizer counts more tokens than my prompt target.** It counted 3,679 to 5,576 tokens for a 4K prompt and 30,446 to 43,325 for a 32K one. Each prefill figure uses its own request's count.
- **Every row is good.** 47 of 47 speed rows on the first start, which is 40 timed runs and 7 warm-ups. No reply came back without a finish reason.

## A 128K prompt, beyond the card's context

ELI5: The card's serve line stops at a context of 65,536, so a 128K prompt does not fit it. I raised `--max-context` to 163,840 for one more start. The card does not list that setting, so read this row as my own stretch of the setup and not as the author's.

| Prompt (`n`) | SiOQ 3.43 bpw (greedy, code) | SiOQ 3.43 bpw (non-greedy, code) | SiOQ 3.43 bpw (non-greedy, mixed text) |
|---|---|---|---|
| **128K** (`131,072`) `n = 5` | Prefill: 323.0 tok/s<br>Decode: 18.1 tok/s | Prefill: 322.9 tok/s<br>Decode: 14.8 tok/s | Prefill: 324.8 tok/s<br>Decode: 9.9 tok/s |

- **It ran.** 18 of 18 rows good, no throttling over 2 hours 23 minutes, and swap did not grow.
- **The first token of a cold 128K prompt took about 7.5 minutes.** The middles of the three cells were 441.7 to 448.6 s. The engine counted 139,093 to 156,831 tokens in those prompts.
- **Memory peaked at 465.7 GiB** on this start, 19.5 GiB above the 4K figure.
- One start, 5 runs a cell. Everything else matches the card's line.

## Reply lengths and early stops

- **Most replies ran to their limit.** Of the 45 timed replies with thinking off and a 512-token limit, 40 did.
- **Five stopped by themselves.** Two mixed-text replies at 32K, at 86 and 95 tokens. One greedy code reply at 128K, at 169. Two new-code replies at 128K, at 183 and 244. Each ended with an ordinary stop.
- **One of 10 long greedy replies ended early,** at 1,996 of 2,048 tokens.
- A timed prompt carries a new session line each time, so I do not compare the text of timed replies between starts.

## Thinking on

- **The request's thinking switch made no visible difference.** With it on, the replies were still answer text, with 0 thinking tokens counted on all 10 timed runs.
- **Speeds with it on.** 24.8 tok/s on mixed text and 38.4 on new code, both with the own sampler at a 4K prompt, the middle of 5 runs on a third start. With it off those tests read 22.5 and 43.9. I call that the spread between starts, not an effect.
- I do not know whether this engine reads the switch at all. The FITQ engine did, and wrote reasoning text.

## Fixed prompts

- **The engine repeats itself exactly.** 50 fixed short prompts, greedy, five times each. All 5 answers were the same on 50 of 50 prompts.
- This is one pack on one engine, so there is nothing to compare the text with.

## Quality

ELI5: A pack this compressed could have drifted from the real model. Its author measured how far, and I show that figure with what it was measured against.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the pack | 0.034176 against BF16, 65,472 tokens | [the pack's card](https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax), the author's, read 12 Dec 2026 |

- **Lower KL is closer to the original.** I did not measure it.
- **BF16 is the uncompressed model.** TensorFold's TFQ Balanced pack is measured on the same scale, 0.0304. The FITQ pack is measured against MXFP8, a compressed copy, so its 0.0137 is not on this scale.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| a, context 65,536, 4K and 32K prompts | 12.4 | 458.9 | 446.4 |
| b, context 163,840, 128K prompts | 12.9 | 478.7 | 465.7 |
| c, context 65,536, thinking on | 13.8 | 472.3 | 458.5 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The same method as [finding 51](../51_peak_memory).
- **The page's memory cell is 446.2 GiB.** That is start a from the server's start through the 4K mixed test, the page's usual window. The whole of start a reached 446.4.
- **Start c read 12.1 GiB more than start a** on the same settings. It followed the 128K start. I do not know why it was higher.
- **It needs the 512 GB Mac.** The page's rule is peak plus 16 GiB, which is 462.2 GiB.
- **The GPU memory limit** on this Mac was at 495,000 MB. That is an administrator setting.

## Heat

- **Fans were held at maximum** from the first start to the last.
- **No throttling.** The sensor log read none in any of the three starts, including the 128K start of 2 hours 23 minutes.

## Beside the other Ergo packs on this page

ELI5: Three Ergo packs are now on the page. Each runs on a different build of the engine, so the table shows what differs as well as the speeds.

| | SiOQ 3.43 bpw, this finding | FITQ 3.31 bpw, [finding 61](../61_ergo_fitq_331) | TFQ Balanced, [finding 54](../54_ergo_tensorfold_main) |
|---|---|---|---|
| Greedy code, 4K, 512 | 49.1 | 45.2 | 6.0 |
| Own sampler, new code, 4K | 43.9 | 44.3 | 5.8 |
| Own sampler, mixed, 4K | 22.5 | 31.1 | 5.9 |
| Prefill, 4K | about 527 | about 1,220 | 28.4 |
| Peak memory, GiB | 446.2 | 443.0 | not measured |
| Engine | gilby's `sioq` branch at 9970dbf9 | botdevhq's fork at f9a2bd71 | upstream mlx_tf at main fabe4c2f, 4 Dec |
| Drafter | DSpark, on | DSpark, on | none |
| Context | 65,536 | 131,072 | 16,384 |
| Runs a cell | 5, one start | 10, two starts | 5 |
| Pack size | 441.7 GiB | 426.1 GiB | 426.4 GiB |
| Author's KL | 0.0342 against BF16 | 0.0137 against MXFP8 | 0.0304 against BF16 |

- Speeds are tok/s. The FITQ column is its two starts pooled, from 12 Dec 2026.
- **SiOQ and FITQ are close on code and apart on mixed text and prefill.** Greedy code 49.1 against 45.2, new code 43.9 against 44.3. Mixed text 22.5 against 31.1, and prefill about 527 against about 1,220 tok/s.
- **Not like for like.** The two run on different forks of the engine, at different contexts, a day apart, with 5 runs against 10. I cannot say how much of any gap is the pack format and how much is the engine code.

### The two packs at 4K, 32K and 128K, on the same day

ELI5: Later on 13 Dec I ran the FITQ pack through the same three prompt sizes, 5 runs a cell from one start, as SiOQ above. Those rows are in [finding 61](../61_ergo_fitq_331). Here they sit side by side.

| 13 Dec 2026, `n = 5`, thinking off | SiOQ 3.43 bpw, gilby's `sioq` branch | FITQ 3.31 bpw, botdevhq's fork |
|---|---|---|
| Greedy code, 4K, decode tok/s | 49.1 | 47.7 |
| Greedy code, 32K | 30.0 | 40.1 |
| Greedy code, 128K | 18.1 | 35.9 |
| Own sampler, new code, 4K | 43.9 | 44.4 |
| Own sampler, new code, 32K | 28.8 | 40.4 |
| Own sampler, new code, 128K | 14.8 | 37.1 |
| Own sampler, mixed text, 4K | 22.5 | 32.3 |
| Own sampler, mixed text, 32K | 17.5 | 29.1 |
| Own sampler, mixed text, 128K | 9.9 | 27.6 |
| Prefill, 4K, tok/s | 527.3 | 1,234.5 |
| Prefill, 32K | 538.4 | 1,228.2 |
| Prefill, 128K | 323.0 | 862.6 |
| First token of a cold 128K prompt | about 448 s | about 168 s |
| Context for the 4K and 32K rows | 65,536, the card's | 131,072, the README's daily driver |
| Context for the 128K row | 163,840, not on the card | 262,144, the README's extended line |
| Throttled share of a start | none | 43.3% and 78.5% |
| Replies that ended early | 5 of 45, an ordinary stop | 5 of 45, a tool-call finish |
| Peak memory at the 4K and 32K context, GiB | 446.4 | 448.3 |

- **At a 4K prompt the two are level on code.** 49.1 against 47.7 on greedy code and 43.9 against 44.4 on new code.
- **FITQ leads on everything else,** by 1.3 to 2.8 times on decode and 2.2 to 2.7 times on prefill.
- **FITQ keeps more of its speed as the prompt grows.** On greedy code it holds 0.75 of its 4K figure at 128K. SiOQ holds 0.37.
- **Still not like for like.** The two packs run on different forks of the engine, at different contexts. The prompts, the day and the run counts match. I cannot say how much of a gap is the pack format and how much is the engine code.
- **SiOQ's 128K row is off its card.** I raised the context myself. FITQ's 128K row uses a line its README gives.
- **FITQ ran hotter.** Its starts throttled at maximum fans and SiOQ's did not, so FITQ's long rows may be a little low.
- **The SiOQ branch is unreleased work.** Its card calls the pack v0.9. A later commit may change these rows, and I will rerun it when one lands.

## Where the time goes at a long prompt

ELI5: Both engines write in rounds. In each round the small DSpark model guesses a few tokens and the big model checks them. So speed is tokens a round over time a round. I worked both out from the timing of the streamed pieces, to see which one moves as the prompt grows.

| Greedy code, 13 Dec 2026 | Tokens a round, SiOQ | Time a round, SiOQ | Tokens a round, FITQ | Time a round, FITQ |
|---|---|---|---|---|
| 4K prompt | 5.9 | 131.7 ms | 4.9 | 103.2 ms |
| 32K prompt | 5.6 | 204.7 ms | 3.9 | 86.0 ms |
| 128K prompt | 6.1 | 353.9 ms | 4.1 | 111.1 ms |

- **The drafter is on and working on SiOQ.** The server's start line reads `draft=ergo_dspark`, and SiOQ lands more tokens a round than FITQ at every size.
- **What grows is the time a round.** On SiOQ it goes from 131.7 ms at 4K to 353.9 ms at 128K, 2.7 times. On FITQ it stays near 100 ms.
- **Mixed text shows the same.** SiOQ's rounds take 88.0, 138.3 and 204.6 ms at the three sizes, at 2.0 to 2.3 tokens a round. FITQ's take 74.8, 76.8 and 85.5 ms.
- **So the fall at long prompts is the cost of each checking step rising with the prompt held in memory,** not the drafter. I did not look for the reason in the code. The FITQ fork's README describes a quantized cache built around Ergo's mix of local and global attention layers, which may be part of the difference.
- **How I counted.** A round is a burst of streamed pieces with gaps under 2 ms inside it. The figures are the middle over each cell's replies. Tokens a round over time a round gives 44.9, 27.5 and 17.2 tok/s for SiOQ, close to the measured 49.1, 30.0 and 18.1, so the count is a fair estimate and not exact.

## The setup

- **Engine.** The `sioq` branch of [gilby/TensorFold](https://github.com/gilby/TensorFold), a fork of [TensorFold](https://github.com/ashhart/TensorFold), at commit `9970dbf9`, no release. Its standalone engine `mlx_tf`, built here from `engines/mlx_tf` with Zig 0.17.0, `zig build --release=fast`. It prints `TensorFold mlx_tf 0.4.0`.
- **Serve line, the card's "Verified Production Flags".** `MLX_TF_ERGO_ANE=1 MLX_TF_ERGO_CHUNK=4096 mlx_tf serve MODEL --ergo-dense q6 --ergo-kv i8 --draft ERGO-DSPARK --dspark-confidence 0.4 --max-context 65536 --host 127.0.0.1 --port PORT --name NAME`. The card binds `0.0.0.0`. I bound `127.0.0.1`.
- **The Neural Engine switch was on,** as the card has it. The log reads `Ergo ANE ready: 63 shared_expert layers` on every start.
- **Weights.** [unigilby/Ergo-SiOQ-3.4bpw-nax](https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax) at `ebcdb1bd`, 137 files, 441.7 GiB, every file's SHA-256 checked against the pinned commit. Drafter [Amazon-FMR/Ergo-dspark](https://huggingface.co/Amazon-FMR/Ergo-dspark), Amazon's own file.
- **Hugging Face's own scan of the pack had not finished** when I fetched it on 13 Dec 2026. So I checked it here first. Every file's hash against the pack's own list, the first bytes of every file, and that none is a program, a script, an archive or marked executable. That check passed. It does not prove the weights harmless, which is one reason for the next line.
- **A closed box.** I read the branch's changes before building it. The engine was built and run with the internet closed and with no access to my files beyond its own folder and the two model folders. It ran normally that way, Neural Engine included.
- **Requests.** One user, streamed. Greedy, temperature 0, for the greedy code tests. The pack's own sampler, temperature 1.0 and top-p 0.99, for mixed text and for new code. 5 timed runs a cell after a warm-up. Thinking off for starts a and b, on for start c.
- **Times.** 13 Dec 2026. Start a 09:06 to 09:58 SGT, start b 10:03 to 12:26 SGT, start c 12:32 to 12:37 SGT. No other model ran beside it, and no download or disk copy. I edited and pushed some pages of this repository during start a.
- **Runs.** Start a `297bba1b492a`, start b `9fe901d057ac`, start c `0b36f3986efb`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens, as the engine counted them, over the time to the first token.
- **Same prompts as every model here.** Each run uses the seed target times 1,000 plus the run number.

## Check it yourself

- `rows.csv` holds every speed request of the 3 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings. The fixed-prompt replies are not in `rows.csv`.
- From the top of the repository, `python3 tools/summarize.py findings/70_ergo_sioq_343` prints the median and range of each run.

## What I did not verify

- Whether the answers are right. I read none of them, and the KL figure is the author's.
- A second start at each prompt size. Each cell is 5 runs from one start, and the spread inside a cell is wide.
- Why decode falls with prompt size, and whether another setting would hold it.
- Whether the engine reads the request's thinking switch.
- The author's own speed figures. They use the author's prompts, and I did not rerun those.
- The serve line without the Neural Engine switch, other `--ergo-dense` or `--ergo-kv` values, and more than one user.
- A second start for either pack at 32K and 128K. Each cell is 5 runs from one start.
- Either pack on the other's engine fork, which is not possible, since each fork reads only its own format.

## Credit

The SiOQ pack is by unigilby on Hugging Face, and the `sioq` engine branch is in gilby's TensorFold fork on GitHub. The engine builds on [TensorFold](https://github.com/ashhart/TensorFold) by [@ashxhart](https://x.com/ashxhart). Ergo and the DSpark drafter are Amazon's. If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
