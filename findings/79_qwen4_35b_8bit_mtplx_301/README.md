# Finding 79. Qwen4 35B-A3B at 8 bits on MTPLX 3.0.1 writes greedy code at up to 299.1 tok/s

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Qwen4 35B-A3B is a small, quick model. MTPLX 3 is the first MTPLX that runs it, with an 8-bit pack that stays close to the original. It is very fast, and one request setting decides how fast.

**MTPLX 3.0.1 wrote Qwen4 35B-A3B Optimized Quality, 8-bit, at 299.1 tok/s on greedy code with a 1K prompt and replies of up to 2,048 tokens, thinking off. With thinking on it wrote mixed text at 195.7, 173.8 and 174.8 tok/s at 4K, 32K and 128K prompts. With thinking off and the model's own sampler, which carries a presence penalty, it wrote 143.9, 140.2 and 125.1. It read a 128K prompt in about 13.4 s. Lossless mode. The pack's author publishes a KL of 0.0213. The middle of 5 runs from one start each. Mac Studio M5 Ultra 512 GB, max fans, one user, 14 Dec 2026.**

![Two-sided bar chart of greedy code on Qwen4 35B-A3B, replies of up to 2,048 tokens. oMLX 0.8.5 at 4 bits, then MTPLX 3.0.1 at 8 bits. Prefill on the left is 4,436.8 and 4,704.9 tok/s at 1K, 9,881.7 and 8,914.6 at 4K. Decode on the right is 252.7 and 299.1 tok/s at 1K, 228.8 and 291.7 at 4K. Each side has its own scale.](chart_greedy_code.png)

The chart shows greedy code against my earlier best on this model, the 4-bit pack on oMLX 0.8.5 from [finding 56](../56_qwen4_35b_a3b_omlx_085), its last start. The weights differ.

![Two-sided bar chart, mixed text only, Qwen4 35B-A3B 8-bit on MTPLX 3.0.1. Prefill on the left, thinking off then on, is 8,543.9 and 8,844.4 tok/s at 4K, 10,361.1 and 10,756.4 at 32K, 10,166.6 and 10,129.1 at 128K. Decode on the right is 143.9 and 195.7 tok/s at 4K, 140.2 and 173.8 at 32K, 125.1 and 174.8 at 128K. Each side has its own scale.](chart_mixed.png)

The second chart shows the mixed text rows only. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Replies of 512 tokens.

| Prompt | Thinking off (own sampler, mixed text) | Thinking off (own sampler, code) | Thinking off (greedy, code) | Thinking on (own sampler, mixed text) | Thinking on (own sampler, code) | Thinking on (greedy, code) |
|---|---|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 8,543.9 tok/s<br>Decode: 143.9 tok/s<br>n = 5 | Prefill: 8,624.7 tok/s<br>Decode: 165.6 tok/s<br>n = 5 | Prefill: 8,912.1 tok/s<br>Decode: 243.0 tok/s<br>n = 5 | Prefill: 8,844.4 tok/s<br>Decode: 195.7 tok/s<br>n = 5 | Prefill: 8,936.0 tok/s<br>Decode: 175.9 tok/s<br>n = 5 | Prefill: 8,939.7 tok/s<br>Decode: 194.4 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 10,361.1 tok/s<br>Decode: 140.2 tok/s<br>n = 5 | Prefill: 10,291.3 tok/s<br>Decode: 163.8 tok/s<br>n = 5 | Prefill: 10,700.7 tok/s<br>Decode: 245.5 tok/s<br>n = 5 | Prefill: 10,756.4 tok/s<br>Decode: 173.8 tok/s<br>n = 5 | Prefill: 10,685.9 tok/s<br>Decode: 176.8 tok/s<br>n = 5 | Prefill: 10,612.6 tok/s<br>Decode: 162.6 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 10,166.6 tok/s<br>Decode: 125.1 tok/s<br>n = 5 | Prefill: 10,096.5 tok/s<br>Decode: 139.6 tok/s<br>n = 5 | Prefill: 10,177.6 tok/s<br>Decode: 243.2 tok/s<br>n = 5 | Prefill: 10,129.1 tok/s<br>Decode: 174.8 tok/s<br>n = 5 | Prefill: 10,119.6 tok/s<br>Decode: 187.8 tok/s<br>n = 5 | Prefill: 10,160.5 tok/s<br>Decode: 170.5 tok/s<br>n = 5 |

Replies of up to 2,048 tokens.

