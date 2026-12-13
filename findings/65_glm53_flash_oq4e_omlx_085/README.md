# Finding 65. oMLX 0.8.5 writes level with 0.8.3 on GLM-5.3 Flash oQ4e and reads the prompt 1.07 to 1.10 times as fast

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: oQ4e is the oMLX author's own pack of GLM-5.3 Flash. The summary page still showed it on oMLX 0.8.3 from 23 Nov 2026, with the Mac's fans left alone. oMLX 0.8.5 is the newest stable release. I ran both releases on the same day, on the same prompts, with the fans at maximum. Writing speed did not change that I can call. Reading the prompt is faster on every test.

**oMLX 0.8.5 with its kernels wrote GLM-5.3 Flash oQ4e at 67.5 tok/s on mixed text with the model's own sampler and 71.7 to 80.8 tok/s on greedy code. Against 0.8.3 on the same day the middle pair ratios run 0.99 to 1.08 over six tests and 120 pairs, which I read as level. A cold 4K prompt read at 2,258.8 to 2,340.9 tok/s, 1.07 to 1.08 times 0.8.3, and a 1K prompt 1.10 times. 250 of 250 short greedy answers match. Every timed reply was reasoning text on both releases, though the request switched thinking off. Peak memory 177.9 to 178.4 GiB. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, two fresh starts a release, 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) | oMLX 0.8.3 (greedy, code) | oMLX 0.8.3 (non-greedy, code) | oMLX 0.8.3 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | **Prefill: 2,263.3 tok/s**<br>Decode: 71.7 tok/s | **Prefill: 2,258.8 tok/s**<br>Decode: 69.1 tok/s | **Prefill: 2,340.9 tok/s**<br>Decode: 67.5 tok/s | Prefill: 2,106.3 tok/s<br>Decode: 74.0 tok/s | Prefill: 2,047.8 tok/s<br>Decode: 70.0 tok/s | Prefill: 2,180.7 tok/s<br>Decode: 70.1 tok/s |
| **1K** (`1,024`) `n = 10` | **Prefill: 1,411.7 tok/s**<br>**Decode: 80.8 tok/s** | not run | not run | Prefill: 1,304.6 tok/s<br>Decode: 75.2 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.3 (greedy, code) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | **Prefill: 2,255.3 tok/s**<br>Decode: 75.4 tok/s | Prefill: 2,082.9 tok/s<br>Decode: 74.0 tok/s |
| **1K** (`1,024`) `n = 10` | **Prefill: 1,392.2 tok/s**<br>Decode: 77.1 tok/s | Prefill: 1,278.9 tok/s<br>Decode: 77.0 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- **Bold** marks a setup that led the other by at least 1.05 times in at least 15 of 20 pairs. No bold means I call that cell level.

## The pair

ELI5: Each release was started twice, in the order 0.8.5, 0.8.3, 0.8.3, 0.8.5. Every start ran the same six tests. A pair is one prompt body on one 0.8.5 start against the same prompt body on one 0.8.3 start, so each test has 20 pairs.

