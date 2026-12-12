# Finding 52. Inkling 2 Mini on Rapid-MLX 1.1.3, 1.5 times as fast as 1.1.1

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Rapid-MLX 1.1.3 came out on 30 Nov 2026 at 07:29 SGT. Its notes say Inkling 2 Mini 4-bit decodes at 80 tok/s on an M5 Max, up from 56. I ran 1.1.3 and 1.1.1 back to back on the same 4-bit weights, two starts each, on the same prompts.

**Rapid-MLX 1.1.3 wrote Inkling 2 Mini 4-bit at 76.5 tok/s against 1.1.1's 51.2, on greedy code at a 1K prompt with 2,048-token replies. It was faster on 20 of 20 same-prompt pairs, middle ratio 1.48. Every test read the same way, 20 of 20 pairs and 1.44 to 1.50 times. The text changed. 10 of 100 short greedy replies match across releases, while each release matches itself across its two starts, 100 of 100.**

| Test, thinking off | 1.1.3 | 1.1.1 | Faster pairs | Middle ratio |
|---|---|---|---|---|
| Greedy code, 1K prompt, 2,048 tokens | 76.5 | 51.2 | 20 of 20 | 1.48 |
| Greedy code, 4K prompt, 2,048 tokens | 75.0 | 51.1 | 20 of 20 | 1.46 |
| Model's own sampler, new code, 4K, 512 tokens | 76.6 | 51.3 | 20 of 20 | 1.50 |
| Model's own sampler, 4K mixed, 512 tokens | 76.3 | 52.8 | 20 of 20 | 1.44 |

- **Each figure** is the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock, on 2 Dec 2026 SGT.
- **A pair** is one prompt on one 1.1.3 start against the same prompt on one 1.1.1 start. Two starts a release give 20 pairs a test. The 80 thinking-off pairs ran 1.24 to 1.61 times.
- **The two 1.1.3 starts differed.** Start a wrote 78.4 to 80.7 on the four tests. Start b wrote 69.7 to 74.7. Both 1.1.1 starts wrote 49.4 to 52.9. I did not find why start b was slower. Even its slowest pair was 1.24 times 1.1.1.
- **1.1.1 matched its own figures from 25 Nov.** Greedy code at 1K read 51.2 today against 52.0 in [finding 41](../41_inkling2_mini_rapidmlx_111), and mixed text 52.8 against 53.6.
- **Reply lengths match.** The middle reply had 1,021 thinking and 1,027 answer tokens on both releases at 2,048 tokens, and 254 and 258 at 512. So the ratio compares like with like.
- **No `mlx-lm` multiple.** `mlx-lm` 0.32.2 has no Inkling 2 model, as finding 21 notes.

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Inkling 2 Mini, 4-bit**

Replies of 512 tokens.

