# Finding 95. Muse Glimmer 1.5 30B at 8 bits writes 67.7 to 141.9 tok/s on oMLX 0.8.9, fast enough to replace the 6-bit copy

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Muse Glimmer 1.5 is Meta's 30B model. A smaller copy runs faster but drifts a little from the original. The 8-bit copy drifts less than the 6-bit copy I was recommending. On oMLX 0.8.8 it was too slow on one of two starts. On oMLX 0.8.9 every start was fast enough, so it replaces the 6-bit copy.

**Xylolabs' 8-bit MLX pack of Muse Glimmer 1.5 30B wrote mixed text at 67.7 to 141.9 tok/s over five starts of oMLX 0.8.9, with a 4K prompt and Meta's DFlash-2 draft model. My full test wrote 91.3 tok/s at 4K, 63.8 at 32K and 54.4 at 128K. The author's KL against Meta's BF16 is 0.0012 for this pack and 0.0042 for the 6-bit pack it replaces. Peak memory was 37.3 GiB at 4K and 38.2 GiB at 128K. The middle of 5 runs a cell. Mac Studio M5 Ultra 512 GB, max fans, one user, 29 Dec 2026 and 2 Jan 2027.**

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 8-bit on oMLX 0.8.9 with DFlash. Prefill on the left is 1,985.6 tok/s at 4K, 2,062.8 at 32K and 1,702.8 at 128K. Decode on the right is 91.3 tok/s at 4K, 63.8 at 32K and 54.4 at 128K. Each side has its own scale.](chart_mixed.png)

The chart shows the mixed text rows of the 8-bit pack. Each side has its own scale.

## What changes

- **96 GB and 256 GB Macs.** Of the two packs, I now recommend the 8-bit one on oMLX 0.8.9. The model is the same, and Meta's card gives it 74.1 on DeepSWE v1.1.
- **This may not last.** In a first short test on 2 Jan, Meta's own full-size files also passed 50 tok/s at 4K on other engines. Original files beat any copy on quality. I have not run the full test on them yet, so they are not a pick here.
- **The rule, written before the runs.** Every 0.8.9 start had to write 50.0 tok/s or more on 4K mixed text, and the peak had to be 80 GiB or less. The lowest start wrote 67.7. The highest peak of any start was 39.3 GiB.
- **The price is a little speed.** On the same day the 8-bit pack wrote at 0.93 times the 6-bit pack.
- **512 GB Macs.** Nothing changes. DeepSeek V4.1 Flash 1214 scores higher.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Xylolabs 8-bit on oMLX 0.8.9, replies of 512 tokens.

| Prompt | Effort xhigh (own sampler, mixed text) | Effort xhigh (own sampler, code) | Effort xhigh (greedy, code) |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: 1,985.6 tok/s<br>Decode: 91.3 tok/s<br>n = 5 | Prefill: 1,967.7 tok/s<br>Decode: 132.8 tok/s<br>n = 5 | Prefill: 1,981.7 tok/s<br>Decode: 108.7 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 2,062.8 tok/s<br>Decode: 63.8 tok/s<br>n = 5 | Prefill: 2,050.9 tok/s<br>Decode: 66.2 tok/s<br>n = 5 | Prefill: 1,974.1 tok/s<br>Decode: 64.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,702.8 tok/s<br>Decode: 54.4 tok/s<br>n = 5 | Prefill: 1,669.5 tok/s<br>Decode: 56.6 tok/s<br>n = 5 | Prefill: 1,662.4 tok/s<br>Decode: 81.5 tok/s<br>n = 5 |

Replies of up to 2,048 tokens.

| Prompt | Effort xhigh (greedy, code) |
|---|---|
| **1K** (`1,024`) | Prefill: 1,487.4 tok/s<br>Decode: 109.8 tok/s<br>n = 5 |
| **4K** (`4,096`) | Prefill: 1,992.8 tok/s<br>Decode: 74.2 tok/s<br>n = 5 |

- Each figure is the middle of 5 timed runs. Greedy is temperature 0. The own sampler is the one on Meta's card, temperature 1.0, top-p 0.95 and top-k 64.
- **Five starts carry the table.** Run `9e72f313c5ac` holds 4K and the long replies. Run `93a4fca9301a` holds 32K. Runs `7111aecbe655`, `5612809288e8` and `777f2fd2939e` hold one 128K cell each, mixed text, code and greedy code.
- **Decode moves a lot from prompt to prompt.** The 4K mixed runs went from 65.5 to 139.0 tok/s. The draft model guesses some texts far better than others.
- **The first token of a 128K mixed reply came after 73.0 s.**

## Every start

ELI5: Two starts of the same setup can differ. So I count the slowest one, not the best.

Mixed text, 4K prompt, 512-token replies, n = 5 a start.

