# Counts for the hypothesis of the contained task

Model-free counts, done on 4 December 2026 after the graph of the rules (`benchmark-4/`), for a hypothesis of the
author: the task of RealKIE is already contained, since the benchmark is built to evaluate one model on one report, with
fixed fields and a closed set of possible answers; so the single node has little room to be unstable, and dividing the
report among agents gives them texts that overlap instead of disjoint subsets.

`overlap_count.py` reads only saved files (`benchmark-1-2/data/test.csv`, `benchmark-4/utilities/rules.py` and
the answers of the run in `benchmark-4/progress.json`) and calls no model. It gives:

1. for the single node, the share of report × short field whose answer is identical in all 10 repetitions, and the
   share of the total entropy carried by the 10% of pairs with the highest entropy;
2. for graphs A and B of `benchmark-4/`, the report × field where the agent has the labelled value of its field in its
   text and also a labelled value of the same kind that belongs to a field of another agent, on lines that do not hold
   its own value. The kinds were fixed before counting: dates, organizations and persons (see the docstring); the other
   fields (addresses, amounts, registration numbers, events and projects) are each read by one agent only;
3. for these pairs, with and without a foreign value, the mean entropy of the agent and the number of pairs whose answer
   is not identical in the 10 repetitions.

```
python3 overlap_count.py > out.txt      # about one minute; two runs identical
```

## Result of 4 December 2026 (`out.txt`)

- The single node gives the same answer in all 10 repetitions in 92.1% of the pairs with gemma and 85.9% with Haiku.
- In graph A 150 covered pairs have a foreign value of the same kind, almost all in the firm of the examiner (65) and
  the date of the examination (64), which read the lines of identity. Of these 150, the agent's answer is not identical
  in the 10 repetitions in 5 with gemma and 10 with Haiku. A test that removes the foreign value could improve at most
  these pairs: too few for a test, so no run was made.

## Limits

- The labels of the CSV do not mark every occurrence of a value: some foreign values are not counted.
- The comparison with and without a foreign value is between different pairs: an association, not a controlled test.
