# Elbow 3D · 肘与上臂三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=elbow&term=humerus`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 骨：肱骨、尺骨、桡骨来自自带模型。21 个骨性标志都能打开所在的整块骨，但没有单独的标记点，正文里已写明（AN-41）。
- 肌肉：9 块肌肉都能在 3D 中打开，共 13 个词条。
  - 肘部附加模型（本章导出，清单 `atlas-addon.json`）：肘肌、肱桡肌、旋前圆肌浅头和深头、旋后肌、旋前方肌。5 块肌肉，左右共 12 个网格，约 400 KB。
  - 肩部附加模型（共用，不重复导出）：肱二头肌长头和短头、肱肌、喙肱肌、肱三头肌长头、外侧头、内侧头。`../topic.json` 的 `viewer.sharedAddons: ["shoulder"]` 让本章一起载入肩部附加模型。
- 分头的肌肉（肱二头肌、肱三头肌、旋前圆肌）在模型里每个头是单独的一块，没有“整块肌肉”的词条。肌肉卡片上写明这一点，从起点一行里各个头的名称打开（`content.json` 的 `modelLinks`），做法和髋关节章节一样。
- Z-Anatomy 把旋前圆肌的两个头叫 superficial head 和 deep head，对应正文的肱骨头（humeral head）和尺骨头（ulnar head），见清单的 `mappingNotes`。

## 重新导出

```sh
python3 site/build/atlas/build-addon.py elbow --blender-python <能 import bpy 的 Python>
python3 site/build/atlas/check-addon.py elbow
```

清单里的 14 条位置检查（和肱骨、尺骨、桡骨的相对位置，左右各查一遍）全部通过。导出后在 3D 页面里逐个打开看过位置和左右，记录见 `../制作记录.md`。

## 没有做的

神经和血管在 Z-Anatomy 源文件里是曲线，不是网格，没有导出；配图里的神经走行已经取自这些曲线。
