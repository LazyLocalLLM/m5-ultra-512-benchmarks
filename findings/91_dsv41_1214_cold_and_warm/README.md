# Finding 91. DeepSeek V4.1 Flash 1214 on six engines, cold and warm prompts, and a correction to my Ciru prefill figures

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **ONE UNRELEASED BRANCH AND ONE FORK.** SiOQ is the `sioq` branch of gilby/TensorFold at commit `cc9ffec7`, not a release. botdev.12 is a tag on botdevhq's fork of mlx-serve, not an upstream release. Ciru RCS beta.39 is a public beta.

ELI5: This model looks words up in a 189 GiB table that sits on the SSD. The first time it sees your text, it has to fetch the rows. The second time, they may already be in memory. I timed Ciru on text it had just read and called that its prefill speed. That was my mistake, not Ciru's. So I timed six engines both ways.

**On new text at 32K, mlx-serve 26.12.6 read fastest, at 4,673.0 tok/s, and Ciru RCS beta.39 read at 2,247.5. On the same text again, mlx-serve read at 4,958.7 and Ciru at 4,768.1. The other five engines lose 0.1 to 0.7 seconds to a cold 32K prompt. Ciru loses 6.7. Ciru had the highest decode at 32K both ways, 103.1 and 104.6 tok/s. The middle of 5 code prompts, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off, 27 Dec 2026.**

![Cold prefill in tok/s, six engines, each prompt size sorted fastest first. 4K, mlx-serve 3,589.8, botdevhq fork 3,472.5, TensorFold 2,562.7, SiOQ 2,249.0, oMLX 1,785.5, Ciru 1,464.4. 32K, mlx-serve 4,673.0, botdevhq fork 4,197.9, TensorFold 3,819.4, SiOQ 3,496.0, oMLX 3,469.9, Ciru 2,247.5. 128K, botdevhq fork 4,852.8, mlx-serve 4,817.7, TensorFold 3,977.6, oMLX 3,895.5, Ciru 3,420.3, SiOQ 3,191.7.](slide_cold_prefill.png)

![Warm prefill in tok/s, the same six engines and the same scale. 4K, mlx-serve 4,113.9, Ciru 3,898.1, botdevhq fork 3,506.4, TensorFold 2,598.2, SiOQ 2,545.6, oMLX 2,289.6. 32K, mlx-serve 4,958.7, Ciru 4,768.1, botdevhq fork 4,323.0, TensorFold 3,879.0, oMLX 3,759.5, SiOQ 3,579.1. 128K, botdevhq fork 4,862.2, mlx-serve 4,834.8, Ciru 4,745.1, TensorFold 3,987.0, oMLX 3,980.9, SiOQ 3,574.3.](slide_warm_prefill.png)

## What I got wrong

ELI5: I ran the same prompts twice and published the second go.

- **Finding 84.** I started Ciru RCS beta.34 twice on the same prompts and put the second start in the tables. Its mixed text prefill was 3,865.9, 4,716.6 and 4,731.5 tok/s at 4K, 32K and 128K. The first start read 2,050.1, 3,445.0 and 4,731.5. I printed both, but led with the warm one and called it the fastest of five engines.
- **The clue I missed.** In that first start, Ciru read the 4K code prompts at 1,370.8 tok/s. The same prompts straight after read at 3,870.7.
- **Where it spread.** The Ciru prefill bars in the charts of [finding 84](../84_dsv41_1214_ciru_rcs_beta34/README.md), [85](../85_dsv41_1214_updates_1218/README.md), [89](../89_dsv41_1214_tensorfold_149_main/README.md) and [90](../90_dsv41_1214_sioq_098/README.md) are that second start. So is Ciru's prefill in the front page table.
- **Other engines.** I reused the same prompts in every DeepSeek 1214 run from 15 to 24 Dec and did not log what was in memory. So I can't say which of those prefill rows were cold. In the new test the other five differ by 1.00 to 1.28 times.
- **Decode.** I see no steady cold or warm effect on decode here.

This page replaces those prefill comparisons. The two tests used different prompts and versions, so do not subtract one from the other.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Both speeds come from the same requests. The leader of each row is bold. Decode swings a lot from reply to reply, so small decode gaps mean little.

**Cold, new text.**

