# Finding 87. Muse Glimmer 1.5 30B at 6 bits writes 78.4 to 82.5 tok/s on oMLX 0.8.8, where 0.8.7 wrote 56.9 the same hour

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Muse Glimmer 1.5 is Meta's 30B model, and a 6-bit copy of it is my pick for a 96 GB Mac, on the DeepSWE score Meta's card gives the model. oMLX shipped version 0.8.8 on 21 Dec. I ran the old and the new version back to back on the same files. The new one writes faster. A closer 8-bit copy is still a little too slow to recommend.

**Xylolabs' 6-bit MLX pack of Muse Glimmer 1.5 30B wrote mixed text at 82.5 and 78.4 tok/s on two starts of oMLX 0.8.8, with a 4K prompt and Meta's DFlash-2 draft model. oMLX 0.8.7 wrote 56.9 on the same pack and the same prompts seven minutes earlier. 82.5 / 56.9 = 1.45. That is 2.4 to 2.5 times `mlx-lm` 0.32.2, which wrote 32.6 on the same pack on 21 Dec with no draft model. At 32K and 128K prompts 0.8.8 wrote 58.4 and 52.0 tok/s. The 8-bit pack wrote 48.1 and 63.6 on two 0.8.8 starts, so it does not yet hold 50. The author's KL is 0.0042 for the 6-bit pack and 0.0012 for the 8-bit, against Meta's BF16. Peak memory was 30.6 GiB at 4K and 35.2 GiB at 128K. The middle of 5 runs a cell. Mac Studio M5 Ultra 512 GB, max fans, one user, 22 Dec 2026.**

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 6-bit on oMLX 0.8.8 with DFlash. Prefill on the left is 1,827.9 tok/s at 4K, 1,904.1 at 32K and 1,617.1 at 128K. Decode on the right is 78.4 tok/s at 4K, 58.4 at 32K and 52.0 at 128K. Each side has its own scale.](chart_mixed.png)

The chart shows the mixed text rows of the 6-bit pack on oMLX 0.8.8. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Xylolabs 6-bit, a tier C pack, on oMLX 0.8.8, replies of 512 tokens.

| Prompt | Effort xhigh (own sampler, mixed text) | Effort xhigh (own sampler, code) | Effort xhigh (greedy, code) |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: 1,827.9 tok/s<br>Decode: 78.4 tok/s<br>n = 5 | Prefill: 1,807.5 tok/s<br>Decode: 85.6 tok/s<br>n = 5 | Prefill: 1,818.5 tok/s<br>Decode: 100.9 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 1,904.1 tok/s<br>Decode: 58.4 tok/s<br>n = 5 | Prefill: 1,889.4 tok/s<br>Decode: 70.1 tok/s<br>n = 5 | Prefill: 1,883.7 tok/s<br>Decode: 63.5 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,617.1 tok/s<br>Decode: 52.0 tok/s<br>n = 5 | Prefill: 1,619.8 tok/s<br>Decode: 56.0 tok/s<br>n = 5 | Prefill: 1,619.8 tok/s<br>Decode: 26.0 tok/s<br>n = 5 |

The same pack at reasoning effort low.

| Prompt | Effort low (own sampler, mixed text) | Effort low (own sampler, code) |
|---|---|---|
| **4K** (`4,096`) | Prefill: 1,836.5 tok/s<br>Decode: 61.5 tok/s<br>n = 5 | Prefill: 1,831.2 tok/s<br>Decode: 70.4 tok/s<br>n = 5 |

Replies of up to 2,048 tokens.

| Prompt | Effort xhigh (greedy, code) |
|---|---|
| **1K** (`1,024`) | Prefill: 1,415.6 tok/s<br>Decode: 109.0 tok/s<br>n = 5 |
| **4K** (`4,096`) | Prefill: 1,821.6 tok/s<br>Decode: 89.8 tok/s<br>n = 5 |

- Each figure is the middle of 5 timed runs. Greedy is temperature 0. The own sampler is the one on Meta's card, temperature 1.0, top-p 0.95 and top-k 64.
- **Five starts carry the table.** Run `e1c4f20bad14` holds 4K and the long replies. Run `d0a086dc2257` holds 32K. Runs `a2a2ffb1a45d`, `e8af05fe97bb` and `39273cc97623` hold one 128K cell each, mixed text, code and greedy code. oMLX's prompt cache grows by about 39 GiB for every six 128K requests, so I gave each 128K cell its own start and cleared the cache between them.
- **Treat the 4K mixed figure as 78.4 to 82.5 tok/s.** The table's start wrote 78.4, range 65.2 to 98.6. The start before it wrote 82.5.
- **Greedy code still falls as the prompt grows,** 100.9, 63.5 and 26.0 tok/s at 4K, 32K and 128K. Code with Meta's sampler wrote 56.0 at 128K.
- **128K mixed text is 52.0 tok/s,** range 48.0 to 66.9. The first token of a 128K reply came after about 76.3 s.

