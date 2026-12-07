#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generic figure helpers shared by all days."""
from .fig import *

# ------------------------------------------------------------------ 08 layers
def stack(f, x, y, w, title_en, title_zh, layers, foot_en, foot_zh):
    f.bi(x, y, title_en, title_zh, 17, INK)
    yy = y + 36
    for name_en, name_zh, h, fill, edge, note in layers:
        f.raw(f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="{fill}" stroke="{edge}" stroke-width="1.2"/>')
        f.text(x + 14, yy + h / 2 + 5, f"{name_en} {name_zh}", 14, INK, lang="zh-CN")
        if note: f.text(x + w - 12, yy + h / 2 + 5, note, 13, RED, "end", "700", "zh-CN")
        yy += h
    f.bi(x, yy + 30, foot_en, foot_zh, 13, RED)


def stack2(f, x, y, w, title_en, title_zh, layers, foot_en, foot_zh, h_min=48):
    """Layer stack with English on the first line and Chinese on the second inside every box.
    layers: [(en, zh, height, fill, edge, note)] — note is drawn as a badge on the right: a short Chinese
    string, or an (en, zh) pair drawn English first on two lines (G-01).
    A "\n" in a row's en/zh or in the footer starts a new line (all English lines, then all Chinese lines);
    give such a row enough height (about 18 px per line plus 18)."""
    f.bi(x, y, title_en, title_zh, 17, INK)
    yy = y + 40
    for en, zh, h, fill, edge, note in layers:
        h = max(h, h_min)
        f.raw(f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="{fill}" stroke="{edge}" stroke-width="1.2"/>')
        if "\n" in en or "\n" in zh:
            n = en.count("\n") + zh.count("\n") + 2
            _bi_lines(f, x + 14, yy + h / 2 + 6 - (n - 1) * 9, en, zh, 14, INK, "400", 13)
        else:
            f.bi(x + 14, yy + h / 2 - 3, en, zh, 14, INK, weight="400", gap=18, zsize=13)
        if isinstance(note, (tuple, list)):
            f.raw(f'<rect x="{x + w - 92}" y="{yy + h / 2 - 19}" width="82" height="38" rx="10" fill="#fff" stroke="{RED}" stroke-width="1.2"/>')
            f.text(x + w - 51, yy + h / 2 - 3, note[0], 12, RED, "middle", "700")
            f.text(x + w - 51, yy + h / 2 + 13, note[1], 11, RED, "middle", "600", "zh-CN")
        elif note:
            f.raw(f'<rect x="{x + w - 78}" y="{yy + h / 2 - 13}" width="68" height="24" rx="12" fill="#fff" stroke="{RED}" stroke-width="1.2"/>')
            f.text(x + w - 44, yy + h / 2 + 4, note, 13, RED, "middle", "700", "zh-CN")
        yy += h
    if "\n" in foot_en or "\n" in foot_zh:
        _bi_lines(f, x, yy + 30, foot_en, foot_zh, 14, RED, "600", 12)
    else:
        f.bi(x, yy + 30, foot_en, foot_zh, 14, RED)
    return yy


def _bi_lines(f, x, y, en, zh, size, col, weight, zsize, gap=18):
    """English lines, then Chinese lines (split at "\n"); y is the first baseline."""
    en_l, zh_l = en.split("\n"), zh.split("\n")
    for k, ln in enumerate(en_l):
        f.text(x, y + k * gap, ln, size, col, "start", weight)
    for k, ln in enumerate(zh_l):
        f.text(x, y + (len(en_l) + k) * gap, ln, zsize, ZH, "start", "400", "zh-CN")