| Prompt (`n`) | Rapid-MLX 1.1.3, thinking off (non-greedy, code) | Rapid-MLX 1.1.3, thinking off (non-greedy, mixed text) | Rapid-MLX 1.1.3, thinking on (non-greedy, mixed text) | Rapid-MLX 1.1.1, thinking off (non-greedy, code) | Rapid-MLX 1.1.1, thinking off (non-greedy, mixed text) | Rapid-MLX 1.1.1, thinking on (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 3,424.4 tok/s<br>Decode: 76.6 tok/s | Prefill: 3,347.8 tok/s<br>Decode: 76.3 tok/s | Prefill: 3,345.8 tok/s<br>Decode: 77.8 tok/s | Prefill: 3,311.2 tok/s<br>Decode: 51.3 tok/s | Prefill: 3,283.1 tok/s<br>Decode: 52.8 tok/s | Prefill: 3,264.5 tok/s<br>Decode: 52.4 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | Rapid-MLX 1.1.3, thinking off (greedy, code) | Rapid-MLX 1.1.1, thinking off (greedy, code) |
|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 2,604.3 tok/s<br>Decode: 76.5 tok/s | Prefill: 2,402.1 tok/s<br>Decode: 51.2 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 3,438.7 tok/s<br>Decode: 75.0 tok/s | Prefill: 3,343.0 tok/s<br>Decode: 51.1 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Chart

ELI5: Both releases with thinking off. Each bar is the middle of the 10 runs of a release's two starts.

![Bar chart of Inkling 2 Mini 4-bit writing speed on Rapid-MLX 1.1.1 and 1.1.3. Greedy code 51.2 and 76.5 tok/s. Sampled code 51.3 and 76.6. Sampled mixed 52.8 and 76.3.](chart_write.png)

## The notes' claim

ELI5: The notes measure decode with the model's own sampling and thinking on. I ran four more starts that way, in the same order, with no thinking field in the request.

| Test, thinking on | 1.1.3 | 1.1.1 | Faster pairs | Middle ratio |
|---|---|---|---|---|
| Model's own sampler, 4K mixed, 512 tokens | 77.8 | 52.4 | 20 of 20 | 1.48 |

- **The notes claim 1.43 times.** Their M5 Max figures are 80 and 56, and 80 / 56 = 1.43. They used 400-token replies. I used 512.
- **This Mac gave 1.48 times.** The 20 pairs ran 1.36 to 1.55 times.
- **The notes warn about temperature 0.** They say greedy decoding often loops inside reasoning. None of the greedy timed replies here stopped early. Each ran to its 2,048-token limit on both releases. I did not read them for loops.

## Did the text change

ELI5: 50 short questions, asked twice, greedy, 64-token replies, on each start. The check hashes the reasoning and the answer together.

- **Within a release, 100 of 100 the same.** Between the two starts of 1.1.3, and between the two starts of 1.1.1.
- **Between releases, 10 of 100 the same.** 5 of the 50 questions gave the same reply on both releases, on both passes.
- **The prompt did not change.** Both releases counted the same prompt tokens on all 100 replies.
- **The notes expect this.** They give 98.75% top-token agreement with the previous release. A small change per token adds up over a 64-token reply.
- **Thinking on and off gave the same replies.** On each release the 100 replies with `reasoning_effort: "none"` equal the 100 with no field, 100 of 100, as in finding 41.
- **I read none of the replies for quality.**

## Prompt reading

ELI5: How long the first token took, a sign of how fast each release reads the prompt.

- **First token, 4K mixed, thinking off.** 1.53 s on 1.1.3 against 1.56 s on 1.1.1, middles of 10.
- **First token, 1K greedy code.** 0.45 s against 0.47 s.
- **Reading speed** by the client's clock was 1.02 to 1.08 times 1.1.1's. I call it level.

## The MLX library changed too

ELI5: Rapid-MLX runs on Apple's MLX library. The 1.1.3 install brought a newer MLX, so two things changed at once.

- **1.1.3 runs on mlx 0.32.5. 1.1.1 runs on mlx 0.32.4.** Both use mlx-lm 0.31.3. Each was installed from its own release's wheel with its own requirements.
- **On `mlx-lm`, that MLX change left writing level.** [Finding 49](../49_mlxlm_on_mlx_0325) measured a middle ratio of 1.00 on six writing tests, with reading 1.15 to 1.18 times faster.
- **So the writing gain here most likely comes from Rapid-MLX 1.1.3 itself.** I did not split it. A 1.1.3 install pinned back to mlx 0.32.4 would.

## The summary page

- **Inkling 2 Mini 4-bit on Rapid-MLX moves to 1.1.3,** start b with thinking off, run 4e5b605b8c73, the latest start, as in findings 39 and 41. Max 70.8 at 1K and 69.7 at 4K with 2,048-token replies, median 70.6. Start b is the slower of the two 1.1.3 starts. The four 1.1.1 lines are marked older release.
- **Code column.** The same run, the model's own sampler on new code at 4K with 512-token replies, 74.7.
- **Peak memory** for this row was measured on 1.1.1 in [finding 51](../51_peak_memory), 21.4 GiB. I have not measured it on 1.1.3.

## The setup

ELI5: The same weights, serve line and harness as finding 41, with 1.1.3 in its own folder.

- **Engine.** [Rapid-MLX](https://github.com/raullenchai/Rapid-MLX) 1.1.3, the newest release on PyPI, uploaded 30 Nov 2026 07:30 SGT, tag v1.1.3 at commit 5b02a2fc. Installed from the PyPI wheel after checking its SHA-256 against PyPI's (7c701074), with `uv tool install --python 3.12` into its own folder. 1.1.1 stayed in its own folder. 1.1.2 was not run.
- **Serve.** `rapid-mlx serve inkling-2-mini-4bit --host 127.0.0.1 --port <port> --disable-model-downloads`, the catalog name, with `HF_HUB_OFFLINE=1`, telemetry and the version check off. The log reads the Inkling reasoning parser on both releases. No drafts.
- **Weights.** [mlx-community/Inkling-2-Mini-4bit](https://huggingface.co/mlx-community/Inkling-2-Mini-4bit), the files of findings 23 and 41. Rapid-MLX 1.1.3's own cache check accepted them.
- **Requests.** One user, streamed, ctx 131072. Greedy, temperature 0, for greedy code. The model's own sampler, temperature 1.0 and top-p 1.0, for sampled code and mixed text. Thinking off sends `reasoning_effort: "none"`. 5 timed runs a test after a warm-up.
- **One job, 2 Dec 2026 SGT, 04:22 to 05:18.** Thinking off in the order 1.1.3, 1.1.1, 1.1.1, 1.1.3, then thinking on in the same order, with a new server for every start.
- **Mac.** Mac Studio M5 Ultra 512 GB, macOS 27.2.

## How I measured

ELI5: Same Mac, same harness and same prompts as finding 41.

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock. Thinking counts, so a reply that is all thinking has a speed.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 1K reads the same prompt on every release.

## Check it yourself

ELI5: Every timed request is in this folder. You can redo every median.

- `rows.csv` holds every request of the eight runs, warm-ups marked. `runs.csv` holds each run's engine, weights and settings.
- From the top of the repository, `python3 tools/summarize.py findings/52_inkling2_mini_rapidmlx_113` prints the median and range of each run.

## What I did not verify

- Why the second 1.1.3 start wrote about 10 tok/s slower than the first.
- How much of the gain comes from mlx 0.32.5 rather than Rapid-MLX 1.1.3.
- `enable_thinking: false`, the notes' own switch for thinking off.
- Whether any reply is a good answer, or loops.
- Peak memory on 1.1.3.

## Credit

Rapid-MLX is by [@rapidmlx](https://x.com/rapidmlx). Inkling 2 Mini is by Thinking Machines. The 4-bit weights are by [mlx-community](https://huggingface.co/mlx-community). If I have set Rapid-MLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
