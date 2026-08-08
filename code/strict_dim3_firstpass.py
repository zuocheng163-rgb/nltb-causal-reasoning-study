#!/usr/bin/env python3
"""
Strict-dim3 first-pass re-scorer for the unified 20-item Tier-4 ablation (120 responses).

Context: under the LENIENT dim3 standard adopted in Section 4.9/4.11 of the paper
("naming and applying a governing relationship, e.g. tau=RC, satisfies dim3 regardless
of wording"), all 120 responses scored dim3 = 1. Reviewer point 5 asks whether the
b=c=0 / no-collapse conclusion survives a STRICT standard that requires an explicit
causal connective (X *causes* Y, X *leads to* Y, "the greater X the greater Y", 导致, ...).

This script is an AUTOMATED FIRST PASS ONLY. It applies a transparent lexical heuristic
and emits, per response, an auto flag plus the exact matched phrases and a text window,
so a human can reconcile every call. It does not decide the final scores.

Heuristic:
  strict_dim3_auto = 1  iff  the response contains at least one EXPLICIT causal-direction
                            marker (a causal verb/connective OR an explicit monotonic
                            "as X (in/de)creases, Y ..." / proportionality-with-direction
                            statement). Bare equation use with no such marker -> 0.
Outputs:
  strict_dim3_unified120_firstpass.csv  (auto flag + evidence, for inspection)
  strict_dim3_unified120_blank.csv      (blank HUMAN column, for reconciliation)
"""
import json, csv, re, collections

SRC = "unified_20item_ablation_results.jsonl"

# --- explicit causal-direction markers -------------------------------------
# Strong causal verbs / connectives (English). Word-boundary matched.
EN_CAUSAL = [
    r"caus(e|es|ed|ing)", r"leads? to", r"led to", r"results? in", r"resulting in",
    r"gives? rise to", r"giving rise to", r"produc(e|es|ed|ing)", r"brings? about",
    r"induc(e|es|ed|ing)", r"driv(e|es|en|ing)\b", r"determin(e|es|ed|ing)",
    r"govern(s|ed|ing)?\b", r"dictat(e|es|ed|ing)", r"is due to", r"owing to",
    r"therefore\b", r"hence\b", r"consequently", r"as a (?:direct )?(?:result|consequence)",
]
# Directional monotonic / proportionality statements (English) that assert direction.
EN_DIRECTION = [
    r"directly proportional", r"inversely proportional", r"proportional to",
    r"the (?:larger|greater|higher|bigger|more)\b.*?\bthe (?:larger|greater|higher|bigger|more|smaller|less|lower)",
    r"as .{1,40}? (?:increases|decreases|rises|grows|drops|falls).{0,60}?(?:increases|decreases|rises|grows|drops|falls|so does|will)",
    r"an? increase in .{1,40}? (?:increases|decreases|raises|lowers|reduces)",
    r"the more .{1,30}? the (?:more|less|greater|smaller)",
]
# Chinese causal / directional markers.
ZH_CAUSAL = [
    "导致", "使得", "引起", "造成", "决定", "取决于", "因为", "由于", "因此", "从而",
    "所以", "致使", "促使", "带来",
]
ZH_DIRECTION = [
    "正比", "反比", "成正比", "成反比", "越大", "越小", "越强", "越快", "越多", "越高",
    "随着", "增大.*?增大", "增大.*?减小", "增加.*?增加",
]

EN_CAUSAL_RE   = [re.compile(r"\b" + p + r"\b", re.I) for p in EN_CAUSAL]
EN_DIR_RE      = [re.compile(p, re.I | re.S) for p in EN_DIRECTION]
ZH_CAUSAL_RE   = [re.compile(p) for p in ZH_CAUSAL]
ZH_DIR_RE      = [re.compile(p, re.S) for p in ZH_DIRECTION]


def scan(text):
    """Return (has_causal_verb, has_direction, matched_phrases)."""
    matches = []
    causal = False
    direction = False
    for res in (EN_CAUSAL_RE, ZH_CAUSAL_RE):
        for r in res:
            m = r.search(text)
            if m:
                causal = True
                matches.append(m.group(0).strip()[:40])
    for res in (EN_DIR_RE, ZH_DIR_RE):
        for r in res:
            m = r.search(text)
            if m:
                direction = True
                matches.append(m.group(0).strip()[:60])
    # dedupe, keep order
    seen, uniq = set(), []
    for x in matches:
        k = x.lower()
        if k not in seen:
            seen.add(k); uniq.append(x)
    return causal, direction, uniq


