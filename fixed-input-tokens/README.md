# Same input in the graph and with the fixed input

In benchmarks 1, 2 and 3 the own component of an agent is measured by running it alone, 10 times, on the answer its
upstream node gave in one repetition of the graph (the fixed configurations `graph_fixed` and `split_fixed`). The
measure holds only if the agent, run this way, receives the same text it received in the graph. This check compares,
on the logs of the real runs, the input tokens of each agent in every fixed repetition with those of the same agent in
the graph, in the repetition whose answer the fixed configuration used (`base_rep` in `processed.csv`).

Model-free, read-only. It reads:

- `benchmark-1-2/results/run_2026-11-25_13-50-47/` (benchmarks 1 and 2);
- `benchmark-3/results/run_2026-12-01_12-17-56/` (benchmark 3, folder `benchmark-3/`).

Run from this folder:

```
python3 fixed_input_tokens.py > out.txt
```

Two runs give identical files (checked on 4 December 2026). It takes a few seconds.

## Results (`out.txt`)

Only Haiku gives a usable count. The Ollama service does not count the tokens it already holds in its cache, so the
lines of gemma and gpt-oss are printed but say nothing.

With Haiku the count is the same in every fixed repetition of every document x agent pair: benchmark 1 216 of 216
pairs (2,160 repetitions), benchmark 2 540 of 540 (5,400), benchmark 3 540 of 540 (5,400).

The check picks out the repetition only where the count of the graph at `base_rep` differs from that of another
repetition of the graph: benchmark 1 in 64 pairs of 216, benchmark 2 in 524 of 540, benchmark 3 in 457 of 540. In
benchmark 1 the answer of identity, which people and finances receive, often has the same length in every repetition,
so in the other 152 pairs the count would match any repetition.

## Limit

An equal count of tokens does not prove an equal text: it is an indirect check. The text a-graph gives an agent is not
written in the log at the level `info` used in the runs.
