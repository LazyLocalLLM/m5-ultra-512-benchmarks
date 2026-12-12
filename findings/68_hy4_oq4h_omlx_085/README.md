# Finding 68. On full Hy4 oQ4h, oMLX 0.8.5 with drafts on wrote one token a reply. 0.8.4 wrote 18.0 tok/s

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: oQ4h is the oMLX author's own pack of full Hy4, a 421 GiB model. The summary page showed it on oMLX 0.8.4. I went to refresh it on 0.8.5, the newest stable release, with both releases side by side. With drafting on, as the page runs it, 0.8.5 stopped every reply after one token on my Mac. With drafting off it wrote at the same speed as 0.8.4. So the page keeps 0.8.4 for this pack, now on max fans. It may be my setup, and I say below exactly what I ran.

**On 12 and 13 Dec 2026, oMLX 0.8.5 with its kernels and Lightning MTP on answered every request on full Hy4 oQ4h with one token, 285 of 285 on one start and 34 of 34 on another. Its log printed "[compile] Attempting to compile a function with uncaptured inputs is not allowed" once a request. oMLX 0.8.4 with the same settings wrote 18.0 tok/s on mixed text and 20.9 to 24.3 tok/s on greedy code. With MTP off both releases wrote 12.8 tok/s on mixed text and were level on every test. Hy4-flash and the GLM-5.3 packs draft normally on 0.8.5 here, so I saw this on full Hy4 alone. Mac Studio M5 Ultra 512 GB, max fans, one user, 5 timed runs a cell.**

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt | oMLX 0.8.4, drafts on (greedy, code, `n = 10`) | oMLX 0.8.4, drafts on (non-greedy, mixed text, `n = 10`) | oMLX 0.8.5, drafts off (greedy, code, `n = 5`) | oMLX 0.8.5, drafts off (non-greedy, mixed text, `n = 5`) | oMLX 0.8.4, drafts off (greedy, code, `n = 5`) | oMLX 0.8.4, drafts off (non-greedy, mixed text, `n = 5`) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 698.4 tok/s<br>Decode: 20.9 tok/s | Prefill: 680.3 tok/s<br>Decode: 18.0 tok/s | Prefill: 693.3 tok/s<br>Decode: 12.8 tok/s | Prefill: 677.7 tok/s<br>Decode: 12.8 tok/s | Prefill: 688.6 tok/s<br>Decode: 12.8 tok/s | Prefill: 669.2 tok/s<br>Decode: 12.8 tok/s |
| **1K** (`1,024`) | Prefill: 461.6 tok/s<br>Decode: 23.6 tok/s | not run | Prefill: 456.4 tok/s<br>Decode: 13.6 tok/s | not run | Prefill: 446.2 tok/s<br>Decode: 13.6 tok/s | not run |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.4, drafts on (greedy, code) |
|---|---|
| **4K** (`4,096`) `n = 10` | Prefill: 677.6 tok/s<br>Decode: 22.6 tok/s |
| **1K** (`1,024`) `n = 10` | Prefill: 408.4 tok/s<br>Decode: 24.3 tok/s |

- Each figure is the middle of every timed run of that setup at that prompt size, all its starts pooled. The column names give the number of runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler. "not run" means that test was not run at that prompt size.
- **oMLX 0.8.5 with drafts on has no column.** It wrote one token a reply, so it has no decode speed. The sections below show what it did.

## What each start did

ELI5: Each release was started twice with drafting on, in the order 0.8.5, 0.8.4, 0.8.4, 0.8.5. Then once each with drafting off.

| Start | Drafts | Own sampler, mixed, 4K | Greedy code, 1K | Greedy code, 4K |
|---|---|---|---|---|
| 0.8.5, start a | on | one token a reply | one token a reply | one token a reply |
| 0.8.5, start b | on | one token a reply | one token a reply | one token a reply |
| 0.8.4, start a | on | 17.9 | 23.7 | 21.2 |
| 0.8.4, start b | on | 18.0 | 23.5 | 20.6 |
| 0.8.5 | off | 12.8 | 13.6 | 12.8 |
| 0.8.4 | off | 12.8 | 13.6 | 12.8 |

- Figures are tok/s, writing speed by my client's clock, the middle of 5 timed runs with 512-token replies.
- **0.8.5 with drafts on.** All 60 timed replies over two starts were one token long. So were the 250 short identity replies and the warm-ups of the first start.
- **The server still answered HTTP 200.** The stream carried one token and ended with no finish reason. My client saw no error.
- **0.8.5 with drafts off is level with 0.8.4,** the same three figures to one decimal place.

## What the 0.8.5 log says

