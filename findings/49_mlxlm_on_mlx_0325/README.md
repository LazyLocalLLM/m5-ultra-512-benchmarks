# Finding 49. mlx-lm on MLX 0.32.5 against MLX 0.32.4, same writing speed, prompt read about 16% faster, 60 of 250 short answers differ

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: `mlx-lm` is Apple's reference server and the baseline of this repo. It runs on a library called MLX. MLX 0.32.5 came out on 25 Nov 2026 and my baseline was still on 0.32.4. I built a second copy of the same `mlx-lm` with only MLX changed, and ran both on one afternoon. Same build, same prompts, same settings. It wrote at the same speed. It read the prompt faster. Some answers changed wording. On 4 Dec 2026 the baseline moved to MLX 0.32.5.

**`mlx-lm` 0.32.2 on MLX 0.32.5 wrote Qwen3.8 27B 4-bit at the same speed as on MLX 0.32.4, middle pair ratio 1.00 on all six tests. It read the prompt 15 to 18% faster, 116 of 120 pairs, so the first token came 13 to 15% sooner. 190 of 250 short greedy answers are the same text and 60 differ. The two environments differ in `mlx` and `mlx-metal` alone. A second run with the macOS 26 wheels of 0.32.5 read the prompt like the macOS 27 wheels and gave the same 250 answers, so the change is the MLX version and not the wheel build. Run in the order 0.32.5, 0.32.4, 0.32.4, 0.32.5 on 30 Nov 2026, a fresh server each start. Mac Studio M5 Ultra 512 GB, one user, 5 timed runs a cell.**

## Writing speed

ELI5: A pair is one prompt on one MLX 0.32.5 start against the same prompt on one MLX 0.32.4 start. Two starts a version give 20 pairs a test. The two spread columns show how far two starts of the same version differ, the yardstick for a change.

| Test | MLX 0.32.5 | MLX 0.32.4 | Faster pairs | Middle ratio | Spread within 0.32.5 | Spread within 0.32.4 |
|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 43.3 | 43.2 | 14 of 20 | 1.00 | 1.01 | 1.01 |
| Sampler, new code, 4K, 512 | 43.4 | 43.4 | 10 of 20 | 1.00 | 1.01 | 1.00 |
| Greedy code, 1K, 512 | 44.8 | 44.7 | 13 of 20 | 1.00 | 1.01 | 1.01 |
| Greedy code, 4K, 512 | 44.2 | 44.1 | 12 of 20 | 1.00 | 1.01 | 1.01 |
| Greedy code, 1K, 2,048 | 44.7 | 45.0 | 8 of 20 | 1.00 | 1.01 | 1.00 |
| Greedy code, 4K, 2,048 | 44.0 | 44.1 | 10 of 20 | 1.00 | 1.01 | 1.00 |

- **MLX 0.32.5 and MLX 0.32.4** are the middle of 10 timed runs, a version's two starts pooled, in tok/s by my client's clock.
- **Middle ratio** is the middle of the 20 pair ratios, 0.32.5 over 0.32.4. **Spread within** is the middle ratio of a version's second start over its first, the same prompts.
- **Level.** Every middle ratio is 1.00, and 67 of 120 pairs were faster. A version's second start wrote up to about 1% faster than its first, which is larger than the gap between versions.

## Reading the prompt

ELI5: Reading speed is the prompt's tokens over the wait for the first token. A faster read means a shorter wait before the answer starts.

| Test | Reading, 0.32.5 | Reading, 0.32.4 | Faster pairs | Middle ratio | Spread within 0.32.5 | Spread within 0.32.4 | First token, 0.32.5 | First token, 0.32.4 | Sooner pairs | Middle ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 2,108.9 | 1,816.9 | 20 of 20 | 1.16 | 1.01 | 1.01 | 2.03 | 2.36 | 20 of 20 | 0.86 |
| Sampler, new code, 4K, 512 | 2,070.3 | 1,799.9 | 20 of 20 | 1.16 | 1.02 | 1.01 | 2.19 | 2.47 | 20 of 20 | 0.87 |
| Greedy code, 1K, 512 | 1,880.8 | 1,544.4 | 20 of 20 | 1.18 | 0.98 | 1.03 | 0.54 | 0.61 | 20 of 20 | 0.85 |
| Greedy code, 4K, 512 | 2,139.5 | 1,829.7 | 20 of 20 | 1.17 | 1.02 | 1.01 | 2.10 | 2.45 | 20 of 20 | 0.86 |
| Greedy code, 1K, 2,048 | 1,863.0 | 1,535.8 | 18 of 20 | 1.15 | 1.08 | 1.00 | 0.52 | 0.63 | 18 of 20 | 0.87 |
| Greedy code, 4K, 2,048 | 2,124.6 | 1,822.2 | 18 of 20 | 1.17 | 1.04 | 1.00 | 2.18 | 2.45 | 18 of 20 | 0.86 |

