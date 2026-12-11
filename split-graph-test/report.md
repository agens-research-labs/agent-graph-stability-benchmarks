# Test of the graph split with a prompt of split for each model

a-graph: a-graph 0.14.0. Samples: fec63cd078fc07f0f6dca3874479ea86, 0e1d0f6884f32475be10cb63a27478be, 3e85c3e819e3b61d0ae04873ee99180f, 7232233bcc5b15303d6fe00eba0278b4, 5adcca9bdaa59347247cab8146a89b01. Repetitions: 3. Prompt of split: gpt-oss-20b-cloud v4, gemma4-31b-cloud v1, haiku-5.5-cloud v4.

Sources: single = the single node of benchmark 1; benchmark 2 = the graph split of benchmark 2 (old prompt of split); test = the node split alone in split-prompt-test with the same prompt; graph = this test. First 3 repetitions of each. Every source of a model is computed on the samples complete in all of them.

## gpt-oss-20b-cloud, prompt v4, reasoning medium

Every node at reasoning medium, the single node too (run by this test); benchmark 2 and the test of split ran at the level of benchmark_config.yml.

Runs completed: 15/15. Failed attempts: 0. Samples complete in all the sources: 5/5.

### The fields of the record

Entropy: mean entropy in bits (Miller-Madow) of the 26 short fields over the 3 repetitions, values normalized as in the benchmark (0 = the same value every time). Empty: share of the values left empty. Long texts: mean dispersion (1 − ROUGE-L) of the two long texts.

| Group | Entropy single | benchmark 2 | graph | Empty single | benchmark 2 | graph |
|---|---|---|---|---|---|---|
| identity | 0.000 | - | 0.093 | 20% | - | 27% |
| addresses | 0.292 | - | 0.631 | 10% | - | 17% |
| people | 0.302 | - | 0.468 | 31% | - | 50% |
| finances | 0.077 | - | 0.554 | 0% | - | 9% |
| texts | 0.413 | - | 0.232 | 80% | - | 87% |
| all | 0.198 | - | 0.435 | 21% | - | 31% |

Long texts: 0.177 in single, - in benchmark 2, 0.184 in graph.
Records judged not valid: - in benchmark 2, 2 in graph, out of 15.

### Split

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions. Fields: fields of the labels in all the repetitions / in some / in none. Copied: median share of the report in the section. Overlap: lines chosen in both / lines chosen in either, mean over the pairs of repetitions. There is no test of this prompt outside the graph.

| Section | Dispersion b2 | test | graph | Same text b2 | test | graph | Fields b2 | test | graph | Copied b2 | test | graph | Overlap test | graph |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity | - | - | 0.101 | - | - | 2/5 | - | - | 85%/10%/5% | - | - | 0.8% | - | 0.79 |
| addresses | - | - | 0.116 | - | - | 2/5 | - | - | 68%/18%/14% | - | - | 0.7% | - | 0.79 |
| people | - | - | 0.063 | - | - | 1/5 | - | - | 86%/5%/9% | - | - | 2.3% | - | 0.88 |
| finances | - | - | 0.356 | - | - | 0/5 | - | - | 60%/40%/0% | - | - | 1.0% | - | 0.48 |
| texts | - | - | 0.115 | - | - | 0/5 | - | - | 44%/33%/22% | - | - | 6.4% | - | 0.76 |
| all | - | - | 0.125 | - | - | 0/5 | - | - | 72%/19%/9% | - | - | 9.4% | - | 0.75 |

## gemma4-31b-cloud, prompt v1

Runs completed: 15/15. Failed attempts: 0. Samples complete in all the sources: 5/5.

### The fields of the record

Entropy: mean entropy in bits (Miller-Madow) of the 26 short fields over the 3 repetitions, values normalized as in the benchmark (0 = the same value every time). Empty: share of the values left empty. Long texts: mean dispersion (1 − ROUGE-L) of the two long texts.

| Group | Entropy single | benchmark 2 | graph | Empty single | benchmark 2 | graph |
|---|---|---|---|---|---|---|
| identity | 0.000 | 0.000 | 0.000 | 20% | 20% | 20% |
| addresses | 0.000 | 0.077 | 0.000 | 7% | 10% | 20% |
| people | 0.132 | 0.132 | 0.191 | 32% | 36% | 36% |
| finances | 0.270 | 0.077 | 0.000 | 0% | 0% | 0% |
| texts | 0.232 | 0.463 | 0.348 | 70% | 47% | 63% |
| all | 0.116 | 0.107 | 0.078 | 19% | 19% | 23% |

Long texts: 0.038 in single, 0.045 in benchmark 2, 0.000 in graph.
Records judged not valid: 0 in benchmark 2, 0 in graph, out of 15.

