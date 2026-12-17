# Finding 85. Three engine updates on DeepSeek V4.1 Flash 1214. TensorFold 1.4.5 is faster at 128K, and botdevhq's mlx-serve fork with DSpark drafts on writes faster than stock mlx-serve as run without them

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **A FORK AND AN UNRELEASED BRANCH.** botdevhq/mlx-serve `v26.12.4-botdev.4` is a fork of mlx-serve, not an upstream release. SiOQ `5747778c` is a commit on gilby/TensorFold branch `sioq-v093`, not a release. Both were built here from source. Their figures may change when the code moves.

ELI5: Three engines changed on 17 and 18 Dec. I ran each on the same Mac, prompts and job as [findings 82](../82_dsv41_1214_four_engines/README.md) to [84](../84_dsv41_1214_ciru_rcs_beta34/README.md) and set it beside its older build. botdevhq's fork of mlx-serve runs DeepSeek's own weights. Its lossless pack card names it for faster serving on an M5 Ultra.

**On mixed text with DeepSeek's sampler at a 128K prompt, the six engines wrote, first to last, Ciru RCS beta.34 83.9, SiOQ `5747778c` 73.5, botdevhq/mlx-serve `botdev.4` 69.7, TensorFold 1.4.5 68.3, oMLX 0.8.5 60.0 and mlx-serve 26.12.4 59.6 tok/s. Ciru is an unreleased build from finding 84. The fork, at its pack card's settings with DSpark drafts on, wrote 1.16 times stock mlx-serve on mixed text at 32K and 1.11 to 1.18 times on code at 4K. Stock ran in finding 82 at its defaults, which leave DSpark off, so part of that gap may be DSpark and not the fork's code. The fork read prompts 1.01 to 1.04 times as fast, at up to 4,626.8 tok/s, second only to Ciru. TensorFold 1.4.5 wrote 1.11 to 1.28 times 1.4.2 at 128K and about the same elsewhere. SiOQ `5747778c` matched `2f5b8c1e` within 0.91 to 1.08. The middle of 5 runs. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 18 Dec 2026.**

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, six engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, oMLX 2,487.6, SiOQ 2,023.6, TensorFold 1,173.7. At 32K Ciru 4,716.6, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, SiOQ 3,210.4, TensorFold 1,521.7. At 128K Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, SiOQ 3,255.3, TensorFold 1,519.1. Decode in tok/s. At 4K Ciru 86.1, SiOQ 84.6, TensorFold 71.5, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, SiOQ 74.9, TensorFold 72.7, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, SiOQ 73.5, botdevhq fork 69.7, TensorFold 68.3, oMLX 60.0, mlx-serve 59.6.](chart_state_mixed.png)

Bars start at zero. Each side has its own scale. Ciru, stock mlx-serve and oMLX are the runs of findings 82 and 84. The other three are new here.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The leader of each is bold.

Mixed text, DeepSeek's sampler (temperature 1.0, top-p 1.0), replies of 512 tokens.

