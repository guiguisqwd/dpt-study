# 3D

This chapter's 3D part (ST-7). Model mappings are in ../topic.json `viewer`.
本章的三维部分（ST-7）；模型映射写在 ../topic.json 的 viewer 中。

- Mapped from the bundled model: ribs 1–12, manubrium, body of sternum, xiphoid process, T1–T12, hip bone, sacrum, coccyx, rectus abdominis, external and internal abdominal oblique, transversus abdominis, pyramidalis, linea alba, inguinal ligament.
- 已从自带模型映射：第 1–12 肋、胸骨柄、胸骨体、剑突、第 1–12 胸椎、髋骨、骶骨、尾骨、腹直肌、腹外斜肌、腹内斜肌、腹横肌、锥状肌、白线、腹股沟韧带。
- `atlas-addon.json` is the chapter's 3D add-on (gui agreed 2026-11-29, AN-43): diaphragm, external, internal and innermost intercostal muscles, transversus thoracis, pubococcygeus, iliococcygeus and coccygeus, 15 meshes with 32 position checks. Rebuild with `python3 site/build/atlas/build-addon.py thorax-abdomen`; check with `check-addon.py thorax-abdomen`.
- `atlas-addon.json` 是本章的 3D 附加模型（gui 2026-11-29 同意，AN-43）：膈、肋间外肌、肋间内肌、肋间最内肌、胸横肌、耻骨尾骨肌、髂骨尾骨肌和尾骨肌，共 15 个网格、32 项位置检查。重新导出用 `python3 site/build/atlas/build-addon.py thorax-abdomen`，检查用 `check-addon.py thorax-abdomen`。
- Still missing: puborectalis (the source has no separate mesh) and the costal cartilages.
- 仍然缺：耻骨直肠肌（源文件里没有单独的网格）和肋软骨。
