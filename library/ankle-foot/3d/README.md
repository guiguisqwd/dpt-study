# Ankle-foot 3D · 小腿、踝与足三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=ankle-foot&term=talus`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 自带模型里已有、已经接上的 12 块骨：胫骨、腓骨、距骨、跟骨、足舟骨、骰骨、内侧楔骨、中间楔骨、外侧楔骨、第 1 跖骨、第 2 跖骨、第 5 跖骨。
- 自带模型**没有**小腿和足的任何肌肉。所以本章 18 块肌肉现在都不能在 3D 中打开，肌肉卡片上已写明（AN-41）。韧带、神经和 13 个骨性标志也没有单独的 3D 词条。

## 等 gui 同意的事（AN-43）

要不要给本章导出一个小腿和足的附加模型。提议清单在本目录的 `atlas-addon.proposed.json`，共 19 组：

- 小腿 12 块肌肉：胫骨前肌、踇长伸肌、趾长伸肌、第三腓骨肌、腓骨长肌、腓骨短肌、腓肠肌（内侧头、外侧头）、比目鱼肌、跖肌、胫骨后肌、趾长屈肌、踇长屈肌。
- 足 6 块肌肉：踇展肌、趾短屈肌、小趾展肌、足底方肌、踇短屈肌（内侧头、外侧头）、趾短伸肌。
- 跟腱 1 组。

清单里的源网格名已对照 Z-Anatomy 源文件核对过，都存在。文件名带 `.proposed`，构建和 CI 不会把它当成已启用的附加模型。

同意以后要做的：

1. 把 `atlas-addon.proposed.json` 改名为 `atlas-addon.json`。
2. 运行 `python3 site/build/atlas/build-addon.py ankle-foot --blender-python <能 import bpy 的 Python>`，再运行 `python3 site/build/atlas/check-addon.py ankle-foot`。
3. 在 `../topic.json` 的 `viewer.terms` 里加上这些肌肉，把 18 块肌肉的 `modelTermId` 接上，去掉对应的 `modelUnavailableReason`。
4. 在 3D 页面里逐个打开检查位置和左右。

没有放进提议的：蚓状肌、骨间肌、踇收肌、小趾短屈肌、踇短伸肌和腘肌在源文件里也有网格，正文只在表格里提到它们，这次不提议导出；神经在源文件里是曲线，不是网格，配图里的神经走行已经取自这些曲线。
