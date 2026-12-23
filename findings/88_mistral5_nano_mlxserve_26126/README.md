# Finding 88. Mistral 5 Nano writes 96.6 tok/s on mlx-serve 26.12.6, and 55.9 with its drafting switched off

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Mistral 5 Nano is Mistral's new 95B model. mlx-serve reads Mistral's own files with no repack. The engine guesses a few tokens ahead and keeps the guesses that the model agrees with. I ran it as shipped, then with the guessing switched off, to see how much of the speed is the guessing.

**Mistral's own files of Mistral 5 Nano Preview wrote mixed text at 96.6, 94.3 and 83.3 tok/s on mlx-serve 26.12.6 at its defaults, with 4K, 32K and 128K prompts. With all drafting off, `--no-pld --no-mtp`, the same files wrote 55.9, 54.0 and 50.9 tok/s. 96.6 / 55.9 = 1.7. Prefill was the same either way, about 4,200 tok/s at 4K and 2,700 at 128K. The `--no-pld` flag alone changed nothing I could measure, 101.0 tok/s at 4K. The server log shows prompt lookup still drafting inside the MTP path. Peak memory was 101.5 GiB through a whole start. The weights are the maker's, so there is no KL to give. The middle of 5 runs a cell. Mac Studio M5 Ultra 512 GB, stock fans, one user, 23 Dec 2026.**

![Two-sided bar chart, mixed text only, Mistral 5 Nano on mlx-serve 26.12.6, no drafting against defaults. Prefill on the left is 4,119.0 and 4,222.6 tok/s at 4K, 3,948.9 and 3,955.7 at 32K, 2,686.5 and 2,685.0 at 128K. Decode on the right is 55.9 and 96.6 tok/s at 4K, 54.0 and 94.3 at 32K, 50.9 and 83.3 at 128K. Each side has its own scale.](chart_mixed.png)

The chart shows the mixed text rows. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Mixed text with Mistral's sampler, replies of 512 tokens.

| Prompt | No drafting (own sampler, mixed text) | `--no-pld` only (own sampler, mixed text) | Defaults (own sampler, mixed text) |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: 4,119.0 tok/s<br>Decode: 55.9 tok/s<br>n = 5 | Prefill: 4,228.0 tok/s<br>Decode: 101.0 tok/s<br>n = 5 | Prefill: 4,222.6 tok/s<br>Decode: 96.6 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 3,948.9 tok/s<br>Decode: 54.0 tok/s<br>n = 5 | Prefill: 3,955.2 tok/s<br>Decode: 93.0 tok/s<br>n = 5 | Prefill: 3,955.7 tok/s<br>Decode: 94.3 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 2,686.5 tok/s<br>Decode: 50.9 tok/s<br>n = 5 | Prefill: 2,708.5 tok/s<br>Decode: 89.3 tok/s<br>n = 5 | Prefill: 2,685.0 tok/s<br>Decode: 83.3 tok/s<br>n = 5 |

Code with Mistral's sampler.

| Prompt | No drafting (own sampler, code) | `--no-pld` only (own sampler, code) | Defaults (own sampler, code) |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: 4,136.8 tok/s<br>Decode: 55.7 tok/s<br>n = 5 | Prefill: 4,268.7 tok/s<br>Decode: 102.5 tok/s<br>n = 5 | Prefill: 4,242.3 tok/s<br>Decode: 102.4 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 3,963.5 tok/s<br>Decode: 54.1 tok/s<br>n = 5 | Prefill: 3,950.9 tok/s<br>Decode: 101.8 tok/s<br>n = 5 | Prefill: 3,866.4 tok/s<br>Decode: 95.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 2,715.7 tok/s<br>Decode: 50.9 tok/s<br>n = 5 | Prefill: 2,692.2 tok/s<br>Decode: 93.8 tok/s<br>n = 5 | Prefill: 2,688.8 tok/s<br>Decode: 90.2 tok/s<br>n = 5 |

Greedy code.

