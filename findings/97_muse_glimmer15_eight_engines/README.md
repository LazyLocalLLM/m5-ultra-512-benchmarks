# Finding 97. Muse Glimmer 1.5 30B on eight engines, Splash and mlx-serve write fastest on Meta's own weights

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Muse Glimmer 1.5 is Meta's 30B model. I gave eight engines the same prompts, then timed how fast each one read the prompt and wrote the reply. Five ran Meta's own full-size weights. Four setups ran smaller packs, so they have their own table. oMLX is in both.

**On Meta's own BF16 weights and new mixed text, Splash 1.9.3 wrote Muse Glimmer 1.5 30B at 87.8, 44.8 and 50.9 tok/s with 4K, 32K and 128K prompts, and mlx-serve 27.1.1 at 76.7, 55.9 and 46.7. The third of five engines wrote 48.1, 33.9 and 30.3. At 128K the top two are too close to call. On smaller packs, oMLX 0.8.9 wrote 88.1, 54.2 and 51.1 on an 8-bit copy, and Muse Inference 0.1.0rc7, a pre-release, wrote 64.5, 55.0 and 44.2 in 20.9 GiB or less. The two groups ran different weights, so they are not one race. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 2 Jan 2027.**

![Table chart of Muse Glimmer 1.5 30B on eight engines, cold prefill and decode at 4K, 32K and 128K, sorted by decode at 128K. Splash 1.9.3, prefill 1,835.0, 1,824.2 and 1,587.7 tok/s, decode 87.8, 44.8 and 50.9 tok/s, 70.4 GiB peak memory at 128K. mlx-serve 27.1.1, prefill 1,835.8, 1,962.5 and 1,702.8 tok/s, decode 76.7, 55.9 and 46.7 tok/s, 65.4 GiB peak memory at 128K. oMLX 0.8.9, prefill 1,622.2, 1,820.5 and 1,587.6 tok/s, decode 48.1, 33.2 and 30.3 tok/s, 62.8 GiB peak memory at 128K. Ciru RCS beta.47, prefill 2,044.3, 1,901.3 and 1,409.9 tok/s, decode 48.1, 33.9 and 29.4 tok/s, 65.5 GiB peak memory at 128K. TensorFold 1.5.2, prefill 1,522.3, 1,677.9 and 1,235.2 tok/s, decode 46.9, 28.4 and 19.9 tok/s, 68.5 GiB peak memory at 128K. oMLX 0.8.9, 8-bit, prefill 2,016.0, 2,108.6 and 1,734.3 tok/s, decode 88.1, 54.2 and 51.1 tok/s, 39.0 GiB peak memory at 128K. Rapid-MLX 1.2.7, 4-bit, prefill 1,850.6, 1,928.0 and 1,630.7 tok/s, decode 68.5, 55.1 and 49.7 tok/s, 58.7 GiB peak memory at 128K. Muse Inference 0.1.0rc7, INT4, prefill 2,221.8, 2,135.3 and 1,692.6 tok/s, decode 64.5, 55.0 and 44.2 tok/s, 20.9 GiB peak memory at 128K. botdev-metal 0.15.3, INT4, prefill 1,645.2, 1,386.1 and 787.2 tok/s, decode 54.1, 34.1 and 21.6 tok/s, 32.5 GiB peak memory at 128K.](chart_mixed.png)

"GB" on the chart is GiB, the way Apple counts memory. Agent work and code could be faster than this. Every prompt here was new, and the text was mixed.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The highest figure in each row is bold.

Meta's own BF16 weights, mixed text, cold.

