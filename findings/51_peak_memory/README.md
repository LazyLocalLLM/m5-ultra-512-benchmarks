# Finding 51. Peak memory of every best setup, and which Mac Studio holds it

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: The summary says how fast each model runs on a 512 GB Mac Studio. It did not say how much memory each setup takes, so you could not tell whether a smaller Mac would hold it. I started each setup from cold, gave it one 4K prompt and recorded the most memory it used. The summary now shows that peak and the smallest Mac Studio that holds it with 16 GiB to spare.

**Inkling 2 Mini peaked at 19.0 to 39.3 GiB on all ten setups and Qwen3.8 27B 4-bit at 65.1, so a 96 GB Mac Studio holds them. Qwen3.8 Flash Next, Hy4-flash and GLM-5.3 Flash peaked at 107.0 to 177.8 GiB and need 256 GB. GLM-5.3, Hy4 and DeepSeek V4.1 Flash took 397.5 to 475.3 GiB and need 512 GB. Every picture and video line measured fits 256 GB, at 11.3 to 125.0 GiB. Mac Studio M5 Ultra 512 GB, one cold start and one 4K prompt or one output each, 1 Dec 2026.**

## Text models

ELI5: Each row is the best setup of a model on the summary. The peak is in GiB. "Suits Mac Studio" is the smallest of 96, 256 and 512 GB that holds the peak plus 16 GiB for macOS.

| Model | Engine | Peak GiB, 4K prompt | Suits Mac Studio | Weights on disk GiB | Context set | Run |
|---|---|---|---|---|---|---|
| Inkling 2 Mini, oQ3e | oMLX 0.8.4 with its kernels | 19.0 | 96 GB | 12.8 | 131072 | `2d2ae364f736` |
| Inkling 2 Mini, Bare Speed | MTPLX 2.13.3 | 20.9 | 96 GB | 14.9 | 131072 | `255bcbc3c869` |
| Inkling 2 Mini, 4-bit | Rapid-MLX 1.1.1 | 21.4 | 96 GB | 16.1 | 131072 | `a3c0fb4c1589` |
| Inkling 2 Mini, oQ4e | oMLX 0.8.4 with its kernels | 21.9 | 96 GB | 15.7 | 131072 | `7803b51a3230` |
| Inkling 2 Mini, SQ-20 | Strata 0.2.20 | 23.0 | 96 GB | 18.6 | 32768 | `6a786724bcc0` |
| Inkling 2 Mini, 8-bit | mlx-serve 26.11.4 | 23.6 | 96 GB | 17.5 | 131072 | `ac7c4c3082b9` |
| Inkling 2 Mini, Optimized Speed | MTPLX 2.13.3 | 25.0 | 96 GB | 16.1 | 131072 | `c119f4dd86ed` |
| Inkling 2 Mini, Optimized Quality | MTPLX 2.13.3 | 25.3 | 96 GB | 18.8 | 131072 | `97a9fdfc9914` |
| Inkling 2 Mini, maker's release | Ollama 0.40.17 | 28.3 | 96 GB | 18.8 | 32768 | `3d03459d1a02` |
| Inkling 2 Mini, UD-Q8_K_XL | Strata 0.2.20 | 39.3 | 96 GB | 22.3 | 32768 | `f02f4ec7a250` |
| Qwen3.8 27B, 4-bit | TensorFold 1.3.7 | 65.1 | 96 GB | 15.0 | 262144 | `f7495de9af73` |
| Qwen3.8 Flash Next, TFQ3 | TensorFold 1.3.7 | 107.0 | 256 GB | 79.0 | 262144 | `2db97ae7de3d` |
| Hy4-flash, 4-bit | TensorFold 1.3.7 | 121.0, weights on disk | 256 GB | 121.0 | 131072 | `6059e76954f9` |
| Qwen3.8 Flash Next, 4-bit | TensorFold 1.3.7 | 125.4 | 256 GB | 105.5 | 262144 | `78e3c0180a6e` |
| GLM-5.3 Flash, 4-bit | TensorFold 1.3.7 | 177.8 | 256 GB | 169.3 | 131072 | `fa1f0ef5c029` |
| GLM-5.3, 4-bit | oMLX 0.8.3 with its kernels | 397.5 | 512 GB | 389.6 | 131072 | `ca8d4a1cab71` |
| Hy4, oQ4h | oMLX 0.8.4 with its kernels | 422.4 | 512 GB | 420.9 | 131072 | `cd413dbb4919` |
| DeepSeek V4.1 Flash 1017, maker's files | TensorFold 1.3.4 | 475.3, weights on disk | 512 GB | 475.3 | 131072 | `d2c9fc63c3a9` |

