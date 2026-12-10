# Round 28 — Publication-wide semantic identity

[GenCast, Price et al., Nature 637 (2025), Figures 2 and 3](https://doi.org/10.1038/s41586-024-08252-9). [Frozen initial SVG](https://github.com/Serena-G-CA/draw-paper-figures/commit/e50ffa8e2db0a8af54b047892814e576e60f0669), [pre-reveal record](gencast-style/pre-reveal.md). After freeze inspected cropped Fig. 2 reproduction from the China Meteorological Administration library and [publisher Fig. 3 preview](https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41586-024-08252-9/MediaObjects/41586_2024_8252_Fig3_HTML.png) plus published descriptions. Nature/PMC/arXiv PDF access failed, so no PDF screenshot or full paper visual review. No source artwork copied.

| Initial design | Reference observation | Transferable rule |
|---|---|---|
| GenCast blue in forecast and green in comparison | Fig. 2 trajectory key uses blue for GenCast; Fig. 3 line key also uses blue | Bind entity ID to canonical visual identity across figures. |
| Only color carries model identity | Curves have explicit legends, lead times differentiated by line styles | Separate model, experimental condition and quantitative channels; preserve text keys. |
| One assumed palette for all evidence | Humidity sequential scale and relative skill diverging scale encode different quantities | Treat numeric scales separately from categorical entity colors. |
| Two loosely related diagrams | Matched comparisons and consistent labels within figure families | Audit actual insertion-size declarations, not only a style plan. |

The revised fixtures are two independent identity-key SVG proofs, not weather maps, results or recreations. Colors are original PaperFig family values, not sampled from the paper. Example numeric domains in the registry are illustrative design declarations, not recovered data. No actual plots; evidence explicitly missing. The audit checks explicitly tagged individual SVG marks and labels, effective stroke width and typography, categorical palette and line pattern, and a separate scale registry. It does not automatically recolor figures, discover untagged scientific identities, verify quantitative legends, inspect installed fonts, or guarantee accessibility or publication compliance. The scale fields are declarations, not verified data.

Run `python -m paperfig.design_system benchmark/real_papers/rounds/gencast-style/design.json --out design.audit.json --strict`. Tests mutate real SVG declarations (color, name, width, dash, identifier and font), check insertion width and scale namespace. Source-only freeze and partial reference comparison, no independent aesthetic score or actual print proof.
