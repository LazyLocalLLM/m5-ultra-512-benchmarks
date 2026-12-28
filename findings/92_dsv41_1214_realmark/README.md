# Finding 92. Ciru leads RealMark on DeepSeek V4.1 Flash 1214, six engines doing agent work

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

> **ONE UNRELEASED BRANCH AND ONE FORK.** SiOQ is the `sioq` branch of gilby/TensorFold at commit `cc9ffec7`, not a release. botdev.12 is a tag on botdevhq's fork of mlx-serve, not an upstream release. Ciru RCS beta.39 is a public beta.

ELI5: RealMark gives each engine pretend agents. Each agent carries a long history, looks something up, uses tools and hands in a rewritten text. The score is how fast finished words come out. It is about speed, not smarts.

**Ciru RCS beta.39 scored 2,188.1 overall, then botdevhq's fork of mlx-serve 1,962.7, SiOQ `cc9ffec7` 1,958.4, mlx-serve 26.12.6 1,914.5, TensorFold 1.5.0 1,860.7 and oMLX 0.8.9 1,712.1. With 4 agents Ciru finished 45.9 words a second and the fork 34.1, a 35% lead. These scores are my own cut of RealMark 1.1.0. They leave out repeats where the model slipped or ran out of time. Same weights as DeepSeek's release, 1, 2 and 4 agents, 5 repeats a level. Mac Studio M5 Ultra 512 GB, max fans, thinking off, 27 to 29 Dec 2026.**

![RealMark scores, repeats with a model slip left out. Overall, Ciru RCS beta.39 2,188.1, botdevhq fork 1,962.7, SiOQ 1,958.4, mlx-serve 26.12.6 1,914.5, TensorFold 1.5.0 1,860.7, oMLX 0.8.9 1,712.1. With 4 agents, Ciru 2,529.1, botdevhq fork 2,201.2, SiOQ 2,158.7, mlx-serve 2,114.6, TensorFold 2,041.3, oMLX 1,951.2.](realmark.png)

## What changed from my last ranking

ELI5: My 24 Dec chart ranked one thing, how fast one user's reply is written after a 4K prompt. This ranks a whole agent job. Ciru stays first and oMLX stays sixth. The middle four swapped.

| Engine | 24 Dec, decode at 4K | Now, RealMark | Move |
|---|---|---|---|
| Ciru RCS | 1st, 86.1 tok/s, beta.34 | 1st, 2,188.1, beta.39 | Same |
| botdevhq fork | 4th, 64.0 tok/s, botdev.4 | 2nd, 1,962.7, botdev.12 | Up 2 |
| SiOQ | 2nd, 81.2 tok/s, v0.9.8 | 3rd, 1,958.4, `cc9ffec7` | Down 1 |
| mlx-serve | 5th, 63.4 tok/s, 26.12.4 | 4th, 1,914.5, 26.12.6 | Up 1 |
| TensorFold | 3rd, 80.7 tok/s, main at `2f2833be` | 5th, 1,860.7, 1.5.0 | Down 2 |
| oMLX | 6th, 61.6 tok/s, 0.8.5 | 6th, 1,712.1, 0.8.9 | Same |

- **Two things changed at once.** The test is different and so is every version. So a move is not proof that an engine got faster or slower.
- **Second and third are a tie to me.** The fork and SiOQ are 0.2% apart. That is 1,962.7 / 1,958.4 = 1.002.
- **The 24 Dec figures** are in findings [82](../82_dsv41_1214_four_engines/README.md), [84](../84_dsv41_1214_ciru_rcs_beta34/README.md), [85](../85_dsv41_1214_updates_1218/README.md), [89](../89_dsv41_1214_tensorfold_149_main/README.md) and [90](../90_dsv41_1214_sioq_098/README.md).

## Scores when all goes well

ELI5: Every engine runs the same model, and at temperature 1.0 the model sometimes grabs the wrong record or rambles. That is mostly luck, not engine speed. So I drop those repeats and score the rest.

