# -*- coding: utf-8 -*-
"""Reusable HTML components for the Arithmetic Tensor Geometry study atlas."""
from html import escape
import re


def esc(s):
    return escape(str(s), quote=True)


def formula(tex, legend, label=None, compact=False, tag="核心公式"):
    """Display formula immediately followed by a symbol-by-symbol legend."""
    assert legend, "Every formula must carry a symbol legend."
    cls = "formula-card compact" if compact else "formula-card"
    label_html = f'<span class="formula-label">{label}</span>' if label else ''
    rows = []
    for sym, desc in legend:
        rows.append(
            f'<div class="symbol-row"><dt>\\({sym}\\)</dt><dd>{desc}</dd></div>'
        )
    return (
        f'<div class="{cls}" data-formula>'
        f'<div class="formula-head"><span class="formula-tag">{tag}</span>{label_html}</div>'
        f'<div class="math">\\[{tex}\\]</div>'
        f'<div class="symbols"><div class="symbols-title">符号解释 · 紧贴公式下方</div>'
        f'<dl class="symbol-list">{"".join(rows)}</dl></div>'
        f'</div>'
    )


def callout(title, body, kind="definition"):
    return (
        f'<div class="callout {kind}"><div class="callout-title">{title}</div>'
        f'{body}</div>'
    )


def figure(svg, num, caption, read=None, fid=None):
    id_attr = f' id="{esc(fid)}"' if fid else ''
    read_html = f'<span class="fig-read"><b>读图：</b>{read}</span>' if read else ''
    return (
        f'<figure class="figure"{id_attr}>'
        f'<div class="fig-canvas">{svg}</div>'
        f'<figcaption><span class="fig-num">图 {num}</span>{caption}{read_html}</figcaption>'
        f'</figure>'
    )


def widget(title, sub, body, wid=None):
    id_attr = f' id="{esc(wid)}"' if wid else ''
    return (
        f'<div class="widget"{id_attr}>'
        f'<div class="widget-head"><h4 class="widget-title">{title}</h4><span class="widget-sub">{sub}</span></div>'
        f'<div class="widget-body">{body}</div></div>'
    )


def h2(hid, num, title):
    return f'<h2 id="{esc(hid)}"><span class="h2-num">{num}</span><span>{title}</span></h2>'


def h3(hid, title):
    return f'<h3 id="{esc(hid)}">{title}</h3>'


def table(headers, rows, caption=None, cls=""):
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = []
    for row in rows:
        body.append("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>")
    cap = f'<caption class="table-caption">{caption}</caption>' if caption else ''
    return (
        f'<div class="table-wrap"><table class="{cls}">{cap}<thead><tr>{head}</tr></thead>'
        f'<tbody>{"".join(body)}</tbody></table></div>'
    )


def source_box(html):
    return f'<div class="source-box">{html}</div>'


def pill_row(items):
    return '<div class="pill-row">' + "".join(
        f'<span class="tag {c}">{t}</span>' for c, t in items
    ) + '</div>'


def checklist(title, items):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'<div class="checklist"><div class="checklist-title">{title}</div><ul>{lis}</ul></div>'


