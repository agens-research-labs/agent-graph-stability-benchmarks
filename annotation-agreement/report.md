# Correspondence with the annotations: benchmark 4 and its validation replica

Protocol in PROTOCOL.md. Model-free; nothing of the benchmarks is changed. Exploratory: no test, no correction; no figure is a measure of accuracy, because the annotations do not mark every value. The strict criterion is the main one; the lenient one is a sensitivity analysis. Recall: annotated items matched / annotated items. Support: returned items matched / returned items. Per report: mean over the 10 repetitions of each pair, then over the pairs of the report, then over the reports; difference per report, 95% interval by paired bootstrap over the reports (run.bootstrap). Pooled: the share over all the answers together. Answers: the answers that enter the measure in the first configuration.

All the controls of the protocol passed (out.txt).

## gemma4-31b-cloud, test (benchmark 4)

### single against A

#### Labelled pairs, all (1707)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.799 | 0.738 | 0.061 [0.038, 0.085] | 0.781 | 0.729 | 17070 |
| Recall, lenient | 106 | 0.902 | 0.835 | 0.067 [0.045, 0.091] | 0.851 | 0.797 | 17070 |
| Support, strict | 105 | 0.824 | 0.809 | 0.014 [-0.005, 0.034] | 0.827 | 0.796 | 17070 |
| Support, lenient | 105 | 0.928 | 0.913 | 0.014 [-0.002, 0.030] | 0.900 | 0.870 | 17070 |
| Empty answers | 106 | 0.026 | 0.082 | -0.056 [-0.077, -0.038] | 0.017 | 0.066 | 17070 |
| Lists complete, strict | 98 | 0.476 | 0.474 | 0.003 [-0.043, 0.048] | 0.436 | 0.412 | 2040 |
| Lists complete, lenient | 98 | 0.503 | 0.496 | 0.007 [-0.038, 0.051] | 0.468 | 0.440 | 2040 |
| Lists exact, strict | 98 | 0.428 | 0.422 | 0.006 [-0.047, 0.053] | 0.381 | 0.364 | 2040 |
| Lists exact, lenient | 98 | 0.441 | 0.432 | 0.009 [-0.044, 0.056] | 0.394 | 0.374 | 2040 |
| Returned without match, in the report, strict | 105 | 0.165 | 0.182 | -0.017 [-0.037, 0.003] | 0.165 | 0.198 | 17070 |
| Returned without match, not in the report, strict | 105 | 0.011 | 0.008 | 0.003 [-0.005, 0.010] | 0.008 | 0.005 | 17070 |
| Returned without match, in the report, lenient | 105 | 0.065 | 0.080 | -0.015 [-0.032, 0.001] | 0.094 | 0.127 | 17070 |
| Returned without match, not in the report, lenient | 105 | 0.007 | 0.006 | 0.001 [-0.006, 0.006] | 0.006 | 0.004 | 17070 |
| Amounts with the same value and a different sign | 88 | 0.006 | 0.005 | 0.000 [-0.006, 0.008] | 0.005 | 0.006 | 3880 |

#### Covered pairs (1577)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.809 | 0.781 | 0.028 [0.008, 0.048] | 0.822 | 0.804 | 15770 |
| Recall, lenient | 106 | 0.914 | 0.884 | 0.030 [0.013, 0.047] | 0.902 | 0.882 | 15770 |
| Support, strict | 105 | 0.832 | 0.821 | 0.011 [-0.008, 0.031] | 0.834 | 0.808 | 15770 |
| Support, lenient | 105 | 0.939 | 0.928 | 0.011 [-0.004, 0.025] | 0.914 | 0.887 | 15770 |
| Empty answers | 106 | 0.026 | 0.047 | -0.021 [-0.035, -0.008] | 0.016 | 0.033 | 15770 |
| Lists complete, strict | 92 | 0.501 | 0.525 | -0.024 [-0.068, 0.018] | 0.481 | 0.494 | 1580 |
| Lists complete, lenient | 92 | 0.520 | 0.544 | -0.025 [-0.067, 0.016] | 0.506 | 0.524 | 1580 |
| Lists exact, strict | 92 | 0.449 | 0.461 | -0.012 [-0.074, 0.047] | 0.421 | 0.432 | 1580 |
| Lists exact, lenient | 92 | 0.458 | 0.466 | -0.008 [-0.070, 0.051] | 0.431 | 0.438 | 1580 |
| Returned without match, in the report, strict | 105 | 0.157 | 0.170 | -0.013 [-0.033, 0.006] | 0.158 | 0.185 | 15770 |
| Returned without match, not in the report, strict | 105 | 0.011 | 0.009 | 0.002 [-0.006, 0.009] | 0.008 | 0.006 | 15770 |
| Returned without match, in the report, lenient | 105 | 0.055 | 0.066 | -0.010 [-0.025, 0.005] | 0.080 | 0.109 | 15770 |
| Returned without match, not in the report, lenient | 105 | 0.006 | 0.007 | -0.001 [-0.007, 0.004] | 0.006 | 0.004 | 15770 |
| Amounts with the same value and a different sign | 84 | 0.004 | 0.007 | -0.003 [-0.008, 0.000] | 0.003 | 0.007 | 3620 |

#### Missed pairs (130)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 66 | 0.642 | 0.283 | 0.360 [0.260, 0.462] | 0.623 | 0.443 | 1300 |
| Recall, lenient | 66 | 0.714 | 0.325 | 0.388 [0.280, 0.495] | 0.655 | 0.466 | 1300 |
| Support, strict | 50 | 0.678 | 0.506 | 0.171 [0.075, 0.282] | 0.792 | 0.723 | 1300 |
| Support, lenient | 50 | 0.741 | 0.581 | 0.160 [0.066, 0.269] | 0.831 | 0.761 | 1300 |
| Empty answers | 66 | 0.031 | 0.362 | -0.331 [-0.431, -0.234] | 0.024 | 0.461 | 1300 |
| Lists complete, strict | 35 | 0.321 | 0.171 | 0.150 [0.050, 0.264] | 0.283 | 0.130 | 460 |
| Lists complete, lenient | 35 | 0.370 | 0.200 | 0.170 [0.070, 0.286] | 0.335 | 0.152 | 460 |
| Lists exact, strict | 35 | 0.296 | 0.171 | 0.124 [0.031, 0.239] | 0.243 | 0.130 | 460 |
| Lists exact, lenient | 35 | 0.324 | 0.200 | 0.124 [0.031, 0.239] | 0.265 | 0.152 | 460 |
| Returned without match, in the report, strict | 50 | 0.307 | 0.494 | -0.186 [-0.293, -0.092] | 0.200 | 0.277 | 1300 |
| Returned without match, not in the report, strict | 50 | 0.015 | 0.000 | 0.015 [0.002, 0.033] | 0.009 | 0.000 | 1300 |
| Returned without match, in the report, lenient | 50 | 0.244 | 0.419 | -0.175 [-0.283, -0.083] | 0.160 | 0.239 | 1300 |
| Returned without match, not in the report, lenient | 50 | 0.015 | 0.000 | 0.015 [0.002, 0.033] | 0.009 | 0.000 | 1300 |
| Amounts with the same value and a different sign | 14 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.038 | 0.000 | 260 |

#### Unlabelled pairs (1101)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.600 | 0.684 | -0.085 [-0.116, -0.056] | 0.635 | 0.743 | 11010 |
| Non-empty answers | 108 | 0.400 | 0.316 | 0.085 [0.056, 0.116] | 0.365 | 0.257 | 11010 |

#### Sensitivity, labelled single-value pairs with one annotated value (1281)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.800 | 0.732 | 0.068 [0.039, 0.099] | 0.812 | 0.751 | 12810 |
| Recall, lenient | 106 | 0.908 | 0.834 | 0.074 [0.046, 0.106] | 0.922 | 0.854 | 12810 |
| Support, strict | 104 | 0.819 | 0.805 | 0.014 [-0.011, 0.038] | 0.825 | 0.812 | 12810 |
| Support, lenient | 104 | 0.929 | 0.917 | 0.011 [-0.008, 0.030] | 0.936 | 0.924 | 12810 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1679)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.808 | 0.745 | 0.063 [0.040, 0.088] | 0.787 | 0.734 | 16790 |
| Recall, lenient | 106 | 0.913 | 0.844 | 0.069 [0.047, 0.093] | 0.857 | 0.802 | 16790 |
| Support, strict | 105 | 0.828 | 0.810 | 0.019 [-0.001, 0.038] | 0.830 | 0.798 | 16790 |
| Support, lenient | 105 | 0.934 | 0.915 | 0.019 [0.004, 0.034] | 0.904 | 0.871 | 16790 |

