# Finding 46. mlx-serve 26.11.4, faster on Inkling 2 Mini and DeepSeek V4.1 Flash

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: mlx-serve 26.11.4 came out on 27 Nov 2026 at 08:44 SGT. Its notes say Inkling 2 and DeepSeek V4.1 decode faster on M5 Macs. I ran it back to back with the release before it, on the same weights and the same prompts, two starts each. For Inkling 2 Mini the release before is the pre-release of [finding 20](../20_inkling2_mini_mlxserve_pre). For DeepSeek it is 26.11.3, as in [finding 8](../08_dsv41_mlxserve_26113).

**mlx-serve 26.11.4 wrote Inkling 2 Mini 8-bit at 200.9 tok/s against the pre-release's 151.6, on greedy code at a 1K prompt with 2,048-token replies. It was faster on 20 of 20 same-prompt pairs, middle ratio 1.32. With drafts on, all 80 pairs were faster, middle ratios 1.18 to 1.40. With drafts off, all 80 pairs were faster, middle ratios 1.05 to 1.07. DeepSeek V4.1 Flash 1017 wrote 101.6 tok/s against 26.11.3's 90.8 on the same test, and was faster on 165 of 180 pairs across nine tests on two setups, middle ratios 1.07 to 1.15. DeepSeek's greedy text changed. 65 of 250 short greedy answers match across the two releases. Mac Studio M5 Ultra 512 GB, one user, 28 Nov 2026 SGT.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**DeepSeek V4.1 Flash 1017, Lossless**

Replies of 512 tokens.

| Prompt (`n`) | mlx-serve 26.11.4, defaults with --no-decode-attn-quant (greedy, code) | mlx-serve 26.11.4, defaults with --no-decode-attn-quant (non-greedy, code) | mlx-serve 26.11.4, defaults with --no-decode-attn-quant (non-greedy, mixed text) | mlx-serve 26.11.4, defaults (non-greedy, mixed text) | mlx-serve 26.11.3, no-decode-attn-quant (greedy, code) | mlx-serve 26.11.3, no-decode-attn-quant (non-greedy, code) | mlx-serve 26.11.3, no-decode-attn-quant (non-greedy, mixed text) | mlx-serve 26.11.3, other flags at defaults (non-greedy, mixed text) |
|---|---|---|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,822.3 tok/s<br>Decode: 101.2 tok/s | not run | not run | not run | Prefill: 1,940.7 tok/s<br>Decode: 87.1 tok/s | not run | not run | not run |
| **4K** (`4,096`) `n = 10` | Prefill: 3,265.3 tok/s<br>Decode: 99.1 tok/s | Prefill: 2,738.4 tok/s<br>Decode: 79.1 tok/s | Prefill: 3,255.1 tok/s<br>Decode: 69.0 tok/s | Prefill: 3,316.8 tok/s<br>Decode: 64.1 tok/s | Prefill: 3,242.9 tok/s<br>Decode: 87.3 tok/s | Prefill: 2,635.2 tok/s<br>Decode: 76.0 tok/s | Prefill: 3,332.6 tok/s<br>Decode: 61.8 tok/s | Prefill: 3,335.2 tok/s<br>Decode: 58.0 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | mlx-serve 26.11.4, defaults with --no-decode-attn-quant (greedy, code) | mlx-serve 26.11.4, defaults (greedy, code) | mlx-serve 26.11.3, no-decode-attn-quant (greedy, code) | mlx-serve 26.11.3, other flags at defaults (greedy, code) |
|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 1,801.4 tok/s<br>Decode: 101.6 tok/s | Prefill: 1,710.0 tok/s<br>Decode: 99.1 tok/s | Prefill: 1,834.6 tok/s<br>Decode: 90.8 tok/s | Prefill: 1,926.7 tok/s<br>Decode: 92.8 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 2,760.4 tok/s<br>Decode: 97.1 tok/s | Prefill: 2,805.7 tok/s<br>Decode: 99.4 tok/s | Prefill: 2,677.9 tok/s<br>Decode: 91.7 tok/s | Prefill: 2,819.6 tok/s<br>Decode: 90.0 tok/s |

**Inkling 2 Mini, 8-bit**

Replies of 512 tokens.