| Prompt | Splash 1.9.3 | mlx-serve 27.1.1 | oMLX 0.8.9 | Ciru RCS beta.47 | TensorFold 1.5.2 |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 1,835.0 tok/s<br>Decode: **87.8** tok/s<br>n = 5 | Prefill: 1,835.8 tok/s<br>Decode: 76.7 tok/s<br>n = 5 | Prefill: 1,622.2 tok/s<br>Decode: 48.1 tok/s<br>n = 5 | Prefill: **2,044.3** tok/s<br>Decode: 48.1 tok/s<br>n = 5 | Prefill: 1,522.3 tok/s<br>Decode: 46.9 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 1,824.2 tok/s<br>Decode: 44.8 tok/s<br>n = 5 | Prefill: **1,962.5** tok/s<br>Decode: **55.9** tok/s<br>n = 5 | Prefill: 1,820.5 tok/s<br>Decode: 33.2 tok/s<br>n = 5 | Prefill: 1,901.3 tok/s<br>Decode: 33.9 tok/s<br>n = 5 | Prefill: 1,677.9 tok/s<br>Decode: 28.4 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,587.7 tok/s<br>Decode: **50.9** tok/s<br>n = 5 | Prefill: **1,702.8** tok/s<br>Decode: 46.7 tok/s<br>n = 5 | Prefill: 1,587.6 tok/s<br>Decode: 30.3 tok/s<br>n = 5 | Prefill: 1,409.9 tok/s<br>Decode: 29.4 tok/s<br>n = 5 | Prefill: 1,235.2 tok/s<br>Decode: 19.9 tok/s<br>n = 5 |

Smaller packs, mixed text, cold. Do not set these against the table above.

| Prompt | oMLX 0.8.9, 8-bit | Rapid-MLX 1.2.7, 4-bit | Muse Inference 0.1.0rc7, INT4 | botdev-metal 0.15.3, INT4 |
|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 2,016.0 tok/s<br>Decode: **88.1** tok/s<br>n = 5 | Prefill: 1,850.6 tok/s<br>Decode: 68.5 tok/s<br>n = 5 | Prefill: **2,221.8** tok/s<br>Decode: 64.5 tok/s<br>n = 5 | Prefill: 1,645.2 tok/s<br>Decode: 54.1 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 2,108.6 tok/s<br>Decode: 54.2 tok/s<br>n = 5 | Prefill: 1,928.0 tok/s<br>Decode: **55.1** tok/s<br>n = 5 | Prefill: **2,135.3** tok/s<br>Decode: 55.0 tok/s<br>n = 5 | Prefill: 1,386.1 tok/s<br>Decode: 34.1 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **1,734.3** tok/s<br>Decode: **51.1** tok/s<br>n = 5 | Prefill: 1,630.7 tok/s<br>Decode: 49.7 tok/s<br>n = 5 | Prefill: 1,692.6 tok/s<br>Decode: 44.2 tok/s<br>n = 5 | Prefill: 787.2 tok/s<br>Decode: 21.6 tok/s<br>n = 5 |

- **Splash and mlx-serve share the lead on decode.** Splash is ahead at 4K and mlx-serve at 32K. At 128K Splash's five replies ran from 39.2 to 55.6 tok/s and mlx-serve's from 42.0 to 49.9, so I call that one level.
- **Prefill has no single leader.** Ciru read 4K prompts fastest, and mlx-serve read 32K and 128K prompts fastest.
- **Two cells could be higher.** The Mac heat-throttled on oMLX 8-bit and Rapid-MLX at 128K, on max fans. I ran both again and it throttled again. The first run gave 47.8 and 47.4 tok/s decode, the second 51.1 and 49.7. The tables show the second.
- **One start carries each cell.** Small gaps could be the start and not the engine.
- **The replies are mostly reasoning text.** The model has no thinking off, so I used `reasoning_effort` xhigh.

Decode moved a lot from one prompt to the next, because every engine here guesses ahead and some text is easier to guess. This is the lowest and highest of the 5 runs, in tok/s.