- **Reading** is in tok/s and **first token** in seconds, each the middle of 10 timed runs by my client's clock.
- **15 to 18% faster to read.** The middle of 20 pair ratios a test, 0.32.5 over 0.32.4, reads 1.16, 1.16, 1.18, 1.17, 1.15 and 1.17. 116 of 120 pairs were faster. On mixed text at 4K the two middle pairs read 1.159 and 1.161, so the middle is 1.16.
- **13 to 15% sooner to the first token.** The same pairs on the wait itself read 0.86, 0.87, 0.85, 0.86, 0.87 and 0.86.
- **The four slower pairs** all come from two requests of the first 0.32.5 start at 2,048 tokens, one at 1K and one at 4K. That start's waits there were 0.70 s and 2.28 s against 0.53 s and 1.63 s on the second start.
- **Like for like.** No request reported a cached token, 0 on all 120 timed rows. The prompt on one run number is within 8 tokens across the four starts. Each request opens with its own random session line of 32 characters, and the text after it is the same.
- **Larger than the yardstick.** Two starts of one version differ by 0.98 to 1.08 on reading. The gap between versions is 1.15 to 1.18 on every test.

## Did the text change

ELI5: The harness's identity test asks 50 short questions five times each at temperature 0, 250 answers of 64 tokens. Greedy answers on the same prompt should not change unless the arithmetic underneath does.

- **190 of 250 the same, 60 differ,** MLX 0.32.5 against MLX 0.32.4 on the first start of each, the prompts equal token for token on all 250.
- **12 questions of 50.** Each question gave one answer on all five repeats within a version. 38 questions gave the same answer on both versions and 12 gave a different one.
- **Where they part.** The first differing piece is between the 7th and the 49th of 64. Half of the answers part by the 19th piece. All 60 pairs wrote the same number of tokens.
- **MLX 0.32.4 is steady.** This afternoon's 0.32.4 answers match my `mlx-lm` 0.32.2 run of 13 Nov 2026 on the same build, 250 of 250. The 0.32.5 answers match that run 190 of 250. I did not record which MLX the 13 Nov environment held.
- **Not judged.** I read the differing answers for where they part, not for which is better. One reads "illustrating how to handle" where the other reads "demonstrating how to handle".
- **MLX 0.32.5 is steady too.** A second 0.32.5 environment, on the macOS 26 wheels, gave the same 250 answers as the first, 250 of 250.

## Is it the MLX version or the wheel build

ELI5: The first run changed two things at once, the MLX version and the macOS the library was built for. A second run the same afternoon added the missing case, MLX 0.32.5 from its macOS 26 wheels. It read the prompt like the macOS 27 wheels did. So the change is the MLX version.

Reading speed in tok/s, the middle of 10 timed runs, two starts an environment pooled. A ratio is the middle of 20 pair ratios with the count of faster pairs.

| Test | 0.32.5, macOS 26 wheels | 0.32.5, macOS 27 wheels | 0.32.4, macOS 26 wheels | 26 wheels over 27 wheels | 0.32.5 on 26 wheels over 0.32.4 | 0.32.5 on 27 wheels over 0.32.4 |
|---|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 2,077.1 | 2,109.7 | 1,808.6 | 0.99, 5 of 20 | 1.15, 20 of 20 | 1.16, 20 of 20 |
| Sampler, new code, 4K, 512 | 2,131.9 | 2,120.6 | 1,829.4 | 1.00, 10 of 20 | 1.16, 20 of 20 | 1.16, 20 of 20 |
| Greedy code, 1K, 512 | 1,860.8 | 1,845.6 | 1,584.1 | 1.02, 14 of 20 | 1.17, 20 of 20 | 1.15, 19 of 20 |
| Greedy code, 4K, 512 | 2,128.4 | 2,152.4 | 1,840.7 | 0.99, 2 of 20 | 1.16, 20 of 20 | 1.17, 20 of 20 |

