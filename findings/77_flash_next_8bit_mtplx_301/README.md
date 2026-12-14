# Finding 77. Qwen3.8 Flash Next at 8 bits on MTPLX writes mixed text at 93 to 100 tok/s out to a 128K prompt

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: MTPLX's author makes an 8-bit version of Qwen3.8 Flash Next for Macs with 256 GB or more. I ran it on a 512 GB Mac at 4K, 32K and 128K prompts, on MTPLX 3.0.1, to check the author's figure and see whether the speed holds when the prompt is long.

**MTPLX 3.0.1 wrote Qwen3.8 Flash Next Optimized Quality at 97.8, 93.4 and 99.7 tok/s on mixed text with the model's own sampler at 4K, 32K and 128K prompts, and at 128.7, 116.1 and 111.8 tok/s on greedy code. It read cold prompts of 4K and longer at about 4,490 to 4,860 tok/s, so a 128K prompt reached its first token in about 30 s. Temperature 0 repeated itself on 50 of 50 fixed prompts. Peak memory 192.0 GiB. The middle of 5 runs from one start. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off, 14 Dec 2026.**

![Two-sided bar chart, mixed text only. Qwen3.8 Flash Next 8-bit on MTPLX 3.0.1, one Mac Studio M5 Ultra 512 GB, the middle of 5 runs a bar. Prefill on the left is 4,509.0 tok/s at 4K, 4,629.1 at 32K and 4,538.2 at 128K. Decode on the right is 97.8, 93.4 and 99.7 tok/s. Each side has its own scale.](chart_mixed.png)