| Engine | 4K | 32K | 128K |
|---|---|---|---|
| Splash 1.9.3 | 60.4 to 158.0 | 43.8 to 55.9 | 39.2 to 55.6 |
| mlx-serve 27.1.1 | 60.9 to 108.6 | 43.3 to 63.6 | 42.0 to 49.9 |
| oMLX 0.8.9 | 42.2 to 66.6 | 28.2 to 36.9 | 26.0 to 55.2 |
| Ciru RCS beta.47 | 42.3 to 54.1 | 30.7 to 39.7 | 27.1 to 33.9 |
| TensorFold 1.5.2 | 33.7 to 163.1 | 25.2 to 33.6 | 19.0 to 25.3 |
| oMLX 0.8.9, 8-bit | 71.2 to 141.5 | 51.6 to 55.6 | 41.6 to 61.5 |
| Rapid-MLX 1.2.7, 4-bit | 57.7 to 85.3 | 50.4 to 60.1 | 43.5 to 53.8 |
| Muse Inference 0.1.0rc7, INT4 | 61.1 to 72.9 | 44.6 to 59.3 | 41.4 to 48.0 |
| botdev-metal 0.15.3, INT4 | 41.4 to 87.0 | 30.7 to 51.6 | 17.7 to 24.7 |

## Why it is slower than Mistral 5 Nano

ELI5: Nano is a bigger model, but only a small part of it works on each word. All of Glimmer works on every word, so the Mac has far more to read each time.

- **About 17 steps a second is the ceiling on the full weights.** That is this Mac's memory speed over the size of the files. I measured at least 1,014 GB/s. The files are 55.5 GiB, which is 59.6 GB. 1,014 / 59.6 = 17.0.
- **Anything above that comes from drafting.** A small model guesses several words ahead, and the big one checks them in one step.
- Nano on the same engines is in [finding 96](../96_mistral5_nano_eight_engines/README.md).

## The packs, and how far they drift

ELI5: A smaller pack often runs faster but may answer a little differently. KL measures that drift, and 0 means identical.

