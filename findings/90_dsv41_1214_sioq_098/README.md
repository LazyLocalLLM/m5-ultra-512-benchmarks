# Finding 90. SiOQ v0.9.8 writes DeepSeek V4.1 Flash 1214 at 81.2, 80.0 and 78.8 tok/s with 4K, 32K and 128K prompts, second to Ciru RCS at every size

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **A TAG ON A FORK, AND AN UNRELEASED COMMIT ON THE CHART.** SiOQ v0.9.8 is the tag `sioq-v0.9.8` on gilby/TensorFold, a fork of TensorFold, at commit `e0987c7d`. It is not a GitHub release of TensorFold. I built it here from source. The chart also shows TensorFold's `main` branch at `2f2833be`, which is unreleased code, and Ciru RCS beta.34, an unreleased build.

ELI5: SiOQ is gilby's fork of TensorFold with its own pack of DeepSeek's weights. Its author tagged v0.9.8 on 22 Dec. I ran it on the same Mac, prompts and job as [findings 82](../82_dsv41_1214_four_engines/README.md) to [89](../89_dsv41_1214_tensorfold_149_main/README.md). This page is about speed only.

**On mixed text with DeepSeek's sampler, SiOQ v0.9.8 wrote 81.2, 80.0 and 78.8 tok/s with 4K, 32K and 128K prompts. Ciru RCS beta.34 wrote 86.1, 84.3 and 83.9, and TensorFold main `2f2833be` wrote 80.7, 76.3 and 74.9. So 5.4 tok/s covers the top three at 4K. SiOQ `5747778c`, the build of finding 85, wrote 84.6, 74.9 and 73.5, so v0.9.8 is 0.96 times it at 4K and 1.07 times at 32K and 128K. On greedy code v0.9.8 wrote 105.9, 120.6 and 115.1 tok/s. Prefill was 2,304.8, 3,560.0 and 3,563.2 tok/s. With 8 users the total was 111.5 tok/s. Peak memory through the 128K start was 339.8 GiB. The same bytes as DeepSeek's release by my check of finding 82, so no KL. The middle of 5 runs. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 22 Dec 2026.**

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, six engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, TensorFold main 2,745.5, oMLX 2,487.6, SiOQ 2,304.8. At 32K Ciru 4,716.6, TensorFold main 4,560.2, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, SiOQ 3,560.0. At 128K TensorFold main 4,916.9, Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, SiOQ 3,563.2. Decode in tok/s. At 4K Ciru 86.1, SiOQ 81.2, TensorFold main 80.7, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, SiOQ 80.0, TensorFold main 76.3, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, SiOQ 78.8, TensorFold main 74.9, botdevhq fork 69.7, oMLX 60.0, mlx-serve 59.6.](chart_state_mixed.png)

Bars start at zero. Each side has its own scale. SiOQ ran 22 Dec and TensorFold main 24 Dec ([finding 89](../89_dsv41_1214_tensorfold_149_main/README.md)). The other four engines are the runs of findings 82, 84 and 85, from 15 to 18 Dec, and were not rerun.

## Prefill and decode at a glance

ELI5: One cell for each build and prompt size. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests. The leader of each is bold.

Mixed text, DeepSeek's sampler (temperature 1.0, top-p 1.0), replies of 512 tokens.

| Prompt | SiOQ v0.9.8 at `e0987c7d` | SiOQ `5747778c`, finding 85 |
|---|---|---|
| **4K** (`4,096`) | Prefill: **2,304.8** tok/s<br>Decode: 81.2 tok/s<br>n = 5 | Prefill: 2,023.6 tok/s<br>Decode: **84.6** tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **3,560.0** tok/s<br>Decode: **80.0** tok/s<br>n = 5 | Prefill: 3,210.4 tok/s<br>Decode: 74.9 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **3,563.2** tok/s<br>Decode: **78.8** tok/s<br>n = 5 | Prefill: 3,255.3 tok/s<br>Decode: 73.5 tok/s<br>n = 5 |

