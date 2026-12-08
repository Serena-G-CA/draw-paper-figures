# Scientific figure evaluation: starter suite

This version ships 12 synthetic, self-contained tasks in tasks.json. These are authored prompts, not examples of real experimental findings. The suite is a starting point, not a validated benchmark.

Compare the same model with and without SKILL.md, holding model version, task, output format, token budget and rendering tools fixed. Use multiple independent generations per condition and blind randomized human review. Record model, date, sampling settings, failures and cost. Keep all results, including invalid renders.

For each task, score required relations as present and correct (1) or absent/incorrect (0). Count forbidden claims separately; a scientifically invalid diagram cannot be rescued by aesthetics. Also rate legibility, editability and caption accuracy on a prespecified 1–5 scale. Report per-task paired differences and uncertainty; treat this small suite as exploratory. Do not treat repeated generations as independent tasks.

Save source and rendered artifacts. Use two reviewers where practical and report agreement. Run scripts/check_benchmark.py to validate the task file structure. The script does not evaluate AI outputs or claim performance improvement.

## Score human annotations

Create a JSON array of records with fields `task`, `condition`, `run`, `required`, and `forbidden`. The last two fields map every exact relation string in the task to a JSON boolean indicating its presence and correctness (required) or presence as an erroneous claim (forbidden). Record failed renders as all required false; adjudicate forbidden claims from available output and disclose missingness separately. Use independently reviewed, adjudicated annotations, not model self-ratings.

```bash
python -m benchmark.score benchmark/tasks.json annotations.json
```

The scorer rejects duplicate runs, missing relation judgments and incomplete task-condition coverage. It averages repetitions within tasks before averaging tasks. Validity requires every required relation and zero forbidden claims. Scores are descriptive; no uncertainty intervals or model comparisons are supplied without actual data.