| Prompt | Thinking off (greedy, code) | Thinking on (greedy, code) |
|---|---|---|
| **1K** (`1,024`) | Prefill: 4,704.9 tok/s<br>Decode: 299.1 tok/s<br>n = 5 | Prefill: 4,899.2 tok/s<br>Decode: 209.7 tok/s<br>n = 5 |
| **4K** (`4,096`) | Prefill: 8,914.6 tok/s<br>Decode: 291.7 tok/s<br>n = 5 | Prefill: 8,917.5 tok/s<br>Decode: 200.4 tok/s<br>n = 5 |

- Each figure is the middle of 5 timed runs from one start. Greedy is temperature 0.
- **The own sampler differs by mode.** Thinking off is temperature 0.7, top-p 0.8, top-k 20 and presence penalty 1.5. Thinking on is temperature 1.0, top-p 0.95 and top-k 20, with no penalty.
- **With thinking on, the timed replies were reasoning text.** All but a few of the 2,048-token ones were cut off before an answer began.

## One setting decides which draft model runs

ELI5: MTPLX guesses several tokens ahead with a small helper model called DFlash2. If a request asks it to avoid repeating itself, it uses a different, built-in helper instead.

- **A presence penalty switches DFlash2 off.** Every request with one logged `block_draft_bypass_penalties` and used the model's built-in draft head. Greedy requests and thinking-on requests had no penalty and used DFlash2.
- **On mixed text at 4K that is 143.9 against 195.7 tok/s.** The sampler and the kind of reply also differ between those two, so the gap is not the draft model alone.
- **To use DFlash2,** send no presence penalty. I did not test a frequency penalty.

## Beside the 4-bit pack on oMLX

ELI5: A 4-bit copy is smaller, so it has less to read for every word. An 8-bit copy keeps more of the original.

| Setup | Published KL | Greedy code, 1K, up to 2,048 tokens | Mixed text, 4K, thinking on | Mixed text, 4K, thinking off |
|---|---|---|---|---|
| 8-bit on MTPLX 3.0.1, this finding | 0.0213 | 299.1 | 195.7 | 143.9 |
| 4-bit oQ4e on oMLX 0.8.5, [finding 56](../56_qwen4_35b_a3b_omlx_085) | 0.073 | 252.7 | 207.5 | 192.2 |

- **This is not a race between engines.** The weights differ, and the oMLX runs are from 5 Dec 2026.
- **Do not set the two KL figures side by side too closely.** Each author used their own text. The 0.073 is by oMLX's author for oMLX's own build, and I have not checked that the files are the same.

## S-Mode, which is lossy

ELI5: An optional mode that gives up a little accuracy for speed. It is off unless you ask for it.

Replies of 512 tokens.

| Prompt | S-Mode, thinking off (own sampler, mixed text) | S-Mode, thinking off (own sampler, code) | S-Mode, thinking off (greedy, code) |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: 8,503.8 tok/s<br>Decode: 151.2 tok/s<br>n = 5 | Prefill: 8,571.3 tok/s<br>Decode: 169.6 tok/s<br>n = 5 | Prefill: 8,781.1 tok/s<br>Decode: 285.8 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 10,311.7 tok/s<br>Decode: 141.5 tok/s<br>n = 5 | Prefill: 10,366.2 tok/s<br>Decode: 171.0 tok/s<br>n = 5 | Prefill: 10,709.5 tok/s<br>Decode: 247.5 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 10,197.7 tok/s<br>Decode: 134.1 tok/s<br>n = 5 | Prefill: 10,170.0 tok/s<br>Decode: 156.0 tok/s<br>n = 5 | Prefill: 10,171.8 tok/s<br>Decode: 220.9 tok/s<br>n = 5 |

Replies of up to 2,048 tokens.

| Prompt | S-Mode, thinking off (greedy, code) |
|---|---|
| **1K** (`1,024`) | Prefill: 4,688.4 tok/s<br>Decode: 266.8 tok/s<br>n = 5 |
| **4K** (`4,096`) | Prefill: 8,797.0 tok/s<br>Decode: 289.9 tok/s<br>n = 5 |

- **The author gives a KL of 0.0218 in S-Mode** against 0.0213 without it.
- **I call it level.** S-Mode came out ahead in some cells and behind in others, the ranges are wide, and one start each is too few to say more.

## Does temperature 0 repeat itself

ELI5: I send 50 fixed short prompts at temperature 0, five times each.