def gate(gate_id, title, intro, questions, pass_text, review_html=""):
    qs = []
    for i, q in enumerate(questions):
        opts = []
        for j, opt in enumerate(q["options"]):
            opts.append(
                f'<label class="gate-opt"><input type="radio" name="g-{gate_id}-q{i}" value="{j}">'
                f'<span>{opt}</span></label>'
            )
        review_attr = f' data-review="{esc(q.get("review", ""))}"' if q.get("review") else ''
        why = q.get("why", "")
        qs.append(
            f'<div class="gate-q" data-answer="{q["answer"]}"{review_attr}>'
            f'<p><span class="q-num">Q{i + 1}.</span>{q["q"]}</p>'
            f'<div class="gate-options">{"".join(opts)}</div>'
            f'<div class="gate-why"><b>为什么：</b>{why}</div></div>'
        )
    review = f'<details class="gate-review"><summary>没通过？回到这些先修位置</summary>{review_html}</details>' if review_html else ''
    return (
        f'<section class="gate" data-gate-id="{esc(gate_id)}" data-pass-text="{esc(pass_text)}" aria-label="先修门禁">'
        f'<div class="gate-head"><span class="gate-kicker">先修门禁 · 不允许跳步</span>'
        f'<h2 class="gate-title" style="margin:0;padding:0;display:block;border:0;">{title}</h2>'
        f'<span class="gate-status">待检查</span></div>'
        f'<p class="gate-intro">{intro} <b>未通过时本章正文与例题保持锁定；4 题全对后一并解锁正文、例题与下一页。</b></p>'
        f'{"".join(qs)}'
        f'<div class="gate-actions"><button type="button" class="btn btn-accent gate-check">检查先修并解锁</button>'
        f'<span class="gate-result" role="status" aria-live="polite"></span></div>'
        f'{review}'
        f'</section>'
    )


def example(num, label, level, question_html, hint_html, answer_html, key, badge_class=""):
    hint = ""
    if hint_html:
        hint = (
            f'<details class="solution"><summary>先看提示（不直接给答案）</summary>'
            f'<div class="solution-body">{hint_html}</div></details>'
        )
    return (
        f'<div class="example-card" data-example="{esc(key)}">'
        f'<div class="example-head"><span class="example-num">例 {num}</span>'
        f'<span class="badge {badge_class}">{level}</span></div>'
        f'<h3 class="example-title" style="margin-top:0;">{label}</h3>'
        f'<div class="example-q">{question_html}</div>'
        f'{hint}'
        f'<details class="solution answer"><summary>参考答案与步骤</summary>'
        f'<div class="solution-body">{answer_html}</div></details>'
        f'<label class="self-check"><input type="checkbox" data-self-check="{esc(key)}"> 我已独立完成并核对</label>'
        f'</div>'
    )


# ---------------------------------------------------------------------------
# Page shell
# ---------------------------------------------------------------------------
MATHJAX_CONFIG = r"""
<script>
window.MathJax = {
  tex: {
    inlineMath: [['\\(', '\\)']],
    displayMath: [['\\[', '\\]'], ['$$', '$$']],
    processEscapes: true,
    tags: 'none'
  },
  svg: { fontCache: 'global' },
  options: {
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'],
    ignoreHtmlClass: 'tex2jax_ignore',
    processHtmlClass: 'tex2jax_process'
  }
};
</script>
<script defer src="{root}assets/vendor/tex-svg.js"></script>
"""


def head(title, desc, root):
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#f6f0e4">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23142033'/%3E%3Cpath d='M14 45 32 16l18 29' fill='none' stroke='%23dd552e' stroke-width='5' stroke-linejoin='round'/%3E%3Ccircle cx='32' cy='16' r='5' fill='%23f6c56b'/%3E%3Ccircle cx='14' cy='45' r='5' fill='%23fff8eb'/%3E%3Ccircle cx='50' cy='45' r='5' fill='%230f766e'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{root}assets/style.css">
{MATHJAX_CONFIG.replace("{root}", root)}
</head>"""


def sidebar_html(chapters, groups, current_id, root):
    out = ['<aside class="sidebar" id="sidebar" aria-label="课程导航">']
    for gtitle, ids in groups:
        out.append(f'<div class="nav-group"><div class="nav-title">{gtitle}</div>')
        for cid in ids:
            ch = chapters[cid]
            cls = "nav-link"
            if cid == current_id:
                cls += " is-active"
            gate_attr = ""
            status = ""
            if ch.get("gate"):
                gid = ch["gate"]["id"]
                gate_attr = f' data-gate="{esc(gid)}"'
                status = '<span class="nav-status" aria-hidden="true">○</span>'
            aria_cur = ' aria-current="page"' if cid == current_id else ""
            out.append(
                f'<a class="{cls}" href="{root}chapters/{cid}.html"{gate_attr} '
                f'data-title="{esc(ch["nav_title"])}"{aria_cur}>'
                f'<span class="nav-num">{ch["nav_num"]}</span><span class="nav-label">{ch["nav_title"]}</span>{status}</a>'
            )
        out.append('</div>')
    out.append('</aside>')
    return "".join(out)


def topbar(root):
    return f"""
