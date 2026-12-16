# Real-paper development protocol

The original 13 references in corpus.json have already been studied by the author; later additions are also development cases, not independent blind tests. Split future cases by paper (including related versions); reserve a sealed held-out list. Never store third-party figure pixels in this repository without permission.

1. Record paper version, figure number, exact target width, textual evidence, model/version, skill commit, sampling parameters, allowed tools, token/time budget, and repetitions. Remove target figures and layout descriptions from generation input; use methods, equations and caption. Note possible pretraining exposure.
2. Freeze the initial output and all failures. Reveal the original to the evaluator only after generation. Score original and generated diagrams under identical insertion-size conditions.
3. Use the following rubric (weights total 100). Each criterion is rated 0–5; weight times rating / 5. Missing ratings are not zero; no total until all are observed.
   - scientific accuracy 25
   - scientific narrative 20
   - layout 15
   - semantic color 10
   - information density 10
   - graphic representation 10
   - typography 5
   - engineering deliverable 5

   Anchors: 0 absent/unusable; 1 major defects; 2 substantial repair; 3 adequate; 4 minor defects; 5 strong with explicit evidence. Incorrect scientific relations, leakage, invented evidence or unsupported guarantees are independent hard failures. Original references can also fail; reference similarity is not an objective. When editability cannot be assessed, report missing and no total.
4. Record per-criterion evidence, failure mechanism, transferable fix, regression test and remaining gap. Distinguish reviewer judgment from executable checks. Freeze the next skill revision before paired evaluation on other development cases. Do not tune on sealed cases.
5. Prefer two randomized independent reviewers; preserve disagreement and all failed outputs. Report paired per-paper differences, budget and failure counts. Do not claim independent gains from author self-review or from an intentionally simplified baseline.

## Round 01

See [MAE pilot](rounds/01-mae.md). Reproduce the new schematic:
```sh
python -m paperfig.token_layout benchmark/real_papers/mae.json mae.svg
python -m unittest discover -s tests -p test_token_layout.py -v
inkscape mae.svg --export-type=pdf --export-filename=mae.pdf
```

This is a limited fixed-width masked-reconstruction profile (2–5 rows/columns; 1–6 visible indices, with at least one masked). Do not silently truncate larger sequences: adapt the geometry or label a representative schematic. It is not a general tensor renderer.

## Round 02

[Diffusion Policy time-grid pilot](rounds/02-diffusion.md) adds a two-cycle index-aligned renderer and tests. This is partial coverage of Fig. 2(a), not a complete reconstruction. The renderer supports 1–6 observations and 1–10 predicted actions, execution no longer than prediction, at most 18 total displayed time indices; larger cases require splitting.

## Round 03

[Conditioning comparison](rounds/03-conditioning.md): reusable causal-mask geometry (2–6 tokens), FiLM and separate observation cross-attention. Partial development coverage of Fig. 2(b,c); no complete reference reproduction or independent quality gain claim.

## Rounds 04–05

[Matched policy geometry](rounds/04-policy-geometry.md) and [SAM prompt fusion](rounds/05-prompt-fusion.md) add analytic insets and cache-aware, multi-input/multi-output architecture schematics. Both are partial development comparisons, not independent performance measurements.

## Round 06

[Two-way mask decoder](rounds/06-decoder.md) adds a repeat-count schematic with query/update semantics, separate mask and IoU heads, and regression tests. Partial reference coverage only; automatic cross-figure composition and transfer validation remain open.

## Round 07

[Overview/detail interface audit](rounds/07-expansion.md) adds a reusable annotated SVG contract, a SAM decoder boundary example and mutation tests including a synthetic residual transfer. This is a single-module connectivity check, not general layout or independent real-paper validation.

## Round 08

[Verified agent memory and control loops](rounds/08-agent-flow.md) adds a typed SVG workflow audit, Voyager schematic, pass/fail and reset mutations. The development comparison is partial and the audit covers declared paths only.

## Round 09

[SimSiam text-before-image pilot](rounds/09-simsiam.md) retains a frozen pre-reveal SVG and revised SVG, separates visual and scientific critique, and adds operator-only grammar. No independent blind or quality claim.

## Round 10

[DenseNet feature provenance](rounds/10-densenet.md) compares a frozen abstract-only baseline with an original cumulative-state revision after opening the actual reference. Parameterized feature-identity renderer, tests and freeze hash included. No independent quality or held-out result.

## Round 11

[SENet rank-aware geometry](rounds/11-senet.md) compares a frozen method-informed symbolic schematic against an original tensor/vector revision after revealing Figure 1. Channel identity tests, reproducible renderer and frozen source included; no independent quality or transfer claim.

## Rounds 12–13

[DINO](rounds/12-dino.md) and [GAT](rounds/13-gat.md) retain original baseline/revised SVG pairs and test architecture identity, typed parameter/gradient paths, graph topology and head patterns. Caption cues and PDF hash discrepancies are documented; neither is an independently controlled blind evaluation. No additional specialized renderer is required.

## Round 14

[MambaVision parallel mixer](rounds/14-mambavision.md) retains the frozen and revised SVGs, with explicit branch-path and matched-geometry tests. The exact official PDF image was unavailable; the visual comparison used a reproduction cross-checked against the manuscript. No independent quality claim.

