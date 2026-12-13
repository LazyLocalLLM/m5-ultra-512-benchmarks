# Finding 72. Qwen3.8 Flash Next 4-bit writes about 195 tok/s at a 128K prompt on TensorFold 1.4.2

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Qwen3.8 Flash Next is the fastest text model on this bench. Its rows so far used 1K and 4K prompts. Here it runs at 4K, 32K and 128K prompts on TensorFold 1.4.2, to see whether the speed holds when the prompt is long. It does.

**TensorFold 1.4.2 wrote Qwen3.8 Flash Next 4-bit at 203.7, 188.1 and 195.3 tok/s on greedy code at 4K, 32K and 128K prompts, and at 152.7, 148.8 and 148.8 tok/s with the model's own sampler on mixed text. It read a 32K or 128K prompt at about 4,300 to 4,540 tok/s, so a cold 128K prompt reached its first token in about 30.4 s. Peak memory was 132.7 GiB. Each figure is the middle of 10 runs over two passes. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off, 13 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.4.2 (non-greedy, code) | TensorFold 1.4.2 (non-greedy, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 3,726.3 tok/s<br>Decode: 203.7 tok/s | Prefill: 3,807.2 tok/s<br>Decode: 186.0 tok/s | Prefill: 4,046.1 tok/s<br>Decode: 152.7 tok/s |
| **32K** (`32,768`) `n = 10` | Prefill: 4,463.7 tok/s<br>Decode: 188.1 tok/s | Prefill: 4,476.7 tok/s<br>Decode: 199.3 tok/s | Prefill: 4,536.7 tok/s<br>Decode: 148.8 tok/s |
| **128K** (`131,072`) `n = 10` | Prefill: 4,471.4 tok/s<br>Decode: 195.3 tok/s | Prefill: 4,436.4 tok/s<br>Decode: 180.0 tok/s | Prefill: 4,303.2 tok/s<br>Decode: 148.8 tok/s |

- Each figure is the middle of 10 timed runs, 5 from each of two passes on the same day. Greedy is temperature 0. Non-greedy is the model's own sampler.
- No cell is bold, because there is one setup.

## What the rows say

- **The speed holds out to 128K.** Greedy code reads 203.7, 188.1 and 195.3 tok/s. Mixed text reads 152.7, 148.8 and 148.8.
- **Read those as level.** The spread inside a cell is wide, 162.3 to 215.8 tok/s on greedy code at 128K, and the two passes differ by 0.88 to 1.10 times on the code cells.
- **Prefill is faster at long prompts than at 4K.** About 3,700 to 4,050 tok/s at 4K and about 4,300 to 4,540 at 32K and 128K. The first token came at 1.2 s for a 4K prompt, 7.5 s for 32K and 30.4 to 31.6 s for 128K.
- **Every prompt was read cold.** The server counted at most 2 cached tokens on a timed run. It counted 3,532 to 4,945 tokens for a 4K prompt, 28,837 to 41,734 for 32K and 130,934 to 145,317 for 128K.
- **Every reply was answer text** and ran to its 512-token limit.
- **Every row is good.** 108 of 108 speed rows, which is 90 timed runs and 18 warm-ups.

## Two passes

| Greedy code, tok/s | Pass 1, beside a disk copy | Pass 2, alone | Pass 2 over pass 1 |
|---|---|---|---|
| 4K | 202.7 | 205.8 | 1.02 |
| 32K | 188.4 | 187.7 | 1.00 |
| 128K | 196.5 | 172.3 | 0.88 |

- Figures are the middle of 5 runs.
- **Pass 1 ran while another model's 426 GiB pack was being copied onto the Mac's disk.** Pass 2 ran with nothing else on the Mac.
- **I see no sign the copy slowed it.** The pass beside the copy was the faster one at 128K. Mixed text agreed within 0.99 to 1.01 times at every size.
- So I pooled the two passes for the table above.

## Heat

- **Fans were held at maximum** for both starts.
- **The GPU still throttled.** 48.3% of the sensor readings in pass 1 and 25.8% in pass 2, beginning 4 to 6 minutes in. A 128K prompt holds the GPU at full load for about half a minute a request.
- The speeds above include it. The 4K rows were measured last, after the throttling began, and are close to the page's figures for this pack, 152.7 against 157.9 tok/s on mixed text. So I cannot see it in the speeds.

## Memory

- **Peak 132.7 GiB.** Used memory less the use just before the server started, over the whole start with all three prompt sizes. Pass 1 read 132.6 and pass 2 read 132.7. The weights are 105.5 GiB.
- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The same method as [finding 51](../51_peak_memory).

## The summary page

- **No cell moves.** The page's line for this pack is TensorFold 1.4.1 from [finding 57](../57_tensorfold_141_refresh), which ran two starts with the page's full set of tests. This finding adds rows at longer prompts on 1.4.2.
- The 4K mixed-text figure here, 152.7 tok/s, sits beside the page's 157.9.

## The setup

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.4.2, tag v1.4.2 at release commit `4781e283`, from the project's Homebrew tap.
- **Serve line.** `tensorfold serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 262144 --parallel 1 --vision --prompt-cache-gib 8 --temperature 0 --no-update-check`. This is the setup of the page's line for this pack. Each request sets its own sampler.
- **Weights.** [TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP](https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-MLX-4bit-MTP) at `2b170fa6`, 105.5 GiB, with its built-in drafts on.
- **One start a pass,** 128K first, then 32K, then 4K.
- **Requests.** One user, streamed, thinking switched off. Greedy, temperature 0, for greedy code. The model's own sampler, temperature 1.0, top-p 0.95 and top-k 20, for new code and mixed text. 5 timed runs a cell after a warm-up, 512-token replies. A random session line goes ahead of each timed prompt.
- **Network** closed for the engine while it ran.
- **Times.** 13 Dec 2026. Pass 1, 15:21 to 15:36 SGT. Pass 2, 19:03 to 19:17 SGT.
- **Runs.** `da3140c1181d` and `3a535ab52d82`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Same prompt bodies as every model here.** Each run uses the seed target times 1,000 plus the run number.

## Check it yourself

- `rows.csv` holds every speed request of the 2 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/72_qwen38_flash_next_long_prompts` prints the median and range of each run.

## What I did not verify

- Whether the answers are right. I read none of them.
- The TFQ3 pack of this model, and other engines, at these prompt sizes.
- Prompts past 128K. This build's context goes to 262,144 here and the model's own goes further.
- Replies longer than 512 tokens at these sizes, and more than one user.
- Why the GPU throttled at maximum fans.

## Credit

TensorFold and this pack are by [@ashxhart](https://x.com/ashxhart). Qwen3.8 Flash Next is by Alibaba's Qwen team. If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