| Prompt | No drafting (greedy, code) | `--no-pld` only (greedy, code) | Defaults (greedy, code) |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: 4,151.5 tok/s<br>Decode: 56.4 tok/s<br>n = 5 | Prefill: 4,256.3 tok/s<br>Decode: 105.2 tok/s<br>n = 5 | Prefill: 4,233.6 tok/s<br>Decode: 104.2 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 3,973.6 tok/s<br>Decode: 54.8 tok/s<br>n = 5 | Prefill: 3,932.2 tok/s<br>Decode: 102.0 tok/s<br>n = 5 | Prefill: 3,945.3 tok/s<br>Decode: 102.9 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 2,696.6 tok/s<br>Decode: 51.4 tok/s<br>n = 5 | Prefill: 2,710.9 tok/s<br>Decode: 98.8 tok/s<br>n = 5 | Prefill: 2,691.8 tok/s<br>Decode: 95.0 tok/s<br>n = 5 |

- Each figure is the middle of 5 timed runs on one start. Greedy is temperature 0. The own sampler is the one on Mistral's card, temperature 1.0, top-p 1.0 and min-p 0.005.
- **One start carries each column.** No drafting is run `2301d9313951`. `--no-pld` only is run `021e4ae72854`. Defaults is run `0377cb837e06`.
- **Drafting is worth 1.6 to 1.8 times.** Mixed text, defaults over no drafting. 96.6 / 55.9 = 1.7 at 4K. 94.3 / 54.0 = 1.7 at 32K. 83.3 / 50.9 = 1.6 at 128K. Greedy code at 4K, 104.2 / 56.4 = 1.8.
- **No drafting is steady.** Mixed text ranged 55.6 to 55.9 tok/s at 4K and 50.6 to 51.1 at 128K. Defaults ranged 91.1 to 100.6 at 4K and 80.9 to 101.2 at 128K.
- **Prefill does not depend on drafting.** At 4K the three starts read 4,119.0, 4,228.0 and 4,222.6 tok/s, within 2.6%.
- **The first token of a 128K reply came after about 47.0 s** on every arm.
- **The replies are reasoning text.** The card has no thinking off. At reasoning effort low, 511 of the 512 tokens of a timed reply were reasoning.

## What `--no-pld` does and does not switch off

ELI5: mlx-serve has two ways to guess ahead. One copies runs of words from the prompt. The other uses a small head that ships with the model. Switching off the first by its flag leaves a copy of it running inside the second.

| Arm | Flags | `pld=` in the start line | Requests with an MTP lookup table |
|---|---|---|---|
| No drafting | `--no-pld --no-mtp` | off | 0 of 56 |
| `--no-pld` only | `--no-pld` | off | 45 of 56 |
| Defaults | none | on | 45 of 56 |

- **Source.** Each arm's own server log on 23 Dec 2026. The 56 requests are 45 timed, 9 warm-ups and 2 test questions.
- **With `--no-pld` the log still says "prompt-lookup drafts engaged"** once, inside the MTP path, and prints a lookup table on 45 requests.
- **So `--no-pld` only and defaults are the same setup for speed.** 101.0 against 96.6 tok/s at 4K is inside the range of either start.
- **Version 26.12.6 did this on these files with these flags on this date.** I read the server log, not the source, and I did not test another model or version.

## Against the baseline

- **I have no `mlx-lm` row for these files.** Mistral ships them in its own layout, FP8 block weights with MXFP4 experts. I did not try `mlx-lm` on them.
- **The no-drafting arm is the reference here.** It is the same engine and the same files with plain decoding.

## Memory and heat

| Prompt | Peak while loading | Peak while answering | Run |
|---|---|---|---|
| 4K | 98.5 GiB | 67.0 GiB | `9bf620116f30` |
| 32K | 101.0 GiB | 69.9 GiB | `97f044c00fe2` |
| 128K | 94.0 GiB | 75.4 GiB | `dea67ede8fe1` |

