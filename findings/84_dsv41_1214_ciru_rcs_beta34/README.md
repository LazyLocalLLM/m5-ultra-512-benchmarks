# Finding 84. DeepSeek V4.1 Flash 1214 on Ciru RCS beta.34 with INT8 off, an unreleased build, writes mixed text fastest of five engines

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **UNRELEASED BUILD.** Ciru RCS 0.2.0-beta.34 is a private beta from a closed app, ad-hoc signed and not notarized by Apple. These figures are for that beta, with its two INT8 switches set to 0, and may change when it is released.

ELI5: Ciru RCS is a closed Mac app that runs its own engine. By default it reads prompts with 8-bit maths, which loses a little accuracy. Its maker named two switches that turn that off. I ran it that way on DeepSeek's own files, on the same Mac and prompts as the four engines in [finding 82](../82_dsv41_1214_four_engines/README.md) and the new SiOQ in [finding 83](../83_dsv41_1214_sioq_096/README.md).

**Ciru RCS 0.2.0-beta.34, an unreleased build, wrote mixed text at 86.1, 84.3 and 83.9 tok/s with DeepSeek's sampler at 4K, 32K and 128K prompts, the fastest of five engines at every size. The next best, SiOQ `2f5b8c1e`, wrote 81.3, 75.6 and 73.1. It read those prompts at 3,865.9, 4,716.6 and 4,731.5 tok/s, 1.15, 1.07 and 1.07 times mlx-serve 26.12.4, so its prefill lead is clear only at 4K. With 4 and 8 users at once it had the highest totals, 107.4 and 134.2 tok/s. INT8 was off by the maker's two switches, `RCS_PREFILL_INT8=0` and `RCS_IDX_INT8=0`, on DeepSeek's own FP8 and MXFP4 weights. The middle of 5 runs, the second of two starts. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 17 Dec 2026.**

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, three engines. Prefill on the left, at 4K mlx-serve 3,368.5, SiOQ 2,008.8, Ciru 3,865.9 tok/s. At 32K mlx-serve 4,424.4, SiOQ 3,168.4, Ciru 4,716.6. At 128K mlx-serve 4,420.8, SiOQ 3,205.4, Ciru 4,731.5. Decode on the right, at 4K mlx-serve 63.4, SiOQ 81.3, Ciru 86.1 tok/s. At 32K 59.5, 75.6 and 84.3. At 128K 59.6, 73.1 and 83.9.](chart_mixed.png)

Bars start at zero. Each side has its own scale. mlx-serve led prefill in finding 82 and SiOQ `2f5b8c1e` led decode in finding 83.

All five engines on one card, each prompt size sorted fastest first, for 17 Dec 2026.

![Two panels of horizontal bars, mixed text, one user, five engines. Prefill in tok/s. At 4K Ciru 3,865.9, mlx-serve 3,368.5, oMLX 2,487.6, SiOQ 2,008.8, TensorFold 1,173.8. At 32K Ciru 4,716.6, mlx-serve 4,424.4, oMLX 3,909.6, SiOQ 3,168.4, TensorFold 1,522.9. At 128K Ciru 4,731.5, mlx-serve 4,420.8, oMLX 3,973.9, SiOQ 3,205.4, TensorFold 1,519.5. Decode in tok/s. At 4K Ciru 86.1, SiOQ 81.3, TensorFold 75.3, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, SiOQ 75.6, TensorFold 70.1, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, SiOQ 73.1, oMLX 60.0, mlx-serve 59.6, TensorFold 59.5.](chart_state_mixed.png)

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. Ciru is the first column, run on 17 Dec 2026. The others are the runs of findings 82 and 83, on the same Mac and harness. The leader of each is bold.

Mixed text, DeepSeek's sampler (temperature 1.0, top-p 1.0), replies of 512 tokens.

