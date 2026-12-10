# Scientific color library

![Color library](../assets/color-library.svg)

Choose a family by name in your prompt. Each family includes a coordinated fill, outline and text color. These original colors are not official conference palettes or sampled paper colors. No Studio, server or website is required.

## Neutral

| Family ID | Fill | Stroke | Text |
|---|---|---|---|
| `neutral` | `#F7F7F5` | `#676D70` | `#25282B` |
| `graphite` | `#DEE1E3` | `#50565C` | `#282C30` |
| `slate` | `#E4E8ED` | `#596B80` | `#273749` |
| `ivory` | `#FAF8EF` | `#77715D` | `#444032` |
| `sand` | `#F1E8D9` | `#8A714B` | `#54432D` |

## Blue & cyan

| Family ID | Fill | Stroke | Text |
|---|---|---|---|
| `blue` | `#E3ECF5` | `#496A8A` | `#29455E` |
| `paper_blue` | `#DFEAF5` | `#416990` | `#213D58` |
| `sky` | `#E0F0FA` | `#3E779E` | `#25465E` |
| `ocean` | `#DCEBF0` | `#386C81` | `#224656` |
| `ice` | `#EDF4F5` | `#537A83` | `#304D53` |
| `teal` | `#DDEDEC` | `#457575` | `#294E50` |

## Green

| Family ID | Fill | Stroke | Text |
|---|---|---|---|
| `green` | `#E3EDE5` | `#4A7458` | `#294D36` |
| `paper_teal` | `#DDEDE7` | `#39766D` | `#214B43` |
| `mint` | `#E1F1EC` | `#397A63` | `#224E40` |
| `sage` | `#E8EEDC` | `#647C43` | `#3A4B29` |
| `olive` | `#EDF0D7` | `#737D39` | `#414B22` |

## Warm

| Family ID | Fill | Stroke | Text |
|---|---|---|---|
| `amber` | `#F8EBD7` | `#89652F` | `#5D431F` |
| `paper_ochre` | `#F6E5CD` | `#976126` | `#553718` |
| `gold` | `#F9EFCB` | `#897126` | `#514112` |
| `peach` | `#F9E3D8` | `#A25B3D` | `#6A3928` |
| `coral` | `#FBE3DE` | `#A45146` | `#6D352F` |
| `red` | `#F5E4E2` | `#A05250` | `#703936` |
| `clay` | `#EADDD7` | `#895F52` | `#593D34` |

## Violet & rose

| Family ID | Fill | Stroke | Text |
|---|---|---|---|
| `purple` | `#ECE5F1` | `#765C88` | `#4D3A60` |
| `paper_violet` | `#EAE4F2` | `#735B91` | `#443357` |
| `indigo` | `#E5E7F7` | `#575C98` | `#353661` |
| `lavender` | `#F0E9F7` | `#8363A0` | `#4E3866` |
| `plum` | `#EADCEB` | `#885987` | `#543555` |
| `rose` | `#F5E3EB` | `#995A79` | `#62354A` |

## Live palette proof

[Download the self-contained HTML](https://raw.githubusercontent.com/Serena-G-CA/draw-paper-figures/main/assets/palette-preview.html) (save as `palette-preview.html`, then open locally). GitHub Markdown cannot execute arbitrary JavaScript. The file is part of the Skill repository and works offline without installation, server or network. Choose a preset, select a role, click any family, compare Original / recolored, copy the compiler argument, or save the recolored SVG. For your own figure, select a supported plain SVG and its matching `spec.json`, or a role-tagged SVG (`<g data-role="input">` etc.). Graphviz node title and Studio data-node IDs must match the spec exactly. Unsupported SVG features (external images, scripts, CSS, gradients, nested role groups) are rejected rather than silently modified. Only node paint changes; source geometry and edges remain unchanged. The preview does not certify print or color-vision accessibility.

## Use in the skill

Tell the agent: `Use draw-paper-figures; input=sky, contribution=paper_ochre, output=mint, store=lavender; routine blocks neutral.` The agent uses the exact registry values, preserves geometry and scientific relationships, and returns editable SVG/TikZ or vector PDF. Keep the role mapping across the manuscript. For arbitrary HEX, give explicit fill/stroke/text triples; check text/fill ≥ 4.5 and stroke/fill and stroke/white ≥ 3 before rendering. In native SVG/TikZ the agent can use those exact triples directly; the graph compiler accepts registry family IDs only.

For graph figures:

```sh
python -m paperfig palettes
python -m paperfig render SPEC.json --out build/custom --palette 'conference:input=sky,contribution=paper_ochre,output=mint,store=lavender'
```

Unspecified roles inherit the named preset. Overrides are per invocation and recorded in the render audit. No global color mutation. Use local labels and shapes as well as color, and proof at actual insertion size, grayscale and simulated color vision.
