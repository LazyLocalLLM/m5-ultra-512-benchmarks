# Finding 50. Full Hy4 on one Mac with oMLX 0.8.4, 24.9 tok/s with its built-in drafts

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Hy4 is Tencent's largest open model, 770B weights with 49B used for each token. The oMLX author's 4-bit build is 420.9 GiB, so it needs a Mac with 512 GB. The build carries a small draft model, which oMLX runs as Lightning MTP. I ran it with the drafts on and with them off, on one morning.

**oMLX 0.8.4 wrote full Hy4 at 24.9 tok/s on greedy code at a 1K prompt with its built-in drafts on, and at 13.2 with them off. That is 1.9 times. At a 4K prompt it was 22.7 against 12.7. Mac Studio M5 Ultra 512 GB, one user, 30 Nov 2026 SGT. The oMLX community board has shown this build in the same range on an M5 Ultra 512 GB since 21 Nov.**

| Full Hy4, oQ4h, thinking off | Drafts on, middle | Drafts on, fastest run | Drafts off, middle | Drafts off, fastest run | On over off |
|---|---|---|---|---|---|
| Greedy code, 1K prompt, 2,048 tokens | 24.9 | 26.1 | 13.2 | 13.2 | 1.9 |
| Greedy code, 4K prompt, 2,048 tokens | 22.7 | 23.6 | 12.7 | 12.7 | 1.8 |
| Model's own sampler, new code, 4K, 512 tokens | 20.7 | 23.3 | not run | not run | |
| Model's own sampler, 4K mixed, 512 tokens | 18.0 | 21.2 | not run | not run | |

- **Each figure** is in tok/s by my client's clock, on 30 Nov 2026 SGT. A drafts-on middle pools 10 timed runs from two starts. A drafts-off middle is 5 timed runs from one start.
- **On over off** is the ratio of the two middles. 24.9 / 13.2 = 1.9 and 22.7 / 12.7 = 1.8.
- **Fastest run** is the single fastest timed run. It is not the summary page's "max", which is the middle of one start's greedy runs.
- **Drafts kept.** On the long greedy code replies, oMLX's log counts 88.9% of drafted tokens accepted on start a and 88.3% on start b, 3.1 tokens a step.
- **First token.** 2.3 s at 1K and 6.4 s at 4K with drafts on, the prompt read at 409.4 and 650.7 tok/s. With drafts off, 2.4 s and 6.3 s.
- **Memory.** The server held 324.1 to 343.0 GiB at the end of each start.
- **`mlx-lm` multiple.** None. `mlx-lm` 0.32.2 has no model file for Hy4's `hy_v4_vl` type, and the build's card says its oQh format is made for oMLX.

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Hy4, oQ4h**

Replies of 512 tokens.

| Prompt (`n`) | oMLX 0.8.4, default depth (non-greedy, code) | oMLX 0.8.4, default depth (non-greedy, mixed text) |
|---|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 643.7 tok/s<br>Decode: 20.7 tok/s | Prefill: 653.8 tok/s<br>Decode: 18.0 tok/s |

Replies of up to 2,048 tokens.

| Prompt | oMLX 0.8.4, default depth (greedy, code) | oMLX 0.8.4, drafts off (greedy, code) |
|---|---|---|
| **1K** (`1,024`) | Prefill: 409.4 tok/s<br>Decode: 24.9 tok/s<br>n = 10 | Prefill: 398.5 tok/s<br>Decode: 13.2 tok/s<br>n = 5 |
| **4K** (`4,096`) | Prefill: 650.7 tok/s<br>Decode: 22.7 tok/s<br>n = 10 | Prefill: 659.1 tok/s<br>Decode: 12.7 tok/s<br>n = 5 |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## Start by start

ELI5: Two starts with drafts on, then one with drafts off. Each start is a new server.

| Test, middle of 5, tok/s | Start a, drafts on | Start b, drafts on | Start c, drafts off |
|---|---|---|---|
| Greedy code, 1K, 2,048 tokens | 25.5 | 24.8 | 13.2 |
| Greedy code, 4K, 2,048 tokens | 22.7 | 22.5 | 12.7 |
| Own sampler, new code, 4K, 512 | 21.7 | 20.2 | not run |
| Own sampler, 4K mixed, 512 | 17.9 | 18.0 | not run |

- **Order.** Start a at 07:10, b at 07:38 and c at 08:00 SGT. oMLX's cache was cleared after each start.
- **Drafts off ran the two greedy code tests only,** to keep the job to about 80 minutes.

## Others' numbers on this build

ELI5: oMLX keeps a public board where users post runs of its own benchmark. This build is there on an M5 Ultra 512 GB from two days in November. Their figures and mine land in the same range.

