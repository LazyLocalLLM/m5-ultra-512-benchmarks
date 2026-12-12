# Finding 69. oMLX 0.8.5 writes 1.05 to 1.09 times as fast as 0.8.0 on DeepSeek V4.1 Flash oQ4e, and its first token comes later

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: oQ4e-mtp is a 4-bit pack of DeepSeek V4.1 Flash made for oMLX, 402.4 GiB, so it needs a Mac with 512 GB. The summary page still showed it on oMLX 0.8.0 from 20 Nov 2026, with the Mac's fans left alone. oMLX 0.8.5 is the newest stable release. I ran both releases on the same morning, on the same prompts, with the fans at maximum. The new release writes faster on every test. Its first token arrives a little later, and its text on my fixed short prompts is different. Then I ran the new release alone at 32K and 128K prompts. It writes about as fast there as at 4K.

**oMLX 0.8.5 with its kernels wrote DeepSeek V4.1 Flash oQ4e-mtp at 59.9 tok/s on mixed text with the model's own sampler and 74.4 to 83.7 tok/s on greedy code. Against 0.8.0 on the same morning it was faster in 105 of 120 pairs, with middle pair ratios of 1.05 to 1.09 over six tests. Prefill went the other way. A cold 1K prompt read at 1,048.9 tok/s against 1,294.6, which is a first token at 0.82 s against 0.66 s. A cold 4K prompt read at 2,752.1 to 2,882.7 tok/s against 2,946.8 to 3,063.5. The text changed between the releases. Each release gave the same answer to a fixed prompt five times out of five, but the two agreed on only 1 of 50 prompts. Every reply was answer text. At a cold 128K prompt 0.8.5 still wrote 75.1 tok/s on greedy code and 59.3 on mixed text, and read the prompt at about 4,040 tok/s, a first token at 31.1 s. Peak memory 403.4 to 405.6 GiB in the pair and 411.8 GiB at 128K. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, two fresh starts a release, 13 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) | oMLX 0.8.0 (greedy, code) | oMLX 0.8.0 (non-greedy, code) | oMLX 0.8.0 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 2,793.4 tok/s<br>**Decode: 74.4 tok/s** | Prefill: 2,882.7 tok/s<br>**Decode: 71.5 tok/s** | Prefill: 2,752.1 tok/s<br>**Decode: 59.9 tok/s** | **Prefill: 2,946.8 tok/s**<br>Decode: 71.9 tok/s | **Prefill: 3,063.5 tok/s**<br>Decode: 65.6 tok/s | Prefill: 2,986.1 tok/s<br>Decode: 56.0 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 1,048.9 tok/s<br>Decode: 76.4 tok/s | not run | not run | **Prefill: 1,294.6 tok/s**<br>Decode: 73.1 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.0 (greedy, code) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 2,830.3 tok/s<br>**Decode: 81.8 tok/s** | Prefill: 2,931.6 tok/s<br>Decode: 74.4 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 1,110.7 tok/s<br>**Decode: 83.7 tok/s** | **Prefill: 1,281.9 tok/s**<br>Decode: 75.9 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- **Bold** marks a setup that led the other by at least 1.05 times in at least 15 of 20 pairs. No bold means I call that cell level.

## 4K, 32K and 128K prompts

ELI5: The same three tests at three prompt sizes, to see whether the speed holds when the prompt is long. This is 0.8.5 alone, one fresh start for each size. 0.8.0 was not run at these sizes.

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 2,901.1 tok/s<br>Decode: 75.8 tok/s | Prefill: 3,207.4 tok/s<br>Decode: 73.4 tok/s | Prefill: 3,218.1 tok/s<br>Decode: 62.8 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 4,030.0 tok/s<br>Decode: 76.3 tok/s | Prefill: 4,009.1 tok/s<br>Decode: 74.8 tok/s | Prefill: 3,980.0 tok/s<br>Decode: 58.1 tok/s |
| **128K** (`131,072`) `n = 5` | Prefill: 4,043.7 tok/s<br>Decode: 75.1 tok/s | Prefill: 4,040.2 tok/s<br>Decode: 68.2 tok/s | Prefill: 4,025.3 tok/s<br>Decode: 59.3 tok/s |

