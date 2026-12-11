# PaperFig Studio · v0.5 preview

Local manuscript-to-editable-vector workflow, intended for author-supervised scientific schematics, not photorealistic images or invented experimental results.

## Install and launch

macOS: install Graphviz, Poppler and Inkscape (for example with Homebrew; Inkscape's executable must be on PATH). Linux: install graphviz, poppler-utils and inkscape. Python >=3.9.

    python -m pip install -e .
    paperfig studio

The browser opens a loopback-only application. Try the synthetic demo first; no API key is required. Import manuscript text or a text-extractable PDF, DOCX, Markdown or TeX. TeX is read as text, never executed. Scanned PDFs need external OCR; review extraction, especially mathematical notation. Limit 15 MiB and 80,000 extracted characters. Use relevant sections rather than silent truncation.

Select venue, actual insertion width from manuscript template, figure type, palette and specific requirements. Generic ML/IEEE profiles are recommendations, not certified venue rules. Nature primary column presets are 89/183 mm; standard label typography uses Arial 5–7 pt, with separate panel letter rules. Nature has explicit restrictions on generative AI in figures; AI planning is disabled for Nature profile and imported diagrams have an origin warning. Verify exact journal policy. See https://research-figure-guide.nature.com/figures/image-integrity/ and https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/. Do not use AI-generated visual content when prohibited. No other venue's current AI policy is automatically certified.

## Optional automatic semantic planning

Set PAPERFIG_MODEL to a model that supports Chat Completions JSON-object output. Set PAPERFIG_API_KEY (or OPENAI_API_KEY); optionally PAPERFIG_BASE_URL for a compatible endpoint, default https://api.openai.com/v1. The endpoint must use HTTPS or an explicitly configured loopback URL. Model credentials are read from the process environment, never entered in the browser. No credentials are bundled. Model calls may incur cost; a ChatGPT subscription is not API credit.

Click Generate AI draft and explicitly consent to sending the extracted text and brief to the configured provider. The provider may process or retain data according to its terms. No request is made on extraction, preview, audit or export. For confidential work, manually author a v1 spec, use an approved local provider, or copy the planner prompt only into an approved Agent. The output must pass the existing scientific graph validator and contain literal line-anchored quotations for every node and edge. Quote presence is not entailment; review claims, omissions and access paths.

## Precision editor

Drag nodes with configurable snap increments, or enter x/y/w/h, label size and stroke width in actual insertion points (0.1 pt editing). Edit fills/strokes, text color, roles, phases, caption and source evidence. Click an arrow or select it from the inspector to change endpoints, edge kind, ports, manual bend points and label coordinates. Add bends by clicking the canvas. Add/delete nodes and arrows directly from the toolbar; deleting a node also removes its incident arrows and referenced forbidden paths after explicit confirmation. New elements are marked unverified until you supply evidence. Arrow keys nudge selected nodes by the snap interval (Shift for 10×). Use JSON spec import for structural edits such as phase lists and forbidden paths; it re-runs layout, so save before applying. Change the target venue or width with Apply brief & relayout; this deliberately recomputes geometry. Undo/redo and editable project save/open are supported. Auto layout considers six Graphviz candidates, then translates selected geometry into a custom point-coordinate SVG editor. Preview and export share the same server-side SVG generator. Initial edge routes sample Graphviz curves into editable point lists when available; reset route uses editable automatic orthogonal routing with bounded obstacle detours. Manual bends are never overwritten. If no feasible detour exists, the original route remains and the audit warns. They are not exact Graphviz splines. Review warnings and move routes when needed.

## Export and audit

Export a ZIP with figure.svg, editable project.json, spec.json, design_brief.json, caption.txt, evidence_map.json, audit.json, vector PDF and PNG at 300/600/1200 DPI when Inkscape succeeds. Missing/failed export tools are recorded rather than faking outputs. PDF font inventory uses Poppler. Font availability varies by machine. The project contains manuscript text; do not distribute the entire ZIP unless authorized. Extract only figure/caption for publication.

Run the audit after every meaningful edit. It checks declared semantics, evidence quote matches, font size and family, node/phase overlap, out-of-bounds geometry, basic edge-through-node intersections and approximate label overflow; Inkscape provides measured text boxes when installed. It does not certify full venue compliance, scientific entailment, exact math rendering, color-vision accessibility or arrow-crossing absence. A bounded strict transverse edge-crossing audit flags possible intersections; touching, collinear overlap and arrowheads require manual review. The first layout may need manual adjustment; do not shrink labels just to make them fit. SVG is editable text, not generative raster artwork. This preview supports one graph canvas with phase groups, not arbitrary multi-panel diagrams, native LaTeX typesetting or automatic graphical abstracts.

## CLI

    paperfig draft paper.md --venue ICML --width-pt 360 --figure "method overview" --palette architecture --send-to-model --out draft.zip
    paperfig draft paper.md --venue ICML --width-pt 360 --spec my-spec.json --out draft.zip
    paperfig export project.json --out final.zip --dpi 600
    paperfig studio --port 8765

The output ZIP must not already exist. Open project.json inside the ZIP in Studio. Use --spec with exact requested width. --send-to-model is explicit authorization to send manuscript to configured provider.

## Security and scope

The application listens on 127.0.0.1 only and checks Host, same-origin POST and per-process session token. No arbitrary filesystem write path is exposed to the browser; exports are generated in temporary directories. This is a personal local tool, not a hardened multi-user web service. Do not expose the port publicly. No persistent server storage or cloud hosting is included.

### Precision polish (0.5.3)

Select a node and use Alignment reference / Align to reference to align left, right, top, bottom, either center axis, or match width/height. The edit enters undo history and does not change the scientific graph or manual bends. Fit width adjusts preview zoom only; Cmd/Ctrl+Z and Shift+Cmd/Ctrl+Z undo/redo outside text inputs. Automatically positioned edge labels rank local candidates by bounds, node overlap, prior label overlap and proximity to the path midpoint. Explicit label coordinates remain authoritative. New collision warnings use approximate boxes; measured Inkscape audit and human review remain necessary. The store role uses a cylindrical symbol in Studio.

## Screenshot-guided refinement (local reference overlay)

Use a legally accessible figure from a high-quality paper as a **development reference**, not a publication asset. Record its citation, figure number, version and the intended design lesson. Crop to the actual figure boundary; keep the reference image private unless redistribution is permitted. Open an editable project, expand Reference image, select PNG/JPEG/WebP (15 MiB, up to 40 million decoded pixels), and adjust opacity from 0–100%. The overlay uses the same viewport as your SVG; it is centered and preserves aspect ratio. If the aspect ratio differs by more than 1%, the status warns that pixel alignment is not established. Crop again or adjust the editable canvas to match; never stretch a scientific reference to force agreement. The displayed point-per-reference-pixel conversion can guide the existing snap/coordinate inspector. The image ignores pointer events so dragging and selecting remain available. Clear it when switching to a different reference. It survives redraws within the tab only; it is not a project property, undo state, API request, model input or exported asset. Reloading the tab discards it.

Repeat: freeze a baseline SVG, examine layout and scientific role of each mark, rebuild the transferable visual grammar using native vector elements, compare at identical insertion width, correct the largest concrete defects, and run typography/geometry/evidence audits. Distinguish style similarity from scientific fidelity. Do not use pixel similarity to reward copying experimental data, labels, artistic assets or an unrelated geometry. Recreate third-party artwork only within permitted study use; publish original artwork for your own manuscript. No image-to-vector inference, browser visual test, or automatic style-cloning claim is implied by the overlay.

### Reference landmark ruler

Choose **Measure two points**, then click two landmarks on the visible reference. It temporarily intercepts canvas clicks, so no node, edge or geometry changes occur. The ruler shows signed horizontal/vertical displacement and Euclidean distance in source pixels and fitted insertion points, using the aspect-preserving scale and centered image offsets. Click outside the fitted image is rejected. Escape or Stop measuring exits ruler mode; Reset ruler clears readings. The ruler recalculates fitted distances if the canvas changes, and clearing or replacing the reference clears measurements. Neither guide marks nor measured coordinates are saved, uploaded or exported. This is manually selected design geometry, not automatic object detection, exact raster registration, or scientific measurement. Use it to compare whitespace, relative layout and mark dimensions, then manually transfer justified design choices via the inspector. The underlying scientific graph must remain unchanged unless independently supported by the manuscript.
