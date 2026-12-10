# Round 10 — DenseNet cumulative feature provenance

Reference: Huang et al., [Densely Connected Convolutional Networks](https://arxiv.org/abs/1608.06993), CVPR 2017, arXiv v5 Fig. 1 and §3. The target was not in the existing corpus or atlas. This is a sequential development exercise; model pretraining exposure is possible.

## Before reveal

Skill commit: aa1b5783be65a09f978f47ee1c7f91893292117a. Initial input was the arXiv abstract only, specifically its description of all-to-all feed-forward connections. It was deliberately limited rather than the entire manuscript to avoid revealing artwork. Two other candidate papers were rejected when search snippets described their diagrams. The DenseNet target figure was not opened before baseline generation. Baseline has four transformation boxes, input x0 and ten direct connections, no explicit concatenation operator; this is a limitation of the narrow text input.

Pre-reveal freeze SHA-256:
- baseline.svg: dc90ff7319d318292fde7acee015ae95127e65efaa19b2837611da6cf9bc45a1
- baseline.png: a92f6bbba5f115989e18fe4352292c1fbc36774594259e8e6f6e07648212935a
- baseline.pdf: 7075c3ad0e3fc090b90317529201fff8e8ae5302b5047afd79bb48a90c56e062

SVG and PNG rechecked unchanged after reveal. PDF byte checksum changed in the export environment (cause not established); do not use the PDF as an integrity anchor. Source and frozen hash committed.

## Reveal and visual reflection

The arXiv v5 PDF page 1 was visually inspected only after freeze. Original Figure 1 depicts an input and four newly computed groups as descending stacked feature maps. Colored curves preserve source identity across later transformations, and it includes the transition layer. The original geometry is more spatially expressive than the baseline. The original caption specifies growth rate 4. The CVF PDF endpoint was unavailable, so the comparison is to arXiv v5, not independently verified camera-ready artwork.

| Observed gap | Transferable correction |
|---|---|
| Gray paths obscure feature provenance | Maintain a stable color and index for every feature group |
| Long arcs cross and compete for attention | When the method truly concatenates persistent features, depict a cumulative state rather than every pairwise edge |
| Generic incoming arrows obscure merge semantics | Mark concatenation explicitly, not addition |
| Boxes dominate abstract structure | Reserve boxes for transformations, use stacked strips for feature data |

Revised diagram: C0=[x0], xj=Hj(Cj-1), Cj=[Cj-1,xj]. This is equivalent for channel-concatenating dense layers, not a generic rule for arbitrary skip connections. Each strip stands for a feature group, not one channel or measured tensor dimensions; no quantitative parameter/growth-rate encoding. The transition layer and actual spatial feature volumes are omitted. The original direct connection graph makes individual paths more explicit; the cumulative view emphasizes preserved data identity. Neither view is universally preferable. Same 420 pt x 172 pt canvas as baseline; four computation blocks remain. No visual-score claim.

## Verification

Four local unit tests passed for 2–5 layers: cumulative identities, consistent fills/strokes, stage-order annotations, invalid input, determinism. Repository adds a fifth frozen-source test and uses package import instead of local standalone import; full CI pending. Color and grayscale at 160 dpi inspected. PDF embeds Tinos and DejaVu Serif, not actual Times New Roman; 420 pt is a chosen schematic width, not the actual paper's single-column width. Tests verify declared state structure, not scientific correctness of arbitrary input or visual quality. Independent human review, full-text-before-reveal generation, transfer to a different paper and venue-size proof remain open.

Reproduce:
```sh
python -m paperfig.feature_flow densenet.svg --layers 4
python -m unittest discover -s tests -p test_feature_flow.py -v
inkscape densenet.svg --export-type=pdf --export-filename=densenet.pdf
```

Next test provenance in a different paper, and compare at its actual single-column size.