- Each figure is the middle of 5 timed runs from one start. Greedy is temperature 0. Non-greedy is the model's own sampler. No cell is bold, because there is one setup.
- **Decode holds at a long prompt.** Greedy code wrote 75.8, 76.3 and 75.1 tok/s at 4K, 32K and 128K. Mixed text wrote 62.8, 58.1 and 59.3. New code with the own sampler wrote 73.4, 74.8 and 68.2.
- **Read those as level, not as a trend.** One start differs from another by up to 1.07 times on this pack, and each size here is one start.
- **Prefill is about 4,000 tok/s at 32K and 128K.** The first token of a cold 32K prompt came at 7.9 s, and of a cold 128K prompt at 31.1 to 32.0 s. Every timed run counted 0 cached tokens.
- **The prompts are near their target, not on it.** The server counted 3,356 to 4,660 tokens at 4K, 27,097 to 39,419 at 32K and 124,149 to 135,894 at 128K. Each prefill figure uses its own request's count.
- **Memory barely moved with the prompt.** Peak less the use before the start was 409.2 GiB at 4K, 412.7 at 32K and 411.8 at 128K.
- **The 4K row agrees with the pair below.** 75.8, 73.4 and 62.8 here against 74.4, 71.5 and 59.9 there, which is inside one start's spread.
- **A download of another pack ran beside these three starts.** The 4K agreement says it did not slow them. No disk copy ran beside them.
- **Every row is good.** 54 of 54 speed rows, which is 45 timed runs and 9 warm-ups. Every reply ran to its 512-token limit.

### A fixed draft depth of 5

- **It did not beat the default on 0.8.5.** With `mtp_fixed_depth` at 5, greedy code with replies up to 2,048 tokens wrote 79.4 tok/s at a 1K prompt and 75.8 at 4K, the middle of 5 runs from one start. The default depth wrote 83.7 and 81.8 on the same morning, the middle of 10.
- The page's 86.2 tok/s for this pack is 0.8.0 at a fixed depth of 5 on 20 Nov 2026, in [finding 5](../05_dsv41_omlx_080_max_push). I did not rerun that 0.8.0 setup today. Run `1b9deadb1492`, 11 of 11 rows good.

## The pair

ELI5: Each release was started twice, in the order 0.8.5, 0.8.0, 0.8.0, 0.8.5. Every start ran the same six tests. A pair is one prompt body on one 0.8.5 start against the same prompt body on one 0.8.0 start, so each test has 20 pairs.

| Test | Decode, 0.8.5 | Decode, 0.8.0 | Pairs where 0.8.5 was faster | Decode, middle pair ratio | Prefill, 0.8.5 | Prefill, 0.8.0 | Prefill, middle pair ratio |
|---|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 59.9 | 56.0 | 18 of 20 | 1.08 | 2,752.1 | 2,986.1 | 0.93 |
| Own sampler, new code, 4K prompt, 512-token replies | 71.5 | 65.6 | 17 of 20 | 1.09 | 2,882.7 | 3,063.5 | 0.94 |
| Greedy code, 1K prompt, 512-token replies | 76.4 | 73.1 | 16 of 20 | 1.05 | 1,048.9 | 1,294.6 | 0.81 |
| Greedy code, 4K prompt, 512-token replies | 74.4 | 71.9 | 16 of 20 | 1.06 | 2,793.4 | 2,946.8 | 0.93 |
| Greedy code, 1K prompt, replies up to 2,048 tokens | 83.7 | 75.9 | 18 of 20 | 1.09 | 1,110.7 | 1,281.9 | 0.83 |
| Greedy code, 4K prompt, replies up to 2,048 tokens | 81.8 | 74.4 | 20 of 20 | 1.09 | 2,830.3 | 2,931.6 | 0.96 |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s by my client's clock, the middle of 10 timed runs over two starts.
- **Decode was faster on all six tests.** 105 of 120 pairs.
- **One start differs from another by about as much as the smaller leads.** The second 0.8.5 start wrote 0.94 to 1.07 times the first. The two 0.8.0 starts wrote 0.96 to 1.01. So I call the two tests at 1.05 and 1.06 a small lead, and the four at 1.08 to 1.09 a clear one.
- **Each start, the middle of 5 runs, decode.**

| Test | 0.8.5, start a | 0.8.5, start b | 0.8.0, start a | 0.8.0, start b |
|---|---|---|---|---|
| Own sampler, mixed, 4K, 512 | 59.1 | 62.3 | 55.5 | 56.5 |
| Own sampler, new code, 4K, 512 | 74.0 | 69.2 | 67.3 | 65.3 |
| Greedy code, 1K, 512 | 76.0 | 79.1 | 73.1 | 73.1 |
| Greedy code, 4K, 512 | 74.1 | 75.6 | 73.9 | 69.6 |
| Greedy code, 1K, 2,048 | 83.4 | 84.0 | 75.5 | 76.8 |
| Greedy code, 4K, 2,048 | 80.8 | 82.6 | 76.3 | 73.6 |

- **Every row is good.** 136 of 136 speed rows, which is 120 timed runs and 16 warm-ups. No reply came back without a finish reason.

## More on prefill

ELI5: Before it writes, an engine reads the prompt. Every prompt here was read cold, and the server counted 0 cached tokens on every timed run. I time the read as the wait for the first token.

