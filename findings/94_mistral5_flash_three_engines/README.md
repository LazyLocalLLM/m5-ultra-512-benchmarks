# Finding 94. Mistral 5 Flash 422B writes 34.6 to 37.1 tok/s on the mlx-serve 27.1.1 pre-release, ahead of botdev-metal and Ciru on exact weights

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **mlx-serve 27.1.1 here is a PRE-RELEASE.** Its figures may change in the final version. I will rerun it when 27.1.1 ships.

ELI5: Mistral 5 Flash is Mistral's 422B model. It fills about half of a 512 GB Mac. I gave three engines the same prompts and the same exact weights, then timed how fast each one read the prompt and wrote the reply. A fourth engine ran a smaller, lossy pack, so it has its own table.

**With exact weights and new mixed text, mlx-serve 27.1.1 pre-release wrote Mistral 5 Flash 422B at 37.1, 36.0 and 34.6 tok/s with 4K, 32K and 128K prompts. botdev-metal 0.13.4 wrote at 35.6, 33.6 and 30.6 and Ciru RCS beta.41 at 28.8, 30.3 and 27.8. mlx-serve also read 4K and 32K prompts fastest, at 1,574.7 and 1,554.4 tok/s. At 128K botdev-metal read fastest, 1,540.9 against 1,388.9 for mlx-serve and 851.3 for Ciru. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 30 and 31 Dec 2026.**

![Two-sided bar chart, mixed text on new prompts, Mistral 5 Flash 422B with exact weights at 4K, 32K and 128K. mlx-serve 27.1.1 pre-release, prefill 1,574.7, 1,554.4 and 1,388.9 tok/s, decode 37.1, 36.0 and 34.6 tok/s. botdev-metal 0.13.4, prefill 988.8, 1,497.2 and 1,540.9 tok/s, decode 35.6, 33.6 and 30.6 tok/s. Ciru RCS beta.41, prefill 1,251.5, 1,148.5 and 851.3 tok/s, decode 28.8, 30.3 and 27.8 tok/s. Each side has its own scale.](chart_mixed.png)

The chart shows mixed text on new prompts. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The leader is bold. "Cold" is text the engine had not read before.

Exact weights, mixed text, cold.

| Prompt | mlx-serve 27.1.1 pre-release | botdev-metal 0.13.4 | Ciru RCS beta.41 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **1,574.7** tok/s<br>Decode: **37.1** tok/s<br>n = 5 | Prefill: 988.8 tok/s<br>Decode: 35.6 tok/s<br>n = 5 | Prefill: 1,251.5 tok/s<br>Decode: 28.8 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **1,554.4** tok/s<br>Decode: **36.0** tok/s<br>n = 5 | Prefill: 1,497.2 tok/s<br>Decode: 33.6 tok/s<br>n = 5 | Prefill: 1,148.5 tok/s<br>Decode: 30.3 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,388.9 tok/s<br>Decode: **34.6** tok/s<br>n = 5 | Prefill: **1,540.9** tok/s<br>Decode: 30.6 tok/s<br>n = 5 | Prefill: 851.3 tok/s<br>Decode: 27.8 tok/s<br>n = 5 |

Exact weights, code, cold.

| Prompt | mlx-serve 27.1.1 pre-release | botdev-metal 0.13.4 | Ciru RCS beta.41 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **1,571.9** tok/s<br>Decode: **38.0** tok/s<br>n = 5 | Prefill: 972.2 tok/s<br>Decode: 34.0 tok/s<br>n = 5 | Prefill: 1,250.8 tok/s<br>Decode: 30.4 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **1,559.4** tok/s<br>Decode: **38.2** tok/s<br>n = 5 | Prefill: 1,518.9 tok/s<br>Decode: 35.7 tok/s<br>n = 5 | Prefill: 1,138.6 tok/s<br>Decode: 31.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,385.8 tok/s<br>Decode: **35.6** tok/s<br>n = 5 | Prefill: **1,552.4** tok/s<br>Decode: 32.7 tok/s<br>n = 5 | Prefill: 843.6 tok/s<br>Decode: 28.6 tok/s<br>n = 5 |

- **mlx-serve writes fastest in all six rows.** At 32K on mixed text it leads botdev-metal by 1.07 times. 36.0 / 33.6 = 1.07.
- **botdev-metal reads 128K prompts fastest.** 1,540.9 / 1,388.9 = 1.11 times mlx-serve on mixed text. It is the slowest of the three at 4K.
- **One start carries each cell.** Small gaps in decode could be the start and not the engine.
- **The replies are mostly reasoning text.** The model has no thinking off, so reasoning effort was low.

## oMLX on a lossy pack

ELI5: This pack stores part of the model in 8 bits. It is smaller and not exact, so do not set these figures against the tables above.

