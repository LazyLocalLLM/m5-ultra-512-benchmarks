# Finding 96. Mistral 5 Nano on eight engines, TensorFold 1.5.2 is fastest on Mistral's own weights at 113.8 to 125.2 tok/s

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Mistral 5 Nano is Mistral's 95B model. I gave eight engines the same prompts, then timed how fast each one read the prompt and wrote the reply. Five ran Mistral's own weights. Three ran smaller or changed packs, so they have their own table.

**On Mistral's own weights and new mixed text, TensorFold 1.5.2 read and wrote fastest of five engines at every prompt size. It wrote Mistral 5 Nano at 125.2, 113.8 and 118.0 tok/s with 4K, 32K and 128K prompts and read them at 6,176.7, 6,782.1 and 5,959.0. MTPLX 3.2.1 wrote second fastest, at 116.2, 102.0 and 96.2. Three more engines ran smaller or changed packs, where Splash 1.9.3 led at 176.3, 181.9 and 161.5 tok/s. The two groups ran different weights, so they are not one race. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 2 Jan 2027.**

![Table chart of Mistral 5 Nano on eight engines, cold prefill and decode at 4K, 32K and 128K, sorted by decode at 128K. TensorFold 1.5.2, prefill 6,176.7, 6,782.1 and 5,959.0 tok/s, decode 125.2, 113.8 and 118.0 tok/s, 65.8 GiB peak memory at 128K. MTPLX 3.2.1, prefill 5,187.2, 5,469.8 and 5,152.4 tok/s, decode 116.2, 102.0 and 96.2 tok/s, 76.2 GiB peak memory at 128K. botdev-metal 0.15.3, prefill 3,737.9, 5,617.8 and 5,668.4 tok/s, decode 94.7, 88.4 and 89.4 tok/s, 76.6 GiB peak memory at 128K. mlx-serve 27.1.1, prefill 4,252.3, 3,861.2 and 3,611.3 tok/s, decode 96.3, 98.7 and 83.5 tok/s, 72.2 GiB peak memory at 128K. Ciru RCS beta.47, prefill 3,501.1, 3,135.4 and 2,246.2 tok/s, decode 95.7, 91.2 and 80.8 tok/s, 80.6 GiB peak memory at 128K. Splash 1.9.3, prefill 7,524.8, 8,164.4 and 8,136.7 tok/s, decode 176.3, 181.9 and 161.5 tok/s, 62.6 GiB peak memory at 128K. Strata 0.2.49, prefill 3,152.8, 3,145.0 and 2,903.9 tok/s, decode 136.6, 135.1 and 124.6 tok/s, 65.4 GiB peak memory at 128K. oMLX 0.8.9, prefill 4,990.4, 5,294.5 and 5,091.4 tok/s, decode 126.2, 129.0 and 121.5 tok/s, 62.8 GiB peak memory at 128K.](chart_mixed.png)

"GB" on the chart is GiB, the way Apple counts memory. Agent work and code could be faster than this. Every prompt here was new, and the text was mixed.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The leader of each table is bold.

Mistral's own weights, mixed text, cold.

| Prompt | TensorFold 1.5.2 | MTPLX 3.2.1 | botdev-metal 0.15.3 | mlx-serve 27.1.1 | Ciru RCS beta.47 |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **6,176.7** tok/s<br>Decode: **125.2** tok/s<br>n = 5 | Prefill: 5,187.2 tok/s<br>Decode: 116.2 tok/s<br>n = 5 | Prefill: 3,737.9 tok/s<br>Decode: 94.7 tok/s<br>n = 5 | Prefill: 4,252.3 tok/s<br>Decode: 96.3 tok/s<br>n = 5 | Prefill: 3,501.1 tok/s<br>Decode: 95.7 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **6,782.1** tok/s<br>Decode: **113.8** tok/s<br>n = 5 | Prefill: 5,469.8 tok/s<br>Decode: 102.0 tok/s<br>n = 5 | Prefill: 5,617.8 tok/s<br>Decode: 88.4 tok/s<br>n = 5 | Prefill: 3,861.2 tok/s<br>Decode: 98.7 tok/s<br>n = 5 | Prefill: 3,135.4 tok/s<br>Decode: 91.2 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **5,959.0** tok/s<br>Decode: **118.0** tok/s<br>n = 5 | Prefill: 5,152.4 tok/s<br>Decode: 96.2 tok/s<br>n = 5 | Prefill: 5,668.4 tok/s<br>Decode: 89.4 tok/s<br>n = 5 | Prefill: 3,611.3 tok/s<br>Decode: 83.5 tok/s<br>n = 5 | Prefill: 2,246.2 tok/s<br>Decode: 80.8 tok/s<br>n = 5 |

