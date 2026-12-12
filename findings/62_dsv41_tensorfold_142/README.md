# Finding 62. TensorFold 1.4.2 writes level with 1.3.4 on DeepSeek V4.1 Flash, the maker's own files

By Local LLM L-Plate. Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: The summary page still showed DeepSeek V4.1 Flash on TensorFold 1.3.4, timed on 23 Nov 2026 with the Mac's fans left alone. TensorFold 1.4.2 came out on 10 Dec 2026. I ran both releases on the same day, on the same prompts, with the fans at maximum. Nothing changed that I can call. The line on the summary page moves to 1.4.2.

**TensorFold 1.4.2 wrote DeepSeek V4.1 Flash 1017, the maker's own files, at 108.6 tok/s on greedy code and 73.4 tok/s on mixed text with its own sampler. Against 1.3.4 on the same day the middle pair ratios run 1.00 to 1.05 over six tests and 120 pairs, which I read as level. Reading a 4K prompt is level at about 1,170 tok/s. 250 of 250 short greedy answers match 1.3.4. No throttling in four starts. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, 12 Dec 2026.**

## Both releases, the same day

ELI5: A pair is one prompt on one 1.4.2 start against the same prompt on one 1.3.4 start. Two starts a release give 20 pairs a test. The two spread columns show how far two starts of the same release differ, the yardstick for a change.

| Test | 1.4.2 | 1.3.4 | Faster pairs | Middle ratio | Equal-length pairs, middle | Spread within 1.4.2 | Spread within 1.3.4 |
|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 72.0 | 71.8 | 12 of 20 | 1.01 | - | 1.06 | 1.01 |
| Sampler, new code, 4K, 512 | 94.5 | 87.7 | 11 of 20 | 1.05 | - | 0.92 | 0.95 |
| Greedy code, 1K, 512 | 100.6 | 101.9 | 9 of 20 | 1.00 | - | 1.07 | 1.01 |
| Greedy code, 4K, 512 | 102.0 | 94.9 | 15 of 20 | 1.04 | - | 1.03 | 0.97 |
| Greedy code, 1K, 2,048 | 102.8 | 103.2 | 11 of 20 | 1.01 | 4 pairs, 0.95 | 1.00 | 0.98 |
| Greedy code, 4K, 2,048 | 108.9 | 102.3 | 17 of 20 | 1.03 | 12 pairs, 1.02 | 0.99 | 1.01 |

Reading the prompt, tok/s, the same requests.

| Prompt | 1.4.2 | 1.3.4 | Faster pairs | Middle ratio |
|---|---|---|---|---|
| Mixed, 4K | 1,169.6 | 1,172.2 | 1 of 20 | 1.00 |
| New code, 4K, sampler | 1,170.1 | 1,173.0 | 0 of 20 | 1.00 |
| Code, 1K | 745.3 | 744.3 | 16 of 20 | 1.00 |
| Code, 4K | 1,169.3 | 1,172.1 | 0 of 20 | 1.00 |

- **1.4.2 and 1.3.4** are the middle of 10 timed runs, a release's two starts pooled, in tok/s by my client's clock.
- **Middle ratio** is the middle of the 20 pair ratios, 1.4.2 over 1.3.4. **Spread within** is the middle ratio of a release's second start over its first, the same prompts.
- **The line I set before the runs.** A test counts as slower if its middle pair ratio is under 0.95 and at most 5 of 20 pairs are faster. No test came near it. The lowest middle ratio is 1.00.
- **Level, not faster.** The two highest ratios are 1.05 and 1.04. On the first of them, two starts of 1.4.2 differ by 0.92 and two starts of 1.3.4 by 0.95. A gap of 5% sits inside what one release does from start to start.
- **Greedy code at 4K.** 1.4.2 was faster in 15 of 20 and 17 of 20 pairs, middle ratios 1.04 and 1.03. That leans to 1.4.2. Two starts a release is too few for me to call it.
- **Reading.** A 4K prompt read about 3 tok/s slower on 1.4.2, 0.2%, in nearly every pair. It reached its first token in about 3.5 s on both releases. I call that level.
- **Equal-length pairs.** Long greedy replies changed length from start to start on both releases. That column keeps only pairs where both replies wrote the same number of tokens. All 4 and all 12 of them are pairs where both replies hit the 2,048 cap.

## Quality

ELI5: Speed says nothing about whether a compressed pack still answers like the original. Where a pack's author publishes a KL divergence, I show it beside the speed. Lower is closer to the original model.

| Build | Author's KL | Source |
|---|---|---|
| DeepSeek V4.1 Flash 1017, maker's files | original weights | [the model's page](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017), read 12 Dec 2026 |

- These are DeepSeek's own files, not a compressed pack, so there is no KL to give. The summary page says "original weights" on this line.
- A release of the engine does not change the weights. What I can check is whether the answers changed, below.

## Did the text change

ELI5: The harness's identity test, 250 short greedy replies on the first start of each release, compared text for text.

- **250 of 250 the same** as 1.3.4 on the same day. Run `032c39bf17f1` against `04c55e285469`.
- **Long greedy replies differ in length between starts of one release.** With replies up to 2,048 tokens, two starts of the same release wrote the same number of tokens only where both replies hit the 2,048 cap. No reply that ended on its own matched in length across two starts, on either release, at 1K or at 4K. I keep timings and lengths, not the text of timed replies, so I did not see where they part.

## Memory

ELI5: I watched the Mac's memory once a second through the whole job. The engine holds most of the model in memory and reads the rest from disk as it runs, so the page shows the size of the weights as the peak.

