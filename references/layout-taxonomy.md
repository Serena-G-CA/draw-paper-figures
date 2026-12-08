# Figure taxonomy

Choose topology by scientific claim, not venue. Domain and topology are orthogonal.

| Topology | Question | Construction | Reject if |
|---|---|---|---|
| Linear pipeline | What transforms into what? | One reading direction, labeled payloads | Undefined arrows |
| Matched comparison | What changed? | Align common backbone and first divergence | Unshared weights appear shared |
| Time-unrolled grid | When is data available? | Align observation, prediction, execution | Future leakage |
| Overview + inset | How does a module work? | Stable parent identity, matching ports | Inset changes interface |
| Closed loop | How does state evolve? | State, feedback payload, stop condition | Recurrence confused with bypass |
| Branching protocol | Who accepts or rejects? | Gate, predicates, separate exits | Missing branch |
| Phase-separated lanes | What is learned vs deployed? | Freeze marker, train/deploy boundary | Evaluation influences fit |
| Tensor geometry | What is indexed and combined? | Axes, token glyphs, explicit merge | Invented dimensions |
| Teaser + evidence | What is the contribution? | Concrete example, gray framing | Illustration presented as results |
| Mathematical geometry | Where does a guarantee hold? | Axes, sets, boundary assumptions | Schematic treated as measured |
| Evaluation lifecycle | What is a task and success? | Construction, split, frozen model, score | Changing counts or data leakage |
| Multi-panel narrative | How do mechanism and evidence connect? | Claim, mechanism, evidence where warranted | Contradictory panel order |

## Domain-specific recipes

**Architecture / multimodal:** neutral routine blocks; role-coded token strips. Keep conditioning signals at the receiving operation. For fusion show both tracks and name the operator. Use MAE, SAM, OpenVLA and CLIP.

**Forecasting / sequence:** horizontal time, vertical series axis. Distinguish past-only and future-known covariates from target labels; mark mask and forecast horizon. Use Chronos-2, TimeCMA and Mamba. Grouping does not permit future target access.

**Robotics / RL / control:** observed/planned/executed bands and current time marker; separate solver iterations from environment time. Align intervention and baseline at first true difference; separate decentralized observation from centralized training. Use Diffusion Policy, QMIX and DreamerV3.

**Agent / evaluation:** separate planner, tool interface, environment and storage; label actions, feedback and memory read/write. Separate benchmark construction from scoring. A passing test is not proof of correctness. Use Voyager, SWE-agent, SWE-bench, OSWorld.

**Statistics / theory:** separate candidate construction, freeze, calibration/test, decision. State independence/exchangeability as applicable. Label axes, feasible-set boundaries and precise guarantee; never imply every accepted candidate is correct. PRISMA provides screening topology, not statistical proof. See the atlas reading queue.

**Scientific AI:** use labeled shape glyphs when dimensions are known; distinguish latent representations from measurements; mark stop-gradient locally and shared weights only if supported. Use AlphaFold 2/3 and CombFold.

See [palette profiles](palettes.json) and [visual language](style-system.md). Copy role_id, meaning, fill, stroke, text, glyph, edge encoding, figure IDs and evidence to a manuscript registry before designing any panel.
