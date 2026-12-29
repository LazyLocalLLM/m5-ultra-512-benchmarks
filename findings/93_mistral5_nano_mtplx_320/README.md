# Finding 93. MTPLX 3.2.0 reads Mistral 5 Nano prompts 1.3 to 1.9 times as fast as mlx-serve 26.12.6, with 2 of 95 requests failed

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **WARNING. MTPLX 3.2.0 HAS A MEMORY FAULT ON THIS MODEL.** After a reply copies text from the prompt, it can write to a wrong place in memory. Some replies then stop with "non-finite logits", and the server can fail every request until it is restarted. It is reported as [youssofal/MTPLX issue 833](https://github.com/youssofal/MTPLX/issues/833). Starting it with `MTPLX_CONTEXT_COPY=0` avoided it in my tests. Every MTPLX row on this page ran without that switch.

ELI5: Mistral 5 Nano is Mistral's 95B model. In [finding 88](../88_mistral5_nano_mlxserve_26126/README.md) I ran it on mlx-serve. MTPLX added it in version 3.2.0, so I ran both on the same prompts on the same morning. MTPLX reads the prompt faster, most of all when it is long. It also failed twice, and I went looking for the reason.

**On new mixed text, MTPLX 3.2.0 read Mistral 5 Nano prompts at 5,275.1, 5,484.8 and 5,126.6 tok/s with 4K, 32K and 128K prompts, and mlx-serve 26.12.6 at 4,069.7, 3,977.3 and 2,700.4. 5,126.6 / 2,700.4 = 1.9 at 128K. MTPLX wrote at 100.8, 104.7 and 97.4 tok/s and mlx-serve at 98.4, 94.9 and 85.1. MTPLX also failed 2 of its 95 requests, both on one 4K prompt. That is a memory fault in this release, which I traced and reported as issue 833, so I will rerun these rows when a fix is out. MTPLX ran its author's Optimized Quality pack and mlx-serve ran Mistral's own files. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 29 Dec 2026.**

![Two-sided bar chart, mixed text on new prompts, Mistral 5 Nano, mlx-serve 26.12.6 against MTPLX 3.2.0. Prefill on the left is 4,069.7 and 5,275.1 tok/s at 4K, 3,977.3 and 5,484.8 at 32K, 2,700.4 and 5,126.6 at 128K. Decode on the right is 98.4 and 100.8 tok/s at 4K, 94.9 and 104.7 at 32K, 85.1 and 97.4 at 128K. Each side has its own scale. MTPLX failed 2 of 95 requests.](chart_mixed.png)

The chart shows mixed text on new prompts. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The leader is bold.

Mixed text, new prompts.

| Prompt | MTPLX 3.2.0 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,275.1** tok/s<br>Decode: **100.8** tok/s<br>n = 5 | Prefill: 4,069.7 tok/s<br>Decode: 98.4 tok/s<br>n = 5 | Prefill: 1.3 times<br>Decode: 1.0 times |
| **32K** (`32,768`) | Prefill: **5,484.8** tok/s<br>Decode: **104.7** tok/s<br>n = 5 | Prefill: 3,977.3 tok/s<br>Decode: 94.9 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.1 times |
| **128K** (`131,072`) | Prefill: **5,126.6** tok/s<br>Decode: **97.4** tok/s<br>n = 5 | Prefill: 2,700.4 tok/s<br>Decode: 85.1 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.1 times |

Code, new prompts.

| Prompt | MTPLX 3.2.0 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,440.3** tok/s<br>Decode: **105.0** tok/s<br>n = 5 | Prefill: 4,112.8 tok/s<br>Decode: 101.4 tok/s<br>n = 5 | Prefill: 1.3 times<br>Decode: 1.0 times |
| **32K** (`32,768`) | Prefill: **5,507.6** tok/s<br>Decode: **107.2** tok/s<br>n = 5 | Prefill: 3,953.5 tok/s<br>Decode: 94.2 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.1 times |
| **128K** (`131,072`) | Prefill: **5,124.8** tok/s<br>Decode: **98.6** tok/s<br>n = 5 | Prefill: 2,657.5 tok/s<br>Decode: 88.1 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.1 times |

Mixed text, the same prompt sent again straight after.

| Prompt | MTPLX 3.2.0 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,122.0** tok/s<br>Decode: **104.6** tok/s<br>n = 5 | Prefill: 4,112.6 tok/s<br>Decode: 96.2 tok/s<br>n = 5 | Prefill: 1.2 times<br>Decode: 1.1 times |
| **32K** (`32,768`) | Prefill: **5,491.0** tok/s<br>Decode: **105.7** tok/s<br>n = 5 | Prefill: 3,952.3 tok/s<br>Decode: 93.0 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.1 times |
| **128K** (`131,072`) | Prefill: **5,129.7** tok/s<br>Decode: **94.5** tok/s<br>n = 5 | Prefill: 2,695.5 tok/s<br>Decode: 90.7 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.0 times |

Code, the same prompt sent again straight after.

| Prompt | MTPLX 3.2.0 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,337.2** tok/s<br>Decode: **105.3** tok/s<br>n = 5 | Prefill: 4,101.7 tok/s<br>Decode: 96.1 tok/s<br>n = 5 | Prefill: 1.3 times<br>Decode: 1.1 times |
| **32K** (`32,768`) | Prefill: **5,507.7** tok/s<br>Decode: **102.3** tok/s<br>n = 5 | Prefill: 3,936.5 tok/s<br>Decode: 93.5 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.1 times |
| **128K** (`131,072`) | Prefill: **5,128.9** tok/s<br>Decode: **98.0** tok/s<br>n = 5 | Prefill: 2,652.4 tok/s<br>Decode: 89.1 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.1 times |

- **Prefill is the clear gap.** MTPLX stays near 5,000 tok/s to 128K. mlx-serve falls from 4,069.7 at 4K to 2,700.4 at 128K.
- **Decode at 4K is about level.** Mixed text was 100.8 against 98.4 tok/s. The five MTPLX runs ranged 93.2 to 104.3 and the five mlx-serve runs 93.3 to 104.7.
- **New or repeated text makes little difference.** Every request starts with a random line, and both servers reported 0 cached tokens.
- **One start carries each cell.** MTPLX runs `eba1969d9e94`, `2d498e6f2527` and `039d8b4c2927`. mlx-serve runs `038f3e8b6b26`, `0ff84f1fbe83` and `26fd04e63142`.
- **A download ran beside both 32K starts.** Nothing ran beside the 4K and 128K starts.
- **The replies are mostly reasoning text.** The model has no thinking off, so reasoning effort was low.

## The fault, and what I found

ELI5: MTPLX guesses the next words early. When a reply starts quoting your prompt, it throws those guesses away and copies the text instead. It then loses its place in a table, and writes in the wrong spot.

- **In the speed test, 2 of 95 MTPLX requests failed.** Both were the same 4K mixed prompt, in two of three starts. mlx-serve failed 0 of 84.
- **I sent that prompt again with a logger attached.** In 30 sends the write position was wrong 97 times, and no request failed. So the fault is mostly silent.
- **With the position put back, it stopped.** 0 failures in 60 sends, and 0 wrong positions in 206 checks. I did this from outside, without changing MTPLX's files.
- **With copying off, `MTPLX_CONTEXT_COPY=0`, 0 failures in 60 sends.** Median decode on that prompt was 101.9 tok/s, against 100.5 to 102.0 in the unchanged runs of the same session.
- **Once it breaks, it can stay broken.** In one unchanged start with no logger, send 3 failed and so did the seven after it, until I stopped the server.
- **What that means for the figures here.** The fault can blank part of the drafter's memory without an error. I do not know how much that moved MTPLX's decode. I can't rule out that it changed a reply.
- **Where to read more.** [Issue 833](https://github.com/youssofal/MTPLX/issues/833) has the traces, the tests and a zip to reproduce it.

## Against the baseline

- **I have no `mlx-lm` row for this model.** Mistral ships it in its own layout, and I did not try `mlx-lm` on it. mlx-serve on Mistral's own files is the reference here.
- **The two engines read different files.** MTPLX's pack keeps Mistral's experts untouched and its other layers in 16 bits, by its card.
- **KL.** MTPLX's author gives a mean KL of 0.0051 for this pack against Mistral's weights computed in 32 bits, over 8,192 places. That is the author's figure, not mine. mlx-serve reads the maker's files, so there is no pack to measure.

## Memory and heat

| Prompt | MTPLX, loading | MTPLX, answering | mlx-serve, loading | mlx-serve, answering |
|---|---|---|---|---|
| 4K | 62.9 GiB | 69.4 GiB | 101.1 GiB | 69.7 GiB |
| 32K | 62.9 GiB | 81.5 GiB | 99.4 GiB | 72.1 GiB |
| 128K | 63.6 GiB | 96.4 GiB | 93.4 GiB | 79.0 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second, less what was in use before each start, 22.6 to 24.0 GiB.
- **They peak at different times.** mlx-serve is highest while it loads. MTPLX is highest on long prompts, and it may keep up to 48 GB of past chats in memory at its default on this Mac.
- **Max fans.** The GPU throttled for 0.0% of both jobs.

## The setup

- **MTPLX.** [youssofal/MTPLX](https://github.com/youssofal/MTPLX) 3.2.0, tag commit `70c3360b`, from source. Lossless by default, drafting at its default, SSD session cache off.
- **MTPLX weights.** [Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality](https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality) at `ed1ed072`, 59.0 GiB.
- **mlx-serve.** [ddalcu/mlx-serve](https://github.com/ddalcu/mlx-serve) 26.12.6, commit `a00efdb9`, the release tarball at its defaults.
- **mlx-serve weights.** [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) at `8b1fcd46`, 59.0 GiB, as released.
- **Requests.** One user, streamed, context 196,608, 512-token replies, temperature 1.0, top-p 1.0, min-p 0.005, `reasoning_effort` low.
- **Prompts.** 5 mixed and 5 code prompts a size, the same text for both engines. They came to 3,363 to 4,618 tokens at 4K, 30,229 to 37,363 at 32K and 121,903 to 146,651 at 128K.
- **Order.** A fresh server for each engine and size. One untimed prompt, then each prompt twice in a row.
- **Mac.** Mac Studio M5 Ultra, 512 GB, macOS 27.3.
- **Times.** 29 Dec 2026, 07:02 to 08:11 SGT.

## Run it yourself

> **WARNING. MTPLX 3.2.0 HAS A MEMORY FAULT ON THIS MODEL.** The start line below switches copying off, which avoided it in my tests. My speed rows ran with copying on.

ELI5: Copy these lines into Terminal one block at a time. You need an Apple silicon Mac with 128 GB of memory or more, about 65 GiB of free space and [uv](https://docs.astral.sh/uv/).

Fetch MTPLX at the release I ran and install it in its own folder.

```bash
git clone https://github.com/youssofal/MTPLX mtplx-3.2.0 && git -C mtplx-3.2.0 checkout 70c3360b8e4e4eeaae9614f1b8909f65146bd8d6
```

```bash
cd mtplx-3.2.0 && uv sync --locked --no-dev --extra server --python 3.12 && cd ..
```

Fetch the pack.

```bash
uvx --from huggingface_hub hf download Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality --revision ed1ed072dcd9ab6da0a00490aa12fe264118982b --local-dir mistral5-nano-mtplx
```

Start the server.

```bash
HF_HUB_OFFLINE=1 MTPLX_CONTEXT_COPY=0 mtplx-3.2.0/.venv/bin/mtplx serve --model mistral5-nano-mtplx --host 127.0.0.1 --port 8000 --context-window 196608 --ssd-session-cache off
```

Ask for the model's name from a second Terminal window, then send a request with it.

```bash
curl -s http://127.0.0.1:8000/v1/models | python3 -m json.tool
```

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "MODEL_NAME", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 2048, "temperature": 1.0, "top_p": 1.0, "min_p": 0.005, "reasoning_effort": "low"}' | python3 -m json.tool
```

- The mlx-serve lines are in [finding 88](../88_mistral5_nano_mlxserve_26126/README.md).
- I ran the clone, install and serve steps. I fetched the pack with my own checked downloader, so I did not run that line as written.

## Check it yourself

- [cold_warm_rows.csv](cold_warm_rows.csv) holds all 179 requests of the speed test, the 2 failures included. `in_tables` is 1 for the starts behind the tables. `state` is `first` for the untimed prompt, then `cold` and `warm`. `prompt_sha` is the prompt's SHA-256.
- The other MTPLX 4K starts are in the file too. One stopped at its failure after 11 requests. The other ran to the end with 1 failure.
- These rows have their own columns, so `tools/summarize.py` does not read them.

## What I did not verify

- MTPLX's speed without the fault, except on one 4K prompt. I will rerun this page on a fixed release.
- Whether the answers are right. I read none of the timed replies.
- A second start at 32K and 128K.
- The KL figure. It is the author's.
- Any quality score. Mistral gives no DeepSWE figure for this model, so it is not one of my picks.
- Several users at once, images, and other packs of this model.

## Credit

MTPLX is by [youssofal](https://github.com/youssofal). mlx-serve is by [@ddalcu](https://x.com/ddalcu). Mistral 5 Nano Preview is by Mistral AI. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