ELI5: The server wrote the same error once for every request, at the moment its drafting step first ran.

```text
omlx.patches.mlx_lm_mtp.batch_generator - INFO - MTP path activated for uid=0 (model has mtp_forward, batch=1, primed=0)
omlx.engine_core - ERROR - Engine loop error: [compile] Attempting to compile a function with uncaptured inputs is not allowed.
  File ".../omlx/patches/mlx_lm_mtp/batch_generator.py", line 4697, in _run_verify_cycle_chain
  File ".../omlx/patches/mlx_lm_mtp/batch_generator.py", line 2217, in _call_backbone_captured
  File ".../omlx/patches/mlx_lm_mtp/batch_generator.py", line 2275, in _call_backbone_impl
    result = model(inputs, **kwargs)
ValueError: [compile] Attempting to compile a function with uncaptured inputs is not allowed.
omlx.server - ERROR - Error during chat streaming: [compile] Attempting to compile a function with uncaptured inputs is not allowed.
```

- **Once a request.** 285 times on the first start and 34 on the second. The first came 7 milliseconds after "MTP path activated".
- **None with drafts off.** The drafts-off start of 0.8.5 has no such line.
- **I did not look for the cause in the code.** I searched the oMLX tracker for "uncaptured inputs" on 13 Dec 2026 and found no issue.

## oMLX 0.8.4 on max fans

ELI5: The older release ran normally, so its line on the page moves from 30 Nov to tonight, with the fans at maximum.

| Test | Decode, 0.8.4, middle of 10 | Decode, range of 10 | Decode, start a | Decode, start b | Prefill, middle of 10 | First token |
|---|---|---|---|---|---|---|
| Own sampler, mixed text, 4K prompt, 512-token replies | 18.0 | 15.8 to 19.2 | 17.9 | 18.0 | 680.3 | 5.8 s |
| Own sampler, new code, 4K prompt, 512-token replies | 21.3 | 19.1 to 23.3 | 21.3 | 21.3 | 663.9 | 6.3 s |
| Greedy code, 1K prompt, 512-token replies | 23.6 | 21.4 to 26.2 | 23.7 | 23.5 | 461.6 | 2.0 s |
| Greedy code, 4K prompt, 512-token replies | 20.9 | 19.0 to 22.6 | 21.2 | 20.6 | 698.4 | 5.9 s |
| Greedy code, 1K prompt, replies up to 2,048 tokens | 24.3 | 23.4 to 26.2 | 23.8 | 24.4 | 408.4 | 2.3 s |
| Greedy code, 4K prompt, replies up to 2,048 tokens | 22.6 | 20.2 to 24.1 | 22.7 | 22.5 | 677.6 | 6.1 s |

- **Decode and prefill come from the same requests.** Decode is how fast the reply was written. Prefill is how fast the prompt was read, its tokens over the time to the first token.
- Figures are tok/s. The two starts agree within 0.6 tok/s on every test.
- **Drafting is worth about 1.4 times on mixed text here.** 18.0 with drafts on against 12.8 with drafts off, which is 18.0 / 12.8 = 1.41. On greedy code at 1K it is 23.6 / 13.6 = 1.74.
- **Close to the 30 Nov line.** The page showed 18.0 on mixed text and 24.8 at best on greedy code for 0.8.4, in [finding 50](../50_hy4_omlx_084).
- **Every reply was answer text,** with 0 thinking tokens. 7 of 20 long replies stopped by themselves and the rest ran to the limit.

## Reading the prompt

ELI5: Reading the prompt worked on both releases. The fault comes after it.

| Prompt | 0.8.4, drafts on | 0.8.5, drafts off | 0.8.4, drafts off |
|---|---|---|---|
| 4K, mixed text, tok/s | 680.3 | 677.7 | 669.2 |
| 4K, code, greedy, tok/s | 698.4 | 693.3 | 688.6 |
| 1K, code, greedy, tok/s | 461.6 | 456.4 | 446.2 |

- Reading speed is the prompt's tokens over the time to the first token. The first token of a 4K prompt came at about 5.8 to 6.3 s.
- **0.8.5 with drafts on** sent its one token at about 5.5 to 5.7 s at 4K, so it too had read the prompt.

## Quality

ELI5: Speed says nothing about whether the answers are still right. I show what is published about that.

