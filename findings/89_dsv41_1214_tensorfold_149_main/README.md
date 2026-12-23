# Finding 89. TensorFold 1.4.9 reads DeepSeek V4.1 Flash 1214 prompts 2.0 to 2.4 times as fast as 1.4.5, and the unreleased main commit `2f2833be` reads a 128K prompt at 4,916.9 tok/s

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **ONE COLUMN IS UNRELEASED CODE.** TensorFold `2f2833be` is a commit on the `main` branch of ashhart/TensorFold, 84 commits past the `v1.4.9` tag. It is not a release, and its binary still calls itself 1.4.9. I built it here from source. Its figures may change before the next release, and I will update this page when that release is out.

ELI5: TensorFold shipped 1.4.9 on 23 Dec. I ran it on DeepSeek's own files, on the same Mac, prompts and job as [findings 82](../82_dsv41_1214_four_engines/README.md) to [85](../85_dsv41_1214_updates_1218/README.md). I ran 1.4.5 again the same night as the control, and then the newest commit on `main`. Prefill is how fast the prompt is read. Decode is how fast the reply is written.

**On mixed text with DeepSeek's sampler, TensorFold 1.4.9 read prompts at 2,358.8, 3,581.1 and 3,639.6 tok/s at 4K, 32K and 128K. TensorFold 1.4.5 read them at 1,173.6, 1,522.0 and 1,519.4 the same night, so 1.4.9 is 2.0, 2.4 and 2.4 times as fast. The unreleased main commit `2f2833be` read them at 2,745.5, 4,560.2 and 4,916.9. Decode moved less. At 4K the three wrote 80.7 (main), 81.0 (1.4.9) and 71.0 (1.4.5) tok/s, and at 128K 74.9, 70.8 and 71.2. With 8 users the totals were 105.6, 94.4 and 69.4 tok/s. Peak memory through a 128K start was 342.7, 331.5 and 319.9 GiB. DeepSeek's own weights, so no KL. The middle of 5 runs. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 24 Dec 2026.**

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, seven engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, TensorFold main 2,745.5, oMLX 2,487.6, TensorFold 1.4.9 2,358.8, SiOQ 2,023.6. At 32K Ciru 4,716.6, TensorFold main 4,560.2, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, TensorFold 1.4.9 3,581.1, SiOQ 3,210.4. At 128K TensorFold main 4,916.9, Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, TensorFold 1.4.9 3,639.6, SiOQ 3,255.3. Decode in tok/s. At 4K Ciru 86.1, SiOQ 84.6, TensorFold 1.4.9 81.0, TensorFold main 80.7, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, TensorFold main 76.3, TensorFold 1.4.9 75.7, SiOQ 74.9, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, TensorFold main 74.9, SiOQ 73.5, TensorFold 1.4.9 70.8, botdevhq fork 69.7, oMLX 60.0, mlx-serve 59.6.](chart_state_mixed.png)

Bars start at zero. Each side has its own scale. The two TensorFold bars are new here, run 24 Dec. The other five engines are the runs of findings 82, 84 and 85, from 15 to 18 Dec, and were not rerun.

## Prefill and decode at a glance

ELI5: One cell for each build and prompt size. Both figures come from the same requests. The leader of each is bold.

Mixed text, DeepSeek's sampler (temperature 1.0, top-p 1.0), replies of 512 tokens.

| Prompt | TensorFold main `2f2833be`, unreleased | TensorFold 1.4.9 | TensorFold 1.4.5 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **2,745.5** tok/s<br>Decode: 80.7 tok/s<br>n = 5 | Prefill: 2,358.8 tok/s<br>Decode: **81.0** tok/s<br>n = 5 | Prefill: 1,173.6 tok/s<br>Decode: 71.0 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,560.2** tok/s<br>Decode: **76.3** tok/s<br>n = 5 | Prefill: 3,581.1 tok/s<br>Decode: 75.7 tok/s<br>n = 5 | Prefill: 1,522.0 tok/s<br>Decode: 67.3 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,916.9** tok/s<br>Decode: **74.9** tok/s<br>n = 5 | Prefill: 3,639.6 tok/s<br>Decode: 70.8 tok/s<br>n = 5 | Prefill: 1,519.4 tok/s<br>Decode: 71.2 tok/s<br>n = 5 |

