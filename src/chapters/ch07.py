# -*- coding: utf-8 -*-
from components import formula, callout, figure, widget, table, source_box, checklist, pill_row
from figures import FIGURES


def build():
    b = []
    b.append(r'''
<p class="lead">第 6 章解决的是“同一站点配置下，近似能不能省价格”。这一章把第 4 章的<b>位、权重、乘积公式、高度</b>全部接上：在数域的每个位 \(v\)，用一个局部泛函 \(P_v\) 与全局几何泛函 \(H\) 比较；每个位允许有一个非负间隙，但<b>按权重加权求和的总间隙被张量高度控制</b>。这就是 2026-12-11《Adelic comparison for tensors and Hodge filtrations》的 Theorem A.1，以及 2026-12-14《Simultaneous adelic comparison and arithmetic tensor geometry》的 Theorem 1.3。最后简要介绍它向 Hodge 过滤的应用。</p>
''')

    b.append('<h2 id="from-product-formula"><span class="h2-num">7.1</span><span>问题：从数乘的乘积公式到张量的 Adelic 比较</span></h2>')
    b.append(r'''
<p>第 4 章的乘积公式说：对非零标量 \(c\in K^\times\)，\(\sum_v n_v\ln|c|_v=0\)。换成“价格”的语言，标量的几何价格是 \(H(c)=0\)，因为 \(H\) 对非零数乘不变；局部价格是 \(P_v(c)=\lambda\ln|c|_v\)，其中 \(\lambda>0\) 是调节系数范数权重的参数。于是“每个位上的局部价格 \(P_v(T)\) 不超过全局价格加上系数范数”在标量时恰好取等：\(P_v(c)=H(c)+\lambda\ln|c|_v\)，间隙为 0，总间隙为 0，而“总间隙 ≤ 某个高度”就退化为 \(0\le0\)，即乘积公式。</p>
<p>对张量，问题变成：固定一个系数在数域 \(K\) 中的张量 \(T\)，能否在<b>每个位 \(v\)</b> 构造局部泛函 \(P_v\)，使每个位上的比较误差 \(g_v=H(T)+\lambda\ln F_v(T)-P_v(T)\) 非负，而且加权总误差 \(\sum_v n_v\mathbb E[g_v]\) 被一个“高度”控制？直觉是：如果 \(T\) 的系数在无穷位很大，那么它在有限位可以被 \(p\) 的幂整除，有限位的局部价格会下降；总下降量不能超过无穷位系数大小所提供的“预算”。</p>
''')

    b.append('<h2 id="theorem-a1"><span class="h2-num">7.2</span><span>Adelic 比较定理 A.1：每个位的局部泛函与总间隙</span></h2>')
    b.append(r'''
<p>取<b>全虚数域</b> \(K\)（没有实嵌入；若 \(K\) 有实嵌入，添上 \(i\) 即可）。对每个位 \(v\) 用第 4 章的权重 \(n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\) 和归一化绝对值（有限位 \(|p|_v=p^{-1}\)）。对张量 \(T\) 的系数定义局部范数：无穷位用欧氏范数，有限位用最大范数（与第 4 章 4.5 节相同）：</p>
''')
    b.append(formula(
        r"F_v(T)=\left(\sum_{\mathbf i}|T_{\mathbf i}|_v^2\right)^{1/2}\ \ (v\mid\infty),\qquad F_v(T)=\max_{\mathbf i}|T_{\mathbf i}|_v\ \ (v\nmid\infty),\qquad h_F(T)=\sum_{v\in\Omega_K}n_v\ln F_v(T).",
        [
            (r"K", r"全虚数域：没有实嵌入的数域；所有无穷位都是复位，局部域 \(K_v=\mathbb C\)。"),
            (r"v", r"\(K\) 的位：一个复位，或一个素理想对应的有限位。"),
            (r"T_{\mathbf i}", r"张量 \(T\) 在多重指标 \(\mathbf i\) 处的系数，是 \(K\) 中的代数数。"),
            (r"F_v(T)", r"位 \(v\) 处的系数范数：无穷位取系数复模的欧氏范数，有限位取最大模范数；都使用自然对数。"),
            (r"\Omega_K", r"\(K\) 的全体位的集合。"),
            (r"n_v", r"位权重 \([K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\)；同一个有理位 \(v_0\) 上方的权重和为 1。"),
            (r"h_F(T)", r"张量的对数高度：各位 \(\ln F_v(T)\) 按 \(n_v\) 加权求和；标量时由乘积公式恒为 0。"),
        ],
        label="各位的范数与高度（自然对数）", tag="A 级定义 · 与第 4 章一致"
    ))
    b.append(r'''
<p>与第 5、6 章的谱泛函不同，这里的 \(P_v\) 不是确定的一个函数，而是每个位 \(v\)、每个尺度 \(\lambda>0\) 有一个<b>平移不变的 Borel 概率分布</b>，随机抽取一个局部张量泛函 \(P_v\)。它不是对位置的齐次函数；但在同一站点上的固定张量上，\(P_v(T)\) 是一个随机变量。定理保证：无论抽到分布支持中的哪一个，下面的第一个不等式都成立；而第二个不等式控制期望。</p>
''')
    b.append(formula(
        r"P_v(T)\le H(T)+\lambda\ln F_v(T),\qquad \sum_{v\in\Omega_K}n_v\Big(\mathbb E P_v(T)-H(T)\Big)\ge0\qquad(\text{对每个非零 }T).",
        [
            (r"P_v(T)", r"位 \(v\) 处的局部张量泛函值；题面主要用一般张量 \(T\) 陈述，后面才在具体矩阵示例中写出显式公式。它是随机变量，分布由 \(v,\lambda\) 决定。"),
            (r"H(T)", "全局几何张量泛函：对放置的张量给出实数，数乘不变、对平面正缩放一次齐次、张量积可加、张量限制不增。"),
            (r"\lambda", r"正参数：调节系数范数项的权重。\(\lambda\ln F_v(T)\) 就是“这个位允许的系数大小预算”。"),
            (r"F_v(T)", r"位 \(v\) 处的系数范数（无穷位欧氏范数，有限位最大范数）。"),
            (r"\ln", "自然对数；本定理的所有对数和熵都用自然对数。"),
            (r"\mathbb E P_v(T)", r"对 \(P_v\) 所在的 Borel 概率分布取期望。"),
            (r"\sum_v n_v(\mathbb E P_v(T)-H(T))", "第二个不等式（乘积不等式）：所有位上局部期望价格减去全局价格，按权重求和必须非负；项在有限多个位之外非正，求和收敛。"),
            (r"1\le\varphi(T)", r"该比较背后的谱点满足 \(1\le\varphi(T)\le\operatorname{rank}(T)\)；但 \(H\) 与 \(P_v\) 不必由同一个谱点给出。"),
        ],
        label="Theorem A.1（Adelic comparison theorem for tensors）", tag="B 级 · 预印本定理（2026-12-11）"
    ))
    b.append(r'''
<p>把两式相减（第一个不等式移项）就得到“间隙”形式。令</p>
''')
    b.append(formula(
        r"g_v:=H(T)+\lambda\ln F_v(T)-P_v(T)\ge0,\qquad \sum_{v\in\Omega_K}n_v\,\mathbb E[g_v]\le\lambda\,h_F(T)=\lambda\sum_{v\in\Omega_K}n_v\ln F_v(T).",
        [
            (r"g_v", r"位 \(v\) 处的比较间隙：全局价格加系数范数预算，再减去局部价格；第一式保证它在分布的支持上非负。"),
            (r"\sum_v n_v\mathbb E[g_v]", r"加权总间隙：每个位的间隙乘权重 \(n_v\) 再求和、取期望。"),
            (r"h_F(T)", r"第 4 章定义的张量对数高度 \(\sum_v n_v\ln F_v(T)\)；标量时由乘积公式恒为 0。"),
            (r"\lambda h_F(T)", r"总间隙的预算：调节参数 \(\lambda\) 乘张量高度。"),
            (r"\le", r"不等号来自第二个乘积不等式：\(\sum n_v(\mathbb E P_v-H)\ge0\) 等价于 \(\sum n_v\mathbb E[g_v]\le\lambda\sum n_v\ln F_v(T)\)。"),
        ],
        label="间隙与高度预算：局部可以错，但加权总和受高度控制", tag="B 级 · 预印本推论"
    ))
    b.append(figure(
        FIGURES["adelic_gap"](), 29,
        r"Adelic 比较的局部间隙：每个位 \(v\) 有一根“外柱” \(H(T)+\lambda\ln F_v(T)\) 和一根“内柱” \(P_v(T)\)，两者高度差是间隙 \(g_v\ge0\)；按权重 \(n_v\) 加权求和后总间隙不超过 \(\lambda h_F(T)\)。",
        r"从左到右四个示例位：无穷位、\(v\mid2\)、\(v\mid5\)、\(v\mid3\)。外框顶部表示上界 \(H+\lambda\ln F_v\)，青色内柱是局部价格 \(P_v\)，顶部橙色部分是间隙 \(g_v\)。最右边小框总结 \(\sum_v n_v\mathbb E[g_v]\le\lambda h_F(T)\)；最底部提醒：标量时每个间隙都是 0，总间隙为 0，正是乘积公式。柱子只是示意高度，不对应具体数值。",
        fid="fig-adelicgap"
    ))
    b.append(r'''
<p><b>为什么局部泛函要随机？</b>因为要同时控制所有张量、所有缩放，很难用一个确定的局部泛函在每个张量上都贴近上界；随机分布允许“对每个张量存在好的取值”，同时用期望的线性把总间隙的界加起来。Theorem A.1 的证明分两段（预印本 A1 末尾概述）：先用格点盒、数域提升与域迹构造 \(H\) 与高度估计；再对 \(H+\lambda\ln F_v\) 做正则化，在每个位同时选取相加性张量泛函，并用一个奇偶构造迫使无穷位出现精确的 \(\lambda/2\) 修正。</p>
''')
    b.append(callout(
        r"无穷位的 \(\lambda/2\) 修正去哪了",
        r"Theorem A.1 的局部泛函在无穷位有一条特殊规则：直接和在站点集 \(S\) 上使用参数 \(W(S)+\lambda/2\)，而有限位使用参数 \(W(S)\)。因此对共享标签 \(D_S(q)\)，无穷位价格是 \((W(S)+\lambda/2)\ln q\)，有限位是 \(W(S)\ln q\)。这个 \(\lambda/2\) 正是“欧氏范数是系数平方向量和开根号”在熵尺度上的体现：\(\frac{\lambda}{2}\ln q=\lambda\ln\sqrt q\)，而 \(\sqrt q\) 是长度 \(q\) 向量的欧氏范数。",
        "key"
    ))

    b.append(r'<h2 id="scalar-and-diag"><span class="h2-num">7.3</span><span>两个手算例子：标量等号与 \(\mathrm{diag}(1,p^m)\)</span></h2>')
    b.append(r'''
<p><b>例 A：标量 \(c\ne0\)。</b>由 \(H\) 对非零数乘不变，\(H(c)=H(1)=0\)；由局部泛函规则，\(P_v(c)=\lambda\ln|c|_v\)；而 \(F_v(c)=|c|_v\)。于是每个位的间隙 \(g_v=0+\lambda\ln|c|_v-\lambda\ln|c|_v=0\)。总间隙为 0，而第二个乘积不等式取等；把 \(P_v(c)\) 代回去得到 \(\sum_v n_v\lambda\ln|c|_v=0\)，即第 4 章的乘积公式。所以 Adelic 比较定理确实把乘积公式包含为“标量等号特例”。</p>
<p><b>例 B：两点相距 1 的矩阵 \(T=\mathrm{diag}(1,p^m)\)。</b>这个矩阵的几何价格是 \(\ln 2\)：两点距离 1 时，矩阵价格等于秩的对数，秩为 2。虽然元素 \(1\) 与 \(p^m\) 互素（最大公因数为 1），但模 \(p\) 约化后第二行变成 0，秩从 2 掉到 1。局部价格把这个“掉秩的深度 \(m\)”记录了下来：</p>
''')
    b.append(formula(
        r"T=\operatorname{diag}(1,p^m),\qquad H(T)=\ln2,\qquad F_v(T)=1,\qquad P_v(T)=\ln(1+p^{-m\lambda}),\qquad g_v=\ln\frac{2}{1+p^{-m\lambda}}\quad(v\mid p).",
        [
            (r"T", r"两个指标相距 1 的 \(2\times2\) 整数对角矩阵；\(m\ge1\) 是正整数，\(p\) 是素数。"),
            (r"p", r"一个素数；在 \(v\mid p\) 的有限位处，归一化绝对值 \(|p|_v=p^{-1}\)。"),
            (r"H(T)=\ln2", r"距离 1 的矩阵几何价格等于秩的对数；\(\operatorname{rank}T=2\)，所以 \(H(T)=\ln2\)。"),
            (r"F_v(T)=1", r"最大范数：\(\max(|1|_v,|p^m|_v)=\max(1,p^{-m})=1\)。"),
            (r"P_v(T)", r"局部价格：\(T\) 是两个对角秩 1 项的直和，有限位直和参数 \(W(\{x,y\})=1\)，所以 \(P_v(T)=\ln(e^0+e^{-m\lambda\ln p})=\ln(1+p^{-m\lambda})\)。"),
            (r"g_v", r"有限位间隙：\(\ln2+\lambda\ln1-\ln(1+p^{-m\lambda})=\ln\frac{2}{1+p^{-m\lambda}}\)。"),
            (r"\ln\frac{2}{1+p^{-m\lambda}}", r"随 \(m\) 严格增大：当 \(m\to\infty\) 时 \(p^{-m\lambda}\to0\)，间隙趋于 \(\ln2\)，但永远到不了 \(\ln2\)。"),
        ],
        label=r"\(\operatorname{diag}(1,p^m)\)：模 \(p\) 秩恒为 1，有限位间隙却随 \(m\) 增大", tag="B 级 · 预印本例子"
    ))
    b.append(figure(
        FIGURES["diag_pm"](), 30,
        r"左：整数矩阵 \(\mathrm{diag}(1,p^m)\) 在 \(\mathbb Q\) 上秩为 2、几何价格 \(\ln2\)，模 \(p\) 约化后秩降为 1；右：\(p=2,\lambda=1\) 时，有限位间隙 \(g_v=\ln 2-\ln(1+2^{-m})\) 占 \(\ln2\) 的比例随 \(m\) 严格增大并趋于 1。",
        r"先看左边上下两个矩阵：上面是 \(\mathrm{diag}(1,p^m)\)，两个对角元都非零；模 \(p\) 约化后下对角元变成 0，只剩一个 1，所以 \(\mathbb F_p\) 上秩为 1——但两个整数元素 1 和 \(p^m\) 是互素的，通常的“公因数”看不见这个掉秩。右图的横轴是 \(m\)，纵轴是间隙除以 \(\ln2\)：从 \(m=0\) 的 0 上升到接近 1，金色虚线是极限 \(\ln2\)。",
        fid="fig-diagpm"
    ))
    b.append(r'''
<p>有限位间隙最大也只有 \(\ln2\)；那么总间隙不会超过高度吗？会：在无穷位，系数 \(p^m\) 使欧氏范数 \(F_\infty(T)=\sqrt{1+p^{2m}}\) 约为 \(p^m\)，高度 \(h_F(T)=\ln\sqrt{1+p^{2m}}\approx m\ln p\) 随 \(m\) 线性增长，给总间隙提供了足够预算。对固定的 \(\lambda\)，加权总间隙满足 \(\sum_v n_v\mathbb E[g_v]\le\lambda\ln\sqrt{1+p^{2m}}\)。也就是说：<b>数越大，模 \(p\) 掉秩越深，但无穷位的高度也越大，两者由 Adelic 比较精确平衡。</b></p>
''')

    b.append(r'<h2 id="simultaneous"><span class="h2-num">7.4</span><span>同时版本 Theorem 1.3：一个 \(H\)、每个素数一个概率律，对所有张量与所有 \(\lambda\) 同时有效</span></h2>')
    b.append(r'''
<p>Theorem A.1 是在固定数域 \(K\)、固定 \(\lambda\) 下，对每个位 \(v\) 构造分布。2026-12-14 的预印本把结论加强成“同时”版本：几何泛函 \(H\) 只选一次（定义在代数整数张量上，取有理数域的代数闭包），每个有理素数 \(p\) 只选一个概率律，<b>对所有非零整张量 \(T\) 和所有 \(\lambda>0\) 同时生效</b>。这就是 Theorem 1.3 标题里的 “Simultaneous”。</p>
''')
    b.append(formula(
        r"P_\lambda(T;x)=\lambda P_1(T;x/\lambda),\qquad P_\lambda(T)\le H(T),\qquad \sum_{p}\mathbb E_{\lambda,p}\big[H(T)-P_\lambda(T)\big]\le\lambda\,h_\infty(T).",
        [
            (r"H", r"一个固定的几何张量泛函（在每个正尺度、每个素数上共用同一个 \(H\)）。"),
            (r"p", r"遍历所有有理素数；每个 \(p\) 有一个 Borel 概率律，随机选一个位 \(v\mid p\) 与尺度 1 的局部泛函 \(P_1\)。"),
            (r"P_\lambda(T;x)", r"把尺度 1 泛函缩放为尺度 \(\lambda\)：先把所有站点距离除以 \(\lambda\)，再把整个值乘 \(\lambda\)；\(x\) 是站点位置列表。"),
            (r"P_\lambda(T)", r"固定站点配置 \(x\) 时的简写：\(P_\lambda(T):=P_\lambda(T;x)\)；式中 \(H(T)\) 也在同一固定配置 \(x\) 下理解。"),
            (r"x/\lambda", r"把配置 \(x\) 的所有距离按 \(1/\lambda\) 缩放，不改变形状。"),
            (r"\mathbb E_{\lambda,p}", r"在素数 \(p\) 上由该概率律诱导的期望；若底域是数域 \(K\)，位的边缘分布是 \((n_w)_{w\mid p}\)，权重 \(n_w\) 自动包含在分布里。"),
            (r"h_\infty(T)", r"无穷位平均对数 Frobenius 范数：\(h_\infty(T)=\frac{1}{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}\ln\|\sigma T\|_F\)，\(\sigma T\) 是嵌入后的系数数组；当 \(T\) 是有理整张量（\(K=\mathbb Q\)）时只有一个标准嵌入，化为 \(h_\infty(T)=\ln\|T\|_F\)。"),
            (r"P_\lambda(T)\le H(T)", r"对每个支持的取值、每个非零整张量、每个 \(\lambda>0\) 都成立的第一不等式。"),
            (r"\sum_p\mathbb E_{\lambda,p}[H-P_\lambda]", r"所有素数上的期望损失之和：总损失被右侧的尺度 \(\lambda\) 乘无穷位高度控制。"),
        ],
        label="Theorem 1.3（同时 Adelic 比较）：一个几何泛函 + 每个素数一个律", tag="B 级 · 预印本定理（2026-12-14）"
    ))
    b.append(r'''
<p>对矩阵，Theorem 1.3 给出一个完全显式的 Smith 因子不等式。设 \(T\) 是秩 \(q>0\) 的整数矩阵，Smith 标准形有非零对角元（Smith 因子）\(d_1,\dots,d_q\)（正整数，满足 \(d_1\mid d_2\mid\cdots\mid d_q\)）。矩阵两指标相距 1 时 \(H(T)=\ln q\)；局部值在 \(p\) 处是 \(\ln\sum_{j=1}^q |d_j|_p^{\lambda}\)。代入 Theorem 1.3 的损失 \(H-P_\lambda\) 并对 \(p\) 求和：</p>
''')
    b.append(formula(
        r"\sum_{p}\ln\frac{q}{\sum_{j=1}^{q}|d_j|_p^{\lambda}}\ \le\ \lambda\ln\|T\|_F\qquad(\lambda>0).",
        [
            (r"T", r"秩为 \(q>0\) 的整数矩阵，两指标放在距离 1 的两点；\(\|T\|_F=\sqrt{\sum_{i,j}T_{ij}^2}\)。"),
            (r"q", "矩阵的秩，也是非零 Smith 因子的个数。"),
            (r"d_1,\dots,d_q", r"Smith 标准形的非零对角元（Smith 因子）：可通过整数可逆行、列变换把 \(T\) 化为 \(\mathrm{diag}(d_1,\dots,d_q,0,\dots,0)\)。"),
            (r"p", r"遍历所有素数；对不整除 \(d_1\cdots d_q\) 的素数，分母等于 \(q\)，该项为 \(\ln1=0\)，所以只有有限项非零。"),
            (r"|d_j|_p", r"归一化 \(p\)-adic 绝对值，\(|p|_p=p^{-1}\)；若 \(d=p^a\frac{u}{v}\)，则 \(|d|_p=p^{-a}\)。"),
            (r"\lambda", r"任意正尺度参数；Theorem 1.3 对每个 \(\lambda>0\) 都成立。"),
            (r"\sum_{j=1}^q|d_j|_p^\lambda", r"在素数 \(p\) 处的局部值指数形式；随 \(\lambda\to\infty\) 趋向于 \(p\nmid d_j\) 的因子个数，即 \(T\) 模 \(p\) 的秩。"),
            (r"\ln\frac{q}{\sum_j|d_j|_p^\lambda}", r"在 \(p\) 处的损失 \(H-P_\lambda\)：因为 \(0<|d_j|_p\le1\)，分母 \(\le q\)，损失非负。"),
            (r"\lambda\ln\|T\|_F", r"右侧预算；对 \(K=\mathbb Q\)，\(h_\infty(T)=\ln\|T\|_F\)。"),
        ],
        label=r"Smith 因子不等式：模 \(p\) 掉秩越深，局部损失越大", tag="B 级 · 预印本 Theorem 1.3 的矩阵特例"
    ))
    b.append(r'''
<p>三个检查：<b>①</b> 当 \(q=1\)、\(d_1=c\) 是正整数时，左边是对 \(p\mid c\) 的 \(-\lambda\ln|c|_p\) 求和，等于 \(\lambda\ln c=\lambda\ln\|T\|_F\)，正是乘积公式的等号。<b>②</b> 对 \(\mathrm{diag}(1,p^m)\)，只有素数 \(p\) 有非零贡献，左边是 \(\ln\frac{2}{1+p^{-m\lambda}}\)，与 7.3 节算出的有限位间隙一致。<b>③</b> 当 \(\lambda\to\infty\) 时，分母 \(\sum_j|d_j|_p^\lambda\) 趋于 \(T\) 模 \(p\) 的秩（单位 Smith 因子的个数），所以 \(\ln(q/\text{分母})\) 趋于“模 \(p\) 掉秩数”的对数。该不等式的完整 8 行初等证明（仅用 AM–GM、乘积公式与 Hadamard 不等式）以及逐位选择定理（Placewise Choice）见<a href="14-appendix-part2.html#bk-ch13">附录 A3（Ch 13）</a>。</p>
''')

    b.append('<h2 id="hodge"><span class="h2-num">7.5</span><span>为什么关心 Hodge 过滤：Theorem H.1 的概览（只述不证）</span></h2>')
    b.append(r'''
<p>《Adelic comparison for tensors and Hodge filtrations》的最终目标不在张量本身，而在<b>Hodge 过滤</b>：它是复向量空间上的一列嵌套子空间，用来记录复几何中微分形式按“类型”的分层。标准背景（例如 Voisin 的教材）如下：</p>
''')
    b.append(formula(
        r"V_{\mathbb C}=F^0\supset F^1\supset\cdots\supset F^w\supset F^{w+1}=0,\qquad \nabla(F^p)\subset F^{p-1}\otimes\Omega^1.",
        [
            (r"V_{\mathbb C}", r"复系数化的上同调（或向量丛）向量空间；\(F^\bullet\) 是它上面的递减过滤。"),
            (r"F^p", r"第 \(p\) 步 Hodge 子空间，满足 \(F^0=V_{\mathbb C}\)、\(F^{w+1}=0\)，且逐层包含；在椭圆曲线的 \(H^1\) 中，\(F^1=H^{1,0}\) 是全纯微分形式那一行。"),
            (r"w", r"Hodge 结构的权重；过滤从 \(p=0\) 降到 \(p=w\)。"),
            (r"\nabla", r"Gauss–Manin 联络（对族上的上同调做微分）；\(\Omega^1\) 是底流形的微分形式层。"),
            (r"\nabla(F^p)\subset F^{p-1}\otimes\Omega^1", r"Griffiths 横截性：对第 \(p\) 步过滤求导，最多只能下降一步，落到 \(F^{p-1}\) 里。"),
        ],
        label="标准背景：Hodge 过滤与 Griffiths 横截性", tag="A 级 · 标准 Hodge 理论（未在预印本中证明）"
    ))
    b.append(figure(
        FIGURES["hodge_flag"](), 31,
        r"Hodge 过滤是一列嵌套子空间 \(F^0\supset F^1\supset\cdots\)；Griffiths 横截性 \(\nabla(F^p)\subset F^{p-1}\otimes\Omega^1\) 限制微分只能把过滤层级往下推一步。",
        r"从下往上看，向量空间被分成一层层“旗子”：\(F^0\) 整空间，\(F^1\) 拿掉最低一层，\(F^2\) 再拿掉一层。右侧金色箭头表示求导 \(\nabla\)：它把 \(F^p\) 中的元素送到 \(F^{p-1}\)（允许下降一级），不能跳到更低以外的 \(F^{p-2}\) 里没有的关系；在高维权重中，这控制了周期映射的微分只能有特定形式。",
        fid="fig-hodgeflag"
    ))
    b.append(r'''
<p>预印本的 <b>Theorem H.1</b>（我们只概述结论，不展开其数百页构造）处理<b>穿孔直线上权重 0 的极化整变化结构</b>。在这类变化结构中，每个嵌入 \(\sigma:K\hookrightarrow\mathbb C\) 把 Hodge 过滤送到复向量空间；预印本把过滤结构编码到格点坐标的有限段二进制位上，使“沿着底曲线移动时过滤结构变化多少”变成一个用张量泛函测量的距离。</p>
<p>结论的粗略形式是：固定两组嵌入集合与一份有限的可容许测试清单；在 H1 节假设（包含一个高度界，用来同时控制所有嵌入与所有测试）下，可以在每个尺度从两组集合中各选一个嵌入，并且选<b>同一对嵌入、同一相位、同一热参数与同一二进制网格</b>，使它们对清单中<b>每一个测试</b>都给出相同的归一化平方位移极限（沿一个固定的非主超滤子取极限）。因此，在第一个嵌入处通过数位计数算出的下界，可以搬到第二个嵌入处使用。这里“张量 Adelic 比较”扮演的角色是：把格点坐标中被选定的数位信息与局部价格的变化对照起来；没有 Theorem A.1 的总间隙控制，就无法保证一个嵌入处的位移在另一个嵌入处也一致。</p>
''')
    b.append(callout(
        "证据状态与边界",
        "7.2–7.4 的 Theorem A.1、Theorem 1.3 与 Smith 不等式属于 2026-12-11 / 2026-12-14 预印本，标为 B 级；7.5 的 Theorem H.1 是预印本摘要与引言中报告的结论，其完整假设（H1a–H1c、高度界、嵌入集合大小）与数百页证明本站没有逐行核对，标为 B/C 级，读者不应把它当作已写入标准教材的定理。标准 Hodge 过滤与 Griffiths 横截性本身是 A 级背景。",
        "warning"
    ))

    b.append('<h2 id="summary"><span class="h2-num">7.6</span><span>本章小结与下一章</span></h2>')
    b.append(checklist(
        "离开本章前，请能独立完成",
        [
            r"写出 Theorem A.1 的两个不等式与间隙形式 \(\sum_v n_v\mathbb E[g_v]\le\lambda h_F(T)\)，并解释每个符号。",
            r"验证标量 \(c\) 时 \(H(c)=0\)、\(P_v(c)=\lambda\ln|c|_v\)、每个间隙为 0，并还原乘积公式。",
            r"计算 \(\mathrm{diag}(1,p^m)\) 在 \(v\mid p\) 的 \(H,F_v,P_v,g_v\)，说明为何模 \(p\) 秩恒为 1 而间隙随 \(m\) 增大。",
            r"写出 Theorem 1.3 的缩放公式 \(P_\lambda(T;x)=\lambda P_1(T;x/\lambda)\) 与两条不等式，解释 \(h_\infty\)。",
            r"写出 Smith 因子不等式，并对 \(p\nmid d_1\cdots d_q\) 验证该项为 0、对 \(q=1\) 验证乘积公式等号。",
            "用一句话说明 Theorem H.1 解决什么问题，以及为什么它依赖 Adelic 比较。",
        ]
    ))
    b.append(r'''
<p>下一章离开主定理链，做一次“论文地图与概念边界”的总巡视：Arithmetic 预印本第 9–15 节怎样构造模谱平坦空间、CAT(0) 曲率与格点盒压缩、域迹与多项式证书；哪些术语是预印本定义的，哪些只是日常类比而不能当作数学概念；以及 Lean 形式化覆盖到哪里、不覆盖到哪里。</p>
''')

    examples = [
        {
            "title": r"标量 \(c=1+i\) 的 Adelic 等号",
            "level": "核心 · 乘积公式",
            "q": r"<p>取 \(K=\mathbb Q(i)\)，非零标量 \(c=1+i\)，任取 \(\lambda>0\)。</p><ol><li>写出 \(H(c)\)、\(P_v(c)\)、\(F_v(c)\)；</li><li>求每个位的间隙 \(g_v\)；</li><li>验证加权总间隙为 0，并检查它正是 \(K=\mathbb Q(i)\) 的乘积公式。</li></ol>",
            "hint": r"\(H(c)=0\)；\(\mathbb Q(i)\) 只有一个复位（权重 1），2 上方只有一个位 \(v\mid2\)（权重 1），其他有限位权重和 1 但 \(|c|_v=1\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>由 \(H\) 数乘不变，\(H(c)=H(1)=0\)。局部值 \(P_v(c)=\lambda\ln|c|_v\)，局部范数 \(F_v(c)=|c|_v\)。</li><li>每个位的间隙 \(g_v=0+\lambda\ln|c|_v-\lambda\ln|c|_v=0\)，对无穷位和所有有限位都成立。</li><li>总间隙 \(\sum_v n_v\mathbb E[g_v]=0\)。等价地，\(\sum_v n_v\ln|c|_v=0\)：无穷位权重 1，\(|1+i|_\infty=\sqrt2\)，贡献 \(\ln\sqrt2\)；\(v\mid2\) 权重 1，\(|1+i|_v=2^{-1/2}\)，贡献 \(-\frac12\ln2=-\ln\sqrt2\)；其余位 \(|c|_v=1\) 贡献 0。加权和为 0，正是第 4 章的乘积公式。右侧高度项 \(h_F(c)=\sum n_v\ln|c|_v=0\)，所以总间隙 \(0\le\lambda\cdot0\) 取等。</li></ol>",
        },
        {
            "title": r"\(\mathrm{diag}(1,2^m)\) 的间隙增长",
            "level": "核心 · 局部间隙",
            "q": r"<p>取 \(p=2\)，\(\lambda=1\)，对 \(m=1,2,3\) 计算矩阵 \(\operatorname{diag}(1,2^m)\) 在有限位 \(v\mid2\) 的间隙 \(g_v=\ln\frac{2}{1+2^{-m}}\)，并求 \(m\to\infty\) 的极限。</p>",
            "hint": r"\(m=1:\ln(2/(1+1/2))=\ln(4/3)\)；\(m=2:\ln(2/(1+1/4))=\ln(8/5)\)；\(m=3:\ln(2/(1+1/8))=\ln(16/9)\)。",
            "a": r"<p><b>参考答案：</b></p><ul><li>\(m=1\)：\(g_v=\ln\frac{2}{1+1/2}=\ln\frac43\approx0.2877\)。</li><li>\(m=2\)：\(g_v=\ln\frac{2}{1+1/4}=\ln\frac85\approx0.4700\)。</li><li>\(m=3\)：\(g_v=\ln\frac{2}{1+1/8}=\ln\frac{16}{9}\approx0.5754\)。</li><li>当 \(m\to\infty\)，\(2^{-m}\to0\)，\(g_v\to\ln2\approx0.6931\)。三条数值严格递增：\(0.2877<0.4700<0.5754<0.6931\)。虽然 \(1\) 与 \(2^m\) 始终互素、矩阵模 2 的秩始终是 1，局部间隙却记录了 \(m\) 的深度。</li></ul>",
        },
        {
            "title": "Smith 因子不等式的手算",
            "level": "核心 · 同时版本",
            "q": r"<p>取整数对角矩阵 \(T=\operatorname{diag}(1,2,6,12)\)，\(\lambda=1\)。它的对角元已经满足整除链 \(1\mid2\mid6\mid12\)，所以 Smith 因子就是 \(d_1=1,d_2=2,d_3=6,d_4=12\)。</p><ol><li>计算 \(q\) 与 \(\|T\|_F\)；</li><li>计算每个素数 \(p\) 的损失 \(\ln\frac{4}{\sum_{j=1}^4|d_j|_p}\)，只列非零项；</li><li>求总和并验证 Smith 因子不等式。</li></ol>",
            "hint": r"\(|2|_2=1/2\)，\(|6|_2=1/2\)，\(|12|_2=1/4\)；\(|6|_3=1/3\)，\(|12|_3=1/3\)；\(\|T\|_F^2=1+4+36+144=185\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>秩 \(q=4\)；\(\|T\|_F=\sqrt{1^2+2^2+6^2+12^2}=\sqrt{1+4+36+144}=\sqrt{185}\approx13.601\)，\(\ln\|T\|_F\approx2.610\)。</li><li><b>\(p=2\)：</b>\(|1|_2=1\)，\(|2|_2=1/2\)，\(|6|_2=1/2\)，\(|12|_2=1/4\)，分母 \(=1+\frac12+\frac12+\frac14=\frac94\)，损失 \(\ln\frac{4}{9/4}=\ln\frac{16}{9}\approx0.5754\)。<br><b>\(p=3\)：</b>\(|1|_3=1\)，\(|2|_3=1\)，\(|6|_3=1/3\)，\(|12|_3=1/3\)，分母 \(=1+1+\frac13+\frac13=\frac83\)，损失 \(\ln\frac{4}{8/3}=\ln\frac32\approx0.4055\)。<br><b>其他素数：</b>四个 \(d_j\) 都不被 \(p\) 整除，分母 \(=4\)，损失 \(\ln1=0\)。</li><li>总和 \(\ln\frac{16}{9}+\ln\frac32=\ln(\frac{16}{9}\cdot\frac32)=\ln\frac{24}{9}=\ln\frac83\approx0.9808\)。右边 \(\lambda\ln\|T\|_F\approx2.610\)。显然 \(0.9808\le2.610\)，不等式成立。</li></ol>",
        },
        {
            "title": r"共享标签 \(D_S(8)\) 在有限位与无穷位的局部值",
            "level": "进阶 · 局部规则",
            "q": r"<p>取单位正方形四个顶点 \(S\)，共享标签 \(D_S(8)\)，令 \(\lambda=2\)。</p><ol><li>写出 \(W(S)\)；</li><li>求任意有限位 \(v\) 的局部值 \(P_v(D_S(8))\)；</li><li>求无穷位的局部值 \(P_v(D_S(8))\)；</li><li>比较两者，说明差额 \(\frac{\lambda}{2}\ln8\) 来自哪里。</li></ol>",
            "hint": r"正方形边长 1，\(W(S)=2\)；有限位直和参数 \(W(S)\)，无穷位参数 \(W(S)+\lambda/2\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>单位正方形周长 4，半周长 \(W(S)=2\)。</li><li>有限位 \(v\nmid\infty\)：直和规则参数为 \(W(S)=2\)，\(P_v(D_S(8))=2\ln8=6\ln2\approx4.1589\)。</li><li>无穷位 \(v\mid\infty\)：直和规则参数为 \(W(S)+\lambda/2=2+1=3\)，\(P_v(D_S(8))=3\ln8=9\ln2\approx6.2383\)。</li><li>差额 \(= (9-6)\ln2=3\ln2=\frac{\lambda}{2}\ln8\)。它正是欧氏范数开根号贡献的 \(\lambda\ln\sqrt8=\lambda\cdot\frac12\ln8\)：共用标签在无穷位不是“单点一个数”，而是长度 \(q=8\) 的系数数组，其欧氏范数 \(\sqrt q\) 产生额外 \(\lambda/2\ln q\) 项。</li></ol>",
        },
        {
            "title": "椭圆曲线 Hodge 过滤与 Griffiths 横截性",
            "level": "进阶 · Hodge 背景",
            "q": r"<p>设 \(E\) 是一条椭圆曲线，\(V=H^1(E,\mathbb C)\) 是二维复向量空间，权重 \(w=1\)。它的 Hodge 过滤为 \(F^0=V\)，\(F^1=H^{1,0}(E)\)（一维），\(F^2=0\)。</p><ol><li>验证这满足递减链 \(F^0\supset F^1\supset F^2=0\)；</li><li>Griffiths 横截性对 \(p=1\) 和 \(p=2\) 分别说了什么？</li><li>若 \(\omega\in F^1\) 是全纯微分形式，\(\nabla\omega\) 的“非 \(F^1\)”部分落在哪个商空间里？</li></ol>",
            "hint": r"Griffiths 横截性：\(\nabla(F^p)\subset F^{p-1}\otimes\Omega^1\)。\(F^2=0\) 时没有约束；\(p=1\) 时右边是 \(F^0\otimes\Omega^1=V\otimes\Omega^1\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(\dim V=2\)，\(\dim F^1=1\)，所以 \(V=F^0\supset F^1\supset F^2=0\) 是合法递减链。</li><li>\(p=1\)：\(\nabla(F^1)\subset F^0\otimes\Omega^1=V\otimes\Omega^1\)，这是自动成立的（\(F^0\) 是整个空间），所以它允许 \(\nabla\omega\) 含有不在 \(F^1\) 中的分量；\(p=2\)：\(\nabla(F^2)=\nabla(0)=0\subset F^1\otimes\Omega^1\)，空条件。</li><li>把 \(\nabla\omega\) 模掉 \(F^1\)：落在商空间 \(F^0/F^1=V/H^{1,0}\cong H^{0,1}\) 中（张量 \(\Omega^1\)）。这个映射由横截性诱导为 Higgs 场 \(F^1\to(F^0/F^1)\otimes\Omega^1\)；对椭圆曲线它是同构，所以全纯微分形式求导后确实会产生反全纯方向的分量。</li></ol>",
        },
    ]

    gate_qs = [
        {
            "q": r"Theorem 1.1 的双误差分解中，\(Z\in2^{-b}\mathbb Z\) 逐元素是什么意思？",
            "options": [r"每个系数是 \(2^b\) 的整数倍", r"每个系数是 \(2^{-b}\) 的整数倍，即小数点后至多 \(b\) 位二进制", r"每个系数是 \(b\) 的整数倍", "每个系数都是整数"],
            "answer": 1,
            "why": r"\(2^{-b}\mathbb Z=\{2^{-b}n:n\in\mathbb Z\}\)，表示 \(b\) 位分母的二进制有限小数。",
            "review": "回看第 6 章 6.1 公式卡。",
        },
        {
            "q": r"Corollary 1.2 中，条件 \(b_n/q_n\to0\) 与 \(\|L_n\|_F/\|Y\|_F^n\to0\) 分别保证什么？",
            "options": [r"\(\alpha_n\to0\) 与 \(\beta_n\to0\)", r"\(\beta_n\to0\) 与 \(\alpha_n\to0\)", r"两者都保证 \(\alpha_n\to0\)", r"两者都保证 \(\beta_n\to0\)"],
            "answer": 1,
            "why": r"\(\beta_n=b_n/(b_n+q_n)\) 由 \(b_n/q_n\to0\) 趋于 0；\(\alpha_n=\log_2(1+3\|L_n\|_F/\|Y\|_F^n)\) 由范数比趋于 0 而趋于 0。",
            "review": "回看第 6 章 6.3 的推导。",
        },
        {
            "q": r"Theorem 2.1 中取 \(r=4,b=2,q=2,\epsilon=0\)，秩下界是多少？",
            "options": ["1", "2", "3", "4"],
            "answer": 1,
            "why": r"下界 \(=4\cdot\frac{2}{2+2}=2\)，所以整数秩 \(R\ge2\)。",
            "review": "回看第 6 章 6.4 与表 6.1。",
        },
        {
            "q": r"预印本中的张量 \(U=\sum_{j=2}^d(e_1\otimes e_j\otimes e_j+\text{轮换})\) 与 \(Y=D_S(d)\) 的关系是什么？",
            "options": ["两者价格相等", r"两者所有非平凡切秩都等于 \(d\)，但价格差随 \(d\) 发散", "两者切秩不同，所以价格不同", r"\(U\) 的切秩恒为 1"],
            "answer": 1,
            "why": r"两者在每个非平凡切割下切秩都是 \(d\)，但 \(\mathcal P(U)\le\log_2(d-1)+\frac32\log_2 3\) 而 \(w(Y)=\frac32\log_2 d\)，差值随 \(d\) 趋于无穷。",
            "review": "回看第 6 章 6.6。",
        },
    ]

    ch = {
        "id": "07-adelic-comparison",
        "num": 7,
        "nav_num": "07",
        "nav_title": "前沿 II：Adelic 比较与高度",
        "short": "Adelic 比较与高度",
        "title": "从乘积公式到 Adelic 比较：A.1、同时版本与 Hodge 远景",
        "kicker": "第 7 章 · 前沿精读 II",
        "subtitle": "数域各处的局部泛函 P_v 与全局几何泛函 H；间隙 g_v 与高度 h_F；diag(1,p^m) 的掉秩深度；Theorem 1.3 同时版本与 Smith 因子不等式；Hodge 过滤应用概览。",
        "stage": "研究生 / 前沿精读",
        "duration": "140 分钟",
        "prereq": ["第 4 章的位、权重、乘积公式与高度", "第 5 章的共享标签与半周长", "第 6 章的整张量与秩概念"],
        "desc": "Theorem A.1 的两条不等式与间隙形式、标量等号、diag(1,p^m) 计算、Theorem 1.3 同时版本与 Smith 因子不等式、Hodge 过滤与 Griffiths 横截性概览；附 5 道例题。",
        "goals": [
            r"叙述 Theorem A.1 并写出间隙形式 \(\sum_v n_v\mathbb E[g_v]\le\lambda h_F(T)\)",
            r"验证标量 \(c\) 时所有间隙为 0，还原乘积公式",
            r"计算 \(\mathrm{diag}(1,p^m)\) 的有限位间隙并解释其与高度的平衡",
            "叙述 Theorem 1.3 的缩放公式、同时有效性以及 Smith 因子不等式",
            "说明 Hodge 过滤与 Griffiths 横截性的标准定义及 Theorem H.1 的粗略结论与证据边界",
        ],
        "body": "".join(b),
        "examples": examples,
        "gate": {
            "id": "gate-07",
            "title": "进入第 7 章前：第 6 章小检查",
            "intro": "4 题检查双误差参数、Corollary 1.2 条件、Theorem 2.1 计算与 U 反例；全部答对解锁下一页。",
            "questions": gate_qs,
            "pass_text": "先修检查通过：双误差、秩界与切秩反例都已就绪，可以进入第 7 章。",
            "review_html": "<p>回看位置：<a href='06-two-errors.html#two-errors'>6.1 双误差</a>、<a href='06-two-errors.html#rank-bound'>6.4 秩界</a>、<a href='06-two-errors.html#cut-ranks-miss'>6.6 切秩反例</a>。</p>",
        },
    }
    return ch