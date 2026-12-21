# -*- coding: utf-8 -*-
"""Hand-built SVG figures for the Arithmetic Tensor Geometry study atlas."""
import math
from html import escape


def _math_markup(s, base_size=14.0):
    """Render SVG figure text with lightweight _{...} / ^{...} (or _x / ^x) scripts.

    SVG <text> is not typeset by MathJax, so raw underscores/carets would appear
    literally.  Convert scripts to <tspan> runs with a baseline offset instead.
    """
    runs = []
    buf = []
    i = 0
    n = len(s)

    def flush():
        if buf:
            runs.append(("".join(buf), "base"))
            buf.clear()

    while i < n:
        ch = s[i]
        if ch in "_^" and i + 1 < n:
            flush()
            j = i + 1
            kind = "sub" if ch == "_" else "sup"
            if s[j] == "{":
                k = s.find("}", j + 1)
                if k != -1:
                    runs.append((s[j + 1:k], kind))
                    i = k + 1
                    continue
            if s[j] == "(":
                depth = 0
                k = j
                while k < n:
                    if s[k] == "(":
                        depth += 1
                    elif s[k] == ")":
                        depth -= 1
                        if depth == 0:
                            break
                    k += 1
                if k < n:
                    runs.append((s[j + 1:k], kind))
                    i = k + 1
                    continue
            runs.append((s[j], kind))
            i = j + 1
            continue
        buf.append(ch)
        i += 1
    flush()

    out = []
    cur = 0.0
    for text, kind in runs:
        if kind == "sub":
            target = base_size * 0.28
        elif kind == "sup":
            target = -base_size * 0.42
        else:
            target = 0.0
        delta = target - cur
        cur = target
        attrs = []
        if abs(delta) > 1e-6:
            attrs.append(f'dy="{delta:.2f}"')
        if kind != "base":
            attrs.append('font-size="70%"')
        body = escape(text)
        if attrs:
            out.append(f'<tspan {" ".join(attrs)}>{body}</tspan>')
        else:
            out.append(body)
    return "".join(out)


def T(x, y, s, cls="lbl", anchor="middle", fill=None, size=None, weight=None, style=""):
    attrs = [f'x="{x}"', f'y="{y}"', f'class="{cls}"']
    if anchor:
        attrs.append(f'text-anchor="{anchor}"')
    styles = []
    if fill:
        styles.append(f"fill:{fill}")
    if style:
        styles.append(style)
    if styles:
        attrs.append(f'style="{";".join(styles)}"')
    if size:
        attrs.append(f'font-size="{size}"')
    if weight:
        attrs.append(f'font-weight="{weight}"')
    try:
        base_size = float(size) if size else 14.0
    except (TypeError, ValueError):
        base_size = 14.0
    return f'<text {" ".join(attrs)}>{_math_markup(str(s), base_size)}</text>'


def line(x1, y1, x2, y2, cls="thinline", extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}" {extra}/>'


def rect(x, y, w, h, rx=12, cls="node", extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}" {extra}/>'


def circ(cx, cy, r, cls="dot", extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" {extra}/>'


def arrow(x1, y1, x2, y2, kind="ink", dash=False, width=2.2, head=9):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    bx, by = x2 - ux * head, y2 - uy * head
    pts = [
        (x2, y2),
        (bx + px * head * 0.48, by + py * head * 0.48),
        (bx - px * head * 0.48, by - py * head * 0.48),
    ]
    m = {
        "ink": ("wire", "dot"),
        "accent": ("wire-accent", "dot-accent"),
        "teal": ("wire-teal", "dot-teal"),
        "gold": ("wire-gold", "dot-gold"),
        "muted": ("thinline", "dot-muted"),
        "violet": ("wire", "dot-violet"),
    }
    lc, hc = m.get(kind, m["ink"])
    cls = lc + (" dash" if dash else "")
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" class="{cls}" stroke-width="{width}"/>'
        f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" class="{hc}"/>'
    )


def svg(w, h, title, body, desc=""):
    return (
        f'<svg class="sfig" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="{escape(title)}"><title>{escape(title)}</title>'
        f'<desc>{escape(desc or title)}</desc>{body}</svg>'
    )


def wrap(w, h, title, body, desc=""):
    return svg(w, h, title, body, desc)


# ---------------------------------------------------------------------------
# 0. Hero
# ---------------------------------------------------------------------------
def fig_hero():
    b = []
    b.append('''<defs>
      <radialGradient id="heroBg" cx="50%" cy="38%" r="75%">
        <stop offset="0%" stop-color="#fffdf8"/><stop offset="62%" stop-color="#f8f0df"/><stop offset="100%" stop-color="#f1e5ce"/>
      </radialGradient>
      <linearGradient id="heroTri" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#0f766e" stop-opacity=".22"/><stop offset="100%" stop-color="#dd552e" stop-opacity=".10"/>
      </linearGradient>
    </defs>''')
    b.append(rect(8, 8, 544, 544, 42, "", 'fill="url(#heroBg)" stroke="#d9cfbb" stroke-width="1.5"'))
    # subtle grid
    for k in range(1, 7):
        b.append(line(50 + k * 70, 46, 50 + k * 70, 514, "grid", 'opacity=".55"'))
        b.append(line(44, 60 + k * 68, 516, 60 + k * 68, "grid", 'opacity=".55"'))
    # decorative blobs
    b.append('<circle cx="120" cy="430" r="120" fill="#0f766e" opacity=".055"/>')
    b.append('<circle cx="448" cy="112" r="98" fill="#dd552e" opacity=".06"/>')
    # gaussian projection lines
    for off in (-80, -40, 0, 40, 80):
        b.append(line(82 + off, 474, 394 + off, 92, "wire-gold dash", 'opacity=".33" stroke-width="1.5"'))
    b.append(arrow(300, 150, 388, 80, "gold", width=1.8, head=10))
    b.append(T(408, 74, "g", "math", fill="#8b6414", size="20"))
    # triangle sites
    A, B, C = (132, 392), (438, 392), (285, 180)
    b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="url(#heroTri)" stroke="#142033" stroke-width="2.6" stroke-linejoin="round"/>')
    b.append(line(A[0], A[1], B[0], B[1], "wire-teal", 'stroke-width="3"'))
    b.append(line(B[0], B[1], C[0], C[1], "wire-gold", 'stroke-width="3"'))
    b.append(line(C[0], C[1], A[0], A[1], "wire-accent", 'stroke-width="3"'))
    # shared-label hub
    b.append(circ(285, 316, 42, "", 'fill="#142033" opacity=".08"'))
    b.append(circ(285, 316, 34, "", 'fill="#142033" stroke="#fff8eb" stroke-width="3"'))
    b.append(T(285, 325, "j", "math", fill="#fff8eb", size="30"))
    b.append(T(285, 273, "shared label", "small", fill="#fff8eb", size="12"))
    # site nodes
    for (x, y, name, col) in [(A[0], A[1], "A", "teal"), (B[0], B[1], "B", "gold"), (C[0], C[1], "C", "accent")]:
        b.append(circ(x, y, 21, "", 'fill="#fffdf8" stroke="#142033" stroke-width="2.4"'))
        b.append(circ(x, y, 7, f"dot-{col}"))
        b.append(T(x, y + 44, name, "math", size="21"))
    # edge labels
    for (x, y, s, col) in [(285, 410, "distance", "teal"), (382, 300, "W(S)", "gold"), (180, 300, "half perimeter", "accent")]:
        b.append(rect(x - (46 if len(s) > 4 else 26), y - 15, 92 if len(s) > 4 else 52, 24, 12, "chip", 'opacity=".94"'))
        b.append(T(x, y + 2, s, "small", fill="#2f3d52", size="11.5"))
    # places strip
    b.append(rect(56, 468, 448, 50, 16, "", 'fill="#fffdf8" stroke="#d9cfbb" stroke-width="1.2" opacity=".94"'))
    labels = [("∞", "archimedean", 98), ("p", "prime place", 220), ("q", "another prime", 342), ("2^q Z", "congruence", 458)]
    for i, (sym, lab, x) in enumerate(labels):
        if i:
            b.append(line(x - 62, 480, x - 62, 506, "grid"))
        b.append(T(x, 491, sym, "math", size="17", fill="#0b5954"))
        b.append(T(x, 507, lab, "tiny"))
    return wrap(560, 560, "算术张量几何：站点、共享标签、凸包与数域各位的示意图", "".join(b))


# ---------------------------------------------------------------------------
# 1. Sharing vs independent wires
# ---------------------------------------------------------------------------
def fig_sharing_vs_wires():
    b = []
    b.append(rect(20, 18, 372, 292, 20, "fill-warm", 'stroke="#d9cfbb"'))
    b.append(rect(428, 18, 372, 292, 20, "fill-soft", 'stroke="#d9cfbb"'))
    b.append(T(206, 48, "1 个共享标签", "lbl", fill="#b63d1c"))
    b.append(T(206, 67, "三个人必须说同一个 j", "small"))
    A, B, C = (88, 250), (324, 250), (206, 118)
    b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="rgba(221,85,46,.07)" stroke="#dd552e" stroke-width="2.4"/>')
    b.append(circ(206, 205, 28, "", 'fill="#142033"'))
    b.append(T(206, 213, "j", "math", fill="#fff8eb", size="24"))
    for (x, y, n) in [(A[0], A[1], "A"), (B[0], B[1], "B"), (C[0], C[1], "C")]:
        b.append(circ(x, y, 17, "", 'fill="#fffdf8" stroke="#142033" stroke-width="2.2"'))
        b.append(circ(x, y, 5, "dot-accent"))
        b.append(T(x, y + 35, n, "math", size="18"))
    b.append(T(206, 294, "三处取值必须相同：2 种可能", "small", fill="#2f3d52"))
    # right
    b.append(T(614, 48, "3 条独立边", "lbl", fill="#0b5954"))
    b.append(T(614, 67, "每条边各自带一个标签", "small"))
    A, B, C = (500, 250), (728, 250), (614, 118)
    b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="rgba(15,118,110,.06)" stroke="#0f766e" stroke-width="2.2"/>')
    for (x1, y1, x2, y2, lab, lx, ly, col) in [
        (A[0], A[1], B[0], B[1], "i", 614, 263, "#0f766e"),
        (B[0], B[1], C[0], C[1], "j", 682, 172, "#c88b16"),
        (C[0], C[1], A[0], A[1], "k", 546, 172, "#dd552e"),
    ]:
        b.append(line(x1, y1, x2, y2, "wire", 'stroke-width="2.6"'))
        b.append(rect(lx - 17, ly - 21, 34, 29, 10, "chip", 'fill="#fffdf8"'))
        b.append(T(lx, ly + 1, lab, "math", size="19", fill=col))
    for (x, y, n, pair) in [(A[0], A[1], "A", "(k, i)"), (B[0], B[1], "B", "(i, j)"), (C[0], C[1], "C", "(j, k)")]:
        b.append(circ(x, y, 17, "", 'fill="#fffdf8" stroke="#142033" stroke-width="2.2"'))
        b.append(circ(x, y, 5, "dot-teal"))
        b.append(T(x, y + 35, n, "math", size="18"))
        b.append(T(x, y + 51, pair, "small", size="11.5"))
    b.append(T(614, 300, "允许 2×2×2 = 8 种组合", "small", fill="#2f3d52"))
    return wrap(820, 328, "共享标签与三条独立边", "".join(b))


