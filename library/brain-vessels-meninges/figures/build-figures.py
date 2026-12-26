#!/usr/bin/env python3
"""Build the brain vessels, meninges and ventricles chapter's numbered SVG figures into library/brain-vessels-meninges/figures/.
Run from the repo root:  python3 library/brain-vessels-meninges/figures/build-figures.py [figure numbers...] [--out DIR]
Base art comes from tools/outlines.json (outlines projected from the Z-Anatomy model, copied from the cervical
and tmj chapters); brain, dura, sinuses and ventricles are hand-drawn in tools/brainshapes.py. Figures are registered by the modules in tools/figs_*.py; each module has register(fig)."""
import importlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'tools'))
import brainfig as tmjfig  # noqa: E402

OUT_DIR = Path(sys.argv[sys.argv.index('--out') + 1]) if '--out' in sys.argv else Path(__file__).resolve().parent
tmjfig.set_out(OUT_DIR)
FIGS = {}


def fig(num):
    def wrap(fn): FIGS[num] = fn; return fn
    return wrap


for path in sorted((Path(__file__).resolve().parent / 'tools').glob('figs_*.py')):
    importlib.import_module(path.stem).register(fig)

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--') and a != str(OUT_DIR)]
    for num in sorted(FIGS):
        if args and num not in args: continue
        FIGS[num]()
        print('built', num)
    if not args and OUT_DIR == Path(__file__).resolve().parent:
        rows = {num: {'oi': [dict(zip(['muscleId', 'originEn', 'originZh', 'insertionEn', 'insertionZh'], r))
                             for r in tmjfig.LABELS.get(num, [])],
                      'labels': [{'en': en, 'zh': zh} for en, zh in dict.fromkeys(tmjfig.TEXTS.get(num, []))]}
                for num in sorted(set(tmjfig.LABELS) | set(tmjfig.TEXTS))}
        (OUT_DIR / 'figure-labels.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
