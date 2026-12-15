# Finding 63. Full GLM-5.3 4-bit, my own engine and oMLX 0.8.5 on the same day

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, experimental code, no release.** One of the two engines here is my own engine, a patched build of drowzeys' GLM-5.3 port of TensorFold. It is not part of TensorFold and has no release. It may change at any time. oMLX 0.8.5, the other engine, is a tagged release.

ELI5: [Finding 60](../60_glm53_own_engine_optv8b) put my own GLM-5.3 engine on this bench and set it beside oMLX figures from three weeks earlier, taken on older releases with the fans left alone. That was not a fair pair. Here both engines run on one day, with the same weights, the same draft head, the same prompts, the same request and the fans at maximum. One of the two engines is mine, so read it with that in mind. Every row is in this folder for anyone to check.

**On full GLM-5.3 4-bit with the Inferencer Labs draft head, my engine glm53-m5-ultra at profile opt-v8b wrote 39.5 tok/s on mixed text and 48.0 to 51.7 tok/s on greedy code. oMLX 0.8.5 with its kernels wrote 26.0 and 27.9 to 34.9 on the same prompts. Prompt by prompt my engine was faster in 120 of 120 pairs, and the middle pair ratios run 1.41 to 1.71 over six tests. It also read a cold 4K prompt at 997.5 to 1,022.2 tok/s against 670.8 to 709.8. The two engines did not run on equal settings in every respect. Mine is a profile tuned for this one model and was started with a context of 32,768. oMLX ran at its release defaults with drafts on, and its serve line takes no context setting. Four other oMLX draft settings, tried the same afternoon, did not beat its defaults. oMLX 0.8.5 is faster here than the older oMLX lines finding 60 showed. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, two fresh starts an engine, 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | glm53-m5-ultra opt-v8b (greedy, code) | glm53-m5-ultra opt-v8b (non-greedy, code) | glm53-m5-ultra opt-v8b (non-greedy, mixed text) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | **Prefill: 1,014.7 tok/s**<br>**Decode: 48.0 tok/s** | **Prefill: 1,021.5 tok/s**<br>**Decode: 44.7 tok/s** | **Prefill: 1,002.3 tok/s**<br>**Decode: 39.5 tok/s** | Prefill: 709.5 tok/s<br>Decode: 27.9 tok/s | Prefill: 671.0 tok/s<br>Decode: 28.6 tok/s | Prefill: 673.6 tok/s<br>Decode: 26.0 tok/s |
| **1K** (`1,024`) `n = 10` | **Prefill: 735.5 tok/s**<br>**Decode: 51.2 tok/s** | not run | not run | Prefill: 570.7 tok/s<br>Decode: 34.9 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | glm53-m5-ultra opt-v8b (greedy, code) | oMLX 0.8.5 (greedy, code) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | **Prefill: 1,019.3 tok/s**<br>**Decode: 49.9 tok/s** | Prefill: 709.7 tok/s<br>Decode: 29.5 tok/s |
| **1K** (`1,024`) `n = 10` | **Prefill: 734.8 tok/s**<br>**Decode: 51.7 tok/s** | Prefill: 571.4 tok/s<br>Decode: 34.3 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- **Bold** marks a setup that led the other by at least 1.05 times in at least 15 of 20 pairs. No bold means I call that cell level.

## The pair

ELI5: Each engine was started twice, in the order mine, oMLX, oMLX, mine. Every start ran the same six tests with the same prompts. A pair is one prompt on one of my starts against the same prompt body, by seed, on one oMLX start, so each test has 20 pairs.

