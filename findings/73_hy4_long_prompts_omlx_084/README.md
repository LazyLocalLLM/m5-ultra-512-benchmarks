# Finding 73. Full Hy4 holds about 19 to 21 tok/s out to a 128K prompt on one Mac, with oMLX 0.8.4

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Hy4 is Tencent's largest open model. The oMLX author's 4-bit pack is 420.9 GiB, so it only just fits a 512 GB Mac. My rows for it stopped at a 4K prompt. Here it runs at 4K, 32K and 128K prompts, to see whether it still fits and whether it slows down. It fits, and it barely slows.

**oMLX 0.8.4 with its kernels wrote full Hy4 oQ4h at 21.1, 20.8 and 19.2 tok/s on greedy code at 4K, 32K and 128K prompts, and at 17.4, 16.6 and 16.2 tok/s with the model's own sampler on mixed text. It read the prompt at about 590 to 690 tok/s, so a cold 128K prompt reached its first token in about 3.5 minutes. Peak memory rose from 427.3 GiB at 4K to 459.7 GiB at 128K. Each figure is the middle of 5 runs from one start. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off, 13 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.4 (greedy, code) | oMLX 0.8.4 (non-greedy, code) | oMLX 0.8.4 (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 664.8 tok/s<br>Decode: 21.1 tok/s | Prefill: 664.7 tok/s<br>Decode: 21.1 tok/s | Prefill: 686.4 tok/s<br>Decode: 17.4 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 653.1 tok/s<br>Decode: 20.8 tok/s | Prefill: 651.8 tok/s<br>Decode: 20.4 tok/s | Prefill: 654.4 tok/s<br>Decode: 16.6 tok/s |
| **128K** (`131,072`) `n = 5` | Prefill: 595.8 tok/s<br>Decode: 19.2 tok/s<br>`n = 4` | Prefill: 592.0 tok/s<br>Decode: 18.9 tok/s | Prefill: 591.0 tok/s<br>Decode: 16.2 tok/s |

- Each figure is the middle of 5 timed runs from one start, except the one cell marked `n = 4`. Greedy is temperature 0. Non-greedy is the model's own sampler.
- No cell is bold, because there is one setup.

## What the rows say

- **Decode keeps 0.91 of its 4K speed at 128K** on greedy code, 19.2 over 21.1. Mixed text keeps 0.93, 16.2 over 17.4.
- **The spread inside a cell is narrow.** 18.1 to 20.0 tok/s on greedy code at 128K.
- **Prefill is about 650 to 690 tok/s to 32K and about 590 at 128K.** The first token came at about 6 s for a 4K prompt, 48 s for 32K and 195 to 229 s for 128K.
- **Every prompt was read cold.** The server counted 0 cached tokens on every timed run. It counted 3,467 to 4,682 tokens for a 4K prompt, 27,346 to 39,483 for 32K and 123,756 to 135,414 for 128K.
- **Every reply was answer text** with 0 thinking tokens.
- **One reply at 128K broke off.** A greedy code reply stopped after 90 tokens with no finish reason and no token counts. I left it out of its cell, which is why that cell has 4 runs. The other 44 timed replies ran to the 512-token limit.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| 4K prompts | 13.2 | 440.5 | 427.3 |
| 32K prompts | 13.8 | 448.4 | 434.6 |
| 128K prompts | 13.8 | 473.5 | 459.7 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The same method as [finding 51](../51_peak_memory).
- **A 128K prompt costs about 32 GiB over a 4K one.** 459.7 less 427.3 is 32.4.
- **This is close to the machine's limit.** At 128K the Mac had 473.5 GiB in use of 512. Swap in use grew from about 0.9 GiB before the job to about 1.7 GiB by its end. The 4K figure, 427.3 GiB, matches the page's 427.9 for this pack.

## Disk

- **oMLX 0.8.4 wrote a prompt cache for every long request.** Its cache folder held 183 GiB after the 128K start, 52 GiB after the 32K start and 7 GiB after the 4K start. I cleared it after each start, with the server stopped.
- So a run like this needs a few hundred GiB of free disk, or a cache that is cleared as it goes.

## Heat

- **Fans were held at maximum** for every start.
- **Some throttling.** 12.8% of the sensor readings in the 128K start, 2.3% in the 32K start and none in the 4K start.

## The summary page

- **No cell moves.** The page's line for this pack is oMLX 0.8.4 from [finding 68](../68_hy4_oq4h_omlx_085). This finding adds rows at longer prompts.
- The 4K figures here agree with it. Mixed text reads 17.4 tok/s here and 18.0 on the page.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.4, installed from its tagged source with the custom kernels built. 0.8.5 was not used. With its drafts on it returned one token a reply on this pack, in finding 68.
- **Serve line.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`. oMLX takes no context setting.
- **Model settings.** `mtp_enabled` true at the default depth, `a8_prefill_enabled` false, `activation_fp16_enabled` false, burst mode `balanced`. The setup of the page's line.
- **Weights.** [Jundot/Hy4-oQ4h-mtp](https://huggingface.co/Jundot/Hy4-oQ4h-mtp) at `72b43abf`, 420.9 GiB, with its own draft head.
- **Starts.** A fresh start for each prompt size, 128K first, then 32K, then 4K.
- **Requests.** One user, streamed, thinking switched off. Greedy, temperature 0, for greedy code. The model's own sampler, temperature 0.9 and top-p 1.0, for new code and mixed text. 5 timed runs a cell after a warm-up, 512-token replies. A random session line goes ahead of each timed prompt.
- **Network** closed for the engine while it ran.
- **Times.** 13 Dec 2026, 20:37 to 22:33 SGT. No other model, download or disk copy ran beside it.
- **Runs.** 128K `40c50313991a`, 32K `6c82e872386e`, 4K `804c48c0e676`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Same prompt bodies as every model here.** Each run uses the seed target times 1,000 plus the run number.

## Check it yourself

- `rows.csv` holds every speed request of the 3 runs, warm-ups marked, the broken reply included. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/73_hy4_long_prompts_omlx_084` prints the median and range of each run.

## What I did not verify

- Whether the answers are right. I read none of them.
- Why one reply at 128K broke off after 90 tokens.
- A second start at each size. Each cell is 5 runs from one start.
- Prompts past 128K. Memory was already at 473.5 GiB of 512 there.
- oMLX 0.8.5 at these sizes, drafts off, and more than one user.

## Credit

oMLX and the oQ4h pack are by [@jundotkim](https://x.com/jundotkim). Hy4 is by Tencent's Hy team. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
