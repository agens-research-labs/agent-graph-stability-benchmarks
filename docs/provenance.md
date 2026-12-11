# Published code and code that ran

Every run kept a copy of its code, configuration, graphs and utilities in `results/<run>/kept/` (in the archive).
During the work the folders had other names (`realkie-containment/`, `benchmark-v4/`, `rules-graph/`); for publication
they were renamed to the names of the paper:

| During the work | Published |
|---|---|
| `realkie-containment/` | `benchmark-1-2/` |
| `benchmark-v4/` | `benchmark-3/` |
| `rules-graph/` | `benchmark-4/` |

The old names were replaced in the code, graphs and READMEs, never in the saved results: logs, answers, reports and
`kept/` still hold the old names, so the scripts that read kept files read them under the old names.

`check_kept.py` compares every kept file with the published one, first byte for byte, then after applying the documented path and description edits.
Of 79 files in the main benchmarks, 53 match byte for byte and 20 differ only in folder names.
Six benchmark 4 YAML files (two sources and four generated graphs) also correct the
`passport.adl.description` text. The archived description said that the people and finances
agents received the answer from identity. They receive lines selected by the identity rule.
Only the final check reads that answer. The prompts, settings, utilities and edges are unchanged.
`benchmark-4/published_metadata.py` applies only these two exact description substitutions for
comparison. The archived YAML files and the archive checksums remain unchanged.

Two additional scripts differ from their archived versions:

- `multi-input-test/run_multi.py` also differs in two lines that read a kept file under its old folder name, in
  options added during the runs of 7 December 2026, and in the signed comparison added to the finances report for §6.3
  (see `multi-input-test/README.md`);
- `benchmark-4-val/run_val_rules.py` adapts archived paths, checks the corrected description and updates the header of the report, which said "gemma" for both models (see `benchmark-4-val/README.md`).

Run from the top folder of a copy, or with `python3 bench.py verify check-kept`:

    python3 check_kept.py > check_kept_out.txt

`check_kept_out.txt` is the output of 10 December 2026; the comparison label now covers both path and description changes.

One more change was made for publication to a script without a kept copy: `classifier-pilot/pilot.py` read the
benchmark folder from an absolute path, now from the parent folder of the script (see `classifier-pilot/README.md`).
