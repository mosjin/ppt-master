#!/usr/bin/env python3
"""
PPT Master - Objective Framing Telemetry

Measure factual panel, stroked-container, enclosed-text, shared-rule, and
edge-bleed photo counts per slide for the informational [CARRIERS] receipt.
Produces observations only (no warnings, errors, or subjective quotas).

Usage:
    Import from svg_quality.checker during carrier receipt recording.

Examples:
    from svg_quality.frame_density import analyze_page_framing, summarize_deck_framing

Dependencies:
    Standard library and local SVG XML support.
"""

from __future__ import annotations

import re
from xml.etree import ElementTree as ET

from .xml_support import local_name

_IGNORED_SUBTREE_TAGS = frozenset({
    "clippath",
    "defs",
    "marker",
    "mask",
    "metadata",
    "pattern",
    "style",
    "symbol",
})

_RECT_LIKE_PRESETS = frozenset({
    "rect",
    "roundRect",
    "snip1Rect",
    "snip2SameRect",
    "snip2DiagRect",
    "snipRoundRect",
    "round1Rect",
    "round2SameRect",
    "round2DiagRect",
    "plaque",
})


def _parse_float(raw: str | None) -> float | None:
    if raw is None:
        return None
    text = raw.strip()
    if text.endswith("px"):
        text = text[:-2].strip()
    try:
        return float(text)
    except ValueError:
        return None


def _inline_style(element: ET.Element) -> dict[str, str]:
    raw = element.get("style") or ""
    if not raw:
        return {}
    out: dict[str, str] = {}
    for chunk in raw.split(";"):
        if ":" not in chunk:
            continue
        key, val = chunk.split(":", 1)
        k = key.strip().lower()
        if k:
            out[k] = val.strip()
    return out


def _effective_attr(
    element: ET.Element,
    name: str,
    parent_by_id: dict[int, ET.Element],
    root: ET.Element,
) -> str | None:
    cur: ET.Element | None = element
    while cur is not None:
        styles = _inline_style(cur)
        if name in styles:
            return styles[name]
        val = cur.get(name)
        if val is not None:
            return val
        if cur is root:
            break
        cur = parent_by_id.get(id(cur))
    return None


def _is_hidden_or_non_visual(
    element: ET.Element,
    root: ET.Element,
    parent_by_id: dict[int, ET.Element],
) -> bool:
    cur: ET.Element | None = element
    while cur is not None and cur is not root:
        if local_name(cur).casefold() in _IGNORED_SUBTREE_TAGS:
            return True
        styles = _inline_style(cur)
        if (styles.get("display") or cur.get("display") or "").strip().lower() == "none":
            return True
        if (styles.get("visibility") or cur.get("visibility") or "").strip().lower() == "hidden":
            return True
        op = _parse_float(styles.get("opacity") or cur.get("opacity"))
        if op is not None and op <= 0:
            return True
        cur = parent_by_id.get(id(cur))
    return False


def _has_ancestor_attr(
    element: ET.Element,
    attr: str,
    root: ET.Element,
    parent_by_id: dict[int, ET.Element],
) -> bool:
    cur: ET.Element | None = element
    while cur is not None and cur is not root:
        if cur.get(attr) is not None:
            return True
        cur = parent_by_id.get(id(cur))
    return False


def _has_link_or_trigger_ancestor(
    element: ET.Element,
    root: ET.Element,
    parent_by_id: dict[int, ET.Element],
) -> bool:
    cur: ET.Element | None = element
    while cur is not None and cur is not root:
        if local_name(cur).casefold() == "a":
            return True
        if cur.get("href") or cur.get("{http://www.w3.org/1999/xlink}href"):
            if local_name(cur).casefold() != "image":
                return True
        if cur.get("data-pptx-trigger") is not None:
            return True
        cur = parent_by_id.get(id(cur))
    return False


def _is_visible_paint(raw: str | None) -> bool:
    if raw is None:
        return False
    val = raw.strip().lower()
    return bool(val) and val not in {"none", "transparent"}


