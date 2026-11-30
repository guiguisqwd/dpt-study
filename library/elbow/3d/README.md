# Elbow 3D · 肘与上臂三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=elbow&term=humerus`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 自带模型里已有、已经接上的 3 个词条：肱骨、尺骨、桡骨。21 个骨性标志都能打开所在的整块骨，但没有单独的标记点，正文里已写明（AN-41）。
- 9 块肌肉现在都**不能**在 3D 中打开（`modelTermId` 为空，卡片上写明原因）：
  - 肱二头肌、肱肌、喙肱肌、肱三头肌：网格在肩部章节的附加模型里，目前只有肩部章节可以用它的 ID。
  - 肘肌、肱桡肌、旋前圆肌、旋后肌、旋前方肌：仓库里任何模型都没有。

## 等 gui 同意的事（AN-43）

1. 要不要给本章导出一个肘部附加模型。提议清单在本目录的 `atlas-addon.proposed.json`，共 5 组肌肉：肘肌、肱桡肌、旋前圆肌（浅头、深头）、旋后肌、旋前方肌。清单里的源网格名已对照 Z-Anatomy 源文件核对过，都存在。文件名带 `.proposed`，构建和 CI 不会把它当成已启用的附加模型。
2. 上臂 4 块肌肉（肱二头肌、肱肌、喙肱肌、肱三头肌）怎么接：让本章直接用肩部附加模型里已有的网格（不新增模型文件，但要改共用的 3D 程序，让一章能读另一章的附加模型），还是在肘部附加模型里再导出一份（多约 4 组网格，文件变大）。建议前者。

同意以后要做的：

1. 把 `atlas-addon.proposed.json` 改名为 `atlas-addon.json`。
2. 运行 `python3 site/build/atlas/build-addon.py elbow --blender-python <能 import bpy 的 Python>`，再运行 `python3 site/build/atlas/check-addon.py elbow`。
3. 在 `../topic.json` 的 `viewer.terms` 里加上这些肌肉，把 `content.json` 里对应肌肉的 `modelTermId` 接上，去掉 `modelUnavailableReason`。
4. 在 3D 页面里逐个打开检查位置和左右。

神经和血管在 Z-Anatomy 源文件里是曲线，不是网格，这次不提议导出；配图里的神经走行已经取自这些曲线。
