# Finding 71. GLM-5.3 Flash 4-bit holds its speed out to a 128K prompt, on TensorFold 1.4.2 and on oMLX 0.8.5

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Most of my rows so far used 1K and 4K prompts. Real work often carries far longer ones. So I ran the two engines of GLM-5.3 Flash's 4-bit row at 4K, 32K and 128K prompts, on the same weights. Both write about as fast at 128K as at 4K. TensorFold writes faster. oMLX reads the prompt faster. One caution sits over the writing speeds. oMLX's replies were reasoning text and TensorFold's were answer text.

**TensorFold 1.4.2 with the DFlash2 draft model wrote GLM-5.3 Flash 4-bit at 100.4, 94.7 and 99.4 tok/s on greedy code at 4K, 32K and 128K prompts. oMLX 0.8.5 on the same weights wrote 84.3, 80.5 and 75.9. oMLX read the prompt faster, about 2,300 tok/s against about 2,000, so a cold 128K prompt reached its first token in 52.7 s on oMLX and 61.2 s on TensorFold. Peak memory was 181.7 GiB on TensorFold and 178.2 GiB on oMLX. The two did not write the same kind of text. I asked both for no thinking, and oMLX sent reasoning text anyway while TensorFold sent answer text. Each figure is the middle of 10 runs over two passes. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off, 13 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.2, DFlash2 (greedy, code) | TensorFold 1.4.2, DFlash2 (non-greedy, code) | TensorFold 1.4.2, DFlash2 (non-greedy, mixed text) | oMLX 0.8.5 (greedy, code) | oMLX 0.8.5 (non-greedy, code) | oMLX 0.8.5 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 2,000.5 tok/s<br>**Decode: 100.4 tok/s** | Prefill: 2,037.7 tok/s<br>**Decode: 89.7 tok/s** | Prefill: 2,034.0 tok/s<br>Decode: 85.1 tok/s | **Prefill: 2,274.5 tok/s**<br>Decode: 84.3 tok/s | **Prefill: 2,279.7 tok/s**<br>Decode: 82.1 tok/s | **Prefill: 2,340.8 tok/s**<br>Decode: 81.7 tok/s |
| **32K** (`32,768`) `n = 10` | Prefill: 1,979.8 tok/s<br>**Decode: 94.7 tok/s** | Prefill: 1,990.4 tok/s<br>**Decode: 87.6 tok/s** | Prefill: 1,990.5 tok/s<br>Decode: 84.9 tok/s | **Prefill: 2,348.9 tok/s**<br>Decode: 80.5 tok/s | **Prefill: 2,354.5 tok/s**<br>Decode: 78.8 tok/s | **Prefill: 2,375.2 tok/s**<br>Decode: 79.8 tok/s |
| **128K** (`131,072`) `n = 10` | Prefill: 1,997.0 tok/s<br>**Decode: 99.4 tok/s** | Prefill: 1,932.4 tok/s<br>**Decode: 87.6 tok/s** | Prefill: 1,926.9 tok/s<br>**Decode: 85.5 tok/s** | **Prefill: 2,313.0 tok/s**<br>Decode: 75.9 tok/s | **Prefill: 2,269.1 tok/s**<br>Decode: 77.8 tok/s | **Prefill: 2,256.7 tok/s**<br>Decode: 72.3 tok/s |

- Each figure is the middle of 10 timed runs, 5 from each of two passes on the same day. Greedy is temperature 0. Non-greedy is the model's own sampler.
- **Bold** marks a setup that led the other by at least 1.05 times in at least 15 of 20 pairs. No bold means I call that cell level.
- A pair is one prompt body on one TensorFold pass against the same prompt body on one oMLX pass.

## Two kinds of reply

- **I asked both engines for no thinking.** TensorFold wrote answer text, with 0 thinking tokens on all 90 timed runs. oMLX wrote reasoning text, with all 512 tokens of every reply counted as thinking, on all 90.
- **This is the same as [finding 64](../64_glm53_flash_omlx_085),** which found it on this pack with oMLX 0.8.5 and 0.8.1. The summary page marks the oMLX row as reasoning for that reason.
- **So the decode columns compare tokens of two kinds.** Both are the model writing 512 tokens after the same prompt, at the speed a user would see. But a draft model may guess reasoning text and answer text with different success, so I cannot say the gap would be the same on like text.
- **The prefill columns are not touched by this.** The prompt is read before any reply begins.