## Consolidation

[Final development coverage](rounds/final-coverage.md) records partial comparison of the remaining original references, including [Voyager key/value retrieval](rounds/09-memory-flow.md) and [MLP-Mixer axis mixing](rounds/mixer-axis/README.md). No full-reconstruction or independent visual-quality claim.

## Round 15

[Swin partition geometry](rounds/15-swin.md) compares a frozen source with the actual arXiv Figure 2 and adds a parameterized coordinate-preserving partition renderer. Caption cue exposure and missing pre-reveal preview are documented; no independent gain claim.

## Round 16

[MaxViT transfer](rounds/16-maxvit.md) reuses the Swin coordinate-preserving grammar for noncontiguous groups, corrects group cardinality and uses redundant membership cues. Sequential development comparison only; no independent quality claim.

## Round 17

[DETR narrative hierarchy](rounds/17-detr.md) adds a claim-first composition plan, source-only pre-reveal baseline, revised SVG and assignment/phase test. Known-case conceptual transfer checks only; no independent quality claim.

## Round 18

[CLIP relation-first planning](rounds/18-clip.md) retains source baseline and revised schematic and integrates the lesson into model planning and advisory validation. No independent quality claim.

## Round 19

[Resource-aware grammar](rounds/19-resource-grammar.md) records two abstract-first source baselines and partial revisions after actual PDF screenshots. Adds advisory compression/composition checks and fixed-direction layout selection. No independent improvement claim.

## Round 20

[Cross-domain grammar](rounds/20-cross-domain.md): GraphCast, AlphaGeometry, GNoME; partial comparisons with documented access limits and shared layout/overlap refactor.

## Round 21

[Conformal Risk Control](rounds/21-conformal-risk.md): abstract-first mechanism baseline, revealed empirical figure, partial evidence-oriented revision. Includes a general panel composer and a review protocol; no blind evaluation claim.

## Round 22

[Neural ODE](rounds/22-neural-ode.md): Figure 1 target fixed before PDF reveal; matched coordinate panels, explicit curve/evaluation separation and vector arrows. Development comparison only.

## Round 23

[Control Barrier Functions](rounds/23-cbf.md): preselected Figure 1 and geometric baseline, physical task-to-constraint comparison, reusable region glyph and claim-first form selection. Development only.

## Round 24

[AlphaFold 3 Figure 1](rounds/24-af3-spatial.md): frozen abstract-informed baseline, publisher figure preview and caption comparison, explicit camera-frame spatial projection and evidence-separated composition. Partial development comparison; no accurate molecular reconstruction or independent quality claim.

## Round 25

[Randomized smoothing Figure 3](rounds/25-smoothing-proof.md): frozen abstract-informed certificate baseline, actual PDF screenshot, matched mathematical regions and analytic binary halfspace witness. Development comparison only.

## Round 26

[Mobile ALOHA Figure 1](rounds/26-mobile-aloha.md): frozen abstract-informed pipeline, actual PDF screenshot, separate physical evidence galleries and explicit sampled pose storyboards. Missing photographs and symbolic pose data labelled; development comparison only.

## Round 27

[MatterGen Figure 6](rounds/27-mattergen-narrative.md): frozen conceptual pipeline, publisher figure preview/caption, claim-first grid composition and declared comparison/reading-order audit. Missing underlying evidence labelled; partial development comparison only.

## Round 28

[GenCast Figures 2–3](rounds/28-gencast-style.md): frozen cross-figure source, partial figure previews and published descriptions, semantic identity contract and SVG mutation tests. No weather data or independent quality claim.

## Rounds 29–30 — final infrastructure

[Round 29: bounded visual feedback](rounds/29-critic.md) reuses the known Round 28 development design and deliberately injects style faults; it is an engineering regression, not a new paper comparison. [Round 30: sealed paired review](rounds/30-independent.md) implements the independent evaluation protocol and synthetic protocol tests; actual independent paper selection, generation and review remain unperformed.


## Round 46 — TokenRouter reference-gap closure

[TokenRouter Figure 4](rounds/46-tokenrouter-gap.md) compares the legacy schedule renderer with a reference-informed revision at a matched 480 pt width. It adds source-supported token labels, average-latency annotations, an explicit SLM/LLM/barrier legend, source-matched tick spacing and compact panel geometry. A structured [gap ledger](rounds/tokenrouter/gap-ledger.json) and reproducible [transcription fixture](rounds/tokenrouter/reference-transcription.json) are retained; no original figure pixels are stored.

This is post-reveal development work. The intervals are manually transcribed from the published schematic, not original runtime logs. The case does not establish blind generation quality, independent reviewer agreement or held-out transfer. The four pending corpus cases and all existing development cases remain development-only until their evidence is completed and independently evaluated.


## Round 47 — PDRVLA cross-family architecture transfer

[PDRVLA Figure 3](rounds/pdrvla/round.md) freezes a text-only architecture first pass before revealing the target PDF page, then records the two-panel architecture comparison, query-based physical-token extraction, and iterative DiT action generation. The original baseline, revised SVG, structured gap ledger and regression tests are retained. This is a development transfer from LLM serving/scheduling to robot VLA architecture, not a sealed holdout or independent human evaluation.
