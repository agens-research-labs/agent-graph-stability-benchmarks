# Test of the prompt v3 of split

a-graph: a-graph 0.14.0. Samples: fec63cd078fc07f0f6dca3874479ea86, 0e1d0f6884f32475be10cb63a27478be, 3e85c3e819e3b61d0ae04873ee99180f, 7232233bcc5b15303d6fe00eba0278b4, 5adcca9bdaa59347247cab8146a89b01. Repetitions: 3.
Old: split of benchmark 2 (run_2026-11-25_13-50-47), first 3 repetitions of the same samples. New: the node split alone with the new prompt.

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions (spaces ignored). Fields: fields of the labels copied in all the repetitions / in some / in none. Copied: median share of the report copied in the section.

## gpt-oss-20b-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.289 | 0.170 | 1/5 | 3/5 | 95%/0%/5% | 45%/25%/30% | 1.0% | 0.7% |
| addresses | 0.228 | 0.195 | 0/5 | 3/5 | 86%/14%/0% | 50%/18%/32% | 1.0% | 0.7% |
| people | 0.194 | 0.155 | 1/5 | 2/5 | 73%/18%/9% | 55%/18%/27% | 1.6% | 1.4% |
| finances | 0.388 | 0.327 | 0/5 | 1/5 | 90%/10%/0% | 40%/30%/30% | 2.4% | 1.1% |
| texts | 0.358 | 0.172 | 0/5 | 2/5 | 44%/33%/22% | 33%/22%/44% | 6.6% | 4.5% |
| all | 0.341 | 0.197 | 0/5 | 1/5 | 82%/13%/5% | 46%/22%/31% | 13.1% | 9.2% |

Lines chosen by split: mean overlap between two repetitions (lines chosen in both / lines chosen in either), and the numbers given that are not lines of the report.

| Section | Overlap | Numbers out of the report |
|---|---|---|
| identity | 0.80 | 0 |
| addresses | 0.70 | 0 |
| people | 0.82 | 0 |
| finances | 0.57 | 0 |
| texts | 0.77 | 0 |

## gemma4-31b-cloud

Samples complete with the new prompt: 4/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.000 | 0.000 | 3/4 | 4/4 | 94%/0%/6% | 94%/0%/6% | 0.7% | 0.7% |
| addresses | 0.011 | 0.091 | 3/4 | 2/4 | 100%/0%/0% | 95%/0%/5% | 1.0% | 0.9% |
| people | 0.028 | 0.025 | 2/4 | 2/4 | 94%/6%/0% | 82%/12%/6% | 2.4% | 3.2% |
| finances | 0.201 | 0.030 | 0/4 | 1/4 | 100%/0%/0% | 100%/0%/0% | 1.4% | 1.8% |
| texts | 0.110 | 0.016 | 1/4 | 2/4 | 71%/14%/14% | 100%/0%/0% | 5.0% | 6.4% |
| all | 0.077 | 0.027 | 0/4 | 1/4 | 95%/3%/3% | 94%/3%/4% | 10.4% | 11.1% |

Lines chosen by split: mean overlap between two repetitions (lines chosen in both / lines chosen in either), and the numbers given that are not lines of the report.

| Section | Overlap | Numbers out of the report |
|---|---|---|
| identity | 1.00 | 0 |
| addresses | 0.85 | 0 |
| people | 0.95 | 0 |
| finances | 0.94 | 0 |
| texts | 0.94 | 0 |

## haiku-5.5-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.301 | 0.556 | 0/5 | 0/5 | 95%/0%/5% | 80%/20%/0% | 2.5% | 8.9% |
| addresses | 0.221 | 0.352 | 0/5 | 0/5 | 96%/4%/0% | 89%/11%/0% | 1.6% | 1.6% |
| people | 0.308 | 0.219 | 0/5 | 0/5 | 91%/9%/0% | 73%/23%/5% | 3.7% | 3.9% |
| finances | 0.441 | 0.255 | 0/5 | 0/5 | 100%/0%/0% | 100%/0%/0% | 3.8% | 14.2% |
| texts | 0.286 | 0.326 | 0/5 | 0/5 | 67%/22%/11% | 78%/22%/0% | 9.4% | 33.3% |
| all | 0.327 | 0.340 | 0/5 | 0/5 | 93%/5%/2% | 85%/14%/1% | 19.8% | 73.4% |

Lines chosen by split: mean overlap between two repetitions (lines chosen in both / lines chosen in either), and the numbers given that are not lines of the report.

| Section | Overlap | Numbers out of the report |
|---|---|---|
| identity | 0.34 | 0 |
| addresses | 0.51 | 0 |
| people | 0.69 | 0 |
| finances | 0.63 | 1 |
| texts | 0.46 | 0 |