| 8-bit pack on oMLX 0.8.9 | Run | Prefill | Decode | Range |
|---|---|---|---|---|
| 29 Dec, 05:23 SGT | `e4624916c3fc` | 1,956.0 tok/s | 87.9 tok/s | 51.9 to 121.2 |
| 29 Dec, 05:30 SGT | `7908c5f9367d` | 1,977.4 tok/s | 141.9 tok/s | 55.7 to 393.5 |
| 29 Dec, 05:36 SGT | `e54cc07a02d4` | 1,972.0 tok/s | 67.7 tok/s | 56.6 to 199.4 |
| 2 Jan, 12:16 SGT | cold and warm test | 2,035.3 tok/s | 88.2 tok/s | 60.5 to 118.3 |
| 2 Jan, 13:08 SGT, the table's start | `9e72f313c5ac` | 1,985.6 tok/s | 91.3 tok/s | 65.5 to 139.0 |

- **The lowest start is 67.7 tok/s.** That clears 50.0.
- **On oMLX 0.8.8 two starts of this pack wrote 48.1 and 63.6** on 22 Dec ([finding 87](../87_muse_glimmer15_omlx_088/README.md)). Those are other days, so I can't credit the whole gain to 0.8.9.

## 8-bit against 6-bit, same day

| 4K mixed text, 2 Jan 2027 | 6-bit, KL 0.0042 | 8-bit, KL 0.0012 | 8-bit over 6-bit |
|---|---|---|---|
| Cold and warm test, cold prompts | Prefill: 1,997.7 tok/s<br>Decode: 95.1 tok/s<br>n = 5 | Prefill: 2,035.3 tok/s<br>Decode: 88.2 tok/s<br>n = 5 | 88.2 / 95.1 = 0.93 |
| Main test, runs `287f16374f74` and `9e72f313c5ac` | Prefill: 1,963.9 tok/s<br>Decode: 98.6 tok/s<br>n = 5 | Prefill: 1,985.6 tok/s<br>Decode: 91.3 tok/s<br>n = 5 | 91.3 / 98.6 = 0.93 |

- **The gap is about 7% both times.** Each row is one start of each pack on the same prompts, and single starts of this setup vary by more than that.

## The same prompt again

ELI5: I sent each prompt a second time straight after the first. Reading speed hardly changed.

| Prompt | Mixed text, cold | Mixed text, warm | Code, cold | Code, warm |
|---|---|---|---|---|
| **4K** (`4,096`) | Prefill: 2,035.3 tok/s<br>Decode: 88.2 tok/s<br>n = 5 | Prefill: 2,036.0 tok/s<br>Decode: 93.1 tok/s<br>n = 5 | Prefill: 2,023.0 tok/s<br>Decode: 162.9 tok/s<br>n = 5 | Prefill: 2,027.5 tok/s<br>Decode: 228.9 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 2,104.6 tok/s<br>Decode: 53.8 tok/s<br>n = 5 | Prefill: 2,105.2 tok/s<br>Decode: 59.1 tok/s<br>n = 5 | Prefill: 2,105.2 tok/s<br>Decode: 62.3 tok/s<br>n = 5 | Prefill: 2,102.0 tok/s<br>Decode: 64.0 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,686.9 tok/s<br>Decode: 48.8 tok/s<br>n = 5 | Prefill: 1,689.6 tok/s<br>Decode: 47.3 tok/s<br>n = 5 | Prefill: 1,686.6 tok/s<br>Decode: 59.1 tok/s<br>n = 5 | Prefill: 1,678.5 tok/s<br>Decode: 55.4 tok/s<br>n = 5 |

- **These are other starts and other prompts,** so they differ from the main table. At 128K this start wrote mixed text at 48.8 tok/s, just under 50.
- **Almost nothing came from a cache.** The most oMLX reported as cached on any row was 151 tokens of a 128K prompt. The first 29 Dec start had 149 cached on each 4K prompt, which lifts its prefill figure by up to about 4%. Decode is not affected.

## Against the baseline

- **I have no `mlx-lm` row for the 8-bit pack.** On the 6-bit pack `mlx-lm` 0.32.2 wrote 32.6 tok/s on 21 Dec with no draft model, at 4K on mixed text ([finding 87](../87_muse_glimmer15_omlx_088/README.md)).
- **A control ran first.** mlx-serve 26.12.6 on Mistral 5 Nano with a 32K mixed prompt read at 3,956.9 tok/s and wrote at 94.4. That is within 1% of its usual level. It ran at 04:45 SGT and the first Glimmer start was at 12:16 SGT, with other tests in between, so it does not vouch for the later session.

## Memory and heat

| Prompt | Peak memory | Run |
|---|---|---|
| 4K | 37.3 GiB | `58653de8e08a` |
| 32K | 37.5 GiB | `8890c3807dba` |
| 128K | 38.2 GiB | `ca048e91177b` |

