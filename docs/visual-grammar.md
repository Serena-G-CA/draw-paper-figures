# Scientific visual grammar: narrative and composition

A figure is a scientific argument, not a catalog of implementation steps. Apply this plan before selecting palette or layout. Use [style-system](style-system.md) for visual consistency and [evaluation protocol](../benchmark/real_papers/README.md) for reference-driven development. These are design heuristics, not aesthetic laws.

## Five decisions before drawing

| Decision | Required reasoning | Check |
| --- | --- | --- |
| Information selection | State one claim. Classify content as claim-critical, enabling context, implementation detail or limitation. | Can omitted details change interpretation? Keep those or explicitly mark them. |
| Visual abstraction | Pick a glyph from the actual object type: set, tensor, graph, trajectory, constraint, evidence or operator. | Can the reader infer the relation without reading every label? |
| Asymmetric composition | Allocate area according to argumentative importance and geometric complexity, not module count. | Compare a balanced sketch and an asymmetric sketch at the same width; choose the one with clearer claim. |
| Whitespace | Separate distinct semantic phases, keep related marks close; give edges and labels room. | Inspect at insertion size and grayscale. Do not use a fixed whitespace percentage as a quality measure. |
| Contribution emphasis | Use one primary focal region, supported by actual evidence or mechanism; neutralize routine infrastructure. | Highlight only what is supported by the manuscript, not what looks attractive. |

## Plan record

Before rendering, record: claim and source; target width; foreground objects and why; context objects and why; omitted details and safe location (caption, method, appendix); visual encoding and identity scope; phase/access distinctions; alternative composition and decision; unresolved evidence. Aesthetic claims require matched-width independent review.

### Phase-aware narrative

Separate training-only relations from inference data flow with explicit labels and appropriate edge grammar. A set of predictions is a collection, not a single stage box; matching is a relation between collections, not an inference operation. If actual imagery is absent, use marked schematic objects, never fabricate experimental evidence. Compression must not remove a causal boundary, forbidden information path, independent contribution, or necessary qualification.

### Transfer checks

Use this plan with existing layouts and glyphs first; add code only when the abstraction cannot be represented accurately. For a contrast with other figure types, use the already studied Swin and MaxViT cases: preserve coordinates to show relation changes; do not apply asymmetric sizing when matched comparisons require equal scale. Use SAM prompt fusion for another development transfer: distinguish expensive cached context from per-query operations, but keep candidate-score correspondence. These are conceptual cross-checks on known examples, not independent transfer experiments.

See [DETR comparison](../benchmark/real_papers/rounds/17-detr.md) for an actual reference-driven pilot.

## Relation-first planning

Draw the mathematical relation (matrix, set matching, graph or time alignment) instead of naming it in a process box. Reuse object identity across phases when it truly persists. The built-in model planner requests claim-first selection and safe omissions; validation returns advisory `narrative_review` fields based on declared roles, not scientific entailment or automatic visual synthesis. Use native editable SVG when v1 graph geometry cannot express a relation. Never remove protected boundaries or nodes merely to clear an advisory.

## Resource-aware visual grammar

Before using a process box, identify the constrained object: memory residency, logical/physical identity, capacity, occupancy or an absent intermediate. Draw the relevant geometry and preserve indices. Distinguish absence from an allocation, and empirical evidence from a symbolic illustration. See [FlashAttention and PagedAttention](../benchmark/real_papers/rounds/19-resource-grammar.md). For process-chain compression review, inspect `compression_review_candidates` but preserve source-supported semantics; a degree-two node may still be essential. For meaningful axes use `--layout auto-fixed-direction` to compare spacing without flipping the declared direction. Similar node area is descriptive, never an automatic penalty.

## Cross-domain evidence and invariants

Use physical coordinates and stable object identity for mesh mappings, fixed geometry for added proof constructions, and distinct evidence provenance for candidate, computation, independent experiment and evaluation. Match scales only when meaningful. The main panel must answer the scientific question; adjacent evidence panels must be based on genuine supplied observations. See [three development cases](../benchmark/real_papers/rounds/20-cross-domain.md).

