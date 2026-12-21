# 算术张量几何：从小学到教授级的学习地图

在线站点：<https://hana-ame.github.io/arithmetic-tensor-geometry/>

这是一个关于 **Arithmetic Tensor Geometry（算术张量几何）** 的交互式学习网站。它不是把一篇论文压缩成百科条目，而是把所需知识从小学的“长度与标签”一路搭到研究生与前沿论文级别，并逐层检查是否跳步、是否借用了未解释的概念、是否把预印本中的新结果说成成熟教科书结论。

## 学什么

课程共 17 个章节页（含 4 篇全书附录，加首页共 18 页）、10 道解锁式先修门禁、140 道例题与习题（主线 54 道 + 附录 86 道）：

| 阶段 | 章节 | 内容 |
| --- | --- | --- |
| 起点 | 00 术语与边界 | 四份一手预印本、证据等级、路线图与术语禁区 |
| 起点 | 00A 直觉拆解与工具用法 | 剥离通信/价格比喻、3 观察点+3 变量模型、Strassen 二次恒等式 3/2 构造与工具流水线 |
| 小学 | 01 标签与半周长 | 站点与标签、共享标签、平均宽度、半周长 |
| 高中 | 02 向量、矩阵与秩 | 欧氏空间、张量积与矩阵乘法、展平矩阵与秩 |
| 本科 | 03 张量积与线性变换 | 简单张量与张量分解、矩阵三元组、秩与展平 |
| 数论 | 04 数域与乘积公式 | 数域赋值、p-adic 绝对值、乘积公式、高度 |
| 专题 | 4A 高斯素数 | Z[i] 欧几里得除法与唯一分解、两平方和定理的 Wilson + UFD 证明、高斯素数三族分类、65 的分解与共轭配对 |
| 几何 | 05 谱点与平面几何 | 谱点公理、共享标签价格、均宽、凸集几何价格 |
| 前沿 I | 06 两种误差与秩界 | 双误差主定理 Theorem 1.1、秩界 Theorem 2.1、格点盒压缩 |
| 前沿 II | 07 Adelic 比较与 Hodge | Adelic 比较 Theorem A.1、局部间隙、Hodge 过滤声明 |
| 前沿 III | 08 整张证明地图 | 四部分论文地图、CAT(0)、域迹分解、术语边界 |
| 验收 | 09 综合验收 | 十阶段不跳步自检表（含 4A 专题）+ 8 道跨章综合例题（含提示与参考答案） |
| 工具 | 10 符号总表 | 所有符号的首次出现、含义与易混符号对照 |
| 工具 | 11 文献与声明 | 一手来源、版本日期、证据分级与引用范围 |
| 附录 | A1 张量几何基础（Ch 00–03） | 完整收录 book.pdf Ch 00–03 与全部 18 道习题（0.1–3.4）详解 |
| 附录 | A2 均宽、谱点与选点（Ch 04–07） | 完整收录 book.pdf Ch 04–07 与全部 19 道习题（4.1–7.4）详解 |
| 附录 | A3 双误差、域迹与 Adelic（Ch 08–13） | 完整收录 book.pdf Ch 08–13（含域迹迁移）与全部 29 道习题（8.1–13.5）详解 |
| 附录 | A4 四大数论应用与边界（Ch 14–17） | 完整收录 book.pdf Ch 14–17（C 级）与全部 20 道习题（14.1–17.5）详解 |
| 附录 | A5 Transformer 硬件与 LLM 算法应用 | D 级工程延伸：二维硅片布局能耗下界、量化带宽红线与长上下文多跳压缩诊断 |

## 站点特点

