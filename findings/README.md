# Findings

By Loaf (LazyLocalLLM). Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.

ELI5: Each finding is one question and one report. Newest first. Click a title for the full report and the raw rows. The best speed of each model is on the [front page](../README.md).

## 97. [Muse Glimmer 1.5 30B on eight engines, Splash and mlx-serve write fastest on Meta's own weights](97_muse_glimmer15_eight_engines)

Runs of 2 Jan 2027. On Meta's own BF16 weights and new mixed text, Splash 1.9.3 wrote Muse Glimmer 1.5 30B at 87.8, 44.8 and 50.9 tok/s with 4K, 32K and 128K prompts, and mlx-serve 27.1.1 at 76.7, 55.9 and 46.7. The third of five engines wrote 48.1, 33.9 and 30.3. At 128K the top two are too close to call. On smaller packs, oMLX 0.8.9 wrote 88.1, 54.2 and 51.1 on an 8-bit copy, and Muse Inference 0.1.0rc7, a pre-release, wrote 64.5, 55.0 and 44.2 in 20.9 GiB or less. The two groups ran different weights, so they are not one race. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 2 Jan 2027.

<details>
<summary>Chart</summary>

![Table chart of Muse Glimmer 1.5 30B on eight engines, cold prefill and decode at 4K, 32K and 128K, sorted by decode at 128K. Splash 1.9.3, prefill 1,835.0, 1,824.2 and 1,587.7 tok/s, decode 87.8, 44.8 and 50.9 tok/s, 70.4 GiB peak memory at 128K. mlx-serve 27.1.1, prefill 1,835.8, 1,962.5 and 1,702.8 tok/s, decode 76.7, 55.9 and 46.7 tok/s, 65.4 GiB peak memory at 128K. oMLX 0.8.9, prefill 1,622.2, 1,820.5 and 1,587.6 tok/s, decode 48.1, 33.2 and 30.3 tok/s, 62.8 GiB peak memory at 128K. Ciru RCS beta.47, prefill 2,044.3, 1,901.3 and 1,409.9 tok/s, decode 48.1, 33.9 and 29.4 tok/s, 65.5 GiB peak memory at 128K. TensorFold 1.5.2, prefill 1,522.3, 1,677.9 and 1,235.2 tok/s, decode 46.9, 28.4 and 19.9 tok/s, 68.5 GiB peak memory at 128K. oMLX 0.8.9, 8-bit, prefill 2,016.0, 2,108.6 and 1,734.3 tok/s, decode 88.1, 54.2 and 51.1 tok/s, 39.0 GiB peak memory at 128K. Rapid-MLX 1.2.7, 4-bit, prefill 1,850.6, 1,928.0 and 1,630.7 tok/s, decode 68.5, 55.1 and 49.7 tok/s, 58.7 GiB peak memory at 128K. Muse Inference 0.1.0rc7, INT4, prefill 2,221.8, 2,135.3 and 1,692.6 tok/s, decode 64.5, 55.0 and 44.2 tok/s, 20.9 GiB peak memory at 128K. botdev-metal 0.15.3, INT4, prefill 1,645.2, 1,386.1 and 787.2 tok/s, decode 54.1, 34.1 and 21.6 tok/s, 32.5 GiB peak memory at 128K.](97_muse_glimmer15_eight_engines/chart_mixed.png)

</details>

## 96. [Mistral 5 Nano on eight engines, TensorFold 1.5.2 is fastest on Mistral's own weights at 113.8 to 125.2 tok/s](96_mistral5_nano_eight_engines)

Runs of 2 Jan 2027. On Mistral's own weights and new mixed text, TensorFold 1.5.2 read and wrote fastest of five engines at every prompt size. It wrote Mistral 5 Nano at 125.2, 113.8 and 118.0 tok/s with 4K, 32K and 128K prompts and read them at 6,176.7, 6,782.1 and 5,959.0. MTPLX 3.2.1 wrote second fastest, at 116.2, 102.0 and 96.2. Three more engines ran smaller or changed packs, where Splash 1.9.3 led at 176.3, 181.9 and 161.5 tok/s. The two groups ran different weights, so they are not one race. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 2 Jan 2027.

<details>
<summary>Chart</summary>

![Table chart of Mistral 5 Nano on eight engines, cold prefill and decode at 4K, 32K and 128K, sorted by decode at 128K. TensorFold 1.5.2, prefill 6,176.7, 6,782.1 and 5,959.0 tok/s, decode 125.2, 113.8 and 118.0 tok/s, 65.8 GiB peak memory at 128K. MTPLX 3.2.1, prefill 5,187.2, 5,469.8 and 5,152.4 tok/s, decode 116.2, 102.0 and 96.2 tok/s, 76.2 GiB peak memory at 128K. botdev-metal 0.15.3, prefill 3,737.9, 5,617.8 and 5,668.4 tok/s, decode 94.7, 88.4 and 89.4 tok/s, 76.6 GiB peak memory at 128K. mlx-serve 27.1.1, prefill 4,252.3, 3,861.2 and 3,611.3 tok/s, decode 96.3, 98.7 and 83.5 tok/s, 72.2 GiB peak memory at 128K. Ciru RCS beta.47, prefill 3,501.1, 3,135.4 and 2,246.2 tok/s, decode 95.7, 91.2 and 80.8 tok/s, 80.6 GiB peak memory at 128K. Splash 1.9.3, prefill 7,524.8, 8,164.4 and 8,136.7 tok/s, decode 176.3, 181.9 and 161.5 tok/s, 62.6 GiB peak memory at 128K. Strata 0.2.49, prefill 3,152.8, 3,145.0 and 2,903.9 tok/s, decode 136.6, 135.1 and 124.6 tok/s, 65.4 GiB peak memory at 128K. oMLX 0.8.9, prefill 4,990.4, 5,294.5 and 5,091.4 tok/s, decode 126.2, 129.0 and 121.5 tok/s, 62.8 GiB peak memory at 128K.](96_mistral5_nano_eight_engines/chart_mixed.png)

</details>

## 95. [Muse Glimmer 1.5 30B at 8 bits writes 67.7 to 141.9 tok/s on oMLX 0.8.9, fast enough to replace the 6-bit copy](95_muse_glimmer15_8bit_omlx_089)

Runs of 29 Dec 2026 and 2 Jan 2027. Xylolabs' 8-bit MLX pack of Muse Glimmer 1.5 30B wrote mixed text at 67.7 to 141.9 tok/s over five starts of oMLX 0.8.9, with a 4K prompt and Meta's DFlash-2 draft model. My full test wrote 91.3 tok/s at 4K, 63.8 at 32K and 54.4 at 128K. The author's KL against Meta's BF16 is 0.0012 for this pack and 0.0042 for the 6-bit pack it replaces. Peak memory was 37.3 GiB at 4K and 38.2 GiB at 128K. The middle of 5 runs a cell. Mac Studio M5 Ultra 512 GB, max fans, one user, 29 Dec 2026 and 2 Jan 2027.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 8-bit on oMLX 0.8.9 with DFlash. Prefill on the left is 1,985.6 tok/s at 4K, 2,062.8 at 32K and 1,702.8 at 128K. Decode on the right is 91.3 tok/s at 4K, 63.8 at 32K and 54.4 at 128K. Each side has its own scale.](95_muse_glimmer15_8bit_omlx_089/chart_mixed.png)

</details>

## 94. [Mistral 5 Flash 422B writes 34.6 to 37.1 tok/s on the mlx-serve 27.1.1 pre-release, ahead of botdev-metal and Ciru on exact weights](94_mistral5_flash_three_engines)

Runs of 30 and 31 Dec 2026. With exact weights and new mixed text, mlx-serve 27.1.1 pre-release wrote Mistral 5 Flash 422B at 37.1, 36.0 and 34.6 tok/s with 4K, 32K and 128K prompts. botdev-metal 0.13.4 wrote at 35.6, 33.6 and 30.6 and Ciru RCS beta.41 at 28.8, 30.3 and 27.8. mlx-serve also read 4K and 32K prompts fastest, at 1,574.7 and 1,554.4 tok/s. At 128K botdev-metal read fastest, 1,540.9 against 1,388.9 for mlx-serve and 851.3 for Ciru. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, 30 and 31 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text on new prompts, Mistral 5 Flash 422B with exact weights at 4K, 32K and 128K. mlx-serve 27.1.1 pre-release, prefill 1,574.7, 1,554.4 and 1,388.9 tok/s, decode 37.1, 36.0 and 34.6 tok/s. botdev-metal 0.13.4, prefill 988.8, 1,497.2 and 1,540.9 tok/s, decode 35.6, 33.6 and 30.6 tok/s. Ciru RCS beta.41, prefill 1,251.5, 1,148.5 and 851.3 tok/s, decode 28.8, 30.3 and 27.8 tok/s. Each side has its own scale.](94_mistral5_flash_three_engines/chart_mixed.png)

</details>

## 93. [MTPLX 3.2.1 reads Mistral 5 Nano prompts 1.3 to 1.9 times as fast as mlx-serve 26.12.6, and the 3.2.0 memory fault is gone in my tests](93_mistral5_nano_mtplx_320)

Runs of 29 and 30 Dec 2026. On new mixed text, MTPLX 3.2.1 read Mistral 5 Nano prompts at 5,325.3, 5,409.3 and 5,075.0 tok/s with 4K, 32K and 128K prompts, and mlx-serve 26.12.6 at 4,069.7, 3,977.3 and 2,700.4. 5,075.0 / 2,700.4 = 1.9 at 128K. MTPLX wrote at 102.0, 97.5 and 95.0 tok/s and mlx-serve at 98.4, 94.9 and 85.1. None of MTPLX's 63 requests failed. Version 3.2.0 had a memory fault on this model, issue 833, and it is gone in my tests of 3.2.1. MTPLX ran its author's Optimized Quality pack and mlx-serve ran Mistral's own files. The middle of 5 runs a cell, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, MTPLX on 30 Dec and mlx-serve on 29 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text on new prompts, Mistral 5 Nano, mlx-serve 26.12.6 against MTPLX 3.2.1. Prefill on the left is 4,069.7 and 5,325.3 tok/s at 4K, 3,977.3 and 5,409.3 at 32K, 2,700.4 and 5,075.0 at 128K. Decode on the right is 98.4 and 102.0 tok/s at 4K, 94.9 and 97.5 at 32K, 85.1 and 95.0 at 128K. Each side has its own scale. MTPLX ran 30 Dec and mlx-serve 29 Dec 2026.](93_mistral5_nano_mtplx_320/chart_mixed.png)

</details>

## 92. [Ciru leads RealMark on DeepSeek V4.1 Flash 1214, six engines doing agent work](92_dsv41_1214_realmark)

Runs of 27 to 29 Dec 2026. Ciru RCS beta.39 scored 2,188.1 overall, then botdevhq's fork of mlx-serve 1,962.7, SiOQ `cc9ffec7` 1,958.4, mlx-serve 26.12.6 1,914.5, TensorFold 1.5.0 1,860.7 and oMLX 0.8.9 1,712.1. With 4 agents Ciru finished 45.9 words a second and the fork 34.1, a 35% lead. These scores are my own cut of RealMark 1.1.0. They leave out repeats where the model slipped or ran out of time. Same weights as DeepSeek's release, 1, 2 and 4 agents, 5 repeats a level. Mac Studio M5 Ultra 512 GB, max fans, thinking off, 27 to 29 Dec 2026.

<details>
<summary>Chart</summary>

![RealMark scores, repeats with a model slip left out. Overall, Ciru RCS beta.39 2,188.1, botdevhq fork 1,962.7, SiOQ 1,958.4, mlx-serve 26.12.6 1,914.5, TensorFold 1.5.0 1,860.7, oMLX 0.8.9 1,712.1. With 4 agents, Ciru 2,529.1, botdevhq fork 2,201.2, SiOQ 2,158.7, mlx-serve 2,114.6, TensorFold 2,041.3, oMLX 1,951.2.](92_dsv41_1214_realmark/realmark.png)

</details>

## 91. [DeepSeek V4.1 Flash 1214 on six engines, cold and warm prompts, and a correction to my Ciru prefill figures](91_dsv41_1214_cold_and_warm)

Runs of 27 and 28 Dec 2026. A correction. The Ciru RCS prefill figures in findings 84, 85, 89 and 90 came from text the Mac had just read. I reran six engines on new text (cold) and on the same text again (warm). At a 32K code prompt, mlx-serve 26.12.6 read 4,673.0 cold and 4,958.7 warm tok/s, botdevhq's fork botdev.12 4,197.9 and 4,323.0, TensorFold 1.4.10 3,819.4 and 3,879.0, SiOQ `cc9ffec7`, an unreleased branch, 3,496.0 and 3,579.1, oMLX 0.8.9 3,469.9 and 3,759.5, and Ciru RCS beta.39 with INT8 off 2,247.5 and 4,768.1. The page also has a table of how each engine reads a prompt. The middle of 5 prompts, one start for each engine and size. Mac Studio M5 Ultra 512 GB, max fans, one user, thinking off.

<details>
<summary>Chart</summary>

![Cold prefill in tok/s, six engines, each prompt size sorted fastest first. 4K, mlx-serve 3,589.8, botdevhq fork 3,472.5, TensorFold 2,562.7, SiOQ 2,249.0, oMLX 1,785.5, Ciru 1,464.4. 32K, mlx-serve 4,673.0, botdevhq fork 4,197.9, TensorFold 3,819.4, SiOQ 3,496.0, oMLX 3,469.9, Ciru 2,247.5. 128K, botdevhq fork 4,852.8, mlx-serve 4,817.7, TensorFold 3,977.6, oMLX 3,895.5, Ciru 3,420.3, SiOQ 3,191.7.](91_dsv41_1214_cold_and_warm/slide_cold_prefill.png)

