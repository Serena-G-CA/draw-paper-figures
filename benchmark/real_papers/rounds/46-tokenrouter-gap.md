# Round 46 — TokenRouter Figure 4 reference-gap closure

Reference: [TokenRouter, NeurIPS 2026](https://arxiv.org/pdf/2610.12242#page=6), Figure 4, PDF page 6 (arXiv v1, 8 October 2026). The original PDF page was inspected. This is a **post-reveal development comparison**, not a text-before-image or held-out experiment. No third-party image pixels are stored in the repository.

## What the paper's figure communicates

Four matched scheduling strategies share one physical time axis and three request lanes. Every interval carries its token ordinal; blue and gray distinguish SLM and LLM batches; vertical dashed barriers explain the synchronous baseline; each panel reports average latency. The x-axis is explicitly measured in SLM batch units.

The intervals and four average-latency annotations were manually transcribed from the published schematic. They are a figure transcription, not original runtime traces, a simulator output, or newly measured performance data.

## First-pass gap analysis

The legacy `paperfig.schedule_timeline` renderer already supported aligned lanes, intervals, idle gaps, barriers and a shared linear time scale. However, the first-pass render at 480 pt width had these gaps:

| Dimension | Legacy render | Reference-informed revision |
|---|---|---|
| Event identity | Unlabelled rectangles | 60 token ordinals |
| Panel evidence | No latency annotations | 13.33, 13.00, 10.83, 8.67 |
| Legend | “small model” / “large model” | SLM batch / LLM batch / barrier |
| Axis | Generic units, 4-unit tick spacing | Exact SLM-batch wording, 2-unit ticks |
| Composition | Decorative vertical guides; 428 pt height | Source-relevant barriers only; 298.4 pt height |
| Typeface | PaperFig Times New Roman | Retained by house contract; original plot labels appear sans-serif |

At the same 480 pt width, the revised layout reduces height from 428 pt to 298.4 pt (30.3%). This is a geometric observation, not a perceptual quality score.

## Reusable improvements

- Added optional per-event labels with width and XML-safe text validation.
- Added per-panel numeric/string metrics, preserving meaningful trailing zeros such as `13.00`.
- Added configurable tick spacing, axis wording and legend labels.
- Added an explicit barrier legend key and machine-readable barrier marks.
- Added optional guide suppression and compact lane geometry while retaining backwards-compatible defaults.
- Added a reference transcription fixture, reproducible SVG hash test and structured gap ledger.

Reproduce the reference-informed SVG:

```sh
python -m paperfig.schedule_timeline benchmark/real_papers/rounds/tokenrouter/reference-transcription.json build/tokenrouter-reference.svg
python -m unittest discover -s tests -p 'test_tokenrouter_reference.py' -v
```

## Remaining limitations and transfer gate

This comparison was performed after opening the original figure; it cannot establish blind generation quality. The manually transcribed intervals may contain ruler-level approximation. No runtime event logs, independent reviewers, human ratings or held-out transfer results are available. The PaperFig Times New Roman contract is intentionally retained rather than silently changing the house style to imitate the source's apparent sans-serif plot labels.

The next transfer test must use a different paper family and preserve the same text-before-image freeze. Add annotations only when the source provides them. Do not generalize this schedule-specific layout to unrelated architectures or claim a quality gain from this single development case.

The structured observations, hashes and remaining gaps are recorded in [gap-ledger.json](tokenrouter/gap-ledger.json). The original figure is linked above; its pixels are not redistributed.
