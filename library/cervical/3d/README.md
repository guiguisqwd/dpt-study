# Cervical 3D · 颈部与颈椎三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=cervical&term=sternocleidomastoid`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 自带模型里已有、已经接上的词条：胸锁乳突肌、前中后斜角肌、颈长肌、头长肌、头前直肌、头外侧直肌；寰椎、枢椎、第 3 到第 7 颈椎、第 1 肋。14 个骨性标志通过所在的椎骨或第 1 肋打开。
- 自带模型**没有**：头夹肌、颈夹肌、头半棘肌、颈半棘肌、四块枕下肌，以及枕骨和颞骨。所以这 8 块肌肉和枕髁、枕外隆凸、上项线、下项线、乳突 5 个骨性标志现在不能在 3D 中打开，正文里已写明（AN-41）。椎间孔由上下两块椎骨围成，没有单独的词条。

## 等 gui 同意的事（AN-43）

要不要给本章导出一个颈后部附加模型。提议清单在本目录的 `atlas-addon.proposed.json`，共 9 组：

- 肌肉 8 组（左右各一）：头夹肌、颈夹肌、头半棘肌、颈半棘肌、头后大直肌、头后小直肌、头上斜肌、头下斜肌。
- 骨 1 组：枕骨。

清单里的源网格名取自画图时从 Z-Anatomy 源文件导出的网格名单，都存在。源文件把头半棘肌的网格叫作 “Spinalis capitis muscle”，颈夹肌和颈半棘肌用 “colli” 命名。文件名带 `.proposed`，构建和 CI 不会把它当成已启用的附加模型。

同意以后要做的：

1. 把 `atlas-addon.proposed.json` 改名为 `atlas-addon.json`。
2. 运行 `python3 site/build/atlas/build-addon.py cervical --blender-python <能 import bpy 的 Python>`，再运行 `python3 site/build/atlas/check-addon.py cervical`。
3. 在 `../topic.json` 的 `viewer.terms` 里加上这些肌肉和枕骨，把 8 块肌肉和枕骨上 4 个骨性标志的 `modelTermId` 接上，去掉对应的 `modelUnavailableReason`。乳突在颞骨上；头面部一章的头部附加模型如果获批，颞骨从那里取。
4. 在 3D 页面里逐个打开检查位置和左右，尤其是头半棘肌那块网格的形状。

神经和血管（颈丛、枕神经、椎动脉）在 Z-Anatomy 源文件里是曲线或没有，这次不提议导出。
