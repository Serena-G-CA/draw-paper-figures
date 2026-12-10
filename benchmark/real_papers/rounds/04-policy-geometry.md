# Round 04 — Matched policy and analytic geometry

Reference: Chi et al., [extended IJRR paper](https://diffusion-policy.cs.columbia.edu/diffusion_policy_ijrr.pdf), Figure 1, p. 1 and Section 2.1, p. 2. Actual PDF page and caption inspected. Development comparison, not blinded; the reference was already known. Prior shipped matched-comparison template provides a structural baseline, not a matched model run.

| Gap | Transferable fix |
|---|---|
| Distinct methods use incompatible visual skeletons | Align observation, operator and action ports across panels |
| Formula labels alone conceal geometric meaning | Place action-space representations beneath corresponding operators |
| Arbitrary gradient arrows may be mathematically inconsistent | Derive unnormalized density and negative energy derivative from the same analytic example |
| Noise and observation roles can be conflated | Separate initial noise and iterative update from observation conditioning |

The illustrative energy E(a)=12(a²−0.36)² gives two minima at ±0.6. The plotted density is proportional to exp(−E), not normalized. Arrow directions derive from −E′; lengths encode direction only, not gradient magnitude. This fixed-observation 1-D example is not the paper's fitted policy, its 2-D observation/action landscape or a DDPM trajectory. Explicit policies are not necessarily energy-based; the density is only an example representation. The diffusion model predicts noise under the appropriate schedule, not necessarily the analytic score plotted here. No training or performance claim.

Four local unit tests passed: derivative via finite differences, modes, SVG arrow direction and deterministic output. Color and grayscale render inspected; embedded Tinos and DejaVu Serif substitutes, not actual Times New Roman. No independent quality score or verified original-size print proof. Remaining gaps: conditional 2-D fields, categorical/scalar representation alternatives, explicit per-step state notation, measured action point clouds. Fig. 1 is partially covered only.

Reproduce:
```sh
python -m paperfig.policy_geometry comparison.svg
python -m unittest discover -s tests -p test_policy_geometry.py -v
inkscape comparison.svg --export-type=pdf --export-filename=comparison.pdf
```
