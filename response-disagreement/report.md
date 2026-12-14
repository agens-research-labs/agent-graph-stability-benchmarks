# Response disagreement

Protocol in PROTOCOL.md. Model-free; nothing of the benchmarks is changed. Exploratory: no test, no correction. A pair is a report and a field. Invariant: the same answer, after the normalization of the benchmarks (`run.value`), in all the repetitions; two empty answers are equal. D: pairs of repetitions with different answers / R(R−1)/2 (45 with R = 10). Per report: mean over the pairs of the field set in the report, then over the reports; difference per report, first configuration minus the second, 95% interval by paired bootstrap over the reports (`run.bootstrap`). Pooled: over all the pairs together. The classes of D are descriptive, not thresholds of containment.

All the controls of the protocol passed (out.txt).

# Questions 1 and 2: invariant pairs and disagreement probability

## Benchmark 1, gpt-oss-20b-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs graph | 107 | 2782 | 0.648 | 0.701 | -0.054 [-0.075, -0.032] | 0.648 (1802) | 0.701 (1951) |
| group identity (5) | single vs graph | 107 | 535 | 0.834 | 0.914 | -0.080 [-0.118, -0.043] | 0.834 (446) | 0.914 (489) |
| group addresses (6) | single vs graph | 107 | 642 | 0.589 | 0.727 | -0.139 [-0.188, -0.089] | 0.589 (378) | 0.727 (467) |
| group people (7) | single vs graph | 107 | 749 | 0.579 | 0.569 | 0.011 [-0.029, 0.048] | 0.579 (434) | 0.569 (426) |
| group finances (6) | single vs graph | 107 | 642 | 0.620 | 0.699 | -0.079 [-0.123, -0.036] | 0.620 (398) | 0.699 (449) |
| group texts (2) | single vs graph | 107 | 214 | 0.682 | 0.561 | 0.121 [0.065, 0.178] | 0.682 (146) | 0.561 (120) |
| agent people (7) | graph vs graph_fixed | 108 | 756 | 0.573 | 0.594 | -0.021 [-0.048, 0.005] | 0.573 (433) | 0.594 (449) |
| agent finances (6) | graph vs graph_fixed | 108 | 648 | 0.702 | 0.693 | 0.009 [-0.020, 0.039] | 0.702 (455) | 0.693 (449) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs graph | 107 | 2782 | 0.159 | 0.142 | 0.016 [0.005, 0.028] | 0.159 | 0.142 |
| group identity (5) | single vs graph | 107 | 535 | 0.060 | 0.031 | 0.030 [0.016, 0.044] | 0.060 | 0.031 |
| group addresses (6) | single vs graph | 107 | 642 | 0.180 | 0.121 | 0.060 [0.035, 0.083] | 0.180 | 0.121 |
| group people (7) | single vs graph | 107 | 749 | 0.182 | 0.199 | -0.016 [-0.036, 0.003] | 0.182 | 0.199 |
| group finances (6) | single vs graph | 107 | 642 | 0.182 | 0.140 | 0.042 [0.019, 0.064] | 0.182 | 0.140 |
| group texts (2) | single vs graph | 107 | 214 | 0.187 | 0.295 | -0.108 [-0.144, -0.073] | 0.187 | 0.295 |
| agent people (7) | graph vs graph_fixed | 108 | 756 | 0.197 | 0.187 | 0.010 [0.000, 0.021] | 0.197 | 0.187 |
| agent finances (6) | graph vs graph_fixed | 108 | 648 | 0.139 | 0.149 | -0.010 [-0.025, 0.003] | 0.139 | 0.149 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs graph | 0.215 (599/2782) | 0.332 (599/1802) | 0.211 (586/2782) | 0.300 (586/1951) |
| group identity (5) | single vs graph | 0.191 (102/535) | 0.229 (102/446) | 0.232 (124/535) | 0.254 (124/489) |
| group addresses (6) | single vs graph | 0.140 (90/642) | 0.238 (90/378) | 0.154 (99/642) | 0.212 (99/467) |
| group people (7) | single vs graph | 0.318 (238/749) | 0.548 (238/434) | 0.287 (215/749) | 0.505 (215/426) |
| group finances (6) | single vs graph | 0.039 (25/642) | 0.063 (25/398) | 0.053 (34/642) | 0.076 (34/449) |
| group texts (2) | single vs graph | 0.673 (144/214) | 0.986 (144/146) | 0.533 (114/214) | 0.950 (114/120) |
| agent people (7) | graph vs graph_fixed | 0.294 (222/756) | 0.513 (222/433) | 0.299 (226/756) | 0.503 (226/449) |
| agent finances (6) | graph vs graph_fixed | 0.062 (40/648) | 0.088 (40/455) | 0.048 (31/648) | 0.069 (31/449) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs graph) | single | 2782 | 1802 | 281 | 271 | 428 |
| 26 short fields (single vs graph) | graph | 2782 | 1951 | 224 | 211 | 396 |

## Benchmark 1, gemma4-31b-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs graph | 108 | 2808 | 0.920 | 0.927 | -0.008 [-0.020, 0.005] | 0.920 (2582) | 0.927 (2604) |
| group identity (5) | single vs graph | 108 | 540 | 0.985 | 0.987 | -0.002 [-0.015, 0.009] | 0.985 (532) | 0.987 (533) |
| group addresses (6) | single vs graph | 108 | 648 | 0.952 | 0.955 | -0.003 [-0.028, 0.023] | 0.952 (617) | 0.955 (619) |
| group people (7) | single vs graph | 108 | 756 | 0.892 | 0.881 | 0.011 [-0.017, 0.038] | 0.892 (674) | 0.881 (666) |
| group finances (6) | single vs graph | 108 | 648 | 0.941 | 0.968 | -0.026 [-0.059, 0.006] | 0.941 (610) | 0.968 (627) |
| group texts (2) | single vs graph | 108 | 216 | 0.690 | 0.736 | -0.046 [-0.102, 0.009] | 0.690 (149) | 0.736 (159) |
| agent people (7) | graph vs graph_fixed | 108 | 756 | 0.881 | 0.889 | -0.008 [-0.024, 0.008] | 0.881 (666) | 0.889 (672) |
| agent finances (6) | graph vs graph_fixed | 108 | 648 | 0.968 | 0.960 | 0.008 [-0.003, 0.022] | 0.968 (627) | 0.960 (622) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs graph | 108 | 2808 | 0.036 | 0.033 | 0.003 [-0.003, 0.010] | 0.036 | 0.033 |
| group identity (5) | single vs graph | 108 | 540 | 0.007 | 0.006 | 0.001 [-0.004, 0.007] | 0.007 | 0.006 |
| group addresses (6) | single vs graph | 108 | 648 | 0.016 | 0.020 | -0.004 [-0.016, 0.008] | 0.016 | 0.020 |
| group people (7) | single vs graph | 108 | 756 | 0.047 | 0.050 | -0.003 [-0.017, 0.011] | 0.047 | 0.050 |
| group finances (6) | single vs graph | 108 | 648 | 0.023 | 0.011 | 0.012 [-0.002, 0.028] | 0.023 | 0.011 |
| group texts (2) | single vs graph | 108 | 216 | 0.175 | 0.147 | 0.028 [-0.000, 0.056] | 0.175 | 0.147 |
| agent people (7) | graph vs graph_fixed | 108 | 756 | 0.050 | 0.045 | 0.005 [-0.001, 0.011] | 0.050 | 0.045 |
| agent finances (6) | graph vs graph_fixed | 108 | 648 | 0.011 | 0.015 | -0.004 [-0.010, 0.001] | 0.011 | 0.015 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs graph | 0.249 (700/2808) | 0.271 (700/2582) | 0.254 (714/2808) | 0.274 (714/2604) |
| group identity (5) | single vs graph | 0.263 (142/540) | 0.267 (142/532) | 0.259 (140/540) | 0.263 (140/533) |
| group addresses (6) | single vs graph | 0.187 (121/648) | 0.196 (121/617) | 0.181 (117/648) | 0.189 (117/619) |
| group people (7) | single vs graph | 0.370 (280/756) | 0.415 (280/674) | 0.378 (286/756) | 0.429 (286/666) |
| group finances (6) | single vs graph | 0.076 (49/648) | 0.080 (49/610) | 0.090 (58/648) | 0.093 (58/627) |
| group texts (2) | single vs graph | 0.500 (108/216) | 0.725 (108/149) | 0.523 (113/216) | 0.711 (113/159) |
| agent people (7) | graph vs graph_fixed | 0.378 (286/756) | 0.429 (286/666) | 0.384 (290/756) | 0.432 (290/672) |
| agent finances (6) | graph vs graph_fixed | 0.090 (58/648) | 0.093 (58/627) | 0.083 (54/648) | 0.087 (54/622) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs graph) | single | 2808 | 2582 | 69 | 56 | 101 |
| 26 short fields (single vs graph) | graph | 2808 | 2604 | 51 | 64 | 89 |

## Benchmark 1, haiku-5.5-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs graph | 108 | 2808 | 0.860 | 0.858 | 0.001 [-0.017, 0.021] | 0.860 (2414) | 0.858 (2410) |
| group identity (5) | single vs graph | 108 | 540 | 0.970 | 0.978 | -0.007 [-0.024, 0.009] | 0.970 (524) | 0.978 (528) |
| group addresses (6) | single vs graph | 108 | 648 | 0.875 | 0.877 | -0.002 [-0.035, 0.032] | 0.875 (567) | 0.877 (568) |
| group people (7) | single vs graph | 108 | 756 | 0.811 | 0.787 | 0.024 [-0.013, 0.062] | 0.811 (613) | 0.787 (595) |
| group finances (6) | single vs graph | 108 | 648 | 0.895 | 0.926 | -0.031 [-0.073, 0.009] | 0.895 (580) | 0.926 (600) |
| group texts (2) | single vs graph | 108 | 216 | 0.602 | 0.551 | 0.051 [-0.014, 0.116] | 0.602 (130) | 0.551 (119) |
| agent people (7) | graph vs graph_fixed | 108 | 756 | 0.787 | 0.794 | -0.007 [-0.024, 0.012] | 0.787 (595) | 0.794 (600) |
| agent finances (6) | graph vs graph_fixed | 108 | 648 | 0.926 | 0.932 | -0.006 [-0.026, 0.014] | 0.926 (600) | 0.932 (604) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs graph | 108 | 2808 | 0.065 | 0.069 | -0.004 [-0.012, 0.003] | 0.065 | 0.069 |
| group identity (5) | single vs graph | 108 | 540 | 0.013 | 0.010 | 0.003 [-0.005, 0.011] | 0.013 | 0.010 |
| group addresses (6) | single vs graph | 108 | 648 | 0.046 | 0.049 | -0.003 [-0.018, 0.012] | 0.046 | 0.049 |
| group people (7) | single vs graph | 108 | 756 | 0.082 | 0.096 | -0.014 [-0.031, 0.003] | 0.082 | 0.096 |
| group finances (6) | single vs graph | 108 | 648 | 0.041 | 0.032 | 0.010 [-0.006, 0.026] | 0.041 | 0.032 |
| group texts (2) | single vs graph | 108 | 216 | 0.268 | 0.300 | -0.033 [-0.070, 0.005] | 0.268 | 0.300 |
| agent people (7) | graph vs graph_fixed | 108 | 756 | 0.096 | 0.090 | 0.005 [-0.003, 0.014] | 0.096 | 0.090 |
| agent finances (6) | graph vs graph_fixed | 108 | 648 | 0.032 | 0.031 | 0.001 [-0.009, 0.010] | 0.032 | 0.031 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs graph | 0.252 (707/2808) | 0.293 (707/2414) | 0.241 (676/2808) | 0.280 (676/2410) |
| group identity (5) | single vs graph | 0.256 (138/540) | 0.263 (138/524) | 0.254 (137/540) | 0.259 (137/528) |
| group addresses (6) | single vs graph | 0.185 (120/648) | 0.212 (120/567) | 0.171 (111/648) | 0.195 (111/568) |
| group people (7) | single vs graph | 0.376 (284/756) | 0.463 (284/613) | 0.364 (275/756) | 0.462 (275/595) |
| group finances (6) | single vs graph | 0.088 (57/648) | 0.098 (57/580) | 0.074 (48/648) | 0.080 (48/600) |
| group texts (2) | single vs graph | 0.500 (108/216) | 0.831 (108/130) | 0.486 (105/216) | 0.882 (105/119) |
| agent people (7) | graph vs graph_fixed | 0.364 (275/756) | 0.462 (275/595) | 0.364 (275/756) | 0.458 (275/600) |
| agent finances (6) | graph vs graph_fixed | 0.074 (48/648) | 0.080 (48/600) | 0.080 (52/648) | 0.086 (52/604) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs graph) | single | 2808 | 2414 | 110 | 111 | 173 |
| 26 short fields (single vs graph) | graph | 2808 | 2410 | 94 | 113 | 191 |

## Benchmark 2, gpt-oss-20b-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 107 | 2782 | 0.648 | 0.396 | 0.252 [0.216, 0.288] | 0.648 (1802) | 0.396 (1102) |
| group identity (5) | single vs split | 107 | 535 | 0.834 | 0.536 | 0.297 [0.232, 0.363] | 0.834 (446) | 0.536 (287) |
| group addresses (6) | single vs split | 107 | 642 | 0.589 | 0.372 | 0.217 [0.154, 0.280] | 0.589 (378) | 0.372 (239) |
| group people (7) | single vs split | 107 | 749 | 0.579 | 0.378 | 0.202 [0.155, 0.246] | 0.579 (434) | 0.378 (283) |
| group finances (6) | single vs split | 107 | 642 | 0.620 | 0.298 | 0.322 [0.248, 0.396] | 0.620 (398) | 0.298 (191) |
| group texts (2) | single vs split | 107 | 214 | 0.682 | 0.477 | 0.206 [0.131, 0.280] | 0.682 (146) | 0.477 (102) |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.541 | 0.939 | -0.398 [-0.456, -0.344] | 0.541 (292) | 0.939 (507) |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.378 | 0.782 | -0.404 [-0.469, -0.344] | 0.378 (245) | 0.782 (507) |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.384 | 0.692 | -0.308 [-0.353, -0.266] | 0.384 (290) | 0.692 (523) |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.304 | 0.699 | -0.395 [-0.469, -0.321] | 0.304 (197) | 0.699 (453) |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.481 | 0.773 | -0.292 [-0.366, -0.222] | 0.481 (104) | 0.773 (167) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 107 | 2782 | 0.159 | 0.275 | -0.117 [-0.134, -0.101] | 0.159 | 0.275 |
| group identity (5) | single vs split | 107 | 535 | 0.060 | 0.175 | -0.115 [-0.138, -0.090] | 0.060 | 0.175 |
| group addresses (6) | single vs split | 107 | 642 | 0.180 | 0.277 | -0.096 [-0.127, -0.068] | 0.180 | 0.277 |
| group people (7) | single vs split | 107 | 749 | 0.182 | 0.298 | -0.116 [-0.140, -0.091] | 0.182 | 0.298 |
| group finances (6) | single vs split | 107 | 642 | 0.182 | 0.334 | -0.153 [-0.190, -0.114] | 0.182 | 0.334 |
| group texts (2) | single vs split | 107 | 214 | 0.187 | 0.265 | -0.078 [-0.120, -0.035] | 0.187 | 0.265 |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.173 | 0.025 | 0.148 [0.129, 0.168] | 0.173 | 0.025 |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.274 | 0.092 | 0.182 [0.150, 0.217] | 0.274 | 0.092 |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.295 | 0.136 | 0.160 [0.138, 0.183] | 0.295 | 0.136 |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.331 | 0.130 | 0.201 [0.162, 0.240] | 0.331 | 0.130 |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.262 | 0.124 | 0.138 [0.096, 0.184] | 0.262 | 0.124 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs split | 0.215 (599/2782) | 0.332 (599/1802) | 0.208 (578/2782) | 0.525 (578/1102) |
| group identity (5) | single vs split | 0.191 (102/535) | 0.229 (102/446) | 0.194 (104/535) | 0.362 (104/287) |
| group addresses (6) | single vs split | 0.140 (90/642) | 0.238 (90/378) | 0.142 (91/642) | 0.381 (91/239) |
| group people (7) | single vs split | 0.318 (238/749) | 0.548 (238/434) | 0.334 (250/749) | 0.883 (250/283) |
| group finances (6) | single vs split | 0.039 (25/642) | 0.063 (25/398) | 0.048 (31/642) | 0.162 (31/191) |
| group texts (2) | single vs split | 0.673 (144/214) | 0.986 (144/146) | 0.477 (102/214) | 1.000 (102/102) |
| agent identity (5) | split vs split_fixed | 0.202 (109/540) | 0.373 (109/292) | 0.315 (170/540) | 0.335 (170/507) |
| agent addresses (6) | split vs split_fixed | 0.150 (97/648) | 0.396 (97/245) | 0.259 (168/648) | 0.331 (168/507) |
| agent people (7) | split vs split_fixed | 0.340 (257/756) | 0.886 (257/290) | 0.460 (348/756) | 0.665 (348/523) |
| agent finances (6) | split vs split_fixed | 0.057 (37/648) | 0.188 (37/197) | 0.137 (89/648) | 0.196 (89/453) |
| agent texts (2) | split vs split_fixed | 0.481 (104/216) | 1.000 (104/104) | 0.704 (152/216) | 0.910 (152/167) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs split) | single | 2782 | 1802 | 281 | 271 | 428 |
| 26 short fields (single vs split) | split | 2782 | 1102 | 496 | 414 | 770 |

## Benchmark 2, gemma4-31b-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 108 | 2808 | 0.920 | 0.823 | 0.097 [0.077, 0.115] | 0.920 (2582) | 0.823 (2311) |
| group identity (5) | single vs split | 108 | 540 | 0.985 | 0.970 | 0.015 [-0.002, 0.033] | 0.985 (532) | 0.970 (524) |
| group addresses (6) | single vs split | 108 | 648 | 0.952 | 0.890 | 0.062 [0.022, 0.105] | 0.952 (617) | 0.890 (577) |
| group people (7) | single vs split | 108 | 756 | 0.892 | 0.757 | 0.135 [0.099, 0.169] | 0.892 (674) | 0.757 (572) |
| group finances (6) | single vs split | 108 | 648 | 0.941 | 0.792 | 0.150 [0.096, 0.202] | 0.941 (610) | 0.792 (513) |
| group texts (2) | single vs split | 108 | 216 | 0.690 | 0.579 | 0.111 [0.046, 0.176] | 0.690 (149) | 0.579 (125) |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.970 | 0.991 | -0.020 [-0.037, -0.007] | 0.970 (524) | 0.991 (535) |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.890 | 0.952 | -0.062 [-0.100, -0.029] | 0.890 (577) | 0.952 (617) |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.757 | 0.930 | -0.173 [-0.208, -0.138] | 0.757 (572) | 0.930 (703) |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.792 | 0.966 | -0.174 [-0.219, -0.133] | 0.792 (513) | 0.966 (626) |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.579 | 0.875 | -0.296 [-0.361, -0.231] | 0.579 (125) | 0.875 (189) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 108 | 2808 | 0.036 | 0.081 | -0.044 [-0.052, -0.036] | 0.036 | 0.081 |
| group identity (5) | single vs split | 108 | 540 | 0.007 | 0.011 | -0.004 [-0.012, 0.002] | 0.007 | 0.011 |
| group addresses (6) | single vs split | 108 | 648 | 0.016 | 0.044 | -0.028 [-0.048, -0.011] | 0.016 | 0.044 |
| group people (7) | single vs split | 108 | 756 | 0.047 | 0.106 | -0.059 [-0.078, -0.040] | 0.047 | 0.106 |
| group finances (6) | single vs split | 108 | 648 | 0.023 | 0.094 | -0.071 [-0.095, -0.047] | 0.023 | 0.094 |
| group texts (2) | single vs split | 108 | 216 | 0.175 | 0.234 | -0.058 [-0.096, -0.021] | 0.175 | 0.234 |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.011 | 0.004 | 0.007 [0.002, 0.013] | 0.011 | 0.004 |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.044 | 0.021 | 0.024 [0.009, 0.041] | 0.044 | 0.021 |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.106 | 0.028 | 0.077 [0.060, 0.095] | 0.106 | 0.028 |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.094 | 0.011 | 0.083 [0.062, 0.104] | 0.094 | 0.011 |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.234 | 0.052 | 0.182 [0.140, 0.228] | 0.234 | 0.052 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs split | 0.249 (700/2808) | 0.271 (700/2582) | 0.267 (751/2808) | 0.325 (751/2311) |
| group identity (5) | single vs split | 0.263 (142/540) | 0.267 (142/532) | 0.259 (140/540) | 0.267 (140/524) |
| group addresses (6) | single vs split | 0.187 (121/648) | 0.196 (121/617) | 0.225 (146/648) | 0.253 (146/577) |
| group people (7) | single vs split | 0.370 (280/756) | 0.415 (280/674) | 0.389 (294/756) | 0.514 (294/572) |
| group finances (6) | single vs split | 0.076 (49/648) | 0.080 (49/610) | 0.111 (72/648) | 0.140 (72/513) |
| group texts (2) | single vs split | 0.500 (108/216) | 0.725 (108/149) | 0.458 (99/216) | 0.792 (99/125) |
| agent identity (5) | split vs split_fixed | 0.259 (140/540) | 0.267 (140/524) | 0.263 (142/540) | 0.265 (142/535) |
| agent addresses (6) | split vs split_fixed | 0.225 (146/648) | 0.253 (146/577) | 0.252 (163/648) | 0.264 (163/617) |
| agent people (7) | split vs split_fixed | 0.389 (294/756) | 0.514 (294/572) | 0.439 (332/756) | 0.472 (332/703) |
| agent finances (6) | split vs split_fixed | 0.111 (72/648) | 0.140 (72/513) | 0.148 (96/648) | 0.153 (96/626) |
| agent texts (2) | split vs split_fixed | 0.458 (99/216) | 0.792 (99/125) | 0.532 (115/216) | 0.608 (115/189) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs split) | single | 2808 | 2582 | 69 | 56 | 101 |
| 26 short fields (single vs split) | split | 2808 | 2311 | 107 | 172 | 218 |

## Benchmark 2, haiku-5.5-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 108 | 2808 | 0.860 | 0.654 | 0.206 [0.179, 0.232] | 0.860 (2414) | 0.654 (1836) |
| group identity (5) | single vs split | 108 | 540 | 0.970 | 0.906 | 0.065 [0.037, 0.093] | 0.970 (524) | 0.906 (489) |
| group addresses (6) | single vs split | 108 | 648 | 0.875 | 0.656 | 0.219 [0.159, 0.282] | 0.875 (567) | 0.656 (425) |
| group people (7) | single vs split | 108 | 756 | 0.811 | 0.513 | 0.298 [0.254, 0.341] | 0.811 (613) | 0.513 (388) |
| group finances (6) | single vs split | 108 | 648 | 0.895 | 0.730 | 0.165 [0.110, 0.225] | 0.895 (580) | 0.730 (473) |
| group texts (2) | single vs split | 108 | 216 | 0.602 | 0.282 | 0.319 [0.255, 0.389] | 0.602 (130) | 0.282 (61) |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.906 | 0.974 | -0.069 [-0.096, -0.043] | 0.906 (489) | 0.974 (526) |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.656 | 0.864 | -0.208 [-0.267, -0.154] | 0.656 (425) | 0.864 (560) |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.513 | 0.806 | -0.292 [-0.335, -0.250] | 0.513 (388) | 0.806 (609) |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.730 | 0.946 | -0.216 [-0.265, -0.168] | 0.730 (473) | 0.946 (613) |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.282 | 0.606 | -0.324 [-0.398, -0.255] | 0.282 (61) | 0.606 (131) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 108 | 2808 | 0.065 | 0.166 | -0.101 [-0.114, -0.087] | 0.065 | 0.166 |
| group identity (5) | single vs split | 108 | 540 | 0.013 | 0.031 | -0.018 [-0.029, -0.008] | 0.013 | 0.031 |
| group addresses (6) | single vs split | 108 | 648 | 0.046 | 0.131 | -0.085 [-0.112, -0.060] | 0.046 | 0.131 |
| group people (7) | single vs split | 108 | 756 | 0.082 | 0.228 | -0.146 [-0.169, -0.123] | 0.082 | 0.228 |
| group finances (6) | single vs split | 108 | 648 | 0.041 | 0.121 | -0.080 [-0.107, -0.054] | 0.041 | 0.121 |
| group texts (2) | single vs split | 108 | 216 | 0.268 | 0.526 | -0.258 [-0.309, -0.210] | 0.268 | 0.526 |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.031 | 0.010 | 0.021 [0.013, 0.030] | 0.031 | 0.010 |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.131 | 0.053 | 0.078 [0.056, 0.102] | 0.131 | 0.053 |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.228 | 0.078 | 0.150 [0.129, 0.170] | 0.228 | 0.078 |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.121 | 0.018 | 0.103 [0.076, 0.131] | 0.121 | 0.018 |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.526 | 0.208 | 0.318 [0.264, 0.374] | 0.526 | 0.208 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs split | 0.252 (707/2808) | 0.293 (707/2414) | 0.194 (546/2808) | 0.297 (546/1836) |
| group identity (5) | single vs split | 0.256 (138/540) | 0.263 (138/524) | 0.248 (134/540) | 0.274 (134/489) |
| group addresses (6) | single vs split | 0.185 (120/648) | 0.212 (120/567) | 0.159 (103/648) | 0.242 (103/425) |
| group people (7) | single vs split | 0.376 (284/756) | 0.463 (284/613) | 0.271 (205/756) | 0.528 (205/388) |
| group finances (6) | single vs split | 0.088 (57/648) | 0.098 (57/580) | 0.068 (44/648) | 0.093 (44/473) |
| group texts (2) | single vs split | 0.500 (108/216) | 0.831 (108/130) | 0.278 (60/216) | 0.984 (60/61) |
| agent identity (5) | split vs split_fixed | 0.248 (134/540) | 0.274 (134/489) | 0.261 (141/540) | 0.268 (141/526) |
| agent addresses (6) | split vs split_fixed | 0.159 (103/648) | 0.242 (103/425) | 0.207 (134/648) | 0.239 (134/560) |
| agent people (7) | split vs split_fixed | 0.271 (205/756) | 0.528 (205/388) | 0.368 (278/756) | 0.456 (278/609) |
| agent finances (6) | split vs split_fixed | 0.068 (44/648) | 0.093 (44/473) | 0.099 (64/648) | 0.104 (64/613) |
| agent texts (2) | split vs split_fixed | 0.278 (60/216) | 0.984 (60/61) | 0.449 (97/216) | 0.740 (97/131) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs split) | single | 2808 | 2414 | 110 | 111 | 173 |
| 26 short fields (single vs split) | split | 2808 | 1836 | 280 | 244 | 448 |

