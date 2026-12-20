# -*- coding: utf-8 -*-
from components import formula, callout, figure, widget, table, source_box, checklist, pill_row
from figures import FIGURES


def build():
    b = []
    b.append(r'''
<p class="lead">第 5 章把“价格”定义好了，但实际计算时我们手头的张量是一个近似：可能是浮点数、有限位二进制小数，或者模 \(2^q\) 的整数表。这一章讲 2026-12-11 预印本《Arithmetic tensor geometry》的两个核心结果：<b>单切分下的秩下界（Theorem 2.1）</b>与<b>平面双误差比较（Theorem 1.1）</b>，以及由它推出的<b>张量幂每副本下界（Corollary 1.2）</b>。所有结论按预印本标注为 B 级证据。</p>
''')

    b.append(r'<h2 id="two-errors"><span class="h2-num">6.1</span><span>两种误差：细格 \(Z\)、粗格 \(G\)、小残差 \(L\)</span></h2>')
    b.append(callout(
        "D 级教学类比：1024 + 1/1024 与二进制三段位标尺",
        r"先看一个具体数字 \(1024 + 1/1024\)（[R2] p. 51）：它比一千还大，通分后分子又是奇数，所以在通常绝对值和 \(2\)-adic 绝对值下看起来都不小；但它恰好拆成一块被 \(2^{10}\) 整除的大整数 \(G=1024\) 加上一块极小的残差 \(L=1/1024\)。把二进制小数点前后画成三段标尺——左段是允许的分母细格 \(2^{-b}\)（小数段），中段是有效信息位，右段 \(2^q\) 以上全部可被粗格 \(G\) 吞掉——双误差定理问的就是：两端都被容错吞掉后，中间还剩下多少偷不走的秩与价格？",
        "note"
    ))
    b.append(r'''
<p>固定平面上的非空有限点集 \(S\)，设 \(Y\) 是若干共享标签的乘积（第 5 章），所以每个兼容的几何谱泛函都给 \(Y\) 同一个价格 \(w(Y)\)。现在假设我们能用另一种方式写出 \(Y\)：</p>
''')
    b.append(formula(
        r"Y=Z+G+L,\qquad Z\in 2^{-b}\mathbb Z\ \text{（逐元素）},\quad G\in 2^{q}\mathbb Z\ \text{（逐元素）},\quad \|L\|_F=\epsilon\|Y\|_F.",
        [
            (r"Y", r"目标张量：若干共享标签的乘积，站点配置固定；它的价格 \(w(Y)=\sum_\nu\Delta(I_\nu)\log_2 d_\nu\) 是已知常数。"),
            (r"Z", r"细格张量：每个系数都是 \(2^{-b}\) 的整数倍，即小数点后不超过 \(b\) 位的二进制有限小数。"),
            (r"G", r"粗格张量：每个系数都是 \(2^q\) 的整数倍；范数可以很大，几乎不提供信息。"),
            (r"L", r"残差：\(\|L\|_F/\|Y\|_F\) 很小；它一般不落在格点上，可以破坏整除性。"),
            (r"b", r"分母位数（整数 \(b\ge0\)）：\(b\) 越大，\(Z\) 的格点越细，可表示的精度越高。"),
            (r"q", r"整除位数（整数 \(q\ge1\)）：\(q\) 越大，\(G\) 的每个系数被迫被 \(2^q\) 整除得越厉害。"),
            (r"\mathbb Z", r"整数集；\(2^{-b}\mathbb Z=\{2^{-b}n:n\in\mathbb Z\}\)，\(2^q\mathbb Z=\{2^q n:n\in\mathbb Z\}\)。"),
            (r"\|\cdot\|_F", r"Frobenius 范数：把张量所有系数排成一列，平方和再开方；\(\|T\|_F=\sqrt{\sum_{\mathbf i}|T_{\mathbf i}|^2}\)。"),
            (r"\epsilon", r"相对范数误差：\(\epsilon=\|L\|_F/\|Y\|_F\)；在 Theorem 2.1 中要求 \(0\le\epsilon<1\)。"),
        ],
        label=r"双误差分解：一个精确目标 \(Y\) 被拆成三种成分", tag="A 级定义 · 预印本第 1 节"
    ))
    b.append(figure(
        FIGURES["two_errors"](), 25,
        r"双误差的三种“格子”：细格 \(2^{-b}\mathbb Z\) 上的 \(Z\)、粗格 \(2^q\mathbb Z\) 上的 \(G\)，以及欧氏范数很小但未必在格点上的 \(L\)；目标 \(Y=Z+G+L\)。",
        r"三块面板从左到右：左边青色网格是细格，相邻刻度间隔 \(2^{-b}\)，\(Z\) 落在格点上；中间橙色刻度是粗格，间隔 \(2^q\)，\(G\) 只能落在这些大格点上；右边金色格子是 \(Y\) 的格点，误差 \(L\) 把 \(Y\) 拉离格点但长度很小。最下面的深色条提醒三者相加等于 \(Y\)。",
        fid="fig-twoerrors"
    ))
    b.append(callout(
        r"直觉警示：如果不限制分母位数 \(b\)，秩-1 就能“冒名顶替”单位阵",
        r'令 \(M=2^q\) 并取秩-1 矩阵 \(Z_{ij}=M^{i-j}\)：对角线为 \(1\)，下三角全落入粗格 \(2^q\mathbb Z\)，上三角平方和极小（\(\|L\|_F^2/r < 1/(M^2-1)\)），代价仅在于分母位数高达 \(b=q(r-1)\)。这说明必须同时控制 \(b,q,\epsilon\) 三者才能保住秩下界。该反例的紧性检验、有限 \(n\) 数值预算（\(n=1000\)）、\(\alpha,\beta\) 分组推导与切片秩下界见<a href="14-appendix-part2.html#bk-ch08">附录 A3（Ch 08–12）</a>。',
        "warning"
    ))
    b.append(r'''
<p>举个具体数值：在单位等边三角形的三个顶点上取 \(Y=D_S(2)\)，其坐标只有 0 和 1，\(\|Y\|_F=\sqrt2\)。若取 \(b=4\)（四位小数）、\(q=6\)（粗格间隔 64）、\(L\) 的 Frobenius 范数是 \(10^{-3}\)，则 \(\epsilon=10^{-3}/\sqrt2\approx7.07\times10^{-4}\)。这说明 \(\epsilon\) 可以任意小，但 \(q\) 可以同时很大，\(b/q\) 也可以独立变化；主定理要同时控制这两种误差，而不是只控制 \(\|Z-Y\|\)。</p>
''')

    b.append('<h2 id="theorem-1-1"><span class="h2-num">6.2</span><span>主定理：双误差下的上确界价格比较</span></h2>')
    b.append(r'''
<p>回忆第 5 章的 \(P=\mathcal P_2\)：固定站点配置时，所有复平面兼容谱泛函 \(H\) 的上确界。对乘积共享标签 \(Y\)，每个 \(H\) 都给 \(H(Y)=w(Y)\)。主定理说：即使 \(Z\) 只是 \(Y\) 的一个带误差近似，\(\mathcal P(Z)\) 也不能比 \((1-\alpha-\beta)\mathcal P(Y)\) 小太多，扣除的误差项显式依赖于站点直径、周长以及 \(Y\) 的条目数与误差参数。</p>
''')
    b.append(formula(
        r"\alpha=\log_2\!\left(1+\frac{3\|L\|_F}{\|Y\|_F}\right),\qquad \beta=\frac{b}{b+q},\qquad (1-\alpha-\beta)\,\big(\mathcal P(Y)-\mathcal P(Z)\big)\le(\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y+\Delta(S)\log_2 3.",
        [
            (r"\alpha", r"范数误差参数：\(\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)=\log_2(1+3\epsilon)\)；\(L\) 越小，\(\alpha\) 越小，\(\alpha\ge0\)。"),
            (r"\beta", r"整除—分母折中参数：\(\beta=b/(b+q)\in[0,1)\)；当 \(b=0\) 时 \(\beta=0\)，分母位数越多、粗格越小，\(\beta\) 越大。"),
            (r"\mathcal P", r"上确界价格：\(\mathcal P(T)=\sup_{\mathcal H}H(T)\)，对固定站点配置取遍所有复平面兼容系统。"),
            (r"Y,Z", r"目标乘积共享标签与它的细格近似；\(\mathcal P(Y)=w(Y)\)，但 \(\mathcal P(Z)\) 没有先验公式。"),
            (r"\operatorname{diam}(S)", r"站点集直径：\(\max_{x,y\in S}\|x-y\|\)；衡量误差项随张量规模增长时能有多坏。"),
            (r"D_Y", r"\(Y\) 的条目总数（<b>包括零条目</b>）；例如三个 d 值标签的指标组是 d×d×d，\(D_Y=d^3\)，\(\log_2 D_Y=3\log_2 d\)。"),
            (r"\Delta(S)", r"站点集 \(S\) 的半周长（均宽）；见公式 (5.3)。"),
            (r"\log_2 3", r"直和“三选一”分支多出的常数；来自三副本直和比较，除以副本数 \(n\) 后会消失。"),
            (r"1-\alpha-\beta", r"要求 \(\alpha+\beta<1\) 才有正系数；此时不等式才给出 \(\mathcal P(Z)\) 的非平凡下界。"),
        ],
        label="Theorem 1.1（平面谱泛函与双误差界）", tag="B 级 · 预印本定理（2026-12-11）"
    ))
    b.append(r'''
<p>这条不等式怎么读？左边 \((1-\alpha-\beta)(\mathcal P(Y)-\mathcal P(Z))\) 衡量“近似 \(Z\) 比目标 \(Y\) 少掉多少价格”，右边是允许的误差预算：第一项 \((\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y\) 来自把每个系数的误差折算到“直径 × 条目数对数”上；第二项 \(\Delta(S)\log_2 3\) 来自把三个方向/三份副本作直和比较时的固定常数。若 \(\alpha,\beta\to0\)，右边关于副本数 \(n\) 只线性于 \(n(\alpha+\beta)\)，除以 \(n\) 消失；固定常数 \(\Delta(S)\log_2 3\) 除以 \(n\) 也消失。</p>
''')
    b.append(callout(
        "为什么需要两种误差一起出现",
        r"只用范数误差（\(b=0,G=0\)）：\(\beta=0\)，但若近似精度不够，\(\alpha\) 可以不小。只用整除误差（\(L=0\)）：\(\alpha=0\)，但 \(\beta\) 记录了 \(Z\) 的分母位数和 \(G\) 的整除位数之间的折中。预印本 Theorem 8.1 在有限维欧氏空间分别处理两种误差；平面 Theorem 1.1 把二者的估计合并成 \(\alpha+\beta\) 的形式，专门服务于张量幂与迹论证。这里不重抄证明（它占预印本第 6–8 节与 Part II 的格点盒压缩），但会在 6.4 说明证明的几何直觉。",
        "info"
    ))

    b.append('<h2 id="corollary"><span class="h2-num">6.3</span><span>张量幂与每副本下界（Corollary 1.2）</span></h2>')
    b.append(r'''
<p>把主定理用到 \(n\) 个独立副本的张量积 \(Y^{\otimes n}\) 上。因为共享标签乘积的张量积仍是共享标签乘积，且每个标签的取值数变成 \(d_\nu^n\)（位数为 \(n\log_2 d_\nu\)），所以 \(\mathcal P(Y^{\otimes n})=n\,w(Y)\)。同时 \(Y^{\otimes n}\) 的条目数是 \(D_Y^n\)，故 \(\log_2 D_{Y^{\otimes n}}=n\log_2 D_Y\)。把这些代入定理 1.1，并假设误差随 \(n\) 变小：</p>
''')
    b.append(formula(
        r"Y^{\otimes n}=Z_n+G_n+L_n,\qquad \frac{b_n}{q_n}\to0,\qquad \frac{\|L_n\|_F}{\|Y\|_F^{\,n}}\to0\qquad\Longrightarrow\qquad \liminf_{n\to\infty}\frac{\mathcal P(Z_n)}{n}\ge w(Y).",
        [
            (r"Y^{\otimes n}", r"\(n\) 个 \(Y\) 的张量积；\(n\to\infty\) 时副本数增长，标签位数按 \(n\) 线性增长。"),
            (r"Z_n", r"第 \(n\) 阶的细格近似；可能是很多网络/线乘积的张量限制之和。"),
            (r"G_n", r"第 \(n\) 阶的粗格项；允许它的范数任意大。"),
            (r"L_n", r"第 \(n\) 阶的范数残差；条件 \(\|L_n\|_F/\|Y\|_F^n\to0\) 使相对误差 \(\alpha_n\to0\)。"),
            (r"b_n,q_n", r"第 \(n\) 阶的分母位数与整除位数；\(b_n/q_n\to0\) 使 \(\beta_n=b_n/(b_n+q_n)\to0\)。"),
            (r"\liminf", r"下极限：当 \(n\) 很大时，\(\mathcal P(Z_n)/n\) 最终不会再低于 \(w(Y)\)。"),
            (r"w(Y)", "第 5 章的加权线长价格；每副本至少要保留这么多价格。"),
        ],
        label=r"Corollary 1.2：每个副本至少保留 \(w(Y)\) 的价格", tag="B 级 · 预印本推论"
    ))
    b.append(r'''
<p><b>为什么两个条件刚好够？</b>令 \(\alpha_n=\log_2(1+3\|L_n\|_F/\|Y\|_F^n)\)、\(\beta_n=b_n/(b_n+q_n)\)。由 \(\|L_n\|_F/\|Y\|_F^n\to0\) 得 \(\alpha_n\to0\)；由 \(b_n/q_n\to0\) 得 \(\beta_n\to0\)。把定理 1.1 用在 \(Y^{\otimes n}\) 和 \(Z_n\) 上并除以 \(n\)：</p>
''')
    b.append(formula(
        r"(1-\alpha_n-\beta_n)\left(w(Y)-\frac{\mathcal P(Z_n)}{n}\right)\le(\alpha_n+\beta_n)\operatorname{diam}(S)\log_2 D_Y+\frac{\Delta(S)\log_2 3}{n}.",
        [
            (r"\alpha_n,\beta_n", r"第 \(n\) 阶的两个误差参数，均趋于 0。"),
            (r"w(Y)", r"\(\mathcal P(Y^{\otimes n})/n=w(Y)\)。"),
            (r"\mathcal P(Z_n)/n", r"每副本的近似价格；要证明它最终 \(\ge w(Y)-o(1)\)。"),
            (r"(\alpha_n+\beta_n)\operatorname{diam}(S)\log_2 D_Y", r"误差预算除以 \(n\) 后的第一项；因 \(\alpha_n+\beta_n\to0\) 而消失。"),
            (r"\Delta(S)\log_2 3/n", r"固定常数除以 \(n\)；这是为什么必须取张量幂：单副本时常数可能比 \(w(Y)\) 还大。"),
        ],
        label=r"除以副本数 \(n\)：误差项全部消失", tag="B 级 · 推导演算"
    ))
    b.append(r'''
<p>再假设 \(Z_n\) 能写成 \(m_n=2^{o(n)}\) 个“线乘积的张量限制”之和：\(Z_n=\sum_{a=1}^{m_n}Z_{a,n}\)，其中每个 \(Z_{a,n}\) 是某个线乘积 \(W_a\) 的限制，记 \(C_a^{(n)}\) 为 \(W_a\) 的加权线长。限制不增价，所以对每个兼容系统 \(H(Z_{a,n})\le C_a^{(n)}\)；直和可加性（先取直和再限制到共同输出空间）给出</p>
''')
    b.append(formula(
        r"\mathcal P(Z_n)\le \max_{1\le a\le m_n} C_a^{(n)}+\Delta(S)\log_2 m_n.",
        [
            (r"\mathcal P(Z_n)", r"第 \(n\) 阶细格近似张量 \(Z_n=\sum_{a=1}^{m_n}Z_{a,n}\) 的平面上确界价格；本卡先把它控制住，下面再除以 \(n\)。"),
            (r"m_n", r"第 \(n\) 阶的候选线乘积个数；假设 \(m_n=2^{o(n)}\)，即 \(\log_2 m_n=o(n)\)。"),
            (r"Z_{a,n}", r"第 \(a\) 个候选：某个线乘积 \(W_a\) 在每站点单独施加线性映射（张量限制）得到的张量。"),
            (r"C_a^{(n)}", r"第 \(a\) 个候选线乘积 \(W_a\) 的加权线长（各线的长度 × 位数之和）。"),
            (r"\max_a C_a^{(n)}", "所有候选里最长的加权线长；某个候选至少要达到这个量级。"),
            (r"\Delta(S)\log_2 m_n", r"把 \(m_n\) 个候选做直和来产生它们的和所多付的分支价格；若 \(m_n=2^{o(n)}\)，它也是 \(o(n)\)。"),
        ],
        label=r"候选分支求和：直和只多付 \(\Delta(S)\log_2 m_n\)", tag="B 级 · 由谱点公理"
    ))
    b.append(r'''
<p>把这两个式子合起来并除以 \(n\)，得到每个候选线乘积的加权线长下界（对第 \(n\) 阶）：</p>
''')
    b.append(formula(
        r"\frac{1}{n}\max_{1\le a\le m_n}C_a^{(n)}\ \ge\ w(Y)-\frac{\Delta(S)\log_2 m_n}{n}-\frac{(\alpha_n+\beta_n)\operatorname{diam}(S)\log_2 D_Y+\frac{\Delta(S)}{n}\log_2 3}{\,1-\alpha_n-\beta_n\,}.",
        [
            (r"\frac1n\max_a C_a^{(n)}", r"每副本最长候选的加权线长；最终会趋于至少 \(w(Y)\)。"),
            (r"w(Y)", r"目标乘积 \(Y\) 的每副本价格。"),
            (r"\Delta(S)\log_2 m_n/n", r"候选个数的分支代价除以 \(n\)；因为 \(\log_2 m_n=o(n)\)，它趋于 0。"),
            (r"(\alpha_n+\beta_n)\cdots", r"范数误差与整除误差的预算；\(\alpha_n+\beta_n\to0\) 时趋于 0。"),
            (r"\Delta(S)\log_2 3/n", r"固定常数除以 \(n\)，趋于 0。"),
            (r"1-\alpha_n-\beta_n", r"分母；当 \(\alpha_n+\beta_n\to0\) 时趋于 1。"),
        ],
        label="候选线长的每副本下界", tag="B 级 · 推导公式"
    ))
    b.append(r'''
<p>于是当 \(n\to\infty\) 时，右边所有带 \(o(n)\) 或 \(1/n\) 的项消失，得到：<b>某个候选线乘积的加权线长至少为 \(nw(Y)-o(n)\)。</b></p>
''')
    b.append(figure(
        FIGURES["spectral_box"](), 26,
        r"谱格点盒：把 \(Y^{\otimes n}\) 的许多副本排成二维格点，内部用比较/压缩消去，只有边界上的数据需要作为外部比特保留；当盒子边长增大时，边界/体积之比趋于 0，于是误差与分支代价变成 \(o(n)\)。",
        r"青色方块是盒子的边界，它们代表仍需与外部通信的比特；浅色内部块可以被相邻块的比较和压缩消去。右侧的小框“边界 / 体积 → 0，误差随之消失”总结了主定理证明里最关键的尺度选择：盒子越大，边界占比越小，因此定理 1.1 的误差相对于副本数 \(n\) 就连一点一点消失。",
        fid="fig-spectralbox"
    ))
    b.append(r'''
<p><b>单位三角形的情形。</b>取 \(S\) 为单位等边三角形三顶点，\(Y=D_S(2)\)。由表 5.1，\(\Delta(S)=3/2\)，\(w(Y)=\frac32\log_2 2=\frac32\)。三条边长度都是 1，所以加权线长就是“每条长度为 1 的线所承载的比特数”。Corollary 1.2 说：如果只用 \(2^{o(n)}\) 个线乘积的张量限制去逼近 \(Y^{\otimes n}\)（即同时让三个站点共享 \(n\) 比特），那么某个候选线乘积至少要承载</p>
''')
    b.append(formula(
        r"n\,w(Y)-o(n)=\frac{3n}{2}-o(n)\qquad\text{比特·长度}.",
        [
            (r"n", r"副本数；每个副本是一个共享比特，共 \(n\) 个共享比特。"),
            (r"w(Y)=\frac32", r"单位三角形一个共享比特的价格：半周长 \(\frac32\) 乘 \(\log_2 2=1\)。"),
            (r"\frac{3n}{2}", r"\(n\) 个共享比特的渐近总价格；三条单位边总承载容量至少要这么多。"),
            (r"o(n)", r"可以任意小地小于线性主项的余项；来自 \(m_n=2^{o(n)}\)、\(\alpha_n,\beta_n\to0\) 与常数 \(\log_2 3/n\)。"),
        ],
        label=r"单位等边三角形：每副本 \(3/2\) 比特，总下界 \(3n/2-o(n)\)", tag="B 级 · 应用"
    ))
    b.append(figure(
        FIGURES["error_budget"](), 27,
        r"长串极限下的误差预算示意（单位三角形，\(d=2\)）：主导项 \(\ge 3n/2-o(n)\) 被保留；分支选择、范数误差与整除误差的占比都趋近于 0。",
        r"横向条带从左到右分成四段：最长的青色段是真正保留的 \(3n/2-o(n)\)；金黄色段是候选分支的 \(\Delta(S)\log_2 m=o(n)\)；朱红色是范数误差的 \(\alpha\) 项；蓝色是整除误差的 \(\beta\) 项。注意图只是示意比例，不是精确数值；重点是后三项相对于 \(n\) 都趋于 0。",
        fid="fig-errorbudget"
    ))

    b.append('<h2 id="rank-bound"><span class="h2-num">6.4</span><span>单切分秩下界：Theorem 2.1 与证明骨架</span></h2>')
    b.append(r'''
<p>主定理的证明不是一步得到的：它先把张量沿某个切割展平成矩阵，证明在“范数误差 + 整除误差”下秩不会掉太多（Theorem 2.1）；再沿所有切割积分、用谱泛函处理直和，最后通过格点盒压缩提升到完整主定理。这里把 Theorem 2.1 完整写出来并手把手指一遍证明的每一步。</p>
<p>先固定一个<b>切割</b>：把站点集 \(S\) 分成两个非空部分 \(A\sqcup B\)。把张量 \(Y\) 的指标按 \(A\)、\(B\) 分组，重新排成矩阵（<b>展平</b>），记其秩为 \(r\)。这是一个普通的 \(m_A\times m_B\) 矩阵，其中 \(m_A=\prod_{s\in A}\dim V_s\)，\(m_B=\prod_{s\in B}\dim V_s\)。</p>
''')
    b.append(formula(
        r"Y=Z+G+E,\quad Z\in 2^{-b}\mathbb Z,\quad G\in 2^{q}\mathbb Z,\quad \|E\|_F\le\epsilon\|Y\|_F,\quad R=\operatorname{rank}(\operatorname{flat}(Z)),\quad R\ge(1-\epsilon^2)\,r\,\frac{q-\log_2\!\left(1+\epsilon/\sqrt{1-\epsilon^2}\right)}{q+b}.",
        [
            (r"Y", r"共享标签乘积（第 5 章）；固定一个切割后，展平矩阵的秩为 \(r\)。"),
            (r"Z,G,E", r"细格项、粗格项与范数误差；\(E\) 的范数上界是相对目标 Frobenius 范数的 \(\epsilon\) 倍。"),
            (r"b,q", r"整数 \(b\ge0\)（分母位数），\(q\ge1\)（粗格 \(2^q\) 的整除位数）。"),
            (r"\epsilon", r"相对误差 \(0\le\epsilon<1\)；\(\epsilon=0\) 表示没有范数误差。"),
            (r"\operatorname{flat}", r"固定切割的展平：把 \(A\) 侧基指标排成行、\(B\) 侧基指标排成列，张量系数重排成一个矩阵。"),
            (r"R", r"展平后 \(Z\) 的秩（非负整数）；要证明它不能太小。"),
            (r"1-\epsilon^2", r"来自“误差只能污染不超过 \(\epsilon^2\) 比例的秩”的几何因子。"),
            (r"q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})", r"分子：整除位数 \(q\) 给出下界，误差项给出对数惩罚；当 \(\epsilon=0\) 时惩罚为 0。"),
            (r"q+b", r"分母：细格分母位数 \(b\) 与粗格位数 \(q\) 之和；\(\epsilon=0\) 时退化为 \(q/(q+b)\)。"),
        ],
        label="Theorem 2.1（有范数误差与整除误差时的秩界）", tag="B 级 · 预印本定理（2026-12-11）"
    ))
    b.append(figure(
        FIGURES["rank_proof"](), 28,
        r"Theorem 2.1 的证明夹逼：在 \(B=I_r-E_0=Z_0+G_0\) 里取 \(s\times s\) 非零子式 \(D\)；把 \(D\) 按行多线性展开得整除下界，用奇异值乘积得范数上界，两界比较解出 \(R\)。",
        r"左边大方块是污染后的单位阵块 \(B=I_r-E_0\)，它的秩是 \(s\)；橙色虚线框住一个 \(s\times s\) 的非零子式 \(D\)。右边上是下界：\(D\) 的每一行要么来自细格 \(Z_0\)（每个元素带 \(2^{-b}\) 因子），要么来自粗格 \(G_0\)（每个元素带 \(2^q\) 因子），乘起来得到 \(2^{q(s-R)-bR}\)。右边下是上界：\(D\) 是单位阵子块减去误差子块，奇异值均方根至多 \(1+\epsilon\sqrt{r/s}\)，乘 \(s\) 次方。两个界夹住同一个 \(|D|\)，解出 \(R\) 的下界。",
        fid="fig-rankproof"
    ))
    b.append(r'''
<p><b>证明第 1 步：找到一块误差小的单位阵块。</b>\(Y\) 是共享标签乘积。固定切割后，把一侧内部指标相同的行/列整理，删去重复指标取值不一致的零行零列，展平矩阵就是“全 1 矩阵 \(\otimes I_r\)”（预印本第 2 节）；也就是说它由若干块 \(r\times r\) 单位阵 \(I_r\) 组成，每块的 Frobenius 范数平方为 \(r\)。设共有 \(k\) 块，则 \(\|Y\|_F^2=kr\)。把残差 \(E\) 限制到这些块上，因为 \(\sum_{j=1}^k\|E_j\|_F^2\le\|E\|_F^2\le\epsilon^2\|Y\|_F^2=\epsilon^2kr\)，平均到 \(k\) 块上，至少有一块 \(E_0\) 满足 \(\|E_0\|_F^2\le\epsilon^2r\)。</p>
''')
    b.append(formula(
        r"\|E_0\|_F^2\le\epsilon^2 r,\qquad B:=I_r-E_0=Z_0+G_0,\qquad s:=\operatorname{rank}(B)\ge(1-\epsilon^2)r.",
        [
            (r"E_0", r"残差 \(E\) 在这一块（\(r\times r\) 单位阵块）上的限制。"),
            (r"I_r", r"\(r\times r\) 单位矩阵；目标 \(Y\) 在这块上的理想部分。"),
            (r"B", r"实际得到的块 \(Z_0+G_0\)，它等于 \(I_r-E_0\)；因为 \(Y=Z+G+E\)，移到残差上得到这式。"),
            (r"s", r"块 \(B\) 的秩；要证明它接近 \(r\)。"),
            (r"\ge(1-\epsilon^2)r", r"证明：因为 \(B=I_r-E_0\)，故在 \(\ker B\) 上 \(E_0\) 等于恒等。取 \(\ker B\) 的一组标准正交基 \(u_1,\dots,u_d\)（\(d=\dim\ker B\)）并扩充为 \(\mathbb R^r\) 的标准正交基；由 Frobenius 范数的正交不变性，\(\|E_0\|_F^2\ge\sum_{i=1}^{d}\|E_0u_i\|^2=\sum_{i=1}^{d}\|u_i\|^2=d\)，即 \(d\le\|E_0\|_F^2\le\epsilon^2r\)。于是 \(s=r-\dim\ker B\ge(1-\epsilon^2)r\)。"),
        ],
        label="第 1 步：单位阵块上的秩与误差", tag="B 级 · 证明细节"
    ))
    b.append(r'''
<p><b>证明第 2 步：取非零子式，按行多线性展开得下界。</b>因为 \(s=\operatorname{rank}B\)，可以取到一个 \(s\times s\) 的非零子式 \(D\)。记 \(R=\operatorname{rank}(Z_0)\)。若 \(R>s\)，立刻有 \(R>s\ge(1-\epsilon^2)r\)，定理成立（因为后面的因子不超过 1）。否则 \(R\le s\)。把 \(D\) 的行列式按行多线性展开：每一行选 \(Z_0\) 的行或选 \(G_0\) 的行。只要选到多于 \(R\) 行来自 \(Z_0\)，这些行线性相关，该项为 0。因此非零项都只含 \(j\le R\) 行来自 \(Z_0\)，其余 \(s-j\) 行来自 \(G_0\)。每行 \(Z_0\) 带因子 \(2^{-b}\)，每行 \(G_0\) 带因子 \(2^q\)，所以该项是 \(2^{-bj}2^{q(s-j)}\) 的整数倍。因为 \(j\le R\) 且 \(q+b>0\)，最小指数在 \(j=R\) 处达到：</p>
''')
    b.append(formula(
        r"|D|\ \ge\ 2^{\,q(s-R)-bR}\qquad(\text{当 }R\le s).",
        [
            (r"D", r"\(B=Z_0+G_0\) 的一个 \(s\times s\) 非零子式；它是非零整数倍组合，所以 \(D\ne0\)。"),
            (r"s", r"块 \(B\) 的秩，也是子式 \(D\) 的阶数。"),
            (r"R", r"\(\operatorname{rank}(Z_0)\)；展开式中来自 \(Z_0\) 的行数不能超过 \(R\)，否则项为零。"),
            (r"b", r"\(Z_0\) 每个元素分母 \(2^b\) 的位数。"),
            (r"q", r"\(G_0\) 每个元素被 \(2^q\) 整除的位数。"),
            (r"2^{q(s-R)-bR}", r"下界：\(s-R\) 行来自 \(G_0\) 贡献 \(2^{q(s-R)}\)，\(R\) 行来自 \(Z_0\) 贡献分母 \(2^{-bR}\)；非零整数倍绝对值至少为 1，所以 \(|D|\) 至少是这个幂。"),
        ],
        label="整除下界：子式不能太小", tag="B 级 · 证明细节"
    ))
    b.append(r'''
<p><b>证明第 3 步：奇异值上界。</b>另一方面，作为 \(s\times s\) 矩阵，这个子式是“单位阵的对应子块 \(I_S\)”减去“误差子块 \(E_{0,S}\)”。单位阵子块每行每列至多一个 1，其 Frobenius 范数至多为 \(\sqrt{s}\)，误差子块的 Frobenius 范数至多 \(\epsilon\sqrt r\)，所以两者之差的 Frobenius 范数至多 \(\sqrt s+\epsilon\sqrt r\)。设其奇异值为 \(\sigma_1,\dots,\sigma_s\)，则均方根不超过 \(\frac{\sqrt s+\epsilon\sqrt r}{\sqrt s}=1+\epsilon\sqrt{r/s}\)；而行列式绝对值等于奇异值之积，由 AM–GM（几何平均 ≤ 均方根，取 \(s\) 次方）：</p>
''')
    b.append(formula(
        r"|D|\le\left(1+\epsilon\sqrt{\frac{r}{s}}\right)^s.",
        [
            (r"|D|", r"子式绝对值，等于 \(s\) 个奇异值的乘积（因为 \(D\) 是 \(s\times s\) 方阵）。"),
            (r"\sigma_i", r"子矩阵的奇异值（非负实数）；\(\prod_i\sigma_i=|D|\)。"),
            (r"\sqrt s", r"单位阵子块 Frobenius 范数的上界：\(I_S\) 共有 \(s\) 行，每行至多一个 1，平方和至多为 \(s\)。"),
            (r"\epsilon\sqrt r", "误差子块 Frobenius 范数的上界；对子块取限制不会增大 Frobenius 范数。"),
            (r"1+\epsilon\sqrt{r/s}", r"均方根上界 \((\sqrt s+\epsilon\sqrt r)/\sqrt s\)；再取 \(s\) 次方得到奇异值乘积的上界。"),
        ],
        label="范数上界：子式不能太大", tag="B 级 · 证明细节"
    ))
    b.append(r'''
<p><b>证明第 4 步：夹逼解出 \(R\)。</b>若 \(R\le s\)，把第 2 步的下界和第 3 步的上界放在一起：\(2^{q(s-R)-bR}\le(1+\epsilon\sqrt{r/s})^s\)。两边取 \(\log_2\)：\(q(s-R)-bR\le s\log_2(1+\epsilon\sqrt{r/s})\)。把含 \(R\) 的项移到一边：\(R(q+b)\ge s\big[q-\log_2(1+\epsilon\sqrt{r/s})\big]\)，于是</p>
''')
    b.append(formula(
        r"R\ \ge\ s\,\frac{q-\log_2\!\left(1+\epsilon\sqrt{r/s}\right)}{q+b}\ \ge\ (1-\epsilon^2)\,r\,\frac{q-\log_2\!\left(1+\epsilon/\sqrt{1-\epsilon^2}\right)}{q+b}.",
        [
            (r"R", r"要求的下界目标：展平 \(Z_0\)（即整体 \(Z\) 在该切上）的秩。"),
            (r"s", r"块 \(B\) 的秩；第一式由夹逼直接得到。"),
            (r"\epsilon\sqrt{r/s}", r"上界里的误差项；第二式用 \(s\ge(1-\epsilon^2)r\) 替换，并把 \(\log_2(1+\epsilon\sqrt{r/s})\) 放大为 \(\log_2(1+\epsilon/\sqrt{1-\epsilon^2})\)（因为 \(s\) 变小会使 \(r/s\) 变大）。"),
            (r"1-\epsilon^2", "来自第 1 步的秩比例；与分子分母合并后即定理形式。"),
            (r"q+b", r"分母；若括号内为负，定理右边非正，而 \(R\ge0\) 自动成立。"),
        ],
        label="第 4 步：解出秩下界", tag="B 级 · 证明细节"
    ))
    b.append(callout(
        "两种退化情形也要检查（预印本原文）",
        r"<b>情形 A：</b>上面括号里的因子 \(q-\log_2(1+\epsilon\sqrt{r/s})\) 非正时，定理右边的整体下界是负数或 0；因为秩总是 \(R\ge0\)，不等式自动成立，不需要再做任何事。<br><b>情形 B：</b>若开始时 \(R>s\)，则 \(R>s\ge(1-\epsilon^2)r\)，而定理右边等于 \((1-\epsilon^2)r\times(\text{不超过 1 的因子})\)，所以也成立。这两个检查保证证明没有隐含假设。",
        "info"
    ))
    b.append(table(
        [r"参数组 \(r,b,q,\epsilon\)", "计算过程", "Theorem 2.1 下界", "整数秩结论"],
        [
            [r"\(r=4,b=2,q=2,\epsilon=0\)", r"\(1\cdot4\cdot\frac{2-\log_2 1}{2+2}=4\cdot\frac{2}{4}\)", r"\(2\)", r"\(R\ge2\)"],
            [r"\(r=4,b=2,q=2,\epsilon=0.1\)", r"\(0.99\cdot4\cdot\frac{2-\log_2(1+0.1/\sqrt{0.99})}{4}\approx3.96\times0.4654\)", r"\(\approx1.843\)", r"\(R\ge2\)"],
            [r"\(r=4,b=1,q=3,\epsilon=0.2\)", r"\(0.96\cdot4\cdot\frac{3-\log_2(1+0.2/\sqrt{0.96})}{4}\approx3.84\times0.6830\)", r"\(\approx2.623\)", r"\(R\ge3\)"],
            [r"\(r=6,b=3,q=2,\epsilon=0\)", r"\(1\cdot6\cdot\frac{2}{5}=2.4\)", r"\(2.4\)", r"\(R\ge3\)"],
        ],
        caption=r"表 6.1　Theorem 2.1 的数值演算：秩是整数，所以下界 \(2.4\) 意味着 \(R\ge3\)"
    ))

    b.append(widget(
        "互动：调节参数计算 Theorem 2.1 秩下界",
        "实时查看目标秩 r、分母位数 b、整除位数 q 与相对误差 ε 对下界的影响",
        """<div class="widget-controls">
          <label>目标秩 r <input id="rb-r" type="range" min="10" max="500" step="10" value="100"><span class="rb-r-out">100</span></label>
          <label>分母位数 b <input id="rb-b" type="range" min="0" max="32" step="1" value="4"><span class="rb-b-out">4</span></label>
          <label>整除位数 q <input id="rb-q" type="range" min="1" max="64" step="1" value="16"><span class="rb-q-out">16</span></label>
          <label>相对误差 ε <input id="rb-eps" type="range" min="0" max="0.90" step="0.02" value="0.20"><span class="rb-e-out">0.20</span></label>
        </div>
        <div id="rb-readout" class="widget-readout"></div>""",
        wid="rankBoundWidget"
    ))

    b.append('<h2 id="from-cut-to-spectral"><span class="h2-num">6.5</span><span>为什么“沿所有切割积分”还不够：一个直线反例</span></h2>')
    b.append(r'''
<p>Theorem 2.1 只控制一个切割。把所有切割的切秩按方向积分起来，对乘积共享标签 \(Y\) 确实恰好得到 \(w(Y)\)（预印本第 2 节）；但对张量的<b>和</b>，这个积分不满足直和可加性。预印本给了一个直线上的小反例，比第 5 章正方形例子更直接地说明：</p>
<p>取直线上三个点 \(0,1,2\)。令 \(T_1\) 是连接前两点（距离 1）的 \(d\) 值共享标签，\(T_2\) 是连接后两点（距离 1）的 \(d\) 值共享标签。每个的积分对数秩都是 \(\log_2 d\)。它们的直和 \(T_1\oplus T_2\) 在阈值切分时：当阈值在 \((0,1)\) 内，\(T_1\) 两端被分开，切秩为 \(d\)，\(T_2\) 两端同在右侧，切秩为 1，直和秩为 \(d+1\)；当阈值在 \((1,2)\) 内则反过来，直和秩仍为 \(d+1\)。所以整个积分对数秩为</p>
''')
    b.append(formula(
        r"\text{直和的积分对数秩}=2\log_2(d+1)>\log_2 d+2=\text{两者较大者}+\Delta(S)\qquad(d>1).",
        [
            (r"T_1,T_2", r"直线上 \(0\leftrightarrow1\) 与 \(1\leftrightarrow2\) 的两根 \(d\) 值线；每根线的半周长（长度）为 1。"),
            (r"2\log_2(d+1)", r"直和沿阈值积分的结果：在阈值区间 \((0,1)\) 与 \((1,2)\) 上，一根线被切开（秩 \(d\)）、另一根线未被切开（秩 1），直和切秩都是 \(d+1\)，两个区间各贡献 \(\log_2(d+1)\)。"),
            (r"\log_2 d+2", r"若它满足“最大者加周长”的界，应是 \(\log_2 d+\Delta(S)=\log_2 d+2\)。"),
            (r"d>1", r"对任何 \(d\ge2\) 都有 \(2\log_2(d+1)>\log_2 d+2\)；差值随 \(d\) 增大而增大。"),
        ],
        label="积分对数秩对直和增长过快，不能用于迹论证", tag="B 级 · 预印本第 2 节例子"
    ))
    b.append(r'''
<p>正是因为“哪个分量在某方向大”会随切割变化，积分里的逐点最大值不等于各自积分的最大值；预印本因此改用直和严格相加的谱点 \(\varphi\) 与上确界 \(\mathcal P\)，而不是切秩积分。</p>
''')

    b.append(r'<h2 id="cut-ranks-miss"><span class="h2-num">6.6</span><span>所有切秩都相同、价格却差很多：\(U\) 与 \(Y\) 的例子</span></h2>')
    b.append(callout(
        "D 级教学类比：三方电话会议（Y）vs 三通两两私聊叠加（U）",
        r"把 \(Y=D_{ABC}(d)\) 想成一场真正的<b>三方电话会议</b>，而把 \(U\) 想成<b>三通两两私聊电话之和</b>（每通私聊只让两人通话，第三人挂机听固定忙音 1，[R2] p. 9）。如果只允许把某一个人单独圈出来数跨圈线数（单点切秩），不管圈谁，总有两通私聊跨过你的圈，切秩凑起来恰好也是 \(d\)！这就是单切秩看不出“三方会议”与“私聊拼盘”区别的直观根源。",
        "note"
    ))
    b.append(r'''
<p>预印本紧接着给了一个更强的例子：两个张量在<b>每一个非平凡切割</b>下的切秩都完全相同，但它们的谱价格随维度 \(d\) 拉开差距。在单位等边三角形三顶点上，取目标 \(Y=D_S(d)\)，并定义（\(d\ge3\)）</p>
''')
    b.append(formula(
        r"U=\sum_{j=2}^{d}\big(e_1\otimes e_j\otimes e_j+e_j\otimes e_1\otimes e_j+e_j\otimes e_j\otimes e_1\big).",
        [
            (r"Y", r"三个站点共同享有一个 \(d\) 值标签：\(D_S(d)=\sum_{j=1}^d e_j\otimes e_j\otimes e_j\)，价格 \(w(Y)=\frac32\log_2 d\)。"),
            (r"U", r"三个“线 + 固定向量”的和：每一项只有一个站点取 \(e_1\)，另外两个站点共享 \(e_j\)；\(j\) 从 2 到 \(d\)，共 \(d-1\) 项。"),
            (r"e_i", r"每个站点的标准基向量；\(e_1\) 在该站点固定不动，不参与共享。"),
            (r"\otimes", r"三个站点向量的张量积，系数表是一个 \(d\times d\times d\) 数组。"),
            (r"j=2", r"求和起点为 2，所以每根线只使用 \(d-1\) 个标签值，而不是 \(d\) 个。"),
        ],
        label=r"预印本的反例张量 \(U\)（\(d\ge3\) 时即小 Coppersmith–Winograd 张量）", tag="B 级 · 预印本第 1 节"
    ))
    b.append(r'''
<p>对任意非平凡切割（三个站点分成 \(1+2\) 两组），\(Y\) 和 \(U\) 的切秩都等于 \(d\)。但对 \(U\)，它是三个“固定一个站点向量、另两站点一根线”的张量之和（可看作三路直和的局部限制），每根线的价格至多 \(\log_2(d-1)\)，由直和可加性与限制单调性，至多多付 \(\frac32\log_2 3\)，所以</p>
''')
    b.append(formula(
        r"\mathcal P(U)\le\log_2(d-1)+\frac32\log_2 3,\qquad w(Y)=\frac32\log_2 d,\qquad w(Y)-\mathcal P(U)\longrightarrow+\infty\ (d\to\infty).",
        [
            (r"\mathcal P(U)", r"张量 \(U\) 的上确界价格：由于 \(U\) 是三路线乘积之和（三路直和的限制），直和可加性与限制单调性给出这个上界。"),
            (r"\log_2(d-1)", r"每一路线乘积（长度为 1 的线，标签数 \(d-1\)）的价格；三路里取最大的这一项。"),
            (r"\frac32\log_2 3", r"三路直和的多选分支代价 \(\Delta(S)\log_2 3\)，其中三角形 \(\Delta(S)=3/2\)。"),
            (r"w(Y)=\frac32\log_2 d", r"目标对角线张量 \(Y=D_S(d)\) 的价格。"),
            (r"w(Y)-\mathcal P(U)", r"价格差：\(\frac32\log_2 d-\log_2(d-1)-\frac32\log_2 3\sim\frac12\log_2 d\to\infty\)，虽然所有切秩一样。"),
        ],
        label=r"切秩看不到的差别：\(U\) 的价格比 \(Y\) 低一个发散的量", tag="B 级 · 预印本第 1 节"
    ))
    b.append(r'''
<p>这个例子回答了一个常见疑问：“为什么不直接算各切割的秩？”因为跨切的总价格需要满足<b>直和可加性</b>，而切秩的任意组合都不满足（第 5 章的正方形例子与本节的直线例子分别展示了“几何平均”和“积分”两种失败方式）。谱点 \(\varphi\) 的全部公理正是为了把这个加法结构完整保留下来。</p>
''')

    b.append('<h2 id="summary"><span class="h2-num">6.7</span><span>本章小结与下一章</span></h2>')
    b.append(checklist(
        "离开本章前，请能独立完成",
        [
            r"写出双误差分解 \(Y=Z+G+L\) 并解释 \(b,q,\alpha,\beta,\epsilon,D_Y,\operatorname{diam}(S),\Delta(S)\) 各是什么。",
            r"写出 Theorem 1.1 的不等式，说明为什么必须要求 \(\alpha+\beta<1\)。",
            r"由 Theorem 1.1 推导 Corollary 1.2：取 \(Y^{\otimes n}\)，除以 \(n\)，验证 \(\alpha_n,\beta_n,\log_2 3/n\) 全都消失。",
            r"写出候选分支的直和界 \(\mathcal P(Z_n)\le\max_a C_a^{(n)}+\Delta(S)\log_2 m_n\)。",
            r"写出 Theorem 2.1 的秩下界；对 \(\epsilon=0\) 化为 \(R\ge rq/(q+b)\)。",
            r"复述 Theorem 2.1 证明的四步：找块、秩 \(s\ge(1-\epsilon^2)r\)、子式下界、奇异值上界。",
            r"解释为什么 \(U\) 与 \(D_S(d)\) 所有切秩相同，价格却相差 \(\Theta(\log d)\)。",
        ]
    ))
    b.append(r'''
<p>下一章进入 Arithmetic 预印本的“算术”核心：把第 4 章的位、权重、乘积公式与第 6 章的平面价格放进同一个 Adelic 比较定理。我们会看到标量乘积公式怎样成为 Adelic 等号的退化情形，矩阵 \(\operatorname{diag}(1,p^m)\) 怎样给出“模 \(p\) 秩恒为 1 但价格间隙随 \(m\) 增大”的关键反例，以及 2026-12-14 预印本怎样把各素数处的比较统一成一个同时版本。</p>
''')

    examples = [
        {
            "title": "Theorem 2.1：零范数误差的秩下界",
            "level": "核心 · 秩界",
            "q": r"<p>设某共享标签乘积 \(Y\) 沿固定切分下切秩 \(r=6\)。取 \(b=3\)、\(q=2\)、\(\epsilon=0\)。求 Theorem 2.1 给出的切秩下界，并给出整数秩的最小可能值。</p>",
            "hint": r"\(\epsilon=0\) 时下界化为 \(R\ge r\cdot\frac{q}{q+b}\)。",
            "a": r"<p><b>参考答案：</b></p><p>代入 \(\epsilon=0\)：\(R\ge 6\cdot\frac{2}{2+3}=6\cdot\frac25=2.4\)。因为秩 \(R\) 是整数，\(R\ge3\)。也就是说，即使 \(Z\) 只有 3 位小数、且允许加一个 \(4\) 的倍数 \(G\)，任何这样的分解中 \(Z\) 的切秩至少为 3。</p>",
        },
        {
            "title": "Theorem 2.1：带范数误差的计算",
            "level": "核心 · 秩界",
            "q": r"<p>取 \(r=4\)、\(b=1\)、\(q=3\)、\(\epsilon=0.2\)。求 Theorem 2.1 的下界，并判断整数切秩 \(R\) 至少是多少。</p>",
            "hint": r"先算 \(1-\epsilon^2=0.96\)，\(\epsilon/\sqrt{1-\epsilon^2}=0.2/\sqrt{0.96}\approx0.2041\)；再算 \(\log_2(1.2041)\approx0.268\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(1-\epsilon^2=1-0.04=0.96\)，\(\sqrt{0.96}\approx0.9798\)，\(\epsilon/\sqrt{1-\epsilon^2}=0.2/0.9798\approx0.2041\)。</li><li>\(1+0.2041=1.2041\)，\(\log_2(1.2041)=\ln(1.2041)/\ln2\approx0.1857/0.6931\approx0.2680\)。</li><li>分子 \(q-\log_2(\cdots)=3-0.2680=2.7320\)，分母 \(q+b=4\)，比例 \(=0.6830\)。</li><li>下界 \(=(1-\epsilon^2)r\times0.6830=0.96\times4\times0.6830=3.84\times0.6830\approx2.623\)。因此整数秩 \(R\ge3\)。</li></ol>",
        },
        {
            "title": r"Corollary 1.2：单位正方形 \(D_S(8)\) 的每副本下界",
            "level": "核心 · 张量幂",
            "q": r"<p>单位正方形四个顶点 \(S\)，取 \(Y=D_S(8)\)。设对每个 \(n\) 有分解 \(Y^{\otimes n}=Z_n+G_n+L_n\)，满足 \(b_n=n\)、\(q_n=n^2\)、\(\|L_n\|_F/\|Y\|_F^n=1/n\)，且 \(Z_n\) 是 \(2^{\sqrt n}\) 个线乘积的张量限制之和。</p><ol><li>验证 Corollary 1.2 的两个条件；</li><li>写出每副本的渐近下界；</li><li>给出候选线乘积最大加权线长的下界。</li></ol>",
            "hint": r"\(w(Y)=\Delta(S)\log_2 8=2\cdot3=6\)；\(b_n/q_n=1/n\to0\)；\(\log_2 m_n=\sqrt n=o(n)\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(b_n/q_n=n/n^2=1/n\to0\)；\(\|L_n\|_F/\|Y\|_F^n=1/n\to0\)，两个条件都满足。因此 \(\alpha_n=\log_2(1+3/n)\to0\)，\(\beta_n=b_n/(b_n+q_n)=n/(n+n^2)=1/(1+n)\to0\)。</li><li>\(w(Y)=\Delta(S)\log_2 8=2\times3=6\)。由 Corollary 1.2，\(\liminf_{n\to\infty}\mathcal P(Z_n)/n\ge6\)，即每副本至少保留 6 单位价格（因为正方形半周长 2，每个 8 值标签 3 比特）。</li><li>候选个数 \(m_n=2^{\sqrt n}\)，\(\Delta(S)\log_2 m_n=2\sqrt n=o(n)\)。由分支求和界，某个候选线乘积的加权线长至少为 \(6n-o(n)\)；具体地，至少 \(6n-2\sqrt n-o(n)=6n-o(n)\)（还要扣除误差项，误差项除 \(n\) 后趋于 0）。</li></ol>",
        },
        {
            "title": "主定理中的误差预算：为什么必须取张量幂",
            "level": "进阶 · 误差预算",
            "q": r"<p>单位等边三角形 \(S\)，\(Y=D_S(2)\)，所以 \(\Delta(S)=3/2\)、\(\operatorname{diam}(S)=1\)、\(D_Y=2^3=8\)、\(w(Y)=3/2\)。取 \(b=1,q=9\)，并设 \(\|L\|_F/\|Y\|_F=10^{-4}\)。</p><ol><li>计算 \(\alpha,\beta\)，验证 \(\alpha+\beta<1\)；</li><li>计算 Theorem 1.1 的误差预算右边；</li><li>把不等式改写为 \(\mathcal P(Z)\) 的下界，并说明为什么单副本的界是平凡的。</li></ol>",
            "hint": r"\(\alpha=\log_2(1+3\times10^{-4})\approx3\times10^{-4}/\ln2\)；\(\log_2 D_Y=\log_2 8=3\)；\(\log_2 3\approx1.585\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(\alpha=\log_2(1+3\times10^{-4})\approx(3\times10^{-4})/\ln2\approx4.33\times10^{-4}\)；\(\beta=1/(1+9)=0.1\)；\(\alpha+\beta\approx0.1004<1\)。</li><li>\(\Delta(S)\log_2 3=(3/2)\times1.585\approx2.377\)；\((\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y\approx0.1004\times1\times3=0.3013\)。右边总预算 \(\approx0.3013+2.377=2.678\)。</li><li>不等式为 \(0.8996\times(1.5-\mathcal P(Z))\le2.678\)，即 \(\mathcal P(Z)\ge1.5-2.678/0.8996\approx1.5-2.977=-1.477\)。由于 \(\mathcal P(Z)\ge0\) 本来恒成立，这个单副本下界不提供任何新信息；原因是固定常数项 \(\Delta(S)\log_2 3\approx2.377\) 已经大于目标价格 \(w(Y)=1.5\)。这正是 Corollary 1.2 要取 \(Y^{\otimes n}\) 的原因：除以 \(n\) 后 \(\Delta(S)\log_2 3/n\to0\)，而 \(w(Y^{\otimes n})/n=1.5\) 保持不变，于是非平凡下界才显现出来。</li></ol>",
        },
        {
            "title": r"候选线长的有限 \(n\) 预算演算",
            "level": "进阶 · 分支求和",
            "q": r"<p>仍取单位等边三角形 \(S\) 与 \(Y=D_S(2)\)，\(w(Y)=3/2\)。设 \(n=100\)，\(m=2^{10}\) 个候选线乘积，\(\alpha+\beta=0.1\)，\(\alpha+\beta<1\)，\(D_Y=8\)，\(\operatorname{diam}(S)=1\)，\(\Delta(S)=3/2\)。用 6.3 节的每副本下界公式估算 \(\max_a C_a^{(100)}\) 的下界。</p>",
            "hint": r"代入 \(\frac1n\max C\ge w(Y)-\frac{\Delta\log_2 m}{n}-\frac{(\alpha+\beta)\operatorname{diam}\log_2 D_Y+\frac{\Delta}{n}\log_2 3}{1-\alpha-\beta}\)，再乘 \(n\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(\Delta(S)\log_2 m=(3/2)\times10=15\)，所以分支项除以 \(n\) 为 \(15/100=0.15\)。</li><li>误差项：\((\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y=0.1\times1\times3=0.3\)；\(\frac{\Delta(S)}{n}\log_2 3=\frac{1.5}{100}\times1.585\approx0.02378\)；除以 \(1-0.1=0.9\) 得 \((0.3+0.02378)/0.9\approx0.3598\)。</li><li>每副本下界 \(\ge1.5-0.15-0.3598=0.9902\)；乘 \(n=100\) 得 \(\max_a C_a^{(100)}\ge99.02\)。注意这里 \(m=2^{10}\) 并非 \(2^{o(100)}\) 的严格渐近情形（\(10/100=0.1\) 不小），所以下界明显低于 \(nw(Y)=150\)；当 \(n\to\infty\) 且 \(m=2^{o(n)}\)、\(\alpha,\beta\to0\) 时，下界才会趋近 \(150-o(n)\)。</li></ol>",
        },
    ]

    gate_qs = [
        {
            "q": r"边长为 1 的等边三角形的半周长 \(\Delta\) 等于多少？",
            "options": ["1", r"\(3/2\)", "3", r"\(\sqrt3/4\)"],
            "answer": 1,
            "why": r"周长 3，半周长 \(\Delta=3/2\)。",
            "review": "回看第 5 章 5.3 与表 5.1。",
        },
        {
            "q": r"单位正方形四顶点上的共享标签 \(D_S(8)\) 的几何价格 \(w\) 是多少？",
            "options": ["2", "4", "6", "8"],
            "answer": 2,
            "why": r"正方形半周长 \(2\)，\(\log_2 8=3\)，价格 \(2\times3=6\)。",
            "review": "回看第 5 章表 5.1 与例题 1。",
        },
        {
            "q": r"谱点 \(\varphi\) 在直和与张量积上分别满足什么规则？",
            "options": ["直和取最大，张量积相加", "直和相加，张量积相乘", "两者都相加", "两者都相乘"],
            "answer": 1,
            "why": r"谱点公理：\(\varphi(T\oplus U)=\varphi(T)+\varphi(U)\)，\(\varphi(T\otimes U)=\varphi(T)\varphi(U)\)。",
            "review": "回看第 5 章 5.1 的谱点公式卡。",
        },
        {
            "q": r"正方形横线与竖线 \(U,V\) 的切秩几何平均 \(g(T)=\sqrt{r_{\text{竖}}r_{\text{横}}}\)，为什么不能当价格用？",
            "options": [r"因为 \(g\) 对线取值不为 1", r"因为 \(g(U\oplus V)=3\ne2\sqrt2=g(U)+g(V)\)", r"因为 \(g\) 不是实数", r"因为 \(U\oplus V\) 没有定义"],
            "answer": 1,
            "why": r"\(g(U)=g(V)=\sqrt2\)，但 \(U\oplus V\) 的切秩为 (3,3)，\(g=3\)，不满足直和相加（应得 \(2\sqrt2\)）。",
            "review": "回看第 5 章 5.5 与图 23。",
        },
    ]

    ch = {
        "id": "06-two-errors",
        "num": 6,
        "nav_num": "06",
        "nav_title": "前沿 I：两种误差与秩界",
        "short": "两种误差与秩界",
        "title": "双误差主定理、秩下界与张量幂下界",
        "kicker": "第 6 章 · 前沿精读 I",
        "subtitle": "细格 Z、粗格 G、小残差 L；Theorem 1.1 的平面双误差界；Corollary 1.2 与分支求和；Theorem 2.1 的秩下界及四步证明；切秩积分为何不够。",
        "stage": "研究生 / 前沿精读",
        "duration": "150 分钟",
        "prereq": ["第 5 章的谱点、共享标签与 Δ(S)", "第 2 章的矩阵秩与 Frobenius 范数", "第 4 章的位与乘积公式（下一章直接用）"],
        "desc": "双误差分解、Theorem 1.1 与 Corollary 1.2、候选分支直和界、Theorem 2.1 秩界及四步证明、切秩反例；附 5 道例题与误差预算图。",
        "goals": [
            r"写出双误差分解并解释 \(\alpha,\beta,D_Y,\operatorname{diam}(S),\Delta(S)\)",
            r"叙述 Theorem 1.1 并说明为何误差项分为直径项与 \(\Delta(S)\log_2 3\) 常数项",
            "由张量幂推出 Corollary 1.2 与候选线乘积的每副本下界",
            "完整复述 Theorem 2.1 的秩下界证明四步，并能代入数值",
            r"用 \(U\) 与 \(D_S(d)\) 的例子说明所有切秩相同也不决定价格",
        ],
        "body": "".join(b),
        "examples": examples,
        "gate": {
            "id": "gate-06",
            "title": "进入第 6 章前：第 5 章小检查",
            "intro": "4 题检查半周长、共享标签价格、谱点公理与切秩反例；全部答对解锁下一页。",
            "questions": gate_qs,
            "pass_text": "先修检查通过：谱点、共享标签价格与半周长都已就绪，可以进入第 6 章。",
            "review_html": "<p>回看位置：<a href='05-spectral-geometry.html#spectral-points'>5.1 谱点</a>、<a href='05-spectral-geometry.html#shared-label'>5.2 共享标签</a>、<a href='05-spectral-geometry.html#mean-width'>5.3 均宽</a>、<a href='05-spectral-geometry.html#why-cuts-fail'>5.5 切秩反例</a>。</p>",
        },
    }
    return ch