| Prompt (`n`) | mlx-serve 26.11.4, drafts on as the engine picks them (non-greedy, code) | mlx-serve 26.11.4, drafts on as the engine picks them (non-greedy, mixed text) | mlx-serve 26.11.4, drafts off (non-greedy, code) | mlx-serve 26.11.4, drafts off (non-greedy, mixed text) | mlx-serve 26.11.4-pre-release.1, defaults (non-greedy, code) | mlx-serve 26.11.4-pre-release.1, defaults (non-greedy, mixed text) | mlx-serve 26.11.4-pre-release.1, drafts off (non-greedy, code) | mlx-serve 26.11.4-pre-release.1, drafts off (non-greedy, mixed text) |
|---|---|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 6,565.5 tok/s<br>Decode: 148.6 tok/s | Prefill: 6,334.0 tok/s<br>Decode: 122.7 tok/s | Prefill: 6,339.9 tok/s<br>Decode: 109.0 tok/s | Prefill: 6,330.9 tok/s<br>Decode: 109.5 tok/s | Prefill: 4,925.3 tok/s<br>Decode: 105.8 tok/s | Prefill: 4,916.3 tok/s<br>Decode: 102.8 tok/s | Prefill: 4,877.5 tok/s<br>Decode: 103.2 tok/s | Prefill: 4,874.0 tok/s<br>Decode: 103.7 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | mlx-serve 26.11.4, drafts on as the engine picks them (greedy, code) | mlx-serve 26.11.4, drafts off (greedy, code) | mlx-serve 26.11.4-pre-release.1, defaults (greedy, code) | mlx-serve 26.11.4-pre-release.1, drafts off (greedy, code) |
|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 4,464.6 tok/s<br>Decode: 200.9 tok/s | Prefill: 4,168.7 tok/s<br>Decode: 112.5 tok/s | Prefill: 3,385.5 tok/s<br>Decode: 151.6 tok/s | Prefill: 3,370.0 tok/s<br>Decode: 105.5 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 6,566.5 tok/s<br>Decode: 171.2 tok/s | Prefill: 6,390.1 tok/s<br>Decode: 109.4 tok/s | Prefill: 4,926.1 tok/s<br>Decode: 124.4 tok/s | Prefill: 4,908.1 tok/s<br>Decode: 103.9 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Chart

ELI5: Two tests a model. Each bar is the middle of the 10 runs of a release's two starts, drafts on.

![Bar chart of writing speed on mlx-serve 26.11.4 against the release before it. Inkling 2 Mini greedy code 151.6 and 200.9 tok/s. Inkling 2 Mini sampled mixed 102.8 and 122.7. DeepSeek V4.1 Flash greedy code 90.8 and 101.6. DeepSeek V4.1 Flash sampled mixed 61.8 and 69.0.](chart_write.png)

## Inkling 2 Mini 8-bit, against 26.11.4-pre-release.1

ELI5: The author's own 8-bit pack, thinking switched off in the request. First with drafts as the engine picks them, then with every draft switched off.

| Drafts on, the defaults | 26.11.4 | Pre-release | Faster pairs | Middle ratio | Pair range |
|---|---|---|---|---|---|
| Greedy code, 1K prompt, 2,048 tokens | 200.9 | 151.6 | 20 of 20 | 1.32 | 1.22 to 1.55 |
| Greedy code, 4K prompt, 2,048 tokens | 171.2 | 124.4 | 20 of 20 | 1.37 | 1.14 to 1.87 |
| Model's own sampler, new code, 4K, 512 tokens | 148.6 | 105.8 | 20 of 20 | 1.40 | 1.21 to 1.61 |
| Model's own sampler, 4K mixed, 512 tokens | 122.7 | 102.8 | 20 of 20 | 1.18 | 1.06 to 1.58 |

| Drafts off, `--no-mtp --no-drafter --no-pld` | 26.11.4 | Pre-release | Faster pairs | Middle ratio | Pair range |
|---|---|---|---|---|---|
| Greedy code, 1K prompt, 2,048 tokens | 112.5 | 105.5 | 20 of 20 | 1.07 | 1.06 to 1.07 |
| Greedy code, 4K prompt, 2,048 tokens | 109.4 | 103.9 | 20 of 20 | 1.05 | 1.03 to 1.06 |
| Model's own sampler, new code, 4K, 512 tokens | 109.0 | 103.2 | 20 of 20 | 1.06 | 1.04 to 1.07 |
| Model's own sampler, 4K mixed, 512 tokens | 109.5 | 103.7 | 20 of 20 | 1.06 | 1.05 to 1.06 |

