# Finding 83. SiOQ v0.9.6 on DeepSeek V4.1 Flash 1214, prefill up 1.7 to 2.7 times

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **Warning, an unreleased branch of a fork.** SiOQ is the `sioq-v093` branch of gilby/TensorFold, a fork of TensorFold, at commit `2f5b8c1e`, which calls itself SiOQ v0.9.6. It is not in TensorFold's main and has no release. On 17 Dec 2026 at 04:00 SGT it was the head of both `sioq-v093` and `sioq`. A newer commit may behave differently. To match these figures, build commit `2f5b8c1e`.

ELI5: SiOQ's author put out a new version of the code on 16 Dec 2026, one day after [finding 82](../82_dsv41_1214_four_engines/README.md) tested the old one. Same Mac, same lossless weights, same prompts. Only the engine's code changed.

**SiOQ `2f5b8c1e` reads prompts 1.7 to 2.7 times as fast as `651f0b37`, the version in finding 82. On mixed text with DeepSeek's sampler it read 2,008.8, 3,168.4 and 3,205.4 tok/s at 4K, 32K and 128K prompts, up from 1,161.9, 1,162.8 and 1,308.7. It wrote 81.3, 75.6 and 73.1 tok/s, against 75.4, 73.8 and 73.9 before. Its prefill now ranks third of the four engines in finding 82, behind mlx-serve 26.12.4 and oMLX 0.8.5. With 4 and 8 users at once it had the highest totals of the four, 92.2 and 108.1 tok/s. One of its 40 replies in the 8 user rounds came back empty. The middle of 5 runs from one start at each size. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 16 Dec 2026.**

![Two panels of horizontal bars, mixed text at temperature 1.0, one user. Grey is 651f0b37 from 15 Dec, colour is 2f5b8c1e from 16 Dec. Prefill on the left, at 4K 1,161.9 and 2,008.8 tok/s, at 32K 1,162.8 and 3,168.4, at 128K 1,308.7 and 3,205.4. Decode on the right, at 4K 75.4 and 81.3 tok/s, at 32K 73.8 and 75.6, at 128K 73.9 and 73.1.](chart_mixed.png)

Bars start at zero. Each side has its own scale. [Finding 84](../84_dsv41_1214_ciru_rcs_beta34/README.md) adds Ciru RCS, run the next morning on the same prompts.

## Prefill and decode at a glance

ELI5: One cell for each engine and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The new SiOQ is the first column. The other four columns are finding 82's runs of 15 Dec 2026, on the same Mac and the same harness. The leader of each is bold.

Mixed text, DeepSeek's sampler (temperature 1.0, top-p 1.0), replies of 512 tokens.

| Prompt | SiOQ `2f5b8c1e`, unreleased branch, 16 Dec | SiOQ `651f0b37`, 15 Dec | mlx-serve 26.12.4, 15 Dec | TensorFold 1.4.2, 15 Dec | oMLX 0.8.5, 15 Dec |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 2,008.8 tok/s<br>Decode: **81.3** tok/s<br>n = 5 | Prefill: 1,161.9 tok/s<br>Decode: 75.4 tok/s<br>n = 5 | Prefill: **3,368.5** tok/s<br>Decode: 63.4 tok/s<br>n = 5 | Prefill: 1,173.8 tok/s<br>Decode: 75.3 tok/s<br>n = 5 | Prefill: 2,487.6 tok/s<br>Decode: 61.6 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 3,168.4 tok/s<br>Decode: **75.6** tok/s<br>n = 5 | Prefill: 1,162.8 tok/s<br>Decode: 73.8 tok/s<br>n = 5 | Prefill: **4,424.4** tok/s<br>Decode: 59.5 tok/s<br>n = 5 | Prefill: 1,522.9 tok/s<br>Decode: 70.1 tok/s<br>n = 5 | Prefill: 3,909.6 tok/s<br>Decode: 61.4 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 3,205.4 tok/s<br>Decode: 73.1 tok/s<br>n = 5 | Prefill: 1,308.7 tok/s<br>Decode: **73.9** tok/s<br>n = 5 | Prefill: **4,420.8** tok/s<br>Decode: 59.6 tok/s<br>n = 5 | Prefill: 1,519.5 tok/s<br>Decode: 59.5 tok/s<br>n = 5 | Prefill: 3,973.9 tok/s<br>Decode: 60.0 tok/s<br>n = 5 |

