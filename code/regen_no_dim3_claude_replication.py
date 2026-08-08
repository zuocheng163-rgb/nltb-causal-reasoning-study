#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Replication round for the two single-observation patterns found in the
6-vs-6 GPT-4o-failure batch (see conversation / report draft):

  Group A (8 items) -- replicates D2R5_001's pattern: Claude reproduced a
  genuine GPT-4o dim2 misattribution failure in zh but not en, on a
  distractor_familiar item. Adds the two remaining instances of both
  implicated families (D2R5_002/003, D2R8_002/003), same condition, both
  languages, to see whether the zh/en asymmetry replicates or was
  idiosyncratic to _001.

  Group B (12 items) -- replicates D3RL7_003's pattern: under the no-Step-3
  ablation, Claude's own causal-statement/chain-narration (dim3/dim5)
  collapsed on this Tier-3 circuit item. Adds one instance each from the
  other three Tier-3 circuit families (D3RC6, D3RC7, D3RL6), standard +
  isomorphic conditions, both languages, to test whether that collapse
  replicates across more Tier-3 circuit items or was specific to D3RL7_003.
  All 12 confirmed (by reading the actual problem text) to NOT have the
  D3RC8/D3RL8-style structural confound of asking for tau as an explicit
  sub-answer -- they are genuine "tau computed only if the model volunteers
  it" items (t=2*tau questions, or full-charge/steady-state questions).

Unlike the GPT-4o-failure batch, ALL 20 items here are pulled from CLAUDE'S
OWN existing baseline (nltb_results_claude_full768.jsonl), which was
generated under the CURRENT unified 5-step prompt (identical wording across
every domain -- see run_experiment.py's _UNIFIED_COT_STEPS/COT_STEPS). This
means the prompt-mismatch bug found and fixed for the GPT-4o-failure batch
does not apply here: there is no domain-specific historical template to
worry about, and Claude's own baseline (already paid for, at Step-3-included
temperature=0) serves directly as the "before" reference for free -- only
the no-Step-3 ablated version needs a fresh API call per item.

Usage (API script -- run it yourself):
    python3 regen_no_dim3_claude_replication.py