| Prompt | Ciru RCS beta.34, INT8 off, unreleased build | SiOQ `2f5b8c1e`, unreleased branch | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **3,865.9** tok/s<br>Decode: **86.1** tok/s<br>n = 5 | Prefill: 2,008.8 tok/s<br>Decode: 81.3 tok/s<br>n = 5 | Prefill: 3,368.5 tok/s<br>Decode: 63.4 tok/s<br>n = 5 | Prefill: 1,173.8 tok/s<br>Decode: 75.3 tok/s<br>n = 5 | Prefill: 2,487.6 tok/s<br>Decode: 61.6 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,716.6** tok/s<br>Decode: **84.3** tok/s<br>n = 5 | Prefill: 3,168.4 tok/s<br>Decode: 75.6 tok/s<br>n = 5 | Prefill: 4,424.4 tok/s<br>Decode: 59.5 tok/s<br>n = 5 | Prefill: 1,522.9 tok/s<br>Decode: 70.1 tok/s<br>n = 5 | Prefill: 3,909.6 tok/s<br>Decode: 61.4 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,731.5** tok/s<br>Decode: **83.9** tok/s<br>n = 5 | Prefill: 3,205.4 tok/s<br>Decode: 73.1 tok/s<br>n = 5 | Prefill: 4,420.8 tok/s<br>Decode: 59.6 tok/s<br>n = 5 | Prefill: 1,519.5 tok/s<br>Decode: 59.5 tok/s<br>n = 5 | Prefill: 3,973.9 tok/s<br>Decode: 60.0 tok/s<br>n = 5 |

Greedy code (temperature 0), replies of 512 tokens.

| Prompt | Ciru RCS beta.34, INT8 off, unreleased build | SiOQ `2f5b8c1e`, unreleased branch | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **3,775.2** tok/s<br>Decode: **115.2** tok/s<br>n = 5 | Prefill: 2,028.2 tok/s<br>Decode: 106.9 tok/s<br>n = 5 | Prefill: 3,275.6 tok/s<br>Decode: 89.9 tok/s<br>n = 5 | Prefill: 1,173.3 tok/s<br>Decode: 97.1 tok/s<br>n = 5 | Prefill: 2,587.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,756.6** tok/s<br>Decode: **111.2** tok/s<br>n = 5 | Prefill: 3,195.3 tok/s<br>Decode: 105.9 tok/s<br>n = 5 | Prefill: 4,476.9 tok/s<br>Decode: 93.3 tok/s<br>n = 5 | Prefill: 1,529.9 tok/s<br>Decode: 90.1 tok/s<br>n = 5 | Prefill: 3,971.2 tok/s<br>Decode: 70.2 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,713.5** tok/s<br>Decode: 105.5 tok/s<br>n = 5 | Prefill: 3,226.9 tok/s<br>Decode: **105.7** tok/s<br>n = 5 | Prefill: 4,521.0 tok/s<br>Decode: 99.7 tok/s<br>n = 5 | Prefill: 1,525.3 tok/s<br>Decode: 79.7 tok/s<br>n = 5 | Prefill: 3,902.5 tok/s<br>Decode: 72.7 tok/s<br>n = 5 |

Code with DeepSeek's sampler, replies of 512 tokens.

| Prompt | Ciru RCS beta.34, INT8 off, unreleased build | SiOQ `2f5b8c1e`, unreleased branch | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: **3,823.6** tok/s<br>Decode: 97.6 tok/s<br>n = 5 | Prefill: 2,284.9 tok/s<br>Decode: **102.0** tok/s<br>n = 5 | Prefill: 3,276.4 tok/s<br>Decode: 73.0 tok/s<br>n = 5 | Prefill: 1,174.5 tok/s<br>Decode: 90.2 tok/s<br>n = 5 | Prefill: 3,101.8 tok/s<br>Decode: 71.7 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,740.3** tok/s<br>Decode: **109.0** tok/s<br>n = 5 | Prefill: 3,248.8 tok/s<br>Decode: 101.4 tok/s<br>n = 5 | Prefill: 4,487.4 tok/s<br>Decode: 79.5 tok/s<br>n = 5 | Prefill: 1,529.1 tok/s<br>Decode: 82.9 tok/s<br>n = 5 | Prefill: 4,064.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,729.6** tok/s<br>Decode: **107.6** tok/s<br>n = 5 | Prefill: 3,228.4 tok/s<br>Decode: 92.5 tok/s<br>n = 5 | Prefill: 4,535.0 tok/s<br>Decode: 66.1 tok/s<br>n = 5 | Prefill: 1,525.3 tok/s<br>Decode: 67.5 tok/s<br>n = 5 | Prefill: 3,999.1 tok/s<br>Decode: 67.7 tok/s<br>n = 5 |