def _has_visible_stroke(
    element: ET.Element,
    root: ET.Element,
    parent_by_id: dict[int, ET.Element],
) -> bool:
    stroke = _effective_attr(element, "stroke", parent_by_id, root)
    if not _is_visible_paint(stroke):
        return False
    sw = _parse_float(_effective_attr(element, "stroke-width", parent_by_id, root))
    if sw is not None and sw <= 0:
        return False
    so = _parse_float(_effective_attr(element, "stroke-opacity", parent_by_id, root))
    if so is not None and so <= 0:
        return False
    return True


def _has_visible_fill(
    element: ET.Element,
    root: ET.Element,
    parent_by_id: dict[int, ET.Element],
) -> bool:
    fill = _effective_attr(element, "fill", parent_by_id, root)
    if fill is None:
        # SVG default fill is black unless inherited fill="none".
        return True
    if not _is_visible_paint(fill):
        return False
    fo = _parse_float(_effective_attr(element, "fill-opacity", parent_by_id, root))
    if fo is not None and fo <= 0:
        return False
    return True


def _parse_bounds_attr(raw: str | None) -> tuple[float, float, float, float] | None:
    if not raw:
        return None
    parts = re.split(r"[\s,]+", raw.strip())
    if len(parts) != 4:
        return None
    vals = [_parse_float(p) for p in parts]
    if any(v is None for v in vals):
        return None
    x, y, w, h = vals  # type: ignore[misc]
    if w <= 0 or h <= 0:
        return None
    return x, y, w, h


def _connector_target_ids(root: ET.Element) -> set[str]:
    targets: set[str] = set()
    for elem in root.iter():
        for attr in ("data-pptx-start-target", "data-pptx-end-target"):
            raw = (elem.get(attr) or "").strip()
            if raw:
                targets.add(raw.split(":", 1)[0].strip())
    return targets


def _point_in_box(px: float, py: float, box: tuple[float, float, float, float]) -> bool:
    x, y, w, h = box
    return x <= px <= x + w and y <= py <= y + h


def _strictly_inside(
    inner: tuple[float, float, float, float],
    outer: tuple[float, float, float, float],
) -> bool:
    ix, iy, iw, ih = inner
    ox, oy, ow, oh = outer
    if iw * ih >= ow * oh:
        return False
    return ox - 1.0 <= ix and oy - 1.0 <= iy and ix + iw <= ox + ow + 1.0 and iy + ih <= oy + oh + 1.0


def _repeated_size_clusters(boxes: list[tuple[float, float, float, float]]) -> int:
    """Count distinct size clusters with >= 3 similarly sized panels (12% tolerance)."""
    if len(boxes) < 3:
        return 0
    used = [False] * len(boxes)
    clusters = 0
    for i, (_, _, wi, hi) in enumerate(boxes):
        if used[i]:
            continue
        members = [i]
        for j in range(i + 1, len(boxes)):
            if used[j]:
                continue
            _, _, wj, hj = boxes[j]
            if (
                abs(wi - wj) <= 0.12 * max(wi, wj)
                and abs(hi - hj) <= 0.12 * max(hi, hj)
            ):
                members.append(j)
        if len(members) >= 3:
            clusters += 1
            for m in members:
                used[m] = True
    return clusters


