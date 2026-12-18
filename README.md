# Stability and context containment of LLM agent graphs: benchmarks

The four main benchmarks compare extraction of 28 fields from 108 RealKIE charities test reports.
Each configuration schedules ten repetitions per report with a-graph 0.14.0. The analyses measure
answer stability, coverage of annotated values in the input and the frequency of empty answers.
Separate experiments replay individual agents, test context windows and check the rules on 108 validation
and 322 training reports. The validation replication compares the single node with graph A.

## Quick start

    pip install -r requirements.txt
    python3 bench.py setup      # extracts the saved results of the paper into paper_results/, checks them, read-only
    python3 bench.py            # an interactive menu
    python3 bench.py verify     # reruns every analysis without models and compares it with the paper (about 35 minutes)

`bench.py` never writes in `paper_results/`: every command works on a copy in `runs/`, so the results of the paper
cannot be overwritten. See [docs/reproduce.md](docs/reproduce.md).

## Benchmarks

The paper numbers the benchmarks by who chooses the context of the agents.

| Paper | Who chooses the context of the agents | Folder | Models |
|---|---|---|---|
| Benchmark 1 | nobody: every agent reads the whole report | `benchmark-1-2/` | gpt-oss, gemma, Haiku |
| Benchmark 2 | a model (split) copies the text of each agent | `benchmark-1-2/` | gpt-oss, gemma, Haiku |
| Benchmark 3 | a model (split) gives line numbers; a utility builds the text | `benchmark-3/` | gemma, Haiku |
| Benchmark 4 | code: keyword rules in a utility (graphs A and B) | `benchmark-4/` | gemma, Haiku |

Each experiment has a `README.md` or a `PROTOCOL.md` saying what it reads, how to run it and what it found.
[docs/paper-map.md](docs/paper-map.md) gives, for every result of the paper, its folder, its command and its saved run.

## The package

| Path | What it is |
|---|---|
| `bench.py` | the command line and the interactive menu: setup, runs, reports, checks, cleaning |
| `paper_results.tar.xz` | the saved results of the paper and the data: 343 files, 28.4 MB (about 460 MB extracted) |
| `paper_results.sha256` | the sha256 of each of those 343 files |
| `benchmark-1-2/` … `val-windows/` | the code, graphs, prompts and documentation of every test, without results and data |
| `docs/` | reproduction, map from the paper to the folders, data and licences, published code and code that ran |
| `figures/` | the script that draws Figures 1–6 of the paper from the saved results (needs Matplotlib) |
| `check_kept.py`, `check_kept_out.txt` | the check that the published code is the code that ran ([docs/provenance.md](docs/provenance.md)) |
| `requirements.txt`, `LICENSE`, `CITATION.cff` | Python packages, licence of the code, how to cite |
| `paper_results/`, `runs/` | made by `bench.py`: the results of the paper, read-only; the copies where the commands work |

## Requirements

- Linux or macOS (some scripts use `fcntl`). On Windows, use WSL 2 (Windows Subsystem for Linux).
- Python 3.12 (tested with 3.12.3) and the packages of `requirements.txt` (only PyYAML):
  `pip install -r requirements.txt`. `bench.py` itself needs only the standard library.
- For graph checks and model runs, put `a-graph` on the PATH. The paper used 0.14.0; each run saves the version it
  used in `kept/a-graph-version.txt`. a-graph ([a-graph.dev](https://a-graph.dev/), source on
  [GitHub](https://github.com/agens-research-labs/a-graph)) is built from source with [Rust](https://rustup.rs):
  `cargo install --git https://github.com/agens-research-labs/a-graph --locked a-graph` puts it in `~/.cargo/bin`.
- Only to run the models again: Ollama with access to its cloud models `gpt-oss:20b-cloud` and `gemma4:31b-cloud`
  (served at `http://localhost:11434`), and the environment variable `ANTHROPIC_API_KEY` for Haiku 5.5
  (`claude-haiku-5-5`). Models and settings are in `benchmark-1-2/benchmark_config.yml`.
- Only for the figures: Matplotlib (tested with 3.11.2).
- About 1 GB of disk for `paper_results/` and the first copy in `runs/`; about 460 MB more for every other copy.

To analyse saved answers, start with Python and PyYAML. Offline checks and reports require no cloud credentials.

## Changing the model

`--model` chooses among the models already described in `benchmark-1-2/benchmark_config.yml`. Another model must
first be described there, and `bench.py run` starts at once from a copy of the read-only `paper_results/`. So prepare
the copy, change it, then start it:

    python3 bench.py run benchmark-1-2 --model <name> --prepare
    # add <name> to runs/<folder>/benchmark-1-2/benchmark_config.yml
    python3 bench.py resume runs/<folder>

The entries already in `benchmark_config.yml` are for Ollama and Anthropic; for another provider see the
[models page of a-graph](https://a-graph.dev/docs/models/). The paper ran the models with reasoning off, except gpt-oss,
which cannot turn it off: different settings must be stated with the results.

The tests are linked from the first to the last, so a new model goes through them in this order.

1. **Benchmarks 1 and 2** (`benchmark-1-2`): the entry in `benchmark_config.yml` is enough. `run.py` writes the
   graphs of every model of the file and checks them with `a-graph --check` before starting, so `ANTHROPIC_API_KEY` must
   be set (any value) even when `<name>` is not Haiku, besides the key of `<name>`.
2. **Benchmark 4** (`benchmark-4`) builds its single node from the one of benchmark 1. Prepare a copy with
   `python3 bench.py run benchmark-4 --model <name> --prepare`; into it copy `benchmark-1-2/benchmark_config.yml` and
   `benchmark-1-2/graphs/<name>/` from the copy of step 1; add `<name>` to `MODELS` in `benchmark-4/run_rules.py`;
   then `bench.py resume`.
3. **Benchmark 3** (`benchmark-3`) cannot take another model by a change of settings: its split node is the one tested
   for each model in `split-line-test/`, and the windows of its agents were measured for each model in
   `context-test/`. Those two tests come first.
4. **multi-input, val-windows, benchmark-4-val** run again the texts and the graphs saved by the runs of the paper, and
   their scripts check the model: they repeat those runs and do not take another model.

## Documentation

- [docs/reproduce.md](docs/reproduce.md): setup, the commands of `bench.py`, runs with the models, `verify` and its
  result, commands by hand.
- [docs/paper-map.md](docs/paper-map.md): every result of the paper, in the order of its sections, with folder,
  command and saved run.
- [docs/data.md](docs/data.md): the data, their checksums and the licences.
- [docs/provenance.md](docs/provenance.md): the folders renamed for publication and the check that the published code
  is the code that ran.

## Licence

The code is under the MIT licence (`LICENSE`). The data, and the saved answers and logs, which contain text of the
reports, are under the licence of RealKIE, CC-BY-NC 4.0 ([docs/data.md](docs/data.md)).
