---
name: draw-paper-figures
description: Design, redraw or critique editable research figures, method overviews, architectures, experimental protocols and 论文流程图 from manuscripts.
---

# Draw paper figures

## Workflow

1. **Extract meaning.** Read the method, equations and caption. For ordinary redraws inspect the existing figure; for reference-driven development do not open the target figure until the baseline has been frozen. State the single claim the reader must recover. Inventory inputs, operators, states and outputs; attach manuscript evidence to each node and edge. Record payload, direction, phase and forbidden information paths. Omit or flag unresolved claims; never invent results, timing or independence.
2. **Choose structure.** Apply the [scientific visual grammar](docs/visual-grammar.md) and inspect validation's advisory narrative_review (declared roles, repeated labels, isolated nodes and protected endpoints; never auto-delete): record the claim, foreground, context, omissions and phase boundaries before choosing geometry.  Select a topology by scientific question, using [layout taxonomy](docs/style-system.md#figure-taxonomy) and [figure atlas](docs/atlas.md). Sketch at the actual insertion width in monochrome. Align comparisons at their true divergence; separate environment time from solver iterations; show data availability, train-only signals and exclusion branches. Label merges and recurrence explicitly.
3. **Set visual language.** Read [style system](docs/style-system.md) and choose a consistent semantic palette. Use a neutral backbone, one contribution accent and additional accents only for distinct roles. Read the embedded [scientific color library](docs/color-library.md) and [registry](paperfig/palettes.json). Honor the user's chosen family IDs or explicit HEX triples for semantic roles. If none are specified, choose a suitable restrained preset and report the mapping. Do not require Studio or a server. Preserve geometry on color-only edits; check contrast and record exact colors across the manuscript. Pair color with labels, shapes or line styles. Use Times New Roman first unless the target publication requires otherwise; consult [publication profiles](docs/publication-quality.md). Never imply quantitative scale without evidence.
4. **Render and revise.** Produce editable SVG, DOT or TikZ and vector PDF when possible. Use native SVG/TikZ for time grids, mathematical typography or detailed insets. Route around unrelated nodes and shorten labels; split crowded panels instead of shrinking text. Match the manuscript's notation and keep all source text editable.
5. **Proof and deliver.** Follow [print proof](docs/style-system.md#print-proof): inspect at intended insertion size, grayscale and color-vision simulations; verify arrow semantics, clipping, glyphs, collisions and actual PDF fonts. Supply editable source, vector output, standalone caption and concise evidence/quality checklist. State any unavailable checks or unresolved facts. A successful render is not scientific or venue certification.

## Color library

![Scientific color library](assets/color-library.svg)

Choose any of the 29 families in a drawing request, e.g. `input=sky, contribution=paper_ochre, output=mint`. For compiled graphs pass `--palette 'conference:input=sky,contribution=paper_ochre,output=mint'`; for native SVG/TikZ use the registry's fill/stroke/text values directly. See [all HEX triples](docs/color-library.md).

For visual approval, use the repository's optional offline [palette proof](assets/palette-preview.html) (save/open the HTML locally); or show equivalent interactive swatches in the agent client if supported. Use the selected palette argument when rendering. For recoloring, preserve geometry and semantic roles; use role-tagged SVG groups or the matching graph spec. Do not require a website.

## Choose a starting point

| Scientific question | Editable template | Constraint |
| --- | --- | --- |
| When is an action executed? | [Time grid](assets/horizon.svg) | Set observation, action and replan indices from the manuscript. |
| What changes in an intervention? | [Matched comparison](assets/comparison.svg) | Share only genuinely shared operators and inputs. |
| Which evidence determines acceptance? | [Audit](assets/audit.dot) | Show audit access and any reuse accurately. |
| How stale is a received state? | [Event time](assets/message-age.svg) | Separate sampling, send, receipt and use; identify clock and units. |
| Which parts are frozen or expanded? | [Gallery](README.md#gallery) | Preserve ports, train/inference boundaries and residual operations. |

Use the atlas for design principles, not copied artwork. Label illustrative values as such. For aligned policy comparisons with mathematical insets, see [Round 04](benchmark/real_papers/rounds/04-policy-geometry.md) and run `python -m paperfig.policy_geometry OUTPUT.svg`. Derive example probability, energy and gradient geometry from a common analytic model where applicable; distinguish schematic direction from measured magnitude and learned scores.

## Executable paths

For graph-shaped figures, use the [v1 specification](docs/compiler.md), [schema](schema/figure-v1.schema.json) and [example](examples/independent-audit.json).

```sh
python -m paperfig validate SPEC.json
python -m paperfig render SPEC.json --out NEW_DIRECTORY --layout auto --palette architecture
python -m paperfig atlas "domain topology" --limit 5
```

Use fixed layout when direction is semantically meaningful; auto compares six alternatives. Inspect audit.json, including typography, geometry, candidate selection and PDF font inventory and quality gate. Use `--strict` for batch checks; non-clear results retain the bundle for revision. Correct forbidden paths in the scientific specification, never weaken constraints just to render.

For optional local manuscript-to-figure editing, see [Studio](docs/studio.md); ordinary skill usage does not require it. Author a spec with exact source quotations and import it, or run:

```sh
paperfig draft MANUSCRIPT --venue VENUE --width-pt WIDTH --spec SPEC --out draft.zip
```

Retain project.json and export from edited geometry. Model planning requires explicit consent to transmit text; it is disabled for the Nature profile. Check actual publisher policy. Exact quotation matching is not entailment.

Run `python scripts/check.py templates` after modifying shipped examples. Report actual validation and benchmark results only; see [evaluation protocol](benchmark/README.md).

## Reference-driven development

Follow [real-paper evaluation](benchmark/real_papers/README.md) when improving the skill. Freeze generation before revealing the target figure; known atlas cases are development only. Turn observed failures into reusable geometry and regression tests, rather than copying artwork. For small masked-reconstruction schematics, use `python -m paperfig.token_layout SPEC.json OUTPUT.svg` with the [example](benchmark/real_papers/mae.json); preserve visible indices and restore missing positions explicitly. Document illustrative dimensions and actual insertion size. Do not claim improvements without matched independent evaluation.

For rolling-control time grids, use `python -m paperfig.horizon_layout SPEC.json OUTPUT.svg` with [the example](benchmark/real_papers/diffusion.json). Align every observation and action by physical index, mark the executed prefix and unexecuted tail, and separate internal solver iterations from physical time. Reject overly dense grids instead of truncating them. Adapt the action-index convention to the source.

For CNN versus transformer conditioning, use `python -m paperfig.conditioning OUTPUT.svg --tokens 5` for a small illustrative comparison. Draw affine modulation per stage and an explicit query/key causal mask; keep observation cross-attention separate from action self-attention. Do not infer tensor sizes, layer count or skip connections from a schematic. Adapt the mask and conditioning semantics to the actual manuscript.

For promptable segmentation and other multi-input architectures, see [Round 05](benchmark/real_papers/rounds/05-prompt-fusion.md) and run `python -m paperfig.prompt_fusion OUTPUT.svg --candidates 3`. Distinguish cached representations from per-query inputs, additive dense fusion from separate sparse token paths, and pair each output candidate with its own score. Use schematic glyphs unless actual data is available; never invent measured predictions.

For two-stream decoders, see [Round 06](benchmark/real_papers/rounds/06-decoder.md) and run `python -m paperfig.decoder_layout OUTPUT.svg --repeats 2`. Keep query/update ownership explicit, use separate K,V context paths, group the complete repeated operation sequence and preserve representation names across detail panels. Label omitted residuals, positional encodings and dimensions.

For overview/detail expansions, annotate visible port labels and directed edges and run `python -m paperfig.expansion FIGURE.svg`; see [the boundary example](benchmark/real_papers/sam_expansion.svg) and [Round 07](benchmark/real_papers/rounds/07-expansion.md). Keep the same module ID and exact port label, role and direction across panels; distinguish internal constants from external inputs. The audit validates declared connectivity only: manually verify the drawn geometry and scientific relations.

For verified-memory agent loops, distinguish control flow, query/read pairs, feedback, and verified writes. Annotate control steps and typed edges and run `python -m paperfig.agent_flow FIGURE.svg`; see [Voyager example](benchmark/real_papers/voyager_loop.svg) and [Round 08](benchmark/real_papers/rounds/08-agent-flow.md). Mark program/task regeneration as a verification reset. The audit checks reachable declared control states, not actual verifier performance, execution, termination, or rendered geometry.

### Text-before-image visual refinement (required for new development cases)

1. Choose a reference absent from the development corpus and atlas when possible. Read the manuscript text only; exclude target artwork and prior visual descriptions. Draw independently with the frozen skill and save editable source and rendered preview, input evidence, skill revision and hashes **before** viewing the reference.
2. Reveal and inspect the exact original figure. Compare scientific relations and visual grammar separately: hierarchy, reading rhythm, density, alignment, proportion, typography, whitespace, color provenance, and what the reference expresses without boxes. Record concrete visual observations, not a generic instruction to look more professional. Known examples are not blind cases.
3. Revise the drawing, retain the unchanged baseline and record what general rule changed. Reserve filled blocks for actual operators or meaningful groups; use data symbols, tokens, paths and explicit merge marks for other objects where legible. Mark stop-gradient on the reverse gradient path while preserving the forward signal. Avoid redundant headings and labels; move details into the caption. Do not mechanically minimize boxes when grouping helps understanding.
4. Render at the same declared width, inspect color and grayscale, and test the rule on a different manuscript in a subsequent round before claiming transfer. Report failed checks, evidence limitations and any possible pretraining exposure. No invented aesthetic score or independent blindness claim.

See [Round 09](benchmark/real_papers/rounds/09-simsiam.md) for a retained before/after pair.

For persistent feature reuse, use stable feature identity across stages (color plus index); prefer cumulative-state geometry when the source explicitly preserves and concatenates all earlier groups. Do not substitute concatenation for a generic residual or attention connection. See [Round 10](benchmark/real_papers/rounds/10-densenet.md), `python -m paperfig.feature_flow OUTPUT.svg --layers 4`. Feature-group glyph dimensions are illustrative unless actual dimensions are encoded. Record any figure-description leakage before freeze; select a different target when necessary.

For rank-changing operations, distinguish tensors, vectors and scalar gates using appropriate geometric glyphs plus explicit dimension labels. Put short transformation labels on arrows where legible. Maintain channel identity across pooling and reweighting with index and color; distinguish identity from numerical weight, and show full-vector dependencies when excitation mixes channels. See [Round 11](benchmark/real_papers/rounds/11-senet.md), `python -m paperfig.channel_geometry OUTPUT.svg --channels 4`. Do not infer spatial dimensions, channels or measured activation magnitudes from schematic glyphs.

For matched networks, encode architecture identity separately from parameter state; locally mark stop-gradient without breaking forward signal, and distinguish EMA from optimization. For graph-valued computations, draw the topology before considering flowchart boxes. Prefer a shared graph overlay when legible; otherwise use aligned small multiples with stable node positions and identity, distinguish heads by line pattern and label (color optional), and show actual self-loops and merge semantics. See [DINO](benchmark/real_papers/rounds/12-dino.md) and [GAT](benchmark/real_papers/rounds/13-gat.md). Record caption cues separately from actual image exposure; when full isolation is required, omit visual caption descriptions before freeze.

For parallel branches, align corresponding operations on shared stage coordinates and leave intentional space where one branch omits an operation. Match repeated operator glyphs; compact elementwise symbols can replace large activation boxes. A taper may depict a verified dimension-changing projection, with explicit dimensions; do not imply quantitative scale or apply a taper to every linear layer. Keep concatenation distinct from addition. See [Round 14](benchmark/real_papers/rounds/14-mambavision.md). Prefer exact original artwork for visual critique; if only a reproduction is available, document the limitation.

## Final visual and evaluation gate

Use [development coverage](benchmark/real_papers/rounds/final-coverage.md) as a case map, not a quality leaderboard. Choose scientific objects before generic boxes: topology, tensor axes, token identity, mathematical operators, genuine evidence or time grids. Maintain shared identities and matched coordinates. For verified key/value memory, use `python -m paperfig.memory_flow FIGURE.svg` and the [Voyager example](benchmark/real_papers/voyager_memory.svg); distinguish stored executable values from embedded keys and queries. For axis mixing, use `python -m paperfig.axis_mixing OUTPUT.svg --tokens 4 --channels 3` and identify the preserved shape, mixing axis and normalization dependency. For CTDE, separate central training access from local execution. For observed/imagined timelines omit unavailable observations. Teasers use genuine evidence only when supplied. Apply text-before-image to new cases only; freeze source and preview before reveal, record textual cue exposure, and require independent matched-width review and held-out evaluation before claiming visual gains.

For spatial partition changes, preserve the coordinate system and cell identity across matched panels; use outlines for current membership and dashed prior boundaries if needed. Show crossing windows by geometry instead of generic attention boxes. Distinguish clipped geometric windows from cyclic batching and masking. See [Swin Figure 2 comparison](benchmark/real_papers/rounds/15-swin.md), `python -m paperfig.window_geometry OUTPUT.svg --grid 6 --window 3 --shift 1`. Do not replace unavailable real imagery with invented evidence.

For spatial attention or grouping, first identify the relation: contiguous partition, disjoint interleaved groups, overlap, or weighted directed edges. Preserve lattice coordinates and distinguish group membership from feature identity or measured weights. Derive cardinalities and stride from the method; use color plus explicit group IDs where needed, with panel-local IDs clearly marked. Use `python -m paperfig.window_geometry OUTPUT.svg --compare block-grid --grid 6 --window 3` for a bounded illustrative comparison; see [MaxViT transfer](benchmark/real_papers/rounds/16-maxvit.md). Do not infer that a visual grouping rule transfers to other relations without checking semantics.

For resource-aware figures, draw residency, occupancy, indices and missing intermediates explicitly; distinguish symbolic and measured quantities. Review `compression_review_candidates` as prompts, not deletion permissions. Use `--layout auto-fixed-direction` when the reading axis is scientific. See [Round 19](benchmark/real_papers/rounds/19-resource-grammar.md).

For physical, mathematical and discovery figures, distinguish spatial representation changes from time steps; preserve given geometry and mark constructed elements; separate candidate, computed verification and independent experimental evidence. See [Round 20](benchmark/real_papers/rounds/20-cross-domain.md). Never draw synthetic empirical plots or crystal structures as observations.

For statistical and empirical figures, distinguish a mechanism explanation from evidence of its behavior. Show the observable example, target metric and competing cost together when supported; mark the threshold and its meaning, and distinguish a marginal expectation from a per-run guarantee. Use actual data for histograms, never invented frequencies. If evidence is unavailable, label the empty panel explicitly rather than simulating results. See [Round 21](benchmark/real_papers/rounds/21-conformal-risk.md) and [composable panels](docs/panel-composition.md).

For continuous dynamics, preserve matched state/depth axes, separate the sampled rendering of a continuous solution from numerical evaluation locations, and distinguish local vector directions from state trajectories. Mark illustrative dynamics and evaluation schedules as schematic unless supplied by a real solver. Do not encode time as a chain of boxes when the scientific contribution is a transformation law. See [Round 22](benchmark/real_papers/rounds/22-neural-ode.md).

For constrained control, distinguish the physical workspace, state space and control-input space. Show the actual task and intersecting constraints in the coordinates they restrict; distinguish admissible regions, excluded regions, target sets and trajectories. A drawn feasible area is not a safety certificate. Separate a geometric illustration from simulation and hardware evidence. See [Round 23](benchmark/real_papers/rounds/23-cbf.md). Choose the visual form from the scientific claim, not the input's prose order: use geometry for constraints, curves for dynamics, spatial glyphs for structure, and evidence panels for empirical claims. Use a workflow only when execution or information flow is the claim.

For heterogeneous spatial assemblies, select structural views, benchmark evidence and inference mechanism as separate narrative roles. Preserve source coordinates, object identity, common alignment/camera/scale for matched structures, and explicit predicted/reference labels. Use domain tools for verified molecular or physical structures; PaperFig's `spatial` panel glyph supports bounded explicit camera-frame point/edge projection only, not bond inference, alignment or molecular surface rendering. Never substitute a toy structure or invented performance bars for observations. See [Round 24](benchmark/real_papers/rounds/24-af3-spatial.md).

For proof and counterexample figures, first identify the quantifiers, assumptions, exact domain, strict/non-strict boundary and conclusion. Derive matched coordinate geometry, numerical annotations and witness positions from one mathematical specification, keep nuisance parameters fixed, and test that the witness satisfies the assumptions while falsifying the proposed stronger claim. An existential counterexample does not make every outside point or classifier fail. Show ties and unknown regions explicitly. See [Round 25](benchmark/real_papers/rounds/25-smoothing-proof.md) for a bounded analytic Gaussian halfspace example; it is not a general proof verifier.

For robot scene and trajectory figures, distinguish independent task galleries from ordered snapshots of the same trial. Use supplied photographs or video frames for physical evidence; keep synthetic scenes visibly schematic and missing evidence explicitly missing. For matched pose storyboards preserve a common coordinate frame, scale, robot identity, heading, static obstacles and timestamp units; draw only the observed/sample prefix, not future or inferred motion. Do not infer collision-free motion, contact or success from sparse poses. See [Round 26](benchmark/real_papers/rounds/26-mobile-aloha.md) and `python -m paperfig.scene_storyboard SPEC.json OUTPUT.svg` for an explicit bounded top-down renderer.

For multi-panel scientific narratives, choose one focal claim or evidence panel and allocate area by importance and required resolution, not equal box sizes. Declare each panel's role, claim, evidence status and reading dependencies; match dimensions, frame, units and legend for comparisons. Distinguish observed, computed and schematic evidence; never infer causal or execution order from reading order. Use `python -m paperfig.narrative SPEC.json OUTPUT.svg --audit AUDIT.json` for bounded grid composition and declaration checks. Inspect actual plots, text, spacing and data at target insertion width. See [Round 27](benchmark/real_papers/rounds/27-mattergen-narrative.md).

Before rendering a manuscript's figure set, freeze a shared semantic design contract: entity IDs, canonical labels, palette families, physical line weights and redundant encodings; keep metric-specific quantitative scales separate with explicit units and domains. Use `python -m paperfig.design_system MANIFEST.json --out audit.json --strict` to audit tagged SVG marks at each target insertion width. Different scientific encodings may legitimately use different palettes; do not enforce one hue map across unrelated quantities. Explicitly tag semantic marks and labels, preserve raw data, inspect untagged/indirect content and actual rendered figures. See [Round 28](benchmark/real_papers/rounds/28-gencast-style.md).