- **Each figure** is the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock, on 28 Nov 2026 SGT.
- **A pair** is one prompt on one 26.11.4 start against the same prompt on one start of the release before. Two starts a release give 20 pairs a test.
- **Drafts off is the clean reading.** Every pair sits between 1.03 and 1.07. That is the engine's own decode getting faster, with no drafting in it.
- **Drafts on gained more, and it is noisier.** The two 26.11.4 starts wrote 111.9 and 133.8 tok/s on sampled mixed text, middles of 5. So I call it from the pairs, 20 of 20, not from one median.
- **What the logs show.** With drafts on, 26.11.4's log prints `spec=dspark (inkling2_loop native draft stages, block=8)` and the prompt lookup line. The lines my job kept from the pre-release's log show the prompt lookup line alone. I read that as 26.11.4 drafting with the pack's own draft head, which the pre-release did not use here. I did not test that reading.
- **Prompt reading got faster too.** At 4K on greedy code, middles of 10, 26.11.4 read 6,566.5 tok/s against 4,926.1, a ratio of 1.33. First token came at 0.81 s against 1.08 s.
- **No `mlx-lm` multiple.** `mlx-lm` 0.32.2 has no Inkling 2 model, as finding 21 notes.

## The thinking text moved to its own field

ELI5: I asked the model not to think. It thinks anyway, on both releases. The pre-release streamed that thinking as answer text. The release streams it as reasoning.

- **The pre-release** sent every streamed token in the answer field. My rows count 512 of 512 as answer tokens. Finding 20 read replies back and found them to be reasoning text.
- **26.11.4** sends the same kind of text in the reasoning field. On the 512-token tests my rows count 510 thinking tokens and 2 answer tokens. On greedy code at 1K with 2,048-token replies, 6 of 10 replies were 2,046 thinking tokens and 2 answer tokens. The other 4 stopped thinking after 280, 408, 1,268 and 1,348 tokens and went on to answer.
- **The speeds compare like with like.** My writing speed counts thinking and answer tokens together, on both releases. So this is a change of label, not of the test.
- **The release notes list it** as a fix, a streamed Inkling reply keeping its thinking out of the answer.
- **Every Inkling figure here is mostly a reasoning speed,** as in finding 20.

## DeepSeek V4.1 Flash 1017, against 26.11.3

ELI5: The author's pack that keeps DeepSeek's shipped precision, thinking off, drafts on. Two serve lines. Both use the warm-up flag the help recommends for benchmarks. The first adds `--no-decode-attn-quant`.

| `--warmup-full --no-decode-attn-quant` | 26.11.4 | 26.11.3 | Faster pairs | Middle ratio | Pair range |
|---|---|---|---|---|---|
| Greedy code, 1K prompt, 512 tokens | 101.2 | 87.1 | 19 of 20 | 1.15 | 0.98 to 1.36 |
| Greedy code, 1K prompt, 2,048 tokens | 101.6 | 90.8 | 20 of 20 | 1.10 | 1.03 to 1.24 |
| Greedy code, 4K prompt, 512 tokens | 99.1 | 87.3 | 20 of 20 | 1.13 | 1.03 to 1.28 |
| Greedy code, 4K prompt, 2,048 tokens | 97.1 | 91.7 | 20 of 20 | 1.09 | 1.00 to 1.19 |
| Model's own sampler, new code, 4K, 512 tokens | 79.1 | 76.0 | 14 of 20 | 1.08 | 0.90 to 1.41 |
| Model's own sampler, 4K mixed, 512 tokens | 69.0 | 61.8 | 16 of 20 | 1.09 | 0.94 to 1.30 |

| `--warmup-full`, other flags at defaults | 26.11.4 | 26.11.3 | Faster pairs | Middle ratio | Pair range |
|---|---|---|---|---|---|
| Greedy code, 1K prompt, 2,048 tokens | 99.1 | 92.8 | 18 of 20 | 1.07 | 0.97 to 1.17 |
| Greedy code, 4K prompt, 2,048 tokens | 99.4 | 90.0 | 20 of 20 | 1.07 | 1.02 to 1.18 |
| Model's own sampler, 4K mixed, 512 tokens | 64.1 | 58.0 | 18 of 20 | 1.11 | 0.97 to 1.35 |

