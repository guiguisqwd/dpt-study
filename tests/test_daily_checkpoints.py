"""Checkpoint packs (standards/daily DL-16 to DL-19): compile, content checks and rendering."""
import copy, json, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "daily"))
from engine import checkpoint_pack, paths, render, schema  # noqa: E402


def cp(n, anchor="anatomy"):
    return {"title": [f"Point {n}", f"知识点 {n}"], "can": ["Say where it attaches.", "说出它附着在哪里。"],
            "q": [f"Where does structure {n} attach?", f"结构 {n} 附着在哪里？"], "a": ["On the humerus.", "在肱骨上。"],
            "anchor": anchor, "where": ["Part 01 Anatomy", "01 解剖基础"]}


SRC = {"schema": "dpt-checkpoints/1", "chapter": "shoulder",
       "groups": [{"title": ["The cuff muscles", "肩袖肌肉"], "toc": ["Cuff muscles", "肩袖四肌"], "goal": ["State the attachments.", "说出起止点。"],
                   "terms": [["Supraspinatus", "冈上肌"]], "checkpoints": [cp(1, "muscle-supraspinatus"), cp(2)]},
                  {"title": ["The nerves", "神经"], "toc": ["Nerves", "神经"], "goal": ["Name the nerves.", "说出神经。"],
                   "terms": [], "checkpoints": [cp(3, "nerve")]}]}


