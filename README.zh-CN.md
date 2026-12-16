# PaperFig · 科研绘图

**从论文证据到可编辑矢量图。**

面向方法图、模型架构、时序控制与实验流程的科研绘图工具。

[English](README.md) · [Agent Skill](SKILL.md) · [案例索引](docs/atlas.md)

![科研绘图工作流](assets/overview.svg)

## 示例

| 独立审计 | 滚动时域控制 |
| :---: | :---: |
| ![审计](assets/audit.svg) | ![时序](assets/horizon.svg) |
| **方法对照** | **训练与推理** |
| ![对照](assets/comparison.svg) | ![训练推理](assets/train-inference.svg) |

[全部可编辑模板](assets/) · [真实论文重绘案例](benchmark/real_papers/)。图中数值与流程均为示意，不代表实验结果。

## 使用

将整个仓库复制到支持 Agent Skills 的客户端技能目录，保留相对路径。向 Agent 提供论文、目标图及实际插入宽度，要求使用 [SKILL.md](SKILL.md)。

命令行需要 Python 3.9+ 和 Graphviz。Studio 的 PDF/PNG 导出需要 Inkscape；字体检查及 PDF 文本提取使用 Poppler。

```sh
git clone https://github.com/Serena-G-CA/draw-paper-figures.git
cd draw-paper-figures
python -m pip install -e .
paperfig render examples/independent-audit.json --out build/audit
```

编译器输出 JSON、DOT、SVG、矢量 PDF、图注和审计报告。使用 `paperfig evidence SPEC.json MANUSCRIPT.pdf --strict` 可检查图中节点与边的逐行证据引文；该检查只验证原文是否出现，不代表语义蕴含或科学正确性。可选的 Studio 支持论文导入、精确坐标编辑、节点对齐、路径修改和导出。模型规划仅在明确授权且配置凭据后发送论文文本，手动编辑无需 API。

## 绘图规范

![科研调色盘](assets/color-library.svg)

**[实时流程图配色预览 · 下载 HTML](https://raw.githubusercontent.com/Serena-G-CA/draw-paper-figures/main/assets/palette-preview.html)**：将文件保存后直接用浏览器打开，选角色、点色卡即可实时换色；支持导入符合约定的 SVG，无需服务器或独立网站。[使用说明](docs/color-library.md#live-palette-proof)。

[29 种科研色系与完整 HEX 色值](docs/color-library.md)。直接向 Agent 指定 `input=sky, contribution=paper_ochre, output=mint`，Skill 自动使用对应色值，无需启动网站。编译器参数：`--palette 'conference:input=sky,contribution=paper_ochre,output=mint'`。

先核对科学语义，再设计布局与配色。出版级图形强制使用实际 Times New Roman，不允许 Times、Tinos、Liberation Serif 等备用字体；所有可见数字、变量、公式、坐标轴刻度和数学符号必须在独立 LaTeX/TikZ 源码中用数学模式编写，并通过 `PaperFigMath` / `PaperFigText` 显式区分公式与普通文字。运行 `python -m paperfig.latex_proof FIGURE.tex --out build/latex-proof --trusted` 完成源码、XeLaTeX 编译及 PDF 字体检查后，才可标记为 publication-ready。SVG 仅作为几何编辑或预览，不能替代最终字体证明。详见[LaTeX 字体硬性规范](docs/latex-typography.md)。

[中文视觉规范](docs/style-system.zh-CN.md) · [结构分类](docs/style-system.md#figure-taxonomy) · [编译器](docs/compiler.md) · [Studio](docs/studio.md) · [印刷校样](docs/style-system.md#print-proof) · [评估](benchmark/README.md)

---

Yifan Guo（Serena Guo） · [MIT](LICENSE) · [引用](CITATION.cff) · [更新记录](CHANGELOG.md)