### single against B

#### Labelled pairs, all (1707)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.799 | 0.742 | 0.057 [0.034, 0.081] | 0.781 | 0.722 | 17070 |
| Recall, lenient | 106 | 0.902 | 0.838 | 0.064 [0.042, 0.088] | 0.851 | 0.789 | 17070 |
| Support, strict | 105 | 0.824 | 0.808 | 0.016 [-0.003, 0.035] | 0.827 | 0.797 | 17070 |
| Support, lenient | 105 | 0.928 | 0.912 | 0.016 [0.001, 0.032] | 0.900 | 0.871 | 17070 |
| Empty answers | 106 | 0.026 | 0.080 | -0.054 [-0.074, -0.036] | 0.017 | 0.066 | 17070 |
| Lists complete, strict | 98 | 0.476 | 0.487 | -0.011 [-0.066, 0.039] | 0.436 | 0.421 | 2040 |
| Lists complete, lenient | 98 | 0.503 | 0.514 | -0.011 [-0.066, 0.039] | 0.468 | 0.454 | 2040 |
| Lists exact, strict | 98 | 0.428 | 0.433 | -0.005 [-0.060, 0.046] | 0.381 | 0.370 | 2040 |
| Lists exact, lenient | 98 | 0.441 | 0.443 | -0.002 [-0.057, 0.049] | 0.394 | 0.380 | 2040 |
| Returned without match, in the report, strict | 105 | 0.165 | 0.185 | -0.019 [-0.039, -0.001] | 0.165 | 0.198 | 17070 |
| Returned without match, not in the report, strict | 105 | 0.011 | 0.007 | 0.004 [-0.004, 0.012] | 0.008 | 0.005 | 17070 |
| Returned without match, in the report, lenient | 105 | 0.065 | 0.082 | -0.017 [-0.034, -0.002] | 0.094 | 0.125 | 17070 |
| Returned without match, not in the report, lenient | 105 | 0.007 | 0.006 | 0.001 [-0.006, 0.007] | 0.006 | 0.003 | 17070 |
| Amounts with the same value and a different sign | 88 | 0.006 | 0.007 | -0.001 [-0.010, 0.007] | 0.005 | 0.008 | 3880 |

#### Covered pairs (1568)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.810 | 0.786 | 0.024 [0.004, 0.044] | 0.821 | 0.806 | 15680 |
| Recall, lenient | 106 | 0.915 | 0.888 | 0.027 [0.011, 0.045] | 0.903 | 0.888 | 15680 |
| Support, strict | 105 | 0.832 | 0.820 | 0.012 [-0.005, 0.031] | 0.833 | 0.809 | 15680 |
| Support, lenient | 105 | 0.939 | 0.927 | 0.012 [-0.001, 0.025] | 0.916 | 0.892 | 15680 |
| Empty answers | 106 | 0.025 | 0.042 | -0.017 [-0.030, -0.005] | 0.015 | 0.030 | 15680 |
| Lists complete, strict | 90 | 0.508 | 0.549 | -0.041 [-0.095, 0.012] | 0.493 | 0.525 | 1520 |
| Lists complete, lenient | 90 | 0.527 | 0.574 | -0.047 [-0.101, 0.004] | 0.520 | 0.563 | 1520 |
| Lists exact, strict | 90 | 0.455 | 0.486 | -0.030 [-0.093, 0.031] | 0.431 | 0.457 | 1520 |
| Lists exact, lenient | 90 | 0.464 | 0.491 | -0.027 [-0.090, 0.034] | 0.441 | 0.464 | 1520 |
| Returned without match, in the report, strict | 105 | 0.157 | 0.172 | -0.015 [-0.034, 0.002] | 0.158 | 0.185 | 15680 |
| Returned without match, not in the report, strict | 105 | 0.011 | 0.008 | 0.003 [-0.005, 0.011] | 0.009 | 0.006 | 15680 |
| Returned without match, in the report, lenient | 105 | 0.055 | 0.067 | -0.012 [-0.027, 0.003] | 0.078 | 0.104 | 15680 |
| Returned without match, not in the report, lenient | 105 | 0.006 | 0.006 | -0.000 [-0.007, 0.006] | 0.006 | 0.004 | 15680 |
| Amounts with the same value and a different sign | 84 | 0.004 | 0.008 | -0.004 [-0.011, 0.000] | 0.003 | 0.009 | 3620 |

#### Missed pairs (139)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 68 | 0.650 | 0.296 | 0.354 [0.262, 0.452] | 0.654 | 0.453 | 1390 |
| Recall, lenient | 68 | 0.719 | 0.337 | 0.382 [0.283, 0.485] | 0.682 | 0.472 | 1390 |
| Support, strict | 50 | 0.712 | 0.555 | 0.157 [0.060, 0.264] | 0.802 | 0.733 | 1390 |
| Support, lenient | 50 | 0.775 | 0.629 | 0.146 [0.055, 0.247] | 0.837 | 0.764 | 1390 |
| Empty answers | 68 | 0.035 | 0.401 | -0.366 [-0.467, -0.273] | 0.029 | 0.471 | 1390 |
| Lists complete, strict | 37 | 0.300 | 0.149 | 0.151 [0.054, 0.264] | 0.269 | 0.115 | 520 |
| Lists complete, lenient | 37 | 0.345 | 0.176 | 0.170 [0.072, 0.282] | 0.315 | 0.135 | 520 |
| Lists exact, strict | 37 | 0.275 | 0.149 | 0.127 [0.036, 0.234] | 0.235 | 0.115 | 520 |
| Lists exact, lenient | 37 | 0.302 | 0.176 | 0.127 [0.036, 0.234] | 0.254 | 0.135 | 520 |
| Returned without match, in the report, strict | 50 | 0.273 | 0.445 | -0.172 [-0.277, -0.079] | 0.190 | 0.267 | 1390 |
| Returned without match, not in the report, strict | 50 | 0.015 | 0.000 | 0.015 [0.002, 0.034] | 0.007 | 0.000 | 1390 |
| Returned without match, in the report, lenient | 50 | 0.210 | 0.371 | -0.162 [-0.261, -0.072] | 0.155 | 0.236 | 1390 |
| Returned without match, not in the report, lenient | 50 | 0.015 | 0.000 | 0.015 [0.002, 0.034] | 0.007 | 0.000 | 1390 |
| Amounts with the same value and a different sign | 14 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.038 | 0.000 | 260 |

#### Unlabelled pairs (1101)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.600 | 0.698 | -0.098 [-0.129, -0.069] | 0.635 | 0.747 | 11010 |
| Non-empty answers | 108 | 0.400 | 0.302 | 0.098 [0.069, 0.129] | 0.365 | 0.253 | 11010 |

#### Sensitivity, labelled single-value pairs with one annotated value (1281)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.800 | 0.734 | 0.067 [0.038, 0.097] | 0.812 | 0.750 | 12810 |
| Recall, lenient | 106 | 0.908 | 0.834 | 0.074 [0.046, 0.105] | 0.922 | 0.853 | 12810 |
| Support, strict | 105 | 0.819 | 0.800 | 0.019 [-0.007, 0.049] | 0.825 | 0.814 | 12810 |
| Support, lenient | 105 | 0.929 | 0.913 | 0.016 [-0.004, 0.039] | 0.936 | 0.926 | 12810 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1679)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.808 | 0.749 | 0.059 [0.035, 0.083] | 0.787 | 0.726 | 16790 |
| Recall, lenient | 106 | 0.913 | 0.847 | 0.066 [0.044, 0.090] | 0.857 | 0.794 | 16790 |
| Support, strict | 105 | 0.828 | 0.808 | 0.020 [0.001, 0.040] | 0.830 | 0.798 | 16790 |
| Support, lenient | 105 | 0.934 | 0.913 | 0.021 [0.006, 0.036] | 0.904 | 0.872 | 16790 |