</details>

## 90. [SiOQ v0.9.8 writes DeepSeek V4.1 Flash 1214 at 81.2, 80.0 and 78.8 tok/s with 4K, 32K and 128K prompts, second to Ciru RCS at every size](90_dsv41_1214_sioq_098)

Runs of 22 Dec 2026. On mixed text with DeepSeek's sampler, SiOQ v0.9.8 at `e0987c7d`, a tag on gilby's fork of TensorFold, wrote 81.2, 80.0 and 78.8 tok/s with 4K, 32K and 128K prompts. Ciru RCS beta.34 wrote 86.1, 84.3 and 83.9, and TensorFold main `2f2833be` wrote 80.7, 76.3 and 74.9. 86.1 - 80.7 = 5.4, so 5.4 tok/s covers the top three at 4K. Against SiOQ `5747778c` it is 0.96 times at 4K and 1.07 times at 32K and 128K. Prefill 2,304.8, 3,560.0 and 3,563.2 tok/s. 8 users total 111.5 tok/s. Peak memory 339.8 GiB through the 128K start. Speed only, no answer grading. The middle of 5 runs. Max fans. 22 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, six engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, TensorFold main 2,745.5, oMLX 2,487.6, SiOQ 2,304.8. At 32K Ciru 4,716.6, TensorFold main 4,560.2, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, SiOQ 3,560.0. At 128K TensorFold main 4,916.9, Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, SiOQ 3,563.2. Decode in tok/s. At 4K Ciru 86.1, SiOQ 81.2, TensorFold main 80.7, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, SiOQ 80.0, TensorFold main 76.3, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, SiOQ 78.8, TensorFold main 74.9, botdevhq fork 69.7, oMLX 60.0, mlx-serve 59.6.](90_dsv41_1214_sioq_098/chart_state_mixed.png)

</details>

## 89. [TensorFold 1.4.9 reads DeepSeek V4.1 Flash 1214 prompts 2.0 to 2.4 times as fast as 1.4.5, and the unreleased main commit 2f2833be reads a 128K prompt at 4,916.9 tok/s](89_dsv41_1214_tensorfold_149_main)

Runs of 24 Dec 2026. On mixed text with DeepSeek's sampler, TensorFold 1.4.9 read prompts at 2,358.8, 3,581.1 and 3,639.6 tok/s at 4K, 32K and 128K, against 1,173.6, 1,522.0 and 1,519.4 on 1.4.5 the same night. 3,639.6 / 1,519.4 = 2.4. The unreleased main commit `2f2833be` read them at 2,745.5, 4,560.2 and 4,916.9. Decode at 4K was 80.7 (main), 81.0 (1.4.9) and 71.0 (1.4.5) tok/s, with overlapping ranges. With 8 users the totals were 105.6, 94.4 and 69.4 tok/s. Peak memory through a 128K start was 342.7, 331.5 and 319.9 GiB. DeepSeek's own weights, so no KL. The middle of 5 runs. Max fans. 24 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, seven engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, TensorFold main 2,745.5, oMLX 2,487.6, TensorFold 1.4.9 2,358.8, SiOQ 2,023.6. At 32K Ciru 4,716.6, TensorFold main 4,560.2, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, TensorFold 1.4.9 3,581.1, SiOQ 3,210.4. At 128K TensorFold main 4,916.9, Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, TensorFold 1.4.9 3,639.6, SiOQ 3,255.3. Decode in tok/s. At 4K Ciru 86.1, SiOQ 84.6, TensorFold 1.4.9 81.0, TensorFold main 80.7, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, TensorFold main 76.3, TensorFold 1.4.9 75.7, SiOQ 74.9, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, TensorFold main 74.9, SiOQ 73.5, TensorFold 1.4.9 70.8, botdevhq fork 69.7, oMLX 60.0, mlx-serve 59.6.](89_dsv41_1214_tensorfold_149_main/chart_state_mixed.png)

</details>

## 88. [Mistral 5 Nano writes 96.6 tok/s on mlx-serve 26.12.6, and 55.9 with its drafting switched off](88_mistral5_nano_mlxserve_26126)

Runs of 23 Dec 2026. Mistral's own files of Mistral 5 Nano Preview wrote mixed text at 96.6, 94.3 and 83.3 tok/s on mlx-serve 26.12.6 at its defaults, with 4K, 32K and 128K prompts. With all drafting off, `--no-pld --no-mtp`, they wrote 55.9, 54.0 and 50.9. 96.6 / 55.9 = 1.7. Prefill was the same either way, about 4,200 tok/s at 4K. `--no-pld` alone changed nothing I could measure. The server log shows prompt lookup still drafting inside the MTP path. Peak memory 101.5 GiB through a start. The maker's weights, so no KL. The middle of 5 runs. Stock fans. 23 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Mistral 5 Nano on mlx-serve 26.12.6, no drafting against defaults. Prefill on the left is 4,119.0 and 4,222.6 tok/s at 4K, 3,948.9 and 3,955.7 at 32K, 2,686.5 and 2,685.0 at 128K. Decode on the right is 55.9 and 96.6 tok/s at 4K, 54.0 and 94.3 at 32K, 50.9 and 83.3 at 128K. Each side has its own scale.](88_mistral5_nano_mlxserve_26126/chart_mixed.png)

</details>

## 87. [Muse Glimmer 1.5 30B at 6 bits writes 78.4 to 82.5 tok/s on oMLX 0.8.8, where 0.8.7 wrote 56.9 the same hour](87_muse_glimmer15_omlx_088)

Runs of 22 Dec 2026. Xylolabs' 6-bit MLX pack of Muse Glimmer 1.5 30B wrote mixed text at 82.5 and 78.4 tok/s on two starts of oMLX 0.8.8 at a 4K prompt, with Meta's DFlash-2 draft model. oMLX 0.8.7 wrote 56.9 on the same pack and prompts the same hour. 58.4 at 32K and 52.0 at 128K. The 8-bit pack wrote 48.1 and 63.6 on two 0.8.8 starts, so it does not hold 50. KL 0.0042 and 0.0012 against Meta's BF16 by the packs' author. Peak memory 30.6 GiB at 4K and 35.2 GiB at 128K. The middle of 5 runs. Max fans, no throttling. 22 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 6-bit on oMLX 0.8.8 with DFlash. Prefill on the left is 1,827.9 tok/s at 4K, 1,904.1 at 32K and 1,617.1 at 128K. Decode on the right is 78.4 tok/s at 4K, 58.4 at 32K and 52.0 at 128K. Each side has its own scale.](87_muse_glimmer15_omlx_088/chart_mixed.png)

</details>

## 86. [Muse Glimmer 1.5 30B at 6 bits writes 58.0 to 69.9 tok/s on oMLX 0.8.7, where Meta's full-size files write 37.4](86_muse_glimmer15_6bit_omlx_087)

Runs of 21 Dec 2026. Xylolabs' 6-bit MLX pack of Muse Glimmer 1.5 30B on oMLX 0.8.7 with Meta's DFlash-2 draft model wrote mixed text at 69.9 tok/s at a 4K prompt, 58.0 on a second start, 52.0 at 32K and 49.2 at 128K. Meta's BF16 files wrote 37.4 the same morning and the 8-bit pack 46.1. mlx-lm 0.32.2 wrote 32.6 on the same 6-bit pack with no draft model. KL 0.0042 against Meta's BF16 by the pack's author. Peak memory 30.5 GiB at 4K and 32.4 GiB at 128K. Meta's card gives the model 74.1 on DeepSWE v1.1. The middle of 5 runs. Max fans, no throttling. 21 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Muse Glimmer 1.5 30B 6-bit on oMLX 0.8.7 with DFlash. Prefill on the left is 1,795.3 tok/s at 4K, 1,843.8 at 32K and 1,572.9 at 128K. Decode on the right is 69.9 tok/s at 4K, 52.0 at 32K and 49.2 at 128K. Each side has its own scale.](86_muse_glimmer15_6bit_omlx_087/chart_mixed.png)

</details>

## 85. [Three engine updates on DeepSeek V4.1 Flash 1214. TensorFold 1.4.5 is faster at 128K, and botdevhq's mlx-serve fork with DSpark drafts on writes faster than stock mlx-serve as run without them](85_dsv41_1214_updates_1218)

Runs of 18 Dec 2026. On mixed text with DeepSeek's sampler at a 128K prompt, the six engines wrote, first to last, Ciru RCS beta.34 83.9, SiOQ `5747778c` 73.5, botdevhq/mlx-serve `botdev.4` 69.7, TensorFold 1.4.5 68.3, oMLX 0.8.5 60.0 and mlx-serve 26.12.4 59.6 tok/s. Ciru is an unreleased build from finding 84. The fork, at its pack card's settings with DSpark drafts on, wrote 1.16 times stock mlx-serve on mixed text at 32K and 1.11 to 1.18 times on code at 4K. Stock ran in finding 82 at its defaults, which leave DSpark off, so part of that gap may be DSpark and not the fork's code. The fork read prompts 1.01 to 1.04 times as fast, at up to 4,626.8 tok/s, second only to Ciru. TensorFold 1.4.5 wrote 1.11 to 1.28 times 1.4.2 at 128K and about the same elsewhere. SiOQ `5747778c` matched `2f5b8c1e` within 0.91 to 1.08. The middle of 5 runs. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 18 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, six engines, each prompt size sorted fastest first. Prefill in tok/s. At 4K Ciru 3,865.9, botdevhq fork 3,393.5, mlx-serve 3,368.5, oMLX 2,487.6, SiOQ 2,023.6, TensorFold 1,173.7. At 32K Ciru 4,716.6, botdevhq fork 4,527.7, mlx-serve 4,424.4, oMLX 3,909.6, SiOQ 3,210.4, TensorFold 1,521.7. At 128K Ciru 4,731.5, botdevhq fork 4,608.5, mlx-serve 4,420.8, oMLX 3,973.9, SiOQ 3,255.3, TensorFold 1,519.1. Decode in tok/s. At 4K Ciru 86.1, SiOQ 84.6, TensorFold 71.5, botdevhq fork 64.0, mlx-serve 63.4, oMLX 61.6. At 32K Ciru 84.3, SiOQ 74.9, TensorFold 72.7, botdevhq fork 69.0, oMLX 61.4, mlx-serve 59.5. At 128K Ciru 83.9, SiOQ 73.5, botdevhq fork 69.7, TensorFold 68.3, oMLX 60.0, mlx-serve 59.6.](85_dsv41_1214_updates_1218/chart_state_mixed.png)

</details>

## 84. [DeepSeek V4.1 Flash 1214 on Ciru RCS beta.34 with INT8 off, an unreleased build, writes mixed text fastest of five engines](84_dsv41_1214_ciru_rcs_beta34)

Runs of 17 Dec 2026. Ciru RCS 0.2.0-beta.34, an unreleased build, wrote mixed text at 86.1, 84.3 and 83.9 tok/s with DeepSeek's sampler at 4K, 32K and 128K prompts, the fastest of five engines at every size. The next best, SiOQ `2f5b8c1e`, wrote 81.3, 75.6 and 73.1. It read those prompts at 3,865.9, 4,716.6 and 4,731.5 tok/s, 1.15, 1.07 and 1.07 times mlx-serve 26.12.4, so its prefill lead is clear only at 4K. With 4 and 8 users at once it had the highest totals, 107.4 and 134.2 tok/s. INT8 was off by the maker's two switches, `RCS_PREFILL_INT8=0` and `RCS_IDX_INT8=0`, on DeepSeek's own FP8 and MXFP4 weights. The middle of 5 runs, the second of two starts. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 17 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user, three engines. Prefill on the left, at 4K mlx-serve 3,368.5, SiOQ 2,008.8, Ciru 3,865.9 tok/s. At 32K mlx-serve 4,424.4, SiOQ 3,168.4, Ciru 4,716.6. At 128K mlx-serve 4,420.8, SiOQ 3,205.4, Ciru 4,731.5. Decode on the right, at 4K mlx-serve 63.4, SiOQ 81.3, Ciru 86.1 tok/s. At 32K 59.5, 75.6 and 84.3. At 128K 59.6, 73.1 and 83.9.](84_dsv41_1214_ciru_rcs_beta34/chart_mixed.png)

</details>

## 83. [SiOQ v0.9.6 on DeepSeek V4.1 Flash 1214, prefill up 1.7 to 2.7 times](83_dsv41_1214_sioq_096)

Runs of 16 Dec 2026. SiOQ `2f5b8c1e` reads prompts 1.7 to 2.7 times as fast as `651f0b37`, the version in finding 82. On mixed text with DeepSeek's sampler it read 2,008.8, 3,168.4 and 3,205.4 tok/s at 4K, 32K and 128K prompts, up from 1,161.9, 1,162.8 and 1,308.7. It wrote 81.3, 75.6 and 73.1 tok/s, against 75.4, 73.8 and 73.9 before. Its prefill now ranks third of the four engines in finding 82, behind mlx-serve 26.12.4 and oMLX 0.8.5. With 4 and 8 users at once it had the highest totals of the four, 92.2 and 108.1 tok/s. One of its 40 replies in the 8 user rounds came back empty. The middle of 5 runs from one start at each size. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 16 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user. Grey is 651f0b37 from 15 Dec, colour is 2f5b8c1e from 16 Dec. Prefill on the left, at 4K 1,161.9 and 2,008.8 tok/s, at 32K 1,162.8 and 3,168.4, at 128K 1,308.7 and 3,205.4. Decode on the right, at 4K 75.4 and 81.3 tok/s, at 32K 73.8 and 75.6, at 128K 73.9 and 73.1.](83_dsv41_1214_sioq_096/chart_mixed.png)

