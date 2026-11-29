# Wrist and hand 3D · 腕与手三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=wrist-hand&term=scaphoid`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 自带模型里已有、已经接上的 27 个词条（另有附加模型的 18 个词条，见下）：
  - 骨 15 个：桡骨、尺骨、8 块腕骨、5 块掌骨。
  - 手内肌 12 个：拇短展肌、拇短屈肌浅头、拇短屈肌深头、拇对掌肌、拇收肌斜头、拇收肌横头、小指展肌、小指短屈肌、小指对掌肌、蚓状肌、骨间掌侧肌、骨间背侧肌。
- 拇短屈肌和拇收肌在模型里各分成两块网格，所以各是两个词条，和髋部股二头肌长头、短头的做法一样。这两块肌的卡片不显示“Explore in 3D”按钮，正文里的 superficial head、deep head、oblique head、transverse head 带链接。
- 小指展肌、小指短屈肌、小指对掌肌、蚓状肌和两组骨间肌在模型里的名字和本章肌名不完全一样（例如模型写 Abductor digiti minimi of hand），校验规则不允许卡片直接挂按钮，所以卡片上写明原因，正文里的肌名可以打开模型。
- 9 个骨性标志（桡骨茎突、桡骨背结节、桡骨尺切迹、尺骨头、尺骨茎突、手舟骨结节、大多角骨结节、钩骨钩、第 1 掌骨底）接到所在的那块骨上，3D 里高亮的是整块骨，不是标志点本身。
- 指骨在自带模型里是按每一节单独命名的 14 块网格，本章没有逐节建词条，所以“指骨”这一条现在不能打开。
- 自带模型没有跨腕的 15 块前臂肌，2026-11-29 已为本章导出附加模型补上（见下）。

## 前臂附加模型（2026-11-29 导出）

gui 对各章附加模型的问题说“都做”（协调线程转达）。清单是本目录的 `atlas-addon.json`，共 15 组、每侧 18 块网格：桡侧腕屈肌、掌长肌、尺侧腕屈肌（肱头、尺头）、指浅屈肌（肱尺头、桡头）、指深屈肌、拇长屈肌、桡侧腕长伸肌、桡侧腕短伸肌、指伸肌、小指伸肌、尺侧腕伸肌（肱头、尺头）、拇长展肌、拇短伸肌、拇长伸肌、示指伸肌。颜色用本章配图里同一块肌的颜色。

- 输出：`library/shoulder/3d/public/models/z-anatomy-1.4.0-wrist-hand-addon.glb`（约 1.4 MB）和同目录的 `wrist-hand-addon.metadata.json`、`wrist-hand-addon.provenance.json`。
- 和肘章附加模型（肘肌、肱桡肌、旋前圆肌、旋后肌、旋前方肌）没有重复的网格。肘章以后要显示这些前臂肌，在它的 `topic.json` 的 `viewer.sharedAddons` 里列出 `wrist-hand` 即可，不用再导出。
- 位置检查 33 条（每块网格是否贴着它起点所在的骨、肌腱是否越过桡骨远端），`python3 site/build/atlas/check-addon.py wrist-hand` 通过。
- 12 块单网格的肌，卡片上有“Explore in 3D”按钮。尺侧腕屈肌、指浅屈肌、尺侧腕伸肌各是两块网格、两个词条，卡片不显示按钮，卡片下方那一段正文里的头名带链接。
- 已在本机构建 3D 程序并打开 `?topic=wrist-hand&term=flexor-carpi-radialis`、`extensor-digitorum`、`flexor-carpi-ulnaris-ulnar-head` 三个链接：前臂肌和手一起显示，选中的肌高亮，页面没有报错。其余链接没有逐个点开。
- 重新导出：`python3 site/build/atlas/build-addon.py wrist-hand --blender-python <能 import bpy 的 Python>`。

神经（正中神经、尺神经、桡神经）在 Z-Anatomy 源文件里是曲线，不是网格，没有导出；配图里的神经走行已经取自这些曲线。
