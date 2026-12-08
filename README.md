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

[案例索引](references/atlas.md) 收录 11 篇论文的 16 张图。示例图和绘图说明采用 MIT 许可；论文原图请访问原文。