| Prompt | Ciru RCS beta.34, INT8 off, unreleased build | SiOQ `5747778c`, unreleased branch | botdevhq/mlx-serve `botdev.4`, a fork | mlx-serve 26.12.4 | TensorFold 1.4.5 | oMLX 0.8.5 |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **3,865.9** tok/s<br>Decode: **86.1** tok/s<br>n = 5 | Prefill: 2,023.6 tok/s<br>Decode: 84.6 tok/s<br>n = 5 | Prefill: 3,393.5 tok/s<br>Decode: 64.0 tok/s<br>n = 5 | Prefill: 3,368.5 tok/s<br>Decode: 63.4 tok/s<br>n = 5 | Prefill: 1,173.7 tok/s<br>Decode: 71.5 tok/s<br>n = 5 | Prefill: 2,487.6 tok/s<br>Decode: 61.6 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,716.6** tok/s<br>Decode: **84.3** tok/s<br>n = 5 | Prefill: 3,210.4 tok/s<br>Decode: 74.9 tok/s<br>n = 5 | Prefill: 4,527.7 tok/s<br>Decode: 69.0 tok/s<br>n = 5 | Prefill: 4,424.4 tok/s<br>Decode: 59.5 tok/s<br>n = 5 | Prefill: 1,521.7 tok/s<br>Decode: 72.7 tok/s<br>n = 5 | Prefill: 3,909.6 tok/s<br>Decode: 61.4 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,731.5** tok/s<br>Decode: **83.9** tok/s<br>n = 5 | Prefill: 3,255.3 tok/s<br>Decode: 73.5 tok/s<br>n = 5 | Prefill: 4,608.5 tok/s<br>Decode: 69.7 tok/s<br>n = 5 | Prefill: 4,420.8 tok/s<br>Decode: 59.6 tok/s<br>n = 5 | Prefill: 1,519.1 tok/s<br>Decode: 68.3 tok/s<br>n = 5 | Prefill: 3,973.9 tok/s<br>Decode: 60.0 tok/s<br>n = 5 |

Greedy code (temperature 0), replies of 512 tokens.

| Prompt | Ciru RCS beta.34, INT8 off, unreleased build | SiOQ `5747778c`, unreleased branch | botdevhq/mlx-serve `botdev.4`, a fork | mlx-serve 26.12.4 | TensorFold 1.4.5 | oMLX 0.8.5 |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **3,775.2** tok/s<br>Decode: **115.2** tok/s<br>n = 5 | Prefill: 2,040.7 tok/s<br>Decode: 103.8 tok/s<br>n = 5 | Prefill: 3,301.4 tok/s<br>Decode: 99.5 tok/s<br>n = 5 | Prefill: 3,275.6 tok/s<br>Decode: 89.9 tok/s<br>n = 5 | Prefill: 1,173.8 tok/s<br>Decode: 97.6 tok/s<br>n = 5 | Prefill: 2,587.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,756.6** tok/s<br>Decode: **111.2** tok/s<br>n = 5 | Prefill: 3,243.5 tok/s<br>Decode: 105.4 tok/s<br>n = 5 | Prefill: 4,602.3 tok/s<br>Decode: 97.7 tok/s<br>n = 5 | Prefill: 4,476.9 tok/s<br>Decode: 93.3 tok/s<br>n = 5 | Prefill: 1,529.2 tok/s<br>Decode: 89.8 tok/s<br>n = 5 | Prefill: 3,971.2 tok/s<br>Decode: 70.2 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,713.5** tok/s<br>Decode: **105.5** tok/s<br>n = 5 | Prefill: 3,278.8 tok/s<br>Decode: 96.1 tok/s<br>n = 5 | Prefill: 4,611.2 tok/s<br>Decode: 99.8 tok/s<br>n = 5 | Prefill: 4,521.0 tok/s<br>Decode: 99.7 tok/s<br>n = 5 | Prefill: 1,520.3 tok/s<br>Decode: 88.4 tok/s<br>n = 5 | Prefill: 3,902.5 tok/s<br>Decode: 72.7 tok/s<br>n = 5 |

Code with DeepSeek's sampler, replies of 512 tokens.

