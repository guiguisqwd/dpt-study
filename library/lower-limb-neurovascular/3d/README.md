# Nerves and vessels of the lower limb 3D · 下肢神经血管三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-12-21）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，例如 `?topic=lower-limb-neurovascular&term=femur`）。结构映射写在 `../topic.json` 的 `viewer` 里。
- 本章没有导出新的模型，也没有自己的 `atlas-addon.json`。它用 `viewer.sharedAddons` 借用另外三章已经导出的附加模型：`hip`、`knee`、`ankle-foot`。
- 接上的词条共 32 个，名字和各章原来的词条一致：
  - 骨 7 个：髋骨、股骨、髌骨、胫骨、腓骨、距骨、跟骨。
  - 肌 25 个：围成通道的缝匠肌、耻骨肌、长收肌、大收肌（卡片上有“Explore in 3D”按钮）；作为边界或鞘内肌肉在正文里带链接的腰大肌、髂肌、股薄肌、半腱肌、半膜肌、股二头肌长头和短头、股内侧肌、腘肌、跖肌、腓肠肌内外侧头、胫骨前肌、踇长伸肌、趾长伸肌、腓骨长肌、腓骨短肌、比目鱼肌、胫骨后肌、趾长屈肌、踇长屈肌。
- 13 个标志里有 11 个是骨性标志，没有单独的 3D 标记，链接打开它所在的那块骨；腹股沟韧带和腹股沟中点是软组织标志，没有 3D。
- 没有 3D 的：本章的主角，也就是全部动脉、静脉、淋巴结、神经，以及股鞘、屈肌支持带、各处筋膜和穴位。

## 血管和神经没有 3D（AN-43，等 gui 决定）

血管和神经在 Z-Anatomy 源文件里是曲线，不是网格。现有的导出脚本（`site/build/atlas/build-addon.py`）只导出网格，所以它们在 3D 里看不到。本章配图里的血管和神经走行已经取自这些曲线（`figures/tools/outlines.json` 的 `curves`，共 118 条）。

要让它们进 3D，需要给共用导出脚本加一步“把曲线加粗成管状网格”，再导出一份下肢血管神经附加模型。这和神经丛章节（PR #40）提出的是同一件事，做一次两章都能用。它属于新增模型，按 AN-43 先问 gui，这次没有做。

## 没有做的检查

没有在本机构建 3D 程序，32 个链接一个都没有点开。词条定义取自髋、膝、小腿踝足三章已经通过校验并上线的词条，`python3 site/build/validate-topics.py --topic lower-limb-neurovascular` 通过。
