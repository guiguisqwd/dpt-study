# Cervical 3D · 颈部与颈椎三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=cervical&term=sternocleidomastoid`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 自带模型里已有、已经接上的词条：胸锁乳突肌、前中后斜角肌、颈长肌、头长肌、头前直肌、头外侧直肌；寰椎、枢椎、第 3 到第 7 颈椎、第 1 肋。14 个骨性标志通过所在的椎骨或第 1 肋打开。
- 本章附加模型（2026-11-29 导出，`atlas-addon.json`）补上的词条：头夹肌、颈夹肌、头半棘肌、颈半棘肌、头后大直肌、头后小直肌、头上斜肌、头下斜肌，以及枕骨。枕髁、枕外隆凸、上项线、下项线 4 个骨性标志通过枕骨打开。
- 仍然**没有**：颞骨，所以乳突不能在 3D 中打开（头面部一章的头部附加模型里有颞骨，但每一章的 3D 页面只载入自己的附加模型）。椎间孔由上下两块椎骨围成，没有单独的词条。

## 附加模型

gui 2026-11-29 对补 3D 模型的问题说“都做”，据此导出。文件：

- 清单：`atlas-addon.json`（9 组，17 块网格）。
- 输出：`library/shoulder/3d/public/models/z-anatomy-1.4.0-cervical-addon.glb`（约 0.5 MB）、`cervical-addon.metadata.json`、`cervical-addon.provenance.json`。
- 重新导出：`python3 site/build/atlas/build-addon.py cervical --blender-python <能 import bpy 的 Python>`，检查：`python3 site/build/atlas/check-addon.py cervical`。

名字和源文件不一样的地方（导出前用 `renameSourceObjects` 改名，provenance 里保留原名）：

- 头半棘肌：Z-Anatomy 没有这个名字的网格，用的是它叫作 “Spinalis capitis muscle” 的那块。这块网格贴着中线，从枕骨到大约第 7 颈椎；起自上胸椎的部分模型里没有，肌肉卡片上已写明。
- 颈夹肌、颈半棘肌：源文件用 “colli”，改成本章用的 “cervicis”。
- 四块枕下肌：源文件的词序是 “Rectus posterior major capitis muscle” 这一类，改成国际解剖学名词的词序。

位置检查（AN-42）写在清单的 `checks` 里，共 23 条，按寰椎、枢椎和几块颈胸椎的上下端核对每块肌肉和枕骨。2026-11-29 在本地构建的 3D 页面里逐个打开过这 9 个词条，都能显示、位置在颈后部；默认是前面观，要点“Posterior”才看得清。

神经和血管（颈丛、枕神经、椎动脉）在 Z-Anatomy 源文件里是曲线或没有，没有导出。