The chart shows the mixed text rows only. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | MTPLX 3.0.1 (greedy, code) | MTPLX 3.0.1 (own sampler, code) | MTPLX 3.0.1 (own sampler, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 4,618.7 tok/s<br>Decode: 128.7 tok/s | Prefill: 4,603.6 tok/s<br>Decode: 127.5 tok/s | Prefill: 4,509.0 tok/s<br>Decode: 97.8 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 4,577.8 tok/s<br>Decode: 116.1 tok/s | Prefill: 4,858.0 tok/s<br>Decode: 111.8 tok/s | Prefill: 4,629.1 tok/s<br>Decode: 93.4 tok/s |
| **128K** (`131,072`) `n = 5` | Prefill: 4,494.3 tok/s<br>Decode: 111.8 tok/s | Prefill: 4,554.2 tok/s<br>Decode: 103.7 tok/s | Prefill: 4,538.2 tok/s<br>Decode: 99.7 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | MTPLX 3.0.1 (greedy, code) |
|---|---|
| **1K** (`1,024`) `n = 5` | Prefill: 2,284.7 tok/s<br>Decode: 138.4 tok/s |
| **4K** (`4,096`) `n = 5` | Prefill: 4,580.5 tok/s<br>Decode: 142.4 tok/s |

- Each figure is the middle of 5 timed runs from one start. Greedy is temperature 0. The own sampler is temperature 1.0, top-p 0.95 and top-k 20.
- **Mixed text did not slow down with a longer prompt** that I can call. The ranges overlap, 81.6 to 99.4 at 4K and 87.1 to 103.9 at 128K.

## Against the author's own figure

ELI5: The MTPLX 3.0.0 release notes give a speed for this pack on the same kind of Mac. Mine is close to it.

- **The author's figure is 125.5 tok/s** on a coding prompt with no reply limit, at temperature 1.0 on an M5 Ultra 512 GB, with prefill of 5,030 tok/s at 4K. It is in the [3.0.0 release notes](https://github.com/youssofal/MTPLX/releases/tag/v3.0.0).
- **Mine is 127.5 tok/s** on new code at a 4K prompt with the model's own sampler and 512-token replies, with prefill of 4,603.6 tok/s. The prompts and reply lengths differ, so read it as about level.

## What 8 bits cost in speed

ELI5: The same model at 4 bits is smaller, so it writes faster. The 8-bit copy keeps more of each number.

| Setup | Published KL | Decode, mixed text, 4K, 32K, 128K | Prefill, mixed text, 4K, 32K, 128K | Peak memory |
|---|---|---|---|---|
| 8-bit on MTPLX 3.0.1, this finding | none | 97.8, 93.4, 99.7 | 4,509.0, 4,629.1, 4,538.2 | 192.0 GiB |
| 4-bit on TensorFold 1.4.2, [finding 72](../72_qwen38_flash_next_long_prompts) | none | 152.7, 148.8, 148.8 | 4,046.1, 4,536.7, 4,303.2 | 132.7 GiB |

- **The two rows are not a race between engines.** The weights differ, so part of the gap is the pack and part is the engine. I did not separate them. The 4-bit figures are the middle of 10 runs on 13 Dec 2026.
- **Neither pack has a published KL,** the usual measure of how far a compressed model drifts from the original. So both show none.

### The nearest published KL for the 8-bit pack

ELI5: Nobody has measured this pack. Somebody has measured a close relative, so I checked how close.

| | This pack | Its near twin |
|---|---|---|
| Pack | MTPLX Optimized Quality | [ddalcu's MLX-Serve 8-bit](https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-8bit) |
| Made from | Qwen's BF16 original | Qwen's BF16 original |
| Experts, attention and output head | 8-bit, group 64 | 8-bit, group 64 |
| Hyper-connection weights | BF16 | 8-bit |
| N-gram table | 4-bit | 8-bit |
| Published KL | none | median 0.0028 against BF16 |

- **The main weights are almost the same.** I compared 256 KiB from the middle of each of seven 8-bit weight tensors. 99.5 to 99.6% of the bytes were equal, and nearly all the others were one step apart.
- **The 0.0028 is twyx's measurement,** on [the card of another pack](https://huggingface.co/twyx/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-6.6bpw), read 14 Dec 2026. It is the median over 392 positions and the 1,024 likeliest words. Most KL figures on this site are averages over far more text, so do not set them side by side.
- **It is a hint and not this pack's score.** The n-gram table and the hyper-connection weights differ, and I have not measured what that changes.

## Does temperature 0 repeat itself

ELI5: I send 50 fixed short prompts at temperature 0, five times each. An engine that is fully repeatable gives the same answer all five times.

- **50 of 50 prompts gave one answer on all five tries.** The server counted 0 cached tokens on every one.

## Memory and heat

- **Peak memory.** 165.8 GiB through the 4K mixed test and 192.0 GiB through 128K, less the 20.7 GiB in use before the start. `vm_stat` once a second, app plus wired plus compressed memory.
- **The n-gram table is in that figure.** On this Mac MTPLX put the 29.8 GiB table in GPU memory by its own choice, by its log. On a smaller Mac it can stream the table from the SSD and use less.
- **What it includes.** MTPLX keeps past prompts in memory, up to 30.7 GB here by its own log. Every timed prompt was new, so none of that sped anything up.
- **Fans were held at maximum.** The GPU did not throttle.

## The setup

- **Engine.** [MTPLX](https://github.com/youssofal/MTPLX) 3.0.1, tag commit `3657ab9c`, installed from source at the tag. It ran in its default lossless mode. S-Mode, which is lossy, was off.
- **Weights.** [Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality](https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality) at `56b2d9ff`, 158.3 GiB. The body and the draft head are 8-bit, the structural weights BF16 and the n-gram table 4-bit.
- **Serve.** `mtplx serve --model WEIGHTS --host 127.0.0.1 --port 8302 --context-window 196608 --ssd-session-cache off`. I switched the SSD session cache off because every timed prompt is new and it can fill the disk.
- **Requests.** One user, streamed, thinking switched off, 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, and the server counted 0 cached tokens on every one. No timed reply held thinking.
- **Times.** 14 Dec 2026, 17:33 to 17:56 SGT. Nothing of mine ran beside it.
- **Run.** `898dec7c8978`.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 65 of 65 speed rows, which is 55 timed runs and 10 warm-ups.

## Corrections

- **14 Dec 2026.** The first version of this page said MTPLX read the n-gram table from the SSD. Its log shows the table was held in GPU memory. The first version also quoted the pack's card, which says the speed on 256 GB and 512 GB Macs is not measured. The 3.0.0 release notes do give one.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/77_flash_next_8bit_mtplx_301` prints the median and range.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- A second start, drafts switched off, and MTPLX's own 4-bit pack on 3.0.1.
- A 256 GB Mac. The card recommends this pack for one, and I only have the 512 GB.

## Credit

MTPLX and the 8-bit pack are by [Youssofal](https://github.com/youssofal). Qwen3.8 Flash Next is by Qwen. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