<a class="skip-link" href="#main">跳到正文</a>
<div class="reading-progress" id="readingProgress"></div>
<header class="topbar">
  <button class="menu-btn" id="menuBtn" type="button" aria-label="打开目录" aria-expanded="false">☰</button>
  <a class="brand" href="{root}index.html">
    <span class="brand-mark" aria-hidden="true">ATG</span>
    <span class="brand-text"><b>算术张量几何</b><span>Arithmetic Tensor Geometry</span></span>
  </a>
  <div class="topbar-spacer"></div>
  <nav class="top-actions" aria-label="快捷入口">
    <a class="top-link hide-mobile" href="{root}index.html">学习地图</a>
    <a class="top-link hide-mobile" href="{root}chapters/09-exam.html">综合验收</a>
    <a class="top-link" href="{root}chapters/10-symbols.html">符号表</a>
    <span class="progress-pill" data-progress-pill>门禁 0 / 10</span>
  </nav>
</header>
"""


def footer(root, year="2026"):
    return f"""
<footer class="footer">
  <span>算术张量几何 · 学习地图 · 内容版本 {year}-12-16</span>
  <span>前沿部分基于 2026-12 预印本；学习定位与证据状态见 <a href="{root}chapters/00-orientation.html">第 0 章</a> 与 <a href="{root}chapters/11-references.html">文献页</a>。</span>