## oMLX 0.8.7 against 0.8.8, back to back

ELI5: Two starts of the same setup can differ by more than a new version changes. So I ran the old and the new version in turn, on the same prompts, inside one hour.

Mixed text, 4K prompt, 512-token replies, effort xhigh, DFlash on, n = 5 a start, all on 22 Dec 2026.

| 6-bit pack, tier C, KL 0.0042 | Run | Prefill | Decode | Range |
|---|---|---|---|---|
| oMLX 0.8.7, 04:49 SGT | `bafd3f6e95de` | 1,790.5 tok/s | 56.9 tok/s | 55.1 to 66.9 |
| oMLX 0.8.8, 04:56 SGT | `d3c71f294175` | 1,814.6 tok/s | 82.5 tok/s | 59.8 to 95.2 |
| oMLX 0.8.8, 05:02 SGT, the table's start | `e1c4f20bad14` | 1,827.9 tok/s | 78.4 tok/s | 65.2 to 98.6 |

| 8-bit pack, tier C, KL 0.0012 | Run | Prefill | Decode | Range |
|---|---|---|---|---|
| oMLX 0.8.7, 04:21 SGT | `19cd7aa1011c` | 1,795.1 tok/s | 46.6 tok/s | 42.8 to 58.7 |
| oMLX 0.8.8, 04:29 SGT | `708be6d3e236` | 1,858.3 tok/s | 48.1 tok/s | 47.1 to 68.3 |
| oMLX 0.8.7, 04:35 SGT | `8d0af04262c4` | 1,826.1 tok/s | 48.7 tok/s | 45.9 to 58.6 |
| oMLX 0.8.8, 04:42 SGT | `e061abf1b485` | 1,088.2 tok/s | 63.6 tok/s | 52.4 to 83.9 |

- **6-bit.** 82.5 / 56.9 = 1.45 and 78.4 / 56.9 = 1.38. On 21 Dec two 0.8.7 starts of this pack wrote 58.0 and 69.9 tok/s (finding 86). Both 0.8.8 starts are above all three 0.8.7 starts.
- **8-bit.** The mean of the two 0.8.8 starts over the mean of the two 0.8.7 starts is (48.1 + 63.6) / (46.6 + 48.7) = 1.17. One 0.8.8 start is level with 0.8.7 and one is well above it.
- **The 8-bit pack does not hold 50 tok/s.** I wrote the rule before the runs. It had to write 50.0 or more on both 0.8.8 starts. It wrote 48.1 on one. With its 46.1 of 21 Dec that is five starts, four of them under 50.
- **The fast 8-bit start read the prompt more slowly.** Run `e061abf1b485` had a prefill of 1,088.2 tok/s where the other 8-bit starts read about 1,858. I do not know why one start differs.
- **So the 6-bit pack stays my pick for a 96 GB or 256 GB Mac,** now on 0.8.8.

## Against the baseline

ELI5: `mlx-lm` is Apple's own reference server. It read the same 6-bit files with no draft model.

| 6-bit pack, tier C, 4K prompt | Mixed text | Code, own sampler | Greedy code |
|---|---|---|---|
| `mlx-lm` 0.32.2 on MLX 0.32.5, 21 Dec, run `5d88699a9f8a` | 32.6 tok/s | 32.4 tok/s | 32.8 tok/s |
| oMLX 0.8.8, DFlash on, 22 Dec, run `e1c4f20bad14` | 78.4 tok/s | 85.6 tok/s | 100.9 tok/s |
| Times `mlx-lm` | 2.40 | 2.64 | 3.08 |

- **Each multiple is oMLX's decode over `mlx-lm`'s.** 78.4 / 32.6 = 2.40. 85.6 / 32.4 = 2.64. 100.9 / 32.8 = 3.08.
- **The baseline is a day older.** I did not rerun `mlx-lm` on 22 Dec. Its version and the files are unchanged.
- **The draft model was attached on every start,** by the server log. Over run `e1c4f20bad14` it accepted 22,402 of 27,701 drafted tokens, 80.9%, and wrote 4.4 tokens a pass.

## Memory and heat

| Prompt | Peak memory | Run |
|---|---|---|
| 4K | 30.6 GiB | `b4d664de4614` |
| 32K | 30.9 GiB | `d4b2b8b4345e` |
| 128K | 35.2 GiB | `49bb31b4e15d` |