## What the rows say

- **Neither engine slows down as the prompt grows.** TensorFold's greedy code reads 100.4, 94.7 and 99.4 tok/s from 4K to 128K. oMLX's reads 84.3, 80.5 and 75.9, which is 0.90 times its 4K figure at 128K.
- **TensorFold writes code faster at every size.** 1.17, 1.18 and 1.29 times oMLX on greedy code, and 1.10 to 1.11 times on new code with the own sampler. It was the faster one in 116 of 120 of those pairs.
- **Mixed text is closer.** 85.1 against 81.7 tok/s at 4K and 84.9 against 79.8 at 32K, which I call level. At 128K TensorFold leads, 85.5 against 72.3, in 17 of 20 pairs.
- **oMLX reads the prompt faster at every size.** About 2,257 to 2,375 tok/s against about 1,927 to 2,038, in 180 of 180 pairs. TensorFold's read is 0.84 to 0.88 times oMLX's.
- **So which is quicker depends on the reply.** At a 128K prompt oMLX's first token comes 8.5 s sooner, 52.7 s against 61.2 s. TensorFold then writes 512 tokens of greedy code in about 5.1 s against about 6.7 s. A long prompt with a short reply favours oMLX, and a long reply favours TensorFold.
- **Every prompt was read cold.** The server counted 0 cached tokens on every timed run. It counted 3,262 to 4,329 tokens for a 4K prompt, 25,818 to 37,500 for 32K and 117,890 to 129,149 for 128K.
- **Every row is good.** 216 of 216 speed rows, which is 180 timed runs and 36 warm-ups. One TensorFold reply of new code stopped by itself at 124 tokens. The rest ran to the 512-token limit.

## Two passes, one beside a large download

ELI5: The first pass ran while another model's 442 GiB pack was downloading at up to 170 MiB/s. I ran the whole thing again with nothing else on the Mac, to see whether the download had moved the numbers.

| Engine and prompt | Greedy code, beside the download | Greedy code, alone | Alone over beside |
|---|---|---|---|
| TensorFold, 4K | 99.1 | 101.7 | 1.03 |
| TensorFold, 32K | 95.8 | 93.5 | 0.98 |
| TensorFold, 128K | 100.2 | 98.6 | 0.98 |
| oMLX, 4K | 85.9 | 82.8 | 0.96 |
| oMLX, 32K | 80.9 | 80.2 | 0.99 |
| oMLX, 128K | 75.8 | 76.5 | 1.01 |

- Figures are tok/s, the middle of 5 runs.
- **The download did not move the decode figures.** Over all 18 cells the pass run alone read 0.96 to 1.06 times the pass beside the download.
- **Prefill agreed too.** oMLX's read 0.99 to 1.01 times. TensorFold's read 0.94 to 1.00 times, a little lower when run alone.
- So I pooled the two passes for the table above.

## Heat

- **Fans were held at maximum** for every start.
- **The long prompts still throttled the GPU.** The sensor log read throttling in 11.5% and 63.3% of TensorFold's two starts, and in 39.8% and 45.0% of oMLX's two 128K starts. It began 4 to 10 minutes in. oMLX's 32K and 4K starts read none.
- **The pass with more throttling was the one run alone,** so the download is not what caused it. A 128K prompt keeps the GPU at full load for about a minute a request.
- **I could not see it in the speeds.** TensorFold's two starts differ by 0.98 to 1.03 times on decode with 11.5% against 63.3% throttled. The speeds above include it.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Peak less before, pass 1, GiB | Peak less before, pass 2, GiB |
|---|---|---|
| TensorFold, one start for all three sizes | 181.1 | 181.7 |
| oMLX, 128K start | 178.2 | 177.1 |
| oMLX, 32K start | 175.7 | 175.4 |
| oMLX, 4K start | 174.7 | 174.3 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The same method as [finding 51](../51_peak_memory).
- **A 128K prompt costs oMLX about 3 GiB over a 4K one,** 3.5 on the first pass and 2.8 on the second. The weights are 169.3 GiB.
- TensorFold was started with a context of 196,608 and kept one server for all three sizes, so its figure is for the whole start.