| Source, M5 Ultra 80-core, 512 GB | Drafts | 1K | 4K |
|---|---|---|---|
| [oMLX board](https://omlx.ai/benchmarks/performance/0h1hstrr), 21 Nov 2026, oMLX 0.8.1 | Lightning MTP | 27.0 | 20.7 |
| [oMLX board](https://omlx.ai/benchmarks/performance/tzm3nif0), 21 Nov 2026, second session | marked as drafts on | 23.1 | 20.2 |
| [oMLX board](https://omlx.ai/benchmarks/performance/44hpa7qw), 22 Nov 2026, oMLX 0.8.2 | off | 13.7 | 12.8 |
| This finding, 30 Nov 2026, oMLX 0.8.4 | on | 24.9 | 22.7 |
| This finding, 30 Nov 2026, oMLX 0.8.4 | off | 13.2 | 12.7 |

- **Not the same test.** The board's figures come from oMLX's own benchmark tool, with its own prompts and clock. Mine come from my harness. Read them as a range, not a ranking.
- **Same settings.** The 0.8.1 drafts-on entry lists temperature 0.9, top-p 1, top-k 0, MTP on, fp16 off and DFlash off. Mine match on every one.
- **Read on 30 Nov 2026 SGT.** I did not open the second session's settings or version.

## The summary page

- **Hy4, oQ4h on oMLX 0.8.4 is a new model there.** Drafts on uses start b, `30eefa4e2a53`, the later drafts-on start, as finding 45 used its latest start. Greedy code 24.8 at 1K and 22.5 at 4K, mixed text 18.0, own sampler on new code 20.2.
- **Drafts off** uses start c, `bb4874202131`. Greedy code 13.2 at 1K and 12.7 at 4K.
- **Why 24.8 and not 24.9.** The page shows one start's middle of 5. The headline here pools the two drafts-on starts, 10 runs.

## The setup

ELI5: The author's build, my settings from the Hy4-flash runs, and the harness of findings 12 and 45.

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.4, released 26 Nov 2026 21:37 SGT, tag commit bc55984a, installed from the tagged source with its custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`). It runs on mlx 0.32.5 and mlx-vlm 0.8.1, read from its environment. It was oMLX's newest stable release on GitHub when the job started at 07:07 SGT.
- **Serve command.**

```bash
omlx serve --model-dir <models> --host 127.0.0.1 --port <port> --max-concurrent-requests 1 --headless --no-hf-cache --base-path <home>
```

- **Weights.** [Jundot/Hy4-oQ4h-mtp](https://huggingface.co/Jundot/Hy4-oQ4h-mtp) @ 72b43abf, 420.9 GiB, 95 of 95 files verified against the pinned commit. The card gives 4.668 bits a weight on average. Routed experts are at 4.25 and 5.25 bits. Attention, the shared expert, the output head and the drafter are at 8.5.
- **Model settings,** in oMLX's own `model_settings.json`. `mtp_enabled` true, false on start c. `mtp_fixed_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `dflash_enabled` false, `force_sampling` false. Temperature 0.9, top-p 1.0, top-k 0. `server.burst_decode_mode` at `balanced`, the default. These are my Hy4-flash settings from finding 12, not a recipe from the author.
- **Thinking** switched off, `enable_thinking: false`. A probe before the timed runs showed 0 thinking tokens with it. Every timed reply was answer text.
- **Requests.** One user, streamed, ctx 131072. Greedy, temperature 0, for greedy code. The model settings' sampler, temperature 0.9 and top-p 1.0, for sampled code and mixed text. 5 timed runs a test after a warm-up.
- **Sampling in `runs.csv`.** Runs a and b record temperature 0.9, the sampler of their first test. The sampler each request sent is in the `extra` column of `rows.csv`. The greedy rows sent temperature 0.
- **Mac.** Mac Studio M5 Ultra 512 GB, macOS 27.2.1.

| Run id | Drafts | Start | Started, SGT, 30 Nov 2026 |
|---|---|---|---|
| `7d8d72c1fa87` | on | a | 07:10 |
| `30eefa4e2a53` | on | b | 07:38 |
| `bb4874202131` | off | c | 08:00 |

## How I measured

ELI5: Same Mac, same harness and same prompts as findings 12 and 45.

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Same prompts.** Each run builds its text from the seed target times 1,000 plus the run number, so run 3 at 1K reads the same text on every start. A fresh session line at the top keeps any prompt from hitting a cache.

## Check it yourself

ELI5: Every timed request is in this folder. You can redo every median.

- `rows.csv` holds every request of the three runs, warm-ups marked. `runs.csv` holds each run's engine, weights and settings.
- From the top of the repository, `python3 tools/summarize.py findings/50_hy4_omlx_084` prints the median and range of each run.

## What I did not verify

- Prompts past 4K. The board has runs to 195K.
- Two or more users.
- Whether any reply is a good answer.

## Credit

oMLX and this build are by [@jundotkim](https://x.com/jundotkim). Hy4 is by Tencent's Hy team. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
