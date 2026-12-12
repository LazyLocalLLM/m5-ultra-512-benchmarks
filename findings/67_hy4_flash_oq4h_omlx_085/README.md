# Finding 67. oMLX 0.8.5 is 1.08 to 1.14 times as fast as 0.8.3 on Hy4-flash oQ4h, and its greedy answers changed

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: oQ4h is the oMLX author's own pack of Hy4-flash. The summary page still showed it on oMLX 0.8.3 from 23 Nov 2026, with the Mac's fans left alone. oMLX 0.8.5 is the newest stable release. I ran both releases on the same day, on the same prompts, with the fans at maximum. The new release writes faster and reads faster on every test. It also gives different text on most of my fixed short prompts, which the two GLM-5.3 Flash packs did not.

**oMLX 0.8.5 with its kernels wrote Hy4-flash oQ4h at 56.7 tok/s on mixed text with the model's own sampler and 72.1 to 85.6 tok/s on greedy code. Against 0.8.3 on the same day it was faster in 111 of 120 pairs, with middle pair ratios of 1.08 to 1.14 over six tests. A cold 4K prompt read at 2,479.3 to 2,552.6 tok/s, 1.10 to 1.11 times 0.8.3. The text changed between the releases. Each release gave the same answer to a fixed prompt five times out of five, but the two releases agreed on only 15 of 50 prompts. Every reply was answer text. Peak memory 128.2 to 128.3 GiB. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, two fresh starts a release, 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) | oMLX 0.8.3 (greedy, code) | oMLX 0.8.3 (non-greedy, code) | oMLX 0.8.3 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | **Prefill: 2,479.3 tok/s**<br>**Decode: 75.4 tok/s** | **Prefill: 2,482.3 tok/s**<br>**Decode: 74.2 tok/s** | **Prefill: 2,552.6 tok/s**<br>**Decode: 56.7 tok/s** | Prefill: 2,251.8 tok/s<br>Decode: 69.2 tok/s | Prefill: 2,245.8 tok/s<br>Decode: 65.0 tok/s | Prefill: 2,289.1 tok/s<br>Decode: 52.5 tok/s |
| **1K** (`1,024`) `n = 10` | **Prefill: 1,761.0 tok/s**<br>**Decode: 72.1 tok/s** | not run | not run | Prefill: 1,556.6 tok/s<br>Decode: 67.9 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.3 (greedy, code) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | **Prefill: 2,501.0 tok/s**<br>**Decode: 85.6 tok/s** | Prefill: 2,252.8 tok/s<br>Decode: 73.6 tok/s |
| **1K** (`1,024`) `n = 10` | **Prefill: 1,744.2 tok/s**<br>**Decode: 82.9 tok/s** | Prefill: 1,560.3 tok/s<br>Decode: 74.7 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- **Bold** marks a setup that led the other by at least 1.05 times in at least 15 of 20 pairs. No bold means I call that cell level.

## The pair

ELI5: Each release was started twice, in the order 0.8.5, 0.8.3, 0.8.3, 0.8.5. Every start ran the same six tests. A pair is one prompt body on one 0.8.5 start against the same prompt body on one 0.8.3 start, so each test has 20 pairs.

| Test | Decode, 0.8.5 | Decode, 0.8.3 | Pairs where 0.8.5 was faster | Decode, middle pair ratio | Prefill, 0.8.5 | Prefill, 0.8.3 | Prefill, middle pair ratio |
|---|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 56.7 | 52.5 | 17 of 20 | 1.08 | 2,552.6 | 2,289.1 | 1.11 |
| Own sampler, new code, 4K prompt, 512-token replies | 74.2 | 65.0 | 20 of 20 | 1.12 | 2,482.3 | 2,245.8 | 1.11 |
| Greedy code, 1K prompt, 512-token replies | 72.1 | 67.9 | 16 of 20 | 1.08 | 1,761.0 | 1,556.6 | 1.13 |
| Greedy code, 4K prompt, 512-token replies | 75.4 | 69.2 | 18 of 20 | 1.12 | 2,479.3 | 2,251.8 | 1.10 |
| Greedy code, 1K prompt, replies up to 2,048 tokens | 82.9 | 74.7 | 20 of 20 | 1.10 | 1,744.2 | 1,560.3 | 1.13 |
| Greedy code, 4K prompt, replies up to 2,048 tokens | 85.6 | 73.6 | 20 of 20 | 1.14 | 2,501.0 | 2,252.8 | 1.11 |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s, writing speed by my client's clock, the middle of 10 timed runs over two starts.
- **Faster on all six tests.** 111 of 120 pairs. Three tests were faster in 20 of 20.
- **More than one start differs from another, on most tests.** The second 0.8.5 start read 0.96 to 1.05 times the first. The two 0.8.3 starts read 0.93 to 1.08. The two tests at 1.08 sit at the edge of that, and the four at 1.10 to 1.14 sit outside it.
- **Each start, the middle of 5 runs.**

