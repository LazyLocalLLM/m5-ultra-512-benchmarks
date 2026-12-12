# Finding 62. TensorFold 1.4.2 writes level with 1.3.4 on DeepSeek V4.1 Flash, the maker's own files

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: The summary page still showed DeepSeek V4.1 Flash on TensorFold 1.3.4, timed on 23 Nov 2026 with the Mac's fans left alone. TensorFold 1.4.2 came out on 10 Dec 2026. I ran both releases on the same day, on the same prompts, with the fans at maximum. Nothing changed that I can call. The line on the summary page moves to 1.4.2.

**TensorFold 1.4.2 wrote DeepSeek V4.1 Flash 1017, the maker's own files, at 108.6 tok/s on greedy code and 73.4 tok/s on mixed text with its own sampler. Against 1.3.4 on the same day the middle pair ratios run 1.00 to 1.05 over six tests and 120 pairs, which I read as level. Reading a 4K prompt is level at about 1,170 tok/s, and a 64K prompt reads at 1,541.0 tok/s on 1.4.2. 250 of 250 short greedy answers match 1.3.4. No throttling in five starts. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell, 12 Dec 2026.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.4.2 (non-greedy, code) | TensorFold 1.4.2 (non-greedy, mixed text) | TensorFold 1.3.4 (greedy, code) | TensorFold 1.3.4 (non-greedy, code) | TensorFold 1.3.4 (non-greedy, mixed text) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,169.3 tok/s<br>Decode: 102.0 tok/s | Prefill: 1,170.1 tok/s<br>Decode: 94.5 tok/s | Prefill: 1,169.6 tok/s<br>Decode: 72.0 tok/s | Prefill: 1,172.1 tok/s<br>Decode: 94.9 tok/s | Prefill: 1,173.0 tok/s<br>Decode: 87.7 tok/s | Prefill: 1,172.2 tok/s<br>Decode: 71.8 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 745.3 tok/s<br>Decode: 100.6 tok/s | not run | not run | Prefill: 744.3 tok/s<br>Decode: 101.9 tok/s | not run | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | TensorFold 1.4.2 (greedy, code) | TensorFold 1.3.4 (greedy, code) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 1,171.6 tok/s<br>Decode: 108.9 tok/s | Prefill: 1,173.6 tok/s<br>Decode: 102.3 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 746.6 tok/s<br>Decode: 102.8 tok/s | Prefill: 744.6 tok/s<br>Decode: 103.2 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. `n` is the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- No cell is bold, because neither setup led the other by 1.05 times in 15 of 20 pairs.

## Both releases, the same day

ELI5: A pair is one prompt on one 1.4.2 start against the same prompt on one 1.3.4 start. Two starts a release give 20 pairs a test. The two spread columns show how far two starts of the same release differ, the yardstick for a change.

| Test | Decode, 1.4.2 | Decode, 1.3.4 | Decode, faster pairs | Decode, middle ratio | Equal-length pairs, middle | Spread within 1.4.2 | Spread within 1.3.4 | Prefill, 1.4.2 | Prefill, 1.3.4 | Prefill, middle pair ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 72.0 | 71.8 | 12 of 20 | 1.01 | - | 1.06 | 1.01 | 1,169.6 | 1,172.2 | 1.00 |
| Sampler, new code, 4K, 512 | 94.5 | 87.7 | 11 of 20 | 1.05 | - | 0.92 | 0.95 | 1,170.1 | 1,173.0 | 1.00 |
| Greedy code, 1K, 512 | 100.6 | 101.9 | 9 of 20 | 1.00 | - | 1.07 | 1.01 | 745.3 | 744.3 | 1.00 |
| Greedy code, 4K, 512 | 102.0 | 94.9 | 15 of 20 | 1.04 | - | 1.03 | 0.97 | 1,169.3 | 1,172.1 | 1.00 |
| Greedy code, 1K, 2,048 | 102.8 | 103.2 | 11 of 20 | 1.01 | 4 pairs, 0.95 | 1.00 | 0.98 | 746.6 | 744.6 | 1.00 |
| Greedy code, 4K, 2,048 | 108.9 | 102.3 | 17 of 20 | 1.03 | 12 pairs, 1.02 | 0.99 | 1.01 | 1,171.6 | 1,173.6 | 1.00 |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.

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