| Test | Decode, 0.8.5 | Decode, 0.8.3 | Pairs where 0.8.5 was faster | Decode, middle pair ratio | Prefill, 0.8.5 | Prefill, 0.8.3 | Prefill, middle pair ratio |
|---|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 67.5 | 70.1 | 8 of 20 | 0.99 | 2,340.9 | 2,180.7 | 1.07 |
| Own sampler, new code, 4K prompt, 512-token replies | 69.1 | 70.0 | 8 of 20 | 0.99 | 2,258.8 | 2,047.8 | 1.08 |
| Greedy code, 1K prompt, 512-token replies | 80.8 | 75.2 | 17 of 20 | 1.08 | 1,411.7 | 1,304.6 | 1.10 |
| Greedy code, 4K prompt, 512-token replies | 71.7 | 74.0 | 10 of 20 | 1.00 | 2,263.3 | 2,106.3 | 1.07 |
| Greedy code, 1K prompt, 2,048-token replies | 77.1 | 77.0 | 9 of 20 | 0.99 | 1,392.2 | 1,278.9 | 1.10 |
| Greedy code, 4K prompt, 2,048-token replies | 75.4 | 74.0 | 15 of 20 | 1.04 | 2,255.3 | 2,082.9 | 1.07 |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s, writing speed by my client's clock, the middle of 10 timed runs over two starts.
- **The line I set before the run.** A test counts as slower if its middle pair ratio is under 0.95 and at most 5 of 20 pairs are faster. No test crossed it.
- **One test reads faster, and I do not call it.** Greedy code at 1K with 512-token replies read 1.08, faster in 17 of 20 pairs. The same prompts with 2,048-token replies read 0.99. One of six tests, and its longer twin does not agree.
- **Two starts of one release differ by nearly as much.** On the six tests the second 0.8.5 start read 0.98 to 1.04 times the first. The two 0.8.3 starts read 0.95 to 1.05.
- **Every reply ran to its limit,** 512 or 2,048 tokens, on both releases.
- **Every row is good.** 136 of 136 speed rows, which is 120 timed runs and 16 warm-ups.

## Reading the prompt

ELI5: Before it writes, an engine reads the prompt. Every prompt here was read cold. This is where the two releases differ.

| Prompt | 0.8.5, tok/s | 0.8.3, tok/s | Pairs where 0.8.5 was faster | Middle pair ratio |
|---|---|---|---|---|
| 4K, mixed text | 2,340.9 | 2,180.7 | 20 of 20 | 1.07 |
| 4K, new code, own sampler | 2,258.8 | 2,047.8 | 20 of 20 | 1.08 |
| 4K, code, greedy | 2,263.3 | 2,106.3 | 20 of 20 | 1.07 |
| 1K, code, greedy | 1,411.7 | 1,304.6 | 18 of 20 | 1.10 |

- Figures are the middle of 10 runs with 512-token replies. Reading speed is the prompt's tokens over the time to the first token.
- **Steady.** 78 of 80 pairs were faster on 0.8.5. In time, the first token of a 4K prompt came at about 1.7 s against about 1.8 s.
- **A8 prefill was off** on both releases, as in every oMLX line for this model on the page.

## These are reasoning speeds

ELI5: I asked for no thinking. oMLX sent reasoning text anyway, on both releases, so the two are still a fair pair with each other.