| Prompt | mlx-serve 26.12.6 | botdevhq fork, botdev.12 | TensorFold 1.4.10 | SiOQ `cc9ffec7`, unreleased | oMLX 0.8.9 | Ciru RCS beta.39, INT8 off |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **3,589.8** tok/s<br>Decode: 79.4 tok/s<br>n = 5 | Prefill: 3,472.5 tok/s<br>Decode: 86.5 tok/s<br>n = 5 | Prefill: 2,562.7 tok/s<br>Decode: **104.8** tok/s<br>n = 5 | Prefill: 2,249.0 tok/s<br>Decode: 90.6 tok/s<br>n = 5 | Prefill: 1,785.5 tok/s<br>Decode: 76.6 tok/s<br>n = 5 | Prefill: 1,464.4 tok/s<br>Decode: 98.8 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,673.0** tok/s<br>Decode: 78.2 tok/s<br>n = 5 | Prefill: 4,197.9 tok/s<br>Decode: 80.3 tok/s<br>n = 5 | Prefill: 3,819.4 tok/s<br>Decode: 87.4 tok/s<br>n = 5 | Prefill: 3,496.0 tok/s<br>Decode: 99.1 tok/s<br>n = 5 | Prefill: 3,469.9 tok/s<br>Decode: 72.1 tok/s<br>n = 5 | Prefill: 2,247.5 tok/s<br>Decode: **103.1** tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 4,817.7 tok/s<br>Decode: 75.8 tok/s<br>n = 5 | Prefill: **4,852.8** tok/s<br>Decode: 79.6 tok/s<br>n = 5 | Prefill: 3,977.6 tok/s<br>Decode: 93.5 tok/s<br>n = 5 | Prefill: 3,191.7 tok/s<br>Decode: 93.7 tok/s<br>n = 5 | Prefill: 3,895.5 tok/s<br>Decode: 73.9 tok/s<br>n = 5 | Prefill: 3,420.3 tok/s<br>Decode: **100.2** tok/s<br>n = 5 |

**Warm, the same text again.**

| Prompt | mlx-serve 26.12.6 | botdevhq fork, botdev.12 | TensorFold 1.4.10 | SiOQ `cc9ffec7`, unreleased | oMLX 0.8.9 | Ciru RCS beta.39, INT8 off |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **4,113.9** tok/s<br>Decode: 89.5 tok/s<br>n = 5 | Prefill: 3,506.4 tok/s<br>Decode: 82.1 tok/s<br>n = 5 | Prefill: 2,598.2 tok/s<br>Decode: 99.1 tok/s<br>n = 5 | Prefill: 2,545.6 tok/s<br>Decode: 107.0 tok/s<br>n = 5 | Prefill: 2,289.6 tok/s<br>Decode: 78.8 tok/s<br>n = 5 | Prefill: 3,898.1 tok/s<br>Decode: **110.3** tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,958.7** tok/s<br>Decode: 82.8 tok/s<br>n = 5 | Prefill: 4,323.0 tok/s<br>Decode: 77.1 tok/s<br>n = 5 | Prefill: 3,879.0 tok/s<br>Decode: 94.5 tok/s<br>n = 5 | Prefill: 3,579.1 tok/s<br>Decode: 96.5 tok/s<br>n = 5 | Prefill: 3,759.5 tok/s<br>Decode: 73.0 tok/s<br>n = 5 | Prefill: 4,768.1 tok/s<br>Decode: **104.6** tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 4,834.8 tok/s<br>Decode: 78.4 tok/s<br>n = 5 | Prefill: **4,862.2** tok/s<br>Decode: 75.8 tok/s<br>n = 5 | Prefill: 3,987.0 tok/s<br>Decode: 83.2 tok/s<br>n = 5 | Prefill: 3,574.3 tok/s<br>Decode: 83.3 tok/s<br>n = 5 | Prefill: 3,980.9 tok/s<br>Decode: 69.4 tok/s<br>n = 5 | Prefill: 4,745.1 tok/s<br>Decode: **100.9** tok/s<br>n = 5 |

## What a cold prompt costs

ELI5: How much longer you wait for the first word when the text is new, then warm prefill as a multiple of cold.

