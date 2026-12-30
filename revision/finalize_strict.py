#!/usr/bin/env python3
"""Final strict dim3 labels for the 96 human-rated responses: unanimous score, else adjudicated score."""
import glob
import re
import sys
from collections import Counter

from analyze_causal96 import CLIENTS, OUT, agreement, effect, load, paired, sheet
from validate_ratings import DIM, read


def norm(s):
    return re.sub(r"[\s*_#`\"'“”‘’…]+", "", s or "").lower()


def main():
    key = {r["review_id"]: r for r in read("v2_adjudication_KEY_do_not_open.csv")}
    files = [f for f in glob.glob("v2_adjudication_30*.csv") if any(r[DIM].strip() for r in read(f))]
    if len(files) != 1:
        sys.exit(f"expected one completed sheet, found {files}")
    rows = read(files[0])
    source = sheet("v2_causal96_rater_B.csv")
    hkey = {r["human_id"]: r["blind_id"] for r in read("v2_human_only_KEY_do_not_open.csv")}
    human = {hkey[r["human_id"]]: r[DIM].strip() for r in read("v2_ratings_original/v2_human_only_strict.csv")}
    a = sheet("v2_ratings_original/v2_causal96_rater_A_annoated.csv")
    b = sheet("v2_ratings_original/v2_causal96_rater_B_annotated.csv")
    raw = {r["run_id"]: r for r in load(OUT["causal96"])}
    full = [{**raw[k["run_id"]], "blind_id": i} for i, k in sheet("v2_causal96_KEY_do_not_open.csv").items()]
    info = {r["blind_id"]: r for r in full}
    print(files[0], len(rows), Counter(r[DIM].strip() for r in rows), "ids ok", {r["review_id"] for r in rows} == set(key))
    adj = {}
    for r in rows:
        i = key[r["review_id"]]["blind_id"]
        s, q, text = r[DIM].strip(), r["evidence_quote"].strip(), source[i]["model_response"]
        adj[i] = s
        assert r["model_response"].split() == text.split(), r["review_id"]
        status = ("quote found" if norm(q) in norm(text) else "QUOTE NOT IN RESPONSE") if q else ("NO QUOTE" if s == "1" else "-")
        print(f"{r['review_id']} {info[i]['instance_id']} {info[i]['prompt_condition'][:3]} score {s!r} first {human[i]} A{a[i][DIM]} B{b[i][DIM]} | {status} | {q[:230]} | {r['notes'][:150]}")
    if set(adj.values()) - {"0", "1"}:
        sys.exit("some rows are not scored")
    final = {i: {DIM: adj.get(i, human[i])} for i in human}
    for name, s in (("first human pass", {i: {DIM: v} for i, v in human.items()}), ("final", final)):
        t = {m: paired([r for r in full if r["model"] == m], s, DIM) for m in CLIENTS}
        for m in CLIENTS:
            print(f"{name:17}{m[:8]:9}", effect(t[m]))
        print(f"{name:17}pooled   ", effect([x for v in t.values() for x in v]))
    for name, s in (("first human pass", {i: {DIM: v} for i, v in human.items()}), ("A", a), ("B", b)):
        for part in ("all", "no_step3"):
            ids = [i for i in final if part in ("all", info[i]["prompt_condition"])]
            x, y = [int(final[i][DIM]) for i in ids], [int(s[i][DIM]) for i in ids]
            po, k, ac = agreement(x, y)
            print(f"final vs {name} {part}: {100 * po:.1f}% kappa {k:.2f} AC1 {ac:.2f} final1/other0 {sum(p > q for p, q in zip(x, y))} final0/other1 {sum(p < q for p, q in zip(x, y))}")
    return final


if __name__ == "__main__":
    main()