</details>

## 82. [DeepSeek V4.1 Flash 1214 on four engines, the same lossless weights](82_dsv41_1214_four_engines)

Runs of 15 Dec 2026. On mixed text with DeepSeek's sampler, SiOQ wrote fastest, at 75.4, 73.8 and 73.9 tok/s at 4K, 32K and 128K prompts. mlx-serve 26.12.4 read prompts fastest, at 3,368.5, 4,424.4 and 4,420.8 tok/s, about 3 to 4 times SiOQ and TensorFold. TensorFold 1.4.2 was second in decode, and oMLX 0.8.5 second in prefill. With 8 users at once, oMLX had the highest total, 91.6 tok/s, and with 4 users mlx-serve did, 81.0 tok/s. SiOQ is an unreleased branch, gilby/TensorFold `sioq-v093` at `651f0b37`. The middle of 5 runs from one start at each size. Mac Studio M5 Ultra 512 GB, max fans, one user unless stated, thinking off, 15 Dec 2026.

<details>
<summary>Chart</summary>

![Two panels of horizontal bars, mixed text at temperature 1.0, one user. Prefill on the left, at 4K mlx-serve 3,368.5, oMLX 2,487.6, TensorFold 1,173.8, SiOQ 1,161.9 tok/s. At 32K mlx-serve 4,424.4, oMLX 3,909.6, TensorFold 1,522.9, SiOQ 1,162.8. At 128K mlx-serve 4,420.8, oMLX 3,973.9, TensorFold 1,519.5, SiOQ 1,308.7. Decode on the right, at 4K SiOQ 75.4, TensorFold 75.3, mlx-serve 63.4, oMLX 61.6 tok/s. At 32K SiOQ 73.8, TensorFold 70.1, oMLX 61.4, mlx-serve 59.5. At 128K SiOQ 73.9, oMLX 60.0, mlx-serve 59.6, TensorFold 59.5.](82_dsv41_1214_four_engines/chart_mixed.png)

</details>

## 79. [Qwen4 35B-A3B at 8 bits on MTPLX 3.0.1 writes greedy code at up to 299.1 tok/s](79_qwen4_35b_8bit_mtplx_301)

Runs of 14 Dec 2026. Qwen4 35B-A3B Optimized Quality, 8-bit, lossless, on MTPLX 3.0.1. Greedy code wrote 299.1 tok/s at a 1K prompt, thinking off. Mixed text wrote 195.7, 173.8 and 174.8 tok/s at 4K, 32K and 128K with thinking on, and 143.9, 140.2 and 125.1 with thinking off, where the sampler's presence penalty switches the DFlash2 draft model off. KL 0.0213 against BF16 by the pack's author. Peak memory 131.0 GiB. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart of greedy code on Qwen4 35B-A3B, replies of up to 2,048 tokens. oMLX 0.8.5 at 4 bits, then MTPLX 3.0.1 at 8 bits. Prefill on the left is 4,436.8 and 4,704.9 tok/s at 1K, 9,881.7 and 8,914.6 at 4K. Decode on the right is 252.7 and 299.1 tok/s at 1K, 228.8 and 291.7 at 4K. Each side has its own scale.](79_qwen4_35b_8bit_mtplx_301/chart_greedy_code.png)

</details>

## 78. [MTPLX 3.0.1 writes Qwen3.8 Flash Next 1.16 to 1.41 times as fast as 2.13.3](78_mtplx_2133_vs_301_flash_next)

Runs of 14 Dec 2026. Qwen3.8 Flash Next Optimized Quality, 8-bit, lossless. MTPLX 3.0.1 wrote mixed text at 98.8, 93.6 and 99.3 tok/s at 4K, 32K and 128K prompts, 2.13.3 at 76.9, 80.5 and 70.6. 3.0.1 was ahead in all 110 decode pairs and read prompts of 4K and longer 1.33 to 1.45 times as fast. Each version stored the n-gram table by its own default. 5 runs a cell on 2.13.3, 10 on 3.0.1. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only, Qwen3.8 Flash Next 8-bit on one Mac Studio M5 Ultra 512 GB. Prefill on the left, 2.13.3 then 3.0.1, is 3,277.5 and 4,489.6 tok/s at 4K, 3,468.0 and 4,629.5 at 32K, 3,355.5 and 4,568.4 at 128K. Decode on the right is 76.9 and 98.8 tok/s at 4K, 80.5 and 93.6 at 32K, 70.6 and 99.3 at 128K. Each side has its own scale.](78_mtplx_2133_vs_301_flash_next/chart_mixed.png)

</details>

## 77. [Qwen3.8 Flash Next at 8 bits on MTPLX writes mixed text at 93 to 100 tok/s out to a 128K prompt](77_flash_next_8bit_mtplx_301)

Runs of 14 Dec 2026. Qwen3.8 Flash Next Optimized Quality, 8-bit, on MTPLX 3.0.1. Mixed text with the own sampler wrote 97.8, 93.4 and 99.7 tok/s at 4K, 32K and 128K prompts, and greedy code 128.7, 116.1 and 111.8. Prefill about 4,490 to 4,860 tok/s. At temperature 0, 50 of 50 fixed prompts repeated five times out of five. Peak memory 192.0 GiB. No published KL for this pack. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only. Qwen3.8 Flash Next 8-bit on MTPLX 3.0.1, one Mac Studio M5 Ultra 512 GB, the middle of 5 runs a bar. Prefill on the left is 4,509.0 tok/s at 4K, 4,629.1 at 32K and 4,538.2 at 128K. Decode on the right is 97.8, 93.4 and 99.7 tok/s. Each side has its own scale.](77_flash_next_8bit_mtplx_301/chart_mixed.png)

</details>

## 76. [GLM-5.3 Flash at 8 bits on mlx-serve writes mixed text at 42 to 45 tok/s out to a 128K prompt](76_glm53_flash_oq8_mlxserve_26124)

Runs of 14 Dec 2026. GLM-5.3 Flash oQ8, 318.7 GiB, on mlx-serve 26.12.4 with its default MTP drafts. Mixed text with the own sampler wrote 45.1, 44.0 and 42.4 tok/s at 4K, 32K and 128K prompts, and greedy code 53.0, 48.6 and 48.2. Prefill about 1,790 to 2,100 tok/s. At temperature 0, 50 of 50 fixed prompts repeated five times out of five. Peak memory 345.3 GiB. No published KL for this pack. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

## 75. [GLM-5.3 Flash EXLR8 on Tessera, a closer copy of the model at 67.2 tok/s on greedy code](75_tessera_glm53_flash_exlr8)

Runs of 14 Dec 2026. Kindling AI's GLM-5.3 Flash recipe for a 512 GB Mac Studio, EXLR8 bit429 on Tessera 0.7.6. Greedy code wrote 67.2, 62.6 and 71.8 tok/s at 4K, 32K and 128K prompts, and mixed text with the recipe's sampler 53.4, 48.5 and 46.5. Prefill about 1,190 to 1,360 tok/s. Published KL 0.0439 against BF16. At temperature 0, 29 of 50 fixed prompts repeated five times out of five. Peak memory 185.7 GiB. The middle of 5 runs from one start. Max fans, no throttling. 14 Dec 2026.

<details>
<summary>Chart</summary>

![Two-sided bar chart, mixed text only. GLM-5.3 Flash EXLR8 bit429 on Tessera 0.7.6, one Mac Studio M5 Ultra 512 GB, the middle of 5 runs a bar. Prefill on the left is 1,211.8 tok/s at 4K, 1,351.7 at 32K and 1,185.5 at 128K. Decode on the right is 53.4, 48.5 and 46.5 tok/s. Each side has its own scale.](75_tessera_glm53_flash_exlr8/chart_mixed.png)

</details>

## 74. [Full GLM-5.3 4-bit on my own engine holds 42.8 tok/s at a 128K prompt](74_glm53_own_engine_long_prompts)

Runs of 13 Dec 2026. glm53-m5-ultra opt-v8b, my own engine, on full GLM-5.3 4-bit at 4K, 32K and 128K prompts. Greedy code wrote 46.9, 44.1 and 42.8 tok/s, and mixed text with the own sampler 38.8, 38.6 and 37.8. Prefill about 1,020 tok/s at 4K and about 860 at 128K, first token of a cold 128K prompt at about 142 s. Peak memory 395.6 GiB at 4K and 406.6 GiB at 128K. The middle of 5 runs from one start. Max fans, with throttling in 69.5% of the start. 13 Dec 2026.

## 73. [Full Hy4 holds about 19 to 21 tok/s out to a 128K prompt on one Mac, with oMLX 0.8.4](73_hy4_long_prompts_omlx_084)

Runs of 13 Dec 2026. Full Hy4 oQ4h at 4K, 32K and 128K prompts on oMLX 0.8.4. Greedy code wrote 21.1, 20.8 and 19.2 tok/s, and mixed text with the own sampler 17.4, 16.6 and 16.2. Prefill about 590 to 690 tok/s, so a cold 128K prompt reached its first token in about 3.5 minutes. Peak memory rose from 427.3 GiB at 4K to 459.7 GiB at 128K. The middle of 5 runs from one start. One reply at 128K broke off. Max fans. 13 Dec 2026.

## 72. [Qwen3.8 Flash Next 4-bit writes about 195 tok/s at a 128K prompt on TensorFold 1.4.2](72_qwen38_flash_next_long_prompts)

Runs of 13 Dec 2026. Qwen3.8 Flash Next 4-bit at 4K, 32K and 128K prompts on TensorFold 1.4.2. Greedy code wrote 203.7, 188.1 and 195.3 tok/s, and mixed text with the own sampler 152.7, 148.8 and 148.8. Prefill about 4,300 to 4,540 tok/s at 32K and 128K, so a cold 128K prompt reached its first token in about 30.4 s. Peak memory 132.7 GiB. The middle of 10 runs over two passes. Max fans, with throttling in both starts. 13 Dec 2026.

## 71. [GLM-5.3 Flash 4-bit holds its speed out to a 128K prompt, on TensorFold 1.4.2 and on oMLX 0.8.5](71_glm53_flash_long_prompts)

Runs of 13 Dec 2026. GLM-5.3 Flash 4-bit at 4K, 32K and 128K prompts on the two engines of its row. TensorFold 1.4.2 with the DFlash2 draft model wrote 100.4, 94.7 and 99.4 tok/s on greedy code. oMLX 0.8.5 wrote 84.3, 80.5 and 75.9, as reasoning text. oMLX read the prompt faster, about 2,300 tok/s against about 2,000, so a cold 128K prompt reached its first token in 52.7 s against 61.2 s. Peak memory 181.7 and 178.2 GiB. The middle of 10 runs over two passes, one beside a 170 MiB/s download, which did not move the figures. Max fans, with throttling in the 128K starts. 13 Dec 2026.

## 70. [Amazon Ergo 1.1T, SiOQ 3.43 bpw, on one Mac, 49.1 tok/s on greedy code and 22.5 on mixed text at a 4K prompt](70_ergo_sioq_343)

Runs of 13 Dec 2026. The SiOQ 3.43 bpw pack of Amazon Ergo on the sioq branch of gilby/TensorFold's mlx_tf with the DSpark drafter and the card's own settings. At a 4K prompt it wrote 49.1 tok/s on greedy code and 22.5 with the model's own sampler on mixed text, the middle of 5 runs from one start, and read the prompt at about 527 tok/s. At 32K it wrote 30.0 and 17.5. At 128K, with a context the card does not list, 18.1 and 9.9. Peak memory 446.2 GiB. Its author's KL is 0.0342 against BF16. Every row good, no throttling, max fans. 13 Dec 2026.

## 69. [oMLX 0.8.5 writes 1.05 to 1.09 times as fast as 0.8.0 on DeepSeek V4.1 Flash oQ4e, and its first token comes later](69_dsv41_oq4e_omlx_085)

Runs of 13 Dec 2026. oMLX 0.8.5 with its kernels on DeepSeek V4.1 Flash 1017 oQ4e-mtp, beside 0.8.0 on the same morning. It wrote 59.9 tok/s on mixed text and 74.4 to 83.7 on greedy code, faster in 105 of 120 pairs, middle pair ratios 1.05 to 1.09 over six tests. Its first token came later, 0.82 s against 0.66 s at a cold 1K prompt and 0.03 to 0.08 s later at 4K. The text changed between releases. Each release repeats its own answers, and the two agree on 1 of 50 fixed short prompts. Every reply was answer text. At a cold 128K prompt 0.8.5 still wrote 75.1 tok/s on greedy code and read the prompt at about 4,040 tok/s. Peak memory 403.4 to 405.6 GiB. Max fans, one user, 13 Dec 2026.

## 68. [On full Hy4 oQ4h, oMLX 0.8.5 with drafts on wrote one token a reply. 0.8.4 wrote 18.0 tok/s](68_hy4_oq4h_omlx_085)

