# Scientific figure evaluation: starter suite

This version ships 12 synthetic, self-contained tasks in tasks.json. These are authored prompts, not examples of real experimental findings. The suite is a starting point, not a validated benchmark.

Compare the same model with and without SKILL.md, holding model version, task, output format, token budget and rendering tools fixed. Use multiple independent generations per condition and blind randomized human review. Record model, date, sampling settings, failures and cost. Keep all results, including invalid renders.

For each task, score required relations as present and correct (1) or absent/incorrect (0). Count forbidden claims separately; a scientifically invalid diagram cannot be rescued by aesthetics. Also rate legibility, editability and caption accuracy on a prespecified 1–5 scale. Report per-task paired differences and uncertainty; treat this small suite as exploratory. Do not treat repeated generations as independent tasks.

Save source and rendered artifacts. Use two reviewers where practical and report agreement. Run scripts/check.py benchmark to validate the task file structure. The script does not evaluate AI outputs or claim performance improvement.

## Executable paired layout stress test

Run from the checkout (Graphviz required):

```bash
python3 scripts/run_layout_benchmark.py --out build/layout-benchmark
```

The runner compares fixed and auto on the two existing example specifications and three new synthetic graph fixtures (residual fan-out, dual stream, feedback control). It retains every vector bundle and audit, records specification SHA-256, tool version, run time, and paired geometry/typography deltas, and reports failures rather than discarding them. CI runs the same command and uploads the output. No API key is needed.

The fixed candidate is included in auto search, so improving its own objective is expected by construction and **not independent evidence** of publication quality. Crossing counts are approximate; unavailable/partial results are not treated as zero. This is an engineering regression suite, separate from the 12 prompt tasks. A real-paper study with independent human ratings remains future work.

## Real-paper development track

See [reference-driven development](real_papers/README.md) for the 13-case development corpus, evaluation rubric and first MAE pilot. This track is distinct from synthetic layout proxies.

## Score human annotations

Use a JSON array of records with `task`, `condition`, `run`, `required`, `forbidden`; the last two fields map each exact relation string to an adjudicated boolean (correct required relation / present forbidden claim). Record failed renders as all required false, disclose missingness separately. Run `python -m benchmark.score benchmark/tasks.json annotations.json`. The scorer rejects duplicate runs, missing judgments and incomplete task-condition coverage, macro-averages within tasks before averaging tasks, and reports descriptive validity. Use independently collected annotations, not model self-ratings. No statistical inference without actual data.
