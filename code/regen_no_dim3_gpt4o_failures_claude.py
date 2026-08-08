#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Small (6-item) budget-constrained follow-up: does Claude reproduce a genuine
causal-annotation failure on the SAME problem GPT-4o failed, when the
Step-3 causal-statement instruction is removed?

Scope note (cost-driven): the full version of this test would need 63 GPT-4o
failure items x 2 (a fresh Claude baseline WITH Step 3, plus the ablated
version WITHOUT it) = 126 API calls. Given remaining budget (~$2, at an
observed ~$0.02/call average from the 784 calls already run), this instead
runs ONLY the ablated (no-Step-3) version on 6 representative items, one per
failure category, with NO fresh Claude baseline. This is a real tradeoff:
without a same-problem Claude-with-Step-3 baseline, a pass/fail here cannot
be cleanly attributed to "the instruction mattered for Claude" the way
Verification C could -- it can only show whether Claude also fails GPT-4o's
hard cases under a less-scaffolded prompt, using GPT-4o's own documented
behavior (dim=0 under the WITH-Step-3 prompt) as the reference point instead.

The 6 items, one per genuine (non-retracted, non-superseded) GPT-4o failure
category found in this study's own annotation corpus:
  1. D3RC2_002  standard      zh  dim4 fail (RC circuit family)
  2. D3RL1_001  standard      zh  dim4 fail (RL circuit family)
  3. D2R5_001   distractor_familiar  en  dim2 fail (Sec 4.10 fresh re-run)
  4. D2R8_001   distractor_familiar  en  dim2 fail (Sec 4.10 fresh re-run)
  5. D1F8_001   distractor_alien     en  dim2 fail (EN-mirror extension)
  6. D3RL7_003  isomorphic     zh  dim5 fail

Excluded from this set (see conversation for the full audit): the original
192-corpus's 8 dim1/dim2 fails (D1F8/D2R8 standard/isomorphic) -- retracted
by Sec 4.9's clean re-annotation as a gold-formula scoring artifact, not a
genuine GPT-4o error -- and the old EN D2R8-distractor sheet's 1 fail --
superseded by the fresher, frictionless-qualifier-corrected Sec 4.10 data
already represented by item 3 above.

Problem text is pulled from each item's frozen `prompt` field in its
ORIGINAL source file, not regenerated from the current benchmark -- the
benchmark has been regenerated (seed 42 -> seed 13) since these GPT-4o runs,
so family_id/instance_id labels no longer correspond to the same numbers
(verified directly: D3RC2_002 was C=5uF/R=100ohm/V0=10V for GPT-4o vs
C=100uF/R=500ohm/V0=6V in the current benchmark/Claude's 768-item corpus --
same label, different problem). This is the same safety practice
irr_en_stratified_sample.py and regen_no_dim3_instruction.py already use.

Usage (API script -- run it yourself):
    python3 regen_no_dim3_gpt4o_failures_claude.py