Greedy code (temperature 0), replies of 512 tokens.

| Prompt | TensorFold main `2f2833be`, unreleased | TensorFold 1.4.9 | TensorFold 1.4.5 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **2,768.9** tok/s<br>Decode: **105.0** tok/s<br>n = 5 | Prefill: 2,343.1 tok/s<br>Decode: 104.0 tok/s<br>n = 5 | Prefill: 1,173.4 tok/s<br>Decode: 93.7 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,619.5** tok/s<br>Decode: **99.5** tok/s<br>n = 5 | Prefill: 3,618.2 tok/s<br>Decode: 87.9 tok/s<br>n = 5 | Prefill: 1,529.1 tok/s<br>Decode: 90.5 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,971.2** tok/s<br>Decode: **104.0** tok/s<br>n = 5 | Prefill: 3,649.9 tok/s<br>Decode: 99.7 tok/s<br>n = 5 | Prefill: 1,525.1 tok/s<br>Decode: 89.4 tok/s<br>n = 5 |

Code with DeepSeek's sampler, replies of 512 tokens.

| Prompt | TensorFold main `2f2833be`, unreleased | TensorFold 1.4.9 | TensorFold 1.4.5 |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: **2,851.6** tok/s<br>Decode: 91.5 tok/s<br>n = 5 | Prefill: 2,378.9 tok/s<br>Decode: **99.1** tok/s<br>n = 5 | Prefill: 1,174.5 tok/s<br>Decode: 97.0 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **4,668.9** tok/s<br>Decode: 92.2 tok/s<br>n = 5 | Prefill: 3,633.0 tok/s<br>Decode: **94.4** tok/s<br>n = 5 | Prefill: 1,529.4 tok/s<br>Decode: 91.2 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **4,960.4** tok/s<br>Decode: **93.6** tok/s<br>n = 5 | Prefill: 3,649.0 tok/s<br>Decode: 92.1 tok/s<br>n = 5 | Prefill: 1,524.8 tok/s<br>Decode: 86.5 tok/s<br>n = 5 |

- **Each figure is the middle of 5 timed runs.** Every build got the same prompt text and seeds. A random line at the top of each prompt stops any build reusing a cached copy.
- **No start throttled.** The throttled share was 0.0 on all 12 starts, and no reply paused for more than 1 s.
- **Prefill is steady, decode is not.** At 128K on mixed text, 1.4.9's five prefill runs span 3,636.3 to 3,641.9 tok/s. Its five decode runs span 67.5 to 82.3.
- **Decode at 4K on mixed text needs care.** 1.4.9's runs span 70.4 to 82.7 and 1.4.5's span 69.5 to 82.5. The medians are 81.0 and 71.0, but the ranges overlap. The users start below gives a second look, 78.9 against 72.1 tok/s for one user.

## What each build changed, as multiples

ELI5: The newer build's figure over the older build's, on the same test, weights, night and fan state.

| Mixed text, DeepSeek's sampler | 4K | 32K | 128K |
|---|---|---|---|
| Prefill, 1.4.9 over 1.4.5 | 2.0 | 2.4 | 2.4 |
| Prefill, main `2f2833be` over 1.4.9 | 1.2 | 1.3 | 1.4 |
| Decode, 1.4.9 over 1.4.5 | 1.1 | 1.1 | 1.0 |
| Decode, main `2f2833be` over 1.4.9 | 1.0 | 1.0 | 1.1 |