## Benchmark 3, gemma4-31b-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 107 | 2782 | 0.918 | 0.895 | 0.023 [0.006, 0.040] | 0.918 (2554) | 0.895 (2490) |
| group identity (5) | single vs split | 107 | 535 | 0.985 | 0.972 | 0.013 [-0.006, 0.032] | 0.985 (527) | 0.972 (520) |
| group addresses (6) | single vs split | 107 | 642 | 0.941 | 0.942 | -0.002 [-0.031, 0.030] | 0.941 (604) | 0.942 (605) |
| group people (7) | single vs split | 107 | 749 | 0.891 | 0.872 | 0.019 [-0.013, 0.051] | 0.891 (667) | 0.872 (653) |
| group finances (6) | single vs split | 107 | 642 | 0.944 | 0.883 | 0.061 [0.014, 0.107] | 0.944 (606) | 0.883 (567) |
| group texts (2) | single vs split | 107 | 214 | 0.701 | 0.678 | 0.023 [-0.028, 0.079] | 0.701 (150) | 0.678 (145) |
| agent identity (5) | split vs split_fixed | 107 | 535 | 0.972 | 0.983 | -0.011 [-0.024, 0.002] | 0.972 (520) | 0.983 (526) |
| agent addresses (6) | split vs split_fixed | 107 | 642 | 0.942 | 0.947 | -0.005 [-0.020, 0.009] | 0.942 (605) | 0.947 (608) |
| agent people (7) | split vs split_fixed | 107 | 749 | 0.872 | 0.924 | -0.052 [-0.072, -0.033] | 0.872 (653) | 0.924 (692) |
| agent finances (6) | split vs split_fixed | 107 | 642 | 0.883 | 0.955 | -0.072 [-0.107, -0.037] | 0.883 (567) | 0.955 (613) |
| agent texts (2) | split vs split_fixed | 107 | 214 | 0.678 | 0.850 | -0.173 [-0.229, -0.121] | 0.678 (145) | 0.850 (182) |
| **26 short fields** | single vs split_fixed | 107 | 2782 | 0.918 | 0.942 | -0.024 [-0.040, -0.009] | 0.918 (2554) | 0.942 (2621) |
| group identity (5) | single vs split_fixed | 107 | 535 | 0.985 | 0.983 | 0.002 [-0.013, 0.017] | 0.985 (527) | 0.983 (526) |
| group addresses (6) | single vs split_fixed | 107 | 642 | 0.941 | 0.947 | -0.006 [-0.036, 0.022] | 0.941 (604) | 0.947 (608) |
| group people (7) | single vs split_fixed | 107 | 749 | 0.891 | 0.924 | -0.033 [-0.061, -0.007] | 0.891 (667) | 0.924 (692) |
| group finances (6) | single vs split_fixed | 107 | 642 | 0.944 | 0.955 | -0.011 [-0.048, 0.025] | 0.944 (606) | 0.955 (613) |
| group texts (2) | single vs split_fixed | 107 | 214 | 0.701 | 0.850 | -0.150 [-0.215, -0.084] | 0.701 (150) | 0.850 (182) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 107 | 2782 | 0.036 | 0.047 | -0.011 [-0.019, -0.002] | 0.036 | 0.047 |
| group identity (5) | single vs split | 107 | 535 | 0.007 | 0.011 | -0.004 [-0.013, 0.004] | 0.007 | 0.011 |
| group addresses (6) | single vs split | 107 | 642 | 0.021 | 0.023 | -0.003 [-0.015, 0.010] | 0.021 | 0.023 |
| group people (7) | single vs split | 107 | 749 | 0.046 | 0.054 | -0.008 [-0.022, 0.007] | 0.046 | 0.054 |
| group finances (6) | single vs split | 107 | 642 | 0.024 | 0.044 | -0.020 [-0.041, 0.000] | 0.024 | 0.044 |
| group texts (2) | single vs split | 107 | 214 | 0.160 | 0.192 | -0.032 [-0.065, 0.002] | 0.160 | 0.192 |
| agent identity (5) | split vs split_fixed | 107 | 535 | 0.011 | 0.005 | 0.006 [0.001, 0.010] | 0.011 | 0.005 |
| agent addresses (6) | split vs split_fixed | 107 | 642 | 0.023 | 0.022 | 0.002 [-0.003, 0.007] | 0.023 | 0.022 |
| agent people (7) | split vs split_fixed | 107 | 749 | 0.054 | 0.028 | 0.026 [0.017, 0.035] | 0.054 | 0.028 |
| agent finances (6) | split vs split_fixed | 107 | 642 | 0.044 | 0.016 | 0.029 [0.014, 0.045] | 0.044 | 0.016 |
| agent texts (2) | split vs split_fixed | 107 | 214 | 0.192 | 0.064 | 0.128 [0.090, 0.168] | 0.192 | 0.064 |
| **26 short fields** | single vs split_fixed | 107 | 2782 | 0.036 | 0.022 | 0.014 [0.008, 0.021] | 0.036 | 0.022 |
| group identity (5) | single vs split_fixed | 107 | 535 | 0.007 | 0.005 | 0.002 [-0.005, 0.009] | 0.007 | 0.005 |
| group addresses (6) | single vs split_fixed | 107 | 642 | 0.021 | 0.022 | -0.001 [-0.012, 0.011] | 0.021 | 0.022 |
| group people (7) | single vs split_fixed | 107 | 749 | 0.046 | 0.028 | 0.018 [0.006, 0.031] | 0.046 | 0.028 |
| group finances (6) | single vs split_fixed | 107 | 642 | 0.024 | 0.016 | 0.009 [-0.007, 0.025] | 0.024 | 0.016 |
| group texts (2) | single vs split_fixed | 107 | 214 | 0.160 | 0.064 | 0.096 [0.056, 0.135] | 0.160 | 0.064 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs split | 0.250 (695/2782) | 0.272 (695/2554) | 0.266 (740/2782) | 0.297 (740/2490) |
| group identity (5) | single vs split | 0.264 (141/535) | 0.268 (141/527) | 0.260 (139/535) | 0.267 (139/520) |
| group addresses (6) | single vs split | 0.181 (116/642) | 0.192 (116/604) | 0.206 (132/642) | 0.218 (132/605) |
| group people (7) | single vs split | 0.372 (279/749) | 0.418 (279/667) | 0.377 (282/749) | 0.432 (282/653) |
| group finances (6) | single vs split | 0.075 (48/642) | 0.079 (48/606) | 0.104 (67/642) | 0.118 (67/567) |
| group texts (2) | single vs split | 0.519 (111/214) | 0.740 (111/150) | 0.561 (120/214) | 0.828 (120/145) |
| agent identity (5) | split vs split_fixed | 0.260 (139/535) | 0.267 (139/520) | 0.262 (140/535) | 0.266 (140/526) |
| agent addresses (6) | split vs split_fixed | 0.206 (132/642) | 0.218 (132/605) | 0.206 (132/642) | 0.217 (132/608) |
| agent people (7) | split vs split_fixed | 0.377 (282/749) | 0.432 (282/653) | 0.386 (289/749) | 0.418 (289/692) |
| agent finances (6) | split vs split_fixed | 0.104 (67/642) | 0.118 (67/567) | 0.120 (77/642) | 0.126 (77/613) |
| agent texts (2) | split vs split_fixed | 0.561 (120/214) | 0.828 (120/145) | 0.612 (131/214) | 0.720 (131/182) |
| 26 short fields | single vs split_fixed | 0.250 (695/2782) | 0.272 (695/2554) | 0.276 (769/2782) | 0.293 (769/2621) |
| group identity (5) | single vs split_fixed | 0.264 (141/535) | 0.268 (141/527) | 0.262 (140/535) | 0.266 (140/526) |
| group addresses (6) | single vs split_fixed | 0.181 (116/642) | 0.192 (116/604) | 0.206 (132/642) | 0.217 (132/608) |
| group people (7) | single vs split_fixed | 0.372 (279/749) | 0.418 (279/667) | 0.386 (289/749) | 0.418 (289/692) |
| group finances (6) | single vs split_fixed | 0.075 (48/642) | 0.079 (48/606) | 0.120 (77/642) | 0.126 (77/613) |
| group texts (2) | single vs split_fixed | 0.519 (111/214) | 0.740 (111/150) | 0.612 (131/214) | 0.720 (131/182) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs split) | single | 2782 | 2554 | 66 | 67 | 95 |
| 26 short fields (single vs split) | split | 2782 | 2490 | 68 | 112 | 112 |
| 26 short fields (single vs split_fixed) | single | 2782 | 2554 | 66 | 67 | 95 |
| 26 short fields (single vs split_fixed) | split_fixed | 2782 | 2621 | 63 | 45 | 53 |

## Benchmark 3, haiku-5.5-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 108 | 2808 | 0.866 | 0.762 | 0.104 [0.083, 0.124] | 0.866 (2432) | 0.762 (2141) |
| group identity (5) | single vs split | 108 | 540 | 0.972 | 0.894 | 0.078 [0.052, 0.106] | 0.972 (525) | 0.894 (483) |
| group addresses (6) | single vs split | 108 | 648 | 0.892 | 0.815 | 0.077 [0.034, 0.120] | 0.892 (578) | 0.815 (528) |
| group people (7) | single vs split | 108 | 756 | 0.821 | 0.680 | 0.142 [0.102, 0.180] | 0.821 (621) | 0.680 (514) |
| group finances (6) | single vs split | 108 | 648 | 0.895 | 0.770 | 0.125 [0.071, 0.182] | 0.895 (580) | 0.770 (499) |
| group texts (2) | single vs split | 108 | 216 | 0.593 | 0.542 | 0.051 [-0.009, 0.116] | 0.593 (128) | 0.542 (117) |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.894 | 0.983 | -0.089 [-0.115, -0.063] | 0.894 (483) | 0.983 (531) |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.815 | 0.883 | -0.068 [-0.099, -0.039] | 0.815 (528) | 0.883 (572) |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.680 | 0.829 | -0.149 [-0.180, -0.120] | 0.680 (514) | 0.829 (627) |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.770 | 0.923 | -0.153 [-0.199, -0.110] | 0.770 (499) | 0.923 (598) |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.542 | 0.699 | -0.157 [-0.213, -0.106] | 0.542 (117) | 0.699 (151) |
| **26 short fields** | single vs split_fixed | 108 | 2808 | 0.866 | 0.883 | -0.017 [-0.035, 0.001] | 0.866 (2432) | 0.883 (2479) |
| group identity (5) | single vs split_fixed | 108 | 540 | 0.972 | 0.983 | -0.011 [-0.026, 0.004] | 0.972 (525) | 0.983 (531) |
| group addresses (6) | single vs split_fixed | 108 | 648 | 0.892 | 0.883 | 0.009 [-0.029, 0.048] | 0.892 (578) | 0.883 (572) |
| group people (7) | single vs split_fixed | 108 | 756 | 0.821 | 0.829 | -0.008 [-0.045, 0.028] | 0.821 (621) | 0.829 (627) |
| group finances (6) | single vs split_fixed | 108 | 648 | 0.895 | 0.923 | -0.028 [-0.066, 0.012] | 0.895 (580) | 0.923 (598) |
| group texts (2) | single vs split_fixed | 108 | 216 | 0.593 | 0.699 | -0.106 [-0.181, -0.037] | 0.593 (128) | 0.699 (151) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs split | 108 | 2808 | 0.065 | 0.113 | -0.048 [-0.059, -0.037] | 0.065 | 0.113 |
| group identity (5) | single vs split | 108 | 540 | 0.009 | 0.040 | -0.031 [-0.042, -0.020] | 0.009 | 0.040 |
| group addresses (6) | single vs split | 108 | 648 | 0.041 | 0.075 | -0.033 [-0.055, -0.012] | 0.041 | 0.075 |
| group people (7) | single vs split | 108 | 756 | 0.081 | 0.146 | -0.065 [-0.086, -0.044] | 0.081 | 0.146 |
| group finances (6) | single vs split | 108 | 648 | 0.046 | 0.108 | -0.062 [-0.092, -0.032] | 0.046 | 0.108 |
| group texts (2) | single vs split | 108 | 216 | 0.272 | 0.310 | -0.039 [-0.084, 0.006] | 0.272 | 0.310 |
| agent identity (5) | split vs split_fixed | 108 | 540 | 0.040 | 0.007 | 0.032 [0.022, 0.044] | 0.040 | 0.007 |
| agent addresses (6) | split vs split_fixed | 108 | 648 | 0.075 | 0.045 | 0.030 [0.016, 0.044] | 0.075 | 0.045 |
| agent people (7) | split vs split_fixed | 108 | 756 | 0.146 | 0.072 | 0.075 [0.059, 0.091] | 0.146 | 0.072 |
| agent finances (6) | split vs split_fixed | 108 | 648 | 0.108 | 0.030 | 0.077 [0.055, 0.102] | 0.108 | 0.030 |
| agent texts (2) | split vs split_fixed | 108 | 216 | 0.310 | 0.164 | 0.146 [0.107, 0.189] | 0.310 | 0.164 |
| **26 short fields** | single vs split_fixed | 108 | 2808 | 0.065 | 0.051 | 0.014 [0.005, 0.024] | 0.065 | 0.051 |
| group identity (5) | single vs split_fixed | 108 | 540 | 0.009 | 0.007 | 0.002 [-0.004, 0.008] | 0.009 | 0.007 |
| group addresses (6) | single vs split_fixed | 108 | 648 | 0.041 | 0.045 | -0.004 [-0.022, 0.015] | 0.041 | 0.045 |
| group people (7) | single vs split_fixed | 108 | 756 | 0.081 | 0.072 | 0.010 [-0.009, 0.030] | 0.081 | 0.072 |
| group finances (6) | single vs split_fixed | 108 | 648 | 0.046 | 0.030 | 0.016 [-0.003, 0.033] | 0.046 | 0.030 |
| group texts (2) | single vs split_fixed | 108 | 216 | 0.272 | 0.164 | 0.108 [0.056, 0.160] | 0.272 | 0.164 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs split | 0.254 (713/2808) | 0.293 (713/2432) | 0.243 (681/2808) | 0.318 (681/2141) |
| group identity (5) | single vs split | 0.257 (139/540) | 0.265 (139/525) | 0.257 (139/540) | 0.288 (139/483) |
| group addresses (6) | single vs split | 0.185 (120/648) | 0.208 (120/578) | 0.187 (121/648) | 0.229 (121/528) |
| group people (7) | single vs split | 0.377 (285/756) | 0.459 (285/621) | 0.349 (264/756) | 0.514 (264/514) |
| group finances (6) | single vs split | 0.094 (61/648) | 0.105 (61/580) | 0.074 (48/648) | 0.096 (48/499) |
| group texts (2) | single vs split | 0.500 (108/216) | 0.844 (108/128) | 0.505 (109/216) | 0.932 (109/117) |
| agent identity (5) | split vs split_fixed | 0.257 (139/540) | 0.288 (139/483) | 0.276 (149/540) | 0.281 (149/531) |
| agent addresses (6) | split vs split_fixed | 0.187 (121/648) | 0.229 (121/528) | 0.204 (132/648) | 0.231 (132/572) |
| agent people (7) | split vs split_fixed | 0.349 (264/756) | 0.514 (264/514) | 0.407 (308/756) | 0.491 (308/627) |
| agent finances (6) | split vs split_fixed | 0.074 (48/648) | 0.096 (48/499) | 0.097 (63/648) | 0.105 (63/598) |
| agent texts (2) | split vs split_fixed | 0.505 (109/216) | 0.932 (109/117) | 0.583 (126/216) | 0.834 (126/151) |
| 26 short fields | single vs split_fixed | 0.254 (713/2808) | 0.293 (713/2432) | 0.277 (778/2808) | 0.314 (778/2479) |
| group identity (5) | single vs split_fixed | 0.257 (139/540) | 0.265 (139/525) | 0.276 (149/540) | 0.281 (149/531) |
| group addresses (6) | single vs split_fixed | 0.185 (120/648) | 0.208 (120/578) | 0.204 (132/648) | 0.231 (132/572) |
| group people (7) | single vs split_fixed | 0.377 (285/756) | 0.459 (285/621) | 0.407 (308/756) | 0.491 (308/627) |
| group finances (6) | single vs split_fixed | 0.094 (61/648) | 0.105 (61/580) | 0.097 (63/648) | 0.105 (63/598) |
| group texts (2) | single vs split_fixed | 0.500 (108/216) | 0.844 (108/128) | 0.583 (126/216) | 0.834 (126/151) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs split) | single | 2808 | 2432 | 87 | 117 | 172 |
| 26 short fields (single vs split) | split | 2808 | 2141 | 151 | 213 | 303 |
| 26 short fields (single vs split_fixed) | single | 2808 | 2432 | 87 | 117 | 172 |
| 26 short fields (single vs split_fixed) | split_fixed | 2808 | 2479 | 96 | 102 | 131 |

## Benchmark 4, test, gemma4-31b-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.921 | 0.952 | -0.031 [-0.044, -0.018] | 0.921 (2586) | 0.952 (2673) |
| group identity (5) | single vs A | 108 | 540 | 0.985 | 0.991 | -0.006 [-0.019, 0.007] | 0.985 (532) | 0.991 (535) |
| group addresses (6) | single vs A | 108 | 648 | 0.949 | 0.965 | -0.015 [-0.043, 0.011] | 0.949 (615) | 0.965 (625) |
| group people (7) | single vs A | 108 | 756 | 0.896 | 0.929 | -0.033 [-0.060, -0.007] | 0.896 (677) | 0.929 (702) |
| group finances (6) | single vs A | 108 | 648 | 0.938 | 0.969 | -0.031 [-0.062, -0.002] | 0.938 (608) | 0.969 (628) |
| group texts (2) | single vs A | 108 | 216 | 0.713 | 0.847 | -0.134 [-0.194, -0.074] | 0.713 (154) | 0.847 (183) |
| **26 short fields** | single vs B | 108 | 2808 | 0.921 | 0.947 | -0.026 [-0.041, -0.011] | 0.921 (2586) | 0.947 (2659) |
| group identity (5) | single vs B | 108 | 540 | 0.985 | 0.994 | -0.009 [-0.022, 0.002] | 0.985 (532) | 0.994 (537) |
| group addresses (6) | single vs B | 108 | 648 | 0.949 | 0.957 | -0.008 [-0.037, 0.022] | 0.949 (615) | 0.957 (620) |
| group people (7) | single vs B | 108 | 756 | 0.896 | 0.926 | -0.030 [-0.061, 0.000] | 0.896 (677) | 0.926 (700) |
| group finances (6) | single vs B | 108 | 648 | 0.938 | 0.960 | -0.022 [-0.054, 0.011] | 0.938 (608) | 0.960 (622) |
| group texts (2) | single vs B | 108 | 216 | 0.713 | 0.833 | -0.120 [-0.181, -0.060] | 0.713 (154) | 0.833 (180) |
| people (7), A vs B | A vs B | 108 | 756 | 0.929 | 0.926 | 0.003 [-0.022, 0.028] | 0.929 (702) | 0.926 (700) |
| fields of the agent examiner of B (3) | A vs B | 108 | 324 | 0.948 | 0.941 | 0.006 [-0.022, 0.034] | 0.948 (307) | 0.941 (305) |
| fields of the agent trustees of B (2) | A vs B | 108 | 216 | 0.926 | 0.907 | 0.019 [-0.032, 0.069] | 0.926 (200) | 0.907 (196) |
| fields of the agent others of B (2) | A vs B | 108 | 216 | 0.903 | 0.921 | -0.019 [-0.065, 0.028] | 0.903 (195) | 0.921 (199) |
| control, the 19 other short fields | A vs B | 108 | 2052 | 0.961 | 0.955 | 0.006 [-0.000, 0.013] | 0.961 (1971) | 0.955 (1959) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.036 | 0.021 | 0.015 [0.009, 0.022] | 0.036 | 0.021 |
| group identity (5) | single vs A | 108 | 540 | 0.007 | 0.004 | 0.003 [-0.003, 0.009] | 0.007 | 0.004 |
| group addresses (6) | single vs A | 108 | 648 | 0.018 | 0.014 | 0.004 [-0.007, 0.015] | 0.018 | 0.014 |
| group people (7) | single vs A | 108 | 756 | 0.045 | 0.029 | 0.017 [0.003, 0.029] | 0.045 | 0.029 |
| group finances (6) | single vs A | 108 | 648 | 0.023 | 0.012 | 0.011 [-0.001, 0.025] | 0.023 | 0.012 |
| group texts (2) | single vs A | 108 | 216 | 0.166 | 0.077 | 0.089 [0.053, 0.127] | 0.166 | 0.077 |
| **26 short fields** | single vs B | 108 | 2808 | 0.036 | 0.023 | 0.013 [0.007, 0.020] | 0.036 | 0.023 |
| group identity (5) | single vs B | 108 | 540 | 0.007 | 0.003 | 0.004 [-0.001, 0.010] | 0.007 | 0.003 |
| group addresses (6) | single vs B | 108 | 648 | 0.018 | 0.016 | 0.002 [-0.009, 0.014] | 0.018 | 0.016 |
| group people (7) | single vs B | 108 | 756 | 0.045 | 0.033 | 0.012 [-0.003, 0.028] | 0.045 | 0.033 |
| group finances (6) | single vs B | 108 | 648 | 0.023 | 0.015 | 0.009 [-0.005, 0.024] | 0.023 | 0.015 |
| group texts (2) | single vs B | 108 | 216 | 0.166 | 0.080 | 0.086 [0.050, 0.122] | 0.166 | 0.080 |
| people (7), A vs B | A vs B | 108 | 756 | 0.029 | 0.033 | -0.004 [-0.016, 0.007] | 0.029 | 0.033 |
| fields of the agent examiner of B (3) | A vs B | 108 | 324 | 0.019 | 0.023 | -0.004 [-0.016, 0.008] | 0.019 | 0.023 |
| fields of the agent trustees of B (2) | A vs B | 108 | 216 | 0.028 | 0.043 | -0.015 [-0.040, 0.008] | 0.028 | 0.043 |
| fields of the agent others of B (2) | A vs B | 108 | 216 | 0.045 | 0.038 | 0.007 [-0.016, 0.030] | 0.045 | 0.038 |
| control, the 19 other short fields | A vs B | 108 | 2052 | 0.018 | 0.019 | -0.001 [-0.004, 0.002] | 0.018 | 0.019 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs A | 0.250 (702/2808) | 0.271 (702/2586) | 0.326 (916/2808) | 0.343 (916/2673) |
| group identity (5) | single vs A | 0.263 (142/540) | 0.267 (142/532) | 0.298 (161/540) | 0.301 (161/535) |
| group addresses (6) | single vs A | 0.184 (119/648) | 0.193 (119/615) | 0.245 (159/648) | 0.254 (159/625) |
| group people (7) | single vs A | 0.369 (279/756) | 0.412 (279/677) | 0.402 (304/756) | 0.433 (304/702) |
| group finances (6) | single vs A | 0.077 (50/648) | 0.082 (50/608) | 0.261 (169/648) | 0.269 (169/628) |
| group texts (2) | single vs A | 0.519 (112/216) | 0.727 (112/154) | 0.569 (123/216) | 0.672 (123/183) |
| 26 short fields | single vs B | 0.250 (702/2808) | 0.271 (702/2586) | 0.327 (919/2808) | 0.346 (919/2659) |
| group identity (5) | single vs B | 0.263 (142/540) | 0.267 (142/532) | 0.298 (161/540) | 0.300 (161/537) |
| group addresses (6) | single vs B | 0.184 (119/648) | 0.193 (119/615) | 0.242 (157/648) | 0.253 (157/620) |
| group people (7) | single vs B | 0.369 (279/756) | 0.412 (279/677) | 0.409 (309/756) | 0.441 (309/700) |
| group finances (6) | single vs B | 0.077 (50/648) | 0.082 (50/608) | 0.261 (169/648) | 0.272 (169/622) |
| group texts (2) | single vs B | 0.519 (112/216) | 0.727 (112/154) | 0.569 (123/216) | 0.683 (123/180) |
| people (7), A vs B | A vs B | 0.402 (304/756) | 0.433 (304/702) | 0.409 (309/756) | 0.441 (309/700) |
| fields of the agent examiner of B (3) | A vs B | 0.370 (120/324) | 0.391 (120/307) | 0.395 (128/324) | 0.420 (128/305) |
| fields of the agent trustees of B (2) | A vs B | 0.167 (36/216) | 0.180 (36/200) | 0.139 (30/216) | 0.153 (30/196) |
| fields of the agent others of B (2) | A vs B | 0.685 (148/216) | 0.759 (148/195) | 0.699 (151/216) | 0.759 (151/199) |
| control, the 19 other short fields | A vs B | 0.298 (612/2052) | 0.311 (612/1971) | 0.297 (610/2052) | 0.311 (610/1959) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs A) | single | 2808 | 2586 | 58 | 78 | 86 |
| 26 short fields (single vs A) | A | 2808 | 2673 | 34 | 47 | 54 |
| 26 short fields (single vs B) | single | 2808 | 2586 | 58 | 78 | 86 |
| 26 short fields (single vs B) | B | 2808 | 2659 | 36 | 64 | 49 |