- **165 of 180 pairs faster.** 19 + 20 + 20 + 20 + 14 + 16 + 18 + 20 + 18 = 165, of nine tests times 20 pairs.
- **The greedy tests agree,** 117 of 120 pairs. 19 + 20 + 20 + 20 + 18 + 20 = 117.
- **The sampled tests lean the same way with more spread,** 48 of 60 pairs. 14 + 16 + 18 = 48. A sampled pair is the same prompt with different text, so its drafts land differently.
- **Prompt reading is level.** At 4K the middle read ratio is 1.00 to 1.03 on every test. At 1K it is 1.00 and 0.98 on two tests and 0.94 on the third, the first 1K block of each start, where first token came 0.03 s later on 26.11.4. The same five prompts read level in the later 1K block, so I do not call that a change.
- **Neither serve line is bit-exact as far as I have shown.** I did not rerun the dense-head setup of finding 8 (`MLX_SERVE_DSV41_HEAD8=0`) on 26.11.4.
- **`mlx-lm` multiple.** Not measured. `mlx-lm` 0.32.2 was not run on this pack in this job.

## Did the text change

ELI5: 50 short questions, asked five times each, greedy, 64-token replies, on the first start of each setup. The check compares the answer text.

- **DeepSeek, between releases, 65 of 250** with `--no-decode-attn-quant`, and 61 of 250 at the defaults. The one pair my check printed starts with the same heading and parts later.
- **DeepSeek, between the two serve lines of one release,** 244 of 250 on 26.11.4 and 225 of 250 on 26.11.3.
- **So 26.11.4 changes DeepSeek's greedy text.** I did not trace which change does it, and I read none of the replies for quality.
- **Inkling 2 Mini, no reading.** At 64 tokens every 26.11.4 reply is all thinking with an empty answer, and my check compares the answer field. The thinking text is not saved. So I can't say whether Inkling's greedy text changed.

## The summary page

- **Inkling 2 Mini 8-bit on mlx-serve moves from the pre-release to 26.11.4,** the latest start of each setup, with one exception.
  - Drafts on, run a6cc4579db72. Max 197.5 at 1K and 169.6 at 4K with 2,048-token replies, code 144.8.
  - Drafts on, the median line, run 784ce734d765, 111.9. The two starts wrote medians of 111.9 and 133.8, 20% apart. I enter the lower one until a rerun settles which is typical. The higher one would have moved this pack to third on the front page on one start.
  - Drafts off, run 84213b2ee79a. Max 112.5 at 1K and 109.6 at 4K, median 109.6, code 109.5.
- **DeepSeek V4.1 Flash 1017 on mlx-serve moves from 26.11.3 to 26.11.4,** the latest start of each serve line.
  - With `--no-decode-attn-quant`, run 05691f379098. Max 98.6 at 1K and 98.2 at 4K with 2,048-token replies, 104.5 at 1K with 512-token replies, median 68.8, code 79.4.
  - At the defaults, run 029ea814f646. Max 94.9 at 4K with 2,048-token replies, median 64.1.
- **Left on 26.11.3.** The dense-head DeepSeek lines, the counting-toy lines and Qwen3.8 27B, none of them rerun.

## The setup

ELI5: The release's own program in its own folder, next to the two older ones, the same weights for both sides.