- **Prefill, 1.4.9 over 1.4.5.** 2,358.8 / 1,173.6 = 2.0 at 4K. 3,581.1 / 1,522.0 = 2.4 at 32K. 3,639.6 / 1,519.4 = 2.4 at 128K.
- **Prefill, main over 1.4.9.** 2,745.5 / 2,358.8 = 1.2 at 4K. 4,560.2 / 3,581.1 = 1.3 at 32K. 4,916.9 / 3,639.6 = 1.4 at 128K.
- **Decode, 1.4.9 over 1.4.5.** 81.0 / 71.0 = 1.1 at 4K. 75.7 / 67.3 = 1.1 at 32K. 70.8 / 71.2 = 1.0 at 128K.
- **Decode, main over 1.4.9.** 80.7 / 81.0 = 1.0 at 4K. 76.3 / 75.7 = 1.0 at 32K. 74.9 / 70.8 = 1.1 at 128K.
- **Time to the first token at 128K on mixed text.** 25.9 s on main, 35.4 s on 1.4.9 and 84.7 s on 1.4.5.
- **Where the prompt time goes in 1.4.9.** I ran 1.4.9 once more with the engine's own prompt profile on, `TF_DSV41_PROMPT_PROF=1`. On a 124,869-token prompt it logged 34,447 ms in all and 33,786 ms of that on the GPU. 33,786 / 34,447 = 0.98. Those profile rows are not in this folder's tables.
- **Prompt chunks.** The serve logs print the chunk size. 1.4.5 reads prompts in chunks of up to 4,096 tokens, 1.4.9 in 8,192 and main in 16,384.

## Several users at once

ELI5: One start. 1, then 4, then 8 users send at the same moment, each with its own 4K prompt and a 512-token reply.

Mixed text, DeepSeek's sampler. The middle of 5 rounds.

| Users | TensorFold main `2f2833be`, unreleased | TensorFold 1.4.9 | TensorFold 1.4.5 |
|---|---|---|---|
| **1**, total tok/s | **66.8** | 62.2 | 50.5 |
| **1**, each user tok/s | **81.9** | 78.9 | 72.1 |
| **4**, total tok/s | **89.7** | 81.5 | 61.7 |
| **4**, each user tok/s | **26.6** | 24.6 | 20.8 |
| **8**, total tok/s | **105.6** | 94.4 | 69.4 |
| **8**, each user tok/s | **15.8** | 14.3 | 11.8 |

- **Total** is the reply tokens of all users over the time from the first request to the last reply. That time includes reading the prompts.
- **8 users.** 1.4.9's total is 94.4 / 69.4 = 1.4 times 1.4.5's. Main's is 105.6 / 94.4 = 1.1 times 1.4.9's.
- **All 45 rounds finished.**

## Memory

| Start | TensorFold main `2f2833be`, unreleased | TensorFold 1.4.9 | TensorFold 1.4.5 |
|---|---|---|---|
| 4K speed | 332.7 GiB | 321.1 GiB | 318.0 GiB |
| 32K speed | 334.7 GiB | 322.5 GiB | 319.3 GiB |
| 128K speed | 342.7 GiB | 331.5 GiB | 319.9 GiB |
| Users, 8 slots | 335.0 GiB | 323.1 GiB | 323.4 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second, the peak of each start. It leaves out files that macOS keeps in memory, and it includes everything else on the Mac.
- **The Mac used 16.3 to 21.5 GiB at rest** before these starts. 1.4.9 and 1.4.5 started from 16.3 to 17.3 GiB and main from 19.1 to 21.5 GiB. In finding 85 the Mac rested at 28.9 to 30.5 GiB, so 1.4.5's figures there are about 13 GiB higher than here.
- **The newer builds plan for more memory.** 1.4.9's log budgets 8.75 GiB for the Engram lookup cache and a 16.00 GiB cache cap. 1.4.5's log says 2.19 GiB and 4.00 GiB.
- The context was 196,608 tokens on every speed start and 32,768 on the users start.

## Quality