</footer>
"""


def chapter_page(ch, chapters, groups, prev_ch, next_ch):
    root = "../"
    g = ch.get("gate")
    gate_html = ""
    if g:
        gate_html = gate(
            g["id"], g["title"], g["intro"], g["questions"], g["pass_text"], g.get("review_html", "")
        )

    ex_html = ""
    if ch.get("examples"):
        items = []
        for i, ex in enumerate(ch["examples"], 1):
            num = f'{ch.get("num_label", ch["num"])}.{i}'
            key = f'{ch["id"]}-ex{i}'
            items.append(example(num, ex["title"], ex["level"], ex["q"], ex.get("hint", ""), ex["a"], key, ex.get("badge", "")))
        ex_html = (
            f'<section class="examples" id="examples"><div class="section-head"><h2><span class="h2-num">练</span><span>例题与参考答案</span></h2></div>'
            f'<p class="section-sub">先独立动笔，再看提示与答案。每道题都标注了前置门槛；做错时回到对应小节，而不是直接抄答案。</p>'
            f'{"".join(items)}</section>'
        )

    # prev / next navigation
    prev_html = ""
    if prev_ch:
        prev_html = (
            f'<a class="nav-card prev" href="{prev_ch["id"]}.html">'
            f'<span class="nav-card-label">← 上一页</span><span class="nav-card-title">{prev_ch["nav_num"]} · {prev_ch["short"]}</span></a>'
        )
    else:
        prev_html = (
            f'<a class="nav-card prev" href="../index.html"><span class="nav-card-label">← 返回</span>'
            f'<span class="nav-card-title">学习地图</span></a>'
        )

    next_html = ""
    if next_ch:
        need_gate = g["id"] if g else ""
        if need_gate:
            # Locked by default in static HTML; JS unlocks after the gate passes.
            locked_note = '<span class="lock-note">先通过上方先修门禁，才能进入下一章</span>'
            next_html = (
                f'<a class="nav-card next is-locked" id="nextCard" href="#gate" data-href="{next_ch["id"]}.html" '
                f'data-gate-required="{esc(need_gate)}" aria-disabled="true" tabindex="-1">'
                f'<span class="nav-card-label">下一页 →</span><span class="nav-card-title">{next_ch["nav_num"]} · {next_ch["short"]}</span>{locked_note}</a>'
            )
        else:
            next_html = (
                f'<a class="nav-card next" href="{next_ch["id"]}.html">'
                f'<span class="nav-card-label">下一页 →</span><span class="nav-card-title">{next_ch["nav_num"]} · {next_ch["short"]}</span></a>'
            )

    goal_items = "".join(f"<li>{x}</li>" for x in ch.get("goals", []))
    goals_html = f'<div class="goals"><div class="goals-title">读完本章，你应该能够</div><ul>{goal_items}</ul></div>' if goal_items else ""

    prereq_chips = "".join(f'<span class="chip teal">先修：{p}</span>' for p in ch.get("prereq", []))
    chips = (
        f'<span class="chip accent">{ch["stage"]}</span>'
        f'<span class="chip">建议用时：{ch["duration"]}</span>'
        f'{prereq_chips}'
    )

    crumbs = f'<nav class="crumbs" aria-label="面包屑"><a href="../index.html">学习地图</a><span>/</span><span aria-current="page">{ch["nav_num"]} · {ch["short"]}</span></nav>'
    article_id = "gate" if g else "top"

    body_class = ' class="gate-pending"' if g else ''
    gate_lock_note = (
        '<div class="gate-lock-note" role="status"><b>正文与例题已锁定。</b>'
        ' 请先完成上方先修门禁；4 道全部答对后正文与例题会自动展开。'
        '没通过时可打开门禁卡片里的回补链接复习，或用左侧目录返回已学章节。</div>'
    ) if g else ''
    noscript_fix = (
        '<noscript><style>body.gate-pending .chapter-body,body.gate-pending .examples{display:block!important}</style></noscript>'
    ) if g else ''
    html = head(f'{ch["nav_num"]} · {ch["title"]} | 算术张量几何学习地图', ch.get("desc", ch["subtitle"]), root)
    html += f"""
<body data-page="{ch["id"]}" data-root="{root}" data-chapter="{ch.get("num_label", ch["num"])}"{body_class}>
{noscript_fix}
{topbar(root)}
<div class="layout">
{sidebar_html(chapters, groups, ch["id"], root)}
<main class="main" id="main">
  <div class="chapter-layout">
  <article class="chapter">
    {crumbs}
    <header class="chapter-head" id="{article_id}">
      <div class="kicker">{ch["kicker"]}</div>
      <h1>{ch["title"]}</h1>
      <p class="chapter-sub">{ch["subtitle"]}</p>
      <div class="chips">{chips}</div>
      {goals_html}
    </header>
    {gate_html}
    {gate_lock_note}
    <div class="chapter-body tex2jax_process">
      {ch["body"]}
    </div>
    {ex_html}
    <nav class="chapter-nav" aria-label="章节翻页">
      {prev_html}
      {next_html}
    </nav>
  </article>
  <aside class="toc" id="toc" aria-label="本页目录"><div class="toc-title">本页目录</div><nav id="tocNav"></nav></aside>
  </div>
</main>
</div>
{footer(root)}
<script defer src="{root}assets/app.js"></script>
</body>
</html>"""
    return html


def index_page(chapters, groups, body, hero_svg):
    root = "./"
    html = head("算术张量几何 · 从小学到教授级的学习地图", "从计数、距离、矩阵与张量出发，不跳步地走到算术张量几何（Arithmetic Tensor Geometry）的 2026 年前沿预印本；含逐符号公式解释、可视化插图、例题与先修门禁。", root)
    html += f"""