## Benchmark 4, test, haiku-5.5-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.859 | 0.882 | -0.023 [-0.040, -0.007] | 0.859 (2411) | 0.882 (2476) |
| group identity (5) | single vs A | 108 | 540 | 0.974 | 0.972 | 0.002 [-0.015, 0.019] | 0.974 (526) | 0.972 (525) |
| group addresses (6) | single vs A | 108 | 648 | 0.883 | 0.903 | -0.020 [-0.054, 0.017] | 0.883 (572) | 0.903 (585) |
| group people (7) | single vs A | 108 | 756 | 0.807 | 0.839 | -0.032 [-0.067, 0.003] | 0.807 (610) | 0.839 (634) |
| group finances (6) | single vs A | 108 | 648 | 0.890 | 0.935 | -0.045 [-0.091, -0.002] | 0.890 (577) | 0.935 (606) |
| group texts (2) | single vs A | 108 | 216 | 0.583 | 0.583 | 0.000 [-0.060, 0.065] | 0.583 (126) | 0.583 (126) |
| **26 short fields** | single vs B | 108 | 2808 | 0.859 | 0.875 | -0.016 [-0.032, -0.001] | 0.859 (2411) | 0.875 (2457) |
| group identity (5) | single vs B | 108 | 540 | 0.974 | 0.974 | 0.000 [-0.015, 0.017] | 0.974 (526) | 0.974 (526) |
| group addresses (6) | single vs B | 108 | 648 | 0.883 | 0.904 | -0.022 [-0.056, 0.015] | 0.883 (572) | 0.904 (586) |
| group people (7) | single vs B | 108 | 756 | 0.807 | 0.808 | -0.001 [-0.036, 0.034] | 0.807 (610) | 0.808 (611) |
| group finances (6) | single vs B | 108 | 648 | 0.890 | 0.934 | -0.043 [-0.086, -0.002] | 0.890 (577) | 0.934 (605) |
| group texts (2) | single vs B | 108 | 216 | 0.583 | 0.597 | -0.014 [-0.074, 0.046] | 0.583 (126) | 0.597 (129) |
| people (7), A vs B | A vs B | 108 | 756 | 0.839 | 0.808 | 0.030 [-0.008, 0.067] | 0.839 (634) | 0.808 (611) |
| fields of the agent examiner of B (3) | A vs B | 108 | 324 | 0.901 | 0.855 | 0.046 [-0.006, 0.099] | 0.901 (292) | 0.855 (277) |
| fields of the agent trustees of B (2) | A vs B | 108 | 216 | 0.759 | 0.750 | 0.009 [-0.060, 0.083] | 0.759 (164) | 0.750 (162) |
| fields of the agent others of B (2) | A vs B | 108 | 216 | 0.824 | 0.796 | 0.028 [-0.037, 0.088] | 0.824 (178) | 0.796 (172) |
| control, the 19 other short fields | A vs B | 108 | 2052 | 0.898 | 0.900 | -0.002 [-0.012, 0.008] | 0.898 (1842) | 0.900 (1846) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.065 | 0.057 | 0.008 [0.001, 0.016] | 0.065 | 0.057 |
| group identity (5) | single vs A | 108 | 540 | 0.011 | 0.011 | -0.000 [-0.007, 0.007] | 0.011 | 0.011 |
| group addresses (6) | single vs A | 108 | 648 | 0.041 | 0.039 | 0.002 [-0.015, 0.018] | 0.041 | 0.039 |
| group people (7) | single vs A | 108 | 756 | 0.081 | 0.069 | 0.012 [-0.002, 0.027] | 0.081 | 0.069 |
| group finances (6) | single vs A | 108 | 648 | 0.047 | 0.024 | 0.023 [0.003, 0.044] | 0.047 | 0.024 |
| group texts (2) | single vs A | 108 | 216 | 0.275 | 0.282 | -0.007 [-0.055, 0.040] | 0.275 | 0.282 |
| **26 short fields** | single vs B | 108 | 2808 | 0.065 | 0.060 | 0.005 [-0.002, 0.013] | 0.065 | 0.060 |
| group identity (5) | single vs B | 108 | 540 | 0.011 | 0.011 | 0.000 [-0.007, 0.007] | 0.011 | 0.011 |
| group addresses (6) | single vs B | 108 | 648 | 0.041 | 0.037 | 0.004 [-0.011, 0.019] | 0.041 | 0.037 |
| group people (7) | single vs B | 108 | 756 | 0.081 | 0.088 | -0.006 [-0.023, 0.010] | 0.081 | 0.088 |
| group finances (6) | single vs B | 108 | 648 | 0.047 | 0.025 | 0.022 [0.003, 0.044] | 0.047 | 0.025 |
| group texts (2) | single vs B | 108 | 216 | 0.275 | 0.264 | 0.011 [-0.035, 0.058] | 0.275 | 0.264 |
| people (7), A vs B | A vs B | 108 | 756 | 0.069 | 0.088 | -0.019 [-0.035, -0.003] | 0.069 | 0.088 |
| fields of the agent examiner of B (3) | A vs B | 108 | 324 | 0.034 | 0.056 | -0.022 [-0.042, -0.003] | 0.034 | 0.056 |
| fields of the agent trustees of B (2) | A vs B | 108 | 216 | 0.109 | 0.106 | 0.004 [-0.028, 0.034] | 0.109 | 0.106 |
| fields of the agent others of B (2) | A vs B | 108 | 216 | 0.082 | 0.118 | -0.036 [-0.070, -0.003] | 0.082 | 0.118 |
| control, the 19 other short fields | A vs B | 108 | 2052 | 0.053 | 0.050 | 0.003 [-0.001, 0.006] | 0.053 | 0.050 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs A | 0.250 (701/2808) | 0.291 (701/2411) | 0.313 (879/2808) | 0.355 (879/2476) |
| group identity (5) | single vs A | 0.257 (139/540) | 0.264 (139/526) | 0.291 (157/540) | 0.299 (157/525) |
| group addresses (6) | single vs A | 0.185 (120/648) | 0.210 (120/572) | 0.258 (167/648) | 0.285 (167/585) |
| group people (7) | single vs A | 0.368 (278/756) | 0.456 (278/610) | 0.392 (296/756) | 0.467 (296/634) |
| group finances (6) | single vs A | 0.088 (57/648) | 0.099 (57/577) | 0.225 (146/648) | 0.241 (146/606) |
| group texts (2) | single vs A | 0.495 (107/216) | 0.849 (107/126) | 0.523 (113/216) | 0.897 (113/126) |
| 26 short fields | single vs B | 0.250 (701/2808) | 0.291 (701/2411) | 0.297 (833/2808) | 0.339 (833/2457) |
| group identity (5) | single vs B | 0.257 (139/540) | 0.264 (139/526) | 0.291 (157/540) | 0.298 (157/526) |
| group addresses (6) | single vs B | 0.185 (120/648) | 0.210 (120/572) | 0.258 (167/648) | 0.285 (167/586) |
| group people (7) | single vs B | 0.368 (278/756) | 0.456 (278/610) | 0.336 (254/756) | 0.416 (254/611) |
| group finances (6) | single vs B | 0.088 (57/648) | 0.099 (57/577) | 0.219 (142/648) | 0.235 (142/605) |
| group texts (2) | single vs B | 0.495 (107/216) | 0.849 (107/126) | 0.523 (113/216) | 0.876 (113/129) |
| people (7), A vs B | A vs B | 0.392 (296/756) | 0.467 (296/634) | 0.336 (254/756) | 0.416 (254/611) |
| fields of the agent examiner of B (3) | A vs B | 0.336 (109/324) | 0.373 (109/292) | 0.272 (88/324) | 0.318 (88/277) |
| fields of the agent trustees of B (2) | A vs B | 0.139 (30/216) | 0.183 (30/164) | 0.111 (24/216) | 0.148 (24/162) |
| fields of the agent others of B (2) | A vs B | 0.727 (157/216) | 0.882 (157/178) | 0.657 (142/216) | 0.826 (142/172) |
| control, the 19 other short fields | A vs B | 0.284 (583/2052) | 0.317 (583/1842) | 0.282 (579/2052) | 0.314 (579/1846) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs A) | single | 2808 | 2411 | 111 | 114 | 172 |
| 26 short fields (single vs A) | A | 2808 | 2476 | 82 | 89 | 161 |
| 26 short fields (single vs B) | single | 2808 | 2411 | 111 | 114 | 172 |
| 26 short fields (single vs B) | B | 2808 | 2457 | 92 | 89 | 170 |

## Benchmark 4, validation replica, gemma4-31b-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.921 | 0.941 | -0.019 [-0.032, -0.006] | 0.921 (2587) | 0.941 (2641) |
| group identity (5) | single vs A | 108 | 540 | 0.994 | 0.989 | 0.006 [-0.002, 0.015] | 0.994 (537) | 0.989 (534) |
| group addresses (6) | single vs A | 108 | 648 | 0.932 | 0.958 | -0.026 [-0.052, 0.000] | 0.932 (604) | 0.958 (621) |
| group people (7) | single vs A | 108 | 756 | 0.868 | 0.888 | -0.020 [-0.046, 0.007] | 0.868 (656) | 0.888 (671) |
| group finances (6) | single vs A | 108 | 648 | 0.957 | 0.977 | -0.020 [-0.045, 0.005] | 0.957 (620) | 0.977 (633) |
| group texts (2) | single vs A | 108 | 216 | 0.787 | 0.843 | -0.056 [-0.116, 0.005] | 0.787 (170) | 0.843 (182) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.033 | 0.025 | 0.008 [0.003, 0.014] | 0.033 | 0.025 |
| group identity (5) | single vs A | 108 | 540 | 0.001 | 0.004 | -0.003 [-0.007, -0.000] | 0.001 | 0.004 |
| group addresses (6) | single vs A | 108 | 648 | 0.029 | 0.015 | 0.014 [0.003, 0.025] | 0.029 | 0.015 |
| group people (7) | single vs A | 108 | 756 | 0.055 | 0.048 | 0.007 [-0.005, 0.020] | 0.055 | 0.048 |
| group finances (6) | single vs A | 108 | 648 | 0.017 | 0.009 | 0.008 [-0.003, 0.019] | 0.017 | 0.009 |
| group texts (2) | single vs A | 108 | 216 | 0.102 | 0.077 | 0.026 [0.001, 0.052] | 0.102 | 0.077 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs A | 0.238 (669/2808) | 0.259 (669/2587) | 0.302 (847/2808) | 0.321 (847/2641) |
| group identity (5) | single vs A | 0.265 (143/540) | 0.266 (143/537) | 0.293 (158/540) | 0.296 (158/534) |
| group addresses (6) | single vs A | 0.168 (109/648) | 0.180 (109/604) | 0.245 (159/648) | 0.256 (159/621) |
| group people (7) | single vs A | 0.348 (263/756) | 0.401 (263/656) | 0.394 (298/756) | 0.444 (298/671) |
| group finances (6) | single vs A | 0.063 (41/648) | 0.066 (41/620) | 0.154 (100/648) | 0.158 (100/633) |
| group texts (2) | single vs A | 0.523 (113/216) | 0.665 (113/170) | 0.611 (132/216) | 0.725 (132/182) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs A) | single | 2808 | 2587 | 60 | 84 | 77 |
| 26 short fields (single vs A) | A | 2808 | 2641 | 39 | 77 | 51 |

## Benchmark 4, validation replica, haiku-5.5-cloud

### Share of invariant pairs

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.865 | 0.876 | -0.011 [-0.028, 0.007] | 0.865 (2429) | 0.876 (2459) |
| group identity (5) | single vs A | 108 | 540 | 0.976 | 0.981 | -0.006 [-0.022, 0.011] | 0.976 (527) | 0.981 (530) |
| group addresses (6) | single vs A | 108 | 648 | 0.900 | 0.884 | 0.015 [-0.023, 0.057] | 0.900 (583) | 0.884 (573) |
| group people (7) | single vs A | 108 | 756 | 0.795 | 0.807 | -0.012 [-0.048, 0.025] | 0.795 (601) | 0.807 (610) |
| group finances (6) | single vs A | 108 | 648 | 0.923 | 0.927 | -0.005 [-0.048, 0.039] | 0.923 (598) | 0.927 (601) |
| group texts (2) | single vs A | 108 | 216 | 0.556 | 0.671 | -0.116 [-0.190, -0.046] | 0.556 (120) | 0.671 (145) |

### Disagreement probability D

| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | Pooled first | Pooled second |
|---|---|---|---|---|---|---|---|---|
| **26 short fields** | single vs A | 108 | 2808 | 0.064 | 0.054 | 0.010 [0.002, 0.018] | 0.064 | 0.054 |
| group identity (5) | single vs A | 108 | 540 | 0.009 | 0.005 | 0.004 [-0.002, 0.010] | 0.009 | 0.005 |
| group addresses (6) | single vs A | 108 | 648 | 0.038 | 0.045 | -0.007 [-0.025, 0.009] | 0.038 | 0.045 |
| group people (7) | single vs A | 108 | 756 | 0.090 | 0.080 | 0.010 [-0.008, 0.028] | 0.090 | 0.080 |
| group finances (6) | single vs A | 108 | 648 | 0.036 | 0.027 | 0.009 [-0.010, 0.029] | 0.036 | 0.027 |
| group texts (2) | single vs A | 108 | 216 | 0.270 | 0.190 | 0.081 [0.037, 0.126] | 0.270 | 0.190 |

### Invariant pairs whose answer is empty

Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.

| Comparison | Configurations | First: / all pairs | First: / invariant pairs | Second: / all pairs | Second: / invariant pairs |
|---|---|---|---|---|---|
| 26 short fields | single vs A | 0.236 (662/2808) | 0.273 (662/2429) | 0.293 (822/2808) | 0.334 (822/2459) |
| group identity (5) | single vs A | 0.265 (143/540) | 0.271 (143/527) | 0.291 (157/540) | 0.296 (157/530) |
| group addresses (6) | single vs A | 0.168 (109/648) | 0.187 (109/583) | 0.239 (155/648) | 0.271 (155/573) |
| group people (7) | single vs A | 0.353 (267/756) | 0.444 (267/601) | 0.398 (301/756) | 0.493 (301/610) |
| group finances (6) | single vs A | 0.068 (44/648) | 0.074 (44/598) | 0.137 (89/648) | 0.148 (89/601) |
| group texts (2) | single vs A | 0.458 (99/216) | 0.825 (99/120) | 0.556 (120/216) | 0.828 (120/145) |

### Pairs by class of D, main rows (descriptive classes)

| Comparison | Configuration | Pairs | D 0 | D (0, 0.2] | D (0.2, 0.5] | D (0.5, 1] |
|---|---|---|---|---|---|---|
| 26 short fields (single vs A) | single | 2808 | 2429 | 104 | 92 | 183 |
| 26 short fields (single vs A) | A | 2808 | 2459 | 116 | 107 | 126 |

# Question 3: stability and correspondence with the annotations (benchmark 4)

Classes and criteria of annotation-agreement/ (strict main, lenient sensitivity). Shares over the pairs of the class, except the last row of each table, whose denominator is the answers of the variable pairs. Invariant pairs take the category of their answer; variable pairs are classified by their best repetition and, apart, by their number of full answers (full: every annotated item matched, with or without additional items). Additional items are not errors: the annotations do not mark every value. Unlabelled pairs: no judgment of correctness. Pooled: share (count/denominator).

## gemma4-31b-cloud, test (benchmark 4)

### single against A

