# Finding 64. oMLX 0.8.5 writes level with 0.8.1 on GLM-5.3 Flash 4-bit and reads the prompt a little faster

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: The summary page still showed oMLX on GLM-5.3 Flash 4-bit from 21 Nov 2026, on release 0.8.1 with the Mac's fans left alone. oMLX 0.8.5 is the newest stable release. I ran both releases on the same day, on the same prompts, with the fans at maximum. Writing speed did not change that I can call. Reading the prompt is slightly faster. The oMLX lines on the page are now current.

**oMLX 0.8.5 with its kernels wrote GLM-5.3 Flash 4-bit, the TensorFold pack, at 80.4 tok/s on mixed text with the model's own sampler and 83.0 to 89.1 tok/s on greedy code. Against 0.8.1 on the same day the middle pair ratios run 0.97 to 1.04 over six tests and 120 pairs, which I read as level. A cold 4K prompt read at 2,183.5 to 2,291.9 tok/s, 1.03 to 1.05 times 0.8.1. 250 of 250 short greedy answers match. Every timed reply was reasoning text on both releases, though the request switched thinking off. Peak memory 174.8 to 174.9 GiB. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, two fresh starts a release, 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) | oMLX 0.8.1 (greedy, code) | oMLX 0.8.1 (non-greedy, code) | oMLX 0.8.1 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 2,183.5 tok/s<br>Decode: 83.0 tok/s | Prefill: 2,250.1 tok/s<br>Decode: 81.4 tok/s | Prefill: 2,291.9 tok/s<br>Decode: 80.4 tok/s | Prefill: 2,162.4 tok/s<br>Decode: 82.4 tok/s | Prefill: 2,171.3 tok/s<br>Decode: 80.6 tok/s | Prefill: 2,233.5 tok/s<br>Decode: 83.8 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 1,370.3 tok/s<br>Decode: 87.8 tok/s | not run | not run | Prefill: 1,364.4 tok/s<br>Decode: 88.5 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.1 (greedy, code) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 2,241.9 tok/s<br>Decode: 85.1 tok/s | Prefill: 2,159.1 tok/s<br>Decode: 83.6 tok/s |
| **1K** (`1,024`) `n = 10` | **Prefill: 1,449.3 tok/s**<br>Decode: 89.1 tok/s | Prefill: 1,357.3 tok/s<br>Decode: 85.7 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- **Bold** marks a setup that led the other by at least 1.05 times in at least 15 of 20 pairs. No bold means I call that cell level.

## The pair

ELI5: Each release was started twice, in the order 0.8.5, 0.8.1, 0.8.1, 0.8.5. Every start ran the same six tests. A pair is one prompt body on one 0.8.5 start against the same prompt body on one 0.8.1 start, so each test has 20 pairs.

| Test | Decode, 0.8.5 | Decode, 0.8.1 | Pairs where 0.8.5 was faster | Decode, middle pair ratio | Prefill, 0.8.5 | Prefill, 0.8.1 | Prefill, middle pair ratio |
|---|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 80.4 | 83.8 | 8 of 20 | 0.97 | 2,291.9 | 2,233.5 | 1.03 |
| Own sampler, new code, 4K prompt, 512-token replies | 81.4 | 80.6 | 14 of 20 | 1.01 | 2,250.1 | 2,171.3 | 1.05 |
| Greedy code, 1K prompt, 512-token replies | 87.8 | 88.5 | 8 of 20 | 0.98 | 1,370.3 | 1,364.4 | 1.01 |
| Greedy code, 4K prompt, 512-token replies | 83.0 | 82.4 | 8 of 20 | 0.99 | 2,183.5 | 2,162.4 | 1.03 |
| Greedy code, 1K prompt, 2,048-token replies | 89.1 | 85.7 | 15 of 20 | 1.04 | 1,449.3 | 1,357.3 | 1.06 |
| Greedy code, 4K prompt, 2,048-token replies | 85.1 | 83.6 | 13 of 20 | 1.01 | 2,241.9 | 2,159.1 | 1.05 |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s, writing speed by my client's clock, the middle of 10 timed runs over two starts.
- **The line I set before the run.** A test counts as slower if its middle pair ratio is under 0.95 and at most 5 of 20 pairs are faster. No test crossed it.
- **Two starts of one release differ by as much.** On the six tests the second 0.8.5 start read 0.94 to 1.04 times the first. The two 0.8.1 starts read 0.97 to 1.06.
- **Every reply ran to its limit,** 512 or 2,048 tokens, on both releases.
- **Every row is good.** 136 of 136 speed rows, which is 120 timed runs and 16 warm-ups.

## Reading the prompt

ELI5: Before it writes, an engine reads the prompt. Every prompt here was read cold.

| Prompt | 0.8.5, tok/s | 0.8.1, tok/s | Pairs where 0.8.5 was faster | Middle pair ratio |
|---|---|---|---|---|
| 4K, mixed text | 2,291.9 | 2,233.5 | 16 of 20 | 1.03 |
| 4K, new code, own sampler | 2,250.1 | 2,171.3 | 20 of 20 | 1.05 |
| 4K, code, greedy | 2,183.5 | 2,162.4 | 18 of 20 | 1.03 |
| 1K, code, greedy | 1,370.3 | 1,364.4 | 13 of 20 | 1.01 |

- Figures are the middle of 10 runs with 512-token replies. Reading speed is the prompt's tokens over the time to the first token.
- **Small and steady at 4K.** 54 of 60 pairs at 4K were faster on 0.8.5. In time that is about 1.7 s to the first token on both.
- **A8 prefill was off** on both releases, as in every oMLX line for this model on the page.

