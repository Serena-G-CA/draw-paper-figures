# Round 22 — Dynamics, not execution boxes

[Neural Ordinary Differential Equations, NeurIPS 2018, arXiv v6 Fig. 1, p. 1](https://arxiv.org/pdf/1806.07366v6#page=1). The abstract was read, Figure 1 selected, and [baseline SVG and target record frozen](https://github.com/Serena-G-CA/draw-paper-figures/commit/69d49bc404cd8fc79560bc19b8cc9a0e60574760) before opening the PDF and inspecting the actual page screenshot. The source freeze is not a raster freeze; prior training exposure is possible. One authoring assistant, no independent model control.

| Baseline choice | Visible reference choice | General lesson |
|---|---|---|
| Initial state → derivative → solver → final state | Two comparable state/depth plots | Use mathematical coordinates for a transformation law instead of execution stages. |
| Adaptive steps named in text | Circles at evaluation locations | Separate trajectory geometry and evaluation marks, including nonuniform locations. |
| Neural derivative as a box | Local vector field with trajectories | Show the local direction and global path using distinct graphical marks. |

[Revised editable specification](neural-ode/revised.json) reuses the panel compositor. It uses illustrative exponential-shaped trajectories, matched axes and manually selected marker indices, not actual ResNet weights or ODE evaluations. No accuracy, NFE or speed claims. Vector arrows are schematic and not an exact derivative field; the original reference also shows arrows in the discrete panel, omitted here. No full reproduction or independent improvement claim.

Run: `python -m paperfig.panels benchmark/real_papers/rounds/neural-ode/revised.json revised.svg`. Tests check exact marker counts, arrow geometry validation, matched panel sizes and backward compatibility. Transfer candidates: continuous control, phase portraits, irregular observations, sampled experimental traces. Independent real-paper transfer and insertion-width review remain open.