- **How I counted.** A fresh server for each size and one request, at defaults. App plus wired plus compressed memory from `vm_stat` once a second, less the 14.1 GiB in use before each start.
- **The load is the high point, not the long prompt.** Memory rises to about 100 GiB while the files load, then settles lower.
- **Through a whole start the peak was 101.5 GiB at defaults and 98.7 GiB with no drafting.** 116.1 less 14.6 idle, and 113.0 less 14.3 idle.
- **Stock fans.** My fan tool was not running, so the fans were on Apple's own curve. The GPU throttled for 2.4% of the defaults start and 0.0% of the no-drafting start. It throttled for 20% of the `--no-pld` only start.

## The setup

- **Engine.** [mlx-serve](https://github.com/ddalcu/mlx-serve) 26.12.6, commit `a00efdb9`, the newest stable release, from the release tarball.
- **Weights, the maker's.** [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) at `8b1fcd46`, 59.0 GiB, as released. No repack and no KL.
- **Settings.** Context 196,608, one slot. MTP depth 3 by the server log, the default. Nothing else changed from the defaults except the flags named on each arm.
- **Requests.** One user, streamed, `reasoning_effort` low sent with every request, 5 timed runs a cell after a warm-up. The server counted 0 cached tokens on every timed prompt.
- **Times.** 23 Dec 2026, 18:50 to 20:53 SGT.
- **Serve.** `mlx-serve --model MODEL --serve --host 127.0.0.1 --port PORT --ctx-size 196608 --max-concurrent 1`, plus `--no-pld` or `--no-pld --no-mtp`.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need an Apple silicon Mac with 128 GB of memory or more and about 65 GiB of free space.

Fetch the release I ran.

```bash
curl -fL -o mlx-serve-bin-macos-arm64.tar.gz https://github.com/ddalcu/mlx-serve/releases/download/v26.12.6/mlx-serve-bin-macos-arm64.tar.gz
```

Unpack it.

```bash
mkdir -p mlx-serve-26.12.6 && tar -xzf mlx-serve-bin-macos-arm64.tar.gz -C mlx-serve-26.12.6
```

Fetch Mistral's files at the commit I ran.

```bash
uvx --from huggingface_hub hf download mistralai/NemoChonk-Nano-95B-A7B-Preview --revision 8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07 --local-dir nemochonk-nano
```

Start the server at its defaults. Add `--no-pld --no-mtp` for the no-drafting arm.

```bash
mlx-serve-26.12.6/mlx-serve-macos-arm64/mlx-serve --model nemochonk-nano --serve --host 127.0.0.1 --port 8000 --ctx-size 196608 --max-concurrent 1
```

Send one request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "nemochonk-nano", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 2048, "temperature": 1.0, "top_p": 1.0, "min_p": 0.005, "reasoning_effort": "low"}' | python3 -m json.tool
```

- **The model thinks first.** Give it room, since a low `max_tokens` cuts it off before the answer.
- **What I tried.** My own runs used the tarball and the files I had already fetched and checked, with this serve line. I did not run the fetch and unpack lines as written here.
- **Expect a different figure from one short request.** My tables use prompts of 4K to 128K tokens and the middle of 5 runs.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 162 of 162 speed rows, which is 135 timed runs and 27 warm-ups.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/88_mistral5_nano_mlxserve_26126` prints the median and range.

## What I did not verify

- A second start of any arm. Starts of one setup can differ, so treat 96.6 as one start's figure.
- Max fans. Every row here is on stock fans. On 20 Dec a defaults start on max fans wrote 95.3 tok/s at 4K, so the fans did not change the picture much.
- Whether drafting changes the text. I did not compare the replies of the arms token by token.
- Whether the answers are right. I read none of the timed replies. The server answered two test questions correctly at every start.
- Any quality score. Mistral's card gives no DeepSWE figure, so this model is not one of my picks.
- Mistral 5 Flash, the 422B model. I have no row for it.
- Images, replies with no limit, and several users at once.

## Credit

[mlx-serve](https://github.com/ddalcu/mlx-serve) is by [@ddalcu](https://x.com/ddalcu). Mistral 5 Nano Preview is by Mistral AI. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