Greedy code (temperature 0), replies of 512 tokens.

| Prompt | SiOQ v0.9.8 at `e0987c7d` | SiOQ `5747778c`, finding 85 |
|---|---|---|
| **4K** (`4,096`) | Prefill: **2,306.9** tok/s<br>Decode: **105.9** tok/s<br>n = 5 | Prefill: 2,040.7 tok/s<br>Decode: 103.8 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **3,589.5** tok/s<br>Decode: **120.6** tok/s<br>n = 5 | Prefill: 3,243.5 tok/s<br>Decode: 105.4 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **3,402.4** tok/s<br>Decode: **115.1** tok/s<br>n = 5 | Prefill: 3,278.8 tok/s<br>Decode: 96.1 tok/s<br>n = 5 |

Code with DeepSeek's sampler, replies of 512 tokens.

| Prompt | SiOQ v0.9.8 at `e0987c7d` | SiOQ `5747778c`, finding 85 |
|---|---|---|
| **4K** (`4,096`) | Prefill: **2,683.6** tok/s<br>Decode: 103.4 tok/s<br>n = 5 | Prefill: 2,304.3 tok/s<br>Decode: **110.7** tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: **3,654.3** tok/s<br>Decode: **104.4** tok/s<br>n = 5 | Prefill: 3,298.9 tok/s<br>Decode: 101.9 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: **3,591.6** tok/s<br>Decode: **105.7** tok/s<br>n = 5 | Prefill: 3,278.4 tok/s<br>Decode: 92.8 tok/s<br>n = 5 |

- **Each figure is the middle of 5 timed runs.** Both builds got the same prompt text and seeds. A random line at the top of each prompt stops a build reusing a cached copy.
- **No start throttled.** The throttled share was 0.0 on all four v0.9.8 starts, and no reply paused for more than 1 s.
- **The two builds ran four days apart**, 18 Dec and 22 Dec, not on one night.
- **Decode at 4K on mixed text needs care.** v0.9.8's five runs span 70.9 to 83.5 tok/s and TensorFold main's span 76.6 to 85.3. Their medians, 81.2 and 80.7, are level.

## What v0.9.8 changed, as multiples

ELI5: v0.9.8's figure over `5747778c`'s, on the same test and pack.

| v0.9.8 over `5747778c` | Test | 4K | 32K | 128K |
|---|---|---|---|---|
| Decode | Mixed text | 0.96 | 1.07 | 1.07 |
| | Greedy code | 1.02 | 1.14 | 1.20 |
| | Code, DeepSeek's sampler | 0.93 | 1.02 | 1.14 |
| Prefill | Mixed text | 1.14 | 1.11 | 1.09 |

- **Mixed text decode.** 81.2 / 84.6 = 0.96 at 4K. 80.0 / 74.9 = 1.07 at 32K. 78.8 / 73.5 = 1.07 at 128K.
- **Greedy code decode.** 105.9 / 103.8 = 1.02 at 4K. 120.6 / 105.4 = 1.14 at 32K. 115.1 / 96.1 = 1.20 at 128K.
- **Code with DeepSeek's sampler.** 103.4 / 110.7 = 0.93 at 4K. 104.4 / 101.9 = 1.02 at 32K. 105.7 / 92.8 = 1.14 at 128K.
- **Prefill on mixed text.** 2,304.8 / 2,023.6 = 1.14 at 4K. 3,560.0 / 3,210.4 = 1.11 at 32K. 3,563.2 / 3,255.3 = 1.09 at 128K.
- **The gain is on long prompts.** At 4K the two builds are within their ranges of each other.

## Several users at once

ELI5: One start. 1, then 4, then 8 users send at the same moment, each with its own 4K prompt and a 512-token reply.

Mixed text, DeepSeek's sampler. The middle of 5 rounds.