Runs of 12 and 13 Dec 2026. oMLX 0.8.5 and 0.8.4 with their kernels on full Hy4 oQ4h, the oMLX author's own pack, side by side. With Lightning MTP on, 0.8.5 answered every request with one token, 285 of 285 on one start and 34 of 34 on another, and its log printed "[compile] Attempting to compile a function with uncaptured inputs is not allowed" once a request. 0.8.4 with the same settings wrote 18.0 tok/s on mixed text and 20.9 to 24.3 on greedy code. With MTP off both wrote 12.8 tok/s and were level. Hy4-flash and the GLM-5.3 packs draft normally on 0.8.5 here. The page keeps 0.8.4 for this pack, now on max fans. Peak memory 427.9 GiB. Max fans, one user, 12 and 13 Dec 2026.

## 67. [oMLX 0.8.5 is 1.08 to 1.14 times as fast as 0.8.3 on Hy4-flash oQ4h, and its greedy answers changed](67_hy4_flash_oq4h_omlx_085)

Runs of 12 Dec 2026. oMLX 0.8.5 with its kernels on Hy4-flash oQ4h, the oMLX author's own pack, beside 0.8.3 on the same day. It wrote 56.7 tok/s on mixed text and 72.1 to 85.6 on greedy code, faster in 111 of 120 pairs, middle pair ratios 1.08 to 1.14 over six tests. A cold 4K prompt read at 2,479.3 to 2,552.6 tok/s, 1.10 to 1.11 times 0.8.3. The text changed between releases. Each release repeats its own answers, and the two agree on 15 of 50 fixed short prompts. Every reply was answer text. Peak memory 128.2 to 128.3 GiB. Max fans, one user, 12 Dec 2026.

## 66. [TensorFold 1.4.2 on GLM-5.3 Flash oQ4e, the pack's own drafts beside the DFlash2 draft model](66_glm53_flash_oq4e_tensorfold_142)

Runs of 12 Dec 2026. TensorFold 1.4.2 on GLM-5.3 Flash oQ4e, a pack made for oMLX, with the pack's own MTP drafts and with the DFlash2 draft model. It wrote 66.9 to 67.1 tok/s on mixed text and 77.4 to 86.4 on greedy code. DFlash2 was a little faster on greedy code, middle pair ratios 1.05 to 1.08 on three of four tests, and level on the sampler tests. A cold 4K prompt read at about 1,975 tok/s with either. 250 of 250 short greedy answers match between the two. Every reply was answer text. Peak memory 181.1 to 184.2 GiB. TensorFold's lines for this pack move from 1.3.4 on stock fans to 1.4.2 on max fans. Max fans, one user, 12 Dec 2026.

## 65. [oMLX 0.8.5 writes level with 0.8.3 on GLM-5.3 Flash oQ4e and reads the prompt 1.07 to 1.10 times as fast](65_glm53_flash_oq4e_omlx_085)

Runs of 12 Dec 2026. oMLX 0.8.5 with its kernels on GLM-5.3 Flash oQ4e, the oMLX author's own pack, beside 0.8.3 on the same day. It wrote 67.5 tok/s on mixed text and 71.7 to 80.8 on greedy code. Middle pair ratios 0.99 to 1.08 over six tests and 120 pairs, which I read as level. A cold 4K prompt read at 2,258.8 to 2,340.9 tok/s, 1.07 to 1.08 times 0.8.3, and a 1K prompt 1.10 times. 250 of 250 short greedy answers match. Every timed reply was reasoning text on both releases. Peak memory 177.9 to 178.4 GiB. The oMLX lines for this pack move from 0.8.3 on stock fans to 0.8.5 on max fans. Max fans, one user, 12 Dec 2026.

## 64. [oMLX 0.8.5 writes level with 0.8.1 on GLM-5.3 Flash 4-bit and reads the prompt a little faster](64_glm53_flash_omlx_085)

Runs of 12 Dec 2026. oMLX 0.8.5 with its kernels on GLM-5.3 Flash 4-bit, the TensorFold pack, beside 0.8.1 on the same day. It wrote 80.4 tok/s on mixed text and 83.0 to 89.1 on greedy code. Middle pair ratios 0.97 to 1.04 over six tests and 120 pairs, which I read as level. A cold 4K prompt read at 2,183.5 to 2,291.9 tok/s, 1.03 to 1.05 times 0.8.1. 250 of 250 short greedy answers match. Every timed reply was reasoning text on both releases. Peak memory 174.8 to 174.9 GiB. The oMLX lines for this build move from 0.8.1 on stock fans to 0.8.5 on max fans. Max fans, one user, 12 Dec 2026.

## 63. [Full GLM-5.3 4-bit, my own engine and oMLX 0.8.5 on the same day](63_glm53_own_engine_vs_omlx_085)

Runs of 12 Dec 2026. The same-day pair finding 60 lacked. On full GLM-5.3 4-bit with the Inferencer Labs draft head, my engine glm53-m5-ultra opt-v8b wrote 39.5 tok/s on mixed text and 48.0 to 51.7 on greedy code. oMLX 0.8.5 with its kernels wrote 26.0 and 27.9 to 34.9 on the same prompts. Mine was faster in 120 of 120 pairs, middle pair ratios 1.41 to 1.71. Not equal in every setting. Mine is a profile tuned for this model at context 32,768, oMLX ran its release defaults with drafts on. One engine is my own. Max fans, one user, 12 Dec 2026.

## 62. [TensorFold 1.4.2 writes level with 1.3.4 on DeepSeek V4.1 Flash, the maker's own files](62_dsv41_tensorfold_142)

Runs of 12 Dec 2026. TensorFold 1.4.2 against 1.3.4 on DeepSeek V4.1 Flash 1017, the maker's own files, run new, old, old, new at max fans. 1.4.2 wrote 108.6 tok/s on greedy code and 73.4 on mixed text with its own sampler. Middle pair ratios run 1.00 to 1.05 over six tests and 120 pairs, which I read as level. Reading a 4K prompt is level at about 1,170 tok/s, and a 64K prompt reads at 1,541.0 tok/s on 1.4.2. 250 of 250 short greedy answers match. The summary line moves from 1.3.4 on stock fans to 1.4.2 on max fans.

## 61. [Amazon Ergo 1.1T, FITQ 3.31 bpw, on one Mac, 31.1 tok/s on mixed text and up to 51.8 on code](61_ergo_fitq_331)

Runs of 12 Dec 2026. The FITQ 3.31 bpw pack of Amazon Ergo on botdevhq's fork of TensorFold's mlx_tf with the DSpark drafter. It wrote 31.1 tok/s with the model's own sampler on mixed text and 43.9 to 51.8 tok/s on greedy code, the middle of 10 runs over two starts. Peak memory 443.0 GiB. Its author's KL is 0.0137 against Amazon's MXFP8 files. Four of 40 greedy replies ended early with a tool-call finish, and the GPU was throttled about 3% of each long start at max fans. 12 Dec 2026. Added 13 Dec, at 32K and 128K prompts greedy code wrote 40.1 and 35.9 tok/s, the middle of 5 runs.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Amazon Ergo 1.1T, FITQ 3.31 bpw, on one Mac Studio M5 Ultra 512 GB, thinking off, the middle of 10 runs a bar. Mixed text 31.1. New code with the model's own sampler 44.3. Greedy code at a 1K prompt 43.9 and at 4K 45.2. Greedy code with replies up to 2,048 tokens, 45.4 at 1K and 51.8 at 4K.](61_ergo_fitq_331/chart_write.png)

</details>

## 60. [Full GLM-5.3 4-bit on my own engine, 39.0 tok/s on mixed text and up to 51.9 on code](60_glm53_own_engine_optv8b)

Runs of 12 Dec 2026. My own engine for full GLM-5.3 4-bit, glm53-m5-ultra at profile opt-v8b, on the same harness as every other engine here. It wrote 39.0 tok/s with the model's own sampler on mixed text and 47.6 to 51.9 tok/s on greedy code, the middle of 10 runs over two starts. The summary's oMLX lines on the same weights were 23.4 to 25.0 tok/s on older oMLX releases with stock fans, so not like for like. Finding 63 has the same-day pair. Peak memory 396.0 GiB. Max fans, one user, 12 Dec 2026.

## 59. [TensorFold 1.4.2 reads GLM-5.3 Flash prompts 1.75 times as fast, and writes level on three builds](59_tensorfold_142_refresh)

Runs of 10 and 12 Dec 2026. TensorFold 1.4.2 against the release each summary line held, run new, old, old, new at max fans. On GLM-5.3 Flash 4-bit it read a cold 4K prompt at 2,034.0 tok/s against 1,159.4 on 1.3.8, 1.41 to 1.75 times as fast, 80 of 80 pairs. Writing speed showed no change I can call on GLM-5.3 Flash, Qwen3.8 27B or Hy4-flash, with one Hy4-flash test of six at 0.94 beside a disk copy of mine. 750 of 750 short greedy answers match. The summary moves the three builds to 1.4.2 and gains a quality column.

## 58. [Qwen4-35B-A3B on Magnitude 0.3.24, 81.9 tok/s on mixed text and up to 162.2 on code](58_qwen4_35b_a3b_magnitude_0324)

Runs of 10 Dec 2026. Qwen4-35B-A3B NVFP4 wrote 81.9 tok/s with its own sampler on mixed text at a 4K prompt and 162.2 tok/s on greedy code at a 1K prompt with 2,048-token replies, the middle of 10 runs over two starts. It read a 64K prompt in 28.12 s. Magnitude cli 0.3.24 with its inference program started directly, not through magnitude serve, which did not start in my no-internet sandbox. Max fans, thinking off.

## 57. [TensorFold 1.4.1 against 1.3.8, level on two builds and faster on Flash Next TFQ3](57_tensorfold_141_refresh)

Runs of 9 Dec 2026. TensorFold 1.4.1 against the 1.3.8 keg, run new, old, old, new on one morning at max fans. Qwen3.8 Flash Next TFQ3 wrote 1.04 to 1.14 times as fast, 111 of 120 pairs, greedy code at 1K from 180.3 to 201.5 tok/s. Qwen3.8 27B and Flash Next 4-bit showed no change I can call, middle pair ratios 0.97 to 1.07. 750 of 750 short greedy answers match. The summary moves each rerun setup to 1.4.1.

## 56. [Qwen4-35B-A3B on oMLX 0.8.5, 192.2 tok/s on mixed text and up to 251.0 on code](56_qwen4_35b_a3b_omlx_085)

Runs of 5 Dec 2026. Qwen4-35B-A3B oQ4e wrote 192.2 tok/s with its own sampler on mixed text at a 4K prompt and 251.0 tok/s on greedy code at a 1K prompt, the middle of 10 runs over two starts. It read a 64K prompt in 6.76 s. With 8 users at once and drafts off it wrote 388.7 tok/s in total. oMLX 0.8.5, max fans, thinking off.

## 55. [Inkling 2 Mini on oMLX 0.8.5 against 0.8.4, same writing speed, prompt read 2 to 6% faster, same text](55_inkling2_mini_omlx_085)

Runs of 4 Dec 2026. oMLX 0.8.5 against 0.8.4 on Inkling 2 Mini, run new, old, old, new on one evening at max fans. Three setups, oQ4e with no thinking field and with thinking off and oQ3e with thinking off. Writing speed was level, 119 of 240 same-prompt pairs faster and middle ratios 0.97 to 1.04 over 12 tests. The prompt read 2 to 6% faster, 221 of 240 pairs. 100 of 100 short greedy replies match 0.8.4 on each setup. The summary moves each rerun setup to 0.8.5.

## 54. [Amazon Ergo, 1.1 trillion parameters, runs on one M5 Ultra 512 GB](54_ergo_tensorfold_main)

Runs of 4 Dec 2026. Ergo-TFQ-Balanced, 426.4 GiB, wrote 5.9 tok/s and read the prompt at 28.4 tok/s with the model's own sampler on mixed text at a 4K prompt, so the first word took 168.0 s. TensorFold's engines/mlx_tf, main at fabe4c2f, not in a release yet. Max fans, one user, no drafts, thinking off. The first requests of a start fail, and indentation comes back as the character U+2581.

## 53. [TensorFold 1.3.8 against 1.3.7 on four builds, level](53_tensorfold_138_refresh)

Runs of 3 and 4 Dec 2026. TensorFold 1.3.8 against the 1.3.7 keg, run new, old, old, new on one morning at max fans. Qwen3.8 27B, Qwen3.8 Flash Next 4-bit and TFQ3 and GLM-5.3 Flash showed no change I can call, middle pair ratios 0.94 to 1.07 over 24 tests. The 0.94 was one Qwen3.8 27B test. I ran it again with six fresh starts and it read 0.97, 37 of 90 pairs faster. 1,000 of 1,000 short greedy answers match. The summary moves each rerun setup to 1.3.8.

## 52. [Inkling 2 Mini on Rapid-MLX 1.1.3, 1.5 times as fast as 1.1.1](52_inkling2_mini_rapidmlx_113)

Runs of 2 Dec 2026. Rapid-MLX 1.1.3 wrote Inkling 2 Mini 4-bit at 76.5 tok/s against 1.1.1's 51.2, on greedy code at a 1K prompt with 2,048-token replies. It was faster on 20 of 20 same-prompt pairs, middle ratio 1.48. Every test read the same way, 20 of 20 pairs and 1.44 to 1.50 times. The text changed. 10 of 100 short greedy replies match across releases, while each release matches itself across its two starts, 100 of 100.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini 4-bit writing speed on Rapid-MLX 1.1.1 and 1.1.3. Greedy code 51.2 and 76.5 tok/s. Sampled code 51.3 and 76.6. Sampled mixed 52.8 and 76.3.](52_inkling2_mini_rapidmlx_113/chart_write.png)