## Quality

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | 0.119 against BF16, 65,504 tokens | Kindling AI's, not the pack author's. [Kindling AI's chart](https://github.com/kindlingai/recipes/tree/c69d3bbb1db0040ea77e6b41c025841d5baa9b1b/glm-5.3-flash/mac-studio/1x/exlr8-tessera), read 14 Dec 2026 |

- Both engines read the same weight files. I did not compare their answers here. The timed prompts carry a new session line each time, so their replies are not the same input twice.

## The summary page

- **No cell moves.** This finding adds rows at longer prompts. The page's cells for this pack stay on findings [59](../59_tensorfold_142_refresh) and [64](../64_glm53_flash_omlx_085), which ran two starts with the page's full set of tests.
- The 4K figures here agree with those. TensorFold's greedy code reads 100.4 here and 98.2 there. oMLX's mixed text reads 81.7 here and 81.7 on the page.

## The setup

- **Engines.** [TensorFold](https://github.com/ashhart/TensorFold) 1.4.2, tag v1.4.2 at release commit `4781e283`, from the project's Homebrew tap. [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, on mlx 0.32.5, installed from its tagged source with the custom kernels built.
- **TensorFold serve line.** `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 196608 --parallel 1 --drafter DFLASH2`. This is the setup that leads the pack's row on the summary page, with the context raised from 131,072 so a 128K prompt fits.
- **oMLX serve line.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`. oMLX takes no context setting. `mtp_enabled` true at the default depth, `a8_prefill_enabled` false, `activation_fp16_enabled` false, burst mode `balanced`, the setup of finding 64.
- **Weights.** [TensorFold/GLM-5.3-Flash-MLX-4bit-MTP](https://huggingface.co/TensorFold/GLM-5.3-Flash-MLX-4bit-MTP) at `d2b17f52`, 169.3 GiB. Draft model for TensorFold, [incoai/GLM-5.3-Flash-DFlash2](https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2) at `6cc6c481`. oMLX used the pack's own draft head.
- **Starts.** TensorFold ran all three sizes in one start, 128K first. oMLX had a fresh start for each size, and its prompt cache was cleared after each.
- **Requests.** One user, streamed, thinking switched off. Greedy, temperature 0, for greedy code. The model's own sampler, temperature 1.0 and top-p 0.95, for new code and mixed text. 5 timed runs a cell after a warm-up, 512-token replies. A random session line goes ahead of each timed prompt.
- **Network** closed for the engines while they ran.
- **Times.** 13 Dec 2026. Pass 1, TensorFold 07:52 to 08:20 SGT and oMLX 08:25 to 09:00 SGT, beside the download and its file checks. Pass 2, TensorFold 12:42 to 13:12 SGT and oMLX 13:18 to 13:52 SGT, with nothing else of mine running.
- **Runs.** TensorFold `9eab85060524` and `fc6634483cbe`. oMLX at 128K `3fbd4a8fcf54` and `409b40c6329f`, at 32K `d7128e6b990b` and `dc890f6e251f`, at 4K `576b0d0d578c` and `877ff0e6db7d`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Same prompt bodies on both engines.** Each run uses the seed target times 1,000 plus the run number.
- **Pair ratio.** For one prompt body, TensorFold's figure on one pass over oMLX's on one pass. Two passes each give 20 pairs a cell.

## Check it yourself

- `rows.csv` holds every speed request of the 8 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/71_glm53_flash_long_prompts` prints the median and range of each run.

## What I did not verify

- Whether the answers are right, or the same on the two engines. I read none of them.
- oMLX writing answer text on this pack, which would make the decode pair like for like. I do not know a setting that gets it.
- TensorFold with its built-in MTP drafts at these sizes. This is the DFlash2 setup alone.
- Whether one TensorFold start for three sizes and three oMLX starts changes the comparison. oMLX's layout was chosen to keep its prompt cache off the disk floor.
- Why the GPU throttled at maximum fans, and whether a cooler room would change the 128K rows.
- Prompts between the three sizes or past 128K, replies longer than 512 tokens at these sizes, and more than one user.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). oMLX is by [@jundotkim](https://x.com/jundotkim). The DFlash2 draft model is by incoai. GLM-5.3 Flash is by Z.ai. If I have set either engine up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
