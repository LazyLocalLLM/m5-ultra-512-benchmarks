# Finding 93. MTPLX 3.2.1 reads Mistral 5 Nano prompts 1.3 to 1.9 times as fast as mlx-serve 26.12.6, and the 3.2.0 memory fault is gone in my tests

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **UPDATED 30 DEC 2026.** The first version of this page ran MTPLX 3.2.0, which had a memory fault on this model. Its author fixed it in 3.2.1 a day later, in [youssofal/MTPLX issue 833](https://github.com/youssofal/MTPLX/issues/833). The tables below are 3.2.1. **Use 3.2.1 or newer for Mistral 5 Nano.**

ELI5: Mistral 5 Nano is Mistral's 95B model. In [finding 88](../88_mistral5_nano_mlxserve_26126/README.md) I ran it on mlx-serve. MTPLX added it in version 3.2.0. I ran both on the same prompts, found a fault in MTPLX, and ran it again when the fix came out. MTPLX reads the prompt faster, most of all when it is long.

**On new mixed text, MTPLX 3.2.1 read Mistral 5 Nano prompts at 5,325.3, 5,409.3 and 5,075.0 tok/s with 4K, 32K and 128K prompts, and mlx-serve 26.12.6 at 4,069.7, 3,977.3 and 2,700.4. 5,075.0 / 2,700.4 = 1.9 at 128K. MTPLX wrote at 102.0, 97.5 and 95.0 tok/s and mlx-serve at 98.4, 94.9 and 85.1. None of MTPLX's 63 requests failed. Version 3.2.0 had a memory fault on this model, issue 833, and it is gone in my tests of 3.2.1. MTPLX ran its author's Optimized Quality pack and mlx-serve ran Mistral's own files. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, MTPLX on 30 Dec and mlx-serve on 29 Dec 2026.**

![Two-sided bar chart, mixed text on new prompts, Mistral 5 Nano, mlx-serve 26.12.6 against MTPLX 3.2.1. Prefill on the left is 4,069.7 and 5,325.3 tok/s at 4K, 3,977.3 and 5,409.3 at 32K, 2,700.4 and 5,075.0 at 128K. Decode on the right is 98.4 and 102.0 tok/s at 4K, 94.9 and 97.5 at 32K, 85.1 and 95.0 at 128K. Each side has its own scale. MTPLX ran 30 Dec and mlx-serve 29 Dec 2026.](chart_mixed.png)

The chart shows mixed text on new prompts. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The leader is bold.

Mixed text, new prompts.

| Prompt | MTPLX 3.2.1 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,325.3** tok/s<br>Decode: **102.0** tok/s<br>n = 5 | Prefill: 4,069.7 tok/s<br>Decode: 98.4 tok/s<br>n = 5 | Prefill: 1.3 times<br>Decode: 1.0 times |
| **32K** (`32,768`) | Prefill: **5,409.3** tok/s<br>Decode: **97.5** tok/s<br>n = 5 | Prefill: 3,977.3 tok/s<br>Decode: 94.9 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.0 times |
| **128K** (`131,072`) | Prefill: **5,075.0** tok/s<br>Decode: **95.0** tok/s<br>n = 5 | Prefill: 2,700.4 tok/s<br>Decode: 85.1 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.1 times |

Code, new prompts.

| Prompt | MTPLX 3.2.1 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,303.8** tok/s<br>Decode: **102.1** tok/s<br>n = 5 | Prefill: 4,112.8 tok/s<br>Decode: 101.4 tok/s<br>n = 5 | Prefill: 1.3 times<br>Decode: 1.0 times |
| **32K** (`32,768`) | Prefill: **5,452.2** tok/s<br>Decode: **103.0** tok/s<br>n = 5 | Prefill: 3,953.5 tok/s<br>Decode: 94.2 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.1 times |
| **128K** (`131,072`) | Prefill: **5,078.1** tok/s<br>Decode: **101.3** tok/s<br>n = 5 | Prefill: 2,657.5 tok/s<br>Decode: 88.1 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.1 times |

Mixed text, the same prompt sent again straight after.

| Prompt | MTPLX 3.2.1 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,322.2** tok/s<br>Decode: **101.1** tok/s<br>n = 5 | Prefill: 4,112.6 tok/s<br>Decode: 96.2 tok/s<br>n = 5 | Prefill: 1.3 times<br>Decode: 1.1 times |
| **32K** (`32,768`) | Prefill: **5,406.2** tok/s<br>Decode: **100.6** tok/s<br>n = 5 | Prefill: 3,952.3 tok/s<br>Decode: 93.0 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.1 times |
| **128K** (`131,072`) | Prefill: **5,074.2** tok/s<br>Decode: **98.6** tok/s<br>n = 5 | Prefill: 2,695.5 tok/s<br>Decode: 90.7 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.1 times |

Code, the same prompt sent again straight after.

| Prompt | MTPLX 3.2.1 | mlx-serve 26.12.6 | MTPLX over mlx-serve |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **5,285.1** tok/s<br>Decode: **102.9** tok/s<br>n = 5 | Prefill: 4,101.7 tok/s<br>Decode: 96.1 tok/s<br>n = 5 | Prefill: 1.3 times<br>Decode: 1.1 times |
| **32K** (`32,768`) | Prefill: **5,444.5** tok/s<br>Decode: **103.1** tok/s<br>n = 5 | Prefill: 3,936.5 tok/s<br>Decode: 93.5 tok/s<br>n = 5 | Prefill: 1.4 times<br>Decode: 1.1 times |
| **128K** (`131,072`) | Prefill: **5,067.8** tok/s<br>Decode: **97.8** tok/s<br>n = 5 | Prefill: 2,652.4 tok/s<br>Decode: 89.1 tok/s<br>n = 5 | Prefill: 1.9 times<br>Decode: 1.1 times |

- **Prefill is the clear gap.** MTPLX stays near 5,000 tok/s to 128K. mlx-serve falls from 4,069.7 at 4K to 2,700.4 at 128K.
- **Decode at 4K is about level.** Mixed text was 102.0 against 98.4 tok/s. The five MTPLX runs ranged 97.9 to 105.5 and the five mlx-serve runs 93.3 to 104.7.
- **New or repeated text makes little difference.** Every request starts with a random line, and both servers reported 0 cached tokens.
- **One start carries each cell.** MTPLX runs `e9b24dc582fa`, `cc44d3609630` and `b735e51f2583`. mlx-serve runs `038f3e8b6b26`, `0ff84f1fbe83` and `26fd04e63142`.
- **The two engines ran a day apart.** I ran mlx-serve again at 32K on 30 Dec, just before MTPLX. It gave 3,941.5 prefill and 95.3 decode, against 3,977.3 and 94.9 the day before.
- **A download ran beside mlx-serve's 32K start of 29 Dec.** Nothing ran beside the other starts in the tables.
- **The replies are mostly reasoning text.** The model has no thinking off, so reasoning effort was low.

## The fault in 3.2.0, and the check on 3.2.1

ELI5: MTPLX guesses the next words early. When a reply started quoting your prompt, 3.2.0 threw those guesses away and copied the text instead. It then lost its place in a table, and wrote in the wrong spot. 3.2.1 keeps its place.

**On 3.2.1.** I sent the 4K prompt that broke 3.2.0 again and again, and looked for the same damage.

- **0 of 150 sends failed**, over five fresh starts of 30.
- **0 wrong write positions** in the three starts with my logger attached. The other two ran without it, so the logger is not what cured it.
- **It is one prompt.** I can't promise every prompt is safe.
- **Speed is close to 3.2.0's.** That version gave 5,275.1, 5,484.8 and 5,126.6 tok/s prefill and 100.8, 104.7 and 97.4 decode on the same mixed prompts. The largest change is decode at 32K, about 7% lower. With one start each, I can't say if that is the fix or the start.

**On 3.2.0, 29 Dec.**

- **In the speed test, 2 of 95 MTPLX requests failed.** Both were the same 4K mixed prompt, in two of three starts. mlx-serve failed 0 of 84 that day.
- **I sent that prompt again with a logger attached.** In 30 sends the write position was wrong 97 times, and no request failed. So the fault is mostly silent.
- **With the position put back, it stopped.** 0 failures in 60 sends, and 0 wrong positions in 206 checks. I did this from outside, without changing MTPLX's files.
- **With copying off, `MTPLX_CONTEXT_COPY=0`, 0 failures in 60 sends.** Median decode on that prompt was 101.9 tok/s, against 100.5 to 102.0 in the unchanged runs of the same session.
- **Once it breaks, it can stay broken.** In one unchanged start with no logger, send 3 failed and so did the seven after it, until I stopped the server.
- **Where to read more.** [Issue 833](https://github.com/youssofal/MTPLX/issues/833) has the traces, the tests and a zip to reproduce it.

## Against the baseline

- **I have no `mlx-lm` row for this model.** Mistral ships it in its own layout, and I did not try `mlx-lm` on it. mlx-serve on Mistral's own files is the reference here.
- **The two engines read different files.** MTPLX's pack keeps Mistral's experts untouched and its other layers in 16 bits, by its card.
- **KL.** MTPLX's author gives a mean KL of 0.0051 for this pack against Mistral's weights computed in 32 bits, over 8,192 places. That is the author's figure, not mine. mlx-serve reads the maker's files, so there is no pack to measure.

## Memory and heat

| Prompt | MTPLX, loading | MTPLX, answering | mlx-serve, loading | mlx-serve, answering |
|---|---|---|---|---|
| 4K | 61.9 GiB | 69.8 GiB | 101.1 GiB | 69.7 GiB |
| 32K | 61.9 GiB | 78.9 GiB | 99.4 GiB | 72.1 GiB |
| 128K | 63.0 GiB | 96.4 GiB | 93.4 GiB | 79.0 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second, less what was in use before each start.
- **They peak at different times.** mlx-serve is highest while it loads. MTPLX is highest on long prompts, and it may keep up to 48 GB of past chats in memory at its default on this Mac.
- **Max fans.** The GPU throttled for 0.0% of both jobs.

## The setup

- **MTPLX.** [youssofal/MTPLX](https://github.com/youssofal/MTPLX) 3.2.1, tag commit `b15fa590`, from source. Lossless by default, drafting at its default, SSD session cache off.
- **MTPLX weights.** [Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality](https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality) at `ed1ed072`, 59.0 GiB.
- **mlx-serve.** [ddalcu/mlx-serve](https://github.com/ddalcu/mlx-serve) 26.12.6, commit `a00efdb9`, the release tarball at its defaults.
- **mlx-serve weights.** [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) at `8b1fcd46`, 59.0 GiB, as released.
- **Requests.** One user, streamed, context 196,608, 512-token replies, temperature 1.0, top-p 1.0, min-p 0.005, `reasoning_effort` low.
- **Prompts.** 5 mixed and 5 code prompts a size, the same text for both engines. They came to 3,363 to 4,618 tokens at 4K, 30,229 to 37,365 at 32K and 121,902 to 146,651 at 128K.
- **Order.** A fresh server for each engine and size. One untimed prompt, then each prompt twice in a row.
- **Mac.** Mac Studio M5 Ultra, 512 GB, macOS 27.3.
- **Times.** mlx-serve and MTPLX 3.2.0 on 29 Dec 2026, 07:02 to 08:11 SGT. MTPLX 3.2.1 on 30 Dec 2026, 10:45 to 11:07 SGT.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need an Apple silicon Mac with 128 GB of memory or more, about 65 GiB of free space and [uv](https://docs.astral.sh/uv/).

Fetch MTPLX at the release I ran and install it in its own folder.

```bash
git clone https://github.com/youssofal/MTPLX mtplx-3.2.1 && git -C mtplx-3.2.1 checkout b15fa590e6364d0d107dd35b51eaf7cffe6cbc4f
```

```bash
cd mtplx-3.2.1 && uv sync --locked --no-dev --extra server --python 3.12 && cd ..
```

Fetch the pack.

```bash
uvx --from huggingface_hub hf download Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality --revision ed1ed072dcd9ab6da0a00490aa12fe264118982b --local-dir mistral5-nano-mtplx
```

Start the server.

```bash
HF_HUB_OFFLINE=1 mtplx-3.2.1/.venv/bin/mtplx serve --model mistral5-nano-mtplx --host 127.0.0.1 --port 8000 --context-window 196608 --ssd-session-cache off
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

- [cold_warm_rows.csv](cold_warm_rows.csv) holds all 263 requests of both days, the 2 failures of 3.2.0 included. `engine` names the version. `in_tables` is 1 for the starts behind the tables. `state` is `first` for the untimed prompt, then `cold` and `warm`. `prompt_sha` is the prompt's SHA-256.
- MTPLX 3.2.0's rows are in the file and in no table.
- These rows have their own columns, so `tools/summarize.py` does not read them.

## What I did not verify

- MTPLX 3.2.1 for the fault on any prompt but one.
- Whether the answers are right. I read none of the timed replies.
- A second start at 32K and 128K.
- The KL figure. It is the author's.
- Any quality score. Mistral gives no DeepSWE figure for this model, so it is not one of my picks.
- Several users at once, images, and other packs of this model.

## Credit

MTPLX is by [youssofal](https://github.com/youssofal). mlx-serve is by [@ddalcu](https://x.com/ddalcu). Mistral 5 Nano Preview is by Mistral AI. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
