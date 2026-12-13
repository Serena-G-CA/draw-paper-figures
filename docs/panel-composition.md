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

## Sampled pose storyboards
Use `python -m paperfig.scene_storyboard SPEC.json OUTPUT.svg` for two to six ordered frames, one to four stable tracks, a common 2D world extent, static rectangles, explicit [x,y,heading-degrees] poses and a declared time unit. A circular footprint plus heading triangle is symbolic, not CAD geometry. History shows sampled positions only; dashed connecting lines do not imply interpolation or feasibility. All frame identities must match; footprints must fit the world; supplied tracks require a provenance string. Do not interpret a gallery of independent tasks as a rollout. Missing photo panels are labelled rather than invented. See [Round 26](../benchmark/real_papers/rounds/26-mobile-aloha.md). Inspect track labels and overlapping histories manually.

## Claim-first multi-panel narrative
Use `python -m paperfig.narrative SPEC.json OUTPUT.svg --audit AUDIT.json`. Specify canvas width/height in points, a column/row grid and gap, then row-major panels with `cell: [column,row,column_span,row_span]` (zero-based), unique ID, title, role, claim, priority and evidence status. Exactly one focus panel must be at least as large as any support panel. `after` lists earlier panel IDs, not execution dependencies. Matched comparisons declare a `comparison_group` and identical `frame` strings and dimensions. The compiler rejects panel overlap and undersized slots and preserves glyphs; supplied panels require a source. Frame equality is a declaration, not geometric registration. Missing data remain missing. Review actual labels, axes, fonts, plot interiors, evidence and narrative at target insertion size. See [Round 27](../benchmark/real_papers/rounds/27-mattergen-narrative.md).

For cross-figure identity checks use the [publication design contract](publication-quality.md#whole-manuscript-semantic-design-contract). Tag individual semantic SVG marks and labels after rendering; do not assume the panel compiler automatically tags every glyph. Keep categorical entity colors separate from metric-specific sequential or diverging scales.

For an executable limited repair loop, see [bounded visual critic](publication-quality.md#bounded-visual-critic). It repairs declared style drift on simple tagged SVGs, not arbitrary panel layout or scientific meaning.

Spatial entities may optionally provide faces as ordered lists of 3–12 distinct vertex indices. Faces are projected from explicit camera-frame points, painted in approximate mean-depth order, and use the existing semantic colors. Vertex markers are omitted for entities with faces; edge-on faces are skipped. No mesh inference, hidden-surface correctness, or physical articulation is claimed.

## Explicit articulated motion (AiM-inspired)

A spatial entity may declare an optional `joint`: `{type: "revolute"|"prismatic", pivot: [x,y,z], axis: [x,y,z], angle: radians}` or `distance` for a prismatic joint. The axis is normalized; revolute points use Rodrigues' formula around the supplied pivot, while prismatic points translate along the supplied axis. The same transform applies to vertices, faces and edges. Static entities omit `joint`. This is a deterministic renderer for author-supplied rigid transforms, not video-based motion estimation, part discovery, RANSAC, physics simulation or automatic kinematic inference. Use the same base geometry and camera scale across state panels; label time/state explicitly.

## Hierarchical rigid parts

An optional entity `parent` names another entity in the same spatial glyph. All base points, pivots and axes are expressed in a common rest frame. Apply the entity's own transform first, then its parent's transform, recursively up the tree. A child without a joint inherits its ancestors' motion. Reject missing parents, cycles and duplicate IDs. Joint validation, axis normalization and rotation coefficients are compiled once per entity rather than per vertex. This does not infer a kinematic tree, solve constraints or validate physical collisions. The projection remains approximate.