| Users | SiOQ v0.9.8 at `e0987c7d` | SiOQ `5747778c`, finding 85 |
|---|---|---|
| **1**, total tok/s | 63.0 | **63.5** |
| **1**, each user tok/s | 78.6 | **81.8** |
| **4**, total tok/s | **98.1** | 92.1 |
| **4**, each user tok/s | 32.1 | **32.5** |
| **8**, total tok/s | **111.5** | 109.6 |
| **8**, each user tok/s | **19.9** | 19.8 |

- **Total** is the reply tokens of all users over the time from the first request to the last reply. That time includes reading the prompts.
- **All 15 rounds of v0.9.8 finished.**

## Memory

| Start | SiOQ v0.9.8 at `e0987c7d` |
|---|---|
| 4K speed | 334.6 GiB |
| 32K speed | 335.3 GiB |
| 128K speed | 339.8 GiB |
| Users, 8 slots | 336.4 GiB |

- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second, the peak of each start. It leaves out files that macOS keeps in memory, and it includes everything else on the Mac.
- **The Mac used 26.3 to 26.5 GiB at rest** before these starts. In finding 89 it rested at 16.3 to 21.5 GiB, so about 5 to 10 GiB of the gap to TensorFold's figures there is the rest of the Mac.
- The context was 196,608 tokens on every speed start and 32,768 on the users start.

## Quality

- **No KL.** The pack is [unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax](https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax) at `6a16f767`. In finding 82 I checked that its 96,081 tensors hold the same bytes as DeepSeek's release.
- **This page times the engine. It does not grade its answers.** See "What I did not verify".

## The setup