- **No KL, and none is needed for the weights.** Every build here read [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) at `1589ebaa`, DeepSeek's own files.
- **I have not checked that the outputs match across builds.** See "What I did not verify".

## The setup

- **TensorFold 1.4.9, tag commit `2e284b6f`, released 23 Dec 2026.** Built here from source at the tag, `zig build dsv41-metal-serve -Dcpu=apple_m1` with Zig 0.17.0. Its changelog and that of 1.4.8 list a Metal 4 NAX prefill, MXFP4 decode and an Engram turbo for DeepSeek V4.1 on M5 Macs. I set none of them. `TF_DSV41_NAX_TURBO` defaults to on in the 1.4.9 source.
- **TensorFold main at `2f2833be`, fetched 24 Dec 2026 03:26 SGT. Unreleased.** 84 commits past `v1.4.9`. One of them is `a61028d1`, titled "dsv41(metal): lossless M5+ Waves 7-11 prefill, decode and drafting at 1..16 rows". Same build command. Its `--version` still prints 1.4.9.
- **TensorFold 1.4.5, tag commit `c922e139`, released 18 Dec 2026.** The build of finding 85, run again here as the control.
- **One serve line for all three.** Drafts at their defaults, DSpark and copies. Each serve log said `drafts: DSpark + copies`. The same packed Engram lookup tables as findings 82 and 85.
- **A closed box.** Each build was compiled and served inside a macOS sandbox with the network closed except this Mac itself.
- **Requests.** Streamed, 5 timed runs a cell after one warm-up, thinking off. Every reply ended on its length limit.
- **Times, 24 Dec 2026.** 1.4.9 01:10 to 01:56 SGT, 1.4.5 01:56 to 03:00 SGT, main 04:06 to 04:45 SGT. Main ran about three hours after 1.4.9, not back to back.
- **Fans were held at maximum** for every run.