| Engine | Overall | 1 agent | 2 agents | 4 agents | Repeats used |
|---|---|---|---|---|---|
| Ciru RCS beta.39, INT8 off | **2,188.1** | **1,887.8** | **2,194.1** | **2,529.1** | 15 of 15 |
| botdevhq fork, botdev.12 | 1,962.7 | 1,725.5 | 1,990.7 | 2,201.2 | 14 of 15 |
| SiOQ `cc9ffec7`, unreleased | 1,958.4 | 1,729.1 | 2,012.4 | 2,158.7 | 13 of 15 |
| mlx-serve 26.12.6 | 1,914.5 | 1,755.1 | 1,890.8 | 2,114.6 | 15 of 15 |
| TensorFold 1.5.0 | 1,860.7 | 1,696.7 | 1,860.1 | 2,041.3 | 11 of 15 |
| oMLX 0.8.9, two runs | 1,712.1 | 1,499.5 | 1,715.4 | 1,951.2 | 26 of 30 |

- **The rule.** A repeat is dropped if any task in it took more or fewer than the three expected replies, was given up, or was cut by the time limit. It is one rule for every engine and it never looks at speed.
- **When I made it.** After I had seen the first six runs, and before TensorFold 1.5.0 and the second oMLX run. The order of the six is the same without it.
- **Why oMLX ran twice.** In its first run one stuck agent pulled a 4 agent repeat down to 708.0. It did not happen again. Both runs are pooled here and shown apart below.

Finished words a second, same repeats.

| Engine | 1 agent | 2 agents | 4 agents |
|---|---|---|---|
| Ciru RCS beta.39, INT8 off | 25.5 | 33.9 | 45.9 |
| botdevhq fork, botdev.12 | 21.8 | 28.0 | 34.1 |
| SiOQ `cc9ffec7`, unreleased | 21.9 | 28.6 | 32.8 |
| mlx-serve 26.12.6 | 22.4 | 25.5 | 31.5 |
| TensorFold 1.5.0 | 21.2 | 24.8 | 29.4 |
| oMLX 0.8.9, two runs | 17.4 | 21.6 | 27.0 |

The score bends as speed rises. 10 words a second is 1,000 and 40 is 2,376.7. So use the words to compare engines.

## RealMark's own scores

ELI5: What the tool itself printed, with nothing left out.

| Run | Overall | 1 agent, 95% range | 2 agents, 95% range | 4 agents, 95% range | Edit-adjusted |
|---|---|---|---|---|---|
| Ciru RCS 0.2.0-beta.39, Heavy Swarm, INT8 off | 2,188.1 | 1,887.8, 1,876.3 to 1,897.7 | 2,194.1, 2,078.2 to 2,284.7 | 2,529.1, 2,474.5 to 2,575.3 | 2,098.3 |
| botdevhq/mlx-serve fork, botdev.12 | 1,961.0 | 1,720.9, 1,710.2 to 1,732.5 | 1,990.7, 1,952.4 to 2,018.4 | 2,201.2, 2,152.1 to 2,249.1 | 1,867.5 |
| SiOQ, gilby/TensorFold at cc9ffec7, unreleased | 1,934.6 | 1,733.2, 1,724.3 to 1,745.9 | 2,012.4, 1,969.5 to 2,042.7 | 2,076.0, 1,888.5 to 2,232.8 | 1,862.9 |
| mlx-serve 26.12.6 | 1,914.5 | 1,755.1, 1,741.4 to 1,766.9 | 1,890.8, 1,746.9 to 1,965.3 | 2,114.6, 2,029.5 to 2,174.0 | 1,815.1 |
| TensorFold 1.5.0 | 1,757.3 | 1,709.3, 1,681.6 to 1,726.7 | 1,860.0, 1,821.2 to 1,899.3 | 1,706.7, 1,255.7 to 2,049.5 | 1,655.6 |
| oMLX 0.8.9, first run | 1,567.4 | 1,496.9, 1,469.0 to 1,529.0 | 1,690.4, 1,635.3 to 1,743.7 | 1,521.7, 999.0 to 1,975.2 | 1,441.4 |
| oMLX 0.8.9, second run | 1,718.2 | 1,507.2, 1,487.6 to 1,530.1 | 1,728.3, 1,660.0 to 1,772.2 | 1,947.2, 1,913.7 to 1,987.5 | 1,608.4 |
| TensorFold 1.4.10 | 1,875.8 | 1,737.5, 1,684.1 to 1,807.3 | 1,859.3, 1,740.6 to 1,924.2 | 2,043.2, 2,006.6 to 2,080.5 | 1,772.2 |

