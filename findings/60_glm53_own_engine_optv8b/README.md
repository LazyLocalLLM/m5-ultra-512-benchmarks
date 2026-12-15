# Finding 60. Full GLM-5.3 4-bit on my own engine, 39.0 tok/s on mixed text and up to 51.9 on code

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, experimental code, no release.** My own engine is a patched build of drowzeys' GLM-5.3 port of TensorFold. It is not part of TensorFold and has no release. It may change at any time. To match these figures, use commit 1ec8e92 with the patch named below.

ELI5: I have my own engine build for the full GLM-5.3 model, published at [LazyLocalLLM/glm53-m5-ultra](https://github.com/LazyLocalLLM/glm53-m5-ultra). Until now it was only measured with its own scripts. Here it runs on the same harness, the same prompts and the same tests as every other engine on this page. It is my own work, so read it with that in mind. The rows are in this folder for anyone to check.

**glm53-m5-ultra at profile opt-v8b wrote full GLM-5.3 4-bit at 39.0 tok/s with the model's own sampler on mixed text and 47.6 to 51.9 tok/s on greedy code, the middle of 10 runs over two starts. The summary's oMLX lines on the same weights are 23.4 to 25.0 tok/s, measured on older oMLX releases with stock fans, so that is not a like-for-like pair. The same-day pair with oMLX 0.8.5 is in [finding 63](../63_glm53_own_engine_vs_omlx_085). It read a cold 4K prompt at about 1,010 tok/s and peaked at 396.0 GiB of memory. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | glm53-m5-ultra opt-v8b (greedy, code) | glm53-m5-ultra opt-v8b (non-greedy, code) | glm53-m5-ultra opt-v8b (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,010.0 tok/s<br>Decode: 47.6 tok/s | Prefill: 1,015.1 tok/s<br>Decode: 44.8 tok/s | Prefill: 999.7 tok/s<br>Decode: 39.0 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 721.7 tok/s<br>Decode: 50.9 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | glm53-m5-ultra opt-v8b (greedy, code) |
|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,009.3 tok/s<br>Decode: 50.8 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 723.7 tok/s<br>Decode: 51.9 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.

## The speeds

ELI5: Six tests, each run five times on each of two fresh server starts. The figure is the middle of the ten.

| Test | Decode, start a | Decode, start b | Decode, both, middle of 10 | Decode, range of 10 | Prefill, middle of 10 | First token |
|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 39.6 | 38.7 | 39.0 | 37.9 to 40.2 | 999.7 | 3.9 s |
| Own sampler, new code, 4K prompt, 512-token replies | 45.3 | 44.6 | 44.8 | 43.8 to 50.8 | 1,015.1 | 3.9 s |
| Greedy code, 1K prompt, 512-token replies | 50.8 | 51.1 | 50.9 | 48.0 to 54.8 | 721.7 | 1.2 s |
| Greedy code, 4K prompt, 512-token replies | 47.1 | 48.3 | 47.6 | 44.3 to 53.0 | 1,010.0 | 3.9 s |
| Greedy code, 1K prompt, replies up to 2,048 tokens | 53.1 | 50.3 | 51.9 | 48.0 to 54.8 | 723.7 | 1.2 s |
| Greedy code, 4K prompt, replies up to 2,048 tokens | 50.9 | 50.0 | 50.8 | 46.4 to 55.3 | 1,009.3 | 3.9 s |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s, writing speed by my client's clock.
- **Long replies stopped by themselves.** With a 2,048-token limit the model ended most replies early, at a middle of 1,279 to 1,340 tokens. The 512-token replies all ran to the limit.
- **Reading the prompt.** A cold 4K prompt read at 999.7 to 1,015.1 tok/s, about 3.9 s to the first token. A cold 1K prompt read at 721.7 tok/s, about 1.2 s.
- **Drafts were on.** The server's start line reads "drafts: MTP", and its request lines count accepted draft tokens.
- **The reply is an answer.** At low reasoning effort the model thought for a middle of 1 to 26 tokens and then answered.

## Beside the other engine on the same weights

ELI5: The summary page already had oMLX lines for these weights. They were measured earlier, on older oMLX releases, with stock fans and a different thinking setup. I show them side by side anyway and say what differs. I did not rerun oMLX for this finding.

**Update, 12 Dec 2026.** The same-day pair now exists. [Finding 63](../63_glm53_own_engine_vs_omlx_085) ran both engines that afternoon on the same prompts, the same request and max fans. oMLX 0.8.5 wrote 26.0 tok/s on mixed text and 27.9 on greedy code at 4K, so the gap is 1.41 to 1.71 times, narrower than the table below implies.

| | glm53-m5-ultra opt-v8b | oMLX, with the draft head | oMLX, no draft head |
|---|---|---|---|
| Own sampler, mixed, 4K | 38.7 | 25.0 | 24.5 |
| Greedy code, 4K, 512 | 48.3 | 23.4 | 24.6 |
| Own sampler, new code, 4K | 44.6 | not run | 24.4 |
| Engine release | opt-v8b, 12 Dec 2026 | oMLX 0.8.0, 21 Nov 2026 | oMLX 0.8.0, 20 Nov, and 0.8.3, 25 Nov 2026 |
| Fans | max | stock | stock |
| Context | 32,768 | 131,072 | 131,072 |
| Reply text | answer, low reasoning effort | reasoning text | reasoning text |
| Finding | this one | [9](../09_omlx_080_four_models) | [9](../09_omlx_080_four_models), [40](../40_code_column) |

- Figures are tok/s. The opt-v8b column is start b, the line the summary page shows.
- **What differs.** Engine release date, fan state, context and what the timed text was. Each of those can move a figure. This finding did not measure the two engines on the same day. Finding 63 does.
- **A closer pair exists.** My engine's own repository measured oMLX 0.8.5 on its own prompts at 24.6 tok/s greedy at 4K. That is its figure, not a row of this bench.

## Against the repository's own numbers

ELI5: My repository publishes its own speed table. This harness uses different prompts and a different client, so it is an independent check of those numbers.

| At a 4K prompt | This harness | The repository's table |
|---|---|---|
| Greedy code, writing | 47.6 with 512-token replies, 50.8 with longer ones | 49.1 |
| Own sampler, code, writing | 44.8 | 40.5 |
| Reading the prompt | 1,010.0 | 1,009.8 |

- Figures are tok/s. The repository's table is the middle of 3 runs on its own three code prompts with a 512-token limit. Mine is the middle of 10 on the bench's prompts.
- **One difference in the program itself.** The repository names its measured program by a SHA-256 starting `fd8b985e`. The program I ran was built on this Mac on 10 Dec 2026 by the repository's own `scripts/build.sh` and starts `560c4631`. The build script checks the source tree, not the program's hash.

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that, and say whose figure it is.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | none | [the pack's page](https://huggingface.co/mlx-community/GLM-5.3-4bit) gives no KL figure, read 12 Dec 2026 |
| Hard-6 MMLU-Pro, 1,024 questions, max reasoning | 893 right, 87.2%, against 903, 88.2%, for oMLX 0.8.5 on the same weights | the engine's repository, my own earlier work, not rerun here |
| Mixed holdout, 968 tasks, greedy, low reasoning | 790 right against 789 for oMLX 0.8.3 | the engine's repository, not rerun here |

- **The engine does not change the weights.** It serves the same 4-bit checkpoint as oMLX, with a draft head joined on. I did not compare its output with plain one-token-at-a-time decoding here, so I make no claim that drafting leaves the text unchanged.
- **The two test scores** are from [the repository's README](https://github.com/LazyLocalLLM/glm53-m5-ultra), where the differences are reported as not significant. I did not rerun either test for this finding.
- **The repository also has KL tables** for its draft checking, in `benchmarks/verifier-kl.md`. I did not tie one of its rows to this profile, so I give no KL figure for the engine.

## Reply lengths

ELI5: I compared how long the greedy replies ran on the two starts. An earlier version of this section read too much into that. It is corrected here.

| Greedy test | Start a, tokens written | Start b, tokens written | Same length |
|---|---|---|---|
| Code, 1K prompt, limit 2,048 | 1,115, 2,048, 1,776, 1,212, 1,409 | 1,201, 1,492, 1,347, 1,026, 1,333 | 0 of 5 |
| Code, 4K prompt, limit 2,048 | 818, 1,577, 942, 1,758, 1,276 | 1,172, 1,637, 1,092, 2,048, 1,282 | 0 of 5 |

- **Correction, 12 Dec 2026.** This section first said the engine's greedy output "is not the same from one start to the next". The data does not show that. My harness puts a random session line ahead of every timed prompt, so that no cache can answer it. The two starts never received the same input, and greedy replies of different lengths are what that gives.
- **What the table shows.** Long replies mostly ended by themselves, at different lengths on the two starts, 0 of 10 pairs equal.
- **The 512-token tests** all ran to the limit on both starts.
- **A long-reply speed is the speed of whatever text that start wrote.** There is no release-against-release ratio in this finding.
- **Repeatability was not tested.** The 250-question identity test does send fixed prompts, and it ran on start a only.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used with nothing loaded.

- **Peak 396.0 GiB.** Used memory rose from 41.3 GiB idle to 437.3 GiB, from the server's start through the 4K mixed test of start b. 437.3 less 41.3 is 396.0.
- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The same method as [finding 51](../51_peak_memory).
- **It needs the 512 GB Mac.** The page's rule is peak plus 16 GiB, which is 412.0 GiB.
- **The GPU memory limit was raised** to 495,000 MB, as the repository's README requires. That is an administrator setting and resets on reboot.

## The setup

- **Engine.** [LazyLocalLLM/glm53-m5-ultra](https://github.com/LazyLocalLLM/glm53-m5-ultra), profile opt-v8b. Its `scripts/` and `engine/` folders were at commit `1ec8e92`. It is drowzeys' full GLM-5.3 port of TensorFold at `7446f691` with one patch, `engine/opt-v8b.patch`, built with Zig 0.17.0.
- **Started by the repository's own script.** `python3 scripts/serve.py --model MERGED --port PORT --context 32768`, which runs `tensorfold-native serve MERGED --name glm53-mlx-4bit --host 127.0.0.1 --port PORT --context 32768 --parallel 1 --reasoning-effort low --temperature 0.0 --prompt-cache-gib 0 --no-update-check` with the profile's environment from `engine/opt-v8b-env.json`.
- **Weights.** [mlx-community/GLM-5.3-4bit](https://huggingface.co/mlx-community/GLM-5.3-4bit) at `81ad9b73`, with the inferencerlabs/GLM-5.3-MTP-MLX draft head at `f1187efe` merged by the port's own script. The serve script checked the SHA-256 of the config, the shard index and the tokenizer before each start.
- **Requests.** One user, streamed, reasoning effort low sent with each request, as the repository's own benchmark sends it. Greedy, temperature 0, for the code tests. The model's own sampler, temperature 1.0 and top-p 0.95, for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Prompt cache** off, so every prompt is read cold.
- **Network** closed for the engine while it ran.
- **Fans** held at maximum from the first start to the last. A sensor log read no throttling in either start.
- **Times.** 12 Dec 2026, 08:05 to 08:42 SGT. Nothing else of the bench ran beside it. A memory logger read `vm_stat` once a second.
- **Runs.** Start a `8c84a3242146`, start b `c926ac236aae`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompts as every engine here.** Each run uses the seed target times 1,000 plus the run number.

## Check it yourself

- `rows.csv` holds every request of the 2 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/60_glm53_own_engine_optv8b` prints the median and range of each run.
- The engine, its patch and its build script are in [its own repository](https://github.com/LazyLocalLLM/glm53-m5-ultra).

## What I did not verify

- oMLX on the same day, in this finding. [Finding 63](../63_glm53_own_engine_vs_omlx_085) did that afterwards.
- Whether the answers are right. I read none of them, and the two test scores above come from the engine's repository.
- Whether its answers match oMLX's text for text. My 250 short questions ran here at low reasoning effort and on oMLX with its default reasoning, so the two sets are not comparable.
- Prompts over 4K, contexts over 32,768, and more than one user. The repository reports up to 1M tokens of context. I did not test that here.
- Why the program's hash differs from the one the repository names.

## Credit

The engine builds on [TensorFold](https://github.com/ashhart/TensorFold) by [@ashxhart](https://x.com/ashxhart) and on drowzeys' [full GLM-5.3 port](https://github.com/drowzeys/keys-Apple-M5U-TF-Full-GLM5.3-MLX-4bit). The draft head is by Inferencer Labs. The 4-bit weights are by bibproj for mlx-community. The full credits are in the engine's repository.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
