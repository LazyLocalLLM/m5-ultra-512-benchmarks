# Finding 86. Muse Glimmer 1.5 30B at 6 bits writes 58.0 to 69.9 tok/s on oMLX 0.8.7, where Meta's full-size files write 37.4

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Muse Glimmer 1.5 is Meta's new 30B model. Meta's card gives it a higher score on the DeepSWE coding test than the makers' cards give any other model I have run that fits a 96 GB Mac. Its full-size files write too slowly for daily use here. A 6-bit copy that stays very close to the original is fast enough, and it peaks at about 31 GiB.

**Xylolabs' 6-bit MLX pack of Muse Glimmer 1.5 30B wrote mixed text at 69.9 tok/s with a 4K prompt on oMLX 0.8.7, with Meta's DFlash-2 draft model. A second start of the same setup wrote 58.0. That is 1.8 to 2.1 times `mlx-lm` 0.32.2 on the same pack, which wrote 32.6 with no draft model. Meta's BF16 files wrote 37.4 on oMLX the same morning and the 8-bit pack wrote 46.1. At 32K and 128K prompts the 6-bit pack wrote 52.0 and 49.2 tok/s. Its author publishes a KL of 0.0042 against Meta's BF16. Peak memory was 30.5 GiB at 4K and 32.4 GiB at 128K. Meta's card gives the model 74.1 on DeepSWE v1.1 at reasoning effort xhigh, the effort I sent. The middle of 5 runs a cell. Mac Studio M5 Ultra 512 GB, max fans, one user, 21 Dec 2026.**

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 6-bit on oMLX 0.8.7 with DFlash. Prefill on the left is 1,795.3 tok/s at 4K, 1,843.8 at 32K and 1,572.9 at 128K. Decode on the right is 69.9 tok/s at 4K, 52.0 at 32K and 49.2 at 128K. Each side has its own scale.](chart_mixed.png)

The chart shows the mixed text rows of the 6-bit pack. Each side has its own scale.

## Prefill and decode at a glance

ELI5: One cell for each test. Prefill is how fast the prompt was read and decode is how fast the reply was written, both from the same requests.

Xylolabs 6-bit, a tier C pack, replies of 512 tokens.

| Prompt | Effort xhigh (own sampler, mixed text) | Effort xhigh (own sampler, code) | Effort xhigh (greedy, code) |
|---|---|---|---|
| **4K** (`4,096`) | Prefill: 1,795.3 tok/s<br>Decode: 69.9 tok/s<br>n = 5 | Prefill: 1,793.5 tok/s<br>Decode: 74.4 tok/s<br>n = 5 | Prefill: 1,785.8 tok/s<br>Decode: 100.4 tok/s<br>n = 5 |
| **32K** (`32,768`) | Prefill: 1,843.8 tok/s<br>Decode: 52.0 tok/s<br>n = 5 | Prefill: 1,834.3 tok/s<br>Decode: 62.4 tok/s<br>n = 5 | Prefill: 1,830.8 tok/s<br>Decode: 39.6 tok/s<br>n = 5 |
| **128K** (`131,072`) | Prefill: 1,572.9 tok/s<br>Decode: 49.2 tok/s<br>n = 5 | Prefill: 1,571.8 tok/s<br>Decode: 51.8 tok/s<br>n = 5 | Prefill: 1,574.4 tok/s<br>Decode: 21.6 tok/s<br>n = 5 |

The same pack at reasoning effort low.

| Prompt | Effort low (own sampler, mixed text) | Effort low (own sampler, code) |
|---|---|---|
| **4K** (`4,096`) | Prefill: 1,801.9 tok/s<br>Decode: 51.9 tok/s<br>n = 5 | Prefill: 1,777.7 tok/s<br>Decode: 71.2 tok/s<br>n = 5 |

Replies of up to 2,048 tokens.

| Prompt | Effort xhigh (greedy, code) |
|---|---|
| **1K** (`1,024`) | Prefill: 1,405.8 tok/s<br>Decode: 101.0 tok/s<br>n = 5 |
| **4K** (`4,096`) | Prefill: 1,783.2 tok/s<br>Decode: 65.2 tok/s<br>n = 5 |