</details>

## 51. [Peak memory of every best setup, and which Mac Studio holds it](51_peak_memory)

Runs of 1 Dec 2026. Inkling 2 Mini peaked at 19.0 to 39.3 GiB on all ten setups and Qwen3.8 27B 4-bit at 65.1, so a 96 GB Mac Studio holds them. Qwen3.8 Flash Next, Hy4-flash and GLM-5.3 Flash peaked at 107.0 to 177.8 GiB and need 256 GB. GLM-5.3, Hy4 and DeepSeek V4.1 Flash took 397.5 to 475.3 GiB and need 512 GB. Every picture and video line measured fits 256 GB, at 11.3 to 125.0 GiB. Mac Studio M5 Ultra 512 GB, one cold start and one 4K prompt or one output each, 1 Dec 2026.

## 50. [Full Hy4 on one Mac with oMLX 0.8.4, 24.9 tok/s with its built-in drafts](50_hy4_omlx_084)

Runs of 30 Nov 2026. oMLX 0.8.4 wrote full Hy4, 770B with 49B active, at 24.9 tok/s on greedy code at a 1K prompt with its built-in drafts on, and 13.2 with them off, 1.9 times. At 4K it was 22.7 against 12.7. The oMLX author's oQ4h build, 420.9 GiB. The oMLX community board shows the same range on an M5 Ultra 512 GB since 21 Nov.

## 49. [mlx-lm on MLX 0.32.5 against MLX 0.32.4, same writing speed, prompt read about 16% faster, 60 of 250 short answers differ](49_mlxlm_on_mlx_0325)

Runs of 30 Nov and 4 Dec 2026. mlx-lm 0.32.2 with only MLX changed, 0.32.5 against 0.32.4, run new, old, old, new on one afternoon on Qwen3.8 27B 4-bit. Writing speed was level, middle pair ratio 1.00 on all six tests. The prompt read 15 to 18% faster, 116 of 120 pairs, and the first token came 13 to 15% sooner. 190 of 250 short greedy answers match and 60 differ. A second run on the macOS 26 wheels of 0.32.5 read the same and gave the same 250 answers, so the change is the MLX version, not the wheel build. On 4 Dec 2026 the baseline moved to MLX 0.32.5, and the three mlx-lm lines on the summary page are new.

## 48. [TensorFold 1.3.7 against 1.3.5 on four builds, level on Qwen, GLM-5.3 Flash a little faster](48_tensorfold_137_refresh)

Runs of 30 Nov 2026. TensorFold 1.3.7 against the 1.3.5 keg, run new, old, old, new on one morning. Qwen3.8 27B, Qwen3.8 Flash Next 4-bit and Flash Next TFQ3 showed no change I can call, middle pair ratios 0.95 to 1.05. GLM-5.3 Flash leaned 3 to 7% faster on four 512-token tests, 66 of 80 pairs, and level at 2,048 tokens. 1,000 of 1,000 short greedy answers match. The summary moves each rerun setup to 1.3.7.

## 46. [mlx-serve 26.11.4, faster on Inkling 2 Mini and DeepSeek V4.1 Flash](46_mlxserve_26114)

Runs of 28 Nov 2026. mlx-serve 26.11.4 wrote Inkling 2 Mini 8-bit at 200.9 tok/s against the pre-release's 151.6, on greedy code at a 1K prompt with 2,048-token replies, faster on 20 of 20 same-prompt pairs, middle ratio 1.32. With drafts off it was 1.05 to 1.07 times as fast on every pair. DeepSeek V4.1 Flash 1017 wrote 101.6 tok/s against 26.11.3's 90.8 on the same test, middle ratios 1.07 to 1.15 across nine tests on two setups. DeepSeek's greedy text changed, 65 of 250 short answers match across releases.

<details>
<summary>Chart</summary>

![Bar chart of writing speed on mlx-serve 26.11.4 against the release before it. Inkling 2 Mini greedy code 151.6 and 200.9 tok/s. Inkling 2 Mini sampled mixed 102.8 and 122.7. DeepSeek V4.1 Flash greedy code 90.8 and 101.6. DeepSeek V4.1 Flash sampled mixed 61.8 and 69.0.](46_mlxserve_26114/chart_write.png)

</details>

## 45. [Qwen3.8 Flash Next on oMLX 0.8.4 against 0.8.3, no change I can call](45_qwen38_flash_next_omlx_084)

Runs of 28 Nov 2026. oMLX 0.8.4 showed no speed change I can call against 0.8.3 on Qwen3.8 Flash Next, full weights, three starts a release on one evening. Greedy code at a 1K prompt, 49.4 tok/s on both. The model's own sampler on mixed text at 4K, 34.3 against 34.2. Middle pair ratios 1.00 to 1.01 on four tests. The greedy text changed, 44 of 100 short replies match across releases. The summary moves the default-depth setup to 0.8.4.

## 44. [Inkling 2 Mini on oMLX 0.8.4, 1.4 to 1.6 times as fast as 0.8.3](44_inkling2_mini_omlx_084)

Runs of 27 Nov 2026. oMLX 0.8.4 wrote Inkling 2 Mini oQ4e at 165.3 tok/s against 0.8.3's 103.9, on greedy code at a 1K prompt with 2,048-token replies, faster on 20 of 20 same-prompt pairs, middle ratio 1.59. Three setups, oQ4e with no thinking field and with thinking off and oQ3e with thinking off, read the same way, 240 of 240 pairs and middle ratios 1.43 to 1.61. The greedy text changed, 8 to 18 of 100 short replies match across releases.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini oQ4e writing speed on oMLX 0.8.3 and 0.8.4. Greedy code 103.9 and 165.3 tok/s. Sampled code 87.2 and 124.3. Sampled mixed 84.6 and 119.4.](44_inkling2_mini_omlx_084/chart_write.png)

</details>

## 43. [TensorFold 1.3.5's Qwen3.8 Flash Next TFQ3 met its card and wrote 0.73 to 0.83 times the 4-bit build's speed](43_tensorfold_135_tfq3)

Runs of 26 and 27 Nov 2026. On TensorFold 1.3.5, Qwen3.8 Flash Next TFQ3 met its model card's speeds and wrote 0.73 to 0.83 times as fast as TensorFold's 4-bit MLX build at the card's setup. The 4-bit build was faster in 119 of 120 same-prompt pairs. TFQ3's files are 79.0 GiB against 105.5 GiB. Four fresh starts in the order TFQ3, 4-bit, 4-bit, TFQ3 on 27 Nov 2026, and the same order on 26 Nov gave 0.74 to 0.84.

## 42. [TensorFold 1.3.5 against 1.3.4 on four builds, no change I can call](42_tensorfold_135_refresh)

Runs of 26 Nov 2026. TensorFold 1.3.5 showed no speed change I can call against the 1.3.4 keg on Qwen3.8 27B, Qwen3.8 Flash Next, GLM-5.3 Flash and Hy4-flash, all 4-bit, run new, old, old, new on one day. Pair ratios sat between 0.93 and 1.04, inside the spread between two starts of one release. 1,000 of 1,000 short greedy answers match. The summary moves each rerun setup to 1.3.5.

## 41. [Inkling 2 Mini on Rapid-MLX 1.1.1, 1.3 times as fast as 1.1.0](41_inkling2_mini_rapidmlx_111)

Runs of 25 Nov 2026. Rapid-MLX 1.1.1 wrote Inkling 2 Mini 4-bit at 52.0 tok/s against 1.1.0's 40.1, on greedy code at a 1K prompt with 2,048-token replies. It was faster on 20 of 20 same-prompt pairs, middle ratio 1.30. Every test read the same way, 20 of 20 pairs and 1.30 to 1.35 times. The text changed. The 50 short greedy replies of 1.1.1 match none of 1.1.0's, 0 of 100, while each release matches itself across its two starts, 100 of 100.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini 4-bit writing speed on Rapid-MLX 1.1.0 and 1.1.1. Greedy code 40.1 and 52.0 tok/s. Sampled code 39.8 and 53.1. Sampled mixed 39.8 and 53.6.](41_inkling2_mini_rapidmlx_111/chart_write.png)

</details>

## 40. [The code column, 17 models writing new code with their own sampler](40_code_column)

Runs of 25 Nov 2026. A new column on the summary, how fast each model writes new code with its own recommended sampler, the setup closest to a coding agent. Qwen3.8 27B 4-bit on TensorFold 1.3.4 wrote 196.2 tok/s and Qwen3.8 Flash Next 4-bit 165.5. DeepSeek V4.1 Flash wrote 90.9 on TensorFold 1.3.4 and 69.2 on mlx-serve 26.11.3. Inkling 2 Mini wrote 127.2 on MTPLX 2.13.3, as reasoning text. 4K prompt, 512-token replies, middle of 5 runs.

## 39. [Inkling 2 Mini on MTPLX 2.13.3, the copy task 1.1 times as fast and new code level](39_inkling2_mini_mtplx_2133)

Runs of 24 Nov 2026. On the copy task, where Inkling 2 Mini repeats code from its prompt, MTPLX 2.13.3 wrote 272.9 tok/s against 2.13.2's 238.7, at a 1K prompt with reasoning effort low and replies of up to 2,048 tokens. It was faster on 18 of 20 same-prompt pairs, middle ratio 1.12, and on 17 of 20 at a 4K prompt, 1.14. On new code and with the model's own sampler it was level, 154.7 against 153.2 and 127.4 against 124.0. The 50 short greedy replies match, 50 of 50. With thinking switched off it streamed no text, as 2.13.0 and 2.13.1 did.

<details>
<summary>Chart</summary>