def analyze_page_framing(
    root: ET.Element,
    parent_by_id: dict[int, ET.Element],
    canvas: tuple[float, float, float, float],
) -> dict:
    """Return objective per-page framing telemetry (informational, never blocking)."""
    vx, vy, vw, vh = canvas
    if vw <= 0 or vh <= 0:
        vx, vy, vw, vh = 0.0, 0.0, 1280.0, 720.0
    canvas_area = vw * vh
    min_dim = min(vw, vh)
    target_ids = _connector_target_ids(root)

    # 1. Collect ordinary prose text anchors outside native replacement subtrees.
    text_anchors: list[tuple[float, float]] = []
    for elem in root.iter():
        if elem is root or _is_hidden_or_non_visual(elem, root, parent_by_id):
            continue
        if local_name(elem) != "text":
            continue
        if _has_ancestor_attr(elem, "data-pptx-replace-with", root, parent_by_id):
            continue
        content = "".join(elem.itertext()).strip()
        if not content:
            continue
        tx = _parse_float(elem.get("x"))
        ty = _parse_float(elem.get("y"))
        if tx is None or ty is None:
            continue
        text_anchors.append((tx, ty))

    # 2. Collect visible mid-size rectangular panels outside native objects.
    content_boxes: list[tuple[float, float, float, float]] = []
    stroked_boxes: list[tuple[float, float, float, float]] = []
    functional_frames = 0
    seen_preset_rects: set[int] = set()

    for elem in root.iter():
        if elem is root or _is_hidden_or_non_visual(elem, root, parent_by_id):
            continue
        if _has_ancestor_attr(elem, "data-pptx-replace-with", root, parent_by_id):
            continue

        tag = local_name(elem)
        box: tuple[float, float, float, float] | None = None
        is_stroked = False
        is_filled = False
        elem_id = (elem.get("id") or "").strip()

        prst = (elem.get("data-pptx-prst") or "").strip()
        if prst in _RECT_LIKE_PRESETS:
            box = _parse_bounds_attr(elem.get("data-pptx-bounds"))
            if box is not None:
                # Inspect the preset's own geometry children for stroke/fill.
                for child in elem.iter():
                    ctag = local_name(child)
                    if ctag in {"path", "rect", "polygon"}:
                        if _has_visible_stroke(child, root, parent_by_id):
                            is_stroked = True
                        if _has_visible_fill(child, root, parent_by_id):
                            is_filled = True
                        if ctag == "rect":
                            seen_preset_rects.add(id(child))
        elif tag == "rect" and id(elem) not in seen_preset_rects:
            if _has_ancestor_attr(elem, "data-pptx-prst", root, parent_by_id):
                continue
            rx = _parse_float(elem.get("x")) or 0.0
            ry = _parse_float(elem.get("y")) or 0.0
            rw = _parse_float(elem.get("width")) or 0.0
            rh = _parse_float(elem.get("height")) or 0.0
            if rw > 0 and rh > 0:
                box = (rx, ry, rw, rh)
                is_stroked = _has_visible_stroke(elem, root, parent_by_id)
                is_filled = _has_visible_fill(elem, root, parent_by_id)
        else:
            continue

        if box is None or not (is_stroked or is_filled):
            continue
        bx, by, bw, bh = box
        area_share = (bw * bh) / canvas_area
        if bw >= 0.90 * vw and bh >= 0.90 * vh:
            continue
        if bw < 0.08 * vw or bh < 0.06 * vh or area_share < 0.01 or area_share > 0.45:
            continue

        is_functional = (
            (elem_id and elem_id in target_ids)
            or _has_link_or_trigger_ancestor(elem, root, parent_by_id)
        )
        if is_functional:
            functional_frames += 1
            continue

        encloses_text = any(_point_in_box(tx, ty, box) for tx, ty in text_anchors)
        if encloses_text:
            content_boxes.append(box)
            if is_stroked:
                stroked_boxes.append(box)
        elif is_stroked:
            # Stroked mid-size empty/diagram frame outside native objects.
            stroked_boxes.append(box)

    # 3. Enclosed ordinary text count (against prose-enclosing or stroked containers).
    enclosing_boxes = list(content_boxes)
    for sb in stroked_boxes:
        if sb not in enclosing_boxes:
            enclosing_boxes.append(sb)
    enclosed_text = sum(
        1 for tx, ty in text_anchors
        if any(_point_in_box(tx, ty, b) for b in enclosing_boxes)
    )
    enclosed_pct = round(100.0 * enclosed_text / len(text_anchors), 1) if text_anchors else 0.0

    # 4. Nested content panels and repeated panel clusters.
    nested_panels = sum(
        1 for i, inner in enumerate(content_boxes)
        if any(i != j and _strictly_inside(inner, outer) for j, outer in enumerate(content_boxes))
    )
    repeated_groups = _repeated_size_clusters(content_boxes)

    # 5. Open shared hairline rules (horizontal or vertical lines outside native objects & cards).
    shared_rules = 0
    for elem in root.iter():
        if elem is root or _is_hidden_or_non_visual(elem, root, parent_by_id):
            continue
        if local_name(elem) != "line":
            continue
        if _has_ancestor_attr(elem, "data-pptx-replace-with", root, parent_by_id):
            continue
        x1 = _parse_float(elem.get("x1"))
        y1 = _parse_float(elem.get("y1"))
        x2 = _parse_float(elem.get("x2"))
        y2 = _parse_float(elem.get("y2"))
        if None in (x1, y1, x2, y2):
            continue
        dx = abs(x2 - x1)  # type: ignore[operator]
        dy = abs(y2 - y1)  # type: ignore[operator]
        is_axis_aligned = (dx <= 1.0 and dy >= 0.08 * min_dim) or (dy <= 1.0 and dx >= 0.08 * min_dim)
        if not is_axis_aligned:
            continue
        mx = (x1 + x2) / 2.0  # type: ignore[operator]
        my = (y1 + y2) / 2.0  # type: ignore[operator]
        if any(_point_in_box(mx, my, b) for b in content_boxes):
            continue
        shared_rules += 1

    # 6. Edge-bleed photos (touching at least one canvas edge within 2 px).
    edge_bleed_photos = 0
    for elem in root.iter():
        if elem is root or _is_hidden_or_non_visual(elem, root, parent_by_id):
            continue
        if local_name(elem) != "image":
            continue
        ix = _parse_float(elem.get("x")) or 0.0
        iy = _parse_float(elem.get("y")) or 0.0
        iw = _parse_float(elem.get("width")) or 0.0
        ih = _parse_float(elem.get("height")) or 0.0
        if iw <= 0 or ih <= 0:
            continue
        touches_edge = (
            ix <= vx + 2.0
            or iy <= vy + 2.0
            or ix + iw >= vx + vw - 2.0
            or iy + ih >= vy + vh - 2.0
        )
        if touches_edge:
            edge_bleed_photos += 1

    return {
        "content_panels": len(content_boxes),
        "stroked_panels": len(stroked_boxes),
        "repeated_panel_groups": repeated_groups,
        "nested_panels": nested_panels,
        "ordinary_text_count": len(text_anchors),
        "enclosed_text_count": enclosed_text,
        "enclosed_text_pct": enclosed_pct,
        "shared_rules": shared_rules,
        "edge_bleed_photos": edge_bleed_photos,
        "functional_frames": functional_frames,
    }


