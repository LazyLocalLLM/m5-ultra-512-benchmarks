# Finding 56. Qwen4-35B-A3B on oMLX 0.8.5, 192.2 tok/s on mixed text and up to 251.0 on code

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Qwen4-35B-A3B is a small, quick model. It holds 35 billion numbers and uses about 3 billion of them for each word. oMLX 0.8.5 is the first oMLX release that runs it. I timed it on one Mac for one user, then for up to 8 users at once.

**Qwen4-35B-A3B oQ4e wrote 192.2 tok/s with its own sampler on mixed text at a 4K prompt, and 251.0 tok/s on greedy code at a 1K prompt. It read a 64K prompt in 6.76 s. With 8 users at once and drafts off it wrote 388.7 tok/s in total. oMLX 0.8.5, Mac Studio M5 Ultra 512 GB, max fans, thinking off, 5 timed runs a cell, 5 Dec 2026.**

## Prefill and decode at a glance

ELI5: Each cell shows how fast a setup reads the prompt and writes the reply.

**Qwen4 35B-A3B, oQ4e**

Replies of 128 tokens.

| Prompt | oMLX 0.8.5, INT8 activation prefill false, thinking off (non-greedy, mixed text) | oMLX 0.8.5, reading test (non-greedy, mixed text) |
|---|---|---|
| **4K** (`4,096`) `n = 5` | not run | Prefill: 6,897.1 tok/s<br>Decode: 170.4 tok/s |
| **16K** (`16,384`) | Prefill: 9,343.2 tok/s<br>Decode: 177.1 tok/s<br>n = 10 | Prefill: 10,986.5 tok/s<br>Decode: 163.6 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 10,408.7 tok/s<br>Decode: 172.3 tok/s<br>n = 10 | Prefill: 11,100.3 tok/s<br>Decode: 160.9 tok/s<br>n = 5 |
| **64K** (`65,536`) | Prefill: 10,223.5 tok/s<br>Decode: 153.3 tok/s<br>n = 10 | Prefill: 10,907.7 tok/s<br>Decode: 148.9 tok/s<br>n = 5 |

Replies of 512 tokens.

| Prompt | oMLX 0.8.5, INT8 activation prefill false, thinking off (greedy, code) | oMLX 0.8.5, INT8 activation prefill false, thinking off (non-greedy, code) | oMLX 0.8.5, INT8 activation prefill false, thinking off (non-greedy, mixed text) | oMLX 0.8.5, thinking on (non-greedy, code) | oMLX 0.8.5, thinking on (non-greedy, mixed text) |
|---|---|---|---|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 4,361.9 tok/s<br>Decode: 251.0 tok/s | not run | not run | not run | not run |
| **4K** (`4,096`) | Prefill: 9,477.0 tok/s<br>Decode: 221.8 tok/s<br>n = 10 | Prefill: 8,855.8 tok/s<br>Decode: 208.3 tok/s<br>n = 10 | Prefill: 8,810.8 tok/s<br>Decode: 192.2 tok/s<br>n = 10 | Prefill: 8,974.3 tok/s<br>Decode: 200.9 tok/s<br>n = 5 | Prefill: 8,827.0 tok/s<br>Decode: 207.5 tok/s<br>n = 5 |

Replies of up to 2,048 tokens.

| Prompt (`n`) | oMLX 0.8.5, INT8 activation prefill false, thinking off (greedy, code) |
|---|---|
| **1K** (`1,024`) `n = 10` | Prefill: 4,499.7 tok/s<br>Decode: 244.0 tok/s |
| **4K** (`4,096`) `n = 10` | Prefill: 9,737.9 tok/s<br>Decode: 228.6 tok/s |

- Each figure is the middle of every timed run of that setup, prompt size and test. All starts are pooled. `n` is the number of timed runs.
- Greedy is temperature 0. Non-greedy is the model's own sampler.
- Prefill is the prompt's tokens over the time to the first token. Decode is the reply speed.

## One user

ELI5: Two fresh starts of the same server, same prompts. Each figure is the middle of all 10 timed runs, with the lowest and highest beside it. The model's own draft head (MTP) was on.

