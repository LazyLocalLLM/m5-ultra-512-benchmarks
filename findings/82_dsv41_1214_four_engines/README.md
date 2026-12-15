# Finding 82. DeepSeek V4.1 Flash 1214 on four engines, the same lossless weights

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, an unreleased branch of a fork, in one of four columns.** The SiOQ column ran the `sioq-v093` branch of gilby/TensorFold, a fork of TensorFold, at commit 651f0b37. It is not in TensorFold's main and has no release. gilby's newer head is 205eeab1 on the `sioq` branch, from 15 Dec 2026, and a newer commit may behave differently. To match these figures, build commit 651f0b37. The other three columns are stable releases.

ELI5: DeepSeek released V4.1 Flash 1214 on 14 Dec 2026. Four engines can run it on a Mac, each with a copy of the weights that keeps DeepSeek's own numbers exactly. I ran all four the next day on one Mac with the same prompts, to see what the engine alone changes.

**On mixed text with DeepSeek's sampler, SiOQ wrote fastest, at 75.4, 73.8 and 73.9 tok/s at 4K, 32K and 128K prompts. mlx-serve 26.12.4 read prompts fastest, at 3,368.5, 4,424.4 and 4,420.8 tok/s, about 3 to 4 times SiOQ and TensorFold. TensorFold 1.4.2 was second in decode, and oMLX 0.8.5 second in prefill. With 8 users at once, oMLX had the highest total, 91.6 tok/s, and with 4 users mlx-serve did, 81.0 tok/s. SiOQ is an unreleased branch, gilby/TensorFold `sioq-v093` at `651f0b37`. The middle of 5 runs from one start at each size. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 15 Dec 2026.**

![Two panels of horizontal bars, mixed text at temperature 1.0, one user. Prefill on the left, at 4K mlx-serve 3,368.5, oMLX 2,487.6, TensorFold 1,173.8, SiOQ 1,161.9 tok/s. At 32K mlx-serve 4,424.4, oMLX 3,909.6, TensorFold 1,522.9, SiOQ 1,162.8. At 128K mlx-serve 4,420.8, oMLX 3,973.9, TensorFold 1,519.5, SiOQ 1,308.7. Decode on the right, at 4K SiOQ 75.4, TensorFold 75.3, mlx-serve 63.4, oMLX 61.6 tok/s. At 32K SiOQ 73.8, TensorFold 70.1, oMLX 61.4, mlx-serve 59.5. At 128K SiOQ 73.9, oMLX 60.0, mlx-serve 59.6, TensorFold 59.5.](chart_mixed.png)

![The same layout for greedy code. Prefill at 4K mlx-serve 3,275.6, oMLX 2,587.9, TensorFold 1,173.3, SiOQ 1,159.4 tok/s. At 32K mlx-serve 4,476.9, oMLX 3,971.2, TensorFold 1,529.9, SiOQ 1,151.1. At 128K mlx-serve 4,521.0, oMLX 3,902.5, TensorFold 1,525.3, SiOQ 1,310.1. Decode at 4K SiOQ 100.5, TensorFold 97.1, mlx-serve 89.9, oMLX 69.0 tok/s. At 32K SiOQ 107.4, mlx-serve 93.3, TensorFold 90.1, oMLX 70.2. At 128K mlx-serve 99.7, SiOQ 89.9, TensorFold 79.7, oMLX 72.7.](chart_greedy_code.png)

Each group is sorted fastest first, and each engine keeps one colour. Bars start at zero.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The leader of each is bold.

Mixed text, DeepSeek's sampler (temperature 1.0, top-p 1.0), replies of 512 tokens.