"Edit-adjusted" is RealMark's own second score, which takes marks off for wrong text. TensorFold 1.5.0's low 4 agent score comes mostly from one repeat with four slipped tasks.

## Prefill and decode at a glance

ELI5: Both speeds are totals over all agents, from the same requests. The leader of each row is bold. In this test nearly all of each prompt is already in the engine's cache, so prefill here is on small new pieces and runs far below a fresh 32K prompt.

| Agents | Ciru RCS beta.39, INT8 off | botdevhq fork, botdev.12 | SiOQ `cc9ffec7`, unreleased | mlx-serve 26.12.6 | TensorFold 1.5.0 | oMLX 0.8.9, second run |
|---|---|---|---|---|---|---|
| **1** | Prefill: 877.7 tok/s<br>Decode: **85.3** tok/s<br>n = 5 | Prefill: 1,594.6 tok/s<br>Decode: 74.6 tok/s<br>n = 5 | Prefill: 576.7 tok/s<br>Decode: 80.0 tok/s<br>n = 5 | Prefill: **1,630.2** tok/s<br>Decode: 77.8 tok/s<br>n = 5 | Prefill: 695.3 tok/s<br>Decode: 77.0 tok/s<br>n = 5 | Prefill: 654.0 tok/s<br>Decode: 78.1 tok/s<br>n = 5 |
| **2** | Prefill: 1,402.3 tok/s<br>Decode: **121.9** tok/s<br>n = 5 | Prefill: 2,974.2 tok/s<br>Decode: 94.4 tok/s<br>n = 5 | Prefill: 1,217.9 tok/s<br>Decode: 101.0 tok/s<br>n = 5 | Prefill: **3,040.3** tok/s<br>Decode: 90.8 tok/s<br>n = 5 | Prefill: 1,444.1 tok/s<br>Decode: 89.6 tok/s<br>n = 5 | Prefill: 896.3 tok/s<br>Decode: 76.7 tok/s<br>n = 5 |
| **4** | Prefill: 1,910.5 tok/s<br>Decode: **163.3** tok/s<br>n = 5 | Prefill: 4,622.5 tok/s<br>Decode: 121.8 tok/s<br>n = 5 | Prefill: 1,973.3 tok/s<br>Decode: 125.4 tok/s<br>n = 5 | Prefill: **5,049.8** tok/s<br>Decode: 109.5 tok/s<br>n = 5 | Prefill: 2,738.4 tok/s<br>Decode: 101.4 tok/s<br>n = 5 | Prefill: 1,496.3 tok/s<br>Decode: 63.8 tok/s<br>n = 5 |

- **I recalculated prefill for mlx-serve and the fork.** They report a prompt token count that includes cached tokens, and RealMark reads it as new tokens. I scaled by new over total tokens. `levels.csv` has both figures. It does not touch any score.
- **Do not lean on prefill here.** mlx-serve, the fork and oMLX re-read more tokens per job than Ciru, SiOQ and TensorFold. [Finding 91](../91_dsv41_1214_cold_and_warm/README.md) is the page for prefill.

## The first load is not in the score

ELI5: Before the clock starts, each agent loads about 73K tokens of history. A person would feel that wait. RealMark leaves it out by design.

| Run | First load | Later loads, middle of 4 |
|---|---|---|
| botdevhq/mlx-serve fork, botdev.12 | 16.0 s | 16.0 s |
| mlx-serve 26.12.6 | 16.3 s | 15.5 s |
| oMLX 0.8.9, first run | 19.4 s | 19.4 s |
| TensorFold 1.4.10 | 19.9 s | 18.8 s |
| TensorFold 1.5.0 | 20.4 s | 18.9 s |
| oMLX 0.8.9, second run | 23.5 s | 19.5 s |
| SiOQ, gilby/TensorFold at cc9ffec7, unreleased | 29.0 s | 27.8 s |
| Ciru RCS 0.2.0-beta.39, Heavy Swarm, INT8 off | 52.1 s | 15.2 s |

