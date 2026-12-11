# Test of the prompt v2 of split

a-graph: a-graph 0.14.0. Samples: fec63cd078fc07f0f6dca3874479ea86, 0e1d0f6884f32475be10cb63a27478be, 3e85c3e819e3b61d0ae04873ee99180f, 7232233bcc5b15303d6fe00eba0278b4, 5adcca9bdaa59347247cab8146a89b01. Repetitions: 3.
Old: split of benchmark 2 (run_2026-11-25_13-50-47), first 3 repetitions of the same samples. New: the node split alone with the new prompt.

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions (spaces ignored). Fields: fields of the labels copied in all the repetitions / in some / in none. Copied: median share of the report copied in the section.

## gpt-oss-20b-cloud

Samples complete with the new prompt: 4/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.257 | 0.168 | 1/4 | 1/4 | 100%/0%/0% | 100%/0%/0% | 1.4% | 1.1% |
| addresses | 0.128 | 0.104 | 0/4 | 2/4 | 100%/0%/0% | 100%/0%/0% | 1.1% | 0.8% |
| people | 0.117 | 0.155 | 1/4 | 0/4 | 76%/18%/6% | 71%/29%/0% | 2.5% | 2.6% |
| finances | 0.374 | 0.556 | 0/4 | 0/4 | 100%/0%/0% | 71%/29%/0% | 2.4% | 4.1% |
| texts | 0.315 | 0.296 | 0/4 | 0/4 | 43%/43%/14% | 43%/43%/14% | 8.1% | 8.3% |
| all | 0.297 | 0.306 | 0/4 | 0/4 | 89%/8%/3% | 83%/16%/1% | 13.9% | 15.9% |

## gemma4-31b-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.000 | 0.054 | 4/5 | 2/5 | 95%/0%/5% | 95%/0%/5% | 0.8% | 0.8% |
| addresses | 0.009 | 0.009 | 4/5 | 4/5 | 100%/0%/0% | 96%/0%/4% | 1.0% | 0.5% |
| people | 0.028 | 0.008 | 2/5 | 3/5 | 95%/5%/0% | 91%/0%/9% | 2.4% | 1.2% |
| finances | 0.161 | 0.044 | 1/5 | 2/5 | 100%/0%/0% | 100%/0%/0% | 1.7% | 1.7% |
| texts | 0.102 | 0.118 | 1/5 | 3/5 | 78%/11%/11% | 89%/11%/0% | 6.2% | 7.3% |
| all | 0.069 | 0.092 | 0/5 | 0/5 | 96%/2%/2% | 95%/1%/4% | 10.7% | 11.3% |

## haiku-5.5-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.301 | 0.237 | 0/5 | 1/5 | 95%/0%/5% | 85%/10%/5% | 2.5% | 0.9% |
| addresses | 0.221 | 0.261 | 0/5 | 0/5 | 96%/4%/0% | 68%/32%/0% | 1.6% | 1.2% |
| people | 0.308 | 0.226 | 0/5 | 0/5 | 91%/9%/0% | 82%/9%/9% | 3.7% | 2.6% |
| finances | 0.441 | 0.537 | 0/5 | 0/5 | 100%/0%/0% | 100%/0%/0% | 3.8% | 3.7% |
| texts | 0.286 | 0.293 | 0/5 | 0/5 | 67%/22%/11% | 44%/44%/11% | 9.4% | 4.1% |
| all | 0.327 | 0.340 | 0/5 | 0/5 | 93%/5%/2% | 79%/17%/4% | 19.8% | 13.3% |
