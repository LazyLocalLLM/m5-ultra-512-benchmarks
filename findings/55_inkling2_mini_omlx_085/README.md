# Finding 55. Inkling 2 Mini on oMLX 0.8.5 against 0.8.4, same writing speed, prompt read 2 to 6% faster, same text

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: oMLX 0.8.5 came out on 4 Dec 2026 at 10:23 SGT. I ran it against 0.8.4 on the same evening, on the same weights and the same prompts, two starts each, for the three Inkling 2 Mini setups on the summary page. It writes at the same speed, it reads the prompt a little faster, and its short greedy answers are the same words.

**oMLX 0.8.5 wrote Inkling 2 Mini at the same speed as 0.8.4. 119 of 240 same-prompt pairs were faster, and the middle ratio of the twelve tests sat between 0.97 and 1.04. It read the prompt 2 to 6% faster, 221 of 240 pairs. All 100 short greedy replies match 0.8.4 on each of the three setups. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, 4 Dec 2026.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Inkling 2 Mini, oQ3e**

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) | oMLX 0.8.4 (non-greedy, code) | oMLX 0.8.4 (non-greedy, mixed text) |
|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 4,799.8 tok/s<br>Decode: 129.9 tok/s | Prefill: 4,707.2 tok/s<br>Decode: 125.3 tok/s | Prefill: 4,706.8 tok/s<br>Decode: 132.6 tok/s | Prefill: 4,607.1 tok/s<br>Decode: 124.4 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.4 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 3,155.4 tok/s<br>Decode: 168.1 tok/s | Prefill: 3,144.2 tok/s<br>Decode: 162.3 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 4,803.3 tok/s<br>Decode: 152.2 tok/s | Prefill: 4,897.3 tok/s<br>Decode: 156.4 tok/s |

**Inkling 2 Mini, oQ4e**

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.5, default thinking effort (non-greedy, code) | oMLX 0.8.5, default thinking effort (non-greedy, mixed text) | oMLX 0.8.5, thinking switched off (non-greedy, code) | oMLX 0.8.5, thinking switched off (non-greedy, mixed text) | oMLX 0.8.4, thinking server (non-greedy, code) | oMLX 0.8.4, thinking server (non-greedy, mixed text) | oMLX 0.8.4, thinking off (non-greedy, code) | oMLX 0.8.4, thinking off (non-greedy, mixed text) |
|---|---|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 5,114.1 tok/s<br>Decode: 132.8 tok/s | Prefill: 5,020.1 tok/s<br>Decode: 118.6 tok/s | Prefill: 5,055.3 tok/s<br>Decode: 123.5 tok/s | Prefill: 5,012.7 tok/s<br>Decode: 115.3 tok/s | Prefill: 4,884.2 tok/s<br>Decode: 134.6 tok/s | Prefill: 4,858.3 tok/s<br>Decode: 117.2 tok/s | Prefill: 4,870.8 tok/s<br>Decode: 125.1 tok/s | Prefill: 4,836.6 tok/s<br>Decode: 114.6 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.5, default thinking effort (greedy, code) | oMLX 0.8.5, thinking switched off (greedy, code) | oMLX 0.8.4, thinking server (greedy, code) | oMLX 0.8.4, thinking off (greedy, code) |
|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 3,269.7 tok/s<br>Decode: 161.3 tok/s | Prefill: 3,267.8 tok/s<br>Decode: 156.4 tok/s | Prefill: 3,178.5 tok/s<br>Decode: 150.6 tok/s | Prefill: 3,157.5 tok/s<br>Decode: 158.3 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 5,302.5 tok/s<br>Decode: 147.9 tok/s | Prefill: 5,321.7 tok/s<br>Decode: 142.5 tok/s | Prefill: 5,105.4 tok/s<br>Decode: 145.7 tok/s | Prefill: 4,916.8 tok/s<br>Decode: 145.4 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Writing speed

ELI5: A pair is one prompt on one 0.8.5 start against the same prompt on one 0.8.4 start. Two starts a release give 20 pairs a test. The two spread columns show how far two starts of the same release differ, the yardstick for a change.

### oQ4e, no thinking field

| Test | 0.8.5 | 0.8.4 | Faster pairs | Middle ratio | Spread within 0.8.5 | Spread within 0.8.4 |
|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 118.6 | 117.2 | 13 of 20 | 1.02 | 1.10 | 0.94 |
| Greedy code, 1K, 2,048 | 161.3 | 150.6 | 15 of 20 | 1.04 | 0.99 | 0.99 |
| Greedy code, 4K, 2,048 | 147.9 | 145.7 | 10 of 20 | 1.00 | 0.96 | 0.96 |
| Sampler, new code, 4K, 512 | 132.8 | 134.6 | 8 of 20 | 0.97 | 1.08 | 1.04 |

### oQ4e, thinking off

