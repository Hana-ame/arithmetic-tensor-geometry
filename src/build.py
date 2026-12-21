# -*- coding: utf-8 -*-
"""Build the static site into docs/ (GitHub Pages source)."""
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DOCS = ROOT / "docs"
sys.path.insert(0, str(SRC))
sys.path.insert(0, str(SRC / "chapters"))

from components import chapter_page, index_page  # noqa: E402
from figures import FIGURES  # noqa: E402

import ch00, ch00a, ch01, ch02, ch03, ch04, ch04a, ch05, ch05a, ch06, ch07, ch08, ch08a, ch08b, ch08c, ch09, ch10, ch11, ch12a, ch12b, ch12c, ch12d, ch16, ch17  # noqa: E402

MODULES = [ch00, ch00a, ch01, ch02, ch03, ch04, ch04a, ch05, ch05a, ch06, ch07, ch08, ch08a, ch08b, ch08c, ch09, ch10, ch11, ch12a, ch12b, ch12c, ch12d, ch16, ch17]

GROUPS = [
    ("起点", ["00-orientation", "00a-intuition-qa"]),
    ("小学 → 高中 → 本科", ["01-elementary", "02-highschool", "03-undergrad"]),
    ("代数数论与谱几何", ["04-algebra-numbertheory", "04a-gaussian-primes", "05-spectral-geometry", "05a-euclidean-tensor-geometry"]),
    ("前沿：算术张量几何", ["06-two-errors", "07-adelic-comparison", "08-frontier", "08a-why-atg-works", "08b-hodge-bsd-atg", "08c-atg-proof-catalog"]),
    ("验收与工具", ["09-exam", "10-symbols", "11-references"]),
    ("附录：全书精解、AI 延伸与正式数学桥接", ["12-appendix-part1a", "13-appendix-part1b", "14-appendix-part2", "15-appendix-part3", "16-appendix-ai-systems", "17-appendix-formal-bridge"]),
]


def roadmap_html(chapters):
    cards = []
    for ch in chapters:
        g = ch.get("gate")
        attrs = ' data-stage-card data-gate="%s"' % g["id"] if g else ""
        state = '<span class="stage-state">进入并检查</span>' if g else '<span class="stage-state">查阅</span>'
        num_label = ch.get("num_label") or f'{ch["num"]:02d}'
        cards.append(
            f'<a class="stage-card"{attrs} href="./chapters/{ch["id"]}.html">'
            f'<span class="stage-num">{num_label}</span>'
            f'<span class="stage-main">'
            f'<span class="stage-kicker">{ch["stage"]} · {ch["duration"]}</span>'
            f'<span class="stage-title">{ch["nav_title"]}</span>'
            f'<span class="stage-desc">{ch["desc"]}</span>'
            f'</span>'
            f'<span class="stage-side">{state}<span class="stage-arrow">→</span></span>'
            f'</a>'
        )
    return "\n".join(cards)


def copy_assets():
    src_assets = SRC / "assets"
    dst_assets = DOCS / "assets"
    if dst_assets.exists():
        shutil.rmtree(dst_assets)
    shutil.copytree(src_assets, dst_assets)
    needed = ["style.css", "app.js", "vendor/tex-svg.js"]
    for rel in needed:
        p = dst_assets / rel
        if not p.exists() or p.stat().st_size < 100:
            raise SystemExit(f"missing or too-small asset: {p}")