## Statistical evidence grammar

For statistical and empirical figures, distinguish a mechanism explanation from evidence of its behavior. Show the observable example, target metric and competing cost together when supported; mark the threshold and its meaning, and distinguish a marginal expectation from a per-run guarantee. Use actual data for histograms, never invented frequencies. If evidence is unavailable, label the empty panel explicitly rather than simulating results. Use matched comparison scales and redundant category labels. See [Round 21](../benchmark/real_papers/rounds/21-conformal-risk.md).

## Continuous dynamics grammar

For continuous dynamics, preserve matched state/depth axes, separate the sampled rendering of a continuous solution from numerical evaluation locations, and distinguish local vector directions from state trajectories. Mark illustrative dynamics and evaluation schedules as schematic unless supplied by a real solver. Do not encode time as a chain of boxes when the scientific contribution is a transformation law. Reuse explicit curves, evaluation indices and vector arrows in the panel compositor. Avoid equating displayed sample density with actual function evaluations.

## Constraint geometry and claim-first form selection

For constrained control, distinguish the physical workspace, state space and control-input space. Show the actual task and intersecting constraints in the coordinates they restrict; distinguish admissible regions, excluded regions, target sets and trajectories. A drawn feasible area is not a safety certificate. Separate a geometric illustration from simulation and hardware evidence. Use task geometry and a separate or overlaid mathematical view if it explains the same coordinates. Do not confuse a state constraint with an admissible input set. See [Round 23](../benchmark/real_papers/rounds/23-cbf.md).

Before composing, identify the relation that must be visible: execution dependency → graph; continuous law → axes and curves; feasibility → boundaries and region; physical structure → spatial glyphs; experimental claim → measured evidence panels. Multiple forms are warranted only if each contributes distinct evidence or explanation. This is an authoring heuristic, not an automatic classifier.

### Spatial assemblies and evidence hierarchy
When the scientific claim concerns a physical assembly, prefer sourced spatial views to generic process boxes. Preserve object identity, camera and coordinate frame across matched comparisons; distinguish predicted and reference geometry with redundant labels, and isolate quantitative evidence from the mechanism. A symbolic projection is not an atomic model or measured observation. If evidence is missing, reserve an explicitly missing panel. See [AF3 Fig. 1 development comparison](../benchmark/real_papers/rounds/24-af3-spatial.md).

### Proof, tightness and counterexample
For a mathematical claim, record assumptions, quantified variables, domain, strict versus non-strict boundary, and conclusion. Choose matched coordinate panels for comparisons and derive geometry and annotations from the same equations. Show one explicit admissible counterexample for an existential limitation; do not shade the entire outside of a sufficient guarantee as failure. Separate a concrete witness from a proof for arbitrary inputs. See [Round 25](../benchmark/real_papers/rounds/25-smoothing-proof.md).

### Physical scenes and time
Choose a physical scene or sourced photograph when hardware, contact or environment is the claim. Separate teleoperation, autonomous trial, simulation and schematic. Independent tasks form a captioned gallery, not a timeline. For a single sampled trajectory preserve frame, scale, robot identity, orientation, static scene and timestamp units across snapshots; show only recorded prefix history. Do not infer intervening motion, collision clearance, contacts or success from a sparse sequence. See [Mobile ALOHA development comparison](../benchmark/real_papers/rounds/26-mobile-aloha.md).

### Evidence-first multi-panel composition
Give the decisive claim or measurement a focal region rather than defaulting to equal-size boxes. Use supporting panels to explain, compare, qualify or validate it; keep measured, computed and schematic evidence distinct. Match dimensions, frames and units for paired views. Record reading order and cross-panel dependencies without implying causality; a shared sample ID is not a process arrow. Use a grid with bounded gutters and nominal insertion-size checks, then visually inspect the result. See [Round 27](../benchmark/real_papers/rounds/27-mattergen-narrative.md).
