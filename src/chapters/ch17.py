# -*- coding: utf-8 -*-
from components import formula, callout, table, checklist, pill_row


def build():
    b = []
    b.append(r'''
<p class="lead">如果正文中从“直观例子”跳到“谱平坦空间、格点盒压缩与域迹多项式证书”的跨度让你觉得过陡，本附录专门补齐这三段<strong>关键的正式数学桥接</strong>：不回避形式符号，但每一个首次出现的记号都给出完整定义，并把关键不等式的推导步骤展开到可逐行检验的粒度。</p>
''')
    b.append(callout(
        "本附录的阅读定位与证据分级",
        r"<b>A6.1</b> 中的序半环、导线三角不等式与平面 Cauchy 投影公式属于 <b>A 级（标准数学）</b>；<b>A6.2–A6.3</b> 对 <code>[P2]</code> 模谱平坦空间、二维格点盒缩放与 §16 域迹/多项式证书的机制拆解属于 <b>B 级（2026-12-11 预印本定理框架的正式导读）</b>。本附录假定你愿意直接面对形式记号，目标不是用通俗比喻替代证明，而是把进入原论文所需的符号门槛一次消除。",
        "definition"
    ))

    # ==================== A6.1 ====================
    b.append('<h2 id="bridge-spectrum"><span class="h2-num">A6.1</span><span>陡坡一（第 5 → 8 章）：从 Strassen 序半环到导线伪度量与 Cauchy 均宽</span></h2>')
    b.append(r'''
<p>在正文中，“共享标签的价格等于凸包半周长”往往直接作为定理给出。要真正看懂 <code>[P1]</code>（2026-11-24）为什么能把纯代数张量放进欧氏几何，必须先写清五个最基础的形式定义（以下固定底域 \(\mathbb{F}\) 与有限站点集合 \(J\)）：</p>
<ul>
  <li><b>张量限制预序（\(\le\)）：</b>设 \(X \in \bigotimes_{a\in J} U_a\) 与 \(Y \in \bigotimes_{a\in J} V_a\) 是同一站点集 \(J\) 上的两个张量（其中每个 \(U_a, V_a\) 是 \(\mathbb{F}\) 上的有限维向量空间）。称 \(X\) 是 \(Y\) 的限制，记作 \(X \le Y\)，当且仅当对每个站点 \(a\in J\) 存在线性映射 \(A_a : V_a \to U_a\)，使得 \((\bigotimes_{a\in J} A_a)(Y) = X\)。若 \(X \le Y\) 且 \(Y \le X\)，记 \(X \sim Y\)；所有等价类构成集合 \(\mathcal{T}_J\)。</li>
  <li><b>有序交换半环 \((\mathcal{T}_J, \oplus, \otimes, \le)\)：</b>在 \(\mathcal{T}_J\) 上，直和 \(\oplus\)（按块拼合）充当加法，张量积 \(\otimes\)（逐站点做空间张量积）充当乘法；单位对角张量 \(\Delta_J(r) := \sum_{j=1}^r \bigotimes_{a\in J} e_j^{(a)}\)（其中 \(e_j^{(a)}\) 为站点 \(a\) 的标准基向量）充当自然数 \(r\) 的角色，满足 \(\Delta_J(r_1)\oplus\Delta_J(r_2)\sim \Delta_J(r_1+r_2)\) 与 \(\Delta_J(r_1)\otimes\Delta_J(r_2)\sim \Delta_J(r_1 r_2)\)。</li>
  <li><b>谱点（spectral point）\(F\)：</b>指一个保序半环同态 \(F : \mathcal{T}_J \to \mathbb{R}_{\ge 0}\)，满足四条公理：① \(F(\Delta_J(1))=1\)；② \(X\le Y \Rightarrow F(X)\le F(Y)\)；③ \(F(X\oplus Y)=F(X)+F(Y)\)；④ \(F(X\otimes Y)=F(X)F(Y)\)。所有谱点的集合记为 Strassen 渐近谱 \(\Delta(\mathcal{T}_J)\)。</li>
  <li><b>对数价格 \(H_F\) 与二值导线 \(E_{ab}(q)\)：</b>对非零张量定义 \(H_F(T) := \log_2 F(T)\)（约定 \(H_F(0)=-\infty\)）。对两个不同站点 \(a,b\in J\) 与正整数 \(q\)，把仅在 \(\{a,b\}\) 上共享 \(q\) 个标签、其余站点全取 1 维平凡因子的张量记为导线 \(E_{ab}(q) := \Delta_{\{a,b\}}(q) = \sum_{j=1}^q e_j^{(a)}\otimes e_j^{(b)}\)（其余站点补 \(e_1\)）。</li>
</ul>
<p>有了这四条定义，下面是一条<strong>完全不依赖任何预印本假设的 A 级定理</strong>：为什么每个谱点 \(F\) 都在站点集 \(J\) 上自动诱导出一个伪度量 \(d_F(a,b) := H_F(E_{ab}(2))\)？</p>
''')
    b.append(formula(
        r"E_{ac}(2) \;\le\; E_{ab}(2)\otimes E_{bc}(2) \;\;\Longrightarrow\;\; d_F(a,c) \;\le\; d_F(a,b) + d_F(b,c)",
        [
            (r"E_{ab}(2),\,E_{bc}(2),\,E_{ac}(2)", r"分别连接站点对 \((a,b)\)、\((b,c)\)、\((a,c)\) 的 1 比特二值导线，即 \(\sum_{i=0}^1 e_i^{(a)}\otimes e_i^{(b)}\) 等。"),
            (r"\le", r"张量限制预序：左侧可由右侧在各站点分别施加本地线性映射得到。"),
            (r"d_F(a,b)", r"由谱点 \(F\) 诱导的站点间伪距离，定义为 \(d_F(a,b):=\log_2 F(E_{ab}(2))\)。"),
        ],
        label="导线伪度量的三角不等式（A 级完整证明）", tag="A 级 · 严格推导"
    ))
    b.append(r'''
<p><strong>逐行证明（无跳步）：</strong></p>
<ol>
  <li>把两条导线做张量积，在三个站点 \(a,b,c\) 上的坐标展开为：
  \[E_{ab}(2)\otimes E_{bc}(2) = \sum_{i=0}^{1}\sum_{j=0}^{1} e_i^{(a)} \otimes \big(e_i \otimes e_j\big)^{(b)} \otimes e_j^{(c)}\]
  其中站点 \(b\) 持有 4 维空间 \(\mathbb{F}^2\otimes \mathbb{F}^2\)。</li>
  <li>构造三个本地线性映射：在站点 \(a\) 与 \(c\) 上取恒等映射 \(\mathrm{id}\)；在站点 \(b\) 上定义线性泛函 \(\ell_b : \mathbb{F}^2\otimes \mathbb{F}^2 \to \mathbb{F}\)，在基向量上规定 \(\ell_b(e_i\otimes e_j) := \delta_{ij}\)（Kronecker 记号：当 \(i=j\) 时为 \(1\)，当 \(i\neq j\) 时为 \(0\)）。</li>
  <li>将 \(\mathrm{id}_a \otimes \ell_b \otimes \mathrm{id}_c\) 作用在 \(E_{ab}(2)\otimes E_{bc}(2)\) 上：所有 \(i\neq j\) 的交叉项被 \(\ell_b\) 映成 \(0\)，仅剩 \(i=j\) 项，精确得到 \(\sum_{i=0}^1 e_i^{(a)}\otimes 1^{(b)} \otimes e_i^{(c)} = E_{ac}(2)\)。由此证得 \(E_{ac}(2)\le E_{ab}(2)\otimes E_{bc}(2)\)。</li>
  <li>对两边作用谱点 \(F\)：由单调性得 \(F(E_{ac}(2))\le F(E_{ab}(2)\otimes E_{bc}(2))\)，由张量积可乘性得右边等于 \(F(E_{ab}(2))\cdot F(E_{bc}(2))\)。两边取 \(\log_2\) 即得 \(d_F(a,c)\le d_F(a,b)+d_F(b,c)\)。再由导线对称性 \(d_F(a,b)=d_F(b,a)\) 与单站点平凡性 \(d_F(a,a)=0\)，\(d_F\) 必为 \(J\) 上的伪度量。</li>
</ol>
<p>接下来跨过第二个关键门槛：<strong>为什么欧氏平面上有限点集 \(S\subset\mathbb{R}^2\) 的归一化均宽 \(W(S)\) 恰好等于凸包半周长 \(\Delta(S)\)？</strong></p>
<p>记 \(K := \operatorname{conv}(S) \subset \mathbb{R}^2\) 为 \(S\) 的凸包。对每个方向角 \(\theta \in [0,2\pi)\)，记单位方向向量 \(u_\theta := (\cos\theta,\sin\theta)\)，定义两个凸几何标准函数：</p>
<ul>
  <li><b>支撑函数（support function）：</b>\(h_K(\theta) := \max_{x\in K} \langle x, u_\theta\rangle\)，即 \(K\) 沿方向 \(u_\theta\) 的最远投影坐标；</li>
  <li><b>方向宽度（directional width）：</b>\(w_K(\theta) := h_K(\theta) + h_K(\theta+\pi) = \max_{x,y\in K} \langle x-y, u_\theta\rangle\)，即 \(K\) 投影到方向 \(u_\theta\) 所在直线上的线段长度。</li>
</ul>
''')
    b.append(formula(
        r"W(S) \;:=\; \frac{1}{2}\int_{0}^{\pi} w_K(\theta)\,d\theta \;=\; \frac{1}{2}\operatorname{Perim}(K) \;=\; \Delta(S)",
        [
            (r"K", r"平面点集 \(S\) 的凸包 \(\operatorname{conv}(S)\)，是一个紧凸多边形（两点时退化为线段）。"),
            (r"w_K(\theta)", r"凸包 \(K\) 在方向角 \(\theta\) 上的投影宽度 \(\max_{x,y\in K}\langle x-y, u_\theta\rangle\)。"),
            (r"\operatorname{Perim}(K)", r"凸多边形 \(K\) 的周长（所有边长之和；两点退化线段按往返两遍计，周长为 \(2\ell\)）。"),
            (r"\Delta(S)", r"凸包半周长 \(\frac{1}{2}\operatorname{Perim}(K)\)；两点距离为 \(\ell\) 时 \(\Delta(S)=\ell\)，恰好与导线距离归一化一致。"),
        ],
        label="平面 Cauchy 投影公式：归一化均宽等于凸包半周长（A 级标准定理）", tag="A 级 · 凸几何推导"
    ))
    b.append(r'''
<p><strong>推导过程（Cauchy 表面积公式的二维情形）：</strong>设凸多边形 \(K\) 有边 \(e_1,\dots,e_r\)，边长分别为 \(\ell_1,\dots,\ell_r\)，第 \(k\) 条边的方向角为 \(\phi_k\)。对任意投影方向 \(\theta\)，把所有边都投影到 \(u_\theta\) 所在直线上：由于凸多边形的闭合边界被投影直线上的最左与最右极值点恰好分成“上半边界”和“下半边界”两段，每一段投影长度之和都等于宽度 \(w_K(\theta)\)，因此</p>
<p>\[2\,w_K(\theta) = \sum_{k=1}^{r} \ell_k\,|\cos(\theta - \phi_k)|\]</p>
<p>两边对 \(\theta \in [0,\pi]\) 积分。对任意固定 \(\phi_k\)，周期性给出 \(\int_0^\pi |\cos(\theta-\phi_k)|\,d\theta = \int_0^\pi |\cos t|\,dt = 2\)。于是：</p>
<p>\[2\int_{0}^{\pi} w_K(\theta)\,d\theta = \sum_{k=1}^{r} 2\ell_k = 2\operatorname{Perim}(K) \;\;\Longrightarrow\;\; W(S) = \frac{1}{2}\int_{0}^{\pi} w_K(\theta)\,d\theta = \frac{1}{2}\operatorname{Perim}(K) = \Delta(S)\]</p>
<p>把上面两件事拼在一起，你就看清了 <code>[P1]</code>（2026-11-24）的真正工作量：任何谱点 \(F\) 都自动给出伪度量 \(d_F\)（A 级），但反过来问“给定欧氏平面上的点集 \(S\)，是否总存在谱点 \(F_S\) 使得 \(d_{F_S}(a,b) = \|a-b\|_2\)（直到尺度因子 \(W(S)\)）”，这才是需要用任意维谱平坦空间与 \(\mathrm{CAT}(0)\) 曲率去证明的 <b>B 级核心定理</b>。</p>
''')

    # ==================== A6.2 ====================
    b.append('<h2 id="bridge-box"><span class="h2-num">A6.2</span><span>陡坡二（第 6 → 8 章）：为什么双误差必须引入“模谱平坦空间”与二维格点盒？</span></h2>')
    b.append(r'''
<p>读到第 6 章 Theorem 1.1（\(Y^{\otimes n} = Z + G + L\)）时，最常见的疑问是：<strong>既然普通谱点已经能给精确共享标签定下界，为什么加上小范数误差 \(L\) 与整除误差 \(G\in 2^q\mathbb{Z}\) 后，必须专门去构造“模谱平坦空间”并把副本铺成 \(N\times N\) 格点盒？</strong></p>
<p>原因在于普通谱点对“近似”高度脆弱：张量秩在 Zariski 拓扑下是下半连续的（边界秩可以严格小于秩），但在普通欧氏拓扑下，一个微小扰动 \(L\) 或一个被 \(2^q\) 整除的整数扰动 \(G\) 就能把低秩矩阵退化为满秩矩阵。<code>[P2]</code>（2026-12-11）解决这一脆弱性的正式结构分三步：</p>
<ol>
  <li><b>把“带误差的逼近”吸收进预序（模比较预序，<code>[P2]</code> §5）：</b>不再只对精确线性变换 \(X=(A_1\otimes\cdots\otimes A_s)Y\) 要求单调，而是对“分母受 \(2^b\) 控制的线性映射 + 模 \(2^q\) 整除误差 + 受控范数误差”定义更粗的模比较关系，并要求谱泛函对该关系仍满足单调性。满足这一更强单调性的欧氏平坦空间，即<b>模谱平坦空间</b>（存在性由 Theorem 5.8 及 §9–§15 的立方体排斥反证给出）。</li>
  <li><b>从单份到 \(N\times N\) 二维格点盒（<code>[P2]</code> §6–§8）：</b>假设单份存在误差分解 \(Y = Z + G + L\)。若直接对单份应用谱界，误差项引入的维度补偿（来自张量维数 \(D_Y\) 与分支数）会淹没价格间隙。于是把 \(n\) 份打包拆成铺在平面 \(N\times N\) 网格上的局部块：
  <ul>
    <li><b>内部体积（\(\propto N^2\) 块）：</b>共有 \(N^2\) 个内部单元，它们承载的总几何共享价格按面积增长，为 \(\Theta(N^2)\cdot w(Y)\)。</li>
    <li><b>边界周长（\(\propto 4N\) 条边）：</b>在模谱平坦空间中逐层合并内部块时，每次合并产生的本地误差与直和分支（每次三选一分支贡献 \(\log_2 3\)，块维数上界贡献 \(\log_2 D_Y\)）只需沿格点盒的外部边界回收。边界总长度仅按 \(O(N)\) 增长。</li>
  </ul>
  </li>
  <li><b>边界-面积比使均摊余项渐近趋零：</b>把整个格点盒的价格下界除以内部总块数 \(N^2\)，得到每份副本的平均误差惩罚为 \(O(N / N^2) = O(1/N)\)。只要选取网格边长 \(N\) 随打包份数 \(n\) 缓慢发散（同时保证细格分母 \(2^b\) 与整除精度 \(2^q\) 满足 Theorem 1.1 的比例条件），边界泄漏项便严格退化为 \(o(n)\)，无法填平内部 \(w(Y) - P(Z)\) 的正间隙。</li>
</ol>
''')
    b.append(table(
        ["Theorem 1.1 中的抽象项", "在二维格点盒证明中的真实几何/代数来源"],
        [
            [r"\(w(Y)\)", r"格点盒内部每个共享标签单元的基准几何价格 \(\sum_\nu \Delta(I_\nu)\log_2 d_\nu\)。"],
            [r"\(\log_2 D_Y\)", r"合并相邻格点块时，把误差项重新编码进有限维局部空间所需的维数对数上界（\(D_Y\) 为目标张量单站点维数上界）。"],
            [r"\(\log_2 3\)", r"将分解 \(Y=Z+G+L\) 的三项之和转化为直和比较时，由谱泛函对数型 soft-max 规则带来的三路分支常数。"],
            [r"\(b\) 与 \(q\) 的权衡项", r"细格分母 \(2^{-b}\) 抬高了清分母后的整数规模（对应 0A.5 矩阵原型里的 \(2^{2b}\)），而 \(2^q\mathbb{Z}\) 提供了整除下界（对应 \(2^{b+q}\)）。"],
        ],
        caption="表 A6.1　Theorem 1.1 中各项常数的证明来源对照（B 级机制拆解）"
    ))

    # ==================== A6.3 ====================
    b.append(r'<h2 id="bridge-trace"><span class="h2-num">A6.3</span><span>陡坡三（第 7 → 8 章）：域迹乘子 \(\xi\) 的 Minkowski 构造与多项式证书</span></h2>')
    b.append(r'''
<p>第 8 章 8.6 节给出了域迹分解 \(G = \operatorname{Tr}_{K/\mathbb{Q}}(\xi T) = Y + A + R \Rightarrow Y = (-A) + G - R\)。对希望真正读懂 <code>[P2]</code> §16（Theorems 16.4 &amp; 16.7）的读者，还有两个必须补齐的形式步骤：<strong>第一，满足三项严苛要求的乘子 \(\xi\in K\) 为什么一定存在？第二，Theorem 16.4 里那个看起来很突兀的阈值 \(\rho Q \ge H/g^4\) 是从哪几个量拼出来的？</strong></p>
<p>先完整交代所有首次出现的新记号：设 \(K/\mathbb{Q}\) 为次数 \(d_K := [K:\mathbb{Q}] = r_1 + 2r_2\) 的代数数域（\(r_1\) 个实嵌入、\(r_2\) 对共轭复嵌入），\(\mathcal{O}_K\) 为其整数环，\(\Delta_K\) 为域判别式；记全部复嵌入为 \(\sigma : K \hookrightarrow \mathbb{C}\)，\(\iota\) 为我们选定的一个嵌入。</p>
<p><strong>步骤 1：用 Minkowski 凸体定理构造乘子 \(\xi \in \mathcal{O}_K\)（A 级标准工具）。</strong><br>
把整数环理想 \(2^q\mathcal{O}_K\)（元素均被 \(2^q\) 整除的代数整数）通过全部阿基米德嵌入映进欧氏空间 \(\mathbb{R}^{r_1}\times\mathbb{C}^{r_2}\cong \mathbb{R}^{d_K}\)，它形成一个满秩格 \(\Lambda_q\)，其基本区域体积（余体积）精确等于：</p>
<p>\[\operatorname{covol}(\Lambda_q) = 2^{-r_2}\cdot |\Delta_K|^{1/2} \cdot N_{K/\mathbb{Q}}(2^q\mathcal{O}_K) = 2^{-r_2}\cdot |\Delta_K|^{1/2} \cdot 2^{q\,d_K}\]</p>
<p>其中 \(N_{K/\mathbb{Q}}(\mathfrak{a}) = [\mathcal{O}_K:\mathfrak{a}]\) 为理想范数。现在在 \(\mathbb{R}^{r_1}\times\mathbb{C}^{r_2}\) 中画一个原点对称的凸盒 \(B\)：在选定嵌入 \(\iota\) 处允许较大半径 \(R_\iota\)，在其余非选定嵌入 \(\sigma\neq\iota\) 处施加极小半径 \(\varepsilon_\sigma\)。根据 <b>Minkowski 凸体定理</b>，只要凸盒体积满足 \(\operatorname{Vol}(B) > 2^{d_K}\operatorname{covol}(\Lambda_q)\)，盒内必存在<b>非零</b>格点 \(\xi \in 2^q\mathcal{O}_K \setminus \{0\}\)。由此同时达成三个目标：</p>
<ul>
  <li><b>整除性（造出 \(G\)）：</b>因 \(\xi\in 2^q\mathcal{O}_K\)，若 \(T\) 为整系数（或清分母后的）代数张量，逐项迹 \(G := \operatorname{Tr}_{K/\mathbb{Q}}(\xi T) = \sum_\sigma \sigma(\xi)\sigma(T)\) 落在普通整数张量中，且每个元素都被 \(2^q\) 整除；</li>
  <li><b>主项保真（留住 \(Y\)）：</b>选定嵌入 \(\iota\) 处 \(|\iota(\xi)|\) 不退化，保留目标逼近张量 \(Y\) 的贡献；</li>
  <li><b>共轭压制（把剩余嵌入压进小误差 \(R\)）：</b>其余未被证书覆盖的嵌入因 \(|\sigma(\xi)|\le \varepsilon_\sigma\) 极小，其总和直接并入欧氏小误差 \(L\)。</li>
</ul>
<p><strong>步骤 2：多项式证书与 Theorem 16.4 的门槛 \(\rho Q \ge H/g^4\)。</strong><br>
在 <code>[P2]</code> §16 中，所谓“在选定嵌入集合 \(S_0\) 处有低谱界逼近”，被正式定义为<b>多项式证书（polynomial certificate, Definition 16.1）</b>：存在一个低次多项式参数族，使得在每个参数取值下其平面谱界 \(P\) 都不超过 \(w(Y) - g\)（其中 \(g > 0\) 称为<b>价格间隙</b>），同时 \(T\) 在每个选定位 \(v\in S_0\) 处与该族中某成员的 Frobenius 距离不超过 \(2^{-Q}\)（\(Q > 0\) 为<b>逼近精度</b>）。</p>
''')
    b.append(formula(
        r"\rho\, Q \;\ge\; \frac{H}{g^4} \quad\Longrightarrow\quad \text{与双误差稳定性定理（Theorem 1.1 / 8.1）矛盾}",
        [
            (r"\rho", r"选定位集合 \(S_0\) 的局部次数之和除以总次数 \([K:\mathbb{Q}]\)，衡量被低谱界证书覆盖的嵌入权重占比（\(0<\rho\le 1\)）。"),
            (r"Q", r"在选定位处张量 \(T\) 逼近多项式证书族的二进制精度（Frobenius 范数误差 \(\le 2^{-Q}\)）。"),
            (r"H", r"代数张量 \(T\) 在全部共轭嵌入上的对数高度/规模上界（清分母与控制其余嵌入所需的规模上界）。"),
            (r"g", r"目标价格 \(w(Y)\) 与证书谱界 \(P\) 之间的正间隙 \(g = w(Y) - P > 0\)；间隙越小，格点盒所需边长 \(N\) 越大，导致对 \(g^{-4}\) 的多项式依赖。"),
        ],
        label="Theorem 16.4 的否定性门槛（B 级预印本机制，具体常数与增长条件见 [P2] §16）", tag="B 级 · 域迹接口"
    ))
    b.append(r'''
<p>该阈值的量纲关系清晰：\(\rho Q\) 为选定位上的有效逼近阶（覆盖密度与局部精度的乘积），\(H\) 为张量的对数代数高度上界，\(1/g^4\) 为将价格间隙 \(g\) 嵌入二维格点盒反证所需的缩放因子。当有效逼近阶 \(\rho Q\) 超过 \(H/g^4\)（在预印本的规模与增长条件下），通过域迹压回 \(Y = Z + G + L\) 后必然违反 Theorem 1.1 / 8.1，从而宣告这种极端同时逼近不可能存在。</p>
''')

    b.append(pill_row([("teal", "A 序半环、伪度量、Cauchy 公式、Minkowski 定理"), ("accent", "B 模平坦空间、格点盒缩放、Theorem 16.4 接口")]))
    b.append(checklist(
        "读完本附录，你应该能够",
        [
            r"独立写出利用站点 \(b\) 缩并泛函 \(\ell_b(e_i\otimes e_j)=\delta_{ij}\) 证明导线三角不等式 \(d_F(a,c)\le d_F(a,b)+d_F(b,c)\) 的全部四步",
            r"写出凸包支撑函数 \(h_K(\theta)\)、方向宽度 \(w_K(\theta)\) 的定义，并推导 \(\frac{1}{2}\int_0^\pi w_K(\theta)\,d\theta = \Delta(S)\)",
            r"解释二维格点盒中内部体积 \(\Theta(N^2)\) 与边界周长 \(O(N)\) 的比值如何把误差项压成 \(o(n)\)",
            r"说明 Minkowski 凸体定理如何保证域迹乘子 \(\xi\in 2^q\mathcal{O}_K\) 存在，以及 \(\rho Q \ge H/g^4\) 中四个符号各自的意义",
        ]
    ))

    examples = [
        {
            "title": "验证任意 q 值导线的三角不等式与对数齐次性",
            "level": "A 级 · 序半环与谱点",
            "q": r"<p>设 \(F \in \Delta(\mathcal{T}_J)\) 为任意谱点，\(E_{ab}(q) = \sum_{j=1}^q e_j^{(a)}\otimes e_j^{(b)}\)。</p><ol><li>仿照 A6.1 的四步证明，证 \(E_{ac}(q) \le E_{ab}(q)\otimes E_{bc}(q)\)；</li><li>证明对任意正整数 \(k\)，\(H_F(E_{ab}(2^k)) = k\cdot d_F(a,b)\)；</li><li>由此说明为什么定义 \(d_F(a,b):=H_F(E_{ab}(2))\) 后，任意 \(q=2^k\) 的导线价格自动等于 \(d_F(a,b)\log_2 q\)。</li></ol>",
            "hint": r"第 1 问将 \(\ell_b\) 定义在 \(\mathbb{F}^q\otimes\mathbb{F}^q\) 上；第 2 问利用 \(E_{ab}(2^k) \sim E_{ab}(2)^{\otimes k}\) 及谱点对张量积的可乘性。",
            "a": r"<p><b>参考答案：</b></p><ol><li>在站点 \(b\) 上定义线性泛函 \(\ell_b : \mathbb{F}^q\otimes\mathbb{F}^q \to \mathbb{F}\) 为 \(\ell_b(e_i\otimes e_j)=\delta_{ij}\)，在 \(a,c\) 取恒等映射。则 \((\mathrm{id}_a\otimes\ell_b\otimes\mathrm{id}_c)(E_{ab}(q)\otimes E_{bc}(q)) = \sum_{i,j=1}^q \delta_{ij}\,e_i^{(a)}\otimes e_j^{(c)} = \sum_{i=1}^q e_i^{(a)}\otimes e_i^{(c)} = E_{ac}(q)\)，故 \(E_{ac}(q)\le E_{ab}(q)\otimes E_{bc}(q)\)。</li><li>将 \(k\) 份 \(E_{ab}(2)\) 做张量积，每个站点获得 \(2^k\) 维空间，标准基由二进制串 \((i_1,\dots,i_k)\in\{0,1\}^k\) 编号，且展开式恰为 \(\sum_{(i_1,\dots,i_k)} e_{(i_1,\dots,i_k)}^{(a)}\otimes e_{(i_1,\dots,i_k)}^{(b)} \sim E_{ab}(2^k)\)。由谱点可乘性得 \(F(E_{ab}(2^k)) = F(E_{ab}(2))^k\)，两边取 \(\log_2\) 即得 \(H_F(E_{ab}(2^k)) = k\log_2 F(E_{ab}(2)) = k\cdot d_F(a,b)\)。</li><li>因为 \(k=\log_2(2^k)=\log_2 q\)，所以 \(H_F(E_{ab}(q)) = d_F(a,b)\log_2 q\)。对一般正整数 \(q\)，利用 \(2^{\lfloor\log_2 q^m\rfloor} \le q^m \le 2^{\lceil\log_2 q^m\rceil}\) 与单调性令 \(m\to\infty\) 即可推广到全部 \(q\ge 1\)。</li></ol>",
        },
        {
            "title": "用 Cauchy 支撑函数直接积分算矩形的归一化均宽",
            "level": "A 级 · 凸几何计算",
            "q": r"<p>设 \(K = [0, a]\times [0, b] \subset \mathbb{R}^2\) 为边长 \(a,b>0\) 的矩形。</p><ol><li>对 \(\theta\in[0,\pi/2]\)，直接写出方向宽度 \(w_K(\theta) = \max_{x,y\in K}\langle x-y, (\cos\theta,\sin\theta)\rangle\) 的显式表达式；</li><li>利用对称性计算积分 \(W(K) = \frac{1}{2}\int_0^\pi w_K(\theta)\,d\theta\)，验证结果严格等于矩形半周长 \(a+b\)。</li></ol>",
            "hint": r"在矩形中，\(x-y = (\Delta x,\Delta y)\) 满足 \(|\Delta x|\le a,\ |\Delta y|\le b\)，所以当 \(\cos\theta,\sin\theta\ge 0\) 时最大值为 \(a\cos\theta+b\sin\theta\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>对任意 \(x=(x_1,x_2),\,y=(y_1,y_2)\in[0,a]\times[0,b]\)，有 \(|x_1-y_1|\le a\) 且 \(|x_2-y_2|\le b\)，等号可在对角顶点处取到。因此对任意 \(\theta\in[0,\pi]\)，\(w_K(\theta) = a|\cos\theta| + b|\sin\theta|\)；特别地，在 \([0,\pi/2]\) 上 \(w_K(\theta) = a\cos\theta + b\sin\theta\)。</li><li>直接积分：\(\int_0^\pi |\cos\theta|\,d\theta = 2\)，\(\int_0^\pi |\sin\theta|\,d\theta = 2\)。因此 \(W(K) = \frac{1}{2}(2a + 2b) = a + b\)，恰好等于矩形周长 \(2(a+b)\) 的一半（半周长 \(\Delta(K)\)）。</li></ol>",
        },
        {
            "title": "在二次域 Q(√2) 中用 Minkowski 定理估算域迹乘子存在条件",
            "level": "A 级 · 格点与域迹",
            "q": r"<p>取实二次域 \(K = \mathbb{Q}(\sqrt{2})\)，其整数环 \(\mathcal{O}_K = \mathbb{Z}[\sqrt{2}]\)，两个实嵌入为 \(\sigma_1(u+v\sqrt{2}) = u+v\sqrt{2}\) 与 \(\sigma_2(u+v\sqrt{2}) = u-v\sqrt{2}\)，判别式 \(\Delta_K = 8\)（故 \(|\Delta_K|^{1/2}=2\sqrt{2}\)，\(r_1=2, r_2=0\)）。设要找非零乘子 \(\xi \in 2^q\mathcal{O}_K\) 使得 \(|\sigma_1(\xi)| \le R_1\) 且 \(|\sigma_2(\xi)| \le \varepsilon_2\)。</p><ol><li>写出格 \(\Lambda_q = \sigma(2^q\mathcal{O}_K) \subset \mathbb{R}^2\) 的余体积 \(\operatorname{covol}(\Lambda_q)\)；</li><li>原点对称矩形 \(B = [-R_1, R_1]\times [-\varepsilon_2, \varepsilon_2]\) 的面积是多少？</li><li>代入 Minkowski 凸体定理 \(\operatorname{Vol}(B) > 2^2 \operatorname{covol}(\Lambda_q)\)，给出 \(R_1 \varepsilon_2\) 的显式下界，并说明当 \(\varepsilon_2 = 2^{-10}\) 时主嵌入允许半径 \(R_1\) 至少需要多大。</li></ol>",
            "hint": r"\(d_K=2\)，理想 \(2^q\mathcal{O}_K\) 的范数为 \(2^{2q}\)；矩形 \([-R_1,R_1]\times[-\varepsilon_2,\varepsilon_2]\) 的面积是 \(4 R_1\varepsilon_2\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>由公式 \(\operatorname{covol}(\Lambda_q) = 2^{-0}\cdot |\Delta_K|^{1/2}\cdot 2^{2q} = 2\sqrt{2}\cdot 2^{2q}\)。</li><li>矩形 \(B\) 边长为 \(2R_1\) 与 \(2\varepsilon_2\)，故面积 \(\operatorname{Vol}(B) = 4 R_1 \varepsilon_2\)。</li><li>Minkowski 条件为 \(4 R_1 \varepsilon_2 > 4 \cdot (2\sqrt{2}\cdot 2^{2q})\)，两边同除 \(4\) 得 \(R_1 \varepsilon_2 > 2\sqrt{2}\cdot 4^q\)。当 \(\varepsilon_2 = 2^{-10}\) 时，只要取 \(R_1 > 2\sqrt{2}\cdot 2^{2q+10}\)，就必然存在非零 \(\xi\in 2^q\mathcal{O}_K\) 把共轭嵌入压到 \(2^{-10}\) 以内，同时保持域迹 \(\operatorname{Tr}_{K/\mathbb{Q}}(\xi T)\) 被 \(2^q\) 整除。</li></ol>",
        },
    ]

    ch = {
        "id": "17-appendix-formal-bridge",
        "num": 17,
        "num_label": "A6",
        "nav_num": "A6",
        "nav_title": "附录 A6：正式数学桥接（三段陡坡）",
        "short": "正式数学桥接",
        "title": "附录 A6：硬门槛数学桥接——序半环、格点盒与域迹乘子",
        "kicker": "附录 A6 · 正式数学推导桥接（A/B 级）",
        "subtitle": "针对全书最陡的三处抽象跳跃，补齐完整符号定义与逐行推导：Strassen 序半环与导线三角不等式、Cauchy 均宽公式、模平坦空间与二维格点盒缩放、Minkowski 域迹乘子与 Theorem 16.4。",
        "stage": "附录 · 正式数学桥接",
        "duration": "30 分钟",
        "prereq": ["第 4–7 章基础", "线性代数与多元积分基础"],
        "desc": "不回避正式数学表达，逐行补齐序半环伪度量、Cauchy 投影均宽、二维格点盒缩放及 Minkowski 域迹乘子的完整步骤。",
        "goals": [
            "掌握 Strassen 序半环与谱点公理，独立证明导线伪度量的三角不等式",
            "从支撑函数与方向宽度出发，用 Cauchy 公式推导平面归一化均宽等于凸包半周长",
            "理解模谱平坦空间与二维格点盒中边界/体积比如何将双误差压成 o(n)",
            "看懂 Minkowski 凸体定理如何保证域迹乘子存在，以及 Theorem 16.4 门槛 ρQ ≥ H/g⁴ 中四个量的含义",
        ],
        "body": "".join(b),
        "examples": examples,
        "gate": None,
    }
    return ch
