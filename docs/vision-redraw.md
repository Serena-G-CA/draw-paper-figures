# Image-guided redraw (experimental)

The optional vision loop sends actual equal-insertion-width PNG previews to a locally
configured vision-capable Chat Completions model. It proposes a graph direction,
bounded node/rank spacing and a subset of author-approved nonsemantic borders and
glyphs. The original evidence specification, nodes, labels, phase memberships and
edge semantics are retained. Graphviz recompiles editable SVG/PDF; existing graph
identity, typography, geometry and rendered label-overlap checks gate each candidate
before two position-only paired image judgments with opposite image order. A candidate
becomes the next anchor only if both judgments prefer it; inconsistent preferences
retain the current layout. Reviewers may abstain with a tie; neither uncertainty nor
a malformed response promotes a candidate. This controls simple position bias, not all model bias.
Orientation is locked by default; pass --allow-direction-change only if orientation is scientifically nonsemantic. All rendered attempts and reasons are retained. No final artifact is automatically
approved; model preferences are not independent aesthetic evidence.

```sh
export PAPERFIG_MODEL=YOUR_VISION_CAPABLE_MODEL
# Configure PAPERFIG_API_KEY and optionally PAPERFIG_BASE_URL locally.
python -m paperfig.vision examples/independent-audit.json --out build/vision --rounds 2 --consent
```

Requires Graphviz, Inkscape and an explicitly consented provider that supports image
inputs and JSON response format. The images can reveal unpublished research; only
use a provider you are authorized to send them to. The program never sends the
manuscript or original evidence JSON, but visible labels and approved node IDs may
be disclosed. No redirects are followed. Nature profile is disabled, as for AI
planning. Up to four rounds and three provider requests per round; the report records
actual and maximum request counts and both judgments. No model API
dependency is installed. Offline tests use simulated responses, not real model
quality results. Scope: graph layouts, not arbitrary raster-to-vector parsing,
complex scene reconstruction, or full collision certification. A model's paired
preference is subjective; independently review the retained outputs.
