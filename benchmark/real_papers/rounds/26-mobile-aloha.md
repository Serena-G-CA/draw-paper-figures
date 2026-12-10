# Round 26 — Physical evidence and sampled pose narratives

[Mobile ALOHA, Fu, Zhao & Finn, arXiv v1 Figure 1, p. 1](https://arxiv.org/pdf/2401.02117v1#page=1); [CoRL 2024 proceedings, published 2025](https://proceedings.mlr.press/v270/fu25b.html). [Frozen baseline source](https://github.com/Serena-G-CA/draw-paper-figures/commit/a0d2b17aa2137497a13228454a5bea14d15fb0c6) and [pre-reveal record](mobile-aloha/pre-reveal.md) preceded opening the PDF and inspecting the page-1 screenshot. The initial source was a three-box pipeline; no raster was frozen. No third-party photo pixels copied.

| Baseline | Actual reference | Transferable lesson |
|---|---|---|
| Three equal process boxes | One large teleoperation photograph, six smaller task photographs | Establish a dominant physical system view and a compact, captioned task gallery. |
| Single generic mobile output | Distinct learned tasks in real environments | Use actual sourced frames; do not substitute generated images as evidence. |
| Implicit sequence | Six independent tasks in a grid, not one continuous rollout | Distinguish a task montage from temporally ordered frames; do not connect independent trials by arrows. |
| No scene or pose representation | Visible hardware and interactions; not a metric trajectory | Add a separate matched-coordinate storyboard only when pose samples are available. |

[Revised input](mobile-aloha/revised.json) intentionally leaves the two photographic evidence panels missing and adds an original symbolic top-down approach storyboard (three steps, one robot, two static rectangles). It is not a recreation of the photographs, measured Mobile ALOHA kinematics or a robot execution log. The trajectory is an independently constructed teaching example inspired by the cabinet navigation described in the introduction, not digitized from Figure 1. No claim of arm contacts, motion feasibility, speed, collision avoidance or task success. The renderer can also accept explicit supplied tracks with a provenance string; this checks declaration only, not source validity. The dashed history connects samples as a visual guide, not an estimate of intermediate motion. Units are explicit; step indices are not seconds. Tracks, coordinate frame and scene extents are fixed across panels. Multiple tracks are supported but labels and paths need manual readability review.

Run `python -m paperfig.scene_storyboard benchmark/real_papers/rounds/mobile-aloha/revised.json scene.svg`. The shared panel compositor renders editable marks. Regression tests check fixed scene geometry, prefix-only history, strict timestamp ordering, identity, footprint bounds, provenance, and determinism. No independent visual ratings, print proof or physical transfer validation yet.
