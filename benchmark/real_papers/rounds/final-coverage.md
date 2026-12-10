# Final development-coverage consolidation

Scope: original thirteen figures from Serena Guo's 7 December 2026 study. Already-known figures were visually re-inspected; this is NOT a new text-before-image or independent blind experiment. QMIX's official PMLR PDF page 5 was also inspected directly. Indexed author text was used when original PDF endpoints were unavailable. No third-party figure artwork is redistributed.

| Case | Source | Design rule / partial scope |
|---|---|---|
| SAM Fig. 1 | [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf) | Distinct task/model/data contributions, stable model identity; no fabricated predictions. |
| Voyager Fig. 4 | [project](https://voyager.minedojo.org/), §2.2 | Separate insertion key/value and retrieval query/value. Includes exact previously tested PR #18 files. |
| OpenVLA Fig. 1 | [paper](https://arxiv.org/abs/2406.09246) | Training data, model, closed-loop policy; schematic robot not hardware evidence. |
| OpenVLA Fig. 2 | same, §3 | Concatenate DINOv2 and SigLIP features before projection; separate language tokens and action decoding. |
| QMIX Fig. 2 | [ICML 2018](https://proceedings.mlr.press/v80/rashid18a/rashid18a.pdf), p. 5, §4 | Global state conditions central hypernetworks, not local policies; nonnegative weights, unrestricted biases. |
| AlphaFold 3 Fig. 2a | [Nature 2024](https://doi.org/10.1038/s41586-024-07487-w) | Pair and single state glyphs, grouped residual operations, updated pair bias. Diffusion, training and curve panels omitted. |
| DreamerV3 Fig. 1 | [Nature 2025](https://doi.org/10.1038/s41586-025-08744-2) | Matched time axes, no future real observation encoder in imagined rollout. Latent grids illustrative. |

Six original schematic panels were rendered locally in color and grayscale at 540 pt width. Six unique case groups, editable text and absence of embedded images were checked. The exact editable source is retained as [final-coverage.svg](final-coverage.svg); its Git blob hash `adaabbf76d48d32f3e10f2cbb71d144ba6bc7f36` matches the local rendered source. SHA-256: `4a1b4a4da5721b29e32e0931476c67949888360c0e13e90e5e8418f470ef4ba5`. Reproduce with `inkscape benchmark/real_papers/rounds/final-coverage.svg --export-type=pdf --export-filename=coverage.pdf`. This is a six-panel structural review, not a matched baseline comparison. Dual-source visual token colors indicate provenance only, not preserved post-projection subspaces. No empirical results, genuine photos, actual publication insertion-size proof, color-vision simulation, external rating or held-out transfer is claimed. The vector PDF embeds Liberation Serif and Noto Serif substitutes.

## Integration and release gate

Reuse exact previously CI-passing memory-flow files from #18, axis-aware mixing from #24, and the human-annotation scorer from #1. Do not import #1's obsolete core font patch. Preserve current palettes, compiler and documentation. Old CI applies to old heads; the combined change requires new CI. Do not close competing PRs until verified. PRs #21, #13 and #27 are separate and remain untouched.

All original cases have documented partial/pilot comparison, not full reconstruction or independent proof. Development coverage, scientific validity, visual quality and held-out results are distinct. To evaluate generalization, freeze the skill/model/budget, use a sealed paper-level split, generate from text before reveal, preserve failures, and have independent raters score anonymized outputs at equal insertion width. Missing ratings remain missing.

## Transferable rules

Teasers: establish one contribution per region and retain model identity; real images only when provided. Fusion: encode provenance before concatenation and distinguish the projected representation. CTDE: never route training-only state to deployed policy input. Multi-tensor architecture: distinguish axes, align state tracks, group residual repeats, and never fabricate curves. Temporal comparison: preserve matched coordinates; omit unavailable observations.