class CheckpointPacks(unittest.TestCase):
    def test_a_pack_compiles_without_dates_and_validates(self):
        c = checkpoint_pack.content(copy.deepcopy(SRC))
        self.assertEqual(schema.validate(c), [])
        self.assertNotIn("date", c)
        self.assertNotIn("week", c)
        self.assertEqual((c["kind"], c["chapter"], [ch["id"] for ch in c["chapters"]]), ("checkpoint", "shoulder", ["part-a", "part-b"]))
        ids = [b["id"] for ch in c["chapters"] for b in ch["blocks"] if b["t"] == "cp"]
        self.assertEqual(ids, ["A01", "A02", "B01"])
        self.assertEqual(c["title"]["en"].split(": ")[1], "3 checkpoints")
        self.assertEqual(paths.out_name(c), "checkpoint-shoulder-" + c["slug_zh"])

    def test_checks_catch_bad_packs(self):
        c = checkpoint_pack.content(copy.deepcopy(SRC))
        blocks = [b for ch in c["chapters"] for b in ch["blocks"] if b["t"] == "cp"]
        blocks[0]["ref"]["anchor"] = "no-such-part"
        blocks[1]["id"] = "B01"
        blocks[2]["a"] = ["public health", "答案"]
        c["date"] = "2026-12-20"
        errs = " | ".join(schema.validate(c))
        for want in ("no-such-part", "B01", "banned", "date"):
            self.assertIn(want, errs)
        draft = checkpoint_pack.content({**copy.deepcopy(SRC), "chapter": "hip"})
        if json.loads((ROOT / "library/hip/topic.json").read_text(encoding="utf-8")).get("status") != "published":
            self.assertTrue(any("published" in e for e in schema.validate(draft)))

    def test_a_checkpoint_card_hides_its_answer_and_links_back(self):
        c = checkpoint_pack.content(copy.deepcopy(SRC))
        with tempfile.TemporaryDirectory() as tmp:
            render.render_sections(c, {}, tmp)
            a = (Path(tmp) / "01-part-a.html").read_text(encoding="utf-8")
            md = (Path(tmp) / "01-part-a.md").read_text(encoding="utf-8")
        self.assertEqual(a.count('data-cp'), 4)                      # two cards, two Passed buttons
        self.assertIn('id="cp-A01"', a)
        self.assertIn("<details", a.split('id="cp-A01"')[1].split("</article>")[0])
        self.assertIn(render.chapter_url("shoulder") + "#muscle-supraspinatus", a)
        self.assertEqual(a.count('class="cp-pass"'), 2)
        self.assertLess(a.index("Where does structure 1 attach?"), a.index("On the humerus."))
        self.assertIn("A01", md)
        self.assertIn("Supraspinatus", a.split("Say these terms aloud")[1])

    def test_every_committed_pack_matches_its_source(self):
        for f in sorted((ROOT / "daily/checkpoints").glob("*/checkpoints.json")):
            ch = f.parent.name
            with self.subTest(chapter=ch):
                src = json.loads(f.read_text(encoding="utf-8"))
                self.assertEqual((src.get("schema"), src.get("chapter")), ("dpt-checkpoints/1", ch))
                c = json.loads((f.parent / "content.json").read_text(encoding="utf-8"))
                self.assertEqual(checkpoint_pack.content(src), c)
                self.assertEqual(schema.validate(c), [])
                B = f.parent / "build"
                if (B / "sections").exists():
                    with tempfile.TemporaryDirectory() as tmp:
                        render.render_sections(c, {}, tmp)
                        for p in Path(tmp).iterdir():
                            self.assertEqual(p.read_text(encoding="utf-8"), (B / "sections" / p.name).read_text(encoding="utf-8"), p.name)

    def test_ranges_and_listed_words_stay_on_one_line(self):
        k = render.keep_together
        nb = lambda w: f'<span class="nb">{w}</span>'
        self.assertEqual(k("roots L2–L4). An X-ray, 87–100%, 6th–11th."),
                         f"roots {nb('L2–L4')}). An {nb('X-ray')}, {nb('87–100%')}, {nb('6th–11th')}.")
        self.assertEqual(k("第6–11肋，由尺神经（C7–T1）支配"), f"第{nb('6–11')}肋，由尺神经（{nb('C7–T1')}）支配")  # Chinese may touch a range
        self.assertEqual(k('<a href="x L2–L4">see L2–L4</a>'), f'<a href="x L2–L4">see {nb("L2–L4")}</a>')  # a tag is never touched
        self.assertEqual(k("GB/T 12346-2021 and the 90-90 test"), "GB/T 12346-2021 and the 90-90 test")  # a hyphen is not a range dash

    def test_an_ipa_word_is_never_split_in_the_pronunciation_table(self):
        with tempfile.TemporaryDirectory() as tmp:
            render.render_sections(checkpoint_pack.content(SRC), {}, tmp)
            html = "".join(p.read_text(encoding="utf-8") for p in sorted(Path(tmp).iterdir()))
        cells = [c for c in html.split('<td class="ipa">')[1:]]
        self.assertTrue(cells)
        for c in cells:
            cell = c.split("</td>")[0]
            self.assertRegex(cell, r'^<span class="nb">[^ <]+</span>( <span class="nb">[^ <]+</span>)*$')

    def test_a_name_listed_as_no_model_link_gets_no_3d_link(self):
        from engine import build
        src = copy.deepcopy(SRC)
        self.assertNotIn("no_model_links", checkpoint_pack.content(src))   # packs without the list keep their content.json
        src["no_model_links"] = ["Deltoid ligament"]
        c = checkpoint_pack.content(src)
        self.assertEqual(c["no_model_links"], ["Deltoid ligament"])
        terms = build.pack_terms(c)
        self.assertIsNone(terms["deltoid ligament"])                       # the longer name is matched first and maps to no link
        self.assertEqual(terms["deltoid"], "deltoid")
        self.assertEqual(schema.validate(c, check_figures=False), [])
        c["no_model_links"] = "deltoid"
        self.assertTrue(any("no_model_links" in e for e in schema.validate(c, check_figures=False)))

    def test_the_plan_lists_only_library_chapters(self):
        plan = json.loads(paths.CP_PLAN.read_text(encoding="utf-8"))
        for ch in plan["order"]:
            self.assertTrue((ROOT / "library" / ch / "topic.json").is_file(), ch)


if __name__ == "__main__":
    unittest.main()
