# Knee 3D · 膝与大腿三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=knee&term=femur`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 已接上的 4 个词条都是自带骨骼模型里的骨：股骨、胫骨、髌骨、腓骨。
- 本章 12 块肌肉现在都不能在 3D 中打开，正文里已写明（AN-41）。其中股直肌、缝匠肌、股薄肌、股二头肌、半腱肌、半膜肌 6 块已经在髋部章节的附加模型里，但附加模型只有所属章节的 3D 页面会载入，膝部用不了；另外 6 块（股外侧肌、股内侧肌、股中间肌、腘肌、腓肠肌、跖肌）哪个模型里都没有。
- 韧带、半月板、髂胫束、滑囊和 17 个骨性标志也没有 3D 词条。

## 等 gui 同意的事（AN-43）

要不要给本章导出一个膝部附加模型。提议清单在本目录的 `atlas-addon.proposed.json`，共 16 组：

- 肌肉 12 组：股直肌、股外侧肌、股内侧肌、股中间肌、股二头肌（长头、短头）、半腱肌、半膜肌、缝匠肌、股薄肌、腘肌、腓肠肌（内侧头、外侧头）、跖肌。
- 韧带等 4 组：髂胫束、交叉韧带（前、后）、侧副韧带（胫侧浅部和深部、腓侧）、半月板（内侧、外侧）。

清单里的源网格名都取自画图时从 Z-Anatomy 源文件导出的网格（`figures/tools/outlines.json`），右侧（`.r`）的名字已核对存在；左侧（`.l`）按同名推定，导出时由脚本报告核对。组 id 都带 `knee-` 前缀，和髋部附加模型里同名肌肉的结构 ID 不会重复。文件名带 `.proposed`，构建和 CI 不会把它当成已启用的附加模型。

同意以后要做的：

1. 把 `atlas-addon.proposed.json` 改名为 `atlas-addon.json`。
2. 运行 `python3 site/build/atlas/build-addon.py knee --blender-python <能 import bpy 的 Python>`。现有附加模型只导出过肌肉和骨；韧带和半月板这 4 组如果导出脚本不接受，就先只导出肌肉。按导出报告里的上下范围补 `checks`，再运行 `python3 site/build/atlas/check-addon.py knee`。
3. 在 `../topic.json` 的 `viewer.terms` 里加上这些结构，把 `topic.json` 和 `content.json` 里 12 块肌肉的 `modelTermId` 接上，去掉 `content.json` 里对应的 `modelUnavailableReason`。
4. 在 3D 页面里逐个打开检查位置和左右。

另一种做法是让膝部页面同时载入髋部附加模型，这样只需要新导出 6 块肌肉；但这要改共用的 3D 程序，这次没有提议。

神经（股神经、坐骨神经及分支）在 Z-Anatomy 源文件里是曲线，不是网格，这次不提议导出；配图里的神经走行已经取自这些曲线。