"""
import json
import os

from run_experiment import AnthropicClient, ANSWER_FORMAT, PROBLEM_LABEL, call_with_retry, score

NO_STEP3_COT = {
    "en": ("Show your reasoning in exactly these four steps:\n"
           "1. Identify the object/system under study.\n"
           "2. Identify all the minimum required variables.\n"
           "3. Substitute the values and compute.\n"
           "4. Check the result for physical reasonableness."),
    "zh": ("请严格按以下四个步骤展示你的推理：\n"
           "1. 确定所研究的对象/系统。\n"
           "2. 找出所有最小必要变量。\n"
           "3. 代入数值并计算。\n"
           "4. 检验结果在物理上是否合理。"),
}
LEAD = {"en": "Solve the following physics problem.", "zh": "请解答下面的物理题。"}


def build_no_step3_prompt(lang, problem_text):
    af, plabel, cot = ANSWER_FORMAT[lang], PROBLEM_LABEL[lang], NO_STEP3_COT[lang]
    body = (f"{LEAD[lang]}\n{cot}\nThen {af}" if lang == "en"
            else f"{LEAD[lang]}\n{cot}\n然后{af}")
    return f"{body}\n\n{plabel}: {problem_text}"


import re

def remove_step3_from_original_prompt(original_prompt, lang):
    """Derive the no-Step-3 ablation FROM the item's own original frozen prompt,
    instead of substituting a generic template (bug found and fixed: the
    generic build_no_step3_prompt() above assumes every domain used the
    unified 5-step template, but GPT-4o's original D3_RC/D3_RL items
    (D3RC2_002, D3RL1_001, D3RL7_003) predate the unified-prompt fix and used
    a domain-specific template whose Step 2 is a MANDATORY "compute the time
    constant tau = R*C (or L/R)" instruction -- exactly the confound dim4 is
    supposed to measure and the unified-prompt fix was meant to remove. Using
    the generic template for these items silently removed Step 2's mandatory
    tau instruction ALONGSIDE Step 3's causal-statement instruction, so a
    clean or collapsed dim3/dim4 result couldn't be attributed to removing
    Step 3 specifically -- two prompt changes were conflated into one.

    This function instead parses the actual "1. ... 2. ... 3. ... 4. ... 5. ..."
    step block out of whatever prompt the item actually used (unified or
    old domain-specific, mechanics or circuit), removes ONLY step 3 (the
    causal-statement step, confirmed to sit at that position in every
    template variant found in this study), renumbers 4->3 and 5->4, and
    leaves every other word of the original prompt -- lead-in, step 1/2/4/5
    wording, answer format, problem text -- untouched. This is the only
    prompt-ablation approach that is correct regardless of which template
    generation an item's original GPT-4o run predates.
    """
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


# (source_file, run_id, gpt4o_failed_dim, label)
# gpt4o_failed_dim is the SAME-LANGUAGE GPT-4o failure this item tests against
# where one exists; for the exploratory language-counterpart rows (marked
# below) GPT-4o was never annotated in that language for this item, so there
# is no same-language GPT-4o failure to compare to -- these rows only answer
# "does Claude fail here too, in this language, under the ablated prompt,"
# not "does it reproduce a documented GPT-4o failure."
TARGETS = [
    # -- original 6, one per genuine GPT-4o failure category --
    ("nltb_results_n3_scored.jsonl",             "f92988075343446b", "dim4", "D3RC2_002 standard zh"),
    ("nltb_results_n3_scored.jsonl",             "def35c6dde1404bf", "dim4", "D3RL1_001 standard zh"),
    ("nltb_results_frictionless_fix.jsonl",      "d2dd7b8858426db0", "dim2", "D2R5_001 distractor_familiar en"),
    ("nltb_results_frictionless_fix.jsonl",      "c2716ecdd725512b", "dim2", "D2R8_001 distractor_familiar en"),
    ("nltb_results_d1f8_d2r8_corrected.jsonl",   "0b0cc0c5e7d647bd", "dim2", "D1F8_001 distractor_alien en"),
    ("nltb_results_n3_scored.jsonl",             "bb6b4d49ee5a8631", "dim5", "D3RL7_003 isomorphic zh"),
    # -- other-language counterparts --
    # D2R5_001/D2R8_001 zh: GPT-4o ALSO genuinely failed dim2 in zh (confirmed
    # in annotation_sheet_frictionless_fix_blank.csv) -- clean same-failure test.
    ("nltb_results_frictionless_fix.jsonl",      "d04540800c1a4364", "dim2", "D2R5_001 distractor_familiar zh"),
    ("nltb_results_frictionless_fix.jsonl",      "432ef098ddd61bfe", "dim2", "D2R8_001 distractor_familiar zh"),
    # D1F8_001 zh: EXPLORATORY -- GPT-4o's dim2 failure here is EN-specific;
    # the zh version scored dim2=1 (clean) in annotation_sheet_d1f8_d2r8_clean_control.
    # No same-language GPT-4o failure to compare against.
    ("nltb_results_d1f8_d2r8_corrected.jsonl",   "8c22820ae7958383", "none (gpt4o passed zh)", "D1F8_001 distractor_alien zh"),
    # D3RC2_002/D3RL1_001/D3RL7_003 en: EXPLORATORY -- the main 192-item
    # corpus these dim4/dim5 failures come from is ZH-only; GPT-4o was never
    # annotated on these items in English at all.
    ("nltb_results_n3_scored.jsonl",             "bfdfa6397d8742c1", "none (gpt4o never annotated en)", "D3RC2_002 standard en"),
    ("nltb_results_n3_scored.jsonl",             "866c74f63d4ee670", "none (gpt4o never annotated en)", "D3RL1_001 standard en"),
    ("nltb_results_n3_scored.jsonl",             "31ce90c6f76b16fe", "none (gpt4o never annotated en)", "D3RL7_003 isomorphic en"),
]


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
    out_path = os.path.join(_here, "nltb_results_claude_gpt4o_failures_no_dim3.jsonl")
    annotation_out = os.path.join(_here, "annotation_sheet_claude_gpt4o_failures_no_dim3_blank.csv")
    model = "claude-opus-4-8"
    temperature = 0.0
    max_tokens = 1500

    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY not set -- export it before running this script.")

    lookup = {}
    for fname, rid, _, _ in TARGETS:
        found = False
        with open(os.path.join(_here, fname), encoding="utf-8") as f:
            for line in f:
                d = json.loads(line)
                if d["run_id"] == rid:
                    lookup[rid] = d
                    found = True
                    break
        if not found:
            raise SystemExit(f"could not find run_id {rid} in {fname}")

    done = load_done(out_path)
    client = AnthropicClient(model)
    out = open(out_path, "a", encoding="utf-8")
    n_new = 0
    for fname, old_rid, gpt4o_dim, label in TARGETS:
        d = lookup[old_rid]
        lang = d["language"]
        if old_rid in done:
            print(f"  skip (already done): {label}")
            continue
        new_item_id = f"{d.get('item_id', d['instance_id'])}-gpt4ofail-nostep3"
        # Derive the ablation from THIS item's own original prompt (fixes the
        # bug found in the first version of this script: substituting a
        # generic template silently also removed D3_RC/D3_RL's mandatory
        # Step-2 tau-computation instruction for items whose original run
        # predates the unified-prompt fix -- see remove_step3_from_original_prompt).
        prompt = remove_step3_from_original_prompt(d["prompt"], lang)
        resp = call_with_retry(lambda: client.generate(prompt, temperature, max_tokens))
        sc = score(resp, d["gold_targets"])
        row = {
            "run_id": f"gf{old_rid}", "old_run_id": old_rid, "old_source_file": fname,
            "gpt4o_failed_dim": gpt4o_dim, "model": model,
            "family_id": d["family_id"], "instance_id": d["instance_id"], "domain": d.get("domain", ""),
            "item_id": new_item_id, "difficulty_tier": d.get("difficulty_tier"),
            "condition": d["condition"], "language": lang,
            "temperature": temperature if client.last_temperature_honored else None,
            "temperature_requested": temperature,
            "temperature_honored": client.last_temperature_honored,
            "prompt": prompt, "raw_response": resp, "ablation_method": "derived_from_original_prompt",
            "gold_targets": d["gold_targets"], **sc, "cot_text": resp,
        }
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
        out.flush()
        n_new += 1
        print(f"  [{n_new}/{len(TARGETS)}] {label}  (GPT-4o failed {gpt4o_dim})  acc={sc['acc']}")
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
                "gpt4o_failed_dim": d.get("gpt4o_failed_dim", ""),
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