| Test | Decode, glm53-m5-ultra opt-v8b | Decode, oMLX 0.8.5 | Pairs where mine was faster | Decode, middle pair ratio | Prefill, glm53-m5-ultra opt-v8b | Prefill, oMLX 0.8.5 | Prefill, middle pair ratio |
|---|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 39.5 | 26.0 | 20 of 20 | 1.52 | 1,002.3 | 673.6 | 1.49 |
| Own sampler, new code, 4K prompt, 512-token replies | 44.7 | 28.6 | 20 of 20 | 1.58 | 1,021.5 | 671.0 | 1.52 |
| Greedy code, 1K prompt, 512-token replies | 51.2 | 34.9 | 20 of 20 | 1.41 | 735.5 | 570.7 | 1.33 |
| Greedy code, 4K prompt, 512-token replies | 48.0 | 27.9 | 20 of 20 | 1.70 | 1,014.7 | 709.5 | 1.43 |
| Greedy code, 1K prompt, replies up to 2,048 tokens | 51.7 | 34.3 | 20 of 20 | 1.49 | 734.8 | 571.4 | 1.32 |
| Greedy code, 4K prompt, replies up to 2,048 tokens | 49.9 | 29.5 | 20 of 20 | 1.71 | 1,019.3 | 709.7 | 1.44 |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s, writing speed by my client's clock, the middle of 10 timed runs over two starts.
- **The ratio is the middle of the 20 pair ratios,** not one column over the other. On mixed text the columns give 39.5 / 26.0 = 1.52, the same figure.
- **Each start, the middle of 5 runs.**

| Test | Mine, start a | Mine, start b | oMLX, start a | oMLX, start b |
|---|---|---|---|---|
| Own sampler, mixed, 4K, 512 | 39.7 | 39.2 | 26.0 | 26.1 |
| Own sampler, new code, 4K, 512 | 44.8 | 43.2 | 28.4 | 28.7 |
| Greedy code, 1K, 512 | 51.1 | 51.7 | 33.8 | 35.3 |
| Greedy code, 4K, 512 | 46.3 | 48.5 | 27.9 | 27.9 |
| Greedy code, 1K, 2,048 | 53.1 | 50.6 | 34.2 | 34.7 |
| Greedy code, 4K, 2,048 | 49.2 | 50.0 | 29.8 | 29.0 |

- **Lowest and highest single run.** Mine 37.2 to 54.0 tok/s over all six tests. oMLX 24.4 to 39.3. The two ranges do not overlap on any one test.
- **Both replied with an answer.** At low reasoning effort each engine thought for a middle of 0 to 42 tokens and then answered. oMLX's older lines on this model were timed on reasoning text, so they were not the same task as these.
- **Every row of the four pair runs is good.** 136 of 136, which is 120 timed runs and 16 warm-ups. No reply ended without a finish reason.

## Reading the prompt

ELI5: Before it writes, an engine reads the prompt. The prompt cache was off or empty, so every prompt was read cold.

| Prompt | Mine, reading tok/s | oMLX 0.8.5, reading tok/s | Mine, first token | oMLX, first token |
|---|---|---|---|---|
| 4K, mixed text | 997.5 to 1,006.0 | 672.7 to 674.5 | 3.8 to 3.9 s | 5.8 s |
| 4K, code | 1,007.5 to 1,022.2 | 670.8 to 709.8 | 3.8 to 3.9 s | 5.5 to 5.9 s |
| 1K, code | 734.3 to 735.7 | 569.7 to 572.0 | 1.2 s | 1.6 s |

- Each figure is the middle of 5 runs of one test on one start. The range is over the starts and tests at that prompt size.
- **Reading speed** is the prompt's tokens over the time to the first token, so it includes each server's fixed cost a request.
- **oMLX's A8 prefill switch was off, and it does not apply here.** In 0.8.5 that switch covers Qwen, DeepSeek V4.1 and MiniMax M3 models by its own source, `omlx/model_settings.py`. GLM-5.3 is not in its list.

## What matched and what did not

ELI5: A fair pair needs the same conditions. Most were the same. Three were not, and each could move a figure.

| | glm53-m5-ultra opt-v8b | oMLX 0.8.5 |
|---|---|---|
| Day and time | 12 Dec 2026, 13:01 to 13:13 and 13:57 to 14:09 SGT | 12 Dec 2026, 13:17 to 13:34 and 13:37 to 13:54 SGT |
| Fans | max | max |
| Trunk weights | mlx-community/GLM-5.3-4bit, the same 91 files on disk | the same 91 files |
| Draft head | inferencerlabs/GLM-5.3-MTP-MLX, merged by the port's script | the same head, tensors renamed for oMLX |
| Prompts | the bench's, by seed | the same |
| Request | reasoning effort low, the same sampling and seeds | the same |
| Users | 1 | 1 |
| Context | 32,768, set on its serve line | no context setting on its serve line |
| Tuning | a profile tuned for this one model on this Mac | release defaults, drafts on at the default depth, the best of five settings I tried |
| Number formats | its profile's own, a Q8 index cache and FP16 attention passes by its log | defaults, its fp16 switch off |
| Network | closed | closed |

