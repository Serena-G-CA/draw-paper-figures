# Rounds 33–35: matched geometry baseline

Use the existing reference landmark ruler (separate PR) or manually measured boxes to build a JSON manifest. Each geometry has width, height, and landmarks mapping stable semantic IDs to [x,y,width,height]. Coordinates are page-relative in consistent units, origin top-left. Do not compare unmatched objects or use screenshot pixels as scientific data.

Run python -m paperfig.reference_geometry input.json report.json. Input keys: reference (geometry), candidates (array of id, geometry, eligible_for_review). The last flag must come from an independent semantic and quality audit, not a visual similarity threshold.

The algorithm measures center displacement, size displacement, and page aspect difference in insertion-width units. Equal weights are a provisional engineering choice, not learned perceptual weights. It ranks supplied candidate geometries and retains invalid candidates. It does not automatically detect landmarks in raster images, generate candidates, modify layouts, validate the eligibility flag, or establish aesthetic quality. The actual paper comparison, renderer integration, multimodal critic, and independent benchmark are still pending.
