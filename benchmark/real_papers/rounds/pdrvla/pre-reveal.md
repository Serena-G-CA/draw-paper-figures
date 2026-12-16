# PDRVLA Figure 3 — pre-reveal first pass

**Case status:** text-before-image development transfer; target artwork not yet inspected at freeze time.  
**Paper:** Hanqing Wang et al., *PDRVLA: A Vision-Language-Action Model with Physical Dynamics Representations*, arXiv:2610.37381v3 (4 Nov 2026).  
**Target:** Figure 3, model architecture (figure number inferred from the methods' reference to the model outline).  
**Target width:** 480 pt (fixed development width; not claimed as the paper's venue insertion width).  
**Frozen baseline Git blob:** `faa3ea55d13fcc4ff224b1339e544ae84296508b`.  
**Frozen PaperFig main commit:** `65734eefbcffa94a603667a52162633c392c8f1c`.  
**Authoring:** manual SVG first pass with GPT-6.2 assistance; no target-figure pixels, screenshots, captions, or visual descriptions were used. Possible model pretraining exposure is unknown.

## Text-only evidence ledger

| Element / relation | Manuscript evidence used | Status |
|---|---|---|
| Image and language inputs enter a VLM backbone | Abstract and §3 overview describe visual observations and language instructions processed by a VLM | Author-specified |
| Intermediate VLM features enter the Physical Dynamics Module | §3.2 describes extracting physical tokens from intermediate VLM features | Author-specified |
| Physical tokens and final-layer VLM features condition the action expert | §3.3 describes the action expert using physical tokens alongside final-layer VLM features | Author-specified |
| Proprioceptive state and noisy action chunk are action-side inputs | §3.3 and conditional flow-matching objective in §4 | Author-specified |
| Flow time conditions continuous action generation | §4 describes sampling flow time and action noise for conditional flow matching | Author-specified |
| Direct heads predict future RGB, depth and optical-flow latent features | §4.1 describes three modality-specific prediction heads and direct future-feature targets | Author-specified |
| Frozen pretrained video world model supplies auxiliary supervision | §4.1 describes frozen video-model supervision conditioned on physical tokens | Author-specified |
| Video-model path is training-only, not online inference | Abstract and §3 state that action generation uses physical tokens without online video generation | Author-specified |

## First-pass limitations

- The diagram is an architecture abstraction, not a reproduction of the paper's visual composition.
- The exact module ordering, arrow routing, token counts, tensor shapes, feature tap points, loss labels and training-stage boundaries require verification against the manuscript.
- No performance values or benchmark plots are included; reported success rates are not part of this architecture schematic.
- The diagram uses symbolic boxes and arrows; no robot photographs, latent maps, action traces or measured outputs are fabricated.
- The baseline is intentionally frozen before opening Figure 3. Keep this file unchanged after reveal.

## Reproduction

```text
benchmark/real_papers/rounds/pdrvla/first-pass.svg
```

## Reveal and comparison

After freezing the first pass at commit `acbcd20aee085ff619679426e97ae678aa102cdd`, Figure 3 (arXiv v3, PDF page 8) was inspected. The target is a two-panel architecture figure: (a) the overall VLA policy and iterative action generation, and (b) the internal query-based Physical Dynamics Module. The first pass was a valid text-only freeze; the revision is post-reveal.

The comparison identified the following material corrections:
- Replace the incorrect training-only supervision panel with a PDM detail panel.
- Identify the Qwen3.5-4B backbone and separate layers 1–8 intermediate features from layers 9–32 final features.
- Show 50 learnable queries producing 50 physical tokens.
- Expand the PDM into shared K,V, learnable Q, cross-attention, self-attention, FFN, four repeated blocks and projection.
- Show the DiT action expert, robot state, flow time, Gaussian noise, predicted velocity, four Euler updates and eight-action output chunk.
- Keep training-only video-world-model supervision out of this inference architecture figure; it belongs to the separate training figure.

The revised SVG preserves PaperFig's Times New Roman contract and transfers semantic module identity, not the source's exact font or artwork. See `gap-ledger.json` for the full evidence-to-fix mapping.