- Each figure is the middle of 5 timed runs. Greedy is temperature 0. The own sampler is the one on Meta's card, temperature 1.0, top-p 0.95 and top-k 64.
- **Two starts carry the table.** Run `88158b330f9b` holds 4K, 32K and the long replies. Run `6697fbcc2466` holds 128K and the effort low cells. oMLX's prompt cache grew by about 114 GiB over the 128K cells, so I cleared it between the two.
- **A second start at 4K wrote 58.0 tok/s on mixed text,** run `95b9c3488b05`, range 51.7 to 92.3. The table's start wrote 69.9, range 62.9 to 83.5. Treat the 4K mixed figure as 58.0 to 69.9.
- **Greedy code fell as the prompt grew,** 100.4, 39.6 and 21.6 tok/s at 4K, 32K and 128K. The cells with Meta's sampler fell far less. The server log shows the drafts were still accepted at 128K, 66.8% to 83.0% of them in 125 to 178 passes a reply. Each pass took about 0.15 s, against about 0.05 s on the sampled 128K replies. So the passes were slower, not the guesses worse. I did not find why.
- **128K mixed text is 49.2 tok/s,** range 42.5 to 50.9. The first token of a 128K reply came after about 78.4 s.

## Three sizes of one model

ELI5: A smaller copy has less to read for every word, so it writes faster. The cost is that it drifts from the original. KL measures that drift, and lower is closer.

Mixed text, 4K prompt, 512-token replies, effort xhigh, DFlash on, all on 21 Dec 2026.

| Copy | Size on disk | Published KL | Prefill | Decode | Times BF16 |
|---|---|---|---|---|---|
| Meta's BF16, run `6ae62eb30578` | 55.5 GiB | original | 1,545.2 tok/s | 37.4 tok/s | 1.00 |
| Xylolabs 8-bit, tier C, run `f6f09f3b8244` | 31.2 GiB | 0.0012 | 1,837.7 tok/s | 46.1 tok/s | 1.23 |
| Xylolabs 6-bit, tier C, run `95b9c3488b05` | 24.7 GiB | 0.0042 | 1,780.6 tok/s | 58.0 tok/s | 1.55 |
| Xylolabs 6-bit, tier C, run `88158b330f9b` | 24.7 GiB | 0.0042 | 1,795.3 tok/s | 69.9 tok/s | 1.87 |

- **Each multiple is that row's decode over BF16's.** 46.1 / 37.4 = 1.23. 58.0 / 37.4 = 1.55. 69.9 / 37.4 = 1.87.
- **The 8-bit pack had one start of 5 runs,** range 36.2 to 61.8 tok/s. Its peak was 38.9 GiB through that test.
- **BF16 ranged from 33.4 to 47.2 tok/s.** That overlaps the 8-bit range, so read the 1.23 loosely.
- **Tier C is my own download label.** It means a repack by someone who is neither the model's maker nor the engine's author. I run one only when no maker or engine-author pack will do. Here Meta's INT4 and NVFP4 files use a packed layout that I found no reader for in oMLX 0.8.7's source, and I did not try to load them. mlx-community's two packs publish no KL.
- **The KL figures are the author's.** Xylolabs measured both packs against Meta's BF16 at `4bc2b405` on an NVIDIA GB10, over 160 chunks of 512 tokens, which is 81,920 tokens of WikiText-2, chat and held-out text. Source, [BENCHMARKS.md on the pack](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit/blob/main/BENCHMARKS.md).

## The draft model does most of the work

ELI5: DFlash-2 is a small helper model from Meta that guesses several tokens ahead. The big model checks the guesses in one pass and keeps the right ones.

| 6-bit pack, tier C, mixed text, 4K | Prefill | Decode | Range | Times `mlx-lm` |
|---|---|---|---|---|
| `mlx-lm` 0.32.2 on MLX 0.32.5, no draft model, run `5d88699a9f8a` | 2,076.5 tok/s | 32.6 tok/s | 32.4 to 32.7 | 1.00 |
| oMLX 0.8.7, DFlash off, run `3c4f03144232` | 1,787.6 tok/s | 28.2 tok/s | 28.1 to 30.4 | 0.87 |
| oMLX 0.8.7, DFlash on, run `95b9c3488b05` | 1,780.6 tok/s | 58.0 tok/s | 51.7 to 92.3 | 1.78 |
| oMLX 0.8.7, DFlash on, run `88158b330f9b` | 1,795.3 tok/s | 69.9 tok/s | 62.9 to 83.5 | 2.14 |

