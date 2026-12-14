# Authoring brief · 2026-12-14 周一

Week 10 · chapter `tmj` (头面部与颞下颌关节 Head, face and TMJ) · rules: `standards/daily/README.md`

## Today's chapters (one per plan entry, same order; content/items/forms copied exactly from plan/weeks.json)

1. **N-1 穴位** (新)
   - items: ["ST5 大迎 · 足阳明胃经", "GB3 上关 · 足少阳胆经", "GB14 阳白 · 足少阳胆经", "LI20 迎香 · 手阳明大肠经"]
   - forms: F-1 精讲（图解 + 正文） → block `p`
2. **O-1 肌肉：起点、止点、神经（带节段）、动作、走行句（AN-03）** (旧的夯实)
   - items: ["Masseter", "Temporalis", "Medial pterygoid", "Lateral pterygoid"]
   - forms: F-6 自测题（选择、填空、看图标注） → block `quiz`; F-7 Flashcard → block `flashcards`

## What to write

1. `daily/days/2026-12-14/content.json` — schema `dpt-daily-pack/2`, kind `supplement`, `week` 10, `chapter` `tmj`, `chapter_name` `头面部与颞下颌关节 Head, face and TMJ`. Each chapter carries `content`, `items`, `forms` as above plus the usual title/toc/goals/terms/blocks/bridge. Field and block definitions: `daily/CONTENT_SCHEMA.md` (v2 section); the last weekly pack is `daily/days/2026-12-12/content.json`.
2. `daily/days/2026-12-14/figures.py` — `build(out_dir)` drawing every figure in `content.figures` with `engine.figlib` (an empty build is fine when no figure is needed). To reuse a chapter figure (DL-03) call `copy_library_figure(chapter, name, out_dir, out_name)`; it strips the displacement filter the figure check rejects.
3. Consolidation (O-x): take the facts from the chapter `library/tmj/content.json` (DL-01), do not rewrite them differently.
   New content: N-1 acupoints in `content.acupoints` with `meridian` (AN-20 to AN-24); N-5 papers come from `daily/papers/<id>.json` (block `paper`);
   N-2/N-3/N-4/N-6/N-7 need sources you actually opened (G-02); N-4 cases are teaching cases.
4. Rules: English first then Chinese; pronunciation for every English key term (content.pronunciation or engine/data/pronunciation.json); no public-health framing; archive tags (tags.vertical with fixed top levels, tags.horizontal).
5. Then run `python3 daily/pipeline.py evening --date 2026-12-14` again.