## Long prompts on 1.4.2

ELI5: The first four starts read 1K and 4K prompts only. One more 1.4.2 start read 32K and 64K prompts of new code, so the summary page keeps a long-prompt reading speed for this build.

| Prompt, new code | Reading tok/s, 1.4.2, 12 Dec, max fans | First token, s | Writing tok/s | Reading tok/s, 1.3.4, 25 Nov, stock fans |
|---|---|---|---|---|
| 32K | 1,524.9 | 20.8 | 93.7 | 1,511.4 |
| 64K | 1,541.0 | 40.1 | 90.6 | 1,514.3 |

- **1.4.2** is run `6e96ce7ba440`, the model's own sampler, replies up to 2,048 tokens, the middle of 5 cold runs a cell. Reading ranged 1,514.1 to 1,533.6 tok/s at 32K and 1,538.7 to 1,544.2 at 64K.
- **1.3.4** is run `35a1123068ce` of [finding 40](../40_code_column), the same test, 17 days earlier, with the fans left to macOS.
- **Not a release comparison.** The two columns differ by day and by fans. 1.4.2 reads 0.9% and 1.8% faster here, and I do not call that a change. 1,541.0 / 1,514.3 = 1.018.
- **The same start also wrote new code at 4K,** 92.8 tok/s, range 85.9 to 103.2. That is the third 1.4.2 start of the day on that test, after 96.9 and 88.3.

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
- **Long greedy replies differ in length between starts of one release.** With replies up to 2,048 tokens, two starts of the same release wrote the same number of tokens only where both replies hit the 2,048 cap. No reply that ended on its own matched in length across two starts, on either release, at 1K or at 4K. That is expected and says nothing about either release. My harness puts a random session line ahead of every timed prompt, so two starts never get the same input. The 250 identity prompts above are fixed, which is why they can be compared text for text.

## Memory

ELI5: I watched the Mac's memory once a second through the whole job. The engine holds most of the model in memory and reads the rest from disk as it runs, so the page shows the size of the weights as the peak.

| Start | Idle before, GiB | Highest used, GiB | Peak, GiB |
|---|---|---|---|
| 1.4.2, first, `032c39bf17f1` | 42.0 | 338.7 | 296.7 |
| 1.3.4, first, `04c55e285469` | 38.5 | 338.6 | 300.1 |
| 1.3.4, second, `4e7bc795fa4d` | 38.6 | 338.8 | 300.2 |
| 1.4.2, second, `8c19d2dc7672` | 38.6 | 339.1 | 300.5 |
| 1.4.2, long prompts, `6e96ce7ba440` | 38.8 | 342.2 | 303.4 |

- **Method.** Peak is the highest used memory from the server's start to the end of the 4K mixed block, less the middle used memory over the 15 s before the start. Used memory is app plus wired plus compressed. For the second 1.4.2 start, 339.1 − 38.6 = 300.5 GiB. The long-prompt row runs to the end of its 64K block instead, so it is 2.9 GiB higher.
- **Both releases hold the same.** 300.1 and 300.2 GiB on 1.3.4, 296.7 and 300.5 GiB on 1.4.2. The first start's lower figure comes from a higher idle reading, 42.0 GiB, not a lower peak.
- **The engine's log** says "284.2 GiB kept wired between requests, inside 70% of 512 GiB of RAM" on 1.4.2.
- **The summary page shows 475.3 GiB,** the size of the weights on disk, as in [finding 51](../51_peak_memory). The engine reads weights from disk as it runs, and macOS counts those pages as cached files, which the measure leaves out. It needs the 512 GB Mac either way.

## The summary page

ELI5: The DeepSeek maker's-files line moves from 1.3.4 on stock fans to 1.4.2 on max fans. Each column shows the latest 1.4.2 start that ran its test, as every refresh here does.

| Column | 1.4.2, 12 Dec, max fans | Before, 1.3.4, stock fans |
|---|---|---|
| Max, greedy code, 4K, replies up to 2,048 | 108.6 | 105.7 |
| Median, own sampler, mixed, 4K | 73.4 | 69.9 |
| Code, own sampler, new code, 4K | 92.8 | 90.9 |
| Prefill, cold prompt | 1,541.0 at 64K | 1,514.3 at 64K |