# ---------------------------------------------------------------------------
# 2. Half perimeter
# ---------------------------------------------------------------------------
def fig_half_perimeter():
    b = []
    panels = [(10, "线段"), (212, "三角形 3-4-5"), (414, "正方形 边长 2"), (616, "矩形 3×1")]
    for x, title in panels:
        b.append(rect(x, 16, 190, 320, 16, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
        b.append(T(x + 95, 42, title, "lbl-sm", fill="#2f3d52"))
    # segment L=3
    b.append(line(46, 200, 164, 200, "wire-teal", 'stroke-width="5"'))
    b.append(circ(46, 200, 6, "dot-teal")); b.append(circ(164, 200, 6, "dot-teal"))
    b.append(T(105, 188, "L = 3", "math", size="16"))
    b.append(T(105, 276, "W = 3", "lbl", fill="#0b5954", size="20"))
    b.append(T(105, 308, "退化凸包：长度 L", "small"))
    # 3-4-5 triangle
    b.append('<polygon points="252,242 332,242 252,182" class="fill-teal wire-teal" stroke-width="2.4"/>')
    b.append(T(292, 262, "4", "math", size="15")); b.append(T(240, 216, "3", "math", size="15")); b.append(T(302, 202, "5", "math", size="15"))
    b.append(T(309, 276, "W = 12/2 = 6", "lbl", fill="#0b5954", size="18"))
    b.append(T(309, 308, "周长 12，半周长 6", "small"))
    # square
    b.append(rect(492, 142, 92, 92, 2, "fill-warm", 'stroke="#dd552e" stroke-width="2.8"'))
    b.append(T(538, 128, "2", "math", size="15")); b.append(T(474, 193, "2", "math", size="15"))
    b.append(T(509, 276, "W = 8/2 = 4", "lbl", fill="#b63d1c", size="18"))
    b.append(T(509, 308, "周长 8，半周长 4", "small"))
    # rectangle 3x1
    b.append(rect(676, 172, 108, 46, 2, "fill-violet", 'stroke="#6650a4" stroke-width="2.8"'))
    b.append(T(730, 160, "3", "math", size="14")); b.append(T(662, 200, "1", "math", size="14"))
    b.append(T(711, 276, "W = 8/2 = 4", "lbl", fill="#6650a4", size="18"))
    b.append(T(711, 308, "周长 8，半周长 4", "small"))
    b.append(T(408, 360, "规律：平面上，W(S) = 凸包周长 ÷ 2（线段按退化凸包计，贡献长度 L）", "lbl-sm", fill="#2f3d52"))
    return wrap(820, 376, "平面凸包的半周长", "".join(b))


# ---------------------------------------------------------------------------
# 3. Bits tree
# ---------------------------------------------------------------------------
def fig_bits_tree():
    b = []
    cols = [(18, 1, 0, ["0"]), (219, 2, 1, ["0", "1"]), (420, 4, 2, ["00", "01", "10", "11"]),
            (621, 8, 3, ["000", "001", "010", "011", "100", "101", "110", "111"])]
    for x, d, bits, chips in cols:
        b.append(rect(x, 16, 181, 296, 16, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
        b.append(T(x + 90, 46, f"d = {d}", "math", size="21", fill="#142033"))
        b.append(T(x + 90, 68, f"{d} 个可能取值", "small"))
        n = len(chips)
        cw, ch = (102, 34) if n <= 4 else (49, 30)
        gap = 7
        total_h = ((n + (2 if n >= 8 else 1) - 1) // (2 if n >= 8 else 1)) * (ch + gap) - gap
        y0 = 120 - (total_h - 34) / 2 if n >= 8 else 125
        per_row = 2 if n >= 8 else 2
        if n == 1:
            xs = [x + 90 - cw / 2]; rows = 1
        else:
            rows = math.ceil(n / per_row)
        for i, s in enumerate(chips):
            if n == 1:
                cx = x + 90
                cy = 132
            else:
                r = i // per_row; c = i % per_row
                cx = x + 90 + (c - (per_row - 1) / 2) * (cw + gap)
                cy = (128 if n <= 4 else 108) + r * (ch + gap)
            b.append(rect(cx - cw / 2, cy - ch / 2, cw, ch, 8, "chip-teal" if bits > 0 else "chip", ''))
            b.append(T(cx, cy + 4.5, s, "small", size="12.5", fill="#0b5954", weight="700"))
        # bottom bits badge
        b.append(rect(x + 44, 238, 94, 48, 14, "", 'fill="#142033"'))
        b.append(T(x + 91, 260, f"{bits} 比特", "lbl-sm", fill="#fff8eb", size="12"))
        b.append(T(x + 91, 278, f"log₂ {d} = {bits}", "small", fill="#d8e7e4", size="11.5"))
    return wrap(820, 326, "标签取值个数 d 与比特数 log₂ d", "".join(b))


# ---------------------------------------------------------------------------
# 4. Convex hull
# ---------------------------------------------------------------------------
def fig_convex_hull():
    b = []
    b.append(rect(18, 16, 724, 330, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    hull = [(90, 255), (225, 120), (485, 88), (668, 190), (580, 300), (280, 305)]
    pts = " ".join(f"{x},{y}" for x, y in hull)
    b.append(f'<polygon points="{pts}" fill="rgba(221,85,46,.09)" stroke="#dd552e" stroke-width="2.8" stroke-linejoin="round"/>')
    names = ["A", "B", "C", "D", "E", "F"]
    for (x, y), n in zip(hull, names):
        b.append(circ(x, y, 8, "dot-accent"))
        b.append(T(x - 16, y - 12, n, "math", size="17", fill="#b63d1c"))
    inside = [(352, 196, "P"), (442, 235, "Q"), (315, 245, "R")]
    for x, y, n in inside:
        b.append(circ(x, y, 6, "dot-muted"))
        b.append(T(x + 17, y - 7, n, "small", size="12", fill="#667286"))
    # braces and notes
    b.append(T(360, 64, "凸包 = 包住所有站点的最小凸多边形", "lbl-sm", fill="#2f3d52"))
    b.append(line(632, 218, 676, 250, "thinline", 'stroke-dasharray="4 4"'))
    b.append(T(692, 264, "内部点", "small", anchor="end"))
    b.append(T(692, 281, "不改变 W", "small", anchor="end", fill="#b63d1c"))
    # degenerate segment inset
    b.append(rect(510, 292, 204, 42, 11, "fill-warm", 'stroke="#d9cfbb"'))
    b.append(line(528, 315, 610, 315, "wire-accent", 'stroke-width="4"'))
    b.append(circ(528, 315, 4.5, "dot-accent")); b.append(circ(610, 315, 4.5, "dot-accent"))
    b.append(T(628, 313, "线段：W = L", "small", anchor="start", fill="#b63d1c"))
    b.append(T(360, 340, "把凸包边界走一圈的长度除以 2；内部点与凹进去的边都不计入", "small"))
    return wrap(760, 360, "凸包与内部点", "".join(b))


# ---------------------------------------------------------------------------
# 5. Matrix multiplication network
# ---------------------------------------------------------------------------
def fig_matrix_network():
    b = []
    A, B, C = (150, 165), (650, 165), (400, 325)
    b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="rgba(226,242,239,.45)" stroke="none"/>')
    b.append(line(A[0], A[1], B[0], B[1], "wire", 'stroke-width="2.8"'))
    b.append(line(B[0], B[1], C[0], C[1], "wire", 'stroke-width="2.8"'))
    b.append(line(C[0], C[1], A[0], A[1], "wire", 'stroke-width="2.8"'))
    # edge labels
    b.append(rect(376, 148, 48, 32, 10, "chip-gold")); b.append(T(400, 170, "j", "math", size="20", fill="#8b6414"))
    b.append(rect(484, 240, 48, 32, 10, "chip-teal")); b.append(T(508, 262, "k", "math", size="20", fill="#0b5954"))
    b.append(rect(268, 240, 48, 32, 10, "chip-accent")); b.append(T(292, 262, "i", "math", size="20", fill="#b63d1c"))
    # sites
    for (x, y, name, sub, col) in [(A[0], A[1], "A", "看 (i, j)", "teal"), (B[0], B[1], "B", "看 (j, k)", "gold"), (C[0], C[1], "C", "看 (k, i)", "accent")]:
        b.append(circ(x, y, 38, "", 'fill="#fffdf8" stroke="#142033" stroke-width="2.6"'))
        b.append(circ(x, y - 23, 5.5, f"dot-{col}"))
        b.append(T(x, y + 2, name, "math", size="24"))
        b.append(T(x, y + 60, sub, "small", fill="#2f3d52", size="12.5"))
    # center
    b.append(rect(256, 168, 288, 56, 15, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(400, 193, "Σ  A_{ij} B_{jk} C_{ki}", "math", size="22", fill="#142033"))
    b.append(T(400, 214, "三个指标两两共享，围成一个环", "small", fill="#667286"))
    b.append(T(400, 44, "矩阵乘法的三线性形式 = 三角形上的张量网络", "lbl-sm", fill="#2f3d52", size="15"))
    b.append(T(400, 408, "站点 = 一个人 / 一组可以一起做线性变换的指标", "small"))
    return wrap(800, 426, "矩阵乘法的三角形张量网络", "".join(b))


# ---------------------------------------------------------------------------
# 6. Tensor cube
# ---------------------------------------------------------------------------
def fig_tensor_cube():
    b = []
    cell = 58
    for s, ox in [(0, 76), (1, 438)]:
        b.append(T(ox + cell, 72, f"k = {s} 的切片", "lbl-sm", fill="#2f3d52", size="14"))
        for i in range(2):
            for j in range(2):
                x = ox + j * cell; y = 92 + i * cell
                highlight = (i == s and j == s)
                b.append(rect(x, y, cell, cell, 5, "chip-teal" if highlight else "chip", ''))
                b.append(T(x + cell / 2, y + cell / 2 + 7, "1" if highlight else "0", "math", size="23",
                           fill="#0b5954" if highlight else "#9aa3b0", weight="700",
                           style="font-style:normal;font-family:'Times New Roman',serif"))
        b.append(T(ox - 18, 92 + 29, "i=0", "small", anchor="end", size="11"))
        b.append(T(ox - 18, 92 + 58 + 29, "i=1", "small", anchor="end", size="11"))
        b.append(T(ox + 29, 226, "j=0", "small", size="11"))
        b.append(T(ox + 58 + 29, 226, "j=1", "small", size="11"))
    # k arrow between slices
    b.append(arrow(340, 150, 424, 150, "accent", width=2.6, head=11))
    b.append(T(382, 136, "k", "math", size="21", fill="#b63d1c"))
    # diagonal callout
    b.append(rect(188, 244, 386, 64, 14, "fill-warm", 'stroke="#d9cfbb"'))
    b.append(T(381, 268, "Y_{000} = 1，Y_{111} = 1，其余 6 个格全为 0", "lbl-sm", fill="#2f3d52", size="13"))
    b.append(T(381, 290, "Y_{ijk} = 1 当且仅当 i = j = k", "small", fill="#b63d1c", size="12.5"))
    b.append(T(380, 340, "固定 k 的一张 2×2 切片就是一个矩阵；三张指标对应 2×2×2 = 8 个格子", "small"))
    return wrap(760, 360, "三阶张量的 2×2×2 切片表示", "".join(b))


# ---------------------------------------------------------------------------
# 7. Mod register
# ---------------------------------------------------------------------------
def fig_mod_register():
    b = []
    b.append(T(410, 38, "寄存器 65 = 1000001₂；保留低 6 位相当于模 64", "lbl-sm", fill="#2f3d52", size="15"))
    weights = [64, 32, 16, 8, 4, 2, 1]
    bits = [1, 0, 0, 0, 0, 0, 1]
    x0 = 114
    for i, (w, bit) in enumerate(zip(weights, bits)):
        x = x0 + i * 90
        keep = i > 0
        b.append(rect(x, 66, 76, 44, 10, "chip-teal" if keep else "node-accent", 'stroke-dasharray="%s"' % ("0" if keep else "5 4")))
        b.append(T(x + 38, 95, str(bit), "math", size="24", fill="#0b5954" if keep else "#b63d1c"))
        b.append(T(x + 38, 127, f"权重 {w}", "small", size="11.5"))
        b.append(T(x + 38, 144, "保留" if keep else "被 64 丢弃", "tiny", fill="#0b5954" if keep else "#b63d1c"))
    b.append(T(74, 95, "2⁶", "math", size="20", fill="#b63d1c"))
    b.append(T(74, 127, "最高位", "small", fill="#b63d1c", size="11.5"))
    # result panel
    b.append(rect(470, 184, 300, 124, 16, "fill-soft", 'stroke="#0f766e"'))
    b.append(T(620, 216, "65  mod 64 = 1", "math", size="25", fill="#0b5954"))
    b.append(T(620, 248, "低 6 位只剩 000001₂ = 1", "small", fill="#2f3d52", size="12.5"))
    b.append(T(620, 274, "65 − 1 = 64 ∈ 2⁶ℤ", "small", fill="#2f3d52", size="12.5"))
    b.append(T(620, 295, "差是 2^q 的整数倍，但差值本身可以很大", "tiny"))
    # left: multiples of 2^q
    b.append(rect(36, 184, 396, 124, 16, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(54, 212, "粗格 2^q ℤ（这里 q = 3，步长 8）", "small", anchor="start", fill="#2f3d52", weight="700"))
    y = 268
    b.append(line(68, y, 400, y, "axis"))
    for k in range(0, 9):
        x = 68 + k * 41.5
        b.append(line(x, y - 7, x, y + 7, "axis"))
        b.append(T(x, y + 27, str(8 * k), "tiny", size="10.5"))
    for k in (0, 2, 5, 8):
        b.append(circ(68 + k * 41.5, y, 5, "dot-accent"))
    b.append(T(230, 228, "落在轴上的点只能是 0, 8, 16, …", "tiny", anchor="middle"))
    # bottom note
    b.append(T(410, 342, "反过来，细格 2^{−b} ℤ 提供 b 位二进小数精度：两种误差必须同时允许", "small"))
    return wrap(820, 358, "模 2^q 的寄存器与粗格/细格", "".join(b))


# ---------------------------------------------------------------------------
# 8. Gaussian integers
# ---------------------------------------------------------------------------
def fig_gaussian_integers():
    b = []
    ox, oy, s = 180, 215, 46
    # lattice grid
    for ix in range(-2, 7):
        x = ox + ix * s
        b.append(line(x, oy - 3 * s, x, oy + 3 * s, "grid", 'opacity=".75"'))
    for iy in range(-3, 4):
        y = oy - iy * s
        b.append(line(ox - 2 * s, y, ox + 6 * s, y, "grid", 'opacity=".75"'))
    b.append(line(ox - 2 * s, oy, ox + 6.3 * s, oy, "axis"))
    b.append(line(ox, oy - 3.3 * s, ox, oy + 3.3 * s, "axis"))
    b.append(T(ox + 6.45 * s, oy + 5, "Re", "math", size="15", anchor="start"))
    b.append(T(ox - 8, oy - 3.4 * s, "Im", "math", size="15"))
    for ix in range(-2, 7):
        for iy in range(-3, 4):
            x = ox + ix * s; y = oy - iy * s
            b.append(circ(x, y, 2.2, "dot-muted", 'opacity=".55"'))
    # axes vectors
    b.append(arrow(ox, oy, ox + 2 * s, oy - 1 * s, "teal", width=2.6, head=10))
    b.append(arrow(ox, oy, ox + 2 * s, oy + 1 * s, "accent", width=2.6, head=10))
    for (ix, iy, label, col, dx, dy) in [
        (2, 1, "2+i", "teal", 6, -12), (2, -1, "2−i", "accent", 6, 20),
        (5, 0, "5", "gold", 0, -14), (3, 0, "3", "violet", 0, -14), (0, 0, "0", "muted", -14, 16)
    ]:
        x, y = ox + ix * s, oy - iy * s
        if (ix, iy) not in ((0, 0),):
            b.append(circ(x, y, 7, f"dot-{col}"))
        b.append(T(x + dx, y + dy, label, "math", size="18", fill={"teal": "#0b5954", "accent": "#b63d1c", "gold": "#8b6414", "violet": "#6650a4", "muted": "#667286"}[col]))
    # right notes
    b.append(rect(530, 46, 170, 310, 16, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(615, 78, "高斯整数 Z[i]", "lbl-sm", fill="#2f3d52", size="15"))
    b.append(T(615, 112, "N(a+bi) = a² + b²", "math", size="16", fill="#0b5954"))
    b.append(T(615, 146, "5 = (2+i)(2−i)", "math", size="17", fill="#b63d1c"))
    b.append(T(615, 178, "N(2+i) = N(2−i) = 5", "small", size="11.5"))
    b.append(T(615, 204, "|2+i| = |2−i| = √5", "small", size="11.5"))
    b.append(line(556, 222, 674, 222, "grid"))
    b.append(T(615, 250, "3 是惰性素数", "lbl-sm", fill="#6650a4", size="13"))
    b.append(T(615, 272, "3 ≡ 3 (mod 4)", "small", size="11.5"))
    b.append(T(615, 296, "单位：±1, ±i", "small", size="11.5"))
    b.append(T(615, 330, "5 ≡ 1 (mod 4) 分裂", "small", size="11.5", fill="#0b5954"))
    b.append(T(330, 415, "在 Z[i] 中分解素数，决定了 K = Q(i) 在素数 p 上方有几个位", "small"))
    return wrap(720, 430, "高斯整数格与 5 的分解", "".join(b))


# ---------------------------------------------------------------------------
# 9. Tensor product grid
# ---------------------------------------------------------------------------
def fig_tensor_product_grid():
    b = []
    b.append(rect(24, 16, 360, 330, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(rect(456, 16, 320, 330, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(204, 46, "U ⊗ V 的一组基：2 × 3 = 6 个", "lbl-sm", fill="#2f3d52", size="14"))
    x0, y0, cw, ch = 106, 94, 76, 58
    for j in range(3):
        b.append(T(x0 + j * cw + cw / 2, 82, f"f_{{{j + 1}}}", "math", size="17", fill="#8b6414"))
    for i in range(2):
        b.append(T(x0 - 26, y0 + i * ch + 36, f"e_{{{i + 1}}}", "math", size="17", fill="#0b5954"))
        for j in range(3):
            x = x0 + j * cw; y = y0 + i * ch
            b.append(rect(x, y, cw, ch, 7, "chip-teal", ''))
            b.append(T(x + cw / 2, y + 36, f"e_{{{i + 1}}}⊗f_{{{j + 1}}}", "math", size="15.5", fill="#0b5954"))
    b.append(T(204, 240, "dim(U ⊗ V) = dim U · dim V", "math", size="18", fill="#142033"))
    b.append(T(204, 278, "每个站点只作用一个联合线性映射；", "small", size="12"))
    b.append(T(204, 297, "同一个站点上的腿可以一起被变换。", "small", size="12"))
    # right: simple tensor matrix
    b.append(T(616, 46, "简单张量 u ⊗ v 的系数矩阵", "lbl-sm", fill="#2f3d52", size="14"))
    cols = ["#e2f2ef", "#fbf1d7", "#fce9df"]
    rx0, ry0, rw, rh = 520, 92, 62, 48
    for j in range(3):
        b.append(T(rx0 + j * rw + rw / 2, 80, f"v_{{{j + 1}}}", "math", size="16", fill="#8b6414"))
    for i in range(2):
        b.append(T(rx0 - 24, ry0 + i * rh + 30, f"u_{{{i + 1}}}", "math", size="16", fill="#0b5954"))
        for j in range(3):
            x = rx0 + j * rw; y = ry0 + i * rh
            b.append(f'<rect x="{x}" y="{y}" width="{rw}" height="{rh}" rx="6" fill="{cols[j]}" stroke="#d9cfbb" stroke-width="1.2"/>')
            b.append(T(x + rw / 2, y + 30, f"u_{{{i + 1}}}v_{{{j + 1}}}", "math", size="14", fill="#2f3d52"))
    b.append(T(616, 226, "(u ⊗ v)_{ij} = u_i v_j", "math", size="17", fill="#142033"))
    b.append(T(616, 262, "一般张量 = 若干个简单张量之和", "small", size="12.5", fill="#b63d1c"))
    b.append(T(616, 286, "简单张量计数为 1；一般张量计数可大于 1", "small", size="11.5"))
    b.append(T(616, 316, "把矩阵拆成秩 1 项之和，就是张量分解的雏形", "small", size="11.5"))
    return wrap(800, 360, "张量积的基与简单张量", "".join(b))


# ---------------------------------------------------------------------------
# 10. Product formula bars

def fig_product_formula():
    b = []
    b.append(rect(16, 12, 808, 346, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(420, 42, "x = 12/5 的各处对数：正负恰好抵消", "lbl-sm", fill="#2f3d52", size="15"))
    left, right, top, bottom = 86, 782, 64, 292
    zero_y = 178
    scale = 55
    # gridlines
    for val in (-1.5, -1.0, -0.5, 0.5, 1.0, 1.5):
        y = zero_y - val * scale
        b.append(line(left, y, right, y, "grid"))
        b.append(T(left - 12, y + 4, f"{val:+.1f}" if val else "0", "tiny", anchor="end", size="10.5"))
    b.append(line(left, zero_y, right, zero_y, "axis"))
    b.append(T(54, 176, "ln |x|_v", "math", size="15", anchor="middle"))
    data = [
        (166, "∞", 0.875, "12/5", "teal"),
        (326, "2", -1.386, "1/4", "accent"),
        (486, "3", -1.099, "1/3", "accent"),
        (646, "5", 1.609, "5", "teal"),
    ]
    for x, place, val, absv, col in data:
        h = abs(val) * scale
        y = zero_y - h if val > 0 else zero_y
        b.append(f'<rect x="{x - 36}" y="{y:.1f}" width="72" height="{h:.1f}" rx="6" class="bar-{col}"/>')
        label_y = y - 9 if val > 0 else y + h + 18
        b.append(T(x, label_y, f"{val:+.3f}", "small", size="12", fill="#2f3d52", weight="700"))
        b.append(T(x, 304, f"位 {place}", "lbl-sm", size="12.5", fill="#142033"))
        b.append(T(x, 323, f"|x| = {absv}", "math", size="15", fill="#0b5954" if col == "teal" else "#b63d1c"))
    # sum badge
    b.append(rect(86, 54, 360, 34, 12, "fill-soft", 'stroke="#0f766e"'))
    b.append(T(266, 76, "+0.875 −1.386 −1.099 +1.609 = 0", "tiny", fill="#0b5954", size=11, weight="700"))
    b.append(T(420, 345, "无穷位给出普通大小，素数 p 位给出分母中 p 的指数：|p|_p = p⁻¹", "small", size="11.5"))
    return wrap(840, 366, "有理数 12/5 的乘积公式", "".join(b))


# ---------------------------------------------------------------------------
# 11. p-adic tree
# ---------------------------------------------------------------------------
def fig_padic_tree():
    b = []
    b.append(T(390, 27, "Z₂ 的球状邻域：每下一层，同球的两数之差多一个因子 2", "small", fill="#2f3d52", size="12.5"))
    nodes = {
        "root": (390, 54, "Z₂", "node"),
        "L1_0": (210, 132, "0 mod 2", "node"), "L1_1": (570, 132, "1 mod 2", "node-gold"),
        "L2_0": (105, 210, "0 mod 4", "node"), "L2_2": (315, 210, "2 mod 4", "node"),
        "L2_1": (465, 210, "1 mod 4", "node-gold"), "L2_3": (675, 210, "3 mod 4", "node"),
    }
    edges = [("root", "L1_0"), ("root", "L1_1"), ("L1_0", "L2_0"), ("L1_0", "L2_2"),
             ("L1_1", "L2_1"), ("L1_1", "L2_3")]
    # level 3 leaves
    leaf_specs = [("L2_0", 0, 300, "node"), ("L2_0", 4, 390, "node"),
                  ("L2_2", 2, 480, "node"), ("L2_2", 6, 570, "node"),
                  ("L2_1", 1, 660, "node-gold"), ("L2_1", 5, 750, "node"),
                  ("L2_3", 3, 840 - 80, "node"), ("L2_3", 7, 900 - 80, "node")]
    # fit 780 width: redistribute leaves from 45 to 735
    leaf_x = [48, 140, 232, 324, 416, 508, 600, 692]
    leaf_combo = [("L2_0", 0), ("L2_0", 4), ("L2_2", 2), ("L2_2", 6),
                  ("L2_1", 1), ("L2_1", 5), ("L2_3", 3), ("L2_3", 7)]
    for (parent, val), x in zip(leaf_combo, leaf_x):
        y = 290
        px, py, _, _ = nodes[parent]
        is_path = (val == 1)
        b.append(f'<line x1="{px}" y1="{py + 20}" x2="{x}" y2="{y - 16}" class="{"wire-gold" if is_path else "thinline"}" stroke-width="{2.4 if is_path else 1.3}"/>')
        b.append(rect(x - 26, y - 17, 52, 32, 10, "node-gold" if is_path else "node", ''))
        b.append(T(x, y + 5, f"{val} mod 8", "tiny", fill="#142033", size="10.5", weight="700" if is_path else "400"))
    for a, c in edges:
        x1, y1, _, _ = nodes[a]; x2, y2, _, _ = nodes[c]
        is_path = (c in ("L1_1", "L2_1"))
        b.append(f'<line x1="{x1}" y1="{y1 + 21}" x2="{x2}" y2="{y2 - 20}" class="{"wire-gold" if is_path else "thinline"}" stroke-width="{2.6 if is_path else 1.4}"/>')
    for key, (x, y, label, cls) in nodes.items():
        w = 96 if len(label) > 4 else 76
        b.append(rect(x - w / 2, y - 21, w, 42, 13, cls, ''))
        b.append(T(x, y + 5, label, "small", fill="#142033", size="12", weight="700"))
    # callout
    b.append(rect(444, 330, 300, 38, 12, "fill-warm", 'stroke="#d9cfbb"'))
    b.append(T(594, 354, "65 ≡ 1 (mod 64)：落在金色分支的更深球里", "tiny", fill="#8b6414", size="11.5", weight="700"))
    b.append(T(390, 382, "|x − y|₂ ≤ 2⁻ᵏ  当且仅当  x ≡ y (mod 2ᵏ)", "math", size="16", fill="#142033"))
    return wrap(780, 396, "Z₂ 的球状邻域树", "".join(b))


# ---------------------------------------------------------------------------
# 12. Bob's local map
# ---------------------------------------------------------------------------
def fig_bob_map():
    b = []
    b.append(rect(300, 76, 250, 180, 20, "fill-soft", 'stroke="#0f766e" stroke-width="2"'))
    b.append(T(425, 105, "Bob 的本地线性映射", "lbl-sm", fill="#0b5954", size="13.5"))
    b.append(T(425, 142, "e_i ⊗ e_j  ↦  δ_{ij} e_i", "math", size="21", fill="#142033"))
    b.append(T(425, 174, "i = j：保留共同值 i", "small", size="12.5", fill="#0b5954"))
    b.append(T(425, 196, "i ≠ j：送到零向量（该项消失）", "small", size="12.5", fill="#b63d1c"))
    b.append(T(425, 225, "映射只作用在 Bob 站点的两条腿上", "tiny", size="11"))
    # sites
    b.append(circ(110, 166, 34, "", 'fill="#fffdf8" stroke="#142033" stroke-width="2.4"'))
    b.append(T(110, 173, "Alice", "lbl-sm", size="13"))
    b.append(circ(710, 166, 34, "", 'fill="#fffdf8" stroke="#142033" stroke-width="2.4"'))
    b.append(T(710, 173, "输出", "lbl-sm", size="13"))
    b.append(circ(425, 326, 32, "", 'fill="#fffdf8" stroke="#142033" stroke-width="2.4"'))
    b.append(T(425, 333, "Carol", "lbl-sm", size="13"))
    # wires
    b.append(arrow(146, 166, 296, 166, "teal", width=2.8, head=11))
    b.append(rect(208, 148, 34, 30, 9, "chip-teal")); b.append(T(225, 169, "i", "math", size="19", fill="#0b5954"))
    b.append(arrow(425, 290, 425, 260, "accent", width=2.8, head=11))
    b.append(rect(438, 270, 34, 30, 9, "chip-accent")); b.append(T(455, 291, "j", "math", size="19", fill="#b63d1c"))
    b.append(arrow(554, 166, 672, 166, "ink", width=2.8, head=11))
    b.append(rect(594, 148, 46, 30, 9, "chip")); b.append(T(617, 169, "i", "math", size="19"))
    b.append(T(410, 58, "1 个共享比特 = 两条输入线 + Bob 站点上的“相等检查”", "lbl-sm", fill="#2f3d52", size="15"))
    b.append(T(410, 380, "写出线性映射在基向量上的像，就得到它的矩阵；这里没有用任何“全局读取”", "small"))
    return wrap(820, 396, "Bob 用本地线性映射从两条线恢复共享标签", "".join(b))


# ---------------------------------------------------------------------------
# 13. Places of Q(i)
# ---------------------------------------------------------------------------
def fig_places_qi():
    b = []
    b.append(rect(16, 14, 826, 402, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(126, 44, "Q 的位", "lbl", fill="#2f3d52", size="15"))
    b.append(T(564, 44, "K = Q(i) 的位（按 p 上方分组）", "lbl", fill="#2f3d52", size="15"))
    lines = []
    # rational places
    q_places = [(126, 84, "∞", "通常绝对值"), (126, 150, "2", ""), (126, 224, "5", ""), (126, 304, "3", "")]
    for x, y, s, sub in q_places:
        b.append(circ(x, y, 17, "", 'fill="#142033"'))
        b.append(T(x, y + 7, s, "math", fill="#fff8eb", size="19"))
        if sub:
            b.append(T(x, y + 37, sub, "tiny"))
    # K places boxes
    def pb(y, title, sub, col, h=42):
        b.append(rect(360, y - h / 2, 410, h, 12, f"fill-{col}", f'stroke="{"#315b9a" if col=="blue" else "#dd552e" if col=="accent" else "#0f766e" if col=="teal" else "#6650a4"}" stroke-width="1.6"'))
        b.append(T(376, y - 2, title, "lbl-sm", anchor="start", size="12.5", fill="#142033"))
        b.append(T(376, y + 15, sub, "small", anchor="start", size="11"))
    # over infinity
    pb(84, "一个复嵌入 v∞", "K_∞ ≅ C；局部次数 2，n_v = 2/2 = 1", "blue")
    lines += [(143, 84, 356, 84, "teal")]
    # over 2
    pb(150, "唯一素理想 (1+i)，分歧", "(2) = unit·(1+i)²；e = 2, f = 1；n_v = 2/2 = 1", "accent")
    lines += [(143, 150, 356, 150, "accent")]
    # over 5: two
    pb(202, "(2+i)，分裂", "e = 1, f = 1；局部次数 1；n_v = 1/2", "teal", 38)
    pb(248, "(2−i)，分裂", "e = 1, f = 1；局部次数 1；n_v = 1/2", "teal", 38)
    lines += [(143, 222, 196, 202, "teal"), (196, 202, 356, 202, "teal"), (143, 226, 196, 248, "teal"), (196, 248, 356, 248, "teal")]
    # over 3
    pb(318, "唯一素理想 (3)，惰性", "e = 1, f = 2；局部次数 2；n_v = 2/2 = 1", "violet")
    lines += [(143, 304, 356, 318, "violet")]
    for x1, y1, x2, y2, col in lines:
        b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="wire-{col}" stroke-width="2" opacity=".65"/>')
    b.append(T(430, 366, "n_v = [K_v : Q_{v₀}] / [K : Q]（局部次数 ÷ 总次数）", "small", size="12"))
    b.append(T(430, 388, "乘积公式：对每个 x ∈ Kˣ，∑_v n_v ln |x|_v = 0", "small", size="12", fill="#0b5954", weight="700"))
    b.append(T(430, 406, "颜色：蓝=无穷位；橙=分歧；绿=分裂；紫=惰性", "tiny", size="10.5"))
    return wrap(860, 430, "Q 与 Q(i) 的位和权重", "".join(b))


# ---------------------------------------------------------------------------
# 14. Norm product formula flow
# ---------------------------------------------------------------------------
def fig_norm_product_formula():
    b = []
    b.append(rect(20, 14, 780, 316, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(410, 44, "数域乘积公式的证明骨架：按 Q 的位分组", "lbl-sm", fill="#2f3d52", size="15"))
    # bottom source
    b.append(rect(290, 272, 240, 40, 12, "", 'fill="#142033"'))
    b.append(T(410, 298, "x ∈ Kˣ（非零）", "lbl-sm", fill="#fff8eb", size="13"))
    # group boxes
    groups = [(38, "v | ∞", "∑_{v|∞} n_v ln|x|_v", "(1/[K:Q]) ln|N(x)|_∞"),
              (296, "v | p", "∑_{v|p} n_v ln|x|_v", "(1/[K:Q]) ln|N(x)|_p"),
              (554, "v | q", "∑_{v|q} n_v ln|x|_v", "(1/[K:Q]) ln|N(x)|_q")]
    for x, title, lhs, rhs in groups:
        b.append(rect(x, 86, 214, 126, 14, "fill-soft", 'stroke="#0f766e"'))
        b.append(T(x + 107, 113, title, "math", size="19", fill="#0b5954"))
        b.append(T(x + 107, 146, lhs, "math", size="15", fill="#142033"))
        b.append(T(x + 107, 168, "=", "small", size="13"))
        b.append(T(x + 107, 192, rhs, "math", size="13.5", fill="#b63d1c"))
        b.append(arrow(x + 107, 272, x + 107, 218, "teal", width=1.8, head=9))
    # top target
    b.append(rect(140, 232, 540, 0, 0, "", ''))
    b.append(rect(80, 56, 660, 0, 0, "", ''))
    b.append(rect(140, 12, 540, 0, 0, "", ''))
    b.append(T(410, 68, "代入 Q 上的乘积公式：∑_{v₀} ln|N(x)|_{v₀} = 0 ⇒ ∑_{w∈Ωₖ} n_w ln|x|_w = 0", "small", fill="#b63d1c", size="12", weight="700"))
    return wrap(820, 342, "数域上的乘积公式：把局部贡献打包成范数", "".join(b))


# ---------------------------------------------------------------------------
# 15. Mean width interactive widget
# ---------------------------------------------------------------------------
def mean_width_widget():
    body = '''
<div class="widget-controls">
  <label>投影方向 <span style="font-family:Georgia,serif;font-style:italic;">θ</span>
    <input type="range" id="mw-angle" min="0" max="180" value="35" step="1" aria-label="投影方向角度">
  </label>
  <span class="readout-pill">θ = <b id="mw-angle-out">35°</b></span>
</div>
<div class="widget-svg">
  <svg id="mw-svg" class="sfig" viewBox="0 0 720 370" role="img" aria-label="旋转凸多边形并观察投影宽度"></svg>
</div>
<div class="widget-readout" id="mw-readout" aria-live="polite"></div>
<p class="widget-hint">拖动滑块改变方向。金色轴是单位向量 u(θ)（即正文的 u_θ=(cosθ,sinθ)）；两条橙色虚线是多边形在 u(θ) 方向上的最小/最大支撑线，它们之间的垂直距离就是投影宽度 w(θ)。对 θ 取平均再乘 π/2，结果应等于半周长。</p>
'''
    return body


# ---------------------------------------------------------------------------
# 16. Gaussian cut integral
# ---------------------------------------------------------------------------
def fig_cut_integral():
    b = []
    b.append(rect(16, 14, 768, 356, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    # left triangle
    A, B, C = (66, 280), (326, 280), (196, 94)
    b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="rgba(15,118,110,.08)" stroke="#0f766e" stroke-width="2.4"/>')
    # parallel cut lines direction n (up-right ~ 62 deg)
    ang = math.radians(62)
    nx, ny = math.cos(ang), -math.sin(ang)  # in SVG coords
    tx, ty = -ny, nx  # along line
    cx, cy = 200, 196
    b.append(f'<defs><clipPath id="triClip"><polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}"/></clipPath></defs>')
    for off in (-112, -76, -40, -4, 32, 68, 104):
        px, py = cx + nx * off, cy + ny * off
        x1, y1 = px - tx * 170, py - ty * 170
        x2, y2 = px + tx * 170, py + ty * 170
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="thinline" clip-path="url(#triClip)" stroke-dasharray="4 5"/>')
    # support lines approximate
    # min at A or B, max at C; draw through C and B
    for (px, py, col) in [(C[0], C[1], "accent"), (B[0] - 6, B[1] + 14, "accent")]:
        b.append(f'<line x1="{px - tx * 120:.1f}" y1="{py - ty * 120:.1f}" x2="{px + tx * 120:.1f}" y2="{py + ty * 120:.1f}" class="wire-{col}" stroke-width="2" stroke-dasharray="7 5" opacity=".8"/>')
    b.append(arrow(54, 150, 116, 42, "gold", width=2.2, head=10))
    b.append(T(126, 44, "u(θ)", "math", size="17", fill="#8b6414"))
    b.append(T(196, 322, "方向 θ 的平行切割", "lbl-sm", fill="#2f3d52", size="13"))
    b.append(T(196, 344, "支撑线间距 = 投影宽度 w(θ)", "small"))
    # right graph
    gx, gy, gw, gh = 456, 86, 280, 170
    b.append(line(gx, gy + gh, gx + gw + 8, gy + gh, "axis"))
    b.append(line(gx, gy, gx, gy + gh, "axis"))
    b.append(T(gx + gw / 2, gy - 14, "阈值 t 变化时，切出来的秩", "small", fill="#2f3d52", size="12"))
    # plateau
    px1, px2 = gx + 68, gx + 196
    py = gy + 52
    b.append(f'<rect x="{px1}" y="{py}" width="{px2 - px1}" height="{gy + gh - py}" fill="rgba(221,85,46,.14)"/>')
    b.append(f'<path d="M {gx} {gy + gh} L {px1} {gy + gh} L {px1} {py} L {px2} {py} L {px2} {gy + gh} L {gx + gw} {gy + gh}" fill="none" stroke="#dd552e" stroke-width="2.6"/>')
    b.append(line(px1, py, px1, gy + gh, "thinline", 'stroke-dasharray="4 4"'))
    b.append(line(px2, py, px2, gy + gh, "thinline", 'stroke-dasharray="4 4"'))
    b.append(T((px1 + px2) / 2, gy + gh + 20, "宽度 w(θ)", "small", fill="#b63d1c", size="11.5"))
    b.append(T(px1 - 8, gy + 26, "log₂ d", "math", size="14", anchor="end", fill="#8b6414"))
    b.append(T(gx + 22, gy + 26, "0", "small", size="11"))
    b.append(T(gx + gw / 2, gy + gh + 44, "对 t 积分（曲线下面积）= w(θ) · log₂ d", "small", size="11.5"))
    b.append(T(420, 362, "再对 θ 平均并乘 π/2：log₂ d 的系数就是 W(S)", "small", fill="#0b5954", size="11.5", weight="700"))
    return wrap(800, 384, "高斯切割公式：积分对数秩恢复宽度", "".join(b))


# ---------------------------------------------------------------------------
# 17. Two prices
# ---------------------------------------------------------------------------
def fig_two_prices():
    b = []
    b.append(rect(18, 14, 744, 322, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(390, 44, "单位等边三角形、每处 1 比特（d = 2）时的成本比较", "lbl-sm", fill="#2f3d52", size="14"))
    base = 240; maxh = 170; scale = maxh / 3.2
    b.append(line(86, base, 730, base, "axis"))
    for v in (1.5, 2, 3):
        y = base - v * scale
        b.append(line(86, y, 730, y, "grid"))
        b.append(T(74, y + 4, str(v), "tiny", anchor="end"))
    bars = [
        (180, 1.5, "bar-teal", "共享标签", "几何价格 = 3/2", "长串渐近最优"),
        (400, 2.0, "bar-gold", "两线协议", "单次用 2 比特", "成功率 1/2；长串可趋近 3/2"),
        (620, 3.0, "bar-accent", "三条独立边", "3 比特", "三个独立二值标签"),
    ]
    for x, v, cls, title, val, sub in bars:
        h = v * scale
        b.append(f'<rect x="{x - 58}" y="{base - h:.1f}" width="116" height="{h:.1f}" rx="8" class="{cls}"/>')
        b.append(T(x, base - h - 10, val, "small", size="12", fill="#142033", weight="700"))
        b.append(T(x, base + 24, title, "lbl-sm", size="12.5"))
        b.append(T(x, base + 42, sub, "tiny", size="10.5"))
    # dashed lower bound
    y15 = base - 1.5 * scale
    b.append(line(112, y15, 720, y15, "wire-teal dash", 'stroke-width="1.5" opacity=".7"'))
    b.append(T(390, 318, "下界 3/2 = 1.5 不依赖协议；任何长串构造都不可能把每个共享比特压到 1.5 以下", "small", size="11.5", fill="#0b5954"))
    return wrap(780, 352, "共享标签、两线协议与独立边的成本", "".join(b))


# ---------------------------------------------------------------------------
# 18. Cut ranks on square
# ---------------------------------------------------------------------------
def fig_cut_ranks_square():
    b = []
    b.append(rect(18, 14, 744, 332, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    # square
    x0, y0, s = 100, 80, 240
    b.append(rect(x0, y0, s, s, 2, "fill-warm", 'stroke="#142033" stroke-width="2.5"'))
    b.append(line(x0 + s / 2, y0 - 22, x0 + s / 2, y0 + s + 22, "wire-teal dash", 'stroke-width="1.8"'))
    b.append(line(x0 - 22, y0 + s / 2, x0 + s + 22, y0 + s / 2, "wire-accent dash", 'stroke-width="1.8"'))
    b.append(T(x0 + s / 2 + 42, y0 - 14, "竖直切", "small", fill="#0b5954", size="11.5"))
    b.append(T(x0 - 16, y0 + s / 2 - 12, "水平切", "small", fill="#b63d1c", size="11.5"))
    # horizontal wire U and vertical wire V
    b.append(line(60, 162, 380, 162, "wire-teal", 'stroke-width="3.4" opacity=".9"'))
    b.append(T(58, 153, "U", "math", size="17", anchor="end", fill="#0b5954"))
    b.append(line(350, 48, 350, 356, "wire-accent", 'stroke-width="3.4" opacity=".9"'))
    b.append(T(361, 50, "V", "math", size="17", anchor="start", fill="#b63d1c"))
    for (x, y) in [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]:
        b.append(circ(x, y, 5.5, "dot"))
    # right table
    b.append(rect(430, 62, 304, 240, 16, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(582, 92, "两条线的“切秩向量”", "lbl-sm", fill="#2f3d52", size="13.5"))
    b.append(T(502, 128, "线", "small", size="11.5")); b.append(T(600, 128, "竖直切", "small", size="11.5")); b.append(T(690, 128, "水平切", "small", size="11.5"))
    b.append(line(452, 140, 712, 140, "grid"))
    b.append(T(502, 174, "U（横）", "math", size="17", fill="#0b5954")); b.append(T(600, 174, "2", "math", size="19")); b.append(T(690, 174, "1", "math", size="19"))
    b.append(line(452, 190, 712, 190, "grid"))
    b.append(T(502, 226, "V（竖）", "math", size="17", fill="#b63d1c")); b.append(T(600, 226, "1", "math", size="19")); b.append(T(690, 226, "2", "math", size="19"))
    b.append(T(582, 274, "只看一个切，会漏掉整体结构", "small", fill="#b63d1c", size="11.5"))
    b.append(T(390, 338, "所有切割都要一起看，而且要能对“直和”相加：这正是谱点要满足的规则", "small", size="11.5", fill="#2f3d52"))
    return wrap(780, 360, "正方形上横竖两条线的切秩", "".join(b))


# ---------------------------------------------------------------------------
# 19. Two errors
# ---------------------------------------------------------------------------
def fig_two_errors():
    b = []
    b.append(rect(18, 14, 824, 362, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(430, 44, "一个目标 Y 同时允许两种误差：细格 Z、粗格 G、小残差 L", "lbl-sm", fill="#2f3d52", size="14.5"))
    panels = [
        (34, "Z：b 位二进小数", "落在细格 2^(−b) ℤ 上", "teal", "fine"),
        (300, "G：2^q 的整数倍", "落在粗格 2^q ℤ 上，可非常大", "accent", "coarse"),
        (566, "L：欧氏范数小", "可任意小，可破坏整除性", "gold", "small"),
    ]
    for x, title, sub, col, kind in panels:
        b.append(rect(x, 74, 240, 220, 16, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
        b.append(T(x + 120, 102, title, "lbl-sm", fill="#142033", size="13"))
        b.append(T(x + 120, 122, sub, "small", size="11"))
        y = 190
        b.append(line(x + 22, y, x + 218, y, "axis"))
        if kind == "fine":
            for k in range(0, 17):
                xx = x + 24 + k * 12
                b.append(line(xx, y - 5, xx, y + 5, "axis"))
            b.append(line(x + 122, y - 34, x + 122, y + 30, "wire-teal", 'stroke-width="1.8"'))
            b.append(circ(x + 122, y - 34, 6, "dot-teal")); b.append(T(x + 137, y - 40, "Z", "math", size="16", fill="#0b5954", anchor="start"))
            b.append(T(x + 120, 242, "细格间隔 2^{−b}", "tiny", size="10.5"))
        elif kind == "coarse":
            for k, lab in enumerate(["0", "2^q", "2·2^q", "3·2^q"]):
                xx = x + 48 + k * 48
                b.append(line(xx, y - 6, xx, y + 6, "axis"))
                b.append(T(xx, y + 24, lab, "tiny", size="10.5"))
            b.append(circ(x + 144, y - 30, 7, "dot-accent")); b.append(T(x + 158, y - 36, "G", "math", size="16", fill="#b63d1c", anchor="start"))
            b.append(T(x + 120, 242, "粗格间隔 2^q", "tiny", size="10.5"))
        else:
            for k in range(0, 9):
                xx = x + 26 + k * 23.5
                b.append(line(xx, y - 4, xx, y + 4, "grid"))
            b.append(circ(x + 132, y, 6, "dot-gold")); b.append(T(x + 144, y - 7, "Y", "math", size="16", fill="#8b6414", anchor="start"))
            b.append(arrow(x + 138, y + 2, x + 88, y + 20, "gold", width=1.8, head=8))
            b.append(T(x + 78, y + 40, "L 很小", "small", size="11", fill="#8b6414"))
            b.append(T(x + 120, 242, "范数误差 ε = ‖L‖_F / ‖Y‖_F", "tiny", size="10.5"))
    b.append(rect(208, 314, 444, 44, 14, "", 'fill="#142033"'))
    b.append(T(430, 343, "Y  =  Z  +  G  +  L", "math", size="23", fill="#fff8eb"))
    return wrap(860, 390, "两种误差：细格 Z、粗格 G 与小残差 L", "".join(b))


# ---------------------------------------------------------------------------
# 20. Rank proof diagram
# ---------------------------------------------------------------------------
def fig_rank_proof():
    b = []
    b.append(rect(18, 14, 784, 356, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(410, 44, "秩界证明的夹逼结构：一个子式 D 的上下界", "lbl-sm", fill="#2f3d52", size="14.5"))
    # left matrix block
    b.append(rect(40, 78, 296, 232, 14, "fill-soft", 'stroke="#0f766e" stroke-width="1.8"'))
    b.append(T(188, 102, "B = I_r − E₀ = Z₀ + G₀", "math", size="18", fill="#142033"))
    b.append(rect(66, 122, 244, 166, 4, "", 'fill="#fffdf8" stroke="#cfc5b2"'))
    b.append(rect(112, 154, 132, 104, 0, "fill-warm", 'stroke="#dd552e" stroke-width="2.4" stroke-dasharray="7 4"'))
    b.append(T(178, 200, "D", "math", size="34", fill="#b63d1c"))
    b.append(T(178, 226, "s × s 非零子式", "small", size="11"))
    for k in range(1, 4):
        b.append(line(66, 122 + k * 41.5, 310, 122 + k * 41.5, "grid"))
        b.append(line(66 + k * 61, 122, 66 + k * 61, 288, "grid"))
    b.append(T(188, 302, "先证明 s = rank B ≥ (1−ε²) r", "tiny", size="10.5"))
    # right upper/lower bounds
    b.append(rect(390, 72, 384, 112, 14, "fill-warm", 'stroke="#c88b16" stroke-width="1.5"'))
    b.append(T(582, 96, "下界：把 D 按行展开", "lbl-sm", fill="#8b6414", size="12.5"))
    b.append(T(582, 126, "Z 行贡献 2^{−b}，G 行贡献 2^q", "small", size="11.5"))
    b.append(T(582, 155, "|D| ≥ 2^{q(s−R) − bR}", "math", size=19, fill="#142033"))
    b.append(T(582, 174, "（若 Z 的部分秩为 R）", "tiny", size="10.5"))
    b.append(rect(390, 200, 384, 112, 14, "fill-soft", 'stroke="#0f766e" stroke-width="1.5"'))
    b.append(T(582, 224, "上界：奇异值乘积", "lbl-sm", fill="#0b5954", size="12.5"))
    b.append(T(582, 254, "s 个奇异值的均方根，再取 s 次方", "small", size="11.5"))
    b.append(T(582, 283, "|D| ≤ (1 + ε√(r/s))^{s}", "math", size="19", fill="#142033"))
    # comparison
    b.append(T(388, 193, "≤", "math", size="26", fill="#dd552e"))
    b.append(arrow(254, 232, 384, 128, "accent", dash=True, width=1.8, head=9))
    b.append(T(410, 350, "比较两界 ⇒ R ≥ (1−ε²) r · (q − log₂(1 + ε/√(1−ε²))) / (q + b)", "small", size="11.5", fill="#2f3d52", weight="700"))
    return wrap(820, 382, "两个误差下秩界的证明夹逼图", "".join(b))


# ---------------------------------------------------------------------------
# 21. Spectral box
# ---------------------------------------------------------------------------
def fig_spectral_box():
    b = []
    b.append(rect(16, 14, 788, 336, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    cols, rows = 11, 5
    cw, ch = 48, 42
    ox, oy = 122, 82
    for r in range(rows):
        for c in range(cols):
            x = ox + c * cw; y = oy + r * ch
            boundary = (r == 0 or r == rows - 1 or c == 0 or c == cols - 1)
            cls = "chip-teal" if boundary else ("chip-gold" if (c + r) % 4 == 0 else "chip")
            b.append(rect(x + 2, y + 2, cw - 4, ch - 4, 6, cls, ''))
            if boundary and (r + c) % 3 == 0:
                b.append(circ(x + cw / 2, y + ch / 2, 3.2, "dot-accent"))
    # labels
    b.append(T(385, 58, "把 Y^{⊗n} 复制很多份，铺成一个二维“格点盒”", "lbl-sm", fill="#2f3d52", size="14"))
    b.append(T(385, 324, "边界（青色）承担外部比特；内部（浅色）用比较 / 压缩消去", "small", size="11.5"))
    b.append(arrow(86, 176, 34, 176, "accent", width=2, head=9))
    b.append(T(74, 160, "外部", "small", size="11", anchor="end", fill="#b63d1c"))
    b.append(T(74, 198, "数据", "small", size="11", anchor="end", fill="#b63d1c"))
    # boundary marker
    b.append(rect(666, 96, 112, 80, 14, "fill-warm", 'stroke="#d9cfbb"'))
    b.append(T(722, 122, "边界 / 体积", "small", size="11.5", fill="#2f3d52", weight="700"))
    b.append(T(722, 146, "→ 0", "math", size="22", fill="#b63d1c"))
    b.append(T(722, 164, "误差随之消失", "tiny", size="10.5"))
    b.append(arrow(662, 150, 640, 180, "accent", dash=True, width=1.6, head=8))
    return wrap(820, 362, "谱格点盒：内部压缩与边界数据", "".join(b))


# ---------------------------------------------------------------------------
# 22. Error budget
# ---------------------------------------------------------------------------
def fig_error_budget():
    b = []
    b.append(rect(18, 14, 784, 334, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(410, 46, "长串极限下的误差预算（单位三角形，d = 2）", "lbl-sm", fill="#2f3d52", size="14.5"))
    x0, x1, y, h = 44, 776, 100, 56
    segs = [(0.79, "bar-teal", "仍保留：≥ 3n/2 − o(n)"),
            (0.09, "bar-gold", "分支选择 Δ log₂ m = o(n)"),
            (0.07, "bar-accent", "范数误差 α 项 → 0"),
            (0.05, "bar-blue", "整除误差 β 项 → 0")]
    x = x0
    for frac, cls, lab in segs:
        w = (x1 - x0) * frac
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="5" class="{cls}"/>')
        x += w
    b.append(T(300, 134, "≥ 3n/2 − o(n)", "lbl", fill="#fff8eb", size="15", weight="700"))
    b.append(T(410, 186, "为什么误差不会吞掉主项？", "lbl-sm", fill="#142033", size="13"))
    bullets = [
        "分支数 m = 2^{o(n)}：log₂ m = o(n)，平摊到 n 个拷贝后消失。",
        "小数位与整除位满足 b_n / q_n → 0：β = b/(b+q) → 0。",
        "相对范数误差 ‖L_n‖_F / ‖Y‖_F^n → 0：α = log₂(1 + 3ε_n) → 0。",
    ]
    for i, s in enumerate(bullets):
        b.append(circ(64, 217 + i * 30, 8, "dot-teal"))
        b.append(T(64, 221 + i * 30, str(i + 1), "tiny", fill="#fffdf8", size="10", weight="700"))
        b.append(T(82, 222 + i * 30, s, "small", anchor="start", fill="#2f3d52", size="12"))
    b.append(T(410, 326, "结论：某个分支的线成本 ≥ n·w(Y) − o(n)；对单位三角形，w(Y)=3/2", "small", fill="#0b5954", size="11.5", weight="700"))
    return wrap(820, 360, "长串极限下的误差预算", "".join(b))


# ---------------------------------------------------------------------------
# 23. Adelic gap
# ---------------------------------------------------------------------------
def fig_adelic_gap():
    b = []
    b.append(rect(18, 14, 824, 360, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(430, 44, "每个位上的比较间隙 g_v，被高度 h_F(T) 加权控制", "lbl-sm", fill="#2f3d52", size="14.5"))
    base = 292
    b.append(line(70, base, 784, base, "axis"))
    # legend
    b.append(rect(66, 62, 15, 15, 3, "", 'fill="#fffdf8" stroke="#142033" stroke-width="1.6"'))
    b.append(T(88, 75, "H(T) + λ ln F_v(T)", "small", anchor="start", size="10.5"))
    b.append(rect(238, 62, 15, 15, 3, "bar-teal", ''))
    b.append(T(260, 75, "局部价格 P_v(T)", "small", anchor="start", size="10.5"))
    b.append(rect(390, 62, 15, 15, 3, "bar-accent", ''))
    b.append(T(412, 75, "期望间隙 g_v = 上界 − P_v ≥ 0", "small", anchor="start", size="10.5"))
    data = [
        (166, "v = ∞", 172, 116, "n_∞", "粗线：上界；内柱：P_v"),
        (324, "v | 2", 148, 104, "n_v", ""),
        (482, "v | 5", 136, 108, "n_w", ""),
        (640, "v | 3", 110, 88, "n_u", ""),
    ]
    for x, place, h_out, h_in, weight, _ in data:
        y_out = base - h_out; y_in = base - h_in
        b.append(rect(x - 42, y_out, 84, h_out, 7, "", 'fill="#fffdf8" stroke="#142033" stroke-width="1.8"'))
        b.append(rect(x - 34, y_in, 68, h_in, 5, "bar-teal", ''))
        gap_y = y_out; gap_h = h_in - h_out
        # draw gap segment overlay accent at top of inner bar region
        b.append(rect(x - 34, y_in, 68, max(4, gap_h * 0.55), 3, "bar-accent", 'opacity=".82"'))
        b.append(T(x, 316, place, "math", size="17", fill="#142033"))
        b.append(T(x, 337, "权重 " + weight, "small", size="11"))
    # right summary box
    b.append(rect(690, 86, 142, 126, 14, "fill-warm", 'stroke="#d9cfbb"'))
    b.append(T(761, 114, "加权求和", "small", size="11.5", fill="#2f3d52", weight="700"))
    b.append(T(761, 146, "∑_v n_v E[g_v]", "math", size="14", fill="#142033"))
    b.append(T(761, 172, "≤ λ h_F(T)", "math", size="17", fill="#b63d1c"))
    b.append(T(761, 196, "示意图；高度含 ln", "tiny", size="9.5"))
    b.append(T(430, 366, "标量情形 g_v ≡ 0，总间隙为 0：乘积公式正是这一比较的等号特例", "small", size="11.5", fill="#0b5954", weight="700"))
    return wrap(860, 388, "Adelic 比较的局部间隙与高度界", "".join(b))


# ---------------------------------------------------------------------------
# 24. diag(1,p^m)
# ---------------------------------------------------------------------------
def fig_diag_pm():
    b = []
    b.append(rect(18, 14, 784, 342, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    # left matrix flow
    b.append(T(190, 50, "整数矩阵 diag(1, pᵐ)", "lbl-sm", fill="#2f3d52", size="14"))
    b.append(T(86, 102, "[", "math", size="74", fill="#142033"))
    b.append(T(294, 102, "]", "math", size="74", fill="#142033"))
    b.append(T(190, 84, "1", "math", size="23")); b.append(T(190, 124, "pᵐ", "math", size="23"))
    b.append(T(190, 156, "Q 上秩 = 2，几何价格 H = ln 2", "small", size="11.5"))
    b.append(arrow(190, 176, 190, 226, "accent", width=2.4, head=10))
    b.append(T(214, 206, "模 p 约化", "small", anchor="start", size="11.5", fill="#b63d1c"))
    b.append(T(86, 292, "[", "math", size="74", fill="#142033"))
    b.append(T(294, 292, "]", "math", size="74", fill="#142033"))
    b.append(T(190, 274, "1", "math", size="23")); b.append(T(190, 314, "0", "math", size="23", fill="#b63d1c"))
    b.append(T(190, 344, "F_p 上秩 = 1，但矩阵元素互素", "small", size="11.5", fill="#b63d1c"))
    # right graph
    gx, gy, gw, gh = 400, 92, 360, 190
    b.append(line(gx, gy + gh, gx + gw + 10, gy + gh, "axis"))
    b.append(line(gx, gy, gx, gy + gh, "axis"))
    b.append(T(gx + gw / 2, gy - 18, "p = 2，λ = 1：p 处的间隙随 m 严格增大", "small", size="11.5", fill="#2f3d52"))
    b.append(T(gx + gw / 2, gy + gh + 34, "m（p 的指数）", "small", size="11.5"))
    b.append(T(gx - 14, gy + 12, "ln 2", "small", anchor="end", size="11"))
    b.append(T(gx - 14, gy + gh, "0", "small", anchor="end", size="11"))
    b.append(line(gx, gy, gx + gw, gy, "thinline", 'stroke-dasharray="5 5"'))
    def yv(g):  # g normalized fraction of ln2 -> pixels
        return gy + gh - g * gh
    # curve points for m from 0 to 12
    pts = []
    for k in range(0, 121):
        m = k / 10
        g = 1 - math.log2(1 + 2 ** (-m))
        x = gx + (m / 12) * gw
        pts.append(f"{x:.1f},{yv(g):.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#0b5954" stroke-width="3" stroke-linecap="round"/>')
    for m in (0, 1, 2, 4, 8, 12):
        x = gx + (m / 12) * gw
        b.append(line(x, gy + gh, x, gy + gh + 6, "axis"))
        b.append(T(x, gy + gh + 20, str(m), "small", size="10.5"))
    # point m=1
    x1 = gx + (1 / 12) * gw; g1 = 1 - math.log2(1 + 2 ** (-1))
    b.append(circ(x1, yv(g1), 6, "dot-accent"))
    b.append(T(x1 + 12, yv(g1) - 12, "m=1：ln(4/3)", "small", anchor="start", size="11", fill="#b63d1c", weight="700"))
    b.append(T(612, 168, "g_2(m) = ln 2 − ln(1 + 2⁻ᵐ)", "math", size="17", fill="#142033"))
    b.append(T(612, 198, "即使 m 变化时模 p 秩始终为 1，", "small", size="11.5"))
    b.append(T(612, 218, "局部比较间隙仍能区分 m。", "small", size="11.5"))
    return wrap(820, 370, "diag(1,p^m) 的局部间隙", "".join(b))


# ---------------------------------------------------------------------------
# 25. Theoretical stack
# ---------------------------------------------------------------------------
def fig_theory_stack():
    b = []
    b.append(rect(16, 14, 788, 326, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    layers = [
        (42, "顶：算术 / Hodge 应用", "Adelic comparison（2026-12-11/14）· Hodge 滤过上的位移比较（预印本声称）", "fill-accent", "#dd552e"),
        (118, "第二层：两种误差的稳定性", "Y = Z + G + L；平面谱函数、谱平坦空间、长串线成本下界", "fill-soft", "#0f766e"),
        (194, "第一层：欧氏张量几何", "放置张量；W(S) = 凸包归一化均宽；w(Y) = Σ W(I_ν) log₂ d_ν", "fill-warm", "#c88b16"),
        (270, "地基：标准数学（已发展数十年至百年）", "线性代数 · 张量积 · 熵 · 凸几何 · 赋值与乘积公式 · Strassen 渐近谱 · Hodge 理论", "fill-violet", "#6650a4"),
    ]
    for y, title, sub, cls, col in layers:
        b.append(rect(40, y, 740, 62, 15, cls, f'stroke="{col}" stroke-width="1.5"'))
        b.append(T(410, y + 25, title, "lbl-sm", fill="#142033", size="13.5"))
        b.append(T(410, y + 46, sub, "small", size="11.5"))
    for y in (104, 180, 256):
        b.append(arrow(410, y + 14, 410, y - 3, "ink", width=2, head=8))
    b.append(T(410, 356, "越往上越新、越依赖预印本；越往下越是可独立核验的标准知识", "small", size="11.5", fill="#2f3d52"))
    return wrap(820, 374, "算术张量几何的理论层次", "".join(b))


# ---------------------------------------------------------------------------
# 26. Hodge flag transport
# ---------------------------------------------------------------------------
def fig_hodge_flag():
    b = []
    b.append(rect(18, 14, 784, 342, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(410, 44, "两个嵌入处编码同一个 Hodge 滤过，再比较平方位移", "lbl-sm", fill="#2f3d52", size="14.5"))
    def flag(cx, title, sub):
        widths = [236, 176, 112, 58]
        ys = [86, 136, 186, 236]
        labels = ["F⁰", "F¹", "F²", "0"]
        cols = ["fill-blue", "fill-soft", "fill-warm", "fill-violet"]
        b.append(T(cx, 76, title, "small", size="11.5", fill="#2f3d52", weight="700"))
        for w, y, lab, cls in zip(widths, ys, labels, cols):
            b.append(rect(cx - w / 2, y, w, 34, 9, cls, 'stroke="#315b9a" stroke-width="1.5"'))
            b.append(T(cx, y + 22, lab, "math", size="17", fill="#142033"))
        b.append(T(cx, 300, sub, "small", size="11"))
    flag(176, "嵌入 σ₁ 处的 V_C", "V_C ⊃ … ⊃ F^p ⊃ F^{p+1} ⊃ … ⊃ 0")
    flag(644, "嵌入 σ₂ 处的 V_C", "沿路径解析延拓；用整数格坐标的二进制位编码")
    # middle transport
    b.append(rect(347, 118, 126, 96, 14, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(arrow(402, 212, 402, 138, "teal", width=2.2, head=9))
    b.append(T(410, 150, "同一有限格", "small", size="11", fill="#0b5954", weight="700"))
    b.append(T(410, 172, "二进制编码", "small", size="11", fill="#0b5954"))
    b.append(T(410, 194, "+ 传输估计", "small", size="11", fill="#0b5954"))
    b.append(arrow(326, 164, 366, 164, "muted", width=1.8, head=8))
    b.append(arrow(454, 164, 494, 164, "muted", width=1.8, head=8))
    b.append(T(410, 330, "在高度界与测试族假设下：可选同一对嵌入，使有限多个测试在两个嵌入处的归一化平方位移趋于一致。", "small", size="11.5", fill="#2f3d52"))
    b.append(T(410, 348, "（Adelic paper, Theorem H.1 的概览；这里不展开 100 多页的构造）", "tiny", size="10.5"))
    return wrap(820, 370, "Hodge 滤过的二进制编码与跨嵌入比较", "".join(b))


# ---------------------------------------------------------------------------
# 27. Paper architecture
# ---------------------------------------------------------------------------
def fig_paper_architecture():
    b = []
    b.append(rect(16, 12, 868, 520, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    boxes = [
        (26, 34, 262, 104, "Part I · 秩界与谱点 (§2–4)", "两误差下的切秩下界；", "谱点距离；复制可读标签", "fill-soft", "#0f766e"),
        (316, 34, 262, 104, "Part II · 模比较与格点盒 (§5–8)", "模 2^q 比较；欧氏平坦空间；", "边界数据；双误差界", "fill-warm", "#c88b16"),
        (606, 34, 262, 104, "Part III · 模谱平坦空间 (§9–15)", "对维数归纳；内部线压缩；", "标签置换路由；迭代", "fill-violet", "#6650a4"),
    ]
    for x, y, w, h, title, line1, line2, cls, col in boxes:
        b.append(rect(x, y, w, h, 15, cls, f'stroke="{col}" stroke-width="1.6"'))
        b.append(T(x + w / 2, y + 28, title, "lbl-sm", fill="#142033", size="12.5"))
        b.append(T(x + w / 2, y + 54, line1, "tiny", size="10.5"))
        b.append(T(x + w / 2, y + 73, line2, "tiny", size="10.5"))
        b.append(T(x + w / 2, y + 92, "→ 通过域迹/迹论证服务于 Part IV" if x < 100 else ("→ 输出边界压缩估计" if x < 500 else "→ 证明所需维数存在"), "tiny", size="10", fill=col))
    # arrow down to theorem
    b.append(arrow(447, 140, 447, 180, "ink", width=2.4, head=10))
    b.append(rect(150, 184, 600, 82, 16, "", 'fill="#142033"'))
    b.append(T(450, 214, "Theorem 1.1 · 平面谱函数与双误差界", "lbl", fill="#fff8eb", size="15"))
    b.append(T(450, 240, "Y = Z + G + L  ⇒  (1−α−β)(P(Y)−P(Z)) ≤ (α+β) diam(S) log₂ D_Y + Δ(S) log₂ 3", "small", fill="#dfe9e7", size="11"))
    b.append(T(450, 257, "Corollary 1.2：长串幂 Y^{⊗n} 的某个分支成本 ≥ n·w(Y) − o(n)", "small", fill="#f6c56b", size="11"))
    # Part IV and Adelic
    b.append(arrow(310, 266, 250, 316, "accent", width=2.2, head=9))
    b.append(arrow(580, 266, 642, 316, "teal", width=2.2, head=9))
    b.append(rect(26, 320, 330, 112, 15, "fill-soft", 'stroke="#0f766e" stroke-width="1.6"'))
    b.append(T(191, 348, "Part IV · 数域上的转移 (§16–17)", "lbl-sm", fill="#142033", size="12.5"))
    b.append(T(191, 374, "域迹 + 受控乘子；多项式证书；", "tiny", size="10.5"))
    b.append(T(191, 393, "双误差转移定理 16.4 / 16.7；", "tiny", size="10.5"))
    b.append(T(191, 412, "矩阵乘法的谱界（§17）", "tiny", size="10.5"))
    b.append(rect(494, 320, 360, 112, 15, "fill-accent", 'stroke="#dd552e" stroke-width="1.6"'))
    b.append(T(674, 348, "Adelic comparison · Theorem A.1", "lbl-sm", fill="#142033", size="12.5"))
    b.append(T(674, 374, "几何泛函 H + 各处的局部泛函分布 P_v", "tiny", size="10.5"))
    b.append(T(674, 393, "P_v(T) ≤ H(T) + λ ln F_v(T)", "tiny", size="10.5", weight="700"))
    b.append(T(674, 412, "∑ n_v (E P_v(T) − H(T)) ≥ 0  ⇒  间隙 ≤ λ h_F(T)", "tiny", size="10.5", weight="700"))
    b.append(arrow(191, 432, 191, 462, "muted", width=1.8, head=8, dash=True))
    b.append(arrow(356, 378, 490, 378, "accent", width=2.2, head=9))
    b.append(rect(140, 466, 600, 48, 14, "fill-warm", 'stroke="#c88b16" stroke-width="1.4"'))
    b.append(T(440, 488, "应用（论文中继续展开）：Hodge 滤过的跨嵌入位移比较、周期与超越性；", "small", size="11.5", fill="#142033", weight="700"))
    b.append(T(440, 505, "更强版本见 2026-12-14 同时 Adelic 比较（所有张量、所有尺度、每个素数一条概率律）", "tiny", size="10.5"))
    return wrap(900, 544, "算术张量几何论文的证明架构", "".join(b))


# ---------------------------------------------------------------------------
# 28. CAT(0)
# ---------------------------------------------------------------------------
def fig_cat0():
    b = []
    b.append(rect(18, 14, 744, 316, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    # geodesic triangle with slightly curved sides
    b.append('<path d="M 120 260 Q 240 250 380 260" fill="none" class="wire-teal" stroke-width="3"/>')
    b.append('<path d="M 120 260 Q 200 130 380 72" fill="none" class="wire" stroke-width="2.4" stroke-dasharray="7 5"/>')
    b.append('<path d="M 380 72 Q 490 150 380 260" fill="none" class="wire" stroke-width="2.4" stroke-dasharray="7 5"/>')
    b.append(circ(250, 254, 7, "dot-accent"))
    b.append(T(250, 285, "m（xy 的中点）", "small", size="11.5", fill="#b63d1c"))
    b.append(circ(120, 260, 7, "dot")); b.append(T(104, 283, "x", "math", size="18"))
    b.append(circ(380, 260, 7, "dot")); b.append(T(394, 283, "y", "math", size="18"))
    b.append(circ(380, 72, 7, "dot")); b.append(T(394, 68, "z", "math", size="18"))
    b.append(line(250, 254, 380, 72, "wire-accent dash", 'stroke-width="2"'))
    # right comparison panel
    b.append(rect(512, 58, 222, 232, 15, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(623, 84, "欧氏比较三角形", "lbl-sm", fill="#2f3d52", size="12.5"))
    b.append('<path d="M 552 238 L 692 238 L 692 112 Z" fill="rgba(226,242,239,.45)" stroke="#0f766e" stroke-width="2"/>')
    b.append(line(622, 238, 692, 112, "wire-accent dash", 'stroke-width="2"'))
    b.append(T(622, 256, "m̄", "math", size="15")); b.append(T(536, 242, "x̄", "math", size="15")); b.append(T(702, 242, "ȳ", "math", size="15")); b.append(T(703, 112, "z̄", "math", size="15"))
    b.append(T(623, 277, "中点到 z̄ 的欧氏距离最短", "tiny", size="10.5"))
    b.append(T(410, 318, "谱空间的测地三角形比欧氏三角形更“瘦”：这就是 CAT(0) 型中点不等式", "small", size="11.5", fill="#0b5954", weight="700"))
    return wrap(780, 340, "CAT(0) 中点不等式示意", "".join(b))


# ---------------------------------------------------------------------------
# 29. Field trace lifting
# ---------------------------------------------------------------------------
def fig_trace_lifting():
    b = []
    b.append(rect(18, 14, 804, 382, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(412, 44, "域迹论证：保留一个选定位的贡献，同时压住其他共轭", "lbl-sm", fill="#2f3d52", size="14"))
    # embeddings
    b.append(rect(32, 74, 250, 260, 15, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(157, 100, "K ↪ C 的嵌入 σ₁, …, σ_d", "lbl-sm", size="12.5"))
    for i in range(6):
        y = 126 + i * 33
        sel = (i == 0)
        b.append(rect(56, y, 202, 26, 8, "node-gold" if sel else "node", ''))
        b.append(T(157, y + 18, f"σ_{i + 1}（{'选定：乘子受控' if sel else '其余：乘子抑制'}）", "small", size="11", fill="#142033", weight="700" if sel else "400"))
    # equation panels
    b.append(rect(310, 74, 476, 72, 14, "fill-warm", 'stroke="#c88b16" stroke-width="1.5"'))
    b.append(T(548, 102, "G = Y + A + R", "math", size="24", fill="#142033"))
    b.append(T(548, 128, "把逐项域迹拆成：选定近似 A、其余误差 R、目标贡献 G", "small", size="11.5"))
    b.append(rect(310, 160, 476, 72, 14, "fill-soft", 'stroke="#0f766e" stroke-width="1.5"'))
    b.append(T(548, 188, "Y = (−A) + G − R", "math", size="24", fill="#142033"))
    b.append(T(548, 214, "符号题设里的 G 是“整除块”，Y 是“目标项”：两边差一个整体符号", "small", size="11.5"))
    # roles
    roles = [(310, "G：域迹，被 2^q 整除", "#0f766e", "fill-soft"),
             (472, "A：选定处的局部近似", "#c88b16", "fill-warm"),
             (634, "R：其余嵌入贡献", "#dd552e", "fill-accent")]
    for x, lab, col, cls in roles:
        b.append(rect(x, 248, 150, 46, 13, cls, f'stroke="{col}" stroke-width="1.4"'))
        b.append(T(x + 75, 276, lab, "tiny", size="10.5", fill="#142033", weight="700"))
    b.append(T(548, 322, "把 −A 用二进制小数 Z 逼近；差值并入小范数误差 L", "tiny", size="10.5"))
    b.append(T(548, 346, "于是得到 Y = Z + G + L，进入双误差定理", "tiny", size="10.5", fill="#b63d1c", weight="700"))
    b.append(T(412, 374, "实数/复数嵌入处两两共轭时乘子取 ~1/2；有限位处用多项式插值与提升控制", "small", size="11", fill="#2f3d52"))
    return wrap(840, 410, "域迹论证与误差分解", "".join(b))


# ---------------------------------------------------------------------------
# 29. Gaussian prime types (ramified / inert / split)
# ---------------------------------------------------------------------------
def fig_gauss_prime_types():
    b = []
    b.append(rect(18, 14, 804, 372, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(420, 44, "有理素数在 Z[i] 中的三种行为：分歧、惰性、分裂", "lbl-sm", fill="#2f3d52", size=14.5))
    panels = [
        (28, "p = 2：分歧（ramified）", "2 = −i·(1+i)²", "#8b6414", "fill-warm", "gold"),
        (292, "q ≡ 3 (mod 4)：惰性（inert）", "例 q = 3：仍为素元", "#6650a4", "fill-violet", "violet"),
        (556, "p ≡ 1 (mod 4)：分裂（split）", "例 p = 5 = (2+i)(2−i)", "#0b5954", "fill-soft", "teal"),
    ]
    for idx, (x, title, headline, col, cls, dotc) in enumerate(panels):
        b.append(rect(x, 66, 232, 272, 14, cls, f'stroke="{col}" stroke-width="1.5"'))
        b.append(T(x + 116, 94, title, "lbl-sm", fill=col, size=12))
        b.append(T(x + 116, 118, headline, "math", fill="#142033", size=14.5))
        cx, cy = x + 116, 198
        # tiny coordinate grid
        if idx == 0:
            sc = 26
            for k in range(-2, 3):
                b.append(line(cx + k * sc, cy - 2.2 * sc, cx + k * sc, cy + 2.2 * sc, "grid"))
                b.append(line(cx - 2.2 * sc, cy - k * sc, cx + 2.2 * sc, cy - k * sc, "grid"))
            b.append(line(cx - 2.4 * sc, cy, cx + 2.4 * sc, cy, "axis"))
            b.append(line(cx, cy - 2.4 * sc, cx, cy + 2.4 * sc, "axis"))
            for (a, c_) in [(1, 1), (-1, 1), (-1, -1), (1, -1)]:
                b.append(circ(cx + a * sc, cy - c_ * sc, 6, "dot-gold"))
            b.append(T(cx + sc + 10, cy - sc - 8, "1+i", "math", anchor="start", size=15, fill="#8b6414"))
            b.append(T(x + 116, 292, "唯一素因子 1+i，指数 2", "small", size=11, fill="#142033"))
            b.append(T(x + 116, 316, "N(1+i) = 2；4 个点都是相伴", "small", size=10.5))
        elif idx == 1:
            sc = 21
            for k in range(-1, 2):
                b.append(line(cx + k * sc, cy - 3.5 * sc, cx + k * sc, cy + 3.5 * sc, "grid"))
                b.append(line(cx - 3.5 * sc, cy - k * sc, cx + 3.5 * sc, cy - k * sc, "grid"))
            b.append(line(cx - 3.6 * sc, cy, cx + 3.6 * sc, cy, "axis"))
            b.append(line(cx, cy - 3.6 * sc, cx, cy + 3.6 * sc, "axis"))
            b.append(circ(cx + 3 * sc, cy, 6.5, "dot-violet"))
            b.append(T(cx + 3 * sc, cy - 16, "3", "math", size=15, fill="#6650a4"))
            b.append(T(x + 116, 292, "3 本身是高斯素数，不裂开", "small", size=11, fill="#142033"))
            b.append(T(x + 116, 316, "N(3) = 3² = 9；商环 ≅ F₉", "small", size=10.5))
        else:
            sc = 24
            for k in range(-1, 4):
                b.append(line(cx + k * sc, cy - 2.2 * sc, cx + k * sc, cy + 2.2 * sc, "grid"))
                b.append(line(cx - 1.4 * sc, cy - k * sc, cx + 3.8 * sc, cy - k * sc, "grid"))
            b.append(line(cx - 1.6 * sc, cy, cx + 4.0 * sc, cy, "axis"))
            b.append(line(cx, cy - 2.4 * sc, cx, cy + 2.4 * sc, "axis"))
            b.append(circ(cx + 2 * sc, cy - sc, 6.5, "dot-teal"))
            b.append(circ(cx + 2 * sc, cy + sc, 6.5, "dot-accent"))
            b.append(T(cx + 2 * sc + 8, cy - sc - 8, "2+i", "math", anchor="start", size=14, fill="#0b5954"))
            b.append(T(cx + 2 * sc + 8, cy + sc + 14, "2−i", "math", anchor="start", size=14, fill="#b63d1c"))
            b.append(T(x + 116, 292, "5 = (2+i)(2−i)：两个不同素因子", "small", size=10.8, fill="#142033"))
            b.append(T(x + 116, 316, "N(2±i) = 5；两个都叫高斯素数", "small", size=10.5))
    b.append(T(420, 362, "更高次的 q 同理：q ≡ 3 (mod 4) 惰性；p ≡ 1 (mod 4) 分裂为 a±bi；2 分歧", "small", size=11, fill="#2f3d52"))
    return wrap(840, 400, "高斯素数的三种类型", "".join(b))


# ---------------------------------------------------------------------------
# 30. Euclidean division in Z[i]
# ---------------------------------------------------------------------------
def fig_gauss_division():
    b = []
    b.append(rect(18, 14, 764, 396, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(400, 44, "高斯整数的带余除法：选最近的格点，余数长度严格变小", "lbl-sm", fill="#2f3d52", size=14.5))
    cx, cy, sc = 212, 220, 150
    # unit square around q = 0
    b.append(rect(cx - sc / 2, cy - sc / 2, sc, sc, 4, "fill-soft", 'stroke="#0f766e" stroke-width="1.8" stroke-dasharray="6 4"'))
    # neighboring lattice points and faint grid
    for k in (-1, 0, 1):
        b.append(line(cx + k * sc, cy - sc * 1.15, cx + k * sc, cy + sc * 1.15, "grid"))
        b.append(line(cx - sc * 1.15, cy + k * sc, cx + sc * 1.15, cy + k * sc, "grid"))
    for (a, c_) in [(0, 0), (-1, 0), (1, 0), (0, 1), (0, -1)]:
        b.append(circ(cx + a * sc, cy - c_ * sc, 5.5 if (a, c_) != (0, 0) else 6.5, "dot" if (a, c_) == (0, 0) else "dot-muted"))
    b.append(T(cx - 8, cy + 22, "q", "math", anchor="end", size=17, fill="#142033"))
    # z inside the square
    zx, zy = 0.34, 0.25
    px, py = cx + zx * sc, cy - zy * sc
    b.append(arrow(cx, cy, px, py, "accent", width=2.4, head=9))
    b.append(circ(px, py, 6.5, "dot-accent"))
    b.append(T(px + 14, py + 8, "z = α/β", "math", anchor="start", size=15, fill="#b63d1c"))
    b.append(line(px, py, px, cy, "thinline", 'stroke-dasharray="3 4"'))
    b.append(line(px, py, cx, py, "thinline", 'stroke-dasharray="3 4"'))
    b.append(T(cx + zx * sc / 2, cy + 18, "|Δx| ≤ 1/2", "tiny", size=10))
    b.append(T(cx - 10, cy - zy * sc / 2, "|Δy| ≤ 1/2", "tiny", anchor="end", size=10))
    # corner radius
    rx, ry = cx + sc / 2, cy - sc / 2
    b.append(line(cx, cy, rx, ry, "wire-teal", 'stroke-width="1.6" stroke-dasharray="4 4"'))
    b.append(T(cx + sc * 0.64, cy - sc * 0.60, "最远 1/√2", "tiny", size=10, fill="#0b5954"))
    b.append(T(212, 384, "每个高斯整数 q 是边长 1 的小正方形中心；任意复数 z 离最近格点不超过 1/√2", "small", size=10.5))
    # right steps
    x0 = 424
    steps = [
        (70, 62, "第 1 步：分别取最近整数", ["Re(α/β) 与 Im(α/β) 各四舍五入", "得到 q ∈ Z[i]，坐标误差 ≤ 1/2"]),
        (142, 70, "第 2 步：余数", ["r = α − βq = β(α/β − q)", "因此 r ∈ Z[i] 且 α = βq + r"]),
        (222, 88, "第 3 步：范数严格下降", ["N(r) = N(β) · N(α/β − q)", "≤ N(β) · ((1/2)² + (1/2)²) = N(β)/2", "只要 r ≠ 0，就有 N(r) < N(β)"]),
    ]
    for y, h, title, lines in steps:
        b.append(rect(x0, y, 336, h, 12, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
        b.append(T(x0 + 16, y + 23, title, "lbl-sm", anchor="start", fill="#2f3d52", size=12.5))
        for j, txt in enumerate(lines):
            b.append(T(x0 + 16, y + 44 + j * 18, txt, "small", anchor="start", size=10.8))
    b.append(rect(x0, 322, 336, 48, 12, "fill-soft", 'stroke="#0f766e" stroke-width="1.4"'))
    b.append(T(x0 + 168, 351, "欧几里得整环 ⇒ 主理想整环 ⇒ 唯一分解", "small", size=11.2, fill="#0b5954", weight="700"))
    return wrap(800, 426, "高斯整数的欧几里得带余除法", "".join(b))


# ---------------------------------------------------------------------------
# 31. Two-square theorem and circles
# ---------------------------------------------------------------------------
def fig_two_squares():
    b = []
    b.append(rect(18, 14, 824, 388, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(430, 44, "两平方和定理：p ≡ 1 (mod 4) 时半径为 √p 的圆必过整点", "lbl-sm", fill="#2f3d52", size=14.5))
    exs = [(5, 1, 2), (13, 2, 3), (17, 1, 4), (29, 2, 5)]
    positions = [(36, 66), (226, 66), (36, 228), (226, 228)]
    sc = 8.2
    for (p, a1, b1), (x, y) in zip(exs, positions):
        b.append(rect(x, y, 178, 150, 12, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
        cx, cy = x + 89, y + 78
        b.append(T(x + 89, y + 20, f"p = {p} = {a1}² + {b1}²", "lbl-sm", size=11.5, fill="#0b5954"))
        b.append(line(cx - 66, cy, cx + 66, cy, "grid"))
        b.append(line(cx, cy - 56, cx, cy + 56, "grid"))
        r = math.sqrt(p) * sc
        b.append(circ(cx, cy, r, "", 'fill="none" stroke="#0f766e" stroke-width="1.5" stroke-dasharray="5 4" opacity=".65"'))
        seen = set()
        for sa in (a1, -a1):
            for sb in (b1, -b1):
                for (u, v) in ((sa, sb), (sb, sa)):
                    if (u, v) in seen:
                        continue
                    seen.add((u, v))
                    b.append(circ(cx + u * sc, cy - v * sc, 4.6, "dot-teal"))
        b.append(T(x + 89, y + 140, "8 个整点 = a±bi 的 4 个单位倍", "tiny", size=9.8))
    # right explanation
    b.append(rect(430, 66, 374, 312, 14, "fill-warm", 'stroke="#c88b16" stroke-width="1.5"'))
    b.append(T(617, 96, "为什么 q ≡ 3 (mod 4) 不行？", "lbl-sm", fill="#8b6414", size=13))
    b.append(T(617, 124, "平方模 4 只能取 0 或 1", "small", size=11.5, fill="#142033"))
    b.append(T(617, 148, "两平方和模 4 只能是 0、1、2", "small", size=11.5, fill="#142033"))
    b.append(T(617, 176, "3 ≡ 3 (mod 4) 永远写不成 a² + b²", "small", size=11.5, fill="#b63d1c", weight="700"))
    b.append(line(456, 194, 778, 194, "grid"))
    b.append(T(617, 220, "所以 3, 7, 11, 19, 23, … 在 Z[i] 中", "small", size=11.2, fill="#142033"))
    b.append(T(617, 242, "没有范数为 q 的元素，自己保持不变", "small", size=11.2, fill="#142033"))
    b.append(T(617, 274, "每个整点 (a, b) ↔ 高斯整数 a + bi", "small", size=11.2, fill="#2f3d52"))
    b.append(T(617, 298, "N(a + bi) = a² + b² = 圆的半径平方", "small", size=11.2, fill="#2f3d52"))
    b.append(T(617, 330, "对素数 p，a > b > 0 的表示唯一", "small", size=11.2, fill="#0b5954", weight="700"))
    b.append(T(617, 354, "（差符号与交换 a、b）", "tiny", size=10))
    b.append(T(430, 394, "注：p = 2 是唯一例外，2 = 1² + 1²，对应 1 + i 分歧", "tiny", size=10, fill="#667286"))
    return wrap(860, 418, "两平方和定理的格点圆示意", "".join(b))


# ---------------------------------------------------------------------------
# 32. Gaussian prime plot
# ---------------------------------------------------------------------------
def fig_gauss_primes_plot():
    b = []
    b.append(rect(16, 14, 868, 570, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(450, 44, "高斯素数在复平面上的分布（|Re|, |Im| ≤ 7）", "lbl-sm", fill="#2f3d52", size=14.5))
    cx, cy, sc, N = 262, 300, 29, 7
    # grid
    for k in range(-N, N + 1):
        b.append(line(cx + k * sc, cy - N * sc, cx + k * sc, cy + N * sc, "grid", 'opacity=".55"'))
        b.append(line(cx - N * sc, cy + k * sc, cx + N * sc, cy + k * sc, "grid", 'opacity=".55"'))
    b.append(line(cx - N * sc - 14, cy, cx + N * sc + 18, cy, "axis"))
    b.append(line(cx, cy - N * sc - 14, cx, cy + N * sc + 18, "axis"))
    b.append(T(cx + N * sc + 10, cy + 5, "Re", "math", anchor="start", size=15))
    b.append(T(cx - 10, cy - N * sc - 22, "Im", "math", size=15))
    for k in (-7, -5, -3, -1, 1, 3, 5, 7):
        b.append(T(cx + k * sc, cy + 17, str(k), "tiny", size=9.2))
    # dots
    type_a = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    type_b = [(3, 0), (-3, 0), (0, 3), (0, -3), (7, 0), (-7, 0), (0, 7), (0, -7)]
    type_c = []
    for a in range(-N, N + 1):
        for b_ in range(-N, N + 1):
            if a == 0 or b_ == 0 or (abs(a) == 1 and abs(b_) == 1):
                continue
            p = a * a + b_ * b_
            if p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1)):
                if p % 4 == 1:
                    type_c.append((a, b_))
    for (a, b_) in type_a:
        b.append(circ(cx + a * sc, cy - b_ * sc, 6.2, "dot-gold"))
    for (a, b_) in type_b:
        b.append(circ(cx + a * sc, cy - b_ * sc, 6.2, "dot-violet"))
    for (a, b_) in type_c:
        b.append(circ(cx + a * sc, cy - b_ * sc, 5.2, "dot-teal"))
    # labels
    b.append(T(cx + sc - 8, cy - sc - 6, "1+i", "math", anchor="end", size=12.5, fill="#8b6414"))
    b.append(T(cx + 3 * sc, cy - 16, "3", "math", size=13, fill="#6650a4"))
    b.append(T(cx + 2 * sc + 8, cy - sc - 13, "2+i", "math", anchor="start", size=12, fill="#0b5954"))
    b.append(T(cx - 3 * sc - 8, cy - 2 * sc + 14, "−3−2i", "math", anchor="end", size=11.5, fill="#0b5954"))
    # legend panel
    b.append(rect(516, 70, 348, 470, 14, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(690, 100, "颜色 = 它对应的有理素数类型", "lbl-sm", fill="#2f3d52", size=12.5))
    legend = [
        (134, "dot-gold", "#8b6414", "范数 2：1+i 及其相伴", "4 个点：对角线 (±1,±1)"),
        (206, "dot-violet", "#6650a4", "范数 q²：q ≡ 3 (mod 4) 惰性", "8 个点：坐标轴上的 3、7"),
        (278, "dot-teal", "#0b5954", "范数 p：p ≡ 1 (mod 4) 分裂", f"{len(type_c)} 个点：p = 5,13,17,29,37,41,53,61"),
    ]
    for y, dot, col, l1, l2 in legend:
        b.append(circ(546, y - 5, 7, dot))
        b.append(T(564, y, l1, "small", anchor="start", size=11.4, fill=col, weight="700"))
        b.append(T(564, y + 22, l2, "tiny", anchor="start", size=10.2, fill="#142033"))
    b.append(line(536, 318, 844, 318, "grid"))
    b.append(T(690, 346, "读图要点", "lbl-sm", fill="#2f3d52", size=12))
    b.append(T(690, 372, "• 不是所有素点都在坐标轴上", "small", size=10.8))
    b.append(T(690, 396, "• 轴上的非零素点恰是 q ≡ 3 (mod 4)", "small", size=10.8))
    b.append(T(690, 420, "• 每个素点乘 4 个单位旋转仍是素点", "small", size=10.8))
    b.append(T(690, 444, "• 共轭成对出现：a+bi 与 a−bi", "small", size=10.8))
    b.append(T(690, 480, "图中没有把 0 或单位算作素数", "tiny", size=10))
    b.append(T(690, 504, "所有点由分类定理逐一生成", "tiny", size=10, fill="#0b5954", weight="700"))
    b.append(T(450, 562, "范数不超过 50 的高斯素数全部落在这些彩色点上；方框内还包含范数 53（如 2+7i）与 61（如 5+6i）的素点", "small", size=10.8, fill="#2f3d52"))
    return wrap(900, 600, "高斯素数在复平面上的分布", "".join(b))


# ---------------------------------------------------------------------------
# 33. Factor 65: unique factorization, many pairings
# ---------------------------------------------------------------------------
def fig_gauss_factor_65():
    b = []
    b.append(rect(18, 14, 804, 372, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    b.append(T(420, 44, "65 的高斯素数分解：唯一分解不等于平方和表示唯一", "lbl-sm", fill="#2f3d52", size=14.5))
    # left tree
    b.append(rect(32, 66, 338, 292, 14, "fill-soft", 'stroke="#0f766e" stroke-width="1.4"'))
    b.append(T(201, 94, "先分解有理素数，再各自裂开", "lbl-sm", fill="#0b5954", size=12.5))
    b.append(rect(160, 108, 82, 34, 10, "chip", ''))
    b.append(T(201, 131, "65", "math", size=20))
    b.append(line(201, 142, 118, 176, "wire-teal", 'stroke-width="1.8"'))
    b.append(line(201, 142, 284, 176, "wire-teal", 'stroke-width="1.8"'))
    b.append(rect(78, 176, 80, 30, 9, "chip", ''))
    b.append(T(118, 197, "5", "math", size=17))
    b.append(rect(244, 176, 80, 30, 9, "chip", ''))
    b.append(T(284, 197, "13", "math", size=17))
    for (x, l, r) in [(118, "2+i", "2−i"), (284, "3+2i", "3−2i")]:
        b.append(line(x, 206, x, 228, "thinline", 'stroke-width="1.4"'))
        b.append(line(x, 228, x - 48, 242, "wire-teal", 'stroke-width="1.5"'))
        b.append(line(x, 228, x + 48, 242, "wire-teal", 'stroke-width="1.5"'))
        b.append(rect(x - 72, 242, 62, 28, 8, "node-teal", ''))
        b.append(T(x - 41, 261, l, "math", size=13, fill="#0b5954"))
        b.append(rect(x + 10, 242, 62, 28, 8, "node-teal", ''))
        b.append(T(x + 41, 261, r, "math", size=13, fill="#0b5954"))
    b.append(T(201, 310, "65 = (2+i)(2−i)(3+2i)(3−2i)", "math", size=13.5, fill="#142033"))
    b.append(T(201, 338, "四个素因子写全；顺序与单位 ±1, ±i 不计", "small", size=10.5))
    # right pairings
    b.append(rect(386, 66, 418, 292, 14, "fill-warm", 'stroke="#c88b16" stroke-width="1.4"'))
    b.append(T(595, 94, "从每对共轭中各选一个：四种配对", "lbl-sm", fill="#8b6414", size=12.5))
    pairs = [
        ("(2+i)(3+2i)", "4+7i", "65 = 4² + 7²"),
        ("(2−i)(3−2i)", "4−7i", "共轭，同一个平方和"),
        ("(2+i)(3−2i)", "8−i", "65 = 8² + 1²"),
        ("(2−i)(3+2i)", "8+i", "共轭，同一个平方和"),
    ]
    for i, (lhs, mid, rhs) in enumerate(pairs):
        y = 128 + i * 46
        b.append(T(410, y, lhs, "math", anchor="start", size=13, fill="#142033"))
        b.append(T(562, y, "=", "math", size=14))
        b.append(T(590, y, mid, "math", anchor="middle", size=14, fill="#b63d1c"))
        b.append(T(790, y, rhs, "small", anchor="end", size=10.5, fill="#2f3d52"))
    b.append(line(406, 302, 784, 302, "grid"))
    b.append(T(595, 326, "|4+7i|² = 4² + 7² = 65，|8−i|² = 8² + 1² = 65", "small", size=10.8, fill="#0b5954", weight="700"))
    b.append(T(595, 348, "两种平方和不是两种分解：只是把同一组四个素因子重新配对", "tiny", size=10.2))
    b.append(T(420, 374, "一般地：N(α) = α·ᾱ；α 的高斯素数分解唯一，所以平方和表示的种类由共轭配对决定", "small", size=10.8, fill="#2f3d52"))
    return wrap(840, 400, "65 的高斯素数分解与平方和表示", "".join(b))



# ---------------------------------------------------------------------------
# 34. Corrected ETG/ATG dependency & Lean verification map (Ch 08C)
# ---------------------------------------------------------------------------
def fig_atg_dependency_map():
    b = []
    b.append(rect(12, 10, 876, 512, 18, "", 'fill="#fffdf8" stroke="#d9cfbb"'))
    # Title & column headers
    b.append(T(450, 38, "ETG / ATG 论文体系技术依赖与 Lean 形式化覆盖全景（截至 2026-12-20）", "lbl", fill="#142033", size="14.5"))
    b.append(T(116, 66, "基础与主框架", "lbl-sm", fill="#5b6778", size="11.5"))
    b.append(T(390, 66, "对应核心桥梁 / 子引擎", "lbl-sm", fill="#5b6778", size="11.5"))
    b.append(T(718, 66, "目标猜想族与验证状态", "lbl-sm", fill="#5b6778", size="11.5"))

    def badge(x, y, col):
        b.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}"/>')

    # --- Left column: Foundations & Core ---
    # Strassen
    b.append(rect(28, 82, 176, 68, 14, "", 'fill="#f4efe4" stroke="#9aa3b2" stroke-width="1.3"'))
    badge(44, 102, "#64748b")
    b.append(T(120, 106, "Strassen 渐近谱", "lbl-sm", fill="#142033", size="12.5"))
    b.append(T(116, 128, "既有代数理论基础", "tiny", size="10.2"))

    # ETG
    b.append(rect(28, 174, 176, 76, 14, "fill-soft", 'stroke="#0f766e" stroke-width="1.6"'))
    badge(44, 195, "#c88b16")
    b.append(T(120, 199, "欧氏张量几何 ETG", "lbl-sm", fill="#142033", size="12.5"))
    b.append(T(116, 220, "11-24 · 单域固定基域", "tiny", size="10.2"))
    b.append(T(116, 237, "无需算术化直接出分支", "tiny", size="9.8", fill="#0b5954"))

    # ATG (focal dark card)
    b.append(rect(28, 294, 176, 102, 15, "", 'fill="#142033" stroke="#142033" stroke-width="1.5"'))
    badge(44, 316, "#94a3b8")
    b.append(T(120, 320, "算术张量几何 ATG", "lbl-sm", fill="#fff8eb", size="13"))
    b.append(T(116, 344, "12-11 · 双误差主框架", "tiny", fill="#dfe9e7", size="10.2"))
    b.append(T(116, 363, "模谱平坦 · 格点盒 · 域迹", "tiny", fill="#f6c56b", size="10"))
    b.append(T(116, 382, "一般张量界未做 Lean", "tiny", fill="#cbd5e1", size="9.6"))

    # Vertical connectors on left
    b.append(arrow(116, 150, 116, 172, "ink", width=1.8, head=8))
    b.append(arrow(116, 250, 116, 292, "ink", width=2.0, head=8))

    # --- Middle column: 4 distinct bridges ---
    bridges = [
        (82, "均宽 W(S) 与 CAT(0) 三叉星", "单域 ETG 工具箱（不走 Adelic / Hodge）", "Tensor Power Trick · 并联电阻折扣", "fill-soft", "#0f766e", "#c88b16"),
        (182, "Hodge 滤过 + 单值群与周期", "12-11 · Adelic-Hodge 与 Monodromy", "两篇桥梁均未做 Lean 形式化", "fill-violet", "#6650a4", "#64748b"),
        (282, "Adelic 比较与同时比较", "12-11 Thm A.1 / 12-14 Thm 1.3", "跨位高度守恒 · Smith 因子上界", "fill-warm", "#c88b16", "#64748b"),
        (382, "模谱平坦空间与算术相交", "12-11 Thm 5.8 · 格点盒 · 12-19 相交", "ERH 与弱 BSD 主路线（不依赖 Hodge）", "fill-accent", "#dd552e", "#0f766e"),
    ]
    for y, title, sub1, sub2, cls, col, bcol in bridges:
        b.append(rect(264, y, 252, 82, 14, cls, f'stroke="{col}" stroke-width="1.5"'))
        badge(280, y + 21, bcol)
        b.append(T(394, y + 24, title, "lbl-sm", fill="#142033", size="12"))
        b.append(T(390, y + 47, sub1, "tiny", size="10"))
        b.append(T(390, y + 66, sub2, "tiny", size="9.8", fill=col))

    # --- Right column: 4 conjecture families ---
    families = [
        (82, "Family 379 · 复杂性与组合", "ω = 9/4（无除法电路 Lean）· 算术电路", "向日葵猜想 · FFT 与纸带乘法", "fill-soft", "#0f766e", "#0f766e"),
        (182, "Family 382 · 超越与周期（同族）", "Schanuel · p-adic Schanuel · 奇 ζ 值", "Leopoldt / Gross-Kuz'min · MT（无 Lean）", "fill-violet", "#6650a4", "#c88b16"),
        (282, "Family 383 / 385 · 丢番图几何", "abc · Beal · 费马大定理（含 Lean）", "Vojta · 强 Bombieri-Lang · 有效 Zilber-Pink", "fill-warm", "#c88b16", "#c88b16"),
        (382, "Family 384 / 386 · 解析与算术", "ERH（145 页）· 椭圆曲线 L-函数 RH", "弱 BSD（未定首项）· Ш 有限（48/48 通过）", "fill-accent", "#dd552e", "#0f766e"),
    ]
    for y, title, sub1, sub2, cls, col, bcol in families:
        b.append(rect(562, y, 310, 82, 14, cls, f'stroke="{col}" stroke-width="1.5"'))
        badge(578, y + 21, bcol)
        b.append(T(721, y + 24, title, "lbl-sm", fill="#142033", size="12"))
        b.append(T(717, y + 47, sub1, "tiny", size="10.2", fill="#142033"))
        b.append(T(717, y + 66, sub2, "tiny", size="9.8", fill="#2f3d52"))

    # --- Connectors: Left -> Middle -> Right ---
    # ETG -> Row 1 (orthogonal up-right)
    b.append(line(204, 200, 232, 200, "", 'stroke="#0f766e" stroke-width="1.9"'))
    b.append(line(232, 200, 232, 123, "", 'stroke="#0f766e" stroke-width="1.9"'))
    b.append(arrow(232, 123, 262, 123, "teal", width=1.9, head=8))

    # ATG -> Rows 2, 3, 4 (clean orthogonal bus at x=232)
    b.append(line(204, 345, 232, 345, "", 'stroke="#142033" stroke-width="2"'))
    b.append(line(232, 223, 232, 423, "", 'stroke="#142033" stroke-width="1.8"'))
    b.append(arrow(232, 223, 262, 223, "ink", width=1.8, head=8))
    b.append(arrow(232, 323, 262, 323, "ink", width=1.8, head=8))
    b.append(arrow(232, 423, 262, 423, "ink", width=1.8, head=8))

    # Middle -> Right (4 straight arrows)
    for y, col in [(123, "teal"), (223, "ink"), (323, "ink"), (423, "accent")]:
        b.append(arrow(516, y, 560, y, col, width=1.9, head=8))

    # Bottom legend bar
    b.append(line(28, 478, 872, 478, "grid"))
    badge(44, 498, "#0f766e")
    b.append(T(54, 502, "含 Lean 形式化重放（内核通过）", "tiny", anchor="start", size="10.2", fill="#142033"))
    badge(262, 498, "#c88b16")
    b.append(T(272, 502, "族内部分覆盖（如 Schanuel / abc 有 Lean，MT / 一般界无）", "tiny", anchor="start", size="10.2", fill="#142033"))
    badge(634, 498, "#64748b")
    b.append(T(644, 502, "仅预印本 / 经典基础（无 Lean）", "tiny", anchor="start", size="10.2", fill="#142033"))

    return wrap(900, 532, "ETG 与 ATG 论文体系技术依赖与 Lean 形式化覆盖全景图", "".join(b))


# ---------------------------------------------------------------------------
# Public registry
# ---------------------------------------------------------------------------
FIGURES = {
    "hero": fig_hero,
    "sharing_vs_wires": fig_sharing_vs_wires,
    "half_perimeter": fig_half_perimeter,
    "bits_tree": fig_bits_tree,
    "convex_hull": fig_convex_hull,
    "matrix_network": fig_matrix_network,
    "tensor_cube": fig_tensor_cube,
    "mod_register": fig_mod_register,
    "gaussian_integers": fig_gaussian_integers,
    "tensor_product_grid": fig_tensor_product_grid,
    "product_formula": fig_product_formula,
    "padic_tree": fig_padic_tree,
    "bob_map": fig_bob_map,
    "places_qi": fig_places_qi,
    "norm_product_formula": fig_norm_product_formula,
    "mean_width_widget": mean_width_widget,
    "cut_integral": fig_cut_integral,
    "two_prices": fig_two_prices,
    "cut_ranks_square": fig_cut_ranks_square,
    "two_errors": fig_two_errors,
    "rank_proof": fig_rank_proof,
    "spectral_box": fig_spectral_box,
    "error_budget": fig_error_budget,
    "adelic_gap": fig_adelic_gap,
    "diag_pm": fig_diag_pm,
    "theory_stack": fig_theory_stack,
    "hodge_flag": fig_hodge_flag,
    "paper_architecture": fig_paper_architecture,
    "cat0": fig_cat0,
    "trace_lifting": fig_trace_lifting,
    "gauss_prime_types": fig_gauss_prime_types,
    "gauss_division": fig_gauss_division,
    "two_squares": fig_two_squares,
    "gauss_primes_plot": fig_gauss_primes_plot,
    "gauss_factor_65": fig_gauss_factor_65,
    "atg_dependency_map": fig_atg_dependency_map,
}