# -*- coding: utf-8 -*-
"""Chapter 05A: Euclidean Tensor Geometry ([P1] Deep Proof Machinery & Family 379)."""
from components import callout, formula, h2, h3, source_box, table


def build():
    body = []

    body.append(callout(
        "本章定位：欧氏张量几何（ETG）的底层证明引擎及其与 ATG 的分界",
        r"<p>在 2026 年 11–12 月的预印本演化序列中，先出现的是 <strong>欧氏张量几何（Euclidean Tensor Geometry，简称 ETG，2026-11-24 Family 379，核心论文 <code>[P1]</code>）</strong>，随后才在 12 月 11–19 日发展出 <strong>算术张量几何（ATG，<code>[P2]</code>–<code>[P4]</code> 及 Family 382–386）</strong>。</p>"
        r"<p>两者在结构上的根本分界在于<strong>工作域与误差模型</strong>：ETG 完全工作在<strong>单一固定域 \(\mathbb{F}\)</strong> 上，处理精确限制序或代数边界退化，不涉及数域、素数位或乘积公式，原生目标是计算复杂性理论与组合数学中的渐近下界；而 ATG 在 ETG 的几何下界引擎之上，加装了双误差刚性（\(Y=Z+G+L\)）、模谱平坦空间、Adelic 比较与域迹乘子，从而跨入超越数论、丢番图几何与解析数论。</p>"
        r"<p>本章重点深入 <code>[P1]</code> 的<strong>底层证明技术</strong>（Tensor Power Trick、Zariski 闭包维数控制、树上下界、非主超滤超极限与切锥放大），并精确辨析平坦欧氏平面与弯曲 \(\mathrm{CAT}(0)\) 三叉星在矩阵乘法指数 \(\omega = 9/4\) 推导中的本质区别。</p>",
        "definition",
    ))

    # ------------------------------------------------------------------
    # 5A.1
    # ------------------------------------------------------------------
    body.append(h2("etg-foundation", "5A.1", "从 Strassen 渐近谱到欧氏多样性定标"))
    body.append(
        r"<p>设 \(\mathbb{F}\) 为一个固定域。对两个 \(k\)-阶张量 \(T \in V_1 \otimes \cdots \otimes V_k\) 与 \(T' \in V_1' \otimes \cdots \otimes V_k'\)，若存在本地线性映射 \(A_i : V_i' \to V_i\)（\(i=1,\dots,k\)）使得 \((A_1 \otimes \cdots \otimes A_k)(T') = T\)，则称 \(T\) <strong>限制</strong>于 \(T'\)，记作 \(T \le T'\)。Volker Strassen（1988）证明，所有有限维 \(k\)-阶张量在直和 \(\oplus\)、张量积 \(\otimes\) 与限制预序 \(\le\) 下构成一个序半环，其渐近比较完全由<strong>渐近谱</strong> \(\Delta(\mathbb{F})\) 决定：每个谱点 \(\varphi \in \Delta(\mathbb{F})\) 是取值于 \(\mathbb{R}_{\ge 0}\) 的泛函，满足四条公理：</p>"
        r"<ol>"
        r"<li><strong>限制单调性：</strong>若 \(T_1 \le T_2\)，则 \(\varphi(T_1) \le \varphi(T_2)\)；</li>"
        r"<li><strong>直和可加性：</strong>\(\varphi(T_1 \oplus T_2) = \varphi(T_1) + \varphi(T_2)\)；</li>"
        r"<li><strong>张量积可乘性：</strong>\(\varphi(T_1 \otimes T_2) = \varphi(T_1)\,\varphi(T_2)\)；</li>"
        r"<li><strong>规范化条件：</strong>对任意标量单位张量 \(\langle 1 \rangle\)，有 \(\varphi(\langle 1 \rangle) = 1\)，从而对规模为 \(d\) 的单位对角张量 \(D_I(d) = \langle d \rangle\) 有 \(\varphi(\langle d \rangle) = d\)（在标准三阶情形下为常数幂次）。</li>"
        r"</ol>"
    )
    body.append(
        r"<p><strong>从谱点导出度量空间：</strong>对任意模式指标集合 \(I\)，取定一个谱点 \(\varphi \in \Delta(\mathbb{F})\) 后，定义其对数谱泛函 \(H(T) := \Phi(T) := \log_2 \varphi(T)\)。对任意两个模式 \(x, y \in I\)，令二元共享比特张量 \(\Delta_{\{x,y\},2} = D_{\{x,y\}}(2)\) 的对数价格作为两点间的<strong>谱距离</strong>：</p>"
    )

    body.append(formula(
        r"d_\varphi(x, y) \;:=\; H\!\big(\Delta_{\{x,y\},2}\big) \;=\; \log_2 \varphi\!\big(D_{\{x,y\}}(2)\big), \qquad d_\varphi(x,z) \;\le\; d_\varphi(x,y) + d_\varphi(y,z)",
        [
            (r"\Delta_{\{x,y\},2} = D_{\{x,y\}}(2)", "仅在模式 \(x\) 与 \(y\) 之间共享 1 比特（二阶单位矩阵 \(I_2\)）、其余模式均为一维平凡空间的共享标签张量。"),
            (r"d_\varphi(x,y)", r"由谱点 \(\varphi\) 在模式集合 \(I\) 上诱导的对称距离函数。"),
            (r"d_\varphi(x,z) \le d_\varphi(x,y) + d_\varphi(y,z)", "三角不等式的代数证明：在模式 \(y\) 处施加本地双线性收缩 \(A_y(e_a\otimes e_b)=\delta_{ab}\)，可将 \(D_{\{x,y\}}(2) \otimes D_{\{y,z\}}(2)\) 限制到 \(D_{\{x,z\}}(2)\)；由限制单调性与张量积可加性立即得 \(H(D_{\{x,z\}}(2)) \le H(D_{\{x,y\}}(2)) + H(D_{\{y,z\}}(2))\)。"),
        ],
        label="式 (5A.1) · 谱点诱导的度量空间与三角不等式的代数推导",
    ))

    body.append(
        r"<p>进一步地，对任意有限子集 \(S \subseteq I\) 与任意字母表规模 \(q \ge 2\)，记 \(S\) 上的 \(q\)-元共享标签张量为 \(\Delta_{S,q} = D_S(q) = \sum_{a=1}^q \bigotimes_{x \in S} e_a^{(x)}\)。由张量积恒等式 \(\Delta_{S,q_1} \otimes \Delta_{S,q_2} \cong \Delta_{S,q_1 q_2}\) 与限制单调性可知，对数谱泛函在共享标签上必然与 \(\log_2 q\) 严格成正比，由此引出集合函数——<strong>谱多样性（diversity）</strong> \(\delta(S)\)：</p>"
    )

    body.append(formula(
        r"H\!\big(\Delta_{S,q}\big) \;=\; \delta(S)\,\log_2 q, \qquad \text{在平坦欧氏实现中 } \delta(S) \;=\; W(S) \;=\; \frac{1}{2}\int_{\mathbb{S}^{k-1}} \Big(\max_{x\in S}\langle x, u\rangle - \min_{x\in S}\langle x, u\rangle\Big)\,d\sigma(u)",
        [
            (r"\Delta_{S,q} = D_S(q)", "集合 \(S\) 中全部模式共同持有同一个 \(q\) 选 1 标签的单位对角张量。"),
            (r"\delta(S)", r"由谱点诱导的多样性泛函（Bryant–Tupper diversity），对二元集合退化为谱距离 \(\delta(\{x,y\})=d_\varphi(x,y)\)。"),
            (r"W(S)", "当谱点实现为欧氏空间 \(\mathbb{R}^k\) 中的平坦配置 \(S=\{x_i : i\in I\}\) 时，\(\delta(S)\) 精确等于凸包的归一化均宽；当 \(k=2\) 时，由 Cauchy 投影公式严格等于凸包半周长 \(\Delta(S)\)。"),
            (r"d\sigma(u)", "单位球面 \(\mathbb{S}^{k-1}\) 上的归一化旋转不变测度（使单位线段 \([0,1]\) 的归一化均宽恰好等于 \(1\)）。"),
        ],
        label="式 (5A.2) · 共享标签的多样性定标与欧氏归一化均宽实现",
    ))

    # ------------------------------------------------------------------
    # 5A.2  DEEP DIVE: [P1] UNDERLYING PROOF MACHINERY
    # ------------------------------------------------------------------
    body.append(h2("p1-proof-machinery", "5A.2", "[P1] 底层证明技术深度拆解"))
    body.append(
        r"<p><code>[P1]</code>（<i>Euclidean geometry in the asymptotic spectrum of tensors</i>）的真正数学深度并不止于式 (5A.2) 的陈述本身，而在于它建立了一套将<strong>有限张量代数限制</strong>精确翻译为<strong>完备非正曲率度量几何</strong>的底层技术链。本节将其中四项核心证明工具拆解至引理与定量估计层级。</p>"
    )

    body.append(h3("p1-tensor-power-trick", "1. Tensor Power Trick、子集谱定标与 Zariski 闭包维数控制"))
    body.append(
        r"<p>在渐近谱理论中，直接比较单个张量 \(T\) 与目标共享标签 \(\Delta_{S,q}\) 往往存在难以消除的常数因子或低次多项式冗余。<code>[P1]</code> 通过系统运用 <strong>Tensor Power Trick</strong> 将一切次指数开销在 \(n \to \infty\) 极限中精确消去，包含三个环环相扣的技术步骤：</p>"
        r"<ol>"
        r"<li><strong>对数均摊与共享标签定标 \(H(\Delta_{S,q}) = \delta(S)\log_2 q\)：</strong>给定任意两个基数 \(q_1, q_2 \ge 2\)，对任意正整数 \(n\)，取 \(m = \lceil n \log_{q_2} q_1 \rceil\) 使 \(q_1^n \le q_2^m < q_2 \cdot q_1^n\)。由张量积同构 \(\Delta_{S,q_1}^{\otimes n} \cong \Delta_{S,q_1^n} \le \Delta_{S,q_2^m} \cong \Delta_{S,q_2}^{\otimes m}\) 及谱点单调性与可乘性，取对数并除以 \(n\) 得 \(H(\Delta_{S,q_1}) \le \frac{m}{n} H(\Delta_{S,q_2})\)；令 \(n \to \infty\) 并互换 \(q_1, q_2\) 角色，即证比值 \(H(\Delta_{S,q})/\log_2 q\) 与 \(q\) 无关，从而良定义 \(\delta(S)\)。</li>"
        r"<li><strong>子集谱定标 \(F_S = F_J^{1/e}\)：</strong>当需要在大模式集 \(J\) 上由已知谱泛函 \(F_J\) 导出子集 \(S \subseteq J\) 的一致定标泛函时，将 \(S\) 对应的张量结构在 \(J\) 上通过对称化或循环移位做 \(e\)-重均匀覆盖（使 \(J\) 中每个对称轨道以完全相同的重数覆盖 \(S\)），满足张量幂等式或渐近等价 \(T_S^{\otimes e} \asymp T_J\)。取 \(e\) 次方根即得子集上的校准泛函 \(F_S(T) := F_J(T^{(e)})^{1/e}\)，保证不同子集之间的多样性尺度严格相容。</li>"
        r"<li><strong>Zariski 闭包维数控制 \(\binom{n+D-1}{D-1} = O(n^D)\)：</strong>在从边界退化（border restriction，即在形式幂级数环 \(\mathbb{F}[\varepsilon]\) 上以 \(\varepsilon^h T + O(\varepsilon^{h+1})\) 逼近）或代数簇族中恢复精确限制序时，若退化族依赖至多 \(D\) 个自由代数参数（或其单项式支撑位于维数为 \(D\) 的 Zariski 闭包中），则 \(n\) 次张量幂 \(T^{\otimes n}\) 在对称群或参数展开下产生的不同单项式/权空间数目至多为组合上界 \(\binom{n+D-1}{D-1}\)。由此产生的直和冗余系数在取对数并均摊后满足：</li>"
        r"</ol>"
    )

    body.append(formula(
        r"\frac{1}{n}\log_2 \binom{n + D - 1}{D - 1} \;\le\; \frac{D\,\log_2\!\big(e(n+D)/D\big)}{n} \;\xrightarrow{\;n \to \infty\;}\; 0, \qquad F_S \;=\; F_J^{1/e}",
        [
            (r"D", "退化族、边界阶数或 Zariski 闭包对应的固定参数维数（与张量幂次 \(n\) 无关）。"),
            (r"\binom{n+D-1}{D-1} = O(n^D)", "在 \(D\) 维代数参数空间中，\(n\) 次齐次多项式或对称权空间的维数上界；在谱泛函直和可加性下仅贡献多项式因子。"),
            (r"F_S = F_J^{1/e}", "通过 \(e\)-重均匀覆盖与对称化将环境指标集 \(J\) 上的谱泛函回拉到子集 \(S\) 上的校准公式。"),
            (r"n \to \infty", "Tensor Power Trick 的极限步骤：一切多项式因子 \(O(n^D)\) 在取 \(n\) 次方根（对数除以 \(n\)）后完全消失，只留下纯几何指数。"),
        ],
        label="式 (5A.3) · Tensor Power Trick 的 Zariski 维数控制与子集定标",
    ))

    body.append(h3("p1-tree-bounds", "2. 树上下界、多样性公理与 \(\delta(S)\) 的度量几何约束"))
    body.append(
        r"<p>在尚未假设空间平坦之前，仅依靠 Strassen 谱点公理与本地线性收缩，即可证明多样性泛函 \(\delta(S)\) 满足两条基础的度量几何不等式——<strong>直径下界与生成树上界</strong>，以及 Bryant–Tupper 多样性三角不等式：</p>"
    )

    body.append(formula(
        r"\operatorname{diam}(S) \;\le\; \delta(S) \;\le\; \sum_{e \in E(T)} d_\varphi(e), \qquad \delta(A \cup C) \;\le\; \delta(A \cup B) + \delta(B \cup C) \;\;(B \neq \emptyset)",
        [
            (r"\operatorname{diam}(S) = \max_{x,y\in S} d_\varphi(x,y)", r"点集 \(S\) 在谱度量 \(d_\varphi\) 下的直径。"),
            (r"T = (S, E(T))", r"顶点集为 \(S\) 的任意一棵生成树，\(d_\varphi(e) = d_\varphi(u,v)\) 为树边 \(e=\{u,v\}\) 的谱长度。"),
            (r"B \neq \emptyset", "Bryant–Tupper 多样性三角不等式的粘合条件：只要两个子集通过至少一个公共模式 \(b \in B\) 搭接，并集的多样性就不超过两者之和。"),
        ],
        label="式 (5A.4) · 谱多样性 \(\delta(S)\) 的树上下界与多样性三角不等式",
    ))

    body.append(
        r"<p><strong>三步完整代数证明：</strong></p>"
        r"<ol>"
        r"<li><strong>直径下界 \(\operatorname{diam}(S) \le \delta(S)\)：</strong>取达到直径的端点对 \(x, y \in S\)。对所有其余模式 \(z \in S \setminus \{x,y\}\)，施加本地线性泛函 \(A_z : \mathbb{F}^q \to \mathbb{F}\)，把每个基向量 \(e_a^{(z)}\) 均映射为标量 \(1\)；在 \(x, y\) 上保持恒等映射。此本地映射把 \(\Delta_{S,q} = \sum_{a=1}^q \bigotimes_{w\in S} e_a^{(w)}\) 精确限制到 \(\Delta_{\{x,y\},q}\)，即 \(\Delta_{\{x,y\},q} \le \Delta_{S,q}\)。应用 \(H(\cdot)\) 并除以 \(\log_2 q\) 即得 \(d_\varphi(x,y) \le \delta(S)\)。</li>"
        r"<li><strong>生成树上界 \(\delta(S) \le \sum_{e \in E(T)} d_\varphi(e)\)：</strong>在生成树 \(T\) 的每条边 \(e=\{u,v\}\) 上放置一个独立的二元共享标签 \(\Delta_{\{u,v\},q}\)，考虑它们的张量积 \(\bigotimes_{e \in E(T)} \Delta_{e,q}\)。对每个顶点 \(v \in S\)（在树中的度为 \(r_v = \deg_T(v)\)），施加本地对角收缩映射 \(A_v : (\mathbb{F}^q)^{\otimes r_v} \to \mathbb{F}^q\)，定义为 \(A_v(e_{a_1}\otimes \cdots \otimes e_{a_{r_v}}) = e_{a_1}\) 当 \(a_1 = \cdots = a_{r_v}\)，否则为 \(0\)。由于 \(T\) 连通，所有顶点处的对角锁定强制整棵树上的全部边共享同一个标签 \(a \in [q]\)，从而精确得到限制关系 \(\Delta_{S,q} \le \bigotimes_{e\in E(T)} \Delta_{e,q}\)。由限制单调性与张量积可加性，立即有 \(\delta(S)\log_2 q \le \sum_{e\in E(T)} d_\varphi(e)\log_2 q\)。</li>"
        r"<li><strong>多样性三角不等式 \(\delta(A\cup C) \le \delta(A\cup B) + \delta(B\cup C)\)：</strong>取任意 \(b \in B\)。在 \(\Delta_{A\cup B,q} \otimes \Delta_{B\cup C,q}\) 上，于模式 \(b\) 处做对角收缩 \(e_a \otimes e_{a'} \mapsto \delta_{aa'} e_a\)，并于 \(B\setminus\{b\}\) 处做相应收缩或迹消，即得 \(\Delta_{A\cup C,q} \le \Delta_{A\cup B,q} \otimes \Delta_{B\cup C,q}\)，取 \(H\) 除以 \(\log_2 q\) 证毕。</li>"
        r"</ol>"
        r"<p><strong>代数共享 vs. 物理 Steiner 树：</strong>上述生成树上界说明，任何物理多播树（包括允许引入额外 Steiner 节点的最小 Steiner 树）的长度都是 \(\delta(S)\) 的有效上界。但在平坦欧氏空间中，单位等边三角形的最小 Steiner 树长度为 \(\sqrt{3} \approx 1.732\)，而欧氏均宽多样性仅为半周长 \(3/2 = 1.5 < \sqrt{3}\)——严格不等号源于张量限制允许三方进行<strong>线性叠加与代数抵消</strong>，这是纯图论多播所不具备的机制。</p>"
    )

    body.append(h3("p1-ultrafilter-tangent", "3. 非主超滤、谱空间超极限与切锥（Blow-up）放大"))
    body.append(
        r"<p>如何从抽象的 Strassen 渐近谱 \(\Delta(\mathbb{F})\) 中提取出具有完备欧氏或 \(\mathrm{CAT}(0)\) 结构的连续几何空间？难点在于 \(\Delta(\mathbb{F})\) 通常是无穷维且非局部紧的，经典的 Arzelà–Ascoli 或 Gromov 预紧性定理无法直接抽取收敛子列。<code>[P1]</code> 采用度量几何中的<strong>非主超滤（non-principal ultrafilter）超极限</strong>与<strong>切锥（tangent cone / blow-up）</strong>技术解决这一障碍：</p>"
        r"<ol>"
        r"<li><strong>非主超滤与 \(\mathcal{U}\)-极限：</strong>在自然数集 \(\mathbb{N}\) 上取定一个非主超滤 \(\mathcal{U}\)（即包含全部余有限集的极大滤子，不集中在任何单点上）。对于任意有界实数列 \((r_n)\)，存在唯一的超极限 \(\lim_{\mathcal{U}} r_n \in \mathbb{R}\)；无需反复抽取子列，即可同时对不可数多个距离值同步取极限。</li>"
        r"<li><strong>度量放缩与切锥构造：</strong>给定一列带基点的谱度量空间 \((X_n, d_n, p_n)\) 与趋于无穷的放大倍率 \(\lambda_n \to \infty\)（用于考察局部无穷小结构），考虑所有满足 \(\sup_n \lambda_n d_n(x_n, p_n) < \infty\) 的序列集合，并在等价关系 \([x_n] \sim [y_n] \iff \lim_{\mathcal{U}} \lambda_n d_n(x_n, y_n) = 0\) 下取商，赋予超极限度量：</li>"
        r"</ol>"
    )

    body.append(formula(
        r"d_{\mathcal{U}}\big([x_n], [y_n]\big) \;:=\; \lim_{\mathcal{U}} \lambda_n\, d_n(x_n, y_n), \qquad \delta_{\mathcal{U}}\big(\{[x_n^{(1)}],\dots,[x_n^{(m)}]\}\big) \;:=\; \lim_{\mathcal{U}} \lambda_n\, \delta_n\!\big(\{x_n^{(1)},\dots,x_n^{(m)}\}\big)",
        [
            (r"\mathcal{U}", "自然数集 \(\mathbb{N}\) 上的非主超滤；确保任意有界序列存在唯一极限且保持有限逻辑与不等式关系。"),
            (r"\lambda_n \to \infty", "切锥放大（blow-up）的尺度因子；局部放大等价于将张量幂次与局部几何分辨率同步推向渐近极限。"),
            (r"(X_{\mathcal{U}}, d_{\mathcal{U}})", "超极限度量空间（当 \(X_n \equiv X\) 固定时称为 \(X\) 在基点处的渐近切锥）。"),
            (r"\delta_{\mathcal{U}}", "随超极限同步传递的多样性泛函，自动继承树上下界与多样性三角不等式。"),
        ],
        label="式 (5A.5) · 非主超滤诱导的谱空间超极限与切锥多样性",
    ))

    body.append(
        r"<p><strong>\(\mathrm{CAT}(0)\) 性质的稳定传递与欧氏平坦空间的涌现：</strong>由于 \(\mathrm{CAT}(0)\) 空间的 Bruhat–Tits（CN）中点不等式 \(d(z,m)^2 \le \frac{1}{2}d(z,x)^2 + \frac{1}{2}d(z,y)^2 - \frac{1}{4}d(x,y)^2\)（完整定义见 <a href='08-frontier.html#cat0'>第 8 章 §8.3</a>）完全由距离函数的闭不等式表述，且测地中点在超极限下依然存在，因此<strong>一列 \(\mathrm{CAT}(0)\) 空间的超极限仍是完备 \(\mathrm{CAT}(0)\) 空间</strong>。当对谱平坦空间在正则点处执行切锥放大（\(\lambda_n \to \infty\)）时，局部曲率效应在放大极限中趋于零，Alexandrov 比较角收敛为精确内积角，切锥分裂出平坦欧氏/Hilbert 空间结构（使 \(\delta_{\mathcal{U}}(S) = W(S)\)）；而在分叉奇点处，切锥则呈现出零面积的<strong>度量树 / 三叉星（tripod）</strong>结构——这正是突破矩阵乘法 \(\omega \ge 2\) 屏障的几何舞台。</p>"
    )

    body.append(h3("p1-tripod-9-4", "4. 专题纠偏与深挖：为何平坦平面停在 \(P/\kappa = 2\)，以及弯曲 \(\mathrm{CAT}(0)\) 三叉星如何导出 \(\omega = 9/4\)"))
    body.append(callout(
        "关键数学辨析：平坦欧氏等边三角形无法突破 ω ≥ 2",
        r"<p>初学者常见的一个误解，是以为把矩阵乘法张量 \(\langle n,n,n\rangle\) 放到<strong>平坦欧氏平面的等边三角形</strong>上，就能直接算出 \(\omega = 9/4\)。直接代入公式即可验证这是不可能的：在平坦 \(\mathbb{R}^2\) 中，任意三角形三边长为 \(d_{12}, d_{23}, d_{31}\)，其周长为 \(P = d_{12} + d_{23} + d_{31}\)，而三方共享标签的欧氏均宽价格（半周长）恒为 \(\kappa = \Delta(S) = P/2\)。因此两者的比值恒为：</p>"
        r"<p style='text-align:center;'>\(P / \kappa \;=\; \dfrac{d_{12}+d_{23}+d_{31}}{(d_{12}+d_{23}+d_{31})/2} \;\equiv\; 2.\)</p>"
        r"<p>这意味着<strong>整个平坦欧氏平面上的任意三角形配置，都只能给出平凡下界 \(\omega \ge 2\)</strong>。要跨过 \(2\) 并触及 \(9/4\)，必须离开平坦欧氏平面，进入<strong>零面积的弯曲 \(\mathrm{CAT}(0)\) 三叉星（度量树 tripod）</strong>。</p>",
        "warning",
    ))

    body.append(
        r"<p>考虑一棵由中心分叉点 \(O\) 伸出三条臂长分别为 \(a_1, a_2, a_3 > 0\) 的<strong>度量树三叉星（tripod）</strong>。三个端点两两之间的测地距离为 \(d_{ij} = a_i + a_j\)，故三角形周长为 \(P = d_{12}+d_{23}+d_{31} = 2(a_1+a_2+a_3)\)。该度量树具有零面积并在中心 \(O\) 处呈严格负曲率（属 \(\mathrm{CAT}(-\infty) \subset \mathrm{CAT}(0)\)）。Family 379 宣称确立 \(\omega_{\mathbb{F}} = 9/4\)（C 级未同行评议预印本声称）的完整双边推导链如下：</p>"
    )

    body.append(
        r"<p><strong>（一）上界侧 \(\omega \le 9/4\)：共享腿分离引理与并联电阻折扣</strong></p>"
        r"<ol>"
        r"<li><strong>共享腿分离引理（Shared-Leg Separation Lemma）：</strong>在三叉星构型上，为估计三方共享标签的最小价格 \(\kappa(a_1,a_2,a_3)\)，先利用离散傅里叶过滤（discrete Fourier filter）配合二次对角放缩退化 \(t^{(p-m)^2}\)，把沿共享腿耦合的半直和（semi-direct sum）张量精确拆分为“真直和（true direct sum）+ 一条自由辅助连线（free wire）”。</li>"
        r"<li><strong>离散凹性与 \(a^{4/3}\) 多项式乘法界：</strong>对拆分后的自由度与臂长参数应用离散凹性以及 \(a^{4/3}\) 阶的多项式乘法界，导出三叉星上共享价格的<strong>并联电阻折扣（parallel-resistor discount）</strong>下界：</li>"
        r"</ol>"
    )

    body.append(formula(
        r"\kappa(a_1, a_2, a_3) \;\ge\; a_1 + a_2 + a_3 \;-\; \left(\frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3}\right)^{-1}, \qquad \omega \;\le\; \sup_{a_1,a_2,a_3 > 0} \frac{2(a_1+a_2+a_3)}{\kappa(a_1,a_2,a_3)} \;=\; \frac{6}{8/3} \;=\; \frac{9}{4}",
        [
            (r"a_1, a_2, a_3 > 0", "弯曲 \(\mathrm{CAT}(0)\) 三叉星三条臂的测地长度；周长 \(P = 2(a_1+a_2+a_3)\)。"),
            (r"(\sum_{i=1}^3 a_i^{-1})^{-1}", "“并联电阻折扣项”：衡量三方通过共享腿代数抵消相比纯生成树多播（总长 \(a_1+a_2+a_3\)）所能节省的最大价格余量。"),
            (r"a_1 = a_2 = a_3 = 1", "等臂三叉星极值点：总周长 \(P = 6\)，共享价格下界 \(\kappa \ge 3 - (1+1+1)^{-1} = 8/3\)，比值恰好达到 \(6/(8/3) = 9/4\)。"),
        ],
        label="式 (5A.6) · 弯曲 CAT(0) 三叉星的并联电阻折扣与 ω ≤ 9/4 上界（C 级）",
    ))

    body.append(
        r"<p><strong>（二）下界侧 \(\omega \ge 9/4\)：球面张量零漂移与列表互异（Element Distinctness）三价网络压缩反证链</strong></p>"
        r"<ol>"
        r"<li><strong>反证假设与有限域约化：</strong>反设存在指数 \(\omega < 9/4\) 的矩阵乘法算法。对定义在整数环或有限生成环上的该分解模极大理想约化，进入有限域 \(K\)。由上界比值公式，\(\omega < 9/4\) 直接禁止任何谱点在等臂三叉星（\(a_1=a_2=a_3=1\)）上取到 \(\kappa = 8/3\)。</li>"
        r"<li><strong>球面张量（Spherical Tensor）的零漂移强迫：</strong>考察射影直线 \(\mathbb{P}^1\) 上三个动点诱导的<strong>球面张量</strong>在 \(\mathrm{CAT}(0)\) 谱空间中的几何轨迹。由于 \(\kappa = 8/3\) 的等臂三叉星被反设排除，\(\mathrm{CAT}(0)\) 曲率刚性迫使该球面张量在谱空间中呈现<strong>零漂移（zero drift）</strong>。</li>"
        r"<li><strong>Strassen 对偶导出张量幂压缩定理：</strong>借助 Strassen 渐近谱对偶定理，上述零漂移性质直接转化为一条通用的<strong>张量幂压缩定理（tensor-power compression theorem）</strong>——允许以低于经典体积界的价格渐近压缩高次张量幂。</li>"
        r"<li><strong>列表互异（Element Distinctness）三价比特网络矛盾：</strong>将该张量幂压缩定理施加到编码<strong>列表互异（Element Distinctness）</strong>问题的三价比特张量网络（trivalent bit tensor network）上，得到的通信体积严格低于已知的无条件切分路由体积下界（unconditional cut-routing volume lower bound），导出矛盾，从而证得 \(\omega \ge 9/4\)。</li>"
        r"</ol>"
        r"<p><strong>Lean 4 形式化口径说明：</strong>据公开形式化核查记录，Family 379 中关于 \(\omega = 9/4\) 的 Lean 4 形式化是在<strong>无除法形式算术电路（division-free formal arithmetic circuits）</strong>口径下完成的；同时，<code>[P2]</code> 中的一般 ATG 张量界与 <code>[P3]</code> 的 Hodge 过滤比较（Theorem H.1）均不在当前 Lean 形式化清单内（详见 <a href='11-references.html'>第 11 章</a>）。</p>"
    )

    # ------------------------------------------------------------------
    # 5A.3
    # ------------------------------------------------------------------
    body.append(h2("etg-applications", "5A.3", "Family 379 的四类核心应用详解"))
    body.append(
        r"<p>2026-11-24 发布的 Family 379 共包含 7 篇预印本（核心理论 <code>[P1]</code> 加 6 篇应用论文），全部位于单一域上的代数复杂性与组合数学范畴。结合 §5A.2 的底层证明工具，下面逐一列出其张量编码、几何配置选择与下界推导逻辑（注：各项具体指数与分离结论均属 <b>C 级</b> 未同行评议预印本声称）。</p>"
    )

    body.append(h3("etg-matmul", "1. 矩阵乘法指数：\(\omega_{\mathbb{F}} = 9/4\)（弯曲 \(\mathrm{CAT}(0)\) 三叉星）"))
    body.append(
        r"<p><strong>问题背景：</strong>两个 \(n\times n\) 矩阵相乘对应三阶结构张量 \(\langle n, n, n\rangle = \sum_{i,j,k=1}^n e_{i,j} \otimes e_{j,k} \otimes e_{k,i}\)，其渐近张量秩指数记作 \(\omega = \inf\{\tau : R(\langle n,n,n\rangle) = O(n^\tau)\}\)。经典的二部切秩与平坦欧氏平面三角形配置（\(P/\kappa \equiv 2\)）均无法突破 \(\omega \ge 2\)。</p>"
        r"<p><strong>ETG 推导链：</strong>如 <a href='#p1-tripod-9-4'>§5A.2.4</a> 所示，《<i>The matrix multiplication exponent is nine fourths</i>》将配置移入零面积弯曲 \(\mathrm{CAT}(0)\) 三叉星：上界侧用共享腿分离引理与并联电阻折扣导出 \(\kappa \ge 8/3\) 与 \(\omega \le 9/4\)；下界侧用反证假设 \(\omega < 9/4\) 迫使 \(\mathbb{P}^1\) 球面张量零漂移，经 Strassen 对偶推出张量幂压缩定理，在列表互异三价比特网络上与无条件切分路由体积下界矛盾，从而宣称确立 \(\omega_{\mathbb{F}} = 9/4\)（Lean 形式化口径为无除法形式算术电路）。</p>"
    )

    body.append(h3("etg-valiant", "2. 路径、树与二维网格分离 Valiant 层次"))
    body.append(
        r"<p><strong>问题背景：</strong>Valiant 代数复杂性理论研究不同结构受限的多项式计算模型（如公式、代数分支程序 ABP、浅层电路与一般多项式规模电路 VP，以及 VNP）之间是否存在严格分离。传统方法多依赖偏导数矩阵（shifted partial derivatives）的二阶矩阵秩，难以区分深层但局部稀疏的多体交互。</p>"
        r"<p><strong>ETG 推导链：</strong>《<i>Paths, trees and grids separate Valiant's hierarchy</i>》利用了不同图拓扑在欧氏/\(\mathrm{CAT}(0)\) 空间中的<strong>等周与多样性缩放差异</strong>：</p>"
        r"<ul>"
        r"<li><strong>一维路径（对应公式/ABP 的线性展开）：</strong>把 \(L\) 个变量块排成直线，任意子集的凸包退化为线段，多样性 \(\delta(S)\) 仅取决于两端点直径；</li>"
        r"<li><strong>树状度量（对应树状电路与有界树宽模型）：</strong>满足 \(\mathrm{CAT}(0)\) 极值（0-双曲性），任意三点测地三角形退化为星形，多方共享价格被式 (5A.4) 的树边和完全控制；</li>"
        r"<li><strong>二维网格 \(L\times L\)（对应高纠缠多线性张量网络）：</strong>面积为 \(L^2\) 而边界周长仅为 \(O(L)\)，同时在横、纵、斜所有方向上具有非退化投影宽度（Cauchy 投影公式）。因此，由路径或树状结构生成的张量在二维网格点位配置下的谱价格增长率严格落后于真实网格张量，从而导出层次分离。</li>"
        r"</ul>"
    )

    body.append(h3("etg-circuits", "3. 积和式（Permanent）与哈密顿圈的算术电路下界"))
    body.append(
        r"<p><strong>问题背景：</strong>证明积和式 \(\operatorname{perm}_n(X) = \sum_{\sigma\in S_n}\prod_{i=1}^n x_{i,\sigma(i)}\) 或哈密顿圈多项式不能由多项式规模算术电路计算，等价于代数复杂性中的 \(\mathrm{VP} \neq \mathrm{VNP}\) 核心难题。</p>"
        r"<p><strong>ETG 推导链：</strong>《<i>Circuit lower bounds for Hamiltonian cycle and the permanent</i>》将 \(n^2\) 个变量按网格或置换结构划分为多组模式，把目标多项式系数编码为高阶多线性张量 \(T_{\mathrm{perm}}\)，并置于高维欧氏/\(\mathrm{CAT}(0)\) 构型 \(S\) 上。算术电路中的每一个加法门对应张量直和 \(\oplus\)，每一个乘法门对应两个子电路张量的受限乘积（其谱价格由两个子张量支撑凸包的均宽上界控制）。由此把“存在规模为 \(s\) 的算术电路”转化为对 \(H_S(T_{\mathrm{perm}}^{\otimes m})\) 的显式上界；若 \(s\) 为多项式规模，该上界严格低于积和式张量在多体构型 \(S\) 上由共享置换约束产生的几何谱下界，从而导出超多项式电路下界。</p>"
    )

    body.append(h3("etg-fft-tapes", "4. 有限傅里叶变换（FFT）与纸带整数乘法的对数指数"))
    body.append(
        r"<p><strong>ETG 推导链：</strong>对于有限群上的离散傅里叶变换（DFT），经典猜想（Morgenstern 1973 在有界系数下证明了 \(\Omega(N\log N)\)，但无界系数下长期开放）追问线性电路的精确渐近门数；对于多带图灵机（tapes）上的整数乘法，则追问时空通信的下界。Family 379 的两篇对应论文将 DFT 算子与图灵机读写头在时间步 \(t=1,\dots,T\) 的状态转移轨迹编码为时空张量网络：读写头在纸带上的局部移动天然构成一维/二维几何邻接约束，而整数乘法（卷积）与 FFT 在频域-时域之间强制建立全局多方共享标签，从而利用欧氏价格定理导出对数指数下界。</p>"
    )

    body.append(table(
        ["Family 379 论文方向", "张量编码对象", "几何点位配置 S", "下界/上界导出机制（均属 C 级）"],
        [
            ["矩阵乘法指数", "三阶张量 \\(\\langle n,n,n\\rangle\\)", "弯曲 \\(\\mathrm{CAT}(0)\\) 三叉星（非平坦平面）", "上界：共享腿分离引理 + 并联电阻折扣（\\(\\kappa\\ge 8/3\\Rightarrow\\omega\\le 9/4\\)）；下界：球面张量零漂移 + 列表互异三价网络压缩反证（无除法电路 Lean 口径）"],
            ["Valiant 层次分离", "路径/树/网格张量网络", "1D 路径、树度量、2D 网格", "利用三类几何构型的多样性/归一化均宽缩放率差异分离代数复杂性类"],
            ["积和式与哈密顿圈", "多线性系数高阶张量", "高维网格/对称点集", "加法门（\\(\\oplus\\)）与乘法门对 \\(H_S\\) 的上界约束低于目标多体共享下界"],
            ["FFT 与纸带整数乘法", "DFT 算子 / 图灵机时空轨迹张量", "时空局部邻接几何配置", "读写头局部移动上界与全局卷积/频域共享标签的凸包均宽下界冲突"],
        ],
        caption="表 5A.1 · 欧氏张量几何（Family 379）四类核心应用速览",
    ))

    # ------------------------------------------------------------------
    # 5A.4
    # ------------------------------------------------------------------
    body.append(h2("etg-vs-atg", "5A.4", "从欧氏张量几何（ETG）到算术张量几何（ATG）的跃迁"))
    body.append(
        r"<p>理解 ETG 与 ATG 的分界，核心是看清从 <code>[P1]</code>（2026-11-24）到 <code>[P2]</code>–<code>[P4]</code>（2026-12-11/14）究竟新增了哪四个在单域复杂度理论里完全不需要的算术部件：</p>"
    )

    body.append(formula(
        r"\underbrace{H_S(T) \;\text{在单域 }\mathbb{F}\text{ 上}}_{\text{ETG（[P1] / Family 379）}} \;\;\xrightarrow{\;\;+\,(G,L)\;\;+\;\text{Adelic 乘积公式}\;\;+\;\text{模谱平坦空间}\;\;+\;\xi\text{ 域迹乘子}\;\;}\;\; \underbrace{\rho Q \ge H/g^4 \text{ 触发跨位矛盾}}_{\text{ATG（[P2]–[P4] / Family 382–386）}}",
        [
            (r"+ (G, L)", "Theorem 1.1（双误差刚性）：允许同时存在小范数解析截断误差 \(G\) 与低秩代数例外 \(L\)，解决单域精确谱点在欧氏拓扑下对近似扰动不稳定的问题。"),
            (r"+\,\text{Adelic 乘积公式}", "Theorem A.1、Theorem 1.3 与 Theorem H.1：将单一域上的张量秩下界升级为“阿基米德位 vs. 无穷多个非阿基米德素数位”的跨位双边估计。"),
            (r"+\,\text{模谱平坦空间}", "Theorem 5.8（<code>[P2]</code> §9–§15）：在正特征（模 \(p\)）下保持谱几何结构与二维格点盒缩放，使素数位上的局部模退化可控。"),
            (r"+\,\xi\text{ 域迹乘子}", r"Theorem 16.4：利用 Minkowski 凸体定理构造全局数域乘子 \(\xi\)，将分散在局部素数位上的有效逼近阶 \(\rho Q\) 与全局代数高度 \(H\) 联立。"),
        ],
        label="式 (5A.7) · 从 ETG 升级为 ATG 的四个新增算术部件",
    ))

    body.append(table(
        ["比较维度", "欧氏张量几何（ETG，[P1] / Family 379）", "算术张量几何（ATG，[P2]–[P4] / Family 382–386）"],
        [
            ["工作基域", "单一固定域 \\(\\mathbb{F}\\)", "数域 \\(K\\) 与整数环 \\(\\mathcal{O}_K\\)，联立阿基米德位与无穷多个素数位"],
            ["误差容忍度", "仅限精确限制序或代数边界退化（\\(\\varepsilon\\to 0\\)）", "定量容忍解析截断误差 \\(G\\) 与低秩例外 \\(L\\)（\\(Y^{\\otimes n}=Z+G+L\\)）"],
            ["核心几何与证明工具", "Tensor Power Trick、Zariski 维数控制、树上下界、非主超滤切锥、弯曲 \\(\\mathrm{CAT}(0)\\) 三叉星与均宽 \\(W(S)\\)", "模谱平坦空间、二维格点盒缩放、Adelic 单边高度守恒与 Hodge 过滤放置"],
            ["原生研究目标", "代数复杂性下界（\\(\\omega=9/4\\)、电路、FFT、纸带乘法）与极值组合", "超越数论、丢番图几何、解析数论（ERH）与算术几何（Mumford–Tate、弱 BSD、\\(\\Sha\\)）"],
        ],
        caption="表 5A.2 · 欧氏张量几何（ETG）与算术张量几何（ATG）的系统对照",
    ))

    body.append(source_box(
        "<b>本章参考来源：</b>"
        "OpenAI (2026-11-24), <i>Euclidean geometry in the asymptotic spectrum of tensors</i>（<code>[P1]</code>）及 Family 379 目录（<code>openai/math/history.md</code>）；"
        "Strassen (1988), <i>The asymptotic spectrum of tensors</i>；"
        "Bryant &amp; Tupper (2012, 2014, 2024)；"
        "Bridson &amp; Haefliger (1999), <i>Metric Spaces of Non-Positive Curvature</i>；"
        "以及 <code>arXiv:2611.38525v3</code>（2026-12-07）与 MathOverflow Q518206 公开讨论。"
    ))

    examples = [
        {
            "title": "验证谱距离三角不等式与树上下界 \(\operatorname{diam}(S)\le\delta(S)\le\sum_{e\in T}d(e)\)",
            "level": "代数与几何推导 · 中级",
            "badge": "teal",
            "q": (
                r"<p>（1）利用 Strassen 谱点公理（限制单调性与张量积可加性），写出 \(d_\varphi(x,z) \le d_\varphi(x,y) + d_\varphi(y,z)\) 的完整代数证明。</p>"
                r"<p>（2）给定有限点集 \(S\) 上的一棵生成树 \(T\)，写出如何通过在每个顶点施加本地对角收缩证明 \(\delta(S) \le \sum_{e\in E(T)} d_\varphi(e)\)。</p>"
            ),
            "hint": (
                r"<p>第（1）问在公共模式 \(y\) 上把两个 2×2 单位矩阵相乘（双线性收缩）；第（2）问把树边上的独立二元共享标签做张量积，再在每个度为 \(r_v\) 的顶点把 \(r_v\) 个标签锁定为一致。</p>"
            ),
            "a": (
                r"<ol>"
                r"<li><strong>三角不等式证明：</strong>张量 \(D_{\{x,y\}}(2) \otimes D_{\{y,z\}}(2) = \sum_{a,b\in\{0,1\}} e_a^{(x)} \otimes (e_a \otimes e_b)^{(y)} \otimes e_b^{(z)}\)。在模式 \(y\) 上施加本地线性映射 \(A_y(e_a \otimes e_b) = \delta_{ab}\cdot 1\)，而在 \(x, z\) 上保持恒等映射，立即得到 \(D_{\{x,z\}}(2) \le D_{\{x,y\}}(2) \otimes D_{\{y,z\}}(2)\)。取对数谱泛函 \(H = \log_2 \varphi\)，由限制单调性与张量积可加性即得 \(d_\varphi(x,z) \le d_\varphi(x,y) + d_\varphi(y,z)\)。</li>"
                r"<li><strong>生成树上界证明：</strong>对每条树边 \(e=\{u,v\}\in E(T)\) 放置独立共享标签 \(\Delta_{e,q}\)，形成张量积 \(\bigotimes_{e\in E(T)} \Delta_{e,q}\)。在每个顶点 \(v\in S\) 处施加本地对角收缩 \(A_v(e_{a_1}\otimes\cdots\otimes e_{a_{r_v}}) = \mathbf{1}_{a_1=\cdots=a_{r_v}}\,e_{a_1}\)。因生成树连通，所有边标签被唯一锁定为同一 \(a\in[q]\)，从而证明 \(\Delta_{S,q} \le \bigotimes_{e\in E(T)} \Delta_{e,q}\)。应用 \(H\) 并除以 \(\log_2 q\) 即得 \(\delta(S) \le \sum_{e\in E(T)} d_\varphi(e)\)。</li>"
                r"</ol>"
            ),
        },
        {
            "title": "验算平坦平面 \(P/\kappa = 2\) 屏障与弯曲 \(\mathrm{CAT}(0)\) 三叉星的并联电阻折扣",
            "level": "定量推导 · 进阶",
            "badge": "accent",
            "q": (
                r"<p>（1）证明在平坦欧氏平面 \(\mathbb{R}^2\) 上，无论如何调整三角形三边长 \((d_{12}, d_{23}, d_{31})\)，周长 \(P\) 与共享标签均宽价格 \(\kappa = \Delta(S)\) 的比值恒为 \(2\)。</p>"
                r"<p>（2）在臂长为 \((a_1, a_2, a_3)\) 的弯曲 \(\mathrm{CAT}(0)\) 三叉星上，利用并联电阻折扣下界 \(\kappa \ge a_1+a_2+a_3 - (\sum a_i^{-1})^{-1}\)，分别计算等臂情形 \((1,1,1)\) 与非对称情形 \((1,1,2)\) 下的比值 \(P/\kappa\)，验证最大值在何处取到。</p>"
            ),
            "hint": (
                r"<p>三叉星中两两距离为 \(d_{ij}=a_i+a_j\)，故周长 \(P=2(a_1+a_2+a_3)\)。对第（2）问直接代入并结合 Cauchy–Schwarz 不等式 \((a_1+a_2+a_3)(a_1^{-1}+a_2^{-1}+a_3^{-1}) \ge 9\) 判断极值。</p>"
            ),
            "a": (
                r"<ol>"
                r"<li><strong>平坦平面屏障：</strong>在 \(\mathbb{R}^2\) 中，三角形凸包的归一化均宽（半周长）严格等于 \(\kappa = \frac{1}{2}(d_{12}+d_{23}+d_{31}) = P/2\)，故 \(P/\kappa \equiv 2\)，无法导出任何高于 \(2\) 的矩阵乘法指数界。</li>"
                r"<li><strong>三叉星计算与极值：</strong>由 Cauchy–Schwarz 不等式，\(S_1 := a_1+a_2+a_3\) 与 \(S_{-1} := a_1^{-1}+a_2^{-1}+a_3^{-1}\) 满足 \(S_1 S_{-1} \ge 9\)，即 \(S_{-1}^{-1} \le S_1/9\)，因此 \(\kappa \ge S_1 - S_1/9 = \frac{8}{9}S_1\)，从而 \(P/\kappa \le \frac{2 S_1}{(8/9) S_1} = 9/4\)，等号当且仅当 \(a_1=a_2=a_3\) 时取到。<br>"
                r"具体验算：\((1,1,1)\) 时 \(P=6, \kappa \ge 3 - 1/3 = 8/3\)，给出 \(P/\kappa = 6/(8/3) = 9/4 = 2.25\)；\((1,1,2)\) 时 \(P=8, \kappa \ge 4 - (1+1+1/2)^{-1} = 4 - 2/5 = 18/5 = 3.6\)，给出 \(P/\kappa = 8/3.6 = 20/9 \approx 2.222 < 9/4\)。</li>"
                r"</ol>"
            ),
        },
        {
            "title": "为什么单靠欧氏张量几何（ETG）无法直接证明 Schanuel 或 ERH？",
            "level": "架构辨析 · 中级",
            "badge": "teal",
            "q": (
                r"<p>若只保留 <code>[P1]</code> 的单域欧氏张量几何，去掉式 (5A.7) 中的四个新增算术部件，在尝试证明 Schanuel 猜想或 ERH 时会在哪两个关键环节受阻？</p>"
            ),
            "hint": (
                r"<p>分别从“解析近似误差 \(G\) 与低秩例外 \(L\) 对普通谱点的破坏”以及“阿基米德位与无穷多个有限素数位的乘积公式联立”两个角度回答。</p>"
            ),
            "a": (
                r"<ol>"
                r"<li><strong>对近似误差缺乏刚性：</strong>ETG 谱点仅对精确限制序或代数边界退化单调。在 Schanuel 或 ERH 的数论辅助构造中，必须引入泰勒截断解析误差 \(G\) 与低秩代数例外 \(L\)；在普通欧氏拓扑下极小扰动即可令低秩张量退化为满秩，必须依靠 <code>[P2]</code> 的 Theorem 1.1 与二维格点盒缩放才能保持下界稳定。</li>"
                r"<li><strong>缺乏跨位（Adelic）与正特征回粘机制：</strong>ETG 工作在单一域上，无法把复数位（控制绝对值与解析零点）与正密度有限素数位 \(\mathbb{F}_p\)（控制素数计数与整除幂次）联立；必须借助 Adelic 比较（Theorem A.1 / 1.3）、模谱平坦空间（Theorem 5.8）与域迹乘子（Theorem 16.4）才能完成局部到全局的矛盾推导。</li>"
                r"</ol>"
            ),
        },
    ]

    return {
        "id": "05a-euclidean-tensor-geometry",
        "num": 5,
        "num_label": "05A",
        "nav_num": "05A",
        "short": "欧氏张量几何（ETG）",
        "nav_title": "欧氏张量几何：[P1] 底层技术与复杂性下界",
        "title": "第 05A 章：欧氏张量几何（ETG）——[P1] 底层证明技术与复杂性下界",
        "subtitle": "深入拆解 [P1] 的 Tensor Power Trick、Zariski 维数控制、树上下界、非主超滤切锥与弯曲 CAT(0) 三叉星 ω = 9/4 推导链",
        "desc": "系统拆解单域欧氏张量几何（[P1] / Family 379）的底层证明技术，涵盖 Tensor Power Trick、树上下界、非主超滤超极限、弯曲 CAT(0) 三叉星并联电阻折扣与球面张量反证链，以及向 ATG 的跃迁。",
        "kicker": "单域底座 · [P1] 底层技术与复杂性",
        "stage": "单域底座",
        "duration": "45–60 分钟",
        "prereq": ["第 5 章 谱几何与归一化均宽", "第 8 章 §8.3 CAT(0) 定义"],
        "goals": [
            "能一步不跳地证明谱距离三角不等式、生成树上界与多样性三角不等式",
            "理解 Tensor Power Trick 如何通过 Zariski 闭包 O(n^D) 维数控制消去亚指数误差，以及非主超滤如何构造 CAT(0) 切锥",
            "说清为何平坦欧氏平面停在 P/κ = 2，并掌握弯曲 CAT(0) 三叉星并联电阻折扣（ω ≤ 9/4）与球面张量/列表互异压缩反证链（ω ≥ 9/4）",
            "清晰区分从 ETG 跃迁到 ATG 所新增的四个算术部件与 Lean 4 形式化口径",
        ],
        "gate": None,
        "body": "\n".join(body),
        "examples": examples,
    }