| Prompt | Mixed text, cold | Code, cold |
|---|---|---|
| **4K** (`4,096`) | Prefill: 1,686.9 tok/s<br>Decode: 47.6 tok/s<br>n = 5 | Prefill: 1,670.8 tok/s<br>Decode: 49.1 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 1,734.9 tok/s<br>Decode: 48.9 tok/s<br>n = 5 | Prefill: 1,751.7 tok/s<br>Decode: 49.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,686.3 tok/s<br>Decode: 47.1 tok/s<br>n = 5 | Prefill: 1,688.2 tok/s<br>Decode: 47.8 tok/s<br>n = 5 |

- **oMLX 0.8.9 wrote at 47.1 to 49.1 tok/s** over the six rows.
- **The pack.** `oQ4e-mtp` keeps Mistral's experts as released and puts the rest in 8 bits. Its card gives no KL, so I can't say how far it is from the original.

## The same prompt again

ELI5: I sent each prompt a second time straight after the first. On this model it makes almost no difference, because there is no big lookup table to load from the SSD.

Exact weights, mixed text, warm.

| Prompt | mlx-serve 27.1.1 pre-release | botdev-metal 0.13.4 | Ciru RCS beta.41 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **1,577.2** tok/s<br>Decode: **37.8** tok/s<br>n = 5 | Prefill: 970.7 tok/s<br>Decode: 33.9 tok/s<br>n = 5 | Prefill: 1,251.9 tok/s<br>Decode: 29.5 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **1,554.4** tok/s<br>Decode: **37.2** tok/s<br>n = 5 | Prefill: 1,508.2 tok/s<br>Decode: 32.0 tok/s<br>n = 5 | Prefill: 1,151.6 tok/s<br>Decode: 32.4 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,389.1 tok/s<br>Decode: **36.0** tok/s<br>n = 5 | Prefill: **1,535.2** tok/s<br>Decode: 32.3 tok/s<br>n = 5 | Prefill: 852.4 tok/s<br>Decode: 28.6 tok/s<br>n = 5 |

Exact weights, code, warm.

| Prompt | mlx-serve 27.1.1 pre-release | botdev-metal 0.13.4 | Ciru RCS beta.41 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **1,565.0** tok/s<br>Decode: **38.2** tok/s<br>n = 5 | Prefill: 956.8 tok/s<br>Decode: 34.4 tok/s<br>n = 5 | Prefill: 1,253.6 tok/s<br>Decode: 32.4 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **1,560.3** tok/s<br>Decode: **37.2** tok/s<br>n = 5 | Prefill: 1,515.1 tok/s<br>Decode: 33.6 tok/s<br>n = 5 | Prefill: 1,138.1 tok/s<br>Decode: 31.3 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,385.2 tok/s<br>Decode: **35.8** tok/s<br>n = 5 | Prefill: **1,559.0** tok/s<br>Decode: 32.8 tok/s<br>n = 5 | Prefill: 840.4 tok/s<br>Decode: 29.4 tok/s<br>n = 5 |

- **The biggest prefill change from cold to warm was 1.8%**, oMLX included.
- **Nothing came from a cache.** Every request starts with a random line, and all 336 requests reported 0 cached tokens.

## Against the baseline

- **I have no `mlx-lm` row for this model.** Mistral ships it in its own layout, and I did not try `mlx-lm` on it.
- **A control ran before each session.** It is mlx-serve 26.12.6 on Mistral 5 Nano with a 32K mixed prompt. Over four sessions it read at 3,942.7 to 3,960.3 tok/s and wrote at 92.1 to 98.9. So reading was steady between sessions, and writing moved by up to 7.4%.
- **TensorFold 1.5.1 is not on this page yet.** I am still checking one of its results with this model.

## Memory and heat

| Prompt | mlx-serve | botdev-metal | Ciru RCS | oMLX, lossy pack |
|---|---|---|---|---|
| 4K | 255.8 GiB | 254.2 GiB | 277.9 GiB | 206.1 GiB |
| 32K | 258.2 GiB | 255.8 GiB | 283.3 GiB | 207.1 GiB |
| 128K | 260.1 GiB | 279.4 GiB | 286.3 GiB | 210.0 GiB |

- **How I counted.** The highest app plus wired plus compressed memory from `vm_stat` while answering, less what was in use before each start.
- **Ciru had room for more.** Its preset opens a 1M-token context with 8 slots. The other two exact engines opened 196,608 tokens for one user. So its memory is not like for like.
- **Max fans.** The GPU throttled for 0.0% of all four sessions.

## The setup