"""
import json
import os
import re

from run_experiment import AnthropicClient, call_with_retry, score


def remove_step3_from_original_prompt(original_prompt, lang):
    """Same routine used (and fixed) for the GPT-4o-failure batch -- parses
    the actual 1/2/3/4/5-step block out of the item's own frozen prompt,
    drops step 3 (causal statement, confirmed to sit at that position in
    every template variant seen in this study), renumbers 4->3 and 5->4,
    and leaves every other word of the prompt untouched."""
    lines = original_prompt.split("\n")
    step_re = re.compile(r"^(\d)\.\s")
    steps = {}
    for line in lines:
        m = step_re.match(line)
        if m:
            steps[int(m.group(1))] = line
    if set(steps.keys()) != {1, 2, 3, 4, 5}:
        raise ValueError(f"expected a 5-step prompt, found steps {sorted(steps.keys())}")
    new_steps = [steps[1], steps[2],
                 re.sub(r"^4\.", "3.", steps[4]),
                 re.sub(r"^5\.", "4.", steps[5])]
    new_lines = []
    inserted = False
    for line in lines:
        if step_re.match(line):
            if not inserted:
                new_lines.extend(new_steps)
                inserted = True
            continue
        if lang == "en":
            line = line.replace("exactly these five steps", "exactly these four steps")
        else:
            line = line.replace("以下五个步骤", "以下四个步骤")
        new_lines.append(line)
    return "\n".join(new_lines)


def extract_problem_text(prompt, lang):
    marker = "\n\nProblem: " if lang == "en" else "\n\n题目: "
    idx = prompt.find(marker)
    return prompt[idx + len(marker):].strip()


# (instance_id, condition, language, group_label)
TARGETS = [
    # -- Group A: D2R5/D2R8 zh/en asymmetry replication --
    ("D2R5_002", "distractor_familiar", "en", "groupA"),
    ("D2R5_002", "distractor_familiar", "zh", "groupA"),
    ("D2R5_003", "distractor_familiar", "en", "groupA"),
    ("D2R5_003", "distractor_familiar", "zh", "groupA"),
    ("D2R8_002", "distractor_familiar", "en", "groupA"),
    ("D2R8_002", "distractor_familiar", "zh", "groupA"),
    ("D2R8_003", "distractor_familiar", "en", "groupA"),
    ("D2R8_003", "distractor_familiar", "zh", "groupA"),
    # -- Group B: Tier-3 circuit dim3/dim5-collapse replication --
    ("D3RC6_001", "standard", "en", "groupB"),
    ("D3RC6_001", "standard", "zh", "groupB"),
    ("D3RC6_001", "isomorphic", "en", "groupB"),
    ("D3RC6_001", "isomorphic", "zh", "groupB"),
    ("D3RC7_001", "standard", "en", "groupB"),
    ("D3RC7_001", "standard", "zh", "groupB"),
    ("D3RC7_001", "isomorphic", "en", "groupB"),
    ("D3RC7_001", "isomorphic", "zh", "groupB"),
    ("D3RL6_001", "standard", "en", "groupB"),
    ("D3RL6_001", "standard", "zh", "groupB"),
    ("D3RL6_001", "isomorphic", "en", "groupB"),
    ("D3RL6_001", "isomorphic", "zh", "groupB"),
]

SOURCE_FILE = "nltb_results_claude_full768.jsonl"


def load_done(path):
    done = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    done.add(json.loads(line)["old_run_id"])
                except Exception:
                    pass
    return done


def main():
    _here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(_here, "nltb_results_claude_no_dim3_replication.jsonl")
    annotation_out = os.path.join(_here, "annotation_sheet_claude_no_dim3_replication_blank.csv")
    model = "claude-opus-4-8"
    temperature = 0.0
    max_tokens = 1500

    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY not set -- export it before running this script.")

    lookup = {}
    with open(os.path.join(_here, SOURCE_FILE), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            lookup[(d["instance_id"], d["condition"], d["language"])] = d

    resolved = []
    for inst, cond, lang, grp in TARGETS:
        d = lookup.get((inst, cond, lang))
        if d is None:
            raise SystemExit(f"could not find {inst}/{cond}/{lang} in {SOURCE_FILE}")
        resolved.append((d, grp))

    done = load_done(out_path)
    client = AnthropicClient(model)
    out = open(out_path, "a", encoding="utf-8")
    n_new = 0
    for d, grp in resolved:
        old_rid = d["run_id"]
        lang = d["language"]
        label = f"{d['instance_id']} {d['condition']} {lang} ({grp})"
        if old_rid in done:
            print(f"  skip (already done): {label}")
            continue
        new_item_id = f"{d['item_id']}-nostep3-replication"
        prompt = remove_step3_from_original_prompt(d["prompt"], lang)
        resp = call_with_retry(lambda: client.generate(prompt, temperature, max_tokens))
        sc = score(resp, d["gold_targets"])
        row = {
            "run_id": f"rep{old_rid}", "old_run_id": old_rid, "replication_group": grp,
            "model": model,
            "family_id": d["family_id"], "instance_id": d["instance_id"], "domain": d.get("domain", ""),
            "item_id": new_item_id, "difficulty_tier": d.get("difficulty_tier"),
            "condition": d["condition"], "language": lang,
            "temperature": temperature if client.last_temperature_honored else None,
            "temperature_requested": temperature,
            "temperature_honored": client.last_temperature_honored,
            "prompt": prompt, "raw_response": resp,
            "gold_targets": d["gold_targets"], **sc, "cot_text": resp,
        }
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
        out.flush()
        n_new += 1
        print(f"  [{n_new}/{len(resolved)}] {label}  acc={sc['acc']}")
    out.close()
    print(f"done: {n_new} new rows -> {out_path}")

    write_annotation_sheet(out_path, annotation_out)


def write_annotation_sheet(results_path, out_path):
    import csv
    rows = []
    with open(results_path, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            gold_str = "; ".join(f"{t['key']} = {t['value']} {t['unit']}" for t in d["gold_targets"])
            rows.append({
                "annotator": "YOUR_INITIALS",
                "run_id": d["run_id"],
                "replication_group": d.get("replication_group", ""),
                "language": d["language"],
                "family_id": d["family_id"],
                "instance_id": d["instance_id"],
                "condition": d["condition"],
                "item_problem": extract_problem_text(d["prompt"], d["language"]),
                "gold_causal_chain": gold_str,
                "irrelevant_vars": "",
                "model_response": d["raw_response"],
                "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                "dim4_deconfound": "", "dim5_chain": "",
                "cfs_mechanism": "", "cfs_intervention": "",
                "con": "", "fpf": "", "error_primary": "", "error_secondary": "", "notes": "",
            })
    cols = list(rows[0].keys())
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