- **`mlx-lm` is the baseline.** It is Apple's own reference server and it read the same 6-bit files. Each multiple is that row's decode over its 32.6. 28.2 / 32.6 = 0.87. 58.0 / 32.6 = 1.78. 69.9 / 32.6 = 2.14.
- **On code at 4K, oMLX with DFlash is 2.3 times `mlx-lm` with Meta's sampler and 3.1 times on greedy.** 74.4 / 32.4 = 2.30 and 100.4 / 32.8 = 3.06.
- **DFlash on is 2.1 to 2.5 times DFlash off on oMLX.** 58.0 / 28.2 = 2.06 and 69.9 / 28.2 = 2.48.
- **`mlx-lm` ran at its defaults,** 4K only, one start. I did not give it a draft model.
- **Its replies are sound.** On a later start it answered two test questions correctly. It returns the reasoning inside the reply text, with the model's channel markers left in.
- **The server log shows the draft model attached on every DFlash start.** Over run `88158b330f9b` it accepted 27,068 of 34,884 drafted tokens, 77.6%, and wrote 3.8 tokens a pass. Over the 128K start it accepted 67.6% and wrote 2.8.
- **oMLX packs the draft model to 4 bits when it loads it.** That is its default, and I left it on.

## The model always reasons

ELI5: Some models let you switch thinking off. This one only lets you turn it down.

- **There is no thinking off.** The chat template takes reasoning effort low, medium, high or xhigh, and xhigh is the default.
- **Every timed reply was reasoning text.** At a 512-token limit the model was still thinking when it stopped, at both efforts.
- **Effort low wrote 51.9 tok/s on 4K mixed text.** That was a third start. Two xhigh starts already differ, 58.0 and 69.9, so I cannot say the effort changed the speed.
- **My repeat test has no result.** It compares 64-token answers, and those held only reasoning.

## Memory and heat

| Prompt | Peak memory | Run |
|---|---|---|
| 4K | 30.5 GiB | `da4324c060a5` |
| 32K | 31.6 GiB | `62ab18fcf34c` |
| 128K | 32.4 GiB | `efb31377be91` |

- **How I counted.** A fresh server for each size and one request. App plus wired plus compressed memory from `vm_stat` once a second, less the 24.6 to 24.7 GiB in use before each start.
- **The growth is 0.016 GiB for every 1K tokens of prompt.**
- **Through a whole 4K start the peak was 31.2 GiB,** run `95b9c3488b05`, with a warm-up, 5 timed runs and two test questions on one server. The 8-bit pack peaked at 38.9 GiB the same way.
- **Fans were held at maximum.** The GPU did not throttle in any start.

## The setup