### A against B

Pairs by class in A (rows) and in B (columns):

| A \ B | covered | missed | unlabelled |
|---|---|---|---|
| covered | 1568 | 9 | 0 |
| missed | 0 | 130 | 0 |
| unlabelled | 0 | 0 | 1101 |

#### Labelled pairs, all (classes of A and B together) (1707)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.738 | 0.742 | -0.004 [-0.012, 0.003] | 0.729 | 0.722 | 17070 |
| Recall, lenient | 106 | 0.835 | 0.838 | -0.003 [-0.010, 0.003] | 0.797 | 0.789 | 17070 |
| Support, strict | 105 | 0.809 | 0.808 | 0.001 [-0.007, 0.012] | 0.796 | 0.797 | 17070 |
| Support, lenient | 105 | 0.913 | 0.912 | 0.002 [-0.005, 0.009] | 0.870 | 0.871 | 17070 |
| Empty answers | 106 | 0.082 | 0.080 | 0.002 [-0.004, 0.009] | 0.066 | 0.066 | 17070 |
| Lists complete, strict | 98 | 0.474 | 0.487 | -0.013 [-0.055, 0.024] | 0.412 | 0.421 | 2040 |
| Lists complete, lenient | 98 | 0.496 | 0.514 | -0.018 [-0.060, 0.017] | 0.440 | 0.454 | 2040 |
| Lists exact, strict | 98 | 0.422 | 0.433 | -0.011 [-0.054, 0.029] | 0.364 | 0.370 | 2040 |
| Lists exact, lenient | 98 | 0.432 | 0.443 | -0.011 [-0.054, 0.029] | 0.374 | 0.380 | 2040 |
| Returned without match, in the report, strict | 105 | 0.182 | 0.185 | -0.002 [-0.013, 0.007] | 0.198 | 0.198 | 17070 |
| Returned without match, not in the report, strict | 105 | 0.008 | 0.007 | 0.001 [-0.001, 0.004] | 0.005 | 0.005 | 17070 |
| Returned without match, in the report, lenient | 105 | 0.080 | 0.082 | -0.002 [-0.010, 0.005] | 0.127 | 0.125 | 17070 |
| Returned without match, not in the report, lenient | 105 | 0.006 | 0.006 | 0.000 [-0.001, 0.002] | 0.004 | 0.003 | 17070 |
| Amounts with the same value and a different sign | 88 | 0.005 | 0.007 | -0.002 [-0.005, 0.000] | 0.006 | 0.008 | 3880 |

#### Covered pairs, same class in A and B (1568)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.781 | 0.786 | -0.004 [-0.012, 0.003] | 0.802 | 0.806 | 15680 |
| Recall, lenient | 106 | 0.885 | 0.888 | -0.003 [-0.010, 0.003] | 0.884 | 0.888 | 15680 |
| Support, strict | 105 | 0.821 | 0.820 | 0.001 [-0.005, 0.008] | 0.806 | 0.809 | 15680 |
| Support, lenient | 105 | 0.928 | 0.927 | 0.001 [-0.003, 0.005] | 0.888 | 0.892 | 15680 |
| Empty answers | 106 | 0.046 | 0.042 | 0.004 [-0.001, 0.011] | 0.033 | 0.030 | 15680 |
| Lists complete, strict | 90 | 0.538 | 0.549 | -0.011 [-0.057, 0.037] | 0.513 | 0.525 | 1520 |
| Lists complete, lenient | 90 | 0.558 | 0.574 | -0.016 [-0.062, 0.029] | 0.545 | 0.563 | 1520 |
| Lists exact, strict | 90 | 0.473 | 0.486 | -0.013 [-0.056, 0.031] | 0.449 | 0.457 | 1520 |
| Lists exact, lenient | 90 | 0.479 | 0.491 | -0.013 [-0.056, 0.031] | 0.455 | 0.464 | 1520 |
| Returned without match, in the report, strict | 105 | 0.170 | 0.172 | -0.002 [-0.010, 0.004] | 0.187 | 0.185 | 15680 |
| Returned without match, not in the report, strict | 105 | 0.009 | 0.008 | 0.001 [-0.001, 0.005] | 0.007 | 0.006 | 15680 |
| Returned without match, in the report, lenient | 105 | 0.065 | 0.067 | -0.002 [-0.006, 0.002] | 0.108 | 0.104 | 15680 |
| Returned without match, not in the report, lenient | 105 | 0.007 | 0.006 | 0.001 [-0.001, 0.003] | 0.005 | 0.004 | 15680 |
| Amounts with the same value and a different sign | 84 | 0.007 | 0.008 | -0.002 [-0.005, 0.000] | 0.007 | 0.009 | 3620 |

#### Missed pairs, same class in A and B (130)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 66 | 0.283 | 0.296 | -0.014 [-0.040, 0.000] | 0.443 | 0.448 | 1300 |
| Recall, lenient | 66 | 0.325 | 0.339 | -0.013 [-0.039, 0.000] | 0.466 | 0.469 | 1300 |
| Support, strict | 47 | 0.539 | 0.549 | -0.011 [-0.053, 0.021] | 0.723 | 0.723 | 1300 |
| Support, lenient | 47 | 0.618 | 0.627 | -0.010 [-0.052, 0.023] | 0.761 | 0.757 | 1300 |
| Empty answers | 66 | 0.362 | 0.404 | -0.042 [-0.100, 0.004] | 0.461 | 0.481 | 1300 |
| Lists complete, strict | 35 | 0.171 | 0.171 | 0.000 [0.000, 0.000] | 0.130 | 0.130 | 460 |
| Lists complete, lenient | 35 | 0.200 | 0.200 | 0.000 [0.000, 0.000] | 0.152 | 0.152 | 460 |
| Lists exact, strict | 35 | 0.171 | 0.171 | 0.000 [0.000, 0.000] | 0.130 | 0.130 | 460 |
| Lists exact, lenient | 35 | 0.200 | 0.200 | 0.000 [0.000, 0.000] | 0.152 | 0.152 | 460 |
| Returned without match, in the report, strict | 47 | 0.461 | 0.451 | 0.011 [-0.021, 0.053] | 0.277 | 0.277 | 1300 |
| Returned without match, not in the report, strict | 47 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 0.000 | 1300 |
| Returned without match, in the report, lenient | 47 | 0.382 | 0.373 | 0.010 [-0.023, 0.052] | 0.239 | 0.243 | 1300 |
| Returned without match, not in the report, lenient | 47 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 0.000 | 1300 |
| Amounts with the same value and a different sign | 14 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 0.000 | 260 |

#### Unlabelled pairs (1101)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.684 | 0.698 | -0.014 [-0.030, 0.001] | 0.743 | 0.747 | 11010 |
| Non-empty answers | 108 | 0.316 | 0.302 | 0.014 [-0.001, 0.030] | 0.257 | 0.253 | 11010 |

#### Sensitivity, labelled single-value pairs with one annotated value (1281)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.732 | 0.734 | -0.001 [-0.007, 0.004] | 0.751 | 0.750 | 12810 |
| Recall, lenient | 106 | 0.834 | 0.834 | -0.000 [-0.004, 0.004] | 0.854 | 0.853 | 12810 |
| Support, strict | 104 | 0.805 | 0.808 | -0.003 [-0.009, 0.003] | 0.812 | 0.814 | 12810 |
| Support, lenient | 104 | 0.917 | 0.919 | -0.001 [-0.005, 0.003] | 0.924 | 0.926 | 12810 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1679)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.745 | 0.749 | -0.004 [-0.012, 0.003] | 0.734 | 0.726 | 16790 |
| Recall, lenient | 106 | 0.844 | 0.847 | -0.003 [-0.010, 0.003] | 0.802 | 0.794 | 16790 |
| Support, strict | 105 | 0.810 | 0.808 | 0.001 [-0.007, 0.012] | 0.798 | 0.798 | 16790 |
| Support, lenient | 105 | 0.915 | 0.913 | 0.002 [-0.004, 0.009] | 0.871 | 0.872 | 16790 |

