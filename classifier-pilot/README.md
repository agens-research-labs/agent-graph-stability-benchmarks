# Pilot: decision models as line classifier for split

Can a classifier, instead of an LLM, give each line of a report to the agent of its section? Every non-empty line of
5 reports is classified into one of the five sections of the graph (identity, addresses, people, finances, texts) or
"none", 3 times, with the Ollama decision models (endpoint `/v1/systemone`, a `choice` question whose criteria are
the descriptions of the fields of each section). Run on 3 December 2026. Notes, section 20.

## Data

- The 5 reports of the split prompt tests (notes, section 7): fec63cd0, 0e1d0f68, 3e85c3e8, 7232233b, 5adcca9b;
  3,251 non-empty lines, numbered as in split v4. Labelled lines from `benchmark-1-2/data/test.csv` (read-only).

## Runs

| Model | Input | Repetitions | Answers | Report |
|---|---|---|---|---|
| laya (local) | the line alone, and the line with 2 lines above and 2 below | 3 | `results/` | `report.md` |
| nimble (local) | the line alone | stopped after 990 lines of the first repetition | `results/` | `report.md` |
| laya (local) | the line alone, one short sentence per section instead of the field descriptions | 1 | `results-short/` | `report-short.md` |
| clef:cloud (through the local Ollama server, 3 calls at a time) | the line alone | 3 | `results-clef/` | `report-clef.md` |

## Files

- `pilot.py`: runs the pilot (resumes after an interruption) and writes the reports; `--report` measures only.
- `clef_rules.py`, output `clef_rules_out.txt`: model-free analysis of the clef answers. Which lines change section,
  how close their probabilities are, and whether a rule on the probabilities (most likely section, or every section
  with probability at least 0.5 to 0.02) makes the text of each section identical in the 3 repetitions. In this
  output "lines that change" counts a line once for each section it enters or leaves, so it can be larger than the
  103 lines whose chosen section changes.

## Rerun (no model is called)

```
cd classifier-pilot
python3 pilot.py --report            # report.md
python3 pilot.py --report --clef     # report-clef.md
python3 pilot.py --report --short    # report-short.md
python3 clef_rules.py                # clef_rules_out.txt
```

Checked on 4 December 2026 on a copy of the folder: `report-clef.md` and `clef_rules_out.txt` are identical;
`report.md` and `report-short.md` differ only by a line with the input tokens, added to `pilot.py` after they were
written. `pilot.py` read the benchmark folder from an absolute path (`BENCH`); on 10 December 2026, for publication,
it was changed to the parent folder of the script (`BENCH = HERE.parent`), the only change to the code that ran.
Checked the same day on a copy: the three reports come out as described above.