- **How I counted.** A fresh server for each size and one request. App plus wired plus compressed memory from `vm_stat` once a second, less what was in use before the start.
- **Fans were held at maximum, and long prompts still throttled.** The GPU did not throttle on any 4K start. It throttled for 13.9% of the 32K start and 37.9% to 46.8% of the 128K starts in the main table. The 128K part of the cold and warm test throttled for most of its time too. So the long-prompt speeds are for a hot GPU.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.9, commit `7053ba8e`, built from the tagged source with its custom kernels. It is the newest stable release. 0.8.10rc1 is a release candidate by its own notes.
- **Weights.** [Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit) at `5edcf015`, 31.2 GiB. The 6-bit pack is [Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit) at `4d510535`.
- **Draft model.** [meta-models/Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant) at `f8417c12`, set as the DFlash draft model. It was attached on every start by the server log. Over run `9e72f313c5ac` it had 12,647 of 17,364 drafted tokens accepted, 72.8%.
- **Settings.** DFlash on with 0.8.9's own defaults, MTP off, INT8 prefill off. No line of the server logs names INT8 or A8 prefill. oMLX takes no context setting.
- **KL.** The author's, against Meta's BF16 over 81,920 tokens. Source, [BENCHMARKS.md on the pack](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit/blob/main/BENCHMARKS.md).
- **Requests.** One user, streamed, reasoning effort xhigh, 5 timed runs a cell. The model has no thinking off, so the replies are mostly reasoning text.
- **Times.** 29 Dec 2026, 05:22 to 05:38 SGT. 2 Jan 2027, 04:45 to 04:53 SGT for the control and 12:14 to 14:29 SGT for the rest.
- **Serve.** `omlx serve --model-dir MODELS --base-path SETTINGS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --no-hf-cache --headless`.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need a Mac with 64 GB of memory or more, about 45 GiB of free space, [uv](https://docs.astral.sh/uv/), git, and Xcode with its Metal toolchain.

Install the version I ran.

```bash
git clone --depth 1 --branch v0.8.9 https://github.com/jundot/omlx omlx-0.8.9
uv venv --python 3.11 omlx-env
OMLX_WITH_CUSTOM_KERNEL=1 CMAKE_ARGS="-DPython_EXECUTABLE=$PWD/omlx-env/bin/python" uv pip install --python omlx-env/bin/python ./omlx-0.8.9
```

Fetch the weights and the draft model I ran.

```bash
uvx --from huggingface_hub hf download Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit --revision 5edcf015587c42b8124163e37aad13e96d5803fa --local-dir models/glimmer-8bit
uvx --from huggingface_hub hf download meta-models/Muse-Glimmer-1.5-30B-assistant --revision f8417c127ef82fd30337acd210ea2a89c9f9f65c --local-dir models/glimmer-assistant
```

Write the model's settings. This makes a new folder, so any oMLX settings you already have stay as they are.

```bash
mkdir -p omlx-glimmer
cat > omlx-glimmer/model_settings.json <<EOF
{"version": 4, "models": {"glimmer-8bit": {"temperature": 1.0, "top_p": 0.95, "top_k": 64, "dflash_enabled": true, "dflash_draft_model": "$PWD/models/glimmer-assistant", "mtp_enabled": false, "a8_prefill_enabled": false}}}
EOF
```

Start the server.

```bash
omlx-env/bin/omlx serve --model-dir models --base-path omlx-glimmer --host 127.0.0.1 --port 8000 --max-concurrent-requests 1 --no-hf-cache --headless
```

Send one request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "glimmer-8bit", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 2048, "temperature": 1.0, "top_p": 0.95, "top_k": 64, "reasoning_effort": "xhigh"}' | python3 -m json.tool
```

- **Read the speed.** `generation_tokens_per_second` in the `usage` block is decode, by the server's own clock. Mine in this finding are by my client's clock.
- **The model thinks first.** Give it room, since a low `max_tokens` cuts it off before the answer. Send `"reasoning_effort": "low"` for a quicker reply.
- **Long prompts fill the disk.** oMLX keeps prompt cache pages under the settings folder. I capped them at 25 GB for these runs.
- **What I tried.** My own runs used the oMLX I had built and the weights I already had, with these settings. I did not run the install, fetch or settings lines as written here. They are a shorter form of my own build.
- **Expect a different figure from one short request.** My tables use prompts of 1K to 128K tokens, the middle of 5 runs, and fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **No request failed.** That is 104 rows in `rows.csv`, 16 of them warm-ups, and 105 in `cold_warm_rows.csv`, the control included.

## Check it yourself

- `rows.csv` holds every request of the main test, warm-ups marked. `runs.csv` holds the engine, build and settings.
- `cold_warm_rows.csv` holds the cold and warm test and the control. `state` is `first` for the untimed prompt, then `cold` and `warm`.
- From the top of the repository, `python3 tools/summarize.py findings/95_muse_glimmer15_8bit_omlx_089` prints the median and range of `rows.csv`.

## What I did not verify

- The KL. Both figures are the author's, measured on another machine.
- The 74.1 on DeepSWE. It is Meta's figure for its own BF16 files. Nobody has scored this pack on it.
- Whether the answers are right. I read none of the timed replies.
- The 6-bit pack at 32K and 128K on oMLX 0.8.9.
- A 96 GB or 256 GB Mac. I ran on 512 GB, and the picks rest on peak memory.
- Images, replies with no limit, and several users at once.

## Credit

oMLX is by [jundot](https://github.com/jundot). The packs are by [Xylolabs](https://huggingface.co/Xylolabs). Muse Glimmer 1.5 and its DFlash-2 draft model are by Meta. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