| Prompt | Ciru RCS beta.34, INT8 off, unreleased build | SiOQ `5747778c`, unreleased branch | botdevhq/mlx-serve `botdev.4`, a fork | mlx-serve 26.12.4 | TensorFold 1.4.5 | oMLX 0.8.5 |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **3,823.6** tok/s<br>Decode: 97.6 tok/s<br>n = 5 | Prefill: 2,304.3 tok/s<br>Decode: **110.7** tok/s<br>n = 5 | Prefill: 3,307.4 tok/s<br>Decode: 85.8 tok/s<br>n = 5 | Prefill: 3,276.4 tok/s<br>Decode: 73.0 tok/s<br>n = 5 | Prefill: 1,173.2 tok/s<br>Decode: 88.9 tok/s<br>n = 5 | Prefill: 3,101.8 tok/s<br>Decode: 71.7 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,740.3** tok/s<br>Decode: **109.0** tok/s<br>n = 5 | Prefill: 3,298.9 tok/s<br>Decode: 101.9 tok/s<br>n = 5 | Prefill: 4,599.4 tok/s<br>Decode: 82.6 tok/s<br>n = 5 | Prefill: 4,487.4 tok/s<br>Decode: 79.5 tok/s<br>n = 5 | Prefill: 1,529.5 tok/s<br>Decode: 85.5 tok/s<br>n = 5 | Prefill: 4,064.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,729.6** tok/s<br>Decode: **107.6** tok/s<br>n = 5 | Prefill: 3,278.4 tok/s<br>Decode: 92.8 tok/s<br>n = 5 | Prefill: 4,626.8 tok/s<br>Decode: 75.6 tok/s<br>n = 5 | Prefill: 4,535.0 tok/s<br>Decode: 66.1 tok/s<br>n = 5 | Prefill: 1,524.9 tok/s<br>Decode: 86.1 tok/s<br>n = 5 | Prefill: 3,999.1 tok/s<br>Decode: 67.7 tok/s<br>n = 5 |

- **Each figure is the middle of 5 timed runs.** Every engine got the same prompt text and seeds. A random line at the top of each prompt stops any engine reusing a cached copy.
- **No start throttled** in the three new arms, and no new reply paused for more than 1 s.
- **The fork's 128K lead on mixed text needs care.** Stock mlx-serve's 128K start throttled for 24.8% of its time in finding 82. All 5 of its mixed text rows and its last code rows with DeepSeek's sampler ran in that stretch, so its 59.6 and 66.1 there may be low. Its greedy code at 128K ran before the throttling, and there the fork is level, 99.8 against 99.7.

## What each update changed, as multiples

ELI5: The new build's figure over its older build's, on the same test, weights and job. For the fork, the older build is stock mlx-serve as finding 82 ran it, with DSpark drafts off.

| Decode, new over old | Test | 4K | 32K | 128K |
|---|---|---|---|---|
| botdevhq/mlx-serve `botdev.4` over mlx-serve 26.12.4 | Mixed text | 1.01 | 1.16 | 1.17, see the throttling note |
| | Greedy code | 1.11 | 1.05 | 1.00 |
| | Code, DeepSeek's sampler | 1.18 | 1.04 | 1.14, see the throttling note |
| TensorFold 1.4.5 over 1.4.2 | Mixed text | 0.95 | 1.04 | 1.15 |
| | Greedy code | 1.01 | 1.00 | 1.11 |
| | Code, DeepSeek's sampler | 0.99 | 1.03 | 1.28 |
| SiOQ `5747778c` over `2f5b8c1e` | Mixed text | 1.04 | 0.99 | 1.00 |
| | Greedy code | 0.97 | 1.00 | 0.91 |
| | Code, DeepSeek's sampler | 1.08 | 1.00 | 1.00 |

- **The fork, with one setting changed.** The fork ran `--dspark`, as its pack card says. Stock mlx-serve 26.12.4 also has `--dspark`, off by default, and finding 82 left it off. So these multiples are the fork's code and DSpark together. Mixed text at 32K is 69.0 / 59.5 = 1.16. Greedy code at 4K is 99.5 / 89.9 = 1.11, and code with DeepSeek's sampler at 4K is 85.8 / 73.0 = 1.18. Its prefill is 1.01 to 1.04 times stock, for example 4,527.7 / 4,424.4 = 1.02 on mixed text at 32K.
- **TensorFold 1.4.5.** Mixed text at 128K is 68.3 / 59.5 = 1.15. Greedy code is 88.4 / 79.7 = 1.11, and code with DeepSeek's sampler is 86.1 / 67.5 = 1.28. TensorFold 1.4.2's 128K start did not throttle. Prefill is the same at every size, 1,519.1 against 1,519.5 tok/s on mixed text at 128K.
- **SiOQ `5747778c`.** Prefill is 1.01 to 1.02 times `2f5b8c1e`, for example 3,255.3 / 3,205.4 = 1.02 on mixed text at 128K. Greedy code at 128K, 96.1 against 105.7, has ranges of 80.9 to 103.2 and 92.0 to 107.8, which overlap.
- **The older builds** are TensorFold 1.4.2 from [finding 82](../82_dsv41_1214_four_engines/README.md), 15 Dec, and SiOQ `2f5b8c1e` from [finding 83](../83_dsv41_1214_sioq_096/README.md), 16 Dec.

