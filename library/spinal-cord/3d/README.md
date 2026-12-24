# 3D

本章的三维部分（ST-7）。This chapter's 3D part (ST-7).

- 没有导出新模型，`3d/` 里没有 `atlas-addon.json`。No new meshes were exported for this chapter.
- `../topic.json` 的 `viewer` 只接了自带骨骼模型里的 6 个词条：第 7 颈椎、第 1、2、4 腰椎、骶骨、尾骨。正文里的骨性标志（第 7 颈椎棘突、第 2 和第 4 腰椎棘突、骶管裂孔）打开的是整块骨。
- 脊髓、神经根、传导束、脊膜和动脉在自带模型里没有对象，这些结构的 `modelTermId` 是 `null`，阅读页不显示 3D 链接。
- 要不要加一个神经系统附加模型（脊髓、神经根）要先问 gui（AN-43）。Z-Anatomy 里的神经是曲线，`site/build/atlas/build-addon.py` 只导出网格，需要先在共用脚本里加一步把曲线转成管状网格。
- 3D 应用这次没有构建，链接没有在浏览器里打开过；词条和模型的对应由 `site/build/validate-topics.py` 检查。