- **Same MLX, either wheel, same reading speed.** MLX 0.32.5 on macOS 26 wheels over macOS 27 wheels reads 0.99, 1.00, 1.02 and 0.99.
- **Same wheel build, newer MLX, faster.** Both on macOS 26 wheels, MLX 0.32.5 over 0.32.4 reads 1.15, 1.16, 1.17 and 1.16, 80 of 80 pairs faster.
- **The first run repeats.** MLX 0.32.5 on macOS 27 wheels over 0.32.4 reads 1.16, 1.16, 1.15 and 1.17, 79 of 80 pairs, against 1.16, 1.16, 1.18 and 1.17 two hours earlier.
- **The text follows the version too.** The 250 identity answers on the macOS 26 wheels of 0.32.5 match the macOS 27 wheels of 0.32.5, 250 of 250. They match MLX 0.32.4 on 190 of 250, the same count as before.
- **Writing stayed level.** Every middle ratio among the three is 1.00 or 0.99. The macOS 26 wheels of 0.32.5 wrote under 1% slower than the other two on most pairs, 43.2 against 43.4 and 43.4 tok/s on mixed text. That is inside the 1% two starts of one environment differed by in the first run.
- **Six starts,** in the order 26 wheels, 27 wheels, 0.32.4, 0.32.4, 27 wheels, 26 wheels, 15:59 to 16:39 SGT on 30 Nov 2026. Four tests a start with 512-token replies. No 2,048-token replies, since the question was prompt reading.

## What may explain it

ELI5: The release notes name several changes to the Metal code that multiplies quantized weights. I list them and I do not claim which one did it.

