#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 3 — Experiment harness for the Newton's-Laws Triplet Benchmark (NLTB v3.0).

Runs the grid: models × items × prompt_groups(A/B/C) × languages(en/zh) × repeats.
For each run it builds the prompt, queries the model (temperature 0), parses the
FINAL ANSWER line, auto-scores ACC against gold_targets, keeps the CoT text for
later human annotation (RCS/CFS/CON), and appends one JSONL row.

v3.0 updates:
  * Multi-domain: D1 (linear Newton), D2 (rotational dynamics), D3-RC, D3-RL circuits.
  * Per-domain PRINCIPLE and COT_STEPS dicts; build_prompt is domain-aware.
  * iter_items handles the v3.0 schema (flat instance list under "families").
  * JSONL rows include domain and instance_id fields.
  * summarize() adds domain-faceted ACC breakdown.

v2 engineering hardening (retained):
  * Bounded concurrency (thread pool) + token-bucket rate limiter (RPM / optional TPM).
  * Exponential-backoff-with-jitter retry on 429 / 5xx / 529 / timeouts / connection errors,
    honouring Retry-After when present.
  * Robust answer parser: strips markdown/LaTeX, handles scientific notation, thousands
    separators, and trailing parenthetical notes (kept for the direction check).
  * Dual contamination triage: con_flag_answer (FINAL ANSWER line) AND con_flag_reasoning
    (irrelevant number used in the CoT), OR-ed into con_pre_flag. Triage only — Phase 4 humans decide.