Figures are tok/s. The "before" lines ran on 23 and 25 Nov 2026 with the fans left to macOS. Max and median are run `8c19d2dc7672`. Code and prefill are run `6e96ce7ba440`, the latest start that ran those tests.

- **One start against one start.** This table is not the release comparison. The pairs above are.
- **The code column swings from start to start.** Three 1.4.2 starts today wrote 96.9, 88.3 and 92.8 tok/s on that test, and the two 1.3.4 starts wrote 88.8 and 86.3. The page shows the latest, 92.8. For about 13 minutes on 12 Dec 2026 the page showed 88.3, before the long-prompt start ran.
- **Not rerun.** The counting toy on this build stays on its 1.3.4 line of 23 Nov 2026.
- **The prefill column** shows 1.4.2 at a 64K code prompt, 1,541.0 tok/s, from the long-prompt start above. At 4K the two releases read level, in the pair table.
- **Fans.** I did not run 1.3.4 on stock fans today, so this finding does not measure what the fans add.

## The setup

ELI5: The same files, serve line and harness as [finding 27](../27_tensorfold_134_refresh), with TensorFold's DeepSeek server built from source at each release tag.

- **Engine.** [TensorFold](https://github.com/ashhart/TensorFold) 1.4.2, published on GitHub 10 Dec 2026 06:59 SGT, not a pre-release, tag `v1.4.2` at commit `4781e283`. DeepSeek runs on TensorFold's own DeepSeek server, built here from source with Zig 0.17.0 on 12 Dec 2026, `zig build dsv41-metal-serve -Dcpu=apple_m1`, in 141 s. `--version` prints `tensorfold-native 1.4.2`. The binary's SHA-256 starts `8cbb3c5a9cc813aa`.
- **The older program** is the 1.3.4 source build of finding 27, tag `v1.3.4` at commit `12ebd414`, SHA-256 starting `fbdd1b9bb21c85d0`, unchanged since 23 Nov 2026.
- **Serve line,** both releases. `tensorfold-dsv41 serve MODEL --name NAME --host 127.0.0.1 --port PORT --context 131072 --parallel 1 --no-update-check`. Drafts at defaults. The 1.4.2 log says "drafts: DSpark + copies".
- **Opt-in switches of 1.4.2** were not set. This is release against release at the summary's settings.
- **Build.** [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017), the maker's own files, 475.3 GiB, with the Engram rows this Mac made for it under TensorFold 1.2.8, 189 GiB. Both releases checked those rows against their own tables at load and used them.
- **Thinking** off.
- **Fans** held at maximum from the first start to the last. A sensor log read no throttling in any of the five starts.
- **Network** closed to the server. It listened on 127.0.0.1 only.
- **Requests.** One user, streamed. Greedy, temperature 0, for code. The model's own sampler, temperature 1.0 and top_p 1.0, for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Order.** 1.4.2, 1.3.4, 1.3.4, 1.4.2, a fresh server each start. No copy, download or build of mine ran beside the job.
- **Times.** 12 Dec 2026, 11:46 to 12:33 SGT for the four paired starts. The long-prompt start ran from 12:45 to 12:55 SGT.

| Run | Release | Start, SGT |
|---|---|---|
| `032c39bf17f1` | 1.4.2 | 11:46 |
| `04c55e285469` | 1.3.4 | 12:01 |
| `4e7bc795fa4d` | 1.3.4 | 12:15 |
| `8c19d2dc7672` | 1.4.2 | 12:26 |
| `6e96ce7ba440` | 1.4.2, long prompts | 12:45 |

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same prompt on both releases.

## Check it yourself

- `rows.csv` holds every request of the 5 runs, warm-ups marked. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/62_dsv41_tensorfold_142` prints the median and range of each run.

## What I did not verify

- What the fans add on this build. Both releases ran on max fans only.
- Whether the lean to 1.4.2 on greedy code at 4K repeats over more starts.
- The engine author's own 16 prompts of finding 27. I did not rerun them.
- 1.3.4 at 32K and 64K prompts on the same day. Its long-prompt figures are 17 days older and on stock fans.
- Prompts over 64K.
- The counting toy, and more than one user at a time.
- Whether any reply is a good answer. I read none of them for quality.

## Credit

TensorFold is by [@ashxhart](https://x.com/ashxhart). DeepSeek V4.1 Flash is by DeepSeek. If I have set it up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
