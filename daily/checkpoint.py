#!/usr/bin/env python3
"""Checkpoint packs (standards/daily/README.md DL-16 to DL-19): one pack per published library chapter, no dates.

    python3 daily/checkpoint.py make --chapter shoulder     # run every step; stops where Claude has to act
    python3 daily/checkpoint.py status [--chapter shoulder]
    python3 daily/checkpoint.py todo                         # published chapters that have no pack yet

Steps (same idea as daily/pipeline.py: the script does and checks a step, or stops, says exactly what to do and
exits with that step's code):

    author (10)        Claude writes daily/checkpoints/<chapter>/checkpoints.json (engine/checkpoint_pack.py)
    compile (20)       checkpoints.json → content.json + figures.py
    figures (21)       figures.py → build/资源 (deterministic)
    validate (20)      engine/schema.py (dpt-checkpoint-pack/1)
    build (22)         build/<pack>.html + .md
    qa (23)            Playwright: JS errors, groups, phone width, pronunciation, screenshots
    visual_review (11) Claude looks at every screenshot, then writes build/qa/visual-review.json
    site (22)          site/public/daily/checkpoints/<chapter>/ + the checkpoint index page + checkpoints/catalog.json
    publish (24)       git commit + push

The run record is daily/checkpoints/<chapter>/run.json."""
import argparse
import hashlib
import html
import json
import os
import shutil
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pipeline as P  # noqa: E402  (helpers only: sh, say, need, now, git)
from engine import build as builder, checkpoint_pack, paths, schema  # noqa: E402
from engine.render import chapter_url  # noqa: E402

STEPS = [("author", 10), ("compile", 20), ("figures", 21), ("validate", 20), ("build", 22), ("qa", 23),
         ("visual_review", 11), ("site", 22), ("publish", 24)]
CATALOG = paths.CHECKPOINTS / "catalog.json"
E = lambda s: html.escape(str(s), quote=True)


def D(chapter):
    return paths.cp_dir(chapter)


def load_run(chapter):
    p = D(chapter) / "run.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"chapter": chapter, "steps": {}, "history": []}