| Test | Writing, tok/s | Start a | Start b | Reading, tok/s | First token, s |
|---|---|---|---|---|---|
| Sampler, mixed, 4K, 512 | 192.2 (168.2 to 196.7) | 192.2 | 192.2 | 8,810.8 | 0.49 |
| Sampler, new code, 4K, 512 | 208.3 (195.7 to 226.9) | 206.2 | 212.7 | 8,855.8 | 0.50 |
| Greedy code, 1K, 512 | 251.0 (206.3 to 269.6) | 253.2 | 248.8 | 4,361.9 | 0.22 |
| Greedy code, 4K, 512 | 221.8 (209.8 to 240.5) | 223.9 | 217.7 | 9,477.0 | 0.48 |
| Greedy code, 1K, 2,048 | 244.0 (226.1 to 260.2) | 231.9 | 252.7 | 4,499.7 | 0.22 |
| Greedy code, 4K, 2,048 | 228.6 (207.7 to 250.5) | 228.4 | 228.8 | 9,737.9 | 0.49 |

- **The last number in a test's name** is the longest reply allowed, in tokens.
- **Thinking on,** one start, replies of 512 tokens that were all reasoning. 207.5 tok/s on mixed text (197.8 to 244.6) and 200.9 on new code (199.7 to 229.0), 4K prompts, the model's own sampler for thinking.
- **No `mlx-lm` multiple.** I did not run this model on `mlx-lm`.
- **The summary page shows start b alone,** by its rule of one run a setup, the last one. So its best greedy code figure is 252.7 tok/s, at 1K with 2,048-token replies, and its daily-use figure is the 207.5 with thinking on.

## Longer prompts

ELI5: How long you wait for the first word when you paste in a lot of text. The replies here are only 128 tokens long.

| Prompt | Reading, tok/s | First token, s | Writing, tok/s |
|---|---|---|---|
| 16K | 9,343.2 | 1.81 (1.69 to 1.92) | 177.1 (118.1 to 188.9) |
| 32K | 10,408.7 | 3.28 (2.90 to 3.49) | 172.3 (102.0 to 185.6) |
| 64K | 10,223.5 | 6.76 (6.44 to 7.09) | 153.3 (77.2 to 165.6) |

- **The low ends are start a's first prompt at each size.** The longest pause inside those three replies was 0.44 to 0.70 s. In start b no reply in this test paused for more than 0.2 s.

## INT8 Activation Prefill

ELI5: oMLX has a switch, `a8_prefill_enabled`, that reads the prompt with smaller numbers. It was off in every other test here. I turned it on for one start and sent the same prompts.

| Prompt | Reading on, tok/s | Reading off, tok/s | Faster pairs | Middle ratio | First token on, s | First token off, s |
|---|---|---|---|---|---|---|
| 4K | 6,897.1 | 8,810.8 | 2 of 10 | 0.79 | 0.62 | 0.49 |
| 16K | 10,986.5 | 9,343.2 | 10 of 10 | 1.17 | 1.56 | 1.81 |
| 32K | 11,100.3 | 10,408.7 | 10 of 10 | 1.07 | 3.08 | 3.28 |
| 64K | 10,907.7 | 10,223.5 | 10 of 10 | 1.07 | 6.35 | 6.76 |

- **Longer prompts read 7 to 17% faster with it on.** The 4K prompts read slower. That is one start with it on against two with it off, so treat the 4K row as a lean.
- **I did not check** whether it changes the answers.

## Several users at once

ELI5: The Mac answers several people in one pass. The total goes up and each person's share goes down. Prompts of about 2K tokens, replies of 512.

| Users at once | Drafts (MTP) | All users together, tok/s | Each user, tok/s | First token, s |
|---|---|---|---|---|
| 1 | off | 154.8 (154.7 to 160.1) | 168.3 | 0.26 |
| 2 | off | 215.9 (181.9 to 240.0) | 120.8 | 0.47 |
| 4 | off | 305.2 (292.7 to 306.8) | 87.8 | 0.84 |
| 8 | off | 388.7 (382.0 to 395.8) | 57.6 | 1.56 |
| 1 | on | 183.1 (180.0 to 185.0) | 199.9 | 0.27 |
| 2 | on | 193.4 (178.7 to 216.3) | 108.2 | 0.48 |
| 4 | on | 281.8 (252.9 to 290.1) | 80.7 | 0.82 |
| 8 | on | 367.6 (328.7 to 374.4) | 54.2 | 1.51 |

