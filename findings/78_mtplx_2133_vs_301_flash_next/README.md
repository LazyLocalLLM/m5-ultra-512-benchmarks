# Finding 78. MTPLX 3.0.1 writes Qwen3.8 Flash Next 1.16 to 1.41 times as fast as 2.13.3

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: MTPLX 3 came with a new engine, and its author says it is faster. I ran the last version 2 release and version 3 on the same Mac, the same evening, with the same 8-bit model and the same prompts. The new one won every time.

**MTPLX 3.0.1 wrote mixed text at 98.8, 93.6 and 99.3 tok/s at 4K, 32K and 128K prompts. MTPLX 2.13.3 wrote 76.9, 80.5 and 70.6. Over eleven tests 3.0.1 wrote 1.16 to 1.41 times as fast, and it was ahead in all 110 pairs of runs. It read prompts of 4K and longer 1.33 to 1.45 times as fast. Qwen3.8 Flash Next Optimized Quality, 8-bit, lossless mode on both. 5 runs a cell on 2.13.3 and 10 on 3.0.1. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off, 14 Dec 2026.**

![Two-sided bar chart, mixed text only, Qwen3.8 Flash Next 8-bit on one Mac Studio M5 Ultra 512 GB. Prefill on the left, 2.13.3 then 3.0.1, is 3,277.5 and 4,489.6 tok/s at 4K, 3,468.0 and 4,629.5 at 32K, 3,355.5 and 4,568.4 at 128K. Decode on the right is 76.9 and 98.8 tok/s at 4K, 80.5 and 93.6 at 32K, 70.6 and 99.3 at 128K. Each side has its own scale.](chart_mixed.png)

The chart shows the mixed text rows only. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt | 2.13.3 (own sampler, mixed text) | 2.13.3 (own sampler, code) | 2.13.3 (greedy, code) | 3.0.1 (own sampler, mixed text) | 3.0.1 (own sampler, code) | 3.0.1 (greedy, code) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 3,277.5 tok/s<br>Decode: 76.9 tok/s<br>n = 5 | Prefill: 3,176.7 tok/s<br>Decode: 104.3 tok/s<br>n = 5 | Prefill: 3,416.3 tok/s<br>Decode: 109.5 tok/s<br>n = 5 | **Prefill: 4,489.6 tok/s<br>Decode: 98.8 tok/s**<br>n = 10 | **Prefill: 4,609.4 tok/s<br>Decode: 127.3 tok/s**<br>n = 10 | **Prefill: 4,602.9 tok/s<br>Decode: 130.8 tok/s**<br>n = 10 |
| **32K** (`32,768`) | Prefill: 3,468.0 tok/s<br>Decode: 80.5 tok/s<br>n = 5 | Prefill: 3,418.4 tok/s<br>Decode: 93.6 tok/s<br>n = 5 | Prefill: 3,372.1 tok/s<br>Decode: 93.1 tok/s<br>n = 5 | **Prefill: 4,629.5 tok/s<br>Decode: 93.6 tok/s**<br>n = 10 | **Prefill: 4,877.3 tok/s<br>Decode: 112.0 tok/s**<br>n = 10 | **Prefill: 4,571.0 tok/s<br>Decode: 118.7 tok/s**<br>n = 10 |
| **128K** (`131,072`) | Prefill: 3,355.5 tok/s<br>Decode: 70.6 tok/s<br>n = 5 | Prefill: 3,383.1 tok/s<br>Decode: 84.5 tok/s<br>n = 5 | Prefill: 3,379.5 tok/s<br>Decode: 84.3 tok/s<br>n = 5 | **Prefill: 4,568.4 tok/s<br>Decode: 99.3 tok/s**<br>n = 10 | **Prefill: 4,559.5 tok/s<br>Decode: 110.7 tok/s**<br>n = 10 | **Prefill: 4,500.5 tok/s<br>Decode: 117.5 tok/s**<br>n = 10 |

Replies of up to 2,048 tokens.

