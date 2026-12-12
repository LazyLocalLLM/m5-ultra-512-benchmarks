# Finding 45. Qwen3.8 Flash Next on oMLX 0.8.4 against 0.8.3, no change I can call

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: [Finding 44](../44_inkling2_mini_omlx_084) showed oMLX 0.8.4 writing Inkling 2 Mini much faster than 0.8.3. Qwen3.8 Flash Next ran in that job too, and its two start pairs disagreed, so I left it out. This is the rerun, three starts a release with a rest before each. The two releases write this model at the same speed.

**oMLX 0.8.4 showed no speed change I can call against 0.8.3 on Qwen3.8 Flash Next, full weights. Greedy code at a 1K prompt, 49.4 tok/s on both. The model's own sampler on mixed text at 4K, 34.3 against 34.2. The middle pair ratio is 1.00 to 1.01 on all four tests. The greedy text changed. 44 of 100 short greedy replies match across the two releases, while each release matches itself across its three starts, 100 of 100. Mac Studio M5 Ultra 512 GB, one user, 28 Nov 2026 SGT.**

| Qwen3.8 Flash Next, full, MTP on, thinking off | 0.8.4 | 0.8.3 | Faster pairs | Middle ratio | Pair range |
|---|---|---|---|---|---|
| Greedy code, 1K prompt, 2,048 tokens | 49.4 | 49.4 | 28 of 45 | 1.01 | 0.94 to 1.15 |
| Greedy code, 4K prompt, 2,048 tokens | 49.6 | 48.4 | 28 of 45 | 1.01 | 0.89 to 1.15 |
| Model's own sampler, new code, 4K, 512 tokens | 45.7 | 44.5 | 28 of 45 | 1.01 | 0.82 to 1.10 |
| Model's own sampler, 4K mixed, 512 tokens | 34.3 | 34.2 | 22 of 45 | 1.00 | 0.86 to 1.15 |

- **Each figure** is the middle of 15 timed runs, a release's three starts pooled, in tok/s by my client's clock, on 28 Nov 2026 SGT.
- **A pair** is one prompt on one 0.8.4 start against the same prompt on one 0.8.3 start. Three starts a release give 45 pairs a test.
- **Level.** A middle ratio of 1.00 to 1.01 with pairs falling both ways is inside what two starts of one release differ by. I call a change only when the pairs agree and the gap is over about 5%.
- **`mlx-lm` multiple.** Not measured here. `mlx-lm` 0.32.2 was not run on this build in this job.

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Qwen3.8 Flash Next, full**

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.4 (non-greedy, code) | oMLX 0.8.4 (non-greedy, mixed text) | oMLX 0.8.3 (non-greedy, code) | oMLX 0.8.3 (non-greedy, mixed text) |
|---|---|---|---|---|
| **4K** (`4,096`) `n = 15` | Prefill: 3,202.7 tok/s<br>Decode: 45.7 tok/s | Prefill: 3,159.0 tok/s<br>Decode: 34.3 tok/s | Prefill: 3,097.2 tok/s<br>Decode: 44.5 tok/s | Prefill: 3,051.3 tok/s<br>Decode: 34.2 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.4 (greedy, code) | oMLX 0.8.3 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 15` | Prefill: 1,561.1 tok/s<br>Decode: 49.4 tok/s | Prefill: 1,455.2 tok/s<br>Decode: 49.4 tok/s |
| **4K** (`4,096`) `n = 15` | Prefill: 3,341.7 tok/s<br>Decode: 49.6 tok/s | Prefill: 3,240.9 tok/s<br>Decode: 48.4 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Start by start

ELI5: The first job gave two pairs that pointed in opposite ways. Here each start is listed, so you can see that no start stands apart.

| Test, middle of 5, tok/s | 0.8.3 a | 0.8.4 a | 0.8.4 b | 0.8.3 b | 0.8.3 c | 0.8.4 c |
|---|---|---|---|---|---|---|
| Greedy code, 1K, 2,048 tokens | 49.4 | 49.4 | 49.3 | 49.7 | 49.4 | 49.5 |
| Greedy code, 4K, 2,048 tokens | 48.9 | 49.1 | 49.6 | 48.0 | 48.5 | 49.3 |
| Own sampler, new code, 4K, 512 | 45.8 | 45.0 | 45.8 | 45.3 | 43.6 | 45.7 |
| Own sampler, 4K mixed, 512 | 35.8 | 34.3 | 34.5 | 33.3 | 34.2 | 34.3 |

- **Order.** Left to right is the order they ran, 18:28 to 20:08 SGT. Each start had a new server after a 3-minute rest with no server running.
- **The first job, 27 Nov 2026.** Its 0.8.4 starts wrote 46.1 then 32.2 on mixed text and its 0.8.3 starts 36.5 then 34.5, each start slower than the one before. In that job the four Qwen starts ran straight after twelve Inkling starts. I did not find the cause. Those rows are not in this folder.
- **Prompt reading.** At 4K, middles of 15, 0.8.4 read 3,341.7 tok/s on greedy code against 3,240.9 on 0.8.3, a ratio of 1.03. First token came at 1.33 s against 1.37 s.

## Did the text change

ELI5: 50 short questions, asked twice, greedy, 64-token replies, on each start. The check hashes the whole reply.

- **Within a release, 100 of 100 the same.** Across all three starts of 0.8.4, and across all three starts of 0.8.3.
- **Between releases, 44 of 100.** Every one of the nine cross pairs of starts gives 44.
- **Why, as I read it.** 0.8.4 runs on mlx 0.32.5 and 0.8.3 on mlx 0.32.4, and 0.8.4 brings new fused kernels. Either can change the order numbers are added in, which can flip a close greedy choice. I did not trace it.
- **I read none of the replies for quality.**

## The summary page

- **Qwen3.8 Flash Next on oMLX at its default draft depth moves to 0.8.4,** the latest start, run ff8a68057a08. Max 49.5 at 1K and 49.3 at 4K with 2,048-token replies, median 34.3, code 45.7.
- **Left on 0.8.3.** The fixed depth 4 lines and the counting-toy lines, not rerun.

## The setup

ELI5: The same weights, settings and harness as findings 26 and 44, with each release in its own folder.

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.4, released 26 Nov 2026 21:37 SGT, tag commit bc55984a, installed from the tagged source with its custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`). `omlx --version` prints 0.8.4. 0.8.3 stayed in its own folder and prints 0.8.3.
- **Libraries.** 0.8.4 ran on mlx 0.32.5. 0.8.3 ran on mlx 0.32.4.
- **Serve command,** the same for both releases, each on its own port and folder.