- **Alone, leave drafts on.** 199.9 / 168.3 = 1.2 times the writing speed.
- **With 2 or more users, drafts off wrote more in total.** 388.7 / 367.6 = 1.1 times at 8 users. One start each, and at 2 users the ranges overlap.
- **Eight users got 2.5 times the total of one,** drafts off. 388.7 / 154.8 = 2.5.
- **All users together** is every reply token over the wall time, reading included. **Each user** is the middle user's writing speed after their first token.

## The setup

ELI5: oMLX from its tagged source, one model, and two small packages the model's tokenizer file asks for.

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.5, tag commit `318f6c65`, installed from the tagged source with its custom kernels built (`OMLX_WITH_CUSTOM_KERNEL=1`), on mlx 0.32.5.
- **The grammar extra is needed.** Without `xgrammar` this build did not load on my install, since its tokenizer file imports it. I added `xgrammar` 0.2.9 and `apache-tvm-ffi` 0.1.11, the versions oMLX's own `grammar` extra pins. Torch was not needed.
- **Weights.** [mlx-community/Qwen4-35B-A3B-oQ4e-mtp](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp) @ 1818a053, 32.8 GiB, about 5.0 bits a weight, MTP head included.
- **The build runs its own code.** It needs `trust_remote_code`, for four Python files. They are the same, byte for byte, as the ones in Qwen's own repository on 4 Dec 2026. I ran it with no internet access. Hugging Face's security scan was not finished when I ran it, and it had flagged nothing.
- **Serve command.** `--max-concurrent-requests` was 8 for the several-user test.

```bash
omlx serve --model-dir <models> --host 127.0.0.1 --port <port> --max-concurrent-requests 1 --headless --no-hf-cache --base-path <home>
```

- **Model settings,** in oMLX's `model_settings.json`. `trust_remote_code` true, `mtp_enabled` true at its default depth, `a8_prefill_enabled` false, `qwen4_ple_ssd_offload` false, so the n-gram table stayed in memory. Prefill Accelerator not set up. Burst decode at `balanced`, the default.
- **Samplers, from Qwen's card.** Thinking off, temperature 0.7, top-p 0.8, top-k 20, presence penalty 1.5. Thinking on, temperature 1.0, top-p 0.95, top-k 20. Greedy is temperature 0.
- **Fans** held at maximum. A sensor log read no throttling in any start.
- **Mac.** Mac Studio M5 Ultra 512 GB, 80-core GPU, macOS 27.2.1.
- **Beside the runs.** Between starts a and b, from 02:02 to 02:05 SGT, the GPU read 31 to 57% busy with no server of mine running. I do not know what used it. Each start waited for the GPU to go quiet first. The two starts agree.

| Run id | Start | What it ran | Started, 5 Dec, SGT |
|---|---|---|---|
| `7df385489a2d` | a | one user, drafts on, thinking off | 01:57 |
| `b8c249c9c50c` | b | the same again | 02:08 |
| `0008e5c11959` | c | thinking on | 02:15 |
| `32480ad26642` | d | INT8 Activation Prefill on | 02:19 |
| `0d72b59077fb` | e | 1 to 8 users, drafts off | 02:24 |
| `7973d27e48a5` | f | 1 to 8 users, drafts on | 02:30 |

## How I measured

- **Writing speed** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Reading speed** is prompt tokens over the time to the first token. No request reused a cached prompt.
- **Same prompts.** Run 3 at 16K reads the same text on every start, after a random session line that stops any cache from helping.

## Check it yourself

- `rows.csv` holds every timed request of the six runs, warm-ups marked. In the several-user test a row is one round of all its users. `runs.csv` holds each run's engine, weights and settings.
- From the top of the repository, `python3 tools/summarize.py findings/56_qwen4_35b_a3b_omlx_085` prints the median and range of each run.

## What I did not verify

- Whether its answers are good. I read two short ones, and both were right.
- Peak memory, prompts over about 70K tokens, pictures or video.
- The SSD n-gram offload and the Prefill Accelerator.

## Credit

oMLX is by [@jundotkim](https://x.com/jundotkim). Qwen4 is by Qwen. The oQ weights are by [mlx-community](https://huggingface.co/mlx-community). If I have set oMLX up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