- **Lossless and S-Mode each gave one answer on all five tries for 50 of 50 prompts,** thinking off. Those prompts carry the presence penalty, so they tested the built-in draft head and not DFlash2.
- **The two modes agree with each other on 5 of 50.**
- **There is no result for thinking on.** The 64-token replies held only reasoning and my test compares answers.

## Memory and heat

| Setup | Peak through 4K mixed text | Peak through 128K |
|---|---|---|
| Lossless, thinking off | 56.5 GiB | 131.0 GiB |
| Lossless, thinking on | 56.3 GiB | 131.0 GiB |
| S-Mode, thinking off | 56.8 GiB | 131.2 GiB |

- **Most of the growth is past prompts.** MTPLX keeps them in memory, up to 48 GB on this Mac by its own log.
- **How I counted.** App plus wired plus compressed memory from `vm_stat` once a second, less the 23.7 to 24.2 GiB in use before each start.
- **Fans were held at maximum.** The GPU did not throttle.

## The setup

- **Engine.** [MTPLX](https://github.com/youssofal/MTPLX) 3.0.1, commit `3657ab9c`, installed from source at the tag.
- **Weights.** [Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality) at `2cf058a4`, 48.6 GiB. The 11.9 GiB n-gram table sat in GPU memory by MTPLX's own choice.
- **Draft model.** [RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2) at `162f0a55`, read from a local folder through `MTPLX_BLOCK_DRAFTER`.
- **Serve.** `mtplx serve --model WEIGHTS --host 127.0.0.1 --port PORT --context-window 196608 --ssd-session-cache off`. S-Mode adds `--s-mode`.
- **Requests.** One user, streamed, 5 timed runs a cell after a warm-up. The server counted 0 cached tokens on every timed prompt.
- **Times.** 14 Dec 2026, 21:46 to 22:40 SGT.
- **Runs.** `d634e6cba14a` is lossless with thinking off, `314bfee27d5f` lossless with thinking on, `6ee864851f9e` S-Mode.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need [uv](https://docs.astral.sh/uv/) and git.

Install the version I ran.

```bash
git clone https://github.com/youssofal/MTPLX mtplx-3.0.1
git -C mtplx-3.0.1 checkout 3657ab9c106bcea5ec00a9b6b76f9f363c34407b
(cd mtplx-3.0.1 && uv sync --locked --no-dev --extra server --python 3.12)
```

Fetch the weights I ran.

```bash
uvx --from huggingface_hub hf download Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality --revision 2cf058a488667c21005487ac51b8f461adf19452 --local-dir qwen4-8bit
uvx --from huggingface_hub hf download RadixArk/Qwen4-35B-A3B-Dflash2 --revision 162f0a55c9d0649a91eaf7d4514df15f6c5c95c8 --local-dir qwen4-dflash2
```

Start the server.

```bash
MTPLX_BLOCK_DRAFTER="$PWD/qwen4-dflash2" mtplx-3.0.1/.venv/bin/mtplx serve --model qwen4-8bit --host 127.0.0.1 --port 8000 --context-window 196608 --ssd-session-cache off
```

Send one request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "qwen4-8bit", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 512, "temperature": 0, "chat_template_kwargs": {"enable_thinking": false}}' | python3 -m json.tool
```

- **Read the speed.** `predicted_per_second` in the `timings` block is decode and `prompt_per_second` is prefill, by the server's own clock. Mine in this finding are by my client's clock.
- **This is the greedy setting,** the one behind the 299.1 tok/s. For thinking on, use `"temperature": 1.0, "top_p": 0.95, "top_k": 20` and set `enable_thinking` to `true`.
- **For S-Mode,** add `--s-mode` to the serve line.
- **The weights are 48.6 GiB,** and the draft model is 0.7 GiB.
- **Expect a different figure from one short request.** My tables use prompts of 1K to 128K tokens, the middle of 5 runs or more, and fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 195 of 195 speed rows, which is 165 timed runs and 30 warm-ups.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/79_qwen4_35b_8bit_mtplx_301` prints the median and range.

## What I did not verify

- The KL. It is the author's figure.
- Whether the answers are right. I read none of the timed replies.
- A second start of any setup, replies with no limit, and several users at once.

## Credit

MTPLX and the 8-bit pack are by [Youssofal](https://github.com/youssofal). The DFlash2 draft model is by RadixArk. Qwen4 35B-A3B is by Qwen. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
