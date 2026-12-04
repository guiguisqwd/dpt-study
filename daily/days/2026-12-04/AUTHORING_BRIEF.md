# Authoring brief · 2026-12-04 周五

Week 8 · chapter `lumbar` (背部与腰椎 Back and lumbar spine) · rules: `standards/daily/README.md`

## Today's chapters (one per plan entry, same order; content/items/forms copied exactly from plan/weeks.json)

1. **N-7 检查操作** (新)
   - items: ["Straight leg raise test", "Crossed straight leg raise test", "Slump test", "Femoral nerve tension test", "Prone instability test", "Stork test"]
   - forms: F-1 精讲（图解 + 正文） → block `p`
2. **O-6 动作与生物力学：拉力线、力偶、节律、发力顺序** (旧的夯实)
   - items: ["Lumbopelvic rhythm 腰椎-骨盆节律", "Feedforward activation 前馈激活"]
   - forms: F-12 口述或画出走行：凭记忆讲一条神经或一块肌肉 → block `oral`

## What to write

1. `daily/days/2026-12-04/content.json` — schema `dpt-daily-pack/2`, kind `supplement`, `week` 8, `chapter` `lumbar`, `chapter_name` `背部与腰椎 Back and lumbar spine`. Each chapter carries `content`, `items`, `forms` as above plus the usual title/toc/goals/terms/blocks/bridge. Field and block definitions: `daily/CONTENT_SCHEMA.md` (v2 section); the last weekly pack is `daily/days/2026-12-03/content.json`.
2. `daily/days/2026-12-04/figures.py` — `build(out_dir)` drawing every figure in `content.figures` with `engine.figlib` (an empty build is fine when no figure is needed). To reuse a chapter figure (DL-03) call `copy_library_figure(chapter, name, out_dir, out_name)`; it strips the displacement filter the figure check rejects.
3. Consolidation (O-x): take the facts from the chapter `library/lumbar/content.json` (DL-01), do not rewrite them differently.
   New content: N-1 acupoints in `content.acupoints` with `meridian` (AN-20 to AN-24); N-5 papers come from `daily/papers/<id>.json` (block `paper`);
   N-2/N-3/N-4/N-6/N-7 need sources you actually opened (G-02); N-4 cases are teaching cases.
4. Rules: English first then Chinese; pronunciation for every English key term (content.pronunciation or engine/data/pronunciation.json); no public-health framing; archive tags (tags.vertical with fixed top levels, tags.horizontal).
5. Then run `python3 daily/pipeline.py evening --date 2026-12-04` again.