Greedy code (temperature 0), replies of 512 tokens.

| Prompt | SiOQ `2f5b8c1e`, unreleased branch, 16 Dec | SiOQ `651f0b37`, 15 Dec | mlx-serve 26.12.4, 15 Dec | TensorFold 1.4.2, 15 Dec | oMLX 0.8.5, 15 Dec |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 2,028.2 tok/s<br>Decode: **106.9** tok/s<br>n = 5 | Prefill: 1,159.4 tok/s<br>Decode: 100.5 tok/s<br>n = 5 | Prefill: **3,275.6** tok/s<br>Decode: 89.9 tok/s<br>n = 5 | Prefill: 1,173.3 tok/s<br>Decode: 97.1 tok/s<br>n = 5 | Prefill: 2,587.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 3,195.3 tok/s<br>Decode: 105.9 tok/s<br>n = 5 | Prefill: 1,151.1 tok/s<br>Decode: **107.4** tok/s<br>n = 5 | Prefill: **4,476.9** tok/s<br>Decode: 93.3 tok/s<br>n = 5 | Prefill: 1,529.9 tok/s<br>Decode: 90.1 tok/s<br>n = 5 | Prefill: 3,971.2 tok/s<br>Decode: 70.2 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 3,226.9 tok/s<br>Decode: **105.7** tok/s<br>n = 5 | Prefill: 1,310.1 tok/s<br>Decode: 89.9 tok/s<br>n = 5 | Prefill: **4,521.0** tok/s<br>Decode: 99.7 tok/s<br>n = 5 | Prefill: 1,525.3 tok/s<br>Decode: 79.7 tok/s<br>n = 5 | Prefill: 3,902.5 tok/s<br>Decode: 72.7 tok/s<br>n = 5 |

Code with DeepSeek's sampler, replies of 512 tokens.

| Prompt | SiOQ `2f5b8c1e`, unreleased branch, 16 Dec | SiOQ `651f0b37`, 15 Dec | mlx-serve 26.12.4, 15 Dec | TensorFold 1.4.2, 15 Dec | oMLX 0.8.5, 15 Dec |
|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 2,284.9 tok/s<br>Decode: **102.0** tok/s<br>n = 5 | Prefill: 1,206.1 tok/s<br>Decode: 93.9 tok/s<br>n = 5 | Prefill: **3,276.4** tok/s<br>Decode: 73.0 tok/s<br>n = 5 | Prefill: 1,174.5 tok/s<br>Decode: 90.2 tok/s<br>n = 5 | Prefill: 3,101.8 tok/s<br>Decode: 71.7 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 3,248.8 tok/s<br>Decode: **101.4** tok/s<br>n = 5 | Prefill: 1,175.9 tok/s<br>Decode: 92.2 tok/s<br>n = 5 | Prefill: **4,487.4** tok/s<br>Decode: 79.5 tok/s<br>n = 5 | Prefill: 1,529.1 tok/s<br>Decode: 82.9 tok/s<br>n = 5 | Prefill: 4,064.9 tok/s<br>Decode: 69.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 3,228.4 tok/s<br>Decode: **92.5** tok/s<br>n = 5 | Prefill: 1,310.2 tok/s<br>Decode: 85.2 tok/s<br>n = 5 | Prefill: **4,535.0** tok/s<br>Decode: 66.1 tok/s<br>n = 5 | Prefill: 1,525.3 tok/s<br>Decode: 67.5 tok/s<br>n = 5 | Prefill: 3,999.1 tok/s<br>Decode: 67.7 tok/s<br>n = 5 |

- **Each figure is the middle of 5 timed runs from one start.** Every engine got the same prompt text and seeds. A random line at the top of each prompt stops any engine reusing a cached copy.
- **Some decode cells are level.** On mixed text at 128K the two SiOQ versions are 0.8 tok/s apart, with ranges of 69.0 to 78.4 and 67.8 to 80.4. On greedy code at 32K they are 1.5 tok/s apart. On greedy code at 128K the new SiOQ ran 92.0 to 107.8 tok/s and mlx-serve 95.3 to 105.3, so read that lead as small.
- **The other columns are a day older.** They were not rerun. mlx-serve's 128K start throttled for 24.8% of its time, as [finding 82](../82_dsv41_1214_four_engines/README.md) says, so its mixed text figures there may be low.

## What changed, as multiples

ELI5: The new version's figure over the old version's, on the same test.

