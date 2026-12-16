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

See [reference-driven development](real_papers/README.md) for the expanded development corpus, evaluation rubric and figure-by-figure records. The corpus has grown beyond the original 13 references, but every listed entry remains development data; pending entries are not completed evaluations. None of these cases may be counted as an independent held-out result.

For each Skill-improvement case, retain a text-only frozen baseline when possible, a same-width reference-informed revision, a structured gap ledger and regression tests. Record post-reveal cases honestly. The [TokenRouter Figure 4 round](real_papers/rounds/46-tokenrouter-gap.md) demonstrates this loop; its manually transcribed schedule is not runtime data and is not an independent quality result.

## Score human annotations

Use a JSON array of records with `task`, `condition`, `run`, `required`, `forbidden`; the last two fields map each exact relation string to an adjudicated boolean (correct required relation / present forbidden claim). Record failed renders as all required false, disclose missingness separately. Run `python -m benchmark.score benchmark/tasks.json annotations.json`. The scorer rejects duplicate runs, missing judgments and incomplete task-condition coverage, macro-averages within tasks before averaging tasks, and reports descriptive validity. Use independently collected annotations, not model self-ratings. No statistical inference without actual data.

## Sealed real-paper evaluation

An independent curator privately creates a manifest with random `salt`, `model`, frozen `skill_commit`, common `budget`, `repetitions`, at least two `raters`, and `cases` (one per paper family: `paper_id`, `aliases`, `figure`, `width_pt`, `input_sha256`). Include all related versions/aliases; code checks exact normalized IDs only, not semantic duplication. Before generation publish only `python -m benchmark.blind seal PRIVATE.json` (commitment). Keep the private manifest and mapping outside this public repository. The curator selects truly unseen papers, checks aliases and target exposure, and supplies the same text-only evidence and tool budgets to both conditions.

Freeze each attempted run in a private array with opaque random `blind_id`, `paper_id`, `condition` (`control` or `skill`), zero-based `repeat`, `outcome` (`rendered` or `failed`), `artifact_sha256` for renders or `reason` for failures. Independently verify hashes against actual files and deliver anonymized renders, not revealing filenames or metadata. Run `python -m benchmark.blind packet PRIVATE.json --commitment HASH --runs RUNS.json` to validate a balanced inventory and output a neutral ID/width/hash index. The curator randomizes presentation and retains the key; this command does not anonymize files or provide reviewers.

After independent review, ratings rows contain `blind_id`, `rater`, all eight `ratings` keys (see `WEIGHTS` in `benchmark/blind.py`; 0–5 or null), Boolean `hard_failure` and textual `evidence`. Run `python -m benchmark.blind score PRIVATE.json --commitment HASH --runs RUNS.json --ratings RATINGS.json`. The scorer reports failures, missing reviews, rater score ranges and paper-level paired differences only for complete scientifically valid pairs. No numeric score is imputed for missing ratings or failed renders; report selection and failure counts alongside any descriptive contrast. Do not claim a generalizable gain from complete-case scores alone. No held-out manifest, actual independent annotations or generalization result is shipped. Tests use synthetic annotations only.

The score report also includes per-condition criterion means, pairwise quadratic-weighted Cohen's kappa for the 0–5 ordinal criteria, and exact agreement for binary hard-failure decisions. Kappa is reported as `null` when there are too few paired observations or no expected disagreement; it is never silently converted to zero. For eligible paper-level differences, the report adds the mean, median, sample standard deviation and a deterministic 95% percentile-bootstrap interval. Bootstrap resampling is performed over papers, not repeated generations, and the interval is omitted when fewer than two papers are eligible. These are descriptive diagnostics, not significance tests or proof of generalization. Reviewers' evidence and disagreement must still be inspected.

## File-verified private review packet

After freezing paired runs, put each rendered PNG under its opaque blind ID (e.g. `<blind_id>.png`) in a **private** artifact folder. Use 2 pixels per insertion point, with exactly round(2 × width_pt) pixels across. Freeze SHA-256 of the actual PNG bytes in the run inventory. Run:

```bash
python -m benchmark.pack_review PRIVATE.json --commitment HASH --runs RUNS.json --artifacts PRIVATE_PNGS --out PRIVATE_REVIEW
```

The packer checks the manifest commitment, complete paired inventory, file digest and PNG header width; retains failure counts; exports only neutral IDs, PNGs and a blank reviewer form. No condition/paper map or private rater list is exported. It does **not** decode PNGs, strip metadata, inspect pixels for identifying text, or guarantee blinding: the independent curator must perform those steps before distributing, and randomize presentation per reviewer. Any transformation of frozen bytes must be separately recorded, not silently substituted. Blank forms are not observations. Do not commit any private materials or claim held-out gains before actual independent ratings exist.
