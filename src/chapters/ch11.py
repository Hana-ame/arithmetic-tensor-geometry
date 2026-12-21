# -*- coding: utf-8 -*-
from components import callout, table, source_box, checklist


def build():
    b = []
    b.append(r'''
<p class="lead">本页列出一手预印本、教学综述与标准先修文献，并说明本站的版本与证据边界。所有前沿结论都以 2026 年 11–12 月的 OpenAI Math 预印本版本为准；预印本可能继续更新，阅读原文时请先核对日期与版本。</p>
''')

    b.append('<h2 id="primary"><span class="h2-num">11.1</span><span>一手预印本（OpenAI Math，2026 年 11–12 月）</span></h2>')
    b.append(r'''
<p>这四篇是本站第 5–8 章的直接来源。本站已下载 PDF 并抽取文本逐条核对定理陈述；其中 Theorem 1.1 括号、Theorem A.1 的 \(\mathrm{soft}\) 规则、Theorem 1.3 的 Smith 因子不等式正指数形式，均对照过原 PDF 页面渲染图。原文链接如下：</p>
''')
    refs = [
        ("[P1] Euclidean geometry in the asymptotic spectrum of tensors", "2026-11-24（社区修订版 2026-12-10）",
         r"构建任意维谱平坦空间与平面欧氏价格定理：\(H(D_I(d))=\Delta(I)\log_2 d\)，并证明每个有限配置都有谱点取到该价格。2026-12-10 社区修订版（<code>oai-math-revised</code>，由 Paul Tupper 在 Issue #99 提出）增补了对 Bryant–Tupper (2012/2014/2024/2026) 多样性理论的引用，同时注明尚无人核对 Lean 陈述与论文主张是否一致；此外，Family 379 中关于 \(\omega = 9/4\) 的 Lean 4 形式化是在<strong>无除法形式算术电路（division-free formal arithmetic circuits）</strong>口径下完成的。本站第 5 章、第 05A 章与第 8 章 8.2–8.3 节使用。",
         "https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf"),
        ("[P2] Arithmetic tensor geometry", "2026-12-11（论文标注 December 9, 2026）",
         "本路线的主论文：Theorem 1.1 双误差界、Theorem 2.1 秩界、§3 谱点与距离、§5 模谱平坦空间、§8 一般维数双误差、§9–§15 模谱平坦空间存在性、§16–§17 域迹与矩阵乘法证书。据 OpenAI Family 382 范围说明，其 Lean 形式化未覆盖本篇一般张量界、单值性定理与 Mumford–Tate 猜想。本站第 5、6、8 章使用。",
         "https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf"),
        ("[P3] Adelic comparison for tensors and Hodge filtrations", "2026-12-11",
         r"Theorem A.1：单一几何泛函 \(H\) 与各位局部泛函 \(P_v\) 的比较、间隙受高度控制；以及其在 Hodge 过滤上的应用 Theorem H.1。该篇的 Hodge 过滤比较（Theorem H.1）目前不在 OpenAI Lean 形式化覆盖清单内。本站第 0 章术语原文核对与第 7、8、08B 章使用（Theorem H.1 只述不证）。",
         "https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf"),
        ("[P4] Simultaneous adelic comparison and arithmetic tensor geometry", "2026-12-14",
         r"Theorem 1.3（“One law for all tensors”）：同一几何泛函与每素数一个概率律，对所有张量与所有尺度 \(\lambda>0\) 同时有效的 Adelic 比较；以及矩阵 Smith 因子不等式。据 OpenAI Family 385 范围说明，该族 Lean 证明仅覆盖 Beal 猜想与 Fermat 大定理（且路线不同于第一篇论文），未覆盖本篇一般同时构造。本站第 7 章使用。",
         "https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf"),
    ]
    for title, date, note, url in refs:
        b.append(source_box(
            f'<p><b>{title}</b>　<span class="muted">{date} · OpenAI Math preprint</span></p>'
            f'<p>{note}</p>'
            f'<p><a href="{url}" target="_blank" rel="noopener">原 PDF：{url}</a></p>'
        ))
    b.append(callout(
        "预印本仓库与未使用条目",
        '四篇论文均位于 <a href="https://github.com/openai/math" target="_blank" rel="noopener">github.com/openai/math</a> 的 <code>preprints/</code> 目录。该目录另有《Schanuel\'s conjecture》（December 11, 2026）等预印本；本站没有下载核对，也未把其结论写入课程。',
        "note"
    ))

    b.append('<h2 id="review"><span class="h2-num">11.2</span><span>教学综述、独立审计与后续研究（二手与扩展材料）</span></h2>')
    b.append(source_box(
        '<p><b>[R1] Pengbin Feng, “Arithmetic Tensor Geometry and the Cost of Sharing Information”</b>　<span class="muted">arXiv:2612.21913v1 [stat.AP], 2026-12-14 · University of Southern California</span></p>'
        '<p>面向广泛读者的教学综述，含共享比特成本、矩阵乘法、误差与若干猜想的联系。本站只把它当二手导读：示例直觉可参考，证明与定理陈述一律回到 [P1]–[P4] 与标准文献。综述摘要中关于 abc、扩展 Riemann 猜想与 Schanuel 猜想等的表述，本站未逐项核对，不作为课程结论。</p>'
        '<p><a href="https://arxiv.org/abs/2612.21913v1" target="_blank" rel="noopener">arXiv 摘要页</a> · '
        '<a href="https://arxiv.org/pdf/2612.21913v1" target="_blank" rel="noopener">PDF</a> · '
        '<a href="https://arxiv.org/html/2612.21913v1" target="_blank" rel="noopener">HTML 版</a></p>'
    ))
    b.append(source_box(
        '<p><b>[R2] @perelman020306, “Arithmetic Tensor Geometry Done Right”</b>　<span class="muted">2026-12 · 公开在线讲义与 126 页 PDF</span></p>'
        '<p>以极小反例、初等证明与有限 \(n\) 数值算例见长的英文二手教材，覆盖两比特加法表、半周长定标与选点、冒名顶替矩阵、Smith 因子 8 行初等证明以及四大数论应用的四步反证模板。注意原书全篇统一使用 \(\log=\log_2\)，本站附录 A 在引入其 Adelic 章节公式时已统一换算为自然对数 \(\ln\) 以对齐第 4、7、10 章；书中第 14–17 章的数论大猜想应用均按本站标准归为 C 级。</p>'
        '<p><a href="https://perelmanai.github.io/atg/" target="_blank" rel="noopener">课程主页与交互示例</a> · '
        '<a href="https://perelmanai.github.io/atg/book.pdf" target="_blank" rel="noopener">book.pdf（126 页）</a></p>'
    ))
    b.append(source_box(
        '<p><b>[R3] Andrew Sutherland (MIT), “Verification Status: ERH, abc, Beal, Schanuel, and Weak BSD (Family 386)”</b>　<span class="muted">2026-12-14 至 2026-12-20 · MIT Mathematics</span></p>'
        '<p>外部数学家在无网络沙箱中对 OpenAI Lean 形式化进行的独立重放审计：Family 384（ERH，1,081 模块 / 199,784 行）通过多套独立 Lean 内核重放器与声明比对工具（<code>leanchecker</code>、<code>lean4lean</code>、<code>nanoda</code>、<code>con-leche</code>、<code>con-ron</code> 与 <code>comparator</code>），仅使用标准三公理（<code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>），且挑战陈述文本匹配 Google DeepMind <code>formal-conjectures</code>；同期亦发布 Beal（12-15）与 Schanuel（12-19）核查日志。页面明确区分“形式挑战通过内核检查”与“形式陈述等价于论文主张”。</p>'
        '<p><a href="https://math.mit.edu/~drew/erh/" target="_blank" rel="noopener">ERH 核查页</a> · '
        '<a href="https://math.mit.edu/~drew/beal/" target="_blank" rel="noopener">Beal 核查页</a> · '
        '<a href="https://math.mit.edu/~drew/schanuel/" target="_blank" rel="noopener">Schanuel 核查页</a> · <a href="https://math.mit.edu/~drew/openai-bsd/" target="_blank" rel="noopener">Weak BSD / Family 386 核查页（12-20，48/48 通过）</a></p>'
    ))
    b.append(source_box(
        '<p><b>[R4] Michael O. Rubinstein (University of Waterloo), “OpenAI\x27s proof of the Extended Riemann Hypothesis &amp; Reading Guide”</b>　<span class="muted">2026-12-12（Guide v1.1 于 2026-12-14 更新）</span></p>'
        '<p>独立完成 OpenAI ERH Lean 证明的内核复核（全部检查通过），并发布面向数论读者的导读指南，阐明算术张量几何如何以带位置张量替代 Chebyshev 方法中的整数以防止舍入误差淹没余量，同时重申内核通过与人工语义审查的边界。</p>'
        '<p><a href="https://www.math.uwaterloo.ca/~mrubinst/openai_erh/" target="_blank" rel="noopener">项目主页</a> · '
        '<a href="https://www.math.uwaterloo.ca/~mrubinst/openai_erh/openai-rh-guide.pdf" target="_blank" rel="noopener">Reading Guide PDF（v1.1）</a></p>'
    ))
    b.append(source_box(
        '<p><b>[R5] “Asymptotic Spectral Geometry and the Complexity of Tensors”</b>　<span class="muted">arXiv:2611.38525v3 [cs.CC], 2026-12-07</span></p>'
        r'<p>独立的计算复杂性理论预印本，综合 OpenAI 的 \(\omega_{\mathbb{C}}\le 9/4\) 上界与 11 月 24 日欧氏/CAT(0) 谱实现定理（\(\omega_{\mathbb{F}}=9/4\)），在同一谱几何框架下统一处理张量秩与算术电路下界。</p>'
        '<p><a href="https://arxiv.org/html/2611.38525v3" target="_blank" rel="noopener">arXiv HTML 版（v3）</a></p>'
    ))
    b.append(source_box(
        '<p><b>[R6] Tokuhiro Eto 导读（<code>hexagon:2612.01637v1</code>）与独立 Hexagon 预印本（<code>hexagon:2612.01899v3</code>）</b>　<span class="muted">2026-12-13 与 2026-12-15</span></p>'
        r"<p>Tokuhiro Eto 的《Reading OpenAI's Proof of the Extended Riemann Hypothesis: An Introduction to Arithmetic Tensor Geometry》（<code>hexagon:2612.01637v1</code>）系统介绍了算术张量几何在 ERH 中的双边夹逼结构（上界来自乘积公式与素数计数，下界来自凸/谱几何与 \(q\) 进制数字构造）；另一篇独立 Hexagon 预印本《An alternative proof of the extended Riemann hypothesis》（<code>hexagon:2612.01899v3</code>）将 Alpöge 路线与 OpenAI <code>[P3]</code> 的 Theorem A.1 结合提出替代证明思路。两者均为未同行评议的预印本/导读。</p>"
        '<p><a href="https://hexagonmath.org/2612.01899v3" target="_blank" rel="noopener">hexagon:2612.01899v3</a></p>'
    ))
    b.append(source_box(
        '<p><b>[R7] MathOverflow Q518206 与 oai-math-revised 社区修订记录</b>　<span class="muted">2026-11-25 至 2026-12-16 持续更新</span></p>'
        '<p>MathOverflow 专题讨论（Wojowu、Will Sawin、Dylan Thurston 等参与）拆解了 <code>[P1]</code> 从 Strassen 渐近谱到欧氏均宽与 CAT(0) 空间的主线；<code>oai-math-revised</code> 社区仓库记录了 2026-12-10 对 <code>[P1]</code> 补加 Bryant–Tupper 多样性引文的修订历史与 Lean 范围说明。</p>'
        '<p><a href="https://mathoverflow.net/questions/518206/what-is-the-main-new-idea-in-euclidean-geometry-in-the-asymptotic-spectrum-of-t" target="_blank" rel="noopener">MathOverflow Q518206</a> · '
        '<a href="https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/" target="_blank" rel="noopener">oai-math-revised 社区修订页</a></p>'
    ))

    b.append(source_box(
        '<p><b>[R8] OpenAI Math Release Family 386（2026-12-19）与 CM 阿贝尔簇 Hodge 猜想（2026-09-30）</b>　<span class="muted">C 级前沿声称</span></p>'
        r'<p><b>Family 386（4 篇预印本）：</b>含 896 页主论文（宣称证明所有 \(E/\mathbb{Q}\) 的弱 BSD 秩等式 \(\operatorname{rank}E(\mathbb{Q})=\operatorname{ord}_{s=1}L(E,s)\)，并明确注明未确定一般首项 Taylor 系数）、985 页椭圆曲线 \(L\)-函数及其对称幂黎曼猜想、602 页数域阿贝尔簇 Tate–Shafarevich 群 \(\Sha\) 有限性，以及 79 页正特征除子 Tate 猜想与全局函数域完整 BSD 公式。2026-12-20 MIT 的 Andrew Sutherland 对其 Lean 导出（含 <code>WeierstrassCurve.Affine.Rat.weakBSD</code>、<code>finite_tateShafarevich</code>、提取出的 <code>EllipticRH.lean</code> 与函数域完整 BSD，含 Mathlib 共约 14,694 模块 / 160 万行代码）完成独立内核重放，全部 48 项检验通过。<br><b>Hodge 猜想方向：</b>仓库另含 CM 型复射影阿贝尔簇有理 Hodge 猜想特例（2026-09-30 发布、10-29 补加 Lean 形式化；10-07 曾因符号错误撤回 3 篇相关预印本），一般光滑射影簇 Hodge 猜想仍未解决。详见 <a href="08b-hodge-bsd-atg.html">第 08B 章</a>。</p>'
        '<p><a href="https://math.mit.edu/~drew/openai-bsd/" target="_blank" rel="noopener">Andrew Sutherland (MIT) Weak BSD 核查页</a> · '
        '<a href="https://github.com/openai/math/blob/main/history.md" target="_blank" rel="noopener">OpenAI Math Release history.md</a></p>'
    ))

    b.append('<h2 id="standard"><span class="h2-num">11.3</span><span>标准先修文献（A 级）</span></h2>')
    b.append(r'''
<p>下列文献不属于本站的新结果，但为第 1–8 章（含 4A 高斯素数专题）提供了标准定义与定理背景；本站中的 A 级陈述都以这类标准教材或已发表期刊论文为依据。</p>
''')
    b.append(table(
        ["文献", "用途", "证据等级"],
        [
            ['V. Strassen, “The asymptotic spectrum of tensors”, <i>J. Reine Angew. Math.</i> 384 (1988), 102–152.', "张量渐近谱、谱点公理、渐近比较定理的源头", "A · 已发表期刊论文"],
            ['M. Christandl, P. Vrana, J. Zuiddam, “Universal points in the asymptotic spectrum of tensors”, <i>J. Amer. Math. Soc.</i> 36(1) (2023), 31–79; arXiv:1709.07851.', "谱点的量子泛函例子、直和与张量积公理的现代处理", "A · 已发表期刊论文"],
            ['D. Bryant, P. F. Tupper, “Hyperconvexity and tight-span theory for diversities”, <i>Adv. Math.</i> 231(6) (2012), 3172–3198; doi:10.1016/j.aim.2012.08.008；arXiv:1006.1095.', "多样性（diversity）与均宽多样性；预印本中均宽公式的来源", "A · 已发表期刊论文"],
            ['D. Bryant, P. F. Tupper, “Diversities and the geometry of hypergraphs”, <i>Discrete Math. Theor. Comput. Sci.</i> 16(2) (2014), 1–20.', "超图多样性、切割表示与均宽的关系", "A · 已发表期刊论文"],
            ['D. Bryant, P. F. Tupper, “Linear and sublinear diversities”, arXiv:2412.07092v3（2026-03-03 修订）.', "线性/次线性多样性；预印本引用的最新均宽处理", "A-/预印本 · 辅助参考"],
            ['J. Neukirch, <i>Algebraic Number Theory</i>, Grundlehren der mathematischen Wissenschaften 322, Springer, 1999.', r"数域、整数环、素理想分解 \(e,f\)、位与乘积公式", "A · 标准研究生教材"],
            ['K. Ireland, M. Rosen, <i>A Classical Introduction to Modern Number Theory</i>, Graduate Texts in Mathematics 84, 2nd ed., Springer, 1990.', r"高斯整数 \(\mathbb Z[i]\) 的欧几里得除法与唯一分解、两平方和定理、高斯素数分类（4A 专题）", "A · 标准研究生教材"],
            ['C. Voisin, <i>Hodge Theory and Complex Algebraic Geometry I/II</i>, Cambridge Studies in Advanced Mathematics 76/77, Cambridge University Press, 2002/2003.', "Hodge 过滤、Griffiths 横截性、Gauss–Manin 联络的标准背景", "A · 标准研究生教材"],
            ['M. R. Bridson, A. Haefliger, <i>Metric Spaces of Non-Positive Curvature</i>, Grundlehren der mathematischen Wissenschaften 319, Springer, 1999.', r"测地度量空间、\(\mathrm{CAT}(0)\) 比较三角形定义与 Bruhat–Tits（CN）中点不等式等价性（第 8 章 §8.3）", "A · 标准研究生教材"],
        ],
        caption="表 11.1　标准先修文献"
    ))

    b.append('<h2 id="notes"><span class="h2-num">11.4</span><span>版本、引用与证据状态声明</span></h2>')
    b.append(checklist(
        "本站使用与核对原则",
        [
            "版本基准：站点内容与外部核查批注更新至 2026-12-20，对应 [P1] 2026-11-24（含 2026-12-10 社区修订版）、[P2] 2026-12-11、[P3] 2026-12-11、[P4] 2026-12-14 四个版本的预印本；若原文更新，定理编号或常数可能改变。",
            "引用策略：前沿部分标为 B（预印本定理）或 C（预印本声称的应用）；标准先修标为 A；教学类比标为 D，绝不把 D 当作定理。",
            "术语策略：只把预印本或标准文献中明确定义的词作为数学术语；“算术张量几何”作为研究框架名称使用，不虚构“算术张量流形”“张量黎曼曲率”等对象。",
            "三层验证与形式化缺口说明：尽管 Andrew Sutherland（MIT）与 Michael Rubinstein（Waterloo）于 2026-12-12 至 12-20 独立通过了 ERH/abc/Beal/Schanuel/弱 BSD（Family 386） 等挑战文件的 Lean 内核重放（Layer 1），但 OpenAI README 注明全仓库仅约 42% 顶层结果已形式化，且 Family 379 中 ω = 9/4 的 Lean 形式化仅在无除法形式算术电路口径下完成，Family 382 未覆盖 [P2] 一般张量界与 [P3] Hodge 过滤比较，Family 385 未覆盖 [P4] 的同时 Adelic 比较构造；Layer 1 不等于形式陈述与论文完全等价（Layer 2），更不等同于独立期刊同行评议（Layer 3）。所有外部大猜想应用均按 C 级处理。",
            "错误责任：本站是学习路线与导读，不是同行评议来源；引用定理陈述以原文 PDF 为准。如发现本站转述与原文冲突，以原文版本和已发表标准文献为准。",
        ]
    ))
    b.append(callout(
        "如何引用本站",
        "若你在笔记或讨论中使用本站的路线图，建议同时引用原始四篇预印本与标准文献；本站只作为教学组织与可视化辅助，不替代原文证明。",
        "note"
    ))

    ch = {
        "id": "11-references",
        "num": 11,
        "nav_num": "11",
        "nav_title": "文献、版本与证据声明",
        "short": "文献与声明",
        "title": "文献、版本与证据状态声明",
        "kicker": "第 11 章 · 文献页",
        "subtitle": "四篇 OpenAI Math 预印本、Pengbin Feng 教学综述、Strassen / Christandl–Vrana–Zuiddam / Bryant–Tupper / Neukirch / Voisin 标准文献，以及本站的版本与证据边界声明。",
        "stage": "全路线文献",
        "duration": "查阅 10 分钟",
        "prereq": ["建议先读第 0 章与第 8 章"],
        "desc": "算术张量几何学习路线的文献页：一手预印本链接、标准先修文献、版本日期、证据等级与引用声明。",
        "goals": [
            "找到四篇一手预印本的原文链接与使用范围",
            "区分一手预印本、教学综述与标准先修文献",
            "了解本站的证据等级、术语边界与版本声明",
        ],
        "body": "".join(b),
        "examples": [],
        "gate": None,
    }
    return ch