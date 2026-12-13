# Finding 75. GLM-5.3 Flash EXLR8 on Tessera, a closer copy of the model at 67.2 tok/s on greedy code

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Kindling AI makes an engine called Tessera and a compressed format called EXLR8. Their recipe for a Mac Studio picks the highest-quality version by itself when the Mac has 512 GB. I ran that recipe on the same harness and prompts as every other engine here, at 4K, 32K and 128K prompts.

**Tessera 0.7.6 with Kindling AI's own recipe wrote GLM-5.3 Flash EXLR8 bit429 at 67.2, 62.6 and 71.8 tok/s on greedy code at 4K, 32K and 128K prompts, and at 53.4, 48.5 and 46.5 tok/s with the recipe's sampler on mixed text. It read a cold prompt at about 1,190 to 1,360 tok/s, so a 128K prompt reached its first token in about 103 s. The pack's published KL is 0.0439 against BF16. Temperature 0 did not always repeat itself, and 29 of 50 fixed prompts gave the same answer five times out of five. Peak memory 185.7 GiB. The middle of 5 runs from one start. Mac Studio M5 Ultra 512 GB, max fans, one user, 14 Dec 2026.**

![Two-sided bar chart, mixed text only. GLM-5.3 Flash EXLR8 bit429 on Tessera 0.7.6, one Mac Studio M5 Ultra 512 GB, the middle of 5 runs a bar. Prefill on the left is 1,211.8 tok/s at 4K, 1,351.7 at 32K and 1,185.5 at 128K. Decode on the right is 53.4, 48.5 and 46.5 tok/s. Each side has its own scale.](chart_mixed.png)