| Prompt | 2.13.3 (greedy, code) | 3.0.1 (greedy, code) |
|---|---|---|
| **1K** (`1,024`) | Prefill: 2,305.4 tok/s<br>Decode: 114.3 tok/s<br>n = 5 | Prefill: 2,296.8 tok/s<br>Decode: 140.4 tok/s<br>n = 10 |
| **4K** (`4,096`) | Prefill: 3,391.1 tok/s<br>Decode: 107.8 tok/s<br>n = 5 | Prefill: 4,564.0 tok/s<br>Decode: 142.5 tok/s<br>n = 10 |

- Each figure is the middle of every timed run in that cell. 3.0.1 has two starts pooled and 2.13.3 has one.
- **Bold** in the first table marks the faster setup. Every cell of 3.0.1 is ahead on decode in 10 of 10 pairs, and so is every prefill except the 1K prompt, which is level.
- Greedy is temperature 0. The own sampler is temperature 1.0, top-p 0.95 and top-k 20.

## How much faster

ELI5: I divide the new speed by the old one. A pair is the same prompt on each version, apart from a random session line at its top.

Decode, tok/s.

| Test | 2.13.3 | 3.0.1 | Times as fast | Pairs ahead |
|---|---|---|---|---|
| 4K own sampler, mixed text, 512-token replies | 76.9 | 98.8 | 1.28 | 10 of 10 |
| 32K own sampler, mixed text, 512-token replies | 80.5 | 93.6 | 1.16 | 10 of 10 |
| 128K own sampler, mixed text, 512-token replies | 70.6 | 99.3 | 1.41 | 10 of 10 |
| 4K own sampler, code, 512-token replies | 104.3 | 127.3 | 1.22 | 10 of 10 |
| 32K own sampler, code, 512-token replies | 93.6 | 112.0 | 1.20 | 10 of 10 |
| 128K own sampler, code, 512-token replies | 84.5 | 110.7 | 1.31 | 10 of 10 |
| 4K greedy, code, 512-token replies | 109.5 | 130.8 | 1.19 | 10 of 10 |
| 32K greedy, code, 512-token replies | 93.1 | 118.7 | 1.27 | 10 of 10 |
| 128K greedy, code, 512-token replies | 84.3 | 117.5 | 1.39 | 10 of 10 |
| 1K greedy, code, 2,048-token replies | 114.3 | 140.4 | 1.23 | 10 of 10 |
| 4K greedy, code, 2,048-token replies | 107.8 | 142.5 | 1.32 | 10 of 10 |

Prefill, tok/s.

| Test | 2.13.3 | 3.0.1 | Times as fast | Pairs ahead |
|---|---|---|---|---|
| 4K own sampler, mixed text, 512-token replies | 3,277.5 | 4,489.6 | 1.37 | 10 of 10 |
| 32K own sampler, mixed text, 512-token replies | 3,468.0 | 4,629.5 | 1.33 | 10 of 10 |
| 128K own sampler, mixed text, 512-token replies | 3,355.5 | 4,568.4 | 1.36 | 10 of 10 |
| 4K own sampler, code, 512-token replies | 3,176.7 | 4,609.4 | 1.45 | 10 of 10 |
| 32K own sampler, code, 512-token replies | 3,418.4 | 4,877.3 | 1.43 | 10 of 10 |
| 128K own sampler, code, 512-token replies | 3,383.1 | 4,559.5 | 1.35 | 10 of 10 |
| 4K greedy, code, 512-token replies | 3,416.3 | 4,602.9 | 1.35 | 10 of 10 |
| 32K greedy, code, 512-token replies | 3,372.1 | 4,571.0 | 1.36 | 10 of 10 |
| 128K greedy, code, 512-token replies | 3,379.5 | 4,500.5 | 1.33 | 10 of 10 |
| 1K greedy, code, 2,048-token replies | 2,305.4 | 2,296.8 | 1.00 | 5 of 10 |
| 4K greedy, code, 2,048-token replies | 3,391.1 | 4,564.0 | 1.35 | 10 of 10 |

