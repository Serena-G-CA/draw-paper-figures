# Composable scientific panels (experimental)

Run `python -m paperfig.panels SPEC.json OUTPUT.svg`. See the [CRC fixture](../benchmark/real_papers/rounds/conformal-risk/revised.json). Coordinates are in points; each panel has an ID, title, origin, size and evidence status. Compose matrices, rectangles, ellipses, explicit graphs, trajectories and text with one renderer. A matrix can express masked sets or occupancy; an ellipse represents schematic set geometry, not a mathematical proof. The palette is shared within this composer. Native tensor depth, general constraints, automatic layout, cross-panel edges and measured chart support are not implemented yet.

## Whole-manuscript design record
Before drawing any figure, record each claim, source section, figure role (mechanism, evidence, limitation), required evidence, target width, shared symbol/color map and planned panel reading order. Cross-check repeated objects and units across figures. Use one publication profile and explicitly justify deviations. This is a manual workflow, not yet automatic multi-figure generation.

## Visual Critic protocol
Render before/after at the same physical width. Inspect the image, not just the source. Record per-panel (1) scientific fidelity, (2) focal hierarchy, (3) spacing and text readability, (4) redundant color cues and grayscale, (5) unnecessary boxes or repeated labels. Describe concrete visible defects and locations, suggest a bounded edit, rerender and compare without silently changing semantics. Preserve failure artifacts. Use geometric lint as a separate check, never as an aesthetic score. A vision model or human reviewer is required; no integrated autonomous visual critic is claimed.

## Independent evaluation
Development paper identities are public and cannot be used as held-out cases. An independent curator should seal a paper-level split (related versions together), record a hash and freeze the skill commit before generation. Compare the same base model with/without Skill; if comparing GPT and Claude, hold tools, prompts, source excerpts, token/time budget and output constraints fixed. Randomize output labels; two raters should inspect insertion-sized renderings, include failures and report per-paper differences and uncertainty. No scores until actual independent reviews exist.

## Curves and local directions
A `curve` takes `points` (2–400 explicit panel coordinates) and optional unique `marks` indices. Only marked indices are drawn as dots; interpolation is a polyline, not a solver or inferred smoothness. A `vector` takes explicit `at` and `to` coordinates and draws a local direction arrow. For comparable dynamical panels use identical axes, domain, scale and initial states when scientifically justified. The [Neural ODE example](../benchmark/real_papers/rounds/neural-ode/revised.json) uses illustrative trajectories; it does not measure NFE, integrate an ODE or infer a field.

## Regions and excluded areas
A `region` accepts `rings` (one to sixteen explicit polygon boundaries, each three to 400 coordinates). SVG even-odd fill implements parity, so nested rings can represent holes. This does not compute Boolean intersection, certify containment, reject all self-intersections or establish safety. Use author-supplied boundary coordinates and validate mathematical meaning separately. See [CBF example](../benchmark/real_papers/rounds/cbf/revised.json).

## Explicit spatial projection
A `spatial` glyph takes a panel origin `at`, positive `scale`, and `entities` with unique IDs, semantic roles, explicit camera-frame `[x,y,z]` coordinates and optional within-entity edges. It maps x/y orthographically (positive y up), draws smaller z first with approximate edge-midpoint depth, and preserves entity IDs on SVG marks. It does not infer bonds, camera transforms, molecular surfaces, alignment or physical distances; for matched comparisons use a common verified coordinate frame, camera and scale. Real structure panels require source coordinates and domain rendering where appropriate. See [AF3 development example](../benchmark/real_papers/rounds/af3-spatial/revised.json); it is schematic only. Label role identity with text as well as color.

## Matched theorem geometry
A `curve` may specify `style: "solid"` (default) or `"dashed"` to distinguish identities without color. The [binary Gaussian halfspace example](../benchmark/real_papers/rounds/25-smoothing-proof.md) derives probabilities and geometry from shared parameters and illustrates an existential outside-radius witness. The renderer is a bounded teaching profile, not a general theorem prover or empirical certification tool.
