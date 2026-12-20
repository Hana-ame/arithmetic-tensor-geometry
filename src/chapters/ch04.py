# -*- coding: utf-8 -*-
from components import formula, callout, figure, widget, table, source_box, checklist, pill_row
from figures import FIGURES


def build():
    b = []
    b.append(r'''
<p class="lead">第 3 章的 \(p\)-adic 绝对值只处理了有理数 \(\mathbb Q\)。这一章把它提升到<b>数域</b>：整数环、素理想、位的权重、局部绝对值和乘积公式。它们是算术张量几何的“算术”部分；第 7 章的 Adelic 比较定理就是把这些量按权重粘到一个张量上。</p>
''')

    b.append('<h2 id="number-field"><span class="h2-num">4.1</span><span>数域、次数与整数环</span></h2>')
    b.append(r'''
<p>一个<b>数域</b> \(K\) 是有理数域 \(\mathbb Q\) 的有限扩张：作为 \(\mathbb Q\)-向量空间，\(K\) 是有限维的。维数记作 \([K:\mathbb Q]\)，叫 \(K\) 的次数。三个最基本例子：</p>
<ul>
  <li>\(K=\mathbb Q\)：次数 1；</li>
  <li>\(K=\mathbb Q(i)=\{a+bi:a,b\in\mathbb Q\}\)：次数 2，基 \(\{1,i\}\)；有一个复嵌入对 \(i\mapsto i\) 与 \(i\mapsto-i\)，它们定义同一个复位；</li>
  <li>\(K=\mathbb Q(\sqrt2)=\{a+b\sqrt2:a,b\in\mathbb Q\}\)：次数 2，基 \(\{1,\sqrt2\}\)；有两个实嵌入 \(\sqrt2\mapsto\pm\sqrt2\)，定义两个实位。</li>
</ul>
<p>如果 \(\alpha\in K\) 是某个首一整系数多项式 \(x^n+c_{n-1}x^{n-1}+\cdots+c_0\in\mathbb Z[x]\) 的根，就称 \(\alpha\) 是<b>代数整数</b>。\(K\) 中全体代数整数构成一个环，叫 \(K\) 的<b>整数环</b> \(\mathcal O_K\)。两个标准事实（代数数论教材定理，本站直接使用）：</p>
<ul>
  <li>\(\mathcal O_{\mathbb Q}=\mathbb Z\)，\(\mathcal O_{\mathbb Q(i)}=\mathbb Z[i]\)；</li>
  <li>\(\mathcal O_K\) 是 Dedekind 整环：每个非零理想都能唯一分解为素理想的乘积。</li>
</ul>
<p>“唯一分解理想”弥补了整数环里元素分解可能不唯一的缺陷。第 2 章已经看到 \(\mathbb Z[i]\) 里 \(5=(2+i)(2-i)\) 分解成两个素元；换成一般数域，我们主要对理想 \((p)\) 的分解感兴趣。</p>
''')

    b.append(r'<h2 id="primes"><span class="h2-num">4.2</span><span>素理想分解：\(p\) 在 \(K\) 里怎样裂开</span></h2>')
    b.append(r'''
<p>取一个有理素数 \(p\)。把 \(p\) 生成的理想 \((p)=p\mathcal O_K\) 分解成素理想的乘积：</p>
''')
    b.append(formula(
        r"(p)=\prod_{\mathfrak p\mid p}\mathfrak p^{\,e_{\mathfrak p}},\qquad \sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=[K:\mathbb Q],\qquad f_{\mathfrak p}=\log_p\left|\mathcal O_K/\mathfrak p\right|.",
        [
            (r"p", r"有理素数：2, 3, 5, 7, …；看作 \(\mathcal O_K\) 中的元素后生成主理想 \((p)\)。"),
            (r"\mathfrak p", r"\(\mathcal O_K\) 的素理想，满足 \(\mathfrak p\mid p\)（即 \(\mathfrak p\) 出现在 \((p)\) 的分解中）。"),
            (r"e_{\mathfrak p}", r"分歧指数：素理想 \(\mathfrak p\) 在 \((p)\) 的分解中出现的次数，正整数。"),
            (r"f_{\mathfrak p}", r"剩余次数：商环 \(\mathcal O_K/\mathfrak p\) 是有限域，其元素个数为 \(p^{f_{\mathfrak p}}\)。"),
            (r"\prod", r"对所有位于 \(p\) 上方的素理想连乘；若只有一个因子，\(p\) 在该域中惰性；若有多个且指数为 1，\(p\) 分裂。"),
            (r"[K:\mathbb Q]", r"数域 \(K\) 的次数（作为 \(\mathbb Q\)-向量空间的维数）。"),
            (r"\left|\mathcal O_K/\mathfrak p\right|", r"商环的元素个数；它总是某个素数 \(p\) 的幂 \(p^{f_{\mathfrak p}}\)。"),
        ],
        label="有理素数在数域中的分解与基本恒等式", tag="A 级 · 标准代数数论"
    ))
    b.append(r'''
<p>对 \(\mathcal O_K\) 中的非零元素 \(x\)，主理想 \((x)\) 也唯一分解成素理想的乘积：\((x)=\prod_{\mathfrak p}\mathfrak p^{v_{\mathfrak p}(x)}\)，指数 \(v_{\mathfrak p}(x)\in\mathbb Z\)（分母里的素理想给负指数）。这三个数把素数 \(p\) 的行为分成三类：</p>
<ul>
  <li><b>分裂：</b>有多个素理想，每个 \(e=1\)；例如 \(\mathbb Q(i)\) 中的 5：\((5)=(2+i)(2-i)\)，两个素理想，各自 \(e=f=1\)；</li>
  <li><b>惰性：</b>只有一个素理想且 \(e=1,f>1\)；例如 \(\mathbb Q(i)\) 中的 3：\((3)\) 本身是素理想，\(f=2\)（商环是 \(\mathbb F_9\)）；</li>
  <li><b>分歧：</b>某个 \(e>1\)；例如 \(\mathbb Q(i)\) 中的 2：\((2)=(-i)(1+i)^2\)，差一个单位，\(e=2,f=1\)。</li>
</ul>
<p>用第 3 章图 13 的 \(\mathbb Z_2\) 树可以直观理解“分裂”：在 \(\mathbb Q(i)\) 中 \(2\) 被 \((1+i)^2\) 取代，相当于局部绝对值 \(|2|_v=2^{-1}\) 而 \(|1+i|_v=2^{-1/2}\)，树的分叉结构变了。</p>
''')
    b.append(figure(
        FIGURES["places_qi"](), 14,
        r"\(\mathbb Q\) 的位与 \(K=\mathbb Q(i)\) 的位对照：无穷位对应一个复位；2 上方一个分歧素理想；5 上方两个分裂素理想；3 上方一个惰性素理想。",
        r"先看左边 \(\mathbb Q\) 的四个位：\(\infty,2,5,3\)。右边按同样颜色分组：\(\infty\) 只连到一个蓝框，局部次数 2，权重 \(n_v=2/2=1\)；2 连到一个橙框 \((1+i)\)，权重 \(2/2=1\)；5 分出两个绿框 \((2\pm i)\)，每个局部次数 1、权重 \(1/2\)，两个权重相加正好 1；3 连到一个紫框 \((3)\)，局部次数 2、权重 1。",
        fid="fig-places"
    ))

    b.append(r'<h2 id="places"><span class="h2-num">4.3</span><span>位、局部域与权重 \(n_v\)</span></h2>')
    b.append(r'''
<p>粗略地说，数域 \(K\) 的一个<b>位（place）</b> \(v\) 是 \(K\) 上一种衡量“大小”的方式：或者来自一个嵌入到 \(\mathbb C\)（无穷位），或者来自一个素理想 \(\mathfrak p\)（有限位）。同一位的绝对值给出相同的拓扑。把 \(K\) 按这个绝对值补全，得到的完备局部域记作 \(K_v\)：</p>
<ul>
  <li>无穷位：若来自实嵌入，\(K_v=\mathbb R\)，局部次数 \([K_v:\mathbb Q_\infty]=1\)；若来自复嵌入对，\(K_v=\mathbb C\)，局部次数 \(2\)；</li>
  <li>有限位 \(v\mid\mathfrak p\mid p\)：\(K_v\) 是 \(p\)-adic 局部域，剩余域大小 \(p^{f_\mathfrak p}\)，局部次数 \([K_v:\mathbb Q_p]=e_{\mathfrak p}f_{\mathfrak p}\)。</li>
</ul>
<p>Adelic 论文取 \(K\) 为<b>全虚数域</b>（总是可以添上 \(i\) 做到），所以它的无穷位全是复位，处理起来最统一。给每个位乘一个权重：</p>
''')
    b.append(formula(
        r"n_v=\frac{[K_v:\mathbb Q_{v_0}]}{[K:\mathbb Q]},\qquad v\mid v_0,\qquad \sum_{v\mid v_0}n_v=1.",
        [
            (r"v", r"\(K\) 的一个位；\(v_0\) 是它下方的 \(\mathbb Q\) 的位（即 \(\infty\) 或某个素数 \(p\)）。"),
            (r"K_v", r"\(K\) 在 \(v\) 处的完备化局部域：无穷位为 \(\mathbb R\) 或 \(\mathbb C\)，有限位为 \(p\)-adic 局部域。"),
            (r"\mathbb Q_{v_0}", r"\(\mathbb Q\) 在 \(v_0\) 处的完备化：\(v_0=\infty\) 时为 \(\mathbb R\)，\(v_0=p\) 时为 \(\mathbb Q_p\)。"),
            (r"[K_v:\mathbb Q_{v_0}]", r"局部次数：\(K_v\) 作为 \(\mathbb Q_{v_0}\)-向量空间的维数；有限位时等于 \(e_{\mathfrak p}f_{\mathfrak p}\)。"),
            (r"[K:\mathbb Q]", r"数域 \(K\) 的全局次数。"),
            (r"n_v", r"位 \(v\) 的权重：局部次数除以全局次数；所有位上权重的分母都统一。"),
            (r"\sum_{v\mid v_0}n_v=1", r"对下方同一个 \(v_0\) 的所有位求和，权重恰好为 1：这使分裂出的多个位不会改变总权重。"),
        ],
        label="位的权重：把局部次数按全局次数归一化", tag="A 级 · 标准代数数论"
    ))
    b.append(r'''
<p>为什么权重和等于 1？对有限位 \(v_0=p\)，由基本恒等式 \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=[K:\mathbb Q]\)，立刻得到 \(\sum_{v\mid p}n_v=\sum e f/[K:\mathbb Q]=1\)；对无穷位，所有嵌入的局部次数之和等于 \([K:\mathbb Q]\)（每个复嵌入对贡献 2，每个实嵌入贡献 1），同理成立。</p>
''')
    b.append(table(
        [r"有理素数/位 \(v_0\)", r"\(K=\mathbb Q(i)\) 上方的位 \(v\)", r"\(e\)", r"\(f\)", r"局部次数 \([K_v:\mathbb Q_{v_0}]\)", r"权重 \(n_v\)", "行为"],
        [
            [r"\(\infty\)", r"唯一复位 \(v_\infty\)", "—", "—", "2", "1", "复嵌入对"],
            ["2", r"\((1+i)\)", "2", "1", "2", "1", "分歧"],
            ["5", r"\((2+i)\)", "1", "1", "1", r"\(1/2\)", "分裂"],
            ["5", r"\((2-i)\)", "1", "1", "1", r"\(1/2\)", "分裂"],
            ["3", r"\((3)\)", "1", "2", "2", "1", "惰性"],
        ],
        caption=r"表 4.1　\(K=\mathbb Q(i)\) 的位、局部次数与权重；每个 \(v_0\) 上方的权重和为 1"
    ))

    b.append('<h2 id="abs"><span class="h2-num">4.4</span><span>局部绝对值的归一化与乘积公式</span></h2>')
    b.append(r'''
<p>我们采用以下归一化（与 Adelic 预印本一致）：对 \(K\) 的位 \(v\)，\(|x|_v\) 是 \(K_v\) 上绝对值，它在 \(\mathbb Q\) 上与通常的 \(|\cdot|_{v_0}\) 一致。具体地：</p>
<ul>
  <li>若 \(v\mid\infty\)：在复嵌入下 \(|x|_v\) 是复数的通常模（在实嵌入下是实绝对值）；特别地 \(|i|_v=1\)；</li>
  <li>若 \(v\mid p\)：\(|p|_v=p^{-1}\)。若 \(v\) 对应素理想 \(\mathfrak p\)，分歧指数为 \(e\)，取 \(\pi_v\) 为 \(K_v\) 的素元（即 \((\pi_v)=\mathfrak p K_v\)），则 \(|\pi_v|_v=p^{-1/e}\)；更一般地 \(|x|_v=p^{-v_{\mathfrak p}(x)/e}\)，其中 \(v_{\mathfrak p}\) 是理想分解 \((x)=\prod\mathfrak p^{v_{\mathfrak p}(x)}\) 中的指数（对 \(x\in K^\times\) 允许负指数）。</li>
</ul>
<p>例如在 \(K=\mathbb Q(i)\) 中：\(|2|_v=2^{-1}\) 对 \(v\mid2\) 成立；而 \(2=-i(1+i)^2\)，所以 \(|1+i|_v^2=|2|_v=1/2\)，即 \(|1+i|_v=1/\sqrt2\)。对 \(v\mid5\)，\((1+i)\) 与 5 互素，所以 \(|1+i|_v=1\)。</p>
''')
    b.append(formula(
        r"\sum_{v\in\Omega_K}n_v\ln|x|_v=0\qquad\text{对每个 }x\in K^\times.",
        [
            (r"\Omega_K", r"数域 \(K\) 的全体位的集合：一个复位（每个共轭对）或实位，加上每个素理想对应的有限位。"),
            (r"n_v", r"位 \(v\) 的权重 \([K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\)；同一个 \(v_0\) 上方的权重和为 1。"),
            (r"x", r"\(K\) 中任意非零元素；不要求是整数。"),
            (r"|x|_v", r"归一化局部绝对值：\(|p|_v=p^{-1}\)（有限位），无穷位取通常复模/实绝对值。"),
            (r"\ln", "自然对数；用别的底数只差一个全局常数因子，等式仍成立。"),
            (r"0", "右边等于零：正负对数贡献精确抵消，这就是乘积公式。"),
        ],
        label="数域上的乘积公式", tag="A 级 · 标准代数数论"
    ))
    b.append(r'''
<p><b>为什么成立（证明骨架，不跳步）。</b>把左边的和按下方 \(v_0\in\Omega_{\mathbb Q}\) 分组。关键恒等式是：对每个位 \(v_0\) 以及每个 \(x\in K^\times\)，</p>
''')
    b.append(formula(
        r"\sum_{v\mid v_0}n_v\ln|x|_v=\frac{1}{[K:\mathbb Q]}\ln\left|N_{K/\mathbb Q}(x)\right|_{v_0}.",
        [
            (r"v\mid v_0", r"对所有位于有理位 \(v_0\) 上方的 \(K\) 的位求和。"),
            (r"N_{K/\mathbb Q}(x)", r"域范数：把 \(x\) 乘以它在所有 \(\mathbb Q\)-嵌入下的像，结果是有理数；也可由理想范数计算。"),
            (r"|N_{K/\mathbb Q}(x)|_{v_0}", r"有理数 \(N_{K/\mathbb Q}(x)\) 在有理位 \(v_0\) 处的绝对值（通常绝对值或 \(p\)-adic 绝对值）。"),
            (r"[K:\mathbb Q]", "数域次数；除以它把局部次数的权重归一化。"),
        ],
        label="局部贡献打包成有理数范数", tag="A 级 · 标准代数数论"
    ))
    b.append(r'''
<p>这个恒等式来自范数在完备化下的乘积分解：在无穷位，\(\prod_{v\mid\infty}|x|_v^{n_v}=|N_{K/\mathbb Q}(x)|_\infty^{1/[K:\mathbb Q]}\)；在有限位，范数的 \(p\)-adic 指数等于 \(\sum_{v\mid p}v_{\mathfrak p}(x)f_{\mathfrak p}\)，乘上权重后同样得到右边。于是全体的和等于 \(\sum_{v_0\in\Omega_{\mathbb Q}}\ln|N(x)|_{v_0}/[K:\mathbb Q]\)。而对 \(\mathbb Q\) 中的非零有理数 \(y\)，把 \(y\) 分解成素数幂，各素数位的贡献恰好抵消掉通常绝对值，得到 \(\sum_{v_0}\ln|y|_{v_0}=0\)。因此全体和为零。</p>
''')
    b.append(figure(
        FIGURES["norm_product_formula"](), 15,
        r"数域乘积公式的证明骨架：对 \(x\in K^\times\)，按 \(v_0=\infty,p,q,\dots\) 分组，每组贡献 \(n_v\ln|x|_v\) 打包成 \(1/[K:\mathbb Q]\ln|N(x)|_{v_0}\)，再用 \(\mathbb Q\) 的乘积公式得到 0。",
        r"从下往上读：底部的 \(x\) 是 \(K\) 的非零元素；中间三个青框分别对应无穷位、素数 \(p\) 位、素数 \(q\) 位；每个框里左边是加权局部和，右边是打包后的有理数范数绝对值；顶行说明把所有框加起来用 \(\mathbb Q\) 的乘积公式归零。",
        fid="fig-normflow"
    ))
    b.append(figure(
        FIGURES["product_formula"](), 16,
        r"有理数 \(x=12/5\) 的乘积公式柱状图：无穷位贡献 \(\ln(12/5)\approx+0.875\)，2 位 \(-1.386\)，3 位 \(-1.099\)，5 位 \(+1.609\)，四者之和为 0。",
        r"零线以上是正贡献（\(|x|_v>1\)），以下是负贡献（\(|x|_v<1\)）。每根柱子下方写着局部绝对值：\(\infty\) 位是 \(12/5\)，2 位是 \(1/4\)，3 位是 \(1/3\)，5 位是 \(5\)。注意 \(v_5=-1\) 使 \(|x|_5=5>1\)，所以分母里的素因子在 5 位给出正对数，而不是负。",
        fid="fig-prodformula"
    ))
    b.append(widget(
        "互动：输入任意有理数验证乘积公式",
        "自动质因数分解并计算各位的对数贡献之和",
        """<div class="widget-controls">
          <label>分子 <input id="pf-num" type="number" min="1" max="1000000000000" value="12"></label>
          <label>分母 <input id="pf-den" type="number" min="1" max="1000000000000" value="5"></label>
          <button id="pf-run" class="btn btn-primary" type="button">计算各位贡献</button>
        </div>
        <div id="pf-bars" class="pf-bars"></div>
        <div id="pf-result" class="pf-result"></div>""",
        wid="productFormulaWidget"
    ))

    b.append('<h2 id="height"><span class="h2-num">4.5</span><span>张量的高度：把各处的系数范数加权相加</span></h2>')
    b.append(r'''
<p>乘积公式只对单个非零元素成立。对一个张量（系数数组）\(T=(T_{\mathbf i})\)，我们同时看它每个位下的系数大小。预印本里的定义是：</p>
''')
    b.append(formula(
        r"F_v(T)=\begin{cases}\left(\sum_{\mathbf i}|T_{\mathbf i}|_v^2\right)^{1/2},&v\mid\infty,\\ \max_{\mathbf i}|T_{\mathbf i}|_v,&v\nmid\infty,\end{cases}\qquad h_F(T)=\sum_{v\in\Omega_K}n_v\ln F_v(T).",
        [
            (r"T", r"系数在数域 \(K\) 中的有限数组（张量）；\(\mathbf i\) 遍历所有系数位置。"),
            (r"T_{\mathbf i}", r"张量在位置 \(\mathbf i\) 的系数，是 \(K\) 中的元素。"),
            (r"F_v(T)", r"位 \(v\) 处的系数范数：无穷位取系数绝对值的欧氏范数，有限位取最大模范数（max norm）。"),
            (r"v\mid\infty", "无穷位：实嵌入时取通常绝对值，复嵌入时取复模。"),
            (r"v\nmid\infty", "有限位（对应素理想）：用归一化绝对值的最大范数。"),
            (r"h_F(T)", r"张量的对数高度：各位的 \(\ln F_v(T)\) 按权重 \(n_v\) 加权求和，使用自然对数。"),
            (r"n_v", r"位权重 \([K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\)，同一个 \(v_0\) 上方的权重和为 1。"),
        ],
        label="Adelic 论文中张量的系数范数与高度", tag="A 级定义 · 预印本采用"
    ))
    b.append(callout(
        r"重要区分：这里的 \(h_F\) 不是标量的通常高度",
        r"在大多数数论教材里，对数高度写成 \(\sum_v n_v\ln\max(1,|x|_v)\)，对有理数 \(x=2\) 给出 \(\ln2>0\)。但 Adelic 预印本中的 \(h_F\) 是把每处的<b>系数范数</b>直接加权相加；对非零标量 \(c\)，<b>所有 \(F_v(c)=|c|_v\)，乘积公式使 \(h_F(c)=0\)</b>。对一般的系数数组，无穷位用欧氏范数、有限位用最大范数；本站把它作为加权对数高度使用，不把“非负”当作定理或证明依据。第 7 章引用 Theorem A.1 时，\(\lambda h_F(T)\) 指的就是这里的 \(h_F\)，不要与教材里的标量高度混用。",
        "warning"
    ))
    b.append(callout(
        "本原整数数组的捷径公式",
        r"当 \(K=\mathbb Q\) 且 \(T\) 的全部系数都是整数、最大公因数为 \(1\)（即<b>本原整数数组</b>）时，对每个素数 \(p\) 都至少有一个系数不被 \(p\) 整除，因此所有有限位都满足 \(F_p(T)=\max_{\mathbf i}|T_{\mathbf i}|_p=1\)，有限位对数项全部归零，张量高度立即化简为 \(h_F(T)=\ln\|T\|_F\)。",
        "note"
    ))
    b.append(r'''
<p><b>手算两个例子。</b>在 \(K=\mathbb Q(i)\) 中取 \(c=2\)：</p>
<ul>
  <li>无穷位：\(|2|_\infty=2\)，权重 1，贡献 \(\ln2\)；</li>
  <li>2 上方唯一的位 \(v\mid2\)：\(|2|_v=2^{-1}\)，权重 1，贡献 \(\ln(1/2)=-\ln2\)；</li>
  <li>其余所有有限位：\(|2|_v=1\)，贡献 0。</li>
</ul>
<p>于是 \(h_F(2)=\ln2-\ln2=0\)，与“标量高度为 0”的结论一致。再取数组 \(T=\mathrm{diag}(1,2)\)（矩阵两个对角元为 \(1,2\)）：无穷位欧氏范数 \(F_\infty(T)=\sqrt{1^2+2^2}=\sqrt5\)；有限位最大范数至多 1（在 \(v\mid2\) 处 \(\max(1,|2|_v)=1\)），所以 \(h_F(T)=\ln\sqrt5=\tfrac12\ln5>0\)。可见 \(h_F\) 衡量的是“数组在多处同时不能都缩成 1 的净增长”。</p>
''')

    b.append('<h2 id="summary"><span class="h2-num">4.6</span><span>本章小结与下一步</span></h2>')
    b.append(checklist(
        "离开本章前，请能独立完成",
        [
            r"对 \(K=\mathbb Q(i)\) 与 \(p=2,5,3\) 写出 \((p)\) 的素理想分解、\(e,f\)、局部次数与权重 \(n_v\)。",
            r"解释为什么每个有理位 \(v_0\) 上方的权重和等于 1。",
            r"写出归一化 \(|p|_v=p^{-1}\)，并在 \(\mathbb Q(i)\) 中计算 \(|1+i|_v\)、\(|5|_v\)。",
            r"用范数恒等式推导数域乘积公式；验证 \(x=1+i\) 与 \(x=5\) 的加权对数和为 0。",
            r"区分 Adelic 预印本的 \(h_F(T)\) 与教材里带 \(\max(1,|x|_v)\) 的标量高度。",
        ]
    ))
    b.append(r'''
<p>在进入第 5 章之前，插入了一个独立专题 <a href="04a-gaussian-primes.html">4A 高斯素数</a>：它把本章反复使用的 \(\mathbb Q(i)\) 落到元素层面，完整证明 \(\mathbb Z[i]\) 的欧几里得除法与唯一分解、两平方和定理和高斯素数三族分类，并分解 \(2,5,13,65\)。读完专题后再进入下一章：2026-11-24 预印本与《Arithmetic tensor geometry》第一部分，把张量放在欧氏平面上，定义共享标签 \(D_I(d)\)、谱点 \(\varphi\)、谱泛函 \(H\)、归一化均宽 \(W(S)\)，证明平面上的半周长公式，并计算乘积张量的价格 \(w(Y)\)。第 4 章的权重与高度会在第 7 章与局部泛函 \(P_v\) 汇合。</p>
''')

    examples = [
        {
            "title": r"\(K=\mathbb Q(i)\) 的素理想分解与权重",
            "level": "核心 · 代数数论",
            "q": r"<p>对 \(K=\mathbb Q(i)\) 与 \(p=2,5,3\)，分别写出 \((p)\) 的分解、素理想个数 \(g\)、\(e,f\)、局部次数 \(e f\)、每个位的权重 \(n_v\)，并验证每个 \(p\) 上方的权重和为 1。</p>",
            "hint": r"用第 2 章的高斯整数分解：\(2=-i(1+i)^2\)，\(5=(2+i)(2-i)\)，\(3\) 惰性。基本恒等式 \(e_1f_1+\cdots+e_gf_g=[K:\mathbb Q]=2\)。",
            "a": r"<p><b>参考答案：</b></p><ul><li><b>\(p=2\)：</b>\((2)=(-i)(1+i)^2\)，单位 \(-i\) 不影响理想，故 \((2)=(1+i)^2\)。素理想个数 \(g=1\)，\(e=2\)，\(f=1\)（剩余域 \(\mathbb Z[i]/(1+i)\cong\mathbb F_2\)）。局部次数 \(ef=2\)，权重 \(n_v=2/2=1\)。权重和 \(=1\)。</li><li><b>\(p=5\)：</b>\((5)=(2+i)(2-i)\)。两个不同的素理想，\(g=2\)，每个 \(e=1,f=1\)，局部次数 1，权重 \(n_v=1/2\)。权重和 \(1/2+1/2=1\)。</li><li><b>\(p=3\)：</b>3 在 \(\mathbb Z[i]\) 中惰性，\((3)\) 本身是素理想。\(g=1,e=1,f=2\)（商环 \(\mathbb Z[i]/(3)\cong\mathbb F_3[i]\) 有 9 个元素），局部次数 2，权重 \(n_v=2/2=1\)。权重和 1。</li></ul><p>三者都满足基本恒等式 \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=[K:\mathbb Q]=2\)（其中 \(p=5\) 有 \(g=2\) 个素理想，\(1\cdot1+1\cdot1=2\)），也满足权重和公式。</p>",
        },
        {
            "title": r"验证 \(x=1+i\) 的乘积公式",
            "level": "核心 · 乘积公式",
            "q": r"<p>在 \(K=\mathbb Q(i)\) 中取 \(x=1+i\)。</p><ol><li>求无穷位绝对值 \(|x|_\infty\) 与权重；</li><li>求 2 上方位的 \(|x|_v\) 与权重；</li><li>求其他所有位的绝对值；</li><li>验证 \(\sum_v n_v\ln|x|_v=0\)。</li></ol>",
            "hint": r"\(|1+i|=\sqrt2\)；\(2=-i(1+i)^2\)，\(|2|_v=2^{-1}\)，所以 \(|1+i|_v^2=1/2\)；\(1+i\) 的范数是 2。",
            "a": r"<p><b>参考答案：</b></p><ol><li>无穷位（唯一复位）权重 \(n_\infty=1\)，\(|1+i|_\infty=\sqrt{1^2+1^2}=\sqrt2\)。</li><li>2 上方唯一素理想 \((1+i)\)，权重 \(n_v=1\)。由 \(|1+i|_v^2=|(1+i)^2|_v=|2|_v=1/2\)，得 \(|1+i|_v=1/\sqrt2\)。</li><li>对所有其他有限位 \(w\)（如 5 上方的位），\(v_{\mathfrak p}(1+i)=0\)，所以 \(|1+i|_w=1\)，\(\ln=0\)。</li><li>加权和 \(=1\cdot\ln\sqrt2+1\cdot\ln(1/\sqrt2)=\ln(\sqrt2/\sqrt2)=0\)。</li></ol>",
        },
        {
            "title": r"验证 \(x=2/5\) 的乘积公式与范数",
            "level": "核心 · 乘积公式",
            "q": r"<p>在 \(K=\mathbb Q(i)\) 中取 \(x=2/5\)。</p><ol><li>求无穷位贡献；</li><li>求 2 上方位的贡献；</li><li>求 5 上方两位的贡献；</li><li>求 \(N_{K/\mathbb Q}(x)\)，并用范数恒等式核对总和。</li></ol>",
            "hint": r"\(N_{\mathbb Q(i)/\mathbb Q}(2/5)=(2/5)^2=4/25\)。在 2 的位，\(|2|_v=1/2\)，\(|5|_v=1\)；在 5 的位，\(|2|_v=1\)，\(|5|_v=1/5\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>无穷位权重 1，\(|2/5|_\infty=2/5\)，贡献 \(\ln(2/5)\)。</li><li>2 上方唯一素理想 \((1+i)\) 权重 1。\(|2/5|_v=|2|_v/|5|_v=(1/2)/1=1/2\)，贡献 \(\ln(1/2)\)。</li><li>5 上方两个素理想 \((2\pm i)\)，各权重 \(1/2\)。\(|5|_v=1/5\)，\(|2|_v=1\)，所以 \(|2/5|_v=1/(1/5)=5\)。两处总贡献 \(2\cdot\frac12\ln5=\ln5\)。</li><li>总和 \(\ln(2/5)+\ln(1/2)+\ln5=\ln\big(\frac25\cdot\frac12\cdot5\big)=\ln1=0\)。范数 \(N_{K/\mathbb Q}(2/5)=(2/5)^2=4/25\)；在无穷位打包为 \(\ln(2/5)\)，在有限位打包后也为 \(-\ln(2/5)\)，总为零。</li></ol>",
        },
        {
            "title": r"标量高度 \(h_F(c)\) 与数组高度 \(h_F(T)\)",
            "level": "进阶 · 高度",
            "q": r"<p>在 \(K=\mathbb Q(i)\) 中：</p><ol><li>计算标量 \(c=2\) 的 \(h_F(c)\)；</li><li>计算数组 \(T=\mathrm{diag}(1,2)\) 的 \(h_F(T)\)；</li><li>比较这两个数，说明为什么预印本的“高度”与教材里的标量高度不同。</li></ol>",
            "hint": r"标量 \(F_v(c)=|c|_v\)；数组在无穷位用欧氏范数，有限位用最大范数。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(F_\infty(2)=2\)，\(\ln= \ln2\)，权重 1；在 \(v\mid2\) 处 \(F_v(2)=|2|_v=1/2\)，\(\ln=-\ln2\)，权重 1；其余位 \(F_v=1\)。所以 \(h_F(2)=\ln2-\ln2=0\)。</li><li>无穷位：系数为 1 与 2，欧氏范数 \(F_\infty(T)=\sqrt{1+4}=\sqrt5\)，贡献 \(\ln\sqrt5=\frac12\ln5\)。有限位：最大范数 \(F_v(T)=\max(1,|2|_v)\)；对 \(v\mid2\)，\(|2|_v=1/2<1\)，故 \(F_v=1\)；其他位也为 1。所以有限位贡献全为 0，\(h_F(T)=\frac12\ln5>0\)。</li><li>预印本的 \(h_F(T)=\sum n_v\ln F_v(T)\) 对标量直接退化为乘积公式，所以恒为 0；对数组，在本题这个具体张量上无穷位贡献为正、有限位贡献为 0，故 \(h_F(T)>0\)。一般张量按上述加权定义计算；本站不把非负性当作性质使用。教材中常见的标量高度是 \(\sum n_v\ln\max(1,|x|_v)\)，它对 \(x=2\) 给出 \(\ln2\)，与这里的 \(h_F(2)=0\) 不是同一个函数。第 7 章引用 \(\lambda h_F(T)\) 时，务必采用本页定义。</li></ol>",
        },
    ]

    gate_qs = [
        {
            "q": r"若 \(\dim U=3\)、\(\dim V=4\)，则 \(\dim(U\otimes V)\) 等于多少？",
            "options": ["7", "12", "24", "81"],
            "answer": 1,
            "why": r"张量积空间的维数是维数之积：\(3\times4=12\)。",
            "review": "回看第 3 章 3.1 与图 11。",
        },
        {
            "q": r"在 Bob 的局部映射 \(\beta(e_i\otimes e_j)=\delta_{ij}e_i\) 下，\(\beta(e_2\otimes e_2)\) 等于什么？",
            "options": ["0", r"\(e_2\)", r"\(e_1\)", r"\(e_2\otimes e_2\)"],
            "answer": 1,
            "why": r"\(i=j=2\) 时 \(\delta_{22}=1\)，所以输出 \(e_2\)。",
            "review": "回看第 3 章 3.3 的 Bob 映射。",
        },
        {
            "q": r"在通常的 3-adic 绝对值下，\(|72|_3\) 等于多少？",
            "options": [r"\(1/9\)", "1", "3", "9"],
            "answer": 0,
            "why": r"\(72=2^3\cdot3^2\)，所以 \(v_3(72)=2\)，\(|72|_3=3^{-2}=1/9\)。",
            "review": r"回看第 3 章 3.4 的 \(p\)-adic 绝对值定义。",
        },
        {
            "q": "四个等概率结果的香农熵（以 2 为底）是多少比特？",
            "options": ["1", "2", "4", "8"],
            "answer": 1,
            "why": r"\(-4\cdot\frac14\log_2\frac14=-\log_2(1/4)=2\) 比特。",
            "review": "回看第 3 章 3.5 的熵公式。",
        },
    ]

    ch = {
        "id": "04-algebra-numbertheory",
        "num": 4,
        "nav_num": "04",
        "nav_title": "大学高年级：数域与乘积公式",
        "short": "数域与乘积公式",
        "title": "数域、素理想、位、权重、乘积公式与高度",
        "kicker": "第 4 章 · 基础阶梯 IV",
        "subtitle": "把 p-adic 绝对值放进数域：素理想分解、位的局部次数与权重、归一化绝对值、乘积公式的范数证明，以及 Adelic 预印本所用的张量高度。",
        "stage": "大学高年级",
        "duration": "100 分钟",
        "prereq": ["第 3 章的 p-adic 绝对值与张量", "知道群、环、域与理想的基本定义"],
        "desc": "数域与整数环、素理想分解、位的权重、局部绝对值归一化、数域乘积公式与张量高度 h_F；以 Q(i) 为例逐步计算，附 4 道例题。",
        "goals": [
            r"写出 \(\mathbb Q(i)\) 中 \(p=2,5,3\) 的素理想分解、\(e,f\) 与局部次数",
            r"解释并计算位的权重 \(n_v\)，验证每个有理位上权重和为 1",
            r"使用归一化 \(|p|_v=p^{-1}\) 计算局部绝对值",
            "用范数恒等式推导数域乘积公式",
            r"区分 Adelic 预印本的 \(h_F(T)\) 与教材中的标量高度",
        ],
        "body": "".join(b),
        "examples": examples,
        "gate": {
            "id": "gate-04",
            "title": "进入第 4 章前：第 3 章小检查",
            "intro": "4 题检查张量积维数、Bob 局部映射、p-adic 绝对值与熵；通过后解锁下一页。",
            "questions": gate_qs,
            "pass_text": "先修检查通过：张量积、局部映射与 p-adic 绝对值已经就绪，可以进入第 4 章。",
            "review_html": "<p>回看位置：<a href='03-undergrad.html#tensor-product'>3.1 张量积</a>、<a href='03-undergrad.html#bob'>3.3 Bob 映射</a>、<a href='03-undergrad.html#padic'>3.4 p-adic 绝对值</a>、<a href='03-undergrad.html#entropy'>3.5 熵</a>。</p>",
        },
    }
    return ch