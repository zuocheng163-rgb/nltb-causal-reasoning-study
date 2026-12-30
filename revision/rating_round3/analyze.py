#!/usr/bin/env python3
"""Analysis fixed in PROTOCOL.md. Reads the finished files in received/. Usage: python3 analyze.py --part 1|2"""
import argparse
import csv
import html
import json
import os
import re
import unicodedata
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from analyze_causal96 import CLIENTS, agreement, effect, paired, sheet, wilson  # noqa: E402
from second_rater_sheet import first_pass, second_scores  # noqa: E402

DIM = "dim3_strict"
PAGES = {"caio": "for_caio/rating_page_caio.html", "cheng": "for_cheng/1_中文_286条.html", "cheng_overlap": "for_cheng/2_英文重叠_48条.html"}
squash = lambda s: re.sub(r"[\s\u200b\u2061-\u2064]+", "", unicodedata.normalize("NFKC", s))


def answers(page):
    """item id -> (visible text of the typeset answer, original text), as shown to the rater"""
    text = (HERE / PAGES[page]).read_text(encoding="utf-8")
    items = json.JSONDecoder().raw_decode(text, text.index("const D=") + 8)[0]["items"]
    return {i["id"]: (squash(html.unescape(re.sub(r"<[^>]+>", "", i["html"]))), squash(i["raw"])) for i in items}


def load(page, part):
    """blind_id -> score for part 1, or for all parts"""
    found = [f for f in (HERE / "received").glob("*.json") if re.match(rf"round3_{page}_(PART1|COMPLETE)\b", f.name)]
    path = max(found, key=lambda f: ("COMPLETE" in f.name, f.stat().st_mtime), default=None)
    if path is None:
        sys.exit(f"no finished file for {page}")
    with open(HERE / "private_do_not_open/key.csv") as f:
        key = {r["item"]: r["blind_id"] for r in csv.DictReader(f) if r["page"] == page and int(r["part"]) <= part}
    d, shown = json.loads(path.read_text(encoding="utf-8")), answers(page)
    s = {k: r for k, r in d["scores"].items() if k in key}
    bad = [k for k in key if k not in s or s[k]["score"] not in (0, 1) or (
        s[k]["score"] == 1 and not (squash(s[k]["quote"]) and any(squash(s[k]["quote"]) in t for t in shown[k])))]
    if d["format"] != "nltb-round3-2" or d["rater"] != page or bad:
        sys.exit(f"{path.name}: wrong rater or version, or invalid rows {bad}")
    print(path.name, "| final questions:", d["final"], "| not sure:", sum(r["unsure"] for r in s.values()))
    return {key[k]: r["score"] for k, r in s.items()}


def compare(name, x, y, ids, info):
    a, b = np.array([x[i] for i in ids]), np.array([y[i] for i in ids])
    inst = np.array([info[i]["instance_id"] for i in ids])
    groups, rng = [np.flatnonzero(inst == g) for g in sorted(set(inst))], np.random.default_rng(0)
    po, kappa, ac1 = agreement(list(a), list(b))
    boot = []
    for _ in range(2000):
        j = np.concatenate([groups[g] for g in rng.integers(0, len(groups), len(groups))])
        boot.append(agreement(list(a[j]), list(b[j]))[1])
    lo, hi = np.nanpercentile(boot, [2.5, 97.5]) if not np.all(np.isnan(boot)) else (np.nan, np.nan)
    print(f"{name:32} n={len(ids)} agree {100 * po:.1f}% kappa {kappa:.2f} [{lo:.2f},{hi:.2f}] AC1 {ac1:.2f} 1/0 {sum(a > b)} 0/1 {sum(a < b)}")


def show(name, labels, info):
    rows = [{**info[i], "blind_id": i} for i in labels]
    s = {i: {DIM: v} for i, v in labels.items()}
    for m in (*CLIENTS, None):
        print(f"{name:14}{m or 'pooled':18}", effect(paired([r for r in rows if m in (None, r["model"])], s, DIM)))


def rates(name, s, info):
    for p, label in (("standard", "with step"), ("no_step3", "without step")):
        g = [i for i in s if info[i]["prompt_condition"] == p]
        print(f"  {name} {label}:", wilson(sum(s[i] for i in g), len(g)))


def main(part):
    os.chdir(HERE.parent)
    info = sheet("v2_causal96_KEY_do_not_open.csv")
    caio, cheng, overlap = load("caio", part), load("cheng", part), load("cheng_overlap", 1)
    for name, s in (("Caio, English", caio), ("Cheng, Chinese", cheng), ("both", {**caio, **cheng})):
        rates(name, s, info)
        show(name[:13], s, info)
    print("\nOverlap: 48 English responses scored by both")
    ids = sorted(overlap)
    no3 = {i for i in ids if info[i]["prompt_condition"] == "no_step3"}
    for name, ii in (("all", ids), ("with step", sorted(set(ids) - no3)), ("without step", sorted(no3))):
        compare("caio vs cheng, " + name, caio, overlap, ii, info)
    disputed = {i for i in ids if caio[i] != overlap[i]}
    print("disputed:", len(disputed), "of which without step:", len(disputed & no3))
    show("Caio, overlap", {i: caio[i] for i in ids}, info)
    show("Cheng, overlap", overlap, info)
    for name, v in (("smallest drop", 1), ("largest drop", 0)):
        show(name, {i: ((v if i in no3 else 1 - v) if i in disputed else caio[i]) for i in ids}, info)
    print("\nSecondary: earlier scores")
    a = {i: int(r[DIM]) for i, r in sheet("v2_ratings_original/v2_causal96_rater_A_annoated.csv").items() if r[DIM].strip()}
    first, second = {i: int(r[DIM]) for i, r in first_pass().items()}, second_scores()
    for name, now, old in (("caio vs sheet A", caio, a), ("cheng vs sheet A", cheng, a), ("caio now vs cheng first pass", caio, first),
                           ("cheng now vs cheng first pass", cheng, first), ("caio now vs caio earlier", caio, second)):
        for p in ("standard", "no_step3"):
            ii = sorted(i for i in now if i in old and info[i]["prompt_condition"] == p)
            if ii:
                compare(f"{name}, {p}", now, old, ii, info)


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--part", type=int, choices=(1, 2), required=True, help="1: the 96 + 96 of part 1; 2: everything")
    main(args.parse_args().part)
