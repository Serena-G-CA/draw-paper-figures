"""Aligned scheduling small multiples from explicit interval traces."""
import math
import re
from xml.sax.saxutils import quoteattr
from ._svg import document, finish, rect, text, path

# Model identity is carried by both fill and outline, not hue alone.
COLORS = {"small": ("#DCEAFF", "#4F8BE8"), "large": ("#ECEFF2", "#66717E")}


def _finite_number(value):
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except (OverflowError, ValueError):
        return False


def _valid_text(value, limit):
    return (isinstance(value, str) and 1 <= len(value) <= limit
            and not any(ord(c) < 32 or ord(c) == 127 or 0xD800 <= ord(c) <= 0xDFFF
                        or ord(c) in (0xFFFE, 0xFFFF) for c in value))


def _valid_metric_value(value):
    if _finite_number(value):
        return True
    if not isinstance(value, str) or not re.fullmatch(r"-?\d+(?:\.\d+)?", value):
        return False
    return math.isfinite(float(value))


def render(panels, horizon, lanes, *, tick_step=None, time_label="Time (supplied units)",
           legend_labels=None, corner_radius=0, show_guides=True):
    """Render matched schedules; optional event labels and panel metrics preserve source annotations."""
    if not _finite_number(horizon) or not 0 < horizon <= 100000:
        raise ValueError("invalid horizon")
    if not isinstance(lanes, list) or not 1 <= len(lanes) <= 8 or any(
            not _valid_text(s, 12) for s in lanes) or len(set(lanes)) != len(lanes):
        raise ValueError("1–8 unique short lane names required")
    if not isinstance(panels, list) or not 1 <= len(panels) <= 6:
        raise ValueError("1–6 panels required")
    if not _valid_text(time_label, 60):
        raise ValueError("time_label must contain 1–60 valid characters")
    if not _finite_number(corner_radius) or not 0 <= corner_radius <= 4:
        raise ValueError("corner_radius must be in [0,4]")
    if type(show_guides) is not bool:
        raise ValueError("show_guides must be boolean")
    if tick_step is None:
        tick_step = horizon / 4
    if not _finite_number(tick_step) or tick_step <= 0:
        raise ValueError("tick_step must be positive and finite")
    try:
        tick_count = horizon / tick_step
    except (OverflowError, ZeroDivisionError):
        raise ValueError("tick_step produces an invalid number of intervals") from None
    if not math.isfinite(tick_count) or tick_count < 1:
        raise ValueError("tick_step produces an invalid number of intervals")
    if abs(tick_count - round(tick_count)) > 1e-8 or tick_count > 40:
        raise ValueError("tick_step must divide the horizon into at most 40 intervals")
    if legend_labels is None:
        legend_labels = {"small": "small model", "large": "large model"}
    if (not isinstance(legend_labels, dict) or set(legend_labels) != set(COLORS)
            or any(not _valid_text(v, 20) for v in legend_labels.values())):
        raise ValueError("legend_labels must name small and large model batches")

    left, span, row = 65, 400, 13.2
    bar_height = 8.5
    stride = 23 + row * len(lanes)
    parts = document(48 + stride * len(panels))

    # Compact, shared legend; barrier key appears only when the source uses barriers.
    for i, (kind, (fill, stroke)) in enumerate(COLORS.items()):
        x = 140 + i * 105
        rect(parts, x, 8, 14, 8, fill, stroke, radius=corner_radius)
        text(parts, x + 19, 16, legend_labels[kind], anchor="start", size=7.5)
    has_barriers = any(panel.get("barriers", []) for panel in panels if isinstance(panel, dict))
    if has_barriers:
        path(parts, "M365 12 H383", arrow=False, dash=True, width=.8, color="#66717E")
        text(parts, 388, 16, "barrier", anchor="start", size=7.5)

    for j, panel in enumerate(panels):
        if not isinstance(panel, dict) or not {"name", "events"} <= set(panel) or set(panel) - {"name", "events", "barriers", "metric"}:
            raise ValueError("invalid panel fields")
        name, events = panel["name"], panel["events"]
        if not _valid_text(name, 50) or not isinstance(events, list) or len(events) > 300:
            raise ValueError("invalid panel")
        metric = panel.get("metric")
        if metric is not None:
            if not isinstance(metric, dict) or set(metric) != {"label", "value"}:
                raise ValueError("metric requires exactly label and value")
            if not _valid_text(metric["label"], 24) or not _valid_metric_value(metric["value"]):
                raise ValueError("metric requires a short label and finite numeric value")
            if len(name) > 32:
                raise ValueError("panel name too long when a right-aligned metric is present")

        top = 29 + j * stride
        # Pale guides are shared across all rows and panels.
        if show_guides:
            for tick in range(1, int(round(tick_count))):
                x = left + span * tick / tick_count
                path(parts, f"M{x} {top+7} V{top+7+len(lanes)*row}", arrow=False, width=.4, color="#D8DDE0")
        text(parts, 8, top, name, anchor="start", weight="bold", size=8)
        if metric is not None:
            metric_value = metric["value"] if isinstance(metric["value"], str) else f'{metric["value"]:g}'
            text(parts, left + span, top, f'{metric["label"]} = {metric_value}', anchor="end", size=7.5)

        ends = {lane: 0 for lane in lanes}
        by_lane = {lane: [] for lane in lanes}
        for event in events:
            if not isinstance(event, dict) or not {"lane", "start", "end", "kind"} <= set(event) or set(event) - {"lane", "start", "end", "kind", "label"}:
                raise ValueError("invalid event fields")
            lane, start, end, kind = (event[k] for k in ("lane", "start", "end", "kind"))
            if not isinstance(lane, str) or lane not in by_lane or not isinstance(kind, str) or kind not in COLORS or any(
                    not _finite_number(v) for v in (start, end)) or not 0 <= start < end <= horizon:
                raise ValueError("invalid interval")
            label = event.get("label")
            if label is not None and not _valid_text(label, 12):
                raise ValueError("event label must contain 1–12 valid characters")
            by_lane[lane].append((start, end, kind, label))

        for i, lane in enumerate(lanes):
            y = top + 7 + i * row
            text(parts, left - 5, y + 9.5, lane, anchor="end", size=7.5)
            for start, end, kind, label in sorted(by_lane[lane], key=lambda item: (item[0], item[1])):
                if start < ends[lane]:
                    raise ValueError("overlapping lane intervals")
                ends[lane] = end
                x, w = left + span * start / horizon, span * (end - start) / horizon
                if label is not None and len(label) * 3.8 + 3 > w:
                    raise ValueError("event label does not fit its interval at the declared scale")
                attrs = 'data-event="true"'
                if label is not None:
                    attrs += f" data-label={quoteattr(label)}"
                rect(parts, x, y, w, bar_height, *COLORS[kind], attrs=attrs, radius=corner_radius)
                if label is not None:
                    text(parts, x + w / 2, y + 6.2, label, size=6.5)

        barriers = panel.get("barriers", [])
        if not isinstance(barriers, list):
            raise ValueError("barriers must be a list")
        for barrier in barriers:
            if not _finite_number(barrier) or not 0 <= barrier <= horizon:
                raise ValueError("invalid barrier time")
            x = left + span * barrier / horizon
            path(parts, f"M{x} {top+5} V{top+7+len(lanes)*row}", arrow=False, dash=True, width=.8, color="#66717E")
            parts[-1] = parts[-1].replace("<path ", '<path data-barrier="true" ', 1)

        axis = top + 7 + len(lanes) * row
        path(parts, f"M{left} {axis} H{left+span}", arrow=False)
        for i in range(int(round(tick_count)) + 1):
            x = left + span * i / tick_count
            path(parts, f"M{x} {axis} v3", arrow=False)
            if j == len(panels) - 1:
                text(parts, x, axis + 10, format(i * tick_step, ".4g"), size=7)

    text(parts, left + span / 2, 30 + stride * len(panels), time_label, size=8)
    return finish(parts)


if __name__ == "__main__":
    from ._svg import run_cli
    run_cli(render, __doc__, spec=True)