| Test | 0.8.5 | 0.8.4 | Faster pairs | Middle ratio | Spread within 0.8.5 | Spread within 0.8.4 |
|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 115.3 | 114.6 | 8 of 20 | 0.98 | 1.02 | 1.00 |
| Greedy code, 1K, 2,048 | 156.4 | 158.3 | 8 of 20 | 0.99 | 1.03 | 1.06 |
| Greedy code, 4K, 2,048 | 142.5 | 145.4 | 10 of 20 | 1.00 | 1.03 | 0.99 |
| Sampler, new code, 4K, 512 | 123.5 | 125.1 | 8 of 20 | 0.99 | 1.02 | 1.07 |

### oQ3e, thinking off

| Test | 0.8.5 | 0.8.4 | Faster pairs | Middle ratio | Spread within 0.8.5 | Spread within 0.8.4 |
|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 125.3 | 124.4 | 13 of 20 | 1.02 | 1.02 | 1.01 |
| Greedy code, 1K, 2,048 | 168.1 | 162.3 | 8 of 20 | 1.00 | 1.03 | 1.03 |
| Greedy code, 4K, 2,048 | 152.2 | 156.4 | 11 of 20 | 1.01 | 0.96 | 1.02 |
| Sampler, new code, 4K, 512 | 129.9 | 132.6 | 7 of 20 | 1.00 | 0.95 | 0.96 |

- **0.8.5 and 0.8.4** are the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock.
- **Middle ratio** is the middle of the 20 pair ratios, 0.8.5 over 0.8.4. **Spread within** is the middle ratio of a release's second start over its first, the same prompts.
- **Level.** The middle of all 240 pair ratios is 1.00. Two starts of one release differ by 0.94 to 1.10, which is wider than any gap between the releases.
- **Every reply is mostly reasoning text,** with no thinking field and with thinking switched off. Thinking counts in the speed.
- **No `mlx-lm` multiple.** `mlx-lm` 0.32.2 has no Inkling 2 model, as finding 21 notes.

## Reading the prompt

ELI5: Reading speed is the prompt's tokens over the wait for the first token.

| Setup | Test | Reading, 0.8.5 | Reading, 0.8.4 | Faster pairs | Middle ratio | First token, 0.8.5 | First token, 0.8.4 |
|---|---|---|---|---|---|---|---|
| oQ4e, no thinking field | Sampler, mixed, 4K | 5,020.1 | 4,858.3 | 20 of 20 | 1.04 | 1.02 | 1.06 |
| oQ4e, no thinking field | Greedy code, 1K | 3,269.7 | 3,178.5 | 16 of 20 | 1.04 | 0.35 | 0.36 |
| oQ4e, no thinking field | Greedy code, 4K | 5,302.5 | 5,105.4 | 18 of 20 | 1.03 | 1.06 | 1.09 |
| oQ4e, no thinking field | Sampler, new code, 4K | 5,114.1 | 4,884.2 | 20 of 20 | 1.04 | 1.06 | 1.10 |
| oQ4e, thinking off | Sampler, mixed, 4K | 5,012.7 | 4,836.6 | 20 of 20 | 1.04 | 1.02 | 1.06 |
| oQ4e, thinking off | Greedy code, 1K | 3,267.8 | 3,157.5 | 17 of 20 | 1.04 | 0.35 | 0.36 |
| oQ4e, thinking off | Greedy code, 4K | 5,321.7 | 4,916.8 | 20 of 20 | 1.06 | 1.06 | 1.11 |
| oQ4e, thinking off | Sampler, new code, 4K | 5,055.3 | 4,870.8 | 20 of 20 | 1.04 | 1.06 | 1.10 |
| oQ3e, thinking off | Sampler, mixed, 4K | 4,707.2 | 4,607.1 | 20 of 20 | 1.03 | 1.08 | 1.12 |
| oQ3e, thinking off | Greedy code, 1K | 3,155.4 | 3,144.2 | 17 of 20 | 1.02 | 0.36 | 0.37 |
| oQ3e, thinking off | Greedy code, 4K | 4,803.3 | 4,897.3 | 15 of 20 | 1.02 | 1.12 | 1.14 |
| oQ3e, thinking off | Sampler, new code, 4K | 4,799.8 | 4,706.8 | 18 of 20 | 1.02 | 1.13 | 1.15 |

- **Reading** is in tok/s and **first token** in seconds, each the middle of 10 timed runs by my client's clock.
- **Small and steady.** The twelve middle ratios read 1.02 to 1.06. Two starts of one release differ by 0.98 to 1.02 on the same prompts. On oQ3e the gap is 2 to 3%, about the size of that spread, so I call it a lean there and a small gain on oQ4e.
- **The wait is 0.01 to 0.06 s shorter.** You would not feel it at these prompt sizes.
- **One odd row.** On oQ3e, greedy code at 4K, the pooled middle is lower on 0.8.5 while 15 of 20 pairs are faster. The prompts differ in length from run to run, so the pairs decide.

## Did the text change

ELI5: 50 short questions, asked twice, greedy, 64-token replies, on each start. The check hashes the reasoning and the answer together.

- **No, 100 of 100 the same across the releases,** on every pairing of starts, for all three setups. Within a release it is also 100 of 100.

## The summary page