## gemma4-31b-cloud, validation replica

### single against A

#### Labelled pairs, all (1747)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 108 | 0.814 | 0.743 | 0.071 [0.047, 0.096] | 0.811 | 0.759 | 17470 |
| Recall, lenient | 108 | 0.905 | 0.825 | 0.080 [0.057, 0.105] | 0.878 | 0.821 | 17470 |
| Support, strict | 108 | 0.822 | 0.813 | 0.009 [-0.012, 0.031] | 0.835 | 0.805 | 17470 |
| Support, lenient | 108 | 0.914 | 0.900 | 0.014 [-0.004, 0.032] | 0.905 | 0.870 | 17470 |
| Empty answers | 108 | 0.011 | 0.087 | -0.075 [-0.101, -0.051] | 0.011 | 0.068 | 17470 |
| Lists complete, strict | 97 | 0.526 | 0.513 | 0.013 [-0.033, 0.060] | 0.481 | 0.468 | 2000 |
| Lists complete, lenient | 97 | 0.565 | 0.542 | 0.023 [-0.024, 0.070] | 0.525 | 0.500 | 2000 |
| Lists exact, strict | 97 | 0.429 | 0.405 | 0.024 [-0.022, 0.072] | 0.388 | 0.364 | 2000 |
| Lists exact, lenient | 97 | 0.452 | 0.415 | 0.037 [-0.010, 0.086] | 0.411 | 0.376 | 2000 |
| Returned without match, in the report, strict | 108 | 0.163 | 0.181 | -0.019 [-0.039, 0.002] | 0.150 | 0.190 | 17470 |
| Returned without match, not in the report, strict | 108 | 0.015 | 0.006 | 0.009 [0.003, 0.016] | 0.015 | 0.005 | 17470 |
| Returned without match, in the report, lenient | 108 | 0.074 | 0.096 | -0.022 [-0.039, -0.004] | 0.083 | 0.125 | 17470 |
| Returned without match, not in the report, lenient | 108 | 0.012 | 0.005 | 0.008 [0.002, 0.014] | 0.012 | 0.004 | 17470 |
| Amounts with the same value and a different sign | 93 | 0.004 | 0.002 | 0.003 [0.000, 0.008] | 0.005 | 0.002 | 4090 |

#### Covered pairs (1638)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 108 | 0.823 | 0.793 | 0.031 [0.010, 0.052] | 0.830 | 0.814 | 16380 |
| Recall, lenient | 108 | 0.915 | 0.877 | 0.038 [0.018, 0.058] | 0.903 | 0.882 | 16380 |
| Support, strict | 108 | 0.831 | 0.822 | 0.009 [-0.012, 0.029] | 0.848 | 0.828 | 16380 |
| Support, lenient | 108 | 0.923 | 0.909 | 0.014 [-0.001, 0.030] | 0.923 | 0.897 | 16380 |
| Empty answers | 108 | 0.009 | 0.040 | -0.031 [-0.047, -0.016] | 0.010 | 0.034 | 16380 |
| Lists complete, strict | 95 | 0.547 | 0.585 | -0.038 [-0.075, -0.002] | 0.521 | 0.564 | 1640 |
| Lists complete, lenient | 95 | 0.579 | 0.611 | -0.032 [-0.067, 0.003] | 0.563 | 0.597 | 1640 |
| Lists exact, strict | 95 | 0.443 | 0.446 | -0.003 [-0.052, 0.046] | 0.426 | 0.438 | 1640 |
| Lists exact, lenient | 95 | 0.461 | 0.455 | 0.005 [-0.045, 0.054] | 0.449 | 0.451 | 1640 |
| Returned without match, in the report, strict | 108 | 0.156 | 0.171 | -0.016 [-0.035, 0.003] | 0.137 | 0.167 | 16380 |
| Returned without match, not in the report, strict | 108 | 0.013 | 0.007 | 0.007 [0.000, 0.014] | 0.014 | 0.005 | 16380 |
| Returned without match, in the report, lenient | 108 | 0.066 | 0.086 | -0.020 [-0.035, -0.006] | 0.065 | 0.099 | 16380 |
| Returned without match, not in the report, lenient | 108 | 0.011 | 0.005 | 0.006 [0.000, 0.012] | 0.012 | 0.004 | 16380 |
| Amounts with the same value and a different sign | 92 | 0.002 | 0.002 | 0.000 [0.000, 0.000] | 0.003 | 0.003 | 3930 |

#### Missed pairs (109)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 55 | 0.711 | 0.186 | 0.525 [0.419, 0.635] | 0.690 | 0.415 | 1090 |
| Recall, lenient | 55 | 0.753 | 0.221 | 0.532 [0.423, 0.644] | 0.724 | 0.440 | 1090 |
| Support, strict | 33 | 0.703 | 0.533 | 0.170 [0.048, 0.301] | 0.748 | 0.600 | 1090 |
| Support, lenient | 33 | 0.736 | 0.601 | 0.135 [0.035, 0.243] | 0.785 | 0.637 | 1090 |
| Empty answers | 55 | 0.032 | 0.508 | -0.476 [-0.597, -0.355] | 0.026 | 0.579 | 1090 |
| Lists complete, strict | 28 | 0.290 | 0.021 | 0.269 [0.126, 0.429] | 0.300 | 0.031 | 360 |
| Lists complete, lenient | 28 | 0.362 | 0.061 | 0.301 [0.154, 0.462] | 0.356 | 0.061 | 360 |
| Lists exact, strict | 28 | 0.234 | 0.021 | 0.212 [0.080, 0.371] | 0.211 | 0.031 | 360 |
| Lists exact, lenient | 28 | 0.270 | 0.025 | 0.245 [0.104, 0.404] | 0.239 | 0.033 | 360 |
| Returned without match, in the report, strict | 33 | 0.268 | 0.464 | -0.196 [-0.320, -0.080] | 0.234 | 0.396 | 1090 |
| Returned without match, not in the report, strict | 33 | 0.029 | 0.003 | 0.026 [-0.002, 0.058] | 0.018 | 0.004 | 1090 |
| Returned without match, in the report, lenient | 33 | 0.245 | 0.396 | -0.151 [-0.255, -0.056] | 0.201 | 0.359 | 1090 |
| Returned without match, not in the report, lenient | 33 | 0.019 | 0.003 | 0.016 [-0.006, 0.043] | 0.015 | 0.004 | 1090 |
| Amounts with the same value and a different sign | 9 | 0.056 | 0.000 | 0.056 [0.000, 0.167] | 0.062 | 0.000 | 160 |

#### Unlabelled pairs (1061)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.614 | 0.659 | -0.045 [-0.071, -0.021] | 0.638 | 0.701 | 10610 |
| Non-empty answers | 108 | 0.386 | 0.341 | 0.045 [0.021, 0.071] | 0.362 | 0.299 | 10610 |

#### Sensitivity, labelled single-value pairs with one annotated value (1334)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 107 | 0.806 | 0.730 | 0.076 [0.046, 0.107] | 0.818 | 0.748 | 13340 |
| Recall, lenient | 107 | 0.910 | 0.823 | 0.087 [0.058, 0.117] | 0.924 | 0.844 | 13340 |
| Support, strict | 107 | 0.812 | 0.804 | 0.009 [-0.017, 0.035] | 0.824 | 0.808 | 13340 |
| Support, lenient | 107 | 0.917 | 0.905 | 0.013 [-0.010, 0.035] | 0.931 | 0.912 | 13340 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1713)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 108 | 0.826 | 0.752 | 0.074 [0.050, 0.100] | 0.818 | 0.765 | 17130 |
| Recall, lenient | 108 | 0.919 | 0.835 | 0.084 [0.060, 0.110] | 0.886 | 0.828 | 17130 |
| Support, strict | 108 | 0.831 | 0.817 | 0.014 [-0.008, 0.035] | 0.841 | 0.807 | 17130 |
| Support, lenient | 108 | 0.923 | 0.904 | 0.019 [0.001, 0.036] | 0.910 | 0.873 | 17130 |

