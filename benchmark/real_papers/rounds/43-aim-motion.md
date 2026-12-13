# Round 43: Articulation in Motion (ICLR 2026)

Paper: https://arxiv.org/abs/2603.02910

Inspected Figures 1–5 and Sections 3.1–3.2. The method distinguishes a static base from moving Gaussian primitives, uses continuous motion trajectories rather than only start/end correspondence, then groups rigid-part trajectories and estimates joint type, axis and magnitude. The diagrams benefit from preserving part identity across time and visually separating static and moving evidence. This iteration adds only explicit author-supplied revolute/prismatic transforms to the existing spatial compositor, using Rodrigues' formula for revolute motion. The 3-state cabinet-like fixture is synthetic; it does not implement AiM's dual-Gaussian training, trajectory extraction, sequential RANSAC, physical simulation or automatic joint inference. No real asset or independent visual rating is included; corpus case remains pending.