def summarize_deck_framing(page_entries: list[tuple[str, dict]]) -> dict:
    """Aggregate per-page framing observations across a partial or full deck."""
    pages = len(page_entries)
    if pages == 0:
        return {
            "pages": 0,
            "content_panels": 0,
            "content_per_slide": 0.0,
            "stroked_panels": 0,
            "stroked_per_slide": 0.0,
            "repeated_panel_pages": [],
            "nested_panels": 0,
            "enclosed_text_pct": 0.0,
            "shared_rules": 0,
            "edge_bleed_photos": 0,
            "functional_frames": 0,
        }
    content_panels = sum(int(entry.get("content_panels", 0)) for _, entry in page_entries)
    stroked_panels = sum(int(entry.get("stroked_panels", 0)) for _, entry in page_entries)
    nested_panels = sum(int(entry.get("nested_panels", 0)) for _, entry in page_entries)
    ordinary_text = sum(int(entry.get("ordinary_text_count", 0)) for _, entry in page_entries)
    enclosed_text = sum(int(entry.get("enclosed_text_count", 0)) for _, entry in page_entries)
    shared_rules = sum(int(entry.get("shared_rules", 0)) for _, entry in page_entries)
    edge_bleed_photos = sum(int(entry.get("edge_bleed_photos", 0)) for _, entry in page_entries)
    functional_frames = sum(int(entry.get("functional_frames", 0)) for _, entry in page_entries)
    repeated_pages = [
        name for name, entry in page_entries if int(entry.get("repeated_panel_groups", 0)) > 0
    ]
    return {
        "pages": pages,
        "content_panels": content_panels,
        "content_per_slide": round(content_panels / pages, 2),
        "stroked_panels": stroked_panels,
        "stroked_per_slide": round(stroked_panels / pages, 2),
        "repeated_panel_pages": repeated_pages,
        "nested_panels": nested_panels,
        "enclosed_text_pct": round(100.0 * enclosed_text / ordinary_text, 1) if ordinary_text else 0.0,
        "shared_rules": shared_rules,
        "edge_bleed_photos": edge_bleed_photos,
        "functional_frames": functional_frames,
    }
