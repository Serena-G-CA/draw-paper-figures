# Figure atlas — categorized paper and figure index

Serena Guo’s study of eight papers and thirteen figures motivates the first eight rows. Choose by scientific relationship and domain. The index has 24 papers and 30 figure references (Fig. 1e counts as one). See the [reported source colors](style-system.md) and [topology taxonomy](style-system.md#figure-taxonomy). Follow the links for the authors’ artwork.

| Paper and figures | What to borrow | When the convention would mislead |
|---|---|---|
| [MAE](https://arxiv.org/abs/2111.06377), 1 | Carry visible token marks across the encoder; insert mask marks where the sequence is restored. | A large box alone cannot establish a FLOP ratio. |
| [Diffusion Policy](https://arxiv.org/abs/2303.04137), 1, 2 | Hold observation and action endpoints fixed across alternatives; bracket predicted and executed horizons separately. | A denoising iteration is not a robot time step. |
| [Segment Anything](https://arxiv.org/abs/2304.02643), 1, 4, 14 | Move from task/model/data to architecture to decoder; retain the identity of the expanded box. | A detail panel with different port names breaks the correspondence. |
| [Voyager](https://arxiv.org/abs/2305.16291), 2, 4 | Align retrieval and insertion on the same storage column; label read and write edges. | A single bidirectional edge hides when the library changes. |
| [OpenVLA](https://arxiv.org/abs/2406.09246), 1, 2 | Anchor a teaser with a concrete observation and action; reserve component IDs for the architecture panel. | A robot photograph alone does not establish hardware evaluation. |
| [QMIX](https://proceedings.mlr.press/v80/rashid18a.html), 2 | Expand the mixer and agent separately; show which component can see global state. | Routing global state into the deployed agent changes the method. |
| [AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w), 2 | Encode pair and single representations with matrix and strip glyphs; mark gradient boundaries locally. | A shape implies axes; identify what they index. |
| [DreamerV3](https://doi.org/10.1038/s41586-025-08744-2), 1 | Align observed and imagined timesteps; show exactly where observations end. | An image over every imagined state implies access to future observations. |

## Additional readings

| Paper | Figure-specific lesson | Transfer exercise |
|---|---|---|
| [Radford et al., ICML 2021](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf), Fig. 1 | Two encoders meet in a matrix; subsequent panels reuse them to construct and apply a classifier. | Label both axes and matching entries. Put class-name prompts in the classifier-building phase. |
| [He et al., CVPR 2016](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf), Fig. 2 | The identity path bypasses the learned transformation and meets it at addition. | Trace both paths from the same input and name the merge. An unlabeled fork could imply concatenation. |
| [Page et al., BMJ 2021](https://www.bmj.com/content/372/bmj.n160), Fig. 1 | Screening and exclusions have distinct paths. Records, reports and studies are different units. | Reconcile counts within each unit and label a change of unit before comparing totals. |

## Expanded figure cases by domain

New entries are based on linked HTML captions and methods, not fresh PDF color extraction. Figure numbering follows the linked version; design recommendations are our synthesis. No third-party artwork is redistributed.

| Domain | Paper | Venue / version | Figure | Transferable design | Caveat |
|---|---|---|---|---|---|
| Vision | [SAM 2](https://arxiv.org/html/2408.00714) | ICLR 2025 | 3 | Streaming frames and prompts join prior memory at the decoder; draw a separate memory return. | Identify when memory is available; omitted embedding edges need not be absent in the method. |
| Sequence | [Mamba](https://arxiv.org/html/2312.00752) | COLM 2024 | 1, 3 | Separate channel/state/time dimensions; compare H3, MLP and Mamba blocks on one grammar. | Do not equate state updates with attention or infer area ratios. |
| Forecasting | [TimeCMA](https://arxiv.org/html/2406.01638) | AAAI 2025 | 2 | Separate time-series and language branches before cross-modal alignment. | Specify actual alignment direction and inputs. |
| Forecasting | [Chronos-2](https://arxiv.org/html/2510.15821) | arXiv 2025 preprint version | 1 | Scale, patch and embed; distinguish time attention and group attention, then quantile output. | Future target patches are masked; group attention does not expose future labels. |
| Agent systems | [SWE-agent](https://arxiv.org/html/2405.15793) | NeurIPS 2024 | 1 | Place agent-computer interface between model and environment; distinguish action and feedback. | An interface is not a new language model. |
| Agent evaluation | [SWE-bench](https://arxiv.org/html/2310.06770) | ICLR 2024 | 1 | Separate issue/PR task construction from patch generation and tests. | Passing tests is not proof of correctness. |
| Agent evaluation | [OSWorld](https://arxiv.org/html/2404.07972) | NeurIPS 2024 | 2 | Separate initialization, interaction, post-processing and evaluation. | Parallel environments do not imply identical states or unrestricted evaluator access. |
| Scientific AI | [AlphaFold 2](https://www.nature.com/articles/s41586-021-03819-2) | Nature 2021 | 1e | Distinguish representation trunk and structure module. | Do not confuse recycling with independent models or area with parameters. |
| Scientific AI | [CombFold](https://www.nature.com/articles/s41592-024-02174-0) | Nature Methods 2024 | 1 | Pairwise prediction, representative transforms and hierarchical assembly in three stages. | Distinguish predicted structures from validated ones. |

## Additional caption-verified cases

Linked HTML captions and accompanying method checked; no new PDF color extraction. Figure numbering follows the linked version.

| Domain | Paper | Venue | Figure | Topology | Transferable principle | When this misleads |
|---|---|---|---|---|---|---|
| Forecasting | [TimesFM](https://arxiv.org/html/2310.10688v4) | ICML 2024 | 1 | time grid; pipeline | Map past patches to tokens, use causal transformer layers and map output tokens to later forecast patches. | Do not show future targets as input or assume equal input/output patch lengths. |
| LLM training | [QLoRA](https://arxiv.org/html/2305.14314v1) | NeurIPS 2023 | 1 | matched comparison; phase separation | Align fine-tuning alternatives; distinguish frozen quantized backbone, trainable adapters and optimizer memory. | Gradient propagation through frozen weights does not make them trainable; area is not an exact memory ratio. |
| Interpretable architecture | [KAN](https://arxiv.org/html/2404.19756v5) | ICLR 2025 | 0.1 (HTML version) | matched comparison; function glyphs | Contrast fixed node activations and learned edge functions on a common graph skeleton. | Structural differences do not prove universal efficiency or accuracy advantages. |
| Agent / RL | [AGILE](https://arxiv.org/html/2405.14751v2) | NeurIPS 2024 | 1 | closed loop; overview + example | Separate policy, executor, tools and memory; distinguish policy-generated actions from executor-appended observations. | Do not label observations as generated actions or imply unlimited expert access. |

## Cross-index: domain × topology

| Topology | Architecture / forecasting | Robotics / agent | Scientific / evaluation |
|---|---|---|---|
| Pipeline | MAE, ResNet, TimesFM | OpenVLA | AlphaFold 2, CombFold |
| Matched comparison | Mamba, KAN, QLoRA | Diffusion Policy, DreamerV3 | — |
| Time grid | TimesFM, Chronos-2 | Diffusion Policy, DreamerV3 | — |
| Overview + inset | SAM, SAM 2 | QMIX, AGILE | AlphaFold 3 |
| Closed loop | SAM 2 | Voyager, AGILE | SAM data engine |
| Branching protocol | — | — | PRISMA |
| Phase-separated lanes | QLoRA, TimesFM | QMIX, DreamerV3 | SWE-bench, OSWorld |
| Tensor geometry | MAE, CLIP, Mamba | OpenVLA | AlphaFold 3 |
| Teaser + evidence | SAM | OpenVLA | — |
| Mathematical geometry | KAN (function glyphs) | Diffusion Policy (action-space views) | — |
| Evaluation lifecycle | — | SWE-agent | SWE-bench, OSWorld, PRISMA |
| Multi-panel narrative | SAM, TimeCMA | Voyager, AGILE | AlphaFold 3 |

A dash means no indexed example, not that none exists.

## Reading paths (all cases)

| Paper type | Cases | Useful topology |
|---|---|---|
| Vision / representation | MAE, SAM, SAM 2, ResNet | Pipeline, inset, tokens |
| Multimodal | OpenVLA, CLIP, TimeCMA | Parallel fusion, neutral trunk |
| Sequence / forecasting | Mamba, Chronos-2, TimeCMA | Time and series axes |
| Robotics / RL | Diffusion Policy, QMIX, DreamerV3, OpenVLA | Matched comparison, time grid, training-only signal |
| Agent / tool use | Voyager, SWE-agent, OSWorld | Loop, read/write, interface |
| Benchmark / evaluation | SWE-bench, OSWorld, PRISMA | Lifecycle, selection and scoring |
| Scientific AI | AlphaFold 2/3, CombFold | Tensor glyphs, multi-panel and assembly |
| Statistical methodology | PRISMA (screening topology only), reading queue below | Data separation, decision, mathematical geometry |

## Method-reading queue (not figure-audited, excluded from counts)

- [Adaptive Learn-then-Test, ICML 2025](https://proceedings.mlr.press/v267/zecchin25a.html): candidate ordering and calibration.
- [Early Time Classification, ICML 2024](https://proceedings.mlr.press/v235/ringel24a.html): stopping/time boundaries.
- [Controlling Uncertainty and Hallucination Risk in Multi-Agent Fact Verification, UAI 2026](https://proceedings.mlr.press/v337/kostka26a.html): verification and calibration gates.
- [UTBoost, ACL 2025](https://aclanthology.org/2025.acl-long.189/): test augmentation and evaluator integrity.

Contributions must specify source version, figure number, observation versus inference, and caveat. Report hex values only with documented extraction provenance.