- **Engine.** [oMLX](https://github.com/jundot/omlx) 0.8.7, commit `70b48f6a`, the newest stable release, built from the tagged source with its custom kernels.
- **Weights, tier C.** [Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit) at `4d510535`, 24.7 GiB, and [Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit) at `5edcf015`, 31.2 GiB. Group size 64, vision weights left in BF16. Hugging Face had not finished its security scan of either when I ran them. The files are safetensors and JSON, and the chat template is byte for byte Meta's.
- **Reference.** [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) at `4bc2b405`, BF16, 55.5 GiB.
- **Draft model.** [meta-models/Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant) at `f8417c12`, 5.2 GiB, set as the DFlash draft model.
- **Settings.** DFlash on, verify mode and draft packing at oMLX's defaults, MTP off, INT8 prefill off. oMLX takes no context setting.
- **The pack's card documents `mlx-vlm`, not oMLX.** The DFlash setup is oMLX's own documented path for this model family.
- **Requests.** One user, streamed, reasoning effort sent with every request, 5 timed runs a cell after a warm-up. The server counted 0 cached tokens on every timed prompt.
- **Baseline.** [mlx-lm](https://github.com/ml-explore/mlx-lm) 0.32.2 on MLX 0.32.5, `mlx_lm.server --model WEIGHTS --host 127.0.0.1 --port PORT`, the same 6-bit files.
- **Times.** 21 Dec 2026, 04:25 to 06:28 SGT.
- **Serve.** `omlx serve --model-dir MODELS --base-path SETTINGS --host 127.0.0.1 --port PORT --max-concurrent-requests 1 --no-hf-cache --headless`.

## Run it yourself

ELI5: Copy these lines into Terminal one block at a time. You need a Mac with 48 GB of memory or more, about 35 GiB of free space, [uv](https://docs.astral.sh/uv/), git, and Xcode with its Metal toolchain.

Install the version I ran.

```bash
git clone --depth 1 --branch v0.8.7 https://github.com/jundot/omlx omlx-0.8.7
uv venv --python 3.11 omlx-env
OMLX_WITH_CUSTOM_KERNEL=1 CMAKE_ARGS="-DPython_EXECUTABLE=$PWD/omlx-env/bin/python" uv pip install --python omlx-env/bin/python ./omlx-0.8.7
```

Fetch the weights and the draft model I ran.

```bash
uvx --from huggingface_hub hf download Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit --revision 4d5105356f266aca3e8eef09b864081a5dd24014 --local-dir models/glimmer-6bit
uvx --from huggingface_hub hf download meta-models/Muse-Glimmer-1.5-30B-assistant --revision f8417c127ef82fd30337acd210ea2a89c9f9f65c --local-dir models/glimmer-assistant
```

Write the model's settings. This makes a new folder, so any oMLX settings you already have stay as they are.

```bash
mkdir -p omlx-glimmer
cat > omlx-glimmer/model_settings.json <<EOF
{"version": 4, "models": {"glimmer-6bit": {"temperature": 1.0, "top_p": 0.95, "top_k": 64, "dflash_enabled": true, "dflash_draft_model": "$PWD/models/glimmer-assistant", "mtp_enabled": false, "a8_prefill_enabled": false}}}
EOF
```

Start the server.

```bash
omlx-env/bin/omlx serve --model-dir models --base-path omlx-glimmer --host 127.0.0.1 --port 8000 --max-concurrent-requests 1 --no-hf-cache --headless
```

Send one request from a second Terminal window.

```bash
curl -s http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' -d '{"model": "glimmer-6bit", "messages": [{"role": "user", "content": "Write a Python function that merges two sorted lists, with tests."}], "max_tokens": 2048, "temperature": 1.0, "top_p": 0.95, "top_k": 64, "reasoning_effort": "xhigh"}' | python3 -m json.tool
```

- **Read the speed.** `generation_tokens_per_second` in the `usage` block is decode, by the server's own clock. Mine in this finding are by my client's clock.
- **The model thinks first.** Give it room, since a low `max_tokens` cuts it off before the answer. Send `"reasoning_effort": "low"` for a quicker reply.
- **Long prompts fill the disk.** oMLX keeps prompt cache pages under the settings folder. They grew by about 114 GiB over eighteen 128K requests here, 15 timed and 3 warm-ups.
- **What I tried.** My own runs used the oMLX I had built and the weights I already had, with these settings. I did not run the install, fetch or settings lines as written here. They are a shorter form of my own build.
- **Expect a different figure from one short request.** My tables use prompts of 1K to 128K tokens, the middle of 5 runs, and fans held at maximum.

## How I measured

- **Decode** is tokens written less one, over the time from the first streamed piece to the last, by my client's clock.
- **Prefill** is the prompt's tokens, as the server counted them, over the time to the first token.
- **Every row is good.** 131 of 131 speed rows, which is 110 timed runs and 21 warm-ups.

## Check it yourself

- `rows.csv` holds every speed request, warm-ups marked. `runs.csv` holds the engine, build and settings.
- From the top of the repository, `python3 tools/summarize.py findings/86_muse_glimmer15_6bit_omlx_087` prints the median and range.

## What I did not verify

- The KL. Both figures are the author's, measured on another machine. They are over 512-token chunks, so nothing here measures drift at a 32K or 128K prompt.
- The 74.1 on DeepSWE. It is Meta's figure for its own BF16 files. Nobody has scored the 6-bit pack on it.
- Whether the answers are right. I read none of the timed replies.
- The first long request after a start. In my memory run, one 128K request with no warm-up wrote 17.3 tok/s, against 49.2 for the timed runs that followed a warm-up.
- Images. The model takes them and I sent text only.
- Replies with no limit, and several users at once.

## Credit

oMLX is by [jundot](https://github.com/jundot). `mlx-lm` is by Apple's MLX team. The 6-bit and 8-bit packs are by [Xylolabs](https://huggingface.co/Xylolabs). Muse Glimmer 1.5 and its DFlash-2 draft model are by Meta. If I have set anything up wrong, [open an issue](https://github.com/LazyLocalLLM/m5-ultra-512-benchmarks/issues) and I will rerun it.

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