## haiku-5.5-cloud, test (benchmark 4)

### single against A

#### Labelled pairs, all (1707)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.788 | 0.737 | 0.051 [0.029, 0.073] | 0.766 | 0.709 | 17070 |
| Recall, lenient | 106 | 0.886 | 0.840 | 0.046 [0.025, 0.068] | 0.835 | 0.792 | 17070 |
| Support, strict | 105 | 0.814 | 0.798 | 0.016 [-0.002, 0.034] | 0.815 | 0.775 | 17070 |
| Support, lenient | 105 | 0.913 | 0.909 | 0.004 [-0.010, 0.018] | 0.889 | 0.866 | 17070 |
| Empty answers | 106 | 0.030 | 0.075 | -0.045 [-0.064, -0.028] | 0.021 | 0.064 | 17070 |
| Lists complete, strict | 98 | 0.429 | 0.440 | -0.011 [-0.057, 0.031] | 0.381 | 0.382 | 2040 |
| Lists complete, lenient | 98 | 0.467 | 0.484 | -0.017 [-0.064, 0.025] | 0.425 | 0.431 | 2040 |
| Lists exact, strict | 98 | 0.371 | 0.346 | 0.025 [-0.029, 0.084] | 0.320 | 0.297 | 2040 |
| Lists exact, lenient | 98 | 0.393 | 0.367 | 0.025 [-0.030, 0.084] | 0.340 | 0.319 | 2040 |
| Returned without match, in the report, strict | 105 | 0.166 | 0.192 | -0.026 [-0.044, -0.009] | 0.166 | 0.218 | 17070 |
| Returned without match, not in the report, strict | 105 | 0.020 | 0.010 | 0.010 [0.005, 0.016] | 0.019 | 0.007 | 17070 |
| Returned without match, in the report, lenient | 105 | 0.075 | 0.087 | -0.012 [-0.025, 0.002] | 0.097 | 0.129 | 17070 |
| Returned without match, not in the report, lenient | 105 | 0.012 | 0.004 | 0.007 [0.003, 0.013] | 0.014 | 0.004 | 17070 |
| Amounts with the same value and a different sign | 88 | 0.006 | 0.003 | 0.003 [0.000, 0.009] | 0.005 | 0.003 | 3880 |

#### Covered pairs (1577)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.800 | 0.783 | 0.018 [-0.000, 0.035] | 0.805 | 0.781 | 15770 |
| Recall, lenient | 106 | 0.900 | 0.891 | 0.009 [-0.008, 0.025] | 0.882 | 0.877 | 15770 |
| Support, strict | 105 | 0.822 | 0.815 | 0.007 [-0.010, 0.024] | 0.818 | 0.788 | 15770 |
| Support, lenient | 105 | 0.923 | 0.928 | -0.005 [-0.020, 0.008] | 0.897 | 0.884 | 15770 |
| Empty answers | 106 | 0.027 | 0.042 | -0.015 [-0.027, -0.003] | 0.018 | 0.034 | 15770 |
| Lists complete, strict | 92 | 0.463 | 0.485 | -0.021 [-0.068, 0.021] | 0.433 | 0.459 | 1580 |
| Lists complete, lenient | 92 | 0.497 | 0.529 | -0.033 [-0.079, 0.010] | 0.477 | 0.516 | 1580 |
| Lists exact, strict | 92 | 0.388 | 0.364 | 0.024 [-0.042, 0.094] | 0.356 | 0.349 | 1580 |
| Lists exact, lenient | 92 | 0.405 | 0.382 | 0.023 [-0.043, 0.093] | 0.376 | 0.371 | 1580 |
| Returned without match, in the report, strict | 105 | 0.159 | 0.176 | -0.017 [-0.033, -0.000] | 0.165 | 0.205 | 15770 |
| Returned without match, not in the report, strict | 105 | 0.019 | 0.010 | 0.010 [0.004, 0.016] | 0.017 | 0.007 | 15770 |
| Returned without match, in the report, lenient | 105 | 0.067 | 0.069 | -0.001 [-0.014, 0.011] | 0.092 | 0.112 | 15770 |
| Returned without match, not in the report, lenient | 105 | 0.010 | 0.003 | 0.007 [0.002, 0.012] | 0.011 | 0.004 | 15770 |
| Amounts with the same value and a different sign | 84 | 0.004 | 0.004 | 0.000 [0.000, 0.000] | 0.003 | 0.003 | 3620 |

#### Missed pairs (130)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 66 | 0.630 | 0.276 | 0.355 [0.256, 0.458] | 0.616 | 0.434 | 1300 |
| Recall, lenient | 66 | 0.702 | 0.337 | 0.365 [0.268, 0.465] | 0.654 | 0.468 | 1300 |
| Support, strict | 50 | 0.661 | 0.496 | 0.164 [0.064, 0.275] | 0.799 | 0.699 | 1300 |
| Support, lenient | 50 | 0.743 | 0.599 | 0.144 [0.067, 0.233] | 0.848 | 0.754 | 1300 |
| Empty answers | 66 | 0.068 | 0.350 | -0.282 [-0.387, -0.181] | 0.056 | 0.438 | 1300 |
| Lists complete, strict | 35 | 0.227 | 0.154 | 0.073 [-0.001, 0.164] | 0.204 | 0.117 | 460 |
| Lists complete, lenient | 35 | 0.276 | 0.183 | 0.093 [0.016, 0.189] | 0.248 | 0.139 | 460 |
| Lists exact, strict | 35 | 0.220 | 0.154 | 0.066 [-0.009, 0.157] | 0.193 | 0.117 | 460 |
| Lists exact, lenient | 35 | 0.251 | 0.183 | 0.069 [-0.006, 0.161] | 0.217 | 0.139 | 460 |
| Returned without match, in the report, strict | 50 | 0.294 | 0.489 | -0.196 [-0.303, -0.100] | 0.168 | 0.292 | 1300 |
| Returned without match, not in the report, strict | 50 | 0.046 | 0.014 | 0.031 [0.008, 0.058] | 0.033 | 0.009 | 1300 |
| Returned without match, in the report, lenient | 50 | 0.213 | 0.387 | -0.174 [-0.263, -0.099] | 0.122 | 0.238 | 1300 |
| Returned without match, not in the report, lenient | 50 | 0.044 | 0.014 | 0.030 [0.008, 0.055] | 0.030 | 0.008 | 1300 |
| Amounts with the same value and a different sign | 14 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.038 | 0.000 | 260 |

#### Unlabelled pairs (1101)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.637 | 0.692 | -0.055 [-0.085, -0.026] | 0.660 | 0.746 | 11010 |
| Non-empty answers | 108 | 0.363 | 0.308 | 0.055 [0.026, 0.085] | 0.340 | 0.254 | 11010 |

#### Sensitivity, labelled single-value pairs with one annotated value (1281)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.788 | 0.727 | 0.060 [0.034, 0.088] | 0.803 | 0.747 | 12810 |
| Recall, lenient | 106 | 0.894 | 0.835 | 0.059 [0.032, 0.089] | 0.912 | 0.856 | 12810 |
| Support, strict | 105 | 0.809 | 0.795 | 0.014 [-0.009, 0.037] | 0.821 | 0.808 | 12810 |
| Support, lenient | 105 | 0.919 | 0.913 | 0.005 [-0.014, 0.023] | 0.932 | 0.927 | 12810 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1679)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.798 | 0.745 | 0.053 [0.031, 0.076] | 0.772 | 0.714 | 16790 |
| Recall, lenient | 106 | 0.897 | 0.850 | 0.048 [0.026, 0.070] | 0.842 | 0.798 | 16790 |
| Support, strict | 105 | 0.816 | 0.800 | 0.016 [-0.002, 0.034] | 0.817 | 0.777 | 16790 |
| Support, lenient | 105 | 0.916 | 0.913 | 0.004 [-0.011, 0.018] | 0.891 | 0.868 | 16790 |

### single against B