| Test | 0.8.5, start a | 0.8.5, start b | 0.8.3, start a | 0.8.3, start b |
|---|---|---|---|---|
| Own sampler, mixed, 4K, 512 | 55.8 | 59.7 | 53.8 | 49.8 |
| Greedy code, 1K, 512 | 70.4 | 72.4 | 68.4 | 67.5 |
| Greedy code, 4K, 512 | 79.9 | 74.1 | 65.2 | 70.2 |
| Greedy code, 1K, 2,048 | 82.9 | 82.8 | 74.8 | 74.1 |
| Greedy code, 4K, 2,048 | 84.8 | 86.9 | 73.1 | 73.9 |

- **Long replies mostly stopped by themselves.** 27 of 40 replies with a 2,048-token limit ended early, and each start's replies averaged 1,623 to 1,768 tokens. The 512-token tests all ran to the limit.
- **The text is not the same on the two releases,** as the next section shows. So a pair compares one prompt, not one reply.
- **Every row is good.** 136 of 136 speed rows, which is 120 timed runs and 16 warm-ups.

## Did the text change

ELI5: The identity test sends 50 fixed short prompts, greedy, five times each. A release that is steady gives the same answer every time. Then I compare the two releases.

| Check | Result |
|---|---|
| 0.8.5, same answer on all 5 repeats | 50 of 50 prompts |
| 0.8.3, same answer on all 5 repeats | 50 of 50 prompts |
| 0.8.5 and 0.8.3 give the same answer | 15 of 50 prompts, which is 75 of 250 replies |

- **Each release is steady with itself.** So the difference is between the releases, not run-to-run noise.
- **This says the releases compute Hy4-flash a little differently.** It does not say which text is better. A small numeric change can move a greedy reply onto another wording within a few tokens. Replies were 64 tokens long.
- **It did not happen on GLM-5.3 Flash.** On both of that model's packs, 0.8.5 matched the older release on 250 of 250, in [finding 64](../64_glm53_flash_omlx_085) and [finding 65](../65_glm53_flash_oq4e_omlx_085).
- Run `df165f0d2b1d` against `95d9f629eb4c`. I read none of the answers for correctness.

## Reading the prompt

ELI5: Before it writes, an engine reads the prompt. Every prompt here was read cold.

| Prompt | 0.8.5, tok/s | 0.8.3, tok/s | Pairs where 0.8.5 was faster | Middle pair ratio |
|---|---|---|---|---|
| 4K, mixed text | 2,552.6 | 2,289.1 | 18 of 20 | 1.11 |
| 4K, new code, own sampler | 2,482.3 | 2,245.8 | 20 of 20 | 1.11 |
| 4K, code, greedy | 2,479.3 | 2,251.8 | 18 of 20 | 1.10 |
| 1K, code, greedy | 1,761.0 | 1,556.6 | 18 of 20 | 1.13 |