| Prompt | SiOQ `651f0b37`, unreleased branch | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 1,161.9 tok/s<br>Decode: **75.4** tok/s<br>n = 5 | Prefill: **3,368.5** tok/s<br>Decode: 63.4 tok/s<br>n = 5 | Prefill: 1,173.8 tok/s<br>Decode: 75.3 tok/s<br>n = 5 | Prefill: 2,487.6 tok/s<br>Decode: 61.6 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 1,162.8 tok/s<br>Decode: **73.8** tok/s<br>n = 5 | Prefill: **4,424.4** tok/s<br>Decode: 59.5 tok/s<br>n = 5 | Prefill: 1,522.9 tok/s<br>Decode: 70.1 tok/s<br>n = 5 | Prefill: 3,909.6 tok/s<br>Decode: 61.4 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,308.7 tok/s<br>Decode: **73.9** tok/s<br>n = 5 | Prefill: **4,420.8** tok/s<br>Decode: 59.6 tok/s<br>n = 5 | Prefill: 1,519.5 tok/s<br>Decode: 59.5 tok/s<br>n = 5 | Prefill: 3,973.9 tok/s<br>Decode: 60.0 tok/s<br>n = 5 |

Greedy code (temperature 0), replies of 512 tokens.

| Prompt | SiOQ `651f0b37`, unreleased branch | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 1,159.4 tok/s<br>Decode: **100.5** tok/s<br>n = 5 | Prefill: **3,275.6** tok/s<br>Decode: 89.9 tok/s<br>n = 5 | Prefill: 1,173.3 tok/s<br>Decode: 97.1 tok/s<br>n = 5 | Prefill: 2,587.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 1,151.1 tok/s<br>Decode: **107.4** tok/s<br>n = 5 | Prefill: **4,476.9** tok/s<br>Decode: 93.3 tok/s<br>n = 5 | Prefill: 1,529.9 tok/s<br>Decode: 90.1 tok/s<br>n = 5 | Prefill: 3,971.2 tok/s<br>Decode: 70.2 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,310.1 tok/s<br>Decode: 89.9 tok/s<br>n = 5 | Prefill: **4,521.0** tok/s<br>Decode: **99.7** tok/s<br>n = 5 | Prefill: 1,525.3 tok/s<br>Decode: 79.7 tok/s<br>n = 5 | Prefill: 3,902.5 tok/s<br>Decode: 72.7 tok/s<br>n = 5 |

Code with DeepSeek's sampler, replies of 512 tokens.

| Prompt | SiOQ `651f0b37`, unreleased branch | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 1,206.1 tok/s<br>Decode: **93.9** tok/s<br>n = 5 | Prefill: **3,276.4** tok/s<br>Decode: 73.0 tok/s<br>n = 5 | Prefill: 1,174.5 tok/s<br>Decode: 90.2 tok/s<br>n = 5 | Prefill: 3,101.8 tok/s<br>Decode: 71.7 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 1,175.9 tok/s<br>Decode: **92.2** tok/s<br>n = 5 | Prefill: **4,487.4** tok/s<br>Decode: 79.5 tok/s<br>n = 5 | Prefill: 1,529.1 tok/s<br>Decode: 82.9 tok/s<br>n = 5 | Prefill: 4,064.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,310.2 tok/s<br>Decode: **85.2** tok/s<br>n = 5 | Prefill: **4,535.0** tok/s<br>Decode: 66.1 tok/s<br>n = 5 | Prefill: 1,525.3 tok/s<br>Decode: 67.5 tok/s<br>n = 5 | Prefill: 3,999.1 tok/s<br>Decode: 67.7 tok/s<br>n = 5 |

- **Each figure is the middle of 5 timed runs from one start.** Every engine got the same prompt text and seeds. A random line at the top of each prompt stops any engine reusing a cached copy.
- **Some cells are level.** At 4K on mixed text, SiOQ and TensorFold are 0.1 tok/s apart. At 128K on mixed text, oMLX, mlx-serve and TensorFold are within 0.5 tok/s, and mlx-serve's rows there ran while the GPU throttled, as the setup below says.
- **One cell is wide.** mlx-serve's code decode at 4K with DeepSeek's sampler ran 68.7 to 96.5 tok/s across its 5 runs, middle 73.0. A byte-identical copy of the same weights, botdevhq's, gave 89.9 on the same test. Read that cell as about 73 to 90.

## Averaged over the three prompt sizes

ELI5: Each engine's rank at 4K, 32K and 128K, then the average.