- **Ciru's first load is the longest**, 52.1 seconds. Finding 91 shows why new text costs Ciru more.
- **Its later loads took 15.2 seconds, on similar text.** RealMark builds its histories from a small word list, so most of the lookup rows were likely in memory by then. On text that is new each time, Ciru's lead may be smaller. I did not measure that.
- One agent, one request a load.

## The setup

- **Mac.** Mac Studio M5 Ultra, 80 GPU cores, 512 GB, macOS 27.3. Fans held at maximum. No throttling.
- **RealMark 1.1.0** at commit `3f1912d1`, unchanged. 1, 2 and 4 agents, its default. 5 repeats, where its default is 1. A 300 second limit on each reply, where its default is 60.
- **Requests.** Thinking off, temperature 1.0, top-p 1.0. Every engine got the same task text.
- **Room for 4 agents** at 131,072 tokens each. Each engine kept its own prompt cache on. SiOQ's was 8 GiB, its pack card's setting. oMLX's disk cache was capped at 60 GB.
- **No 8-bit prefill.** Ciru's two INT8 switches were 0 and oMLX's A8 prefill was off. TensorFold 1.5.0 has an INT8 indexer that its author says gives exact results. I did not test that.
- **The lookup table was not emptied between runs.** The fork ran right after mlx-serve on the same files, so its first load may be a little helped.

Peak memory over the whole run, whole Mac. App plus wired plus compressed memory, read once a second. It leaves out macOS's file cache.

| Run | Started, SGT | Peak memory, GiB |
|---|---|---|
| Ciru RCS 0.2.0-beta.39, Heavy Swarm, INT8 off | 2026-12-28 04:31 | 336.4 |
| botdevhq/mlx-serve fork, botdev.12 | 2026-12-28 03:14 | 326.8 |
| SiOQ, gilby/TensorFold at cc9ffec7, unreleased | 2026-12-27 14:21 | 331.5 |
| mlx-serve 26.12.6 | 2026-12-28 02:07 | 322.4 |
| TensorFold 1.5.0 | 2026-12-29 00:03 | 360.2 |
| oMLX 0.8.9, first run | 2026-12-27 15:38 | 317.4 |
| oMLX 0.8.9, second run | 2026-12-29 01:14 | 326.8 |
| TensorFold 1.4.10 | 2026-12-27 13:06 | 352.0 |

| Engine | Weights |
|---|---|
| Ciru, oMLX, TensorFold | [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) at `1589ebaa` |
| SiOQ | [unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax](https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax) at `6a16f767` |
| mlx-serve, botdev.12 | [ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless](https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless) at `460273ee` |

All three hold the same values as DeepSeek's release, by my check in finding 82, so there is no KL to show.

## Run it yourself

> **WARNING. SiOQ `cc9ffec7` IS AN UNRELEASED BRANCH AND botdev.12 IS A FORK.** Either may change or vanish. The stable choices are TensorFold and mlx-serve.

