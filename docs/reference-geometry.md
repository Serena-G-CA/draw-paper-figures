# Rounds 33–35: matched geometry baseline

Use the existing reference landmark ruler (separate PR) or manually measured boxes to build a JSON manifest. Each geometry has width, height, and landmarks mapping stable semantic IDs to [x,y,width,height]. Coordinates are page-relative in consistent units, origin top-left. Do not compare unmatched objects or use screenshot pixels as scientific data.

Run python -m paperfig.reference_geometry input.json report.json. Input keys: reference (geometry), candidates (array of id, geometry, eligible_for_review). The last flag must come from an independent semantic and quality audit, not a visual similarity threshold.

The algorithm measures center displacement, size displacement, and page aspect difference in insertion-width units. Equal weights are a provisional engineering choice, not learned perceptual weights. It ranks supplied candidate geometries and retains invalid candidates. It does not automatically detect landmarks in raster images, generate candidates, modify layouts, validate the eligibility flag, or establish aesthetic quality. The actual paper comparison, renderer integration, multimodal critic, and independent benchmark are still pending.

## Editorial renderer integration

Run python -m paperfig.editorial SPEC.json --out build/reference --open-context PROCESS_ID --reference reference.json.

The reference uses the same geometry schema, with landmark names matching spec node IDs. Crop the reference to the graph content rectangle (Graphviz bb), not SVG padding. Graphviz node boxes are extracted automatically for each of the existing four rendered compositions. The report includes the geometric ranking, but only candidates satisfying the existing scientific graph identity, no proxy regression, rendered label overlap and raster gates may be preferred. The reference is retained in the output bundle. No candidate is automatically accepted for publication. This is finite candidate search, not unrestricted iterative reflow; raster landmark detection, real-paper comparisons and independent ratings remain pending.

## Bounded spacing optimization

Add --optimize to the editorial reference command to evaluate ten total candidates: the original four and six additional independent node/rank spacing combinations. The compiler accepts an optional validated pair of integer hundredths of an inch; all scientific graph identities and existing quality gates remain unchanged. The grid includes the original candidates, so non-increasing best eligible geometric loss is by construction, not empirical evidence of better aesthetics. Runtime increases with six extra render bundles. No reference image detection, learned weights, unrestricted reflow or multimodal model is introduced.

## Adaptive spacing feedback

Use --adaptive-budget 8 instead of --optimize. Four original renders are retained; the additional render budget is capped at 12. The search starts from the best eligible measured editorial preset, tries axial neighbors with step 12 hundredths of an inch, and halves the step when a neighborhood fails to improve. Already tried coordinates are excluded and every attempted render is retained. If no eligible editorial preset exists, search stops rather than relaxing gates. The trace records anchor, step and candidate ID. This is deterministic local search, not global optimization or a learned visual critic. No actual paper-level improvement or cost advantage over the grid has been measured.

## Composition feedback

Each reference-matched editorial candidate now includes advisory node-box coverage (exact rectangular union), area-weighted centroid, similar-area group size and largest node area share. Differences against the matched reference trigger structured review suggestions for spacing, focal placement, glyph identity and hierarchy. Thresholds are provisional heuristics; these are not pixel saliency, actual whitespace, human preferences or visual-quality scores. They do not override the existing quality gates, change scientific content, or automatically remove borders. All metrics describe only matched landmarks, not the entire figure.

## Search policy refactor

A single lazy candidate iterator now handles presets, grid and adaptive search, keeping compilation and rendering in one path. Adaptive neighbors are ordered by signed node-box coverage discrepancy at the current eligible anchor: higher candidate coverage tries larger spacings first; lower coverage tries smaller spacings first. This ordering is heuristic and may be wrong for complex graphs; the geometric objective and existing quality gates are unchanged. No additional dependencies or visual improvement claims.
