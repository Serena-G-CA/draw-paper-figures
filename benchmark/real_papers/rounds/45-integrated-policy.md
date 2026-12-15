# Round 45 — Integrated policy mechanisms and conditional fields

Reference: [Diffusion Policy, extended IJRR version](https://diffusion-policy.cs.columbia.edu/diffusion_policy_ijrr.pdf), Figure 1, PDF page 1. The original PDF screenshot was visually inspected. This is a post-reveal development example, not blind or held-out.

The original associates each policy mechanism with its own mathematical object, separates the three methods, and shows a curved reference shape on matched observation/action axes. Round 44 isolated the three action representations and fields in separate panels. This revision shares parameterized field and representation renderers between the original entry point and an integrated alternative. The new synthetic energy is E(a,o)=12(a²+o²−0.49)², with score −∂E/∂a; the closed circle is the zero-energy locus, not a trajectory or the original paper's measured distribution. The score differentiates with respect to action only.

Approximate manual screenshot ruler, normalized by figure width: reference plot centers x=(0.515,0.912), using screenshot crop x=122..906 and plot boxes x=459..592,767..906. Round 44 centers (241,406)/480; Round 45 centers (251,425)/480. Mean absolute horizontal-center error approximately 0.0396 -> 0.0174. Reference plot widths about 0.170 and 0.177; Round 44 both 0.233, Round 45 both 0.167. This is a coarse, post-reveal two-landmark comparison only, not a full 2-D quality metric. Original figure height ~193/784 vs 178/480 and 162/480 for the two renders; crop boundaries and footer content differ.

Local isolated tests: 3 previous conditional tests plus 3 new tests passed. SVG rendered to PNG with Inkscape and visually checked. No full repository test run locally; CI separate. No verified embedded Times New Roman, independent assessment, trained policy data, exact original curve, normalized density, or diffusion dynamics. The existing render() interface remains callable but the visual styling of the standalone panel changes slightly.

Reproduce the integrated figure:
```sh
python -c 'from pathlib import Path; from paperfig.conditional_policy import render_integrated; Path("integrated.svg").write_text(render_integrated())'
python -m unittest discover -s tests -p 'test_*policy.py' -v
inkscape integrated.svg --export-filename=integrated.png --export-width=1440
```