#### Labelled pairs, all (1707)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.788 | 0.739 | 0.049 [0.027, 0.071] | 0.766 | 0.726 | 17070 |
| Recall, lenient | 106 | 0.886 | 0.842 | 0.044 [0.023, 0.066] | 0.835 | 0.800 | 17070 |
| Support, strict | 105 | 0.814 | 0.799 | 0.015 [-0.003, 0.033] | 0.815 | 0.787 | 17070 |
| Support, lenient | 105 | 0.913 | 0.908 | 0.005 [-0.011, 0.019] | 0.889 | 0.867 | 17070 |
| Empty answers | 106 | 0.030 | 0.071 | -0.040 [-0.059, -0.023] | 0.021 | 0.059 | 17070 |
| Lists complete, strict | 98 | 0.429 | 0.427 | 0.002 [-0.046, 0.046] | 0.381 | 0.370 | 2040 |
| Lists complete, lenient | 98 | 0.467 | 0.473 | -0.005 [-0.053, 0.040] | 0.425 | 0.421 | 2040 |
| Lists exact, strict | 98 | 0.371 | 0.352 | 0.020 [-0.040, 0.081] | 0.320 | 0.298 | 2040 |
| Lists exact, lenient | 98 | 0.393 | 0.380 | 0.013 [-0.046, 0.075] | 0.340 | 0.326 | 2040 |
| Returned without match, in the report, strict | 105 | 0.166 | 0.192 | -0.026 [-0.044, -0.008] | 0.166 | 0.207 | 17070 |
| Returned without match, not in the report, strict | 105 | 0.020 | 0.009 | 0.011 [0.006, 0.017] | 0.019 | 0.007 | 17070 |
| Returned without match, in the report, lenient | 105 | 0.075 | 0.087 | -0.012 [-0.026, 0.002] | 0.097 | 0.129 | 17070 |
| Returned without match, not in the report, lenient | 105 | 0.012 | 0.004 | 0.008 [0.003, 0.013] | 0.014 | 0.004 | 17070 |
| Amounts with the same value and a different sign | 88 | 0.006 | 0.003 | 0.003 [0.000, 0.009] | 0.005 | 0.003 | 3880 |

#### Covered pairs (1568)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.801 | 0.787 | 0.015 [-0.003, 0.032] | 0.816 | 0.800 | 15680 |
| Recall, lenient | 106 | 0.901 | 0.896 | 0.006 [-0.011, 0.022] | 0.896 | 0.889 | 15680 |
| Support, strict | 105 | 0.822 | 0.817 | 0.005 [-0.013, 0.022] | 0.817 | 0.799 | 15680 |
| Support, lenient | 105 | 0.923 | 0.929 | -0.006 [-0.021, 0.008] | 0.897 | 0.887 | 15680 |
| Empty answers | 106 | 0.027 | 0.037 | -0.010 [-0.022, 0.001] | 0.018 | 0.028 | 15680 |
| Lists complete, strict | 90 | 0.469 | 0.484 | -0.015 [-0.063, 0.029] | 0.443 | 0.464 | 1520 |
| Lists complete, lenient | 90 | 0.503 | 0.529 | -0.026 [-0.074, 0.018] | 0.489 | 0.526 | 1520 |
| Lists exact, strict | 90 | 0.391 | 0.384 | 0.008 [-0.062, 0.082] | 0.364 | 0.367 | 1520 |
| Lists exact, lenient | 90 | 0.409 | 0.409 | 0.000 [-0.071, 0.073] | 0.384 | 0.399 | 1520 |
| Returned without match, in the report, strict | 105 | 0.159 | 0.174 | -0.015 [-0.033, 0.002] | 0.167 | 0.195 | 15680 |
| Returned without match, not in the report, strict | 105 | 0.019 | 0.009 | 0.011 [0.005, 0.017] | 0.016 | 0.007 | 15680 |
| Returned without match, in the report, lenient | 105 | 0.067 | 0.068 | -0.001 [-0.015, 0.013] | 0.093 | 0.109 | 15680 |
| Returned without match, not in the report, lenient | 105 | 0.010 | 0.003 | 0.007 [0.002, 0.013] | 0.011 | 0.004 | 15680 |
| Amounts with the same value and a different sign | 84 | 0.004 | 0.004 | 0.000 [0.000, 0.000] | 0.003 | 0.003 | 3620 |

#### Missed pairs (139)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 68 | 0.633 | 0.282 | 0.351 [0.259, 0.449] | 0.607 | 0.489 | 1390 |
| Recall, lenient | 68 | 0.701 | 0.336 | 0.365 [0.272, 0.461] | 0.642 | 0.516 | 1390 |
| Support, strict | 53 | 0.678 | 0.492 | 0.187 [0.093, 0.289] | 0.808 | 0.730 | 1390 |
| Support, lenient | 53 | 0.754 | 0.577 | 0.176 [0.099, 0.266] | 0.855 | 0.770 | 1390 |
| Empty answers | 68 | 0.073 | 0.334 | -0.261 [-0.364, -0.163] | 0.062 | 0.414 | 1390 |
| Lists complete, strict | 37 | 0.210 | 0.122 | 0.089 [0.021, 0.172] | 0.200 | 0.096 | 520 |
| Lists complete, lenient | 37 | 0.256 | 0.149 | 0.108 [0.039, 0.192] | 0.238 | 0.115 | 520 |
| Lists exact, strict | 37 | 0.204 | 0.119 | 0.085 [0.018, 0.168] | 0.190 | 0.094 | 520 |
| Lists exact, lenient | 37 | 0.233 | 0.146 | 0.087 [0.020, 0.171] | 0.212 | 0.113 | 520 |
| Returned without match, in the report, strict | 53 | 0.277 | 0.493 | -0.217 [-0.318, -0.124] | 0.160 | 0.264 | 1390 |
| Returned without match, not in the report, strict | 53 | 0.045 | 0.015 | 0.030 [0.001, 0.061] | 0.032 | 0.006 | 1390 |
| Returned without match, in the report, lenient | 53 | 0.204 | 0.408 | -0.204 [-0.293, -0.127] | 0.117 | 0.224 | 1390 |
| Returned without match, not in the report, lenient | 53 | 0.042 | 0.015 | 0.028 [-0.001, 0.058] | 0.028 | 0.006 | 1390 |
| Amounts with the same value and a different sign | 14 | 0.071 | 0.000 | 0.071 [0.000, 0.214] | 0.038 | 0.000 | 260 |

#### Unlabelled pairs (1101)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.637 | 0.665 | -0.028 [-0.060, 0.005] | 0.660 | 0.716 | 11010 |
| Non-empty answers | 108 | 0.363 | 0.335 | 0.028 [-0.005, 0.060] | 0.340 | 0.284 | 11010 |

#### Sensitivity, labelled single-value pairs with one annotated value (1281)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.788 | 0.731 | 0.057 [0.030, 0.086] | 0.803 | 0.750 | 12810 |
| Recall, lenient | 106 | 0.894 | 0.838 | 0.056 [0.028, 0.086] | 0.912 | 0.860 | 12810 |
| Support, strict | 105 | 0.809 | 0.795 | 0.014 [-0.009, 0.037] | 0.821 | 0.807 | 12810 |
| Support, lenient | 105 | 0.919 | 0.914 | 0.005 [-0.014, 0.023] | 0.932 | 0.925 | 12810 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1679)

| Measure | Reports | single | B | Difference single − B [95% CI] | Pooled single | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.798 | 0.745 | 0.053 [0.031, 0.076] | 0.772 | 0.729 | 16790 |
| Recall, lenient | 106 | 0.897 | 0.849 | 0.049 [0.027, 0.071] | 0.842 | 0.804 | 16790 |
| Support, strict | 105 | 0.816 | 0.801 | 0.015 [-0.004, 0.033] | 0.817 | 0.789 | 16790 |
| Support, lenient | 105 | 0.916 | 0.912 | 0.004 [-0.011, 0.019] | 0.891 | 0.869 | 16790 |

### A against B

Pairs by class in A (rows) and in B (columns):

| A \ B | covered | missed | unlabelled |
|---|---|---|---|
| covered | 1568 | 9 | 0 |
| missed | 0 | 130 | 0 |
| unlabelled | 0 | 0 | 1101 |

