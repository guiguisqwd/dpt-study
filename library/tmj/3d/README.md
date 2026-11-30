# TMJ 3D · 头面部与颞下颌关节三维部分

按 `standards/library/steps.md` 的 ST-7，每一章都有自己的 3D 部分。

现状（2026-11-29）：

- 网页借用肩部章节的 3D 程序（`library/shoulder/3d/`，`?topic=tmj&term=mandible`）。结构映射写在 `../topic.json` 的 `viewer` 里，共 30 个词条。
- 自带模型里已有的 11 个词条：下颌舌骨肌、颏舌骨肌、茎突舌骨肌、二腹肌前腹、二腹肌后腹、颧大肌、口轮匝肌、眼轮匝肌眶部、眼轮匝肌睑部、颊肌（模型拼作 Bucinator）、颈阔肌。
- 本章附加模型（gui 2026-11-29 同意，AN-43）的 19 个词条：
  - 骨 10 个：下颌骨、颞骨、颧骨、蝶骨、上颌骨、舌骨、额骨、顶骨、枕骨、鼻骨。
  - 肌肉 9 个：颞肌、翼内肌、咬肌浅部、咬肌深部、翼外肌上头、翼外肌下头、枕额肌额腹（Frontalis）、枕额肌枕腹（Occipitalis）、帽状腱膜。
- 清单是本目录的 `atlas-addon.json`，产物在 `library/shoulder/3d/public/models/`：`z-anatomy-1.4.0-tmj-addon.glb`（33 块网格，约 2.1 MB）、`tmj-addon.metadata.json`、`tmj-addon.provenance.json`。
- 重新导出：`python3 site/build/atlas/build-addon.py tmj --blender-python <能 import bpy 的 Python>`，检查是 `python3 site/build/atlas/check-addon.py tmj`。

模型和正文不完全一样的地方：

- **咬肌、翼外肌、枕额肌、二腹肌、眼轮匝肌**在模型里各分成两块网格，所以各是两个词条。肌肉卡片上不显示“Explore in 3D”按钮，改成一句说明；正文里的 superficial part / deep part、superior head / inferior head、frontal belly / occipital belly、anterior belly / posterior belly、orbital part / palpebral part 带链接。
- **21 个骨性标志**没有单独的标记点，链接打开它所在的整块骨（下颌骨、颞骨或蝶骨）。颧弓由颞骨和颧骨共同构成，链接打开颞骨。
- 关节盘、韧带和神经没有导出：神经在源文件里是曲线不是网格；关节盘和韧带这次没有问过 gui，没有加。
- 单块的骨（下颌骨、蝶骨、额骨、枕骨、舌骨）左右共用一块网格。附加模型的组名带 `tmj-` 前缀，以后别的章节再导出同一块骨时 ID 不会重复（QC-09）。

实际打开检查（2026-11-29，本地构建的 3D 页面）：`?topic=tmj&term=mandible`、`temporalis`、`masseter-superficial-part` 三个链接都能打开，颅骨和肌肉显示在正确位置，页面没有脚本报错。其余 27 个词条只做了自动检查（ID 存在、名称对应、左右不反、位置检查），没有逐个点开。