- **Each figure is the middle of 5 timed runs.** Every engine got the same prompt text and seeds. A random line at the top of each prompt stops any engine reusing a cached copy.
- **Ciru ran all three sizes from one start.** The others ran one start a size.
- **Some leads are small.** Ciru's prefill at 32K and 128K is 1.04 to 1.07 times mlx-serve's. On greedy code at 128K, Ciru and SiOQ are 0.2 tok/s apart. On code with DeepSeek's sampler at 4K, SiOQ leads 102.0 to 97.6, with ranges of 87.0 to 133.0 and 93.1 to 116.8.
- **mlx-serve's 128K start throttled** for 24.8% of its time, as finding 82 says, so its mixed text figures there may be low. Its greedy code at 128K ran before the throttling began, and Ciru's prefill there is 4,713.5 / 4,521.0 = 1.04 times it.

## How far ahead, as multiples

ELI5: Ciru's figure over the best of the other four, on the same test.

| Mixed text | 4K | 32K | 128K |
|---|---|---|---|
| Prefill, over mlx-serve 26.12.4 | 1.15 | 1.07 | 1.07 |
| Decode, over SiOQ `2f5b8c1e` | 1.06 | 1.12 | 1.15 |

- Prefill is 3,865.9 / 3,368.5 = 1.15 at 4K, 4,716.6 / 4,424.4 = 1.07 at 32K and 4,731.5 / 4,420.8 = 1.07 at 128K.
- Decode is 86.1 / 81.3 = 1.06 at 4K, 84.3 / 75.6 = 1.12 at 32K and 83.9 / 73.1 = 1.15 at 128K. At 128K the older SiOQ `651f0b37` wrote 73.9, and Ciru is 83.9 / 73.9 = 1.14 times that.

## The first start

ELI5: I started Ciru twice on the same files. The first start had stalls in its replies at the short prompts. The second did not. The tables above are the second start.

| Mixed text, first start | 4K | 32K | 128K |
|---|---|---|---|
| Prefill, tok/s | 2,050.1 | 3,445.0 | 4,731.5 |
| Decode, tok/s | 83.9 | 79.3 | 80.2 |
| Mixed text replies with a pause of more than 1 s | 2 of 5 | 0 of 5 | 0 of 5 |

- **Code was hit hardest.** On greedy code at 4K, all 5 replies paused for 1.3 to 3.7 s, and the middle was 1,370.8 prefill and 16.6 decode tok/s. At 32K, 2 of 5 greedy replies and 2 of 5 sampled code replies paused. At 128K no reply paused, and greedy code read 4,270.5 tok/s, against 4,713.5 in the second start.
- **Two things changed between the starts, so I can't tell which caused it.** The first start used the model folder's `chat_template.jinja`, because DeepSeek's `encoding/encoding.py` was not yet on disk. The second used `encoding.py`, as Ciru's 1214 entry expects. The second also began right after the first, a 21-minute run on the same files, so more of them were likely in memory.
- **Run ids.** First start `9f7c1ed7d423`, 03:30 to 03:51 SGT. Second start `c3092a8cf659`, 03:52 to 04:12 SGT. Both are in `rows.csv`.

## Several users at once

ELI5: One start. 1, then 4, then 8 users send at the same moment, each with its own 4K prompt and a 512-token reply.

Mixed text, DeepSeek's sampler. The middle of 5 rounds.

| Users | Ciru RCS beta.34, INT8 off | SiOQ `2f5b8c1e` | mlx-serve 26.12.4 | TensorFold 1.4.2 | oMLX 0.8.5 |
|---|---|---|---|---|---|
| **4**, total tok/s | **107.4** | 92.2 | 81.0 | 61.8 | 78.5 |
| **4**, each user tok/s | **33.1** | 32.5 | 24.6 | 20.7 | 26.6 |
| **8**, total tok/s | **134.2** | 108.1 | 87.6 | 69.4 | 91.6 |
| **8**, each user tok/s | **21.5** | 19.2 | 13.5 | 11.7 | 17.3 |