Smaller or changed packs, mixed text, cold. Do not set these against the table above.

| Prompt | Splash 1.9.3 | Strata 0.2.49 | oMLX 0.8.9 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **7,524.8** tok/s<br>Decode: **176.3** tok/s<br>n = 5 | Prefill: 3,152.8 tok/s<br>Decode: 136.6 tok/s<br>n = 5 | Prefill: 4,990.4 tok/s<br>Decode: 126.2 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **8,164.4** tok/s<br>Decode: **181.9** tok/s<br>n = 5 | Prefill: 3,145.0 tok/s<br>Decode: 135.1 tok/s<br>n = 5 | Prefill: 5,294.5 tok/s<br>Decode: 129.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **8,136.7** tok/s<br>Decode: **161.5** tok/s<br>n = 5 | Prefill: 2,903.9 tok/s<br>Decode: 124.6 tok/s<br>n = 5 | Prefill: 5,091.4 tok/s<br>Decode: 121.5 tok/s<br>n = 5 |

- **TensorFold led all six cells of its table.** At 128K it wrote 118.0 tok/s against 96.2 for MTPLX. 118.0 / 96.2 = 1.2 times.
- **Splash led all six cells of the other table.** It and oMLX read the same pack. At 128K Splash wrote 161.5 against 121.5. 161.5 / 121.5 = 1.3 times. Splash also used an extra draft model.
- **One start carries each cell.** Small gaps in decode could be the start and not the engine.
- **The replies are mostly reasoning text.** The model has no thinking off, so reasoning effort was low.

Decode moved a lot from one prompt to the next, because every engine here guesses ahead and some text is easier to guess. This is the lowest and highest of the 5 runs, in tok/s.

| Engine | 4K | 32K | 128K |
|---|---|---|---|
| TensorFold 1.5.2 | 119.6 to 135.6 | 112.3 to 120.3 | 99.4 to 179.0 |
| MTPLX 3.2.1 | 94.2 to 129.9 | 89.8 to 104.2 | 93.0 to 99.5 |
| botdev-metal 0.15.3 | 92.4 to 100.4 | 86.8 to 99.7 | 85.5 to 123.7 |
| mlx-serve 27.1.1 | 94.2 to 107.3 | 90.5 to 108.3 | 79.5 to 92.8 |
| Ciru RCS beta.47 | 90.3 to 106.3 | 87.1 to 107.0 | 76.6 to 99.6 |
| Splash 1.9.3 | 150.8 to 186.8 | 157.9 to 191.4 | 156.0 to 175.3 |
| Strata 0.2.49 | 131.6 to 152.3 | 129.6 to 138.5 | 113.5 to 135.5 |
| oMLX 0.8.9 | 115.4 to 133.4 | 124.3 to 131.3 | 113.0 to 136.2 |

## I checked TensorFold again

ELI5: TensorFold's lead was big enough to double check. I timed it a second way the same evening, and checked that its answers on long prompts were right. mlx-serve ran the same test as the yardstick.

Two new prompts at each size, no streaming. I timed a 1-token reply, then a 512-token reply, and used the difference. All in tok/s.

| Prompt | Prefill, TensorFold | Prefill, mlx-serve | Decode, TensorFold | Decode, mlx-serve |
|---|---|---|---|---|
| **4K** | 6,538.2 and 6,329.9 | 4,114.3 and 4,182.7 | 139.6 and 122.3 | 114.3 and 95.8 |
| **32K** | 6,786.4 and 6,778.6 | 3,842.3 and 3,828.2 | 106.4 and 117.7 | 89.8 and 96.7 |
| **128K** | 5,990.3 and 5,997.7 | 3,572.9 and 3,631.9 | 106.4 and 104.3 | 87.6 and 89.5 |

