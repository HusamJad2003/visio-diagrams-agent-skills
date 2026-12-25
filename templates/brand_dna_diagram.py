"""Brand DNA Diagram Token Generator (v2.1.0 Production).

Extracts dominant brand colors and geometry hints from a logo PNG/JPG/WEBP
(or accepts an explicit --primary-hex) and outputs WCAG-verified diagram styling:
1. Mermaid %%{init: {'theme':'base', 'themeVariables': {...}}}%% block
2. draw.io style token dictionary (fill, stroke, fontColor, rounded, arcSize)
3. Visio Data Graphics Color by value HEX + 40% transparency JSON

Works with Pillow + NumPy when installed, with pure-Pillow / pure-hex fallback.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys
from pathlib import Path

try:
    from PIL import Image
    _HAS_PIL = True
except ImportError:  # pragma: no cover
    _HAS_PIL = False

try:
    import numpy as np
    _HAS_NP = True
except ImportError:  # pragma: no cover
    _HAS_NP = False


GEOMETRY_MAP = {
    "sharp": {"rounded": 0, "arcSize": 0, "corner_radius_pt": 0, "stroke_pt": 1.5},
    "balanced": {"rounded": 1, "arcSize": 8, "corner_radius_pt": 4, "stroke_pt": 1.25},
    "rounded": {"rounded": 1, "arcSize": 20, "corner_radius_pt": 10, "stroke_pt": 1.0},
}


def normalize_hex(color: str) -> str:
    raw = color.strip().lstrip("#")
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", raw):
        raise ValueError(f"Invalid HEX color: {color!r} (expected #RRGGBB)")
    return f"#{raw.upper()}"


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = normalize_hex(hex_color).lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    r, g, b = (max(0, min(255, int(round(c)))) for c in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def _lin(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast_ratio(hex_a: str, hex_b: str) -> float:
    la = relative_luminance(hex_to_rgb(hex_a))
    lb = relative_luminance(hex_to_rgb(hex_b))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def mix_with_white(hex_color: str, tint_ratio: float) -> str:
    """Blend hex_color with white (tint_ratio=0.10 => 10% brand color + 90% white)."""
    r, g, b = hex_to_rgb(hex_color)
    t = max(0.0, min(1.0, tint_ratio))
    return rgb_to_hex((
        255 * (1 - t) + r * t,
        255 * (1 - t) + g * t,
        255 * (1 - t) + b * t,
    ))


def best_ink_for(bg_hex: str, dark_ink: str = "#0F172A", light_ink: str = "#FFFFFF") -> tuple[str, float]:
    c_dark = contrast_ratio(bg_hex, dark_ink)
    c_light = contrast_ratio(bg_hex, light_ink)
    return (dark_ink, c_dark) if c_dark >= c_light else (light_ink, c_light)


def darken_until_contrast(hex_color: str, bg_hex: str, target_ratio: float = 4.5) -> str:
    r, g, b = hex_to_rgb(hex_color)
    h, l, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
    candidate = normalize_hex(hex_color)
    step = 0
    while contrast_ratio(candidate, bg_hex) < target_ratio and step < 30:
        l = max(0.05, l - 0.03)
        rr, gg, bb = colorsys.hls_to_rgb(h, l, s)
        candidate = rgb_to_hex((rr * 255, gg * 255, bb * 255))
        step += 1
    return candidate


def shift_hue_accent(hex_color: str, deg: float) -> str:
    r, g, b = hex_to_rgb(hex_color)
    h, l, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
    nh = (h + deg / 360.0) % 1.0
    ns = max(0.35, min(0.78, s))
    nl = max(0.30, min(0.50, l))
    rr, gg, bb = colorsys.hls_to_rgb(nh, nl, ns)
    return rgb_to_hex((rr * 255, gg * 255, bb * 255))


def _quantize_color(rgb: tuple[int, int, int], step: int = 24) -> tuple[int, int, int]:
    return tuple((c // step) * step + step // 2 for c in rgb)  # type: ignore[return-value]


def _color_distance(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5


def extract_logo_dna(logo_path: Path) -> dict:
    """Extract dominant chromatic brand colors + corner-roundness geometry heuristic."""
    if not _HAS_PIL:
        raise RuntimeError("Pillow is required for --logo extraction; pass --primary-hex instead.")
    img = Image.open(logo_path).convert("RGBA")
    orig_w, orig_h = img.size
    thumb = img.copy()
    thumb.thumbnail((160, 160))
    tw, th = thumb.size

    if _HAS_NP:
        arr = np.asarray(thumb)
        rgba = arr.reshape(-1, 4)
        opaque = rgba[rgba[:, 3] >= 128][:, :3]
    else:
        raw_pixels = list(thumb.getdata())
        opaque = [(p[0], p[1], p[2]) for p in raw_pixels if p[3] >= 128]

    total_opaque = len(opaque)
    if total_opaque == 0:
        raise ValueError(f"Logo image {logo_path} has no opaque pixels.")

    # Separate chromatic brand pixels from near-white / near-black neutrals
    buckets: dict[tuple[int, int, int], int] = {}
    neutral_buckets: dict[tuple[int, int, int], int] = {}
    for px in opaque:
        r, g, b = int(px[0]), int(px[1]), int(px[2])
        _, l, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
        q = _quantize_color((r, g, b))
        if s >= 0.18 and 0.08 <= l <= 0.88:
            buckets[q] = buckets.get(q, 0) + 1
        elif l <= 0.85:
            neutral_buckets[q] = neutral_buckets.get(q, 0) + 1

    ranked = sorted((buckets if buckets else neutral_buckets).items(), key=lambda kv: kv[1], reverse=True)
    chosen: list[tuple[int, int, int]] = []
    for rgb, _count in ranked:
        if all(_color_distance(rgb, c) >= 55 for c in chosen):
            chosen.append(rgb)
        if len(chosen) >= 3:
            break

    primary = rgb_to_hex(chosen[0]) if chosen else "#185C37"
    secondary = rgb_to_hex(chosen[1]) if len(chosen) >= 2 else shift_hue_accent(primary, 32)
    accent = rgb_to_hex(chosen[2]) if len(chosen) >= 3 else shift_hue_accent(primary, -150)

    # Heuristic corner/roundness geometry check using alpha/non-white bounding box
    mask_pts = []
    px_map = thumb.load()
    for y in range(th):
        for x in range(tw):
            r, g, b, a = px_map[x, y]
            if a >= 128 and not (r > 245 and g > 245 and b > 245):
                mask_pts.append((x, y))
    if mask_pts:
        xs = [p[0] for p in mask_pts]
        ys = [p[1] for p in mask_pts]
        bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
        bw = max(1, bx1 - bx0 + 1)
        bh = max(1, by1 - by0 + 1)
        # Fraction of bounding-box corner area actually filled
        cw, ch = max(1, int(bw * 0.15)), max(1, int(bh * 0.15))
        corner_total = cw * ch * 4
        pt_set = set(mask_pts)
        filled_corners = 0
        for cx, cy in ((bx0, by0), (bx1 - cw + 1, by0), (bx0, by1 - ch + 1), (bx1 - cw + 1, by1 - ch + 1)):
            for yy in range(cy, cy + ch):
                for xx in range(cx, cx + cw):
                    if (xx, yy) in pt_set:
                        filled_corners += 1
        corner_fill = filled_corners / corner_total if corner_total else 0.5
        if corner_fill >= 0.72:
            geometry = "sharp"
        elif corner_fill >= 0.35:
            geometry = "balanced"
        else:
            geometry = "rounded"
    else:
        geometry = "balanced"

    return {
        "primary_hex": primary,
        "secondary_hex": secondary,
        "accent_hex": accent,
        "detected_geometry": geometry,
        "logo_metrics": {
            "width": orig_w,
            "height": orig_h,
            "aspect_ratio": round(orig_w / orig_h, 2) if orig_h else 1.0,
            "has_transparency": bool(any(img.getpixel((x, y))[3] < 255 for x in range(0, orig_w, max(1, orig_w // 20)) for y in range(0, orig_h, max(1, orig_h // 20)))),
            "vision_inspection_required": True,
        },
    }


def build_diagram_tokens(
    brand_name: str,
    primary_hex: str,
    secondary_hex: str,
    accent_hex: str,
    geometry: str,
    logo_metrics: dict | None = None,
) -> dict:
    primary = normalize_hex(primary_hex)
    secondary = normalize_hex(secondary_hex)
    accent = normalize_hex(accent_hex)
    geo = GEOMETRY_MAP[geometry]

    canvas = "#FFFFFF"
    primary_stroke = darken_until_contrast(primary, canvas, 4.5)
    primary_fill = mix_with_white(primary, 0.12)
    secondary_fill = mix_with_white(secondary, 0.12)
    accent_fill = mix_with_white(accent, 0.14)
    lane_fill = mix_with_white(primary, 0.05)
    border_muted = mix_with_white(primary, 0.38)

    primary_text, primary_cr = best_ink_for(primary_fill)
    solid_text, solid_cr = best_ink_for(primary_stroke)
    sec_text, sec_cr = best_ink_for(secondary_fill)
    acc_text, acc_cr = best_ink_for(accent_fill)
    line_cr = contrast_ratio(primary_stroke, canvas)

    mermaid_vars = {
        "primaryColor": primary_fill,
        "primaryTextColor": primary_text,
        "primaryBorderColor": primary_stroke,
        "secondaryColor": secondary_fill,
        "secondaryTextColor": sec_text,
        "secondaryBorderColor": darken_until_contrast(secondary, canvas, 3.0),
        "tertiaryColor": accent_fill,
        "tertiaryTextColor": acc_text,
        "tertiaryBorderColor": darken_until_contrast(accent, canvas, 3.0),
        "lineColor": primary_stroke,
        "textColor": primary_text,
        "clusterBkg": lane_fill,
        "clusterBorder": border_muted,
        "fontFamily": "Segoe UI, Cairo, Tajawal, sans-serif",
    }
    mermaid_init = f"%%{{init: {json.dumps({'theme': 'base', 'themeVariables': mermaid_vars})}}}%%"

    drawio_tokens = {
        "process_node": (
            f"rounded={geo['rounded']};arcSize={geo['arcSize']};whiteSpace=wrap;html=1;"
            f"fillColor={primary_fill};strokeColor={primary_stroke};strokeWidth={geo['stroke_pt']};"
            f"fontColor={primary_text};fontFamily=Segoe UI;"
        ),
        "decision_node": (
            f"rhombus;whiteSpace=wrap;html=1;"
            f"fillColor={accent_fill};strokeColor={darken_until_contrast(accent, canvas, 3.0)};"
            f"strokeWidth={geo['stroke_pt']};fontColor={acc_text};fontFamily=Segoe UI;"
        ),
        "header_or_start": (
            f"rounded={geo['rounded']};arcSize={geo['arcSize']};whiteSpace=wrap;html=1;"
            f"fillColor={primary_stroke};strokeColor={primary_stroke};"
            f"fontColor={solid_text};fontStyle=1;fontFamily=Segoe UI;"
        ),
        "swimlane": (
            f"swimlane;whiteSpace=wrap;html=1;startSize=28;"
            f"fillColor={lane_fill};strokeColor={border_muted};fontColor={primary_text};"
        ),
        "connector": f"edgeStyle=orthogonalEdgeStyle;rounded={geo['rounded']};strokeColor={primary_stroke};strokeWidth=1.25;",
        "rtl_suffix": "align=right;direction=rtl;",
        "raw_tokens": {
            "fillColor": primary_fill,
            "strokeColor": primary_stroke,
            "fontColor": primary_text,
            "rounded": geo["rounded"],
            "arcSize": geo["arcSize"],
            "strokeWidth": geo["stroke_pt"],
        },
    }

    visio_data_graphics = {
        "feature": "Data > Advanced Data Graphics > Create Data Graphic... > Color by value",
        "transparency_pct": 40,
        "hex_rules": [
            {"value": "Approved / Complete", "hex": "#50C878", "transparency_pct": 40},
            {"value": "In Progress / Active", "hex": primary_stroke, "transparency_pct": 40},
            {"value": "Review / Pending", "hex": secondary, "transparency_pct": 40},
            {"value": "Blocked / Risk", "hex": "#F07F00", "transparency_pct": 40},
            {"value": "Brand Accent", "hex": accent, "transparency_pct": 40},
        ],
    }

    return {
        "brand_name": brand_name,
        "geometry": geometry,
        "geometry_spec": geo,
        "palette": {
            "primary_hex": primary,
            "primary_accessible_hex": primary_stroke,
            "secondary_hex": secondary,
            "accent_hex": accent,
            "canvas_hex": canvas,
            "lane_tint_hex": lane_fill,
            "node_fill_hex": primary_fill,
        },
        "wcag_checks": {
            "node_text_on_fill": round(primary_cr, 2),
            "solid_text_on_primary": round(solid_cr, 2),
            "secondary_text_on_fill": round(sec_cr, 2),
            "accent_text_on_fill": round(acc_cr, 2),
            "stroke_on_canvas": round(line_cr, 2),
            "aa_body_pass": all(r >= 4.5 for r in (primary_cr, solid_cr, sec_cr, acc_cr, line_cr)),
        },
        "logo_metrics": logo_metrics,
        "mermaid_init": mermaid_init,
        "drawio_styles": drawio_tokens,
        "visio_data_graphics": visio_data_graphics,
    }


def format_markdown(tokens: dict) -> str:
    lines = [
        f"# Brand DNA Diagram Tokens — {tokens['brand_name']}",
        "",
        f"- **Geometry:** `{tokens['geometry']}` (`rounded={tokens['geometry_spec']['rounded']}`, `arcSize={tokens['geometry_spec']['arcSize']}`)",
        f"- **Primary / Accessible Stroke:** `{tokens['palette']['primary_hex']}` -> `{tokens['palette']['primary_accessible_hex']}`",
        f"- **Secondary / Accent:** `{tokens['palette']['secondary_hex']}` / `{tokens['palette']['accent_hex']}`",
        f"- **WCAG AA Check (`>= 4.5:1`):** `{'PASS' if tokens['wcag_checks']['aa_body_pass'] else 'CHECK'}` "
        f"(node={tokens['wcag_checks']['node_text_on_fill']}:1, solid={tokens['wcag_checks']['solid_text_on_primary']}:1, stroke={tokens['wcag_checks']['stroke_on_canvas']}:1)",
        "",
        "## 1. Mermaid Init Directive",
        "```mermaid",
        tokens["mermaid_init"],
        "flowchart LR",
        "    A[\"Start\"] --> B{\"Approved?\"}",
        "    B -->|\"Yes\"| C[\"Execute\"]",
        "    B -->|\"No\"| D[\"Revise\"]",
        "```",
        "",
        "## 2. draw.io Style Tokens",
        "```json",
        json.dumps(tokens["drawio_styles"], indent=2),
        "```",
        "",
        "## 3. Visio Data Graphics (Color by value, 40% transparency)",
        "```json",
        json.dumps(tokens["visio_data_graphics"], indent=2),
        "```",
    ]
    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate WCAG-verified Mermaid, draw.io, and Visio Brand DNA tokens.")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--logo", type=Path, help="Path to logo PNG/JPG/WEBP image")
    src.add_argument("--primary-hex", type=str, help="Explicit primary brand HEX color (e.g. #185C37)")
    p.add_argument("--secondary-hex", type=str, default=None, help="Optional secondary HEX color")
    p.add_argument("--accent-hex", type=str, default=None, help="Optional accent HEX color")
    p.add_argument("--geometry", choices=["sharp", "balanced", "rounded", "auto"], default="auto")
    p.add_argument("--name", type=str, default="Brand", help="Brand label for output header")
    p.add_argument("--out", type=Path, default=None, help="Optional output file (.json or .md)")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.logo is not None:
        if not args.logo.exists():
            print(f"Error: logo file not found: {args.logo}", file=sys.stderr)
            return 1
        dna = extract_logo_dna(args.logo)
        primary = dna["primary_hex"]
        secondary = args.secondary_hex or dna["secondary_hex"]
        accent = args.accent_hex or dna["accent_hex"]
        geometry = dna["detected_geometry"] if args.geometry == "auto" else args.geometry
        metrics = dna["logo_metrics"]
    else:
        primary = normalize_hex(args.primary_hex)
        secondary = normalize_hex(args.secondary_hex) if args.secondary_hex else shift_hue_accent(primary, 32)
        accent = normalize_hex(args.accent_hex) if args.accent_hex else shift_hue_accent(primary, -150)
        geometry = "balanced" if args.geometry == "auto" else args.geometry
        metrics = None

    tokens = build_diagram_tokens(args.name, primary, secondary, accent, geometry, metrics)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        if args.out.suffix.lower() == ".json":
            args.out.write_text(json.dumps(tokens, indent=2), encoding="utf-8")
        else:
            args.out.write_text(format_markdown(tokens), encoding="utf-8")
        print(f"Wrote Brand DNA diagram tokens to {args.out}")

    print(format_markdown(tokens))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
