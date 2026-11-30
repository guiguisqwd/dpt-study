# Ankle-foot 3D · 小腿、踝与足三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=ankle-foot&term=talus`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 自带模型里已有、已经接上的 12 块骨：胫骨、腓骨、距骨、跟骨、足舟骨、骰骨、内侧楔骨、中间楔骨、外侧楔骨、第 1 跖骨、第 2 跖骨、第 5 跖骨。
- 自带模型没有小腿和足的任何肌肉，所以本章有自己的附加模型（`atlas-addon.json`，2026-11-29 导出）：18 块肌肉和跟腱，共 19 组、42 块网格（左右各 21 块）。gui 2026-11-29 对 3D 附加模型的问题回答“都做”（AN-43）。
- 16 块肌肉在肌肉卡片上直接有 “Explore in 3D” 按钮。另外 3 块通过正文里的链接打开：腓肠肌在模型里分成内侧头、外侧头两块网格（正文里的 medial head、lateral head 带链接）；踇短屈肌分成内侧、外侧两块（正文里的 medial belly、lateral belly 带链接）；小趾展肌在模型里的名字是 “Abductor digiti minimi of foot”，正文里的肌名带链接。跟腱是单独的词条。
- 韧带、神经和 13 个骨性标志没有单独的 3D 词条。

## 重新导出

```sh
python3 site/build/atlas/build-addon.py ankle-foot --blender-python <能 import bpy 的 Python>
python3 site/build/atlas/check-addon.py ankle-foot
```

输出在 `library/shoulder/3d/public/models/`：`z-anatomy-1.4.0-ankle-foot-addon.glb`（约 1.7 MB）、`ankle-foot-addon.metadata.json`、`ankle-foot-addon.provenance.json`。

## 模型和正文不完全一致的地方（实测，详见 `atlas-addon.json` 的 `mappingNotes`）

- 趾长伸肌的网格在踝上方就结束了，到四趾的肌腱不在这块网格里。
- 踇长伸肌的肌腱网格停在踇趾近节趾骨上方，没有到远节趾骨。
- 腓肠肌两个头和比目鱼肌的网格都在小腿中段结束，下面由单独的跟腱网格接到跟骨。

## 没有导出的

蚓状肌、骨间肌、踇收肌、小趾短屈肌、踇短伸肌和腘肌在源文件里也有网格，正文只在表格里提到它们，这次没有导出；神经在源文件里是曲线，不是网格，配图里的神经走行已经取自这些曲线。