- **Context.** My engine was started at 32,768, as in finding 60. oMLX's serve line has no context flag, so it was not limited that way. `runs.csv` labels the oMLX rows `ctx 131072`, which is only the largest prompt my harness would send. I did not test my engine at a larger context.
- **Tuning.** opt-v8b is the result of a tuning effort on this exact model and machine. oMLX is a general server. I tried four changes to its documented draft settings afterwards, and none beat its defaults. The next section has them.
- **Number formats.** Each engine used its own. oMLX has a switch, `activation_fp16_enabled`, that is off by default. I left it off. My one earlier test of it, on DeepSeek with oMLX 0.8.0, wrote slower. I did not test it on GLM-5.3.
- **The draft heads did work on both.** My engine's request lines count a middle of 79.4% and 79.8% of drafted tokens accepted on the two starts, at 3.2 and 3.7 tokens a round. oMLX's log counts 83.1% and 83.7% accepted, at 2.6 and 2.7 tokens a cycle.

## oMLX's other settings

ELI5: A fair pair should show the other engine at its best. So after the pair I started oMLX five more times, once at its defaults and once for each of four changed settings, on the same prompts.

| oMLX 0.8.5 start | Own sampler, mixed, 4K | Own sampler, new code, 4K | Greedy code, 1K | Greedy code, 4K |
|---|---|---|---|---|
| Defaults, drafts on, adaptive depth | 24.8 | 27.7 | 34.3 | 28.1 |
| Drafts off | 24.4 | 24.4 | 25.7 | 24.5 |
| Fixed draft depth 3 | 22.3 | 26.7 | 35.7 | 28.9 |
| Fixed draft depth 4 | 19.0 | 25.3 | 34.5 | 25.2 |
| Burst decode aggressive | 25.7 | 27.8 | 34.7 | 28.0 |
| The pair's two default starts | 26.0 and 26.1 | 28.4 and 28.7 | 33.8 and 35.3 | 27.9 and 27.9 |

- Figures are tok/s, the middle of 5 timed runs with 512-token replies, one start a row. 115 of 115 rows are good, 100 timed runs and 15 warm-ups.
- **Against this job's own defaults start, prompt by prompt.**

| Setting | Mixed | Sampler code | Greedy 1K | Greedy 4K |
|---|---|---|---|---|
| Drafts off | 0.98 | 0.88 | 0.74 | 0.87 |
| Fixed depth 3 | 0.90 | 0.96 | 1.00 | 0.99 |
| Fixed depth 4 | 0.78 | 0.91 | 0.98 | 0.93 |
| Burst aggressive | 1.03 | 0.99 | 0.99 | 0.99 |

- Each figure is the middle of 5 pair ratios. Over 1.00 means the setting was faster than the defaults.
- **No setting beat the defaults by more than one start differs from another.** Burst aggressive read 1.03 on mixed text, at 25.7 tok/s. The pair's two default starts wrote 26.0 and 26.1 on the same prompts.
- **The best oMLX figure on each test,** over all seven of its starts today, is 26.1, 28.7, 35.7 and 28.9 tok/s. My engine's middle on those tests is 39.5, 44.7, 51.2 and 48.0.
- **Drafts help oMLX on code and hardly at all on mixed text.** With drafts off it wrote 24.4 to 25.7 tok/s on every test. Drafts lift greedy code at 1K to 34.3, which is 34.3 / 25.7 = 1.33 times. On mixed text they give 24.8 against 24.4.
- **A deeper fixed draft wrote more tokens a cycle and still wrote slower on mixed text.** 3.0 tokens a cycle at depth 3 and 3.2 at depth 4, against 2.4 at the adaptive default, by oMLX's own log.
- **The settings took effect** for drafts off and for both depths. The log has no draft lines with drafts off, and it counts tries at depth 3 and depth 4 on those starts. Burst aggressive has no log line, but it shows in the stream. The longest gap between streamed pieces was about 0.35 s on that start against about 0.27 s at the default, which is what a longer burst gives.
- **Peak memory** on these five starts was 422.5 to 428.1 GiB used, 397.6 to 402.8 GiB over what the Mac used just before each.
- **Times.** 12 Dec 2026, 14:24 to 15:23 SGT, max fans, no throttling in any of the five starts.