| Start | Idle before, GiB | Highest used, GiB | Peak, GiB |
|---|---|---|---|
| 1.4.2, first, `032c39bf17f1` | 42.0 | 338.7 | 296.7 |
| 1.3.4, first, `04c55e285469` | 38.5 | 338.6 | 300.1 |
| 1.3.4, second, `4e7bc795fa4d` | 38.6 | 338.8 | 300.2 |
| 1.4.2, second, `8c19d2dc7672` | 38.6 | 339.1 | 300.5 |

- **Method.** Peak is the highest used memory from the server's start to the end of the 4K mixed block, less the middle used memory over the 15 s before the start. Used memory is app plus wired plus compressed. For the last start, 339.1 − 38.6 = 300.5 GiB.
- **Both releases hold the same.** 300.1 and 300.2 GiB on 1.3.4, 296.7 and 300.5 GiB on 1.4.2. The first start's lower figure comes from a higher idle reading, 42.0 GiB, not a lower peak.
- **The engine's log** says "284.2 GiB kept wired between requests, inside 70% of 512 GiB of RAM" on 1.4.2.
- **The summary page shows 475.3 GiB,** the size of the weights on disk, as in [finding 51](../51_peak_memory). The engine reads weights from disk as it runs, and macOS counts those pages as cached files, which the measure leaves out. It needs the 512 GB Mac either way.

## The summary page

ELI5: The DeepSeek maker's-files line moves from 1.3.4 on stock fans to 1.4.2 on max fans. It shows the latest 1.4.2 start, as every refresh here does.

| Column | 1.4.2, 12 Dec, max fans | Before, 1.3.4, stock fans |
|---|---|---|
| Max, greedy code, 4K, replies up to 2,048 | 108.6 | 105.7 |
| Median, own sampler, mixed, 4K | 73.4 | 69.9 |
| Code, own sampler, new code, 4K | 88.3 | 90.9 |

Figures are tok/s. The "before" lines ran on 23 and 25 Nov 2026 with the fans left to macOS.

- **One start against one start.** This table is not the release comparison. The pairs above are.
- **The code column goes down, 90.9 to 88.3.** That is the latest start, run `8c19d2dc7672`. The first 1.4.2 start of the day wrote 96.9 on the same test, and the two 1.3.4 starts wrote 88.8 and 86.3. The test swings from start to start more than the releases differ.
- **Not rerun.** The counting toy on this build stays on its 1.3.4 line of 23 Nov 2026.
- **The prefill column changes prompt size, not speed.** It now shows 1.4.2 at a 4K code prompt, 1,169.9 tok/s. Before, it showed 1.3.4 at a 64K code prompt, 1,514.3 tok/s, from 25 Nov 2026. The page shows the reading speed of the release on the decode line, and I ran 1.4.2 at 1K and 4K only. At 4K the two releases read level, in the table above.
- **Fans.** I did not run 1.3.4 on stock fans today, so this finding does not measure what the fans add.

## The setup

ELI5: The same files, serve line and harness as [finding 27](../27_tensorfold_134_refresh), with TensorFold's DeepSeek server built from source at each release tag.

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.4.2, published on GitHub 10 Dec 2026 06:59 SGT, not a pre-release, tag `v1.4.2` at commit `4781e283`. DeepSeek runs on TensorFold's own DeepSeek server, built here from source with Zig 0.17.0 on 12 Dec 2026, `zig build dsv41-metal-serve -Dcpu=apple_m1`, in 141 s. `--version` prints `tensorfold-native 1.4.2`. The binary's SHA-256 starts `8cbb3c5a9cc813aa`.
- **The older program** is the 1.3.4 source build of finding 27, tag `v1.3.4` at commit `12ebd414`, SHA-256 starting `fbdd1b9bb21c85d0`, unchanged since 23 Nov 2026.
- **Serve line,** both releases. `tensorfold-dsv41 serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 131072 --parallel 1 --no-update-check`. Drafts at defaults. The 1.4.2 log says "drafts: DSpark + copies".
- **Opt-in switches of 1.4.2** were not set. This is release against release at the summary's settings.
- **Build.** [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017), the maker's own files, 475.3 GiB, with the Engram rows this Mac made for it under TensorFold 1.2.8, 189 GiB. Both releases checked those rows against their own tables at load and used them.
- **Thinking** off.
- **Fans** held at maximum from the first start to the last. A sensor log read no throttling in any of the four starts.
- **Network** closed to the server. It listened on 127.0.0.1 only.
- **Requests.** One user, streamed. Greedy, temperature 0, for code. The model's own sampler, temperature 1.0 and top_p 1.0, for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Order.** 1.4.2, 1.3.4, 1.3.4, 1.4.2, a fresh server each start. No copy, download or build of mine ran beside the job.
- **Times.** 12 Dec 2026, 11:46 to 12:33 SGT.

| Run | Release | Start, SGT |
|---|---|---|
| `032c39bf17f1` | 1.4.2 | 11:46 |
| `04c55e285469` | 1.3.4 | 12:01 |
| `4e7bc795fa4d` | 1.3.4 | 12:15 |
| `8c19d2dc7672` | 1.4.2 | 12:26 |

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same prompt on both releases.

## Check it yourself

- `rows.csv` holds every request of the 4 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/62_dsv41_tensorfold_142` prints the median and range of each run.

## What I did not verify

- What the fans add on this build. Both releases ran on max fans only.
- Whether the lean to 1.4.2 on greedy code at 4K repeats over more starts.
- The engine author's own 16 prompts of finding 27. I did not rerun them.
- Prompts over 4K on 1.4.2. The 32K and 64K reading speeds of 1.3.4 were not rerun.
- The counting toy, and more than one user at a time.
- Whether any reply is a good answer. I read none of them for quality.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). DeepSeek V4.1 Flash is by DeepSeek. If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