def validate(chapters):
    errors = []
    warnings = []
    ids = [c["id"] for c in chapters]
    if len(ids) != len(set(ids)):
        errors.append("duplicate chapter ids")
    expected = [
        "00-orientation", "00a-intuition-qa", "01-elementary", "02-highschool", "03-undergrad",
        "04-algebra-numbertheory", "04a-gaussian-primes", "05-spectral-geometry", "05a-euclidean-tensor-geometry", "06-two-errors",
        "07-adelic-comparison", "08-frontier", "08a-why-atg-works", "08b-hodge-bsd-atg", "08c-atg-proof-catalog", "09-exam", "10-symbols", "11-references",
        "12-appendix-part1a", "13-appendix-part1b", "14-appendix-part2", "15-appendix-part3", "16-appendix-ai-systems", "17-appendix-formal-bridge",
    ]
    if ids != expected:
        errors.append(f"chapter order/ids mismatch: {ids}")

    total_examples = 0
    total_formulas = 0
    total_figures = 0
    fig_nums = []
    figure_ids = set()
    for c in chapters:
        body = c.get("body", "")
        if not body.strip():
            errors.append(f"{c['id']}: empty body")
        formulas = len(re.findall(r'class="formula-card', body))
        symbols = len(re.findall(r'class="symbols"', body))
        total_formulas += formulas
        if formulas > symbols:
            warnings.append(f"{c['id']}: {formulas} formula cards vs {symbols} symbol blocks")
        figs = re.findall(r'<span class="fig-num">图 (\d+)</span>', body)
        nums = [int(x) for x in figs]
        fig_nums.extend(nums)
        total_figures += len(nums)
        fig_ids = re.findall(r'<figure class="figure" id="([^"]+)"', body)
        if len(fig_ids) != len(nums):
            warnings.append(f"{c['id']}: {len(fig_ids)} figure ids vs {len(nums)} figure captions")
        for fid in fig_ids:
            if fid in figure_ids:
                errors.append(f"{c['id']}: duplicate figure id {fid}")
            figure_ids.add(fid)
        examples = c.get("examples") or []
        total_examples += len(examples) + len(re.findall(r'class="example-card"', body))
        if c["num"] <= 8 and not examples:
            warnings.append(f"{c['id']}: no examples in examples list")
        # every cited internal chapter link should point to a real id
        for href in re.findall(r'href=[\'"]([a-z0-9-]+)\.html', body + str(c.get("gate") or "")):
            if href not in ids:
                errors.append(f"{c['id']}: broken chapter link {href}.html")
        if c.get("gate"):
            g = c["gate"]
            for k in ("id", "title", "intro", "questions", "pass_text"):
                if k not in g:
                    errors.append(f"{c['id']}: gate missing {k}")
            for j, q in enumerate(g.get("questions", [])):
                if not (0 <= q.get("answer", -1) < len(q.get("options", []))):
                    errors.append(f"{c['id']} gate Q{j+1}: bad answer index")
    if fig_nums != list(range(1, len(fig_nums) + 1)):
        warnings.append(f"figure numbers not strictly 1..N: {fig_nums}")
    if total_figures < 20:
        errors.append(f"too few figures: {total_figures}")
    if total_formulas < 40:
        warnings.append(f"formula cards: {total_formulas}")
    return errors, warnings, {
        "chapters": len(chapters),
        "examples": total_examples,
        "formula_cards": total_formulas,
        "figures": total_figures,
        "figure_nums": fig_nums,
    }


def main():
    chapters_list = [m.build() for m in MODULES]
    chapters = {c["id"]: c for c in chapters_list}
    errors, warnings, stats = validate(chapters_list)
    if errors:
        print("VALIDATION ERRORS:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)

    DOCS.mkdir(exist_ok=True)
    (DOCS / "chapters").mkdir(exist_ok=True)
    copy_assets()

    hero_svg = FIGURES["hero"]()
    body = ""
    html = index_page(chapters, GROUPS, body, hero_svg).replace("__ROADMAP__", roadmap_html(chapters_list))
    if "__ROADMAP__" in html:
        raise SystemExit("roadmap placeholder not replaced")
    (DOCS / "index.html").write_text(html, encoding="utf-8")

    for i, ch in enumerate(chapters_list):
        prev_ch = chapters_list[i - 1] if i > 0 else None
        next_ch = chapters_list[i + 1] if i + 1 < len(chapters_list) else None
        page = chapter_page(ch, chapters, GROUPS, prev_ch, next_ch)
        (DOCS / "chapters" / f"{ch['id']}.html").write_text(page, encoding="utf-8")

    (DOCS / ".nojekyll").write_text("", encoding="utf-8")

    # Write a small manifest for local verification / Pages sanity check.
    lines = [
        "# Build manifest",
        "",
        f"- chapters: {stats['chapters']}",
        f"- examples (in chapter example sections): {stats['examples']}",
        f"- formula cards: {stats['formula_cards']}",
        f"- numbered figures: {stats['figures']}",
        f"- figure numbers: {','.join(str(n) for n in stats['figure_nums'])}",
        "",
        "## Pages",
        "",
    ]
    for p in sorted((DOCS / "chapters").glob("*.html")):
        lines.append(f"- chapters/{p.name} ({p.stat().st_size} bytes)")
    (DOCS / "build-manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("BUILD OK")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    for w in warnings:
        print("WARN:", w)
    print(f"  docs/index.html: {(DOCS / 'index.html').stat().st_size} bytes")


if __name__ == "__main__":
    main()