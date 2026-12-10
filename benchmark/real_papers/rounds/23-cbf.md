# Round 23 — Physical constraints as geometry

Ames et al., [Control Barrier Functions: Theory and Applications, 2019, Fig. 1, p. 7](https://arxiv.org/pdf/1903.11199v1#page=7). Read the abstract, select the figure number and [freeze the geometric candidate](https://github.com/Serena-G-CA/draw-paper-figures/commit/d584a7b198b57b7e7a794edfa172024bde49b530) before opening and screenshot-inspecting the PDF. The baseline already depicts a safe region and paths, rather than a deliberately box-only baseline. General CBF knowledge and possible pretraining exposure are not controlled. No pre-reveal raster or independent model control.

| Baseline | Visible reference | Transfer |
|---|---|---|
| Abstract safe-set ellipse | Robot on separated stepping stones plus geometric inset | Anchor a constraint to the physical object it restricts. |
| Generic single safe region | Inside outer circle and outside inner circle | Show the intersection of admissibility conditions, and distinguish each boundary. |
| Nominal vs safe curve and controller chain | Foot placement trajectory and target foothold | Distinguish terminal target from pointwise constraints; select task geometry rather than an irrelevant execution graph. |

Section V-A describes the two distance constraints and the conversion of an end-of-step foothold condition into pointwise barriers. The [revision](cbf/revised.json) is a separate-panel symbolic illustration of this design choice. It is not a reproduction of the robot, circle radii, foothold alignment or path; no simulated or experimental data, geometric feasibility check, or safety proof is claimed. The two nested polygon rings show inside/outside semantics, not actual paper geometry. Use actual calibrated positions and verify constraints for a scientific result.

Render with `python -m paperfig.panels benchmark/real_papers/rounds/cbf/revised.json revised.svg`. Reuse the same renderer for excluded obstacles or admissible sets; add a general even-odd region glyph rather than a paper-specific renderer. Tests check serialization, bounds, degenerate rings and backward compatibility, not set membership or scientific guarantees. Independent transfer, insertion proof and review remain open.
