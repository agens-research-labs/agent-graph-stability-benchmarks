# Test of the prompt v4 of split

a-graph: a-graph 0.14.0. Samples: fec63cd078fc07f0f6dca3874479ea86, 0e1d0f6884f32475be10cb63a27478be, 3e85c3e819e3b61d0ae04873ee99180f, 7232233bcc5b15303d6fe00eba0278b4, 5adcca9bdaa59347247cab8146a89b01. Repetitions: 3.
Old: split of benchmark 2 (run_2026-11-25_13-50-47), first 3 repetitions of the same samples. New: the node split alone with the new prompt.

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions (spaces ignored). Fields: fields of the labels copied in all the repetitions / in some / in none. Copied: median share of the report copied in the section.

## gpt-oss-20b-cloud

Samples complete with the new prompt: 3/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.199 | 0.254 | 1/3 | 2/3 | 100%/0%/0% | 64%/36%/0% | 1.0% | 0.8% |
| addresses | 0.119 | 0.247 | 0/3 | 2/3 | 100%/0%/0% | 62%/38%/0% | 1.1% | 0.9% |
| people | 0.101 | 0.253 | 1/3 | 0/3 | 77%/23%/0% | 62%/38%/0% | 3.3% | 2.2% |
| finances | 0.302 | 0.401 | 0/3 | 0/3 | 100%/0%/0% | 50%/50%/0% | 2.4% | 1.3% |
| texts | 0.356 | 0.246 | 0/3 | 0/3 | 40%/40%/20% | 60%/40%/0% | 9.5% | 8.1% |
| all | 0.284 | 0.272 | 0/3 | 0/3 | 89%/9%/2% | 60%/40%/0% | 14.6% | 13.1% |

Lines chosen by split: mean overlap between two repetitions (lines chosen in both / lines chosen in either), and the numbers given that are not lines of the report.

| Section | Overlap | Numbers out of the report |
|---|---|---|
| identity | 0.70 | 0 |
| addresses | 0.74 | 0 |
| people | 0.65 | 0 |
| finances | 0.52 | 0 |
| texts | 0.70 | 0 |

## gemma4-31b-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.000 | 0.000 | 4/5 | 5/5 | 95%/0%/5% | 95%/0%/5% | 0.8% | 0.8% |
| addresses | 0.009 | 0.000 | 4/5 | 5/5 | 100%/0%/0% | 82%/0%/18% | 1.0% | 0.7% |
| people | 0.028 | 0.066 | 2/5 | 1/5 | 95%/5%/0% | 91%/0%/9% | 2.4% | 2.8% |
| finances | 0.161 | 0.016 | 1/5 | 3/5 | 100%/0%/0% | 100%/0%/0% | 1.7% | 0.9% |
| texts | 0.102 | 0.033 | 1/5 | 2/5 | 78%/11%/11% | 67%/22%/11% | 6.2% | 7.3% |
| all | 0.069 | 0.036 | 0/5 | 1/5 | 96%/2%/2% | 89%/2%/9% | 10.7% | 11.6% |

Lines chosen by split: mean overlap between two repetitions (lines chosen in both / lines chosen in either), and the numbers given that are not lines of the report.

| Section | Overlap | Numbers out of the report |
|---|---|---|
| identity | 1.00 | 0 |
| addresses | 1.00 | 0 |
| people | 0.91 | 0 |
| finances | 0.94 | 0 |
| texts | 0.86 | 0 |

## haiku-5.5-cloud

Samples complete with the new prompt: 5/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.301 | 0.069 | 0/5 | 3/5 | 95%/0%/5% | 90%/5%/5% | 2.5% | 0.8% |
| addresses | 0.221 | 0.119 | 0/5 | 2/5 | 96%/4%/0% | 79%/14%/7% | 1.6% | 0.5% |
| people | 0.308 | 0.045 | 0/5 | 1/5 | 91%/9%/0% | 91%/0%/9% | 3.7% | 1.8% |
| finances | 0.441 | 0.117 | 0/5 | 0/5 | 100%/0%/0% | 100%/0%/0% | 3.8% | 1.3% |
| texts | 0.286 | 0.121 | 0/5 | 0/5 | 67%/22%/11% | 100%/0%/0% | 9.4% | 11.8% |
| all | 0.327 | 0.119 | 0/5 | 0/5 | 93%/5%/2% | 90%/5%/5% | 19.8% | 15.1% |

Lines chosen by split: mean overlap between two repetitions (lines chosen in both / lines chosen in either), and the numbers given that are not lines of the report.

| Section | Overlap | Numbers out of the report |
|---|---|---|
| identity | 0.86 | 0 |
| addresses | 0.80 | 0 |
| people | 0.90 | 0 |
| finances | 0.72 | 0 |
| texts | 0.78 | 0 |
