# Finding 58. Qwen4-35B-A3B on Magnitude 0.3.24, 81.9 tok/s on mixed text and up to 162.2 on code

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Magnitude is an inference engine with its own model packs. Release 0.3.24 says its Metal path got faster on Apple Silicon. I timed its own Qwen4-35B-A3B pack on one Mac for one user. I could not start it the documented way, so read the label below before the numbers.

**Qwen4-35B-A3B NVFP4 wrote 81.9 tok/s with its own sampler on mixed text at a 4K prompt, and 162.2 tok/s on greedy code at a 1K prompt with 2,048-token replies. It read a 64K prompt in 28.12 s. Magnitude cli 0.3.24, its inference program started directly, not through `magnitude serve`. Mac Studio M5 Ultra 512 GB, max fans, thinking off, 5 timed runs a cell, 10 Dec 2026.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Qwen4 35B-A3B, NVFP4 GGUF**

Replies of 128 tokens.

| Prompt (`n`) | Magnitude 0.3.24, thinking switched off (non-greedy, mixed text) |
|---|---|
| **16K** (`16,384`) `n = 10` | Prefill: 4,160.6 tok/s<br>Decode: 80.6 tok/s |
| **32K** (`32,768`) `n = 10` | Prefill: 3,248.4 tok/s<br>Decode: 78.9 tok/s |
| **64K** (`65,536`) `n = 10` | Prefill: 2,468.2 tok/s<br>Decode: 76.3 tok/s |

Replies of 512 tokens.

| Prompt | Magnitude 0.3.24, thinking switched off (greedy, code) | Magnitude 0.3.24, thinking switched off (non-greedy, code) | Magnitude 0.3.24, thinking switched off (non-greedy, mixed text) | Magnitude 0.3.24, thinking on (non-greedy, code) | Magnitude 0.3.24, thinking on (non-greedy, mixed text) |
|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 4,174.8 tok/s<br>Decode: 144.8 tok/s | not run | not run | not run | not run |
| **4K** (`4,096`) | Prefill: 4,782.5 tok/s<br>Decode: 130.1 tok/s<br>n = 10 | Prefill: 5,115.8 tok/s<br>Decode: 111.4 tok/s<br>n = 10 | Prefill: 4,590.7 tok/s<br>Decode: 81.9 tok/s<br>n = 10 | Prefill: 4,783.0 tok/s<br>Decode: 81.1 tok/s<br>n = 5 | Prefill: 4,655.1 tok/s<br>Decode: 80.8 tok/s<br>n = 5 |

Replies of up to 2,048 tokens.

| Prompt (`n`) | Magnitude 0.3.24, thinking switched off (greedy, code) |
|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 4,475.4 tok/s<br>Decode: 162.2 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 5,134.5 tok/s<br>Decode: 135.8 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Read this first, the launch path is mine

ELI5: I run every engine in a box with no internet. Magnitude's normal start command does not run in that box. The program underneath it does, so I started that one myself.

- **`magnitude serve` did not start in my sandbox.** It runs `/bin/ps`, and macOS refuses that program inside a `sandbox-exec` profile. Version 0.3.24, 10 Dec 2026.
- **So I started the release's own `magnitude-inference serve`** with the arguments the CLI passes to it, less the port, the stdin flag and the auth token.
- **This is not the author's documented setup.** If the CLI sets something I missed, these figures are low for that reason. Tell me and I will rerun.
- **Everything else is the release as shipped.** Both archives match GitHub's SHA-256 digests. The pack is the commit Magnitude's own catalog pins.

## One user

ELI5: Two fresh starts of the same server, same prompts. Each figure is the middle of all 10 timed runs, with the lowest and highest beside it. Magnitude attached its DFlash2 draft model by itself.

| Test | Writing, tok/s | Start a | Start b | Reading, tok/s | First token, s | Draft tokens accepted |
|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 81.9 (79.3 to 87.3) | 81.7 | 82.1 | 4,590.7 | 0.94 | 15% |
| Sampler, new code, 4K, 512 | 111.4 (96.3 to 148.9) | 108.5 | 114.3 | 5,115.8 | 0.88 | 64% |
| Greedy code, 1K, 512 | 144.8 (116.2 to 166.5) | 145.8 | 123.8 | 4,174.8 | 0.23 | 67% |
| Greedy code, 4K, 512 | 130.1 (88.1 to 167.5) | 142.6 | 128.3 | 4,782.5 | 0.94 | 71% |
| Greedy code, 1K, 2,048 | 162.2 (127.0 to 183.4) | 163.7 | 160.6 | 4,475.4 | 0.21 | 79% |
| Greedy code, 4K, 2,048 | 135.8 (110.7 to 154.0) | 134.1 | 137.5 | 5,134.5 | 0.87 | 73% |

