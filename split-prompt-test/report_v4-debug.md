# Test of the prompt v4 of split

a-graph: a-graph 0.14.0. Samples: fec63cd078fc07f0f6dca3874479ea86, 0e1d0f6884f32475be10cb63a27478be, 3e85c3e819e3b61d0ae04873ee99180f, 7232233bcc5b15303d6fe00eba0278b4, 5adcca9bdaa59347247cab8146a89b01. Repetitions: 3.
Old: split of benchmark 2 (run_2026-11-25_13-50-47), first 3 repetitions of the same samples. New: the node split alone with the new prompt.

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions (spaces ignored). Fields: fields of the labels copied in all the repetitions / in some / in none. Copied: median share of the report copied in the section.

## gpt-oss-20b-cloud

Samples complete with the new prompt: 3/5 (old and new are computed on these samples only)

| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |
|---|---|---|---|---|---|---|---|---|
| identity | 0.199 | 0.444 | 1/3 | 1/3 | 100%/0%/0% | 36%/45%/18% | 1.0% | 0.8% |
| addresses | 0.119 | 0.453 | 0/3 | 1/3 | 100%/0%/0% | 38%/62%/0% | 1.1% | 0.6% |
| people | 0.101 | 0.522 | 1/3 | 0/3 | 77%/23%/0% | 38%/62%/0% | 3.3% | 1.4% |
| finances | 0.302 | 0.542 | 0/3 | 0/3 | 100%/0%/0% | 50%/50%/0% | 2.4% | 1.3% |
| texts | 0.356 | 0.532 | 0/3 | 0/3 | 40%/40%/20% | 20%/60%/20% | 9.5% | 5.1% |
| all | 0.284 | 0.540 | 0/3 | 0/3 | 89%/9%/2% | 38%/57%/6% | 14.6% | 14.4% |

Lines chosen by split: mean overlap between two repetitions (lines chosen in both / lines chosen in either), and the numbers given that are not lines of the report.

| Section | Overlap | Numbers out of the report |
|---|---|---|
| identity | 0.56 | 0 |
| addresses | 0.54 | 0 |
| people | 0.37 | 0 |
| finances | 0.40 | 0 |
| texts | 0.38 | 0 |
