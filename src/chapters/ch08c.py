# -*- coding: utf-8 -*-
"""Chapter 08C: Detailed Proof-by-Contradiction Catalog Across All ETG/ATG Problems."""
from components import callout, figure, formula, h2, h3, source_box, table
from figures import FIGURES


def build():
    body = []

    body.append(callout(
        "本章用途：全问题“目标命题—反证假设—中间证明链”逐项精解",
        r"<p>本章把 2026 年 11–12 月欧氏张量几何（ETG）与算术张量几何（ATG）公开预印本系列（Family 379、382、383、384、385、386）所研究过的全部代表性问题集中到同一套分析框架中。每一类问题均按四个固定维度逐项展开：</p>"
        r"<ol><li><strong>证明了什么：</strong>该预印本宣称建立的精确数学陈述及其范围边界；</li>"
        r"<li><strong>反证用的命题是什么：</strong>反证法中假设存在的极端反例（并明确标出弱 BSD 下半边采用正面构造而非纯反证）；</li>"
        r"<li><strong>张量编码与双边估计：</strong>如何将目标问题编码为张量 \(Y\)，几何/谱下界与反设上界各自如何导出；</li>"
        r"<li><strong>跨位回粘与矛盾触发：</strong>在单域或跨位（Adelic）设定下，具体满足什么阈值条件时触发上下界矛盾。</li></ol>"
        r"<p><strong>证据边界与形式化口径重申：</strong>底层几何与 Adelic 比较主定理属 <b>B 级</b>；所有具体前沿猜想的最终结论均属 <b>C 级（2026-11/12 未同行评议预印本声称）</b>；\(\omega = 9/4\) 的 Lean 4 形式化在<strong>无除法形式算术电路</strong>口径下完成，而 <code>[P2]</code> 一般张量界与 <code>[P3]</code> Hodge 过滤比较不在当前形式化清单内；注明“Lean 重放通过”仅代表第一层内核检验，不等价于第二层规范等价性审计与第三层期刊同行评议。</p>",
        "definition",
    ))

    # ------------------------------------------------------------------
    # 8C.1 Unified 4-step proof-by-contradiction template
    # ------------------------------------------------------------------
    body.append(h2("contradiction-template", "8C.1", "统一的四步反证逻辑链"))
    body.append(
        r"<p>除弱 BSD 猜想的下半边（需要从算术相交正面构造有理点）外，ETG 与 ATG 处理绝大多数公开问题的底层推理结构均服从同一条四步反证链：</p>"
    )

    body.append(formula(
        r"\underbrace{W(S)\,\log_2 d - \mathrm{err}(G,L)}_{\text{① 通用几何/谱下界}} \;\le\; \Phi_S\!\big(Y^{\otimes n}\big) \;\le\; \underbrace{U_{\text{反设}}(\rho, Q, H)}_{\text{② 反例上界 + ③ 跨位回粘}} \;\;\Longrightarrow\;\; \text{④ 阈值越界导出矛盾}",
        [
            (r"\text{① 通用几何/谱下界}", "与具体猜想无关：由平面欧氏价格定理、Theorem 1.1（双误差主定理）或 Theorem A.1 / 1.3 / H.1 保证，只要解析误差 \(G\) 与低秩例外 \(L\) 受控，高次张量幂 \(Y^{\otimes n}\) 的谱价格必不低于主项 \(W(S)\log_2 d\)。"),
            (r"\text{② 反设构造上界}", "假设目标命题 \(W\) 不成立，存在某种极端反例（过低复杂度的分解、非平凡代数关系、过小根基三元组或偏离临界线的零点），利用该反例构造显式分解或局部强逼近（覆盖密度 \(\rho\)、局部精度 \(Q\)）。"),
            (r"\text{③ 跨位回粘}", "在单域问题（ETG）中直接比较上下界；在数论问题（ATG）中，用乘积公式、模谱平坦空间（Theorem 5.8）与域迹乘子（Theorem 16.4，门槛 \(\rho Q \ge H/g^4\)）将局部素数位反常与全局代数高度 \(H\) 联立。"),
            (r"\text{④ 矛盾排除反例}", r"当高次幂 \(n\to\infty\) 且网格缩放 \(N\to\infty\) 使均摊余项渐近趋零时，左侧下界严格超过右侧上界，从而排除反例，证得原命题 \(W\)。"),
        ],
        label="式 (8C.1) · ETG/ATG 四步反证逻辑总链",
    ))

    body.append(figure(
        FIGURES["atg_dependency_map"](),
        34,
        "ETG / ATG 公开预印本体系的技术依赖与 Lean 形式化覆盖全景（截至 2026-12-20）。",
        read="先看左列分叉：单域 ETG 直接经由均宽与 CAT(0) 三叉星导出 Family 379（不经过 ATG）；ATG 则按技术桥梁拆成三条独立主线——Hodge 滤过/单值群对应 Family 382（含 p-adic Schanuel 与 Leopoldt/Gross–Kuz'min），Adelic 与同时比较对应 Family 383/385，模谱平坦空间与算术相交对应 Family 384/386（ERH 与弱 BSD 均不依赖 Hodge 滤过）。圆点颜色标出各节点的 Lean 覆盖差异。",
        fid="fig-atg-dependency-map",
    ))

    # ------------------------------------------------------------------
    # 8C.2 Group 1: Complexity & Combinatorics (Family 379)
    # ------------------------------------------------------------------
    body.append(h2("group-complexity", "8C.2", "第一组：计算复杂性与组合问题（Family 379 · 单域 ETG）"))
    body.append(
        r"<p>本组问题完全工作在单一固定域 \(\mathbb{F}\) 上，不涉及数域乘积公式，直接由欧氏/CAT(0) 谱平坦空间与归一化均宽 \(W(S)\) 导出矛盾（几何构造细节另见 <a href='05a-euclidean-tensor-geometry.html'>第 05A 章</a>）：</p>"
    )

    body.append(h3("cat-matmul-circuits", "1. 矩阵乘法指数（\(\omega_{\mathbb{F}} = 9/4\)）与算术电路下界"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>宣称确定矩阵乘法指数 \(\omega_{\mathbb{F}} = 9/4\)（其 Lean 4 形式化在<strong>无除法形式算术电路</strong>口径下完成），分离 Valiant 代数复杂性层次（路径、树与二维网格），并给出积和式（permanent）、哈密顿圈、有限傅里叶变换（FFT）与纸带整数乘法的渐近复杂度下界。</li>"
        r"<li><strong>反证用的命题：</strong>在矩阵乘法下界侧，反设存在复杂度指数 \(\omega < 9/4\) 的双线性矩阵乘法算法；在电路与时空问题中，反设存在多项式规模算术电路（或过低对数指数的 FFT/纸带乘法算法）计算积和式、哈密顿圈或卷积算子。</li>"
        r"<li><strong>当中怎么证明的（矩阵乘法 \(\omega = 9/4\) 需离开平坦平面）：</strong>平坦欧氏平面上任意三角形恒有 \(P/\kappa \equiv 2\)，无法突破 \(\omega \ge 2\)；完整推导改在<strong>零面积弯曲 \(\mathrm{CAT}(0)\) 三叉星（度量树，臂长 \(a_1,a_2,a_3\)）</strong>中进行（详见 <a href=\'05a-euclidean-tensor-geometry.html#p1-tripod-9-4\'>第 05A 章 §5A.2.4</a>）：（1）<strong>上界 \(\omega \le 9/4\)</strong>：通过共享腿分离引理（离散傅里叶过滤 + 二次对角退化 \(t^{(p-m)^2}\) 将半直和拆分为真直和与自由连线）、离散凹性与 \(a^{4/3}\) 多项式乘法界，导出并联电阻折扣 \(\kappa \ge a_1+a_2+a_3 - (\sum a_i^{-1})^{-1}\)，在等臂点 \(a_i=1\) 处得 \(\kappa\ge 8/3\) 与 \(P/\kappa \le 6/(8/3) = 9/4\)；（2）<strong>下界 \(\omega \ge 9/4\)（反证链）</strong>：反设 \(\omega < 9/4 \to\) 模极大理想约化至有限域 \(K \to\) 禁止等臂三叉星取到 \(\kappa = 8/3 \to\) 迫使 \(\mathbb{P}^1\) 上三动点构成的球面张量在 \(\mathrm{CAT}(0)\) 谱空间中呈零漂移 \(\to\) 由 Strassen 对偶导出张量幂压缩定理 \(\to\) 施加于列表互异（Element Distinctness）三价比特张量网络，违背无条件切分路由体积下界，导出矛盾；（3）<strong>其余电路与网格分离</strong>：则将积和式、Valiant 层次与图灵机轨迹编码为网格或时空张量网络，用归一化均宽 \(W(S)\) 下界与电路门直和/张量积上界对比导出矛盾。</li>"
        r"</ul>"
    )

    body.append(h3("cat-sunflower", "2. 向日葵猜想（极值组合）"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>宣称给出不含 \(r\)-向日葵的 \(w\)-一致集族规模的紧渐近上界。</li>"
        r"<li><strong>反证用的命题：</strong>反设存在规模超过阈值、却完全不含 \(r\)-向日葵的集族 \(\mathcal{F}\)。</li>"
        r"<li><strong>当中怎么证明的：</strong>将集族的成员-集合关联矩阵推广为 \(r\)-阶关联张量 \(Y_{\mathcal{F}}\) 并置于对称点位构型 \(S\) 上；“不存在 \(r\)-向日葵”意味着任意 \(r\) 个集合的成对交集不能退化为统一花心，由此可将 \(Y_{\mathcal{F}}^{\otimes n}\) 分解为受控支撑的低秩块之和，压低谱价格上界；与 \(\mathrm{CAT}(0)\) 凸性及共享标签几何下界冲突，导出矛盾。</li>"
        r"</ul>"
    )

    body.append(table(
        ["问题（Family 379）", "证明了什么（C 级宣称）", "反证假设（排除的反例）", "核心推导工具"],
        [
            ["矩阵乘法指数", "\\(\\omega_{\\mathbb{F}} = 9/4\\)（无除法电路 Lean 口径）", "存在指数 \\(\\omega < 9/4\\) 的矩阵乘法算法", "弯曲 \\(\\mathrm{CAT}(0)\\) 三叉星 + 共享腿分离/并联电阻折扣 + 球面张量/列表互异压缩反证"],
            ["Valiant 层次与积和式电路", "分离路径/树/网格层次；积和式与哈密顿圈超多项式下界", "存在多项式规模算术电路计算积和式或模拟网格张量", "二维网格均宽缩放 + 电路门直和/张量积上界"],
            ["FFT 与纸带整数乘法", "确定 FFT 线性电路与纸带乘法的精确对数指数", "存在对数指数低于下界的 FFT 电路或纸带算法", "时空通信轨迹张量网络 + 凸包均宽下界"],
            ["向日葵猜想", "不含 \\(r\\)-向日葵集族的紧规模上界", "存在超大且无 \\(r\\)-向日葵的集族", "关联张量受控支撑分解 + \\(\\mathrm{CAT}(0)\\) 凸性下界"],
        ],
        caption="表 8C.1 · 第一组（计算复杂性与组合）反证结构速览",
    ))

    # ------------------------------------------------------------------
    # 8C.3 Group 2: Transcendence & Diophantine Geometry (Family 382, 383, 385)
    # ------------------------------------------------------------------
    body.append(h2("group-diophantine", "8C.3", "第二组：超越数论与丢番图几何（Family 382、383、385 · Adelic 比较）"))
    body.append(
        r"<p>从本组开始进入数域与整数环，必须同时处理阿基米德位的解析截断误差与非阿基米德位的整除性，完整启用双误差刚性（Theorem 1.1）、Adelic 比较（Theorem A.1 / 1.3）、Hodge 过滤比较（Theorem H.1）与乘积公式：</p>"
    )

    body.append(h3("cat-schanuel", "3. Schanuel 猜想、\(p\)-adic Schanuel 与奇 \(\zeta\) 值代数无关性（Family 382）"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>（a）Schanuel 猜想：若 \(z_1,\dots,z_n \in \mathbb{C}\) 在 \(\mathbb{Q}\) 上线性无关，则 \(\operatorname{tr.deg}_{\mathbb{Q}}\mathbb{Q}(z_1,\dots,z_n,e^{z_1},\dots,e^{z_n}) \ge n\)（及对应的 \(p\)-adic 版本）；（b）所有奇数 \(\zeta(3),\zeta(5),\zeta(7),\dots\) 在 \(\mathbb{Q}\) 上代数无关，并给出单值群控制周期代数关系的一般定理。</li>"
        r"<li><strong>反证用的命题：</strong>反设上述超越次数严格小于 \(n\)（即 \(z_i\) 与 \(e^{z_i}\) 满足过多的非平凡代数方程），或反设存在非零有理系数多项式在若干奇 \(\zeta\) 值 / 周期处取值为 \(0\)。</li>"
        r"<li><strong>当中怎么证明的：</strong>（1）<strong>张量编码</strong>：将反设代数关系诱导的指数多项式系数（或混合 Tate 动机周期矩阵）打包为定义在有限生成环/数域上的高阶张量 \(Y\)；（2）<strong>反设上界</strong>：在阿基米德位（或 \(p\)-adic 位）上，利用指数函数或周期积分的泰勒级数截断，将代数关系转化为“主项消失 + 极小范数解析截断误差 \(G\) + 受控低秩例外 \(L\)”的分解 \(Y^{\otimes m}=Z+G+L\)，大幅压低该位上的谱价格；（3）<strong>跨位下界与矛盾</strong>：结合所有其余位上的代数高度上界 \(H\)，套用 Theorem 1.1（双误差刚性）与 Theorem A.1（Adelic 比较）或 Theorem H.1（Hodge 过滤比较）；当打包阶数足够高时，几何主项下界严格超过反设诱导的总上界，矛盾排除代数关系（注：2026-12-19 MIT 的 Andrew Sutherland 已发布 Schanuel Lean 核查日志）。</li>"
        r"</ul>"
    )

    body.append(h3("cat-mt-leopoldt", "4. Mumford–Tate 猜想与 Leopoldt / Gross–Kuz'min 猜想（Family 382）"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>宣称阿贝尔簇的 \(\ell\)-adic 伽罗瓦群像的李代数与 Mumford–Tate 群一致；以及数域单位群在 \(p\)-adic 对数下的秩不退化（Leopoldt 与 Gross–Kuz'min 猜想）。</li>"
        r"<li><strong>反证用的命题：</strong>反设 \(\ell\)-adic 伽罗瓦群严格真包含于 Mumford–Tate 群（存在额外的 \(\ell\)-adic 不变张量而非 Hodge 类），或反设数域基本单位的 \(p\)-adic 对数满足非平凡 \(\mathbb{Q}_p\)-线性关系。</li>"
        r"<li><strong>当中怎么证明的：</strong>将上同调杯积与周期比较同构编码为多线性张量；由 Theorem H.1（Hodge 过滤比较）与 Adelic 比较把阿基米德位的 Hodge 权重与非阿基米德位的 \(\ell\)-adic / \(p\)-adic 局部表示联立。反设退化会在非阿基米德位制造出反常的低秩塌缩或额外零化关系，压低该位谱价格并违背 Adelic 比较的全局下界。</li>"
        r"</ul>"
    )

    body.append(h3("cat-abc-vojta", "5. abc 猜想、Vojta 猜想、强 Bombieri–Lang 与有效 Zilber–Pink（Family 383）"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>宣称给出互素整数三元组 \(a+b=c\) 的显式有效 abc 上界、有界次数点的有效 Vojta 截断高度不等式、强 Bombieri–Lang 猜想以及混合 Shimura 簇上的有效 Zilber–Pink 猜想。</li>"
        r"<li><strong>反证用的命题：</strong>反设存在违背显式高度界的极端三元组 \(a+b=c\)（即 \(\max(|a|,|b|,|c|)\) 远大于 \(\operatorname{rad}(abc)^{1+\varepsilon}\)），或反设一般型簇上存在反常密集的有理点序列。</li>"
        r"<li><strong>当中怎么证明的：</strong>（1）由反例三元组 \(a+b=c\)（或有界次数有理点）构造带位置数域张量 \(Y\)；（2）在整除 \(abc\) 的有限素数位上，由于素因子高次幂集中（\(\operatorname{rad}(abc)\) 过小），每个素数位都提供极高的 \(p\)-adic 整除阶 \(v_p\)，导致张量在素数位上出现强模退化；（3）在阿基米德位控制矩阵范数与截断误差，放入 \(N\times N\) 二维格点盒中应用 Theorem 1.1 双误差刚性与乘积公式，使素数位总退化与阿基米德位规模共同突破几何下界，导出矛盾。</li>"
        r"</ul>"
    )

    body.append(h3("cat-beal", "6. Beal 猜想与完美幂和方程（Family 385，2026-12-14）"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>宣称丢番图方程 \(A^x + B^y = C^z\)（\(x,y,z \ge 3\) 为整数）不存在互素正整数解（费马大定理为其 \(x=y=z\) 特例），并同步覆盖正 Nagell–Ljunggren 方程、带号 Catalan 方程与 Erdős–Mollin–Walsh 猜想。</li>"
        r"<li><strong>反证用的命题：</strong>反设存在满足 \(\gcd(A,B,C)=1\) 且 \(x,y,z \ge 3\) 的正整数解 \((A,B,C,x,y,z)\)。</li>"
        r"<li><strong>当中怎么证明的：</strong>直接调用 <code>[P4]</code> 的<strong>同时 Adelic 比较（Theorem 1.3）与 Smith 因子不等式</strong>，结合同伴论文的射影直线绝对谱高度不等式：反设解的高次幂结构在所有素数位上强制产生同步高幂次整除因子（拉高 Smith 因子侧的算术下界），而三项加性关系 \(A^x+B^y=C^z\) 在阿基米德位压低了共享张量的几何上界，二者在同时比较下矛盾（注：2026-12-15 Sutherland 独立重放 Beal Lean 核查通过）。</li>"
        r"</ul>"
    )

    body.append(table(
        ["问题（Family 382 / 383 / 385）", "证明了什么（C 级宣称）", "反证假设（排除的反例）", "核心推导工具"],
        [
            ["Schanuel 与奇 \\(\\zeta\\) 值", "指数超越次数下界；奇 \\(\\zeta\\) 值代数无关", "存在过多非平凡代数关系", "指数/周期张量 + 泰勒截断 \\(G\\) + Theorem 1.1 / A.1 / H.1"],
            ["Mumford–Tate 与 Leopoldt", "\\(\\ell\\)-adic 像等于 MT 群；\\(p\\)-adic 调节子非零", "伽罗瓦像真小或单位 \\(p\\)-adic 对数相关", "Hodge 过滤比较（Theorem H.1）+ Adelic 比较"],
            ["abc / Vojta / Zilber–Pink", "显式 abc 界、有效 Vojta 与强 Bombieri–Lang", "存在 \\(\\operatorname{rad}(abc)\\) 过小三元组或密集反常有理点", "素数位高幂次退化 + 二维格点盒 + Theorem 1.1 与乘积公式"],
            ["Beal 与完美幂和方程", "\\(A^x+B^y=C^z\\)（\\(x,y,z\\ge 3\\)）无互素正整数解", "存在互素正整数高次幂解", "同时 Adelic 比较（Theorem 1.3）+ Smith 因子不等式"],
        ],
        caption="表 8C.2 · 第二组（超越数论与丢番图几何）反证结构速览",
    ))

    # ------------------------------------------------------------------
    # 8C.4 Group 3: Analytic Number Theory & Arithmetic Geometry (Family 384, 386)
    # ------------------------------------------------------------------
    body.append(h2("group-analytic-arith", "8C.4", "第三组：解析数论与算术几何（Family 384、386 · 模谱平坦空间与算术相交）"))
    body.append(
        r"<p>本组问题调动了 ATG 中最深的算术部件——模谱平坦空间（Theorem 5.8）、二维格点盒缩放、Minkowski 域迹乘子（Theorem 16.4）以及算术相交理论：</p>"
    )

    body.append(h3("cat-erh", "7. 广义黎曼猜想 ERH（Family 384，Dedekind \(\zeta\) 函数）"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>宣称所有数域的 Dedekind \(\zeta\)-函数的非平凡零点均位于临界线 \(\operatorname{Re}(\rho)=1/2\) 上（蕴含经典黎曼猜想 RH）。</li>"
        r"<li><strong>反证用的命题：</strong>反设存在某个数域的 Dedekind \(\zeta\)-函数具有实部严格大于 \(1/2\)（即偏离临界线）的非平凡零点 \(\rho_0\)。</li>"
        r"<li><strong>当中怎么证明的：</strong>（1）<strong>素数位偏置</strong>：由显式公式，越界零点 \(\rho_0\) 在素数理想分布中诱发主项级振荡偏置，使得在覆盖密度为 \(\rho\) 的一大族素数位上，可以构造出精度为 \(Q\) 的格点盒张量局部近似；（2）<strong>模退化控制</strong>：使用 <code>[P2]</code> §9–§15 的<strong>模谱平坦空间（Theorem 5.8）</strong>与二维 \(N\times N\) 格点盒缩放（均摊边界误差为 \(O(1/N)\to 0\)）控制正特征 \(\mathbb{F}_p\) 下的张量谱界；（3）<strong>域迹回粘与矛盾</strong>：借助 Minkowski 凸体定理构造非零域迹乘子 \(\xi\)（Theorem 16.4），一旦有效逼近阶满足阈值 \(\rho Q \ge H/g^4\)（其中 \(H\) 为张量对数代数高度上界，\(g\) 为价格间隙），局部素数位上的反常逼近便转化为全局上界，与 Theorem 1.1 的几何下界冲突，从而排除越界零点（2026-12-12/14 Rubinstein 与 Sutherland 独立 Lean 内核重放通过）。</li>"
        r"</ul>"
    )

    body.append(h3("cat-bsd", "8. 弱 BSD 秩猜想、椭圆曲线 RH 与 \(\Sha\) 有限性（Family 386，2026-12-19）"))
    body.append(
        r"<ul>"
        r"<li><strong>证明了什么：</strong>Family 386 共 4 篇预印本：（a）896 页主论文宣称对所有 \(E/\mathbb{Q}\) 成立弱 BSD 秩等式 \(\operatorname{rank}E(\mathbb{Q}) = \operatorname{ord}_{s=1}L(E,s)\)（明确注明<strong>未确定一般情形的首项 Taylor 系数</strong>）；（b）985 页椭圆曲线 \(L\)-函数及其对称幂黎曼猜想（所有零点位于 \(\operatorname{Re}(s)=1\)）；（c）602 页数域上所有阿贝尔簇 Tate–Shafarevich 群 \(\Sha\) 有限性；（d）79 页正特征除子 Tate 猜想与全局函数域完整 BSD 公式。</li>"
        r"<li><strong>反证用的命题 vs. 正面构造：</strong>"
        r"<ul>"
        r"<li><strong>椭圆曲线 RH（反证）：</strong>反设 \(L(E,s)\) 存在实部偏离 \(1\) 的非平凡零点；</li>"
        r"<li><strong>弱 BSD 上半边 \(\operatorname{rank}E(\mathbb{Q}) \le \operatorname{ord}_{s=1}L(E,s)\)（反证）：</strong>反设存在 \(m\) 个线性无关有理点，但 \(L(E,s)\) 在 \(s=1\) 处的前 \(m\) 个 Taylor 系数不全为零；</li>"
        r"<li><strong>弱 BSD 下半边 \(\operatorname{rank}E(\mathbb{Q}) \ge \operatorname{ord}_{s=1}L(E,s)\)（正面构造）：</strong>不走纯反证，由前 \(m\) 个 Taylor 系数为零出发，从算术相交中正面构造 \(m\) 个线性无关有理点；</li>"
        r"<li><strong>\(\Sha\) 有限性与除子 Tate 猜想（反证）：</strong>反设存在无限个局部平凡但全局非平凡的齐性空间（或非代数生成的 Tate 除子类）。</li>"
        r"</ul></li>"
        r"<li><strong>当中怎么证明的：</strong>首先由同伴 985 页论文建立有限域上 Frobenius 图相交理论的算术类比，结合 ATG 跨位双边估计证明椭圆曲线 RH，精确钉住各素数位点计数的解析侧；随后在主论文中拆解秩等式：上半边利用有理点高度与跨位估计迫使前 \(m\) 阶导数消失，下半边从算术相交恢复零点重数并构造出 \(m\) 个独立有理点，绕过 Gross–Zagier 与 Kolyvagin 仅限解析秩 \(\le 1\) 的障碍（2026-12-20 MIT 的 Andrew Sutherland 独立重放 <code>WeierstrassCurve.Affine.Rat.weakBSD</code>、<code>finite_tateShafarevich</code>、提取出的 <code>EllipticRH.lean</code> 及函数域完整 BSD，全部 48/48 项检验通过；高次对称幂 RH 与任意维 Tate 猜想未形式化）。</li>"
        r"</ul>"
    )

    body.append(table(
        ["问题（Family 384 / 386）", "证明了什么（C 级宣称）", "反证假设 / 构造方向", "核心推导工具与验证状态"],
        [
            ["广义黎曼猜想 ERH", "Dedekind \\(\\zeta\\)-函数零点均满足 \\(\\operatorname{Re}(\\rho)=1/2\\)", "反设存在 \\(\\operatorname{Re}(\\rho_0)>1/2\\) 的零点", "模谱平坦空间（Theorem 5.8）+ 格点盒 + 域迹 \\(\\rho Q\\ge H/g^4\\)（Rubinstein / Sutherland 重放通过）"],
            ["椭圆曲线 \\(L\\)-函数 RH", "\\(E/\\mathbb{Q}\\) 的 \\(L(E,s)\\) 及对称幂零点均在 \\(\\operatorname{Re}(s)=1\\)", "反设存在偏离 \\(\\operatorname{Re}(s)=1\\) 的零点", "Frobenius 图相交算术类比 + 跨位双边估计（<code>EllipticRH.lean</code> 8/8 通过）"],
            ["弱 BSD 秩猜想", "\\(\\operatorname{rank}E(\\mathbb{Q})=\\operatorname{ord}_{s=1}L(E,s)\\)（首项系数未定）", "上半边反证；下半边正面构造 \\(m\\) 个有理点", "椭圆曲线 RH + 双向不等式 + 算术相交恢复零点重数（Sutherland 12-20 通过）"],
            ["\\(\\Sha\\) 有限性与函数域完整 BSD", "数域阿贝尔簇 \\(\\Sha\\) 有限；正特征除子 Tate 猜想与函数域完整 BSD", "反设无限局部-全局阻碍或非代数 Tate 除子类", "局部-全局 Adelic 比较 + 正特征除子 Tate 猜想（Sutherland 48/48 包含）"],
        ],
        caption="表 8C.3 · 第三组（解析数论与算术几何）反证与构造结构速览",
    ))

    body.append(callout(
        "附注：CM 阿贝尔簇 Hodge 猜想（2026-09-30）的时间线说明",
        r"<p>OpenAI 仓库中《<i>The rational Hodge conjecture for CM abelian varieties</i>》发布于 2026-09-30（早于 11-24 的 <code>[P1]</code> 欧氏张量几何与 12-11 的 <code>[P2]</code> 算术张量几何），属于前期独立代数几何路线而非由 ATG 直接推出的结果；一般光滑射影簇的 Hodge 猜想至今仍未解决。关于 ATG（Theorem H.1）与 Hodge 猜想、BSD 猜想的三方关系，见 <a href='08b-hodge-bsd-atg.html'>第 08B 章</a>。</p>",
        "note",
    ))

    body.append(source_box(
        "<b>本章参考与核查来源：</b>"
        "OpenAI Math Release <code>history.md</code>（2026-11-24 Family 379、2026-12-12 Family 382–384、2026-12-14 Family 385、2026-12-19 Family 386）；"
        "Andrew Sutherland (MIT) 独立 Lean 核查页（<a href='https://math.mit.edu/~drew/erh/' target='_blank' rel='noopener'>ERH</a> · <a href='https://math.mit.edu/~drew/beal/' target='_blank' rel='noopener'>Beal</a> · <a href='https://math.mit.edu/~drew/schanuel/' target='_blank' rel='noopener'>Schanuel</a> · <a href='https://math.mit.edu/~drew/openai-bsd/' target='_blank' rel='noopener'>Weak BSD</a>）；"
        "Michael Rubinstein (Waterloo) ERH 导读。"
    ))

    examples = [
        {
            "title": "按四步反证链拆解 Schanuel 猜想与 ERH 的工具差异",
            "level": "证明结构 · 中级",
            "badge": "teal",
            "q": (
                r"<p>对照 §8C.3 中的 Schanuel 猜想与 §8C.4 中的 ERH，请分别写出两者在式 (8C.1) 四步反证链中的：</p>"
                r"<ol><li>反证假设所引入的“极端反例”是什么？</li>"
                r"<li>为何 ERH 必须额外动用模谱平坦空间（Theorem 5.8）与域迹乘子（Theorem 16.4），而 Schanuel 猜想主要依赖 Theorem 1.1 与 Theorem A.1？</li></ol>"
            ),
            "hint": (
                r"<p>比较两者“反常上界”来自哪个位：Schanuel 的反例在单一复嵌入（或单一 \(p\)-adic 位）通过多项式恒等式与泰勒截断给出极小值；ERH 的反例则表现为分布在一族素数位上的统计偏置。</p>"
            ),
            "a": (
                r"<ol>"
                r"<li><strong>极端反例：</strong>Schanuel 猜想反设 \(z_1,\dots,z_n, e^{z_1},\dots,e^{z_n}\) 的超越次数严格小于 \(n\)（存在过多的非平凡代数关系）；ERH 反设 Dedekind \(\zeta\)-函数存在实部严格大于 \(1/2\) 的非平凡零点。</li>"
                r"<li><strong>工具差异的原因：</strong>Schanuel 猜想的反例直接给出了复数位上指数多项式张量的微小解析误差 \(G\)，因此只需将复数位上界与代数高度通过 Theorem 1.1（双误差刚性）和 Theorem A.1（Adelic 比较）联立即可触发矛盾；而 ERH 的越界零点体现为在正密度素数集合（正特征 \(\mathbb{F}_p\)）上产生的素数计数偏置，必须先用模谱平坦空间（Theorem 5.8）控制大量有限素数位上的模 \(p\) 退化，再用域迹乘子（Theorem 16.4，满足 \(\rho Q \ge H/g^4\)）把分散在素数位上的局部逼近阶回粘为全局数域上的矛盾。</li>"
                r"</ol>"
            ),
        },
        {
            "title": "辨析纯反证路线与弱 BSD 下半边“正面构造”的结构差异",
            "level": "逻辑辨析 · 进阶",
            "badge": "accent",
            "q": (
                r"<p>在本章列出的 8 类问题中，为什么前 7 类（\(\omega\) 下界、电路下界、向日葵、Schanuel、abc、Beal、ERH）都可以完全写成“假设反例存在 \(\to\) 导出上下界矛盾”的纯反证结构，而弱 BSD 猜想的下半边（\(\operatorname{ord}_{s=1}L(E,s) \ge m \Rightarrow \operatorname{rank}E(\mathbb{Q}) \ge m\)）却不能仅靠排除反例了事？</p>"
            ),
            "hint": (
                r"<p>对比“证明某个坏对象不存在（全称否定命题）”与“证明存在 \(m\) 个线性无关的有理点（存在性命题）”。</p>"
            ),
            "a": (
                r"<p>复杂度下界、代数无关性、abc/Beal 无解以及 RH 无越界零点，在逻辑形式上都是<strong>全称否定命题</strong>（断言某类极端对象不存在）。因此只需反设该坏对象存在，并用它制造出违反几何/Adelic 刚性下界的反常上界，即可由矛盾直接收尾。</p>"
                r"<p>弱 BSD 的下半边则是<strong>高阶存在性命题</strong>：给定 \(L(E,s)\) 在 \(s=1\) 处有 \(m\) 阶零点，必须保证 \(E(\mathbb{Q})\) 中真正存在 \(m\) 个线性无关的有理点。在 Family 386 中，ATG 与跨位估计先在同伴论文中通过反证确立椭圆曲线 RH（钉住解析侧），但要跨过 Gross–Zagier 与 Kolyvagin 的解析秩 \(\le 1\) 障碍、确保高阶零点对应真实有理点，仍须借助算术相交理论从零点重数中正面构造出这 \(m\) 个独立点。</p>"
            ),
        },
    ]

    return {
        "id": "08c-atg-proof-catalog",
        "num": 8,
        "num_label": "08C",
        "nav_num": "08C",
        "short": "ATG 全问题反证总览",
        "nav_title": "ATG 全问题证明结构总览：目标、反设与证明链",
        "title": "第 08C 章：ATG 全问题证明结构总览（证明了什么、反证假设与中间推导链）",
        "subtitle": "按复杂性、超越/丢番图与解析数论/算术几何三组，逐项精解 Family 379–386 全部 8 类问题的反证逻辑与证据边界",
        "desc": "系统精解 ETG 与 ATG 全部代表性研究问题，逐项展开宣称证明的命题、反证使用的反设以及从张量编码到导出矛盾的完整中间推导链。",
        "kicker": "全景精解 · 目标、反设与证明链",
        "stage": "全景精解",
        "duration": "40–50 分钟",
        "prereq": ["第 05A 章 ETG", "第 08A–08B 章"],
        "goals": [
            "掌握 ETG/ATG 统一的四步反证逻辑链（通用下界 → 反设上界 → 跨位回粘 → 阈值矛盾）",
            "能逐项复述 8 大类问题各自排除的反例、张量编码方式以及调用的核心定理",
            "区分纯反证型全称否定命题与弱 BSD 下半边“反证定解析侧 + 算术相交正面构造”的结构差异",
        ],
        "gate": None,
        "body": "\n".join(body),
        "examples": examples,
    }