ELI5: The three setups I reran move to 0.8.5. A setup I did not rerun keeps its older line.

- **Moved to 0.8.5,** from the latest start of each setup. oQ4e with no thinking field, run `05d34324be38`. oQ4e with thinking off, run `f8844d1d2069`. oQ3e with thinking off, run `fa6130e191c4`.
- **Left as they were, not rerun.** The oQ4e lines with drafts off, and Inkling 2 Small.
- **The fans changed too.** The 0.8.4 lines of 27 Nov ran on stock fans and these ran on max fans. So a new summary figure beside an old one is not a release comparison. The pairs above are, since both releases ran on max fans.

## The setup

ELI5: The same weights, settings and harness as finding 44, with 0.8.5 in its own folder.

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.5, published on GitHub 4 Dec 2026 10:23 SGT, not a pre-release, tag commit `318f6c65`. Installed from the tagged source with its custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`). The source tarball's SHA-256 equals the one in the project's Homebrew formula. All five kernel families report available. 0.8.4 stayed in its own folder, tag commit `bc55984a`.
- **Libraries.** Both releases ran on mlx 0.32.5, mlx-vlm 0.8.1 and mlx-lm at commit 0d4d3d04. 0.8.5 requires transformers 5.25 and ran on 5.25.1. 0.8.4 ran on 5.20.2.
- **Serve command,** the same for both releases, each on its own port and folder.

```bash
omlx serve --model-dir <models> --host 127.0.0.1 --port <port> --max-concurrent-requests 1 --headless --no-hf-cache --base-path <home>
```

- **Weights,** each verified against its pinned commit.
  - [mlx-community/Inkling-2-Mini-oQ4e-mtp](https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp) @ 3eea0427.
  - [mlx-community/Inkling-2-Mini-oQ3e-mtp](https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp) @ 5552e32e.
- **Model settings**, in oMLX's own `model_settings.json`. `mtp_enabled` true, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `mtp_fixed_depth` unset. Burst decode at `balanced`, the default.
- **Requests.** One user, streamed, ctx 131072. Greedy, temperature 0, for greedy code. The model's own sampler, temperature 1.0 and top-p 1.0, for sampled code and mixed text. 5 timed runs a test after a warm-up.
- **Fans** held at maximum from the first start to the last. A sensor log read no throttling in any start.
- **Order.** 0.8.5, 0.8.4, 0.8.4, 0.8.5 for each setup, a new server for every start, 4 Dec 2026, 19:21 to 20:57 SGT.
- **Beside the runs.** The Mac's screen was on, which used 16 to 18% of the GPU when I checked before the first start. A model download ran until 19:42 SGT, beside the first three starts. Both releases had a start in that window.
- **Mac.** Mac Studio M5 Ultra 512 GB, 80-core GPU, macOS 27.2.1.

| Run id | Release | Setup | Started, SGT |
|---|---|---|---|
| `906b3f685a94` | 0.8.5 | oQ4e, no thinking field, start a | 19:21 |
| `d4359237b87e` | 0.8.4 | oQ4e, no thinking field, start a | 19:29 |
| `f801429a3a49` | 0.8.4 | oQ4e, no thinking field, start b | 19:37 |
| `05d34324be38` | 0.8.5 | oQ4e, no thinking field, start b | 19:45 |
| `e3bfa2c9a002` | 0.8.5 | oQ4e, thinking off, start a | 19:53 |
| `b3889081847d` | 0.8.4 | oQ4e, thinking off, start a | 20:01 |
| `f89f86b80752` | 0.8.4 | oQ4e, thinking off, start b | 20:10 |
| `f8844d1d2069` | 0.8.5 | oQ4e, thinking off, start b | 20:21 |
| `bd53ca52f7a5` | 0.8.5 | oQ3e, thinking off, start a | 20:29 |
| `dc60d9cd2922` | 0.8.4 | oQ3e, thinking off, start a | 20:37 |
| `0e194193417c` | 0.8.4 | oQ3e, thinking off, start b | 20:44 |
| `fa6130e191c4` | 0.8.5 | oQ3e, thinking off, start b | 20:52 |

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same text on both releases, after a random session line that stops any cache from helping.

## Check it yourself

- `rows.csv` holds every timed request of the twelve runs, warm-ups marked. `runs.csv` holds each run's engine, weights and settings. The short check replies are not in the files.
- From the top of the repository, `python3 tools/summarize.py findings/55_inkling2_mini_omlx_085` prints the median and range of each run.

## What I did not verify

- The other speed claims in the release notes. They cover Qwen3.6, Qwen3.8, DeepSeek V4.1, GLM-5.3 Flash and Hy4, and for Inkling 2 long prompts and several requests at once. My runs are one user at 1K and 4K.
- Inkling 2's new 8-bit KV cache, and its lower memory on long prompts.
- Whether any reply is a good answer. I read none of them for quality.

## Credit

oMLX is by [@jundotkim](https://x.com/jundotkim). Inkling 2 Mini is by Thinking Machines. The oQ weights are by [mlx-community](https://huggingface.co/mlx-community). If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