- **Three tier checks.** Qwen3.8 27B 4-bit is 65.1 + 16 = 81.1 GiB, which fits 96. Qwen3.8 Flash Next TFQ3 is 107.0 + 16 = 123.0, which fits 256 but not 96. DeepSeek V4.1 Flash is 475.3 + 16 = 491.3, which fits 512.
- **The peak can be far above the weights.** Qwen3.8 27B 4-bit has 15.0 GiB of weights and peaked at 65.1. TensorFold was started with a 262144-token context, as on its summary line. Memory it sets aside for that context likely counts in the peak. I did not test a shorter context.
- **Engine releases.** Each row ran on the release named here. Where that differs from the release on the summary line, the summary names it, for example "on TensorFold 1.3.7".

## Weights on disk

ELI5: Two TensorFold setups keep only part of the model in memory and read the rest from disk while they write. My measure does not count files read from disk. So for those two rows I show the size of the whole model on disk instead.

- **Hy4-flash 4-bit.** TensorFold's log says 91.4 GiB is "kept wired between requests". The measured peak was 92.7 GiB. The weights are 121.0 GiB on disk, and the row shows 121.0.
- **DeepSeek V4.1 Flash, maker's files.** The log says 284.2 GiB is kept wired. The measured peak was 301.0 GiB. The weights are 475.3 GiB on disk, and the row shows 475.3.
- **By TensorFold's log.** I did not check these two with `vmmap`, as I did for h3.c and Rapid-MLX below. Neither tier depends on it, since the measured peaks, 92.7 and 301.0 GiB, fall in the same tiers.
- **Why not for every engine.** Some engines shrink the model as they load it, such as h3.c and Rapid-MLX "at load", so their peak can rightly sit below the size of their files. I apply the weights size only where an engine's own log says it reads weights from disk as it runs.

## Picture and video models

ELI5: Each line started from cold and made one picture or one clip at the largest size it ran on the summary, with its documented setting. The peak is the most memory it used from start to finish.

| Model | Engine and setting | Weights | Size | Peak GiB | Suits Mac Studio |
|---|---|---|---|---|---|
| Qwen-Image 2.1 | Rapid-MLX 1.1.1, two passes a step | maker's bf16 | 1024x1024 | 11.3 | 96 GB |
| Qwen-Image 2.1 | Rapid-MLX 1.1.1, one pass a step | maker's bf16 | 2048x2048 | 12.4 | 96 GB |
| Qwen-Image 2.1 Turbo | Rapid-MLX 1.1.1, its default | maker's bf16 | 1024x1024 | 13.4 | 96 GB |
| Qwen-Image 2.1 Turbo | mlx-serve 26.11.3, its default | author's 8-bit pack | 1024x1024 | 22.1 | 96 GB |
| Qwen-Image 2.1 | mlx-serve 26.11.3, one pass a step, int8 path off | author's 8-bit pack | 1024x1024 | 24.3 | 96 GB |
| MiniMax H3 | h3.c main 8974cc05, its README's balanced preset | maker's bf16, int8 at load | 1344x768 | 25.8 | 96 GB |
| MiniMax H3 | h3.c main 8974cc05, 4 steps | maker's bf16, int8 at load | 1344x768 | 27.0 | 96 GB |
| Qwen-Image 2.1 | mlx-serve 26.11.3, one pass a step | author's 8-bit pack | 2048x2048 | 28.0 | 96 GB |
| MiniMax H3 | h3.c main 8974cc05, its defaults | maker's bf16, int8 at load | 1344x768 | 28.7 | 96 GB |
| Qwen-Image 2.1 | mlx-serve 26.11.3, two passes a step | author's 8-bit pack | 2048x2048 | 30.5 | 96 GB |
| MiniMax-H3-Image | Rapid-MLX 1.1.1, 4-bit at load | maker's weights | 2048x2048 | 37.4 | 96 GB |
| MiniMax-H3-Image | Rapid-MLX 1.1.1, 8-bit at load | maker's weights | 2048x2048 | 64.5 | 96 GB |
| MiniMax H3 | mlx-serve 26.11.3, Turbo | author's 8-bit pack, Turbo LoRA | 1344x768 | 80.4 | 256 GB |
| MiniMax H3 | mlx-serve 26.11.3, its default | author's 8-bit pack | 1344x768 | 89.1 | 256 GB |
| MiniMax H3 | Rapid-MLX 1.1.1, Turbo LoRA merged | maker's bf16 | 1344x768 | 125.0 | 256 GB |

- **Clips are 124 frames.** Pictures and clips were not kept, as on the earlier picture and video findings.
- **Six lines ran twice.** The three Rapid-MLX bf16 Qwen-Image lines and the three h3.c lines ran again at 14:23 SGT. Each line shows its higher run. The two runs differed by up to 1.8 GiB. h3.c's balanced preset has one run, because its first try failed on my script, not on h3.c.
- **Rapid-MLX ran 1.1.1.** The summary's timings for these lines are from 1.1.0, and the summary says "on Rapid-MLX 1.1.1".