The chart shows the mixed text rows only. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | Tessera 0.7.6 (greedy, code) | Tessera 0.7.6 (recipe's sampler, code) | Tessera 0.7.6 (recipe's sampler, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 5` | Prefill: 1,287.9 tok/s<br>Decode: 67.2 tok/s | Prefill: 1,216.5 tok/s<br>Decode: 70.4 tok/s | Prefill: 1,211.8 tok/s<br>Decode: 53.4 tok/s |
| **32K** (`32,768`) `n = 5` | Prefill: 1,361.9 tok/s<br>Decode: 62.6 tok/s | Prefill: 1,333.0 tok/s<br>Decode: 63.8 tok/s | Prefill: 1,351.7 tok/s<br>Decode: 48.5 tok/s |
| **128K** (`131,072`) `n = 5` | Prefill: 1,187.8 tok/s<br>Decode: 71.8 tok/s | Prefill: 1,191.6 tok/s<br>Decode: 66.5 tok/s | Prefill: 1,185.5 tok/s<br>Decode: 46.5 tok/s |

Replies of up to 2,048 tokens.

| Prompt (`n`) | Tessera 0.7.6 (greedy, code) |
|---|---|
| **1K** (`1,024`) `n = 5` | Prefill: 703.5 tok/s<br>Decode: 82.7 tok/s |
| **4K** (`4,096`) `n = 5` | Prefill: 1,285.9 tok/s<br>Decode: 83.9 tok/s |

- Each figure is the middle of 5 timed runs from one start. Greedy is temperature 0. No cell is bold, because there is one setup.
- **Why greedy code wrote faster at 128K than at 32K.** More of the drafted words were accepted. Each pass of the model yielded 4.27 tokens at 128K against 3.53 at 32K, the middle of 5 replies. The pass itself was slower at 128K, 59.4 ms against 56.6 ms. Each size has its own five prompts and the ranges overlap, 61.5 to 81.6 tok/s against 57.2 to 78.0, so I do not read it as a gain from longer context.
- **The recipe's sampler is not the maker's.** Kindling AI locks temperature 0.8, top-p 0.95, top-k 40 and min-p 0.05. The model's own file says temperature 1.0 and top-p 0.95.

## Quality beside speed

ELI5: A compressed model drifts from the original. KL divergence measures how far, and lower is closer. Kindling AI measured this pack and the TensorFold 4-bit pack on the same text against the same BF16 reference, so these two KL figures can be compared.

| Setup | Published KL against BF16 | Decode, greedy code, 4K, 32K, 128K | Prefill, greedy code, 4K, 32K, 128K |
|---|---|---|---|
| EXLR8 bit429 on Tessera 0.7.6, this finding | 0.0439 | 67.2, 62.6, 71.8 | 1,287.9, 1,361.9, 1,187.8 |
| TensorFold's 4-bit pack on TensorFold 1.4.2, [finding 71](../71_glm53_flash_long_prompts) | 0.119 | 100.4, 94.7, 99.4 | about 2,000 at all three |

- **The EXLR8 pack is closer to the original and slower here.** Its KL is 0.37 of the 4-bit pack's, 0.0439 over 0.119. It wrote greedy code at 0.67 of the speed at 4K, 67.2 over 100.4.
- **What differs.** Engine, weights, sampler and reply kind. Tessera's replies open with a short stretch of thinking and the TensorFold run had thinking off. The TensorFold figures are from 13 Dec, the middle of 10 runs.
- Both KL figures are Kindling AI's, who also made the EXLR8 pack. I have not measured either. [Their chart](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera) covers 65,504 token positions.

## Does temperature 0 repeat itself

ELI5: I send 50 fixed short prompts at temperature 0, five times each. An engine that is fully repeatable gives the same answer all five times.

- **29 of 50 prompts gave one answer on all five tries.** On the other 21 at least one try differed.
- **It is not a warm cache.** The server counted 0 cached tokens on all 250 requests. On 18 of the 21, tries after the first also differed from each other.
- I did not find the cause. The recipe turns on adaptive drafting, and I did not run with it off.

## What the replies were

- **Each reply is some thinking and then the answer.** The recipe serves reasoning effort low. At 4K a 512-token reply held 1 to 70 thinking tokens.
- **Three mixed-text replies were thinking to the end,** two at 32K and one at 128K.
- **Long greedy replies often stopped by themselves.** 8 of 10 with a 2,048-token limit ended early.
- **Every row is good.** 65 of 65 speed rows, which is 55 timed runs and 10 warm-ups.

## Memory and heat

- **Peak memory.** 179.8 GiB through the 4K mixed test and 185.7 GiB through 128K, less the 19.0 GiB in use before the start. `vm_stat` once a second, app plus wired plus compressed memory.
- **Fans were held at maximum.** The GPU did not throttle in this start.

## The setup

- **Engine.** [Tessera](https://github.com/kindlingai/tessera) 0.7.6, tag commit `76a718db`, the release's own macOS binary, checked by SHA-256 and by GitHub's build attestation. The recipe asks for 0.7.4 or later.
- **Recipe.** [kindlingai/recipes](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera) at `c69d3bbb`, profile bit429, the one it picks on a 512 GB Mac. 1M context, 8 slots, a 2M-token BF16 cache, adaptive DFlash2 drafts.
- **What I changed.** It listens on 127.0.0.1, not on every address. The weights and the draft model load from local folders, so I took the draft model's Hub line out of the recipe file. The whole server ran in a sandbox with no internet. `tesserax size` gave the recipe's own 212.9 GB.
- **Weights.** [kindlingai/glm-5.3-flash-exlr8-k2-k3-k4](https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4) at `8e1c3b7d`, the 185 files of the bit429 tier, 168.4 GiB. Draft model [incoai/GLM-5.3-Flash-DFlash2](https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2) at `6cc6c481`.
- **Serve.** `tesserax --recipe RECIPE --profile bit429 --model WEIGHTS serve --draft DRAFT --max-model-len 1048576 --slots 8 --host 127.0.0.1 --port 8298`
- **Requests.** One user, streamed, 5 timed runs a cell after a warm-up. A random session line goes ahead of each timed prompt, and the server counted 0 cached tokens on every timed run. It counted 3,259 to 4,326 tokens for a 4K prompt, 25,821 to 37,500 for 32K and 117,892 to 129,147 for 128K.
- **Times.** 14 Dec 2026, 04:39 to 05:36 SGT. A download ran beside the first minutes, then a disk copy. In [finding 71](../71_glm53_flash_long_prompts) a download did not move the figures.
- **Run.** `706843deefc6`.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/75_tessera_glm53_flash_exlr8` prints the median and range.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- A second start, a run with nothing beside it, and drafts switched off.
- More than one user, which the recipe's 8 slots are built for.

## Credit

Tessera, the EXLR8 weights and the recipe are by [Kindling AI](https://github.com/kindlingai). The draft model is by incoai. The model is Z.ai's.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