## Several users at once

ELI5: One start. 1, then 4, then 8 users send at the same moment, each with its own 4K prompt and a 512-token reply.

Mixed text, DeepSeek's sampler. The middle of 5 rounds.

| Users | Ciru RCS beta.34, INT8 off | SiOQ `5747778c` | botdevhq/mlx-serve `botdev.4` | mlx-serve 26.12.4 | TensorFold 1.4.5 | oMLX 0.8.5 |
|---|---|---|---|---|---|---|
| **4**, total tok/s | **107.4** | 92.1 | 80.1 | 81.0 | 61.7 | 78.5 |
| **4**, each user tok/s | **33.1** | 32.5 | 26.2 | 24.6 | 20.8 | 26.6 |
| **8**, total tok/s | **134.2** | 109.6 | 97.2 | 87.6 | 69.5 | 91.6 |
| **8**, each user tok/s | **21.5** | 19.8 | 16.4 | 13.5 | 11.8 | 17.3 |

- **Total** is the reply tokens of all users over the time from the first request to the last reply. That time includes reading the prompts.
- The fork's 8 user total is 97.2 / 87.6 = 1.11 times stock mlx-serve. At 4 users the two are level, 80.1 against 81.0.
- TensorFold 1.4.5 and SiOQ `5747778c` match their older builds here. TensorFold went 69.4 to 69.5 at 8 users, and SiOQ went 108.1 to 109.6.
- **All 45 rounds of the three new arms finished.** Ciru, stock mlx-serve and oMLX are the runs of findings 82 and 84.

## Memory

| Start | botdevhq/mlx-serve `botdev.4` | TensorFold 1.4.5 | SiOQ `5747778c` |
|---|---|---|---|
| 4K speed | 323.0 GiB | 331.6 GiB | 336.8 GiB |
| 32K speed | 328.6 GiB | 333.2 GiB | 337.5 GiB |
| 128K speed | 328.9 GiB | 333.5 GiB | 342.0 GiB |
| Users, 8 slots | 323.3 GiB | 333.1 GiB | 338.5 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second, the peak of each start. It leaves out files that macOS keeps in memory, and it includes everything else on the Mac.
- **The Mac used 28.9 to 30.5 GiB at rest** before these starts, against 15.9 GiB before the starts of finding 82. So about 14 GiB of each figure here is the rest of the Mac, not the engine.
- The context was 196,608 tokens on every speed start.

## The setup

- **botdevhq/mlx-serve, tag `v26.12.4-botdev.4`, commit `c68bdd41`, 17 Dec 2026.** This is a fork, 36 commits ahead of upstream mlx-serve 26.12.4, and its `main` was at the same commit on 18 Dec. Built here from source with its own scripts, Zig 0.17.1, its pinned MLX and mlx-c, and Homebrew's cmake and webp.
  - **What it adds for DeepSeek, from its source.** Batched decode attention across users, MXFP4 decode fused across up to 16 rows, Engram reads moved earlier, and a grouped MXFP8 kernel on the M5's matrix units.
  - **In that kernel, activations stay in bf16.** The weights are read as shipped and the sums are kept in f32, in `src/plugins/deepseek_v41/decode/wo_a.zig`.
  - **Its INT8 prefill is not used.** The fork's BG4 and FITQ INT8 paths switch on only for a pack whose `config.json` declares them, and this pack's has no such keys. My job would have stopped on any of their load lines, and none appeared.
  - **Serve line.** The pack card's `--prefill-chunk 8192 --dspark`. `--dspark` turns on DeepSeek's DSpark draft stages, off by default in stock mlx-serve 26.12.4 too. I added `MLX_SERVE_DSV41_HEAD8=0` so the output layer stays as shipped, plus `--no-decode-attn-quant` and `--kv-quant off`. The log said `lm head dense, as shipped`. KV quant off is the fork's default, set outright here. The card's own line sets a 262,144 context and 4 slots. I used the context and slots of every engine here, 196,608 and 1 for speed and 8 for users.
  - **Weights.** My copy of [ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless) at `460273ee`, the files stock mlx-serve ran in finding 82. Its 1,844 tensors match [botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless](https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless) byte for byte, and the two `config.json` files say the same. botdevhq's newest commit there, `0d273e2e`, changes only its README.
