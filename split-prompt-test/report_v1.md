# Test of the prompt v1 of split

a-graph: a-graph 0.14.0. Samples: fec63cd078fc07f0f6dca3874479ea86, 0e1d0f6884f32475be10cb63a27478be, 3e85c3e819e3b61d0ae04873ee99180f, 7232233bcc5b15303d6fe00eba0278b4, 5adcca9bdaa59347247cab8146a89b01. Repetitions: 3.
Old: split of benchmark 2 (run_2026-11-25_13-50-47), first 3 repetitions of the same samples. New: the node split alone with the new prompt.

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions (spaces ignored). Fields: fields of the labels copied in all the repetitions / in some / in none. Copied: median share of the report copied in the section.

## gpt-oss-20b-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.289 | 0.360 | 1/5 | 0/5 | 95%/0%/5% | 55%/30%/15% | 1.0% | 0.7% |
| addresses | 0.228 | 0.321 | 0/5 | 0/5 | 86%/14%/0% | 57%/32%/11% | 1.0% | 1.2% |
| people | 0.194 | 0.349 | 1/5 | 0/5 | 73%/18%/9% | 45%/45%/9% | 1.6% | 1.4% |
| finances | 0.388 | 0.444 | 0/5 | 1/5 | 90%/10%/0% | 40%/60%/0% | 2.4% | 0.6% |
| texts | 0.358 | 0.525 | 0/5 | 0/5 | 44%/33%/22% | 33%/56%/11% | 6.6% | 5.1% |
| all | 0.341 | 0.408 | 0/5 | 0/5 | 82%/13%/5% | 48%/42%/9% | 13.1% | 8.0% |

## gemma4-31b-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.000 | 0.002 | 4/5 | 4/5 | 95%/0%/5% | 95%/0%/5% | 0.8% | 0.8% |
| addresses | 0.009 | 0.014 | 4/5 | 2/5 | 100%/0%/0% | 100%/0%/0% | 1.0% | 1.0% |
| people | 0.028 | 0.057 | 2/5 | 2/5 | 95%/5%/0% | 95%/0%/5% | 2.4% | 2.3% |
| finances | 0.161 | 0.065 | 1/5 | 3/5 | 100%/0%/0% | 100%/0%/0% | 1.7% | 1.0% |
| texts | 0.102 | 0.001 | 1/5 | 4/5 | 78%/11%/11% | 100%/0%/0% | 6.2% | 7.7% |
| all | 0.069 | 0.023 | 0/5 | 2/5 | 96%/2%/2% | 98%/0%/2% | 10.7% | 11.3% |

## haiku-5.5-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.301 | 0.175 | 0/5 | 2/5 | 95%/0%/5% | 95%/0%/5% | 2.5% | 1.4% |
| addresses | 0.221 | 0.151 | 0/5 | 1/5 | 96%/4%/0% | 100%/0%/0% | 1.6% | 1.5% |
| people | 0.308 | 0.200 | 0/5 | 0/5 | 91%/9%/0% | 91%/5%/5% | 3.7% | 2.8% |
| finances | 0.441 | 0.449 | 0/5 | 0/5 | 100%/0%/0% | 100%/0%/0% | 3.8% | 1.5% |
| texts | 0.286 | 0.335 | 0/5 | 0/5 | 67%/22%/11% | 78%/11%/11% | 9.4% | 6.4% |
| all | 0.327 | 0.278 | 0/5 | 0/5 | 93%/5%/2% | 95%/2%/3% | 19.8% | 11.4% |
