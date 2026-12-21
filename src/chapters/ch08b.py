# -*- coding: utf-8 -*-
"""Chapter 08B: Hodge Conjecture, BSD Conjecture, and Their Connections via ATG."""
from components import callout, formula, h2, h3, source_box, table


def build():
    body = []

    body.append(callout(
        "本章范围与证据口径（截至 2026-12-20）",
        r"<p>在千禧年大奖问题中，<strong>Hodge 猜想</strong>与 <strong>Birch–Swinnerton-Dyer（BSD）猜想</strong>都处于代数几何与算术几何的交汇处。本章分别拆解算术张量几何（ATG）与这两大猜想的具体关系，并在第三节系统说明 <strong>ATG、Hodge 猜想与 BSD 猜想三者之间的深层数学联系</strong>。</p>"
        r"<p>先划清一条事实边界：截至 2026-12-20，<strong>一般光滑射影簇的 Hodge 猜想并未被 ATG 解决</strong>（公开仓库仅含 CM 阿贝尔簇特例与基于 Hodge 过滤的 Mumford–Tate / 周期关系预印本）；<strong>BSD 猜想方面，2026-12-19 的 Family 386 宣称证明的是 \(E/\mathbb{Q}\) 的弱 BSD（秩等式）</strong>，并明确注明一般情形的首项 Taylor 系数尚未确定。所有相关前沿应用均归为 <b>C 级</b>（待第二层规范等价性审计与第三层期刊同行评议）。</p>",
        "warning",
    ))

    # ------------------------------------------------------------------
    # 8B.1 Hodge Conjecture & ATG
    # ------------------------------------------------------------------
    body.append(h2("hodge-and-atg", "8B.1", "Hodge 猜想与 ATG：定理边界、CM 特例与 Hodge 过滤路径"))
    body.append(
        r"<p>设 \(X\) 为复数域 \(\mathbb{C}\) 上的光滑射影代数簇。其奇异上同调具有 Hodge 分解 \(H^{2p}(X,\mathbb{C}) = \bigoplus_{r+s=2p} H^{r,s}(X)\)。<strong>有理 Hodge 猜想</strong>断言：每个有理 Hodge 类 \(\alpha \in H^{2p}(X,\mathbb{Q}) \cap H^{p,p}(X)\) 都是 \(X\) 上余维数为 \(p\) 的代数子簇基本类的有理线性组合。</p>"
    )
    body.append(
        r"<p>在 2026 年的 OpenAI 预印本系列中，涉及 Hodge 理论的工作必须严格区分为两个层面，不可混为一谈：</p>"
        r"<ol>"
        r"<li><strong>特例结果（尚未触及一般 Hodge 猜想）：</strong>2026-09-30 发布的预印本《<i>The rational Hodge conjecture for CM abelian varieties</i>》（2026-10-29 补加 Lean 形式化）宣称证明了<strong>复乘（CM）型复射影阿贝尔簇</strong>的有理 Hodge 猜想。该结论仅覆盖 CM 阿贝尔簇这一特殊簇类；此外，仓库在 2026-10-07 曾因符号错误撤回 3 篇涉及 K3 曲面乘积与分裂八维阿贝尔簇 Weil 类的 Hodge 猜想预印本，说明高维代数闭链构造对符号与相消条件高度敏感。</li>"
        r"<li><strong>ATG 直接介入的核心路径（Family 382，2026-12-12）：</strong>ATG 并非直接为一般射影簇构造代数子簇，而是通过 <code>[P3]</code>《<i>Adelic comparison for tensors and Hodge filtrations</i>》（<strong>Theorem H.1</strong>）及其同伴论文《<i>Monodromy and algebraic relations among periods</i>》《<i>The Mumford–Tate conjecture for abelian varieties</i>》，将上同调的 <strong>Hodge 过滤</strong>与周期比较同构编码进张量放置框架。</li>"
        r"</ol>"
    )

    body.append(formula(
        r"\Phi_S^{\mathrm{dR}}\!\big(Y_{\mathrm{coh}},\, F^\bullet\big) \;\longleftrightarrow\; \Phi_S^{\mathrm{B},\,\ell}\!\big(Y_{\mathrm{coh}}\big) \qquad (\text{Theorem H.1 · Hodge 过滤与 Adelic 比较})",
        [
            (r"Y_{\mathrm{coh}}", "由光滑射影簇上同调群的杯积（cup product）或张量结构诱导的多线性张量。"),
            (r"F^\bullet", r"de Rham 上同调上的 Hodge 过滤（\(F^p H^k_{\mathrm{dR}}(X) = \bigoplus_{r \ge p} H^{r,k-r}\)），记录复结构下的全纯微分阶数。"),
            (r"\Phi_S^{\mathrm{dR}},\, \Phi_S^{\mathrm{B},\,\ell}", "分别在阿基米德位（Betti/de Rham 周期比较）与非阿基米德位（\(\ell\)-adic / \(p\)-adic 比较）下，对应几何配置 \(S\) 的谱价格泛函。"),
            (r"\text{目标作用}", "约束周期之间的代数关系并推进阿贝尔簇的 Mumford–Tate 猜想（桥接 Hodge 群与 \(\ell\)-adic 伽罗瓦群的李代数），而不是直接对一般簇构造代数闭链。"),
        ],
        label="式 (8B.1) · ATG 介入 Hodge 理论的结构接口（Theorem H.1）",
    ))

    body.append(
        r"<p>简言之，ATG 在 Hodge 方向上真正发挥作用的机制是：把“不同上同调理论之间的比较同构（Betti–de Rham 周期矩阵与 \(p\)-adic 比较）”转化为同一代数张量在不同位上的几何谱泛函比较，借此导出周期的超越性/代数无关性估计以及 Mumford–Tate 群的刚性约束。</p>"
    )

    # ------------------------------------------------------------------
    # 8B.2 BSD Conjecture & ATG
    # ------------------------------------------------------------------
    body.append(h2("bsd-and-atg", "8B.2", "BSD 猜想与 ATG：Family 386 的双向不等式拆解"))
    body.append(
        r"<p>设 \(E/\mathbb{Q}\) 为定义在有理数域上的椭圆曲线。由 Mordell–Weil 定理，其有理点群 \(E(\mathbb{Q}) \cong \mathbb{Z}^r \oplus E(\mathbb{Q})_{\mathrm{tors}}\) 有限生成，其中非负整数 \(r = \operatorname{rank} E(\mathbb{Q})\) 称为<strong>代数秩</strong>。另一方面，由各素数位模 \(p\) 点数 \(N_p = |E(\mathbb{F}_p)|\) 组装的 Hasse–Weil \(L\)-函数 \(L(E,s)\) 在中心点 \(s=1\) 处的零点阶 \(\operatorname{ord}_{s=1} L(E,s)\) 称为<strong>解析秩</strong>。</p>"
    )

    body.append(formula(
        r"\underbrace{\operatorname{rank} E(\mathbb{Q})}_{\text{代数秩（有理点自由生成元个数）}} \;=\; \underbrace{\operatorname{ord}_{s=1} L(E, s)}_{\text{解析秩（}L\text{-函数在 } s=1 \text{ 的零点阶）}}",
        [
            (r"E(\mathbb{Q})", "椭圆曲线 \(E\) 的有理点构成的有限生成阿贝尔群。"),
            (r"L(E,s)", "由各素数 \(p\) 处局部因子（编码 \(|E(\mathbb{F}_p)|\)）乘积定义的复解析函数，解析延拓至全平面。"),
            (r"\text{弱 BSD vs. 完整 BSD}", "上式为弱 BSD（秩猜想）；完整精细 BSD 猜想进一步要求确定 \(L^{(r)}(E,1)/r!\) 与实周期 \(\Omega_E\)、调节子 \(R_E\)、Tamagawa 数 \(\prod c_p\)、挠阶 \(|E(\mathbb{Q})_{\mathrm{tors}}|\) 及 \(|\Sha(E)|\) 的精确公式。"),
        ],
        label="式 (8B.2) · 弱 Birch–Swinnerton-Dyer（秩）猜想",
    ))

    body.append(
        r"<p>2026-12-19 OpenAI 发布的 <strong>Family 386</strong>（共 4 篇预印本）宣称在 ATG 与算术相交框架下证明了所有 \(E/\mathbb{Q}\) 的弱 BSD 猜想，并同时包含椭圆曲线 \(L\)-函数及其对称幂的黎曼猜想（985 页）、数域阿贝尔簇 Tate–Shafarevich 群 \(\Sha\) 的有限性（602 页），以及正特征除子 Tate 猜想与全局函数域完整 BSD 公式（79 页）。其主论文（896 页）采用三步双边估计结构，绕开了经典 Gross–Zagier 与 Kolyvagin 方法只能处理解析秩 \(\le 1\) 的障碍：</p>"
        r"<ol>"
        r"<li><strong>解析侧定位（椭圆曲线 \(L\)-函数的黎曼猜想）：</strong>利用同伴预印本建立有限域上 Frobenius 图相交理论的算术类比，证明 \(E/\mathbb{Q}\) 完备 \(L\)-函数的所有非平凡零点均位于临界线 \(\operatorname{Re}(s)=1\) 上，从而以最优误差阶控制各素数位点计数的分布。</li>"
        r"<li><strong>上界侧（代数秩 \(\le\) 解析秩）：</strong>证明若 \(E(\mathbb{Q})\) 存在 \(m\) 个线性无关的有理点，则迫使 \(L(E,s)\) 在 \(s=1\) 处的前 \(m\) 个 Taylor 系数全部为零，即 \(\operatorname{ord}_{s=1} L(E,s) \ge m\)。</li>"
        r"<li><strong>下界侧（解析秩 \(\le\) 代数秩）：</strong>反之，若前 \(m\) 个 Taylor 系数为零，则从算术相交中恢复零点重数并构造出 \(m\) 个线性无关的有理点，从而得出等式。</li>"
        r"</ol>"
    )
    body.append(
        r"<p><strong>明确边界与验证状态（截至 2026-12-20）：</strong>主论文明确说明<strong>并未确定一般情形下 \(E/\mathbb{Q}\) 在 \(s=1\) 处的首项 Taylor 系数</strong>，因此宣称范围是弱 BSD 秩等式而非完整精细公式。2026-12-20 MIT 的 Andrew Sutherland 对其 Lean 导出（含 <code>WeierstrassCurve.Affine.Rat.weakBSD</code>、<code>finite_tateShafarevich</code>、提取出的 <code>EllipticRH.lean</code> 及函数域完整 BSD，含 Mathlib 共约 14,694 个模块、160 万行代码）完成独立内核重放，全部 48 项检验通过；但第二层规范等价性审计与第三层人工同行评议均尚未完成。</p>"
    )

    # ------------------------------------------------------------------
    # 8B.3 Deep Connections Among ATG, Hodge, and BSD
    # ------------------------------------------------------------------
    body.append(h2("three-way-connection", "8B.3", "三者之间的深层联系：ATG、Hodge 猜想与 BSD 猜想的共同骨架"))
    body.append(
        r"<p>把 Hodge 猜想、BSD 猜想与 ATG 放在同一张数学版图上观察，会发现它们并非偶然被同一套方法触及，而是在<strong>问题本质</strong>与<strong>技术瓶颈</strong>两方面共享同一个结构骨架：</p>"
    )

    body.append(h3("bridge-analytic-algebraic", "1. 共同的问题本质：从“解析/拓扑不变量”反推“代数对象”"))
    body.append(
        r"<p>Hodge 猜想与 BSD 猜想都属于现代算术代数几何中核心的一类逆问题——<strong>给定由复分析或上同调算出的连续/解析不变量，反推离散代数几何对象的存在性与维数</strong>：</p>"
        r"<ul>"
        r"<li><strong>Hodge 猜想：</strong>由复几何的 Hodge 分解给出有理上同调类 \(\alpha \in H^{2p}(X,\mathbb{Q})\cap H^{p,p}(X)\)，问它是否必由代数子簇（代数闭链）生成。</li>"
        r"<li><strong>BSD 猜想：</strong>由各素数位局部点计数解析延拓出 \(L(E,s)\)，给出中心点 \(s=1\) 的解析零点阶，问它是否精确等于代数有理点群 \(E(\mathbb{Q})\) 的秩（且首项系数由周期、调节子与 \(\Sha\) 决定）。</li>"
        r"<li><strong>共同的理论母体（Tate / Mumford–Tate / Bloch–Kato）：</strong>在 Grothendieck 动机（motives）与 Bloch–Kato 猜想的统一视角下，Hodge 猜想对应阿基米德（复）实现中的代数闭链刻画，Tate 猜想对应 \(\ell\)-adic 实现中的对应物（这正是 Family 386 用正特征除子 Tate 猜想推出函数域完整 BSD 的原因），而 Family 382 中的 <strong>Mumford–Tate 猜想</strong>则直接架起 Hodge 群与 \(\ell\)-adic 伽罗瓦群之间的桥梁。</li>"
        r"</ul>"
    )

    body.append(h3("atg-as-common-engine", "2. ATG 在三者之间扮演的统一结构角色"))
    body.append(
        r"<p>传统方法之所以长期卡在“高维 Hodge 类难以构造”与“解析秩 \(\ge 2\) 的椭圆曲线难以构造有理点”，共同障碍在于：<strong>阿基米德位（复周期、Hodge 过滤、\(L\)-函数解析阶）与非阿基米德素数位（模 \(p\) 点计数、\(\ell\)-adic 伽罗瓦作用、\(p\)-adic 赋值）分属不同度量体系，一旦进入高维或高秩情形，单标量行列式/辅助多项式的估计余量极易被解析截断误差与低秩退化淹没。</strong></p>"
        r"<p>ATG 为这两条战线提供了三件共享的结构工具：</p>"
        r"<ol>"
        r"<li><strong>Adelic 比较与乘积公式的张量升级（Theorem A.1、Theorem 1.3、Theorem H.1）：</strong>把同一代数/上同调对象同时放入阿基米德位（处理周期与 Hodge 过滤）和多个非阿基米德位（处理模 \(p\) 约化与素数位计数），用统一的谱泛函在所有位之间建立双向不等式。</li>"
        r"<li><strong>\(\mathrm{CAT}(0)\) 谱平坦空间的几何凸性：</strong>正如第 8 章 §8.3 所示，\(\mathrm{CAT}(0)\) 条件与 Bruhat–Tits 中点不等式原本就同 \(p\)-adic 代数群的仿射 Bruhat–Tits 建筑血脉相连；在 ATG 中，它保证带位置张量的价格泛函沿测地线保持凸性，使高维配置与跨位比较在缩放时不发生几何退化。</li>"
        r"<li><strong>双误差刚性（Theorem 1.1）：</strong>将不可避免的分析截断误差 \(G\) 与低秩代数例外 \(L\) 显式分离（\(Y=Z+G+L\)），保证在受控扰动下，几何主项下界仍能稳健地导出矛盾或存在性结论。</li>"
        r"</ol>"
    )

    body.append(table(
        ["比较维度", "Hodge 猜想方向（CM 特例 & Family 382）", "BSD 猜想方向（Family 386）", "ATG 提供的共享支撑"],
        [
            [
                "核心数学对象",
                r"复射影簇 \(X\) 的有理 Hodge 类与上同调 Hodge 过滤 \(F^\bullet\)",
                "椭圆曲线 \(E/\mathbb{Q}\) 的有理点群 \(E(\mathbb{Q})\) 与 \(L(E,s)\)",
                "由代数/上同调/算术相交诱导的多线性张量 \(Y\)",
            ],
            [
                "阿基米德位信息",
                "Betti–de Rham 周期矩阵与 Hodge 过滤权重",
                "\(L(E,s)\) 在 \(s=1\) 的解析零点阶、实周期 \(\Omega_E\) 与高度调节子",
                "复数域上的欧氏 / \(\mathrm{CAT}(0)\) 谱泛函与解析误差控制 \(G\)",
            ],
            [
                "非阿基米德位信息",
                "\(\ell\)-adic / \(p\)-adic 上同调与 Mumford–Tate 伽罗瓦作用",
                "各素数位模 \(p\) 点数 \(|E(\mathbb{F}_p)|\)、Frobenius 迹与 Tamagawa 局部因子",
                "模谱平坦空间（Theorem 5.8）、Adelic 比较与乘积公式",
            ],
            [
                "截至 2026-12-20 宣称范围",
                "CM 阿贝尔簇特例 + 周期关系 / Mumford–Tate（<strong>一般 Hodge 猜想仍未解决</strong>）",
                "所有 \(E/\mathbb{Q}\) 的弱 BSD 秩等式 + 椭圆曲线 RH + \(\Sha\) 有限性（<strong>一般首项系数未确定</strong>）",
                "统一提供下界与跨位比较引擎；具体归约仍高度依赖各领域专属构造",
            ],
            [
                "验证与证据状态",
                "CM 特例有 Lean 形式化（10-29）；10-07 曾撤回 3 篇相关预印本；属 C 级",
                "12-20 Andrew Sutherland 独立重放 48/48 项 Lean 检验通过；待第二、三层审计；属 C 级",
                "底层公理与部分核心定理属 B 级；千禧年大猜想应用整体属 C 级",
            ],
        ],
        caption="表 8B.1 · ATG、Hodge 猜想与 BSD 猜想三者关系对照总表（截至 2026-12-20）",
    ))

    body.append(source_box(
        "<b>本章参考与核查来源：</b>"
        "OpenAI Math Release <code>history.md</code>（2026-09-30 至 2026-12-19，含 CM 阿贝尔簇 Hodge 猜想、10-07 撤回记录、Family 382 与 Family 386）；"
        "Andrew Sutherland (MIT), <a href='https://math.mit.edu/~drew/openai-bsd/' target='_blank' rel='noopener'>Lean exports of OpenAI's proofs of weak BSD and related results (2026-12-20)</a>；"
        "以及第 7 章 Theorem H.1、第 8 章 §8.3 CAT(0) 与第 11 章文献页。"
    ))

    examples = [
        {
            "title": "精准界定宣称范围：避免混淆一般 Hodge 猜想与完整 BSD 猜想",
            "level": "边界辨析 · 中级",
            "badge": "accent",
            "q": (
                r"<p>下列两句网络常见转述均存在严重越界，请分别指出其数学事实错误，并给出截至 2026-12-20 的准确表述：</p>"
                r"<ol><li>“ATG 已经用 Theorem H.1 证明了千禧年大奖中的一般 Hodge 猜想。”</li>"
                r"<li>“Family 386 的 48 项 Lean 检验全部通过，说明完整的 BSD 猜想公式已经获得数学界最终确认。”</li></ol>"
            ),
            "hint": (
                r"<p>对照表 8B.1 的最后两行，分别检查“簇类范围 / 猜想强弱版本”以及“三层验证边界（Layer 1 vs. Layer 2 &amp; 3）”。</p>"
            ),
            "a": (
                r"<ol>"
                r"<li><strong>对第一句的纠正：</strong>一般光滑射影簇的 Hodge 猜想<strong>仍未解决</strong>。OpenAI 仓库中的 Hodge 猜想结果仅针对 <strong>CM 型复射影阿贝尔簇</strong>特例（2026-09-30），而 ATG 的 Theorem H.1（<code>[P3]</code>，Family 382）主要服务于 Hodge 过滤的 Adelic 比较、周期代数关系与 Mumford–Tate 猜想，而非直接证明一般 Hodge 猜想。</li>"
                r"<li><strong>对第二句的纠正：</strong>存在两处混淆。第一，Family 386 主论文宣称证明的是 \(E/\mathbb{Q}\) 的<strong>弱 BSD（秩等式）</strong>，明确声明未确定一般情形下 \(L(E,s)\) 在 \(s=1\) 处的首项 Taylor 系数（完整精细 BSD 公式仅在同伴论文中针对全局函数域给出）；第二，Andrew Sutherland（MIT）于 2026-12-20 通过的 48 项 Lean 检验属于<strong>第一层内核重放</strong>，尚不等价于第二层规范等价性审计与第三层期刊同行评议。</li>"
                r"</ol>"
            ),
        },
        {
            "title": "从跨位比较的视角对照 Hodge 过滤与 BSD 的算术结构",
            "level": "结构综合 · 进阶",
            "badge": "teal",
            "q": (
                r"<p>请分别写出在 Hodge 理论（Theorem H.1 / Mumford–Tate 方向）与 BSD 猜想（Family 386 方向）中：</p>"
                r"<ol><li>阿基米德位（无穷位）与非阿基米德位（素数位）各自携带什么数学信息？</li>"
                r"<li>为什么两者在接入 ATG 时，都需要依赖 Adelic 比较与 \(\mathrm{CAT}(0)\) 谱平坦空间的凸性？</li></ol>"
            ),
            "hint": (
                r"<p>从“复解析/周期 vs. 模 \(p\) / \(\ell\)-adic 局部算术”以及“如何防止跨位估计在高维/高秩下退化”两个层面回答。</p>"
            ),
            "a": (
                r"<ol>"
                r"<li><strong>两类位携带的信息：</strong>"
                r"<ul>"
                r"<li>在 Hodge 方向上，阿基米德位携带 Betti–de Rham 周期矩阵与 Hodge 过滤 \(F^\bullet\) 的权重信息；非阿基米德位携带 \(\ell\)-adic / \(p\)-adic 上同调以及伽罗瓦表示（Mumford–Tate 对应侧）。</li>"
                r"<li>在 BSD 方向上，阿基米德位携带 \(L(E,s)\) 在中心点 \(s=1\) 的解析行为、实周期 \(\Omega_E\) 与规范高度配对（调节子）；非阿基米德位携带各素数 \(p\) 处的模 \(p\) 点数 \(|E(\mathbb{F}_p)|\)、Frobenius 迹及 Tamagawa 局部因子。</li>"
                r"</ul></li>"
                r"<li><strong>对 Adelic 比较与 \(\mathrm{CAT}(0)\) 凸性的共同依赖：</strong>两类问题本质上都要把不同度量体系（无穷位解析量 vs. 素数位算术量）的约束联立成双向不等式。Adelic 比较（乘积公式的张量版本）负责在所有位之间传递定量界，而 \(\mathrm{CAT}(0)\) 谱平坦空间的测地凸性与双误差刚性（\(Y=Z+G+L\)）负责确保高维张量配置与近似截断不会使上下界之间的余量退化。</li>"
                r"</ol>"
            ),
        },
    ]

    return {
        "id": "08b-hodge-bsd-atg",
        "num": 8,
        "num_label": "08B",
        "nav_num": "08B",
        "short": "Hodge、BSD 与 ATG 的联系",
        "nav_title": "Hodge 猜想、BSD 猜想与 ATG 的联系",
        "title": "第 08B 章：Hodge 猜想、BSD 猜想与算术张量几何的深层联系",
        "subtitle": "分别拆解 Hodge 理论路径与 BSD 秩猜想（Family 386）如何接入 ATG，并梳理三者共享的跨位比较与动机骨架",
        "desc": "单独剖析 Hodge 猜想（CM 特例、Theorem H.1 与 Mumford–Tate）与 BSD 秩猜想（Family 386）各自在 ATG 中的机制与范围边界，并系统阐明三者之间的数学联系。",
        "kicker": "前沿专题 · 千禧年猜想与跨位骨架",
        "stage": "前沿专题",
        "duration": "30–40 分钟",
        "prereq": ["第 7 章 Theorem H.1", "第 8 章 §8.3 CAT(0)", "第 08A 章"],
        "goals": [
            "准确区分一般 Hodge 猜想、CM 阿贝尔簇特例与 Theorem H.1（Hodge 过滤 / Mumford–Tate）的范围边界",
            "说清 Family 386 将弱 BSD 秩等式拆为椭圆曲线 RH 与双向不等式的三步结构及首项系数缺口",
            "从“解析不变量反推代数对象”和“阿基米德位 vs. 非阿基米德位跨位比较”两层把握 ATG、Hodge 与 BSD 的共同骨架",
            "按三层验证口径准确表述截至 2026-12-20 的独立 Lean 复核与同行评议边界",
        ],
        "gate": None,
        "body": "\n".join(body),
        "examples": examples,
    }