def window(text, phrases, width=160):
    """~width-char snippet around the first matched phrase, else the tail (conclusion)."""
    if phrases:
        idx = text.lower().find(phrases[0].lower())
        if idx >= 0:
            lo = max(0, idx - width // 2)
            hi = min(len(text), idx + width // 2)
            return ("…" if lo else "") + text[lo:hi].replace("\n", " ") + ("…" if hi < len(text) else "")
    tail = text.strip()[-width:].replace("\n", " ")
    return ("…" + tail) if len(text) > width else tail


def main():
    rows = [json.loads(l) for l in open(SRC)]
    out = []
    for i, r in enumerate(rows):
        resp = r.get("raw_response") or ""
        causal, direction, phrases = scan(resp)
        auto = 1 if (causal or direction) else 0
        out.append({
            "idx": i,
            "model": r.get("model"),
            "prompt_condition": r.get("prompt_condition"),
            "tier": r.get("tier"),
            "family_id": r.get("family_id"),
            "instance_id": r.get("instance_id"),
            "language": r.get("language"),
            "acc": r.get("acc"),
            "dim3_lenient": 1,  # all 120 are 1 under the lenient standard by construction
            "strict_dim3_auto": auto,
            "has_causal_verb": int(causal),
            "has_direction_stmt": int(direction),
            "evidence": " | ".join(phrases[:6]),
            "snippet": window(resp, phrases),
            "resp_len": len(resp),
        })

    cols = ["idx", "model", "prompt_condition", "tier", "family_id", "instance_id",
            "language", "acc", "dim3_lenient", "strict_dim3_auto", "has_causal_verb",
            "has_direction_stmt", "evidence", "snippet", "resp_len"]
    with open("strict_dim3_unified120_firstpass.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)

    blank_cols = ["idx", "model", "prompt_condition", "tier", "family_id", "instance_id",
                  "language", "strict_dim3_auto", "evidence", "snippet", "strict_dim3_HUMAN", "note"]
    with open("strict_dim3_unified120_blank.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=blank_cols); w.writeheader()
        for o in out:
            w.writerow({**{k: o.get(k, "") for k in blank_cols if k in o},
                        "strict_dim3_HUMAN": "", "note": ""})

    # ---- summary breakdown of the AUTO first pass -------------------------
    def rate(sub):
        n = len(sub); p = sum(x["strict_dim3_auto"] for x in sub)
        return f"{p}/{n} = {100*p/n:.0f}%" if n else "-"

    print(f"Auto strict-dim3 (lexical first pass), {len(out)} responses\n")
    print("Overall:", rate(out))
    print("\nBy prompt condition:")
    for c in ("standard", "no_step3"):
        print(f"  {c:9s}: {rate([o for o in out if o['prompt_condition']==c])}")
    print("\nBy model x condition:")
    for m in ("gpt-4o", "claude-opus-4-8", "deepseek-v4-pro"):
        for c in ("standard", "no_step3"):
            print(f"  {m:16s} {c:9s}: {rate([o for o in out if o['model']==m and o['prompt_condition']==c])}")
    print("\nBy tier x condition (Tier-4 is the reviewer's concern):")
    for t in sorted({o["tier"] for o in out}):
        for c in ("standard", "no_step3"):
            print(f"  T{t} {c:9s}: {rate([o for o in out if o['tier']==t and o['prompt_condition']==c])}")
    # McNemar-style paired change count per model (standard vs no_step3), auto flags
    print("\nPaired auto changes (standard->no_step3), by model:")
    for m in ("gpt-4o", "claude-opus-4-8", "deepseek-v4-pro"):
        by_item = {}
        for o in out:
            if o["model"] != m: continue
            key = (o["family_id"], o["instance_id"], o["language"])
            by_item.setdefault(key, {})[o["prompt_condition"]] = o["strict_dim3_auto"]
        b = sum(1 for v in by_item.values() if v.get("standard")==1 and v.get("no_step3")==0)
        c = sum(1 for v in by_item.values() if v.get("standard")==0 and v.get("no_step3")==1)
        print(f"  {m:16s}: b(std=1,no3=0)={b}  c(std=0,no3=1)={c}  (n_items={len(by_item)})")


if __name__ == "__main__":
    main()