| What | Figure | Whose figure |
|---|---|---|
| KL divergence of the weights pack | none | [the pack's card](https://huggingface.co/Jundot/Hy4-oQ4h-mtp) gives no KL figure, read 13 Dec 2026 |
| Average bits a weight | 4.668 for the complete checkpoint | the pack's card |

- The identity test cannot compare the two releases here, since 0.8.5 with drafts on gave one-token replies.
- I read none of the answers, so this finding makes no claim that they are right.

## Memory

ELI5: Memory used while the model is loaded and answering, less what the Mac used just before the server started.

| Start | Used before, GiB | Peak used, GiB | Peak less before, GiB |
|---|---|---|---|
| 0.8.5, drafts on, start a | 28.8 | 450.3 | 421.6 |
| 0.8.4, drafts on, start a | 21.8 | 445.5 | 423.8 |
| 0.8.4, drafts on, start b | 19.5 | 447.3 | 427.9 |
| 0.8.5, drafts on, start b | 19.1 | 446.8 | 427.7 |
| 0.8.5, drafts off | 18.6 | 446.8 | 428.1 |
| 0.8.4, drafts off | 17.4 | 443.4 | 426.0 |

- **Method.** `vm_stat` once a second, app memory plus wired plus compressed, cached files left out. The peak is from the server's start through the 4K mixed test. The same method as [finding 51](../51_peak_memory).
- **It needs the 512 GB Mac.** The peak plus 16 GiB is about 444 GiB.

## The summary page

- **The Hy4 oQ4h row stays on oMLX 0.8.4,** now from tonight's second start on max fans, run `7b97f8298ca7`. Median 18.0, max 24.4 and code 21.3 tok/s.
- **0.8.5 has no drafts-on line** for this pack, since it wrote no text. Its drafts-off lines, 12.8 and 13.6 tok/s, are in the full table.
- This is the one pack on the page where I show an older oMLX release on purpose.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, on mlx 0.32.5. Against 0.8.4, the tagged release. Both were installed from their tagged source with the custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`), each in its own folder. 0.8.6rc1 is a release candidate and was not used.
- **Serve line, both releases.** `omlx serve --model-dir MODELS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --headless --no-hf-cache --base-path HOME`.
- **Model settings,** in oMLX's own `model_settings.json`. `mtp_enabled` true, or false on the two drafts-off starts. `mtp_fixed_depth` and `mtp_adaptive_max_depth` unset, `a8_prefill_enabled` false, `activation_fp16_enabled` false, `dflash_enabled` false. `server.burst_decode_mode` at `balanced`, the default. These are the settings of the page's 0.8.4 line.
- **What the 0.8.5 log says at load.** "Speculative backend selected. Lightning MTP (model_type=hy_v4_vl, active)" and "Loaded model. hy4-mlx-oq4h (actual 421.31GB)".
- **Weights.** [Jundot/Hy4-oQ4h-mtp](https://huggingface.co/Jundot/Hy4-oQ4h-mtp) at `72b43abf`, with its own draft head. 95 of 95 files verified against the pinned commit before the first start.
- **Requests.** One user, streamed, thinking switched off in the request. Greedy, temperature 0, for the greedy code tests. The model's own sampler, temperature 0.9 and top-p 1.0, for mixed text and for new code. 5 timed runs a cell after a warm-up.
- **Network** closed for the engine while it ran.
- **Fans** held at maximum throughout. A sensor log read no throttling in any of the six starts.
- **Times.** 12 Dec 2026 23:12 SGT to 13 Dec 2026 01:29 SGT. No download, copy or build of mine ran beside it.
- **Runs.** 0.8.5 drafts on, `370e5bdbf6a6` and `babb0299d095`. 0.8.4 drafts on, `f472aee1fbe7` and `7b97f8298ca7`. Drafts off, 0.8.5 `ff5663184e8f` and 0.8.4 `df0d739aee2f`.

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock. A one-token reply has no writing speed.
- **Reading speed** is the prompt's tokens over the time to the first token.
- **Same prompt bodies as every engine here.** Each run uses the seed target times 1,000 plus the run number.

## Check it yourself

- `rows.csv` holds every speed request of the 6 runs, warm-ups marked. The `written` column reads 1 on every row of the two 0.8.5 drafts-on runs. `runs.csv` holds each run's engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/68_hy4_oq4h_omlx_085` prints the median and range of each run.

## What I did not verify

- The cause. I read the traceback and not the code behind it.
- Whether it is my setup. The install is the tagged 0.8.5 with its own pinned packages, and the same install drafts normally on Hy4-flash and on three GLM-5.3 packs.
- A fixed draft depth, another burst mode, thinking on, or more than one user on 0.8.5.
- 0.8.6rc1, which may already behave differently.
- I published this without first hearing from the author. A correction or a setting I missed is welcome, and I will rerun it.

## Credit

oMLX and the oQ4h pack are by [@jundotkim](https://x.com/jundotkim). Hy4 is by Tencent. If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
