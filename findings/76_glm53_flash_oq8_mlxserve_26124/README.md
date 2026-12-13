# Finding 76. GLM-5.3 Flash at 8 bits on mlx-serve writes mixed text at 42 to 45 tok/s out to a 128K prompt

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Most people run this model squeezed to about 4 bits. A 512 GB Mac has room for the whole model at 8 bits. I ran that 8-bit pack on mlx-serve, the newest stable release, at 4K, 32K and 128K prompts, to see what the bigger copy costs in speed.

**mlx-serve 26.12.4 wrote GLM-5.3 Flash oQ8 at 45.1, 44.0 and 42.4 tok/s on mixed text with the model's own sampler at 4K, 32K and 128K prompts, and at 53.0, 48.6 and 48.2 tok/s on greedy code. It read a cold prompt at about 1,790 to 2,100 tok/s, so a 128K prompt reached its first token in about 68 s. Temperature 0 repeated itself on 50 of 50 fixed prompts. Peak memory 345.3 GiB. The middle of 5 runs from one start, with the engine's default settings. Mac Studio M5 Ultra 512 GB, max fans, one user, 14 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens, the engine's default MTP drafts.

| Prompt (`n`) | mlx-serve 26.12.4 (greedy, code) | mlx-serve 26.12.4 (own sampler, code) | mlx-serve 26.12.4 (own sampler, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 2,096.8 tok/s<br>Decode: 53.0 tok/s | Prefill: 2,045.3 tok/s<br>Decode: 54.2 tok/s | Prefill: 2,097.1 tok/s<br>Decode: 45.1 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 2,013.7 tok/s<br>Decode: 48.6 tok/s | Prefill: 2,000.9 tok/s<br>Decode: 46.2 tok/s | Prefill: 1,977.4 tok/s<br>Decode: 44.0 tok/s |
| **128K** (`131,072`) `n = 5` | Prefill: 1,798.6 tok/s<br>Decode: 48.2 tok/s | Prefill: 1,788.3 tok/s<br>Decode: 44.0 tok/s | Prefill: 1,790.5 tok/s<br>Decode: 42.4 tok/s |

Replies of up to 2,048 tokens, the engine's default MTP drafts.

| Prompt (`n`) | mlx-serve 26.12.4 (greedy, code) |
|---|---|
| **1K** (`1,024`) `n = 5` | Prefill: 982.8 tok/s<br>Decode: 60.2 tok/s |
| **4K** (`4,096`) `n = 5` | Prefill: 2,100.8 tok/s<br>Decode: 57.1 tok/s |

- Each figure is the middle of 5 timed runs from one start. Greedy is temperature 0. The own sampler is temperature 1.0 and top-p 0.95.

## Two ways to draft

ELI5: A draft model guesses the next few words and the big model checks them. mlx-serve can use the model's own draft head, called MTP, or a separate draft model, here DFlash2. I ran both at 4K.

| Test | MTP, the default | DFlash2 | Prompts where DFlash2 was faster | Middle pair ratio |
|---|---|---|---|---|
| Mixed text, own sampler, 512-token replies | 45.1 | 43.4 | 1 of 5 | 0.96 |
| New code, own sampler, 512-token replies | 54.2 | 58.4 | 4 of 5 | 1.09 |
| Greedy code, 512-token replies | 53.0 | 56.9 | 4 of 5 | 1.07 |
| Greedy code, 4K prompt, up to 2,048 tokens | 57.1 | 55.7 | 2 of 5 | 0.98 |
| Greedy code, 1K prompt, up to 2,048 tokens | 60.2 | 61.7 | 5 of 5 | 1.05 |

- Decode in tok/s. **I do not call a winner.** Five prompts from one start each is too few, and the two starts were not repeated.
- With DFlash2 loaded the engine's log shows it also used the MTP head on some replies.

## Quality beside speed

ELI5: A compressed model drifts from the original. KL divergence measures how far, and lower is closer. Nobody has published that figure for this pack.

| Setup | Published KL | Decode, mixed text, 4K, 32K, 128K | Prefill, mixed text, 4K, 32K, 128K | Peak memory |
|---|---|---|---|---|
| oQ8 on mlx-serve 26.12.4, this finding | none | 45.1, 44.0, 42.4 | 2,097.1, 1,977.4, 1,790.5 | 345.3 GiB |
| EXLR8 bit429 on Tessera 0.7.6, [finding 75](../75_tessera_glm53_flash_exlr8) | 0.0439 against BF16 | 53.4, 48.5, 46.5 | 1,211.8, 1,351.7, 1,185.5 | 185.7 GiB |

- **The two rows are not a race between engines.** The weights, the size, the draft model and the sampler all differ. Tessera's recipe uses temperature 0.8.
- 8 bits should drift less than 4. I have no measurement of it for this pack, so I do not claim it.

## Does temperature 0 repeat itself

ELI5: I send 50 fixed short prompts at temperature 0, five times each. An engine that is fully repeatable gives the same answer all five times.

- **MTP drafts, 50 of 50** gave one answer on all five tries.
- **DFlash2 drafts, 48 of 50** did.
- **The two drafting setups often give different text.** 70 of 250 answers matched between them. I did not find out why.

## Memory and heat

- **Peak memory, MTP.** 328.2 GiB through the 4K mixed test and 345.3 GiB through 128K, less the 16.9 GiB in use before the start. With DFlash2 it was 332.5 GiB through the 4K mixed test. `vm_stat` once a second, app plus wired plus compressed memory.
- **This pack needs a 512 GB Mac.**
- **Fans were held at maximum.** The GPU did not throttle in either start.

## The setup

- **Engine.** [mlx-serve](https://github.com/ddalcu/mlx-serve) 26.12.4, tag commit `83e69b6f`, the release's own macOS download, checked against the SHA-256 that GitHub lists.
- **Weights.** [mlx-community/GLM-5.3-Flash-oQ8-mtp](https://huggingface.co/mlx-community/GLM-5.3-Flash-oQ8-mtp) at `7af3c19c`, 318.7 GiB, 8-bit with its own MTP head. The card calls it an oMLX quantization and names oMLX 0.7 or later, so this is a pack made for another engine.
- **Draft model in the second start.** [incoai/GLM-5.3-Flash-DFlash2](https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2) at `6cc6c481`.
- **Serve.** `mlx-serve --model WEIGHTS --serve --host 127.0.0.1 --port 8296 --ctx-size 196608 --max-concurrent 1`. The second start adds `--drafter DRAFT`.
- **Requests.** One user, streamed, reasoning effort low, 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, and the server counted 0 cached tokens on every one.
- **Times.** 14 Dec 2026, 05:41 to 06:29 SGT for MTP and 06:34 to 06:50 SGT for DFlash2. A disk copy to an outside drive ran beside both.
- **Runs.** MTP `94fb81db29ba`. DFlash2 `41622d5ba573`.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 94 of 94 speed rows, which is 80 timed runs and 14 warm-ups.
- **The replies hold some thinking.** At 4K it was 1 to 143 tokens of 512. Two mixed-text replies, one at 32K and one at 128K, were thinking to the end, and another at 32K nearly so.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/76_glm53_flash_oq8_mlxserve_26124` prints the median and range.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- A second start, drafts switched off, and DFlash2 past 4K.
- This pack on oMLX, the engine it was made for.

## Credit

mlx-serve is by [ddalcu](https://github.com/ddalcu). The 8-bit pack is from [mlx-community](https://huggingface.co/mlx-community) in the oQ format of [oMLX](https://github.com/jundot/omlx). The draft model is by incoai. The model is Z.ai's. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
