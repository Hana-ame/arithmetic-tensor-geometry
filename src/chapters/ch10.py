# -*- coding: utf-8 -*-
from components import table, callout, formula


def build():
    b = []
    b.append(r'''
<p class="lead">这一页是全书符号索引：每个符号给出首次出现章节、一句话定义与关键约定。读预印本原文时若遇到不认识的符号，先来这里查；若这里没有，说明它属于预印本新定义，需回到对应章节正文或原文核对，不要凭字形猜含义。</p>
''')

    b.append('<h2 id="how"><span class="h2-num">10.1</span><span>使用说明与三条约定</span></h2>')
    b.append(r'''
<ul>
  <li><b>逐符号公式卡：</b>正文中每一个展示公式正下方都有符号表；本页只是索引，不替代公式卡里的局部解释。</li>
  <li><b>对数底数：</b>比特价格与 \(\log_2\) 配套；Adelic 比较与 Theorem A.1、Theorem 1.3 中的 \(\ln\) 是自然对数。两者不要混用；若换成同一底数，公式中的系数要相应改动。</li>
  <li><b>一符多义：</b>预印本与不同章节会复用字母。本页最后一节列出最易混淆的六组：\(G\)、\(D\)、\(d\)、\(\Delta\) 与 \(\delta\)、\(F\)、\(r/s/R\)。</li>
</ul>
''')

    b.append('<h2 id="basic"><span class="h2-num">10.2</span><span>站点、几何与张量</span></h2>')
    b.append(table(
        ["符号", "首次出现", "含义 / 约定"],
        [
            [r"\(S\)", "第 1 章", r"站点集；有限个位置，站点之间没有预设坐标，后来才用几何配置把站点放进 \(\mathbb R^2\) 或谱平坦空间。"],
            [r"\(s\in S\)", "第 1 章", "一个站点（site；原文也用 point 表示平面上的位置）；同一站点上可以放置张量的多条腿，每条腿是一个赋基有限维因子空间（[P3] 附录 A1）。"],
            [r"\(I\subseteq S\)", "第 1 章", r"参与某共享标签的站点子集；\(I\) 非空。"],
            [r"\(d\)", "第 1 章", r"标签取值个数，也常表示维数；出现处看上下文（如 \(D_I(d)\) 中 \(d\) 是字母表大小）。"],
            [r"\(e_1,\dots,e_d\)", "第 1 章", r"标准基向量，用来写共享标签 \(D_I(d)\)。"],
            [r"\(D_I(d)\)", "第 1 章", r"共享标签张量 \(\sum_{j=1}^d\bigotimes_{s\in I}e_j\)，其他站点补 \(e_1\)；\(|I|=2\) 时称 wire（线）。"],
            [r"\(D_{\{x,y\}}(d)\)", "第 1 章", r"两端点 \(x,y\) 的共享标签；在谱平坦空间中价格 \(=\|x-y\|\log_2 d\)。"],
            [r"\(\|x\|\)", "第 2 章", r"欧氏范数 \(\|x\|=\sqrt{\langle x,x\rangle}\)。"],
            [r"\(\langle x,y\rangle\)", "第 2 章", r"欧氏内积；\(\mathbb R^2\) 中 \(x=(x_1,x_2)\)、\(y=(y_1,y_2)\) 时为 \(x_1y_1+x_2y_2\)。"],
            [r"\(\mathbb R^2\)", "第 1 章", "二维欧氏平面；第 5 章后的平面站点配置都在其中。"],
            [r"\(\operatorname{conv}(S)\)", "第 1 章", r"站点集 \(S\) 的凸包；由 \(S\) 中点的任意凸组合组成的闭凸多边形。"],
            [r"\(\operatorname{Per}(V)\)", "第 1 章", r"凸多边形 \(V\) 的周长；线段按 \(2\) 倍长度计（保证半周长 \(=\) 长度）。"],
            [r"\(w_S(\theta)\)", "第 2 章", r"集合 \(S\) 在方向 \(\theta\) 上的投影宽度，即 \(S\) 在单位向量 \((\cos\theta,\sin\theta)\) 上投影区间的长度。"],
            [r"\(W(S)\)", "第 2 章、第 5 章", r"归一化均宽：\(W(S)=\sqrt{2\pi}\,\mathbb E_g\max_{x\in S}\langle g,x\rangle\)（\(g\sim N(0,I_2)\)），也等于 \(\frac12\int_0^\pi w_S(\theta)d\theta\)；普通平均宽度是 \(\bar w(S)=\frac1\pi\int_0^\pi w_S(\theta)d\theta\)，满足 \(W=\frac\pi2\bar w\)；凸集时 \(W(S)=\frac12\operatorname{Per}(S)\)。"],
            [r"\(\Delta(S)\)", "第 1 章", r"站点集凸包的半周长；对凸集等于 \(W(S)\)。共享标签价格 \(H(D_S(d))=\Delta(S)\log_2 d\)（当该谱泛函取半周长尺度）。"],
            [r"\(\operatorname{diam}(S)\)", "第 5 章", r"站点集直径 \(\max_{x,y\in S}\|x-y\|\)。"],
            [r"\(\delta(S)\)", "第 5 章", r"价格公式 \(H=\delta(S)\log_2\varphi\) 中的一般尺度因子；具体问题中可能取 \(\Delta(S)\)、\(\operatorname{diam}(S)\) 或别的正数，由所选谱系统决定。"],
            [r"\(A\otimes B\)", "第 3 章", r"张量积（Kronecker 积）；形状 \((m,n)\) 与 \((p,q)\) 的矩阵张量积形状为 \((mp,nq)\)。"],
            [r"\(T\oplus U\)", "第 3 章", "直和（分块对角）；直和项之间没有跨项作用。"],
            [r"\(\operatorname{rank}(T)\)", "第 2 章", "矩阵或张量展平的秩。"],
            [r"\(\operatorname{flat}(T)\)", "第 6 章", "固定一个站点切割后，把两侧指标分别合并成行、列得到的矩阵。"],
            [r"\(\|T\|_F\)", "第 6 章", r"Frobenius 范数 \(\|T\|_F=\sqrt{\sum_i|T_i|^2}\)；下标 \(F\) 也用于表示系数域 \(F=\mathbb R,\mathbb C\)，注意区分。"],
        ],
        caption="表 10.1　站点、几何与张量符号"
    ))

    b.append('<h2 id="spectral"><span class="h2-num">10.3</span><span>谱点、价格与共享标签</span></h2>')
    b.append(table(
        ["符号", "首次出现", "含义 / 约定"],
        [
            [r"\(\varphi\)", "第 5 章", "谱点（spectral point）：限制单调的乘法加法归一化函数；非零简单张量取 1。"],
            [r"\(\varphi(T)\ge1\)", "第 5 章", r"非零张量的谱值下界；且 \(\varphi(T)\le\operatorname{rank}(T)\)。"],
            [r"\(\varphi(T\oplus U)=\varphi(T)+\varphi(U)\)", "第 5 章", "直和公理：谱值对直和相加。"],
            [r"\(\varphi(T\otimes U)=\varphi(T)\varphi(U)\)", "第 5 章", "张量积公理：谱值对张量积相乘。"],
            [r"\(H(T)\)", "第 5 章", r"价格/对数谱值：\(H(T)=\delta(S)\log_2\varphi(T)\)；不同文献可差归一化常数。"],
            [r"\(\varphi_S\)", "第 5 章", r"由配置 \(S\) 诱导的谱点；\(H(T)=\Delta(S)\log_2\varphi_S(T)\)。"],
            [r"\(w(Y)\)", "第 5 章", r"给定共享标签乘积 \(Y\) 的目标价格；\(Y=D_S(d)\) 时 \(w(Y)=W(S)\log_2 d\)。"],
            [r"\(\mathcal P(Y)\)", "第 6 章", "上确界价格：固定站点配置处所有复平面兼容系统的上确界；不取下确界。"],
            [r"\(\mathcal P_2\)", "第 5 章", r"平面情形的 \(\mathcal P\)：站点配置在二维欧氏平面 \(\mathbb R^2\) 中，也记作 \(\mathcal P_{\mathbb R^2}\)。\(\mathcal P=\mathcal P_2\) 只表示这里讨论的是二维欧氏平面情形，不代表任意维数都不影响定义（第 8 章另有 \(k\)-平坦的 \(P_k\)）。"],
            [r"\(P_k(X)\)", "第 8 章", r"模谱 \(k\)-平坦空间上所有普通谱泛函对 \(X\) 取值的上确界（Theorem 8.1 / 8.3）。"],
            [r"\(Y\)", "第 5 章", r"本书通常指目标张量（常为共享标签乘积），如 \(Y=D_S(d)\)。"],
            [r"\(Z\)", "第 6 章", r"细格近似张量；Theorem 1.1 中逐元素属于 \(2^{-b}\mathbb Z\)。"],
            [r"\(G\)", "第 6 章", r"粗格/整除项；Theorem 1.1 中逐元素属于 \(2^q\mathbb Z\)；第 8 章域迹论证中也用 \(G\) 记域迹块，见 10.8。"],
            [r"\(L\)", "第 6 章", r"小范数残差；Theorem 1.1 中 \(\alpha\) 由 \(\|L\|_F/\|Y\|_F\) 定义。"],
            [r"\(U\)", "第 6 章", r"小 Coppersmith–Winograd 型反例张量；所有非平凡切割下切秩为 \(d\)，但平面价格低于三角形共享标签。"],
            [r"\(d_{\text{sp}}(x,y)\)", "第 8 章", r"谱距离：二值线的价格，在谱平坦空间中等于欧氏距离；\(d(x,y)\) 简写。"],
            [r"\(\mathrm{CAT}(0)\)", "第 8 章", r"非正曲率度量空间比较性质；中点不等式 \(d(z,m)^2\le\frac12d(z,x)^2+\frac12d(z,y)^2-\frac14d(x,y)^2\)。"],
        ],
        caption="表 10.2　谱与价格符号"
    ))

    b.append('<h2 id="gauss"><span class="h2-num">10.4</span><span>高斯整数与高斯素数（4A 专题）</span></h2>')
    b.append(table(
        ["符号", "首次出现", "含义 / 约定"],
        [
            [r"\(\mathbb Z[i]\)", "第 2 章、第 4A 章", r"高斯整数环 \(\{a+bi:a,b\in\mathbb Z\}\)，其中 \(i^2=-1\)。"],
            [r"\(\alpha=a+bi\)", "第 4A 章", r"一般高斯整数；\(a,b\in\mathbb Z\) 是实部与虚部。"],
            [r"\(\bar\alpha\)", "第 4A 章", r"共轭 \(a-bi\)。"],
            [r"\(N(\alpha)\)", "第 2 章、第 4A 章", r"范数 \(N(a+bi)=a^2+b^2=\alpha\bar\alpha\)；乘法性 \(N(\alpha\beta)=N(\alpha)N(\beta)\)。"],
            [r"\(\mathbb Z[i]^\times\)", "第 4A 章", r"单位群 \(\{\pm1,\pm i\}\)；\(u\) 是单位当且仅当 \(N(u)=1\)。"],
            [r"\(\alpha\sim\beta\)", "第 4A 章", r"相伴：存在单位 \(u\) 使 \(\alpha=u\beta\)；唯一分解只数到相伴。"],
            [r"\(\pi\)", "第 4A 章", r"高斯素数（素元）：非零、非单位，且整除乘积则整除某个因子。"],
            [r"\(p\equiv1\pmod4\)", "第 2 章、第 4A 章", r"分裂型有理素数：\(p=a^2+b^2=(a+bi)(a-bi)\)，范数为 \(p\) 的高斯素数成共轭对。"],
            [r"\(q\equiv3\pmod4\)", "第 4A 章", r"惰性型有理素数：在 \(\mathbb Z[i]\) 中仍是高斯素数，范数 \(N(q)=q^2\)。"],
            [r"\(1+i\)", "第 4A 章", r"分歧型素因子：\(2=-i(1+i)^2\)，\(N(1+i)=2\)；\(1-i=-i(1+i)\) 与它相伴。"],
            [r"\(\gcd(\alpha,\beta)\)", "第 4A 章", r"最大公因子：由欧几里得算法得到，差一个单位；满足 Bézout 等式 \(d=u\alpha+v\beta\)。"],
        ],
        caption="表 10.3　高斯整数与高斯素数符号（4A 专题）"
    ))

    b.append('<h2 id="number"><span class="h2-num">10.5</span><span>数域、位与高度</span></h2>')
    b.append(table(
        ["符号", "首次出现", "含义 / 约定"],
        [
            [r"\(K\)", "第 4 章", r"代数数域；\([K:\mathbb Q]\) 是它在 \(\mathbb Q\) 上的次数。"],
            [r"\(\mathcal O_K\)", "第 4 章", r"\(K\) 的整数环。"],
            [r"\(\mathfrak p\)", "第 4 章", r"\(\mathcal O_K\) 的非零素理想；对应有限位。"],
            [r"\(e(\mathfrak p/p)\)", "第 4 章", r"分歧指数：\((p)=\prod_{\mathfrak p\mid p}\mathfrak p^{e_{\mathfrak p}}\) 中的指数 \(e_{\mathfrak p}\)。"],
            [r"\(f(\mathfrak p/p)\)", "第 4 章", r"惯性次数：\(f_{\mathfrak p}=\dim_{\mathbb F_p}(\mathcal O_K/\mathfrak p)\)。"],
            [r"\(v\)", "第 4 章", r"\(K\) 的一个位（place）：无穷位或有限素理想位。"],
            [r"\(v\mid p\)", "第 4 章", r"位于有理素数 \(p\) 之上的有限位；满足 \(\mathfrak p\cap\mathbb Z=(p)\)。"],
            [r"\(K_v\)", "第 4 章", r"\(K\) 在位 \(v\) 的完备化；无穷位为 \(\mathbb R\) 或 \(\mathbb C\)，有限位为 \(p\)-adic 域扩张。"],
            [r"\(n_v\)", "第 4 章", r"位权重：\(n_v=\dfrac{[K_v:\mathbb Q_p]}{[K:\mathbb Q]}=\dfrac{e_{\mathfrak p}f_{\mathfrak p}}{[K:\mathbb Q]}\)（有限位），无穷位取 \(\dfrac{[K_v:\mathbb R]}{[K:\mathbb Q]}\)。"],
            [r"\(|x|_v\)", "第 4 章", r"局部绝对值；有限位归一化 \(|p|_v=p^{-1}\)，无穷位为通常实数/复数绝对值。"],
            [r"\(v_p(x)\)", "第 3 章", r"\(p\)-adic 赋值：\(x=p^m u\)（\(p\nmid u\)）时 \(v_p(x)=m\)，且 \(|x|_p=p^{-v_p(x)}\)。"],
            [r"\(\sum_v n_v\ln|x|_v=0\)", "第 4 章", r"数域乘积公式（\(x\in K^\times\)）。"],
            [r"\(F_v(T)\)", "第 4 章", r"局部范数：无穷位取该位所选嵌入下系数的欧氏范数（每个阿基米德位选一个嵌入），有限位取系数的最大 \(p\)-adic 绝对值；第 4 章 4.5 节首次引入，第 7 章 Theorem A.1 中 \(\ln F_v\) 出现在局部乘子。"],
            [r"\(h_F(T)\)", "第 4 章", r"张量的对数高度：\(h_F(T)=\sum_{v\in\Omega_K} n_v\ln F_v(T)\)（对全部有限位与无穷位求和）。"],
            [r"\(h_\infty(T)\)", "第 7 章", r"无穷高度：\(h_\infty(T)=\dfrac1{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}\ln\|\sigma T\|_F\)。"],
            [r"\(\sigma:K\hookrightarrow\mathbb C\)", "第 4 章", "数域嵌入；全实数域/全复数域的嵌入数决定无穷位权重。"],
            [r"\(\operatorname{Tr}_{K/\mathbb Q}\)", "第 8 章", r"域迹 \(\sum_{\sigma}\sigma(\cdot)\)；第 8 章用它构造被 \(2^q\) 整除的块。"],
        ],
        caption="表 10.4　数域、位与高度符号"
    ))

    b.append('<h2 id="errors"><span class="h2-num">10.6</span><span>误差参数与主定理</span></h2>')
    b.append(table(
        ["符号", "首次出现", "含义 / 约定"],
        [
            [r"\(b\)", "第 6 章", r"Theorem 1.1 / 2.1 中的细格分母指数：\(Z\in 2^{-b}\mathbb Z\) 逐元素；要求 \(b\ge0\)。"],
            [r"\(q\)", "第 6 章", r"Theorem 1.1 / 2.1 中的整除精度：\(G\in 2^q\mathbb Z\) 逐元素；要求 \(q\ge1\)。"],
            [r"\(\alpha\)", "第 6 章", r"范数误差参数：\(\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)\)（Theorem 1.1）；Theorem 8.1 中写成 \(\alpha=\log_2(1+3\epsilon)\)。"],
            [r"\(\beta\)", "第 6 章", r"整除误差参数：\(\beta=\dfrac{b}{b+q}\)。"],
            [r"\(\epsilon\)", "第 6 章", r"Theorem 2.1 的相对误差；也用于 \(\epsilon=\|L\|_F/\|Y\|_F\)（Theorem 8.1 与第 9 章例题）。"],
            [r"\(D_Y\)", "第 6 章", r"\(Y\) 的条目总数，计所有条目包括零。"],
            [r"\(D\)", "预印本（第 8 章导读对应）", r"预印本 Theorem 8.1 中的偶基数（even radix，\(D\ge2\) 偶数）；与正文 \(D_Y\) 无关，注意区分。"],
            [r"\(r\)", "第 6 章", r"固定切分下 \(Y\) 的切秩。"],
            [r"\(R\)", "第 6 章", r"同一固定切分下 \(Z\) 的切秩；Theorem 2.1 给它下界。"],
            [r"\(s\)", "第 6 章", r"Theorem 2.1 证明中 \(s=(1-\epsilon^2)r\) 的整数下界（实际取矩阵 \(B\) 的秩）；推导中先用 \(s\ge(1-\epsilon^2)r\)。"],
            [r"\(\theta\)", "预印本（第 8 章导读对应）", r"预印本 Theorem 8.1 中的净余量：\(\theta=1-\alpha-\beta>0\)。"],
            [r"\(m_n\)", "第 6 章", r"Corollary 1.2 中逼近 \(Y^{\otimes n}\) 的候选线乘积个数，要求 \(m_n=2^{o(n)}\)。"],
            [r"\(C_a^{(n)}\)", "第 6 章", r"第 \(a\) 个候选线乘积的加权线长；结论给出某个 \(a\) 的下界。"],
            [r"\(\operatorname{soft}_w(a_j)\)", "预印本（第 7 章导读对应）", r"预印本直和软最大记号：\(\operatorname{soft}_w(a_j)=w\ln\sum_j e^{a_j/w}\)；\(w=W(S)\) 或 \(W(S)+\lambda/2\)。"],
        ],
        caption="表 10.5　误差与主定理符号"
    ))

    b.append('<h2 id="adelic"><span class="h2-num">10.7</span><span>Adelic 比较、Hodge 与前沿</span></h2>')
    b.append(table(
        ["符号", "首次出现", "含义 / 约定"],
        [
            [r"\(\lambda\)", "第 7 章", r"Adelic 比较中的权重参数（任意 \(\lambda>0\)）；Theorem 1.3 中局部分布 \(P_\lambda(T;x)=\lambda P_1(T;x/\lambda)\)。"],
            [r"\(P_v(T)\)", "第 7 章", r"位 \(v\) 处的局部张量泛函；主要定义在一般张量上，矩阵示例中写成显式公式。随机性来自 \(P_v\) 的概率分布，价格记 \(\mathbb E P_v(T)\)。"],
            [r"\(\mathbb E P_v(T)\)", "第 7 章", r"局部期望价格；出现求和时指对同一非零张量所有位的局部价格同时随机。"],
            [r"\(P_\lambda(T)\)", "第 7 章", r"Theorem 1.3 中每素数概率律诱导的 \(\lambda\)-尺度局部价格。"],
            [r"\(g_v\)", "第 7 章", r"间隙：\(g_v=H+\lambda\ln F_v-P_v\ge0\)（事件/随机变量）；加权和受 \(\lambda h_F(T)\) 控制。"],
            [r"\(H(T)\)", "第 7 章", r"Theorem A.1 的几何泛函；标量不变、平面缩放一次齐次、张量积可加、限制不增、直和用 \(W(S)\)。"],
            [r"\(\Delta(S)\log_2 3\)", "第 6 章", r"双误差不等式中的固定分支常数；来自三选一直和规则，除以副本数 \(n\) 后消失。"],
            [r"\(d_j\)", "第 7 章", r"矩阵的 Smith 因子；\(|d_j|_p\) 是 \(p\)-adic 绝对值，Smith 因子不等式分母为 \(\sum_j|d_j|_p^\lambda\)。"],
            [r"\(F^\bullet\)", "第 7 章", r"Hodge 过滤 \(F^0\supset F^1\supset\cdots\supset F^{w+1}=0\)。"],
            [r"\(\nabla\)", "第 7 章", r"Gauss–Manin 联络；Griffiths 横截性 \(\nabla(F^p)\subset F^{p-1}\otimes\Omega^1\)。"],
            [r"\(\Omega^1\)", "第 7 章", r"底空间上的全纯 \(1\)-形式层。"],
            [r"\(M\) 与 \(k\)", "第 8 章", r"\(M\) 表示模比较预序或矩阵；\(k\) 常表示模谱平坦空间维数（Theorem 8.1 中为 \(k\)-flat）。"],
            [r"\(\gamma\)", "预印本（第 8 章导读对应）", r"预印本 Theorem 8.3 中的 Frobenius 余弦：\(\gamma=|\langle X,Y\rangle|/(\|X\|_F\|Y\|_F)\)，对应 \(\sup_H H(X)+\Delta(S)\log_2(\gamma^{-2})\ge w(Y)\)。"],
            [r"\(E\)", "第 6 章 / 预印本", r"第 6 章 Theorem 2.1 中表示范数误差张量；预印本 Corollary 8.5 中亦用于二值线乘积的根数。"],
        ],
        caption="表 10.6　Adelic 比较、Hodge 与前沿符号"
    ))

    b.append('<h2 id="confusion"><span class="h2-num">10.8</span><span>最容易混淆的六组符号</span></h2>')
    b.append(table(
        ["易混符号", "不同用法", "如何避免读错"],
        [
            [r"\(G\)", r"① 第 6 章 Theorem 1.1 / 2.1 的粗格项 \(G\in 2^q\mathbb Z\)；② 第 8 章域迹论证中的域迹 \(G=\operatorname{Tr}(\xi T)\)", r"两者都扮演“被 \(2^q\) 整除的块”这一角色，但来源不同：一个在分解中给定，一个由域迹构造。"],
            [r"\(D\)", r"① \(D_I(d)\) 共享标签；② \(D_Y\) 是 \(Y\) 的条目数；③ 第 8 章 Theorem 8.1 的偶基数 \(D\ge2\)", r"看上下文与下标：\(D_I(d)\) 有站点集下标 \(I\) 与括号字母表大小；\(D_Y\) 有张量下标；单独的 \(D\) 在 Theorem 8.1 中是基数。"],
            [r"\(d\)", r"① 字母表大小/标签取值数；② 空间维数；③ 谱距离 \(d(x,y)\)", r"距离写成 \(d(x,y)\) 带两个参数；维数与标签大小看所在的“维数/值个数”上下文。"],
            [r"\(\Delta(S)\) 与 \(\delta(S)\)", r"\(\Delta(S)\) 是凸包半周长；\(\delta(S)\) 是价格公式中的一般尺度因子，具体问题中可能等于 \(\Delta(S)\) 或 \(\operatorname{diam}(S)\)", r"不要把它们当作永远相等；\(\Delta(S)\) 有固定几何定义（半周长），\(\delta(S)\) 是所选谱系统的尺度。"],
            [r"\(F\)", r"① 系数域 \(F=\mathbb R\) 或 \(\mathbb C\)；② \(\|\cdot\|_F\) 中的 Frobenius；③ \(F_v\)、\(F^\bullet\) 是局部范数与 Hodge 过滤", r"看位置：域 \(F\) 单独出现；范数带下标 \(F\) 在 \(\|\cdot\|_F\)；\(F_v\) 带位下标；\(F^\bullet\) 带上标过滤编号。"],
            [r"\(r,s,R\)", r"\(r\)：\(Y\) 切秩；\(s\)：Theorem 2.1 证明中扰动块 \(B\) 的秩下界；\(R\)：\(Z\) 切秩", r"三者都在同一个切分下：目标秩 \(r\) 最大，\(s\le r\) 是扰动后可用块的大小，\(R\) 是要下界的细格切秩。"],
        ],
        caption="表 10.7　易混符号对照"
    ))
    b.append('<h2 id="appendix-symbols"><span class="h2-num">10.9</span><span>附录补充符号（A1–A4，对应 [R2]）</span></h2>')
    b.append(table(
        ["符号", "首次出现", "一句话解释与约定"],
        [
            [r"\(X\preceq Y\)", "附录 A1", r"张量限制（[R2] 记号，与主线第 3、5 章的 \(X\le Y\) 完全等价）；\(X\lesssim Y\) 为渐近限制。"],
            [r"\(g(C)\)", "附录 A1 / A2 / A4", r"绕行增益 \(g(C)=\Delta(ABC)-|AB|\)，第三点 \(C\) 偏离底边 \(AB\) 带来的半周长增量。"],
            [r"\(J(T)\)", "附录 A2", r"沿平面所有方向与截距积分对数切秩的平均值；对共享标签乘积等于 \(w(T)\)，但对直和失效。"],
            [r"\(W\)-张量", "第 5 章 / 附录 A2", r"\(W=e_0\otimes e_0\otimes e_1+e_0\otimes e_1\otimes e_0+e_1\otimes e_0\otimes e_0\)，精确秩 3 但任意谱点 \(\varphi(W)\le 2\)。"],
            [r"\(\operatorname{sr}(Z)\)", "附录 A3", r"三阶张量的切片秩（写成“向量 \(\otimes\) 矩阵”之和所需的最少项数）。"],
            [r"\(X\preceq_M Y\)", "附录 A3", r"模块化比较：允许在有限模数与周期瓦片意义下隔离边界误差后再比较价格。"],
            [r"\(\operatorname{rad}(n)\)", "附录 A4", r"正整数 \(n\) 的根基（所有不同素因子的乘积），abc 猜想核心量。"],
            [r"\(e(T)\)", "附录 A4", r"Ch 16 黎曼猜想反证路线（C 级）中遮罩基-\(q\) 额外数字张量族的归一化超额信息。"],
        ],
        caption="表 10.8　附录 A1–A4 新增符号与记号对照"
    ))
    b.append(callout(
        "查不到符号时怎么办",
        "如果某个符号不在本表：先查它首次出现章节的公式卡；若仍没有，查对应预印本的符号表或定义段（第 11 章有逐篇链接与版本日期）。不要根据字母形状猜测含义，也不要为它编造一个“标准定义”。",
        "note"
    ))

    ch = {
        "id": "10-symbols",
        "num": 10,
        "nav_num": "10",
        "nav_title": "符号总表",
        "short": "符号总表",
        "title": "符号总表：每个符号的首次出现与一句话解释",
        "kicker": "第 10 章 · 工具页",
        "subtitle": "站点与几何、谱与共享标签、高斯整数（4A）、数域与位、误差参数、Adelic 比较与 Hodge 的符号索引；附六组最容易混淆的符号对照。",
        "stage": "全路线工具",
        "duration": "查阅 15 分钟",
        "prereq": ["建议先完成第 0–8 章"],
        "desc": "算术张量几何学习路线的完整符号总表：每个符号的首次出现章节、定义与约定，以及易混符号对照。",
        "goals": [
            "按章节查到任何正文符号的定义与首次出现",
            "区分 G、D、d、Δ/δ、F、r/s/R 等易混符号",
        ],
        "body": "".join(b),
        "examples": [],
        "gate": None,
    }
    return ch