- **TensorFold 1.4.5, tag commit `c922e139`, released 18 Dec 2026.** Built here from source at the tag, `zig build dsv41-metal-serve`. Its changelog lists one default change on the Mac for DeepSeek V4.1, long-context top-k and indexer decode run in parallel (#9905). Drafts at its defaults, DSpark and copies, on [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) at `1589ebaa`, as in finding 82.
- **SiOQ, gilby/TensorFold branch `sioq-v093` at `5747778c`, 17 Dec 2026.** Two commits after `2f5b8c1e`.
  - The first adds a streaming pacer, on by default, that spaces out the streamed tokens. It also caps prompt rows while other users are writing.
  - The second changes a path the L0 pack does not use.
  - I kept every default. The log read `prefill=bf16`, the engine's default, as in finding 83. The pack card's serve line, on [unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax](https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax) at `6a16f767`.
- **A closed box.** The fork and SiOQ served inside a macOS sandbox that closed every network path except this Mac itself, and every file under my home folder except their own folder and their weights. The fork could also write to `~/.mlx-serve`. TensorFold served with the network closed.
- **Requests.** Streamed, 5 timed runs a cell after one warm-up, thinking off. Every reply ended on its length limit.
- **Times.** 18 Dec 2026. TensorFold 01:07 to 02:29 SGT, SiOQ 02:29 to 03:27 SGT, the fork 03:55 to 04:40 SGT.
- **Fans were held at maximum** for every run.

| Arm | Speed runs, 4K, 32K, 128K | Users run | 50-prompt identity check |
|---|---|---|---|
| botdevhq/mlx-serve `botdev.4` | `9a74a6123fed`, `bd86b133db4f`, `7674f49354eb` | `9dcbfe7eedf4` | in `9a74a6123fed` |
| TensorFold 1.4.5 | `3f6e60ac864d`, `8a953c7d55e9`, `a014179a6a38` | `6e2296feaef5` | in `3f6e60ac864d` |
| SiOQ `5747778c` | `0dd2f036094b`, `eda7ff064ee4`, `ce86bc479ad0` | `139fbd3a4372` | in `0dd2f036094b` |

## Run it yourself

> **A FORK.** botdevhq/mlx-serve is not an upstream mlx-serve release. It needs Xcode 26.2 or later with the Metal toolchain, and macOS 26.2 or later.

1. Build the fork at the tag I ran:

```bash
git clone --branch v26.12.4-botdev.4 --recurse-submodules https://github.com/botdevhq/mlx-serve
cd mlx-serve && brew bundle install --file=Brewfile
./scripts/fetch-zig.sh && ./scripts/fetch-llama.sh && ./scripts/build-mlx.sh
./.zig-toolchain/zig build -Doptimize=ReleaseFast
```

2. Download botdevhq's lossless pack, about 477 GiB:

```bash
uvx --from huggingface_hub hf download botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless --local-dir dsv41-1214-lossless
```

3. Serve it with the output layer kept as shipped:

```bash
MLX_SERVE_DSV41_HEAD8=0 ./zig-out/bin/mlx-serve --model dsv41-1214-lossless --serve --host 127.0.0.1 --port 11234 --ctx-size 196608 --max-concurrent 1 --no-decode-attn-quant --kv-quant off --prefill-chunk 8192 --dspark
```

4. Ask it something:

```bash
curl -sN http://127.0.0.1:11234/v1/chat/completions -H "Content-Type: application/json" -d '{"model":"MODEL","messages":[{"role":"user","content":"Explain how a hash map works, then write one in Python."}],"max_tokens":512,"temperature":1.0,"top_p":1.0,"stream":true,"chat_template_kwargs":{"enable_thinking":false}}'
```

- Put the server's model name in place of `MODEL`. For greedy, use `"temperature": 0`.
- **TensorFold 1.4.5** comes from [its releases](https://github.com/ashhart/TensorFold/releases/tag/v1.4.5), with the serve line of [finding 82](../82_dsv41_1214_four_engines/README.md).
- **SiOQ.** Check out `5747778c` on gilby/TensorFold branch `sioq-v093` and build as [finding 83](../83_dsv41_1214_sioq_096/README.md) says. **It is an unreleased branch.**
- **Expect a different figure from one short request.** My tables use prompts of 4K to 128K tokens, the middle of 5 runs, with fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock. SiOQ's new pacer spaces out its streamed tokens, so its decode here is what a client sees with the pacer on.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Rows.** 162 of 162 speed rows are good, 27 of them warm-ups. 48 of 48 users rows are good, 3 of them warm-ups.

## For the authors

ELI5: What the runs suggest. These are measurements, not a verdict.

- **botdevhq.** The fork with DSpark on is ahead of stock without it on code at 4K and on mixed text at 32K and above. I have not run stock with `--dspark`, so I can't split the gain between the fork and DSpark. Mixed text at 4K is level, 64.0 against 63.4 tok/s. With 8 users the fork's total is 1.11 times stock's, but at 4 users the two are level.
- **TensorFold.** 1.4.5's gain is all at 128K. Prefill is unchanged at about 1,173 tok/s at 4K and 1,520 tok/s at 32K and 128K, about a third of the fork's.
- **gilby.** With the pacer on, decode and the user totals match `2f5b8c1e`. Greedy code at 128K is the one cell lower, 96.1 against 105.7, with overlapping ranges.

## Check it yourself

- `rows.csv` holds every speed request of the nine new starts, warm-ups marked. `runs.csv` holds the engine, build and settings.
- `users_rows.csv` and `users_runs.csv` hold the three users runs.
- From the top of the repository, `python3 tools/summarize.py findings/85_dsv41_1214_updates_1218` prints the median and range of each cell.
- The Ciru, stock mlx-serve, oMLX, TensorFold 1.4.2 and SiOQ `2f5b8c1e` columns come from `findings/82_dsv41_1214_four_engines`, `findings/83_dsv41_1214_sioq_096` and `findings/84_dsv41_1214_ciru_rcs_beta34`.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- That the fork's outputs match stock mlx-serve token for token. Its new kernels add in a different order, so they may not be bit-identical. I have no KL for it.
- The 50-prompt identity checks against the older builds. They ran, and I have not compared them.
- How much of the fork's lead is DSpark. Stock mlx-serve 26.12.4 with `--dspark` would show it, and I have not run that.
- How much of the fork's 128K mixed text lead comes from stock mlx-serve's throttled start.
- How SiOQ's pacer changes the time a person waits for a whole reply, beyond the decode figure above.
- Ciru again on 18 Dec. Its column is the 17 Dec run of finding 84, and it is an unreleased build.

## Credit

The mlx-serve fork and the lossless pack are by [botdevhq](https://github.com/botdevhq) (botdevhq on Hugging Face). mlx-serve is by [@ddalcu](https://github.com/ddalcu). TensorFold is by [@ashxhart](https://x.com/ashxhart). SiOQ is by [@unigilby](https://x.com/unigilby). Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X). oMLX is by [@jundotkim](https://x.com/jundotkim). DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