- **Engine.** [mlx-serve](https://github.com/ddalcu/mlx-serve) v26.11.4, released 27 Nov 2026 08:44 SGT, tag commit 45df50e9, not marked pre-release. The release's own macOS tarball, `mlx-serve-bin-macos-arm64.tar.gz`, its SHA-256 equal to the digest GitHub lists (2079e864...). Unpacked into its own folder and run as shipped, with nothing patched. `mlx-serve --version` prints "mlx-serve 26.11.4 (fast)" with mlx 0.32.5.
- **The releases before.** 26.11.4-pre-release.1 at commit 2fe9be83, its own tarball in its own folder, as in finding 20. 26.11.3 from the project's Homebrew formula, as in finding 8.
- **Serve commands,** the same for both sides of each comparison, each on its own port.

```bash
mlx-serve --model <models>/inkling2-mini-mlxserve-8bit --serve --host 127.0.0.1 --port <port> --ctx-size 131072 --max-concurrent 1
mlx-serve --model <models>/inkling2-mini-mlxserve-8bit --serve --host 127.0.0.1 --port <port> --ctx-size 131072 --max-concurrent 1 --no-mtp --no-drafter --no-pld
mlx-serve --model <models>/deepseek-v41-flash-1017-mlxserve-lossless --serve --host 127.0.0.1 --port <port> --ctx-size 131072 --max-concurrent 1 --warmup-full --no-decode-attn-quant
mlx-serve --model <models>/deepseek-v41-flash-1017-mlxserve-lossless --serve --host 127.0.0.1 --port <port> --ctx-size 131072 --max-concurrent 1 --warmup-full
```

- **Weights,** each verified against its pinned commit.
  - [ddalcu/Inkling-2-Mini-MLX-8bit](https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit) @ cb7fa052.
  - [ddalcu/DeepSeek-V4.1-Flash-1017-MLX-Serve-Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1017-MLX-Serve-Lossless) @ 85002f89. The pack's name describes the weights and not how the engine decodes them.
- **Thinking** switched off in every request, with `enable_thinking: false` at the top level and in `chat_template_kwargs`. DeepSeek's timed replies had no thinking tokens.
- **Requests.** One user, streamed, ctx 131072. Greedy, temperature 0, for greedy code. Temperature 1.0 and top-p 1.0 for sampled code and mixed text. 5 timed runs a test after a warm-up.
- **One job, 28 Nov 2026 SGT, 20:21 to 22:22.** Each setup in the order 26.11.4, before, before, 26.11.4, with a new server for every start.
- **Mac.** Mac Studio M5 Ultra 512 GB, macOS 27.2.

| Run id | Release | Setup | Started, SGT |
|---|---|---|---|
| `784ce734d765` | 26.11.4 | Inkling, drafts on, start a | 20:21 |
| `f094b4ffaede` | pre-release.1 | Inkling, drafts on, start a | 20:27 |
| `edf0dfdc70e9` | pre-release.1 | Inkling, drafts on, start b | 20:35 |
| `a6cc4579db72` | 26.11.4 | Inkling, drafts on, start b | 20:39 |
| `ae412c4400fa` | 26.11.4 | DeepSeek, `--no-decode-attn-quant`, start a | 20:43 |
| `b7d4c6b8c6e6` | 26.11.3 | DeepSeek, `--no-decode-attn-quant`, start a | 20:55 |
| `50745377c14f` | 26.11.3 | DeepSeek, `--no-decode-attn-quant`, start b | 21:09 |
| `05691f379098` | 26.11.4 | DeepSeek, `--no-decode-attn-quant`, start b | 21:16 |
| `37dae95a04ad` | 26.11.4 | DeepSeek, defaults, start a | 21:23 |
| `8440a0498ee3` | 26.11.3 | DeepSeek, defaults, start a | 21:34 |
| `a43cd3d27de1` | 26.11.3 | DeepSeek, defaults, start b | 21:46 |
| `029ea814f646` | 26.11.4 | DeepSeek, defaults, start b | 21:52 |
| `aebff9aa43ce` | 26.11.4 | Inkling, drafts off, start a | 21:56 |
| `b89e6fdc35ed` | pre-release.1 | Inkling, drafts off, start a | 22:04 |
| `08afb105b5d3` | pre-release.1 | Inkling, drafts off, start b | 22:12 |
| `84213b2ee79a` | 26.11.4 | Inkling, drafts off, start b | 22:17 |

## How I measured

ELI5: Same Mac, same harness and same prompts as findings 8 and 20.

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock. Thinking counts, so a reply that is all thinking has a speed.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 1K reads the same prompt on every release.
- **Two blocks share a prompt size.** The DeepSeek runs with `--no-decode-attn-quant` hold a greedy block and a sampled block of code at 4K with 512-token replies. `rows.csv` tells them apart by the temperature in each row.

## Check it yourself

ELI5: Every timed request is in this folder. You can redo every median.

- `rows.csv` holds every request of the sixteen runs, warm-ups marked. `runs.csv` holds each run's engine, weights and settings.
- From the top of the repository, `python3 tools/summarize.py findings/46_mlxserve_26114` prints the median and range of each run.

## What I did not verify

- The notes' claims for long contexts with an 8-bit KV cache, and for 4 to 8 chats at once. Every run here is one user at 1K and 4K.
- Reasoning effort settings on Inkling 2 Mini. I sent the thinking switch only.
- DeepSeek with the output head kept dense, and the pinned draft depth of finding 8.
- Qwen3.8 27B on 26.11.4.
- Whether 26.11.4 changes Inkling 2 Mini's greedy text.
- Which change in 26.11.4 moves DeepSeek's greedy text.
- Whether any reply is a good answer.
- The project's Homebrew formula. I installed from the release tarball and did not read the formula that day.

## Credit

mlx-serve and both packs are by [@ddalcu](https://x.com/ddalcu). Inkling 2 Mini is by [Thinking Machines](https://x.com/thinkymachines). DeepSeek V4.1 Flash is by DeepSeek. If I have set mlx-serve up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