| Prompt | First token, 0.8.5 | First token, 0.8.0 | Prefill, 0.8.5 | Prefill, 0.8.0 | Pairs where 0.8.5 was faster | Middle pair ratio |
|---|---|---|---|---|---|---|
| 1K, code, greedy | 0.82 s | 0.66 s | 1,048.9 tok/s | 1,294.6 tok/s | 2 of 20 | 0.81 |
| 4K, code, greedy | 1.42 s | 1.39 s | 2,793.4 tok/s | 2,946.8 tok/s | 5 of 20 | 0.93 |
| 4K, new code, own sampler | 1.39 s | 1.34 s | 2,882.7 tok/s | 3,063.5 tok/s | 4 of 20 | 0.94 |
| 4K, mixed text | 1.49 s | 1.41 s | 2,752.1 tok/s | 2,986.1 tok/s | 6 of 20 | 0.93 |

- Figures are the middle of 10 runs with 512-token replies.
- **The first token came later on 0.8.5.** At a 1K prompt the gap is 0.16 s, 0.82 s against 0.66 s, and it showed on both starts of each release. At a 4K prompt it is 0.03 to 0.08 s, and 0.8.5 was still the faster one in 15 of 60 pairs.
- **The gap is about the same size at 1K and at 4K.** That reads more like a fixed wait before the first piece of text than a slower read of each token. I did not find the cause.
- **The faster writing paid it back.** At a 1K prompt a 512-token reply took 6.5 and 6.7 s to write on the two 0.8.5 starts and 7.0 s on both 0.8.0 starts. The whole request took 7.3 and 7.7 s on 0.8.5 and 7.7 and 7.8 s on 0.8.0.
- **This is the opposite of the other packs.** On Hy4-flash oQ4h and on both GLM-5.3 Flash packs, 0.8.5 read a cold prompt 1.03 to 1.13 times as fast as the older release, in findings [64](../64_glm53_flash_omlx_085), [65](../65_glm53_flash_oq4e_omlx_085) and [67](../67_hy4_flash_oq4h_omlx_085). Those compared 0.8.5 with 0.8.1 and 0.8.3, not 0.8.0.
- **A8 prefill was off** on both releases.

## Reply lengths and early stops

- **Long replies often stopped by themselves.** 20 of 40 replies with a 2,048-token limit ended early, 8 of 20 on 0.8.5 and 12 of 20 on 0.8.0. Each start's long replies averaged 1,824 to 1,969 tokens.
- **One sampled reply was 3 tokens long.** On the second 0.8.5 start, one run of new code with the model's own sampler stopped after 3 tokens. Its 13.9 tok/s is in that cell's 10 runs and does not move the middle. The other 79 replies with a 512-token limit ran to the limit.
- A timed prompt carries a new session line each time, so I do not compare the text of timed replies between starts.

## Fixed prompts, release against release

ELI5: The identity test sends 50 fixed short prompts, greedy, five times each. These prompts are the same every time, so here the text can be compared.

| Check | Result |
|---|---|
| 0.8.5, same answer on all 5 repeats | 50 of 50 prompts |
| 0.8.0, same answer on all 5 repeats | 50 of 50 prompts |
| 0.8.5 and 0.8.0 give the same answer | 1 of 50 prompts, which is 5 of 250 replies |