| Pack | Engines | What it is | KL, by its author |
|---|---|---|---|
| [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) at `4bc2b405`, 55.5 GiB | Splash, mlx-serve, oMLX, Ciru RCS, TensorFold | Meta's BF16 files | none needed |
| [Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit) at `5edcf015`, 31.2 GiB | oMLX | 8-bit | 0.0012 over 81,920 tokens, against Meta's BF16 |
| [mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit](https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit) at `1ede117a`, 18.2 GiB | Rapid-MLX | 4-bit, the pack in its own catalog | none |
| [meta-models/Muse-Glimmer-1.5-30B-ExecuTorch](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch) at `e290bb15`, 15.1 GiB | Muse Inference | Meta's own INT4 export | none |
| [botdevhq/Muse-Glimmer-1.5-30B-MLX-32GB](https://huggingface.co/botdevhq/Muse-Glimmer-1.5-30B-MLX-32GB) at `47939696`, 17.1 GiB | botdev-metal | Meta's INT4, repacked by botdevhq | none |

- **The draft model.** Every engine used Meta's. It is [meta-models/Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant) at `f8417c12`, or the copy inside the pack for Muse Inference and botdev-metal.

## Against the baseline

- **I have no `mlx-lm` row on these packs.** On a 6-bit pack, `mlx-lm` 0.32.2 wrote 32.6 tok/s on 21 Dec with no draft model, at 4K on mixed text ([finding 87](../87_muse_glimmer15_omlx_088/README.md)). That is a different pack, so I give no multiple.
- **The control held steady.** mlx-serve 26.12.6 on Mistral 5 Nano with 32K prompts read at 3,979.6 and 3,976.7 tok/s at the end of the two sessions, and wrote at 90.2 and 91.3.
- **This is not my full standard test.** I ran no code prompts and no repeated prompts. oMLX on the 8-bit pack has the full test in [finding 95](../95_muse_glimmer15_8bit_omlx_089/README.md).

## Memory and heat

| Engine | 4K | 32K | 128K |
|---|---|---|---|
| Splash 1.9.3 | 60.9 GiB | 63.5 GiB | 70.4 GiB |
| mlx-serve 27.1.1 | 60.3 GiB | 61.9 GiB | 65.4 GiB |
| oMLX 0.8.9 | 60.6 GiB | 61.5 GiB | 62.8 GiB |
| Ciru RCS beta.47 | 65.5 GiB | 65.8 GiB | 65.5 GiB |
| TensorFold 1.5.2 | 68.5 GiB | 68.5 GiB | 68.5 GiB |
| oMLX 0.8.9, 8-bit | 37.6 GiB | 37.7 GiB | 39.0 GiB |
| Rapid-MLX 1.2.7, 4-bit | 27.8 GiB | 34.5 GiB | 58.7 GiB |
| Muse Inference 0.1.0rc7, INT4 | 18.9 GiB | 19.4 GiB | 20.9 GiB |
| botdev-metal 0.15.3, INT4 | 23.2 GiB | 26.2 GiB | 32.5 GiB |

- **How I counted.** The highest app plus wired plus compressed memory from `vm_stat` while loading or answering, less what was in use before each start.
- **Max fans.** The GPU throttled for 1.4% of the first session and 9.4% of the second, in the 128K tests named above.

## The setup

- **Splash.** [incoai/splash](https://github.com/incoai/splash) 1.9.3, tag commit `0f6074d4`, BF16 activations and KV cache, disk cache off. Runs `604fcbc8a52e`, `4ffa768203c7`, `60684441fd99`.
- **mlx-serve.** [ddalcu/mlx-serve](https://github.com/ddalcu/mlx-serve) 27.1.1, tag commit `4347e472`. Runs `cf723e5f175d`, `d94b7c494e81`, `1259e3f0e323`.
- **oMLX.** [jundot/omlx](https://github.com/jundot/omlx) 0.8.9 with its custom kernels, DFlash on, 8-bit prefill off. It takes no context setting. Runs `aadd008b1e46`, `01829575f252`, `9f21d5f33adf` on BF16 and `e758df343cdb`, `1dac236757bd`, `cc126e1a0fbb` on 8-bit.
- **Ciru RCS.** [0.2.0-beta.47](https://rcs.ciru.ai), a public beta, on its Pure quality preset. I turned 8-bit arithmetic and the disk prompt cache off. It runs as an app, so it has no run id of mine. My first try ran without its draft model, because I had named the folder wrong. I threw those rows out and ran it again.
- **TensorFold.** [ashhart/TensorFold](https://github.com/ashhart/TensorFold) 1.5.2, tag commit `ea1914d9`. Runs `6610ef4aa5c2`, `07b0e5724082`, `c186c33027f8`. Version 1.5.3 came out on 2 Jan 2027 at 08:04 SGT. I have not run it on this model.
- **Rapid-MLX.** [raullenchai/Rapid-MLX](https://github.com/raullenchai/Rapid-MLX) 1.2.7, commit `0df70c30`. Runs `cb53ae542eb4`, `ce911db84008`, `3e2dd514cccd`.
- **Muse Inference.** [meta-models/muse-inference](https://github.com/meta-models/muse-inference) 0.1.0rc7, a **pre-release**. Runs `b3137e68a4c0`, `241858778d3d`, `ceaa62913b1d`.
- **botdev-metal.** 0.15.3 from [botdevhq/mlx-serve-releases](https://huggingface.co/botdevhq/mlx-serve-releases) at `1ac5d9f1`. It is closed source. I kept the KV cache in BF16 and set its five switches that turn 8-bit arithmetic off. Runs `6528d626f3a3`, `1fe837e98d67`, `1662be88d9d8`.
- **Requests.** One user, streamed, 512-token replies, temperature 1.0, top-p 0.95, top-k 64, `reasoning_effort` xhigh. Context 196,608 where the engine takes one.
- **Prompts.** 5 mixed prompts a size, the same text for every engine. They came to 3,687 to 4,303 tokens at 4K, 30,680 to 32,373 at 32K and 120,004 to 124,187 at 128K.
- **Order.** A fresh server for each engine and size. One untimed prompt, then the 5 timed ones. Every prompt starts with a random line, and no timed prompt had more than 146 cached tokens.
- **Left out.** I also ran Strata 0.2.49 and botdev-metal on full-size weights. Their own pages point to smaller packs for this model, so I don't think that was a fair test of either. I ran Tessera 0.8.28 too, and had not tuned it for this model.
- **Mac.** Mac Studio M5 Ultra, 512 GB, macOS 27.3.
- **Times.** 2 Jan 2027, 06:53 to 11:30 SGT and 11:34 to 12:12 SGT.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need an Apple silicon Mac with 96 GB of memory or more for the full-size weights, and about 65 GiB of free space. These two setups are stable releases.

Fetch Meta's weights and its draft model.

```bash
uvx --from huggingface_hub hf download meta-models/Muse-Glimmer-1.5-30B --revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa --local-dir glimmer
```

```bash
uvx --from huggingface_hub hf download meta-models/Muse-Glimmer-1.5-30B-assistant --revision f8417c127ef82fd30337acd210ea2a89c9f9f65c --local-dir glimmer-assistant
```

**mlx-serve.** Fetch the release, unpack it and start it.

```bash
mkdir -p mlx-serve-27.1.1 && curl -fL -o mlx-serve-27.1.1.tar.gz https://github.com/ddalcu/mlx-serve/releases/download/v27.1.1/mlx-serve-bin-macos-arm64.tar.gz && tar -xzf mlx-serve-27.1.1.tar.gz -C mlx-serve-27.1.1
```

```bash
mlx-serve-27.1.1/mlx-serve-macos-arm64/mlx-serve --model glimmer --serve --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1 --drafter glimmer-assistant
```

**Splash.** Fetch the release, unpack it and start it.

```bash
curl -fL -o splash-1.9.3.tar.gz https://github.com/incoai/splash/releases/download/1.9.3/splash-1.9.3-arm64-macos26.tar.gz && tar -xzf splash-1.9.3.tar.gz
```

```bash
splash-1.9.3-arm64-macos26/python/bin/python3.13 splash-1.9.3-arm64-macos26/install/launcher.py serve --model local/glimmer --served-model-name glimmer --model-dir "$PWD/glimmer" --draft-model "$PWD/glimmer-assistant" --offline --host 127.0.0.1 --port 8000 --no-webui --max-context 196608 --max-concurrent-requests 1 --idle-release off --max-cache-disk 0 --activations bf16 --kv-format bf16 --weights original --disable-ane
```

Send a request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "glimmer", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 4096, "temperature": 1.0, "top_p": 0.95, "top_k": 64, "reasoning_effort": "xhigh"}' | python3 -m json.tool
```

- **oMLX on the 8-bit pack.** The full lines are in [finding 95](../95_muse_glimmer15_8bit_omlx_089/README.md), same version and same pack.
- **TensorFold.** Its install line is in [finding 96](../96_mistral5_nano_eight_engines/README.md). Add `--drafter glimmer-assistant` to its serve line.
- **Ciru RCS.** Name the draft model's folder `Muse-Glimmer-1.5-30B-assistant` and keep it beside the model, or the app runs without it.
- These are the serve flags I used, with my folder names shortened. I fetched the weights with my own checked downloader, so I did not run the `hf download` lines as written.

## Check it yourself

- [cold_rows.csv](cold_rows.csv) holds 186 requests, both controls included. `in_tables` is 1 for the rows behind the tables and 0 for the controls and the first 128K run of the two throttled setups. `state` is `first` for the untimed prompt and `cold` for the timed ones. `prompt_sha` is the prompt's SHA-256.
- This file has its own columns, so `tools/summarize.py` does not read it.

## What I did not verify

- Whether the timed replies are right. I read none of them.
- A second start, except for the two throttled cells.
- The KL figure. It is the pack author's own.
- Whether botdevhq's repack matches Meta's INT4. That is its card's claim.
- Code prompts, repeated prompts, several users at once and images.

## Credit

Splash is by [incoai](https://github.com/incoai). mlx-serve is by [@ddalcu](https://x.com/ddalcu). oMLX is by [@jundotkim](https://x.com/jundotkim). Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X). TensorFold is by [@ashxhart](https://x.com/ashxhart). Rapid-MLX is by [raullenchai](https://github.com/raullenchai). Muse Inference, Muse Glimmer 1.5 and its draft model are by Meta. botdev-metal is by botdevhq ([@ebrlio](https://x.com/ebrlio) on X). The 8-bit pack is by [Xylolabs](https://huggingface.co/Xylolabs). If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
