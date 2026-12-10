# Round 09 — Typed key/value memory flow

Reference: Wang et al., [Voyager](https://voyager.minedojo.org/), TMLR March 2024, Fig. 4 and §2.2 ([paper](https://openreview.net/pdf/625b7da181479e7642abce270739da66290f0fa3.pdf)). Known development case, not blinded. Method and caption were checked from indexed primary-source text; the initial editable SVG and audit were frozen at `ab16f53db84da8751bc2de08501708a40f505b21` before opening the authors' project-site [original figure](https://voyager.minedojo.org/assets/images/skill_library.png). Direct PDF screenshot access was blocked by OpenReview's browser challenge, so the visual comparison is to the project-site artwork. No original artwork is redistributed.

| Observed difference | Transferable design rule |
| --- | --- |
| The source figure names the GPT-4 and GPT-3.5 roles; the initial template used generic program/description/plan labels. | Label producer roles without inferring additional models or shared weights. |
| The source returns five named skills; the initial template used generic top-k. | Match the reference's stated retrieval setting (top-5), rather than implying measured rankings. |
| The source uses concrete code, text and game-item glyphs; the schematic uses text boxes. | Keep paired insertion/retrieval lanes and add task-specific evidence glyphs only when authorized and grounded. |
| The key and value paths in the original converge at insertion. | Keep the key derivation and executable-value bypass separately visible; use a single aligned library identity and labeled fields. |
| Query context combines the task suggestion with environment feedback. | Draw both payloads entering the context operation, not the storage key. |

The new fixture annotates ten semantic roles and ten directed payloads. The audit rejects missing/duplicate roles and edges, unknown endpoints, keys derived directly from code, unverified writes, feedback routed to storage, reversed query directions, and retrieval of keys instead of executable values. The tests include an identifier-renaming transfer check. This is an exact contract for this topology, not a general graph language. It does not authenticate annotations, prove that a verifier is correct, measure retrieval performance, or inspect arbitrary SVG geometry. The phrase “verified program” means accepted by the paper's self-verification mechanism, not formally proved correct.

Reproduce:

```sh
python -m paperfig.memory_flow benchmark/real_papers/voyager_memory.svg
python -m unittest discover -s tests -p test_memory_flow.py -v
inkscape benchmark/real_papers/voyager_memory.svg --export-type=pdf --export-filename=voyager_memory.pdf
```

Declared insertion width: 480 pt; fonts requested Times New Roman with serif fallback. Local full print proof and independent paired reviewer scores are not available in this round; check actual fonts, final insertion width and visual accessibility before publication. No quantitative quality gain is claimed. The initial and revised versions remain in Git history.