## A check on files held in memory

ELI5: On two Rapid-MLX lines, macOS's cache of files from disk grew by about the size of the model, while the engine's own memory grew much less. That can mean an engine reads its model straight from the files, and my measure would miss it. I looked inside one Rapid-MLX line and one h3.c line while they ran. Both kept their working model in their own GPU memory, which my measure counts.

- **The sign.** On Rapid-MLX's bf16 Qwen-Image 2.1, one pass a step, app memory grew 7.6 GiB while cached files grew 28.4 GiB. The weights are 30.9 GiB. On the Turbo line, cached files grew about 28 GiB against 30.2 GiB of weights. On h3.c's 4-step line, cached files grew 61.8 GiB against 134.2 GiB of weights, while app memory grew 17.4 GiB.
- **The check.** `vmmap --summary` on the engine's process, in `vmmap_check.csv`. h3.c, 60 s into a 4-step clip, held 23.7 GiB in GPU memory and 3.6 MiB of mapped files. Rapid-MLX, after a Qwen-Image 2.1 Turbo picture, held 7.5 GiB in GPU memory, with a lifetime peak of 15.2 GiB, and 5.4 MiB of mapped files.
- **What it covers.** Those two lines only. I did not look inside Rapid-MLX's two Qwen-Image 2.1 lines or h3.c's other two settings. They run the same engine code on the same weights.
- **What the cache growth was.** The engines read their files once at load. macOS keeps those pages in its cache, but it can drop them when a smaller Mac needs the room. So they are left out.
- **One limit.** macOS's own lifetime peak for that Rapid-MLX picture was 15.2 GiB, and my once-a-second reading caught 13.4 on the same line earlier. A short spike can fall between readings. Either figure fits 96 GB.

## Not covered yet

- **12 text setups on the external drive.** Qwen3.8 Flash Next IQ3_S on Strata, 6-bit and full. Qwen3.8 27B full. GLM-5.3 Flash oQ4e and 6-bit. DeepSeek V4.1 Flash Lossless and oQ4e-mtp. Hy4-flash oQ4h and 8-bit. Inkling 2 Small. GLM-5.3 4-bit with the draft head joined. The summary says "not measured yet" for each until it is back on the Mac's disk.
- **5 picture and video lines on the external drive.** mlx-serve's 4-bit MiniMax H3 pack, HyperFlow H3 Flash, MiniMax-H3-Image on TensorFold, and mlx-serve's 4-bit and 8-bit MiniMax-H3-Image packs.
- **Smaller Macs.** I worked out each tier from the peak on my 512 GB Mac. I have not run any setup on a 96 GB or 256 GB Mac.
- **Longer prompts.** Every text peak is at a 4K prompt. Longer prompts need more.

## How I measured

- **Used memory** is what Activity Monitor calls Memory Used. It is app memory, which is anonymous pages less purgeable ones, plus wired, plus the pages the compressor holds, read from `vm_stat` once a second. Cached files are left out.
- **Idle** is the median used memory over the 15 seconds before the engine started. It was 30.1 to 35.6 GiB across all arms.
- **Peak** is the highest used memory from the engine's start to the end of its one request, minus idle.
- **The request.** For text, one prompt of mixed prose and code at 4,096 tokens, with the setup's own sampler and settings, through `m5_test.py speed`. For pictures and video, one output at the line's largest size, with its documented setting and no warm-up.
- **One setup at a time**, each started from cold and stopped after, network closed. 1 Dec 2026, text 02:38 to 03:01 SGT, pictures and video 07:24 to 08:18 SGT, and the six reruns 14:23 to 14:51 SGT.
- **The tier rule** is the smallest Mac Studio of 96, 256 or 512 GB whose memory holds the peak plus 16 GiB for macOS. A stock Mac lets the GPU use about three quarters of its memory, so a close fit may need that limit raised, as I did on mine.

## Check it yourself

- `samples.csv` holds every `vm_stat` reading of the four passes, 6,476 in all, in GiB, with the time in Unix seconds.
- `arms.csv` holds each arm's idle, start and end times, its engine, build and run, and whether it finished.
- `peaks.csv` holds each arm's idle, peak and the parts of the peak, the cached files before and at most, and the size of its weights on disk. It includes the failed arms and the first runs of the six reruns.
- `vmmap_check.csv` holds the readings of the check on files held in memory. The full `vmmap` dumps are not included, because they list paths on my Mac.
- `../../benchmark_summary/memory.csv` and `media_memory.csv` hold the figures the summary shows.
- To check one arm, take its `samples.csv` readings between `idle_from` and `idle_to` for the idle median, and between `up_from` and `end` for the peak.

If I have set an engine up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
