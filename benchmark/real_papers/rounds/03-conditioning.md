# Round 03 — Diffusion Policy conditioning mechanisms

Reference: Chi et al., extended IJRR version, [PDF](https://diffusion-policy.cs.columbia.edu/diffusion_policy_ijrr.pdf), Fig. 2(b,c), p. 3 and §3.1, p. 4. The actual figure and method were inspected. This is a development case, not a blind evaluation.

Previous capability: the Round 02 renderer shows action horizons and a single generic denoising operation, but does not distinguish conditioning architectures. Original Fig. 2 explicitly shows channel-wise affine FiLM for CNN layers and cross-attention plus causal action attention for transformer blocks.

| Gap | Fix | Check |
|---|---|---|
| Conditioning as undifferentiated arrow | Show separate linear projections and affine modulation | Visual inspection; distinguish stage-specific parameters |
| Transformer attention as a text box | Draw explicit triangular mask with query and key axes | Check every cell against j ≤ i |
| Missing diffusion-step token | Prefix token k before action tokens | Token sequence regression |
| Observation and action access conflated | Separate observation embeddings entering cross-attention | Visual inspection |

This is a one-call schematic, not an entire diffusion loop or an exact network implementation. The mask is a simplified causal self-attention example with the iteration prefix. Token counts, observation count and number of drawn layers are illustrative. No exact convolution resolutions, skip connections, residuals, layer normalization or observation encoder details are claimed. Original figure's point-cloud and robot photographs remain outside this renderer. Figure 1 is still pending. No numeric quality score, independent ratings or held-out improvement claim.

Four local unit tests passed: all token counts 2–6; all mask cells; coordinate bounds; invalid inputs; deterministic output. Rendered vector SVG and PDF, inspected color and grayscale and corrected query-axis direction. Fonts are embedded substitutes (Tinos and fallback glyph fonts), not exact Times New Roman; 480 pt intended schematic width, not a verified journal insertion proof.

Reproduce:
```sh
python -m paperfig.conditioning conditioning.svg --tokens 5
python -m unittest discover -s tests -p test_conditioning.py -v
inkscape conditioning.svg --export-type=pdf --export-filename=conditioning.pdf
```
