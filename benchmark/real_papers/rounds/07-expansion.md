# Round 07 — Interface-preserving overview and expansion

Development case: Kirillov et al., [Segment Anything](https://arxiv.org/abs/2304.02643), Fig. 4, Appendix A Fig. 14; original figures available in the author's supplied figure study and previously inspected in Rounds 05–06. This round builds on those inspections and prior method notes rather than claiming a new blind reference comparison.

Gap: the previous overview exposes mask candidates and scores, while the decoder detail exposes mask logits and predicted IoU. These are different abstraction boundaries. The new example explicitly selects the decoder boundary after dense prompt fusion and before mask thresholding/selection. Learned output tokens are internal. Image upsampling, mask MLP/dot product and IoU MLP are separate. Residuals, positional encoding and tensor details are intentionally omitted.

Reusable improvement: annotate the two SVG groups with data-panel and data-module, boundary text labels with data-port/data-direction/data-role, internal operations with data-node, constants with data-constant="true", and edges with data-source/data-target. The audit checks module identity, matching labels/roles/directions, unique IDs, overview wiring, edge endpoint validity and input-to-output reachability. Internal constants must still reach an output. This is a single-module boundary audit, not automatic layout, a visual geometry check, or scientific proof. Annotations and drawn paths must also be inspected for agreement; CSS visibility is not validated.

Four local unit tests passed, including eight mutation rejections and a synthetic residual-network transfer example. The repository test changes the fixture location to the real-paper benchmark directory. SVG/PDF rendered, color and grayscale inspected; embedded Tinos substitute, not actual Times New Roman. Width is a 480 pt schematic target, not a verified venue print-size proof. No independent reviewer ratings or generalization claim.

Reproduce:
```sh
python -m paperfig.expansion benchmark/real_papers/sam_expansion.svg
python -m unittest discover -s tests -p test_expansion.py -v
inkscape benchmark/real_papers/sam_expansion.svg --export-type=pdf --export-filename=sam_expansion.pdf
```

Next: extend to multiple independently composed panels and real-paper transfer; validate visual arrow geometry separately. SAM Fig. 1 remains pending. The prior partial reference coverage is not promoted to full coverage.