- **Not the wheel build.** PyPI holds MLX 0.32.4 wheels for macOS 14, 15 and 26. MLX 0.32.5 adds macOS 27 wheels, and pip took those on this Mac. The macOS 26 wheels of 0.32.5 gave the same reading speed and the same text, as the section above shows. All three environments run Python 3.12.16.
- **The release notes** for [MLX v0.32.5](https://github.com/ml-explore/mlx/releases/tag/v0.32.5) list new and widened Metal kernels for quantized matrix products (pull requests 4682, 4712 and 4728), a fix for precision loss in `addmm` on Metal (4769), a fix for affine quantization of all-negative groups (4775), and "Build and test for macOS 27" (4786). I searched the notes for prompt, prefill and speed words. The only speed claims are two CUDA attention items, which do not run on a Mac.
- **Not isolated further.** I did not test which change inside MLX 0.32.5 reads the prompt faster or moves the text.

## What this means for the baseline

ELI5: Every result in this repo is stated as a multiple of `mlx-lm`. On 4 Dec 2026 the baseline moved to MLX 0.32.5, and I ran it again in its own folder before moving any line.

- **The baseline is now `mlx-lm` 0.32.2 on MLX 0.32.5,** the macOS 27 wheels. Its packages are equal to the MLX 0.32.5 environment of 30 Nov, by a diff of the two lists.
- **The moved baseline answers the same.** Its 250 identity answers match the first 0.32.5 start of 30 Nov, 250 of 250.
- **The three `mlx-lm` lines on the summary page are new,** all from run `b85da2db8798`, 4 Dec 2026, 13:35 SGT, 5 timed runs a cell, max fans, no throttling.

| Summary line, Qwen3.8 27B 4-bit | On MLX 0.32.5, 4 Dec, max fans | The line it replaces, stock fans |
|---|---|---|
| Greedy code, 1K, 2,048 tokens | 45.3 | 45.1, 20 Nov |
| Sampler, mixed, 1K, 512 tokens | 44.8 | 44.5, 13 Nov |
| Sampler, mixed, 4K, 512 tokens | 44.0 | 43.6, 20 Nov |

- **Not a speed-up to claim.** The new lines are 0.2 to 0.4 tok/s higher. The fans and the day changed as well as MLX. The same-afternoon pairs above are the test, and they read level.
- **Multiples in earlier findings stay as printed.** Each one names the baseline run it used. Writing was level, so a writing-speed multiple reads about the same on either MLX.
- **Reading and first-token comparisons before 4 Dec carry a gap.** An engine that already shipped MLX 0.32.5 was compared against a baseline on 0.32.4. On this build about 16% of a reading-speed lead over `mlx-lm` may be the library and not the engine. oMLX 0.8.4, in findings 44 and 45, ships MLX 0.32.5.
- **Text comparisons too.** An engine on MLX 0.32.5 may differ from the 0.32.4 baseline's greedy text for the same reason.

## The setup

ELI5: One `mlx-lm` wheel in two Python environments. The only packages that differ are `mlx` and `mlx-metal`.

- **Engine.** [mlx-lm](https://github.com/ml-explore/mlx-lm) 0.32.2 from PyPI, the same wheel in both environments, SHA-256 `5c099124`. It was the newest `mlx-lm` on PyPI on 30 Nov 2026.
- **MLX 0.32.5.** [MLX v0.32.5](https://github.com/ml-explore/mlx/releases/tag/v0.32.5), published on GitHub 25 Nov 2026 15:24 SGT, the latest release on 30 Nov 2026. `mlx` and `mlx-metal` 0.32.5 from PyPI, the `macosx_27_0_arm64` wheels, SHA-256 `098dd442` and `4dc95a29`, equal to the digests PyPI lists.
- **MLX 0.32.5 on macOS 26 wheels.** A third environment for the second run, `mlx` and `mlx-metal` 0.32.5, the `macosx_26_0_arm64` wheels, SHA-256 `6f0173bd` and `b63657c8`, equal to the digests PyPI lists.
- **MLX 0.32.4.** The baseline environment, `mlx` and `mlx-metal` 0.32.4, the `macosx_26_0_arm64` wheels.
- **Everything else equal.** Each new environment was installed against a constraints file made from the baseline's package list. A diff of its package list with the baseline's shows four lines, `mlx` and `mlx-metal` on each side.
- **Serve line.** `mlx_lm.server --model MODEL --host 127.0.0.1 --port PORT`, defaults, with `HF_HUB_OFFLINE=1`.
- **Build.** TensorFold/Qwen3.8-27B-MLX-4bit, the same weights as finding 01.
- **Thinking** off.
- **Requests.** One user, streamed. Greedy, temperature 0, for code. The model's own sampler, temperature 0.7, top-p 0.8, top-k 20, for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Times.** 30 Nov 2026, 13:35 to 14:40 SGT for the first run and 15:59 to 16:39 SGT for the second. 4 Dec 2026, 13:35 to 13:55 SGT for the moved baseline.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is the prompt's tokens over the time to the first streamed piece.
- **Same prompts.** Each run uses the seed target times 1,000 plus the run number, so run 3 at 4K reads the same text on both versions, after a random session line that stops any cache from helping.

## Check it yourself

- `rows.csv` holds every speed request of the ten runs of 30 Nov and the baseline run of 4 Dec, `b85da2db8798`, warm-ups marked. The 250 identity answers a version are not in the files. `runs.csv` holds each run's engine, build and settings.
- The MLX 0.32.5 runs are `0a87f2e84a9c` and `279bfb602fec`. The MLX 0.32.4 runs are `cae4bf151405` and `95b42691f8a0`. The second run's are `76273e146f5b` and `b0de0e5084bc` on the macOS 26 wheels of 0.32.5, `fb114d7915c8` and `fa64ad6f7fc9` on the macOS 27 wheels, and `61ef4cfec9fd` and `0bab37834ff7` on MLX 0.32.4. The 13 Nov run, `b4005620f47e`, held the identity test alone and is not in these files.
- From the top of the repository, `python3 tools/summarize.py findings/49_mlxlm_on_mlx_0325` prints the median and range of each run.

## What I did not verify

- Which change inside MLX 0.32.5 made the difference.
- Any other build. This is one model at 4-bit. A larger model or another quantization may read differently.
- More than one user at a time, and prompts over 4K.
- Whether any reply is a good answer. I read none of them for quality.

## Credit

MLX and mlx-lm are by Apple's [ml-explore](https://github.com/ml-explore) team. If I have set this up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