- **The biggest gain in daily use is on long prompts.** 2.13.3 slowed to 70.6 tok/s on mixed text at 128K. 3.0.1 held 99.3 there. 99.3 ÷ 70.6 = 1.41.
- **A 128K prompt starts about 11 s sooner.** The first token of a mixed text reply took 41.1 s on 2.13.3, and 30.1 and 29.6 s on the two starts of 3.0.1.

## Where part of the gain may come from

ELI5: The two versions do not store one part of the model in the same place. I left each at its own default.

- **The n-gram table.** It is 29.8 GiB. 2.13.3 streamed it from the SSD and 3.0.1 kept it in GPU memory, each by its own choice on this Mac. I did not test either version with the other's choice, so I cannot say how much of the gain is the new engine and how much is the table.
- **It is not better guessing.** Both versions draft tokens ahead with the model's own draft head. They kept a similar share of the drafts, about 47% on 2.13.3 and 43% and 48% on the two starts of 3.0.1 for mixed text at 4K.

## S-Mode, which is lossy

ELI5: Version 3 has an optional mode that gives up a little accuracy for speed. It is off unless you ask for it. These are its speeds, kept apart from the rest.

Decode, tok/s, middle and range.

| Test | 3.0.1 lossless, n = 10 | 3.0.1 S-Mode, n = 5 |
|---|---|---|
| 4K own sampler, mixed text | 98.8 (81.6 to 107.4) | 105.0 (93.7 to 112.0) |
| 32K own sampler, mixed text | 93.6 (91.0 to 109.4) | 102.0 (95.6 to 110.2) |
| 128K own sampler, mixed text | 99.3 (87.1 to 106.2) | 103.2 (99.3 to 107.7) |
| 4K own sampler, code | 127.3 (116.6 to 137.5) | 127.9 (116.9 to 148.8) |
| 32K own sampler, code | 112.0 (107.5 to 126.3) | 113.7 (103.3 to 128.2) |
| 128K own sampler, code | 110.7 (87.2 to 123.2) | 111.8 (106.0 to 138.7) |
| 4K greedy, code | 130.8 (122.0 to 151.9) | 145.6 (132.1 to 161.8) |
| 32K greedy, code | 118.7 (112.3 to 128.7) | 132.4 (116.2 to 135.1) |
| 128K greedy, code | 117.5 (107.2 to 137.2) | 127.1 (119.0 to 132.9) |

- **It helped greedy code most,** by 1.08 to 1.11 times. 145.6 ÷ 130.8 = 1.11 at 4K.
- **Code with the own sampler was level,** 1.00 to 1.01 times. Mixed text was 1.04 to 1.09 times, with ranges that overlap.
- **I know of no published accuracy figure for S-Mode on this pack.** It stays off my summary page for that reason.

## Does temperature 0 repeat itself

ELI5: I send 50 fixed short prompts at temperature 0, five times each. Then I compare the answers between setups.

- **Each setup repeats itself.** All four starts gave one answer on all five tries for 50 of 50 prompts.
- **The two starts of 3.0.1 agree with each other** on 50 of 50.
- **2.13.3 and 3.0.1 agree on 16 of 50.** Both run in lossless mode. Small rounding differences between two engines can tip a close choice of word, and the rest of the answer then differs. I did not test which version is closer to the original model.
- **S-Mode and lossless agree on 21 of 50,** both on 3.0.1.

## Memory and heat

| Setup | Peak through 4K mixed text | Peak through 128K |
|---|---|---|
| 2.13.3 | 140.4 GiB | 197.8 GiB |
| 3.0.1, 20:50 SGT start | 165.4 GiB | 191.3 GiB |
| 3.0.1, S-Mode | 166.3 GiB | 190.7 GiB |