### Split

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions. Fields: fields of the labels in all the repetitions / in some / in none. Copied: median share of the report in the section.

| Section | Dispersion b2 | test | graph | Same text b2 | test | graph | Fields b2 | test | graph | Copied b2 | test | graph |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity | 0.000 | 0.002 | 0.006 | 4/5 | 4/5 | 3/5 | 95%/0%/5% | 95%/0%/5% | 95%/0%/5% | 0.8% | 0.8% | 0.8% |
| addresses | 0.009 | 0.014 | 0.040 | 4/5 | 2/5 | 2/5 | 100%/0%/0% | 100%/0%/0% | 100%/0%/0% | 1.0% | 1.0% | 1.0% |
| people | 0.028 | 0.057 | 0.067 | 2/5 | 2/5 | 1/5 | 95%/5%/0% | 95%/0%/5% | 95%/0%/5% | 2.4% | 2.3% | 2.6% |
| finances | 0.161 | 0.065 | 0.063 | 1/5 | 3/5 | 3/5 | 100%/0%/0% | 100%/0%/0% | 100%/0%/0% | 1.7% | 1.0% | 1.0% |
| texts | 0.102 | 0.001 | 0.007 | 1/5 | 4/5 | 3/5 | 78%/11%/11% | 100%/0%/0% | 100%/0%/0% | 6.2% | 7.7% | 7.6% |
| all | 0.069 | 0.023 | 0.028 | 0/5 | 2/5 | 0/5 | 96%/2%/2% | 98%/0%/2% | 98%/0%/2% | 10.7% | 11.3% | 11.4% |

## haiku-5.5-cloud, prompt v4

Runs completed: 15/15. Failed attempts: 0. Samples complete in all the sources: 5/5.

### The fields of the record

Entropy: mean entropy in bits (Miller-Madow) of the 26 short fields over the 3 repetitions, values normalized as in the benchmark (0 = the same value every time). Empty: share of the values left empty. Long texts: mean dispersion (1 − ROUGE-L) of the two long texts.

| Group | Entropy single | benchmark 2 | graph | Empty single | benchmark 2 | graph |
|---|---|---|---|---|---|---|
| identity | 0.000 | 0.000 | 0.000 | 20% | 20% | 28% |
| addresses | 0.262 | 0.378 | 0.039 | 7% | 13% | 20% |
| people | 0.158 | 0.435 | 0.225 | 33% | 31% | 38% |
| finances | 0.000 | 0.077 | 0.000 | 0% | 0% | 7% |
| texts | 0.413 | 1.033 | 0.438 | 63% | 63% | 83% |
| all | 0.135 | 0.302 | 0.103 | 19% | 20% | 28% |

Long texts: 0.079 in single, 0.247 in benchmark 2, 0.030 in graph.
Records judged not valid: 6 in benchmark 2, 4 in graph, out of 15.

### Split

Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section is the same in all the repetitions. Fields: fields of the labels in all the repetitions / in some / in none. Copied: median share of the report in the section. Overlap: lines chosen in both / lines chosen in either, mean over the pairs of repetitions.

| Section | Dispersion b2 | test | graph | Same text b2 | test | graph | Fields b2 | test | graph | Copied b2 | test | graph | Overlap test | graph |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity | 0.301 | 0.069 | 0.039 | 0/5 | 3/5 | 3/5 | 95%/0%/5% | 90%/5%/5% | 90%/0%/10% | 2.5% | 0.8% | 0.9% | 0.86 | 0.92 |
| addresses | 0.221 | 0.119 | 0.056 | 0/5 | 2/5 | 4/5 | 96%/4%/0% | 79%/14%/7% | 79%/7%/14% | 1.6% | 0.5% | 0.5% | 0.80 | 0.92 |
| people | 0.308 | 0.045 | 0.027 | 0/5 | 1/5 | 2/5 | 91%/9%/0% | 91%/0%/9% | 91%/0%/9% | 3.7% | 1.8% | 1.6% | 0.90 | 0.93 |
| finances | 0.441 | 0.117 | 0.070 | 0/5 | 0/5 | 0/5 | 100%/0%/0% | 100%/0%/0% | 100%/0%/0% | 3.8% | 1.3% | 1.1% | 0.72 | 0.82 |
| texts | 0.286 | 0.121 | 0.040 | 0/5 | 0/5 | 1/5 | 67%/22%/11% | 100%/0%/0% | 100%/0%/0% | 9.4% | 11.8% | 7.5% | 0.78 | 0.90 |
| all | 0.327 | 0.119 | 0.046 | 0/5 | 0/5 | 0/5 | 93%/5%/2% | 90%/5%/5% | 90%/2%/8% | 19.8% | 15.1% | 10.9% | 0.77 | 0.88 |

Files of the line numbers left by failed attempts, deleted at the end: 0.