- **Each release is steady with itself.** So the difference is between the releases, not run-to-run noise.
- **The answers part early.** The middle pair first differs at word 11 of a 64-token reply.
- **This says the two releases compute this pack a little differently.** It does not say which text is better. A small numeric change can move a greedy reply onto another wording within a few tokens.
- **Hy4-flash did the same, less strongly.** 0.8.5 matched 0.8.3 on 15 of 50 prompts there. On both GLM-5.3 Flash packs it matched the older release on 250 of 250 replies.
- Run `95776132d110` against `75f71b331f98`. I read none of the answers for correctness.

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | none | [the pack's card](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp) gives no KL figure, read 13 Dec 2026 |
| Short greedy answers, 0.8.5 against 0.8.0 | 1 of 50 prompts the same | mine, this job |

- The weights are the same files on both releases. The engine release is what changed.
- I have no measure of which release's answers are closer to the original model.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| 0.8.5, start a | 17.8 | 421.1 | 403.4 |
| 0.8.0, start a | 17.0 | 425.7 | 408.6 |
| 0.8.0, start b | 17.3 | 427.8 | 410.5 |
| 0.8.5, start b | 14.2 | 419.8 | 405.6 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The peak is from the server's start through the 4K mixed test. The same method as [finding 51](../51_peak_memory).
- **0.8.5 used a little less.** 403.4 and 405.6 GiB against 408.6 and 410.5 on 0.8.0. The pack's files are 402.4 GiB.
- **This fills the page's memory cell for the pack.** 405.6 GiB puts it in the 512 GB tier by the page's rule of peak plus 16 GiB.

## The summary page

- **The default-depth oMLX lines for this pack move from 0.8.0 on stock fans to 0.8.5 on max fans.** They use the latest 0.8.5 start, run `9890b8a3a521`. It wrote 62.3 tok/s on mixed text, 69.2 on new code with the own sampler, and 75.6 to 84.0 on the four greedy code tests.
- **Median moves from 57.9 to 62.3 tok/s.**
- **Max stays at 86.2 tok/s, an 0.8.0 line.** That line is 0.8.0 at a fixed draft depth of 5, from 20 Nov 2026 on stock fans, in [finding 5](../05_dsv41_omlx_080_max_push). 0.8.5 at the default depth reached 84.0, and 79.4 at a fixed depth of 5. So the row names both releases.
- **The prefill cell now reads 2,968.5 tok/s at a 4K code prompt on 0.8.5.** It read 3,758.0 at a 32K code prompt on 0.8.0. Those are different prompt sizes, so the two are not a comparison.
- **The code and memory cells are new** for this pack.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, on mlx 0.32.5. Against 0.8.0, the tagged release of 18 Nov 2026, on mlx 0.32.4. Both were installed from their tagged source with the custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`), each in its own folder. 0.8.6rc1 is a release candidate and was not used.
- **Serve line, both releases.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`. oMLX takes no context setting.
- **Model settings,** in oMLX's own `model_settings.json`. `mtp_enabled` true, `mtp_fixed_depth` and `mtp_adaptive_max_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `dflash_enabled` false. `server.burst_decode_mode` at `balanced`, the default. Each log names the pack's own draft head as active and prints draft lines on every start.
- **Weights.** [mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp) at `8080db68`, with its own draft head. 90 of 90 files verified against the pinned commit before the first start.
- **Requests.** One user, streamed, thinking switched off in the request. Greedy, temperature 0, for four code tests. The model's own sampler, temperature 1.0 and top-p 1.0, for mixed text and for new code. 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, so every prompt is read cold. The identity prompts carry a fixed line instead, so they are the same every time.
- **Network** closed for the engine while it ran.
- **Fans** held at maximum from before the first start to the end. A sensor log read no throttling in any of the four starts.
- **Times.** The pair, 13 Dec 2026, 05:12 to 06:11 SGT. The long prompts and the fixed depth, 07:06 to 07:44 SGT, beside a download of another pack, with the context label at 196,608.
- **During the pair.** The pack's download had ended before the job. No copy, download or compile of mine ran beside it. Light work of mine did, a text tool, a page build and a push of pages.
- **Something else used the GPU between starts.** Before three of the four starts the GPU read 72 to 82% busy once, with no server of mine running. Each start then waited about three minutes for three quiet readings. I do not know what used it.
- **Runs.** 0.8.5, start a `95776132d110` and start b `9890b8a3a521`. 0.8.0, start a `75f71b331f98` and start b `5d0ae5033ee1`. Long prompts on 0.8.5, 128K `adcc4957fb98`, 32K `64c950cd5818`, 4K `02203b78d679`. Fixed depth `1b9deadb1492`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number.
- **Pair ratio.** For one prompt body, 0.8.5's speed on one start over 0.8.0's on one start. Two starts each give 20 pairs a test.
- **The identity test** sends 50 fixed short prompts 5 times, greedy, with 64-token replies, and compares a hash of each reply's text.

## Check it yourself

- `rows.csv` holds every speed request of the 8 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings. The identity replies are not in `rows.csv`.
- From the top of the repository, `python3 tools/summarize.py findings/69_dsv41_oq4e_omlx_085` prints the median and range of each run.

## What I did not verify

- Why the first token comes later on 0.8.5 with this pack, or whether it is the read itself or a wait before the first piece of text is sent.
- Which change between 0.8.0 and 0.8.5 made it write faster or changed the text. The two also differ in mlx, 0.32.4 against 0.32.5, and four releases lie between them.
- Which release's answers are closer to the original model, or more often right.
- Whether the GPU use between starts or my light work beside the job touched any timed run. The sensor log read no throttling, and the lead holds on both 0.8.5 starts.
- Releases 0.8.1 to 0.8.4 on this pack. This is 0.8.5 against 0.8.0.
- 0.8.0 at 32K and 128K prompts, and 0.8.0 at a fixed depth of 5 today. The long rows are 0.8.5 alone.
- A second start at each long prompt size. Each is 5 runs from one start.
- More than one user.

## Credit

oMLX is by [@jundotkim](https://x.com/jundotkim). The oQ4e-mtp pack is on mlx-community. DeepSeek V4.1 Flash is by DeepSeek. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
