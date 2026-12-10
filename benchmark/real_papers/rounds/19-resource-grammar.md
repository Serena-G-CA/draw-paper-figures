# Round 19 — resource-aware scientific abstraction

References: [FlashAttention v2 Fig. 1, p. 2](https://arxiv.org/pdf/2205.14135v2#page=2), NeurIPS 2022; [PagedAttention v1 Figs. 3, 6, 7, pp. 4 and 6](https://arxiv.org/pdf/2309.06180v1#page=6), SOSP 2023. Both abstract pages were opened before the [two-source freeze](https://github.com/Serena-G-CA/draw-paper-figures/commit/4c16a5c1da296c705323a3a055cf0d6fe0fb45ca); PDF pages were opened and screenshot-inspected afterward. Specific PagedAttention targets were selected after opening the PDF, so this is an overview-to-reference pilot, not a preregistered figure reconstruction. Prior model exposure possible; no pre-reveal raster or independent model control.

## FlashAttention

[Baseline](flash-io/baseline.svg) treats IO awareness as an operator in a uniform pipeline. Actual Fig. 1 combines memory hierarchy, tiled matrix computation, dashed conceptual attention matrix, nested loops and an empirical runtime breakdown. The [revised original schematic](flash-io/revised.svg) shows residency tiers, tile movement and the nonmaterialized intermediate explicitly. It omits the empirical panel and detailed online softmax schedule; no speedup or quantitative capacity is invented.

## PagedAttention

[Baseline](paged-kv/baseline.svg) names fragmentation and cache sharing without depicting either. Actual Fig. 3 shows occupied, reserved and fragmented slots; Fig. 6 shows logical blocks, block table, physical blocks and evolving fill counts; Fig. 7 shows two requests in a shared physical pool. The [revised original schematic](paged-kv/revised.svg) focuses on Fig. 6 with distinct logical and physical indices, illustrative mapping 0→4, 1→0, 2→3 and partial occupancy. No sharing or fragmentation comparison is claimed by the revision. It omits exact fill-count updates, refcounts, sharing and empirical metrics.

## Transfer rules

Draw the constrained object and the actual transformation, not the name of the optimization. Separate logical identity from physical placement, occupancy from capacity, hypothetical regions from allocated memory, and measured data from illustrative geometry. Reserve matched axes for comparisons; no automatic deletion. Existing runtime gains an advisory process-chain review, a fixed-direction auto-layout option, and a descriptive area-uniformity statistic (not an aesthetic score). Overlap geometry is shared. No independent ratings, print proof or held-out evaluation.