#### Labelled pairs, all (classes of A and B together) (1707)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.737 | 0.739 | -0.002 [-0.008, 0.004] | 0.709 | 0.726 | 17070 |
| Recall, lenient | 106 | 0.840 | 0.842 | -0.002 [-0.007, 0.003] | 0.792 | 0.800 | 17070 |
| Support, strict | 105 | 0.798 | 0.799 | -0.001 [-0.006, 0.005] | 0.775 | 0.787 | 17070 |
| Support, lenient | 105 | 0.909 | 0.908 | 0.000 [-0.005, 0.006] | 0.866 | 0.867 | 17070 |
| Empty answers | 106 | 0.075 | 0.071 | 0.005 [0.001, 0.010] | 0.064 | 0.059 | 17070 |
| Lists complete, strict | 98 | 0.440 | 0.427 | 0.012 [-0.032, 0.054] | 0.382 | 0.370 | 2040 |
| Lists complete, lenient | 98 | 0.484 | 0.473 | 0.011 [-0.032, 0.052] | 0.431 | 0.421 | 2040 |
| Lists exact, strict | 98 | 0.346 | 0.352 | -0.006 [-0.046, 0.030] | 0.297 | 0.298 | 2040 |
| Lists exact, lenient | 98 | 0.367 | 0.380 | -0.013 [-0.051, 0.021] | 0.319 | 0.326 | 2040 |
| Returned without match, in the report, strict | 105 | 0.192 | 0.192 | 0.000 [-0.006, 0.006] | 0.218 | 0.207 | 17070 |
| Returned without match, not in the report, strict | 105 | 0.010 | 0.009 | 0.001 [-0.001, 0.004] | 0.007 | 0.007 | 17070 |
| Returned without match, in the report, lenient | 105 | 0.087 | 0.087 | -0.000 [-0.006, 0.005] | 0.129 | 0.129 | 17070 |
| Returned without match, not in the report, lenient | 105 | 0.004 | 0.004 | 0.000 [-0.001, 0.002] | 0.004 | 0.004 | 17070 |
| Amounts with the same value and a different sign | 88 | 0.003 | 0.003 | 0.000 [0.000, 0.000] | 0.003 | 0.003 | 3880 |

#### Covered pairs, same class in A and B (1568)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.784 | 0.787 | -0.003 [-0.009, 0.003] | 0.785 | 0.800 | 15680 |
| Recall, lenient | 106 | 0.893 | 0.896 | -0.003 [-0.009, 0.002] | 0.883 | 0.889 | 15680 |
| Support, strict | 105 | 0.815 | 0.817 | -0.002 [-0.007, 0.002] | 0.788 | 0.799 | 15680 |
| Support, lenient | 105 | 0.928 | 0.929 | -0.001 [-0.005, 0.003] | 0.886 | 0.887 | 15680 |
| Empty answers | 106 | 0.042 | 0.037 | 0.004 [0.001, 0.009] | 0.033 | 0.028 | 15680 |
| Lists complete, strict | 90 | 0.497 | 0.484 | 0.013 [-0.034, 0.058] | 0.478 | 0.464 | 1520 |
| Lists complete, lenient | 90 | 0.543 | 0.529 | 0.014 [-0.032, 0.057] | 0.537 | 0.526 | 1520 |
| Lists exact, strict | 90 | 0.373 | 0.384 | -0.011 [-0.052, 0.028] | 0.362 | 0.367 | 1520 |
| Lists exact, lenient | 90 | 0.391 | 0.409 | -0.017 [-0.057, 0.019] | 0.386 | 0.399 | 1520 |
| Returned without match, in the report, strict | 105 | 0.175 | 0.174 | 0.001 [-0.004, 0.007] | 0.204 | 0.195 | 15680 |
| Returned without match, not in the report, strict | 105 | 0.010 | 0.009 | 0.001 [-0.001, 0.005] | 0.007 | 0.007 | 15680 |
| Returned without match, in the report, lenient | 105 | 0.069 | 0.068 | 0.001 [-0.004, 0.005] | 0.110 | 0.109 | 15680 |
| Returned without match, not in the report, lenient | 105 | 0.003 | 0.003 | 0.000 [-0.001, 0.002] | 0.004 | 0.004 | 15680 |
| Amounts with the same value and a different sign | 84 | 0.004 | 0.004 | 0.000 [0.000, 0.000] | 0.003 | 0.003 | 3620 |

#### Missed pairs, same class in A and B (130)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 66 | 0.276 | 0.281 | -0.006 [-0.032, 0.013] | 0.434 | 0.492 | 1300 |
| Recall, lenient | 66 | 0.337 | 0.337 | -0.001 [-0.010, 0.009] | 0.468 | 0.520 | 1300 |
| Support, strict | 50 | 0.496 | 0.500 | -0.004 [-0.040, 0.024] | 0.699 | 0.731 | 1300 |
| Support, lenient | 50 | 0.599 | 0.590 | 0.009 [-0.010, 0.035] | 0.754 | 0.772 | 1300 |
| Empty answers | 66 | 0.350 | 0.347 | 0.003 [-0.021, 0.031] | 0.438 | 0.435 | 1300 |
| Lists complete, strict | 35 | 0.154 | 0.143 | 0.011 [0.000, 0.034] | 0.117 | 0.109 | 460 |
| Lists complete, lenient | 35 | 0.183 | 0.171 | 0.011 [0.000, 0.034] | 0.139 | 0.130 | 460 |
| Lists exact, strict | 35 | 0.154 | 0.140 | 0.014 [0.000, 0.040] | 0.117 | 0.107 | 460 |
| Lists exact, lenient | 35 | 0.183 | 0.169 | 0.014 [0.000, 0.040] | 0.139 | 0.128 | 460 |
| Returned without match, in the report, strict | 50 | 0.469 | 0.467 | 0.003 [-0.030, 0.046] | 0.292 | 0.263 | 1300 |
| Returned without match, not in the report, strict | 50 | 0.034 | 0.034 | 0.001 [-0.020, 0.015] | 0.009 | 0.007 | 1300 |
| Returned without match, in the report, lenient | 50 | 0.367 | 0.377 | -0.009 [-0.024, 0.004] | 0.238 | 0.222 | 1300 |
| Returned without match, not in the report, lenient | 50 | 0.034 | 0.034 | 0.000 [-0.020, 0.015] | 0.008 | 0.007 | 1300 |
| Amounts with the same value and a different sign | 14 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 0.000 | 260 |

#### Unlabelled pairs (1101)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.692 | 0.665 | 0.027 [0.010, 0.045] | 0.746 | 0.716 | 11010 |
| Non-empty answers | 108 | 0.308 | 0.335 | -0.027 [-0.045, -0.010] | 0.254 | 0.284 | 11010 |

#### Sensitivity, labelled single-value pairs with one annotated value (1281)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.727 | 0.731 | -0.003 [-0.007, 0.001] | 0.747 | 0.750 | 12810 |
| Recall, lenient | 106 | 0.835 | 0.838 | -0.003 [-0.007, 0.001] | 0.856 | 0.860 | 12810 |
| Support, strict | 105 | 0.795 | 0.795 | -0.001 [-0.007, 0.006] | 0.808 | 0.807 | 12810 |
| Support, lenient | 105 | 0.913 | 0.914 | -0.000 [-0.006, 0.005] | 0.927 | 0.925 | 12810 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1679)

| Measure | Reports | A | B | Difference A − B [95% CI] | Pooled A | Pooled B | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 106 | 0.745 | 0.745 | 0.000 [-0.006, 0.006] | 0.714 | 0.729 | 16790 |
| Recall, lenient | 106 | 0.850 | 0.849 | 0.001 [-0.004, 0.005] | 0.798 | 0.804 | 16790 |
| Support, strict | 105 | 0.800 | 0.801 | -0.001 [-0.006, 0.005] | 0.777 | 0.789 | 16790 |
| Support, lenient | 105 | 0.913 | 0.912 | 0.000 [-0.004, 0.005] | 0.868 | 0.869 | 16790 |

## haiku-5.5-cloud, validation replica

### single against A