| Mixed text | 4K | 32K | 128K |
|---|---|---|---|
| Prefill, new over old | 1.73 | 2.72 | 2.45 |
| Decode, new over old | 1.08 | 1.02 | 0.99 |
| Prefill, new SiOQ over mlx-serve 26.12.4 | 0.60 | 0.72 | 0.73 |

- Prefill new over old is 2,008.8 / 1,161.9 = 1.73 at 4K, 3,168.4 / 1,162.8 = 2.72 at 32K and 3,205.4 / 1,308.7 = 2.45 at 128K.
- Decode new over old is 81.3 / 75.4 = 1.08, 75.6 / 73.8 = 1.02 and 73.1 / 73.9 = 0.99.
- Against mlx-serve, the prefill leader in finding 82, it is 2,008.8 / 3,368.5 = 0.60, 3,168.4 / 4,424.4 = 0.72 and 3,205.4 / 4,420.8 = 0.73.

## Several users at once

ELI5: One start with 8 slots. 1, then 4, then 8 users send at the same moment, each with its own 4K prompt and a 512-token reply.

Mixed text, DeepSeek's sampler. The middle of 5 rounds, or of 4 for the new SiOQ at 8 users, as below.

| Users | SiOQ `2f5b8c1e`, 16 Dec | SiOQ `651f0b37`, 15 Dec | mlx-serve 26.12.4, 15 Dec | TensorFold 1.4.2, 15 Dec | oMLX 0.8.5, 15 Dec |
|---|---|---|---|---|---|
| **4**, total tok/s | **92.2** | 66.4 | 81.0 | 61.8 | 78.5 |
| **4**, each user tok/s | **32.5** | 26.5 | 24.6 | 20.7 | 26.6 |
| **8**, total tok/s | **108.1** | 73.9 | 87.6 | 69.4 | 91.6 |
| **8**, each user tok/s | **19.2** | 14.8 | 13.5 | 11.7 | 17.3 |

- **Total** is the reply tokens of all users over the time from the first request to the last reply. That time includes reading the prompts, so faster prefill lifts it.
- The new SiOQ's 4 user total is 92.2 / 66.4 = 1.39 times the old one's, and its 8 user total 108.1 / 73.9 = 1.46 times.
- **One request failed.** In the fourth round of 8 users, 1 of 8 requests ended with no output. The other 7 finished, and that round's total was 95.0 tok/s. I left the round out, so the 8 user figures are the middle of the other 4 rounds, (107.55 + 108.66) / 2 = 108.1 tok/s total and (18.95 + 19.39) / 2 = 19.2 each, from the rounds at two decimals. With it in, the middle of 5 is 107.5 total and 19.4 each. It is still first either way.
- **The good rounds were steady.** They ran 89.4 to 94.3 tok/s for 4 users and 107.0 to 110.5 for 8.

## Memory

| SiOQ version | Peak over the speed runs | Peak over the 1 to 8 user run |
|---|---|---|
| `2f5b8c1e` | 335.1 to 340.1 GiB | 336.7 GiB |
| `651f0b37` | 321.7 to 328.2 GiB | 323.4 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second. It leaves out files that macOS keeps in memory, and it includes everything else on the Mac.
- **The rise is the Mac, not SiOQ.** The peak rose 335.1 − 321.7 = 13.4 GiB at 4K. The Mac itself used 27.9 GiB before the new start and 14.7 GiB before the old one, a rise of 13.2 GiB. I did not check what else was holding memory.

## The setup

- **Weights.** [unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax](https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax) at `6a16f767`, the same pack as finding 82. 96,081 of 96,081 tensors are the bytes of DeepSeek's own release at `1589ebaa`. Its KL against the release is 0 by construction.
- **Lossless all the way.** The new code reads prompts with BF16 tensor-unit kernels on M5. Its server log says `prefill=bf16`. The weights widen exactly and the sums are in FP32. An INT8 prefill mode exists but is opt-in, and I left it off.
- **Settings.** The pack card's serve line, the same as finding 82. Vision on, drafts at the engine's default.
- **Requests.** Streamed, 5 timed runs a cell after one warm-up, thinking off. The server counted 0 cached tokens on the timed prompts. Every reply ended on its length limit.
- **Times.** 16 Dec 2026, 22:27 to 23:06 SGT.
- **Fans were held at maximum** for every run. No start throttled.