- **TensorFold was ahead on 6 of 6 prompts**, by 1.2 to 1.3 times on decode.
- **Its 128K decode came in lower than the main test.** It was 106.4 and 104.3, against a median of 118.0. So 118.0 is on the high side of what I have seen.
- **Hidden codes.** I hid five codes in each of 9 prompts up to 128K. Both engines found 45 of 45.
- **Tool calls.** Both engines made the right call 16 of 16 times, 8 on a 32K agent conversation and 8 on a 9K one.
- I did not recheck the other six engines.

## The packs, and how far they drift

ELI5: A smaller pack often runs faster but may answer a little differently. KL measures that drift, and 0 means identical. Each author measured it their own way, so do not rank these figures against each other.

| Pack | Engines | What changed | KL, by its author |
|---|---|---|---|
| [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) at `8b1fcd46`, 59.0 GiB | TensorFold, mlx-serve, Ciru RCS | Nothing, Mistral's files | none needed |
| [Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality](https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality) at `ed1ed072`, 59.0 GiB | MTPLX | Nothing. I matched the SHA-256 of all four weight files to Mistral's | none needed, see below |
| [botdevhq/Mistral-5-Nano-95B-MLX-Lossless](https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-Lossless) at `faa3a23d`, 57.6 GiB | botdev-metal | A lossless repack, by its card. I did not check it | none |
| [mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp](https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp) at `61c1d01d`, 54.5 GiB | Splash, oMLX | Mistral's experts kept, the rest mostly in 8 bits | 0.0026 on code (64 prompts), 0.14 on multilingual text (304 prompts), against the original rounded to FP8 |
| [strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata](https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata) Ultra at `d0bfcb0c`, 47.2 GiB | Strata | Experts at 4.02 bits, the rest mostly in 8 bits, by its card | 0.0097 over 5,760 tokens, against the original |

- **MTPLX's card does print a KL, 0.0051.** Its author says that is the cost of 16-bit arithmetic against a 32-bit calculation, on any engine. It is not a change to the weights.

## Against the baseline

- **I have no `mlx-lm` row for this model.** Mistral ships it in its own layout, and I did not try `mlx-lm` on it. mlx-serve on Mistral's own files is the reference here.
- **The control was in line.** mlx-serve 26.12.6 at 32K read at 3,962.6 tok/s and wrote at 92.1. Over four sessions in [finding 94](../94_mistral5_flash_three_engines/README.md) it read at 3,942.7 to 3,960.3 and wrote at 92.1 to 98.9.
- **This is not my full standard test.** I ran no code prompts and no repeated prompts.

## Memory and heat

| Engine | 4K | 32K | 128K |
|---|---|---|---|
| TensorFold 1.5.2 | 65.4 GiB | 65.5 GiB | 65.8 GiB |
| MTPLX 3.2.1 | 65.8 GiB | 70.2 GiB | 76.2 GiB |
| botdev-metal 0.15.3 | 64.3 GiB | 66.4 GiB | 76.6 GiB |
| mlx-serve 27.1.1 | 68.0 GiB | 69.9 GiB | 72.2 GiB |
| Ciru RCS beta.47 | 79.7 GiB | 79.8 GiB | 80.6 GiB |
| Splash 1.9.3 | 56.2 GiB | 57.4 GiB | 62.6 GiB |
| Strata 0.2.49 | 56.2 GiB | 58.6 GiB | 65.4 GiB |
| oMLX 0.8.9 | 59.7 GiB | 61.0 GiB | 62.8 GiB |

- **How I counted.** The highest app plus wired plus compressed memory from `vm_stat` while loading or answering, less what was in use before each start.
- **TensorFold kept no prompt cache at about 124K tokens.** One prompt was bigger than its cache budget. That keeps its memory low, and it means a follow-up question at 128K would read the prompt again.
- **Ciru's preset is different.** It opens a 1M-token context with 8 slots, so its memory is not like for like.
- **Max fans.** The GPU throttled for 0.0% of both jobs.

## The setup

