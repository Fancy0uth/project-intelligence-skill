#!/usr/bin/env python3
"""Deterministic renderer for standalone, editable, print-ready HTML posters.

Supports all 12 poster patterns (S01-S12) mapped onto 4 structurally distinct
layout archetypes:
  - academic_grid    (S01, S02, S03, S04)
  - engineering_arch (S05, S06)
  - commercial_pitch (S09, S10, S12)
  - hackathon_demo   (S07, S08, S11)

Optionally renders a PNG preview via Playwright if --preview-png is requested
and Playwright Chromium is available locally.
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

PATTERN_META = {
    "S01": ("Classic Academic Research", "academic_grid", "classic", ("#1d4ed8", "#eff6ff", "#1e3a8a")),
    "S02": ("Core Conclusion / Finding-First", "academic_grid", "conclusion_hero", ("#0f766e", "#f0fdfa", "#134e4a")),
    "S03": ("Algorithm & Method Deep-Dive", "academic_grid", "method_center", ("#4338ca", "#eef2ff", "#312e81")),
    "S04": ("Experimental Evaluation & Benchmark", "academic_grid", "eval_focus", ("#1d4ed8", "#eff6ff", "#172554")),
    "S05": ("System Architecture & Topology", "engineering_arch", "topology", ("#0284c7", "#f0f9ff", "#0c4a6e")),
    "S06": ("Engineering Technical Case Study", "engineering_arch", "case_split", ("#0369a1", "#f0f9ff", "#0f172a")),
    "S07": ("Product Visual-First Showcase", "hackathon_demo", "visual_hero", ("#7c3aed", "#f5f3ff", "#4c1d95")),
    "S08": ("User Journey & Workflow Story", "hackathon_demo", "user_journey", ("#0d9488", "#f0fdfa", "#115e59")),
    "S09": ("Startup Pitch Poster", "commercial_pitch", "pitch", ("#b45309", "#fffbeb", "#78350f")),
    "S10": ("Investor One-Pager", "commercial_pitch", "one_pager", ("#0f766e", "#f0fdfa", "#0f172a")),
    "S11": ("Hackathon & Competition Showcase", "hackathon_demo", "competition", ("#ea580c", "#fff7ed", "#7c2d12")),
    "S12": ("Enterprise Business Briefing", "commercial_pitch", "enterprise_brief", ("#1e40af", "#eff6ff", "#0f172a")),
}


def esc(text: str) -> str:
    return html.escape(str(text or ""), quote=True)


def render_evidence_tags(ids: list[str] | None) -> str:
    if not ids:
        return ""
    return "".join(f'<span class="evidence-tag">{esc(eid)}</span>' for eid in ids)


def render_bullets(items: list[dict | str]) -> str:
    if not items:
        return ""
    lis = []
    for item in items:
        if isinstance(item, dict):
            txt = esc(item.get("text", ""))
            ev = render_evidence_tags(item.get("evidence_ids"))
            lis.append(f"<li data-editable>{txt}{ev}</li>")
        else:
            lis.append(f"<li data-editable>{esc(item)}</li>")
    return "<ul>" + "".join(lis) + "</ul>"


def render_card(card: dict, extra_cls: str = "") -> str:
    kicker = f'<div class="card-kicker">{esc(card["kicker"])}</div>' if card.get("kicker") else ""
    title = f'<h2 data-editable>{esc(card.get("title", ""))}</h2>'
    body = f'<p data-editable>{esc(card["body"])}</p>' if card.get("body") else ""
    bullets = render_bullets(card.get("bullets", []))
    note = ""
    if card.get("status_badge"):
        st = card["status_badge"]
        cls = "status-verified" if st.get("kind") == "verified" else (
            "status-pending" if st.get("kind") == "pending" else "status-neutral"
        )
        note = f'<div style="margin-top:8px;"><span class="status-pill {cls}">{esc(st.get("label", ""))}</span></div>'
    return f'<section class="card {extra_cls}">{kicker}{title}{body}{bullets}{note}</section>'


def render_table(tbl: dict) -> str:
    headers = tbl.get("headers", [])
    rows = tbl.get("rows", [])
    if not headers or not rows:
        return ""
    th = "".join(f"<th>{esc(h)}</th>" for h in headers)
    body_rows = []
    for r in rows:
        tds = "".join(f"<td data-editable>{esc(cell)}</td>" for cell in r)
        body_rows.append(f"<tr>{tds}</tr>")
    caption = f'<p style="font-size:12px;color:#64748b;margin-top:6px;" data-editable>{esc(tbl["caption"])}</p>' if tbl.get("caption") else ""
    return f'<table class="data-table"><thead><tr>{th}</tr></thead><tbody>{"".join(body_rows)}</tbody></table>{caption}'


def render_verified_bars(bars: list[dict], unit: str) -> str:
    """Render horizontal comparison bars ONLY for verified numeric metrics."""
    verified = [b for b in bars if b.get("verified") is True and isinstance(b.get("value"), (int, float))]
    if not verified:
        return '<div style="margin-top:10px;"><span class="status-pill status-pending">Pending Quantitative Verification — No synthetic chart drawn</span></div>'
    max_val = max(float(b["value"]) for b in verified) or 1.0
    rows = []
    for b in verified:
        val = float(b["value"])
        pct = max(4.0, min(100.0, (val / max_val) * 100.0))
        rows.append(
            f'<div class="bar-row">'
            f'<div data-editable><strong>{esc(b["label"])}</strong></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct:.1f}%"></div></div>'
            f'<div style="text-align:right;font-family:var(--font-mono);font-weight:700;">{val:g} {esc(unit)}</div>'
            f"</div>"
        )
    return '<div class="bar-chart">' + "".join(rows) + "</div>"


def render_topology_svg(nodes: list[dict], edges: list[dict], accent: str) -> str:
    """Deterministically lay out real verified components into a clean SVG architecture diagram."""
    if not nodes:
        return '<p style="color:#64748b;">No topology nodes provided.</p>'
    cols = min(3, max(1, len(nodes)))
    box_w, box_h = 220, 86
    gap_x, gap_y = 128, 72
    pad_x, pad_y = 24, 24

    positions: dict[str, tuple[int, int]] = {}
    for idx, n in enumerate(nodes):
        r = idx // cols
        c = idx % cols
        x = pad_x + c * (box_w + gap_x)
        y = pad_y + r * (box_h + gap_y)
        positions[n["id"]] = (x, y)

    rows_count = (len(nodes) + cols - 1) // cols
    svg_w = pad_x * 2 + cols * box_w + (cols - 1) * gap_x
    svg_h = pad_y * 2 + rows_count * box_h + (rows_count - 1) * gap_y

    edge_svg = []
    for e in edges:
        src = positions.get(e.get("from", ""))
        dst = positions.get(e.get("to", ""))
        if not src or not dst:
            continue
        x1, y1 = src[0] + box_w / 2, src[1] + box_h / 2
        x2, y2 = dst[0] + box_w / 2, dst[1] + box_h / 2
        # Anchor near box borders for cleaner arrows
        if abs(x2 - x1) >= abs(y2 - y1):
            sx = src[0] + (box_w if x2 > x1 else 0)
            sy = src[1] + box_h / 2
            tx = dst[0] + (0 if x2 > x1 else box_w)
            ty = dst[1] + box_h / 2
        else:
            sx = src[0] + box_w / 2
            sy = src[1] + (box_h if y2 > y1 else 0)
            tx = dst[0] + box_w / 2
            ty = dst[1] + (0 if y2 > y1 else box_h)
        mx, my = (sx + tx) / 2, (sy + ty) / 2
        edge_svg.append(
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" '
            f'stroke="#475569" stroke-width="2" marker-end="url(#arrow)" />'
        )
        if e.get("label"):
            lbl_raw = str(e["label"])[:20]
            lbl = esc(lbl_raw)
            pill_w = max(72, min(114, len(lbl_raw) * 6.5 + 16))
            edge_svg.append(
                f'<rect x="{mx - pill_w / 2:.1f}" y="{my - 11:.1f}" width="{pill_w:.1f}" height="20" rx="5" fill="#ffffff" stroke="#cbd5e1" />'
                f'<text x="{mx:.1f}" y="{my + 3:.1f}" text-anchor="middle" font-size="10" fill="#334155" font-family="sans-serif">{lbl}</text>'
            )

    node_svg = []
    for n in nodes:
        x, y = positions[n["id"]]
        title = esc(n.get("label", n["id"])[:28])
        sub = esc(n.get("role", "")[:34])
        ev = esc(n.get("evidence_id", ""))
        node_svg.append(
            f'<g>'
            f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="10" fill="#ffffff" stroke="{accent}" stroke-width="2" />'
            f'<rect x="{x}" y="{y}" width="{box_w}" height="24" rx="10" fill="{accent}" />'
            f'<rect x="{x}" y="{y + 14}" width="{box_w}" height="10" fill="{accent}" />'
            f'<text x="{x + 12}" y="{y + 16}" font-size="11.5" font-weight="700" fill="#ffffff" font-family="sans-serif">{title}</text>'
            f'<text x="{x + 12}" y="{y + 47}" font-size="11.5" fill="#1e293b" font-family="sans-serif">{sub}</text>'
            f'<text x="{x + 12}" y="{y + 70}" font-size="10.5" fill="#64748b" font-family="monospace">{ev}</text>'
            f"</g>"
        )

    return (
        f'<div class="svg-box">'
        f'<svg viewBox="0 0 {svg_w} {svg_h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="System Architecture Topology">'
        f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#475569" /></marker></defs>'
        + "".join(edge_svg)
        + "".join(node_svg)
        + "</svg></div>"
    )


def render_masthead(spec: dict, style_cls: str, pattern_id: str, pattern_name: str) -> str:
    badges = [f"{pattern_id} · {pattern_name}"]
    for b in spec.get("badges", []):
        badges.append(str(b))
    badge_html = "".join(f'<span class="badge">{esc(b)}</span>' for b in badges)
    return (
        f'<header class="masthead {style_cls}">'
        f'<div class="badge-row">{badge_html}</div>'
        f'<h1 class="poster-title" data-editable>{esc(spec["title"])}</h1>'
        f'<p class="poster-subtitle" data-editable>{esc(spec.get("subtitle", ""))}</p>'
        f"</header>"
    )


def render_footer(spec: dict) -> str:
    left = esc(spec.get("footer_left", "Evidence-grounded output by Project Intelligence Skill V1"))
    right = esc(spec.get("footer_right", ""))
    return (
        f'<footer class="poster-footer">'
        f'<div data-editable>{left}</div>'
        f'<div data-editable>{right}</div>'
        f"</footer>"
    )


def build_academic_body(spec: dict, variant: str) -> str:
    parts = []
    if spec.get("hero_finding"):
        parts.append(f'<div class="academic-hero-finding" data-editable>{esc(spec["hero_finding"])}</div>')

    col1 = "".join(render_card(c) for c in spec.get("col_left", []))
    col2_items = []
    for c in spec.get("col_center", []):
        col2_items.append(render_card(c, "soft" if c.get("highlight") else ""))
    if spec.get("metrics_table"):
        mt = spec["metrics_table"]
        bars_html = render_verified_bars(mt.get("bars", []), mt.get("unit", "")) if mt.get("bars") is not None else ""
        pending_note = (
            f'<p style="margin-top:8px;"><span class="status-pill status-pending">{esc(mt["pending_note"])}</span></p>'
            if mt.get("pending_note")
            else ""
        )
        col2_items.append(
            f'<section class="card"><div class="card-kicker">Verified Quantitative Evidence</div>'
            f'<h2 data-editable>{esc(mt.get("title", "Evaluation Results"))}</h2>'
            f'{render_table(mt)}{bars_html}{pending_note}</section>'
        )
    col3 = "".join(render_card(c) for c in spec.get("col_right", []))

    parts.append(
        f'<div class="grid-academic-3 variant-{esc(variant)}">'
        f'<div class="col-stack">{col1}</div>'
        f'<div class="col-stack">{"".join(col2_items)}</div>'
        f'<div class="col-stack">{col3}</div>'
        f"</div>"
    )
    return '<div class="poster-body">' + "".join(parts) + "</div>"


def build_engineering_body(spec: dict, accent: str) -> str:
    topo = spec.get("topology", {})
    svg = render_topology_svg(topo.get("nodes", []), topo.get("edges", []), accent)
    topo_card = (
        f'<section class="card">'
        f'<div class="card-kicker">Verified System Topology</div>'
        f'<h2 data-editable>{esc(topo.get("title", "Architecture & Component Boundaries"))}</h2>'
        f'{svg}'
        f'<p style="margin-top:10px;font-size:12.5px;color:#64748b;" data-editable>{esc(topo.get("caption", ""))}</p>'
        f"</section>"
    )
    side_cards = "".join(render_card(c) for c in spec.get("side_cards", []))

    trace_steps = []
    for idx, st in enumerate(spec.get("execution_trace", []), start=1):
        ev = render_evidence_tags(st.get("evidence_ids"))
        loc = f'<code>{esc(st["locator"])}</code>' if st.get("locator") else ""
        trace_steps.append(
            f'<div class="trace-step">'
            f'<div class="step-num">STEP {idx:02d}{ev}</div>'
            f'<div class="step-title" data-editable>{esc(st.get("node", ""))}</div>'
            f'<div data-editable>{esc(st.get("detail", ""))}</div>'
            f"{loc}</div>"
        )
    trace_card = (
        f'<section class="card">'
        f'<div class="card-kicker">Runtime Execution Chain</div>'
        f'<h2 data-editable>{esc(spec.get("trace_title", "End-to-End Execution Path"))}</h2>'
        f'<div class="trace-strip">{"".join(trace_steps)}</div>'
        f"</section>"
    )

    bottom_cards = "".join(render_card(c) for c in spec.get("bottom_cards", []))
    return (
        '<div class="poster-body">'
        f'<div class="eng-main-grid">{topo_card}<div class="col-stack">{side_cards}</div></div>'
        f"{trace_card}"
        f'<div class="split-2">{bottom_cards}</div>'
        "</div>"
    )


def build_commercial_body(spec: dict) -> str:
    kpis = []
    for k in spec.get("kpis", []):
        st_kind = k.get("status_kind", "neutral")
        st_cls = "status-verified" if st_kind == "verified" else (
            "status-pending" if st_kind == "pending" else "status-neutral"
        )
        st_html = f'<span class="status-pill {st_cls}">{esc(k.get("status_label", ""))}</span>' if k.get("status_label") else ""
        kpis.append(
            f'<div class="kpi-card">'
            f'<div class="kpi-label" data-editable>{esc(k.get("label", ""))}</div>'
            f'<div class="kpi-value" data-editable>{esc(k.get("value", ""))}</div>'
            f'<div style="font-size:12.5px;color:#475569;margin-bottom:6px;" data-editable>{esc(k.get("context", ""))}</div>'
            f"{st_html}</div>"
        )
    kpi_strip = f'<div class="kpi-strip">{"".join(kpis)}</div>' if kpis else ""

    left_cards = "".join(render_card(c) for c in spec.get("left_cards", []))
    right_cards = "".join(render_card(c, "soft" if c.get("highlight") else "") for c in spec.get("right_cards", []))
    if spec.get("readiness_table"):
        right_cards += (
            f'<section class="card"><div class="card-kicker">Delivery & Evidence Scorecard</div>'
            f'<h2 data-editable>{esc(spec["readiness_table"].get("title", "Readiness Matrix"))}</h2>'
            f'{render_table(spec["readiness_table"])}</section>'
        )

    return (
        '<div class="poster-body">'
        f"{kpi_strip}"
        f'<div class="comm-asym-grid">'
        f'<div class="col-stack">{left_cards}</div>'
        f'<div class="col-stack">{right_cards}</div>'
        f"</div></div>"
    )


def build_hackathon_body(spec: dict) -> str:
    demo = spec.get("demo_stage", {})
    prov_kind = demo.get("provenance_kind", "verified")
    prov_cls = "status-verified" if prov_kind == "verified" else "status-pending"
    journey_nodes = []
    for idx, step in enumerate(demo.get("journey_steps", []), start=1):
        journey_nodes.append(
            f'<div class="journey-node">'
            f'<div class="card-kicker">Step {idx}</div>'
            f'<div style="font-weight:700;margin-bottom:4px;" data-editable>{esc(step.get("title", ""))}</div>'
            f'<div data-editable>{esc(step.get("detail", ""))}</div>'
            f"</div>"
        )
    demo_output = f'<pre class="code-stage" data-editable>{esc(demo["real_output"])}</pre>' if demo.get("real_output") else ""
    stage_card = (
        f'<section class="card">'
        f'<div class="card-kicker">Working Prototype & User Journey</div>'
        f'<h2 data-editable>{esc(demo.get("title", "Live Prototype Flow"))} '
        f'<span class="status-pill {prov_cls}">{esc(demo.get("provenance_label", "Verified Prototype Output"))}</span></h2>'
        f'<div class="journey-strip">{"".join(journey_nodes)}</div>'
        f"{demo_output}"
        f"</section>"
    )

    side_cards = "".join(render_card(c) for c in spec.get("side_cards", []))
    built_card = render_card(spec["built_today"], "soft") if spec.get("built_today") else ""
    roadmap_card = render_card(spec["roadmap_honest"]) if spec.get("roadmap_honest") else ""

    return (
        '<div class="poster-body">'
        f'<div class="hack-main-grid">{stage_card}<div class="col-stack">{side_cards}</div></div>'
        f'<div class="split-2">{built_card}{roadmap_card}</div>'
        "</div>"
    )


def render_poster(spec_path: Path, out_html: Path, template_path: Path) -> None:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    pattern_id = spec.get("pattern_id", "")
    if pattern_id not in PATTERN_META:
        raise ValueError(f"Unsupported pattern_id {pattern_id!r}; must be one of {sorted(PATTERN_META)}")
    if not spec.get("title"):
        raise ValueError("Poster spec requires non-empty 'title'")

    pattern_name, archetype, variant, (accent, accent_soft, accent_dark) = PATTERN_META[pattern_id]
    if spec.get("archetype") and spec["archetype"] != archetype:
        archetype = spec["archetype"]

    if archetype == "academic_grid":
        masthead_cls = "academic"
        body_html = build_academic_body(spec, spec.get("variant", variant))
    elif archetype == "engineering_arch":
        masthead_cls = "engineering"
        body_html = build_engineering_body(spec, accent)
    elif archetype == "commercial_pitch":
        masthead_cls = "commercial"
        body_html = build_commercial_body(spec)
    elif archetype == "hackathon_demo":
        masthead_cls = "hackathon"
        body_html = build_hackathon_body(spec)
    else:
        raise ValueError(f"Unknown archetype: {archetype}")

    content_html = render_masthead(spec, masthead_cls, pattern_id, pattern_name) + body_html + render_footer(spec)

    tpl = template_path.read_text(encoding="utf-8")
    rendered = (
        tpl.replace("{{HTML_TITLE}}", esc(spec["title"]))
        .replace("{{ACCENT_COLOR}}", accent)
        .replace("{{ACCENT_SOFT}}", accent_soft)
        .replace("{{ACCENT_DARK}}", accent_dark)
        .replace("{{PATTERN_BADGE}}", esc(f"{pattern_id} ({pattern_name})"))
        .replace("{{ARCHETYPE_NAME}}", esc(archetype))
        .replace("{{POSTER_CONTENT_HTML}}", content_html)
    )
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(rendered, encoding="utf-8")


def try_render_preview_png(html_path: Path, png_path: Path, width: int = 1480) -> tuple[bool, str]:
    """Render full-page PNG preview using local Playwright Chromium if installed."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False, "playwright Python package not installed"

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": width, "height": 1000}, device_scale_factor=1.5)
            page.goto(html_path.resolve().as_uri() + "?preview=1", wait_until="load")
            # Check for horizontal overflow (layout defect check)
            metrics = page.evaluate(
                """() => ({
                    scrollWidth: document.documentElement.scrollWidth,
                    clientWidth: document.documentElement.clientWidth,
                    scrollHeight: document.documentElement.scrollHeight
                })"""
            )
            png_path.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(png_path), full_page=True)
            browser.close()
        overflow = metrics["scrollWidth"] > metrics["clientWidth"] + 2
        info = f"rendered {png_path.name} ({metrics['scrollWidth']}x{metrics['scrollHeight']}; overflow={overflow})"
        return not overflow, info
    except Exception as exc:
        return False, f"Playwright browser launch/render failed: {exc}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Render an editable Project Intelligence HTML poster")
    parser.add_argument("spec_json", type=Path, help="Input poster-spec.json")
    parser.add_argument("output_html", type=Path, help="Output poster.html path")
    parser.add_argument(
        "--template",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "assets" / "poster-render-template.html",
        help="Path to HTML template",
    )
    parser.add_argument("--preview-png", type=Path, default=None, help="Optional PNG preview output path")
    args = parser.parse_args()

    render_poster(args.spec_json.resolve(), args.output_html.resolve(), args.template.resolve())
    print(f"OK: Rendered editable poster -> {args.output_html}")

    if args.preview_png is not None:
        ok, msg = try_render_preview_png(args.output_html, args.preview_png)
        print(f"PREVIEW: {'PASS' if ok else 'WARN/UNAVAILABLE'} — {msg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
