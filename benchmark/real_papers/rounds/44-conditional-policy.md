# Follow-up: Diffusion Policy Figure 1 — conditional fields

Reference: https://arxiv.org/pdf/2303.04137v5#page=1 (extended IJRR version, Figure 1). Original PDF screenshot inspected. Development comparison after reference exposure, not blinded.

The existing policy_geometry renderer uses a fixed observation, three operator chains and one-dimensional action plots. The original figure instead juxtaposes scalar, mixture and categorical representations and uses matched observation/action coordinates for energy and action-gradient fields.

| Gap | Revision |
|---|---|
| Fixed observation | Shared analytic E(a,o) on [-1,1] x [-1,1] |
| Six horizontal arrows | Sampled action-only derivative, vertical arrows on a shared coordinate system |
| Single explicit density illustration | Scalar, Gaussian mixture and categorical glyphs |
| Unrelated plotting primitives | Reuse shared SVG helpers and a single coordinate transformation |

The synthetic field is E(a,o)=12(a²−(0.36+0.24o))² and the plotted score is −∂E/∂a. The black curves are analytic minima, not trajectories. The old renderer remains available (o=0 default). The new renderer is a companion detail panel, not a full reconstruction of Figure 1. Its 25x25 heatmap and arrow samples are synthetic; arrow lengths are scaled with a floor and clipped. No learned score, actual data, noise schedule, normalized density or performance claims. The original's connected curved geometry is not exactly reproduced. Explicit representation glyphs are schematic and not matched distributions. No independent assessment, measured geometric similarity, or verified Times New Roman embedding.

Reproduce:
```sh
python -m paperfig.policy_geometry baseline.svg
python -m paperfig.conditional_policy conditional.svg
python -m unittest discover -s tests -p test_conditional_policy.py -v
```

Local isolated source reproduction rendered baseline and conditional SVGs to PNG and passed three new targeted tests. Full repository CI is separate. The corpus case remains partial.