## Against oMLX's older lines

ELI5: Finding 60 quoted oMLX at 23.4 to 25.0 tok/s on these weights. Those were older releases on stock fans with a different task. Today's oMLX figures are higher.

| Test at a 4K prompt | oMLX 0.8.5 today, max fans, answers | oMLX 0.8.0, 21 Nov 2026, stock fans, reasoning text |
|---|---|---|
| Own sampler, mixed | 26.0 | 25.0 |
| Greedy code, 512-token replies | 27.9 | 23.4 |

- Figures are tok/s with the draft head on. The older column is from [finding 9](../09_omlx_080_four_models).
- **The gap finding 60 implied was too wide.** On greedy code at 4K it set 48.3 beside 23.4, which is 2.06 times. The same-day pair gives 1.70 times.
- This table differs by release, date, fans and task, so I do not read it as a release-against-release result for oMLX.

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that, and say whose figure it is.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | none | [the pack's page](https://huggingface.co/mlx-community/GLM-5.3-4bit) gives no KL figure, read 12 Dec 2026 |
| Hard-6 MMLU-Pro, 1,024 questions, max reasoning | my engine 893 right, 87.2%. oMLX 0.8.5 903 right, 88.2% | my engine's repository, my own earlier work, not rerun here |
| Mixed holdout, 968 tasks, greedy, low reasoning | my engine 790 right. oMLX 0.8.3 789 right | my engine's repository, not rerun here |

- **Both engines serve the same 4-bit checkpoint with the same draft head.** Neither changes the weights on disk.
- **The one score that separates them leans oMLX's way,** 903 against 893 on 1,024 questions. [The repository's README](https://github.com/LazyLocalLLM/glm53-m5-ultra) reports that difference as not significant. I did not rerun either test for this finding.
- **I read none of today's answers,** so this finding makes no claim that either engine's text is right.

## Reply lengths

ELI5: Greedy replies from two starts ran to different lengths. That is expected here and is not a mark against either engine.

| Greedy code, replies up to 2,048 tokens | Mine, start a against b | oMLX, start a against b | Mine against oMLX |
|---|---|---|---|
| 1K prompt, same length | 0 of 5 | 0 of 5 | 1 of 20 |
| 4K prompt, same length | 0 of 5 | 0 of 5 | 1 of 20 |

- **The inputs were never identical.** My harness puts a random session line ahead of every timed prompt, so that no cache can answer it. The prompt body is the same by seed. So two starts get slightly different inputs, and greedy replies of different lengths are what that gives.
- **Repeatability was not tested here,** for either engine. [Finding 60](../60_glm53_own_engine_optv8b) first read the same pattern as my engine's output changing between starts. That was wrong and is corrected there.
- **Most long replies stopped by themselves.** 37 of 40 ended before the limit, at a middle of 1,260 to 1,514 tokens a start.
- **The 512-token tests** all ran to the limit on both engines. They carry the same ratios as the long ones, so the ratios do not rest on reply length.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| Mine, start a | 38.8 | 434.9 | 396.1 |
| oMLX, start a | 38.8 | 429.7 | 390.9 |
| oMLX, start b | 27.3 | 430.0 | 402.7 |
| Mine, start b | 27.4 | 423.6 | 396.2 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The peak is from the server's start through the 4K mixed test. The same method as [finding 51](../51_peak_memory).
- **I do not call either engine lighter.** The Mac's own use fell by about 11.4 GiB between the first two starts and the last two. My engine's peak fell with it. oMLX's peak stayed at about 430 GiB. So oMLX's two figures differ by 11.8 GiB and bracket mine.
- **Both need the 512 GB Mac** on this model. The page's rule is peak plus 16 GiB.
- **The GPU memory limit was raised** to 495,000 MB for the whole job, as my engine's README requires. That is an administrator setting and resets on reboot.

## The setup

- **My engine.** [LazyLocalLLM/glm53-m5-ultra](https://github.com/LazyLocalLLM/glm53-m5-ultra), profile opt-v8b. Its `scripts/` and `engine/` folders were at commit `1ec8e92`. It is drowzeys' full GLM-5.3 port of TensorFold at `7446f691` with one patch, `engine/opt-v8b.patch`, built with Zig 0.17.0. The program's SHA-256 starts `560c4631`.
- **Started by the repository's own script,** which runs `tensorfold-native serve MERGED --name glm53-mlx-4bit --host 127.0.0.1 --port PORT --context 32768 --parallel 1 --reasoning-effort low --temperature 0.0 --prompt-cache-gib 0 --no-update-check` with the profile's environment from `engine/opt-v8b-env.json`.
- **oMLX.** [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, installed from the tagged source with its custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`), on mlx 0.32.5. 0.8.5 is the newest stable release. 0.8.6rc1 is a release candidate and was not used.
- **oMLX's serve line.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`.
- **oMLX's model settings,** in its own `model_settings.json`. `mtp_enabled` true, `mtp_fixed_depth` and `mtp_adaptive_max_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `dflash_enabled` false. `server.burst_decode_mode` at `balanced`, the default. Its log reads "Speculative backend selected. Lightning MTP" for this model and prints draft lines on both starts.
- **Weights.** [mlx-community/GLM-5.3-4bit](https://huggingface.co/mlx-community/GLM-5.3-4bit) at `81ad9b73`, with the inferencerlabs/GLM-5.3-MTP-MLX draft head at `f1187efe`. Each engine reads the head through its own merged folder. The oMLX folder is my own join, with the head's tensors renamed to the names oMLX reads. The oMLX author publishes GLM-5.3 Flash packs and no full GLM-5.3 pack that I found on 12 Dec 2026. The 91 trunk files are the same files on disk for both.
- **Requests.** One user, streamed, reasoning effort low sent with each request. Greedy, temperature 0, for four code tests. The model's own sampler, temperature 1.0 and top-p 0.95, for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Sampling took effect on my engine.** Its server starts with a greedy default. Its request lines print a seed on the 12 sampled requests of a start and none on the 22 greedy ones.
- **Prompt cache.** Off on my engine. oMLX's cache folder was emptied after each of its starts, and each request carries a fresh session line ahead of the prompt, so every prompt was read cold.
- **Fans** held at maximum from before the first start to the end. A sensor log read no throttling in any of the four starts.
- **Times.** 12 Dec 2026, 12:59 to 14:09 SGT. No download, copy or build of mine ran beside it. Before three of the four starts the GPU read 92 to 99% busy once, with no server of mine running. I do not know what used it. Each of those starts waited for three quiet readings, about three minutes.
- **Runs.** Mine, start a `f31abc5b5686` and start b `4f6b39ae20bc`. oMLX, start a `6def51506b4a` and start b `8a0f1472e26e`. The settings job, defaults `e4638fa20d89`, drafts off `0f82d4badd5a`, depth 3 `db0f348463db`, depth 4 `f0c816a22186`, burst aggressive `779d8a3dd274`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number. A random session line goes ahead of each one.
- **Pair ratio.** For one prompt, my engine's writing speed on one start over oMLX's on one start. Two starts each give 4 start pairs times 5 prompts, 20 pairs a test.

## Check it yourself

- `rows.csv` holds every request of the 9 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/63_glm53_own_engine_vs_omlx_085` prints the median and range of each run.
- My engine, its patch and its build script are in [its own repository](https://github.com/LazyLocalLLM/glm53-m5-ultra).

## What I did not verify

- Every oMLX setting. I tried drafts off, two fixed depths and one burst mode. I did not try the fp16 switch, other depths, or the two settings together. Each changed setting had one start.
- My engine at a context above 32,768.
- Whether the answers are right, or the same between engines. I read none of them. Whether either engine repeats a greedy reply for an identical prompt.
- Prompts over 4K and more than one user. oMLX batches users and my engine ran one slot.
- oMLX 0.8.6rc1.

## Credit

[oMLX](https://github.com/jundot/omlx) is by [@jundotkim](https://x.com/jundotkim). My engine builds on [TensorFold](https://github.com/ashhart/TensorFold) by [@ashxhart](https://x.com/ashxhart) and on drowzeys' [full GLM-5.3 port](https://github.com/drowzeys/keys-Apple-M5U-TF-Full-GLM5.3-MLX-4bit). The draft head is by Inferencer Labs. The 4-bit weights are by bibproj for mlx-community. Corrections are welcome, and a better oMLX setup for this model most of all.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
