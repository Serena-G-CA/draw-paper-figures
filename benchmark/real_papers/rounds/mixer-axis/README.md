# MLP-Mixer — Axis-aware mixing

Reference: Tolstikhin et al., [MLP-Mixer](https://proceedings.neurips.cc/paper_files/paper/2021/file/cba0a4ee5ccd02fda0fe3f9a3e7b89fe-Paper.pdf), NeurIPS 2021, Fig. 1, Section 2 and equations (1)–(2). The initial drawing used indexed method text, but search results exposed some figure-layout descriptions before the freeze. **Non-blind development case**, not an isolated text-only test. The exact official proceedings page 2 was visually inspected after the local baseline SVG/PDF/PNG were frozen. Prior exposure cannot be excluded.

Baseline at 480 × 144 pt (chosen comparison canvas, not official insertion width):
- SVG SHA-256: a081566ab458f19d56f1a4ceb3b71be86fc00ae0962d0ab4141b5132331f266e
- PNG SHA-256: 37f432681eb366e519bf609d90aa75586a31c664acfecaf78752bb8bc5b1c600
- Initial PDF SHA-256: 4d7df85590563cbf6d545a66caf3758d5f8f9930e611ba2691a1576a49a1a8dc

Both SVG and PNG hashes were unchanged after reveal. The baseline SVG is retained in this directory. The original figure is not redistributed.

| Observation | Transferable rule |
|---|---|
| Reference uses axis-labeled matrices and transposes; baseline only names the mixing axis. | Use indexed matrix cells; highlight a representative column for token mixing and row for channel mixing. |
| Reference shows parallel MLP applications. | Explicitly distinguish a shared operator applied along an axis from separate learned weights. |
| Reference separates normalization, skip paths and MLP internals. | Show pre-normalization, explicit addition and shape-preserving bypass; name the internal FC/GELU/FC sequence. |
| Reference also shows a full patch-to-classifier overview. | Keep scope explicit: this is a single Mixer-layer detail, not the complete architecture. |

Revised drawing keeps the original S × C orientation throughout; it does not depict implementation transposes because the column/row operations are specified directly. Highlighted entries indicate representative slices, not activations, exclusive normalization dependencies or observed weights. LayerNorm operates over channels. Dropout, full image-to-classifier overview and actual hidden dimensions are omitted. Distinct colors encode operation roles; gray proof still has limited contrast between selected and unselected cells, so labels remain essential.

Reproduce:
```sh
python -m paperfig.axis_mixing mixer.svg --tokens 4 --channels 3
python -m unittest discover -s tests -p test_axis_mixing.py -v
inkscape mixer.svg --export-type=pdf --export-filename=mixer.pdf
```

Local standalone renderer tests: three test methods passed; 16 dimension combinations, invalid values on both axes, deterministic output, and declared skip/merge/operation roles. These are annotation and geometry-construction checks, not scientific certification. Local vector PDF embeds Tinos, not actual Times New Roman. Color and grayscale were rendered at 150 dpi; a skip-path/label overlap was repaired after inspecting the initial revised render. Color-vision simulation, actual venue insertion-width proof, independent reviewer scoring and real-paper transfer remain open. No quantitative aesthetic improvement claim.
