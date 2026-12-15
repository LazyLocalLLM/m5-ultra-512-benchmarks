# Finding 74. Full GLM-5.3 4-bit on my own engine holds 42.8 tok/s at a 128K prompt

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, experimental code, no release.** My own engine is a patched build of drowzeys' GLM-5.3 port of TensorFold. It is not part of TensorFold and has no release. It may change at any time. To match these figures, use commit 1ec8e92 with the patch named below.

ELI5: I have my own engine build for the full GLM-5.3 model, at [LazyLocalLLM/glm53-m5-ultra](https://github.com/LazyLocalLLM/glm53-m5-ultra). [Finding 60](../60_glm53_own_engine_optv8b) measured it at 1K and 4K prompts. Here it runs at 4K, 32K and 128K prompts, on the same harness and prompts as every other engine on this page. It is my own work, so read it with that in mind. The rows are in this folder for anyone to check.

**glm53-m5-ultra at profile opt-v8b wrote full GLM-5.3 4-bit at 46.9, 44.1 and 42.8 tok/s on greedy code at 4K, 32K and 128K prompts, and at 38.8, 38.6 and 37.8 tok/s with the model's own sampler on mixed text. It read the prompt at about 1,020 tok/s at 4K and about 860 at 128K, so a cold 128K prompt reached its first token in about 142 s. Peak memory rose from 395.6 GiB at 4K to 406.6 GiB at 128K. Each speed is the middle of 5 runs from one start. Mac Studio M5 Ultra 512 GB, max fans, one user, 13 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | glm53-m5-ultra opt-v8b (greedy, code) | glm53-m5-ultra opt-v8b (non-greedy, code) | glm53-m5-ultra opt-v8b (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 1,023.9 tok/s<br>Decode: 46.9 tok/s | Prefill: 1,023.9 tok/s<br>Decode: 45.5 tok/s | Prefill: 1,007.1 tok/s<br>Decode: 38.8 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 972.7 tok/s<br>Decode: 44.1 tok/s | Prefill: 934.5 tok/s<br>Decode: 43.1 tok/s | Prefill: 932.9 tok/s<br>Decode: 38.6 tok/s |
| **128K** (`131,072`) `n = 5` | Prefill: 861.1 tok/s<br>Decode: 42.8 tok/s | Prefill: 860.5 tok/s<br>Decode: 39.1 tok/s | Prefill: 857.8 tok/s<br>Decode: 37.8 tok/s |

- Each figure is the middle of 5 timed runs from one start. Greedy is temperature 0. Non-greedy is the model's own sampler.
- No cell is bold, because there is one setup.

## What the rows say

- **Decode keeps 0.91 of its 4K speed at 128K** on greedy code, 42.8 over 46.9. Mixed text keeps 0.97, 37.8 over 38.8.
- **The spread inside a cell is narrow.** 40.4 to 43.2 tok/s on greedy code at 128K.
- **Prefill falls slowly with size.** About 1,007 to 1,024 tok/s at 4K, 933 to 973 at 32K and 858 to 861 at 128K. The first token came at 3.8 s for a 4K prompt, about 31 s for 32K and 136 to 151 s for 128K.
- **Every prompt was read cold.** The server counted 0 cached tokens on every timed run. It counted 3,260 to 4,325 tokens for a 4K prompt, 25,819 to 37,498 for 32K and 117,890 to 129,148 for 128K.
- **The 4K row agrees with finding 60.** Mixed text reads 38.8 tok/s here and 39.0 there.
- **Every row is good.** 54 of 54 speed rows, which is 45 timed runs and 9 warm-ups. Every reply ran to the 512-token limit.

## What the replies were

- **Each reply is some thinking and then the answer.** The engine is asked for reasoning effort low, as its own benchmark asks. On the code tests a reply of 512 tokens held 10 to 293 thinking tokens before its answer, and more of them at longer prompts.
- **Four replies were thinking to the end.** One mixed-text reply at 32K, and one code reply and two mixed-text replies at 128K, used all 512 tokens before reaching an answer.
- So these are speeds for the model writing 512 tokens, not for 512 tokens of answer.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Through one request at | Peak used, GiB | Peak less before, GiB |
|---|---|---|
| 4K | 409.2 | 395.6 |
| 32K | 411.9 | 398.3 |
| 128K | 420.3 | 406.6 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The Mac used 13.7 GiB before the start. The same method as [finding 51](../51_peak_memory).
- **A 128K prompt costs about 11 GiB over a 4K one.** 406.6 less 395.6 is 11.0.
- **These come from a second, short start.** My timed start ran without the memory logger, which was my slip. So I started the engine again the same night with the logger on and sent one greedy request at each size. That start is run `a74e4d2eee5c`.
- The 4K figure matches the page's 396.2 GiB for this engine.

## Heat

- **Fans were held at maximum.**
- **The GPU throttled for 69.5% of the timed start,** beginning about 7 minutes in. The 4K row was measured first, before it began. I cannot tell how much it lowered the 32K and 128K rows.

## The summary page

- **No cell moves.** The page's line for this engine stays on finding 60, which ran two starts with the page's full set of tests.

## The setup

- **Engine.** [LazyLocalLLM/glm53-m5-ultra](https://github.com/LazyLocalLLM/glm53-m5-ultra), profile opt-v8b. Its `scripts/` and `engine/` folders were at commit `1ec8e92`. It is drowzeys' full GLM-5.3 port of TensorFold at `7446f691` with one patch, `engine/opt-v8b.patch`, built with Zig 0.17.0.
- **Serve.** The repository's own `scripts/serve.py`, with the context raised from its default of 32,768 to 196,608 so a 128K prompt fits. Nothing else changed from finding 60.
- **Weights.** [mlx-community/GLM-5.3-4bit](https://huggingface.co/mlx-community/GLM-5.3-4bit) at `81ad9b73`, with the inferencerlabs/GLM-5.3-MTP-MLX draft head at `f1187efe` merged by the port's own script.
- **One start,** 4K first, then 32K, then 128K.
- **Requests.** One user, streamed, reasoning effort low. Greedy, temperature 0, for greedy code. The model's own sampler for new code and mixed text. 5 timed runs a cell after a warm-up, 512-token replies. A random session line goes ahead of each timed prompt.
- **Times.** 13 Dec 2026, 22:41 to 23:44 SGT for the timed start, and 23:52 to 23:56 SGT for the memory start. No other model, download or disk copy ran beside them.
- **Runs.** Timed `c138480545ab`. Memory `a74e4d2eee5c`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number.

## Check it yourself

- `rows.csv` holds every speed request of the 2 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/74_glm53_own_engine_long_prompts` prints the median and range of each run.

## What I did not verify

- Whether the answers are right. I read none of them.
- oMLX on the same weights at these prompt sizes. The same-day pair in [finding 63](../63_glm53_own_engine_vs_omlx_085) stops at 4K.
- A second start at each size, and how much the throttling cost the long rows.
- Thinking switched fully off, which would make every reply answer text.
- Prompts past 128K and more than one user.

## Credit

The engine builds on [TensorFold](https://github.com/ashhart/TensorFold) by [@ashxhart](https://x.com/ashxhart) and on drowzeys' [full GLM-5.3 port](https://github.com/drowzeys/keys-Apple-M5U-TF-Full-GLM5.3-MLX-4bit). The draft head is by Inferencer Labs. The 4-bit weights are by bibproj for mlx-community. The full credits are in the engine's repository.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