| Engine | Prefill rank, mixed text | Decode rank, mixed text | Decode, mixed text, average tok/s |
|---|---|---|---|
| SiOQ | 4 | 1 | 74.4 |
| TensorFold 1.4.2 | 3 | 2 | 68.3 |
| oMLX 0.8.5 | 2 | 3, level with mlx-serve | 61.0 |
| mlx-serve 26.12.4 | 1 | 3, level with oMLX | 60.8 |

- The averages are the three decode cells over 3. SiOQ (75.4 + 73.8 + 73.9) / 3 = 74.4. TensorFold (75.3 + 70.1 + 59.5) / 3 = 68.3. oMLX (61.6 + 61.4 + 60.0) / 3 = 61.0. mlx-serve (63.4 + 59.5 + 59.6) / 3 = 60.8.
- **On greedy code the decode order is SiOQ, mlx-serve, TensorFold, oMLX,** at 99.3, 94.3, 89.0 and 70.6 tok/s on average.

## Several users at once

ELI5: One start with 8 slots. 1, then 4, then 8 users send at the same moment, each with its own 4K prompt and a 512-token reply.

Mixed text, DeepSeek's sampler. The middle of 5 rounds.

| Users | SiOQ | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|
| **4**, total tok/s | 66.4 | **81.0** | 61.8 | 78.5 |
| **4**, each user tok/s | 26.5 | 24.6 | 20.7 | **26.6** |
| **8**, total tok/s | 73.9 | 87.6 | 69.4 | **91.6** |
| **8**, each user tok/s | 14.8 | 13.5 | 11.7 | **17.3** |

- **Total** is the reply tokens of all users over the time from the first request to the last reply. That time includes reading the prompts.
- **oMLX's first round was slower than the rest,** 55.1 tok/s for 4 users and 81.2 for 8. The middle of 5 leaves it out.

## Memory

| Engine | Peak, whole Mac, during the 1 to 8 user run |
|---|---|
| SiOQ | 323.4 GiB |
| mlx-serve 26.12.4 | 308.9 GiB |
| TensorFold 1.4.2 | 318.6 GiB |
| oMLX 0.8.5 | 308.8 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second. It leaves out files that macOS keeps in memory, and it includes everything else on the Mac.
- **Over the speed runs** the peaks were 321.7 to 328.2 GiB for SiOQ, 309.2 to 315.8 GiB for mlx-serve and 316.7 to 318.6 GiB for TensorFold. oMLX's speed runs came from an earlier job that sampled memory another way.

## The setup

- **Weights.** Every pack holds the same values as DeepSeek's own release, [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) at `1589ebaa`. I compared them tensor by tensor on 15 Dec 2026. Their KL against the release is 0 by construction.
  - SiOQ ran [unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax](https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax) at `6a16f767`. 96,081 of 96,081 tensors are the release's bytes.
  - mlx-serve ran [ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless) at `460273ee`. 1,832 of 1,832 main tensors match the release in value.
  - TensorFold ran DeepSeek's own files at `1589ebaa`.
  - oMLX ran [mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp) at `8dcf1c38`. It matches the ddalcu pack on 1,832 shared tensors, and its lookup tables hold the same bytes.
- **Lossy shortcuts were off.** mlx-serve's default turns its output layer to 8 bits at load, so I set `MLX_SERVE_DSV41_HEAD8=0` to keep it as shipped. In a side run at its default it was 1.6% faster on greedy code decode at 128K, which changes no rank. oMLX ran with A8 prefill and fp16 activations off.
- **Drafts.** Every engine drafted tokens ahead at its own default.
- **Requests.** Streamed, 5 timed runs a cell after one warm-up, thinking off. The server counted 0 cached tokens on the timed prompts where it reports them.
- **Times.** 15 Dec 2026. oMLX 01:54 to 02:40 SGT and 14:15 to 14:27 SGT, SiOQ 08:27 to 09:38 SGT, mlx-serve 10:27 to 11:09 SGT, TensorFold 12:28 to 13:33 SGT.
- **Fans were held at maximum** for every run.
- **The GPU throttled in one start.** mlx-serve's 128K start throttled for 24.8% of its 625 s, from 338.5 s in. Its last code rows with DeepSeek's sampler and all 5 mixed text rows at 128K ran in that stretch, so those figures may be low. No other start throttled.