![Bar chart of Inkling 2 Mini writing speed on MTPLX 2.13.2 and 2.13.3. Copy task 238.7 and 272.9 tok/s. New code 153.2 and 154.7. The model's own sampler 124.0 and 127.4.](39_inkling2_mini_mtplx_2133/chart_write.png)

</details>

## 38. [Inkling 2 Mini on Strata 0.2.20, prompts up to 255K tokens, DSpark drafter on and off](38_inkling2_mini_long_prompts_strata)

Runs of 24 Nov 2026. Strata 0.2.20 read a 255,376-token prompt in 207.1 s, 1,234 tok/s, on Inkling 2 Mini with Strata's own SQ-20 pack, and an 18,849-token one in 6.0 s, 3,117 tok/s. With the model's own sampler its DSpark drafter was slower than drafting off at every length, 12.2 against 18.6 tok/s at 242,129 tokens, on 25 of 25 pairs, as finding 30 found at 4K. On greedy code it was faster on 15 of 15 pairs where both replies ran full length, and on 19 of 25 over all replies.

<details>
<summary>Chart</summary>

![Bar chart of writing speed after the prompt for Inkling 2 Mini on Strata 0.2.20 with the model's own sampler on mixed text. At 20K, 40K, 82K, 163K and 242K tokens, drafting off wrote 51.9, 44.8, 34.7, 24.2 and 18.6 tok/s, and the DSpark drafter on wrote 34.1, 30.0, 22.6, 16.6 and 12.2 tok/s.](38_inkling2_mini_long_prompts_strata/chart_write.png)

</details>

## 37. [Inkling 2 Mini on MTPLX 2.13.2, prompts near 1M tokens, draft head on and off](37_inkling2_mini_long_prompts_mtplx)

Runs of 24 Nov 2026. MTPLX 2.13.2 read a 988,698-token prompt in 860.8 s, about 14 minutes, then wrote 29.0 tok/s with Inkling 2 Mini's draft head on. With the head off it read for 908.3 s and wrote 21.9. Greedy code, middle of 3 runs. At 18,852 tokens it read at 4,908 tok/s and wrote 122.3 and 85.3. The draft head was faster on all 56 same-text pairs.

<details>
<summary>Chart</summary>

![Bar chart of writing speed after the prompt for Inkling 2 Mini on MTPLX 2.13.2, greedy code. At 19K, 43K, 84K, 170K, 255K, 514K and 989K tokens, the draft head off wrote 85.3, 79.3, 71.0, 58.4, 49.3, 34.3 and 21.9 tok/s, and the draft head on wrote 122.3, 107.4, 98.6, 85.6, 75.3, 47.6 and 29.0 tok/s.](37_inkling2_mini_long_prompts_mtplx/chart_write.png)

</details>

## 36. [MiniMax H3 video on h3.c main 8974cc05, antirez's engine in C and Metal, seconds per clip](36_minimax_h3_video_h3c)

Runs of 24 Nov 2026. h3.c made a 5-second MiniMax H3 clip at 832 by 480 in 61.5 s at 4 steps, 103.3 s with its README's balanced preset and 170.0 s at its default 20 steps, on the maker's bf16 files. At 1344 by 768 it took 211.7 s at 4 steps, 413.0 s balanced, 749.3 s at 20 steps and 1760.6 s at the 50-step reference. At 4 steps a step cost 6.4 s at 832 by 480 by its own profile, against 6.1 s for mlx-serve 26.11.3 on its author's 8-bit pack. h3.c is at main 8974cc05, with no release.

<details>
<summary>Chart</summary>

![Bars of seconds per 5-second MiniMax H3 clip on h3.c main 8974cc05, lower is faster. At 832 by 480, 4 steps 61.5, the balanced preset 103.3, its 20-step defaults 170.0. At 1344 by 768, 211.7, 413.0 and 749.3.](36_minimax_h3_video_h3c/chart_seconds.png)

</details>

## 35. [MiniMax-H3-Image on mlx-serve 26.11.3, Rapid-MLX 1.1.0 and TensorFold 1.3.4, seconds per picture](35_minimax_h3_image_three_engines)

Runs of 24 Nov 2026. At 2048 by 2048, the model's own canvas, TensorFold 1.3.4 drew a MiniMax-H3-Image picture in 12.9 s, Rapid-MLX 1.1.0 in 13.3 s with 4-bit weights made at load, and mlx-serve 26.11.3 in 13.4 s on its author's 4-bit pack. At 4096 by 4096, mlx-serve took 51.8 s and TensorFold 76.0 s, and Rapid-MLX 1.1.0 refused that size. At 1024 and 2048 the three are within 0.5 s, too close to rank. mlx-serve loads the drawing model again for every picture, 4.8 s of its 13.4 s.

<details>
<summary>Chart</summary>

![Bars of seconds per MiniMax-H3-Image picture, lower is faster. At 1024 by 1024, mlx-serve 26.11.3 with its 4-bit pack 13.1, Rapid-MLX 1.1.0 with 4-bit at load 13.2, TensorFold 1.3.4 with bf16 13.4. At 2048 by 2048, 13.4, 13.3 and 12.9. At 4096 by 4096, mlx-serve 51.8, Rapid-MLX refused the size, TensorFold 76.0.](35_minimax_h3_image_three_engines/chart_seconds.png)

</details>

## 34. [MiniMax H3 video on mlx-serve 26.11.3, round two, the 4-bit pack and HyperFlow H3 Flash, seconds per clip](34_minimax_h3_video_mlxserve_round2)

Runs of 23 to 24 Nov 2026. mlx-serve 26.11.3 made a 5-second MiniMax H3 clip with sound at 832 by 480 in 35.0 s on its author's 4-bit pack and 35.1 s on the 8-bit pack, both with 4-step Turbo, and in 136.1 s and 135.1 s at 1344 by 768. The 4-bit pack is 27.0 GiB smaller and was no faster, with the int8 path on or off. HyperFlow H3 Flash, given a first and a last frame, took 43.5 s at 832 by 480 with its 6 steps.

<details>
<summary>Chart</summary>

![Bars of seconds per 5-second MiniMax H3 clip on mlx-serve 26.11.3, lower is faster, the 8-bit pack against the 4-bit pack. At 832 by 480 with the int8 path on, 35.1 and 35.0. At 1344 by 768 with it on, 135.1 and 136.1. At 832 by 480 with it off, 48.9 and 47.8.](34_minimax_h3_video_mlxserve_round2/chart_seconds.png)

</details>

## 33. [MiniMax H3 video on mlx-serve 26.11.3 and Rapid-MLX 1.1.0, seconds per clip](33_minimax_h3_video_mlxserve_rapidmlx)

Runs of 23 Nov 2026. mlx-serve 26.11.3, on its author's 8-bit pack with its 4-step Turbo, made a 5-second MiniMax H3 clip with sound in 34.9 s at 832 by 480 and 149.4 s at 1344 by 768, H3's native size. Rapid-MLX 1.1.0, on the maker's bf16 weights with its fixed 9-step Turbo LoRA, took 116.6 s and 446.2 s. mlx-serve's own 30-step default took 109.3 s, and 471.4 s on one clip. Different weights, adapters and step counts, so the gaps are not one engine's speed alone. A rerun of mlx-serve's 1344 by 768 clip on 24 Nov took 132.0 s and 138.2 s, in finding 34.

<details>
<summary>Chart</summary>

![Bars of seconds per clip for MiniMax H3 video, lower is faster. At 832 by 480 for 5 seconds, mlx-serve Turbo 4 steps 34.9, mlx-serve default 30 steps 109.3, Rapid-MLX Turbo LoRA 9 steps 116.6. At 1344 by 768 for 5 seconds, 149.4, 471.4 and 446.2. At 832 by 480 for 10 seconds, mlx-serve Turbo 100.7 and Rapid-MLX 293.5, with no mlx-serve default bar.](33_minimax_h3_video_mlxserve_rapidmlx/chart_seconds.png)

</details>

## 32. [mlx-lm 0.32.2 on Qwen3.8-27B 4-bit, the inference-optimisation skill's levers](32_mlxlm_skill_qwen38_27b)

Runs of 23 Nov 2026. mlx-lm 0.32.2, run as its docs show, decoded Qwen3.8-27B 4-bit at 43.9 tok/s for one user sending no seed, at most 70% of this Mac's ceiling, and 45.2 with a seed. None of the skill's levers that mlx-lm 0.32.2 offers on this model raised that. It has no drafting route here, and a larger prefill step showed no change this test could see. With no seed, 8 users together got 114.5 tok/s in all.

<details>
<summary>Chart</summary>

![Bars in tokens per second for mlx-lm 0.32.2 on Qwen3.8-27B 4-bit. Ceiling for one user, at least 63.1. One user decoding with no seed, 43.9. One user with a seed, 45.2. With a seed and prefill step 4096, 45.1. All tokens over wall time with no seed, two users 67.7, four users 99.4, eight users 114.5.](32_mlxlm_skill_qwen38_27b/chart_skill.png)

</details>

## 31. [Inkling 2 Mini on Ollama 0.40.17, its drafter 2.3 times as fast, with the thinking hidden](31_inkling2_mini_ollama_04017)

Runs of 23 Nov 2026. Ollama 0.40.17 decoded Inkling 2 Mini at 76.8 tok/s at its max with its MTP drafter, and 51.0 with the model's own sampler, by Ollama's own count, on the maker's release rebuilt to match Ollama's library model tensor for tensor. With no drafter it decoded 33.6 and 32.4, so the drafter made greedy decoding on code prompts 2.3 times as fast. With thinking off the model still thought at effort 0 and Ollama dropped that thinking from the reply, so 27 of 40 greedy replies to code prompts, capped at 2,048 tokens, came back with no text.

<details>
<summary>Chart</summary>

![Paired bars of decode speed in tokens per second, by Ollama's own count, for Inkling 2 Mini on Ollama 0.40.17, no drafter against the MTP drafter on. Code prompt at 1K, replies capped at 2,048 tokens, 33.6 and 76.8. The same at 4K, 33.2 and 75.8. Code prompt at 1K, capped at 512, 33.2 and 65.6. Mixed text at 4K with the model's own sampler, 32.4 and 51.0.](31_inkling2_mini_ollama_04017/chart_draft.png)

</details>

## 30. [Inkling 2 Mini on Strata 0.2.20, its drafter faster on greedy code and slower on the sampler](30_inkling2_mini_strata_0220)

Runs of 23 Nov 2026. Strata 0.2.20, its Inkling engine built from source, wrote 106.1 tok/s on Inkling 2 Mini at its max with Strata's own SQ-20 pack and its DSpark drafter, and 37.7 with the model's own sampler. With drafting off it wrote 61.5 and 59.3. So the drafter made greedy code 1.7 times as fast and the sampler 0.64 times as fast, and it changes 14 of 100 short greedy replies. This build refused the DSpark drafter file Strata's setup pins for Unsloth's GGUF, so the GGUF ran with drafting off only, at 60.1. Every reply is answer text.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for Inkling 2 Mini on Strata 0.2.20 with Strata's SQ-20 pack, DSpark drafter off against on. Greedy code with replies of up to 2,048 tokens at 1K, 61.5 and 105.8. The same at 4K, 59.1 and 106.1. Greedy code with 512-token replies at 1K, 61.6 and 90.0. The model's own sampler at 4K, 59.3 and 37.7.](30_inkling2_mini_strata_0220/chart_draft.png)

</details>

## 29. [Inkling 2 Mini on MTPLX 2.13.2, 2.8 times as fast with top-p 0.95](29_inkling2_mini_mtplx_2132)

Runs of 23 Nov 2026. MTPLX 2.13.2 writes Inkling 2 Mini 2.8 times as fast as 2.13.1 when a request sets top-p 0.95, as its notes say. On the Bare Speed pack at a 4K prompt it wrote 122.0 tok/s against 42.9, faster on 20 of 20 same-text pairs. Top-p 0.95 cut 2.13.1 to 0.36 of its own top-p 1.0 speed and left 2.13.2 where it was. At the model's own sampler, top-p 1.0, and on greedy code, 2.13.2 shows no change I can call, and all 100 short greedy replies match on all three packs.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for Inkling 2 Mini Bare Speed, MTPLX 2.13.1 against 2.13.2, the middle of 10 runs over two starts each. Long code at 1K, 153.9 and 152.1. Long code at 4K, 148.7 and 147.5. Short code at 1K, 137.4 and 142.7. The model's own sampler at 4K, 120.6 and 123.9.](29_inkling2_mini_mtplx_2132/chart_bare.png)

</details>

## 28. [Strata 0.2.20 on Qwen3.8 Flash Next IQ3_S, level with 0.2.19, and its saved draft table](28_qwen38_flash_next_strata_0220)

Runs of 23 Nov 2026. Strata 0.2.20 writes at the same speed as 0.2.19 on Qwen3.8 Flash Next IQ3_S. Back to back, with each release reading a draft table learned from the same requests, 0.2.20 wrote 181.7 and 181.6 tok/s at the max and 0.2.19 wrote 182.7, middle ratios 0.99 to 1.00 on every greedy test. Strata saves a table of draft costs and later starts read it. The table 0.2.19 saved at 02:28 SGT priced a 3-token check at 29.5 ms, about twice the later tables, and made later 0.2.19 starts 6 to 7% slower on long code. That cost was measured on a slow first request, and a quiet repeat measured 14.9 ms. 0.2.20 changes 2 of 50 short answers.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Qwen3.8 Flash Next IQ3_S, greedy, new code, replies of up to 2,048 tokens, 1K prompt, Strata 0.2.19 against 0.2.20. No table, 180.3 and 183.4. 0.2.19 reading its table from 09:42 SGT and 0.2.20 its table from 08:48 SGT, 182.7 and 181.6. 0.2.19 reading its table from 02:28 SGT and 0.2.20 its table from 08:48 SGT, 169.7 and 181.7.](28_qwen38_flash_next_strata_0220/chart_max.png)

</details>

## 27. [TensorFold 1.3.4, Flash Next 4-bit 2% faster on five starts of six, seven settings level](27_tensorfold_134_refresh)

Runs of 23 Nov 2026. TensorFold 1.3.4 is about 2% faster on Qwen3.8 Flash Next 4-bit and level on the seven other settings I reran. On the counting toy, five of six 1.3.4 starts wrote 377.8 to 379.3 tok/s at 1K, where four 1.3.3 starts wrote 369.4 to 369.8. Three 1.3.4 starts run beside one 1.3.3 start were faster on 30 of 30 counting pairs, middle ratio 1.02. The sixth 1.3.4 start ran partly at each release's speed and came out level. The replies are the same, and the Flash Next server holds 7.2 GiB less. DeepSeek V4.1 Flash, Qwen3.8 27B, GLM-5.3 Flash and Hy4-flash show no speed change I can call.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Qwen3.8 Flash Next 4-bit on the counting toy, greedy, 512-token replies, 1K prompt, four starts of TensorFold 1.3.3 against four of 1.3.4. First start of each release, 369.5 and 378.7. Same night 1, 369.4 and 369.9. Same night 2, 369.8 and 377.9. Check, 369.8 and 377.8.](27_tensorfold_134_refresh/chart_count.png)

</details>

## 26. [oMLX 0.8.3, Inkling 2 Mini faster and three models level](26_omlx_083_refresh)

Runs of 23 Nov 2026. oMLX 0.8.3 wrote 108.1 tok/s on Inkling 2 Mini oQ4e at its max and 83.3 with the model's own sampler, against 85.3 and 60.3 on the last 0.8.2 start. Text by text it was faster on 25 of 25 pairs against each of three 0.8.2 starts, with middle ratios from 1.17 to 1.38. With drafts on and off it now wrote the same short replies, 100 of 100. Hy4-flash gave its first token 1.47 times sooner. GLM-5.3 Flash, Hy4-flash and Qwen3.8 Flash Next wrote at the same speed as on 0.8.2. Switching thinking off did not stop Inkling 2 Mini thinking.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second, oMLX 0.8.2 against 0.8.3, drafts on, median of 5. Max is greedy new code, 2,048-token replies, 1K prompt. Inkling 2 Mini oQ4e max 85.3 against 108.1. Inkling 2 Mini median, own sampler, 4K prompt, 60.3 against 83.3. GLM-5.3 Flash max 76.0 against 77.4. Hy4-flash max 76.8 against 72.4. Qwen3.8 Flash Next max 50.8 against 49.0.](26_omlx_083_refresh/chart_max.png)

</details>

## 25. [Qwen-Image 2.1 and its Turbo on mlx-serve 26.11.3, against Rapid-MLX 1.1.0](25_qwen_image_mlxserve_26113)

Runs of 22 and 23 Nov 2026. With the same passes a step, mlx-serve 26.11.3 made each picture in about half Rapid-MLX 1.1.0's time. A 1024 by 1024 Qwen-Image 2.1 picture at 20 steps took 8.3 s against 17.2 s, and a Turbo picture 3.9 s against 8.7 s. Most of the gap is mlx-serve's lossy int8 path, on by default on this Mac. With it off, a step took 0.71 s against Rapid-MLX's 0.72 s. mlx-serve read its author's 8-bit packs and Rapid-MLX the makers' bf16 weights.