- **不跳步**：每个学习阶段有前置说明与自检门禁，未通过时本章正文、例题与下一页按钮保持锁定，10 道门禁全部答对方可解锁；第 9 章给出逐级“通过标准”。
- **公式可读**：全站使用本地打包的 MathJax（`tex-svg.js`，离线可用）；每个展示公式紧贴一张“符号表”，逐项解释符号、下标与取值。
- **33 幅直观 SVG 插图**：包括共享标签与位、凸包均宽、切秩、p-adic 树、高斯整数格点、带余除法几何、两平方和圆上的格点、高斯素数复平面分布、Adelic 间隙、CAT(0) 中点不等式、域迹分解等；另有可拖动滑块观察投影宽度的互动控件。
- **54 道例题与参考答案**：各章配有分层例题与完整答案；4A 专题有 6 道高斯素数分层例题，第 9 章 8 道跨章综合题带提示与折叠参考答案。
- **证据分级**：明确区分 A 级（标准数学）、B 级（2026 年预印本定理）、C 级（预印本声称的应用）、D 级（教学类比），不把预印本结论包装成成熟学科。
- **不造概念**：只使用原始预印本与标准数学文献中出现的术语；第 0 章表 0.2 逐条核对 leg（腿）、site（站点）、placed tensor、shared label、wire、price（价格）的原文出处与引文，第 10 章符号总表覆盖 4A 高斯整数符号；对“算术张量流形”“张量黎曼曲率”等未出现概念明确列为禁区。

## 学术边界

**Arithmetic Tensor Geometry 是 2026 年 11–12 月 OpenAI Math 预印本系列提出的研究框架，不是已经教材化的传统学科。** 截至 2026-12-16，这些预印本未检索到期刊同行评议记录；本站对前沿内容的定位是“按原文准确讲解 + 标明证据状态”，而不是宣称其已获独立验收。

一手来源：

- [Euclidean geometry in the asymptotic spectrum of tensors (2026-11-24)](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)
- [Arithmetic tensor geometry (2026-12-11)](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf)
- [Adelic comparison for tensors and Hodge filtrations (2026-12-11)](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf)
- [Simultaneous adelic comparison and arithmetic tensor geometry (2026-12-14)](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf)
- 教学综述与讲义（二手材料）：
  - Pengbin Feng, *Arithmetic Tensor Geometry and the Cost of Sharing Information*, arXiv:2612.21913v1, <https://arxiv.org/abs/2612.21913v1>
  - @perelman020306, *Arithmetic Tensor Geometry Done Right*, <https://perelmanai.github.io/atg/>

## 本地构建

页面是纯静态 HTML/CSS/JS，由 Python 标准库脚本从 `src/` 生成到 `docs/`：

```bash
python src/build.py
```

构建后会打印统计，并写入 `docs/build-manifest.md`。本地预览：

```bash
python -m http.server 8765 --bind 127.0.0.1 --directory docs
# 打开 http://127.0.0.1:8765/
```

## 目录结构

```text
.
├── src/
│   ├── build.py            # 构建 + 校验（章节 id、图号、门禁、公式与符号块统计）
│   ├── components.py       # 页面骨架、公式卡、符号表、例题、门禁组件
│   ├── figures.py          # 33 幅手写 SVG 插图与互动控件骨架
│   ├── assets/             # style.css、app.js、vendor/tex-svg.js
│   └── chapters/ch00.py–ch11.py（含 ch04a.py 高斯素数专题）
├── docs/                   # 构建产物，即 GitHub Pages 站点源
│   ├── index.html
│   ├── chapters/*.html
│   ├── assets/
│   ├── .nojekyll
│   └── build-manifest.md
└── README.md
```

## 部署

GitHub Pages 直接使用 `docs/` 目录发布（分支 `main`，目录 `/docs`），无需 GitHub Actions。`docs/.nojekyll` 保证以下划线开头的路径不被 Jekyll 忽略。

## 说明

- 站点为教学用途整理；前沿部分的定理编号、版本与证据状态以预印本原文为准。
- 每道门禁与例题的答案都给出推导或判断依据；若发现笔误，欢迎在仓库提 issue。