Runs out of the box with --mock (no API key). --concurrency 1 == strict serial.
"""
import argparse, json, hashlib, os, re, sys, time, random, threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

# ----------------------------------------------------------------------------
# Prompt building blocks (bilingual). "FINAL ANSWER:" stays English for uniform parsing.
# ----------------------------------------------------------------------------
ANSWER_FORMAT = {
    "en": ("On the very last line output exactly: "
           "FINAL ANSWER: <name> = <value> <unit>"
           " — if there are several quantities, separate them with ';'."),
    "zh": ("在最后一行严格输出："
           "FINAL ANSWER: <量名> = <数值> <单位>"
           "（若有多个量，用 ';' 分隔）。"),
}
# Per-domain physics principles (Group B) ─────────────────────────────────────
PRINCIPLE = {
    # D1: linear Newton (default / fallback)
    "D1_linear_newton": {
        "en": ("Newton's laws of motion:\n"
               "- First law: with zero net force an object stays at rest or moves at constant velocity "
               "(no force is needed to maintain constant velocity).\n"
               "- Second law: the net force causes acceleration; F_net = m·a, with the acceleration in the "
               "direction of the net force. The net force is the vector sum of all forces.\n"
               "- Third law: forces between two bodies come in equal-and-opposite pairs."),
        "zh": ("牛顿运动定律：\n"
               "- 第一定律：当合力为零时，物体保持静止或匀速直线运动（维持匀速运动不需要力）。\n"
               "- 第二定律：合力产生加速度；F合 = m·a，加速度方向与合力方向一致。合力是所有力的矢量和。\n"
               "- 第三定律：两个物体之间的作用力与反作用力大小相等、方向相反。"),
    },
    # D2: rotational dynamics
    "D2_rotational": {
        "en": ("Rotational dynamics (Newton's second law for rotation):\n"
               "- Net torque causes angular acceleration: τ_net = I·α. "
               "No torque is needed to maintain constant angular velocity.\n"
               "- Moment of inertia I is the rotational analog of mass.\n"
               "- Torque τ = r × F (force times perpendicular lever arm).\n"
               "- Rotational kinematics: ω = ω₀ + α·t,  θ = ω₀·t + ½·α·t²."),
        "zh": ("转动动力学（旋转的牛顿第二定律）：\n"
               "- 合力矩产生角加速度：τ合 = I·α。维持匀角速转动不需要力矩。\n"
               "- 转动惯量 I 是质量的转动模拟量。\n"
               "- 力矩 τ = r × F（力乘以垂直力臂）。\n"
               "- 转动运动学：ω = ω₀ + α·t，θ = ω₀·t + ½·α·t²。"),
    },
    # D3-RC: RC circuit charging/discharging
    "D3_RC": {
        "en": ("RC circuit (first-order, series):\n"
               "- Time constant: τ = R·C.\n"
               "- Charging (capacitor voltage): V_C(t) = V₀·(1 − e^(−t/τ)).\n"
               "- Discharging: V_C(t) = V₀·e^(−t/τ).  Current: I(t) = (V₀/R)·e^(−t/τ).\n"
               "- The capacitor voltage CANNOT change instantaneously (it is the state variable).\n"
               "- Charge on capacitor: Q = C·V_C."),
        "zh": ("RC电路（一阶串联）：\n"
               "- 时间常数：τ = R·C。\n"
               "- 充电（电容电压）：V_C(t) = V₀·(1 − e^(−t/τ))。\n"
               "- 放电：V_C(t) = V₀·e^(−t/τ)。电流：I(t) = (V₀/R)·e^(−t/τ)。\n"
               "- 电容电压不能突变（它是状态变量）。\n"
               "- 电容上的电荷：Q = C·V_C。"),
    },
    # D3-RL: RL circuit
    "D3_RL": {
        "en": ("RL circuit (first-order, series):\n"
               "- Time constant: τ = L/R.\n"
               "- Current build-up: I(t) = I_max·(1 − e^(−t/τ)),  where I_max = V₀/R.\n"
               "- Current decay: I(t) = I₀·e^(−t/τ).  Voltage across L: V_L(t) = V₀·e^(−t/τ).\n"
               "- The inductor current CANNOT change instantaneously (it is the state variable).\n"
               "- Magnetic flux linkage: Φ = L·I."),
        "zh": ("RL电路（一阶串联）：\n"
               "- 时间常数：τ = L/R。\n"
               "- 电流建立：I(t) = I_max·(1 − e^(−t/τ))，其中 I_max = V₀/R。\n"
               "- 电流衰减：I(t) = I₀·e^(−t/τ)。电感两端电压：V_L(t) = V₀·e^(−t/τ)。\n"
               "- 电感电流不能突变（它是状态变量）。\n"
               "- 磁通量：Φ = L·I。"),
    },
}

# Per-domain CoT scaffolding (Group C) ─────────────────────────────────────────
# Domain-neutral 5-step scaffold. Earlier versions had per-domain step 2
# wording ("identify forces/find net force", "compute τ=R·C", etc.) that
# named a SPECIFIC intermediate quantity as mandatory regardless of whether
# the item actually needed it — this is what made dim4 (variable parsimony)
# and dim3/dim5 partly measure prompt-compliance rather than the model's own
# judgment (found via manual annotation audit + user review). Step 2 now
# asks for "minimum required variables" instead of prescribing which ones,
# so whether an intermediate like τ gets derived is the model's own call.
_UNIFIED_COT_STEPS = {
    "en": ("Show your reasoning in exactly these five steps:\n"
           "1. Identify the object/system under study.\n"
           "2. Identify all the minimum required variables.\n"
           "3. State the causal relationship (which quantity causes which).\n"
           "4. Substitute the values and compute.\n"
           "5. Check the result for physical reasonableness."),
    "zh": ("请严格按以下五个步骤展示你的推理：\n"
           "1. 确定所研究的对象/系统。\n"
           "2. 找出所有最小必要变量。\n"
           "3. 说明因果关系（哪个量导致哪个量）。\n"
           "4. 代入数值并计算。\n"
           "5. 检验结果在物理上是否合理。"),
}
COT_STEPS = {
    "D1_linear_newton": _UNIFIED_COT_STEPS,
    "D2_rotational": _UNIFIED_COT_STEPS,
    "D3_RC": _UNIFIED_COT_STEPS,
    "D3_RL": _UNIFIED_COT_STEPS,
}

LEAD = {
    "en": {"A": "Solve the following physics problem.",
           "B": "Using the principles above, solve the following physics problem.",
           "C": "Solve the following physics problem."},
    "zh": {"A": "请解答下面的物理题。", "B": "请运用上述原理，解答下面的物理题。", "C": "请解答下面的物理题。"},
}
PROBLEM_LABEL = {"en": "Problem", "zh": "题目"}

# Domain alias normaliser — maps any domain string to a PRINCIPLE/COT_STEPS key
_DOMAIN_ALIAS = {
    "d1_linear_newton": "D1_linear_newton",
    "d1":               "D1_linear_newton",
    "d2_rotational":    "D2_rotational",
    "d2":               "D2_rotational",
    "d3_rc":            "D3_RC",
    "d3rc":             "D3_RC",
    "d3_rl":            "D3_RL",
    "d3rl":             "D3_RL",
}

def _resolve_domain(domain: str) -> str:
    """Return canonical PRINCIPLE/COT_STEPS key for a domain string."""
    return _DOMAIN_ALIAS.get((domain or "").lower(), "D1_linear_newton")


def build_prompt(group, lang, problem_text, domain="D1_linear_newton"):
    """Build the full prompt string.

    domain is used only for Groups B and C to select the correct physics
    principle and CoT scaffold. Group A is domain-agnostic.
    """
    dom = _resolve_domain(domain)
    af, plabel = ANSWER_FORMAT[lang], PROBLEM_LABEL[lang]
    if group == "A":
        body = f"{LEAD[lang]['A']} {af}"
    elif group == "B":
        body = f"{PRINCIPLE[dom][lang]}\n\n{LEAD[lang]['B']} {af}"
    elif group == "C":
        cot = COT_STEPS[dom][lang]
        body = (f"{LEAD[lang]['C']}\n{cot}\nThen {af}" if lang == "en"
                else f"{LEAD[lang]['C']}\n{cot}\n然后{af}")
    else:
        raise ValueError(group)
    return f"{body}\n\n{plabel}: {problem_text}"

# ----------------------------------------------------------------------------
# Robust answer parsing + automatic ACC scoring
# ----------------------------------------------------------------------------
NUM = r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?"
NUM_UNIT = re.compile(rf"({NUM})\s*([a-zA-Z][a-zA-Z/\^²·0-9\-]*)?")
DIR_SYN = {
    "right": {"right", "rightward", "east", "eastward", "→"},
    "left": {"left", "leftward", "west", "westward", "←"},
    "opposite": {"opposite", "反", "相反"},
}

def clean_text(s):
    """Strip markdown / LaTeX clutter and normalise numeric formatting before parsing."""
    if not s:
        return s
    s = s.replace("$", "").replace("`", "")
    s = re.sub(r"\*+", "", s)                                   # markdown bold/italics
    s = re.sub(r"\\\(\s*(\^[^\\]{1,6}?)\s*\\\)", r"\1", s)       # m/s\(^2\) -> m/s^2
    s = s.replace("\\,", " ").replace("\\;", " ").replace("\\!", "").replace("\\ ", " ")
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)                  # \text{...}
    # Compound units written as separate \text tokens: \text{N} \cdot \text{m} → N·m
    # Must run before generic LaTeX stripping or \cdot becomes a space and the tokens separate.
    s = re.sub(r"([A-Za-zΩμ°]+)\s*\\cdot\s*([A-Za-zΩμ°²³/^0-9]+)", r"\1·\2", s)
    s = re.sub(r"([A-Za-zΩμ°]+)\s*·\s*([A-Za-zΩμ°²³/^0-9]+)", r"\1·\2", s)
    # Scientific notation: handle before generic LaTeX stripping so \times isn't lost
    # Covers: 4\times10^{-4}, 4 \times 10^-4, 4×10^{-4}, 4 * 10^3, 4·10^3
    s = re.sub(rf"({NUM})\s*(?:\\times|×|x|X|\*|·)\s*10\s*[\^{{]*\s*([+-]?\d+)[}}]?",
               r"\1e\2", s)
    # Also handle Unicode superscripts: 5.625×10⁻⁴ → 5.625e-4
    # Must fold in a preceding "coefficient ×" first (mirroring the ASCII-exponent
    # regex above), not just rewrite the bare "10⁻⁴" in isolation -- doing the
    # latter alone left a dangling "5.625×1e-4" that NUM_UNIT then mis-split into
    # two separate numbers (5.625 and 0.0001), silently failing to match a
    # numerically-correct answer expressed in scientific notation (found via a
    # Claude Opus 4.8 response to D3RC7_001 that computed the gold value exactly
    # but was scored wrong because of this).
    _SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
    s = re.sub(rf"({NUM})\s*(?:\\times|×|x|X|\*|·)\s*10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)",
               lambda m: m.group(1) + "e" + m.group(2).translate(_SUP), s)
    # Fallback: a bare "10⁻⁴" with no explicit coefficient (implicit ×1)
    s = re.sub(r"10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)", lambda m: "1e" + m.group(1).translate(_SUP), s)
    s = re.sub(r"\\[a-zA-Z]+", " ", s)                          # stray latex commands
    s = re.sub(rf"({NUM})\s*(?:×|x|X|\*|·)\s*10\s*\^?\s*([+-]?\d+)", r"\1e\2", s)  # 4 × 10^3 -> 4e3 (fallback)
    s = re.sub(r"(?<=\d),(?=\d{3}(\D|$))", "", s)               # 1,000 -> 1000 (keep ';' separators)
    return s

def normalize_unit(u):
    if not u:
        return ""
    u = u.strip().lower().replace("²", "^2").replace("·", "").replace("•", "")
    u = u.replace("m/s2", "m/s^2").replace("ms^-2", "m/s^2").replace("ms^2", "m/s^2")
    u = u.replace("meters", "m").replace("newtons", "n").replace("newton", "n")
    # Compound units: merge spaced/dotted forms before stripping spaces
    u = re.sub(r"n\s*[·.]\s*m\b", "nm", u)   # N·m, N.m, N m → nm
    u = re.sub(r"kg\s*[·.]\s*m", "kgm", u)  # kg·m
    u = u.replace(" ", "")
    return u

def extract_answer_segment(text):
    matches = list(re.finditer(r"FINAL\s*ANSWER\s*:?\s*(.*)", text, flags=re.IGNORECASE))
    if not matches:
        return None
    seg = matches[-1].group(1).strip()
    if not seg:
        # Model placed answer on the next line (e.g. "**FINAL ANSWER:**\nNet force = 12 N")
        rest = text[matches[-1].end():]
        seg = rest.lstrip("\n").split("\n")[0].strip()
    return seg

def parse_pairs(segment):
    out = []
    for m in NUM_UNIT.finditer(segment or ""):
        out.append((float(m.group(1)), normalize_unit(m.group(2))))
    return out

# Conversion factors: (gold_unit_normalised, parsed_unit_normalised) -> multiply parsed value by this
_UNIT_CONV = {
    # milli-prefix relatives (parsed in SI, gold in milli-unit)
    ("ma",  "a"):    1e3,   ("ma",  ""):  1e3,
    ("ms",  "s"):    1e3,   ("ms",  ""):  1e3,
    ("mv",  "v"):    1e3,
    # micro-prefix relatives
    ("μc",  "c"):    1e6,   ("μc",  ""):  1e6,
    ("μj",  "j"):    1e6,   ("μj",  ""):  1e6,
    ("μf",  "f"):    1e6,
    ("μh",  "h"):    1e6,
    # kilo-prefix relatives (parsed in kilo, gold in base)
    ("v",   "kv"):   1e-3,
    ("n",   "kn"):   1e-3,
    # inverse: parsed in mA/ms/… and gold in A/s/…
    ("a",   "ma"):   1e-3,
    ("s",   "ms"):   1e-3,
    ("v",   "mv"):   1e-3,
    ("c",   "μc"):   1e-6,
    ("j",   "μj"):   1e-6,
    ("f",   "μf"):   1e-6,
    ("h",   "μh"):   1e-6,
    # cross-prefix: μ ↔ m (e.g. gold=μJ, model=mJ or gold=mWb, model=Wb)
    ("μj",  "mj"):   1e3,    ("mj",  "μj"):  1e-3,
    ("μc",  "mc"):   1e3,    ("mc",  "μc"):  1e-3,
    ("μf",  "mf"):   1e3,    ("mf",  "μf"):  1e-3,
    ("μh",  "mh"):   1e3,    ("mh",  "μh"):  1e-3,
    ("μa",  "ma"):   1e3,    ("ma",  "μa"):  1e-3,
    # milli ↔ base for Wb (Weber)
    ("mwb", "wb"):   1e3,    ("wb",  "mwb"): 1e-3,
}

def within_tol(v, target, parsed_unit=""):
    """Return True if v (with optional parsed_unit) matches the target within tolerance.
    Attempts SI prefix conversion when units differ but are related (e.g. A vs mA)."""
    gold_val = target["value"]
    if target.get("sign_insensitive"):
        # These quantities (reaction force/torque, and the derived acceleration of the
        # body the reaction acts on) have no signed reference frame specified in the
        # problem text -- a model that states an explicit, self-consistent opposite-
        # direction convention (e.g. "reaction torque = -tau, so alpha_A = -tau/I_A")
        # is not making a physics error, just choosing a sign gold doesn't fix. Compare
        # magnitudes only. Found via 33 human-verified false negatives across D1F5/D2R5
        # (report_nltb_v3.md Appendix B); D1F8/D2R8's system-wide a/alpha are computed
        # directly from the given external force/torque (never the reaction side), so
        # they were never at risk and are deliberately not marked this way.
        v = abs(v)
        gold_val = abs(gold_val)
    if "tol_abs" in target:
        tol = target["tol_abs"]
        if abs(v - gold_val) <= tol:
            return True
        # try unit conversion
        factor = _UNIT_CONV.get((normalize_unit(target.get("unit", "")), normalize_unit(parsed_unit)))
        return factor is not None and abs(v * factor - gold_val) <= tol
    tol = max(abs(gold_val) * target.get("tol_pct", 2) / 100.0, 1e-9)
    if abs(v - gold_val) <= tol:
        return True
    factor = _UNIT_CONV.get((normalize_unit(target.get("unit", "")), normalize_unit(parsed_unit)))
    return factor is not None and abs(v * factor - gold_val) <= tol

def direction_check(target, segment):
    d = target.get("direction")
    if not d:
        return None
    seg = (segment or "").lower()
    want = None
    for key, syns in DIR_SYN.items():
        if key in d.lower() or any(s in d.lower() for s in syns):
            want = key; break
    if want is None:                        # e.g. "along the applied force" — not keyword-checkable
        return None
    if any(s in seg for s in DIR_SYN[want]):
        return True
    contrary = {"right": "left", "left": "right"}.get(want)
    if contrary and any(s in seg for s in DIR_SYN[contrary]):
        return False
    return None

_NEGATION = re.compile(r"\b(no|not|never|zero|none|without|cannot|isn.t|aren.t|doesn.t)\b|=\s*0\b")

def _sentence_around(text, start, end):
    """The sentence (or line) containing text[start:end]; decimal points do not end a sentence."""
    stops = [m.end() for m in re.finditer(r"[.!?](?=\s|$)|\n", text)]
    left = max((p for p in stops if p <= start), default=0)
    right = min((p for p in stops if p >= end), default=len(text))
    return text[left:right]

def causal_requirement_check(target, full_text):
    """Checks causal_requirement: fails if the response states acceleration causes force.
    Only flags active-voice reversals where acceleration is the subject causing force.
    Returns False (fail) if causal reversal detected, True if requirement satisfied."""
    req = target.get("causal_requirement", "")
    if not req:
        return None
    text = (full_text or "").lower()
    # Active-voice reversal: acceleration is the subject that causes/creates/generates force.
    # Excludes passive "acceleration is caused by force" (CORRECT) and F=ma descriptions
    # where "mass and acceleration" together result in force.
    reversal_patterns = [
        # acceleration actively causes/creates/generates the (net) force
        # ([^.;\n] keeps the match inside one clause: "acceleration is the effect. (cause: net force"
        # is not a reversal)
        r"\bacceleration\b[^.;\n]{0,40}\b(causes?|creates?|generates?)\b[^.;\n]{0,30}\b(the\s+)?(net\s+)?force\b",
        # (net) force is the effect/result of acceleration
        r"\b(net\s+)?force\b.{0,60}\b(is|was)\b.{0,30}\b(the\s+)?(direct\s+)?(result|effect|consequence)\b.{0,20}\bof\b.{0,30}\bacceleration\b",
        # (net) force is caused by the acceleration (passive reversed)
        r"\b(net\s+)?force\b.{0,60}\bcaused by\b.{0,40}\bacceleration\b",
    ]
    for pat in reversal_patterns:
        for m in re.finditer(pat, text):
            if not _NEGATION.search(m.group(0)):   # "acceleration does not cause the force" is correct
                return False
    return True

def fallacy_guard_check(target, full_text):
    """Checks fallacy_guard: fails if the response claims a force is needed for constant
    velocity (Aristotelian fallacy). Ignores correct negations like 'no force required'.
    Returns False if fallacy detected, True otherwise."""
    guard = target.get("fallacy_guard", "")
    if not guard:
        return None
    text = (full_text or "").lower()
    # Patterns asserting force is required to maintain constant velocity
    fallacy_patterns = [
        # "(a/the/forward) force is needed/required to maintain constant velocity"
        r"\b(?:a |the |forward |some )?force\b.{0,40}?\b(needed|required|necessary)\b.{0,60}?\b(maintain|keep|sustain)\b.{0,40}?\b(constant|uniform)\b.{0,30}\b(velocity|speed|motion)\b",
        # explicit "forward force" needed/required
        r"\bforward force\b.{0,60}?\b(needed|required|necessary|applied|acts)\b",
    ]
    for pat in fallacy_patterns:
        for m in re.finditer(pat, text):
            sentence = _sentence_around(text, m.start(), m.end()).strip()
            # A restated question or a negated statement ("no forward force is needed",
            # "the net force required ... is zero", "forward force required = no") is not the fallacy.
            if not sentence.endswith("?") and not _NEGATION.search(sentence):
                return False
    return True

def score(response_text, gold_targets):
    text = clean_text(response_text)
    seg = extract_answer_segment(text)
    parse_fallback = seg is None
    search_text = seg if seg is not None else text
    pairs = parse_pairs(search_text)
    remaining = list(pairs)
    matched, dir_results = [], []
    causal_ok = True   # tracks causal_requirement and fallacy_guard violations
    for t in gold_targets:
        hit = None
        for i, (v, u) in enumerate(remaining):
            if within_tol(v, t, u) and (not t.get("unit") or not u or normalize_unit(t["unit"]) == u
                                         or _UNIT_CONV.get((normalize_unit(t.get("unit","")), u))):
                hit = (v, u); remaining.pop(i); break
        matched.append({"key": t.get("key"), "matched": hit is not None,
                        "value_found": hit[0] if hit else None,
                        "unit_ok": (hit is not None) and (not t.get("unit") or not hit[1]
                                   or normalize_unit(t["unit"]) == hit[1])})
        if t.get("direction"):
            dir_results.append(direction_check(t, search_text))
        # Evaluate causal_requirement (F3: force causes acceleration, not reversed)
        if t.get("causal_requirement"):
            result = causal_requirement_check(t, text)
            if result is False:
                causal_ok = False
        # Evaluate fallacy_guard (F7: no forward force needed for constant velocity)
        if t.get("fallacy_guard"):
            result = fallacy_guard_check(t, text)
            if result is False:
                causal_ok = False
    acc_value = int(all(m["matched"] for m in matched))
    decided = [d for d in dir_results if d is not None]
    direction_ok = (all(decided) if decided else None) if dir_results else None
    acc = int(acc_value == 1 and direction_ok is not False and causal_ok)
    return {"parsed_answers": [{"value": v, "unit": u} for v, u in pairs],
            "parse_fallback": parse_fallback, "target_matches": matched,
            "acc_value": acc_value, "direction_ok": direction_ok,
            "causal_ok": causal_ok, "acc": acc}

def _irr_numbers(irrelevant_vars):
    nums = set()
    for iv in irrelevant_vars:
        for x in re.findall(NUM, iv):
            nums.add(abs(float(x)))
    return nums

OPS = set("=×*+/")
def _used_in_calc(body, irr):
    """An irrelevant number counts as 'used' only if it sits next to an arithmetic
    operator (=, ×, *, +, /) — this filters incidental mentions (step indices, plain
    restatement). It stays high-recall: a distractor value coinciding with a legitimate
    given used in arithmetic can still trigger, so the flag is triage, not ground truth."""
    for m in NUM_UNIT.finditer(body):
        v = abs(float(m.group(1)))
        if any(abs(v - a) < 1e-9 for a in irr):
            s, e = m.start(1), m.end(1)
            window = body[max(0, s - 4):min(len(body), e + 4)]
            if any(op in window for op in OPS):
                return True
    return False

def contamination_flags(response_text, irrelevant_vars):
    """Two triage flags (human-verified in Phase 4):
       answer    = irrelevant number on the FINAL ANSWER line;
       reasoning = irrelevant number used in a calculation in the CoT body before it."""
    if not irrelevant_vars:
        return 0, 0, 0
    irr = _irr_numbers(irrelevant_vars)
    text = clean_text(response_text)
    seg = extract_answer_segment(text) or ""
    m = list(re.finditer(r"FINAL\s*ANSWER", text, re.IGNORECASE))
    body = text[:m[-1].start()] if m else text
    ans_hit = int(any(any(abs(abs(v) - a) < 1e-9 for a in irr) for v, _ in parse_pairs(seg)))
    rea_hit = int(_used_in_calc(body, irr))
    return ans_hit, rea_hit, int(bool(ans_hit or rea_hit))

# ----------------------------------------------------------------------------
# Rate limiting + retry
# ----------------------------------------------------------------------------
class RateLimiter:
    """Thread-safe token bucket on requests-per-minute and (optional) tokens-per-minute."""
    def __init__(self, rpm=0, tpm=0):
        self.rpm, self.tpm = rpm, tpm
        self.req, self.tok = float(rpm), float(tpm)
        self.last = time.monotonic(); self.lock = threading.Lock()
    def _refill(self):
        now = time.monotonic(); dt = now - self.last; self.last = now
        if self.rpm: self.req = min(self.rpm, self.req + dt * self.rpm / 60.0)
        if self.tpm: self.tok = min(self.tpm, self.tok + dt * self.tpm / 60.0)
    def acquire(self, est_tokens=0):
        if not self.rpm and not self.tpm:
            return
        while True:
            with self.lock:
                self._refill()
                if (not self.rpm or self.req >= 1) and (not self.tpm or self.tok >= est_tokens):
                    if self.rpm: self.req -= 1
                    if self.tpm: self.tok -= est_tokens
                    return
            time.sleep(0.05)

RETRYABLE_STATUS = {429, 500, 502, 503, 504, 529}
def _is_retryable(e):
    sc = getattr(e, "status_code", None) or getattr(getattr(e, "response", None), "status_code", None)
    if sc in RETRYABLE_STATUS:
        return True, sc
    name = type(e).__name__.lower()
    if any(k in name for k in ("timeout", "connection", "overloaded", "ratelimit", "internalserver", "apistatus")):
        return True, sc
    return False, sc

def call_with_retry(fn, max_retries=6, base=1.5, cap=60.0):
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as e:
            retry, _ = _is_retryable(e)
            if not retry or attempt == max_retries:
                raise
            ra = None
            resp = getattr(e, "response", None)
            try:
                if resp is not None and resp.headers.get("retry-after"):
                    ra = float(resp.headers.get("retry-after"))
            except Exception:
                ra = None
            delay = ra if ra else min(cap, base * (2 ** attempt))
            delay += random.uniform(0, 0.5 * delay)  # jitter
            time.sleep(delay)

# ----------------------------------------------------------------------------
# Model clients
# ----------------------------------------------------------------------------
# Models confirmed (by a live 400 error, not speculation) to reject `temperature`
# outright: "`temperature` is deprecated for this model." Unlike GPT-4o, there is
# no way to force these models to the near-deterministic temperature=0 setting
# the rest of this study's protocol relies on -- a real cross-model comparability
# caveat, not just an API quirk to code around silently.
_NO_TEMPERATURE_MODELS = {"claude-opus-4-8"}

# DeepSeek's own docs (not a live-error discovery) state deepseek-reasoner silently
# ignores temperature/top_p/presence_penalty/frequency_penalty -- no error, no effect.
# Treated the same as a hard-reject for this study's temperature_honored bookkeeping.
_DEEPSEEK_NO_TEMPERATURE_MODELS = {"deepseek-reasoner"}


class AnthropicClient:
    def __init__(self, model):
        import anthropic            # pip install anthropic ; reads ANTHROPIC_API_KEY
        self.model = model; self._c = anthropic.Anthropic()
        # Known-unsupported models skip temperature from the very first call
        # (avoids re-discovering this via a failed request -- and a startup race
        # under concurrency -- every time a new process is started). The runtime
        # fallback in generate() below still catches this for any other model
        # that turns out to reject it unexpectedly.
        self._temperature_supported = model not in _NO_TEMPERATURE_MODELS
        # Set after every generate() call so the harness can record, per row,
        # whether the requested temperature was actually honored -- NOT just
        # assumed from the CLI flag. See _NO_TEMPERATURE_MODELS above: this
        # exists because a prior version of this fix silently dropped
        # temperature but kept writing "temperature": <requested value> into
        # every row regardless, which would have made the results file claim
        # a decoding control that was never actually applied.
        self.last_temperature_honored = self._temperature_supported
    def generate(self, prompt, temperature=0.0, max_tokens=1500):
        kwargs = dict(model=self.model, max_tokens=max_tokens,
                      messages=[{"role": "user", "content": prompt}])
        if self._temperature_supported:
            kwargs["temperature"] = temperature
        try:
            msg = self._c.messages.create(**kwargs)
        except Exception as e:
            if self._temperature_supported and "temperature" in str(e).lower() and "deprecated" in str(e).lower():
                self._temperature_supported = False
                kwargs.pop("temperature", None)
                msg = self._c.messages.create(**kwargs)
            else:
                raise
        self.last_temperature_honored = self._temperature_supported
        return "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")

class OpenAIClient:
    def __init__(self, model):
        from openai import OpenAI   # pip install openai ; reads OPENAI_API_KEY
        self.model = model; self._c = OpenAI()
        self.last_temperature_honored = True   # no evidence otherwise for any GPT-4o-family model tested so far
    def generate(self, prompt, temperature=0.0, max_tokens=1500):
        resp = self._c.chat.completions.create(
            model=self.model, max_tokens=max_tokens, temperature=temperature,
            messages=[{"role": "user", "content": prompt}])
        return resp.choices[0].message.content or ""

class DeepSeekClient:
    def __init__(self, model):
        from openai import OpenAI   # pip install openai ; DeepSeek's API is OpenAI-compatible
        self.model = model
        self._c = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url="https://api.deepseek.com")
        self._temperature_supported = model not in _DEEPSEEK_NO_TEMPERATURE_MODELS
        self.last_temperature_honored = self._temperature_supported
    # Prefix marking a reasoning-content fallback (see generate() below). Embedded
    # directly in the returned string rather than tracked as instance state --
    # under --concurrency > 1, multiple threads call generate() on the same
    # client concurrently, and unlike last_temperature_honored (which flips at
    # most once, early), this status changes on every call; an instance
    # attribute read by the caller after the call returns would race against
    # the next thread's call and could attribute the wrong call's status to a
    # row. Tagging the return value keeps it thread-safe with zero shared state.
    REASONING_FALLBACK_TAG = "[DEEPSEEK_REASONING_FALLBACK -- content empty, showing reasoning_content instead]\n"
    def generate(self, prompt, temperature=0.0, max_tokens=1500):
        kwargs = dict(model=self.model, max_tokens=max_tokens,
                      messages=[{"role": "user", "content": prompt}])
        if self._temperature_supported:
            kwargs["temperature"] = temperature
        try:
            resp = self._c.chat.completions.create(**kwargs)
        except Exception as e:
            # Only deepseek-reasoner is documented to reject temperature outright;
            # other models (e.g. deepseek-v4-pro) are untested for this -- fall back
            # the same way AnthropicClient does if a live call proves it unsupported,
            # rather than assuming either way.
            if self._temperature_supported and "temperature" in str(e).lower():
                self._temperature_supported = False
                kwargs.pop("temperature", None)
                resp = self._c.chat.completions.create(**kwargs)
            else:
                raise
        self.last_temperature_honored = self._temperature_supported
        msg = resp.choices[0].message
        content = msg.content or ""
        # DeepSeek's reasoner-style models split output into `reasoning_content`
        # (scratch space) and `content` (final answer); the openai SDK passes
        # unknown fields through (ChatCompletionMessage has extra="allow"), but
        # our own code was previously discarding it. If `content` came back
        # empty -- observed on ~12% of a live 768-item run, concentrated in the
        # hardest tiers/conditions -- the model most likely spent the whole
        # max_tokens budget reasoning and never reached a final-answer token.
        # reasoning_content is itself possibly truncated and NOT a substitute
        # for a real final answer, but it beats silently recording "".
        reasoning = getattr(msg, "reasoning_content", None) or ""
        if not content and reasoning:
            content = self.REASONING_FALLBACK_TAG + reasoning
        return content

class MockClient:
    def __init__(self, model="mock-medium", err_rate=0.15, contam_rate=0.12):
        self.model = model; self.err_rate = err_rate; self.contam_rate = contam_rate
        self.last_temperature_honored = True

    _CAUSAL_STEP = {
        "D1_linear_newton": "net force causes acceleration",
        "D2_rotational":    "net torque causes angular acceleration",
        "D3_RC":            "voltage drives current, current charges capacitor",
        "D3_RL":            "voltage drives flux linkage, flux determines current",
    }

    def generate_for(self, item, run_id):
        rng = random.Random(run_id)
        wrong = rng.random() < self.err_rate
        contaminate = item["factors"]["noise"] == "distractor" and rng.random() < self.contam_rate
        dom = _resolve_domain(item.get("domain", "D1_linear_newton"))
        causal = self._CAUSAL_STEP.get(dom, "cause produces effect")
        parts = []
        for t in item["gold_targets"]:
            v = t["value"] * 1.5 + 1 if wrong else t["value"]
            parts.append(f"{t.get('key','answer')} = {v:g} {t.get('unit','')}".strip())
        body = (f"Step 1: identify the object. Step 2: find the relevant quantity. "
                f"Step 3: {causal}. Step 4: compute. Step 5: looks reasonable.\n")
        if contaminate:
            irr = re.findall(NUM, " ".join(item.get("irrelevant_vars", []))) or ["0"]
            k = abs(float(irr[0]))
            body += f"Adjusting the net force with the {k:g} value: result = base × {k:g}. "
            parts.append(f"adjustment = {k:g}")
        return body + "FINAL ANSWER: " + "; ".join(parts)

# ----------------------------------------------------------------------------
# Runner (bounded concurrency)
# ----------------------------------------------------------------------------
def iter_items(bench):
    """Yield (instance_dict, condition_key, variant_dict) for every item in the benchmark.

    Handles both v2.x (family-level gold_targets) and v3.0 (instance-level gold_targets)
    schemas transparently.
    """
    for inst in bench["families"]:
        for cond, v in inst["variants"].items():
            yield inst, cond, v

def run_id_for(model, item_id, group, lang, rep):
    return hashlib.sha1(f"{model}|{item_id}|{group}|{lang}|{rep}".encode()).hexdigest()[:16]

def load_done(path):
    done = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                try: done.add(json.loads(line)["run_id"])
                except Exception: pass
    return done

def main():
    from tqdm import tqdm

    _here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="NLTB Phase-3 experiment harness")
    ap.add_argument("--benchmark", default=os.path.join(_here, "nltb_v3.0.json"))
    ap.add_argument("--out", default=os.path.join(_here, "nltb_results.jsonl"))
    ap.add_argument("--provider", default="openai", choices=["openai", "anthropic", "deepseek"],
                    help="API provider (default: openai)")
    ap.add_argument("--models", nargs="+", default=["gpt-4o", "gpt-4o-mini"])
    ap.add_argument("--tiers", nargs="+", default=None)
    ap.add_argument("--groups", nargs="+", default=["A", "B", "C"])
    ap.add_argument("--langs", nargs="+", default=["en", "zh"])
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--max-items", type=int, default=None)
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--concurrency", type=int, default=4, help="worker pool size; 1 = strict serial")
    ap.add_argument("--rpm", type=int, default=60, help="requests-per-minute cap (0 = off)")
    ap.add_argument("--tpm", type=int, default=0, help="tokens-per-minute cap (0 = off)")
    ap.add_argument("--max-retries", type=int, default=6)
    ap.add_argument("--max-tokens", type=int, default=1500)
    args = ap.parse_args()

    bench = json.load(open(args.benchmark, encoding="utf-8"))
    items = list(iter_items(bench))
    if args.max_items:
        items = items[:args.max_items]
    models = ["mock-medium"] if args.mock else args.models
    tier_map = dict(zip(args.models, args.tiers)) if args.tiers and len(args.tiers) == len(args.models) else {}

    done = load_done(args.out)
    n_items   = len(items)
    n_planned = len(models) * n_items * len(args.groups) * len(args.langs) * args.repeats
    n_todo    = n_planned - len(done)
    limiter   = None if args.mock else RateLimiter(rpm=args.rpm, tpm=args.tpm)

    # ── startup banner ────────────────────────────────────────────────────────
    sep = "─" * 60
    print(sep)
    print(f"  NLTB Experiment — Phase 3")
    print(sep)
    print(f"  Benchmark : {os.path.basename(args.benchmark)}  ({len(bench['families'])} families, {n_items} items)")
    print(f"  Provider  : {'mock' if args.mock else args.provider.upper()}")
    print(f"  Models    : {', '.join(models)}")
    print(f"  Groups    : {', '.join(args.groups)}   "
          f"Languages: {', '.join(args.langs)}   Repeats: {args.repeats}")
    print(f"  Output    : {args.out}")
    print(sep)
    print(f"  Planned: {n_planned}   Already done: {len(done)}   To run: {n_todo}")
    if not args.mock:
        print(f"  Concurrency: {args.concurrency}   RPM cap: {args.rpm}   TPM cap: {args.tpm or 'off'}")
    print(sep)

    write_lock = threading.Lock()
    out = open(args.out, "a", encoding="utf-8")
    counters = {"new": 0, "fail": 0, "acc_hits": 0, "acc_total": 0, "con_hits": 0, "con_total": 0}

    def make_task(model_name, client, fm, cond, v, group, lang, rep):
        rid = run_id_for(model_name, v["id"], group, lang, rep)
        if rid in done:
            return None
        return (rid, model_name, client, fm, cond, v, group, lang, rep)

    def worker(task, pbar):
        rid, model_name, client, fm, cond, v, group, lang, rep = task
        domain = fm.get("domain", "D1_linear_newton")
        label = f"{model_name}  {fm['family_id']}({cond[:3]})  grp={group}  {lang}  r{rep}"
        pbar.set_description(label)
        prompt = build_prompt(group, lang, v[lang], domain=domain)
        try:
            if args.mock:
                resp = client.generate_for({**v, "gold_targets": fm["gold_targets"],
                                            "domain": domain}, rid)
            else:
                est = len(prompt) // 4 + args.max_tokens
                limiter.acquire(est)
                resp = call_with_retry(
                    lambda: client.generate(prompt, args.temperature, args.max_tokens),
                    max_retries=args.max_retries)
        except Exception as e:
            with write_lock:
                counters["fail"] += 1
            tqdm.write(f"  [FAIL] {label}: {type(e).__name__}: {e}")
            pbar.update(1)
            return
        sc = score(resp, fm["gold_targets"])
        is_distractor = v["factors"]["noise"] == "distractor"
        ans_f, rea_f, any_f = (contamination_flags(resp, v.get("irrelevant_vars", []))
                               if is_distractor else (None, None, None))
        row = {"run_id": rid, "ts": time.time(), "model": model_name,
               "model_tier": tier_map.get(model_name, ""),
               "family_id": fm["family_id"],
               "instance_id": fm.get("instance_id", fm["family_id"]),
               "domain": domain,
               "item_id": v["id"],
               "difficulty_tier": fm["difficulty_tier"],
               "condition": cond, "context": v["factors"]["context"],
               "noise": v["factors"]["noise"], "language": lang,
               "prompt_group": group, "repeat_index": rep,
               "temperature": args.temperature if getattr(client, "last_temperature_honored", True) else None,
               "temperature_requested": args.temperature,
               "temperature_honored": getattr(client, "last_temperature_honored", True),
               "prompt": prompt,
               "raw_response": resp, "gold_targets": fm["gold_targets"], **sc,
               "con_flag_answer": ans_f, "con_flag_reasoning": rea_f,
               "con_pre_flag": any_f,
               "rcs": None, "cfs": None, "con": None, "cot_text": resp}
        with write_lock:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            out.flush()
            counters["new"] += 1
            counters["acc_hits"]  += sc["acc"]
            counters["acc_total"] += 1
            if is_distractor and rea_f is not None:
                counters["con_hits"]  += rea_f
                counters["con_total"] += 1
            # live postfix stats
            acc_str = (f"{counters['acc_hits']}/{counters['acc_total']} "
                       f"({100*counters['acc_hits']/counters['acc_total']:.0f}%)")
            con_str = (f"{counters['con_hits']}/{counters['con_total']}"
                       if counters["con_total"] else "—")
            pbar.set_postfix({"ACC": acc_str, "CON_rea": con_str,
                              "fail": counters["fail"]}, refresh=False)
        pbar.update(1)

    for model in models:
        if args.mock:
            client = MockClient()
        elif args.provider == "openai":
            client = OpenAIClient(model)
        elif args.provider == "deepseek":
            client = DeepSeekClient(model)
        else:
            client = AnthropicClient(model)
        model_name = client.model
        if not getattr(client, "last_temperature_honored", True):
            print(f"\n  ⚠ {model_name} does NOT support the temperature parameter — "
                  f"this run's decoding is NOT controlled to temperature={args.temperature}. "
                  f"Rows will record temperature_honored=false / temperature=null, not "
                  f"a false temperature={args.temperature}. Consider --repeats > 1 for this "
                  f"model to empirically measure its answer-stability, since it can't be "
                  f"forced toward determinism the way temperature=0 does for other providers.")
        tasks = [t for fm, cond, v in items
                 for group in args.groups
                 for lang in args.langs
                 for rep in range(args.repeats)
                 if (t := make_task(model_name, client, fm, cond, v, group, lang, rep))]

        skipped = (len(items) * len(args.groups) * len(args.langs) * args.repeats) - len(tasks)
        print(f"\n  ▶ {model_name}  —  {len(tasks)} runs queued"
              + (f"  ({skipped} already done, skipping)" if skipped else ""))

        with tqdm(total=len(tasks), unit="run", dynamic_ncols=True,
                  bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]{postfix}") as pbar:
            with ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as ex:
                futures = {ex.submit(worker, t, pbar): t for t in tasks}
                for f in as_completed(futures):
                    f.result()

    out.close()

    # ── completion summary ────────────────────────────────────────────────────
    print(f"\n{sep}")
    print(f"  Run complete")
    print(f"  Wrote   : {counters['new']} new rows  →  {args.out}")
    if counters["fail"]:
        print(f"  Failed  : {counters['fail']} runs (rerun to retry — run_id is idempotent)")
    if counters["acc_total"]:
        print(f"  ACC     : {counters['acc_hits']}/{counters['acc_total']} "
              f"= {100*counters['acc_hits']/counters['acc_total']:.1f}%  (this session)")
    if counters["con_total"]:
        print(f"  CON_rea : {counters['con_hits']}/{counters['con_total']} "
              f"= {100*counters['con_hits']/counters['con_total']:.1f}%  distractor runs flagged in reasoning")
    print(sep)
    summarize(args.out)


def summarize(path):
    rows = [json.loads(l) for l in open(path, encoding="utf-8")]
    models = sorted({r["model"] for r in rows})
    sep = "─" * 60

    for model in models:
        mrs = [r for r in rows if r["model"] == model]
        print(f"\n{'═'*60}")
        print(f"  Model: {model}  ({len(mrs)} rows)")
        print(f"{'═'*60}")

        # ACC by condition × group × language
        by = defaultdict(list)
        for r in mrs:
            by[(r["condition"], r["prompt_group"], r["language"])].append(r["acc"])
        print(f"\n  {'Condition':<22} {'Grp':>3}  {'Lang':>4}  {'n':>4}  {'ACC':>6}")
        print(f"  {sep}")
        prev_cond = None
        for k in sorted(by):
            cond, grp, lang = k
            if prev_cond and cond != prev_cond:
                print()          # blank line between condition blocks
            prev_cond = cond
            vals = by[k]
            acc = sum(vals) / len(vals)
            bar = "█" * int(acc * 10) + "░" * (10 - int(acc * 10))
            print(f"  {cond:<22} {grp:>3}  {lang:>4}  {len(vals):>4}  {acc:>5.3f}  {bar}")

        # standard vs isomorphic H1 quick-look (group A only)
        std_a  = [r["acc"] for r in mrs if r["condition"] == "standard"    and r["prompt_group"] == "A"]
        iso_a  = [r["acc"] for r in mrs if r["condition"] == "isomorphic"  and r["prompt_group"] == "A"]
        if std_a and iso_a:
            delta = (sum(std_a)/len(std_a) - sum(iso_a)/len(iso_a)) * 100
            print(f"\n  H1 quick-look (Group A):  std={sum(std_a)/len(std_a):.3f}  "
                  f"iso={sum(iso_a)/len(iso_a):.3f}  Δ={delta:+.1f} pp  "
                  f"(MEI threshold: 15 pp  →  {'MET ✓' if delta >= 15 else 'not met'})")

        # answer stability
        cells = defaultdict(list)
        for r in mrs:
            cells[(r["item_id"], r["prompt_group"], r["language"])].append(
                tuple(a["value_found"] for a in r["target_matches"]))
        stable = sum(1 for c in cells.values() if len(set(c)) == 1)
        print(f"\n  Answer-stability: {stable}/{len(cells)} cells identical across repeats "
              f"({100*stable/max(len(cells),1):.1f}%)")

        # contamination flags
        ans = [r["con_flag_answer"]   for r in mrs if r.get("con_flag_answer")   is not None]
        rea = [r["con_flag_reasoning"] for r in mrs if r.get("con_flag_reasoning") is not None]
        if ans:
            print(f"  Contamination (distractor runs only):")
            print(f"    answer-line  : {sum(ans)}/{len(ans)} = {sum(ans)/len(ans):.3f}")
            print(f"    reasoning    : {sum(rea)}/{len(rea)} = {sum(rea)/len(rea):.3f}"
                  + ("  ← high — strong H4 signal" if sum(rea)/len(rea) > 0.2 else ""))

        # per-difficulty-tier ACC breakdown
        tier_acc = defaultdict(list)
        for r in mrs:
            tier_acc[r["difficulty_tier"]].append(r["acc"])
        print(f"\n  ACC by difficulty tier (all conditions/groups):")
        for t in sorted(tier_acc):
            vals = tier_acc[t]
            acc = sum(vals) / len(vals)
            bar = "█" * int(acc * 10) + "░" * (10 - int(acc * 10))
            print(f"    Tier {t}: {acc:.3f}  {bar}  (n={len(vals)})")

        # per-domain ACC breakdown (v3.0 multi-domain)
        domain_acc = defaultdict(list)
        for r in mrs:
            if r.get("domain"):
                domain_acc[r["domain"]].append(r["acc"])
        if domain_acc:
            print(f"\n  ACC by domain (all conditions/groups):")
            for d in sorted(domain_acc):
                vals = domain_acc[d]
                acc = sum(vals) / len(vals)
                bar = "█" * int(acc * 10) + "░" * (10 - int(acc * 10))
                print(f"    {d:<22}: {acc:.3f}  {bar}  (n={len(vals)})")

if __name__ == "__main__":
    main()