#### Labelled pairs, all (1707), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.022 | 0.078 | -0.056 [-0.077, -0.038] | 0.013 (22/1707) | 0.062 (105/1707) |
| Invariant, full | 106 | 0.733 | 0.682 | 0.051 [0.026, 0.077] | 0.745 (1271/1707) | 0.695 (1186/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.004 | -0.002 [-0.007, 0.003] | 0.002 (4/1707) | 0.004 (6/1707) |
| Invariant, partial | 106 | 0.025 | 0.028 | -0.002 [-0.008, 0.003] | 0.028 (47/1707) | 0.029 (49/1707) |
| Invariant, partial with additional items | 106 | 0.017 | 0.019 | -0.003 [-0.008, 0.002] | 0.015 (25/1707) | 0.018 (31/1707) |
| Invariant, non-empty without match | 106 | 0.127 | 0.140 | -0.013 [-0.032, 0.007] | 0.127 (217/1707) | 0.144 (245/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.046 | 0.029 | 0.017 [0.003, 0.033] | 0.040 (69/1707) | 0.028 (47/1707) |
| Variable, best repetition partial | 106 | 0.011 | 0.007 | 0.004 [-0.001, 0.009] | 0.014 (24/1707) | 0.009 (16/1707) |
| Variable, no repetition matches | 106 | 0.017 | 0.012 | 0.004 [-0.006, 0.015] | 0.016 (28/1707) | 0.013 (22/1707) |
| Variable, every answer full | 106 | 0.011 | 0.005 | 0.007 [-0.001, 0.015] | 0.008 (13/1707) | 0.005 (8/1707) |
| Variable, some answers full | 106 | 0.035 | 0.024 | 0.011 [-0.000, 0.023] | 0.033 (56/1707) | 0.023 (39/1707) |
| Variable, no answer full | 106 | 0.028 | 0.020 | 0.008 [-0.004, 0.020] | 0.030 (52/1707) | 0.022 (38/1707) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.004 | 0.000 [-0.006, 0.006] | 0.004 (7/1707) | 0.005 (8/1707) |
| Full answers / answers of variable pairs | 37 | 0.363 | 0.322 | 0.042 [-0.099, 0.178] | 0.354 (428/1210) | 0.329 (280/850) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 52 | 10 | 8 | 4 | 4 | 2 | 1 | 5 | 5 | 17 | 13 | 121 |
| A | 38 | 6 | 5 | 3 | 2 | 6 | 2 | 2 | 6 | 7 | 8 | 85 |

#### Labelled pairs, all (1707), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.022 | 0.078 | -0.056 [-0.077, -0.038] | 0.013 (22/1707) | 0.062 (105/1707) |
| Invariant, full | 106 | 0.819 | 0.768 | 0.051 [0.026, 0.078] | 0.832 (1420/1707) | 0.781 (1334/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.002 [-0.007, 0.003] | 0.003 (5/1707) | 0.004 (7/1707) |
| Invariant, partial | 106 | 0.027 | 0.031 | -0.004 [-0.010, 0.001] | 0.029 (49/1707) | 0.032 (54/1707) |
| Invariant, partial with additional items | 106 | 0.014 | 0.015 | -0.001 [-0.005, 0.003] | 0.013 (22/1707) | 0.015 (25/1707) |
| Invariant, non-empty without match | 106 | 0.042 | 0.056 | -0.013 [-0.027, 0.000] | 0.040 (68/1707) | 0.057 (97/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.054 | 0.034 | 0.020 [0.005, 0.036] | 0.049 (83/1707) | 0.033 (57/1707) |
| Variable, best repetition partial | 106 | 0.009 | 0.007 | 0.002 [-0.003, 0.007] | 0.012 (20/1707) | 0.009 (15/1707) |
| Variable, no repetition matches | 106 | 0.010 | 0.007 | 0.003 [-0.004, 0.011] | 0.011 (18/1707) | 0.008 (13/1707) |
| Variable, every answer full | 106 | 0.035 | 0.022 | 0.013 [0.002, 0.025] | 0.029 (49/1707) | 0.022 (37/1707) |
| Variable, some answers full | 106 | 0.019 | 0.012 | 0.007 [-0.003, 0.017] | 0.020 (34/1707) | 0.012 (20/1707) |
| Variable, no answer full | 106 | 0.019 | 0.014 | 0.005 [-0.003, 0.014] | 0.022 (38/1707) | 0.016 (28/1707) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.005 | -0.000 [-0.008, 0.006] | 0.005 (8/1707) | 0.005 (9/1707) |
| Full answers / answers of variable pairs | 37 | 0.613 | 0.571 | 0.042 [-0.080, 0.160] | 0.569 (688/1210) | 0.548 (466/850) |

#### Covered pairs (1577), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.021 | 0.043 | -0.022 [-0.035, -0.010] | 0.012 (19/1577) | 0.029 (46/1577) |
| Invariant, full | 106 | 0.750 | 0.733 | 0.017 [-0.005, 0.040] | 0.765 (1207/1577) | 0.746 (1177/1577) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.002 [-0.007, 0.004] | 0.003 (4/1577) | 0.004 (6/1577) |
| Invariant, partial | 106 | 0.020 | 0.019 | 0.001 [-0.002, 0.005] | 0.022 (34/1577) | 0.020 (32/1577) |
| Invariant, partial with additional items | 106 | 0.013 | 0.012 | 0.000 [-0.003, 0.004] | 0.012 (19/1577) | 0.011 (18/1577) |
| Invariant, non-empty without match | 106 | 0.124 | 0.142 | -0.018 [-0.039, 0.003] | 0.123 (194/1577) | 0.141 (223/1577) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1577) | 0.000 (0/1577) |
| Variable, best repetition full | 106 | 0.048 | 0.029 | 0.019 [0.003, 0.036] | 0.042 (66/1577) | 0.029 (46/1577) |
| Variable, best repetition partial | 106 | 0.007 | 0.007 | -0.000 [-0.005, 0.004] | 0.008 (13/1577) | 0.008 (13/1577) |
| Variable, no repetition matches | 106 | 0.014 | 0.010 | 0.004 [-0.006, 0.016] | 0.013 (21/1577) | 0.010 (16/1577) |
| Variable, every answer full | 106 | 0.011 | 0.005 | 0.006 [-0.002, 0.015] | 0.007 (11/1577) | 0.005 (8/1577) |
| Variable, some answers full | 106 | 0.037 | 0.024 | 0.013 [0.000, 0.026] | 0.035 (55/1577) | 0.024 (38/1577) |
| Variable, no answer full | 106 | 0.021 | 0.017 | 0.004 [-0.007, 0.017] | 0.022 (34/1577) | 0.018 (29/1577) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.005 | 0.000 [-0.006, 0.007] | 0.004 (7/1577) | 0.005 (8/1577) |
| Full answers / answers of variable pairs | 31 | 0.438 | 0.333 | 0.105 [-0.040, 0.249] | 0.406 (406/1000) | 0.371 (278/750) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 34 | 10 | 7 | 4 | 4 | 2 | 1 | 5 | 5 | 17 | 11 | 100 |
| A | 29 | 6 | 4 | 3 | 2 | 6 | 2 | 2 | 6 | 7 | 8 | 75 |

#### Covered pairs (1577), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.021 | 0.043 | -0.022 [-0.035, -0.010] | 0.012 (19/1577) | 0.029 (46/1577) |
| Invariant, full | 106 | 0.838 | 0.824 | 0.014 [-0.009, 0.037] | 0.854 (1347/1577) | 0.838 (1321/1577) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.002 [-0.007, 0.004] | 0.003 (5/1577) | 0.004 (7/1577) |
| Invariant, partial | 106 | 0.021 | 0.021 | -0.000 [-0.004, 0.004] | 0.022 (35/1577) | 0.022 (35/1577) |
| Invariant, partial with additional items | 106 | 0.012 | 0.010 | 0.002 [-0.001, 0.005] | 0.011 (18/1577) | 0.010 (15/1577) |
| Invariant, non-empty without match | 106 | 0.036 | 0.051 | -0.015 [-0.029, -0.001] | 0.034 (53/1577) | 0.049 (78/1577) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1577) | 0.000 (0/1577) |
| Variable, best repetition full | 106 | 0.055 | 0.035 | 0.020 [0.004, 0.038] | 0.049 (77/1577) | 0.036 (56/1577) |
| Variable, best repetition partial | 106 | 0.006 | 0.006 | -0.001 [-0.005, 0.004] | 0.007 (11/1577) | 0.008 (12/1577) |
| Variable, no repetition matches | 106 | 0.008 | 0.005 | 0.004 [-0.004, 0.012] | 0.008 (12/1577) | 0.004 (7/1577) |
| Variable, every answer full | 106 | 0.035 | 0.024 | 0.012 [-0.001, 0.025] | 0.029 (45/1577) | 0.023 (37/1577) |
| Variable, some answers full | 106 | 0.020 | 0.012 | 0.008 [-0.003, 0.019] | 0.020 (32/1577) | 0.012 (19/1577) |
| Variable, no answer full | 106 | 0.014 | 0.011 | 0.003 [-0.005, 0.013] | 0.015 (23/1577) | 0.012 (19/1577) |
| Variable, full and empty answers both present | 106 | 0.006 | 0.005 | 0.000 [-0.008, 0.007] | 0.005 (8/1577) | 0.006 (9/1577) |
| Full answers / answers of variable pairs | 31 | 0.714 | 0.631 | 0.083 [-0.037, 0.203] | 0.638 (638/1000) | 0.619 (464/750) |

#### Missed pairs (130), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.030 | 0.349 | -0.318 [-0.418, -0.225] | 0.023 (3/130) | 0.454 (59/130) |
| Invariant, full | 66 | 0.474 | 0.106 | 0.368 [0.263, 0.476] | 0.492 (64/130) | 0.069 (9/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.103 | 0.173 | -0.070 [-0.136, -0.015] | 0.100 (13/130) | 0.131 (17/130) |
| Invariant, partial with additional items | 66 | 0.058 | 0.078 | -0.019 [-0.038, -0.004] | 0.046 (6/130) | 0.100 (13/130) |
| Invariant, non-empty without match | 66 | 0.146 | 0.194 | -0.048 [-0.129, 0.033] | 0.177 (23/130) | 0.169 (22/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.014 | 0.015 | -0.002 [-0.039, 0.027] | 0.023 (3/130) | 0.008 (1/130) |
| Variable, best repetition partial | 66 | 0.088 | 0.038 | 0.051 [0.015, 0.094] | 0.085 (11/130) | 0.023 (3/130) |
| Variable, no repetition matches | 66 | 0.086 | 0.047 | 0.039 [-0.021, 0.109] | 0.054 (7/130) | 0.046 (6/130) |
| Variable, every answer full | 66 | 0.006 | 0.000 | 0.006 [0.000, 0.015] | 0.015 (2/130) | 0.000 (0/130) |
| Variable, some answers full | 66 | 0.008 | 0.015 | -0.008 [-0.045, 0.023] | 0.008 (1/130) | 0.008 (1/130) |
| Variable, no answer full | 66 | 0.175 | 0.085 | 0.090 [0.018, 0.166] | 0.138 (18/130) | 0.069 (9/130) |
| Variable, full and empty answers both present | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 7 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.105 (22/210) | 0.020 (2/100) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 18 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 21 |
| A | 9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |

#### Missed pairs (130), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.030 | 0.349 | -0.318 [-0.418, -0.225] | 0.023 (3/130) | 0.454 (59/130) |
| Invariant, full | 66 | 0.533 | 0.152 | 0.381 [0.263, 0.492] | 0.562 (73/130) | 0.100 (13/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.118 | 0.192 | -0.073 [-0.140, -0.017] | 0.108 (14/130) | 0.146 (19/130) |
| Invariant, partial with additional items | 66 | 0.028 | 0.044 | -0.016 [-0.035, -0.003] | 0.031 (4/130) | 0.077 (10/130) |
| Invariant, non-empty without match | 66 | 0.103 | 0.164 | -0.061 [-0.134, 0.005] | 0.115 (15/130) | 0.146 (19/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.041 | 0.015 | 0.026 [-0.021, 0.074] | 0.046 (6/130) | 0.008 (1/130) |
| Variable, best repetition partial | 66 | 0.076 | 0.038 | 0.038 [0.008, 0.080] | 0.069 (9/130) | 0.023 (3/130) |
| Variable, no repetition matches | 66 | 0.071 | 0.047 | 0.024 [-0.033, 0.085] | 0.046 (6/130) | 0.046 (6/130) |
| Variable, every answer full | 66 | 0.021 | 0.000 | 0.021 [0.003, 0.045] | 0.031 (4/130) | 0.000 (0/130) |
| Variable, some answers full | 66 | 0.020 | 0.015 | 0.005 [-0.040, 0.051] | 0.015 (2/130) | 0.008 (1/130) |
| Variable, no answer full | 66 | 0.147 | 0.085 | 0.062 [-0.003, 0.132] | 0.115 (15/130) | 0.069 (9/130) |
| Variable, full and empty answers both present | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 7 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.238 (50/210) | 0.020 (2/100) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.016 | 0.071 | -0.054 [-0.075, -0.037] | 0.008 (13/1679) | 0.055 (92/1679) |
| Invariant, full | 106 | 0.742 | 0.690 | 0.052 [0.027, 0.079] | 0.755 (1267/1679) | 0.703 (1180/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.002 [-0.007, 0.003] | 0.002 (4/1679) | 0.004 (6/1679) |
| Invariant, partial | 106 | 0.026 | 0.028 | -0.002 [-0.008, 0.003] | 0.028 (47/1679) | 0.029 (49/1679) |
| Invariant, partial with additional items | 106 | 0.017 | 0.020 | -0.003 [-0.008, 0.002] | 0.015 (25/1679) | 0.018 (31/1679) |
| Invariant, non-empty without match | 106 | 0.127 | 0.141 | -0.014 [-0.033, 0.005] | 0.126 (212/1679) | 0.143 (240/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.046 | 0.027 | 0.018 [0.005, 0.034] | 0.040 (67/1679) | 0.026 (43/1679) |
| Variable, best repetition partial | 106 | 0.011 | 0.008 | 0.004 [-0.001, 0.009] | 0.014 (24/1679) | 0.010 (16/1679) |
| Variable, no repetition matches | 106 | 0.013 | 0.012 | 0.000 [-0.009, 0.010] | 0.012 (20/1679) | 0.013 (22/1679) |
| Variable, every answer full | 106 | 0.011 | 0.005 | 0.006 [-0.001, 0.015] | 0.008 (13/1679) | 0.005 (8/1679) |
| Variable, some answers full | 106 | 0.034 | 0.022 | 0.012 [0.001, 0.024] | 0.032 (54/1679) | 0.021 (35/1679) |
| Variable, no answer full | 106 | 0.024 | 0.020 | 0.004 [-0.007, 0.016] | 0.026 (44/1679) | 0.023 (38/1679) |
| Variable, full and empty answers both present | 106 | 0.004 | 0.003 | 0.001 [-0.004, 0.007] | 0.004 (6/1679) | 0.003 (5/1679) |
| Full answers / answers of variable pairs | 34 | 0.392 | 0.297 | 0.094 [-0.047, 0.227] | 0.375 (416/1110) | 0.322 (261/810) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.016 | 0.071 | -0.054 [-0.075, -0.037] | 0.008 (13/1679) | 0.055 (92/1679) |
| Invariant, full | 106 | 0.829 | 0.777 | 0.053 [0.027, 0.080] | 0.843 (1416/1679) | 0.791 (1328/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.002 [-0.007, 0.003] | 0.003 (5/1679) | 0.004 (7/1679) |
| Invariant, partial | 106 | 0.027 | 0.031 | -0.004 [-0.010, 0.001] | 0.029 (49/1679) | 0.032 (54/1679) |
| Invariant, partial with additional items | 106 | 0.014 | 0.015 | -0.001 [-0.005, 0.003] | 0.013 (22/1679) | 0.015 (25/1679) |
| Invariant, non-empty without match | 106 | 0.040 | 0.054 | -0.014 [-0.027, -0.000] | 0.038 (63/1679) | 0.055 (92/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.054 | 0.033 | 0.021 [0.006, 0.038] | 0.048 (81/1679) | 0.032 (53/1679) |
| Variable, best repetition partial | 106 | 0.009 | 0.007 | 0.002 [-0.003, 0.007] | 0.012 (20/1679) | 0.009 (15/1679) |
| Variable, no repetition matches | 106 | 0.006 | 0.007 | -0.001 [-0.007, 0.006] | 0.006 (10/1679) | 0.008 (13/1679) |
| Variable, every answer full | 106 | 0.035 | 0.022 | 0.013 [0.002, 0.025] | 0.029 (49/1679) | 0.022 (37/1679) |
| Variable, some answers full | 106 | 0.019 | 0.011 | 0.008 [-0.002, 0.018] | 0.019 (32/1679) | 0.010 (16/1679) |
| Variable, no answer full | 106 | 0.015 | 0.014 | 0.001 [-0.007, 0.010] | 0.018 (30/1679) | 0.017 (28/1679) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.004 | 0.001 [-0.006, 0.007] | 0.004 (7/1679) | 0.004 (6/1679) |
| Full answers / answers of variable pairs | 34 | 0.669 | 0.568 | 0.101 [-0.014, 0.215] | 0.609 (676/1110) | 0.552 (447/810) |

#### Unlabelled pairs (1101), no judgment of correctness

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.579 | 0.677 | -0.098 [-0.129, -0.067] | 0.618 (680/1101) | 0.737 (811/1101) |
| Invariant, non-empty | 108 | 0.297 | 0.247 | 0.050 [0.019, 0.082] | 0.291 (320/1101) | 0.218 (240/1101) |
| Variable, every answer non-empty | 108 | 0.082 | 0.062 | 0.020 [-0.005, 0.045] | 0.057 (63/1101) | 0.034 (37/1101) |
| Variable, empty and non-empty | 108 | 0.042 | 0.014 | 0.027 [0.010, 0.046] | 0.035 (38/1101) | 0.012 (13/1101) |

### single against B

#### Labelled pairs, all (1707), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.022 | 0.074 | -0.053 [-0.071, -0.037] | 0.013 (22/1707) | 0.061 (104/1707) |
| Invariant, full | 106 | 0.733 | 0.685 | 0.048 [0.023, 0.074] | 0.745 (1271/1707) | 0.694 (1185/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.006 | -0.003 [-0.007, 0.000] | 0.002 (4/1707) | 0.004 (7/1707) |
| Invariant, partial | 106 | 0.025 | 0.027 | -0.002 [-0.008, 0.004] | 0.028 (47/1707) | 0.029 (49/1707) |
| Invariant, partial with additional items | 106 | 0.017 | 0.015 | 0.002 [-0.006, 0.011] | 0.015 (25/1707) | 0.017 (29/1707) |
| Invariant, non-empty without match | 106 | 0.127 | 0.137 | -0.009 [-0.028, 0.009] | 0.127 (217/1707) | 0.141 (240/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.046 | 0.032 | 0.014 [-0.002, 0.032] | 0.040 (69/1707) | 0.029 (50/1707) |
| Variable, best repetition partial | 106 | 0.011 | 0.009 | 0.003 [-0.004, 0.009] | 0.014 (24/1707) | 0.009 (16/1707) |
| Variable, no repetition matches | 106 | 0.017 | 0.016 | 0.001 [-0.011, 0.012] | 0.016 (28/1707) | 0.016 (27/1707) |
| Variable, every answer full | 106 | 0.011 | 0.004 | 0.008 [0.001, 0.016] | 0.008 (13/1707) | 0.004 (7/1707) |
| Variable, some answers full | 106 | 0.035 | 0.028 | 0.007 [-0.008, 0.021] | 0.033 (56/1707) | 0.025 (43/1707) |
| Variable, no answer full | 106 | 0.028 | 0.024 | 0.003 [-0.010, 0.017] | 0.030 (52/1707) | 0.025 (43/1707) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.004 | 0.001 [-0.005, 0.006] | 0.004 (7/1707) | 0.004 (7/1707) |
| Full answers / answers of variable pairs | 35 | 0.401 | 0.364 | 0.037 [-0.118, 0.191] | 0.354 (428/1210) | 0.311 (289/930) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 52 | 10 | 8 | 4 | 4 | 2 | 1 | 5 | 5 | 17 | 13 | 121 |
| B | 43 | 4 | 3 | 6 | 7 | 2 | 4 | 11 | 2 | 4 | 7 | 93 |

#### Labelled pairs, all (1707), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.022 | 0.074 | -0.053 [-0.071, -0.037] | 0.013 (22/1707) | 0.061 (104/1707) |
| Invariant, full | 106 | 0.819 | 0.768 | 0.050 [0.025, 0.078] | 0.832 (1420/1707) | 0.780 (1332/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.006 | -0.003 [-0.008, -0.000] | 0.003 (5/1707) | 0.005 (9/1707) |
| Invariant, partial | 106 | 0.027 | 0.031 | -0.004 [-0.011, 0.003] | 0.029 (49/1707) | 0.032 (54/1707) |
| Invariant, partial with additional items | 106 | 0.014 | 0.011 | 0.004 [-0.004, 0.012] | 0.013 (22/1707) | 0.013 (23/1707) |
| Invariant, non-empty without match | 106 | 0.042 | 0.053 | -0.011 [-0.024, 0.002] | 0.040 (68/1707) | 0.054 (92/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.054 | 0.039 | 0.015 [-0.002, 0.033] | 0.049 (83/1707) | 0.036 (62/1707) |
| Variable, best repetition partial | 106 | 0.009 | 0.008 | 0.001 [-0.005, 0.007] | 0.012 (20/1707) | 0.009 (15/1707) |
| Variable, no repetition matches | 106 | 0.010 | 0.009 | 0.001 [-0.007, 0.009] | 0.011 (18/1707) | 0.009 (16/1707) |
| Variable, every answer full | 106 | 0.035 | 0.022 | 0.013 [0.003, 0.025] | 0.029 (49/1707) | 0.021 (36/1707) |
| Variable, some answers full | 106 | 0.019 | 0.018 | 0.002 [-0.012, 0.015] | 0.020 (34/1707) | 0.015 (26/1707) |
| Variable, no answer full | 106 | 0.019 | 0.017 | 0.002 [-0.008, 0.013] | 0.022 (38/1707) | 0.018 (31/1707) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.006 | -0.001 [-0.008, 0.006] | 0.005 (8/1707) | 0.005 (9/1707) |
| Full answers / answers of variable pairs | 35 | 0.641 | 0.613 | 0.027 [-0.086, 0.144] | 0.569 (688/1210) | 0.509 (473/930) |

#### Covered pairs (1568), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.020 | 0.037 | -0.017 [-0.028, -0.007] | 0.011 (18/1568) | 0.026 (41/1568) |
| Invariant, full | 106 | 0.752 | 0.738 | 0.015 [-0.008, 0.037] | 0.768 (1204/1568) | 0.749 (1175/1568) |
| Invariant, full with additional items | 106 | 0.003 | 0.006 | -0.003 [-0.007, 0.000] | 0.003 (4/1568) | 0.004 (7/1568) |
| Invariant, partial | 106 | 0.019 | 0.019 | 0.000 [-0.003, 0.004] | 0.020 (31/1568) | 0.019 (30/1568) |
| Invariant, partial with additional items | 106 | 0.012 | 0.008 | 0.004 [-0.003, 0.012] | 0.011 (17/1568) | 0.010 (15/1568) |
| Invariant, non-empty without match | 106 | 0.124 | 0.140 | -0.016 [-0.037, 0.005] | 0.124 (194/1568) | 0.141 (221/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.048 | 0.034 | 0.014 [-0.004, 0.033] | 0.042 (66/1568) | 0.032 (50/1568) |
| Variable, best repetition partial | 106 | 0.007 | 0.005 | 0.002 [-0.002, 0.006] | 0.008 (13/1568) | 0.006 (10/1568) |
| Variable, no repetition matches | 106 | 0.015 | 0.013 | 0.002 [-0.009, 0.014] | 0.013 (21/1568) | 0.012 (19/1568) |
| Variable, every answer full | 106 | 0.011 | 0.004 | 0.007 [-0.001, 0.016] | 0.007 (11/1568) | 0.004 (7/1568) |
| Variable, some answers full | 106 | 0.037 | 0.030 | 0.007 [-0.008, 0.022] | 0.035 (55/1568) | 0.027 (43/1568) |
| Variable, no answer full | 106 | 0.021 | 0.018 | 0.003 [-0.009, 0.017] | 0.022 (34/1568) | 0.018 (29/1568) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.004 | 0.001 [-0.005, 0.007] | 0.004 (7/1568) | 0.004 (7/1568) |
| Full answers / answers of variable pairs | 32 | 0.461 | 0.408 | 0.053 [-0.123, 0.217] | 0.406 (406/1000) | 0.366 (289/790) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 34 | 10 | 7 | 4 | 4 | 2 | 1 | 5 | 5 | 17 | 11 | 100 |
| B | 29 | 4 | 3 | 6 | 7 | 2 | 4 | 11 | 2 | 4 | 7 | 79 |

#### Covered pairs (1568), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.020 | 0.037 | -0.017 [-0.028, -0.007] | 0.011 (18/1568) | 0.026 (41/1568) |
| Invariant, full | 106 | 0.840 | 0.827 | 0.014 [-0.009, 0.037] | 0.857 (1344/1568) | 0.841 (1318/1568) |
| Invariant, full with additional items | 106 | 0.003 | 0.007 | -0.004 [-0.008, -0.000] | 0.003 (5/1568) | 0.006 (9/1568) |
| Invariant, partial | 106 | 0.019 | 0.020 | -0.001 [-0.005, 0.003] | 0.020 (32/1568) | 0.021 (33/1568) |
| Invariant, partial with additional items | 106 | 0.011 | 0.006 | 0.005 [-0.001, 0.013] | 0.010 (16/1568) | 0.008 (12/1568) |
| Invariant, non-empty without match | 106 | 0.036 | 0.051 | -0.014 [-0.027, -0.001] | 0.034 (53/1568) | 0.048 (76/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.055 | 0.042 | 0.013 [-0.006, 0.033] | 0.049 (77/1568) | 0.040 (62/1568) |
| Variable, best repetition partial | 106 | 0.006 | 0.005 | 0.001 [-0.003, 0.005] | 0.007 (11/1568) | 0.006 (9/1568) |
| Variable, no repetition matches | 106 | 0.008 | 0.005 | 0.003 [-0.004, 0.012] | 0.008 (12/1568) | 0.005 (8/1568) |
| Variable, every answer full | 106 | 0.035 | 0.024 | 0.012 [0.000, 0.025] | 0.029 (45/1568) | 0.023 (36/1568) |
| Variable, some answers full | 106 | 0.020 | 0.019 | 0.001 [-0.013, 0.014] | 0.020 (32/1568) | 0.017 (26/1568) |
| Variable, no answer full | 106 | 0.014 | 0.010 | 0.005 [-0.004, 0.014] | 0.015 (23/1568) | 0.011 (17/1568) |
| Variable, full and empty answers both present | 106 | 0.006 | 0.006 | -0.001 [-0.009, 0.007] | 0.005 (8/1568) | 0.006 (9/1568) |
| Full answers / answers of variable pairs | 32 | 0.715 | 0.692 | 0.022 [-0.106, 0.145] | 0.638 (638/1000) | 0.599 (473/790) |

#### Missed pairs (139), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 68 | 0.034 | 0.385 | -0.351 [-0.451, -0.257] | 0.029 (4/139) | 0.453 (63/139) |
| Invariant, full | 68 | 0.467 | 0.110 | 0.356 [0.257, 0.459] | 0.482 (67/139) | 0.072 (10/139) |
| Invariant, full with additional items | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Invariant, partial | 68 | 0.122 | 0.148 | -0.026 [-0.096, 0.042] | 0.115 (16/139) | 0.137 (19/139) |
| Invariant, partial with additional items | 68 | 0.071 | 0.081 | -0.010 [-0.040, 0.029] | 0.058 (8/139) | 0.101 (14/139) |
| Invariant, non-empty without match | 68 | 0.141 | 0.145 | -0.004 [-0.091, 0.079] | 0.165 (23/139) | 0.137 (19/139) |
| Invariant, category not constant | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Variable, best repetition full | 68 | 0.013 | 0.000 | 0.013 [0.000, 0.031] | 0.022 (3/139) | 0.000 (0/139) |
| Variable, best repetition partial | 68 | 0.075 | 0.081 | -0.006 [-0.066, 0.047] | 0.079 (11/139) | 0.043 (6/139) |
| Variable, no repetition matches | 68 | 0.076 | 0.050 | 0.026 [-0.030, 0.089] | 0.050 (7/139) | 0.058 (8/139) |
| Variable, every answer full | 68 | 0.006 | 0.000 | 0.006 [0.000, 0.015] | 0.014 (2/139) | 0.000 (0/139) |
| Variable, some answers full | 68 | 0.007 | 0.000 | 0.007 [0.000, 0.022] | 0.007 (1/139) | 0.000 (0/139) |
| Variable, no answer full | 68 | 0.151 | 0.131 | 0.020 [-0.059, 0.104] | 0.129 (18/139) | 0.101 (14/139) |
| Variable, full and empty answers both present | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Full answers / answers of variable pairs | 7 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.105 (22/210) | 0.000 (0/140) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 18 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 21 |
| B | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 |

#### Missed pairs (139), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 68 | 0.034 | 0.385 | -0.351 [-0.451, -0.257] | 0.029 (4/139) | 0.453 (63/139) |
| Invariant, full | 68 | 0.523 | 0.154 | 0.369 [0.258, 0.483] | 0.547 (76/139) | 0.101 (14/139) |
| Invariant, full with additional items | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Invariant, partial | 68 | 0.137 | 0.165 | -0.029 [-0.098, 0.039] | 0.122 (17/139) | 0.151 (21/139) |
| Invariant, partial with additional items | 68 | 0.042 | 0.048 | -0.007 [-0.037, 0.032] | 0.043 (6/139) | 0.079 (11/139) |
| Invariant, non-empty without match | 68 | 0.099 | 0.115 | -0.016 [-0.089, 0.055] | 0.108 (15/139) | 0.115 (16/139) |
| Invariant, category not constant | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Variable, best repetition full | 68 | 0.040 | 0.000 | 0.040 [0.010, 0.083] | 0.043 (6/139) | 0.000 (0/139) |
| Variable, best repetition partial | 68 | 0.063 | 0.081 | -0.018 [-0.077, 0.032] | 0.065 (9/139) | 0.043 (6/139) |
| Variable, no repetition matches | 68 | 0.062 | 0.050 | 0.012 [-0.039, 0.068] | 0.043 (6/139) | 0.058 (8/139) |
| Variable, every answer full | 68 | 0.021 | 0.000 | 0.021 [0.003, 0.046] | 0.029 (4/139) | 0.000 (0/139) |
| Variable, some answers full | 68 | 0.020 | 0.000 | 0.020 [0.000, 0.054] | 0.014 (2/139) | 0.000 (0/139) |
| Variable, no answer full | 68 | 0.125 | 0.131 | -0.007 [-0.080, 0.069] | 0.108 (15/139) | 0.101 (14/139) |
| Variable, full and empty answers both present | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Full answers / answers of variable pairs | 7 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.238 (50/210) | 0.000 (0/140) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.016 | 0.067 | -0.051 [-0.069, -0.035] | 0.008 (13/1679) | 0.053 (89/1679) |
| Invariant, full | 106 | 0.742 | 0.692 | 0.050 [0.024, 0.077] | 0.755 (1267/1679) | 0.702 (1179/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.006 | -0.003 [-0.007, 0.000] | 0.002 (4/1679) | 0.004 (7/1679) |
| Invariant, partial | 106 | 0.026 | 0.028 | -0.002 [-0.008, 0.004] | 0.028 (47/1679) | 0.029 (49/1679) |
| Invariant, partial with additional items | 106 | 0.017 | 0.015 | 0.002 [-0.006, 0.011] | 0.015 (25/1679) | 0.017 (29/1679) |
| Invariant, non-empty without match | 106 | 0.127 | 0.137 | -0.010 [-0.029, 0.009] | 0.126 (212/1679) | 0.141 (236/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.046 | 0.031 | 0.015 [-0.002, 0.032] | 0.040 (67/1679) | 0.028 (47/1679) |
| Variable, best repetition partial | 106 | 0.011 | 0.009 | 0.003 [-0.003, 0.009] | 0.014 (24/1679) | 0.010 (16/1679) |
| Variable, no repetition matches | 106 | 0.013 | 0.016 | -0.003 [-0.015, 0.008] | 0.012 (20/1679) | 0.016 (27/1679) |
| Variable, every answer full | 106 | 0.011 | 0.004 | 0.007 [0.000, 0.016] | 0.008 (13/1679) | 0.004 (7/1679) |
| Variable, some answers full | 106 | 0.034 | 0.027 | 0.007 [-0.007, 0.021] | 0.032 (54/1679) | 0.024 (40/1679) |
| Variable, no answer full | 106 | 0.024 | 0.025 | -0.001 [-0.014, 0.012] | 0.026 (44/1679) | 0.026 (43/1679) |
| Variable, full and empty answers both present | 106 | 0.004 | 0.003 | 0.002 [-0.004, 0.007] | 0.004 (6/1679) | 0.002 (4/1679) |
| Full answers / answers of variable pairs | 33 | 0.422 | 0.345 | 0.077 [-0.084, 0.231] | 0.375 (416/1110) | 0.301 (271/900) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.016 | 0.067 | -0.051 [-0.069, -0.035] | 0.008 (13/1679) | 0.053 (89/1679) |
| Invariant, full | 106 | 0.829 | 0.777 | 0.052 [0.027, 0.080] | 0.843 (1416/1679) | 0.790 (1326/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.006 | -0.003 [-0.008, -0.000] | 0.003 (5/1679) | 0.005 (9/1679) |
| Invariant, partial | 106 | 0.027 | 0.031 | -0.004 [-0.011, 0.003] | 0.029 (49/1679) | 0.032 (54/1679) |
| Invariant, partial with additional items | 106 | 0.014 | 0.011 | 0.004 [-0.004, 0.012] | 0.013 (22/1679) | 0.014 (23/1679) |
| Invariant, non-empty without match | 106 | 0.040 | 0.052 | -0.012 [-0.024, 0.001] | 0.038 (63/1679) | 0.052 (88/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.054 | 0.038 | 0.016 [-0.002, 0.034] | 0.048 (81/1679) | 0.035 (59/1679) |
| Variable, best repetition partial | 106 | 0.009 | 0.008 | 0.001 [-0.005, 0.007] | 0.012 (20/1679) | 0.009 (15/1679) |
| Variable, no repetition matches | 106 | 0.006 | 0.009 | -0.003 [-0.010, 0.005] | 0.006 (10/1679) | 0.010 (16/1679) |
| Variable, every answer full | 106 | 0.035 | 0.022 | 0.013 [0.003, 0.025] | 0.029 (49/1679) | 0.021 (36/1679) |
| Variable, some answers full | 106 | 0.019 | 0.016 | 0.002 [-0.011, 0.015] | 0.019 (32/1679) | 0.014 (23/1679) |
| Variable, no answer full | 106 | 0.015 | 0.017 | -0.002 [-0.011, 0.008] | 0.018 (30/1679) | 0.018 (31/1679) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.004 | 0.001 [-0.007, 0.007] | 0.004 (7/1679) | 0.004 (6/1679) |
| Full answers / answers of variable pairs | 33 | 0.699 | 0.603 | 0.095 [-0.008, 0.198] | 0.609 (676/1110) | 0.506 (455/900) |

#### Unlabelled pairs (1101), no judgment of correctness

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.579 | 0.692 | -0.112 [-0.144, -0.082] | 0.618 (680/1101) | 0.740 (815/1101) |
| Invariant, non-empty | 108 | 0.297 | 0.240 | 0.057 [0.025, 0.091] | 0.291 (320/1101) | 0.209 (230/1101) |
| Variable, every answer non-empty | 108 | 0.082 | 0.052 | 0.030 [0.007, 0.053] | 0.057 (63/1101) | 0.035 (38/1101) |
| Variable, empty and non-empty | 108 | 0.042 | 0.016 | 0.025 [0.007, 0.045] | 0.035 (38/1101) | 0.016 (18/1101) |

### A against B

#### Labelled pairs, all (classes of A and B together) (1707), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.078 | 0.074 | 0.003 [-0.004, 0.012] | 0.062 (105/1707) | 0.061 (104/1707) |
| Invariant, full | 106 | 0.682 | 0.685 | -0.003 [-0.012, 0.007] | 0.695 (1186/1707) | 0.694 (1185/1707) |
| Invariant, full with additional items | 106 | 0.004 | 0.006 | -0.001 [-0.005, 0.001] | 0.004 (6/1707) | 0.004 (7/1707) |
| Invariant, partial | 106 | 0.028 | 0.027 | 0.000 [-0.003, 0.004] | 0.029 (49/1707) | 0.029 (49/1707) |
| Invariant, partial with additional items | 106 | 0.019 | 0.015 | 0.004 [-0.002, 0.013] | 0.018 (31/1707) | 0.017 (29/1707) |
| Invariant, non-empty without match | 106 | 0.140 | 0.137 | 0.004 [-0.003, 0.010] | 0.144 (245/1707) | 0.141 (240/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.029 | 0.032 | -0.003 [-0.015, 0.008] | 0.028 (47/1707) | 0.029 (50/1707) |
| Variable, best repetition partial | 106 | 0.007 | 0.009 | -0.001 [-0.006, 0.004] | 0.009 (16/1707) | 0.009 (16/1707) |
| Variable, no repetition matches | 106 | 0.012 | 0.016 | -0.004 [-0.009, 0.000] | 0.013 (22/1707) | 0.016 (27/1707) |
| Variable, every answer full | 106 | 0.005 | 0.004 | 0.001 [-0.002, 0.004] | 0.005 (8/1707) | 0.004 (7/1707) |
| Variable, some answers full | 106 | 0.024 | 0.028 | -0.004 [-0.016, 0.006] | 0.023 (39/1707) | 0.025 (43/1707) |
| Variable, no answer full | 106 | 0.020 | 0.024 | -0.005 [-0.012, 0.002] | 0.022 (38/1707) | 0.025 (43/1707) |
| Variable, full and empty answers both present | 106 | 0.004 | 0.004 | 0.000 [0.000, 0.001] | 0.005 (8/1707) | 0.004 (7/1707) |
| Full answers / answers of variable pairs | 35 | 0.297 | 0.315 | -0.018 [-0.088, 0.042] | 0.329 (280/850) | 0.311 (289/930) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 38 | 6 | 5 | 3 | 2 | 6 | 2 | 2 | 6 | 7 | 8 | 85 |
| B | 43 | 4 | 3 | 6 | 7 | 2 | 4 | 11 | 2 | 4 | 7 | 93 |

#### Labelled pairs, all (classes of A and B together) (1707), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.078 | 0.074 | 0.003 [-0.004, 0.012] | 0.062 (105/1707) | 0.061 (104/1707) |
| Invariant, full | 106 | 0.768 | 0.768 | -0.001 [-0.011, 0.009] | 0.781 (1334/1707) | 0.780 (1332/1707) |
| Invariant, full with additional items | 106 | 0.005 | 0.006 | -0.002 [-0.005, 0.001] | 0.004 (7/1707) | 0.005 (9/1707) |
| Invariant, partial | 106 | 0.031 | 0.031 | 0.000 [-0.004, 0.004] | 0.032 (54/1707) | 0.032 (54/1707) |
| Invariant, partial with additional items | 106 | 0.015 | 0.011 | 0.004 [-0.002, 0.013] | 0.015 (25/1707) | 0.013 (23/1707) |
| Invariant, non-empty without match | 106 | 0.056 | 0.053 | 0.002 [-0.002, 0.007] | 0.057 (97/1707) | 0.054 (92/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.034 | 0.039 | -0.005 [-0.017, 0.006] | 0.033 (57/1707) | 0.036 (62/1707) |
| Variable, best repetition partial | 106 | 0.007 | 0.008 | -0.001 [-0.006, 0.004] | 0.009 (15/1707) | 0.009 (15/1707) |
| Variable, no repetition matches | 106 | 0.007 | 0.009 | -0.002 [-0.006, 0.000] | 0.008 (13/1707) | 0.009 (16/1707) |
| Variable, every answer full | 106 | 0.022 | 0.022 | 0.000 [-0.007, 0.007] | 0.022 (37/1707) | 0.021 (36/1707) |
| Variable, some answers full | 106 | 0.012 | 0.018 | -0.005 [-0.014, 0.003] | 0.012 (20/1707) | 0.015 (26/1707) |
| Variable, no answer full | 106 | 0.014 | 0.017 | -0.003 [-0.010, 0.002] | 0.016 (28/1707) | 0.018 (31/1707) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.006 | -0.000 [-0.002, 0.001] | 0.005 (9/1707) | 0.005 (9/1707) |
| Full answers / answers of variable pairs | 35 | 0.551 | 0.584 | -0.033 [-0.091, 0.024] | 0.548 (466/850) | 0.509 (473/930) |

#### Covered pairs, same class in A and B (1568), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.042 | 0.037 | 0.005 [-0.001, 0.012] | 0.029 (45/1568) | 0.026 (41/1568) |
| Invariant, full | 106 | 0.736 | 0.738 | -0.002 [-0.012, 0.008] | 0.749 (1175/1568) | 0.749 (1175/1568) |
| Invariant, full with additional items | 106 | 0.005 | 0.006 | -0.001 [-0.006, 0.001] | 0.004 (6/1568) | 0.004 (7/1568) |
| Invariant, partial | 106 | 0.017 | 0.019 | -0.001 [-0.005, 0.002] | 0.018 (28/1568) | 0.019 (30/1568) |
| Invariant, partial with additional items | 106 | 0.012 | 0.008 | 0.004 [-0.002, 0.011] | 0.011 (17/1568) | 0.010 (15/1568) |
| Invariant, non-empty without match | 106 | 0.143 | 0.140 | 0.002 [-0.004, 0.009] | 0.142 (223/1568) | 0.141 (221/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.029 | 0.034 | -0.005 [-0.017, 0.006] | 0.029 (46/1568) | 0.032 (50/1568) |
| Variable, best repetition partial | 106 | 0.006 | 0.005 | 0.001 [-0.002, 0.005] | 0.008 (12/1568) | 0.006 (10/1568) |
| Variable, no repetition matches | 106 | 0.010 | 0.013 | -0.003 [-0.007, 0.000] | 0.010 (16/1568) | 0.012 (19/1568) |
| Variable, every answer full | 106 | 0.005 | 0.004 | 0.001 [-0.003, 0.005] | 0.005 (8/1568) | 0.004 (7/1568) |
| Variable, some answers full | 106 | 0.024 | 0.030 | -0.006 [-0.018, 0.005] | 0.024 (38/1568) | 0.027 (43/1568) |
| Variable, no answer full | 106 | 0.016 | 0.018 | -0.001 [-0.006, 0.003] | 0.018 (28/1568) | 0.018 (29/1568) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.004 | 0.001 [0.000, 0.002] | 0.005 (8/1568) | 0.004 (7/1568) |
| Full answers / answers of variable pairs | 32 | 0.331 | 0.342 | -0.011 [-0.085, 0.054] | 0.376 (278/740) | 0.366 (289/790) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 28 | 6 | 4 | 3 | 2 | 6 | 2 | 2 | 6 | 7 | 8 | 74 |
| B | 29 | 4 | 3 | 6 | 7 | 2 | 4 | 11 | 2 | 4 | 7 | 79 |

#### Covered pairs, same class in A and B (1568), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.042 | 0.037 | 0.005 [-0.001, 0.012] | 0.029 (45/1568) | 0.026 (41/1568) |
| Invariant, full | 106 | 0.827 | 0.827 | 0.000 [-0.010, 0.011] | 0.841 (1319/1568) | 0.841 (1318/1568) |
| Invariant, full with additional items | 106 | 0.005 | 0.007 | -0.002 [-0.006, 0.001] | 0.004 (7/1568) | 0.006 (9/1568) |
| Invariant, partial | 106 | 0.019 | 0.020 | -0.001 [-0.005, 0.002] | 0.020 (31/1568) | 0.021 (33/1568) |
| Invariant, partial with additional items | 106 | 0.010 | 0.006 | 0.004 [-0.002, 0.011] | 0.009 (14/1568) | 0.008 (12/1568) |
| Invariant, non-empty without match | 106 | 0.051 | 0.051 | 0.001 [-0.003, 0.005] | 0.050 (78/1568) | 0.048 (76/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.035 | 0.042 | -0.007 [-0.020, 0.004] | 0.036 (56/1568) | 0.040 (62/1568) |
| Variable, best repetition partial | 106 | 0.006 | 0.005 | 0.001 [-0.002, 0.005] | 0.007 (11/1568) | 0.006 (9/1568) |
| Variable, no repetition matches | 106 | 0.005 | 0.005 | -0.001 [-0.002, 0.000] | 0.004 (7/1568) | 0.005 (8/1568) |
| Variable, every answer full | 106 | 0.024 | 0.024 | 0.000 [-0.008, 0.008] | 0.024 (37/1568) | 0.023 (36/1568) |
| Variable, some answers full | 106 | 0.012 | 0.019 | -0.007 [-0.017, 0.000] | 0.012 (19/1568) | 0.017 (26/1568) |
| Variable, no answer full | 106 | 0.010 | 0.010 | 0.001 [-0.003, 0.004] | 0.011 (18/1568) | 0.011 (17/1568) |
| Variable, full and empty answers both present | 106 | 0.005 | 0.006 | -0.001 [-0.004, 0.002] | 0.006 (9/1568) | 0.006 (9/1568) |
| Full answers / answers of variable pairs | 32 | 0.623 | 0.649 | -0.026 [-0.090, 0.039] | 0.627 (464/740) | 0.599 (473/790) |

#### Missed pairs, same class in A and B (130), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.349 | 0.388 | -0.039 [-0.094, 0.006] | 0.454 (59/130) | 0.462 (60/130) |
| Invariant, full | 66 | 0.106 | 0.121 | -0.015 [-0.045, 0.000] | 0.069 (9/130) | 0.077 (10/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.173 | 0.145 | 0.029 [-0.003, 0.076] | 0.131 (17/130) | 0.123 (16/130) |
| Invariant, partial with additional items | 66 | 0.078 | 0.076 | 0.002 [-0.044, 0.047] | 0.100 (13/130) | 0.092 (12/130) |
| Invariant, non-empty without match | 66 | 0.194 | 0.150 | 0.045 [0.000, 0.103] | 0.169 (22/130) | 0.146 (19/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.015 | 0.000 | 0.015 [0.000, 0.045] | 0.008 (1/130) | 0.000 (0/130) |
| Variable, best repetition partial | 66 | 0.038 | 0.068 | -0.030 [-0.076, 0.000] | 0.023 (3/130) | 0.038 (5/130) |
| Variable, no repetition matches | 66 | 0.047 | 0.052 | -0.005 [-0.020, 0.007] | 0.046 (6/130) | 0.062 (8/130) |
| Variable, every answer full | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, some answers full | 66 | 0.015 | 0.000 | 0.015 [0.000, 0.045] | 0.008 (1/130) | 0.000 (0/130) |
| Variable, no answer full | 66 | 0.085 | 0.120 | -0.035 [-0.085, 0.001] | 0.069 (9/130) | 0.100 (13/130) |
| Variable, full and empty answers both present | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 8 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.020 (2/100) | 0.000 (0/130) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| B | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 |

#### Missed pairs, same class in A and B (130), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.349 | 0.388 | -0.039 [-0.094, 0.006] | 0.454 (59/130) | 0.462 (60/130) |
| Invariant, full | 66 | 0.152 | 0.167 | -0.015 [-0.045, 0.000] | 0.100 (13/130) | 0.108 (14/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.192 | 0.163 | 0.029 [-0.003, 0.076] | 0.146 (19/130) | 0.138 (18/130) |
| Invariant, partial with additional items | 66 | 0.044 | 0.043 | 0.002 [-0.044, 0.047] | 0.077 (10/130) | 0.069 (9/130) |
| Invariant, non-empty without match | 66 | 0.164 | 0.119 | 0.045 [0.000, 0.103] | 0.146 (19/130) | 0.123 (16/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.015 | 0.000 | 0.015 [0.000, 0.045] | 0.008 (1/130) | 0.000 (0/130) |
| Variable, best repetition partial | 66 | 0.038 | 0.068 | -0.030 [-0.076, 0.000] | 0.023 (3/130) | 0.038 (5/130) |
| Variable, no repetition matches | 66 | 0.047 | 0.052 | -0.005 [-0.020, 0.007] | 0.046 (6/130) | 0.062 (8/130) |
| Variable, every answer full | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, some answers full | 66 | 0.015 | 0.000 | 0.015 [0.000, 0.045] | 0.008 (1/130) | 0.000 (0/130) |
| Variable, no answer full | 66 | 0.085 | 0.120 | -0.035 [-0.085, 0.001] | 0.069 (9/130) | 0.100 (13/130) |
| Variable, full and empty answers both present | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 8 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.020 (2/100) | 0.000 (0/130) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.071 | 0.067 | 0.004 [-0.003, 0.012] | 0.055 (92/1679) | 0.053 (89/1679) |
| Invariant, full | 106 | 0.690 | 0.692 | -0.002 [-0.012, 0.007] | 0.703 (1180/1679) | 0.702 (1179/1679) |
| Invariant, full with additional items | 106 | 0.005 | 0.006 | -0.001 [-0.005, 0.001] | 0.004 (6/1679) | 0.004 (7/1679) |
| Invariant, partial | 106 | 0.028 | 0.028 | 0.000 [-0.004, 0.004] | 0.029 (49/1679) | 0.029 (49/1679) |
| Invariant, partial with additional items | 106 | 0.020 | 0.015 | 0.004 [-0.002, 0.013] | 0.018 (31/1679) | 0.017 (29/1679) |
| Invariant, non-empty without match | 106 | 0.141 | 0.137 | 0.004 [-0.002, 0.011] | 0.143 (240/1679) | 0.141 (236/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.027 | 0.031 | -0.004 [-0.016, 0.007] | 0.026 (43/1679) | 0.028 (47/1679) |
| Variable, best repetition partial | 106 | 0.008 | 0.009 | -0.001 [-0.006, 0.004] | 0.010 (16/1679) | 0.010 (16/1679) |
| Variable, no repetition matches | 106 | 0.012 | 0.016 | -0.004 [-0.010, 0.000] | 0.013 (22/1679) | 0.016 (27/1679) |
| Variable, every answer full | 106 | 0.005 | 0.004 | 0.001 [-0.002, 0.005] | 0.005 (8/1679) | 0.004 (7/1679) |
| Variable, some answers full | 106 | 0.022 | 0.027 | -0.005 [-0.016, 0.005] | 0.021 (35/1679) | 0.024 (40/1679) |
| Variable, no answer full | 106 | 0.020 | 0.025 | -0.005 [-0.013, 0.002] | 0.023 (38/1679) | 0.026 (43/1679) |
| Variable, full and empty answers both present | 106 | 0.003 | 0.003 | 0.000 [0.000, 0.001] | 0.003 (5/1679) | 0.002 (4/1679) |
| Full answers / answers of variable pairs | 33 | 0.274 | 0.293 | -0.019 [-0.092, 0.046] | 0.322 (261/810) | 0.301 (271/900) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.071 | 0.067 | 0.004 [-0.003, 0.012] | 0.055 (92/1679) | 0.053 (89/1679) |
| Invariant, full | 106 | 0.777 | 0.777 | -0.000 [-0.010, 0.009] | 0.791 (1328/1679) | 0.790 (1326/1679) |
| Invariant, full with additional items | 106 | 0.005 | 0.006 | -0.002 [-0.005, 0.001] | 0.004 (7/1679) | 0.005 (9/1679) |
| Invariant, partial | 106 | 0.031 | 0.031 | 0.000 [-0.004, 0.004] | 0.032 (54/1679) | 0.032 (54/1679) |
| Invariant, partial with additional items | 106 | 0.015 | 0.011 | 0.004 [-0.002, 0.013] | 0.015 (25/1679) | 0.014 (23/1679) |
| Invariant, non-empty without match | 106 | 0.054 | 0.052 | 0.002 [-0.001, 0.007] | 0.055 (92/1679) | 0.052 (88/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.033 | 0.038 | -0.006 [-0.018, 0.005] | 0.032 (53/1679) | 0.035 (59/1679) |
| Variable, best repetition partial | 106 | 0.007 | 0.008 | -0.001 [-0.006, 0.004] | 0.009 (15/1679) | 0.009 (15/1679) |
| Variable, no repetition matches | 106 | 0.007 | 0.009 | -0.002 [-0.006, 0.000] | 0.008 (13/1679) | 0.010 (16/1679) |
| Variable, every answer full | 106 | 0.022 | 0.022 | 0.000 [-0.008, 0.007] | 0.022 (37/1679) | 0.021 (36/1679) |
| Variable, some answers full | 106 | 0.011 | 0.016 | -0.006 [-0.015, 0.002] | 0.010 (16/1679) | 0.014 (23/1679) |
| Variable, no answer full | 106 | 0.014 | 0.017 | -0.003 [-0.009, 0.002] | 0.017 (28/1679) | 0.018 (31/1679) |
| Variable, full and empty answers both present | 106 | 0.004 | 0.004 | -0.000 [-0.002, 0.001] | 0.004 (6/1679) | 0.004 (6/1679) |
| Full answers / answers of variable pairs | 33 | 0.543 | 0.572 | -0.029 [-0.090, 0.034] | 0.552 (447/810) | 0.506 (455/900) |

#### Unlabelled pairs (1101), no judgment of correctness

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.677 | 0.692 | -0.015 [-0.031, 0.001] | 0.737 (811/1101) | 0.740 (815/1101) |
| Invariant, non-empty | 108 | 0.247 | 0.240 | 0.007 [-0.012, 0.027] | 0.218 (240/1101) | 0.209 (230/1101) |
| Variable, every answer non-empty | 108 | 0.062 | 0.052 | 0.009 [-0.003, 0.024] | 0.034 (37/1101) | 0.035 (38/1101) |
| Variable, empty and non-empty | 108 | 0.014 | 0.016 | -0.002 [-0.009, 0.005] | 0.012 (13/1101) | 0.016 (18/1101) |

## gemma4-31b-cloud, validation replica

### single against A

#### Labelled pairs, all (1747), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.010 | 0.084 | -0.074 [-0.100, -0.050] | 0.010 (17/1747) | 0.066 (115/1747) |
| Invariant, full | 108 | 0.747 | 0.685 | 0.062 [0.038, 0.088] | 0.754 (1317/1747) | 0.698 (1220/1747) |
| Invariant, full with additional items | 108 | 0.010 | 0.008 | 0.002 [-0.000, 0.006] | 0.008 (14/1747) | 0.006 (10/1747) |
| Invariant, partial | 108 | 0.018 | 0.021 | -0.002 [-0.008, 0.003] | 0.021 (36/1747) | 0.022 (39/1747) |
| Invariant, partial with additional items | 108 | 0.012 | 0.013 | -0.001 [-0.006, 0.003] | 0.012 (21/1747) | 0.014 (24/1747) |
| Invariant, non-empty without match | 108 | 0.127 | 0.130 | -0.003 [-0.023, 0.016] | 0.122 (214/1747) | 0.134 (234/1747) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1747) | 0.000 (0/1747) |
| Variable, best repetition full | 108 | 0.048 | 0.034 | 0.014 [-0.001, 0.028] | 0.046 (80/1747) | 0.034 (60/1747) |
| Variable, best repetition partial | 108 | 0.013 | 0.013 | 0.000 [-0.005, 0.005] | 0.014 (25/1747) | 0.014 (24/1747) |
| Variable, no repetition matches | 108 | 0.015 | 0.011 | 0.003 [-0.006, 0.013] | 0.013 (23/1747) | 0.012 (21/1747) |
| Variable, every answer full | 108 | 0.007 | 0.009 | -0.002 [-0.007, 0.004] | 0.006 (11/1747) | 0.009 (15/1747) |
| Variable, some answers full | 108 | 0.040 | 0.025 | 0.015 [0.002, 0.029] | 0.039 (69/1747) | 0.026 (45/1747) |
| Variable, no answer full | 108 | 0.028 | 0.025 | 0.003 [-0.006, 0.014] | 0.027 (48/1747) | 0.026 (45/1747) |
| Variable, full and empty answers both present | 108 | 0.001 | 0.002 | -0.001 [-0.004, 0.002] | 0.001 (2/1747) | 0.002 (4/1747) |
| Full answers / answers of variable pairs | 44 | 0.296 | 0.345 | -0.048 [-0.148, 0.050] | 0.342 (438/1280) | 0.366 (384/1050) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 48 | 8 | 11 | 9 | 9 | 7 | 1 | 6 | 10 | 8 | 11 | 128 |
| A | 45 | 6 | 5 | 10 | 2 | 1 | 2 | 1 | 6 | 12 | 15 | 105 |

#### Labelled pairs, all (1747), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.010 | 0.084 | -0.074 [-0.100, -0.050] | 0.010 (17/1747) | 0.066 (115/1747) |
| Invariant, full | 108 | 0.819 | 0.756 | 0.064 [0.038, 0.092] | 0.827 (1445/1747) | 0.772 (1348/1747) |
| Invariant, full with additional items | 108 | 0.012 | 0.010 | 0.002 [-0.000, 0.006] | 0.010 (17/1747) | 0.007 (13/1747) |
| Invariant, partial | 108 | 0.020 | 0.023 | -0.002 [-0.008, 0.003] | 0.023 (40/1747) | 0.025 (43/1747) |
| Invariant, partial with additional items | 108 | 0.007 | 0.009 | -0.002 [-0.006, 0.002] | 0.007 (13/1747) | 0.009 (16/1747) |
| Invariant, non-empty without match | 108 | 0.056 | 0.060 | -0.004 [-0.019, 0.012] | 0.050 (87/1747) | 0.061 (107/1747) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1747) | 0.000 (0/1747) |
| Variable, best repetition full | 108 | 0.055 | 0.038 | 0.017 [0.001, 0.032] | 0.053 (92/1747) | 0.038 (67/1747) |
| Variable, best repetition partial | 108 | 0.012 | 0.013 | -0.000 [-0.005, 0.004] | 0.013 (23/1747) | 0.014 (24/1747) |
| Variable, no repetition matches | 108 | 0.008 | 0.008 | 0.000 [-0.008, 0.009] | 0.007 (13/1747) | 0.008 (14/1747) |
| Variable, every answer full | 108 | 0.037 | 0.024 | 0.013 [0.003, 0.024] | 0.037 (65/1747) | 0.025 (43/1747) |
| Variable, some answers full | 108 | 0.018 | 0.014 | 0.004 [-0.006, 0.013] | 0.015 (27/1747) | 0.014 (24/1747) |
| Variable, no answer full | 108 | 0.021 | 0.021 | -0.000 [-0.009, 0.010] | 0.021 (36/1747) | 0.022 (38/1747) |
| Variable, full and empty answers both present | 108 | 0.001 | 0.003 | -0.002 [-0.006, 0.001] | 0.001 (2/1747) | 0.003 (6/1747) |
| Full answers / answers of variable pairs | 44 | 0.550 | 0.472 | 0.078 [-0.015, 0.173] | 0.615 (787/1280) | 0.534 (561/1050) |

#### Covered pairs (1638), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.007 | 0.037 | -0.030 [-0.046, -0.015] | 0.009 (15/1638) | 0.032 (53/1638) |
| Invariant, full | 108 | 0.763 | 0.739 | 0.024 [0.003, 0.046] | 0.771 (1263/1638) | 0.744 (1219/1638) |
| Invariant, full with additional items | 108 | 0.009 | 0.008 | 0.001 [-0.001, 0.003] | 0.007 (12/1638) | 0.006 (10/1638) |
| Invariant, partial | 108 | 0.014 | 0.013 | 0.001 [-0.002, 0.004] | 0.016 (26/1638) | 0.015 (25/1638) |
| Invariant, partial with additional items | 108 | 0.012 | 0.012 | -0.000 [-0.005, 0.005] | 0.011 (18/1638) | 0.012 (19/1638) |
| Invariant, non-empty without match | 108 | 0.124 | 0.133 | -0.008 [-0.028, 0.012] | 0.119 (195/1638) | 0.134 (220/1638) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1638) | 0.000 (0/1638) |
| Variable, best repetition full | 108 | 0.049 | 0.036 | 0.012 [-0.002, 0.026] | 0.045 (74/1638) | 0.035 (58/1638) |
| Variable, best repetition partial | 108 | 0.011 | 0.011 | 0.001 [-0.005, 0.006] | 0.011 (18/1638) | 0.010 (16/1638) |
| Variable, no repetition matches | 108 | 0.011 | 0.011 | -0.000 [-0.010, 0.009] | 0.010 (17/1638) | 0.011 (18/1638) |
| Variable, every answer full | 108 | 0.007 | 0.010 | -0.003 [-0.009, 0.003] | 0.006 (10/1638) | 0.009 (15/1638) |
| Variable, some answers full | 108 | 0.041 | 0.026 | 0.015 [0.002, 0.029] | 0.039 (64/1638) | 0.026 (43/1638) |
| Variable, no answer full | 108 | 0.023 | 0.022 | 0.000 [-0.010, 0.011] | 0.021 (35/1638) | 0.021 (34/1638) |
| Variable, full and empty answers both present | 108 | 0.002 | 0.003 | -0.001 [-0.004, 0.003] | 0.001 (2/1638) | 0.002 (4/1638) |
| Full answers / answers of variable pairs | 40 | 0.323 | 0.391 | -0.068 [-0.180, 0.049] | 0.367 (400/1090) | 0.414 (381/920) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 35 | 8 | 10 | 8 | 9 | 6 | 1 | 6 | 10 | 6 | 10 | 109 |
| A | 34 | 5 | 4 | 10 | 2 | 1 | 2 | 1 | 6 | 12 | 15 | 92 |

#### Covered pairs (1638), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.007 | 0.037 | -0.030 [-0.046, -0.015] | 0.009 (15/1638) | 0.032 (53/1638) |
| Invariant, full | 108 | 0.834 | 0.812 | 0.022 [-0.001, 0.045] | 0.844 (1383/1638) | 0.822 (1346/1638) |
| Invariant, full with additional items | 108 | 0.011 | 0.009 | 0.002 [-0.001, 0.006] | 0.009 (15/1638) | 0.007 (12/1638) |
| Invariant, partial | 108 | 0.016 | 0.015 | 0.001 [-0.002, 0.004] | 0.018 (29/1638) | 0.017 (28/1638) |
| Invariant, partial with additional items | 108 | 0.007 | 0.008 | -0.001 [-0.005, 0.003] | 0.007 (12/1638) | 0.007 (12/1638) |
| Invariant, non-empty without match | 108 | 0.053 | 0.060 | -0.007 [-0.021, 0.008] | 0.046 (75/1638) | 0.058 (95/1638) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1638) | 0.000 (0/1638) |
| Variable, best repetition full | 108 | 0.055 | 0.040 | 0.015 [-0.000, 0.030] | 0.052 (85/1638) | 0.040 (65/1638) |
| Variable, best repetition partial | 108 | 0.010 | 0.009 | 0.001 [-0.003, 0.006] | 0.010 (16/1638) | 0.009 (15/1638) |
| Variable, no repetition matches | 108 | 0.005 | 0.008 | -0.003 [-0.012, 0.004] | 0.005 (8/1638) | 0.007 (12/1638) |
| Variable, every answer full | 108 | 0.038 | 0.026 | 0.013 [0.001, 0.025] | 0.038 (63/1638) | 0.026 (42/1638) |
| Variable, some answers full | 108 | 0.017 | 0.015 | 0.002 [-0.007, 0.012] | 0.013 (22/1638) | 0.014 (23/1638) |
| Variable, no answer full | 108 | 0.016 | 0.018 | -0.002 [-0.011, 0.006] | 0.015 (24/1638) | 0.016 (27/1638) |
| Variable, full and empty answers both present | 108 | 0.002 | 0.004 | -0.002 [-0.006, 0.003] | 0.001 (2/1638) | 0.004 (6/1638) |
| Full answers / answers of variable pairs | 40 | 0.584 | 0.534 | 0.051 [-0.056, 0.165] | 0.678 (739/1090) | 0.597 (549/920) |

#### Missed pairs (109), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 55 | 0.024 | 0.500 | -0.476 [-0.594, -0.355] | 0.018 (2/109) | 0.569 (62/109) |
| Invariant, full | 55 | 0.491 | 0.009 | 0.482 [0.368, 0.596] | 0.495 (54/109) | 0.009 (1/109) |
| Invariant, full with additional items | 55 | 0.015 | 0.000 | 0.015 [0.000, 0.039] | 0.018 (2/109) | 0.000 (0/109) |
| Invariant, partial | 55 | 0.135 | 0.168 | -0.033 [-0.112, 0.045] | 0.092 (10/109) | 0.128 (14/109) |
| Invariant, partial with additional items | 55 | 0.030 | 0.067 | -0.036 [-0.097, 0.006] | 0.028 (3/109) | 0.046 (5/109) |
| Invariant, non-empty without match | 55 | 0.111 | 0.127 | -0.016 [-0.107, 0.065] | 0.174 (19/109) | 0.128 (14/109) |
| Invariant, category not constant | 55 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/109) | 0.000 (0/109) |
| Variable, best repetition full | 55 | 0.048 | 0.011 | 0.038 [-0.008, 0.095] | 0.055 (6/109) | 0.018 (2/109) |
| Variable, best repetition partial | 55 | 0.088 | 0.094 | -0.006 [-0.064, 0.055] | 0.064 (7/109) | 0.073 (8/109) |
| Variable, no repetition matches | 55 | 0.058 | 0.024 | 0.033 [-0.018, 0.097] | 0.055 (6/109) | 0.028 (3/109) |
| Variable, every answer full | 55 | 0.009 | 0.000 | 0.009 [0.000, 0.027] | 0.009 (1/109) | 0.000 (0/109) |
| Variable, some answers full | 55 | 0.039 | 0.011 | 0.029 [-0.012, 0.083] | 0.046 (5/109) | 0.018 (2/109) |
| Variable, no answer full | 55 | 0.145 | 0.118 | 0.027 [-0.048, 0.106] | 0.119 (13/109) | 0.101 (11/109) |
| Variable, full and empty answers both present | 55 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/109) | 0.000 (0/109) |
| Full answers / answers of variable pairs | 7 | 0.043 | 0.000 | 0.043 [0.000, 0.129] | 0.200 (38/190) | 0.023 (3/130) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 13 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 2 | 1 | 19 |
| A | 11 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 |

#### Missed pairs (109), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 55 | 0.024 | 0.500 | -0.476 [-0.594, -0.355] | 0.018 (2/109) | 0.569 (62/109) |
| Invariant, full | 55 | 0.528 | 0.027 | 0.501 [0.386, 0.619] | 0.569 (62/109) | 0.018 (2/109) |
| Invariant, full with additional items | 55 | 0.015 | 0.006 | 0.009 [-0.012, 0.036] | 0.018 (2/109) | 0.009 (1/109) |
| Invariant, partial | 55 | 0.141 | 0.174 | -0.033 [-0.112, 0.045] | 0.101 (11/109) | 0.138 (15/109) |
| Invariant, partial with additional items | 55 | 0.018 | 0.061 | -0.042 [-0.103, 0.000] | 0.009 (1/109) | 0.037 (4/109) |
| Invariant, non-empty without match | 55 | 0.079 | 0.103 | -0.024 [-0.099, 0.041] | 0.110 (12/109) | 0.110 (12/109) |
| Invariant, category not constant | 55 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/109) | 0.000 (0/109) |
| Variable, best repetition full | 55 | 0.055 | 0.011 | 0.044 [-0.002, 0.102] | 0.064 (7/109) | 0.018 (2/109) |
| Variable, best repetition partial | 55 | 0.088 | 0.100 | -0.012 [-0.070, 0.045] | 0.064 (7/109) | 0.083 (9/109) |
| Variable, no repetition matches | 55 | 0.052 | 0.018 | 0.033 [-0.012, 0.091] | 0.046 (5/109) | 0.018 (2/109) |
| Variable, every answer full | 55 | 0.015 | 0.005 | 0.011 [-0.009, 0.036] | 0.018 (2/109) | 0.009 (1/109) |
| Variable, some answers full | 55 | 0.039 | 0.006 | 0.033 [-0.006, 0.088] | 0.046 (5/109) | 0.009 (1/109) |
| Variable, no answer full | 55 | 0.139 | 0.118 | 0.021 [-0.055, 0.100] | 0.110 (12/109) | 0.101 (11/109) |
| Variable, full and empty answers both present | 55 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/109) | 0.000 (0/109) |
| Full answers / answers of variable pairs | 7 | 0.043 | 0.000 | 0.043 [0.000, 0.129] | 0.253 (48/190) | 0.092 (12/130) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1713), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.004 | 0.077 | -0.073 [-0.099, -0.049] | 0.005 (9/1713) | 0.059 (101/1713) |
| Invariant, full | 108 | 0.760 | 0.694 | 0.065 [0.041, 0.091] | 0.766 (1313/1713) | 0.708 (1213/1713) |
| Invariant, full with additional items | 108 | 0.011 | 0.008 | 0.003 [-0.000, 0.007] | 0.008 (14/1713) | 0.006 (10/1713) |
| Invariant, partial | 108 | 0.018 | 0.021 | -0.003 [-0.008, 0.002] | 0.021 (36/1713) | 0.023 (39/1713) |
| Invariant, partial with additional items | 108 | 0.012 | 0.013 | -0.001 [-0.006, 0.003] | 0.012 (21/1713) | 0.014 (24/1713) |
| Invariant, non-empty without match | 108 | 0.122 | 0.131 | -0.009 [-0.028, 0.011] | 0.118 (202/1713) | 0.134 (230/1713) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1713) | 0.000 (0/1713) |
| Variable, best repetition full | 108 | 0.046 | 0.032 | 0.014 [-0.000, 0.028] | 0.043 (74/1713) | 0.032 (55/1713) |
| Variable, best repetition partial | 108 | 0.014 | 0.013 | 0.000 [-0.005, 0.006] | 0.015 (25/1713) | 0.014 (24/1713) |
| Variable, no repetition matches | 108 | 0.013 | 0.010 | 0.003 [-0.008, 0.013] | 0.011 (19/1713) | 0.010 (17/1713) |
| Variable, every answer full | 108 | 0.008 | 0.009 | -0.001 [-0.007, 0.004] | 0.006 (11/1713) | 0.009 (15/1713) |
| Variable, some answers full | 108 | 0.038 | 0.023 | 0.016 [0.002, 0.029] | 0.037 (63/1713) | 0.023 (40/1713) |
| Variable, no answer full | 108 | 0.027 | 0.024 | 0.003 [-0.008, 0.014] | 0.026 (44/1713) | 0.024 (41/1713) |
| Variable, full and empty answers both present | 108 | 0.001 | 0.002 | -0.001 [-0.004, 0.002] | 0.001 (2/1713) | 0.002 (3/1713) |
| Full answers / answers of variable pairs | 42 | 0.299 | 0.347 | -0.048 [-0.149, 0.055] | 0.347 (409/1180) | 0.374 (359/960) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1713), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.004 | 0.077 | -0.073 [-0.099, -0.049] | 0.005 (9/1713) | 0.059 (101/1713) |
| Invariant, full | 108 | 0.833 | 0.766 | 0.067 [0.041, 0.094] | 0.841 (1440/1713) | 0.783 (1341/1713) |
| Invariant, full with additional items | 108 | 0.013 | 0.010 | 0.003 [-0.000, 0.007] | 0.010 (17/1713) | 0.008 (13/1713) |
| Invariant, partial | 108 | 0.021 | 0.023 | -0.003 [-0.008, 0.002] | 0.023 (40/1713) | 0.025 (43/1713) |
| Invariant, partial with additional items | 108 | 0.007 | 0.009 | -0.002 [-0.006, 0.002] | 0.008 (13/1713) | 0.009 (16/1713) |
| Invariant, non-empty without match | 108 | 0.050 | 0.059 | -0.009 [-0.024, 0.007] | 0.044 (76/1713) | 0.060 (103/1713) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1713) | 0.000 (0/1713) |
| Variable, best repetition full | 108 | 0.053 | 0.035 | 0.018 [0.003, 0.032] | 0.050 (85/1713) | 0.036 (61/1713) |
| Variable, best repetition partial | 108 | 0.013 | 0.013 | -0.000 [-0.005, 0.005] | 0.013 (23/1713) | 0.014 (24/1713) |
| Variable, no repetition matches | 108 | 0.007 | 0.008 | -0.000 [-0.010, 0.009] | 0.006 (10/1713) | 0.006 (11/1713) |
| Variable, every answer full | 108 | 0.037 | 0.024 | 0.013 [0.003, 0.024] | 0.037 (64/1713) | 0.025 (43/1713) |
| Variable, some answers full | 108 | 0.015 | 0.011 | 0.004 [-0.004, 0.013] | 0.012 (21/1713) | 0.011 (18/1713) |
| Variable, no answer full | 108 | 0.020 | 0.021 | -0.001 [-0.011, 0.010] | 0.019 (33/1713) | 0.020 (35/1713) |
| Variable, full and empty answers both present | 108 | 0.001 | 0.002 | -0.001 [-0.004, 0.002] | 0.001 (2/1713) | 0.002 (4/1713) |
| Full answers / answers of variable pairs | 42 | 0.562 | 0.482 | 0.081 [-0.006, 0.173] | 0.635 (749/1180) | 0.550 (528/960) |

#### Unlabelled pairs (1061), no judgment of correctness

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.586 | 0.644 | -0.058 [-0.085, -0.032] | 0.615 (652/1061) | 0.690 (732/1061) |
| Invariant, non-empty | 108 | 0.303 | 0.275 | 0.028 [-0.007, 0.063] | 0.298 (316/1061) | 0.252 (267/1061) |
| Variable, every answer non-empty | 108 | 0.063 | 0.047 | 0.016 [-0.003, 0.038] | 0.046 (49/1061) | 0.034 (36/1061) |
| Variable, empty and non-empty | 108 | 0.047 | 0.034 | 0.014 [-0.006, 0.035] | 0.041 (44/1061) | 0.025 (26/1061) |

## haiku-5.5-cloud, test (benchmark 4)

### single against A

#### Labelled pairs, all (1707), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.023 | 0.068 | -0.045 [-0.063, -0.029] | 0.015 (26/1707) | 0.057 (98/1707) |
| Invariant, full | 106 | 0.698 | 0.651 | 0.046 [0.023, 0.071] | 0.710 (1212/1707) | 0.664 (1133/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.004 | -0.000 [-0.005, 0.004] | 0.003 (5/1707) | 0.004 (6/1707) |
| Invariant, partial | 106 | 0.020 | 0.024 | -0.004 [-0.009, 0.001] | 0.021 (36/1707) | 0.026 (44/1707) |
| Invariant, partial with additional items | 106 | 0.018 | 0.017 | 0.002 [-0.005, 0.008] | 0.016 (28/1707) | 0.016 (27/1707) |
| Invariant, non-empty without match | 106 | 0.114 | 0.127 | -0.014 [-0.030, 0.002] | 0.114 (195/1707) | 0.127 (216/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.086 | 0.075 | 0.010 [-0.012, 0.032] | 0.080 (136/1707) | 0.072 (123/1707) |
| Variable, best repetition partial | 106 | 0.019 | 0.017 | 0.002 [-0.004, 0.008] | 0.022 (37/1707) | 0.019 (32/1707) |
| Variable, no repetition matches | 106 | 0.019 | 0.017 | 0.002 [-0.006, 0.010] | 0.019 (32/1707) | 0.016 (28/1707) |
| Variable, every answer full | 106 | 0.013 | 0.018 | -0.005 [-0.014, 0.004] | 0.012 (21/1707) | 0.015 (25/1707) |
| Variable, some answers full | 106 | 0.073 | 0.058 | 0.015 [-0.005, 0.035] | 0.067 (115/1707) | 0.057 (98/1707) |
| Variable, no answer full | 106 | 0.038 | 0.034 | 0.004 [-0.006, 0.015] | 0.040 (69/1707) | 0.035 (60/1707) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.009 | -0.001 [-0.009, 0.007] | 0.008 (13/1707) | 0.009 (16/1707) |
| Full answers / answers of variable pairs | 67 | 0.402 | 0.419 | -0.017 [-0.107, 0.075] | 0.394 (807/2050) | 0.410 (751/1830) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 69 | 21 | 16 | 7 | 5 | 6 | 10 | 6 | 25 | 19 | 21 | 205 |
| A | 60 | 16 | 11 | 6 | 11 | 7 | 8 | 12 | 9 | 18 | 25 | 183 |

#### Labelled pairs, all (1707), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.023 | 0.068 | -0.045 [-0.063, -0.029] | 0.015 (26/1707) | 0.057 (98/1707) |
| Invariant, full | 106 | 0.767 | 0.728 | 0.039 [0.013, 0.066] | 0.781 (1334/1707) | 0.740 (1264/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.001 [-0.006, 0.003] | 0.003 (5/1707) | 0.005 (8/1707) |
| Invariant, partial | 106 | 0.024 | 0.027 | -0.004 [-0.009, 0.001] | 0.023 (40/1707) | 0.028 (48/1707) |
| Invariant, partial with additional items | 106 | 0.013 | 0.011 | 0.001 [-0.005, 0.007] | 0.012 (21/1707) | 0.012 (21/1707) |
| Invariant, non-empty without match | 106 | 0.046 | 0.051 | -0.005 [-0.020, 0.008] | 0.045 (76/1707) | 0.050 (85/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.095 | 0.086 | 0.010 [-0.013, 0.032] | 0.090 (153/1707) | 0.081 (139/1707) |
| Variable, best repetition partial | 106 | 0.017 | 0.015 | 0.002 [-0.005, 0.008] | 0.019 (33/1707) | 0.017 (29/1707) |
| Variable, no repetition matches | 106 | 0.011 | 0.008 | 0.003 [-0.002, 0.009] | 0.011 (19/1707) | 0.009 (15/1707) |
| Variable, every answer full | 106 | 0.061 | 0.053 | 0.008 [-0.009, 0.024] | 0.060 (102/1707) | 0.051 (87/1707) |
| Variable, some answers full | 106 | 0.034 | 0.032 | 0.002 [-0.014, 0.018] | 0.030 (51/1707) | 0.030 (52/1707) |
| Variable, no answer full | 106 | 0.028 | 0.023 | 0.005 [-0.003, 0.014] | 0.030 (52/1707) | 0.026 (44/1707) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.012 | -0.004 [-0.014, 0.005] | 0.008 (13/1707) | 0.012 (21/1707) |
| Full answers / answers of variable pairs | 67 | 0.596 | 0.665 | -0.070 [-0.162, 0.022] | 0.620 (1270/2050) | 0.643 (1177/1830) |

#### Covered pairs (1577), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.021 | 0.036 | -0.015 [-0.026, -0.006] | 0.013 (20/1577) | 0.028 (44/1577) |
| Invariant, full | 106 | 0.719 | 0.701 | 0.018 [-0.004, 0.040] | 0.735 (1159/1577) | 0.714 (1126/1577) |
| Invariant, full with additional items | 106 | 0.004 | 0.004 | -0.001 [-0.006, 0.005] | 0.003 (5/1577) | 0.004 (6/1577) |
| Invariant, partial | 106 | 0.016 | 0.017 | -0.001 [-0.005, 0.002] | 0.016 (26/1577) | 0.019 (30/1577) |
| Invariant, partial with additional items | 106 | 0.014 | 0.012 | 0.002 [-0.003, 0.007] | 0.013 (20/1577) | 0.011 (18/1577) |
| Invariant, non-empty without match | 106 | 0.112 | 0.124 | -0.012 [-0.028, 0.004] | 0.109 (172/1577) | 0.122 (192/1577) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1577) | 0.000 (0/1577) |
| Variable, best repetition full | 106 | 0.087 | 0.082 | 0.005 [-0.019, 0.029] | 0.081 (128/1577) | 0.077 (122/1577) |
| Variable, best repetition partial | 106 | 0.012 | 0.011 | 0.001 [-0.004, 0.006] | 0.014 (22/1577) | 0.013 (21/1577) |
| Variable, no repetition matches | 106 | 0.017 | 0.013 | 0.004 [-0.005, 0.012] | 0.016 (25/1577) | 0.011 (18/1577) |
| Variable, every answer full | 106 | 0.014 | 0.020 | -0.006 [-0.016, 0.004] | 0.013 (20/1577) | 0.016 (25/1577) |
| Variable, some answers full | 106 | 0.073 | 0.062 | 0.011 [-0.012, 0.033] | 0.068 (108/1577) | 0.062 (97/1577) |
| Variable, no answer full | 106 | 0.028 | 0.024 | 0.005 [-0.005, 0.015] | 0.030 (47/1577) | 0.025 (39/1577) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.011 | -0.003 [-0.014, 0.006] | 0.008 (12/1577) | 0.010 (16/1577) |
| Full answers / answers of variable pairs | 58 | 0.425 | 0.488 | -0.063 [-0.161, 0.038] | 0.433 (757/1750) | 0.464 (747/1610) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 47 | 19 | 16 | 6 | 5 | 6 | 10 | 6 | 24 | 16 | 20 | 175 |
| A | 39 | 16 | 11 | 6 | 10 | 7 | 8 | 12 | 9 | 18 | 25 | 161 |

#### Covered pairs (1577), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.021 | 0.036 | -0.015 [-0.026, -0.006] | 0.013 (20/1577) | 0.028 (44/1577) |
| Invariant, full | 106 | 0.790 | 0.783 | 0.007 [-0.018, 0.032] | 0.807 (1273/1577) | 0.795 (1254/1577) |
| Invariant, full with additional items | 106 | 0.004 | 0.005 | -0.002 [-0.007, 0.004] | 0.003 (5/1577) | 0.005 (8/1577) |
| Invariant, partial | 106 | 0.017 | 0.019 | -0.001 [-0.005, 0.002] | 0.017 (27/1577) | 0.020 (31/1577) |
| Invariant, partial with additional items | 106 | 0.011 | 0.009 | 0.002 [-0.002, 0.007] | 0.011 (17/1577) | 0.010 (15/1577) |
| Invariant, non-empty without match | 106 | 0.041 | 0.042 | -0.001 [-0.013, 0.011] | 0.038 (60/1577) | 0.041 (64/1577) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1577) | 0.000 (0/1577) |
| Variable, best repetition full | 106 | 0.096 | 0.092 | 0.003 [-0.021, 0.027] | 0.089 (141/1577) | 0.086 (136/1577) |
| Variable, best repetition partial | 106 | 0.011 | 0.010 | 0.001 [-0.003, 0.007] | 0.013 (21/1577) | 0.012 (19/1577) |
| Variable, no repetition matches | 106 | 0.009 | 0.004 | 0.005 [-0.000, 0.011] | 0.008 (13/1577) | 0.004 (6/1577) |
| Variable, every answer full | 106 | 0.062 | 0.057 | 0.005 [-0.013, 0.023] | 0.061 (96/1577) | 0.055 (86/1577) |
| Variable, some answers full | 106 | 0.034 | 0.036 | -0.002 [-0.020, 0.016] | 0.029 (45/1577) | 0.032 (50/1577) |
| Variable, no answer full | 106 | 0.020 | 0.014 | 0.006 [-0.001, 0.015] | 0.022 (34/1577) | 0.016 (25/1577) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.015 | -0.007 [-0.019, 0.004] | 0.008 (12/1577) | 0.013 (21/1577) |
| Full answers / answers of variable pairs | 58 | 0.646 | 0.768 | -0.123 [-0.219, -0.025] | 0.678 (1187/1750) | 0.717 (1154/1610) |

#### Missed pairs (130), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.059 | 0.320 | -0.261 [-0.372, -0.149] | 0.046 (6/130) | 0.415 (54/130) |
| Invariant, full | 66 | 0.405 | 0.096 | 0.309 [0.214, 0.409] | 0.408 (53/130) | 0.054 (7/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.085 | 0.121 | -0.036 [-0.111, 0.037] | 0.077 (10/130) | 0.108 (14/130) |
| Invariant, partial with additional items | 66 | 0.089 | 0.070 | 0.018 [-0.041, 0.082] | 0.062 (8/130) | 0.069 (9/130) |
| Invariant, non-empty without match | 66 | 0.142 | 0.180 | -0.038 [-0.115, 0.036] | 0.177 (23/130) | 0.185 (24/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.048 | 0.015 | 0.032 [-0.015, 0.082] | 0.062 (8/130) | 0.008 (1/130) |
| Variable, best repetition partial | 66 | 0.129 | 0.106 | 0.023 [-0.048, 0.095] | 0.115 (15/130) | 0.085 (11/130) |
| Variable, no repetition matches | 66 | 0.043 | 0.092 | -0.049 [-0.115, 0.012] | 0.054 (7/130) | 0.077 (10/130) |
| Variable, every answer full | 66 | 0.003 | 0.000 | 0.003 [0.000, 0.009] | 0.008 (1/130) | 0.000 (0/130) |
| Variable, some answers full | 66 | 0.045 | 0.015 | 0.029 [-0.018, 0.079] | 0.054 (7/130) | 0.008 (1/130) |
| Variable, no answer full | 66 | 0.172 | 0.198 | -0.026 [-0.113, 0.060] | 0.169 (22/130) | 0.162 (21/130) |
| Variable, full and empty answers both present | 66 | 0.003 | 0.000 | 0.003 [0.000, 0.009] | 0.008 (1/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 12 | 0.125 | 0.000 | 0.125 [0.008, 0.312] | 0.167 (50/300) | 0.018 (4/220) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 22 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 3 | 1 | 30 |
| A | 21 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 22 |

#### Missed pairs (130), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.059 | 0.320 | -0.261 [-0.372, -0.149] | 0.046 (6/130) | 0.415 (54/130) |
| Invariant, full | 66 | 0.459 | 0.126 | 0.333 [0.226, 0.438] | 0.469 (61/130) | 0.077 (10/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.123 | 0.146 | -0.023 [-0.093, 0.044] | 0.100 (13/130) | 0.131 (17/130) |
| Invariant, partial with additional items | 66 | 0.035 | 0.045 | -0.009 [-0.056, 0.038] | 0.031 (4/130) | 0.046 (6/130) |
| Invariant, non-empty without match | 66 | 0.104 | 0.150 | -0.046 [-0.105, 0.003] | 0.123 (16/130) | 0.162 (21/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.091 | 0.045 | 0.045 [-0.033, 0.123] | 0.092 (12/130) | 0.023 (3/130) |
| Variable, best repetition partial | 66 | 0.094 | 0.090 | 0.003 [-0.077, 0.082] | 0.092 (12/130) | 0.077 (10/130) |
| Variable, no repetition matches | 66 | 0.036 | 0.077 | -0.041 [-0.101, 0.011] | 0.046 (6/130) | 0.069 (9/130) |
| Variable, every answer full | 66 | 0.043 | 0.015 | 0.028 [-0.021, 0.076] | 0.046 (6/130) | 0.008 (1/130) |
| Variable, some answers full | 66 | 0.047 | 0.030 | 0.017 [-0.046, 0.079] | 0.046 (6/130) | 0.015 (2/130) |
| Variable, no answer full | 66 | 0.130 | 0.168 | -0.038 [-0.128, 0.046] | 0.138 (18/130) | 0.146 (19/130) |
| Variable, full and empty answers both present | 66 | 0.003 | 0.000 | 0.003 [0.000, 0.009] | 0.008 (1/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 12 | 0.183 | 0.000 | 0.183 [0.058, 0.362] | 0.277 (83/300) | 0.105 (23/220) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.015 | 0.063 | -0.048 [-0.066, -0.032] | 0.006 (10/1679) | 0.051 (86/1679) |
| Invariant, full | 106 | 0.707 | 0.658 | 0.049 [0.025, 0.073] | 0.721 (1210/1679) | 0.672 (1128/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.004 | -0.000 [-0.005, 0.004] | 0.003 (5/1679) | 0.004 (6/1679) |
| Invariant, partial | 106 | 0.021 | 0.024 | -0.004 [-0.009, 0.001] | 0.021 (36/1679) | 0.026 (44/1679) |
| Invariant, partial with additional items | 106 | 0.018 | 0.017 | 0.002 [-0.005, 0.008] | 0.017 (28/1679) | 0.016 (27/1679) |
| Invariant, non-empty without match | 106 | 0.113 | 0.126 | -0.013 [-0.030, 0.003] | 0.113 (190/1679) | 0.125 (210/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.085 | 0.075 | 0.010 [-0.012, 0.031] | 0.079 (133/1679) | 0.072 (121/1679) |
| Variable, best repetition partial | 106 | 0.019 | 0.017 | 0.002 [-0.004, 0.008] | 0.022 (37/1679) | 0.019 (32/1679) |
| Variable, no repetition matches | 106 | 0.018 | 0.016 | 0.003 [-0.005, 0.010] | 0.018 (30/1679) | 0.015 (25/1679) |
| Variable, every answer full | 106 | 0.013 | 0.018 | -0.005 [-0.014, 0.004] | 0.013 (21/1679) | 0.015 (25/1679) |
| Variable, some answers full | 106 | 0.072 | 0.058 | 0.015 [-0.005, 0.034] | 0.067 (112/1679) | 0.057 (96/1679) |
| Variable, no answer full | 106 | 0.037 | 0.033 | 0.005 [-0.005, 0.015] | 0.040 (67/1679) | 0.034 (57/1679) |
| Variable, full and empty answers both present | 106 | 0.007 | 0.008 | -0.001 [-0.008, 0.007] | 0.007 (12/1679) | 0.008 (14/1679) |
| Full answers / answers of variable pairs | 66 | 0.397 | 0.422 | -0.026 [-0.114, 0.065] | 0.394 (788/2000) | 0.416 (741/1780) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.015 | 0.063 | -0.048 [-0.066, -0.032] | 0.006 (10/1679) | 0.051 (86/1679) |
| Invariant, full | 106 | 0.778 | 0.736 | 0.042 [0.016, 0.069] | 0.793 (1332/1679) | 0.750 (1259/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.001 [-0.007, 0.003] | 0.003 (5/1679) | 0.005 (8/1679) |
| Invariant, partial | 106 | 0.024 | 0.028 | -0.004 [-0.009, 0.001] | 0.024 (40/1679) | 0.029 (48/1679) |
| Invariant, partial with additional items | 106 | 0.013 | 0.011 | 0.001 [-0.005, 0.007] | 0.013 (21/1679) | 0.013 (21/1679) |
| Invariant, non-empty without match | 106 | 0.045 | 0.049 | -0.004 [-0.019, 0.009] | 0.042 (71/1679) | 0.047 (79/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.095 | 0.086 | 0.009 [-0.013, 0.031] | 0.089 (150/1679) | 0.082 (137/1679) |
| Variable, best repetition partial | 106 | 0.017 | 0.016 | 0.002 [-0.005, 0.008] | 0.020 (33/1679) | 0.017 (29/1679) |
| Variable, no repetition matches | 106 | 0.010 | 0.006 | 0.004 [-0.001, 0.009] | 0.010 (17/1679) | 0.007 (12/1679) |
| Variable, every answer full | 106 | 0.063 | 0.055 | 0.008 [-0.009, 0.025] | 0.061 (102/1679) | 0.052 (87/1679) |
| Variable, some answers full | 106 | 0.033 | 0.032 | 0.001 [-0.014, 0.016] | 0.029 (48/1679) | 0.030 (50/1679) |
| Variable, no answer full | 106 | 0.027 | 0.022 | 0.005 [-0.003, 0.014] | 0.030 (50/1679) | 0.024 (41/1679) |
| Variable, full and empty answers both present | 106 | 0.007 | 0.012 | -0.004 [-0.014, 0.005] | 0.007 (12/1679) | 0.011 (19/1679) |
| Full answers / answers of variable pairs | 66 | 0.595 | 0.677 | -0.082 [-0.170, 0.012] | 0.625 (1251/2000) | 0.656 (1167/1780) |

#### Unlabelled pairs (1101), no judgment of correctness

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.585 | 0.646 | -0.061 [-0.097, -0.027] | 0.613 (675/1101) | 0.709 (781/1101) |
| Invariant, non-empty | 108 | 0.205 | 0.156 | 0.049 [0.019, 0.081] | 0.213 (234/1101) | 0.155 (171/1101) |
| Variable, every answer non-empty | 108 | 0.105 | 0.099 | 0.006 [-0.019, 0.030] | 0.078 (86/1101) | 0.057 (63/1101) |
| Variable, empty and non-empty | 108 | 0.105 | 0.099 | 0.006 [-0.023, 0.034] | 0.096 (106/1101) | 0.078 (86/1101) |

### single against B

#### Labelled pairs, all (1707), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.023 | 0.065 | -0.042 [-0.060, -0.026] | 0.015 (26/1707) | 0.054 (92/1707) |
| Invariant, full | 106 | 0.698 | 0.656 | 0.041 [0.015, 0.069] | 0.710 (1212/1707) | 0.670 (1144/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.004 | -0.001 [-0.005, 0.004] | 0.003 (5/1707) | 0.004 (7/1707) |
| Invariant, partial | 106 | 0.020 | 0.026 | -0.006 [-0.010, -0.001] | 0.021 (36/1707) | 0.027 (46/1707) |
| Invariant, partial with additional items | 106 | 0.018 | 0.013 | 0.005 [-0.001, 0.013] | 0.016 (28/1707) | 0.013 (23/1707) |
| Invariant, non-empty without match | 106 | 0.114 | 0.131 | -0.017 [-0.035, -0.001] | 0.114 (195/1707) | 0.129 (220/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.086 | 0.072 | 0.014 [-0.008, 0.034] | 0.080 (136/1707) | 0.068 (116/1707) |
| Variable, best repetition partial | 106 | 0.019 | 0.016 | 0.003 [-0.002, 0.007] | 0.022 (37/1707) | 0.018 (30/1707) |
| Variable, no repetition matches | 106 | 0.019 | 0.016 | 0.003 [-0.004, 0.010] | 0.019 (32/1707) | 0.017 (29/1707) |
| Variable, every answer full | 106 | 0.013 | 0.011 | 0.002 [-0.005, 0.010] | 0.012 (21/1707) | 0.009 (15/1707) |
| Variable, some answers full | 106 | 0.073 | 0.061 | 0.011 [-0.008, 0.030] | 0.067 (115/1707) | 0.059 (101/1707) |
| Variable, no answer full | 106 | 0.038 | 0.032 | 0.006 [-0.003, 0.015] | 0.040 (69/1707) | 0.035 (59/1707) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.012 | -0.004 [-0.013, 0.005] | 0.008 (13/1707) | 0.012 (20/1707) |
| Full answers / answers of variable pairs | 69 | 0.385 | 0.338 | 0.047 [-0.049, 0.139] | 0.394 (807/2050) | 0.371 (649/1750) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 69 | 21 | 16 | 7 | 5 | 6 | 10 | 6 | 25 | 19 | 21 | 205 |
| B | 59 | 18 | 14 | 9 | 7 | 7 | 11 | 3 | 12 | 20 | 15 | 175 |

#### Labelled pairs, all (1707), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.023 | 0.065 | -0.042 [-0.060, -0.026] | 0.015 (26/1707) | 0.054 (92/1707) |
| Invariant, full | 106 | 0.767 | 0.734 | 0.033 [0.005, 0.062] | 0.781 (1334/1707) | 0.748 (1277/1707) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.002 [-0.006, 0.003] | 0.003 (5/1707) | 0.005 (9/1707) |
| Invariant, partial | 106 | 0.024 | 0.027 | -0.004 [-0.010, 0.003] | 0.023 (40/1707) | 0.029 (49/1707) |
| Invariant, partial with additional items | 106 | 0.013 | 0.010 | 0.003 [-0.003, 0.009] | 0.012 (21/1707) | 0.011 (18/1707) |
| Invariant, non-empty without match | 106 | 0.046 | 0.054 | -0.008 [-0.022, 0.004] | 0.045 (76/1707) | 0.051 (87/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.095 | 0.082 | 0.014 [-0.008, 0.035] | 0.090 (153/1707) | 0.077 (131/1707) |
| Variable, best repetition partial | 106 | 0.017 | 0.014 | 0.003 [-0.003, 0.009] | 0.019 (33/1707) | 0.016 (27/1707) |
| Variable, no repetition matches | 106 | 0.011 | 0.009 | 0.002 [-0.003, 0.008] | 0.011 (19/1707) | 0.010 (17/1707) |
| Variable, every answer full | 106 | 0.061 | 0.044 | 0.017 [0.001, 0.033] | 0.060 (102/1707) | 0.042 (71/1707) |
| Variable, some answers full | 106 | 0.034 | 0.038 | -0.004 [-0.020, 0.012] | 0.030 (51/1707) | 0.035 (60/1707) |
| Variable, no answer full | 106 | 0.028 | 0.022 | 0.006 [-0.003, 0.015] | 0.030 (52/1707) | 0.026 (44/1707) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.015 | -0.007 [-0.018, 0.003] | 0.008 (13/1707) | 0.015 (25/1707) |
| Full answers / answers of variable pairs | 69 | 0.610 | 0.598 | 0.011 [-0.085, 0.102] | 0.620 (1270/2050) | 0.609 (1065/1750) |

#### Covered pairs (1568), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.020 | 0.032 | -0.012 [-0.023, -0.003] | 0.012 (19/1568) | 0.023 (36/1568) |
| Invariant, full | 106 | 0.721 | 0.710 | 0.010 [-0.013, 0.034] | 0.737 (1156/1568) | 0.726 (1139/1568) |
| Invariant, full with additional items | 106 | 0.004 | 0.004 | -0.001 [-0.006, 0.004] | 0.003 (5/1568) | 0.004 (7/1568) |
| Invariant, partial | 106 | 0.015 | 0.018 | -0.003 [-0.007, 0.001] | 0.015 (24/1568) | 0.018 (29/1568) |
| Invariant, partial with additional items | 106 | 0.014 | 0.008 | 0.006 [0.001, 0.012] | 0.013 (20/1568) | 0.009 (14/1568) |
| Invariant, non-empty without match | 106 | 0.112 | 0.127 | -0.015 [-0.031, 0.001] | 0.110 (172/1568) | 0.125 (196/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.088 | 0.079 | 0.008 [-0.015, 0.031] | 0.082 (128/1568) | 0.073 (114/1568) |
| Variable, best repetition partial | 106 | 0.010 | 0.009 | 0.002 [-0.002, 0.006] | 0.012 (19/1568) | 0.010 (15/1568) |
| Variable, no repetition matches | 106 | 0.017 | 0.012 | 0.005 [-0.004, 0.013] | 0.016 (25/1568) | 0.011 (18/1568) |
| Variable, every answer full | 106 | 0.014 | 0.011 | 0.003 [-0.006, 0.012] | 0.013 (20/1568) | 0.009 (14/1568) |
| Variable, some answers full | 106 | 0.073 | 0.068 | 0.005 [-0.016, 0.026] | 0.069 (108/1568) | 0.064 (100/1568) |
| Variable, no answer full | 106 | 0.027 | 0.021 | 0.007 [-0.003, 0.015] | 0.028 (44/1568) | 0.021 (33/1568) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.015 | -0.007 [-0.019, 0.004] | 0.008 (12/1568) | 0.013 (20/1568) |
| Full answers / answers of variable pairs | 58 | 0.392 | 0.392 | 0.000 [-0.094, 0.096] | 0.440 (757/1720) | 0.429 (631/1470) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 44 | 19 | 16 | 6 | 5 | 6 | 10 | 6 | 24 | 16 | 20 | 172 |
| B | 33 | 18 | 14 | 9 | 7 | 7 | 11 | 3 | 11 | 20 | 14 | 147 |

#### Covered pairs (1568), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.020 | 0.032 | -0.012 [-0.023, -0.003] | 0.012 (19/1568) | 0.023 (36/1568) |
| Invariant, full | 106 | 0.793 | 0.792 | 0.000 [-0.024, 0.025] | 0.810 (1270/1568) | 0.808 (1267/1568) |
| Invariant, full with additional items | 106 | 0.004 | 0.005 | -0.002 [-0.007, 0.003] | 0.003 (5/1568) | 0.006 (9/1568) |
| Invariant, partial | 106 | 0.017 | 0.018 | -0.002 [-0.007, 0.004] | 0.016 (25/1568) | 0.019 (30/1568) |
| Invariant, partial with additional items | 106 | 0.011 | 0.007 | 0.004 [-0.000, 0.009] | 0.011 (17/1568) | 0.008 (12/1568) |
| Invariant, non-empty without match | 106 | 0.041 | 0.045 | -0.004 [-0.015, 0.007] | 0.038 (60/1568) | 0.043 (67/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.096 | 0.090 | 0.006 [-0.018, 0.029] | 0.090 (141/1568) | 0.082 (129/1568) |
| Variable, best repetition partial | 106 | 0.010 | 0.006 | 0.004 [-0.000, 0.009] | 0.011 (18/1568) | 0.008 (12/1568) |
| Variable, no repetition matches | 106 | 0.009 | 0.004 | 0.005 [-0.001, 0.011] | 0.008 (13/1568) | 0.004 (6/1568) |
| Variable, every answer full | 106 | 0.062 | 0.048 | 0.014 [-0.004, 0.032] | 0.061 (96/1568) | 0.045 (70/1568) |
| Variable, some answers full | 106 | 0.034 | 0.042 | -0.008 [-0.028, 0.010] | 0.029 (45/1568) | 0.038 (59/1568) |
| Variable, no answer full | 106 | 0.019 | 0.010 | 0.009 [0.002, 0.017] | 0.020 (31/1568) | 0.011 (18/1568) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.018 | -0.010 [-0.024, 0.001] | 0.008 (12/1568) | 0.016 (25/1568) |
| Full answers / answers of variable pairs | 58 | 0.656 | 0.716 | -0.060 [-0.149, 0.026] | 0.690 (1187/1720) | 0.712 (1047/1470) |

#### Missed pairs (139), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 68 | 0.062 | 0.325 | -0.262 [-0.365, -0.167] | 0.050 (7/139) | 0.403 (56/139) |
| Invariant, full | 68 | 0.392 | 0.056 | 0.336 [0.241, 0.438] | 0.403 (56/139) | 0.036 (5/139) |
| Invariant, full with additional items | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Invariant, partial | 68 | 0.105 | 0.151 | -0.047 [-0.096, -0.007] | 0.086 (12/139) | 0.122 (17/139) |
| Invariant, partial with additional items | 68 | 0.076 | 0.068 | 0.008 [-0.044, 0.062] | 0.058 (8/139) | 0.065 (9/139) |
| Invariant, non-empty without match | 68 | 0.137 | 0.171 | -0.034 [-0.105, 0.034] | 0.165 (23/139) | 0.173 (24/139) |
| Invariant, category not constant | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Variable, best repetition full | 68 | 0.046 | 0.029 | 0.017 [-0.041, 0.072] | 0.058 (8/139) | 0.014 (2/139) |
| Variable, best repetition partial | 68 | 0.139 | 0.112 | 0.027 [-0.029, 0.081] | 0.129 (18/139) | 0.108 (15/139) |
| Variable, no repetition matches | 68 | 0.042 | 0.087 | -0.045 [-0.108, 0.012] | 0.050 (7/139) | 0.079 (11/139) |
| Variable, every answer full | 68 | 0.003 | 0.015 | -0.012 [-0.044, 0.009] | 0.007 (1/139) | 0.007 (1/139) |
| Variable, some answers full | 68 | 0.043 | 0.015 | 0.029 [-0.018, 0.077] | 0.050 (7/139) | 0.007 (1/139) |
| Variable, no answer full | 68 | 0.181 | 0.199 | -0.018 [-0.094, 0.054] | 0.180 (25/139) | 0.187 (26/139) |
| Variable, full and empty answers both present | 68 | 0.003 | 0.000 | 0.003 [0.000, 0.009] | 0.007 (1/139) | 0.000 (0/139) |
| Full answers / answers of variable pairs | 15 | 0.033 | 0.000 | 0.033 [0.000, 0.080] | 0.152 (50/330) | 0.064 (18/280) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 25 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 3 | 1 | 33 |
| B | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 28 |

#### Missed pairs (139), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 68 | 0.062 | 0.325 | -0.262 [-0.365, -0.167] | 0.050 (7/139) | 0.403 (56/139) |
| Invariant, full | 68 | 0.444 | 0.115 | 0.329 [0.226, 0.434] | 0.460 (64/139) | 0.072 (10/139) |
| Invariant, full with additional items | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Invariant, partial | 68 | 0.132 | 0.161 | -0.030 [-0.084, 0.022] | 0.108 (15/139) | 0.137 (19/139) |
| Invariant, partial with additional items | 68 | 0.034 | 0.043 | -0.009 [-0.053, 0.035] | 0.029 (4/139) | 0.043 (6/139) |
| Invariant, non-empty without match | 68 | 0.100 | 0.127 | -0.027 [-0.086, 0.029] | 0.115 (16/139) | 0.144 (20/139) |
| Invariant, category not constant | 68 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/139) | 0.000 (0/139) |
| Variable, best repetition full | 68 | 0.088 | 0.029 | 0.058 [-0.013, 0.128] | 0.086 (12/139) | 0.014 (2/139) |
| Variable, best repetition partial | 68 | 0.105 | 0.112 | -0.007 [-0.081, 0.059] | 0.108 (15/139) | 0.108 (15/139) |
| Variable, no repetition matches | 68 | 0.035 | 0.087 | -0.052 [-0.114, 0.002] | 0.043 (6/139) | 0.079 (11/139) |
| Variable, every answer full | 68 | 0.042 | 0.015 | 0.027 [-0.022, 0.074] | 0.043 (6/139) | 0.007 (1/139) |
| Variable, some answers full | 68 | 0.046 | 0.015 | 0.031 [-0.018, 0.090] | 0.043 (6/139) | 0.007 (1/139) |
| Variable, no answer full | 68 | 0.139 | 0.199 | -0.059 [-0.142, 0.020] | 0.151 (21/139) | 0.187 (26/139) |
| Variable, full and empty answers both present | 68 | 0.003 | 0.000 | 0.003 [0.000, 0.009] | 0.007 (1/139) | 0.000 (0/139) |
| Full answers / answers of variable pairs | 15 | 0.080 | 0.000 | 0.080 [0.027, 0.137] | 0.252 (83/330) | 0.064 (18/280) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), strict criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.015 | 0.063 | -0.048 [-0.066, -0.033] | 0.006 (10/1679) | 0.051 (86/1679) |
| Invariant, full | 106 | 0.707 | 0.662 | 0.045 [0.019, 0.071] | 0.721 (1210/1679) | 0.677 (1136/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.004 | -0.001 [-0.006, 0.004] | 0.003 (5/1679) | 0.004 (7/1679) |
| Invariant, partial | 106 | 0.021 | 0.026 | -0.006 [-0.011, -0.001] | 0.021 (36/1679) | 0.027 (46/1679) |
| Invariant, partial with additional items | 106 | 0.018 | 0.013 | 0.005 [-0.001, 0.013] | 0.017 (28/1679) | 0.014 (23/1679) |
| Invariant, non-empty without match | 106 | 0.113 | 0.131 | -0.018 [-0.035, -0.001] | 0.113 (190/1679) | 0.129 (216/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.085 | 0.070 | 0.015 [-0.005, 0.035] | 0.079 (133/1679) | 0.066 (110/1679) |
| Variable, best repetition partial | 106 | 0.019 | 0.016 | 0.003 [-0.002, 0.007] | 0.022 (37/1679) | 0.018 (30/1679) |
| Variable, no repetition matches | 106 | 0.018 | 0.014 | 0.004 [-0.003, 0.011] | 0.018 (30/1679) | 0.015 (25/1679) |
| Variable, every answer full | 106 | 0.013 | 0.011 | 0.002 [-0.005, 0.010] | 0.013 (21/1679) | 0.009 (15/1679) |
| Variable, some answers full | 106 | 0.072 | 0.059 | 0.013 [-0.006, 0.031] | 0.067 (112/1679) | 0.057 (95/1679) |
| Variable, no answer full | 106 | 0.037 | 0.031 | 0.007 [-0.002, 0.016] | 0.040 (67/1679) | 0.033 (55/1679) |
| Variable, full and empty answers both present | 106 | 0.007 | 0.010 | -0.002 [-0.011, 0.006] | 0.007 (12/1679) | 0.010 (16/1679) |
| Full answers / answers of variable pairs | 64 | 0.362 | 0.343 | 0.019 [-0.067, 0.106] | 0.394 (788/2000) | 0.379 (625/1650) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), lenient criterion

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.015 | 0.063 | -0.048 [-0.066, -0.033] | 0.006 (10/1679) | 0.051 (86/1679) |
| Invariant, full | 106 | 0.778 | 0.741 | 0.037 [0.010, 0.065] | 0.793 (1332/1679) | 0.755 (1268/1679) |
| Invariant, full with additional items | 106 | 0.003 | 0.005 | -0.002 [-0.007, 0.003] | 0.003 (5/1679) | 0.005 (9/1679) |
| Invariant, partial | 106 | 0.024 | 0.028 | -0.004 [-0.010, 0.003] | 0.024 (40/1679) | 0.029 (49/1679) |
| Invariant, partial with additional items | 106 | 0.013 | 0.010 | 0.003 [-0.003, 0.009] | 0.013 (21/1679) | 0.011 (18/1679) |
| Invariant, non-empty without match | 106 | 0.045 | 0.053 | -0.009 [-0.023, 0.004] | 0.042 (71/1679) | 0.050 (84/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.095 | 0.080 | 0.015 [-0.006, 0.036] | 0.089 (150/1679) | 0.074 (125/1679) |
| Variable, best repetition partial | 106 | 0.017 | 0.014 | 0.003 [-0.003, 0.009] | 0.020 (33/1679) | 0.016 (27/1679) |
| Variable, no repetition matches | 106 | 0.010 | 0.007 | 0.004 [-0.002, 0.009] | 0.010 (17/1679) | 0.008 (13/1679) |
| Variable, every answer full | 106 | 0.063 | 0.045 | 0.017 [0.001, 0.034] | 0.061 (102/1679) | 0.042 (71/1679) |
| Variable, some answers full | 106 | 0.033 | 0.035 | -0.002 [-0.018, 0.013] | 0.029 (48/1679) | 0.032 (54/1679) |
| Variable, no answer full | 106 | 0.027 | 0.020 | 0.007 [-0.001, 0.016] | 0.030 (50/1679) | 0.024 (40/1679) |
| Variable, full and empty answers both present | 106 | 0.007 | 0.013 | -0.006 [-0.017, 0.004] | 0.007 (12/1679) | 0.013 (21/1679) |
| Full answers / answers of variable pairs | 64 | 0.593 | 0.625 | -0.032 [-0.122, 0.060] | 0.625 (1251/2000) | 0.630 (1039/1650) |

#### Unlabelled pairs (1101), no judgment of correctness

| Category | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.585 | 0.615 | -0.030 [-0.067, 0.005] | 0.613 (675/1101) | 0.673 (741/1101) |
| Invariant, non-empty | 108 | 0.205 | 0.173 | 0.032 [0.002, 0.061] | 0.213 (234/1101) | 0.167 (184/1101) |
| Variable, every answer non-empty | 108 | 0.105 | 0.113 | -0.008 [-0.036, 0.019] | 0.078 (86/1101) | 0.071 (78/1101) |
| Variable, empty and non-empty | 108 | 0.105 | 0.099 | 0.006 [-0.022, 0.034] | 0.096 (106/1101) | 0.089 (98/1101) |

### A against B

#### Labelled pairs, all (classes of A and B together) (1707), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.068 | 0.065 | 0.003 [-0.002, 0.007] | 0.057 (98/1707) | 0.054 (92/1707) |
| Invariant, full | 106 | 0.651 | 0.656 | -0.005 [-0.016, 0.006] | 0.664 (1133/1707) | 0.670 (1144/1707) |
| Invariant, full with additional items | 106 | 0.004 | 0.004 | -0.000 [-0.003, 0.002] | 0.004 (6/1707) | 0.004 (7/1707) |
| Invariant, partial | 106 | 0.024 | 0.026 | -0.002 [-0.006, 0.002] | 0.026 (44/1707) | 0.027 (46/1707) |
| Invariant, partial with additional items | 106 | 0.017 | 0.013 | 0.004 [-0.001, 0.009] | 0.016 (27/1707) | 0.013 (23/1707) |
| Invariant, non-empty without match | 106 | 0.127 | 0.131 | -0.004 [-0.012, 0.004] | 0.127 (216/1707) | 0.129 (220/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.075 | 0.072 | 0.003 [-0.009, 0.017] | 0.072 (123/1707) | 0.068 (116/1707) |
| Variable, best repetition partial | 106 | 0.017 | 0.016 | 0.001 [-0.006, 0.007] | 0.019 (32/1707) | 0.018 (30/1707) |
| Variable, no repetition matches | 106 | 0.017 | 0.016 | 0.001 [-0.004, 0.006] | 0.016 (28/1707) | 0.017 (29/1707) |
| Variable, every answer full | 106 | 0.018 | 0.011 | 0.007 [0.000, 0.015] | 0.015 (25/1707) | 0.009 (15/1707) |
| Variable, some answers full | 106 | 0.058 | 0.061 | -0.004 [-0.015, 0.008] | 0.057 (98/1707) | 0.059 (101/1707) |
| Variable, no answer full | 106 | 0.034 | 0.032 | 0.002 [-0.007, 0.010] | 0.035 (60/1707) | 0.035 (59/1707) |
| Variable, full and empty answers both present | 106 | 0.009 | 0.012 | -0.002 [-0.009, 0.004] | 0.009 (16/1707) | 0.012 (20/1707) |
| Full answers / answers of variable pairs | 70 | 0.382 | 0.349 | 0.032 [-0.045, 0.115] | 0.410 (751/1830) | 0.371 (649/1750) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 60 | 16 | 11 | 6 | 11 | 7 | 8 | 12 | 9 | 18 | 25 | 183 |
| B | 59 | 18 | 14 | 9 | 7 | 7 | 11 | 3 | 12 | 20 | 15 | 175 |

#### Labelled pairs, all (classes of A and B together) (1707), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.068 | 0.065 | 0.003 [-0.002, 0.007] | 0.057 (98/1707) | 0.054 (92/1707) |
| Invariant, full | 106 | 0.728 | 0.734 | -0.006 [-0.017, 0.005] | 0.740 (1264/1707) | 0.748 (1277/1707) |
| Invariant, full with additional items | 106 | 0.005 | 0.005 | -0.000 [-0.003, 0.003] | 0.005 (8/1707) | 0.005 (9/1707) |
| Invariant, partial | 106 | 0.027 | 0.027 | 0.000 [-0.005, 0.006] | 0.028 (48/1707) | 0.029 (49/1707) |
| Invariant, partial with additional items | 106 | 0.011 | 0.010 | 0.002 [-0.001, 0.005] | 0.012 (21/1707) | 0.011 (18/1707) |
| Invariant, non-empty without match | 106 | 0.051 | 0.054 | -0.003 [-0.008, 0.002] | 0.050 (85/1707) | 0.051 (87/1707) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1707) | 0.000 (0/1707) |
| Variable, best repetition full | 106 | 0.086 | 0.082 | 0.004 [-0.008, 0.016] | 0.081 (139/1707) | 0.077 (131/1707) |
| Variable, best repetition partial | 106 | 0.015 | 0.014 | 0.002 [-0.003, 0.007] | 0.017 (29/1707) | 0.016 (27/1707) |
| Variable, no repetition matches | 106 | 0.008 | 0.009 | -0.001 [-0.004, 0.003] | 0.009 (15/1707) | 0.010 (17/1707) |
| Variable, every answer full | 106 | 0.053 | 0.044 | 0.009 [-0.002, 0.021] | 0.051 (87/1707) | 0.042 (71/1707) |
| Variable, some answers full | 106 | 0.032 | 0.038 | -0.005 [-0.015, 0.005] | 0.030 (52/1707) | 0.035 (60/1707) |
| Variable, no answer full | 106 | 0.023 | 0.022 | 0.001 [-0.005, 0.007] | 0.026 (44/1707) | 0.026 (44/1707) |
| Variable, full and empty answers both present | 106 | 0.012 | 0.015 | -0.002 [-0.009, 0.004] | 0.012 (21/1707) | 0.015 (25/1707) |
| Full answers / answers of variable pairs | 70 | 0.625 | 0.610 | 0.014 [-0.060, 0.088] | 0.643 (1177/1830) | 0.609 (1065/1750) |

#### Covered pairs, same class in A and B (1568), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.035 | 0.032 | 0.003 [-0.001, 0.007] | 0.027 (43/1568) | 0.023 (36/1568) |
| Invariant, full | 106 | 0.703 | 0.710 | -0.007 [-0.018, 0.005] | 0.717 (1124/1568) | 0.726 (1139/1568) |
| Invariant, full with additional items | 106 | 0.004 | 0.004 | -0.000 [-0.003, 0.003] | 0.004 (6/1568) | 0.004 (7/1568) |
| Invariant, partial | 106 | 0.017 | 0.018 | -0.001 [-0.005, 0.003] | 0.018 (28/1568) | 0.018 (29/1568) |
| Invariant, partial with additional items | 106 | 0.012 | 0.008 | 0.004 [0.000, 0.008] | 0.011 (18/1568) | 0.009 (14/1568) |
| Invariant, non-empty without match | 106 | 0.124 | 0.127 | -0.003 [-0.011, 0.005] | 0.122 (192/1568) | 0.125 (196/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.083 | 0.079 | 0.003 [-0.011, 0.017] | 0.078 (122/1568) | 0.073 (114/1568) |
| Variable, best repetition partial | 106 | 0.009 | 0.009 | 0.000 [-0.005, 0.005] | 0.011 (17/1568) | 0.010 (15/1568) |
| Variable, no repetition matches | 106 | 0.013 | 0.012 | 0.001 [-0.005, 0.007] | 0.011 (18/1568) | 0.011 (18/1568) |
| Variable, every answer full | 106 | 0.020 | 0.011 | 0.009 [0.002, 0.017] | 0.016 (25/1568) | 0.009 (14/1568) |
| Variable, some answers full | 106 | 0.063 | 0.068 | -0.005 [-0.019, 0.007] | 0.062 (97/1568) | 0.064 (100/1568) |
| Variable, no answer full | 106 | 0.022 | 0.021 | 0.002 [-0.006, 0.009] | 0.022 (35/1568) | 0.021 (33/1568) |
| Variable, full and empty answers both present | 106 | 0.011 | 0.015 | -0.003 [-0.012, 0.004] | 0.010 (16/1568) | 0.013 (20/1568) |
| Full answers / answers of variable pairs | 62 | 0.444 | 0.398 | 0.046 [-0.032, 0.126] | 0.476 (747/1570) | 0.429 (631/1470) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 35 | 16 | 11 | 6 | 10 | 7 | 8 | 12 | 9 | 18 | 25 | 157 |
| B | 33 | 18 | 14 | 9 | 7 | 7 | 11 | 3 | 11 | 20 | 14 | 147 |

#### Covered pairs, same class in A and B (1568), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.035 | 0.032 | 0.003 [-0.001, 0.007] | 0.027 (43/1568) | 0.023 (36/1568) |
| Invariant, full | 106 | 0.786 | 0.792 | -0.007 [-0.018, 0.006] | 0.798 (1252/1568) | 0.808 (1267/1568) |
| Invariant, full with additional items | 106 | 0.005 | 0.005 | -0.000 [-0.003, 0.003] | 0.005 (8/1568) | 0.006 (9/1568) |
| Invariant, partial | 106 | 0.018 | 0.018 | -0.000 [-0.005, 0.005] | 0.018 (29/1568) | 0.019 (30/1568) |
| Invariant, partial with additional items | 106 | 0.009 | 0.007 | 0.002 [-0.001, 0.005] | 0.010 (15/1568) | 0.008 (12/1568) |
| Invariant, non-empty without match | 106 | 0.042 | 0.045 | -0.003 [-0.008, 0.002] | 0.041 (64/1568) | 0.043 (67/1568) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1568) | 0.000 (0/1568) |
| Variable, best repetition full | 106 | 0.093 | 0.090 | 0.003 [-0.010, 0.016] | 0.087 (136/1568) | 0.082 (129/1568) |
| Variable, best repetition partial | 106 | 0.008 | 0.006 | 0.002 [-0.002, 0.006] | 0.010 (15/1568) | 0.008 (12/1568) |
| Variable, no repetition matches | 106 | 0.004 | 0.004 | 0.000 [-0.003, 0.004] | 0.004 (6/1568) | 0.004 (6/1568) |
| Variable, every answer full | 106 | 0.057 | 0.048 | 0.009 [-0.003, 0.022] | 0.055 (86/1568) | 0.045 (70/1568) |
| Variable, some answers full | 106 | 0.036 | 0.042 | -0.007 [-0.018, 0.005] | 0.032 (50/1568) | 0.038 (59/1568) |
| Variable, no answer full | 106 | 0.012 | 0.010 | 0.002 [-0.003, 0.007] | 0.013 (21/1568) | 0.011 (18/1568) |
| Variable, full and empty answers both present | 106 | 0.015 | 0.018 | -0.003 [-0.012, 0.004] | 0.013 (21/1568) | 0.016 (25/1568) |
| Full answers / answers of variable pairs | 62 | 0.720 | 0.713 | 0.008 [-0.064, 0.080] | 0.735 (1154/1570) | 0.712 (1047/1470) |

#### Missed pairs, same class in A and B (130), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.320 | 0.338 | -0.018 [-0.068, 0.024] | 0.415 (54/130) | 0.423 (55/130) |
| Invariant, full | 66 | 0.096 | 0.066 | 0.030 [0.000, 0.076] | 0.054 (7/130) | 0.038 (5/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.121 | 0.151 | -0.030 [-0.078, 0.006] | 0.108 (14/130) | 0.115 (15/130) |
| Invariant, partial with additional items | 66 | 0.070 | 0.063 | 0.008 [-0.036, 0.053] | 0.069 (9/130) | 0.062 (8/130) |
| Invariant, non-empty without match | 66 | 0.180 | 0.169 | 0.011 [-0.042, 0.064] | 0.185 (24/130) | 0.177 (23/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.015 | 0.030 | -0.015 [-0.076, 0.030] | 0.008 (1/130) | 0.015 (2/130) |
| Variable, best repetition partial | 66 | 0.106 | 0.098 | 0.007 [-0.047, 0.066] | 0.085 (11/130) | 0.092 (12/130) |
| Variable, no repetition matches | 66 | 0.092 | 0.085 | 0.008 [-0.061, 0.076] | 0.077 (10/130) | 0.077 (10/130) |
| Variable, every answer full | 66 | 0.000 | 0.015 | -0.015 [-0.045, 0.000] | 0.000 (0/130) | 0.008 (1/130) |
| Variable, some answers full | 66 | 0.015 | 0.015 | 0.000 [-0.045, 0.045] | 0.008 (1/130) | 0.008 (1/130) |
| Variable, no answer full | 66 | 0.198 | 0.183 | 0.015 [-0.071, 0.104] | 0.162 (21/130) | 0.169 (22/130) |
| Variable, full and empty answers both present | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 13 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.018 (4/220) | 0.075 (18/240) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 21 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 22 |
| B | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 24 |

#### Missed pairs, same class in A and B (130), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 66 | 0.320 | 0.338 | -0.018 [-0.068, 0.024] | 0.415 (54/130) | 0.423 (55/130) |
| Invariant, full | 66 | 0.126 | 0.126 | 0.000 [-0.061, 0.061] | 0.077 (10/130) | 0.077 (10/130) |
| Invariant, full with additional items | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Invariant, partial | 66 | 0.146 | 0.161 | -0.015 [-0.071, 0.036] | 0.131 (17/130) | 0.131 (17/130) |
| Invariant, partial with additional items | 66 | 0.045 | 0.037 | 0.008 [-0.006, 0.026] | 0.046 (6/130) | 0.038 (5/130) |
| Invariant, non-empty without match | 66 | 0.150 | 0.124 | 0.026 [-0.012, 0.076] | 0.162 (21/130) | 0.146 (19/130) |
| Invariant, category not constant | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Variable, best repetition full | 66 | 0.045 | 0.030 | 0.015 [-0.045, 0.076] | 0.023 (3/130) | 0.015 (2/130) |
| Variable, best repetition partial | 66 | 0.090 | 0.098 | -0.008 [-0.056, 0.042] | 0.077 (10/130) | 0.092 (12/130) |
| Variable, no repetition matches | 66 | 0.077 | 0.085 | -0.008 [-0.068, 0.053] | 0.069 (9/130) | 0.077 (10/130) |
| Variable, every answer full | 66 | 0.015 | 0.015 | 0.000 [-0.045, 0.045] | 0.008 (1/130) | 0.008 (1/130) |
| Variable, some answers full | 66 | 0.030 | 0.015 | 0.015 [-0.030, 0.061] | 0.015 (2/130) | 0.008 (1/130) |
| Variable, no answer full | 66 | 0.168 | 0.183 | -0.015 [-0.092, 0.062] | 0.146 (19/130) | 0.169 (22/130) |
| Variable, full and empty answers both present | 66 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/130) | 0.000 (0/130) |
| Full answers / answers of variable pairs | 13 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.105 (23/220) | 0.075 (18/240) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), strict criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.063 | 0.063 | -0.000 [-0.003, 0.003] | 0.051 (86/1679) | 0.051 (86/1679) |
| Invariant, full | 106 | 0.658 | 0.662 | -0.004 [-0.015, 0.007] | 0.672 (1128/1679) | 0.677 (1136/1679) |
| Invariant, full with additional items | 106 | 0.004 | 0.004 | -0.000 [-0.003, 0.002] | 0.004 (6/1679) | 0.004 (7/1679) |
| Invariant, partial | 106 | 0.024 | 0.026 | -0.002 [-0.006, 0.002] | 0.026 (44/1679) | 0.027 (46/1679) |
| Invariant, partial with additional items | 106 | 0.017 | 0.013 | 0.004 [-0.001, 0.009] | 0.016 (27/1679) | 0.014 (23/1679) |
| Invariant, non-empty without match | 106 | 0.126 | 0.131 | -0.005 [-0.013, 0.003] | 0.125 (210/1679) | 0.129 (216/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.075 | 0.070 | 0.005 [-0.007, 0.018] | 0.072 (121/1679) | 0.066 (110/1679) |
| Variable, best repetition partial | 106 | 0.017 | 0.016 | 0.001 [-0.006, 0.007] | 0.019 (32/1679) | 0.018 (30/1679) |
| Variable, no repetition matches | 106 | 0.016 | 0.014 | 0.001 [-0.003, 0.006] | 0.015 (25/1679) | 0.015 (25/1679) |
| Variable, every answer full | 106 | 0.018 | 0.011 | 0.007 [0.000, 0.015] | 0.015 (25/1679) | 0.009 (15/1679) |
| Variable, some answers full | 106 | 0.058 | 0.059 | -0.002 [-0.013, 0.009] | 0.057 (96/1679) | 0.057 (95/1679) |
| Variable, no answer full | 106 | 0.033 | 0.031 | 0.002 [-0.006, 0.010] | 0.034 (57/1679) | 0.033 (55/1679) |
| Variable, full and empty answers both present | 106 | 0.008 | 0.010 | -0.002 [-0.008, 0.004] | 0.008 (14/1679) | 0.010 (16/1679) |
| Full answers / answers of variable pairs | 68 | 0.378 | 0.359 | 0.020 [-0.056, 0.096] | 0.416 (741/1780) | 0.379 (625/1650) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1679), lenient criterion

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 106 | 0.063 | 0.063 | -0.000 [-0.003, 0.003] | 0.051 (86/1679) | 0.051 (86/1679) |
| Invariant, full | 106 | 0.736 | 0.741 | -0.005 [-0.016, 0.007] | 0.750 (1259/1679) | 0.755 (1268/1679) |
| Invariant, full with additional items | 106 | 0.005 | 0.005 | -0.000 [-0.003, 0.003] | 0.005 (8/1679) | 0.005 (9/1679) |
| Invariant, partial | 106 | 0.028 | 0.028 | 0.000 [-0.005, 0.006] | 0.029 (48/1679) | 0.029 (49/1679) |
| Invariant, partial with additional items | 106 | 0.011 | 0.010 | 0.002 [-0.001, 0.005] | 0.013 (21/1679) | 0.011 (18/1679) |
| Invariant, non-empty without match | 106 | 0.049 | 0.053 | -0.004 [-0.009, -0.000] | 0.047 (79/1679) | 0.050 (84/1679) |
| Invariant, category not constant | 106 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1679) | 0.000 (0/1679) |
| Variable, best repetition full | 106 | 0.086 | 0.080 | 0.006 [-0.006, 0.017] | 0.082 (137/1679) | 0.074 (125/1679) |
| Variable, best repetition partial | 106 | 0.016 | 0.014 | 0.002 [-0.003, 0.007] | 0.017 (29/1679) | 0.016 (27/1679) |
| Variable, no repetition matches | 106 | 0.006 | 0.007 | -0.000 [-0.003, 0.003] | 0.007 (12/1679) | 0.008 (13/1679) |
| Variable, every answer full | 106 | 0.055 | 0.045 | 0.009 [-0.002, 0.021] | 0.052 (87/1679) | 0.042 (71/1679) |
| Variable, some answers full | 106 | 0.032 | 0.035 | -0.003 [-0.013, 0.006] | 0.030 (50/1679) | 0.032 (54/1679) |
| Variable, no answer full | 106 | 0.022 | 0.020 | 0.002 [-0.004, 0.007] | 0.024 (41/1679) | 0.024 (40/1679) |
| Variable, full and empty answers both present | 106 | 0.012 | 0.013 | -0.002 [-0.008, 0.004] | 0.011 (19/1679) | 0.013 (21/1679) |
| Full answers / answers of variable pairs | 68 | 0.633 | 0.630 | 0.003 [-0.067, 0.070] | 0.656 (1167/1780) | 0.630 (1039/1650) |

#### Unlabelled pairs (1101), no judgment of correctness

| Category | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.646 | 0.615 | 0.031 [0.010, 0.052] | 0.709 (781/1101) | 0.673 (741/1101) |
| Invariant, non-empty | 108 | 0.156 | 0.173 | -0.017 [-0.037, 0.001] | 0.155 (171/1101) | 0.167 (184/1101) |
| Variable, every answer non-empty | 108 | 0.099 | 0.113 | -0.014 [-0.031, 0.006] | 0.057 (63/1101) | 0.071 (78/1101) |
| Variable, empty and non-empty | 108 | 0.099 | 0.099 | 0.000 [-0.019, 0.020] | 0.078 (86/1101) | 0.089 (98/1101) |

## haiku-5.5-cloud, validation replica

### single against A

#### Labelled pairs, all (1747), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.012 | 0.076 | -0.064 [-0.087, -0.043] | 0.012 (21/1747) | 0.060 (104/1747) |
| Invariant, full | 108 | 0.718 | 0.668 | 0.050 [0.027, 0.074] | 0.722 (1262/1747) | 0.685 (1197/1747) |
| Invariant, full with additional items | 108 | 0.007 | 0.004 | 0.002 [-0.003, 0.010] | 0.005 (8/1747) | 0.005 (8/1747) |
| Invariant, partial | 108 | 0.014 | 0.016 | -0.002 [-0.008, 0.004] | 0.016 (28/1747) | 0.017 (30/1747) |
| Invariant, partial with additional items | 108 | 0.013 | 0.010 | 0.003 [-0.002, 0.008] | 0.014 (24/1747) | 0.011 (19/1747) |
| Invariant, non-empty without match | 108 | 0.121 | 0.109 | 0.012 [-0.004, 0.028] | 0.120 (209/1747) | 0.107 (187/1747) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1747) | 0.000 (0/1747) |
| Variable, best repetition full | 108 | 0.071 | 0.072 | -0.000 [-0.019, 0.017] | 0.071 (124/1747) | 0.071 (124/1747) |
| Variable, best repetition partial | 108 | 0.019 | 0.020 | -0.001 [-0.007, 0.004] | 0.021 (36/1747) | 0.021 (36/1747) |
| Variable, no repetition matches | 108 | 0.024 | 0.024 | -0.001 [-0.014, 0.014] | 0.020 (35/1747) | 0.024 (42/1747) |
| Variable, every answer full | 108 | 0.014 | 0.014 | -0.001 [-0.010, 0.007] | 0.013 (23/1747) | 0.011 (19/1747) |
| Variable, some answers full | 108 | 0.057 | 0.057 | 0.000 [-0.016, 0.015] | 0.058 (101/1747) | 0.060 (105/1747) |
| Variable, no answer full | 108 | 0.042 | 0.044 | -0.002 [-0.016, 0.013] | 0.041 (71/1747) | 0.045 (78/1747) |
| Variable, full and empty answers both present | 108 | 0.004 | 0.010 | -0.005 [-0.012, 0.000] | 0.005 (8/1747) | 0.010 (18/1747) |
| Full answers / answers of variable pairs | 65 | 0.427 | 0.398 | 0.030 [-0.051, 0.115] | 0.400 (780/1950) | 0.360 (727/2020) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 71 | 11 | 14 | 4 | 9 | 8 | 14 | 11 | 8 | 22 | 23 | 195 |
| A | 78 | 21 | 18 | 5 | 2 | 5 | 8 | 10 | 10 | 26 | 19 | 202 |

#### Labelled pairs, all (1747), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.012 | 0.076 | -0.064 [-0.087, -0.043] | 0.012 (21/1747) | 0.060 (104/1747) |
| Invariant, full | 108 | 0.785 | 0.727 | 0.058 [0.033, 0.085] | 0.795 (1388/1747) | 0.749 (1309/1747) |
| Invariant, full with additional items | 108 | 0.009 | 0.005 | 0.003 [-0.002, 0.011] | 0.006 (11/1747) | 0.005 (9/1747) |
| Invariant, partial | 108 | 0.017 | 0.018 | -0.001 [-0.007, 0.005] | 0.018 (32/1747) | 0.019 (33/1747) |
| Invariant, partial with additional items | 108 | 0.009 | 0.007 | 0.001 [-0.002, 0.005] | 0.009 (16/1747) | 0.008 (14/1747) |
| Invariant, non-empty without match | 108 | 0.055 | 0.051 | 0.004 [-0.009, 0.017] | 0.048 (84/1747) | 0.044 (76/1747) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1747) | 0.000 (0/1747) |
| Variable, best repetition full | 108 | 0.084 | 0.085 | -0.001 [-0.022, 0.019] | 0.082 (144/1747) | 0.085 (148/1747) |
| Variable, best repetition partial | 108 | 0.016 | 0.018 | -0.002 [-0.007, 0.003] | 0.017 (30/1747) | 0.018 (32/1747) |
| Variable, no repetition matches | 108 | 0.014 | 0.013 | 0.001 [-0.008, 0.011] | 0.012 (21/1747) | 0.013 (22/1747) |
| Variable, every answer full | 108 | 0.054 | 0.053 | 0.001 [-0.014, 0.015] | 0.054 (94/1747) | 0.051 (89/1747) |
| Variable, some answers full | 108 | 0.030 | 0.032 | -0.002 [-0.016, 0.012] | 0.029 (50/1747) | 0.034 (59/1747) |
| Variable, no answer full | 108 | 0.029 | 0.031 | -0.002 [-0.012, 0.009] | 0.029 (51/1747) | 0.031 (54/1747) |
| Variable, full and empty answers both present | 108 | 0.004 | 0.012 | -0.008 [-0.017, -0.001] | 0.005 (8/1747) | 0.013 (22/1747) |
| Full answers / answers of variable pairs | 65 | 0.637 | 0.602 | 0.036 [-0.047, 0.118] | 0.604 (1178/1950) | 0.583 (1178/2020) |

#### Covered pairs (1638), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.010 | 0.035 | -0.026 [-0.042, -0.011] | 0.011 (18/1638) | 0.030 (49/1638) |
| Invariant, full | 108 | 0.737 | 0.720 | 0.017 [-0.002, 0.038] | 0.742 (1216/1638) | 0.730 (1196/1638) |
| Invariant, full with additional items | 108 | 0.006 | 0.005 | 0.002 [-0.004, 0.010] | 0.004 (7/1638) | 0.005 (8/1638) |
| Invariant, partial | 108 | 0.011 | 0.008 | 0.002 [-0.002, 0.007] | 0.012 (20/1638) | 0.010 (16/1638) |
| Invariant, partial with additional items | 108 | 0.014 | 0.009 | 0.005 [0.000, 0.010] | 0.013 (21/1638) | 0.009 (14/1638) |
| Invariant, non-empty without match | 108 | 0.118 | 0.111 | 0.008 [-0.008, 0.023] | 0.114 (187/1638) | 0.106 (174/1638) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1638) | 0.000 (0/1638) |
| Variable, best repetition full | 108 | 0.070 | 0.078 | -0.008 [-0.028, 0.011] | 0.071 (117/1638) | 0.075 (123/1638) |
| Variable, best repetition partial | 108 | 0.014 | 0.017 | -0.002 [-0.008, 0.003] | 0.015 (24/1638) | 0.016 (27/1638) |
| Variable, no repetition matches | 108 | 0.019 | 0.017 | 0.002 [-0.010, 0.014] | 0.017 (28/1638) | 0.019 (31/1638) |
| Variable, every answer full | 108 | 0.014 | 0.016 | -0.002 [-0.013, 0.007] | 0.013 (22/1638) | 0.012 (19/1638) |
| Variable, some answers full | 108 | 0.057 | 0.062 | -0.005 [-0.024, 0.011] | 0.058 (95/1638) | 0.063 (104/1638) |
| Variable, no answer full | 108 | 0.033 | 0.034 | -0.001 [-0.014, 0.013] | 0.032 (52/1638) | 0.035 (58/1638) |
| Variable, full and empty answers both present | 108 | 0.005 | 0.011 | -0.006 [-0.015, 0.001] | 0.005 (8/1638) | 0.010 (17/1638) |
| Full answers / answers of variable pairs | 62 | 0.446 | 0.424 | 0.022 [-0.070, 0.112] | 0.437 (738/1690) | 0.401 (725/1810) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 52 | 11 | 12 | 4 | 9 | 8 | 12 | 10 | 8 | 21 | 22 | 169 |
| A | 58 | 21 | 17 | 5 | 2 | 5 | 8 | 10 | 10 | 26 | 19 | 181 |

#### Covered pairs (1638), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.010 | 0.035 | -0.026 [-0.042, -0.011] | 0.011 (18/1638) | 0.030 (49/1638) |
| Invariant, full | 108 | 0.805 | 0.781 | 0.024 [0.003, 0.048] | 0.815 (1335/1638) | 0.797 (1306/1638) |
| Invariant, full with additional items | 108 | 0.009 | 0.006 | 0.003 [-0.003, 0.011] | 0.006 (10/1638) | 0.005 (9/1638) |
| Invariant, partial | 108 | 0.013 | 0.010 | 0.003 [-0.001, 0.008] | 0.014 (23/1638) | 0.011 (18/1638) |
| Invariant, partial with additional items | 108 | 0.009 | 0.006 | 0.002 [-0.001, 0.006] | 0.009 (14/1638) | 0.007 (11/1638) |
| Invariant, non-empty without match | 108 | 0.051 | 0.050 | 0.001 [-0.010, 0.012] | 0.042 (69/1638) | 0.039 (64/1638) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1638) | 0.000 (0/1638) |
| Variable, best repetition full | 108 | 0.081 | 0.090 | -0.009 [-0.032, 0.013] | 0.081 (133/1638) | 0.088 (144/1638) |
| Variable, best repetition partial | 108 | 0.013 | 0.014 | -0.001 [-0.007, 0.004] | 0.013 (21/1638) | 0.013 (22/1638) |
| Variable, no repetition matches | 108 | 0.010 | 0.008 | 0.002 [-0.005, 0.009] | 0.009 (15/1638) | 0.009 (15/1638) |
| Variable, every answer full | 108 | 0.054 | 0.056 | -0.002 [-0.018, 0.012] | 0.055 (90/1638) | 0.054 (88/1638) |
| Variable, some answers full | 108 | 0.027 | 0.034 | -0.007 [-0.023, 0.009] | 0.026 (43/1638) | 0.034 (56/1638) |
| Variable, no answer full | 108 | 0.022 | 0.022 | 0.000 [-0.009, 0.009] | 0.022 (36/1638) | 0.023 (37/1638) |
| Variable, full and empty answers both present | 108 | 0.005 | 0.013 | -0.008 [-0.019, 0.001] | 0.005 (8/1638) | 0.012 (19/1638) |
| Full answers / answers of variable pairs | 62 | 0.659 | 0.633 | 0.026 [-0.065, 0.112] | 0.654 (1105/1690) | 0.640 (1158/1810) |

#### Missed pairs (109), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 55 | 0.036 | 0.443 | -0.407 [-0.519, -0.293] | 0.028 (3/109) | 0.505 (55/109) |
| Invariant, full | 55 | 0.408 | 0.009 | 0.399 [0.290, 0.511] | 0.422 (46/109) | 0.009 (1/109) |
| Invariant, full with additional items | 55 | 0.006 | 0.000 | 0.006 [0.000, 0.018] | 0.009 (1/109) | 0.000 (0/109) |
| Invariant, partial | 55 | 0.108 | 0.191 | -0.083 [-0.161, -0.021] | 0.073 (8/109) | 0.128 (14/109) |
| Invariant, partial with additional items | 55 | 0.033 | 0.055 | -0.021 [-0.070, 0.015] | 0.028 (3/109) | 0.046 (5/109) |
| Invariant, non-empty without match | 55 | 0.177 | 0.126 | 0.052 [-0.021, 0.124] | 0.202 (22/109) | 0.119 (13/109) |
| Invariant, category not constant | 55 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/109) | 0.000 (0/109) |
| Variable, best repetition full | 55 | 0.048 | 0.004 | 0.045 [0.005, 0.094] | 0.064 (7/109) | 0.009 (1/109) |
| Variable, best repetition partial | 55 | 0.130 | 0.089 | 0.041 [-0.009, 0.103] | 0.110 (12/109) | 0.083 (9/109) |
| Variable, no repetition matches | 55 | 0.053 | 0.084 | -0.031 [-0.102, 0.042] | 0.064 (7/109) | 0.101 (11/109) |
| Variable, every answer full | 55 | 0.009 | 0.000 | 0.009 [0.000, 0.027] | 0.009 (1/109) | 0.000 (0/109) |
| Variable, some answers full | 55 | 0.039 | 0.004 | 0.035 [0.005, 0.071] | 0.055 (6/109) | 0.009 (1/109) |
| Variable, no answer full | 55 | 0.183 | 0.173 | 0.010 [-0.079, 0.102] | 0.174 (19/109) | 0.183 (20/109) |
| Variable, full and empty answers both present | 55 | 0.000 | 0.004 | -0.004 [-0.011, 0.000] | 0.000 (0/109) | 0.009 (1/109) |
| Full answers / answers of variable pairs | 11 | 0.093 | 0.000 | 0.093 [0.000, 0.205] | 0.162 (42/260) | 0.010 (2/210) |

Variable pairs by number of full answers out of 10 (strict):

| Full answers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 19 | 0 | 2 | 0 | 0 | 0 | 2 | 1 | 0 | 1 | 1 | 26 |
| A | 20 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 |

#### Missed pairs (109), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 55 | 0.036 | 0.443 | -0.407 [-0.519, -0.293] | 0.028 (3/109) | 0.505 (55/109) |
| Invariant, full | 55 | 0.469 | 0.033 | 0.435 [0.323, 0.550] | 0.486 (53/109) | 0.028 (3/109) |
| Invariant, full with additional items | 55 | 0.006 | 0.000 | 0.006 [0.000, 0.018] | 0.009 (1/109) | 0.000 (0/109) |
| Invariant, partial | 55 | 0.114 | 0.197 | -0.083 [-0.161, -0.021] | 0.083 (9/109) | 0.138 (15/109) |
| Invariant, partial with additional items | 55 | 0.027 | 0.042 | -0.015 [-0.061, 0.018] | 0.018 (2/109) | 0.028 (3/109) |
| Invariant, non-empty without match | 55 | 0.117 | 0.108 | 0.009 [-0.055, 0.073] | 0.138 (15/109) | 0.110 (12/109) |
| Invariant, category not constant | 55 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/109) | 0.000 (0/109) |
| Variable, best repetition full | 55 | 0.078 | 0.018 | 0.061 [0.015, 0.115] | 0.101 (11/109) | 0.037 (4/109) |
| Variable, best repetition partial | 55 | 0.106 | 0.095 | 0.011 [-0.045, 0.076] | 0.083 (9/109) | 0.092 (10/109) |
| Variable, no repetition matches | 55 | 0.047 | 0.063 | -0.017 [-0.085, 0.053] | 0.055 (6/109) | 0.064 (7/109) |
| Variable, every answer full | 55 | 0.025 | 0.006 | 0.019 [0.000, 0.044] | 0.037 (4/109) | 0.009 (1/109) |
| Variable, some answers full | 55 | 0.054 | 0.012 | 0.042 [0.005, 0.082] | 0.064 (7/109) | 0.028 (3/109) |
| Variable, no answer full | 55 | 0.153 | 0.159 | -0.006 [-0.094, 0.088] | 0.138 (15/109) | 0.156 (17/109) |
| Variable, full and empty answers both present | 55 | 0.000 | 0.012 | -0.012 [-0.026, 0.000] | 0.000 (0/109) | 0.028 (3/109) |
| Full answers / answers of variable pairs | 11 | 0.264 | 0.115 | 0.148 [0.024, 0.303] | 0.281 (73/260) | 0.095 (20/210) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1713), strict criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.006 | 0.066 | -0.060 [-0.083, -0.038] | 0.006 (11/1713) | 0.050 (85/1713) |
| Invariant, full | 108 | 0.732 | 0.680 | 0.052 [0.029, 0.077] | 0.737 (1262/1713) | 0.698 (1195/1713) |
| Invariant, full with additional items | 108 | 0.007 | 0.004 | 0.002 [-0.003, 0.010] | 0.005 (8/1713) | 0.005 (8/1713) |
| Invariant, partial | 108 | 0.015 | 0.016 | -0.002 [-0.008, 0.004] | 0.016 (28/1713) | 0.018 (30/1713) |
| Invariant, partial with additional items | 108 | 0.014 | 0.011 | 0.003 [-0.002, 0.008] | 0.014 (24/1713) | 0.011 (19/1713) |
| Invariant, non-empty without match | 108 | 0.117 | 0.111 | 0.006 [-0.011, 0.022] | 0.115 (197/1713) | 0.109 (186/1713) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1713) | 0.000 (0/1713) |
| Variable, best repetition full | 108 | 0.071 | 0.070 | 0.001 [-0.018, 0.019] | 0.071 (121/1713) | 0.069 (118/1713) |
| Variable, best repetition partial | 108 | 0.019 | 0.020 | -0.001 [-0.007, 0.004] | 0.021 (36/1713) | 0.021 (36/1713) |
| Variable, no repetition matches | 108 | 0.019 | 0.022 | -0.002 [-0.016, 0.013] | 0.015 (26/1713) | 0.021 (36/1713) |
| Variable, every answer full | 108 | 0.014 | 0.015 | -0.001 [-0.010, 0.007] | 0.013 (23/1713) | 0.011 (19/1713) |
| Variable, some answers full | 108 | 0.057 | 0.056 | 0.002 [-0.015, 0.017] | 0.057 (98/1713) | 0.058 (99/1713) |
| Variable, no answer full | 108 | 0.039 | 0.042 | -0.003 [-0.018, 0.012] | 0.036 (62/1713) | 0.042 (72/1713) |
| Variable, full and empty answers both present | 108 | 0.003 | 0.007 | -0.004 [-0.010, 0.002] | 0.004 (6/1713) | 0.008 (13/1713) |
| Full answers / answers of variable pairs | 63 | 0.438 | 0.392 | 0.047 [-0.035, 0.130] | 0.422 (772/1830) | 0.368 (699/1900) |

#### Labelled pairs without labels damaged by OCR (dates, amounts) (1713), lenient criterion

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.006 | 0.066 | -0.060 [-0.083, -0.038] | 0.006 (11/1713) | 0.050 (85/1713) |
| Invariant, full | 108 | 0.799 | 0.740 | 0.060 [0.033, 0.087] | 0.809 (1386/1713) | 0.763 (1307/1713) |
| Invariant, full with additional items | 108 | 0.009 | 0.005 | 0.003 [-0.002, 0.012] | 0.006 (11/1713) | 0.005 (9/1713) |
| Invariant, partial | 108 | 0.017 | 0.018 | -0.001 [-0.007, 0.005] | 0.019 (32/1713) | 0.019 (33/1713) |
| Invariant, partial with additional items | 108 | 0.009 | 0.007 | 0.002 [-0.002, 0.006] | 0.009 (16/1713) | 0.008 (14/1713) |
| Invariant, non-empty without match | 108 | 0.050 | 0.052 | -0.002 [-0.014, 0.011] | 0.043 (74/1713) | 0.044 (75/1713) |
| Invariant, category not constant | 108 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 (0/1713) | 0.000 (0/1713) |
| Variable, best repetition full | 108 | 0.085 | 0.083 | 0.001 [-0.020, 0.022] | 0.082 (141/1713) | 0.082 (141/1713) |
| Variable, best repetition partial | 108 | 0.016 | 0.019 | -0.002 [-0.008, 0.003] | 0.018 (30/1713) | 0.019 (32/1713) |
| Variable, no repetition matches | 108 | 0.009 | 0.010 | -0.001 [-0.010, 0.009] | 0.007 (12/1713) | 0.010 (17/1713) |
| Variable, every answer full | 108 | 0.055 | 0.053 | 0.002 [-0.014, 0.016] | 0.055 (94/1713) | 0.051 (88/1713) |
| Variable, some answers full | 108 | 0.029 | 0.030 | -0.000 [-0.015, 0.014] | 0.027 (47/1713) | 0.031 (53/1713) |
| Variable, no answer full | 108 | 0.025 | 0.029 | -0.004 [-0.013, 0.007] | 0.025 (42/1713) | 0.029 (49/1713) |
| Variable, full and empty answers both present | 108 | 0.003 | 0.010 | -0.007 [-0.016, 0.001] | 0.004 (6/1713) | 0.010 (17/1713) |
| Full answers / answers of variable pairs | 63 | 0.661 | 0.604 | 0.057 [-0.026, 0.147] | 0.639 (1170/1830) | 0.601 (1141/1900) |

#### Unlabelled pairs (1061), no judgment of correctness

| Category | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A |
|---|---|---|---|---|---|---|
| Invariant, empty | 108 | 0.584 | 0.632 | -0.048 [-0.080, -0.018] | 0.604 (641/1061) | 0.677 (718/1061) |
| Invariant, non-empty | 108 | 0.211 | 0.193 | 0.017 [-0.014, 0.048] | 0.222 (236/1061) | 0.185 (196/1061) |
| Variable, every answer non-empty | 108 | 0.093 | 0.086 | 0.007 [-0.016, 0.032] | 0.074 (78/1061) | 0.062 (66/1061) |
| Variable, empty and non-empty | 108 | 0.112 | 0.089 | 0.024 [-0.005, 0.052] | 0.100 (106/1061) | 0.076 (81/1061) |