#### Labelled pairs, all (1747)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 108 | 0.801 | 0.746 | 0.055 [0.035, 0.077] | 0.797 | 0.750 | 17470 |
| Recall, lenient | 108 | 0.893 | 0.831 | 0.062 [0.041, 0.085] | 0.872 | 0.835 | 17470 |
| Support, strict | 108 | 0.809 | 0.812 | -0.003 [-0.017, 0.012] | 0.799 | 0.789 | 17470 |
| Support, lenient | 108 | 0.901 | 0.903 | -0.002 [-0.014, 0.010] | 0.874 | 0.878 | 17470 |
| Empty answers | 108 | 0.017 | 0.090 | -0.073 [-0.098, -0.050] | 0.017 | 0.072 | 17470 |
| Lists complete, strict | 97 | 0.487 | 0.468 | 0.019 [-0.035, 0.072] | 0.446 | 0.427 | 2000 |
| Lists complete, lenient | 97 | 0.532 | 0.518 | 0.015 [-0.041, 0.069] | 0.497 | 0.484 | 2000 |
| Lists exact, strict | 97 | 0.369 | 0.369 | 0.001 [-0.054, 0.055] | 0.332 | 0.335 | 2000 |
| Lists exact, lenient | 97 | 0.387 | 0.389 | -0.002 [-0.057, 0.053] | 0.349 | 0.357 | 2000 |
| Returned without match, in the report, strict | 108 | 0.165 | 0.180 | -0.015 [-0.031, -0.000] | 0.178 | 0.202 | 17470 |
| Returned without match, not in the report, strict | 108 | 0.026 | 0.008 | 0.018 [0.011, 0.026] | 0.023 | 0.009 | 17470 |
| Returned without match, in the report, lenient | 108 | 0.083 | 0.093 | -0.009 [-0.022, 0.003] | 0.111 | 0.116 | 17470 |
| Returned without match, not in the report, lenient | 108 | 0.016 | 0.004 | 0.012 [0.006, 0.019] | 0.015 | 0.006 | 17470 |
| Amounts with the same value and a different sign | 93 | 0.004 | 0.002 | 0.003 [0.000, 0.008] | 0.005 | 0.002 | 4090 |

#### Covered pairs (1638)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 108 | 0.815 | 0.796 | 0.018 [0.004, 0.034] | 0.820 | 0.805 | 16380 |
| Recall, lenient | 108 | 0.907 | 0.883 | 0.024 [0.008, 0.041] | 0.899 | 0.894 | 16380 |
| Support, strict | 108 | 0.821 | 0.828 | -0.007 [-0.020, 0.007] | 0.823 | 0.815 | 16380 |
| Support, lenient | 108 | 0.914 | 0.920 | -0.005 [-0.016, 0.006] | 0.902 | 0.906 | 16380 |
| Empty answers | 108 | 0.014 | 0.045 | -0.031 [-0.047, -0.017] | 0.016 | 0.039 | 16380 |
| Lists complete, strict | 95 | 0.498 | 0.524 | -0.026 [-0.077, 0.024] | 0.482 | 0.515 | 1640 |
| Lists complete, lenient | 95 | 0.536 | 0.569 | -0.034 [-0.085, 0.018] | 0.528 | 0.572 | 1640 |
| Lists exact, strict | 95 | 0.366 | 0.408 | -0.041 [-0.097, 0.014] | 0.362 | 0.402 | 1640 |
| Lists exact, lenient | 95 | 0.380 | 0.423 | -0.044 [-0.101, 0.011] | 0.377 | 0.423 | 1640 |
| Returned without match, in the report, strict | 108 | 0.157 | 0.164 | -0.007 [-0.020, 0.006] | 0.156 | 0.175 | 16380 |
| Returned without match, not in the report, strict | 108 | 0.021 | 0.008 | 0.014 [0.008, 0.020] | 0.021 | 0.009 | 16380 |
| Returned without match, in the report, lenient | 108 | 0.074 | 0.077 | -0.003 [-0.014, 0.008] | 0.085 | 0.089 | 16380 |
| Returned without match, not in the report, lenient | 108 | 0.012 | 0.004 | 0.008 [0.004, 0.013] | 0.013 | 0.006 | 16380 |
| Amounts with the same value and a different sign | 92 | 0.002 | 0.002 | 0.000 [0.000, 0.000] | 0.003 | 0.003 | 3930 |

#### Missed pairs (109)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 55 | 0.620 | 0.193 | 0.428 [0.324, 0.536] | 0.653 | 0.411 | 1090 |
| Recall, lenient | 55 | 0.694 | 0.230 | 0.464 [0.358, 0.575] | 0.702 | 0.464 | 1090 |
| Support, strict | 39 | 0.611 | 0.499 | 0.112 [0.026, 0.205] | 0.654 | 0.567 | 1090 |
| Support, lenient | 39 | 0.694 | 0.577 | 0.117 [0.033, 0.210] | 0.702 | 0.639 | 1090 |
| Empty answers | 55 | 0.040 | 0.486 | -0.447 [-0.562, -0.331] | 0.035 | 0.563 | 1090 |
| Lists complete, strict | 28 | 0.273 | 0.018 | 0.255 [0.118, 0.404] | 0.281 | 0.028 | 360 |
| Lists complete, lenient | 28 | 0.360 | 0.089 | 0.271 [0.135, 0.418] | 0.358 | 0.083 | 360 |
| Lists exact, strict | 28 | 0.214 | 0.018 | 0.196 [0.071, 0.350] | 0.197 | 0.028 | 360 |
| Lists exact, lenient | 28 | 0.250 | 0.057 | 0.193 [0.068, 0.346] | 0.225 | 0.058 | 360 |
| Returned without match, in the report, strict | 39 | 0.320 | 0.478 | -0.158 [-0.259, -0.062] | 0.314 | 0.425 | 1090 |
| Returned without match, not in the report, strict | 39 | 0.069 | 0.023 | 0.046 [0.014, 0.087] | 0.032 | 0.008 | 1090 |
| Returned without match, in the report, lenient | 39 | 0.273 | 0.401 | -0.128 [-0.214, -0.051] | 0.272 | 0.353 | 1090 |
| Returned without match, not in the report, lenient | 39 | 0.033 | 0.022 | 0.011 [-0.048, 0.060] | 0.025 | 0.008 | 1090 |
| Amounts with the same value and a different sign | 9 | 0.056 | 0.000 | 0.056 [0.000, 0.167] | 0.062 | 0.000 | 160 |

#### Unlabelled pairs (1061)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Empty answers | 108 | 0.642 | 0.676 | -0.034 [-0.060, -0.006] | 0.657 | 0.714 | 10610 |
| Non-empty answers | 108 | 0.358 | 0.324 | 0.034 [0.006, 0.060] | 0.343 | 0.286 | 10610 |

#### Sensitivity, labelled single-value pairs with one annotated value (1334)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 107 | 0.795 | 0.736 | 0.059 [0.033, 0.087] | 0.807 | 0.760 | 13340 |
| Recall, lenient | 107 | 0.898 | 0.829 | 0.069 [0.042, 0.098] | 0.911 | 0.859 | 13340 |
| Support, strict | 107 | 0.806 | 0.810 | -0.005 [-0.025, 0.016] | 0.820 | 0.825 | 13340 |
| Support, lenient | 107 | 0.911 | 0.914 | -0.003 [-0.019, 0.014] | 0.926 | 0.932 | 13340 |

#### Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts) (1713)

| Measure | Reports | single | A | Difference single − A [95% CI] | Pooled single | Pooled A | Answers |
|---|---|---|---|---|---|---|---|
| Recall, strict | 108 | 0.816 | 0.757 | 0.059 [0.038, 0.081] | 0.807 | 0.758 | 17130 |
| Recall, lenient | 108 | 0.909 | 0.843 | 0.065 [0.044, 0.088] | 0.882 | 0.843 | 17130 |
| Support, strict | 108 | 0.818 | 0.815 | 0.004 [-0.010, 0.018] | 0.804 | 0.790 | 17130 |
| Support, lenient | 108 | 0.911 | 0.907 | 0.004 [-0.007, 0.016] | 0.879 | 0.879 | 17130 |