ELI5: Start one engine with room for four agents, then point RealMark at it. The steps to install each engine and fetch its weights are in [finding 91](../91_dsv41_1214_cold_and_warm/README.md) and [finding 82](../82_dsv41_1214_four_engines/README.md). TensorFold 1.5.0 is on [its release page](https://github.com/ashhart/TensorFold/releases/tag/v1.5.0).

**mlx-serve 26.12.6**

```bash
MLX_SERVE_DSV41_HEAD8=0 mlx-serve-26.12.6/mlx-serve-macos-arm64/mlx-serve --model dsv41-1214-ddalcu --serve --host 127.0.0.1 --port 8000 --ctx-size 524288 --max-concurrent 4 --no-decode-attn-quant
```

**botdevhq fork, botdev.12**

```bash
MLX_SERVE_DSV41_HEAD8=0 ./zig-out/bin/mlx-serve --model dsv41-1214-ddalcu --serve --host 127.0.0.1 --port 8000 --ctx-size 524288 --max-concurrent 4 --no-decode-attn-quant --kv-quant off --prefill-chunk 8192 --dspark
```

**TensorFold 1.5.0**

```bash
TF_EXPERIMENTAL=deepseek TF_DSV41_ENGRAM_DIR="$PWD/dsv41-1214-engram" tensorfold-1.5.0/bin/tensorfold-dsv41 serve dsv41-1214 --name dsv41-1214 --host 127.0.0.1 --port 8000 --context 131072 --parallel 4 --no-update-check
```

**SiOQ, unreleased.** Use the start command in [finding 90](../90_dsv41_1214_sioq_098/README.md) with `--parallel 4 --context 131072`, built at `cc9ffec7c0fbe941608ceaf9e495e353439f608c`.

**oMLX 0.8.9.** In the model's settings, MTP on, A8 prefill off, fp16 activations off and the DeepSeek lookup tables on the SSD.

```bash
omlx serve --model-dir models --host 127.0.0.1 --port 8000 --max-concurrent-requests 4 --headless --no-hf-cache
```

**Ciru RCS beta.39.** Quit it fully, open it with INT8 off, then load DeepSeek-V4.1-Flash-1214 on the Heavy Swarm preset. It listens on port 18753 and calls its model `main`.

```bash
open --env RCS_PREFILL_INT8=0 --env RCS_IDX_INT8=0 "/Applications/Ciru RCS.app"
```

**Then run RealMark.** It needs Python 3.10 or newer.

```bash
git clone https://github.com/kindlingai/realmark
```

```bash
git -C realmark checkout 3f1912d109f7c9a889d5f04d568d5a95e3d3bd43
```

```bash
python3 realmark/ripal.py --base-url http://127.0.0.1:8000/v1 --model dsv41-1214 --extra-body '{"temperature": 1.0, "top_p": 1.0, "chat_template_kwargs": {"enable_thinking": false}}' --context-window 131072 --timeout 300 --lanes 1 2 4 --repeats 5 --output result.json --summary-output summary.json
```

- mlx-serve, the fork and oMLX also got `"enable_thinking": false` at the top level. TensorFold and SiOQ also got `"presence_penalty": 0, "frequency_penalty": 0`.
- For Ciru, mlx-serve and the fork I set `--context-window 524288`. Ciru has no token counter for RealMark to ask, and its guess stopped the test at 131,072. The prompts are the same.
- Expect 60 to 90 minutes an engine.

## Check it yourself

- [score.py](score.py) rebuilds both sets of scores from [repeats.csv](repeats.csv). Run `python3 score.py`.
- [repeats.csv](repeats.csv) has all 120 repeats, with `kept` 0 for the ones I left out.
- [levels.csv](levels.csv) has RealMark's own scores, ranges, tokens and speeds for each run and level.
- [first_loads.csv](first_loads.csv) has the 40 history loads with one agent.
- These files have their own columns, so `tools/summarize.py` does not read them.

## What I did not verify

- Whether a lead this size holds with 8 agents or more, or on real coding work.
- Whether wrong text comes from the model or an engine. RealMark's text match ran from 82% to 93%, and wrong text still counts toward the score.
- A second run on any engine but oMLX.
- Text that is new to the lookup table for every history.
- Why the middle four changed places.

## Credit

[RealMark](https://github.com/kindlingai/realmark) is by Kindling AI, who also make an engine, Tessera. Tessera is not in this test. Ciru RCS is by [Ciru](https://rcs.ciru.ai) ([@ciruai](https://x.com/ciruai) on X). mlx-serve is by [@ddalcu](https://github.com/ddalcu), and the fork is by [botdevhq](https://github.com/botdevhq). TensorFold is by [@ashxhart](https://x.com/ashxhart). SiOQ is by [@unigilby](https://x.com/unigilby). oMLX is by [@jundotkim](https://x.com/jundotkim). DeepSeek V4.1 Flash is by DeepSeek. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