<details>
<summary>Chart</summary>

![Bars of seconds per picture, shorter is faster, the same passes a step on both engines, mlx-serve with its int8 path on. Turbo, 1024 square, 8 steps. Rapid-MLX 8.7, mlx-serve 3.9. Qwen-Image 2.1, 1024 square, 20 steps. Rapid-MLX 17.2, mlx-serve 8.3. The same at 40 steps, Rapid-MLX 34.1, mlx-serve 16.6. 2048 square, 20 steps, Rapid-MLX 105.4, mlx-serve 53.3. 1024 square, 20 steps, two passes a step, Rapid-MLX 33.4, mlx-serve 18.4.](25_qwen_image_mlxserve_26113/chart_seconds.png)

</details>

## 24. [Qwen3.8 Flash Next IQ3_S on Strata 0.2.19, MTP on and off, against llama.cpp on the same files](24_qwen38_flash_next_strata_0219)

Runs of 23 Nov 2026. Strata 0.2.19 wrote 200.3 tok/s on Qwen3.8 Flash Next IQ3_S at its max, with --spec 5. With its setup's own config, MTP on and a 3-token window, it wrote 173.8 on its latest start and 183.3 on the start before. With the model's own sampler it wrote 136.5. llama.cpp b12359 on the same files wrote 58.2 and 55.7, so Strata is 3.4 times llama.cpp at the max and 2.5 times at the median. Setup's config and MTP off wrote the same text on 100 of 100 replies.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Qwen3.8 Flash Next IQ3_S, greedy at temperature 0, new code, replies of up to 2,048 tokens. At a 1K and a 4K prompt. llama.cpp 58.2 and 57.4. Strata with MTP off 100.6 and 99.2. Strata with its setup's config, first start 183.3 and 179.7, second start 173.8 and 169.4. With --spec 4, 193.6 and 188.5. With --spec 5, 200.3 and 185.0.](24_qwen38_flash_next_strata_0219/chart_max.png)

</details>

## 23. [Inkling 2 Mini on Rapid-MLX 1.1.0, max and median speed](23_inkling2_mini_rapidmlx_110)

Runs of 22 Nov 2026. Rapid-MLX 1.1.0 wrote 39.8 tok/s on Inkling 2 Mini at its max, on its latest start, and 39.7 on the start before. With the model's own sampler it wrote 39.4. Every test sat between 39.4 and 40.0, greedy or sampled, 1K or 4K prompt, 512 or 2,048-token replies. The catalog runs this model with no drafts. Replies were reasoning text, 54 of 55 timed replies streaming no answer text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on Rapid-MLX 1.1.0, greedy at temperature 0, new code, replies of up to 2,048 tokens. At a 1K prompt, first start 39.7, second start 39.8. At 4K, 39.5 and 39.5.](23_inkling2_mini_rapidmlx_110/chart_max.png)

</details>

## 22. [Qwen-Image 2.1 and MiniMax H3 video on Rapid-MLX 1.1.0, time per picture and per clip](22_image_video_rapidmlx_110)

Runs of 22 Nov 2026. Rapid-MLX 1.1.0 made a 1024 by 1024 Qwen-Image 2.1 picture in 17.1 s at 20 steps, the same on two starts and ten pictures. The Turbo model made one in 8.7 s at 8 steps. MiniMax H3, its weights not quantized, made a 5-second clip, 124 frames at 24 fps, in 116.5 s at 832 by 480 and 388.9 s at 1280 by 720.

<details>
<summary>Chart</summary>

![Bars of seconds per output on Rapid-MLX 1.1.0, lower is faster. Qwen-Image 2.1 Turbo 1024 square, 8 steps, 8.7. Qwen-Image 2.1 1024 square, 20 steps, 17.1. The same at 40 steps, 34.1. Qwen-Image 2.1 2048 square, 20 steps, 105.4. MiniMax H3 5-second clip at 768 by 448, 92.5. At 832 by 480, 116.5. At 1280 by 720, 388.9.](22_image_video_rapidmlx_110/chart_seconds.png)

</details>

## 21. [Inkling 2 Mini on MTPLX 2.13.1, three packs, drafts on and off](21_inkling2_mini_mtplx_213)

Runs of 22 Nov 2026. MTPLX 2.13.1 wrote 159.7 tok/s on Inkling 2 Mini Bare Speed at its max, on its latest start, and 161.1 on the start before. With the model's own sampler it wrote 130.0. With the draft head off the same pack wrote 90.1 and 78.5, so the drafts gave 1.77 times at the max and 1.66 times at the median. The drafts did not change a reply, 100 of 100 the same text with them on and off, on every pack. Optimized Speed wrote 148.0 and 115.1, and Optimized Quality 136.5 and 106.7. Replies were reasoning text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on MTPLX 2.13.1, greedy at temperature 0, new code, replies of up to 2,048 tokens, 1K prompt. Bare Speed, drafts off 90.1, drafts on 159.7. Optimized Speed, 82.4 and 143.4. Optimized Quality, 69.6 and 136.5.](21_inkling2_mini_mtplx_213/chart_max.png)

</details>

## 20. [Inkling 2 Mini on the mlx-serve 26.11.4 pre-release, max and median speed](20_inkling2_mini_mlxserve_pre)

Runs of 22 Nov 2026. mlx-serve 26.11.4-pre-release.1 wrote 146.8 tok/s on Inkling 2 Mini at its max, on its latest start, and 160.5 on the start before. With the model's own sampler it wrote 104.5. With its drafts off the same pack wrote 107.4 at the max and 105.2 with the sampler. So text by text the drafts were faster on all 10 long code replies, with a middle ratio of 1.32, and level with the sampler. Every reply I read back was reasoning text, though the request switched thinking off.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on the mlx-serve 26.11.4 pre-release, greedy at temperature 0, new code, replies of up to 2,048 tokens. At a 1K prompt, drafts off 107.4, drafts on first start 160.5, drafts on second start 146.8. At 4K, 105.6, 131.3 and 138.7.](20_inkling2_mini_mlxserve_pre/chart_max.png)

</details>

## 19. [Seven builds on TensorFold 1.3.3, a version refresh](19_tensorfold_133_refresh)

Runs of 22 Nov 2026. I see no speed change on TensorFold 1.3.3 on any of these seven builds. Text by text against the latest 1.3.2 start, the middle ratio sits between 0.96 and 1.06 on every test but two, and the replies I checked are the same. One was Qwen3.8 27B with its own sampler, 136.2 tok/s on its first 1.3.3 start against 161.3 on 1.3.2. Run again on one night, the two releases wrote 147.0 and 147.3 over 20 requests each, so that was a low start and not the release. The other is Hy4-flash 8-bit with the draft-bits switch and its own sampler, 1.08, with 1.3.3 faster on only 3 of 5 texts. One thing is new. GLM-5.3 Flash can now draft with a DFlash2 model on a Mac, and it wrote 84.2 tok/s with its own sampler against 79.8 with the built-in MTP drafts, with the same replies.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second, greedy at temperature 0, new code, replies of up to 2,048 tokens, 1K prompt, on TensorFold 1.3.2 and 1.3.3. Qwen3.8 27B 4-bit 328.9 and 315.3. Qwen3.8 Flash Next 4-bit 206.8 and 206.8. GLM-5.3 Flash 4-bit 101.4 and 102.1. GLM-5.3 Flash oQ4e 80.7 and 81.2. Hy4-flash 4-bit 64.6 and 61.8. Qwen3.8 Flash Next 6-bit 200.1 and 201.3. Hy4-flash 8-bit at defaults 47.6 and 46.7.](19_tensorfold_133_refresh/chart_max.png)

</details>

## 18. [DeepSeek V4.1 Flash on TensorFold 1.3.3, the release](18_dsv41_tensorfold_133)

Runs of 22 Nov 2026. TensorFold 1.3.3 wrote 108.0 tok/s on DeepSeek V4.1 Flash at its max and 74.5 with the model's own sampler. TensorFold 1.3.0 wrote 75.2 and 45.7 on the same night, so 1.3.3 is 1.44 and 1.63 times as fast. It was faster on every same-text pair, 58 of 58 and 55 of 55, on two starts. The answers did not change. 250 of 250 short greedy answers match 1.3.0, and so do the replies to the engine author's own 16 prompts, greedy and sampled. The release matches the main-branch build of finding 17 in speed and in text.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for DeepSeek V4.1 Flash, TensorFold 1.3.0 against TensorFold 1.3.3. Greedy code with replies of up to 2,048 tokens at a 4K prompt, 75.2 and 108.0. Greedy code with 512-token replies at 4K, 69.5 and 94.6. Greedy prose at 1K, 53.9 and 74.5. The model's own sampler on mixed text at 4K, 45.7 and 74.5.](18_dsv41_tensorfold_133/chart_133.png)

</details>

## 17. [DeepSeek V4.1 Flash on TensorFold main at 1093b795, now in release 1.3.3](17_dsv41_tensorfold_main_1093b795)

Runs of 22 Nov 2026. Now in a release. TensorFold 1.3.3 holds this change, and finding 18 is the run on the release. As written before the release. TensorFold main at 1093b795, not in a release yet, wrote 105.5 tok/s on DeepSeek V4.1 Flash at its max and 71.2 with the model's own sampler. TensorFold 1.3.0 wrote 74.5 and 44.6 on the same night, so main is 1.42 and 1.60 times as fast. It was faster on every same-text pair, 58 of 58 and 55 of 55, on two starts. The answers did not change. 250 of 250 short greedy answers match 1.3.0, and so do the replies to the author's own 16 prompts, greedy and sampled. On those 16 prompts I measured 102.3 tok/s, within 1% of the pull request's own table.

<details>
<summary>Chart</summary>

![Paired bars of writing speed in tokens per second for DeepSeek V4.1 Flash, TensorFold 1.3.0 against TensorFold main at 1093b795, which is in no release yet. Greedy code with replies of up to 2,048 tokens at a 4K prompt, 74.5 and 105.5. Greedy code with 512-token replies at 4K, 66.5 and 92.1. Greedy prose at 1K, 51.8 and 72.1. The model's own sampler on mixed text at 4K, 44.6 and 71.2.](17_dsv41_tensorfold_main_1093b795/chart_main.png)

</details>

## 16. [Five models on oMLX 0.8.2, a version refresh](16_omlx_082_refresh)

Runs of 21 and 22 Nov 2026. I see no speed change on oMLX 0.8.2 on any of the five models. Text by text against the earlier start, the middle ratio sits between 0.95 and 1.05 in every test. Hy4-flash oQ4h wrote the same text as on 0.8.1 on 100 of 100 short replies, and Qwen3.8 Flash Next full wrote the same answers as on 0.8.0 on 250 of 250. One line moved a lot by my own rule and I do not read it as a change. Inkling 2 Mini's max is 83.5, 88.5 and then 85.3 tok/s on three 0.8.2 starts against 96.3 on the 0.8.1 start, with overlapping ranges.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second, greedy at temperature 0, new code, replies of up to 2,048 tokens, 1K prompt, drafts on at the default depth. On oMLX 0.8.2 against the earlier start. GLM-5.3 Flash oQ4e 76.0 against 78.7. Hy4-flash oQ4h 76.8 against 75.6. Inkling 2 Mini, third start, 85.3 against 96.3. Inkling 2 Small 52.7 against 51.6. Qwen3.8 Flash Next full 50.8 against 49.4.](16_omlx_082_refresh/chart_max.png)

</details>

## 15. [GLM-5.3 Flash, an all-4-bit build against a mixed 4-bit and 8-bit build](15_glm53_flash_two_builds)

Runs of 21 Nov 2026. On TensorFold 1.3.2 with no drafts, TensorFold's all-4-bit build wrote 73.4 tok/s and the oQ4e build, which keeps 290 of its 419 tensors at 8 bits, wrote 50.9. oMLX 0.8.1 gave 72.5 and 51.7. With MTP drafts the all-4-bit build reached 102.0 tok/s at its max on TensorFold and oQ4e 82.9. The oQ4e build predicted fixed text slightly better, 0.4849 against 0.5079 nats a token, lower on 21 of 24 texts.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for two builds of GLM-5.3 Flash, greedy at temperature 0, new code, 512-token replies, 1K prompt. TensorFold with no drafts, 73.4 for the all-4-bit build and 50.9 for oQ4e. TensorFold with MTP drafts, 101.5 and 74.6. oMLX with no drafts, 72.5 and 51.7. oMLX with MTP drafts, 88.9 and 80.7.](15_glm53_flash_two_builds/chart_builds.png)

</details>

## 14. [Inkling 2 Mini on oMLX 0.8.1, max and median speed](14_inkling2_mini_omlx_081)

Runs of 21 Nov 2026. oMLX 0.8.1 wrote 96.3 tok/s on Inkling 2 Mini oQ4e at its max and 65.9 with the model's own sampler, on the day the model came out. With drafts off the same build wrote 54.5 and 54.4, so the drafts gave 1.8 times at the max. The smaller oQ3e build wrote 105.1 and 67.1. Every timed reply was reasoning text, though the request switched thinking off. The server held 16.6 GiB.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Inkling 2 Mini on oMLX 0.8.1, greedy at temperature 0, new code, replies of up to 2,048 tokens. oQ4e with drafts on 96.3 at a 1K prompt and 80.1 at 4K. oQ4e with drafts off 54.5 and 53.7. oQ3e with drafts on 100.6 and 105.1.](14_inkling2_mini_omlx_081/chart_max.png)

</details>

## 13. [DeepSeek V4.1 Flash with 1 to 8 users on one Mac, mlx-serve 26.11.3](13_dsv41_mlxserve_several_users)

Runs of 21 to 22 Nov 2026. One Mac wrote 55.5 to 57.4 tok/s for one user on DeepSeek V4.1 Flash at full precision on stock mlx-serve 26.11.3, and 115.0 to 116.2 tok/s in total with 8 users at once, about 15 each. Short open questions, 768-token replies, reasoning effort max, temperature 0, the test of a public two-Mac write-up. Every reply was reasoning text. With several users the drafts hardly landed. Added 22 Nov 2026. On a 3-bit pack, the one I take the write-up to have run on its one Studio, the same Mac wrote 61.1 to 69.8 tok/s for one user and 139.8 to 140.9 in total with 8 users, about 1.2 times the full-precision pack.

<details>
<summary>Chart</summary>

![Paired horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on mlx-serve 26.11.3 on one Mac. With 1 user, 55.5 in total and 56.4 each. With 2 users, 74.1 and 38.1. With 4 users, 97.0 and 25.0. With 8 users, 115.7 and 15.0.](13_dsv41_mlxserve_several_users/chart_users.png)

</details>

## 12. [Tencent Hy4-flash on oMLX 0.8.1, with thinking off and on](12_hy4_flash_omlx_081)

Runs of 21 Nov 2026. oMLX 0.8.1 wrote 75.6 tok/s on Hy4-flash oQ4h on new code with thinking switched off, and 53.7 with the model's own sampler. Those replies are answer text. With no thinking setting the model thinks, and oMLX wrote 54.4 and 54.0. Thinking off built the 46-token prompt the model's own chat template renders for it, and the replies I read back were clean. With drafts off the build wrote about 35 tok/s, so the drafts gave 2.1 to 2.2 times on answer text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Hy4-flash oQ4h on oMLX 0.8.1, greedy at temperature 0, new code, replies of up to 2,048 tokens. With thinking off, 75.6 at a 1K prompt and 73.5 at 4K. With no thinking setting, 53.8 and 54.4.](12_hy4_flash_omlx_081/chart_max.png)