| Engine | 4K | 32K | 128K |
|---|---|---|---|
| mlx-serve 26.12.6 | 0.24 s, 1.18 times | 0.38 s, 1.06 times | 0.09 s, 1.00 times |
| botdevhq fork, botdev.12 | 0.11 s, 1.07 times | 0.20 s, 1.03 times | 0.03 s, 1.00 times |
| TensorFold 1.4.10 | 0.02 s, 1.01 times | 0.07 s, 1.01 times | 0.07 s, 1.00 times |
| SiOQ `cc9ffec7`, unreleased | 0.17 s, 1.10 times | 0.21 s, 1.03 times | 3.86 s, 1.12 times |
| oMLX 0.8.9 | 0.54 s, 1.28 times | 0.71 s, 1.09 times | 0.58 s, 1.02 times |
| Ciru RCS beta.39, INT8 off | 1.71 s, 2.66 times | 6.66 s, 2.12 times | 9.46 s, 1.39 times |

Each cell compares a prompt with itself, then takes the middle of the 5.

SSD read for a cold prompt, GiB, the middle of 5. The counter covers the whole Mac.

| Engine | 4K | 32K | 128K |
|---|---|---|---|
| mlx-serve 26.12.6 | 2.1 | 8.3 | 13.5 |
| botdevhq fork, botdev.12 | 2.0 | 8.3 | 13.5 |
| TensorFold 1.4.10 | 1.6 | 9.1 | 31.9 |
| SiOQ `cc9ffec7`, unreleased | 1.7 | 9.3 | 32.1 |
| oMLX 0.8.9 | 2.0 | 8.6 | 13.4 |
| Ciru RCS beta.39, INT8 off | 2.1 | 8.3 | 13.8 |

Ciru and mlx-serve read the same 8.3 GiB for a cold 32K prompt. The gap is in how long each one waits for it.

## How each engine does prefill

ELI5: Every engine reads the prompt in chunks and needs table rows for each chunk. What differs is whether it fetches the rows early, while the GPU is busy, or waits for them.

| Engine | Prompt chunk, tokens | How it reads the table | When it reads | Where rows stay | Extra wait, cold 32K | How I know |
|---|---|---|---|---|---|---|
| mlx-serve 26.12.6 | Up to 8,192 | Asks macOS for the rows early, then reads on up to 32 threads | Ahead, on its own thread, while the GPU works | macOS file cache | 0.4 s | Its source at the tag |
| botdevhq fork, botdev.12 | Up to 8,192 | The same design, from the same code base | Ahead, on its own thread, while the GPU works | macOS file cache | 0.2 s | Its source at the tag |
| TensorFold 1.4.10 | Up to 8,192 | Straight from the SSD, past the file cache, on 16 threads | Starts a chunk's rows together, and prepares the next chunk while the GPU works | Its own memory | 0.1 s | Its source at the tag and its log |
| SiOQ `cc9ffec7`, unreleased | Up to 4,096 | Straight from the SSD, past the file cache, on 32 threads | Starts a chunk's rows together, and prepares the next chunk while the GPU works | Its own memory | 0.2 s | Its source at the commit and its log |
| oMLX 0.8.9 | 2,048 by its default | Reads rows with a pool of up to 48 workers | Ahead, on a background thread. It can start the next chunk's first table early | macOS file cache | 0.7 s | Its source at the tag |
| Ciru RCS beta.39 | 16,384 | Maps the 189 GiB file into memory | Not known. The wait grows with the GiB it reads | macOS file cache | 6.7 s | Closed source. Its log and my timings |

- **Ciru's next update.** Ciru says a fix for this is built for the next beta. I have not tested it. I will rerun these prompts when it is out.
- **No 8-bit prefill.** Ciru's two INT8 switches were set to 0 and oMLX's A8 prefill was off. SiOQ's log says BF16. mlx-serve's INT8 path needs an affine pack, by its source, and this pack is not one. I found no 8-bit prefill path in the fork or in TensorFold's Metal files for this model.
- **Reading source is not a trace.** I read how the code is laid out. I did not trace each engine as it ran.

## TensorFold 1.5.0

ELI5: 1.5.0 came out on 27 Dec, so I ran it the next morning on the same prompts. For one user it reads the same.

Prefill / decode in tok/s, the middle of 5.

| Prompt | 1.4.10 cold | 1.5.0 cold | 1.4.10 warm | 1.5.0 warm |
|---|---|---|---|---|
| 4K | 2,562.7 / 104.8 | 2,567.3 / 89.2 | 2,598.2 / 99.1 | 2,605.5 / 92.8 |
| 32K | 3,822.0 / 91.3 | 3,831.6 / 84.1 | 3,876.6 / 90.6 | 3,881.4 / 87.4 |
| 128K | 3,977.6 / 93.5 | 3,983.6 / 87.3 | 3,987.0 / 83.2 | 3,993.5 / 85.6 |

