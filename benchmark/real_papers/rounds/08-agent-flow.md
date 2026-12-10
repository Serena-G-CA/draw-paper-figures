# Round 08 — Verified agent memory and control loops

Reference: Wang et al., [Voyager](https://arxiv.org/html/2305.16291), Fig. 2, §2.1–2.3 and Appendix A. Visual reference inspected directly from the author's previously supplied figure-study document (page 6, original figure crop); method independently checked in the arXiv v2 HTML. Known development case, not blinded.

The original uses three modules, concrete game imagery and executable code, separate skill retrieval, environment feedback, critique, and a success-only skill-library insertion. The new schematic also shows the bounded-attempt branch described by the algorithm. It is not a full reconstruction: no Minecraft image, real code listing, exact retrieval-index implementation, task sequence, or performance data is reproduced.

| Gap | Transferable fix |
|---|---|
| One generic arrow hides memory query versus result | Typed query and read edges with paired endpoints |
| Successful and failed experiences may be confused | Explicit pass/fail control gate and write-only commit step |
| Old verification may be reused after regeneration | Reset verification on new task/program; explore the reachable (step, verified) product graph |
| Environment feedback and critique confused with control flow | Separate dashed information paths |
| Failed attempts may loop forever in the drawing | Explicit attempt-limit exit back to curriculum |

Local verification: four unittest methods passed, including eight negative mutations and a stale-verification counterexample. The synthetic renamed review/publish fixture checks label-independent behavior, not independent real-paper transfer. The audit explores six reachable control states in the original fixture and confirms the declared commit-to-library edge. It checks annotations only: incorrect or missing annotations, verifier accuracy, actual execution, task termination, geometry, and source fidelity require separate review. Attempt counts are not modeled or proved bounded by this audit; the attempt-limit branch is schematic. No automated claim of correctness or aesthetic superiority.

SVG and PDF rendered locally at 540 pt width; color preview and grayscale inspected and feedback routing revised. Embedded font is Tinos, not actual Times New Roman. Not a verified journal insertion-size proof. The reference artwork is not redistributed.

Reproduce:

```sh
python -m paperfig.agent_flow benchmark/real_papers/voyager_loop.svg
python -m unittest discover -s tests -p test_agent_flow.py -v
inkscape benchmark/real_papers/voyager_loop.svg --export-type=pdf --export-filename=voyager_loop.pdf
```

Next: separate retrieval and insertion into matched lanes (Fig. 4), model description/embedding/value roles and distinguish task/state query from stored key. Extend the audit to labeled version identities if the manuscript requires more than a single verification bit.
