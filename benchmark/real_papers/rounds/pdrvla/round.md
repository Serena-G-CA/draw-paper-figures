# Round 47 — PDRVLA architecture transfer

**Paper:** Hanqing Wang et al., *PDRVLA: A Vision-Language-Action Model with Physical Dynamics Representations*, arXiv:2610.37381v3 (4 Nov 2026).  
**Target:** Figure 3, page 8.  
**Family transfer:** LLM inference/serving schedule (TokenRouter) → robot VLA architecture and flow-based action generation (PDRVLA).  
**Status:** text-before-image first-pass freeze followed by post-reveal development comparison; not a sealed independent evaluation.  
**Fixed comparison width:** 480 pt for both SVGs. This is a controlled development width, not a claimed venue insertion width.

## Frozen artifacts

- [Text-only first pass](first-pass.svg), frozen at commit `acbcd20aee085ff619679426e97ae678aa102cdd`.
- [Pre-reveal evidence ledger](pre-reveal.md).
- [Revised architecture](revised.svg).
- [Structured gap ledger](gap-ledger.json).
- Regression suite: `tests/test_pdrvla_transfer.py`.

The baseline was frozen before opening Figure 3. The paper text established the overall backbone, intermediate/final feature paths, physical tokens, and action conditioning. The later comparison revealed a materially different panel structure and the exact operator sequence.

## Text-before-image result

The first pass correctly captured the broad path:
- Multi-view visual observations and task instruction enter a VLM.
- Intermediate VLM features feed a Physical Dynamics Module.
- Physical tokens and final-layer VLM features condition an action expert.
- Robot state, flow time and action noise participate in continuous action generation.

It incorrectly allocated the second panel to training-only video-world-model supervision. That branch belongs to the paper's separate training figure, not Figure 3. It also omitted the PDM's internal query architecture and the iterative velocity-integration process.

## Reference-informed corrections

| Dimension | Frozen first pass | Revised transfer |
|---|---|---|
| Panel structure | Overall policy + training-only supervision | Overall policy + PDM internal detail |
| VLM identity | Generic VLM | Qwen3.5-4B |
| Feature provenance | Generic intermediate/final features | Layers 1–8 and layers 9–32 shown separately |
| PDM | Generic query-based module | 50 learnable queries, four Transformer blocks, cross-attention, self-attention, FFN and projection |
| Token cardinality | Unspecified | 50 physical tokens, width 2560 |
| Action expert | Generic continuous action output | DiT, robot state, flow time and Gaussian-noise action initialization |
| Integration | One-step generic output | Predicted velocity, four Euler steps and eight-action chunk |
| Training/inference boundary | Training-only branch incorrectly shown | Inference architecture separated from the training-only video model |

## Transferable rules

1. Do not reuse a panel template mechanically: panel count and role must follow the target paper's argument.
2. When intermediate and final features serve different consumers, draw separate feature taps and preserve their layer provenance.
3. Show learned queries, cardinalities and repeated operator blocks when they are central to the method.
4. For flow-based action generation, distinguish the noisy state, predicted velocity, numerical update, integration count and final action chunk.
5. Keep training-only supervision out of an inference architecture unless the target figure explicitly combines the two.
6. Transfer semantic color identity and hierarchy, not source artwork or a source typeface. The PaperFig Times New Roman contract remains in force.

## Verification

The regression tests freeze the original baseline via its Git blob hash, check the revised SVG's XML validity, enforce the 480 pt comparison width, verify the feature/operator/action-flow labels and reject imported training-only video branches. CI rendering and Python test results are recorded in the associated pull request.

## Limitations

- The camera-view glyphs are symbolic; no original robot photographs, trajectories or benchmark values are reproduced.
- The diagram is not a pixel reconstruction and does not claim visual superiority over the original.
- No publication-ready claim: actual manuscript insertion width, XeLaTeX/TikZ source, embedded-font audit and manual print review remain outstanding.
- No independent curator or two external human reviewers participated. This is a cross-family development transfer, not evidence from a sealed holdout.