- **Total** is the reply tokens of all users over the time from the first request to the last reply. That time includes reading the prompts.
- Ciru's 8 user total is 134.2 / 108.1 = 1.24 times SiOQ's. Its 4 user each-user figure is level with SiOQ, 33.1 against 32.5.
- **All 15 rounds finished.** Its 5 rounds ran 106.8 to 109.0 tok/s for 4 users and 132.0 to 140.5 for 8.
- **Slots.** The other engines ran with 8 slots. Ciru's Balanced preset sets 32 slots and the harness can't change it, so only 8 were in use.
- SiOQ's 8 user figure leaves out one round with an empty reply, as [finding 83](../83_dsv41_1214_sioq_096/README.md) says.

## Memory

| Ciru start | Peak, whole Mac |
|---|---|
| First start, speed | 340.2 GiB |
| Second start, speed | 338.7 GiB |
| Users run | 338.7 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second. It leaves out files that macOS keeps in memory, and it includes everything else on the Mac.
- The Mac used 30.5 GiB with Ciru's app open and no model loaded, read at 04:30 SGT after the runs.
- Ciru's own log at load says 291.87 GiB of weights and cache pinned, with DeepSeek's 189 GiB lookup tables read from the SSD.
- The other engines peaked at 308.8 to 340.1 GiB in findings 82 and 83.

## The setup

- **Engine.** Ciru RCS 0.2.0-beta.34, Standard edition, a closed app and a private beta, ad-hoc signed and not notarized. Its disk image's SHA-256 matched the publisher's, `f59726d9eda6d9a40cb16c7130362db9fc7d7690076fc60fec875003d4646188`.
- **INT8 off.** Ciru's own agent guide names two switches for this model. `RCS_PREFILL_INT8=0` gives pure FP16 prefill instead of the default block-128 INT8, and `RCS_IDX_INT8=0` turns off INT8 in the model's indexer. Ciru's maker named them in a reply on X. The app was quit and opened again with both set, and it passes them to its engine.
- **What I checked about the switches.** With the default, Ciru's engine log printed an INT8 prefill line, `INT8-NAX prefill metadata ready (mode=2 ...)`. After the relaunch the same build printed no INT8 line, at both loads and at the end of every run. The indexer switch has no log line. I saw its name in the engine binary, and it was set in the same launch. That Ciru computes in FP16 is the maker's word.
- **Weights.** DeepSeek's own files, [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214). My copy is at `1589ebaa`. Ciru's catalog pins `8108c1f4`, the commit before, which differs only in `README.md`. I added `encoding/encoding.py` from `8108c1f4`, whose SHA-256 matched Ciru's catalog. Ciru's status read quant `mxfp4` and output layer `bf16`. The files on disk are DeepSeek's release. I did not check what Ciru does to them in memory, and I have no KL for Ciru, so the outputs are not shown to be lossless.
- **A closed box.** The app ran as a separate standard macOS account with every TCP and UDP connection off this Mac blocked by the packet filter, and with no access to my own account's files. Its API listened on 127.0.0.1 only.
- **Loading.** I attached the folder and started the model through the app's own local control API, model `deepseek-v4.1-flash-1214`, preset `balanced`, which gives a 1M context and 32 slots. Ciru drafted tokens ahead at its own default, its DSpark stages in what it calls hybrid mode.
- **How the harness reached it.** A small relay of mine on 127.0.0.1 passed each request through unchanged and named the model `main`, the only name the app serves.
- **Requests.** Streamed, 5 timed runs a cell after one warm-up, thinking off. The server counted 0 cached tokens on the timed prompts, and Ciru's own counters showed 0 prefix cache hits, in memory or on disk. Every reply ended on its length limit.
- **Times.** 17 Dec 2026, 03:30 to 04:24 SGT.
- **Fans were held at maximum** for every run. No start throttled.

