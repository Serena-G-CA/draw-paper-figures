# Draw Paper Figures · 论文流程图

从论文的方法段、公式或已有草图生成可编辑的科研插图。适用于架构图、训练与推理对照、时序决策、实验筛选和局部放大。作者：Yifan Guo（Serena Guo）。

将整个目录复制到支持 Agent Skills 的客户端的技能目录，保留 SKILL.md 及其相对路径。也可直接将 SKILL.md 与 references/atlas.md 提供给绘图助手。

**试用提示**  
“用 draw-paper-figures 根据下面的方法画单栏 Figure 1。开发集生成候选规则，独立审计集只参与风险检验。通过则接受，否则暂缓。输出可编辑源文件、矢量 PDF 和英文图注。”

![独立审计示例](assets/audit.svg)

示例图注：A candidate rule is frozen on development data and evaluated on an independent audit set. The test outcome determines whether the candidate is accepted or withheld.

用 Graphviz 重建示例：
```sh
dot -Tsvg assets/audit.dot -o assets/audit.svg
dot -Tpdf assets/audit.dot -o audit.pdf
```

[案例索引](references/atlas.md) 收录 24 篇论文的 30 张图引用。示例图和绘图说明采用 MIT 许可；论文原图请访问原文。

## 可编辑模板

| 想解释的问题 | 入口 | 改图时先确认 |
|---|---|---|
| 观测了多久，计划了多久，实际执行了多久？ | [机器人时序 SVG](assets/horizon.svg) | 当前时刻和下一次重规划时刻 |
| 加入安全过滤器后，策略的哪一步变化？ | [方法对照 SVG](assets/comparison.svg) | 两个分支是否真的共用同一控制器 |
| 候选规则能否通过独立审计？ | [审计流程 DOT](assets/audit.dot) | 审计数据第一次进入流程的位置 |

![机器人重规划时序](assets/horizon.svg)

![共享控制器的方法对照](assets/comparison.svg)

两张 SVG 模板均为 240 pt 宽，可在 Inkscape 中直接编辑文字、方框和箭头。模板中的时间范围是说明性设定。投稿前参见[印刷尺寸校样步骤](references/print-proof.md)。

### 通信时延与消息陈旧度

![异步消息在过滤时刻的信息边界](assets/message-age.svg)

[可编辑 SVG](assets/message-age.svg) 中，邻居在第 2 拍采样并发送，本机在第 4 拍收到，在第 5 拍使用。传输耗时 2 拍，使用时消息年龄为 3 拍。下半图明确过滤器读取的是第 2 拍的邻居状态。这里假设两端共享时钟，所有数字仅用于说明。若算法外推邻居状态，应增加显式预测节点。

### 验证模板

在仓库根目录运行 `python3 scripts/check_templates.py`。需要 Python 3.9+、Graphviz、Inkscape 和 Poppler 命令行工具。检查会重新导出四张图，核对关键标签，并比较三个原生 SVG 与导出 PDF 的页面尺寸。文字遮挡、箭头含义和论文事实仍需逐图复核。


[English documentation](README.md)

## 科研图形编译器

在仓库根目录运行 `python -m paperfig validate examples/independent-audit.json` 检查图形规范；安装 Graphviz 后运行 `python -m paperfig render examples/independent-audit.json --out build/audit` 导出可编辑 DOT、SVG、矢量 PDF、图注和检查报告。支持信息边界与禁止路径检查，不替代人工论文核对。参见 [规范文档](docs/compiler.md)。

## 配色与结构规范

基于 Serena Guo 原始 8 篇论文、13 张图拆解，新增 [七组配色与七类论文角色映射](references/style-system.md)、[12 种图形骨架](references/layout-taxonomy.md)、[分类案例库](references/atlas.md)。原创色板与原文报告的色值分开；新增案例依据图注和方法，未重新提取色值。全文固定角色映射，灰阶及色觉模拟仍需人工检查。

![配色](assets/palette-guide.svg)

[完整中文绘图设计规范](references/style-system.zh-CN.md)

原创图统一 Times New Roman 优先，新增字体与有效字号检查；实际嵌入字体需另行验证。

## v0.4 布局搜索与案例检索

`paperfig render examples/independent-audit.json --out build/auto --layout auto --palette audit` 比较六种布局候选，保留原始科学语义，记录所有候选评分和失败原因。默认仍使用固定方向。

`paperfig atlas "forecasting time grid" --limit 5` 检索已有24篇论文案例的结构化记录，包含原文链接、图号、迁移原则和误导风险。未增加未核验的论文或实测效果。

## PaperFig Studio v0.5 预览版

运行 `paperfig studio` 打开本地编辑器。导入 PDF、DOCX、Markdown、LaTeX 或文本，选择目标会议/期刊和实际插入宽度。可通过配置的模型自动生成带原文证据的 JSON 图稿，也可直接导入人工/Agent 图稿。支持拖拽节点、0.1 pt 数值编辑、配色、箭头端口与折点、标签位置、图注和证据，导出 SVG、PDF、PNG 及审计包。Nature 图像生成式 AI 政策有明确限制，本配置禁用 AI 自动规划。论文文本仅在明确授权模型调用后才发送，导出的 project.json 包含原文，请勿未经授权分享。[详细安装与使用](docs/studio.md)。

## 0.5.1 几何优化

自动布局将估计的箭头交叉纳入候选排序；Studio 自动路径尝试绕开其他节点，保留人工设置的弯折点。审计报告交叉边对及不完整状态，仍需人工检查。

## 0.5.2 可复现布局对照实验

运行 `python3 scripts/run_layout_benchmark.py --out build/layout-benchmark`，对五个合成图形案例进行固定/自动布局配对测试，保留矢量图、审计、运行时间及指标。此测试不代表真实论文的人工视觉质量评价。

## 0.5.3 精细编辑

参考节点对齐、等宽等高、适应画布宽度、快捷键撤销重做、自动边标签避让、标签与节点碰撞警告及数据库存储图形。保留手动坐标及科学语义约束。