def save_run(run):
    (D(run["chapter"]) / "run.json").write_text(json.dumps(run, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def set_step(run, name, status, evidence=None, error=None, **extra):
    r = run["steps"].setdefault(name, {})
    r.update({"status": status, "at": P.now()})
    if evidence is not None:
        r["evidence"] = evidence
    if error is not None:
        r["error"] = error
    elif status == "done":
        r.pop("error", None)
    r.update(extra)
    run["history"].append({"at": r["at"], "step": name, "status": status})
    save_run(run)


def fingerprint(chapter):
    h = hashlib.sha256()
    for p in [D(chapter) / "checkpoints.json"]:
        if p.exists():
            h.update(p.read_bytes())
    eng = HERE / "engine"
    for p in sorted([eng / "render.py", eng / "build.py", eng / "checkpoint_pack.py", *(eng / "templates").glob("reading-*"), *(eng / "data").glob("*.json"),
                     paths.LIBRARY / chapter / "pronunciation.json", paths.LIBRARY / chapter / "topic.json"]):
        if p.is_file():
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


def page_sha(chapter):
    B = D(chapter) / "build"
    h = hashlib.sha256()
    for p in sorted(B.glob("*.html")) + sorted((B / "资源").glob("*.svg")):
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


def content(chapter):
    return json.loads((D(chapter) / "content.json").read_text(encoding="utf-8"))


# ------------------------------------------------------------------ steps
def s_author(run, ch):
    topic = paths.LIBRARY / ch / "topic.json"
    if not topic.exists():
        raise RuntimeError(f"library/{ch}/topic.json does not exist: not a library chapter")
    if json.loads(topic.read_text(encoding="utf-8")).get("status") != "published":
        set_step(run, "author", "waiting", error="chapter not published")
        return P.need(10, "the chapter is not published yet (DL-02)", [f"library/{ch}/topic.json status is not 'published'. Wait for the chapter; make no pack."])
    src = D(ch) / "checkpoints.json"
    if not src.exists():
        D(ch).mkdir(parents=True, exist_ok=True)
        set_step(run, "author", "waiting")
        return P.need(10, "write the chapter's checkpoints", [
            f"Write daily/checkpoints/{ch}/checkpoints.json (format: daily/engine/checkpoint_pack.py, rules: standards/daily/README.md DL-16 to DL-19).",
            f"Facts come only from library/{ch}/content.json (DL-01). Then run this command again."])
    set_step(run, "author", "done", evidence={"source": f"daily/checkpoints/{ch}/checkpoints.json", "fingerprint": fingerprint(ch)})
    return 0


def s_compile(run, ch):
    p = checkpoint_pack.write(ch)
    c = content(ch)
    set_step(run, "compile", "done", evidence={"content": str(p.relative_to(paths.REPO)), "groups": len(c["chapters"]), "checkpoints": builder.cp_count(c)})
    return 0


def s_figures(run, ch):
    out = D(ch) / "build" / "资源"
    if out.exists():
        shutil.rmtree(out)
    P.sh([sys.executable, str(D(ch) / "figures.py"), str(out)], cwd=D(ch))
    svgs = sorted(p.name for p in out.glob("*.svg"))
    if {n[:2] for n in svgs} != set(content(ch).get("figures", {})):
        raise RuntimeError(f"declared figures {sorted(content(ch).get('figures', {}))} != drawn {svgs}")
    set_step(run, "figures", "done", evidence={"svgs": svgs})
    return 0


def s_validate(run, ch):
    errs = schema.validate(content(ch))
    if errs:
        set_step(run, "validate", "failed", error=errs)
        return P.need(20, "checkpoints.json has problems", errs)
    set_step(run, "validate", "done", evidence=f"schema {content(ch)['schema']}: 0 problems")
    return 0


def s_build(run, ch):
    rep = builder.build_content(content(ch), D(ch) / "build", None)
    rep["chapter"] = ch
    (D(ch) / "build" / "build-report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    run["out"] = rep["out"]
    set_step(run, "build", "done", evidence=rep)
    return 0


def s_qa(run, ch):
    from PIL import Image
    B, c = D(ch) / "build", content(ch)
    qa_dir = B / "qa"
    keep = (qa_dir / "visual-review.json").read_bytes() if (qa_dir / "visual-review.json").exists() else None
    if qa_dir.exists():
        shutil.rmtree(qa_dir)
    qa_dir.mkdir(parents=True)
    if keep:  # only accepted again if the page is unchanged or re-reviewed
        (qa_dir / "visual-review.json").write_bytes(keep)
        os.utime(qa_dir / "visual-review.json", (0, 0))
    P.sh(["node", str(paths.QA_JS), str(B / f"{paths.out_name(c)}.html"), str(qa_dir)], timeout=600)
    q = json.loads((qa_dir / "qa.json").read_text(encoding="utf-8"))
    problems = []
    if q["errors"]: problems.append(f"JS errors: {q['errors'][:5]}")
    if q["overlaps"]: problems.append(f"SVG text overlaps: {q['overlaps'][:8]}")
    if q["outside"]: problems.append(f"SVG text outside its figure: {q['outside'][:8]}")
    want = [g["id"] for g in c["chapters"]]
    if q["chapters"] != want: problems.append(f"groups on page {q['chapters']} != {want}")
    if q["mobile_scroll_width"] and q["mobile_scroll_width"] > 392: problems.append(f"horizontal scroll on a phone: {q['mobile_scroll_width']}px")
    if q["terms_without_pron"]: problems.append(f"key terms without pronunciation: {q['terms_without_pron']}")
    page = (B / f"{paths.out_name(c)}.html").read_text(encoding="utf-8")
    if page.count('class="cp-card"') != builder.cp_count(c): problems.append("checkpoint cards on the page != checkpoints in content.json")
    view = qa_dir / "view"; view.mkdir()
    pieces = []
    for p in q["screenshots"] + q["figure_shots"]:
        im = Image.open(p); w, h = im.size
        if h <= 1400:
            dst = view / Path(p).name; im.save(dst); pieces.append(dst.name)
        else:
            for k, y in enumerate(range(0, h, 1300)):
                dst = view / f"{Path(p).stem}-{k + 1}.png"; im.crop((0, y, w, min(h, y + 1300))).save(dst); pieces.append(dst.name)
    (qa_dir / "view-list.json").write_text(json.dumps(pieces, ensure_ascii=False, indent=1), encoding="utf-8")
    if problems:
        set_step(run, "qa", "failed", error=problems)
        return P.need(23, "automatic QA failed: fix checkpoints.json and rerun", problems)
    set_step(run, "qa", "done", evidence={"say_buttons": q.get("say_buttons"), "mobile_scroll_width": q["mobile_scroll_width"], "views": len(pieces)})
    return 0


def s_visual_review(run, ch):
    qa_dir = D(ch) / "build" / "qa"
    vr = qa_dir / "visual-review.json"
    pieces = json.loads((qa_dir / "view-list.json").read_text(encoding="utf-8"))
    try:
        r = json.loads(vr.read_text(encoding="utf-8")) if vr.exists() else {}
    except json.JSONDecodeError as e:
        r = {}
        P.say(f"visual-review.json is not valid JSON: {e}")
    if r and r.get("verdict") == "pass" and r.get("page_sha") == page_sha(ch):
        set_step(run, "visual_review", "done", evidence={"viewed": len(r.get("viewed", [])), "notes": r.get("notes", "")[:500],
                                                         "carried_over": "page identical to the reviewed version"})
        return 0
    if r and vr.stat().st_mtime >= (qa_dir / "qa.json").stat().st_mtime:
        missing = [p for p in pieces if p not in r.get("viewed", [])]
        if r.get("verdict") == "pass" and not missing and r.get("notes"):
            r["page_sha"] = page_sha(ch)
            vr.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
            set_step(run, "visual_review", "done", evidence={"viewed": len(r["viewed"]), "notes": r["notes"][:500], "fixed": r.get("fixed", [])})
            return 0
        problems = ([f"not viewed: {missing[:10]}"] if missing else []) + ([] if r.get("verdict") == "pass" else [f"verdict: {r.get('verdict')}"]) + \
                   ([] if r.get("notes") else ["notes are empty"])
    else:
        problems = ["no visual-review.json newer than qa.json"]
    set_step(run, "visual_review", "waiting", error=problems)
    return P.need(11, "look at every screenshot", [
        f"Open each image in daily/checkpoints/{ch}/build/qa/view/ with the Read tool ({len(pieces)} images).",
        "Check: English first; every checkpoint card shows its id, title, 'You can', question and Passed button; nothing cut off or overlapping;",
        "the phone-width shots have no sideways scroll. Fix checkpoints.json and rerun if not.",
        f"Then write daily/checkpoints/{ch}/build/qa/visual-review.json:",
        '  {"reviewer": "claude", "verdict": "pass", "viewed": [<every file name from qa/view-list.json>],',
        '   "notes": "<what you checked and what you saw>", "fixed": ["<issues fixed before passing>"]}',
        "and run this command again."] + problems)


def entry(ch):
    c = content(ch)
    return {"chapter": ch, "chapter_name": c["chapter_name"], "out": paths.out_name(c), "title": c["title"], "groups": [g["toc"] for g in c["chapters"]],
            "checkpoints": builder.cp_count(c), "tags": c.get("tags", {}), "path": f"daily/checkpoints/{ch}/index.html",
            "md": f"daily/checkpoints/{ch}/{paths.out_name(c)}.md", "chapter_page": chapter_url(ch)}


def plan_order():
    return json.loads(paths.CP_PLAN.read_text(encoding="utf-8"))["order"] if paths.CP_PLAN.exists() else []


def rebuild_index():
    """site/public/daily/checkpoints/index.html + daily/checkpoints/catalog.json, in the plan's order."""
    have = [p.parent.name for p in paths.PUBLIC_CP.glob("*/index.html")]
    order = [c for c in plan_order() if c in have] + sorted(c for c in have if c not in plan_order())
    entries = [entry(c) for c in order]
    CATALOG.write_text(json.dumps({"schema": "dpt-checkpoint-catalog/1", "entries": entries}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    cards = "".join(f'''<article class="day"><div class="meta"><span>{E(e['chapter_name'])}</span><span>{e['checkpoints']} checkpoints · {len(e['groups'])} 个大知识点</span></div>
<h2><a href="./{E(e['chapter'])}/index.html">{E(e['title']['zh'])}<small>{E(e['title']['en'])}</small></a></h2>
<div class="chips">{''.join(f'<span class="chip">{E(en)}<small>{E(zh)}</small></span>' for en, zh in e['groups'])}</div>
<p class="links"><a href="./{E(e['chapter'])}/index.html">Open checkpoints · 打开 checkpoint 包 ↗</a> <a href="{E(e['chapter_page'])}">Chapter · 章节 ↗</a> <a href="./{E(e['chapter'])}/{E(e['out'])}.md">Markdown</a></p></article>''' for e in entries)
    total = sum(e["checkpoints"] for e in entries)
    page = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Checkpoint packs · Checkpoint 包</title>
<style>:root{{--paper:#faf7ef;--ground:#ede9df;--ink:#292b2a;--muted:#6c706b;--rule:#dad7cc;--accent:#42695e}}*{{box-sizing:border-box}}body{{margin:0;background:var(--ground);color:var(--ink);font:16px/1.7 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}}
main{{max-width:980px;margin:auto;padding:40px 20px 70px}}.eyebrow{{font-size:12px;letter-spacing:2px;color:var(--muted)}}h1{{font:700 38px/1.25 "Kaiti SC","STKaiti","Songti SC",serif;margin:10px 0 6px}}h1 span{{display:block;font:400 17px/1.6 -apple-system,sans-serif;color:var(--muted)}}
.progress{{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 24px}}.progress span{{background:var(--paper);border:1px solid var(--rule);border-radius:999px;padding:5px 14px;font-size:14px}}
.day{{background:var(--paper);border:1px solid var(--rule);border-radius:12px;padding:18px 20px;margin:0 0 14px}}.meta{{display:flex;justify-content:space-between;gap:12px;font-size:12.5px;color:var(--muted)}}
.day h2{{margin:6px 0 10px;font:700 25px/1.35 "Kaiti SC","STKaiti","Songti SC",serif}}.day h2 a{{color:var(--ink);text-decoration:none}}.day h2 small{{display:block;font:400 14px/1.5 -apple-system,sans-serif;color:var(--muted)}}
.chips{{display:flex;flex-wrap:wrap;gap:6px}}.chip{{border:1px solid var(--rule);border-radius:999px;padding:2px 10px;font-size:13.5px;background:#fffdf7}}.chip small{{color:var(--muted);margin-left:5px}}
.links{{margin:12px 0 0}}.links a{{color:var(--accent);font-weight:600;margin-right:14px;font-size:14px}}footer{{font-size:12px;color:var(--muted);margin-top:30px}}footer a{{color:var(--accent)}}</style></head>
<body><main><div class="eyebrow">DPT FOUNDATIONS · CHECKPOINTS</div><h1>Checkpoint 包<span>Checkpoint packs · each chapter cut into small checkpoints, English first</span></h1>
<div class="progress"><span>{len(entries)} chapters · 章</span><span>{total} checkpoints</span><span>No dates: one pack per published chapter · 不按日期，知识库发布一章就出一个包</span></div>
{cards or '<p>No checkpoint packs yet · 还没有 checkpoint 包</p>'}
<footer>Every pack is generated and checked by daily/checkpoint.py; facts come only from the library chapter. · 每个包都由 daily/checkpoint.py 生成并检查，事实只取自知识库章节。 <a href="../index.html">Daily packs · 每日学习包</a> · <a href="../../study.html">Topic library · 主题库</a></footer></main></body></html>'''
    paths.PUBLIC_CP.mkdir(parents=True, exist_ok=True)
    (paths.PUBLIC_CP / "index.html").write_text(page, encoding="utf-8")
    return {"entries": len(entries), "checkpoints": total}


def s_site(run, ch):
    c, B = content(ch), D(ch) / "build"
    stem = paths.out_name(c)
    dst = paths.PUBLIC_CP / ch
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    shutil.copy2(B / f"{stem}.html", dst / "index.html")
    shutil.copy2(B / f"{stem}.md", dst / f"{stem}.md")
    rep = rebuild_index()
    set_step(run, "site", "done", evidence=rep | {"page": f"site/public/daily/checkpoints/{ch}/index.html"})
    return 0


def s_publish(run, ch):
    P.git("add", "daily/checkpoints", "daily/plan/checkpoints.json", "site/public/daily/checkpoints", check=False)
    staged = P.git("diff", "--cached", "--name-only").stdout.split()
    if staged:
        P.git("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-m",
              f"Checkpoint pack {ch}: {run.get('out', ch)}\n\nGenerated and checked by daily/checkpoint.py; run record in daily/checkpoints/{ch}/run.json.\n\n"
              "Co-Authored-By: Claude <noreply@anthropic.com>")
    try:
        P.git("fetch", "origin", "main")
        P.git("rebase", "origin/main")
        head = P.git("rev-parse", "HEAD").stdout.strip()
        P.git("push", "origin", "HEAD:main")
        remote = P.git("ls-remote", "origin", "refs/heads/main").stdout.split()[0]
        if remote != head:
            raise RuntimeError(f"remote main {remote} != local {head}")
    except Exception as e:  # keep the commit locally; never force
        P.git("rebase", "--abort", check=False)
        head = P.git("rev-parse", "HEAD").stdout.strip()
        set_step(run, "publish", "blocked", error=str(e)[-800:], commit=head)
        return P.need(24, "GitHub push blocked", [f"Local commit {head[:10]} is kept. Error: {str(e)[-400:]}", "Report it; do not force-push."])
    set_step(run, "publish", "done", evidence={"commit": head, "pushed_to": "origin/main",
                                               "site": f"{paths.SITE_BASE}daily/checkpoints/{ch}/index.html"})
    return 0


FUN = {"author": s_author, "compile": s_compile, "figures": s_figures, "validate": s_validate, "build": s_build, "qa": s_qa,
       "visual_review": s_visual_review, "site": s_site, "publish": s_publish}


def make(ch):
    run = load_run(ch)
    fp = fingerprint(ch)
    if run.get("fingerprint") and run["fingerprint"] != fp:  # checkpoints or engine changed: everything after authoring runs again
        for name, _ in STEPS:
            if run["steps"].get(name, {}).get("status") == "done":
                run["steps"][name]["status"] = "stale"
        P.say(f"checkpoints or engine changed since the last run ({run['fingerprint']} → {fp}); every step runs again")
    for name, code in STEPS:
        if run["steps"].get(name, {}).get("status") == "done":
            continue
        P.say(f"→ {name}")
        try:
            rc = FUN[name](run, ch)
        except Exception as e:
            set_step(run, name, "failed", error=f"{type(e).__name__}: {e}")
            traceback.print_exc()
            return P.need(code, f"step {name} failed", [f"{type(e).__name__}: {str(e)[:1500]}"])
        if rc:
            return rc
        if name == "author":
            run["fingerprint"] = fingerprint(ch); save_run(run)
    if not run.get("finished") or any(h["at"] > run["finished"] for h in run["history"]):
        run["finished"] = P.now()
        save_run(run)
        push_run_record(ch)
    P.say(f"VERIFY checkpoint pack {ch}: ALL STEPS DONE")
    return 0


def push_run_record(ch):
    """The publish step commits before its own record is written; commit and push that record too."""
    f = (D(ch) / "run.json").relative_to(paths.REPO).as_posix()
    if not P.git("status", "--porcelain", "--", f).stdout.strip():
        return
    P.git("add", "--", f)
    P.git("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-m",
          f"Checkpoint pack {ch}: record the publish step\n\nCo-Authored-By: Claude <noreply@anthropic.com>")
    try:
        P.git("fetch", "origin", "main")
        P.git("rebase", "origin/main")
        P.git("push", "origin", "HEAD:main")
    except Exception as e:
        P.git("rebase", "--abort", check=False)
        P.say(f"note: the run-record commit for {ch} is kept locally (push failed: {str(e)[-300:]}). Mention it in the report.")


def published_chapters():
    out = []
    for t in sorted(paths.LIBRARY.glob("*/topic.json")):
        if json.loads(t.read_text(encoding="utf-8")).get("status") == "published" and (t.parent / "content.json").exists():
            out.append(t.parent.name)
    return out


def done(ch):
    return load_run(ch)["steps"].get("publish", {}).get("status") == "done"


def todo():
    order = plan_order()
    chs = [c for c in order if c in published_chapters()] + [c for c in published_chapters() if c not in order]
    left = [c for c in chs if not done(c)]
    P.say("checkpoint packs still to make (published chapters without a pushed pack): " + (", ".join(left) or "none"))
    return 0


def status(ch=None):
    for c in ([ch] if ch else sorted(p.name for p in paths.CHECKPOINTS.iterdir() if p.is_dir()) if paths.CHECKPOINTS.exists() else []):
        run = load_run(c)
        P.say(f"{c} · out={run.get('out')}")
        for name, _ in STEPS:
            r = run["steps"].get(name, {})
            P.say(f"    {r.get('status', 'pending'):8s} {name:14s} {str(r.get('evidence', r.get('error', '')))[:90]}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["make", "status", "todo"])
    ap.add_argument("--chapter")
    a = ap.parse_args()
    if a.cmd == "make":
        if not a.chapter:
            ap.error("--chapter is required")
        sys.exit(make(a.chapter))
    if a.cmd == "status":
        sys.exit(status(a.chapter))
    sys.exit(todo())


if __name__ == "__main__":
    main()