- **mlx-serve.** [ddalcu/mlx-serve](https://github.com/ddalcu/mlx-serve) 27.1.1-pre-release.1, tag commit `7bcbc389`, release defaults.
- **botdev-metal.** 0.13.4 from [botdevhq/mlx-serve-releases](https://huggingface.co/botdevhq/mlx-serve-releases). It is closed source. I kept the KV cache in BF16 and set its three switches that turn 8-bit reading off.
- **Ciru RCS.** [0.2.0-beta.41](https://rcs.ciru.ai), a public beta, on its Pure quality preset. I turned 8-bit reading and the disk prompt cache off. Its default Balanced preset makes 8-bit weights as it loads, and I did not test that one.
- **Weights for mlx-serve and Ciru.** [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) at `5941d164`, 240.6 GiB, as released.
- **Weights for botdev-metal.** [botdevhq/Mistral-5-Flash-422B-Lossless](https://huggingface.co/botdevhq/Mistral-5-Flash-422B-Lossless) at `4d944d84`, 240.5 GiB. I checked it against Mistral's files, every tensor outside the experts and a sample of the experts. They matched.
- **oMLX.** [jundot/omlx](https://github.com/jundot/omlx) 0.8.9 with its custom kernels, MTP drafting on, 8-bit prefill off. Its pack is [mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp](https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp) at `c01ffa87`, 226.2 GiB. oMLX takes no context setting.
- **Requests.** One user, streamed, 512-token replies, temperature 1.0, top-p 1.0, min-p 0.005, `reasoning_effort` low.
- **Prompts.** 5 mixed and 5 code prompts a size, the same text for every engine. They came to 3,573 to 4,929 tokens at 4K, 27,082 to 36,895 at 32K and 115,180 to 144,162 at 128K.
- **Order.** A fresh server for each engine and size. One untimed prompt, then each prompt twice in a row.
- **Mac.** Mac Studio M5 Ultra, 512 GB, macOS 27.3.
- **Times.** Ciru 30 Dec 2026, 06:29 to 07:59 SGT. mlx-serve 30 Dec, 09:01 to 10:02 SGT. oMLX 30 Dec, 22:49 to 23:40 SGT. botdev-metal 31 Dec, 04:42 to 05:41 SGT.

## Run it yourself

**Warning. This installs a pre-release, mlx-serve 27.1.1-pre-release.1. It may have bugs and may differ from the final 27.1.1. The newest stable release is 26.12.6, which needs more memory while it loads this model.**

ELI5: Copy these lines into Terminal one block at a time. You need a Mac with 512 GB of memory and about 250 GiB of free space.

Fetch mlx-serve and unpack it.

```bash
mkdir -p mlx-serve-27.1.1-pre && curl -fL -o mlx-serve-27.1.1-pre.tar.gz https://github.com/ddalcu/mlx-serve/releases/download/v27.1.1-pre-release.1/mlx-serve-bin-macos-arm64.tar.gz && tar -xzf mlx-serve-27.1.1-pre.tar.gz -C mlx-serve-27.1.1-pre
```

Fetch Mistral's files.

```bash
uvx --from huggingface_hub hf download mistralai/NemoChonk-Flash-422B-A24B-Preview --revision 5941d164b2d55751022d52304750b9878eafac29 --local-dir mistral5-flash
```

Start the server.

```bash
mlx-serve-27.1.1-pre/mlx-serve-macos-arm64/mlx-serve --model mistral5-flash --serve --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1
```

Send a request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "mistral5-flash", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 2048, "temperature": 1.0, "top_p": 1.0, "min_p": 0.005, "reasoning_effort": "low"}' | python3 -m json.tool
```

- **botdev-metal.** Unpack `botdev-metal-v0.13.4-darwin-arm64.tar.gz` from its Hugging Face page, then start it with this line.

```bash
BOTDEV_NO_I8_CSA=1 BOTDEV_NO_I8_DENSE=1 BOTDEV_NO_I8_MOE=1 bin/botdev-metal serve --model mistral5-flash-lossless --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1 --kv-quant bf16 --no-vision --batch-ctx 81920 --prefix-cache-slots 8 --idle-release-sec 300
```

- **Ciru RCS.** Install the app, pick Mistral 5 Flash and the Pure quality preset, then press Load. It answers at `http://127.0.0.1:18753/v1` and the model name is `main`.
- I fetched the weights with my own checked downloader, so I did not run the `hf download` line as written.

## Check it yourself

- [cold_warm_rows.csv](cold_warm_rows.csv) holds all 336 requests, the control included. `state` is `first` for the untimed prompt, then `cold` and `warm`. `prompt_sha` is the prompt's SHA-256.
- Ciru runs as an app, so its rows have no run id of mine.
- These rows have their own columns, so `tools/summarize.py` does not read them.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- A second start of any engine.
- Whether botdev-metal's 8-bit switches change anything on this model.
- Any quality score. Mistral gives no DeepSWE figure for this model, so it is not one of my picks.
- Several users at once and images. Agent work is a separate test.

## Credit

mlx-serve is by [@ddalcu](https://x.com/ddalcu). botdev-metal is by botdevhq ([@ebrlio](https://x.com/ebrlio) on X). Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X). oMLX is by [@jundotkim](https://x.com/jundotkim). Mistral 5 Flash Preview is by Mistral AI. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
