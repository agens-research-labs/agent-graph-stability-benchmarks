# Test of the prompt v5 of split

a-graph: a-graph 0.14.0. Samples: fec63cd078fc07f0f6dca3874479ea86, 0e1d0f6884f32475be10cb63a27478be, 3e85c3e819e3b61d0ae04873ee99180f, 7232233bcc5b15303d6fe00eba0278b4, 5adcca9bdaa59347247cab8146a89b01. Repetitions: 3.
Old: split of benchmark 2 (run_2026-11-25_13-50-47), first 3 repetitions of the same samples. New: the node split alone with the new prompt.

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions (spaces ignored). Fields: fields of the labels copied in all the repetitions / in some / in none. Copied: median share of the report copied in the section.

## gemma4-31b-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.000 | 0.023 | 4/5 | 4/5 | 95%/0%/5% | 95%/0%/5% | 0.8% | 0.4% |
| addresses | 0.009 | 0.007 | 4/5 | 4/5 | 100%/0%/0% | 79%/0%/21% | 1.0% | 0.5% |
| people | 0.028 | 0.037 | 2/5 | 2/5 | 95%/5%/0% | 91%/0%/9% | 2.4% | 1.2% |
| finances | 0.161 | 0.043 | 1/5 | 3/5 | 100%/0%/0% | 100%/0%/0% | 1.7% | 1.2% |
| texts | 0.102 | 0.056 | 1/5 | 3/5 | 78%/11%/11% | 89%/0%/11% | 6.2% | 6.1% |
| all | 0.069 | 0.054 | 0/5 | 1/5 | 96%/2%/2% | 90%/0%/10% | 10.7% | 8.8% |

Lines given by split: mean overlap between two repetitions (lines given in both / lines given in either, spaces ignored), and the share of the lines given that are lines of the report as they are written (spaces ignored).

| Section | Overlap | Lines of the report |
|---|---|---|
| identity | 0.93 | 84% |
| addresses | 0.98 | 87% |
| people | 0.85 | 68% |
| finances | 0.95 | 87% |
| texts | 0.82 | 79% |

## haiku-5.5-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.301 | 0.083 | 0/5 | 1/5 | 95%/0%/5% | 85%/5%/10% | 2.5% | 0.7% |
| addresses | 0.221 | 0.052 | 0/5 | 2/5 | 96%/4%/0% | 71%/14%/14% | 1.6% | 0.5% |
| people | 0.308 | 0.053 | 0/5 | 1/5 | 91%/9%/0% | 91%/0%/9% | 3.7% | 1.5% |
| finances | 0.441 | 0.295 | 0/5 | 0/5 | 100%/0%/0% | 100%/0%/0% | 3.8% | 1.4% |
| texts | 0.286 | 0.229 | 0/5 | 0/5 | 67%/22%/11% | 56%/33%/11% | 9.4% | 5.7% |
| all | 0.327 | 0.166 | 0/5 | 0/5 | 93%/5%/2% | 83%/8%/9% | 19.8% | 8.9% |

Lines given by split: mean overlap between two repetitions (lines given in both / lines given in either, spaces ignored), and the share of the lines given that are lines of the report as they are written (spaces ignored).

| Section | Overlap | Lines of the report |
|---|---|---|
| identity | 0.83 | 90% |
| addresses | 0.91 | 97% |
| people | 0.88 | 96% |
| finances | 0.43 | 66% |
| texts | 0.29 | 82% |