The 32K row ran both versions on 28 Dec. The 1.4.10 rows at 4K and 128K are from 27 Dec. The lower decode at some sizes is the sampled replies differing. On three fixed prompts at temperature 0, both versions wrote the same text, within 0.2 tok/s of each other. Those three are not in the rows file.

## The setup

- **Mac.** Mac Studio M5 Ultra, 80 GPU cores, 512 GB, macOS 27.3. Fans held at maximum. No throttling.
- **Cold.** A fresh server, with the table emptied from macOS's file cache once after the model loaded. One untimed prompt ran first. Then each of 5 new prompts was sent once.
- **Warm.** The same prompt sent again straight after.
- **Prompts.** Slices of Python 3.9's own library, not used in any earlier DeepSeek 1214 run. They came to 3,792 to 6,592 tokens at 4K, 26,932 to 35,670 at 32K and 112,602 to 126,381 at 128K. Every engine got the same text.
- **Requests.** One user, streamed, temperature 1.0, top-p 1.0, 512-token replies. A random first line kept prompt caches out, and every server reported 0 cached tokens.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token. **Decode** is reply tokens less one, over the time from the first streamed piece to the last.
- **Times.** 27 Dec 2026, 20:17 to 22:23 SGT for the six engines. 28 Dec, 01:29 to 01:54 SGT for TensorFold 1.5.0.

Peak memory while serving, whole Mac, GiB. App plus wired plus compressed memory, read once a second. It leaves out macOS's file cache.

| Engine | 4K | 32K | 128K |
|---|---|---|---|
| mlx-serve 26.12.6 | 314.2 | 317.8 | 323.0 |
| botdevhq fork, botdev.12 | 311.7 | 319.3 | 322.0 |
| TensorFold 1.4.10 | 322.9 | 324.4 | 329.3 |
| SiOQ `cc9ffec7`, unreleased | 326.0 | 327.3 | 332.1 |
| oMLX 0.8.9 | 319.0 | 318.9 | 320.2 |
| Ciru RCS beta.39, INT8 off | 330.4 | 328.7 | 329.0 |

| Engine | Weights | Lookup table |
|---|---|---|
| Ciru, oMLX | [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) at `1589ebaa` | DeepSeek's own files |
| TensorFold | The same files | Repacked with TensorFold's packer |
| SiOQ | [unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax](https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax) at `6a16f767` | The same repacked table |
| mlx-serve, botdev.12 | [ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless) at `460273ee` | Supplied with that pack |

## Run it yourself

> **WARNING. SiOQ `cc9ffec7` IS AN UNRELEASED BRANCH AND botdev.12 IS A FORK.** Either may change or vanish. The stable choices are TensorFold and mlx-serve.

ELI5: Start one engine fresh, then send it a text it has never seen, twice. [cold_warm.py](cold_warm.py) does the sending and prints both speeds.

Start commands. The steps to fetch the weights and pack the table are in [finding 82](../82_dsv41_1214_four_engines/README.md).

**mlx-serve 26.12.6**

```bash
curl -fL -o mlx-serve-bin-macos-arm64.tar.gz https://github.com/ddalcu/mlx-serve/releases/download/v26.12.6/mlx-serve-bin-macos-arm64.tar.gz
shasum -a 256 mlx-serve-bin-macos-arm64.tar.gz
mkdir -p mlx-serve-26.12.6 && tar -xzf mlx-serve-bin-macos-arm64.tar.gz -C mlx-serve-26.12.6
```

The checksum I got is `0fc4cddd1fdb2ec8735685be384a15e49909de6186fb05c8b172ffdd93635fdf`.

```bash
MLX_SERVE_DSV41_HEAD8=0 mlx-serve-26.12.6/mlx-serve-macos-arm64/mlx-serve --model dsv41-1214-ddalcu --serve --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1 --no-decode-attn-quant
```

**botdevhq fork, botdev.12.** Build it as [finding 85](../85_dsv41_1214_updates_1218/README.md) shows, at the tag `v26.12.4-botdev.12`.

