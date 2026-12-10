# Round 02 — Diffusion Policy, rolling action sequences

Reference: Chi et al., extended IJRR paper, Fig. 2(a), p. 3, section 2.3 ([PDF](https://diffusion-policy.cs.columbia.edu/diffusion_policy_ijrr.pdf)). Reference inspected; this is a development case, not a blinded experiment. Figure 2(b,c) and the original image/action point-cloud illustrations are outside this round.

Baseline: the existing single-cycle [horizon template](../../../assets/horizon.svg), inspected as SVG source. It has two observations, four predictions and two executed actions, but omits the next cycle and denoising iteration axis. This is a targeted template comparison, not a matched frozen model-generation comparison.

| Gap | Transferable fix | Regression evidence |
|---|---|---|
| Single decision only | Two consecutive decisions on one physical-time grid | Second decision begins at the execution horizon |
| Ambiguous executed vs predicted | Explicit execution row; dashed unexecuted tail | Executed indices are exactly the prefix of predicted indices |
| Index drift under different horizons | Derive all coordinates from the same time origin | Coordinate equality across all admissible profiles |
| Confusion between denoising and robot time | Separate conditioning and repeated inference panel | Inference has no robot-time cell indices; manual visual inspection |

Illustrative settings T_o=3, T_p=6, T_a=4 are not experimental hyperparameters. The tail is unexecuted in that cycle, not necessarily discarded: optional warm-start details are omitted. At each decision use observations ending at the current time, predict actions starting at that index and execute the first T_a actions. The next decision begins T_a steps later. Other action-indexing conventions must be adapted explicitly.

Locally ran four unit tests (five representative profiles, seven invalid inputs, all admissible horizon combinations for alignment/bounds, and deterministic output). Exported SVG/PDF and inspected the 180 dpi PNG. PDF embeds Tinos (not actual Times New Roman). The 480 pt figure is not verified at the original journal insertion size. No independent ratings or measured aesthetic improvements.

Remaining gaps: no real observation frames, action point clouds, explicit CNN FiLM block or transformer causal-attention mask; no full reproduction of Fig. 2. Next implement a generic conditioning/causal-mask component, and test transfer to a different control paper before claiming generalization.

Reproduce:
```sh
python -m paperfig.horizon_layout benchmark/real_papers/diffusion.json horizon.svg
python -m unittest discover -s tests -p test_horizon_layout.py -v
inkscape horizon.svg --export-type=pdf --export-filename=horizon.pdf
```
