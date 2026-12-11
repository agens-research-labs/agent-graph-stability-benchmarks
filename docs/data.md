# Data and licences

`benchmark-1-2/data/test.csv` is the test set of RealKIE, charities (arXiv 2403.20101), as published, licence
CC-BY-NC 4.0; its md5 (`5e465b62a17740351321ba6270cf5fa6`) is checked by `run.py` and written in
`benchmark-1-2/benchmark_config.yml`. Every benchmark uses its 108 reports.

`rules-unseen/data/` holds the train and val parts of the same dataset (322 and 108 reports). Both are used to check
the coverage of the benchmark 4 rules. The val part is also used to check the coverage of the benchmark 3 windows and
to run benchmark 4 again on reports never used to write its rules (`benchmark-4-val/`). Their checksums are in
`rules-unseen/README.md`.

The data are in the archive `paper_results.tar.xz`, with the results; `bench.py setup` extracts them.

## Licences

- The code (scripts, utilities, graphs, prompts, documentation): MIT licence, `LICENSE`.
- The data, and the saved answers and logs, which contain text of the reports: the licence of RealKIE, CC-BY-NC 4.0.