- Figures are the middle of 10 runs with 512-token replies. Reading speed is the prompt's tokens over the time to the first token.
- **Steady.** 74 of 80 pairs were faster on 0.8.5. The first token of a 4K prompt came at about 1.6 s against about 1.8 s.
- **A8 prefill was off** on both releases.

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | none | [the pack's card](https://huggingface.co/Jundot/Hy4-flash-oQ4h-mtp) gives no KL figure, read 12 Dec 2026 |
| Average bits a weight | 4.810 for the complete checkpoint | the pack's card |
| Short greedy answers, 0.8.5 against 0.8.3 | 15 of 50 prompts the same | mine, this job |

- The weights are the same files on both releases. The engine release is what changed.
- I have no measure of which release's answers are closer to the original model.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| 0.8.5, start a | 25.7 | 154.1 | 128.3 |
| 0.8.3, start a | 26.3 | 153.4 | 127.1 |
| 0.8.3, start b | 26.4 | 154.3 | 127.9 |
| 0.8.5, start b | 26.7 | 154.9 | 128.2 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The peak is from the server's start through the 4K mixed test. The same method as [finding 51](../51_peak_memory).
- **The release did not move it.** 128.2 and 128.3 GiB on 0.8.5 against 127.1 and 127.9 on 0.8.3.
- **This fills the page's memory cell for the pack.** 128.2 GiB puts it in the 256 GB tier by the page's rule of peak plus 16 GiB.

## The summary page

- **The oMLX lines for this pack move from 0.8.3 on stock fans to 0.8.5 on max fans.** They use the latest 0.8.5 start, run `d96075cdbc19`. It wrote 59.7 tok/s on mixed text, 75.5 on new code with the own sampler, and 72.4 to 86.9 on the four greedy code tests.
- **Max moves from 76.2 to 86.9 tok/s.** The old figure was 0.8.3 on 23 Nov 2026 with stock fans.
- **Median moves from 54.0 to 59.7 tok/s.** The old figure was an oMLX 0.8.1 line of reasoning text on stock fans. The new one is answer text.
- **These are now the fastest Hy4-flash lines on the page** for max and code, across both packs and both engines. The TensorFold 4-bit lines they pass are older, 1.3.4 on stock fans for max, so this is not a same-day engine comparison.
- **The code and memory cells are new** for this pack.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, on mlx 0.32.5. Against 0.8.3, tag commit `e72868da`, on mlx 0.32.4. Both were installed from their tagged source with the custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`), each in its own folder. 0.8.6rc1 is a release candidate and was not used.
- **Serve line, both releases.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`.
- **Model settings,** in oMLX's own `model_settings.json`. `mtp_enabled` true, `mtp_fixed_depth` and `mtp_adaptive_max_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `dflash_enabled` false. `server.burst_decode_mode` at `balanced`, the default. Each log prints draft lines on every start.
- **Weights.** [Jundot/Hy4-flash-oQ4h-mtp](https://huggingface.co/Jundot/Hy4-flash-oQ4h-mtp) at `6255edf3`, with its own draft head. 31 of 31 files verified against the pinned commit before the first start.
- **Requests.** One user, streamed, thinking switched off in the request. Greedy, temperature 0, for four code tests. The model's own sampler, temperature 0.9 and top-p 1.0, for mixed text and for new code. 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, so every prompt is read cold. The identity prompts carry a fixed line instead, so they are the same every time.
- **Network** closed for the engine while it ran.
- **Fans** held at maximum from before the first start to the end. A sensor log read no throttling in any of the four starts.
- **Times.** 12 Dec 2026, 19:37 to 20:34 SGT. The pack was downloaded before the job, and the download had ended. No copy or build of mine ran beside it.
- **Something else used the GPU between starts.** Before three of the four starts the GPU read 67 to 87% busy once, with no server of mine running. Before the second 0.8.3 start it then read 33 to 39% for about three more minutes, from 20:09 to 20:11 SGT. I do not know what used it. Each start waited for three quiet readings.
- **Runs.** 0.8.5, start a `df165f0d2b1d` and start b `d96075cdbc19`. 0.8.3, start a `95d9f629eb4c` and start b `d32033d07a3c`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number.
- **Pair ratio.** For one prompt body, 0.8.5's speed on one start over 0.8.3's on one start. Two starts each give 20 pairs a test.
- **The identity test** sends 50 fixed short prompts 5 times, greedy, with 64-token replies, and compares a hash of each reply's text.

## Check it yourself

- `rows.csv` holds every speed request of the 4 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings. The identity replies are not in `rows.csv`.
- From the top of the repository, `python3 tools/summarize.py findings/67_hy4_flash_oq4h_omlx_085` prints the median and range of each run.

## What I did not verify

- Which change between 0.8.3 and 0.8.5 made it faster or changed the text. The two also differ in mlx, 0.32.4 against 0.32.5.
- Which release's answers are closer to the original model, or more often right.
- Whether the GPU use between starts touched any timed run. The sensor log read no throttling, and the lead holds on both 0.8.5 starts.
- Release 0.8.4 on this pack. This is 0.8.5 against 0.8.3.
- Drafts off, a fixed draft depth, prompts over 4K and more than one user.

## Credit

oMLX and the oQ4h pack are by [@jundotkim](https://x.com/jundotkim). Hy4-flash is by Tencent. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