</details>

## 11. [Three Qwen builds on TensorFold 1.3.2, a version refresh](11_qwen38_tensorfold_132)

Runs of 21 Nov 2026. On TensorFold 1.3.2, on two server starts, Qwen3.8 27B 4-bit wrote 315.1 and 328.9 tok/s at its max and 157.4 and 161.3 with its own sampler. Qwen3.8 Flash Next 4-bit wrote 219.4 and 206.8, and the 6-bit build 199.8 and 200.1. On each build 250 of 250 short greedy answers match 1.3.0. On easy text Flash Next 4-bit wrote 7% faster than on 1.3.0 on both starts. The DeepSeek server did not compile at the 1.3.2 tag here, so that line stays on 1.3.0.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second on TensorFold 1.3.2, greedy at temperature 0, new code, replies of up to 2,048 tokens, the second of two server starts. Qwen3.8 27B 4-bit 328.9 at a 1K prompt and 241.6 at 4K. Qwen3.8 Flash Next 4-bit 206.8 and 194.6. Qwen3.8 Flash Next 6-bit 200.1 and 190.2.](11_qwen38_tensorfold_132/chart_max.png)

</details>

## 10. [Tencent Hy4-flash on TensorFold 1.3.2, max and median speed](10_hy4_flash_tensorfold_132)

Runs of 21 Nov 2026. At its defaults TensorFold 1.3.2 wrote 65.3 and then 64.6 tok/s on Hy4-flash 4-bit at its max, on a morning and an evening start, and 50.8 and 47.6 on the 8-bit build, with thinking on. One switch from the engine's source, TF_HY4_DRAFT_BITS=8, was faster on every code text on both builds on two starts each. Against the default start of the same evening it wrote 71.5 against 64.6 on the 4-bit build and 53.4 against 47.6 on the 8-bit build, with the same text on 100 of 100 short replies. With drafts off the builds wrote 42.2 and 34.0 on code. Nearly every timed reply was reasoning text. With thinking switched off through the API the replies went off course on both builds, so there is no thinking-off line.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second for Hy4-flash on TensorFold 1.3.2, greedy at temperature 0, new code, thinking on, replies of up to 2,048 tokens, at the defaults and with TF_HY4_DRAFT_BITS=8. The 4-bit build writes 64.6 and 71.5 at a 1K prompt, and 60.4 and 70.7 at 4K. The 8-bit build writes 47.6 and 53.4 at 1K, and 46.8 and 52.0 at 4K.](10_hy4_flash_tensorfold_132/chart_max.png)

</details>

## 9. [Four more models on oMLX 0.8.0, max and median speed](09_omlx_080_four_models)

Runs of 20 to 21 Nov 2026. On oMLX 0.8.0, GLM-5.3 Flash 4-bit wrote 80.2 tok/s at its max and 67.8 with its own sampler. Inkling 2 Small wrote 51.6 and 42.2. Qwen3.8 Flash Next at full precision wrote 53.6 with draft depth fixed at 4, 49.4 at the default, and 33.6 and 33.2 with its own sampler. GLM-5.3 4-bit wrote 24.6 and 24.5. Three of the four wrote reasoning text.

<details>
<summary>Chart</summary>

![Bars of writing speed in tokens per second on oMLX 0.8.0, greedy at temperature 0, new code, replies of up to 2,048 tokens. GLM-5.3 Flash 4-bit 80.2 at a 1K prompt and 74.7 at 4K. Inkling 2 Small 51.6 and 48.6. Qwen3.8 Flash Next full at the default depth 49.3 and 48.9.](09_omlx_080_four_models/chart_max.png)

</details>

## 8. [DeepSeek V4.1 Flash on mlx-serve 26.11.3, pushing the max](08_dsv41_mlxserve_26113)

Runs of 20 Nov 2026. mlx-serve 26.11.3 wrote 93.8 and 95.3 tok/s on the Lossless pack on two starts, on new code at its defaults with replies of up to 2,048 tokens at a 4K prompt. With the model's own sampler it wrote 57.5. With the output head kept dense, one start wrote 91.6 on the same code test and 57.9 sampled, and 179 of 250 short greedy answers matched the default start. Copying the prompt it wrote 167.0 and counting from 1 it wrote 121.5. The defaults are not bit-exact, by the server log. Qwen3.8 27B full wrote 6.8 tok/s sampled on one start.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on mlx-serve 26.11.3 at its defaults, greedy at temperature 0. At a 1K prompt, 91.9 writing new code, 167.0 copying the prompt and 121.4 counting from 1. At a 4K prompt, 93.8, 162.3 and 121.5.](08_dsv41_mlxserve_26113/chart_tasks.png)

</details>

## 7. [Qwen3.8 27B and Flash Next on TensorFold 1.3.0, pushing the max](07_qwen38_tensorfold_130)

Runs of 20 Nov 2026. TensorFold 1.3.0 wrote 331.3 tok/s on Qwen3.8 27B 4-bit on new code with replies of up to 2,048 tokens at a 1K prompt, 7.3 times `mlx-lm` 0.32.2 on the same weights, and 148.2 with the model's own sampler at 4K, 3.4 times. Copying the prompt it wrote 824.0. Flash Next 4-bit wrote 204.4, 126.7 sampled and 292.2 copying. Flash Next 6-bit wrote 193.0 and 117.4 sampled.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for Qwen3.8 27B 4-bit, greedy at temperature 0. At a 1K prompt, mlx-lm 0.32.2 writes 45.1 on new code, TensorFold 1.3.0 writes 331.3 on new code and 841.0 copying the prompt. At a 4K prompt, 44.2, 250.8 and 659.1.](07_qwen38_tensorfold_130/chart_27b.png)

</details>

## 6. [DeepSeek V4.1 Flash on TensorFold 1.3.0, pushing the max](06_dsv41_tensorfold_130_max_push)

Runs of 20 Nov 2026. At its defaults TensorFold 1.3.0 wrote 76.4 and 75.6 tok/s on two starts on new code with replies of up to 2,048 tokens at a 4K prompt. With 512-token replies at a 1K prompt it wrote 159.1 tok/s copying the prompt and 106.9 counting from 1. None of six draft settings separated from the defaults, with cell medians at 0.95 to 1.06 times.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on TensorFold 1.3.0 with drafts at defaults, greedy at temperature 0. At a 1K prompt, 74.1 writing new code, 159.1 copying the prompt and 106.9 counting from 1. At a 4K prompt, 76.4, 146.3 and 105.3.](06_dsv41_tensorfold_130_max_push/chart_tasks.png)

</details>

## 5. [DeepSeek V4.1 Flash on oMLX 0.8.0, pushing the max](05_dsv41_omlx_080_max_push)

Runs of 20 Nov 2026. With draft depth fixed at 5 and replies of up to 2,048 tokens, oMLX 0.8.0 wrote 84.1 and 81.3 tok/s on new code at a 1K prompt on two starts, against 77.2 and 76.2 at the default depth. With 512-token replies at a 4K prompt the same setting wrote 118.3 tok/s copying the prompt and 114.0 counting from 1. With the model's own sampler fixed depth 5 was slower, 50.5 against 57.9 tok/s.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on oMLX 0.8.0 with draft depth fixed at 5, greedy at temperature 0. At a 1K prompt, 84.1 writing new code, 114.7 copying the prompt and 113.0 counting from 1. At a 4K prompt, 82.7, 118.3 and 114.0.](05_dsv41_omlx_080_max_push/chart_tasks.png)

</details>

## 4. [DeepSeek V4.1 Flash on TensorFold 1.3.0 against 1.2.10](04_dsv41_tensorfold_130)

Runs of 20 Nov 2026. On two server starts each, in both orders, TensorFold 1.3.0 read prompts 3% to 11% faster than 1.2.10 and wrote at the same speed with drafts on, 70.5 against 69.5 tok/s greedy on code. 17 of 68 replies on 1.3.0 held one pause of 0.25 to 0.58 s, and none did on 1.2.10. With drafts off, on one start each, 1.3.0 wrote 40.5 tok/s against 44.7.

<details>
<summary>Chart</summary>

![Horizontal bars of prefill speed in tokens per second for DeepSeek V4.1 Flash on TensorFold at 1K, 4K and 32K prompts. Version 1.2.10 reads 662.0, 986.4 and 1,334.1. Version 1.3.0 reads 707.8, 1,042.4 and 1,379.8.](04_dsv41_tensorfold_130/chart_prefill.png)

</details>

## 3. [DeepSeek V4.1 Flash on oMLX 0.8.0, max and median speed](03_dsv41_omlx_080)

Runs of 20 Nov 2026. oMLX 0.8.0 wrote 71.2 tok/s on DeepSeek V4.1 Flash oQ4e-mtp, greedy on code at its default draft depth, and 56.5 with the model's own sampler on mixed text. Deeper draft settings gave 65.8 to 78.7, inside the noise between server starts.

<details>
<summary>Chart</summary>

![Horizontal bars of writing speed in tokens per second for DeepSeek V4.1 Flash on oMLX 0.8.0 at 1K, 4K and 32K prompts, greedy at temperature 0 on code. With 128-token replies, 58.2, 61.3 and 55.4. With 512-token replies, 71.2, 69.5 and 69.4.](03_dsv41_omlx_080/chart_decode.png)

</details>

## 2. [Ten open-weight models, from 4K to 1M tokens](02_ten_models_4k_to_1m)

Runs of 16 to 18 Nov 2026. Qwen3.8 Flash Next 4-bit wrote 124.1 tok/s at a 128K prompt and 93.2 at 1M. DeepSeek V4.1 Flash 1017 Lossless wrote 55.0 to 58.3 tok/s at every length from 4K to 1M.

<details>
<summary>Chart</summary>

![Ten small line charts of prefill speed in tokens per second at 4K, 32K, 128K, 512K and 1M prompts. Qwen3.8 Flash Next reads fastest at every size, 4,046.2 at 4K on the 4-bit build and 2,705.6 at 1M on the BF16 build. DeepSeek V4.1 Flash reads 2,851.8 at 4K and 1,642.7 at 1M. GLM-5.3 4-bit reads 645.7 at 4K. The two Qwen3.8 27B builds are shown up to 128K only.](02_ten_models_4k_to_1m/chart_prefill.png)

</details>

## 1. [TensorFold with a draft model on Qwen3.8-27B 4-bit](01_tensorfold_qwen38-27b_4bit)

Runs of 13 Nov 2026. TensorFold 1.2.7 with the DFlash2 draft wrote 145.7 tok/s at a 1K prompt. `mlx-lm` 0.32.2 wrote 44.5 on the same weights. That is 3.3 times.

<details>
<summary>Chart</summary>

![Bar chart of writing speed for Qwen3.8-27B 4-bit on a Mac Studio M5 Ultra 512 GB, one user. At a 1K prompt, mlx-lm 0.32.2 writes 44.5 tokens per second, TensorFold 1.2.7 with no draft model writes 48.7, and TensorFold 1.2.7 with the DFlash2 draft model writes 145.7. At a 32K prompt the three write 39.5, 43.4 and 118.7.](01_tensorfold_qwen38-27b_4bit/card.png)

</details>

Follow [@LazyLocalLLM on X](https://x.com/LazyLocalLLM) for new benchmarks.