```bash
MLX_SERVE_DSV41_HEAD8=0 ./zig-out/bin/mlx-serve --model dsv41-1214-ddalcu --serve --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1 --no-decode-attn-quant --kv-quant off --prefill-chunk 8192 --dspark
```

**TensorFold 1.4.10.** The standard macOS archive from [its release page](https://github.com/ashhart/TensorFold/releases/tag/v1.4.10), unpacked. Put its folder in place of `tensorfold-1.4.10`.

```bash
TF_EXPERIMENTAL=deepseek TF_DSV41_ENGRAM_DIR="$PWD/dsv41-1214-engram" tensorfold-1.4.10/bin/tensorfold-dsv41 serve dsv41-1214 --name dsv41-1214 --host 127.0.0.1 --port 8000 --context 196608 --parallel 1 --no-update-check
```

**SiOQ, unreleased.** Build it as [finding 90](../90_dsv41_1214_sioq_098/README.md) shows, at commit `cc9ffec7c0fbe941608ceaf9e495e353439f608c` of the branch `sioq`. The start command is the one there.

**oMLX 0.8.9.** Install the tag `v0.8.9` with `OMLX_WITH_CUSTOM_KERNEL=1`, as its [README](https://github.com/jundot/omlx) describes. In the model's settings I set MTP on, A8 prefill off, fp16 activations off and the DeepSeek lookup tables on the SSD.

```bash
omlx serve --model-dir models --host 127.0.0.1 --port 8000 --max-concurrent-requests 1 --headless --no-hf-cache
```

**Ciru RCS beta.39.** Download the Standard edition from [rcs.ciru.ai](https://rcs.ciru.ai), quit it fully, then open it with INT8 and its disk prompt cache off. Load DeepSeek-V4.1-Flash-1214 on the Balanced preset.

```bash
open --env RCS_PREFILL_INT8=0 --env RCS_IDX_INT8=0 --env RCS_PREFIX_CACHE_MAX_GB=0 "/Applications/Ciru RCS.app"
```

**Then time it.** Ciru listens on port 18753 and calls its model `main`.

```bash
python3 cold_warm.py --port 8000 --model dsv41-1214 --text my_new_text.txt
```

- Use a text the Mac has never sent to this model. If you have tested before, restart the Mac first.
- One prompt can differ from my tables, which are the middle of 5.

## For the authors

ELI5: What the runs suggest. These are measurements, not a verdict.

- **Ciru.** With INT8 off, the wait rises almost in a straight line, about 0.7 seconds for each extra GiB read, over 15 prompts. Its reads average 16.0 KiB, one memory page. If its cold wait at 32K matched mlx-serve's 0.4 seconds, I estimate about 4,477 tok/s on the middle prompt. That is 28,337 tokens / (5.95 + 0.38) seconds.
- **SiOQ.** A cold 128K prompt waits 3.86 seconds longer. At 32K it is 0.21. I do not know why.
- **TensorFold and SiOQ.** A cold 128K prompt reads about 32 GiB, against about 13.5 for the engines that use macOS's file cache. TensorFold loses only 0.07 seconds to it.
- **oMLX and mlx-serve.** The largest gap in proportion is at 4K, 1.28 and 1.18 times.

## Check it yourself

- [cold_warm_rows.csv](cold_warm_rows.csv) holds every request behind the tables, 242 rows. `state` is `first` for the untimed prompt, then `cold` and `warm`. `prompt_sha` starts the prompt's SHA-256, so you can see that engines got the same text.
- `arm` `tf1410_28dec` is the 1.4.10 rerun at 32K beside 1.5.0.
- These rows have their own columns, so `tools/summarize.py` does not read them.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- More than one start for each engine and size.
- A fully cold table before every prompt. The table was emptied once a start, so later cold prompts find some rows in memory. The first prompt of a start is slower still. Those rows are in the file.
- TensorFold and SiOQ keep rows inside the program, so nothing can empty them between prompts.
- Why Ciru waits longer. It is closed source.
- Ciru's fix.
- Several users at once.

## Credit

Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X) whose feedback on my earlier runs led to this test. mlx-serve is by [@ddalcu](https://github.com/ddalcu), and the fork is by [botdevhq](https://github.com/botdevhq). TensorFold is by [@ashxhart](https://x.com/ashxhart). SiOQ is by [@unigilby](https://x.com/unigilby). oMLX is by [@jundotkim](https://x.com/jundotkim). DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