```bash
omlx serve --model-dir <models> --host 127.0.0.1 --port <port> --max-concurrent-requests 1 --headless --no-hf-cache --base-path <home>
```

- **Weights.** [Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) @ 812d96e1, the maker's BF16 files, verified against the pinned commit.
- **Model settings,** in oMLX's own `model_settings.json`. `mtp_enabled` true, `mtp_fixed_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false. `server.burst_decode_mode` at `balanced`, the default. The server log shows MTP draft lines on all six starts.
- **Thinking** switched off, `enable_thinking: false`. Every timed reply was answer text with no thinking tokens.
- **Requests.** One user, streamed, ctx 262144. Greedy, temperature 0, for greedy code. The model's own sampler, temperature 0.7, top-p 0.8 and top-k 20, for sampled code and mixed text. 5 timed runs a test after a warm-up.
- **Mac.** Mac Studio M5 Ultra 512 GB, macOS 27.2. Free memory read 96% before every start.

| Run id | Release | Start | Started, SGT, 28 Nov 2026 |
|---|---|---|---|
| `ede80eea38a3` | 0.8.3 | a | 18:28 |
| `29fbbeca4bd9` | 0.8.4 | a | 18:45 |
| `5b821f83d205` | 0.8.4 | b | 19:02 |
| `e3793196a03f` | 0.8.3 | b | 19:19 |
| `e4349f0bc699` | 0.8.3 | c | 19:36 |
| `ff8a68057a08` | 0.8.4 | c | 19:53 |

## How I measured

ELI5: Same Mac, same harness and same prompts as finding 26.

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 1K reads the same prompt on every release.

## Check it yourself

ELI5: Every timed request is in this folder. You can redo every median.

- `rows.csv` holds every request of the six runs, warm-ups marked. `runs.csv` holds each run's engine, weights and settings.
- From the top of the repository, `python3 tools/summarize.py findings/45_qwen38_flash_next_omlx_084` prints the median and range of each run.

## What I did not verify

- The release notes' figures for two requests at once. Every run here is one user.
- The fixed depth 4 setup on 0.8.4.
- Why the first job's starts drifted.
- Which change in 0.8.4 moves the greedy text.
- Whether any reply is a good answer.

## Credit

oMLX is by [@jundotkim](https://x.com/jundotkim). Qwen3.8 Flash Next is by Qwen. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
