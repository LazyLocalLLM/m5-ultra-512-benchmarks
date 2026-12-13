# Finding 66. TensorFold 1.4.2 on GLM-5.3 Flash oQ4e, the pack's own drafts beside the DFlash2 draft model

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: oQ4e is a GLM-5.3 Flash pack made for oMLX. TensorFold can run it too. The summary page still showed TensorFold on this pack from 23 Nov 2026, on release 1.3.4 with the Mac's fans left alone. I reran it on 1.4.2 with the fans at maximum, two ways. Once with the draft head that ships inside the pack, and once with DFlash2, a separate draft model that leads this page's 4-bit row.

**TensorFold 1.4.2 wrote GLM-5.3 Flash oQ4e at 66.9 to 67.1 tok/s on mixed text with the model's own sampler and 77.4 to 86.4 tok/s on greedy code. The DFlash2 draft model was a little faster than the pack's own MTP drafts on greedy code, middle pair ratios 1.05 to 1.08 on three of four tests, and level on the two sampler tests. Over all six tests the ratios run 0.97 to 1.08. A cold 4K prompt read at about 1,975 tok/s with either. 250 of 250 short greedy answers match between the two. Every reply was answer text. Peak memory 181.1 to 184.2 GiB. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, two fresh starts a setup, 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.2, DFlash2 (greedy, code) | TensorFold 1.4.2, DFlash2 (non-greedy, code) | TensorFold 1.4.2, DFlash2 (non-greedy, mixed text) | TensorFold 1.4.2, MTP drafts (greedy, code) | TensorFold 1.4.2, MTP drafts (non-greedy, code) | TensorFold 1.4.2, MTP drafts (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,975.3 tok/s<br>Decode: 79.7 tok/s | Prefill: 1,973.9 tok/s<br>Decode: 69.2 tok/s | Prefill: 1,970.1 tok/s<br>Decode: 67.1 tok/s | Prefill: 1,975.7 tok/s<br>Decode: 77.4 tok/s | Prefill: 1,973.7 tok/s<br>Decode: 72.3 tok/s | Prefill: 1,974.3 tok/s<br>Decode: 66.9 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 1,551.3 tok/s<br>**Decode: 85.5 tok/s** | not run | not run | Prefill: 1,553.5 tok/s<br>Decode: 78.9 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.2, DFlash2 (greedy, code) | TensorFold 1.4.2, MTP drafts (greedy, code) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,974.3 tok/s<br>**Decode: 86.4 tok/s** | Prefill: 1,975.2 tok/s<br>Decode: 81.0 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 1,549.2 tok/s<br>Decode: 80.8 tok/s | Prefill: 1,546.9 tok/s<br>Decode: 82.8 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- **Bold** marks a setup that led the other by at least 1.05 times in at least 15 of 20 pairs. No bold means I call that cell level.

## The pair

ELI5: Each setup was started twice, in the order MTP, DFlash2, DFlash2, MTP. Every start ran the same six tests. A pair is one prompt body on one DFlash2 start against the same prompt body on one MTP start, so each test has 20 pairs.

| Test | Decode, DFlash2 draft model | Decode, The pack's MTP drafts | Pairs where DFlash2 was faster | Decode, middle pair ratio | Prefill, DFlash2 draft model | Prefill, The pack's MTP drafts | Prefill, middle pair ratio |
|---|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 67.1 | 66.9 | 11 of 20 | 1.00 | 1,970.1 | 1,974.3 | 1.00 |
| Own sampler, new code, 4K prompt, 512-token replies | 69.2 | 72.3 | 7 of 20 | 0.97 | 1,973.9 | 1,973.7 | 1.00 |
| Greedy code, 1K prompt, 512-token replies | 85.5 | 78.9 | 17 of 20 | 1.08 | 1,551.3 | 1,553.5 | 1.00 |
| Greedy code, 4K prompt, 512-token replies | 79.7 | 77.4 | 13 of 20 | 1.05 | 1,975.3 | 1,975.7 | 1.00 |
| Greedy code, 1K prompt, replies up to 2,048 tokens | 80.8 | 82.8 | 10 of 20 | 1.00 | 1,549.2 | 1,546.9 | 1.00 |
| Greedy code, 4K prompt, replies up to 2,048 tokens | 86.4 | 81.0 | 16 of 20 | 1.07 | 1,974.3 | 1,975.2 | 1.00 |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s, writing speed by my client's clock, the middle of 10 timed runs over two starts.
- **DFlash2 helps greedy code a little and not the sampler tests.** Three of the four greedy tests read 1.05 to 1.08. The two sampler tests read 1.00 and 0.97.
- **Two starts of one setup differ by nearly as much.** The second DFlash2 start read 0.91 to 1.06 times the first over the six tests. The two MTP starts read 0.96 to 1.05. So I do not call a clear winner.
- **Each start, the middle of 5 runs.**

| Test | MTP, start a | MTP, start b | DFlash2, start a | DFlash2, start b |
|---|---|---|---|---|
| Own sampler, mixed, 4K, 512 | 67.3 | 63.5 | 67.5 | 66.8 |
| Greedy code, 1K, 512 | 78.7 | 79.1 | 82.8 | 88.1 |
| Greedy code, 4K, 512 | 80.0 | 76.2 | 80.2 | 79.0 |
| Greedy code, 1K, 2,048 | 83.1 | 81.9 | 80.2 | 85.0 |
| Greedy code, 4K, 2,048 | 81.6 | 80.3 | 86.9 | 82.7 |

- **Long replies mostly ran to the limit.** 26 of 40 replies with a 2,048-token limit ran to it. The other 14 stopped by themselves, and each start's replies averaged 1,820 to 1,992 tokens.
- **Every row is good.** 136 of 136 speed rows, which is 120 timed runs and 16 warm-ups.

## Reading the prompt

ELI5: Before it writes, an engine reads the prompt. The draft setup makes no difference to that.

| Prompt | DFlash2, tok/s | MTP drafts, tok/s | Middle pair ratio |
|---|---|---|---|
| 4K, mixed text | 1,970.1 | 1,974.3 | 1.00 |
| 4K, new code, own sampler | 1,973.9 | 1,973.7 | 1.00 |
| 4K, code, greedy | 1,975.3 | 1,975.7 | 1.00 |
| 1K, code, greedy | 1,551.3 | 1,553.5 | 1.00 |

- Figures are the middle of 10 runs with 512-token replies. Reading speed is the prompt's tokens over the time to the first token, about 2.0 s at 4K.
- **Against the old line, for reference only.** The page showed 1,406.6 tok/s at 4K for TensorFold 1.3.4 on this pack, on 23 Nov 2026 with stock fans. That is another day and another fan state, so I do not read 1,975.7 / 1,406.6 = 1.40 as a measured release gain here. [Finding 59](../59_tensorfold_142_refresh) did measure 1.4.2 against 1.3.8 on the 4-bit pack on one day, and reading was 1.41 to 1.75 times as fast.

## Beside the old TensorFold line and beside oMLX

ELI5: Two comparisons a reader will want. Neither is a clean pair, and I say why.

| | TensorFold 1.4.2, today | TensorFold 1.3.4, 23 Nov, stock fans | oMLX 0.8.5, today |
|---|---|---|---|
| Own sampler, mixed, 4K | 66.9 MTP, 67.1 DFlash2 | 65.9 | 67.5 |
| Greedy code, 4K, replies up to 2,048 | 81.0 MTP, 86.4 DFlash2 | 84.9 | 75.4 |
| Reading, 4K mixed | 1,974.3 | not run at this text | 2,340.9 |
| Reply text | answer | answer | reasoning |

- Figures are tok/s. The oMLX column is from [finding 65](../65_glm53_flash_oq4e_omlx_085), run the same afternoon on the same pack with max fans.
- **1.3.4 against 1.4.2 is not a same-day pair.** The writing figures are close. I did not rerun 1.3.4.
- **oMLX against TensorFold is not like for like on this model.** With thinking switched off, TensorFold's replies were answer text and oMLX's were reasoning text. A reasoning speed is not an answer speed.

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | 0.069 on FLORES+, 0.25 on Aya, 0.068 on code, against the maker's FP8 release | the pack author's, from [a later card](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4h-mtp), read 14 Dec 2026. Against BF16, [Ciru](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash) measured 0.050 and [wren6991](https://huggingface.co/wren6991/glm-5.3-flash-oQ4.5e-mtp) measured 0.142, each on its own text |
| Average bits a weight | 4.641 for the complete checkpoint | the pack's card |
| Short greedy answers, MTP drafts against DFlash2 | 250 of 250 the same, text for text | mine, this job |

- **The draft model did not change the text** on 250 fixed short prompts. Run `4fd5e615ce62` against `3f74293ec23e`.
- I read none of the answers, so this finding makes no claim that they are right.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| MTP drafts, start a | 21.7 | 202.8 | 181.1 |
| DFlash2, start a | 22.5 | 203.9 | 181.5 |
| DFlash2, start b | 22.5 | 206.8 | 184.2 |
| MTP drafts, start b | 23.9 | 205.1 | 181.2 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The peak is from the server's start through the 4K mixed test. The same method as [finding 51](../51_peak_memory).
- **Both fit the 256 GB tier** by the page's rule of peak plus 16 GiB.

## The summary page

- **TensorFold's lines for this pack move from 1.3.4 on stock fans to 1.4.2 on max fans.** They use the latest start of each setup, DFlash2 run `1e9a5a0881f3` and MTP run `bfdbf6842585`.
- **TensorFold's max for the pack is now 88.1 tok/s,** DFlash2 on greedy code at 1K. It was 84.9 on 1.3.4.
- **Its median is 66.8 tok/s,** DFlash2 on mixed text. It was 65.9.

## The setup

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.4.2, tag v1.4.2 at release commit `4781e283`, from the project's Homebrew tap.
- **Serve line, MTP drafts.** `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 131072 --parallel 1`. The start line reads "drafts: MTP + copies".
- **Serve line, DFlash2.** The same with `--drafter DFLASH2`. The start line reads "drafts: DFlash2 + copies".
- **Weights.** [Jundot/GLM-5.3-Flash-oQ4e-mtp](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4e-mtp) at `9e5c75a9`, a pack made for oMLX. 46 of 46 files verified against the pinned commit.
- **Draft model.** [incoai/GLM-5.3-Flash-DFlash2](https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2) at `6cc6c481`.
- **Requests.** One user, streamed, thinking switched off. Greedy, temperature 0, for four code tests. The model's own sampler, temperature 1.0 and top-p 0.95, for mixed text and for new code. 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, so every prompt is read cold.
- **Network** closed for the engine while it ran.
- **Fans** held at maximum from before the first start to the end. A sensor log read no throttling in any of the four starts.
- **Times.** 12 Dec 2026, 18:25 to 19:14 SGT. No download, copy or build of mine ran beside it. Before three of the four starts the GPU read 69 to 87% busy once, with no server of mine running. I do not know what used it. Each of those starts waited for three quiet readings.
- **A first try was thrown away.** An earlier attempt at 18:02 SGT ran one start and then stopped on a file check of my own harness. None of its rows are used here.
- **Runs.** MTP drafts, start a `4fd5e615ce62` and start b `bfdbf6842585`. DFlash2, start a `3f74293ec23e` and start b `1e9a5a0881f3`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number.
- **Pair ratio.** For one prompt body, the DFlash2 speed on one start over the MTP speed on one start. Two starts each give 20 pairs a test.
- **The identity test** sends 50 fixed short prompts 5 times, greedy, with 64-token replies, and compares the text.

## Check it yourself

- `rows.csv` holds every speed request of the 4 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/66_glm53_flash_oq4e_tensorfold_142` prints the median and range of each run.

## What I did not verify

- TensorFold 1.3.4 on the same day. The old line is from 23 Nov 2026 on stock fans.
- Whether DFlash2's small lead on greedy code would hold over more starts.
- Whether the DFlash2 draft model was made with this pack in mind. I did not check its page for that.
- Drafts off, prompts over 4K and more than one user.
- Whether the answers are right.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). The oQ4e pack is by [@jundotkim](https://x.com/jundotkim). The DFlash2 draft model is by incoai. GLM-5.3 Flash is by Z.ai. If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