- **How I counted.** A fresh server for each size and one request. App plus wired plus compressed memory from `vm_stat` once a second, less the 30.5 to 30.6 GiB in use before each start.
- **The growth is 0.036 GiB for every 1K tokens of prompt.**
- **Through a whole 4K start the peak was 30.5 GiB for the 6-bit pack and 38.9 to 40.5 GiB for the 8-bit pack,** with a warm-up, 5 timed runs and two test questions on one server.
- **Fans were held at maximum.** The GPU did not throttle in any start.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.8, commit `9e7ef070`, the newest stable release, and 0.8.7, commit `70b48f6a`. Both built from the tagged source with their custom kernels.
- **Weights, tier C.** [Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit) at `4d510535`, 24.7 GiB, and [Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit) at `5edcf015`, 31.2 GiB. Tier C is my own download label for a repack by someone who is neither the model's maker nor the engine's author.
- **Draft model.** [meta-models/Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant) at `f8417c12`, 5.2 GiB, set as the DFlash draft model.
- **Settings.** The same settings file on both versions. DFlash on, verify mode and draft packing at each version's own defaults, MTP off, INT8 prefill off. No line of any server log names INT8 or A8 prefill. oMLX takes no context setting.
- **KL.** The author's, against Meta's BF16 at `4bc2b405`, over 81,920 tokens. Source, [BENCHMARKS.md on the pack](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit/blob/main/BENCHMARKS.md).
- **Requests.** One user, streamed, reasoning effort sent with every request, 5 timed runs a cell after a warm-up. The server counted 0 cached tokens on every timed prompt.
- **Times.** 22 Dec 2026, 04:21 to 06:28 SGT.
- **Serve.** `omlx serve --model-dir MODELS --base-path SETTINGS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --no-hf-cache --headless`.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need a Mac with 48 GB of memory or more, about 35 GiB of free space, [uv](https://docs.astral.sh/uv/), git, and Xcode with its Metal toolchain.

Install the version I ran.

```bash
git clone --depth 1 --branch v0.8.8 https://github.com/jundot/omlx omlx-0.8.8
uv venv --python 3.11 omlx-env
OMLX_WITH_CUSTOM_KERNEL=1 CMAKE_ARGS="-DPython_EXECUTABLE=$PWD/omlx-env/bin/python" uv pip install --python omlx-env/bin/python ./omlx-0.8.8
```

Fetch the weights and the draft model I ran.

```bash
uvx --from huggingface_hub hf download Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit --revision 4d5105356f266aca3e8eef09b864081a5dd24014 --local-dir models/glimmer-6bit
uvx --from huggingface_hub hf download meta-models/Muse-Glimmer-1.5-30B-assistant --revision f8417c127ef82fd30337acd210ea2a89c9f9f65c --local-dir models/glimmer-assistant
```

Write the model's settings. This makes a new folder, so any oMLX settings you already have stay as they are.

```bash
mkdir -p omlx-glimmer
cat > omlx-glimmer/model_settings.json <<EOF
{"version": 4, "models": {"glimmer-6bit": {"temperature": 1.0, "top_p": 0.95, "top_k": 64, "dflash_enabled": true, "dflash_draft_model": "$PWD/models/glimmer-assistant", "mtp_enabled": false, "a8_prefill_enabled": false}}}
EOF
```

Start the server.

```bash
omlx-env/bin/omlx serve --model-dir models --base-path omlx-glimmer --host 127.0.0.1 --port 8000 --max-concurrent-requests 1 --no-hf-cache --headless
```

Send one request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "glimmer-6bit", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 2048, "temperature": 1.0, "top_p": 0.95, "top_k": 64, "reasoning_effort": "xhigh"}' | python3 -m json.tool
```

- **Read the speed.** `generation_tokens_per_second` in the `usage` block is decode, by the server's own clock. Mine in this finding are by my client's clock.
- **The model thinks first.** Give it room, since a low `max_tokens` cuts it off before the answer. Send `"reasoning_effort": "low"` for a quicker reply.
- **Long prompts fill the disk.** oMLX keeps prompt cache pages under the settings folder, about 39 GiB for every six 128K requests here.
- **What I tried.** My own runs used the oMLX I had built and the weights I already had, with these settings. I did not run the install, fetch or settings lines as written here. They are a shorter form of my own build.
- **Expect a different figure from one short request.** My tables use prompts of 1K to 128K tokens, the middle of 5 runs, and fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 131 of 131 speed rows, which is 110 timed runs and 21 warm-ups.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/87_muse_glimmer15_omlx_088` prints the median and range.

## What I did not verify

- Why starts differ. One setup wrote 48.1 and 63.6 tok/s on two starts, so a single start of either version proves little. The 6-bit result rests on two 0.8.8 starts against one 0.8.7 start today and two on 21 Dec.
- Which change in 0.8.8 made the difference. I compared the two releases as built, not their parts.
- The KL. Both figures are the author's, measured on another machine over 512-token chunks.
- The 74.1 on DeepSWE v1.1. It is Meta's figure for its own BF16 files. Nobody has scored either pack on it.
- Whether the answers are right. I read none of the timed replies. The server answered two test questions correctly at every start.
- Images, replies with no limit, and several users at once.

## Credit

oMLX is by [jundot](https://github.com/jundot). `mlx-lm` is by Apple's MLX team. The 6-bit and 8-bit packs are by [Xylolabs](https://huggingface.co/Xylolabs). Muse Glimmer 1.5 and its DFlash-2 draft model are by Meta. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