<body data-page="home" data-root="{root}">
{topbar(root)}
<div class="layout">
{sidebar_html(chapters, groups, "home", root)}
<main class="main" id="main">
  <div class="chapter-layout">
  <div class="home-body tex2jax_process">
    <section class="home-hero">
      <div class="hero-copy">
        <div class="hero-kicker">从 1+1 到 2026 年研究前沿</div>
        <h1>算术张量<br><span class="title-accent">几何</span>学习地图</h1>
        <p class="hero-sub">一条<strong>不跳步</strong>的学习路线：从数数、距离和半周长出发，经过矩阵、张量、数域与赋值，抵达“共享标签为什么至少花费凸包半周长”的现代理论。</p>
        <div class="hero-cta">
          <a class="btn btn-primary" id="continueBtn" href="chapters/00-orientation.html" data-finish-href="chapters/09-exam.html">从第 0 章开始</a>
          <a class="btn btn-ghost" href="#roadmap">查看完整路线</a>
        </div>
        <p class="hero-note">先校准一个事实：<strong>Arithmetic Tensor Geometry</strong>（算术张量几何）是 2026 年 11–12 月由 OpenAI 预印本系列提出的新研究框架，不是已有几十年教科书的成熟学科。本站严格区分“标准先修知识”“新预印本定义与定理”“预印本声称的应用”，不把前沿预印本伪装成定论。</p>
      </div>
      <div class="hero-art">{hero_svg}</div>
    </section>

    <div class="status-banner">
      <div class="status-main"><b>你的学习进度</b><span class="muted">（仅保存在本机浏览器）</span>
        <div class="progress-track"><div class="progress-fill" data-progress-fill></div></div>
      </div>
      <div class="center"><div class="small muted">已通过先修门禁</div><b data-progress-text>0 / 10</b></div>
      <a class="btn btn-primary btn-small" href="#roadmap">选择阶段</a>
    </div>

    <section class="home-section" id="truth">
      <div class="home-section-head">
        <h2><span class="h2-num">先</span><span>先校准三件事</span></h2>
        <p>这三件事决定了本站如何讲、讲到什么程度，以及哪些话不能说。</p>
      </div>
      <div class="truth-grid">
        <div class="truth-card ok">
          <div class="t-kicker">定位</div>
          <h3>它研究什么？</h3>
          <p>把张量的各个指标放到平面或 Hilbert 空间的“站点”上；局部线性映射不能增加某种“价格”，而一个被多个站点共享的标签，其价格被 Euclidean 几何强制为凸包的<strong>归一化均宽</strong>（平面上即半周长）乘以标签比特数。再把同一张量放到数域的各个位（无穷位与素数位）上比较。</p>
        </div>
        <div class="truth-card warn">
          <div class="t-kicker">证据状态</div>
          <h3>它是成熟学科吗？</h3>
          <p><strong>不是。</strong>核心文本是 OpenAI Math Release 的预印本（2026-11-24、2026-12-09/11、2026-12-14），没有记录显示已经过同行评议。部分命题有 Lean 形式化，但形式化只覆盖特定陈述，不等于整篇论文已被独立复核。</p>
        </div>
        <div class="truth-card">
          <div class="t-kicker">先修地基</div>
          <h3>哪些是标准数学？</h3>
          <p>初等数论、线性代数、张量积、抽象代数、代数数论、赋值与乘积公式、凸几何、熵、Strassen 的张量渐近谱、Hodge 理论等，都是标准内容。新预印本做的是把这些工具组织成一个新框架，而不是凭空发明一套无法检验的符号。</p>
        </div>
      </div>
      {callout("先读这一页再出发", "要完整理解“为什么新定义不算凭空捏造”，先读 <a href='chapters/00-orientation.html'>第 0 章：术语、来源与边界</a>。它会给出原始文献、概念地图，以及阅读新预印本时必须保持的证据标准。", "warning")}
    </section>

    <section class="home-section" id="roadmap">
      <div class="home-section-head">
        <h2><span class="h2-num">路</span><span>十个门禁，一条不跳步的路线</span></h2>
        <p>每个学习阶段（第 1–8 章、4A 高斯素数专题与第 9 章验收）顶部都有一道“先修门禁”，共 10 道，测试的是进入该阶段所需的上一阶段知识。未通过时本章正文与例题保持锁定，只显示门禁、回补链接和上一页；通过后才解锁正文、例题与下一章。答错会立刻标出原因与回补位置。</p>
      </div>
      <div class="roadmap">
        __ROADMAP__
      </div>
    </section>

    <section class="home-section" id="method">
      <div class="home-section-head">
        <h2><span class="h2-num">法</span><span>本站怎样保证“不跳步”</span></h2>
        <p>不是一句口号，而是四条可以检查的结构约束。</p>
      </div>
      <div class="method-grid">
        <div class="method-card"><span class="m-num">1</span><h3>门禁先于正文</h3><p>每个学习阶段进入前先做先修检查；检查的是上一阶段的真正基础，而不是本章新知识。未通过时正文、例题与下一章按钮全部锁定，只显示门禁卡片和回补链接；通过后立即展开。</p></div>
        <div class="method-card"><span class="m-num">2</span><h3>每个公式紧跟符号表</h3><p>所有独立展示的公式下方都紧贴“符号解释”。下标、上标、定义域、范数、对数底数、随机变量与“在哪里取值”都逐项说明。</p></div>
        <div class="method-card"><span class="m-num">3</span><h3>图先解释，再进入形式化</h3><p>每幅图都有“读图”提示，先建立可观察的几何/算术直觉，再写定义与定理，避免用术语堆砌掩盖跳跃。</p></div>
        <div class="method-card"><span class="m-num">4</span><h3>例题带步骤，自评有记录</h3><p>例题只给提示与完整参考答案，不直接剧透。做完可勾选“已独立完成”，进度保存在你的浏览器中，刷新不丢。</p></div>
      </div>
    </section>

    <section class="home-section" id="sources-home">
      <div class="home-section-head">
        <h2><span class="h2-num">源</span><span>主要文献（版本 2026-12-16）</span></h2>
        <p>课程正文以这些一手预印本为准；标准教材只作为先修背景，不用营销稿代替原文。</p>
      </div>
      <ul class="ref-list">
        <li><b>OpenAI (2026-11-24).</b> <a href="https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf" target="_blank" rel="noopener">Euclidean geometry in the asymptotic spectrum of tensors</a>. OpenAI Math Release preprint.</li>
        <li><b>OpenAI (2026-12-11 edition; 论文标注 December 9, 2026).</b> <a href="https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf" target="_blank" rel="noopener">Arithmetic tensor geometry</a>. OpenAI Math Release preprint.</li>
        <li><b>OpenAI (2026-12-11 edition).</b> <a href="https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf" target="_blank" rel="noopener">Adelic comparison for tensors and Hodge filtrations</a>. OpenAI Math Release preprint.</li>
        <li><b>OpenAI (2026-12-14).</b> <a href="https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf" target="_blank" rel="noopener">Simultaneous adelic comparison and arithmetic tensor geometry</a>. OpenAI Math Release preprint.</li>
        <li><b>Pengbin Feng (2026-12-14).</b> <a href="https://arxiv.org/abs/2612.21913v1" target="_blank" rel="noopener">Arithmetic Tensor Geometry and the Cost of Sharing Information</a>. arXiv:2612.21913v1 [stat.AP]. 教学性综述，非同行评议的原始证明来源。</li>
      </ul>
      <p class="small">完整文献、标准先修参考与版本声明见 <a href="chapters/11-references.html">文献与版本页</a>。</p>
    </section>
  </div>
  <aside class="toc" id="toc" aria-label="本页目录"><div class="toc-title">本页目录</div><nav id="tocNav"></nav></aside>
  </div>
</main>
</div>
{footer(root)}
<script defer src="{root}assets/app.js"></script>
</body>
</html>"""
    return html