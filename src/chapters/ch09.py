# -*- coding: utf-8 -*-
from components import formula, callout, table, checklist, pill_row
from figures import FIGURES


def build():
    b = []
    b.append(r'''
<p class="lead">这一章不再引入新概念，而是验收：先给出从导论到前沿的十个阶段的“不跳步自检表”（含 4A 高斯素数专题），再用 8 道跨章综合题把概念、计算、证明与证据判断串起来。每题都有提示与完整参考答案；建议先遮住答案独立完成，再回看对应章节。</p>
''')

    b.append('<h2 id="route-check"><span class="h2-num">9.1</span><span>十阶段自检表：每一步学完应该能做什么</span></h2>')
    b.append(r'''
<p>下面的表对应第 0–8 章（含 4A 专题）。若某一行的“通过标准”无法做到，先回到该章复习，不要直接进入下一行；下一章只给符号索引，不能再补概念。</p>
''')
    b.append(table(
        ["阶段（章）", "没有跳步的通过标准", "对应公式 / 例题"],
        [
            ["0 导论", "能说出五份文献（四篇预印本与一篇综述）各是什么、证据 A/B/C/D 的差别，不把预印本称作“已确立学科”", "第 0 章 2 道例题"],
            ["1 小学", "能用“站点—标签—线”语言描述共享标签，会算半周长与比特数", r"\(H(D_I(d))=\Delta(I)\log_2 d\)；第 1 章 5 道例题"],
            ["2 高中", "会算向量内积、范数、投影宽度；会看矩阵秩与张量网络图", r"\(|\langle u,v\rangle|\le\|u\|\,\|v\|\)；第 2 章 5 道例题"],
            ["3 本科", r"区分简单张量与带位置张量；会算 \(p\)-adic 绝对值与超度量距离", r"\(|p|_p=p^{-1}\)；第 3 章 5 道例题"],
            ["4 数论", r"会算数域位权重 \(n_v\)、局部绝对值、乘积公式与高度 \(h_F(T)\)", r"\(\sum_v n_v\ln|x|_v=0\)；第 4 章 4 道例题"],
            ["4A 高斯素数", r"会证 \(\mathbb Z[i]\) 的欧几里得除法与唯一分解；分类三族高斯素数并分解 \(65\)", r"\(65=(2+i)(2-i)(3+2i)(3-2i)\)；第 4A 章 6 道例题"],
            ["5 谱几何", "叙述谱点四公理；证明直和界与半周长定理；解释为何切秩不够", r"\(W(S)=\frac12\int_0^\pi w_S(\theta)d\theta\)；第 5 章 5 道例题"],
            ["6 双误差", "写出 Theorem 1.1 与 Theorem 2.1 的完整假设和界，会代入数值算误差预算", r"\((1-\alpha-\beta)(\mathcal P(Y)-\mathcal P(Z))\le(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y+\Delta(S)\log_2 3\)；第 6 章 5 道例题"],
            ["7 Adelic", r"写出 Theorem A.1 的间隙形式；会算标量与 \(\operatorname{diag}(1,p^m)\) 的局部间隙；写出 Smith 因子不等式", r"\(\sum_v n_v\mathbb Eg_v\le\lambda h_F(T)\)；第 7 章 5 道例题"],
            ["8 前沿", "说出四部分论文结构、CAT(0) 含义、域迹分解与术语边界", "第 8 章 4 道例题"],
        ],
        caption="表 9.1　不跳步自检表（每一行都是下一行的先修）"
    ))
    b.append(callout(
        "怎样使用本章",
        "综合题按难度分两组：A 组 1–4 题偏计算与直接证明，覆盖第 1–6 章（第 3 题同时用到 4A 的高斯整数分解）；B 组 5–8 题偏进阶推导与证据判断，覆盖第 6–8 章。每题时间建议 8–15 分钟；参考答案里保留中间步骤，不省略关键代入。",
        "note"
    ))

    b.append('<h2 id="examples-a"><span class="h2-num">9.2</span><span>A 组：跨章计算与直接证明（1–4 题）</span></h2>')

    examples = [
        {
            "title": "A1 · 线段与三角形的共享标签价格（第 1、5 章）",
            "level": "基础 · 价格计算",
            "q": r"<p>(1) 线段长 \(L=\frac32\)，站点集只有两个端点，标签取 \(d=8\) 个值；求共享标签 \(D_S(8)\) 的价格。</p><p>(2) 等边三角形边长为 2，标签取 \(d=4\) 个值；求 \(D_S(4)\) 的价格。</p><p>(3) 若三角形换成边长为 1 的单位等边三角形，标签取 \(d=8\)，价格是多少？</p>",
            "hint": r"共享标签 \(D_S(d)\) 的价格为 \(H(D_S(d))=\Delta(S)\log_2 d\)，其中 \(\Delta(S)\) 是凸包半周长；线段的半周长就是长度。",
            "a": r"<p><b>参考答案：</b></p><ol><li>线段半周长 \(\Delta(S)=\frac12(2\cdot\frac32)=\frac32\)，\(\log_2 8=3\)，所以价格 \(=\frac32\times3=\frac92=4.5\)。</li><li>等边三角形边长 2，周长 \(=6\)，半周长 \(\Delta(S)=3\)；\(\log_2 4=2\)，所以价格 \(=3\times2=6\)。</li><li>单位等边三角形周长 \(=3\)，半周长 \(\Delta(S)=\frac32\)；\(\log_2 8=3\)，所以价格 \(=\frac32\times3=\frac92=4.5\)。</li></ol><p>第 (1)(3) 问价格相同并非巧合：两者的半周长都是 \(\frac32\)、标签比特数都是 3，而价格只由半周长与比特数决定。</p>",
        },
        {
            "title": "A2 · 用归一化均宽积分验证单位正方形的半周长（第 2、5 章）",
            "level": "基础 · 积分与几何",
            "q": r"<p>设 \(Q=[0,1]^2\) 是边长为 1 的正方形。</p><ol><li>写出方向 \(\theta\in[0,\pi]\) 上 \(Q\) 的投影宽度 \(w_Q(\theta)\)；</li><li>用 \(W(Q)=\frac12\int_0^\pi w_Q(\theta)\,d\theta\) 直接计算 \(W(Q)\)；</li><li>验证它与半周长公式 \(\Delta(Q)=2\) 一致，并算 \(D_Q(8)\) 的价格。</li></ol>",
            "hint": r"单位正方形在方向 \((\cos\theta,\sin\theta)\) 上的投影长度是 \(|\cos\theta|+|\sin\theta|\)；在 \([0,\pi]\) 上分四段去绝对值，或直接用对称性：\(\int_0^\pi|\cos\theta|d\theta=2\)，\(\int_0^\pi|\sin\theta|d\theta=2\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(w_Q(\theta)=|\cos\theta|+|\sin\theta|\)（正方形沿方向的最大值减最小值，等于两个坐标方向贡献之和）。</li><li>\(\int_0^\pi|\cos\theta|\,d\theta=\int_0^\pi|\sin\theta|\,d\theta=2\)，所以 \(\int_0^\pi w_Q(\theta)d\theta=4\)，\(W(Q)=\frac12\times4=2\)。</li><li>正方形周长 4，半周长 \(\Delta(Q)=\frac12\times4=2\)，与积分结果一致。\(H(D_Q(8))=\Delta(Q)\log_2 8=2\times3=6\)。</li></ol>",
        },
        {
            "title": r"A3 · \(\mathbb Q(i)\) 中的乘积公式与超度量距离（第 3、4 章与 4A 专题）",
            "level": "中等 · 数论计算",
            "q": r"<p>取高斯整数 \(x=3+4i\in\mathbb Q(i)\)，其中 \(i^2=-1\)。</p><ol><li>写出 \(\mathbb Q(i)\) 的唯一复无穷位（对应共轭嵌入对 \(\{\sigma_1,\sigma_2\}\)）及其权重，并计算 \(x\) 的局部绝对值；</li><li>分解 \(x=(2+i)^2\) 与 \(5=(2+i)(2-i)\)，说明素数 5 在 \(\mathbb Z[i]\) 中的两个素理想因子及 \(e,f\)；</li><li>验证乘积公式：无穷位与 \(v\mid5\) 的有限位贡献之和为 0；</li><li>计算 \(x\) 在素理想 \(v=(2+i)\) 处的 \(p\)-adic 距离 \(d_v(x,0)=|x|_v\) 与赋值。注意与第 4 章符号统一：有限位归一化 \(|5|_v=5^{-1}\)。</li></ol>",
            "hint": r"\(\mathbb Q(i)\) 是全虚二次域，两个复嵌入互为共轭，它们只定义一个复无穷位 \(v_\infty\)，局部次数 \(2\)，权重 \(n_{v_\infty}=2/2=1\)；有限位权重为 \(e_{\mathfrak p}f_{\mathfrak p}/[K:\mathbb Q]\)（5 分裂，故 \(e=f=1\)，\(n_v=1/2\)）；\(|3+4i|^2=25\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>无穷位是唯一复无穷位 \(v_\infty\)，对应共轭嵌入对 \(\{\sigma_1,\sigma_2\}\)（\(\sigma_1(x)=3+4i\)，\(\sigma_2(x)=3-4i\)）；局部次数 \([K_{v_\infty}:\mathbb R]=2\)，权重 \(n_{v_\infty}=2/2=1\)。局部绝对值 \(|x|_{v_\infty}=|\sigma_1(x)|=\sqrt{3^2+4^2}=5\)（与 \(|\sigma_2(x)|=|3-4i|=5\) 相同）。无穷位贡献：\(1\cdot\ln5=\ln5\)。</li><li>\(5=(2+i)(2-i)\) 在 \(\mathbb Z[i]\) 中分解为两个不同素元；两者都满足 \(e=1,f=1\)，对应素理想 \((2+i)\)、\((2-i)\)。又 \(x=(2+i)^2\)，所以 \(x\) 只被 \((2+i)\) 整除，赋值 \(v_{(2+i)}(x)=2\)，\(v_{(2-i)}(x)=0\)。</li><li>有限位归一化 \(|2+i|_v=5^{-1}\)；在 \(v=(2+i)\) 的权重 \(n_v=ef/[K:\mathbb Q]=1/2\)，贡献为 \(n_v\ln|x|_v=\frac12\cdot\ln(5^{-2})=-\ln5\)；在 \((2-i)\) 贡献为 \(0\)；其他有限位为 \(0\)。总和 \(\ln5-\ln5=0\)，乘积公式成立。</li><li>赋值 \(v_{(2+i)}(x)=2\)；局部绝对值 \(|x|_v=5^{-2}=\frac1{25}\)；\(p\)-adic 距离 \(d_v(x,0)=5^{-2}\)。在另一个素理想 \((2-i)\) 处 \(|x|_v=1\)，距离 \(1\)。</li></ol><p>提醒：不同教材对有限位归一化可差一个幂，但本站与预印本统一取 \(|p|_v=p^{-1}\) 并配权重 \(n_v\)；只要权重与绝对值配套，乘积公式形式不变。</p>",
        },
        {
            "title": "A4 · 用谱点公理证明直和界（第 5 章）",
            "level": "中等 · 短证明",
            "q": r"<p>设 \(S\) 是固定站点集，\(T_1,\dots,T_m\) 是同一格式上的非零张量，\(H=\delta(S)\log_2\varphi\) 是价格。</p><ol><li>写出谱点的直和乘法公理；</li><li>由此证明 \(H(\bigoplus_{j=1}^m T_j)\le\max_{1\le j\le m}H(T_j)+\delta(S)\log_2 m\)；</li><li>说明等号何时成立（给出一种充分条件）。</li></ol>",
            "hint": r"\(\varphi(T\oplus U)=\varphi(T)+\varphi(U)\)；对正数 \(a_j\)，有 \(\sum_{j=1}^m a_j\le m\max_j a_j\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>谱点公理：\(\varphi(0)=0\)，\(\varphi(T\oplus U)=\varphi(T)+\varphi(U)\)，\(\varphi(T\otimes U)=\varphi(T)\varphi(U)\)，非零简单张量取值 1，且 \(1\le\varphi(T)\le\operatorname{rank}(T)\)。</li><li>反复用加法公理得 \(\varphi(\bigoplus_{j=1}^m T_j)=\sum_{j=1}^m\varphi(T_j)\)。令 \(a_j=\varphi(T_j)>0\)，则 \(\sum_j a_j\le m\max_j a_j\)。取 \(\log_2\) 得 \(\log_2(\sum_j a_j)\le\log_2(\max_j a_j)+\log_2 m=\max_j\log_2 a_j+\log_2 m\)。两边乘 \(\delta(S)>0\) 即得 \(H(\bigoplus_j T_j)=\delta(S)\log_2(\sum_j\varphi(T_j))\le\max_j H(T_j)+\delta(S)\log_2 m\)。</li><li>若所有 \(\varphi(T_j)\) 相等（例如所有 \(T_j\) 是同构的简单张量或相互等价的共享标签），则 \(\sum_j a_j=m\max_j a_j\)，等号成立。更一般地，等号当且仅当所有非零 \(a_j\) 相等。</li></ol>",
        },
    ]

    from components import example
    for i, ex in enumerate(examples[:4], start=1):
        b.append(example(
            f"9.{i}", ex["title"], ex["level"], ex["q"], ex.get("hint", ""), ex["a"],
            f"09-exam-ex{i}"
        ))

    b.append('<h2 id="examples-b"><span class="h2-num">9.3</span><span>B 组：进阶推导、数值代入与证据判断（5–8 题）</span></h2>')
    examples += [
        {
            "title": "B5 · Theorem 2.1 代入：误差如何把秩下界从 6 拉回 6（第 6 章）",
            "level": "进阶 · 秩界计算",
            "q": r"<p>设 \(Y\) 是三点共享标签 \(D_S(9)\)，固定割 \(A\mid BC\) 的切秩 \(r=9\)。已知 \(Y=Z+G+E\)，其中 \(Z\in 2^{-b}\mathbb Z\) 逐元素，\(G\in 2^q\mathbb Z\) 逐元素，\(\|E\|_F\le\epsilon\|Y\|_F\)。取 \(b=1,\ q=2,\ \epsilon=0.1\)。</p><ol><li>写出 Theorem 2.1 的秩下界公式；</li><li>代入数值计算 \(R=\operatorname{rank}(\operatorname{flat}(Z))\) 的下界，并取整数；</li><li>与无误差情形 \(\epsilon=0\) 比较，解释为什么结果相同；</li><li>若不取整，下界 \(5.529\) 说明 \(R\ge6\) 的推理中哪一步不能省？</li></ol>",
            "hint": r"\(\epsilon^2=0.01\)，\(\sqrt{1-\epsilon^2}=\sqrt{0.99}\)；注意先用 \(s\ge(1-\epsilon^2)r\)，再乘 \(\big(q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})\big)/(q+b)\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(R\ge(1-\epsilon^2)r\cdot\dfrac{q-\log_2\left(1+\epsilon/\sqrt{1-\epsilon^2}\right)}{q+b}\)。</li><li>\(s\ge(1-0.01)\times9=8.91\)；\(\epsilon/\sqrt{1-\epsilon^2}=0.1/\sqrt{0.99}\approx0.100504\)；\(\log_2(1.100504)\approx0.13817\)；\(\frac{2-0.13817}{2+1}=\frac{1.86183}{3}\approx0.62061\)；下界 \(\approx8.91\times0.62061\approx5.5296\)。因为秩 \(R\) 是整数且 \(R\ge5.5296\)，所以 \(R\ge6\)。</li><li>当 \(\epsilon=0\) 时，\(s\ge9\)，对数项 \(\log_2 1=0\)，下界 \(=9\times\frac{2}{3}=6\)。有 \(0.1\) 的相对误差时下界降到 \(5.53\)，但向上取整后仍为 6，所以在本组参数下整数秩下界不变。</li><li>必须使用“\(R\) 是整数”做向上取整。若不取整，\(R\ge5.5296\) 本身只说明秩至少大于 \(5.52\)，严格的整数结论来自 \(R\in\mathbb Z\)。</li></ol>",
        },
        {
            "title": r"B6 · Smith 因子不等式数值验证：\(\operatorname{diag}(1,3,9,27)\)（第 7 章）",
            "level": "进阶 · 数论不等式",
            "q": r"<p>取 \(T=\operatorname{diag}(1,3,9,27)\)，距离为 1，\(q=4\)，\(\lambda=1\)。</p><ol><li>写出对应的 Smith 因子不等式；</li><li>计算每个素数 \(p\) 的项 \(\ln\dfrac{4}{\sum_{j=1}^4|d_j|_p}\)，指出哪些素数贡献非零；</li><li>计算左边总和与右边 \(\lambda\ln\|T\|_F\)，验证不等式成立；</li><li>当 \(\lambda\to\infty\) 时，\(p=3\) 这一项极限是什么？它对应 \(T\bmod 3\) 的什么量？</li></ol>",
            "hint": r"有限位归一化 \(|3|_3=3^{-1}\)，\(|9|_3=3^{-2}\)，\(|27|_3=3^{-3}\)；\(\|T\|_F^2=1+9+81+729=820\)。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(\displaystyle\sum_p\ln\frac{q}{\sum_{j=1}^q|d_j|_p^\lambda}\le\lambda\ln\|T\|_F\)，即 \(\sum_p\ln\frac{4}{\sum_{j=1}^4|d_j|_p}\le\ln\|T\|_F\)。</li><li>对 \(p=3\)：\(\sum_{j=1}^4|d_j|_3=1+\frac13+\frac19+\frac1{27}=\frac{27+9+3+1}{27}=\frac{40}{27}\)，项为 \(\ln\frac{4}{40/27}=\ln\frac{27}{10}\approx\ln2.7\approx0.9933\)。对 \(p\ne3\)，所有 \(d_j\) 都是 \(p\)-adic 单位（绝对值 1），和 \(=4\)，项 \(\ln1=0\)。所以只有 \(p=3\) 非零。</li><li>左边 \(=\ln2.7\approx0.9933\)；右边 \(=\ln\sqrt{820}=\frac12\ln820\approx3.354\)。\(0.9933\le3.354\)，成立。</li><li>\(p=3\) 时 \(\sum_{j=1}^4|d_j|_3^\lambda=1+3^{-\lambda}+3^{-2\lambda}+3^{-3\lambda}\to1\)（\(\lambda\to\infty\)），项趋于 \(\ln\frac41=\ln4\)。分母的极限 \(\sum_j|d_j|_3^\lambda\to\#\{j:|d_j|_3=1\}=1\)，这正是 \(T\bmod 3=\operatorname{diag}(1,0,0,0)\) 的秩 \(1\)，即 \(T\bmod p\) 中非零 Smith 因子的个数；项极限 \(\ln4=\ln(q/1)\)。一般地，\(\lambda\to\infty\) 时第 \(p\) 项趋于 \(\ln\frac{q}{\operatorname{rank}(T\bmod p)}\)。</li></ol>",
        },
        {
            "title": "B7 · 检查 CAT(0) 中点不等式与域迹符号（第 8 章）",
            "level": "进阶 · 前沿概念",
            "q": r"<p>(1) 在欧氏平面取 \(x=(0,0),y=(4,0),z=(2,3)\)，求 \(x,y\) 的中点 \(m\)，验证 \(\mathrm{CAT}(0)\) 中点不等式取等号。</p><p>(2) 在域迹分解中，设 \(G=Y+A+R\)，且 \(A=5,\ R=-1,\ Y=12\)，用 \(Z=-4.8\) 逼近 \(-A=-5\)。求 \(G\)、\(L\)，并验证 \(Y=Z+G+L\)。</p><p>(3) 判断：“谱平坦空间中的 \(\mathrm{CAT}(0)\) 曲率说明算术张量流形具有非正黎曼曲率。”这句话哪一部分错？</p>",
            "hint": r"(1) \(m=(2,0)\)；(2) \(G=12+5-1=16\)，\(Z=-5+0.2\)，故 \(L=-(R+0.2)\)；(3) 预印本没有定义“算术张量流形”，也没有给张量空间赋黎曼度量。",
            "a": r"<p><b>参考答案：</b></p><ol><li>\(m=(\frac{0+4}{2},0)=(2,0)\)。距离：\(d(z,m)=3\)，\(d(z,x)=\sqrt{2^2+3^2}=\sqrt{13}\)，\(d(z,y)=\sqrt{(2-4)^2+3^2}=\sqrt{13}\)，\(d(x,y)=4\)。右边 \(=\frac12\cdot13+\frac12\cdot13-\frac14\cdot16=13-4=9=d(z,m)^2\)，取等号。</li><li>由 \(G=Y+A+R=12+5-1=16\)。令 \(\epsilon=Z-(-A)=-4.8+5=0.2\)，则 \(Z=-A+\epsilon\)，代入 \(Y=(-A)+G-R=Z-\epsilon+G-R=Z+G-(R+\epsilon)\)，所以 \(L=-(R+\epsilon)=-(-1+0.2)=0.8\)。验证：\(Z+G+L=-4.8+16+0.8=12=Y\)。</li><li>错在两点：①“算术张量流形”不是预印本或标准文献中的定义，不能当作数学对象；②\(\mathrm{CAT}(0)\) 是度量空间的比较曲率性质（测地三角形比欧氏更瘦），不是给张量空间赋予黎曼度量后得到的黎曼曲率张量。正确说法是：谱平坦空间满足 \(\mathrm{CAT}(0)\) 中点不等式，但“算术张量流形”及其黎曼曲率是伪概念。</li></ol>",
        },
        {
            "title": "B8 · 证据等级与研究边界判断（第 0、7、8 章）",
            "level": "进阶 · 学术判断",
            "q": r"<p>仿照第 0 章的四级证据标签，为下列说法标注 A/B/C/D，并用一句话说明理由：</p><ol><li>\(K=\mathbb Q(\sqrt{-5})\) 的整数环 \(\mathbb Z[\sqrt{-5}]\) 不是唯一分解整环；</li><li>每个正整数 \(d\) 存在 \(d\) 维模谱平坦空间；</li><li>在 H1 假设下，Theorem H.1 可以把一个嵌入处的数位计数下界搬到另一个嵌入；</li><li>对任意张量 \(T\)，其“张量黎曼曲率”等于 Adelic 间隙之和；</li><li>对支持中每个非零代数整数张量 \(T\) 和所有 \(\lambda>0\)，Theorem 1.3 的同一 \(H\) 与每素数概率律给出 \(\sum_p\mathbb E_{\lambda,p}[H(T)-P_\lambda(T)]\le\lambda h_\infty(T)\)。</li></ol>",
            "hint": "A = 标准教材定理；B = 预印本定理；C = 预印本声称的应用/未独立复核；D = 无定义或非学术说法。",
            "a": r"<p><b>参考答案：</b></p><ol><li><b>A：</b>标准代数数论事实（例如 \(6=2\cdot3=(1+\sqrt{-5})(1-\sqrt{-5})\) 给出非唯一分解），可在 Neukirch 等教材找到。</li><li><b>B：</b>2026-12-11 预印本 Theorem 5.8，证明在第 9–15 节；尚未经期刊同行评议。</li><li><b>C：</b>2026-12-11 预印本摘要/第 H 节报告的 Hodge 应用 Theorem H.1；完整假设与证明本站未逐行核对，标为预印本声称的应用。</li><li><b>D：</b>“张量黎曼曲率”不是预印本或标准文献中定义的概念；“Adelic 间隙之和”是 Theorem A.1 的数学对象，但与所谓“张量黎曼曲率”没有定义上的等式。</li><li><b>B：</b>2026-12-14 预印本 Theorem 1.3 的陈述；属于预印本定理，尚未经期刊同行评议。</li></ol>",
        },
    ]

    # Render examples using components.example
    from components import example
    for i, ex in enumerate(examples[4:], start=5):
        b.append(example(
            f"9.{i}", ex["title"], ex["level"], ex["q"], ex.get("hint", ""), ex["a"],
            f"09-exam-ex{i}"
        ))

    b.append('<h2 id="after"><span class="h2-num">9.4</span><span>做完之后：下一步读什么</span></h2>')
    b.append(r'''
<p>如果 8 道综合题都能独立完成，读预印本原文的顺序建议是：先读 2026-11-24 论文的 §1 与 §5（平面几何与谱平坦空间，配合本站第 5 章），再读 2026-12-11 论文的 §1–§3 与 §5（Theorem 1.1、Theorem 2.1、模谱空间，配合第 6、8 章），最后按兴趣选读 §6–§8（双误差主定理的证明）、§9–§15（模谱平坦空间存在性）或 §16–§17（域迹与矩阵乘法证书）。阅读时手中放两份对照表：第 10 章的符号总表与第 8 章的表 8.3（术语边界）。</p>
''')

    gate_qs = [
        {
            "q": r"关于 \(\mathrm{CAT}(0)\) 中点不等式 \(d(z,m)^2\le\frac12d(z,x)^2+\frac12d(z,y)^2-\frac14d(x,y)^2\)，下列说法正确的是？",
            "options": [r"欧氏平面严格取 \(<\)，负曲率空间取 \(=\)", r"欧氏平面取等号，\(\mathrm{CAT}(0)\) 空间取 \(\le\)，严格负曲率通常取严格小于", "它只对平直空间成立", "它说明测地三角形比欧氏三角形更胖"],
            "answer": 1,
            "why": r"欧氏平面满足平行四边形恒等式，取等号；\(\mathrm{CAT}(0)\) 非正曲率让测地三角形更瘦，故 \(\le\)，严格负曲率（非退化三角形）通常严格小于。",
            "review": "回看第 8 章 8.3 公式卡与图 32。",
        },
        {
            "q": "2026-12-11 预印本 Theorem 5.8 断言什么？",
            "options": [r"每个正整数 \(d\) 存在 \(d\) 维模谱平坦空间", r"每个正整数 \(d\) 存在 \(d\) 维欧氏格点盒", "任意张量的谱价格等于其秩", "每个有理张量都有唯一谱点"],
            "answer": 0,
            "why": r"Theorem 5.8 是模谱平坦空间的存在性：对每个正整数 \(d\)，存在模谱 \(d\)-flat；证明用立方体排斥与维数归纳（§9–§15）。",
            "review": "回看第 8 章 8.2 与 8.5。",
        },
        {
            "q": r"域迹论证中把逐项迹记作 \(G=Y+A+R\)，要得到第 6 章的双误差分解，正确的移项是？",
            "options": [r"\(Y=G+A+R\)", r"\(Y=(-A)+G-R\)", r"\(Y=A+G+R\)", r"\(Y=G-A-R\) 后再取负号"],
            "answer": 1,
            "why": r"由 \(G=Y+A+R\) 得 \(Y=G-A-R=(-A)+G-R\)；再把 \(-A\) 换成细格 \(Z\)，差值并入小范数误差 \(L\)。",
            "review": "回看第 8 章 8.6 与图 33。",
        },
        {
            "q": "下列哪个术语在四篇预印本或标准文献中没有定义，不能当作数学概念使用？",
            "options": ["模谱平坦空间", r"共享标签 \(D_I(d)\)", "算术张量流形", "平面欧氏价格定理"],
            "answer": 2,
            "why": "“算术张量流形”不是预印本或标准文献中定义的对象；CAT(0) 是度量空间的比较曲率性质，并没有给张量空间赋予黎曼流形结构。",
            "review": "回看第 8 章 8.7 表 8.3。",
        },
    ]

    ch = {
        "id": "09-exam",
        "num": 9,
        "nav_num": "09",
        "nav_title": "综合验收：8 道跨章例题",
        "short": "综合验收",
        "title": "不跳步自检与 8 道跨章综合例题",
        "kicker": "第 9 章 · 综合验收",
        "subtitle": "十阶段自检表（含 4A 高斯素数专题）；A 组 4 道计算与短证明；B 组 4 道进阶推导、数值代入与证据判断；每题给出提示与完整参考答案。",
        "stage": "全路线验收",
        "duration": "150 分钟",
        "prereq": ["第 1–8 章全部内容（含 4A 专题）", "第 5–6 章的价格与双误差定理", "第 7–8 章的 Adelic 与术语边界"],
        "desc": r"从半周长、归一化均宽积分、\(\mathbb Q(i)\) 乘积公式、直和界到 Theorem 2.1 数值、Smith 因子不等式、CAT(0) 与证据等级判断的 8 道综合例题与完整解答。",
        "goals": [
            "独立完成 8 道跨章综合题并核对参考答案",
            "能指出每道题对应的公式、假设条件与章节",
            "能区分计算错误、假设误用与证据等级混淆",
        ],
        "body": "".join(b),
        "examples": [],  # examples are rendered inline above
        "gate": {
            "id": "gate-09",
            "title": "进入第 9 章前：第 8 章小检查",
            "intro": "4 题检查 CAT(0)、Theorem 5.8、域迹分解与术语边界；全部答对解锁综合验收。",
            "questions": gate_qs,
            "pass_text": "先修检查通过：前沿地图与术语边界已就绪，可以进入综合验收。",
            "review_html": "<p>回看位置：<a href='08-frontier.html#cat0'>8.3 CAT(0)</a>、<a href='08-frontier.html#modular-flats'>8.5 模谱平坦空间</a>、<a href='08-frontier.html#field-trace'>8.6 域迹</a>、<a href='08-frontier.html#boundary'>8.7 术语边界</a>。</p>",
        },
    }
    return ch