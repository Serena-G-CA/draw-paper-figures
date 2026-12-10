# Round 13 — GAT: topology-first attention diagrams

Source: Veličković et al., [Graph Attention Networks](https://arxiv.org/abs/1710.10903), ICLR 2018, v3 Figure 1 (p. 4), §2.1 equations (1)–(6). Skill revision 009f72d5859f10823256b2be695c7187c3a945cf; Round 12 was still local at baseline generation. New reference not in development corpus. DeepLabv3+ was rejected when search snippets exposed layout. GAT method was read via ar5iv HTML; its textual caption disclosed head colors and arrow styles, so this is text-plus-caption before image, NOT fully isolated from visual cues or pretraining. Freeze preceded opening the actual target artwork. Official unversioned arXiv PDF page 4 visually inspected after freeze. Versioned PDF and OpenReview endpoint initially unavailable.

Frozen source SHA-256: 535bd015db2cb193a61a4d5b4f5bd8c2309d85ed340cb412f5171aaf276917ab. Frozen PNG SHA-256: 881d3be668b83fd5e19bc97125f0b18247ce0fa1cd6f4e18107b38c9f4a1738b. Both unchanged after reveal. PDF bytes changed despite read-only file permissions in the export environment; cause unknown, not an integrity anchor.

| Observed gap | Transferable rule |
|---|---|
| Repeated formula boxes conceal graph structure | Show scientific topology directly, not a workflow metaphor |
| Same gray path style hides independent heads | Stable head color and dash pattern plus head labels |
| Self inclusion only stated in prose | Draw the self-loop explicitly when it belongs to the neighborhood |
| Repeated layout could imply different graphs | Preserve relative node positions and node identities across small multiples |
| Hidden and final merges differ | Distinguish concat of activated head outputs from activation after mean |

The reference overlays three paths in one neighborhood graph, with a compact neural scoring glyph. Revision uses three small multiples instead of copying the original composition, and shows three illustrative external neighbors rather than the original five. Both canvases 480 × 218 pt; the revision is not a verified original insertion-size proof. Left pair-scoring panel begins with already projected vectors; the baseline includes the shared W explicitly. The revision omits per-edge coefficient labels and retains illustrative output glyphs. Equal-width paths indicate head identity, not actual learned weights. The compact original overlay can be preferable for low-degree graphs; small multiples improve separability at the cost of space. No independent aesthetic judgment or held-out performance claim.

Three local tests passed (frozen source, head topology and self-loop, shared relative positions and outputs); these check declared annotations and positions, not model execution or full scientific correctness. Color and grayscale visually reviewed. Embedded Liberation Serif and Noto Serif substitutes; no actual Times New Roman, no color-vision simulation. Source SVG and locally rendered vector PDF are original. Integrated fixture CI pending.
