# -*- coding: utf-8 -*-
from components import formula, callout, table, checklist, pill_row


def build():
    b = []
    b.append(r'''
<p class="lead">本附录把前面建立的“观察点 + 变量自由度 + 抗误差分解 \(Y = Z + G + L\)”直接落到两个贴近工程实践的场景：<strong>Transformer 硬件芯片设计</strong>与<strong>大语言模型（LLM）算法设计</strong>，说明这套数学框架如何作为架构探索、能耗下界与压缩下界的分析工具，同时明确划清它的工程边界。</p>
''')
    b.append(callout(
        "证据分级与工程边界声明",
        r"本附录中使用的数学结论（凸包半周长下界、凸包内部加点不增半周长、\(Y=Z+G+L\) 抗误差分解）对应前文的 <b>A/B 级</b>内容；但将其映射到芯片硅片布局与 LLM 注意力压缩架构属于 <b>D 级（工程启发与架构分析建模）</b>，并非 2026 年原始预印本中已形式化证明的硬件或深度学习定理。从学科定位上看，ATG 的核心定理依赖高次张量幂 \(Y^{\otimes n}\) 与大常数阈值（如 \(\rho Q \ge H/g^4\)），本质上属于渐近、非构造性的下界与不可能性证明工具，本身不直接产出具体的快速算子或压缩算法（详见 <a href=\'08a-why-atg-works.html#lower-bound-vs-algorithm\'>第 08A 章 §8A.4</a>）。阅读本附录时，请将其视为类似性能屋顶线（Roofline）模型的理论下界基准，而非现成的寄存器传输级（RTL）硬件电路或训练配方。",
        "warning"
    ))

    b.append('<h2 id="hw-transformer"><span class="h2-num">A5.1</span><span>应用一：Transformer 硬件设计（空间数据流与量化带宽下界）</span></h2>')
    b.append(r'''
<p>现代 Transformer 加速器（如张量处理器 TPU、神经网络处理器 NPU 与芯粒 Chiplet 推理芯片）早已不缺乘加单元（MAC, Multiply-Accumulate）算力，真正的能耗与延迟大头是<strong>片上/片间数据搬运</strong>。经典实测与前沿硅片数据一再印证这一物理现实：按 Mark Horowitz（2014）的 45 nm 能耗基准，一次 32 位浮点加法仅耗 ~0.9 pJ、32 位浮点乘法 3.7 pJ，而一次 64 位片外动态随机存取内存（DRAM）访问高达 ~640 pJ（相差约 700 倍）；在芯片内部，搬运能耗随物理距离急剧攀升（本地寄存器 ~0.1 pJ → 1 mm 片上走线 ~6 pJ → 20 mm 跨芯片走线 ~50 pJ → 片外 DRAM ~640 pJ）。现代加速器中内存与数据搬运消耗约 30%–80% 的总能耗，而像 Raptor 3D-DRAM（ISCA 2026）通过极短垂直微凸点链路将每比特搬运能耗压至 0.45 pJ/bit（比第三代高带宽内存 HBM3 低约 6 倍），正印证了“缩短存储体到计算核的物理距离”是 Transformer 解码阶段的首要优化方向。</p>
<p>在传统数值线性代数与体系结构理论中，从 Hong–Kung（1981）红蓝石子博弈、Thompson（1979）VLSI 面积-时间折中，到 Ballard–Demmel–Holtz–Schwartz（2011, 2012）的通信下界 \(\Omega(\text{ops}/\sqrt{M})\)，学界一直用通信与切分下界为硬件数据流划底线。而在二维硅片上，算术张量几何里的“欧氏平面 \(\mathbb{R}^2\)”进一步把<strong>多方协同共享</strong>与<strong>物理距离</strong>绑进了同一个下界框架。</p>
''')
    b.append(table(
        ["算术张量几何对象", "Transformer 芯片上的物理实体", "物理意义"],
        [
            ["观察点（平面坐标点 \(x_i\in\mathbb{R}^2\)）", "存放 \(Q, K, V\) 与输出累加器 \(O\) 的片上静态内存（SRAM）与计算核簇", "每个功能模块在二维硅片或中介层上都有确定的物理坐标。"],
            ["被观察变量 / 共享标签 \(D_S(q)\)", "被多个核共同读取的 token / head / 特征维度索引（如分组查询注意力 GQA 共享的键值缓存 KV Cache）", "多个物理区域必须同步访问的同一份激活或权重状态。"],
            [r"两两导线代价 \(|x-y|\cdot\log_2 d\)", "片上网络（NoC, Network-on-Chip）或硅中介层的点对点走线充放电能耗", "1 比特数据跨越距离 \(|x-y|\) 的最小物理搬运能耗。"],
            ["传统切秩（cut rank）", "传统芯片架构里的对分带宽（bisection bandwidth）", "只能切一刀看左右两边，容易漏掉三方/多方协同搬运瓶颈。"],
        ],
        caption="表 A5.1　算术张量几何与 Transformer 二维硅片硬件的实体映射"
    ))

    b.append('<h3 id="hw-floorplan">问题 A：多方数据流布局（Floorplanning）的不可突破能耗底线</h3>')
    b.append(r'''
<p>硬件架构师设计 FlashAttention、Ring Attention 或 2D 脉动阵列调度时，核心问题是：“把 \(Q, K, V\) 的 SRAM 摆在芯片这几个位置后，靠更复杂的分块（tiling）、片上多播（multicast）或重计算，还能把总搬运能耗（比特 × 毫米）再压低多少？”</p>
<ul>
  <li><strong>物理能耗下界：</strong>多方共享数据的最小“比特 × 距离”总能耗，被对应存储体物理坐标的<strong>凸包半周长 \(\Delta(S)\times\text{比特数}\)</strong> 所下界约束。任何片上调度协议只要声称突破了该下界，可直接判定物理上不可能。</li>
  <li><strong>直接指导 SRAM / Chiplet 选址：</strong>凸几何有一条硬性质——<strong>在已有点的凸包内部新增一个点，凸包半周长 \(\Delta(S)\) 不变</strong>。映射到芯片布局上，就是把高频多方共享的缓存（例如 GQA 的共享 KV SRAM 或跨核共享权重）摆在计算核簇的<strong>物理凸包内部（中心区域）</strong>，而不是堆在芯片边缘的高带宽内存（HBM）接口侧，能从数学上消除额外的几何搬运代价。</li>
</ul>
''')

    b.append('<h3 id="hw-quant">问题 B：低比特量化（INT4/FP4）与定点截断能不能绕过带宽瓶颈？</h3>')
    b.append(r'''
<p>硬件团队通常会反驳：“Transformer 推理不需要精确算，我们用 INT4/FP8 量化、稀疏/低秩近似，甚至定点截断或余数系统（RNS）来砍带宽，不就能打破精确搬运下界吗？”这恰好直接对应抗误差三项分解：</p>
''')
    b.append(formula(
        r"Y_{\text{op}} = Z_{\text{dataflow}} + G_{\text{mod}} + L_{\text{quant}}",
        [
            (r"Y_{\text{op}}", "目标精确算子（如 Attention 核或大矩阵乘法）对应的多观察点张量。"),
            (r"Z_{\text{dataflow}}", "芯片在受限片上带宽下，靠低秩/稀疏数据流实际搬运并算出的低自由度近似。"),
            (r"G_{\text{mod}}", r"定点截断、位平面（bit-serial）或模运算/RNS 单元引入的 \(2^q\) 整除或模截断误差。"),
            (r"L_{\text{quant}}", "INT4 / FP8 等低比特量化允许的普通欧氏数值舍入误差。"),
        ],
        label="硬件架构中的双误差带宽下界映射（D 级工程映射，底层定理为 B 级）", tag="D 级 · 硬件映射"
    ))
    b.append(r'''
<p>把芯片上各存储体的物理坐标、允许的量化误差 \(L_{\text{quant}}\) 与定点位宽 \(b\) 代入抗误差下界定理，工具就能画出一张<strong>“布局距离—片上带宽—量化位宽”的可行域下界</strong>：低于该下界，无论怎么换量化表或改片上多播路由，硬件输出在数学上都无法逼近目标算子。</p>
''')
    b.append(callout(
        "简化硬件模型的表达边界：不能说明什么？与正式版算术张量几何的 5 项 Gap",
        "<p><b>这个简化模型能说明的：</b>它提供了一个类似 Roofline 的多方空间下界基准——把高频多方共享缓存（如 GQA KV SRAM）放进计算核簇凸包内部可避免额外几何搬运代价，且单纯靠低比特量化不能无条件抹平多方协同带宽瓶颈。</p>"
        "<p><b>它不能说明的内容，以及与正式版 ATG（及真实芯片物理）的 5 项硬 Gap：</b></p>"
        "<ol>"
        r"<li><b>欧氏 \(L_2\) 距离 vs. 硅片 \(L_1\) 曼哈顿布线与存储层级跃变：</b>正式版 ATG（Theorem 1.1）建立在欧氏直线距离 \(\|\cdot\|_2\) 与凸包半周长之上；但真实互补金属氧化物半导体（CMOS）与硅中介层的金属走线是横平竖直的<b>曼哈顿距离（\(L_1\)）</b>，且不同金属层单位长度电容不同，跨 SRAM → L2 → HBM 存在阶梯式固定能耗跳变，不能直接把欧氏半周长乘以单一常数当作精确焦耳数。</li>"
        r"<li><b>半周长（1.5）vs. 物理多播 Steiner 树（\(\sqrt{3}\approx 1.732\)）：</b>在单位等边三角形上，正式版 ATG 给出的代数共享价格（半周长）是 \(1.5\)，而物理芯片上用硬件多播（broadcast/multicast）把同一份信号拉到三个顶点所需的最短物理走线是 <b>Steiner 树</b>，长度严格更大（\(\sqrt{3}\approx 1.732 > 1.5\)；这也呼应了 Bryant–Tupper 2014 定理 4 对均宽多样性与 Steiner 树多样性的比较）。原因在于张量限制允许三方做<b>代数线性重组与抵消</b>，而物理铜线多播不能凭空抵消电压；因此 ATG 的 \(1.5\) 是比物理走线更宽松的理论下界，不等于物理多播树长度。</li>"
        r"<li><b>渐近张量幂（\(n\to\infty\)）vs. 有限 Batch（尤其是 Batch=1 解码）延迟：</b>正式版的 \(3/2\) 极限与 Theorem 1.1 中的 \(o(n)\) 余项依赖打包大量副本；真实推理（尤其自回归 decode）常在极小 batch 下运行，常数项、流水线气泡与有限维度数值稳定性占主导，因此绝不能把 \(\epsilon\to 0\) 多项式插值构造直接做成小矩阵 RTL 电路。</li>"
        "<li><b>纯线性映射 vs. 非线性算子与动态控制流：</b>张量限制只允许每个站点做<b>线性</b>映射；真实 Transformer 硬件必须执行 Softmax、RMSNorm、SwiGLU 等非线性算子及动态 KV 驱逐/路由，这些不在多线性张量限制定理的覆盖范围内。</li>"
        r"<li><b>硬件定点/RNS 截断 vs. 正式版的 \(2^q\mathbb{Z}\) 素数幂整除刚性：</b>在正式版 ATG 中，\(G\in 2^q\mathbb{Z}\) 是严格的素数幂整除条件，依托数论整除性质给出刚性下界；硬件里的定点饱和截断、位平面（bit-serial）近似或普通 RNS 舍入只是外形相似的 <b>D 级工程类比</b>，并不自动满足 Theorem 1.1 的整除前提。</li>"
        "</ol>",
        "warning"
    ))

    b.append('<h2 id="llm-algo"><span class="h2-num">A5.2</span><span>应用二：LLM 算法设计（长上下文压缩的多跳表达下界）</span></h2>')
    b.append(r'''
<p>在长上下文 LLM（128K–1M tokens）算法研发中，实证与理论反复揭示了一个核心分裂：<strong>在传统单跳“大海捞针”（S-NIAH, Single Needle-in-a-Haystack）上接近满分的压缩架构，一进入多跳追踪（Multi-hop Tracing）与复杂关联召回往往大幅掉点</strong>。大量一手研究印证了这一现象：</p>
<ul>
  <li><strong>固定状态的严格信息下界：</strong>Jelassi 等人（<i>Repeat After Me</i>, ICML 2024）证明，2 层 Transformer 可复制长度随头数指数增长的序列，而任何固定状态空间的广义状态空间模型（GSSM，涵盖 Mamba、S4、线性注意力、RNN）若隐状态少于 \(L\log D - 1\) 比特，复制错误率必然超过 \(1/2\)。</li>
  <li><strong>单跳满分 vs 多跳性能显著退化：</strong>NVIDIA 的 <b>RULER</b> 基准（Hsieh et al., 2024）系统证实，几乎所有模型在 S-NIAH 上接近满分，但在多跳变量追踪（Variable Tracking）与聚合任务上有效上下文急剧萎缩，且 Mamba/RWKV 大幅落后于 Transformer。</li>
  <li><strong>混合架构与低秩碰撞：</strong>Stanford 的 <b>Zoology / Based</b>（Arora et al., 2023–2024）发现穿插少量注意力层即可消除 97.4% 的召回差距；<b>Mamba-3</b>（ICLR 2026）实测纯模型在 4k 检索仅约 34%，加入注意力层组成 5:1 混合架构后跃升至 100%；<b>LoLA</b>（2026）亦指出纯低秩线性注意力在关联召回中会出现记忆碰撞，必须配合稀疏缓存。</li>
</ul>
''')
    b.append(table(
        ["算术张量几何对象", "LLM 长上下文推理里的算法实体", "算法含义"],
        [
            ["观察点（站点）", "长上下文中相隔很远的 \(k\) 个关键 token 位置（如条件 A、规则 B、问题 C）", "需要跨距离协同对齐的多个语义位置。"],
            ["两两变量（导线）", "标准点积注意力 \(QK^T\) 或压缩后的低秩 KV / 隐状态通道", "标准注意力每一层本质上只做两两配对交互，压缩后通道比特数受限。"],
            ["目标共享张量 \(Y\)", r"多跳联合对齐任务（如 \(Y_{ijk}=\mathbf{1}\{\text{实体}_i=\text{实体}_j=\text{实体}_k\}\)）", "要求三处或更多处信息锁进同一个共享状态。"],
            ["切秩（cut rank）", "单跳检索（把输入切一刀分成“上下文”与“当前问题”两半）", "单跳检索只测了单边切秩，极低秩捷径也能拿高分，却测不出多跳瓶颈。"],
        ],
        caption="表 A5.2　算术张量几何与 LLM 长上下文多跳推理的算法映射"
    ))

    b.append('<h3 id="llm-diagnose">动作一：区分优化不足与表达容量下界（压缩下界诊断）</h3>')
    b.append(r'''
<p>在做低秩 KV 压缩（如 DeepSeek 提出的多头潜在注意力 MLA, Multi-Head Latent Attention）与低比特 KV 量化时，压缩后的注意力同样对应三项分解：</p>
''')
    b.append(formula(
        r"Y_{\text{multi-hop}} = Z_{\text{low-rank}} + G_{\text{sparse/route}} + L_{\text{kv-quant}}",
        [
            (r"Y_{\text{multi-hop}}", "目标多跳推理对应的精确多方关联张量。"),
            (r"Z_{\text{low-rank}}", "低秩 KV 投影或固定维度隐状态所能承载的低自由度两两交互。"),
            (r"G_{\text{sparse/route}}", "稀疏注意力剪枝（丢弃小权重 token）或混合专家模型（MoE, Mixture-of-Experts）Top-k 离散路由引入的结构化截断误差。"),
            (r"L_{\text{kv-quant}}", "INT4 / FP4 KV 量化或 softmax 核近似引入的数值舍入误差。"),
        ],
        label="LLM 状态压缩与多跳推理的表达下界诊断接口（D 级算法映射）", tag="D 级 · 算法映射"
    ))
    b.append(r'''
<div class="callout definition"><div class="callout-title">关键架构区分：序列长度压缩 vs 单 token 特征低秩压缩</div><p>在套用压缩下界时，必须严格区分两类完全不同的压缩轴，不能混为一谈：</p><ul><li><b>序列长度方向压缩（\(O(L)\to O(1)\)）：</b>线性注意力、Mamba、S4 等状态空间模型（SSM, State Space Model）把整段历史上下文压进固定大小隐状态，直接撞上 Jelassi 等人的序列长度比特下界；当序列长度 \(L\) 与多跳共享状态超过状态容量时必然溢出。</li><li><b>单 token 特征维度低秩压缩（\(O(L\cdot d_c)\)）：</b>以 DeepSeek <b>MLA</b> 为代表，它把每个 token 的多头 K/V 联合压缩为低维潜向量（例如 512 维潜向量 + 64 维解耦旋转位置编码 RoPE 键，使 KV 显存减少约 93%），但<b>依然随序列长度 \(L\) 逐 token 保留独立潜向量缓存</b>。因此 MLA 不会像固定状态模型那样因序列变长而必然发生长度溢出，它的容量瓶颈位于<b>单步多头特征秩与解耦 RoPE 维度</b>。</li></ul></div>
<p>根据第 0A 章的结论，三方共享 1 比特信息，仅靠二元注意力通道级联实现，渐近上至少消耗 \(3/2\) 比特容量（单步甚至需要 \(2\) 比特）。结合抗误差下界，你可以在训练前就算出：<strong>给定状态维度与 KV 量化误差 \(L_{\text{kv-quant}}\)，该架构理论上最多能无损支撑几跳关联</strong>。一旦任务所需的多方自由度越过下界，即表明任务已超出架构的理论表达容量，而非优化不足所致。</p>
''')

    b.append('<h3 id="llm-arch">动作二：指导混合架构设计（在凸包内部显式放共享中枢）</h3>')
    b.append(r'''
<p>既然仅靠二元注意力层实现多方共享必然产生 \(1.5\times\) 以上的通道冗余代价，算法结构上可以顺着几何结论直接改进：</p>
<ul>
  <li>在线性注意力、SSM 或极低秩 KV 压缩模型中，<strong>穿插少量专门承担多方绑定的全局共享槽位（Global Latent / Register Tokens / Memory Hub）或局部高阶（三阶）交互层</strong>。</li>
  <li>在观察点几何里，这相当于不再依赖二元通道级联逼近，而是在多方观察点的凸包内部直接安放共享标签 \(D_S(q)\)，用极少参数缓解多跳推理的自由度瓶颈。</li>
</ul>
''')

    b.append('<h3 id="llm-bench">动作三：构造抗捷径的长上下文压力测试集</h3>')
    b.append(r'''
<p>单跳“大海捞针”只测了单边切秩，很容易被极低秩模型取得偏高评测分数。按算术张量几何的思路，可以专门构造<strong>“任意两两子任务的切秩都达标、唯独三方/多方联合约束（例如 \(x+y+z=S\)）的几何自由度极高”</strong>的合成评测集，用来准确测量标准 Transformer、MLA 与线性注意力/SSM 在压缩状态下的真实多跳容量上限。</p>
''')
    b.append(callout(
        "简化 LLM 模型的表达边界：不能说明什么？与正式版算术张量几何的 5 项 Gap",
        "<p><b>这个简化模型能说明的：</b>它能清晰解释为什么单跳“大海捞针”（只测双边切秩）会放过在多跳追踪上坍塌的压缩架构，区分序列长度压缩（SSM/线性注意力）与单 token 特征低秩压缩（DeepSeek MLA）两条不同轴，并启发在压缩模型中显式加入全局共享槽位或稀疏缓存。</p>"
        "<p><b>它不能说明的内容，以及与正式版 ATG（及真实深度学习）的 5 项硬 Gap：</b></p>"
        "<ol>"
        "<li><b>多线性张量限制 vs. 多层非线性 Transformer：</b>正式版 ATG 证明的是域上<b>多线性</b>张量限制的下界；而真实 LLM 叠了数十层 Softmax 注意力、非线性 MLP、残差流与 RoPE 位置编码。张量谱下界<b>不能</b>直接等同于深层非线性神经网络的电路下界（这正是 Jelassi 等人 ICML 2024 证明固定状态复制下界时使用通信复杂度与比特计数论证、而非 Strassen 谱点的原因）。</li>"
        r"<li><b>最坏情况均匀分布（全 \(d^3\) 组合）vs. 自然语言的低熵冗余：</b>正式版 ATG 测的是任意输入标签完全独立、零冗余时的最坏情况自由度容量；自然语言文本存在极高的统计冗余与语义聚类，因此真实 LLM 往往能在远低于最坏情况均匀下界的状态维度上完成常见多跳任务。</li>"
        r"<li><b>静态固定选点 vs. 数据驱动的动态路由：</b>在正式版 ATG 中，每个观察点的平面位置 \(x_i\in\mathbb{R}^2\) 是预先固定的；而在 LLM 中，Softmax 注意力权重与 MoE 路由会根据输入内容动态决定哪些 token 之间建立强连接。</li>"
        r"<li><b>稀疏剪枝 / Top-k 路由截断 vs. \(2^q\mathbb{Z}\) 素数幂整除：</b>把 \(G_{\text{sparse/route}}\) 对应到正式版的 \(G\) 纯属 <b>D 级结构类比</b>——注意力稀疏剪枝是把小权重元素直接置零，不是数论意义上的“被 \(2^q\) 整除”，因此不能把正式版 Theorem 1.1 的数值常数直接套进剪枝率公式。</li>"
        r"<li><b>渐近批处理（\(n\to\infty\)）vs. 单次有限上下文前向传播：</b>正式版的 \(3/2\) 极限依赖高次张量幂与多项式插值；单次有限长度的 LLM 前向推理无法对无限多份任务做边界退化插值，因此实际单步两两传递的容量瓶颈通常比渐近极限 \(3/2\) 更紧（如单步常需 \(2\times\) 通道）。</li>"
        "</ol>",
        "warning"
    ))

    b.append('<h2 id="compare-summary"><span class="h2-num">A5.3</span><span>硬件与算法两类应用的统一对照</span></h2>')
    b.append(table(
        ["维度", "Transformer 硬件设计（A5.1）", "LLM 算法设计（A5.2）"],
        [
            ["平面/拓扑上的“观察点”", "硅片上 \(Q, K, V, O\) 的物理 SRAM 与计算核簇", "长上下文中相隔很远的多跳关键 token 位置"],
            ["核心瓶颈", "片上走线能耗（比特 × 物理距离）与量化带宽", "低秩 KV / 线性状态在多跳关联推理中的表达坍塌"],
            ["凸包半周长的作用", "给出多方数据搬运能耗底线；指导把共享 KV 放进计算核凸包中心", "给出二元注意力实现多跳共享的最小容量倍数（如 \(3/2\)）；指导插入全局共享中枢"],
            [r"\(Y = Z + G + L\) 的含义", "低带宽数据流 \(Z\) + 定点/模截断 \(G\) + INT4/FP8 舍入 \(L\)", "低秩状态 \(Z\) + 稀疏/MoE 路由截断 \(G\) + KV 量化误差 \(L\)"],
            ["最适合的工程角色", "多方空间版 Roofline 下界模型与 Chiplet 布局评估工具", "架构表达下界诊断器与多跳压力测试集设计指南"],
        ],
        caption="表 A5.3　算术张量几何在 Transformer 硬件与 LLM 算法中的对照"
    ))


    b.append('<h3 id="existing-tools-and-veto">冷静对照：与现有更紧理论工具的边界，以及硬件物理筛选律</h3>')
    b.append(callout(
        "不要高估 ATG 的工程替代性：现有体系结构与算法理论已有更直接的紧工具",
        "<p>在把 ATG 用作 AI 系统分析视角时，必须诚实对照硬件与算法界已经成熟的经典工具，避免用更重、更脆的渐近多线性理论去重复包装已有结论：</p>"
        "<ul>"
        r"<li><b>硬件布局与通信下界已有有限尺寸紧工具：</b>VLSI 物理设计早已用 <b>HPWL（外接矩形半周长）</b>与曼哈顿斯坦纳树评估多端线网走线；体系结构界也早已用 <b>Hong–Kung 红蓝石子博弈</b>、<b>Ballard–Demmel 通信下界</b>与 <b>Roofline 模型</b>给出带精确缓存容量 \(M\) 与常数系数的有限尺寸边界。相比之下，ATG 默认本地线性变换零成本、吞掉 \(o(n)\) 余项与大常数阈值，无法直接替代芯片 DSE 或 RTL 设计工具。</li>"
        r"<li><b>算法表达下界有更强的非多线性工具（\(\mathrm{TC}^0\) 与多方通信复杂度）：</b>Merrill &amp; Sabharwal（2023–2024）用电路复杂度证明固定层数、对数精度 Transformer 严格落在常数深度阈值电路 <b>\(\mathrm{TC}^0\)</b> 内，直接解释了为什么堆宽度无法解决深层串行状态追踪，并指明了 <b>CoT（以时间换深度跃迁至 \(\mathrm{P}\)）</b>与<b>非对角状态转移（如 DeltaNet / Mamba-3）</b>的突破方向；Sanford 等人（2023–2024）与 Jelassi 等人（2024）则用多方通信复杂度在<b>有限序列长度 \(L\) 与任意非线性激活</b>下直接证明多跳分离，适用范围严格宽于纯多线性张量限制。</li>"
        r"<li><b>硬件物理筛选律（为什么“纯算法直觉”常死在流片前）：</b>真实 GPU/TPU 受制于四条物理铁律——HBM 带宽墙、128 字节连续合并访存（Coalesced Access）、Tensor Core 规整稠密矩阵块（GEMM Tile），以及低精度数值稳定性。因此，许多在多线性或复杂度直觉上极其优雅的改进——包括<b>早期无分块的核函数线性注意力</b>（因果扫描打碎矩阵乘）、<b>非结构化 Token 级稀疏</b>（破坏合并访存导致带宽暴跌），以及直接对应三方共享直觉的<b>高阶三元注意力</b>（\(O(L^3)\) 显存爆炸，\(L=4096\) 单头 FP16 即达 137 GB）——在真实芯片上反而慢于或不可行于稠密 FlashAttention。真正落地的架构（FlashAttention、GQA/MLA、Mamba-2 SSD、块级稀疏 NSA）无一例外是理论余量与硅片物理双向妥协的产物。</li>"
        "</ul>",
        "warning"
    ))

    b.append('<h2 id="a5-refs"><span class="h2-num">A5.4</span><span>本附录核验参考的一手文献</span></h2>')
    b.append(r'''
<ul class="ref-list">
  <li><b>张量下界与紧性：</b>OpenAI, <i>Arithmetic tensor geometry</i> (2026-12-09/11 preprint, Theorem 1.1, Corollary 1.2, §1.2–1.3); Kopparty, Moshkovitz &amp; Zuiddam, <i>Geometric Rank of Tensors and Subrank of Matrix Multiplication</i>, Discrete Analysis (2023:1), proving tight border subrank \(\lceil \frac{3}{4}m^2\rceil\).</li>
  <li><b>硬件能耗与通信下界：</b>M. Horowitz, <i>1.1 Computing’s energy problem (and what we can do about it)</i>, ISSCC (2014); Hong &amp; Kung, <i>I/O complexity: The red-blue pebble game</i>, STOC (1981); Ballard, Demmel, Holtz &amp; Schwartz, <i>Minimizing communication in numerical linear algebra</i>, SIAM J. Matrix Anal. Appl. (2011); Raptor 3D-DRAM Accelerator, ISCA (2026).</li>
  <li><b>电路复杂度与多方通信下界：</b>W. Merrill &amp; A. Sabharwal, <i>The Parallelism Tradeoff: Limitations of Log-Precision Transformers</i>, TACL (2023) &amp; <i>The Expressive Power of Transformers with Chain of Thought</i>, ICLR (2024); C. Sanford, D. Hsu &amp; M. Telgarsky, <i>Representational Strengths and Limitations of Transformers</i>, NeurIPS (2023) &amp; <i>Transformers, Parallel Computation, and Logarithmic Depth</i>, ICML (2024).</li>
  <li><b>LLM 状态压缩与多跳推理：</b>Jelassi, Brandfonbrener, Kakade &amp; Malach, <i>Repeat After Me: Transformers are Better than State Space Models at Copying</i>, ICML (2024); Hsieh et al. (NVIDIA), <i>RULER: What’s the Real Context Size of Your Long-Context Language Models?</i> (2024); Arora et al., <i>Zoology</i> (2023) &amp; <i>Based</i> (2024); <i>Mamba-3</i>, ICLR (2026); DeepSeek-AI, <i>DeepSeek-V2 / V3 (MLA)</i> (2024–2025); McDermott et al., <i>LoLA: Low-Rank Linear Attention with Sparse Caching</i> (2026).</li>
</ul>
''')
    b.append(pill_row([("teal", "A 凸包均宽与自由度计数"), ("accent", "B 双误差抗近似下界"), ("", "D AI 系统工程启发")]))
    b.append(checklist(
        "读完本附录，你应该能够",
        [
            "说清二维硅片上的 SRAM/计算核坐标如何直接对应 placed tensor 的平面站点",
            "用“凸包内部加点不增半周长”解释为什么共享 KV Cache 应放在计算核簇中心而非芯片边缘",
            "说清为什么单跳“大海捞针”只测了切秩，而三方联合约束能暴露低秩 KV 压缩的多跳瓶颈",
            "准确区分哪些结论属于数学定理（A/B 级），哪些属于 AI 系统的工程建模启发（D 级）",
        ]
    ))

    examples = [
        {
            "title": "芯片布局选址：把共享 KV Cache 放在重心还是边缘？",
            "level": "硬件 · 凸包直觉",
            r"q": r"<p>设三个计算核簇 A、B、C 摆在硅片上边长为 \(1\) 的等边三角形三个顶点上，三者需要高频共享一份 \(m\) 比特的 KV Cache（记缓存模块为点 P）。比较两种布局方案下四点集合 \(\{A, B, C, P\}\) 的凸包半周长 \(\Delta(\{A,B,C,P\})\)：</p><ol><li><strong>方案 1（中心布局）：</strong>把 P 放在三角形 ABC 的几何重心；</li><li><strong>方案 2（边缘 HBM 布局）：</strong>把 P 放在 BC 边外侧、距离 BC 边中点 \(1\) 单位处的芯片边缘。</li></ol>",
            "hint": r"方案 1 中 P 在三角形 ABC 内部；方案 2 中四点凸包变成一个四边形（两个三角形拼在一起），先算出 P 到 B、C 的距离。",
            r"a": r"<p><b>参考答案：</b></p><ol><li><strong>方案 1（中心布局）：</strong>点 P 位于三角形 ABC 的凸包内部，因此 \(\operatorname{conv}(\{A,B,C,P\}) = \triangle ABC\)，周长仍为 \(3\)，半周长 \(\Delta = \mathbf{3/2 = 1.500}\)。新增共享缓存点没有增加任何凸包几何代价。</li><li><strong>方案 2（边缘布局）：</strong>BC 边长为 \(1\)，中点到 B、C 距离各为 \(0.5\)，P 在外侧距中点 \(1\) 单位，所以 \(|PB| = |PC| = \sqrt{1^2 + 0.5^2} = \frac{\sqrt{5}}{2} \approx 1.118\)。四点凸包为四边形 ABPC，周长为 \(|AB| + |AC| + |PB| + |PC| = 1 + 1 + \sqrt{5} \approx 4.236\)，半周长为 \(\Delta = 1 + \frac{\sqrt{5}}{2} \approx \mathbf{2.118}\)。</li></ol><p><strong>结论：</strong>把共享缓存放在芯片边缘，使凸包半周长下界从 \(1.500\) 上升到 \(2.118\)（增幅约 \(41\%\)），直接抬高了片上多方共享数据的不可避免搬运下界。</p>",
        },
        {
            "title": "LLM 诊断：为什么单跳满分不代表三跳能跑通？",
            "level": "算法 · 切秩与多跳",
            r"q": r"<p>某长上下文模型把每个 token 块之间的跨块状态压缩成两两通道：块 A–B、块 B–C、块 C–A 各自保留 \(n\) 比特容量（总计 \(3n\) 比特）。请回答：</p><ol><li>如果评测任务是“单跳检索”（给定 C，只需找回 A 或 B 中存储的某段信息），该模型最多能通过多少比特的切秩测试？</li><li>如果评测任务升级为“三方联合一致性推理”（要求 A、B、C 三处共同锁定同一份 \(m\) 比特信息），且模型只做单步两两传递或渐近打包，\(m\) 的理论上限各是多少？如果测试要求 \(m = 2.1n\) 比特，继续增大训练数据量能解决吗？</li></ol>",
            r"hint": r"单跳检索看单个观察点连出的总边数；三方联合推理套用 0A.2 节的三行不等式 \(a+b+c \ge \frac{3}{2}m\)。",
            r"a": r"<p><b>参考答案：</b></p><ol><li><strong>单跳切秩上限：</strong>任意把三个块切成“1 个块 vs 另 2 个块”，跨切分的通道数都是 \(n + n = 2n\) 比特，所以单跳检索的切秩上限为 \(2n\) 比特。</li><li><strong>三方联合上限：</strong>由三行不等式，即使允许任意渐近打包与线性代数本地过滤，三方共同同步的极限比特数也满足 \(3n \ge \frac{3}{2}m \implies m \le 2n\)（如果不打包、单步逐比特传输则上限更低）。</li><li><strong>当要求 \(m = 2.1n\) 时：</strong>任务自由度已经严格突破了 \(2n\) 的数学硬上限。这属于<strong>架构自由度装不下</strong>，而非欠拟合——继续增大训练数据或调参在数学上不可能解决，必须扩大状态维度，或在架构中显式引入高阶共享槽位。</li></ol>",
        },
    ]

    ch = {
        "id": "16-appendix-ai-systems",
        "num": 16,
        "num_label": "A5",
        "nav_num": "A5",
        "nav_title": "附录 A5：Transformer 与 LLM 应用",
        "short": "Transformer 与 LLM 应用",
        "title": "附录 A5：面向 AI 系统的延伸应用——Transformer 硬件与 LLM 算法",
        "kicker": "附录 A5 · 工程启发与边界（D 级延伸）",
        "subtitle": "将“观察点 + 凸包自由度 + Y = Z + G + L 抗误差下界”映射到二维硅片布局、量化带宽下界与长上下文多跳推理诊断。",
        "stage": "附录 · 工程延伸",
        "duration": "20 分钟",
        "prereq": ["第 0A 章直觉拆解与工具用法", "基础 Transformer / 硬件数据流概念"],
        "desc": "把算术张量几何作为理论下界基准，应用于 Transformer 芯片二维布局与量化带宽下界，以及 LLM 长上下文低秩压缩的多跳表达下界诊断。",
        "goals": [
            "把二维硅片上的 SRAM/计算核坐标、片上走线能耗与量化误差映射到算术张量几何框架",
            "理解如何用凸包半周长与“凸包内加点不增均宽”指导 Transformer 共享 KV Cache 布局",
            "理解如何用 Y = Z + G + L 诊断 LLM 低秩 KV 压缩在多跳推理上的“架构硬上限”",
            "清晰区分底层数学定理（A/B 级）与 AI 系统工程启发（D 级）的边界",
        ],
        "body": "".join(b),
        "examples": examples,
        "gate": None,
    }
    return ch