| Arm | Speed runs, 4K, 32K, 128K | Users run |
|---|---|---|
| TensorFold main `2f2833be`, unreleased | `fdfb6797f251`, `0113d86f8161`, `e5893042abb1` | `fdb878eaa195` |
| TensorFold 1.4.9 | `7f87b4a63c6a`, `5bf8a69d1f37`, `30ccfcf6edf8` | `6b723fe6798b` |
| TensorFold 1.4.5 | `39a25b789c65`, `9866f643ea7b`, `2023f7f9b8c7` | `b5b71fc9fbb1` |

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need about 290 GiB of disk for the weights, git, [Zig](https://ziglang.org/download/) 0.17.0 and the Hugging Face CLI through [uv](https://docs.astral.sh/uv/).

### TensorFold 1.4.9, the release

1. Build it at the tag:

```bash
git clone --depth 1 --branch v1.4.9 https://github.com/ashhart/TensorFold tensorfold-1.4.9
```

```bash
(cd tensorfold-1.4.9 && zig build dsv41-metal-serve -Dcpu=apple_m1)
```

2. Download DeepSeek's files:

```bash
uvx --from huggingface_hub hf download deepseek-ai/DeepSeek-V4.1-Flash-1214 --revision 1589ebaad349c28fa53ee02584ff0b48c1728522 --local-dir dsv41-1214
```

Then pack the lookup tables into `dsv41-1214-engram` as [finding 82](../82_dsv41_1214_four_engines/README.md) shows under TensorFold 1.4.2. I used the tables I packed then, and I did not build the packer at 1.4.9.

3. Serve it:

```bash
TF_EXPERIMENTAL=deepseek TF_DSV41_ENGRAM_DIR="$PWD/dsv41-1214-engram" tensorfold-1.4.9/zig-out/bin/tensorfold-dsv41 serve dsv41-1214 --name dsv41-1214 --host 127.0.0.1 --port 8000 --context 196608 --parallel 1 --no-update-check
```

4. Ask it something:

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "dsv41-1214", "messages": [{"role": "user", "content": "Explain how a hash map works, then write one in Python."}], "max_tokens": 512, "temperature": 1.0, "top_p": 1.0, "chat_template_kwargs": {"enable_thinking": false}}' | python3 -m json.tool
```

### TensorFold main at `2f2833be`

> **WARNING. THIS IS UNRELEASED CODE ON `main`, NOT A RELEASE.** It may change or break. I built this one commit and ran it with the network blocked, as I do for every unreleased build. Wait for the next release if you want a supported build.

```bash
git clone https://github.com/ashhart/TensorFold tensorfold-main
```

```bash
git -C tensorfold-main checkout 2f2833bea2ec894d7c53338c6134e6aaf8dcbc74
```

```bash
(cd tensorfold-main && zig build dsv41-metal-serve -Dcpu=apple_m1)
```

Serve it with the line of step 3, with `tensorfold-main` in place of `tensorfold-1.4.9`. It reads the same weights and lookup tables.

- For greedy, use `"temperature": 0`.
- 1.4.9 and main both checked my older lookup tables against the release at load and accepted them.
- **Expect a different figure from one short request.** My tables use prompts of 4K to 128K tokens, the middle of 5 runs, with fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Rows.** 162 of 162 speed rows are good, 27 of them warm-ups. 48 of 48 users rows are good, 3 of them warm-ups.

## For the author

ELI5: What the runs suggest. These are measurements, not a verdict.

- **Prefill is the gain.** 1.4.9 over 1.4.5 is 2.0 to 2.4 times on every test. Main adds 1.2 to 1.4 times on top, and at 128K it is the fastest prefill I have measured on these weights.
- **4K prefill trails the longer sizes.** Main reads 2,745.5 tok/s at 4K against 4,916.9 at 128K.
- **Decode on mixed text is about level across the three builds** at 4K and 128K, inside overlapping ranges. Greedy code at 32K is one cell where 1.4.9 is lower than both, 87.9 against 90.5 on 1.4.5 and 99.5 on main, with ranges of 83.4 to 108.3, 80.7 to 98.1 and 83.2 to 102.6.
- **Memory rises with each build**, 319.9, 331.5 and 342.7 GiB through a 128K start.

## Check it yourself

- `rows.csv` holds every speed request of the nine starts, warm-ups marked. `runs.csv` holds the engine, build and settings.
- `users_rows.csv` and `users_runs.csv` hold the three users runs.
- From the top of the repository, `python3 tools/summarize.py findings/89_dsv41_1214_tensorfold_149_main` prints the median and range of each cell.
- The other five engines in the chart come from `findings/82_dsv41_1214_four_engines`, `findings/84_dsv41_1214_ciru_rcs_beta34` and `findings/85_dsv41_1214_updates_1218`.

## What I did not verify

- Whether the answers are right. I read none of the timed replies.
- That 1.4.9 and main give the same outputs as 1.4.5. Their notes call the new prefill lossless. My prompts carry a random first line that changes with every run, so greedy replies from two runs cannot be compared. One fixed prompt sent to each build would show it, and I have not run that. The one hint I have is small. Every start begins with the same untimed 833-token counting prompt at temperature 0, and all nine serve logs print the same token hash for its 512-token reply, `a20a1eab3347`. That is one easy prompt, not a test of long prompts.
- Which change gives the prefill gain. The serve logs show a larger prompt chunk in each build, and I changed no setting to split the causes.
- The other five engines again on 24 Dec. Their bars are 6 to 9 days older, and Ciru and SiOQ are unreleased code.
- Main back to back with 1.4.9. It ran about three hours later on the same fan state.
- The 50-prompt identity checks. They ran, and I have not compared them.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). SiOQ is by [@unigilby](https://x.com/unigilby). Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X). mlx-serve is by [@ddalcu](https://github.com/ddalcu), and its fork by [botdevhq](https://github.com/botdevhq). oMLX is by [@jundotkim](https://x.com/jundotkim). DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