## These are reasoning speeds

ELI5: I asked for no thinking. oMLX sent reasoning text anyway, on both releases, so the two are still a fair pair with each other.

- **Every timed reply was reasoning text.** The request sent `enable_thinking` false. The timed replies of both releases came back as reasoning. Of 122,880 timed tokens over the four starts, 6 were counted as answer text. The same was so on 0.8.0 and 0.8.1 in [finding 9](../09_omlx_080_four_models) and [finding 15](../15_glm53_flash_two_builds).
- **So a row of oMLX is not like for like with a row of TensorFold on this model.** TensorFold's lines for this pack are answer text. The summary labels the oMLX lines "reply is reasoning text".
- **For reference only.** TensorFold 1.4.2 on the same pack wrote 84.7 tok/s on mixed text and up to 106.5 on greedy code on 10 Dec 2026, in [finding 59](../59_tensorfold_142_refresh).

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | 0.119 against BF16, 65,504 tokens | Kindling AI's, not the pack author's. [Kindling AI's chart](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera), read 14 Dec 2026 |
| Short greedy answers, 0.8.5 against 0.8.1 | 250 of 250 the same, text for text | mine, this job |

- **The release did not change the text** on 250 fixed short prompts. Run `bb0c5fce860d` against `1374660daf20`.
- I read none of the answers, so this finding makes no claim that they are right.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| 0.8.5, start a | 25.7 | 200.6 | 174.9 |
| 0.8.1, start a | 25.7 | 200.3 | 174.6 |
| 0.8.1, start b | 25.8 | 202.9 | 177.0 |
| 0.8.5, start b | 25.9 | 200.7 | 174.8 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The peak is from the server's start through the 4K mixed test. The same method as [finding 51](../51_peak_memory).
- **The release did not move it.** 174.8 and 174.9 GiB on 0.8.5 against 174.6 and 177.0 on 0.8.1.

## The summary page

- **The oMLX lines for this build move from 0.8.1 on stock fans to 0.8.5 on max fans.** They use the latest 0.8.5 start, run `1659698636e6`. It wrote 81.7 tok/s on mixed text, 81.0 on new code with the own sampler, and 78.9 to 89.4 on the four greedy code tests.
- **The prefill cell moves to 2,344.0 tok/s,** the 4K mixed test of that start, from 2,234.3 on 0.8.1 on 21 Nov 2026. The two 0.8.5 starts together read 2,291.9.
- **The row's leader does not change.** TensorFold 1.4.2 holds the max, median and code cells for this pack.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, on mlx 0.32.5. Against 0.8.1, the tagged release of 21 Nov 2026, on mlx 0.32.4. Both were installed from their tagged source with the custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`), each in its own folder. 0.8.6rc1 is a release candidate and was not used.
- **Serve line, both releases.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`.
- **Model settings,** in oMLX's own `model_settings.json`. `mtp_enabled` true, `mtp_fixed_depth` and `mtp_adaptive_max_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `dflash_enabled` false. `server.burst_decode_mode` at `balanced`, the default. Each log reads "Speculative backend selected. Lightning MTP" for this model and prints draft lines on every start.
- **Weights.** [TensorFold/GLM-5.3-Flash-MLX-4bit-MTP](https://huggingface.co/TensorFold/GLM-5.3-Flash-MLX-4bit-MTP) at `d2b17f52`, with its own draft head. This is TensorFold's pack, not one made for oMLX.
- **Requests.** One user, streamed, thinking switched off in the request. Greedy, temperature 0, for four code tests. The model's own sampler, temperature 1.0 and top-p 0.95, for mixed text and for new code. 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, so every prompt is read cold.
- **Network** closed for the engine while it ran.
- **Fans** held at maximum from before the first start to the end. A sensor log read no throttling in any of the four starts.
- **Times.** 12 Dec 2026, 15:34 to 16:23 SGT. No download, copy or build of mine ran beside it. Before three of the four starts the GPU read 58 to 72% busy once, with no server of mine running. I do not know what used it. Each of those starts waited for three quiet readings.
- **Runs.** 0.8.5, start a `bb0c5fce860d` and start b `1659698636e6`. 0.8.1, start a `1374660daf20` and start b `c3efe8cdb05e`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number.
- **Pair ratio.** For one prompt body, 0.8.5's speed on one start over 0.8.1's on one start. Two starts each give 20 pairs a test.
- **The identity test** sends 50 fixed short prompts 5 times, greedy, with 64-token replies, and compares the text.

## Check it yourself

- `rows.csv` holds every speed request of the 4 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/64_glm53_flash_omlx_085` prints the median and range of each run.

## What I did not verify

- Why thinking off still gives reasoning text on oMLX for this pack. It may be the pack's chat template and not the engine.
- oMLX's own GLM-5.3 Flash packs on 0.8.5. The oQ4e and 6-bit rows on the summary are still on older releases.
- Releases 0.8.2 to 0.8.4 on this pack. This is 0.8.5 against 0.8.1.
- Drafts off, other draft depths, prompts over 4K and more than one user.
- Whether the answers are right.

## Credit

oMLX is by [@jundotkim](https://x.com/jundotkim). The 4-bit pack is by [TensorFold](https://github.com/ashhart/TensorFold), by [@ashxhart](https://x.com/ashxhart). GLM-5.3 Flash is by Z.ai. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