| Speed runs, first and second start | Users run |
|---|---|
| `9f7c1ed7d423`, `c3092a8cf659` | `85f19ad103b1` |

## Run it yourself

> **UNRELEASED BUILD.** Ciru RCS is a private beta from a closed app. Read the warnings in its own guide first.

1. Download Ciru RCS 0.2.0-beta.34 Standard from [rcs.ciru.ai](https://rcs.ciru.ai) and check it:

```bash
shasum -a 256 Ciru-RCS-0.2.0-beta.34-arm64.dmg
```

   It should print `f59726d9eda6d9a40cb16c7130362db9fc7d7690076fc60fec875003d4646188`. Open it with System Settings, Privacy & Security, Open Anyway.

2. Download DeepSeek's files, about 475 GiB, at the commit Ciru pins:

```bash
uvx --from huggingface_hub hf download deepseek-ai/DeepSeek-V4.1-Flash-1214 --revision 8108c1f477ea07125394e8be834696f6f9b13cfe --local-dir dsv41-1214
```

3. Quit Ciru RCS completely, then open it from Terminal with INT8 off:

```bash
RCS_PREFILL_INT8=0 RCS_IDX_INT8=0 open -a "Ciru RCS"
```

4. In Ciru's Models view, click "Use local folder…" on the DeepSeek-V4.1-Flash-1214 card, choose `dsv41-1214`, pick Balanced and load it.

5. Ask it something:

```bash
curl -sN http://127.0.0.1:18753/v1/chat/completions -H "Content-Type: application/json" -d '{"model":"main","messages":[{"role":"user","content":"Explain how a hash map works, then write one in Python."}],"max_tokens":512,"temperature":1.0,"top_p":1.0,"stream":true,"chat_template_kwargs":{"enable_thinking":false}}'
```

- For greedy, use `"temperature": 0`.
- **Expect a different figure from one short request.** My tables use prompts of 4K to 128K tokens, the middle of 5 runs, with fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Rows.** 108 of 108 speed rows are good, 18 of them warm-ups, and 16 of 16 users rows.

## For the author

ELI5: What the runs suggest. These are measurements, not a verdict.

- **Prefill flattens after 32K,** at 4,716.6 and 4,731.5 tok/s on mixed text, about 1.07 times mlx-serve at both.
- **The first start stalled at 4K and 32K.** Up to 3.7 s inside one reply. No reply paused at 128K or anywhere in the second start. The run ids above hold every row.
- **Decode held up with prompt length.** Mixed text went from 86.1 to 83.9 tok/s from 4K to 128K.

## Check it yourself

- `rows.csv` holds every speed request of both starts, warm-ups marked. `runs.csv` holds the engine, build and settings.
- `users_rows.csv` and `users_runs.csv` hold the users run.
- From the top of the repository, `python3 tools/summarize.py findings/84_dsv41_1214_ciru_rcs_beta34` prints the median and range of each cell.
- The other columns come from `findings/82_dsv41_1214_four_engines` and `findings/83_dsv41_1214_sioq_096`.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- That the indexer switch took effect. Nothing reports it.
- How Ciru computes inside its closed engine, beyond its log and its maker's guide.
- Whether Ciru converts any of DeepSeek's FP8 layers when it loads them. Its status reads `mxfp4` for the model and `bf16` for the output layer.
- Whether Ciru stores its KV cache at fewer bits.
- That its drafting keeps exactly the tokens the model would write alone.
- How close its outputs are to the release. There is no KL and no token-by-token check against another engine yet.
- Why the first start stalled.
- Ciru with its default INT8 on these weights, so this page says nothing about how much INT8 adds.
- What the app sends or stores beyond its API. Its network was blocked while it ran.

## Credit

Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X, ciruai on Hugging Face). SiOQ is by [@unigilby](https://x.com/unigilby). mlx-serve is by [@ddalcu](https://github.com/ddalcu). TensorFold is by [@ashxhart](https://x.com/ashxhart). oMLX is by [@jundotkim](https://x.com/jundotkim). DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