- **SiOQ v0.9.8, gilby/TensorFold tag `sioq-v0.9.8` at `e0987c7d`, 22 Dec 2026.** The author moved the tag to this commit on 22 Dec after [gilby/sioq issue 1](https://github.com/gilby/sioq/issues/1). The two earlier commits under that tag did not start on this Mac. Built here from source, `zig build dsv41-metal-serve dsv41-engram-pack -Dcpu=apple_m1` with Zig 0.17.0.
- **The pack card's serve line**, with every other setting at the engine's default. The log read `prefill=bf16, prompt_attn=nax-sgmm, decode_attn=vec` and `drafts: DSpark + copies`. The streaming pacer was at its default.
- **A closed box.** It was built and served inside a macOS sandbox that closed every network path except this Mac itself, and every file under my home folder except its own folder, its weights and the lookup tables.
- **Requests.** Streamed, 5 timed runs a cell after one warm-up, thinking off. Every reply ended on its length limit.
- **Times.** 22 Dec 2026, 08:39 to 09:20 SGT.
- **Fans were held at maximum** for every run.

| Arm | Speed runs, 4K, 32K, 128K | Users run |
|---|---|---|
| SiOQ v0.9.8 at `e0987c7d` | `dea7abfb4f02`, `3f07389c1b21`, `00c892cd966a` | `45d38120db94` |

## Run it yourself

> **WARNING. THIS IS A TAG ON A FORK, NOT A TENSORFOLD RELEASE.** It may change or vanish, and the author has moved this tag before. I built commit `e0987c7d` and ran it with the network blocked, as I do for every fork and unreleased build.

ELI5: Copy these lines into Terminal one block at a time. You need about 290 GiB of disk for the weights, git, [Zig](https://ziglang.org/download/) 0.17.0 and the Hugging Face CLI through [uv](https://docs.astral.sh/uv/).

1. Build it at the commit I ran:

```bash
git clone https://github.com/gilby/TensorFold sioq
```

```bash
git -C sioq checkout e0987c7d3e59e3a9373706744f330e668fa61104
```

```bash
(cd sioq && zig build dsv41-metal-serve dsv41-engram-pack -Dcpu=apple_m1)
```

2. Download the pack:

```bash
uvx --from huggingface_hub hf download unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax --revision 6a16f7679b69f07d3ea660f9d56eaaa8ef6aaf14 --local-dir dsv41-1214-sioq
```

3. Pack the lookup tables into `dsv41-1214-engram` from DeepSeek's own files, as [finding 82](../82_dsv41_1214_four_engines/README.md) shows under TensorFold 1.4.2. I used the tables I packed then.

4. Serve it with the pack card's settings:

```bash
TF_EXPERIMENTAL=deepseek TF_DSV41_PREFILL_PIECES=1 TF_DSV41_SAMPLED_CAL=1 TF_DSV41_LOOKUP_PLAN=1 TF_DSV41_CALIB=measure TF_DSV41_DRAFT_TEMP_SCALE=0.8 TF_DSV41_DRAFT_PLAIN_STREAMS=0 TF_DSV41_ENGRAM_CACHE=4194304 TF_DSV41_ENGRAM_READERS=32 TF_DSV41_ENGRAM_DIR="$PWD/dsv41-1214-engram" TF_DSV41_ASSETS="$PWD/dsv41-1214-engram" sioq/zig-out/bin/tensorfold-dsv41 serve dsv41-1214-sioq --name dsv41-1214-sioq --host 127.0.0.1 --port 8000 --parallel 1 --context 196608 --prompt-cache-gib 8 --vision --vision-max-images 16 --no-update-check
```

5. Ask it something:

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "dsv41-1214-sioq", "messages": [{"role": "user", "content": "Explain how a hash map works, then write one in Python."}], "max_tokens": 512, "temperature": 1.0, "top_p": 1.0, "chat_template_kwargs": {"enable_thinking": false}}' | python3 -m json.tool
```

- For greedy, use `"temperature": 0`.
- **Expect a different figure from one short request.** My tables use prompts of 4K to 128K tokens, the middle of 5 runs, with fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock. SiOQ's pacer spaces out its streamed tokens, so its decode here is what a client sees with the pacer on.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Rows.** 54 of 54 speed rows are good, 9 of them warm-ups. 16 of 16 users rows are good, 1 of them a warm-up.

## For the author

ELI5: What the runs suggest. These are measurements, not a verdict.

- **Long prompts gained most.** Greedy code at 128K is 1.20 times `5747778c`, and mixed text at 32K and 128K is 1.07 times.
- **4K is level or a little lower**, 0.96 on mixed text and 0.93 on code with DeepSeek's sampler, inside overlapping ranges.
- **Prefill is 1.09 to 1.14 times `5747778c`** on mixed text. At 128K it is 3,563.2 tok/s against 4,916.9 on TensorFold main and 4,731.5 on Ciru.
- **8 users total 111.5 tok/s**, against 109.6 on `5747778c`.

## Check it yourself

- `rows.csv` holds every speed request of the three starts, warm-ups marked. `runs.csv` holds the engine, build and settings.
- `users_rows.csv` and `users_runs.csv` hold the users run.
- From the top of the repository, `python3 tools/summarize.py findings/90_dsv41_1214_sioq_098` prints the median and range of each cell.
- The `5747778c` column comes from `findings/85_dsv41_1214_updates_1218`. The other engines in the chart come from findings 82, 84, 85 and 89.

## What I did not verify

- Whether the answers are right. I read none of the timed replies, and this page makes no claim about answer quality on v0.9.8.
- That v0.9.8's outputs match DeepSeek's reference token for token. I ran no test of that here.
- One start a cell. A second start can differ by a few tok/s on decode.
- The other engines again on 22 Dec. Their bars are from 15 to 24 Dec, and Ciru and TensorFold main are unreleased code.
- How the pacer changes the time a person waits for a whole reply, beyond the decode figure above.

## Credit

SiOQ is by [@unigilby](https://x.com/unigilby). TensorFold is by [@ashxhart](https://x.com/ashxhart). Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X). mlx-serve is by [@ddalcu](https://github.com/ddalcu), and its fork by [botdevhq](https://github.com/botdevhq). oMLX is by [@jundotkim](https://x.com/jundotkim). DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