- **3.0.1 starts higher because the n-gram table is in memory.** At 128K the two are close.
- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second, less the 20.6 to 21.2 GiB in use before each start. It includes past prompts that MTPLX keeps in memory.
- **Fans were held at maximum.** The GPU did not throttle in any run.

## Does the speed repeat

ELI5: I started 3.0.1 twice, about three hours apart.

| Mixed text, own sampler | 17:33 SGT start | 20:50 SGT start |
|---|---|---|
| 4K | 97.8 | 102.6 |
| 32K | 93.4 | 96.6 |
| 128K | 99.7 | 99.0 |

## The setup

- **Engines.** [MTPLX](https://github.com/youssofal/MTPLX) 2.13.3, commit `b16e30ee`, and 3.0.1, commit `3657ab9c`. Both installed from source at the tag.
- **Weights.** [Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality](https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality) at `56b2d9ff`, 158.3 GiB, the same files for every run. It has no published KL of its own. [Finding 77](../77_flash_next_8bit_mtplx_301) shows the nearest one.
- **Serve.** `mtplx serve --model WEIGHTS --host 127.0.0.1 --port PORT --context-window 196608 --ssd-session-cache off`. 2.13.3 also had `--no-stats-footer`, which keeps its speed line out of the replies. S-Mode adds `--s-mode`.
- **Requests.** One user, streamed, thinking switched off, 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, and the server counted 0 cached tokens on every one. No timed reply held thinking.
- **Order.** 3.0.1 at 17:33, 2.13.3 at 20:16, 3.0.1 again at 20:50, then S-Mode at 21:17 SGT, 14 Dec 2026. Nothing of mine timed ran beside them. The Qwen4 download ended before 2.13.3 started.
- **Runs.** `7d39589c91b2` is 2.13.3. `898dec7c8978` and `86e71a590cc0` are 3.0.1, and the first is the run in finding 77. `994d82ded51a` is S-Mode.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need [uv](https://docs.astral.sh/uv/) and git.

Install the version I ran.

```bash
git clone https://github.com/youssofal/MTPLX mtplx-3.0.1
git -C mtplx-3.0.1 checkout 3657ab9c106bcea5ec00a9b6b76f9f363c34407b
(cd mtplx-3.0.1 && uv sync --locked --no-dev --extra server --python 3.12)
```

Fetch the weights I ran.

```bash
uvx --from huggingface_hub hf download Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality --revision 56b2d9ffcf04b6fb33617af8f9d6523cfbafa573 --local-dir flash-next-8bit
```

Start the server.

```bash
mtplx-3.0.1/.venv/bin/mtplx serve --model flash-next-8bit --host 127.0.0.1 --port 8000 --context-window 196608 --ssd-session-cache off
```

Send one request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "flash-next-8bit", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 512, "temperature": 1.0, "top_p": 0.95, "top_k": 20, "chat_template_kwargs": {"enable_thinking": false}}' | python3 -m json.tool
```

- **Read the speed.** `predicted_per_second` in the `timings` block is decode and `prompt_per_second` is prefill, by the server's own clock. Mine in this finding are by my client's clock.
- **For 2.13.3,** check out `b16e30ee3f9650617eaa1563238f0e41526ccca5` into a second folder, install it the same way and add `--no-stats-footer` to the serve line.
- **For S-Mode,** add `--s-mode` to the 3.0.1 serve line.
- **The weights are 158.3 GiB.** The server peaked at 197.8 GiB or less in my runs.
- **Expect a different figure from one short request.** My tables use prompts of 1K to 128K tokens, the middle of 5 runs or more, and fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 260 of 260 speed rows, which is 220 timed runs and 40 warm-ups.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/78_mtplx_2133_vs_301_flash_next` prints the median and range.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- The author's other claims for version 3. Those are lower energy use, several users at once and faster follow-up turns.
- A second start of 2.13.3 or of S-Mode, and any other Mac.

## Credit

MTPLX and the 8-bit pack are by [Youssofal](https://github.com/youssofal). Qwen3.8 Flash Next is by Qwen. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