- **The last number in a test's name** is the longest reply allowed, in tokens.
- **Draft tokens accepted** is the engine's own count, `draft_n_accepted` over `predicted_n` in its reply timings, summed over the 10 runs. For mixed text, 778 / 5,120 = 15%.
- **Speed follows the drafter.** Mixed text with the sampler took few drafts and wrote near 82 tok/s. Greedy code took most of its tokens from drafts and wrote up to 162.2 tok/s.
- **Thinking on,** one start, replies of 512 tokens that were all reasoning. 80.8 tok/s on mixed text (79.3 to 125.0) and 81.1 on new code (80.8 to 82.1), 4K prompts, the model's own sampler for thinking.
- **No `mlx-lm` multiple.** This pack is a GGUF that `mlx-lm` does not read, and I did not run this model on `mlx-lm`.
- **Other Qwen4 lines on the summary page use different weights.** Compare them with that in mind.
- **The summary page shows start b alone,** by its rule of one run a setup, the last one.

## Longer prompts

ELI5: How long you wait for the first word when you paste in a lot of text. The replies here are only 128 tokens long.

| Prompt | Reading, tok/s | First token, s | Writing, tok/s |
|---|---|---|---|
| 16K | 4,160.6 | 4.11 (3.94 to 4.48) | 80.6 (75.5 to 81.1) |
| 32K | 3,248.4 | 10.11 (9.52 to 11.32) | 78.9 (76.8 to 81.1) |
| 64K | 2,468.2 | 28.12 (26.26 to 29.31) | 76.3 (74.9 to 86.2) |

- **No request reused a cached prompt.** The engine reported 0 cached tokens on every row.
- **Reading slowed as the prompt grew,** from 4,160.6 tok/s at 16K to 2,468.2 at 64K.

## The setup

ELI5: Two archives from Magnitude's release page, one model pack, and a config file that points the engine at the pack.

- **Engine.** [Magnitude](https://github.com/magnitudedev/magnitude) cli 0.3.24, release commit `bad24739`, published 10 Dec 2026. The inference program reports native build `0.1.0+src.d506764c`.
- **Weights.** [magnitudedev/Qwen4-35B-A3B-GGUF](https://huggingface.co/magnitudedev/Qwen4-35B-A3B-GGUF) @ 6205f4e2, the NVFP4 pack in two shards, 40.9 GiB, with `Qwen4-35B-A3B-DFlash2-BF16.gguf` as the draft model and `mmproj-BF16.gguf`. 42.5 GiB in all.
- **The engine found the pack by itself,** in a Hugging Face cache layout, by repository, commit and SHA-256. It listed one model with a context of 1,048,576 tokens. I did not set a context.
- **Serve command.** The no-internet profile is my own.

```bash
sandbox-exec -p '<no outbound network>' magnitude-inference serve --bind 127.0.0.1:<port> --instance-id m5-bench --installation <icn-base>/installation.json --model-store <root>/model-store --cache-root <root>/cache --local-models-config <root>/local-models.json
```

- **Thinking switch.** `chat_template_kwargs.enable_thinking`, sent once. I checked it before timing. Off gave no reasoning text, and on gave reasoning text. The engine also has its own `reasoning` controls, which I did not use.
- **Samplers, from Qwen's card.** Thinking off, temperature 0.7, top-p 0.8, top-k 20, presence penalty 1.5. Thinking on, temperature 1.0, top-p 0.95, top-k 20. Greedy is temperature 0.
- **Load outside the timed rows.** Each start answered two short questions first. The kernels the engine tunes for this Mac were formed in an earlier untimed start.
- **Fans** held at maximum. A sensor log read no throttling in any start.
- **Mac.** Mac Studio M5 Ultra 512 GB, 80-core GPU, macOS 27.2.1.

| Run id | Start | What it ran | Started, 10 Dec, SGT |
|---|---|---|---|
| `4b79ca375ef4` | a | one user, thinking off | 14:45 |
| `143e70744507` | b | the same again | 15:00 |
| `03d47562c3ab` | c | thinking on | 15:12 |

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is prompt tokens over the time to the first token.
- **Same prompts.** Each test reads the same text on every start, after a random session line that stops any cache from helping.

## Check it yourself

- `rows.csv` holds every timed request of the three runs, warm-ups marked, with the engine's own timings and draft counts in the `extra` column. `runs.csv` holds each run's engine, weights and settings.
- From the top of the repository, `python3 tools/summarize.py findings/58_qwen4_35b_a3b_magnitude_0324` prints the median and range of each run.

## What I did not verify

- The release note's figures. It says up to 70% faster on an M1 Ultra and 1.26 times llama.cpp on this model. I have no older Magnitude run and no llama.cpp build of this model to compare.
- Whether `magnitude serve` would give other figures outside a sandbox.
- Whether its answers are good. 251 short greedy answers came back, and the two I read were right.
- Peak memory, several users at once, prompts over about 70K tokens, pictures or video.

## Credit

Magnitude is by [magnitudedev](https://github.com/magnitudedev/magnitude). Qwen4 is by Qwen. If I have set Magnitude up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