| Engine | Speed runs at 4K, 32K, 128K | Users run |
|---|---|---|
| SiOQ | `35bba99bdb12`, `9babe8c34788`, `dbf9f2fd27fb` | `d65ed27781dc` |
| mlx-serve | `3a2abf08322b`, `7f5415493001`, `796a64ce34d4` | `44625dd171e7` |
| TensorFold | `fa7be18d8342`, `94dda58bad52`, `5151b6b3cc1a` | `6bbb03e77170` |
| oMLX | `7d1a6025674e`, `be19ce50ba1a`, `3be68bedfe75` | `15ff052eb2bf` |

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. Each engine needs about 290 to 480 GiB of disk for its weights. You need git and the Hugging Face CLI through [uv](https://docs.astral.sh/uv/).

### mlx-serve 26.12.4

```bash
curl -fL -o mlx-serve-bin-macos-arm64.tar.gz https://github.com/ddalcu/mlx-serve/releases/download/v26.12.4/mlx-serve-bin-macos-arm64.tar.gz
shasum -a 256 mlx-serve-bin-macos-arm64.tar.gz
mkdir -p mlx-serve-26.12.4 && tar -xzf mlx-serve-bin-macos-arm64.tar.gz -C mlx-serve-26.12.4
uvx --from huggingface_hub hf download ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless --revision 460273ee9ae2d5744f580006950c7d5e2581a707 --local-dir dsv41-1214-ddalcu
```

The checksum I got is `6af05dfbe960ebcc3a172fa1fcd4662fc9b3471bb8bd031da125eaaa748ca2fa`.

```bash
MLX_SERVE_DSV41_HEAD8=0 mlx-serve-26.12.4/mlx-serve-macos-arm64/mlx-serve --model dsv41-1214-ddalcu --serve --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1 --no-decode-attn-quant
```

### TensorFold 1.4.2

It builds with [Zig](https://ziglang.org/download/) 0.17.0.

```bash
git clone --depth 1 --branch v1.4.2 https://github.com/ashhart/TensorFold tensorfold-1.4.2
(cd tensorfold-1.4.2 && zig build dsv41-metal-serve dsv41-engram-pack -Dcpu=apple_m1)
uvx --from huggingface_hub hf download deepseek-ai/DeepSeek-V4.1-Flash-1214 --revision 1589ebaad349c28fa53ee02584ff0b48c1728522 --local-dir dsv41-1214
tensorfold-1.4.2/zig-out/bin/tf-dsv41-engram-pack pack dsv41-1214 dsv41-1214-engram
```

```bash
TF_EXPERIMENTAL=deepseek TF_DSV41_ENGRAM_DIR="$PWD/dsv41-1214-engram" tensorfold-1.4.2/zig-out/bin/tensorfold-dsv41 serve dsv41-1214 --name dsv41-1214 --host 127.0.0.1 --port 8000 --context 196608 --parallel 1 --no-update-check
```

### SiOQ, gilby/TensorFold branch `sioq-v093`

**Warning. This is an unreleased branch, not a release.** It may change or vanish. I built commit `651f0b37` and ran it with the network blocked, as I do for every unreleased build.

```bash
git clone --branch sioq-v093 https://github.com/gilby/TensorFold sioq
git -C sioq checkout 651f0b37565d7f3afd6e5c23a94e5b3df6d3e5db
(cd sioq && zig build dsv41-metal-serve dsv41-engram-pack -Dcpu=apple_m1)
uvx --from huggingface_hub hf download unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax --revision 6a16f7679b69f07d3ea660f9d56eaaa8ef6aaf14 --local-dir dsv41-1214-sioq
```

It reads the same packed lookup tables as TensorFold above. The settings are the pack card's.

```bash
TF_EXPERIMENTAL=deepseek TF_DSV41_PREFILL_PIECES=1 TF_DSV41_SAMPLED_CAL=1 TF_DSV41_LOOKUP_PLAN=1 TF_DSV41_CALIB=measure TF_DSV41_DRAFT_TEMP_SCALE=0.8 TF_DSV41_DRAFT_PLAIN_STREAMS=0 TF_DSV41_ENGRAM_CACHE=4194304 TF_DSV41_ENGRAM_READERS=32 TF_DSV41_ENGRAM_DIR="$PWD/dsv41-1214-engram" TF_DSV41_ASSETS="$PWD/dsv41-1214-engram" sioq/zig-out/bin/tensorfold-dsv41 serve dsv41-1214-sioq --name dsv41-1214-sioq --host 127.0.0.1 --port 8000 --parallel 1 --context 196608 --prompt-cache-gib 8 --vision --vision-max-images 16 --no-update-check
```

### oMLX 0.8.5

Install 0.8.5 with its custom kernels as its [README](https://github.com/jundot/omlx) describes, from the tag `v0.8.5`, with `OMLX_WITH_CUSTOM_KERNEL=1`. Then fetch the weights.

```bash
uvx --from huggingface_hub hf download mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp --revision 8dcf1c38117b3cdcc7acbe2602848a732f1af33e --local-dir models/dsv41-1214-oq4e
```

In the model's settings, I set MTP on at its default depth, A8 prefill off, fp16 activations off and the DeepSeek lookup tables on the SSD.

```bash
omlx serve --model-dir models --host 127.0.0.1 --port 8000 --max-concurrent-requests 1 --headless --no-hf-cache
```

### One request

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "MODEL", "messages": [{"role": "user", "content": "Explain how a hash map works, then write one in Python."}], "max_tokens": 512, "temperature": 1.0, "top_p": 1.0, "chat_template_kwargs": {"enable_thinking": false}}' | python3 -m json.tool
```

- Put the server's model name in place of `MODEL`. For greedy, use `"temperature": 0`.
- **Expect a different figure from one short request.** My tables use prompts of 4K to 128K tokens, the middle of 5 runs, with fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 216 of 216 speed rows and 64 of 64 users rows.

## For the authors

ELI5: What the runs suggest each engine could look at. These are measurements, not a verdict.

- **SiOQ and TensorFold read prompts at 1,150 to 1,530 tok/s,** against 3,368.5 to 4,535.0 for mlx-serve. SiOQ's server log says it reads prompts in chunks of up to 4,096 tokens. TensorFold's own prompt profiler on 16 Dec 2026 put 95.4% to 98.7% of its prompt time on the GPU, so the gap is in the GPU work, not in the host code around it.
- **TensorFold's greedy decode falls the most at long prompts.** By its own logs it gets 3.88 to 3.97 tokens a draft round at every size, about as many as SiOQ (3.53 to 4.16) and mlx-serve (3.44 to 3.94). Its rounds take 49.0 ms at 128K against 39.9 ms at 4K, 23% longer. mlx-serve's take 10% longer and SiOQ's 13%.
- **SiOQ held its mixed text decode at 73.8 to 75.4 tok/s at every size.** mlx-serve and oMLX wrote 59.5 to 63.4 tok/s.
- More runs that split these gaps are under way. I will add them here.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- `users_rows.csv` and `users_runs.csv` hold the users runs.
- From the top of the repository, `python3 tools/summarize.py findings/82_dsv41_1214_four_engines` prints the median and range of each cell.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- SiOQ's newer head, `205eeab1`. Its DeepSeek Mac code is nearly the same as `651f0b37`, and a rerun is under way.
- The run-it-yourself lines from a clean Mac. They are the commands my runs used, with my folders taken out.
- A second start of any setup.

## Credit

SiOQ and its pack are by [@unigilby](https://x.com/unigilby). mlx-serve and its lossless pack are by [@ddalcu](https://github.com/ddalcu). TensorFold is by [@ashxhart](https://x.com/ashxhart). oMLX is by [@jundotkim](https://x.com/jundotkim), and its pack is from mlx-community. DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
