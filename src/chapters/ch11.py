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
        ("[P1] Euclidean geometry in the asymptotic spectrum of tensors", "2026-11-24",
         r"构建任意维谱平坦空间与平面欧氏价格定理：\(H(D_I(d))=\Delta(I)\log_2 d\)，并证明每个有限配置都有谱点取到该价格。本站第 5 章与第 8 章 8.2–8.3 节使用。",
         "https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf"),
        ("[P2] Arithmetic tensor geometry", "2026-12-11（论文标注 December 9, 2026）",
         "本路线的主论文：Theorem 1.1 双误差界、Theorem 2.1 秩界、§3 谱点与距离、§5 模谱平坦空间、§8 一般维数双误差、§9–§15 模谱平坦空间存在性、§16–§17 域迹与矩阵乘法证书。本站第 5、6、8 章使用。",
         "https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf"),
        ("[P3] Adelic comparison for tensors and Hodge filtrations", "2026-12-11",
         r"Theorem A.1：单一几何泛函 \(H\) 与各位局部泛函 \(P_v\) 的比较、间隙受高度控制；以及其在 Hodge 过滤上的应用 Theorem H.1。本站第 0 章术语原文核对与第 7、8 章使用（Theorem H.1 只述不证）。",
         "https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf"),
        ("[P4] Simultaneous adelic comparison and arithmetic tensor geometry", "2026-12-14",
         r"Theorem 1.3：同一几何泛函与每素数一个概率律，对所有张量与所有尺度 \(\lambda>0\) 同时有效的 Adelic 比较；以及矩阵 Smith 因子不等式。本站第 7 章使用。",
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

    b.append('<h2 id="review"><span class="h2-num">11.2</span><span>教学综述（二手材料，仅作导读）</span></h2>')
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
        ],
        caption="表 11.1　标准先修文献"
    ))

    b.append('<h2 id="notes"><span class="h2-num">11.4</span><span>版本、引用与证据状态声明</span></h2>')
    b.append(checklist(
        "本站使用与核对原则",
        [
            "版本基准：站点内容编写于 2026-12-16，对应 [P1] 2026-11-24、[P2] 2026-12-11、[P3] 2026-12-11、[P4] 2026-12-14 四个版本的预印本；若原文更新，定理编号或常数可能改变。",
            "引用策略：前沿部分标为 B（预印本定理）或 C（预印本声称的应用）；标准先修标为 A；教学类比标为 D，绝不把 D 当作定理。",
            "术语策略：只把预印本或标准文献中明确定义的词作为数学术语；“算术张量几何”作为研究框架名称使用，不虚构“算术张量流形”“张量黎曼曲率”等对象。",
            "形式化与后续更新说明：2026-12-14 预印本系列另有 Family 385（含 Beal 猜想）等后续更新，均按 C 级处理；相关 Lean 形式化代码只覆盖部分特定形式陈述，并未覆盖全部中间引理（参见 [R2] p. 124–125），不等同于整篇论文通过独立期刊同行评议。",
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