| Speed runs at 4K, 32K, 128K | Users run |
|---|---|
| `6b2dd8f003f9`, `77cdd1c87c6b`, `c468653a84a7` | `15380534eda3` |

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. The pack is 287 GiB, DeepSeek's release 475 GiB and the packed lookup tables 189 GiB, about 951 GiB of disk in all. You need git, [Zig](https://ziglang.org/download/) 0.17.0 and the Hugging Face CLI through [uv](https://docs.astral.sh/uv/).

**Warning. This is an unreleased branch, not a release.** It may change or vanish. I built commit `2f5b8c1e` and ran it with the network blocked, as I do for every unreleased build.

```bash
git clone --branch sioq-v093 https://github.com/gilby/TensorFold sioq
git -C sioq checkout 2f5b8c1e4cfeca404bdcfda5a512ce6535cd7030
(cd sioq && zig build dsv41-metal-serve dsv41-engram-pack -Dcpu=apple_m1)
uvx --from huggingface_hub hf download unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax --revision 6a16f7679b69f07d3ea660f9d56eaaa8ef6aaf14 --local-dir dsv41-1214-sioq
uvx --from huggingface_hub hf download deepseek-ai/DeepSeek-V4.1-Flash-1214 --revision 1589ebaad349c28fa53ee02584ff0b48c1728522 --local-dir dsv41-1214
sioq/zig-out/bin/tf-dsv41-engram-pack pack dsv41-1214 dsv41-1214-engram
```

The lookup tables come from DeepSeek's own release, packed once.

```bash
TF_EXPERIMENTAL=deepseek TF_DSV41_PREFILL_PIECES=1 TF_DSV41_SAMPLED_CAL=1 TF_DSV41_LOOKUP_PLAN=1 TF_DSV41_CALIB=measure TF_DSV41_DRAFT_TEMP_SCALE=0.8 TF_DSV41_DRAFT_PLAIN_STREAMS=0 TF_DSV41_ENGRAM_CACHE=4194304 TF_DSV41_ENGRAM_READERS=32 TF_DSV41_ENGRAM_DIR="$PWD/dsv41-1214-engram" TF_DSV41_ASSETS="$PWD/dsv41-1214-engram" sioq/zig-out/bin/tensorfold-dsv41 serve dsv41-1214-sioq --name dsv41-1214-sioq --host 127.0.0.1 --port 8000 --parallel 1 --context 196608 --prompt-cache-gib 8 --vision --vision-max-images 16 --no-update-check
```

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "dsv41-1214-sioq", "messages": [{"role": "user", "content": "Explain how a hash map works, then write one in Python."}], "max_tokens": 512, "temperature": 1.0, "top_p": 1.0, "chat_template_kwargs": {"enable_thinking": false}}' | python3 -m json.tool
```

- For greedy, use `"temperature": 0`. For the users run, start with `--parallel 8 --context 32768`.
- **Expect a different figure from one short request.** My tables use prompts of 4K to 128K tokens, the middle of 5 runs, with fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Rows.** 54 of 54 speed rows are good, 9 of them warm-ups. 15 of 16 users rows are good. The one that is not is the round with the empty reply, marked `ok` 0 in `users_rows.csv`.

## For the author

ELI5: What the runs suggest. These are measurements, not a verdict.

- **Prefill no longer grows from 32K to 128K.** It ran 3,168.4 and 3,205.4 tok/s on mixed text, 1.01 times. mlx-serve held 4,424.4 and 4,420.8 there, so the gap at long prompts is about 1.4 times, 4,420.8 / 3,205.4 = 1.38.
- **Decode on mixed text fell slightly with prompt length,** 81.3 to 73.1 tok/s from 4K to 128K. The old version held 73.8 to 75.4.
- **Peak memory rose about 13 GiB,** 340.1 against 328.2 GiB at the most.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- `users_rows.csv` and `users_runs.csv` hold the users run.
- From the top of the repository, `python3 tools/summarize.py findings/83_dsv41_1214_sioq_096` prints the median and range of each cell.
- The other columns come from `findings/82_dsv41_1214_four_engines`.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- Why peak memory rose.
- Why one reply in the 8 user run came back empty. I have not tried to repeat it.
- A second start of the new version.
- The run-it-yourself lines from a clean Mac. They are the commands my runs used, with my folders taken out.

## Credit

SiOQ and its pack are by [@unigilby](https://x.com/unigilby). TensorFold is by [@ashxhart](https://x.com/ashxhart). DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
