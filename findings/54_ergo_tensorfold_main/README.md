# Finding 54. Amazon Ergo, 1.1 trillion parameters, runs on one M5 Ultra 512 GB

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, not a release.** This page ran TensorFold main at commit fabe4c2f. No TensorFold release served this model when I ran it. Main may have moved since, and the pack itself has since been replaced. To match these figures, build that exact commit.

ELI5: Ergo is a very large open model from Amazon. TensorFold packed it into 426.4 GiB, which just fits in this Mac's memory. The engine that runs it is TensorFold code that is not in a release yet. It loads and answers, slowly.

**Ergo-TFQ-Balanced writes about 5.9 tok/s and reads a prompt at about 28 tok/s on TensorFold's `engines/mlx_tf`, main at `fabe4c2f`, not in a release yet. A 4K prompt waits 168.0 s for its first word. Mac Studio M5 Ultra 512 GB, max fans, one user, no draft model, thinking off, 5 timed runs a cell, 4 Dec 2026.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Ergo, TFQ Balanced**

Replies of 512 tokens.

| Prompt | TensorFold mlx_tf (greedy, code) | TensorFold mlx_tf (non-greedy, code) | TensorFold mlx_tf (non-greedy, mixed text) |
|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 26.1 tok/s<br>Decode: 6.1 tok/s | not run | not run |
| **4K** (`4,096`) | Prefill: 28.4 tok/s<br>Decode: 6.0 tok/s<br>n = 5 | Prefill: 28.3 tok/s<br>Decode: 5.8 tok/s<br>n = 5 | Prefill: 26.2 tok/s<br>Decode: 5.8 tok/s<br>n = 10 |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## The speeds

ELI5: Two fresh starts of the same server. Start a ran every test. Start b repeated two. Each figure is the middle of 5 timed runs, with the lowest and highest beside it.

| Test | Start | Writing, tok/s | Reading, tok/s | First token, s |
|---|---|---|---|---|
| Sampler, mixed, 4K | a | 5.9 (5.8 to 5.9) | 28.4 (28.4 to 28.5) | 168.0 (159.7 to 179.0) |
| Sampler, mixed, 4K | b | 5.8 (5.8 to 5.8) | 23.1 (17.8 to 23.9) | 207.3 (196.6 to 285.8) |
| Sampler, new code, 4K | a | 5.8 (5.8 to 6.1) | 28.3 (23.2 to 28.4) | 177.2 (131.1 to 200.2) |
| Greedy code, 1K | a | 6.1 (6.0 to 6.3) | 28.4 (28.3 to 28.5) | 37.7 (32.9 to 71.9) |
| Greedy code, 1K | b | 6.2 (6.0 to 6.3) | 21.3 (16.2 to 23.9) | 50.9 (39.7 to 96.2) |
| Greedy code, 4K | a | 6.0 (5.9 to 6.2) | 28.4 (28.4 to 28.5) | 163.1 (130.6 to 198.0) |

- **Replies** were capped at 512 tokens. Code replies often stopped by themselves at 58 to 140 tokens. Short replies wrote a little faster per token, so 5.8 to 5.9 is the fair figure for a full one.
- **"4K" prompts** held 3,722 to 5,620 of Ergo's own tokens.
- **Start b read prompts slower.** Its log of the GPU shows pauses of about 5 to 6 seconds in the middle of a prompt, up to 18 in one request. Writing speed did not change. The pauses began at 12:26 SGT, about 5 minutes after this Mac's screen was switched on. I do not know if the screen caused them. Start a's last code test has one such request, the 23.2.

## What to know before trying it

ELI5: It works, with three rough edges.

- **The first requests of a start fail.** The engine stops waiting for the GPU after 30 s, and macOS took about 98 s to move the weights into GPU memory in the one start I measured. The first three requests of each timed start failed, then it answered. I sent a question until it answered before timing.
- **Indentation comes back as `▁` characters.** Code it writes does not run until they are turned back into spaces.
- **A streamed piece can hold half a character.** A strict client fails there. My own proxy did at first, so I threw away that first set of runs and ran all of it again. Every reply in this finding ended normally.

## The setup

ELI5: One engine from source, one model, and a small proxy that writes Ergo's chat format.

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) main at commit `fabe4c2fb5745b8f4bf55af8ba409126a10844ba`, folder `engines/mlx_tf`, built with Zig 0.17.0 and `zig build --release=fast`. TensorFold 1.3.8 does not serve this model.
- **Model.** [TensorFold/Ergo-TFQ-Balanced](https://huggingface.co/TensorFold/Ergo-TFQ-Balanced) at `b5769c4f`, 426.4 GiB, 3.0 bits on the routed experts.
- **Serve line.** `mlx_tf serve MODEL --name NAME --host 127.0.0.1 --port PORT --max-context 16384 --max-streams 1`
- **The proxy.** The server has no Ergo chat format, so `ergo_shim.py` in this folder writes the one in the model's own `chat_template.jinja`. It changes no sampling setting. It joins characters split over two pieces.
- **GPU memory limit.** `iogpu.wired_limit_mb` at 480000.
- **Sampler.** Temperature 1.0, top_p 0.99 for the sampler tests. Temperature 0 for greedy.
- **Fans** held at maximum. Under 1% of the samples in start a showed heat throttling, and none in start b.
- **Times.** 4 Dec 2026, 11:22 to 13:20 SGT. Runs `acc642d11f08` (a) and `aea79622da1f` (b).

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is prompt tokens over the time to the first token.

## Check it yourself

- `rows.csv` holds every request of both runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/54_ergo_tensorfold_main` prints the median and range of each run.

## What I did not verify

- Whether its answers are good. Beyond a few simple questions, I read none for quality.
- Prompts over about 5,600 tokens, more than one user, or thinking on.
- What caused the pauses in start b.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