- **TensorFold.** [ashhart/TensorFold](https://github.com/ashhart/TensorFold) 1.5.2, tag commit `ea1914d9`, defaults. Runs `c0467e80b8bf`, `38482e7a0b21`, `b0625b68e9c4`. Version 1.5.3 came out on 2 Jan 2027 at 08:04 SGT, after this test. I have not run it on this model.
- **MTPLX.** [youssofal/MTPLX](https://github.com/youssofal/MTPLX) 3.2.1, tag commit `b15fa590`, SSD session cache off. Runs `f0773112a3e5`, `cc833ff7aa69`, `b46590d195d1`.
- **botdev-metal.** 0.15.3 from [botdevhq/mlx-serve-releases](https://huggingface.co/botdevhq/mlx-serve-releases) at `1ac5d9f1`. It is closed source. I kept the KV cache in BF16 and set its five switches that turn 8-bit arithmetic off. Runs `2efdca9b27cf`, `2cefd0b81c9e`, `56979f941fac`.
- **mlx-serve.** [ddalcu/mlx-serve](https://github.com/ddalcu/mlx-serve) 27.1.1, tag commit `4347e472`, defaults. Runs `b78df858b161`, `37c8459ed5e5`, `e0c3127286c5`.
- **Ciru RCS.** [0.2.0-beta.47](https://rcs.ciru.ai), a public beta, on its Pure quality preset. I turned 8-bit arithmetic and the disk prompt cache off. It runs as an app, so it has no run id of mine.
- **Splash.** [incoai/splash](https://github.com/incoai/splash) 1.9.3, tag commit `0f6074d4`, BF16 activations and KV cache, disk cache off. Its draft model is [tlwu/NemoChonk-Nano-95B-A7B-DFlash2](https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2) at `9ab9d4aa`. Runs `02acc2606056`, `7da9f4560c71`, `aaaa7348efa9`.
- **Strata.** [Niko1221/Strata](https://github.com/Niko1221/Strata) 0.2.49, tag commit `3a78c82f`, built from source, with its DMTP5 drafter. Runs `922ddc0897a4`, `4a74eec22488`, `231342359490`.
- **oMLX.** [jundot/omlx](https://github.com/jundot/omlx) 0.8.9 with its custom kernels, MTP drafting on, 8-bit prefill off. It takes no context setting. Runs `e720b9ea97d5`, `c2caa7afdcec`, `9e0b6c27d382`.
- **Requests.** One user, streamed, 512-token replies, temperature 1.0, top-p 1.0, min-p 0.005, `reasoning_effort` low. Context 196,608 where the engine takes one.
- **Prompts.** 5 mixed prompts a size, the same text for every engine. They came to 3,428 to 4,615 tokens at 4K, 30,227 to 31,583 at 32K and 121,902 to 124,836 at 128K.
- **Order.** A fresh server for each engine and size. One untimed prompt, then the 5 timed ones. Every prompt starts with a random line, and no timed prompt had more than 14 cached tokens.
- **Left out.** I also ran Tessera 0.8.28. I had not tuned its settings for this model, so its rows are not here.
- **Mac.** Mac Studio M5 Ultra, 512 GB, macOS 27.3.
- **Times.** 2 Jan 2027, 05:23 to 06:39 SGT. The recheck ran 21:42 to 21:57 SGT the same day.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need an Apple silicon Mac with 96 GB of memory or more and about 65 GiB of free space. All the versions here are releases, except Ciru RCS, which is a public beta.

**TensorFold, on Mistral's own weights.** Fetch the release I ran and unpack it.

```bash
curl -fL -o tensorfold-1.5.2.tar.gz https://github.com/ashhart/TensorFold/releases/download/v1.5.2/tensorfold-1.5.2-macos-arm64.tar.gz && tar -xzf tensorfold-1.5.2.tar.gz
```

Fetch Mistral's files.

```bash
uvx --from huggingface_hub hf download mistralai/NemoChonk-Nano-95B-A7B-Preview --revision 8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07 --local-dir mistral5-nano
```

Start the server.

```bash
tensorfold-1.5.2-macos-arm64/bin/tensorfold-native serve mistral5-nano --name mistral5-nano --host 127.0.0.1 --port 8000 --context 196608 --parallel 1 --no-update-check
```

Send a request from a second Terminal window. The same request works for the other engines, with their own model name.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "mistral5-nano", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 2048, "temperature": 1.0, "top_p": 1.0, "min_p": 0.005, "reasoning_effort": "low"}' | python3 -m json.tool
```

**Splash, on the smaller pack.** Fetch the release, the pack and the draft model.

```bash
curl -fL -o splash-1.9.3.tar.gz https://github.com/incoai/splash/releases/download/1.9.3/splash-1.9.3-arm64-macos26.tar.gz && tar -xzf splash-1.9.3.tar.gz
```

```bash
uvx --from huggingface_hub hf download mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp --revision 61c1d01de54b593656b7120aadff1bf0b321c20f --local-dir mistral5-nano-oq4e
```

```bash
uvx --from huggingface_hub hf download tlwu/NemoChonk-Nano-95B-A7B-DFlash2 --revision 9ab9d4aa5aa89e631f4f2e8b640e96e03943abd6 --local-dir mistral5-nano-dflash2
```

Start the server.

```bash
splash-1.9.3-arm64-macos26/python/bin/python3.13 splash-1.9.3-arm64-macos26/install/launcher.py serve --model local/mistral5-nano-oq4e --served-model-name mistral5-nano-oq4e --model-dir "$PWD/mistral5-nano-oq4e" --draft-model "$PWD/mistral5-nano-dflash2" --offline --host 127.0.0.1 --port 8000 --no-webui --max-context 196608 --max-concurrent-requests 1 --idle-release off --max-cache-disk 0 --activations bf16 --kv-format bf16 --weights original --disable-ane
```

**mlx-serve, on Mistral's own weights.**

```bash
mkdir -p mlx-serve-27.1.1 && curl -fL -o mlx-serve-27.1.1.tar.gz https://github.com/ddalcu/mlx-serve/releases/download/v27.1.1/mlx-serve-bin-macos-arm64.tar.gz && tar -xzf mlx-serve-27.1.1.tar.gz -C mlx-serve-27.1.1
```

```bash
mlx-serve-27.1.1/mlx-serve-macos-arm64/mlx-serve --model mistral5-nano --serve --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1
```

**botdev-metal, on its own repack.** Unpack `botdev-metal-v0.15.3-darwin-arm64.tar.gz` from its Hugging Face page, then start it with this line.

```bash
BOTDEV_NO_I8_CSA=1 BOTDEV_NO_I8_DENSE=1 BOTDEV_NO_I8_MOE=1 BOTDEV_NO_IDX_I8=1 BOTDEV_NO_LONG_I8_CSA=1 bin/botdev-metal serve --model mistral5-nano-lossless --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1 --kv-quant bf16 --no-vision --batch-ctx 81920 --prefix-cache-slots 8 --idle-release-sec 300
```

- **MTPLX.** The full lines are in [finding 93](../93_mistral5_nano_mtplx_320/README.md), same version and same pack.
- **Ciru RCS.** Install the app, pick Mistral 5 Nano and the Pure quality preset, then press Load.
- **Strata and oMLX.** I built both from source at the tags above. Their own pages have the install steps.
- These are the serve flags I used, with my folder names shortened. I fetched the weights with my own checked downloader, so I did not run the `hf download` lines as written.

## Check it yourself

- [cold_rows.csv](cold_rows.csv) holds all 150 requests of the main test, the control included. `state` is `first` for the untimed prompt and `cold` for the timed ones. `prompt_sha` is the prompt's SHA-256.
- [recheck_rows.csv](recheck_rows.csv) holds the 62 rows of the evening check, speed, hidden codes and tool calls.
- These files have their own columns, so `tools/summarize.py` does not read them.

## What I did not verify

- Whether the timed replies are right. I read none of them. The hidden codes and tool calls cover TensorFold and mlx-serve only.
- Whether drafting changes TensorFold's words. At temperature 0 its replies with drafting on and off were worded differently on 4 of 4 prompts. I did not run the control that would say if that is plain rounding.
- A second start of the other six engines.
- The KL figures. They are the pack authors' own.
- Any quality score. Mistral gives no DeepSWE figure for this model, so it is not one of my picks.
- Code prompts, repeated prompts, several users at once and images.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). MTPLX is by [@Youssofal_](https://x.com/Youssofal_). botdev-metal is by botdevhq ([@ebrlio](https://x.com/ebrlio) on X). mlx-serve is by [@ddalcu](https://x.com/ddalcu). Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X). Splash is by [incoai](https://github.com/incoai). Strata is by [Niko1221](https://github.com/Niko1221). oMLX and the oQ format are by [@jundotkim](https://x.com/jundotkim). Splash's draft model is by [tlwu](https://huggingface.co/tlwu). Mistral 5 Nano Preview is by Mistral AI. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