- **The timed replies of both releases came back as reasoning.** The request sent `enable_thinking` false. Of 122,880 timed tokens over the four starts, 5 were counted as answer text. The same was so on earlier releases, in [finding 9](../09_omlx_080_four_models) and [finding 26](../26_omlx_083_refresh).
- **So a row of oMLX is not like for like with a row of TensorFold on this model.** The summary labels the oMLX lines "reply is reasoning text".

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | 0.069 on FLORES+, 0.25 on Aya, 0.068 on code, against the maker's FP8 release | the pack author's, from [a later card](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4h-mtp), read 14 Dec 2026. Against BF16, [Ciru](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash) measured 0.050 and [wren6991](https://huggingface.co/wren6991/glm-5.3-flash-oQ4.5e-mtp) measured 0.142, each on its own text |
| Average bits a weight | 4.641 for the complete checkpoint | the pack's card |
| Short greedy answers, 0.8.5 against 0.8.3 | 250 of 250 the same, text for text | mine, this job |

- **The release did not change the text** on 250 fixed short prompts. Run `cf8d2960f3a5` against `2d16bd0755d2`.
- I read none of the answers, so this finding makes no claim that they are right.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| 0.8.5, start a | 26.2 | 204.6 | 178.4 |
| 0.8.3, start a | 26.1 | 204.8 | 178.7 |
| 0.8.3, start b | 22.6 | 200.6 | 178.0 |
| 0.8.5, start b | 20.9 | 198.8 | 177.9 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The peak is from the server's start through the 4K mixed test. The same method as [finding 51](../51_peak_memory).
- **The release did not move it.** 177.9 and 178.4 GiB on 0.8.5 against 178.0 and 178.7 on 0.8.3.
- **This fills the page's memory cell for oQ4e,** which read "not measured yet". It shows 177.9 GiB, the latest 0.8.5 start.

## The summary page

- **The oMLX lines for this pack move from 0.8.3 on stock fans to 0.8.5 on max fans.** They use the latest 0.8.5 start, run `c0a84399a0f1`. It wrote 67.7 tok/s on mixed text, 68.4 on new code with the own sampler, and 70.5 to 81.3 on the four greedy code tests.
- **The median cell reads lower than before,** 67.7 against 70.1 on 0.8.3 on 23 Nov 2026. That is the latest start, not a slower release. Today 0.8.3 wrote 70.1 and 0.8.5 wrote 67.5 over two starts each, at a pair ratio of 0.99.
- **The code cell is new,** 68.4 tok/s with the own sampler on new code. It was empty for this pack.
- **The memory cell is new,** 177.9 GiB, which puts the pack in the 256 GB tier by the page's rule of peak plus 16 GiB.
- **The prefill cell moves to 2,343.7 tok/s,** the 4K mixed test of that start, from 2,173.5 on 0.8.3.
- **The max cell does not change.** TensorFold 1.3.4 holds it for this pack, from 23 Nov 2026 on stock fans. That line was not rerun here.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, on mlx 0.32.5. Against 0.8.3, tag commit `e72868da`, on mlx 0.32.4. Both were installed from their tagged source with the custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`), each in its own folder. 0.8.6rc1 is a release candidate and was not used.
- **Serve line, both releases.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`.
- **Model settings,** in oMLX's own `model_settings.json`. `mtp_enabled` true, `mtp_fixed_depth` and `mtp_adaptive_max_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `dflash_enabled` false. `server.burst_decode_mode` at `balanced`, the default. Each log prints draft lines on every start.
- **Weights.** [Jundot/GLM-5.3-Flash-oQ4e-mtp](https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4e-mtp) at `9e5c75a9`, with its own draft head. 46 of 46 files verified against the pinned commit before the first start.
- **Requests.** One user, streamed, thinking switched off in the request. Greedy, temperature 0, for four code tests. The model's own sampler, temperature 1.0 and top-p 0.95, for mixed text and for new code. 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, so every prompt is read cold.
- **Network** closed for the engine while it ran.
- **Fans** held at maximum from before the first start to the end. A sensor log read no throttling in any of the four starts.
- **Times.** 12 Dec 2026, 16:59 to 17:54 SGT. No download, copy or build of mine ran beside it. The pack was copied back from an external drive before the job, and the copy had ended. Before three of the four starts the GPU read 50 to 93% busy once, with no server of mine running. I do not know what used it. Each of those starts waited for three quiet readings.
- **Runs.** 0.8.5, start a `cf8d2960f3a5` and start b `c0a84399a0f1`. 0.8.3, start a `2d16bd0755d2` and start b `8e5f298432a6`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number.
- **Pair ratio.** For one prompt body, 0.8.5's speed on one start over 0.8.3's on one start. Two starts each give 20 pairs a test.
- **The identity test** sends 50 fixed short prompts 5 times, greedy, with 64-token replies, and compares the text.

## Check it yourself

- `rows.csv` holds every speed request of the 4 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/65_glm53_flash_oq4e_omlx_085` prints the median and range of each run.

## What I did not verify

- Which change between 0.8.3 and 0.8.5 made reading faster. The two also differ in mlx, 0.32.4 against 0.32.5.
- Why thinking off still gives reasoning text on oMLX for this model.
- TensorFold 1.4.2 on this pack. The page's TensorFold line for oQ4e is still 1.3.4 on stock fans.
- Release 0.8.4 on this pack. This is 0.8.5 against 0.8.3.
- Drafts off, a fixed draft depth, prompts over 4K and more than one user.
- Whether the answers are right.

## Credit

oMLX and the oQ4e pack are by [@jundotkim](https://x.com/jundotkim). GLM-5.3 Flash is by Z.ai. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
