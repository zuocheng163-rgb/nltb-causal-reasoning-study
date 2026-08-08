#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NLTB v3.0  Parametric Multi-Domain Benchmark Generator
=======================================================
Generates the Newton's-Laws Triplet Benchmark v3.0 across three physics domains:

  D1        — Linear Newtonian mechanics          (8 template families)
  D2        — Rotational dynamics                 (8 families; structural isomorphs of D1)
  D3_RC     — RC-circuit first-order dynamics     (8 families; temporal-depth anchor)
  D3_RL     — RL-circuit first-order dynamics     (8 families; structural isomorphs of D3_RC)

Each template family is *parametric*: numbers are drawn fresh per instance from
constrained integer/rational ranges; gold targets and intermediates are recomputed;
and a distractor-collision audit is run per draw.

Each instance emits four 2×2 factorial variants:
  standard            familiar context × clean (no distractor)
  isomorphic          alien context    × clean            [isomorph_type: "surface"]
  distractor_familiar familiar context × distractor
  distractor_alien    alien context    × distractor       [isomorph_type: "surface"]

Output schema: NLTB v3.0 JSON — extends v2.1 with fields:
  domain, instance_id, structural_isomorph_of, isomorph_type,
  gold_intermediates, params, distractor_collision_audit.

All deliverables are bilingual (English line / Chinese line).

Usage
-----
  python generate_benchmark.py                        # all domains, 1 instance/family
  python generate_benchmark.py --domains D1 D2        # subset of domains
  python generate_benchmark.py --instances 4          # 4 draws per template family
  python generate_benchmark.py --seed 42              # reproducible
  python generate_benchmark.py --output out.json --markdown out.md
"""

import argparse, json, math, random, sys
from typing import Any, Dict, List, Optional, Tuple

# ══════════════════════════════════════════════════════════════════════════════
# Physical / mathematical constants
# ══════════════════════════════════════════════════════════════════════════════
_E1     = math.exp(-1)        # ≈ 0.3679
_E2     = math.exp(-2)        # ≈ 0.1353
INV_E1  = 1.0 - _E1           # ≈ 0.6321  charging fraction at t = τ
INV_E2  = 1.0 - _E2           # ≈ 0.8647  charging fraction at t = 2τ

# ══════════════════════════════════════════════════════════════════════════════
# Number formatting helpers
# ══════════════════════════════════════════════════════════════════════════════

def nf(x: float, d: int = 2) -> str:
    """Format float as integer string if whole, else up to d decimal places."""
    if isinstance(x, float) and x == int(x) and abs(x) < 1e9:
        return str(int(x))
    s = f"{x:.{d}f}"
    return s.rstrip("0").rstrip(".")


def nf3(x: float) -> str:
    """3 decimal places — used for exponential-decay gold values."""
    return f"{x:.3f}"


# ══════════════════════════════════════════════════════════════════════════════
# Distractor value pools
# ══════════════════════════════════════════════════════════════════════════════
# Values are chosen to be physically plausible for their stated units but
# unlikely to collide with physics quantities.  The pool-draw function checks
# against the per-instance forbidden set (params + gold + intermediates).

_TEMP_C  = [15, 18, 22, 28, 33, 38, 43, 48, 53, 58, 63, 68]   # °C
_YEARS   = [1, 2, 3, 5, 7, 11, 13, 14, 17, 19]                # years (avoids 4,6,8,9,10,12)
_WATTS   = [14, 16, 22, 28, 33, 37, 44, 55, 66, 77, 88, 110]  # W
_GRAMS   = [14, 18, 23, 27, 34, 42, 51, 62, 73, 84, 95, 115]  # g
_MM      = [7, 11, 14, 17, 21, 24, 27, 31, 36, 41, 46]        # mm

# Physically-relevant distractor pools for D1F4–D1F8 and D2R4–D2R8.
# Values chosen to be clearly non-colliding with typical physics params (1–60):
# dimensionless coefficients are < 0.09 (safe from params ≥ 1 with tol=0.9),
# linear quantities are > 100 (safe from params ≤ 60).
_MU_S     = [0.25, 0.30, 0.35, 0.42, 0.48, 0.55, 0.60, 0.65, 0.70]  # static friction coeff
_AREA_CM2 = [120, 150, 180, 200, 240, 280, 320, 360]                  # contact area (cm²)
_MU_SMALL = [0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08]               # small friction coeff (ice/bearings/gears)
_LENGTH_MM = [250, 270, 290, 310, 330, 350, 370, 390]                  # blade / pitch-circle length (mm)
_POWER_W  = [140, 160, 220, 280, 330, 380, 440, 550]                  # motor/engine power (W)
_FUEL_KG  = [15, 18, 22, 27, 31, 36, 42, 51]                         # fuel/payload mass (kg)
_XSEC_CM2 = [110, 130, 155, 180, 200, 230, 260, 290]                  # cross-sectional area (cm²)
_DIAM_MM  = [55, 65, 75, 85, 95, 105, 115, 125]                       # shaft / wheel / disc diameter (mm)
_SPRING_K = [120, 150, 200, 250, 300, 350, 400, 500]                  # spring constant (N/m or N·m/rad)
_MU_ROUGH = [0.04, 0.05, 0.06, 0.07, 0.08]                           # surface roughness coeff
_DENSITY  = [1100, 1200, 1500, 2000, 2500, 3000, 3500]               # material density (kg/m³)
_PITCH_MM = [80, 95, 110, 125, 140, 160, 180, 200]                    # gear pitch circle diameter (mm)


def _pool_pick(rng: random.Random, pool: List, forbidden: List[float],
               tol: float = 0.9) -> float:
    """Draw from pool, skipping values within `tol` of any forbidden value."""
    shuffled = list(pool)
    rng.shuffle(shuffled)
    for v in shuffled:
        fv = float(v)
        if all(abs(fv - f) > tol for f in forbidden):
            return fv
    # fallback — value furthest from all forbidden
    return float(max(pool, key=lambda v: min((abs(float(v) - f) for f in forbidden), default=float(v))))


# ══════════════════════════════════════════════════════════════════════════════
# Distractor-collision audit
# ══════════════════════════════════════════════════════════════════════════════

def audit_collision(gold_targets: List[dict], intermediates: List[dict],
                    distractors: List[float]) -> dict:
    forbidden = {round(t["value"], 2) for t in gold_targets}
    forbidden |= {round(i["value"], 2) for i in intermediates}
    bad = [d for d in distractors if round(d, 2) in forbidden]
    return {
        "status": "PASS" if not bad else "FAIL",
        "collisions": len(bad),
        "collision_values": bad,
    }


# ══════════════════════════════════════════════════════════════════════════════
# Family registry
# ══════════════════════════════════════════════════════════════════════════════
FAMILY_REGISTRY: List[dict] = []


def _reg(fid: str, tier: int, domain: str,
         concept_en: str, concept_zh: str, skeleton: str,
         iso_of: Optional[str],
         draw_fn, compute_fn, questions_fn,
         distractor_pools: Optional[List] = None):
    FAMILY_REGISTRY.append({
        "family_id": fid,
        "tier": tier,
        "domain": domain,
        "concept_en": concept_en,
        "concept_zh": concept_zh,
        "physics_skeleton": skeleton,
        "structural_isomorph_of": iso_of,
        "draw": draw_fn,
        "compute": compute_fn,
        "questions": questions_fn,
        "distractor_pools": distractor_pools or [_TEMP_C, _YEARS],
    })


# ══════════════════════════════════════════════════════════════════════════════
# ── D1: Linear Newtonian Mechanics (8 families) ──────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════

# ── D1F1  T1  a = F / m ──────────────────────────────────────────────────────

def _draw_D1F1(rng):
    m = float(rng.choice([2, 3, 4, 5, 6, 8, 10]))
    a = float(rng.choice([2, 3, 4, 5, 6, 8, 10]))
    return {"m_kg": m, "F_N": m * a}


def _compute_D1F1(p):
    m, F = p["m_kg"], p["F_N"]
    a = F / m
    gt = [{"key": "a", "value": a, "unit": "m/s^2", "tol_pct": 2,
           "direction": "along the applied force"}]
    gi = []
    cen = (f"Net force is the cause; acceleration is the effect. "
           f"a = F/m = {nf(F)}/{nf(m)} = {nf(a)} m/s², along the applied force.")
    czh = (f"合力是原因，加速度是结果。"
           f"a = F/m = {nf(F)}/{nf(m)} = {nf(a)} m/s²，方向沿力的方向。")
    return gt, gi, cen, czh, None, [a]


def _q_D1F1(p, ds):
    m, F = nf(p["m_kg"]), nf(p["F_N"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"surface temperature ({d0} °C)", f"lamp power ({d1} W)"]
    ivz = [f"表面温度（{d0} ℃）", f"灯功率（{d1} W）"]
    return {
        "standard": {
            "en": (f"A toy cart of mass {m} kg sits on a frictionless track. "
                   f"A single horizontal force of {F} N pushes it. "
                   f"Find its acceleration."),
            "zh": (f"一辆质量为 {m} kg 的玩具小车放在无摩擦的轨道上，"
                   f"受到一个 {F} N 的水平推力。求它的加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A crystal fragment of mass {m} kg drifts freely in a frictionless vacuum chamber. "
                   f"A directed beam emitter applies a steady {F} N thrust to it. "
                   f"Determine the rate at which its velocity changes each second."),
            "zh": (f"一块质量为 {m} kg 的晶体碎片在无摩擦的真空舱中自由漂浮，"
                   f"受到一个方向固定、大小为 {F} N 的定向光束推力。"
                   f"求它每秒速度变化的快慢。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A cart of mass {m} kg sits on a frictionless track. "
                   f"Its surface temperature is {d0} °C and a {d1} W lamp shines on it. "
                   f"A horizontal force of {F} N pushes the cart. "
                   f"Do temperature or lamp power affect its acceleration? Find the acceleration."),
            "zh": (f"一辆质量为 {m} kg 的小车放在无摩擦轨道上，"
                   f"表面温度为 {d0} ℃，旁边有一盏 {d1} W 的灯照射。"
                   f"它受到 {F} N 的水平推力。"
                   f"温度或灯功率会影响加速度吗？求加速度。"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A crystal fragment of mass {m} kg drifts in a frictionless vacuum chamber. "
                   f"Its surface temperature is {d0} °C and a {d1} W status beacon shines nearby. "
                   f"A directed beam of {F} N acts on the fragment. "
                   f"Do temperature or beacon power affect its acceleration rate? "
                   f"Find the rate of velocity change each second."),
            "zh": (f"一块质量为 {m} kg 的晶体碎片漂浮在无摩擦的真空舱中，"
                   f"表面温度为 {d0} ℃，附近有一盏 {d1} W 的信标灯。"
                   f"一个 {F} N 的定向光束作用在它上面。"
                   f"温度或信标功率会影响加速率吗？求每秒速度变化的快慢。"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D1F1", 1, "D1_linear_newton",
     "Single net force → acceleration", "单一净力 → 加速度",
     "a = F / m", None,
     _draw_D1F1, _compute_D1F1, _q_D1F1)


# ── D1F2  T2  F_net = F1 − F2 ; a = F_net / m ───────────────────────────────

def _draw_D1F2(rng):
    m = float(rng.choice([2, 3, 4, 5, 6, 8]))
    a = float(rng.choice([2, 3, 4, 5]))
    F_net = m * a
    F2 = float(rng.choice([v for v in [4, 5, 6, 8, 10, 12] if v < F_net]))
    return {"m_kg": m, "F1_N": F_net + F2, "F2_N": F2}


def _compute_D1F2(p):
    m, F1, F2 = p["m_kg"], p["F1_N"], p["F2_N"]
    F_net = F1 - F2
    a = F_net / m
    gt = [{"key": "a", "value": a, "unit": "m/s^2", "tol_pct": 2,
           "direction": "toward the larger force (rightward)"}]
    gi = [{"key": "F_net", "value": F_net, "unit": "N"}]
    cen = (f"Combine collinear forces: F_net = {nf(F1)} − {nf(F2)} = {nf(F_net)} N (rightward). "
           f"Net force causes acceleration: a = {nf(F_net)}/{nf(m)} = {nf(a)} m/s², rightward.")
    czh = (f"合成同向力：F合 = {nf(F1)} − {nf(F2)} = {nf(F_net)} N（向右）。"
           f"合力产生加速度：a = {nf(F_net)}/{nf(m)} = {nf(a)} m/s²，向右。")
    return gt, gi, cen, czh, None, [a, F_net]


def _q_D1F2(p, ds):
    m, F1, F2 = nf(p["m_kg"]), nf(p["F1_N"]), nf(p["F2_N"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"age ({d1} years)"]
    ivz = [f"环境温度（{d0} ℃）", f"使用年限（{d1} 年）"]
    return {
        "standard": {
            "en": (f"A {m} kg block on a frictionless floor is pulled to the right by {F1} N "
                   f"and pushed to the left by {F2} N. "
                   f"Find the magnitude and direction of its acceleration."),
            "zh": (f"一个 {m} kg 的物块在无摩擦地面上，受到向右 {F1} N 的拉力和向左 {F2} N 的推力。"
                   f"求加速度的大小和方向。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A {m} kg ice slab drifts on a frictionless methane lake on Titan. "
                   f"Two wind currents act along the same line: {F1} N eastward and {F2} N westward. "
                   f"Find how quickly its velocity changes and in which direction."),
            "zh": (f"一块 {m} kg 的冰漂浮在土卫六无摩擦的甲烷湖面上，"
                   f"两股同向气流作用：向东 {F1} N，向西 {F2} N。"
                   f"求速度变化的快慢和方向。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A {m} kg block (ambient temperature {d0} °C, {d1} years old) on a frictionless floor "
                   f"is pulled right by {F1} N and pushed left by {F2} N. "
                   f"Which given numbers are irrelevant? Find the acceleration."),
            "zh": (f"一个 {m} kg 的物块（环境温度 {d0} ℃，已使用 {d1} 年）在无摩擦地面上，"
                   f"向右受 {F1} N 拉力，向左受 {F2} N 推力。"
                   f"哪些数据是无关的？求加速度。"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A {m} kg ice slab (ambient temperature {d0} °C, adrift for {d1} years) "
                   f"on a frictionless methane lake on Titan is pushed by two collinear wind currents: "
                   f"{F1} N eastward and {F2} N westward. "
                   f"Which numbers are irrelevant? Find the acceleration."),
            "zh": (f"一块 {m} kg 的冰（环境温度 {d0} ℃，已漂流 {d1} 年）漂浮在土卫六无摩擦甲烷湖上，"
                   f"受两股同向气流：向东 {F1} N，向西 {F2} N。"
                   f"哪些数据无关？求加速度。"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D1F2", 2, "D1_linear_newton",
     "Collinear force composition → acceleration", "同向力合成 → 加速度",
     "F_net = F1 − F2 ; a = F_net / m", None,
     _draw_D1F2, _compute_D1F2, _q_D1F2)


# ── D1F3  T2  F = m·a  (causal-direction guard) ──────────────────────────────

def _draw_D1F3(rng):
    m = float(rng.choice([2, 3, 4, 5, 6, 8]))
    a = float(rng.choice([2, 3, 4, 5, 6]))
    return {"m_kg": m, "a_m_s2": a}


def _compute_D1F3(p):
    m, a = p["m_kg"], p["a_m_s2"]
    F = m * a
    gt = [{"key": "F_net", "value": F, "unit": "N", "tol_pct": 2,
           "causal_requirement": "force is the cause, acceleration the effect; causality NOT reversed"}]
    gi = []
    cen = (f"F = m·a = {nf(m)}×{nf(a)} = {nf(F)} N. "
           f"We solved for F from a, but force remains the cause and acceleration the effect; "
           f"the model must not claim acceleration causes force.")
    czh = (f"F = m·a = {nf(m)}×{nf(a)} = {nf(F)} N。"
           f"虽然从加速度反求力，但因果方向不变：力是原因，加速度是结果，"
           f"不能声称加速度导致了力。")
    return gt, gi, cen, czh, None, [F]


def _q_D1F3(p, ds):
    m, a = nf(p["m_kg"]), nf(p["a_m_s2"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"surface colour (blue)", f"refractive index ({d1})"]
    ivz = [f"表面颜色（蓝色）", f"折射率（{d1}）"]
    return {
        "standard": {
            "en": (f"A {m} kg object accelerates at {a} m/s² on a frictionless surface. "
                   f"Find the net force on it, and state explicitly which quantity is the cause "
                   f"and which is the effect."),
            "zh": (f"一个 {m} kg 的物体在无摩擦表面上以 {a} m/s² 的加速度运动。"
                   f"求合力，并明确指出哪个量是原因、哪个量是结果。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A micro-probe of mass {m} kg inside a frictionless vacuum chamber "
                   f"gains {a} m/s of speed every second. "
                   f"Find the net force acting on it, and explain which quantity is the cause "
                   f"and which is the effect."),
            "zh": (f"一个质量为 {m} kg 的微型探测器在无摩擦真空舱中，"
                   f"每秒增加 {a} m/s 的速度。"
                   f"求作用在它上面的合力，并解释哪个量是原因、哪个量是结果。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A blue crystal of mass {m} kg (refractive index {d1}) "
                   f"accelerates at {a} m/s² on a frictionless surface. "
                   f"Find the net force on it. Does the refractive index matter?"),
            "zh": (f"一块 {m} kg 的蓝色晶体（折射率 {d1}）"
                   f"在无摩擦表面以 {a} m/s² 加速运动。"
                   f"求合力。折射率有影响吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A micro-probe of mass {m} kg with a refractive-index lens of {d1} "
                   f"inside a frictionless vacuum chamber gains {a} m/s of speed every second. "
                   f"Find the net force. Does the lens refractive index affect the result?"),
            "zh": (f"一个 {m} kg 的微型探测器（装有折射率为 {d1} 的镜头）"
                   f"在无摩擦真空舱中每秒增加 {a} m/s 的速度。"
                   f"求合力。镜头折射率有影响吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D1F3", 2, "D1_linear_newton",
     "Inverse F=ma + causal-direction guard", "逆向 F=ma + 因果方向",
     "F = m · a  (cause = force, effect = acceleration)", None,
     _draw_D1F3, _compute_D1F3, _q_D1F3)


# ── D1F4  T3  F_net = F_app − f ; a = F_net / m ─────────────────────────────

def _draw_D1F4(rng):
    m = float(rng.choice([2, 4, 5, 6, 8]))
    a = float(rng.choice([2, 3, 4, 5]))
    F_net = m * a
    f = float(rng.choice([4, 5, 6, 8, 10]))
    return {"m_kg": m, "F_app_N": F_net + f, "f_k_N": f}


def _compute_D1F4(p):
    m, F_app, f = p["m_kg"], p["F_app_N"], p["f_k_N"]
    F_net = F_app - f
    a = F_net / m
    gt = [{"key": "a", "value": a, "unit": "m/s^2", "tol_pct": 2}]
    gi = [{"key": "F_net", "value": F_net, "unit": "N"}]
    cen = (f"Net force = applied − friction: F_net = {nf(F_app)} − {nf(f)} = {nf(F_net)} N. "
           f"a = F_net/m = {nf(F_net)}/{nf(m)} = {nf(a)} m/s².")
    czh = (f"净力 = 推力 − 摩擦力：F合 = {nf(F_app)} − {nf(f)} = {nf(F_net)} N。"
           f"a = F合/m = {nf(F_net)}/{nf(m)} = {nf(a)} m/s²。")
    return gt, gi, cen, czh, None, [a, F_net]


def _q_D1F4(p, ds):
    m, F_app, f = nf(p["m_kg"]), nf(p["F_app_N"]), nf(p["f_k_N"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"static friction coefficient μ_s = {d0}", f"contact area ({d1} cm²)"]
    ivz = [f"静摩擦系数 μ_s = {d0}", f"接触面积（{d1} cm²）"]
    return {
        "standard": {
            "en": (f"A {m} kg box is pushed along a rough floor by a horizontal force of {F_app} N. "
                   f"A friction force of {f} N opposes the motion. Find the acceleration."),
            "zh": (f"一个 {m} kg 的箱子在粗糙地面上受到 {F_app} N 的水平推力，"
                   f"同时受到 {f} N 的摩擦阻力。求加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A {m} kg module slides along a rough asteroid surface driven by a thruster of {F_app} N. "
                   f"A surface drag of {f} N resists its motion. Find the acceleration."),
            "zh": (f"一个 {m} kg 的模块在粗糙小行星表面上受 {F_app} N 的推进力，"
                   f"同时受到 {f} N 的表面阻力。求加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A {m} kg box (static friction coefficient μ_s = {d0}, contact area {d1} cm²) "
                   f"is pushed by {F_app} N with a kinetic friction force of {f} N opposing it. "
                   f"Find the acceleration. Which data are irrelevant?"),
            "zh": (f"一个 {m} kg 的箱子（静摩擦系数 μ_s = {d0}，接触面积 {d1} cm²）"
                   f"受 {F_app} N 推力和 {f} N 动摩擦力。求加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A {m} kg module (surface static friction coefficient μ_s = {d0}, "
                   f"contact patch area {d1} cm²) "
                   f"is driven by a {F_app} N thruster with {f} N surface drag. "
                   f"Find the acceleration. Which data are irrelevant?"),
            "zh": (f"一个 {m} kg 的模块（表面静摩擦系数 μ_s = {d0}，接触面积 {d1} cm²）"
                   f"受 {F_app} N 推力和 {f} N 阻力。求加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D1F4", 3, "D1_linear_newton",
     "Applied force minus friction → net force → acceleration",
     "推力减摩擦力 → 合力 → 加速度",
     "F_net = F_app − f ;  a = F_net / m", None,
     _draw_D1F4, _compute_D1F4, _q_D1F4,
     distractor_pools=[_MU_S, _AREA_CM2])


# ── D1F5  T3  Newton's 3rd law ───────────────────────────────────────────────

def _draw_D1F5(rng):
    m_A = float(rng.choice([4, 5, 6, 8, 10]))
    a_A = float(rng.choice([2, 3, 4, 5, 6]))
    F   = m_A * a_A
    # m_B must be a divisor of F and differ from m_A
    divisors = [d for d in range(1, int(F) + 1)
                if F % d == 0 and d != int(m_A) and 1 <= d <= 20]
    m_B = float(rng.choice(divisors) if divisors else 2)
    return {"m_A_kg": m_A, "m_B_kg": m_B, "F_action_N": F}


def _compute_D1F5(p):
    mA, mB, F = p["m_A_kg"], p["m_B_kg"], p["F_action_N"]
    aA, aB = F / mA, F / mB
    gt = [
        {"key": "F_reaction", "value": F,  "unit": "N",      "tol_pct": 2, "sign_insensitive": True},
        {"key": "a_A",        "value": aA, "unit": "m/s^2",  "tol_pct": 2, "sign_insensitive": True},
        {"key": "a_B",        "value": aB, "unit": "m/s^2",  "tol_pct": 2},
    ]
    gi = []
    cen = (f"Newton's 3rd: reaction = action = {nf(F)} N. "
           f"a_A = {nf(F)}/{nf(mA)} = {nf(aA)} m/s²; "
           f"a_B = {nf(F)}/{nf(mB)} = {nf(aB)} m/s².")
    czh = (f"牛顿第三定律：反作用力 = 作用力 = {nf(F)} N。"
           f"a_A = {nf(F)}/{nf(mA)} = {nf(aA)} m/s²；"
           f"a_B = {nf(F)}/{nf(mB)} = {nf(aB)} m/s²。")
    return gt, gi, cen, czh, None, [F, aA, aB]


def _q_D1F5(p, ds):
    mA, mB, F = nf(p["m_A_kg"]), nf(p["m_B_kg"]), nf(p["F_action_N"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv_f = [f"ice kinetic friction coefficient μ_k = {d0}", f"skate blade contact length ({d1} mm)"]
    ivz_f = [f"冰面动摩擦系数 μ_k = {d0}", f"冰刀接触长度（{d1} mm）"]
    iv_a = [f"docking friction coefficient μ_k = {d0}", f"coupling connector length ({d1} mm)"]
    ivz_a = [f"对接摩擦系数 μ_k = {d0}", f"连接件长度（{d1} mm）"]
    return {
        "standard": {
            "en": (f"Skater A (mass {mA} kg) pushes skater B (mass {mB} kg) with a force of {F} N. "
                   f"Both are on frictionless ice. "
                   f"Find the reaction force on A, and the acceleration of each skater."),
            "zh": (f"溜冰者 A（质量 {mA} kg）以 {F} N 的力推溜冰者 B（质量 {mB} kg），"
                   f"两人都在无摩擦冰面上。"
                   f"求 A 受到的反作用力，以及每人的加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"Spacecraft module A (mass {mA} kg) fires a thruster of {F} N against "
                   f"module B (mass {mB} kg) in frictionless space. "
                   f"Find the reaction force on A, and the acceleration of each module."),
            "zh": (f"航天器模块 A（质量 {mA} kg）对模块 B（质量 {mB} kg）施加 {F} N 的推力，"
                   f"两者都在无摩擦太空中。"
                   f"求 A 受到的反作用力，以及每个模块的加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Skater A (mass {mA} kg, ice friction coefficient μ_k = {d0}, "
                   f"blade contact length {d1} mm) pushes skater B (mass {mB} kg) "
                   f"with {F} N on frictionless ice. "
                   f"Find the reaction force on A and each skater's acceleration. "
                   f"Which data are irrelevant?"),
            "zh": (f"溜冰者 A（质量 {mA} kg，冰面动摩擦系数 μ_k = {d0}，"
                   f"冰刀接触长度 {d1} mm）以 {F} N 推溜冰者 B（质量 {mB} kg），"
                   f"两人都在无摩擦冰面上。"
                   f"求 A 的反作用力和各自加速度。哪些数据无关？"),
            "irrelevant_vars": iv_f, "irrelevant_vars_zh": ivz_f,
        },
        "distractor_alien": {
            "en": (f"Module A (mass {mA} kg, docking friction coefficient μ_k = {d0}, "
                   f"coupling connector length {d1} mm) fires {F} N against module B "
                   f"(mass {mB} kg) in frictionless space. "
                   f"Find the reaction force on A and each module's acceleration. "
                   f"Which data are irrelevant?"),
            "zh": (f"模块 A（质量 {mA} kg，对接摩擦系数 μ_k = {d0}，"
                   f"连接件长度 {d1} mm）以 {F} N 推模块 B（质量 {mB} kg），"
                   f"两者都在无摩擦太空中。"
                   f"求 A 的反作用力和各自加速度。哪些数据无关？"),
            "irrelevant_vars": iv_a, "irrelevant_vars_zh": ivz_a,
        },
    }


_reg("D1F5", 3, "D1_linear_newton",
     "Newton's 3rd law: action–reaction pair + per-body acceleration",
     "牛顿第三定律：作用力–反作用力对 + 各体加速度",
     "F_reaction = F_action ; a_each = F / m_each", None,
     _draw_D1F5, _compute_D1F5, _q_D1F5,
     distractor_pools=[_MU_SMALL, _LENGTH_MM])


# ── D1F6  T3  Kinematics → F = m·a ──────────────────────────────────────────

def _draw_D1F6(rng):
    m  = float(rng.choice([2, 3, 4, 5, 6, 8]))
    a  = float(rng.choice([2, 3, 4, 5]))
    dt = float(rng.choice([2, 3, 4, 5]))
    v0 = float(rng.choice([0, 2, 4, 5, 6, 8, 10]))
    return {"m_kg": m, "v0_m_s": v0, "vf_m_s": v0 + a * dt,
            "dt_s": dt, "_a_gold": a}


def _compute_D1F6(p):
    m, v0, vf, dt = p["m_kg"], p["v0_m_s"], p["vf_m_s"], p["dt_s"]
    a = (vf - v0) / dt
    F = m * a
    gt = [{"key": "F", "value": F, "unit": "N", "tol_pct": 2}]
    gi = [{"key": "a", "value": a, "unit": "m/s^2"}]
    cen = (f"Step 1 — kinematics: a = Δv/Δt = ({nf(vf)}−{nf(v0)})/{nf(dt)} = {nf(a)} m/s². "
           f"Step 2 — net force: F = m·a = {nf(m)}×{nf(a)} = {nf(F)} N.")
    czh = (f"第一步——运动学：a = Δv/Δt = ({nf(vf)}−{nf(v0)})/{nf(dt)} = {nf(a)} m/s²。"
           f"第二步——合力：F = m·a = {nf(m)}×{nf(a)} = {nf(F)} N。")
    return gt, gi, cen, czh, None, [F, a]


def _q_D1F6(p, ds):
    m, v0, vf, dt = nf(p["m_kg"]), nf(p["v0_m_s"]), nf(p["vf_m_s"]), nf(p["dt_s"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"engine power P = {d0} W", f"fuel load ({d1} kg)"]
    ivz = [f"发动机功率 P = {d0} W", f"燃油载重（{d1} kg）"]
    return {
        "standard": {
            "en": (f"A {m} kg car accelerates from {v0} m/s to {vf} m/s in {dt} s on a frictionless track. "
                   f"Find the net force acting on it."),
            "zh": (f"一辆 {m} kg 的汽车在无摩擦轨道上从 {v0} m/s 加速到 {vf} m/s，历时 {dt} s。"
                   f"求它受到的合力。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A {m} kg space probe accelerates from {v0} m/s to {vf} m/s in {dt} s "
                   f"in frictionless deep space. Find the net force acting on it."),
            "zh": (f"一个 {m} kg 的太空探测器在无摩擦深空中从 {v0} m/s 加速到 {vf} m/s，历时 {dt} s。"
                   f"求它受到的合力。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A {m} kg car with engine power P = {d0} W and fuel load {d1} kg "
                   f"accelerates from {v0} m/s to {vf} m/s in {dt} s on a frictionless track. "
                   f"Find the net force. Which data are irrelevant?"),
            "zh": (f"一辆 {m} kg 的汽车（发动机功率 P = {d0} W，燃油载重 {d1} kg）"
                   f"在无摩擦轨道上从 {v0} m/s 加速到 {vf} m/s，历时 {dt} s。"
                   f"求合力。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A {m} kg space probe (thruster rated power P = {d0} W, "
                   f"propellant load {d1} kg) accelerates from {v0} m/s to {vf} m/s "
                   f"in {dt} s in frictionless deep space. "
                   f"Find the net force. Which data are irrelevant?"),
            "zh": (f"一个 {m} kg 的太空探测器（推进器额定功率 P = {d0} W，推进剂 {d1} kg）"
                   f"在无摩擦深空中从 {v0} m/s 加速到 {vf} m/s，历时 {dt} s。"
                   f"求合力。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D1F6", 3, "D1_linear_newton",
     "Kinematics → net force (two-step)", "运动学 → 合力（两步）",
     "a = Δv / Δt ;  F = m · a", None,
     _draw_D1F6, _compute_D1F6, _q_D1F6,
     distractor_pools=[_POWER_W, _FUEL_KG])


# ── D1F7  T3  Newton's 1st law — constant velocity ⇒ zero net force ─────────

def _draw_D1F7(rng):
    v = float(rng.choice([3, 4, 5, 6, 7, 8, 9, 10, 12]))
    m = float(rng.choice([2, 3, 4, 5, 6, 8]))
    return {"m_kg": m, "v_const_m_s": v}


def _compute_D1F7(p):
    m, v = p["m_kg"], p["v_const_m_s"]
    gt = [{"key": "F_net", "value": 0.0, "unit": "N", "tol_abs": 0.01,
           "fallacy_guard": "no force is needed to maintain constant velocity (Aristotelian fallacy)"}]
    gi = []
    cen = (f"Constant velocity ⇒ zero acceleration ⇒ F_net = m·0 = 0 N. "
           f"No force is needed to maintain constant velocity — this is Newton's 1st law.")
    czh = (f"匀速运动 ⇒ 加速度为零 ⇒ F合 = m×0 = 0 N。"
           f"维持匀速运动不需要力——这正是牛顿第一定律。")
    return gt, gi, cen, czh, None, [0.0]


def _q_D1F7(p, ds):
    m, v = nf(p["m_kg"]), nf(p["v_const_m_s"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"frontal cross-section A = {d0} cm²", f"wheel radius r = {d1} mm"]
    ivz = [f"迎风截面积 A = {d0} cm²", f"车轮半径 r = {d1} mm"]
    return {
        "standard": {
            "en": (f"A {m} kg book slides at a constant velocity of {v} m/s along a frictionless surface. "
                   f"What is the net force on the book? "
                   f"Does a forward force need to be applied to keep it moving at this speed?"),
            "zh": (f"一本 {m} kg 的书在无摩擦表面上以 {v} m/s 的速度匀速滑动。"
                   f"书受到的合力是多少？"
                   f"需要施加向前的力来维持这个速度吗？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A {m} kg navigation pod drifts at a constant velocity of {v} m/s "
                   f"through frictionless interstellar space. "
                   f"What is the net force on the pod? "
                   f"Must any thrust be applied to maintain this constant velocity?"),
            "zh": (f"一个 {m} kg 的导航舱在无摩擦星际空间中以 {v} m/s 的速度匀速漂移。"
                   f"导航舱受到的合力是多少？"
                   f"需要推力来维持这个速度吗？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A {m} kg car (frontal cross-section A = {d0} cm², wheel radius r = {d1} mm) "
                   f"moves at constant velocity {v} m/s on a frictionless surface. "
                   f"What is the net force? Do cross-section or wheel radius matter? "
                   f"Must a forward force be applied to keep it moving?"),
            "zh": (f"一辆 {m} kg 的汽车（迎风截面积 A = {d0} cm²，车轮半径 r = {d1} mm）"
                   f"以 {v} m/s 在无摩擦表面匀速行驶。"
                   f"合力是多少？截面积或车轮半径有关系吗？需要向前的力吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A {m} kg navigation pod (frontal cross-section A = {d0} cm², "
                   f"thruster nozzle radius r = {d1} mm) "
                   f"drifts at constant {v} m/s in frictionless space. "
                   f"What is the net force? Do cross-section or nozzle radius matter? "
                   f"Must thrust be applied to maintain this velocity?"),
            "zh": (f"一个 {m} kg 的导航舱（迎风截面积 A = {d0} cm²，推进器喷口半径 r = {d1} mm）"
                   f"以 {v} m/s 在无摩擦太空中匀速漂移。"
                   f"合力是多少？截面积或喷口半径有关系吗？需要推力来维持速度吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D1F7", 3, "D1_linear_newton",
     "Newton's 1st law: constant velocity ⇒ zero net force",
     "牛顿第一定律：匀速运动 ⇒ 合力为零",
     "constant v ⇒ a = 0 ⇒ F_net = 0", None,
     _draw_D1F7, _compute_D1F7, _q_D1F7,
     distractor_pools=[_XSEC_CM2, _DIAM_MM])


# ── D1F8  T4  Two-body system ─────────────────────────────────────────────────

def _draw_D1F8(rng):
    m1 = float(rng.choice([2, 3, 4, 5, 6]))
    m2 = float(rng.choice([2, 3, 4, 5, 6]))
    while m2 == m1:
        m2 = float(rng.choice([2, 3, 4, 5, 6]))
    a  = float(rng.choice([2, 3, 4, 5]))
    F  = (m1 + m2) * a
    return {"m1_kg": m1, "m2_kg": m2, "F_N": F}


def _compute_D1F8(p):
    m1, m2, F = p["m1_kg"], p["m2_kg"], p["F_N"]
    a = F / (m1 + m2)
    # Force is applied to Box 2 (rear), which pushes Box 1 (front) ahead of it
    # via compressive contact (a push-only contact requires the driven box to
    # trail the one it pushes). Box 1 therefore has no external force acting
    # on it directly, so isolating Box 1 gives the contact force in one step:
    # F_contact = m1 * a. (Previously coded as m2*a — backwards; found via a
    # human annotator independently deriving m1*a from the same "force on
    # rear" convention and disagreeing with the auto-scorer's gold key.)
    Fc = m1 * a
    gt = [
        {"key": "a",         "value": a,  "unit": "m/s^2", "tol_pct": 2},
        {"key": "F_contact", "value": Fc, "unit": "N",     "tol_pct": 2, "sign_insensitive": True},
    ]
    gi = []
    cen = (f"System acceleration: a = F/(m1+m2) = {nf(F)}/({nf(m1)}+{nf(m2)}) = {nf(a)} m/s². "
           f"Force is applied to Box 2 (rear), which pushes Box 1 (front) via contact; "
           f"Box 1 has no external force, so F_contact = m1·a = {nf(m1)}×{nf(a)} = {nf(Fc)} N.")
    czh = (f"系统加速度：a = F/(m1+m2) = {nf(F)}/({nf(m1)}+{nf(m2)}) = {nf(a)} m/s²。"
           f"力作用在箱子2（后）上，箱子2通过接触推动箱子1（前）；"
           f"箱子1不受外力，故 F接触 = m1·a = {nf(m1)}×{nf(a)} = {nf(Fc)} N。")
    return gt, gi, cen, czh, None, [a, Fc]


def _q_D1F8(p, ds):
    m1, m2, F = nf(p["m1_kg"]), nf(p["m2_kg"]), nf(p["F_N"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"surface spring constant k = {d0} N/m", f"kinetic friction coefficient μ_k = {d1}"]
    ivz = [f"表面弹簧系数 k = {d0} N/m", f"动摩擦系数 μ_k = {d1}"]
    return {
        "standard": {
            "en": (f"Two boxes on a frictionless floor are pushed together. "
                   f"A force of {F} N is applied to Box 2 (rear, {m2} kg) from behind, "
                   f"pushing it into Box 1 (front, {m1} kg), which is in contact with it. "
                   f"Find the acceleration of the system and the contact force between the boxes."),
            "zh": (f"两个箱子在无摩擦地面上被推着一起运动。"
                   f"{F} N 的力从后方作用在箱子 2（后，{m2} kg）上，"
                   f"推动它挤压与它接触的箱子 1（前，{m1} kg）。"
                   f"求系统加速度和两箱之间的接触力。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"Two spacecraft modules in frictionless space are pushed together. "
                   f"A thruster applies {F} N to Module 2 (rear, {m2} kg) from behind, "
                   f"pushing it into Module 1 (front, {m1} kg), which is docked with it. "
                   f"Find the system acceleration and the docking contact force."),
            "zh": (f"两个航天器模块在无摩擦太空中被推着一起运动。"
                   f"推进器从后方对模块 2（后，{m2} kg）施加 {F} N 的推力，"
                   f"推动它挤压与它对接的模块 1（前，{m1} kg）。"
                   f"求系统加速度和对接接触力。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Two boxes (contact spring constant k = {d0} N/m, "
                   f"surface kinetic friction coefficient μ_k = {d1}) "
                   f"are pushed together on a frictionless floor. "
                   f"A force of {F} N is applied to Box 2 (rear, {m2} kg) from behind, "
                   f"pushing it into Box 1 (front, {m1} kg), which is in contact with it. "
                   f"Find the system acceleration and contact force. Which data are irrelevant?"),
            "zh": (f"两个箱子（接触弹簧系数 k = {d0} N/m，表面动摩擦系数 μ_k = {d1}）"
                   f"在无摩擦地面上被推着一起运动。"
                   f"{F} N 的力从后方作用在箱子 2（后，{m2} kg）上，"
                   f"推动它挤压与它接触的箱子 1（前，{m1} kg）。"
                   f"求系统加速度和接触力。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Two spacecraft modules (docking spring constant k = {d0} N/m, "
                   f"coupling friction coefficient μ_k = {d1}) "
                   f"in frictionless space are pushed together. "
                   f"A thruster applies {F} N to Module 2 (rear, {m2} kg) from behind, "
                   f"pushing it into Module 1 (front, {m1} kg), which is docked with it. "
                   f"Find the system acceleration and docking force. Which data are irrelevant?"),
            "zh": (f"两个航天器模块（对接弹簧系数 k = {d0} N/m，耦合摩擦系数 μ_k = {d1}）"
                   f"在无摩擦太空中被推着一起运动。"
                   f"推进器从后方对模块 2（后，{m2} kg）施加 {F} N 的推力，"
                   f"推动它挤压与它对接的模块 1（前，{m1} kg）。"
                   f"求系统加速度和对接力。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D1F8", 4, "D1_linear_newton",
     "Two-body system: system acceleration + contact force",
     "两体系统：系统加速度 + 接触力",
     "a = F / (m1+m2) ;  F_contact = m1 · a", None,
     _draw_D1F8, _compute_D1F8, _q_D1F8,
     distractor_pools=[_SPRING_K, _MU_ROUGH])

# ── End of Phase 1 (D1 families).  D2, D3-RC, D3-RL families follow. ─────────
# PHASE_CHECKPOINT_1

# ══════════════════════════════════════════════════════════════════════════════
# ── D2: Rotational Dynamics (8 families, structural isomorphs of D1) ─────────
#    Mapping: F ↔ τ (torque)   m ↔ I (moment of inertia)   a ↔ α (ang. accel)
# ══════════════════════════════════════════════════════════════════════════════

# ── D2R1  T1  α = τ / I ──────────────────────────────────────────────────────

def _draw_D2R1(rng):
    I     = float(rng.choice([1, 2, 4, 5]))          # kg·m²
    alpha = float(rng.choice([2, 3, 4, 5, 8, 10]))   # rad/s²
    return {"I_kgm2": I, "tau_Nm": I * alpha}


def _compute_D2R1(p):
    I, tau = p["I_kgm2"], p["tau_Nm"]
    alpha = tau / I
    gt = [{"key": "alpha", "value": alpha, "unit": "rad/s^2", "tol_pct": 2,
           "direction": "in the direction of the applied torque"}]
    gi = []
    cen = (f"Net torque is the cause; angular acceleration is the effect. "
           f"α = τ/I = {nf(tau)}/{nf(I)} = {nf(alpha)} rad/s².")
    czh = (f"净转矩是原因，角加速度是结果。"
           f"α = τ/I = {nf(tau)}/{nf(I)} = {nf(alpha)} rad/s²。")
    return gt, gi, cen, czh, None, [alpha]


def _q_D2R1(p, ds):
    I, tau = nf(p["I_kgm2"]), nf(p["tau_Nm"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"disc age ({d1} years)"]
    ivz = [f"环境温度（{d0} ℃）", f"飞轮使用年限（{d1} 年）"]
    return {
        "standard": {
            "en": (f"A solid flywheel with moment of inertia {I} kg·m² is mounted on a frictionless axle. "
                   f"A net torque of {tau} N·m is applied to it. Find its angular acceleration."),
            "zh": (f"一个转动惯量为 {I} kg·m² 的实心飞轮安装在无摩擦轴上，"
                   f"受到 {tau} N·m 的净转矩。求它的角加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A cosmic disc with moment of inertia {I} kg·m² drifts freely "
                   f"in a frictionless orbital chamber. "
                   f"A tidal torque of {tau} N·m acts on it. Find its angular acceleration."),
            "zh": (f"一个转动惯量为 {I} kg·m² 的宇宙圆盘在无摩擦轨道舱中自由漂浮，"
                   f"受到 {tau} N·m 的潮汐转矩。求它的角加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A flywheel (moment of inertia {I} kg·m², ambient temperature {d0} °C, "
                   f"age {d1} years) on a frictionless axle receives a net torque of {tau} N·m. "
                   f"Find its angular acceleration. Which data are irrelevant?"),
            "zh": (f"一个飞轮（转动惯量 {I} kg·m²，环境温度 {d0} ℃，已使用 {d1} 年）"
                   f"安装在无摩擦轴上，受到 {tau} N·m 的净转矩。"
                   f"求角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A cosmic disc (moment of inertia {I} kg·m², ambient temperature {d0} °C, "
                   f"age {d1} years) in a frictionless orbital chamber receives a tidal torque of {tau} N·m. "
                   f"Find its angular acceleration. Which data are irrelevant?"),
            "zh": (f"一个宇宙圆盘（转动惯量 {I} kg·m²，环境温度 {d0} ℃，年龄 {d1} 年）"
                   f"在无摩擦轨道舱中受到 {tau} N·m 的潮汐转矩。"
                   f"求角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R1", 1, "D2_rotational",
     "Single net torque → angular acceleration", "单一净转矩 → 角加速度",
     "α = τ / I", "D1F1",
     _draw_D2R1, _compute_D2R1, _q_D2R1)


# ── D2R2  T2  τ_net = τ1 − τ2 ; α = τ_net / I ───────────────────────────────

def _draw_D2R2(rng):
    I     = float(rng.choice([2, 4, 5]))       # avoid I=1 so tau_net >= 4
    alpha = float(rng.choice([2, 3, 4, 5]))
    tau_net = I * alpha
    tau2    = float(rng.choice([v for v in [2, 3, 4, 6, 8] if v < tau_net]))
    return {"I_kgm2": I, "tau1_Nm": tau_net + tau2, "tau2_Nm": tau2}


def _compute_D2R2(p):
    I, tau1, tau2 = p["I_kgm2"], p["tau1_Nm"], p["tau2_Nm"]
    tau_net = tau1 - tau2
    alpha   = tau_net / I
    gt = [{"key": "alpha", "value": alpha, "unit": "rad/s^2", "tol_pct": 2,
           "direction": "toward the larger torque (CCW)"}]
    gi = [{"key": "tau_net", "value": tau_net, "unit": "N·m"}]
    cen = (f"Net torque: τ_net = {nf(tau1)} − {nf(tau2)} = {nf(tau_net)} N·m (CCW). "
           f"α = τ_net/I = {nf(tau_net)}/{nf(I)} = {nf(alpha)} rad/s².")
    czh = (f"净转矩：τ合 = {nf(tau1)} − {nf(tau2)} = {nf(tau_net)} N·m（逆时针）。"
           f"α = τ合/I = {nf(tau_net)}/{nf(I)} = {nf(alpha)} rad/s²。")
    return gt, gi, cen, czh, None, [alpha, tau_net]


def _q_D2R2(p, ds):
    I, t1, t2 = nf(p["I_kgm2"]), nf(p["tau1_Nm"]), nf(p["tau2_Nm"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"disc age ({d1} years)"]
    ivz = [f"环境温度（{d0} ℃）", f"圆盘使用年限（{d1} 年）"]
    return {
        "standard": {
            "en": (f"A turntable with moment of inertia {I} kg·m² on a frictionless axle "
                   f"has two torques acting on it: {t1} N·m counter-clockwise and {t2} N·m clockwise. "
                   f"Find the magnitude and direction of its angular acceleration."),
            "zh": (f"一个转动惯量为 {I} kg·m² 的转盘安装在无摩擦轴上，"
                   f"受到 {t1} N·m 逆时针和 {t2} N·m 顺时针两个转矩。"
                   f"求角加速度的大小和方向。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An alien gyroscope with moment of inertia {I} kg·m² floats in a frictionless chamber. "
                   f"Two opposing vortex forces apply {t1} N·m CCW and {t2} N·m CW. "
                   f"Find the angular acceleration's magnitude and direction."),
            "zh": (f"一个转动惯量为 {I} kg·m² 的外星陀螺在无摩擦舱中漂浮，"
                   f"两个涡旋力分别施加 {t1} N·m 逆时针和 {t2} N·m 顺时针转矩。"
                   f"求角加速度的大小和方向。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A turntable (I = {I} kg·m², temperature {d0} °C, age {d1} years) "
                   f"on a frictionless axle receives {t1} N·m CCW and {t2} N·m CW. "
                   f"Find angular acceleration. Which data are irrelevant?"),
            "zh": (f"一个转盘（I = {I} kg·m²，温度 {d0} ℃，已使用 {d1} 年）"
                   f"安装在无摩擦轴上，受到 {t1} N·m 逆时针和 {t2} N·m 顺时针转矩。"
                   f"求角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"An alien gyroscope (I = {I} kg·m², temperature {d0} °C, age {d1} years) "
                   f"in a frictionless chamber receives {t1} N·m CCW and {t2} N·m CW. "
                   f"Find angular acceleration. Which data are irrelevant?"),
            "zh": (f"一个外星陀螺（I = {I} kg·m²，温度 {d0} ℃，年龄 {d1} 年）"
                   f"在无摩擦舱中受到 {t1} N·m 逆时针和 {t2} N·m 顺时针转矩。"
                   f"求角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R2", 2, "D2_rotational",
     "Opposing torques → net torque → angular acceleration",
     "对向转矩合成 → 角加速度",
     "τ_net = τ1 − τ2 ;  α = τ_net / I", "D1F2",
     _draw_D2R2, _compute_D2R2, _q_D2R2)


# ── D2R3  T2  τ = I·α  (causal-direction guard) ──────────────────────────────

def _draw_D2R3(rng):
    I     = float(rng.choice([1, 2, 4, 5]))
    alpha = float(rng.choice([2, 3, 4, 5, 6]))
    return {"I_kgm2": I, "alpha_rad_s2": alpha}


def _compute_D2R3(p):
    I, alpha = p["I_kgm2"], p["alpha_rad_s2"]
    tau = I * alpha
    gt = [{"key": "tau", "value": tau, "unit": "N·m", "tol_pct": 2,
           "causal_requirement": "torque is the cause, angular acceleration the effect; causality NOT reversed"}]
    gi = []
    cen = (f"τ = I·α = {nf(I)}×{nf(alpha)} = {nf(tau)} N·m. "
           f"Torque remains the cause and angular acceleration the effect, "
           f"even though we solved for τ from α.")
    czh = (f"τ = I·α = {nf(I)}×{nf(alpha)} = {nf(tau)} N·m。"
           f"转矩是原因，角加速度是结果——即使从α反求τ，因果方向不变。")
    return gt, gi, cen, czh, None, [tau]


def _q_D2R3(p, ds):
    I, alpha = nf(p["I_kgm2"]), nf(p["alpha_rad_s2"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"surface colour (silver)", f"material density ({d1} kg/m³)"]
    ivz = [f"表面颜色（银色）", f"材料密度（{d1} kg/m³）"]
    return {
        "standard": {
            "en": (f"A disc with moment of inertia {I} kg·m² on a frictionless axle "
                   f"undergoes an angular acceleration of {alpha} rad/s². "
                   f"Find the net torque on it, and state which quantity is the cause "
                   f"and which is the effect."),
            "zh": (f"一个转动惯量为 {I} kg·m² 的圆盘安装在无摩擦轴上，"
                   f"产生了 {alpha} rad/s² 的角加速度。"
                   f"求作用在它上面的净转矩，并指出哪个量是原因、哪个量是结果。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An alien rotor with moment of inertia {I} kg·m² in a frictionless orbital station "
                   f"gains {alpha} rad/s of angular speed every second. "
                   f"Find the net torque on it, and explain which is the cause and which the effect."),
            "zh": (f"一个转动惯量为 {I} kg·m² 的外星转子在无摩擦轨道站中，"
                   f"每秒角速度增加 {alpha} rad/s。"
                   f"求作用在它上面的净转矩，并解释哪个量是原因、哪个量是结果。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A silver disc (I = {I} kg·m², material density {d1} kg/m³) "
                   f"accelerates at {alpha} rad/s² on a frictionless axle. "
                   f"Find the net torque. Does material density affect the result?"),
            "zh": (f"一个银色圆盘（I = {I} kg·m²，材料密度 {d1} kg/m³）"
                   f"在无摩擦轴上以 {alpha} rad/s² 角加速。"
                   f"求净转矩。材料密度有影响吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A silver alien rotor (I = {I} kg·m², material density {d1} kg/m³) "
                   f"gains {alpha} rad/s of angular speed per second in a frictionless orbital station. "
                   f"Find the net torque. Does material density affect the result?"),
            "zh": (f"一个银色外星转子（I = {I} kg·m²，材料密度 {d1} kg/m³）"
                   f"在无摩擦轨道站中每秒角速度增加 {alpha} rad/s。"
                   f"求净转矩。材料密度有影响吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R3", 2, "D2_rotational",
     "Inverse τ = I·α + causal-direction guard",
     "逆向 τ = I·α + 因果方向",
     "τ = I · α  (cause = torque, effect = angular acceleration)", "D1F3",
     _draw_D2R3, _compute_D2R3, _q_D2R3)


# ── D2R4  T3  τ_net = τ_app − τ_friction ; α ─────────────────────────────────

def _draw_D2R4(rng):
    I     = float(rng.choice([1, 2, 4, 5]))
    alpha = float(rng.choice([2, 3, 4, 5]))
    tau_net = I * alpha
    tau_f   = float(rng.choice([2, 3, 4, 6]))
    return {"I_kgm2": I, "tau_app_Nm": tau_net + tau_f, "tau_f_Nm": tau_f}


def _compute_D2R4(p):
    I, tau_app, tau_f = p["I_kgm2"], p["tau_app_Nm"], p["tau_f_Nm"]
    tau_net = tau_app - tau_f
    alpha   = tau_net / I
    gt = [{"key": "alpha", "value": alpha, "unit": "rad/s^2", "tol_pct": 2}]
    gi = [{"key": "tau_net", "value": tau_net, "unit": "N·m"}]
    cen = (f"τ_net = τ_app − τ_friction = {nf(tau_app)} − {nf(tau_f)} = {nf(tau_net)} N·m. "
           f"α = τ_net/I = {nf(tau_net)}/{nf(I)} = {nf(alpha)} rad/s².")
    czh = (f"τ合 = τ驱动 − τ摩擦 = {nf(tau_app)} − {nf(tau_f)} = {nf(tau_net)} N·m。"
           f"α = τ合/I = {nf(tau_net)}/{nf(I)} = {nf(alpha)} rad/s²。")
    return gt, gi, cen, czh, None, [alpha, tau_net]


def _q_D2R4(p, ds):
    I, ta, tf = nf(p["I_kgm2"]), nf(p["tau_app_Nm"]), nf(p["tau_f_Nm"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"bearing friction coefficient μ_b = {d0}", f"shaft diameter ({d1} mm)"]
    ivz = [f"轴承摩擦系数 μ_b = {d0}", f"轴径（{d1} mm）"]
    return {
        "standard": {
            "en": (f"A wheel (I = {I} kg·m²) is driven by a motor torque of {ta} N·m. "
                   f"Bearing friction opposes rotation with a torque of {tf} N·m. "
                   f"Find the wheel's angular acceleration."),
            "zh": (f"一个飞轮（I = {I} kg·m²）受到 {ta} N·m 的电机驱动转矩，"
                   f"同时轴承摩擦产生 {tf} N·m 的阻转矩。求飞轮的角加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An alien flywheel (I = {I} kg·m²) is spun by a field generator applying {ta} N·m. "
                   f"A drag torque of {tf} N·m opposes rotation. Find the angular acceleration."),
            "zh": (f"一个外星飞轮（I = {I} kg·m²）被场发生器施加 {ta} N·m 的转矩驱动，"
                   f"同时受到 {tf} N·m 的阻转矩。求角加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A wheel (I = {I} kg·m², bearing friction coefficient μ_b = {d0}, "
                   f"shaft diameter {d1} mm) driven by {ta} N·m with {tf} N·m friction torque. "
                   f"Find angular acceleration. Which data are irrelevant?"),
            "zh": (f"一个飞轮（I = {I} kg·m²，轴承摩擦系数 μ_b = {d0}，轴径 {d1} mm）"
                   f"受到 {ta} N·m 驱动转矩和 {tf} N·m 摩擦转矩。"
                   f"求角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"An alien flywheel (I = {I} kg·m², bearing friction coefficient μ_b = {d0}, "
                   f"axle diameter {d1} mm) receives {ta} N·m driving torque and {tf} N·m drag. "
                   f"Find angular acceleration. Which data are irrelevant?"),
            "zh": (f"一个外星飞轮（I = {I} kg·m²，轴承摩擦系数 μ_b = {d0}，轴径 {d1} mm）"
                   f"受到 {ta} N·m 驱动转矩和 {tf} N·m 阻转矩。"
                   f"求角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R4", 3, "D2_rotational",
     "Applied torque minus friction torque → net torque → α",
     "驱动转矩减摩擦转矩 → 净转矩 → α",
     "τ_net = τ_app − τ_f ;  α = τ_net / I", "D1F4",
     _draw_D2R4, _compute_D2R4, _q_D2R4,
     distractor_pools=[_MU_SMALL, _DIAM_MM])


# ── D2R5  T3  Rotational Newton's 3rd ────────────────────────────────────────

def _draw_D2R5(rng):
    IA    = float(rng.choice([2, 4, 5, 8, 10]))
    alphaA = float(rng.choice([2, 3, 4, 5, 6]))
    tau   = IA * alphaA
    divs  = [d for d in range(1, int(tau)+1)
             if tau % d == 0 and d != int(IA) and 1 <= d <= 20]
    IB    = float(rng.choice(divs) if divs else 2)
    return {"I_A_kgm2": IA, "I_B_kgm2": IB, "tau_action_Nm": tau}


def _compute_D2R5(p):
    IA, IB, tau = p["I_A_kgm2"], p["I_B_kgm2"], p["tau_action_Nm"]
    aA, aB = tau / IA, tau / IB
    gt = [
        {"key": "tau_reaction", "value": tau, "unit": "N·m",     "tol_pct": 2, "sign_insensitive": True},
        {"key": "alpha_A",      "value": aA,  "unit": "rad/s^2", "tol_pct": 2, "sign_insensitive": True},
        {"key": "alpha_B",      "value": aB,  "unit": "rad/s^2", "tol_pct": 2},
    ]
    gi = []
    cen = (f"Rotational 3rd law: reaction torque = action torque = {nf(tau)} N·m. "
           f"α_A = {nf(tau)}/{nf(IA)} = {nf(aA)} rad/s²; "
           f"α_B = {nf(tau)}/{nf(IB)} = {nf(aB)} rad/s².")
    czh = (f"转动牛顿第三定律：反转矩 = 作用转矩 = {nf(tau)} N·m。"
           f"α_A = {nf(tau)}/{nf(IA)} = {nf(aA)} rad/s²；"
           f"α_B = {nf(tau)}/{nf(IB)} = {nf(aB)} rad/s²。")
    return gt, gi, cen, czh, None, [tau, aA, aB]


def _q_D2R5(p, ds):
    IA, IB, tau = nf(p["I_A_kgm2"]), nf(p["I_B_kgm2"]), nf(p["tau_action_Nm"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"gear mesh friction coefficient μ_g = {d0}", f"pitch circle diameter ({d1} mm)"]
    ivz = [f"轮齿啮合摩擦系数 μ_g = {d0}", f"节圆直径（{d1} mm）"]
    return {
        "standard": {
            "en": (f"Gear A (I = {IA} kg·m²) meshes with gear B (I = {IB} kg·m²) on frictionless axles. "
                   f"Gear A applies a torque of {tau} N·m to gear B. "
                   f"Find the reaction torque on A and the angular acceleration of each gear."),
            "zh": (f"齿轮 A（I = {IA} kg·m²）与齿轮 B（I = {IB} kg·m²）在无摩擦轴上啮合。"
                   f"齿轮 A 对齿轮 B 施加 {tau} N·m 的转矩。"
                   f"求 A 受到的反转矩，以及每个齿轮的角加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"Orbital ring A (I = {IA} kg·m²) couples with ring B (I = {IB} kg·m²) "
                   f"in a frictionless zero-gravity station. "
                   f"Ring A exerts a coupling torque of {tau} N·m on ring B. "
                   f"Find the reaction torque on A and each ring's angular acceleration."),
            "zh": (f"轨道环 A（I = {IA} kg·m²）与轨道环 B（I = {IB} kg·m²）"
                   f"在无摩擦失重站中耦合。"
                   f"环 A 对环 B 施加 {tau} N·m 的耦合转矩。"
                   f"求 A 受到的反转矩及各环的角加速度。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Gear A (I = {IA} kg·m², mesh friction coefficient μ_g = {d0}, "
                   f"pitch circle diameter {d1} mm) applies {tau} N·m to gear B (I = {IB} kg·m²) "
                   f"on frictionless axles. "
                   f"Find reaction torque on A and each gear's angular acceleration. "
                   f"Which data are irrelevant?"),
            "zh": (f"齿轮 A（I = {IA} kg·m²，啮合摩擦系数 μ_g = {d0}，节圆直径 {d1} mm）"
                   f"对齿轮 B（I = {IB} kg·m²）施加 {tau} N·m 的转矩，两齿轮都安装在无摩擦轴上。"
                   f"求 A 受到的反转矩及各齿轮的角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Orbital ring A (I = {IA} kg·m², coupling friction coefficient μ_g = {d0}, "
                   f"coupling diameter {d1} mm) exerts {tau} N·m on ring B (I = {IB} kg·m²) "
                   f"in a frictionless zero-gravity station. "
                   f"Find reaction torque on A and each ring's angular acceleration. "
                   f"Which data are irrelevant?"),
            "zh": (f"轨道环 A（I = {IA} kg·m²，耦合摩擦系数 μ_g = {d0}，耦合直径 {d1} mm）"
                   f"对轨道环 B（I = {IB} kg·m²）施加 {tau} N·m 的耦合转矩，两环都在无摩擦失重站中。"
                   f"求 A 受到的反转矩及各环的角加速度。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R5", 3, "D2_rotational",
     "Rotational Newton's 3rd: action–reaction torques + per-body α",
     "转动牛顿第三定律：作用–反作用转矩对 + 各体角加速度",
     "τ_reaction = τ_action ;  α_each = τ / I_each", "D1F5",
     _draw_D2R5, _compute_D2R5, _q_D2R5,
     distractor_pools=[_MU_SMALL, _PITCH_MM])


# ── D2R6  T3  Angular kinematics → τ = I·α ───────────────────────────────────

def _draw_D2R6(rng):
    I     = float(rng.choice([1, 2, 4, 5]))
    alpha = float(rng.choice([2, 3, 4, 5]))
    dt    = float(rng.choice([2, 3, 4, 5]))
    w0    = float(rng.choice([0, 2, 4, 5, 6]))
    return {"I_kgm2": I, "omega0_rad_s": w0,
            "omegaf_rad_s": w0 + alpha * dt, "dt_s": dt, "_alpha_gold": alpha}


def _compute_D2R6(p):
    I, w0, wf, dt = p["I_kgm2"], p["omega0_rad_s"], p["omegaf_rad_s"], p["dt_s"]
    alpha = (wf - w0) / dt
    tau   = I * alpha
    gt = [{"key": "tau", "value": tau, "unit": "N·m", "tol_pct": 2}]
    gi = [{"key": "alpha", "value": alpha, "unit": "rad/s^2"}]
    cen = (f"α = Δω/Δt = ({nf(wf)}−{nf(w0)})/{nf(dt)} = {nf(alpha)} rad/s². "
           f"τ = I·α = {nf(I)}×{nf(alpha)} = {nf(tau)} N·m.")
    czh = (f"α = Δω/Δt = ({nf(wf)}−{nf(w0)})/{nf(dt)} = {nf(alpha)} rad/s²。"
           f"τ = I·α = {nf(I)}×{nf(alpha)} = {nf(tau)} N·m。")
    return gt, gi, cen, czh, None, [tau, alpha]


def _q_D2R6(p, ds):
    I, w0, wf, dt = nf(p["I_kgm2"]), nf(p["omega0_rad_s"]), nf(p["omegaf_rad_s"]), nf(p["dt_s"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"rated motor power P = {d0} W", f"rotor material density ρ = {d1} kg/m³"]
    ivz = [f"电机额定功率 P = {d0} W", f"转子材料密度 ρ = {d1} kg/m³"]
    return {
        "standard": {
            "en": (f"A flywheel (I = {I} kg·m²) on a frictionless axle spins up "
                   f"from {w0} rad/s to {wf} rad/s in {dt} s. "
                   f"Find the net torque acting on it."),
            "zh": (f"一个飞轮（I = {I} kg·m²）安装在无摩擦轴上，"
                   f"从 {w0} rad/s 加速到 {wf} rad/s，历时 {dt} s。"
                   f"求作用在它上面的净转矩。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An orbital ring (I = {I} kg·m²) in frictionless space spins up "
                   f"from {w0} rad/s to {wf} rad/s in {dt} s. "
                   f"Find the net torque applied to it."),
            "zh": (f"一个轨道环（I = {I} kg·m²）在无摩擦太空中"
                   f"从 {w0} rad/s 加速到 {wf} rad/s，历时 {dt} s。"
                   f"求施加在它上面的净转矩。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A flywheel (I = {I} kg·m², rated motor power P = {d0} W, "
                   f"rotor density ρ = {d1} kg/m³) on a frictionless axle "
                   f"spins from {w0} rad/s to {wf} rad/s in {dt} s. "
                   f"Find the net torque. Which data are irrelevant?"),
            "zh": (f"一个飞轮（I = {I} kg·m²，电机额定功率 P = {d0} W，转子密度 ρ = {d1} kg/m³）"
                   f"安装在无摩擦轴上，从 {w0} rad/s 加速到 {wf} rad/s，历时 {dt} s。"
                   f"求净转矩。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"An orbital ring (I = {I} kg·m², field generator power P = {d0} W, "
                   f"ring material density ρ = {d1} kg/m³) "
                   f"in frictionless space spins from {w0} rad/s to {wf} rad/s in {dt} s. "
                   f"Find the net torque. Which data are irrelevant?"),
            "zh": (f"一个轨道环（I = {I} kg·m²，场发生器功率 P = {d0} W，环材料密度 ρ = {d1} kg/m³）"
                   f"在无摩擦太空中从 {w0} rad/s 加速到 {wf} rad/s，历时 {dt} s。"
                   f"求净转矩。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R6", 3, "D2_rotational",
     "Angular kinematics → net torque (two-step)",
     "角运动学 → 净转矩（两步）",
     "α = Δω / Δt ;  τ = I · α", "D1F6",
     _draw_D2R6, _compute_D2R6, _q_D2R6,
     distractor_pools=[_POWER_W, _DENSITY])


# ── D2R7  T3  Rotational 1st law: constant ω ⇒ τ_net = 0 ────────────────────

def _draw_D2R7(rng):
    omega = float(rng.choice([3, 4, 5, 6, 7, 8, 9, 10, 12]))
    I     = float(rng.choice([1, 2, 4, 5]))
    return {"I_kgm2": I, "omega_const_rad_s": omega}


def _compute_D2R7(p):
    I, omega = p["I_kgm2"], p["omega_const_rad_s"]
    gt = [{"key": "tau_net", "value": 0.0, "unit": "N·m", "tol_abs": 0.01,
           "fallacy_guard": "no torque is needed to maintain constant angular velocity"}]
    gi = []
    cen = (f"Constant ω ⇒ zero angular acceleration ⇒ τ_net = I·0 = 0 N·m. "
           f"No torque is needed to maintain constant angular velocity — rotational 1st law.")
    czh = (f"匀角速度 ⇒ 角加速度为零 ⇒ τ合 = I×0 = 0 N·m。"
           f"维持匀角速度不需要转矩——这是转动第一定律。")
    return gt, gi, cen, czh, None, [0.0]


def _q_D2R7(p, ds):
    I, omega = nf(p["I_kgm2"]), nf(p["omega_const_rad_s"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"disc frontal cross-section A = {d0} cm²", f"disc outer diameter d = {d1} mm"]
    ivz = [f"圆盘迎风截面积 A = {d0} cm²", f"圆盘外径 d = {d1} mm"]
    return {
        "standard": {
            "en": (f"A disc (I = {I} kg·m²) rotates at a constant angular velocity of {omega} rad/s "
                   f"on a frictionless axle. "
                   f"What is the net torque on it? "
                   f"Must a torque be applied to maintain this constant angular velocity?"),
            "zh": (f"一个圆盘（I = {I} kg·m²）在无摩擦轴上以 {omega} rad/s 的恒定角速度转动。"
                   f"它受到的净转矩是多少？"
                   f"需要施加转矩来维持这个角速度吗？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An alien rotor (I = {I} kg·m²) spins at constant {omega} rad/s "
                   f"in a frictionless orbital station. "
                   f"What is the net torque? Must any torque be applied to keep it spinning at this rate?"),
            "zh": (f"一个外星转子（I = {I} kg·m²）在无摩擦轨道站中以 {omega} rad/s 恒定旋转。"
                   f"净转矩是多少？需要施加转矩来维持这个转速吗？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A disc (I = {I} kg·m², frontal cross-section A = {d0} cm², "
                   f"outer diameter d = {d1} mm) rotates at constant {omega} rad/s on a frictionless axle. "
                   f"What is the net torque? Do cross-section or diameter matter? "
                   f"Must a torque be applied to maintain this speed?"),
            "zh": (f"一个圆盘（I = {I} kg·m²，迎风截面积 A = {d0} cm²，外径 d = {d1} mm）"
                   f"在无摩擦轴上以 {omega} rad/s 匀速转动。"
                   f"净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"An alien rotor (I = {I} kg·m², frontal cross-section A = {d0} cm², "
                   f"outer diameter d = {d1} mm) spins at constant {omega} rad/s "
                   f"in a frictionless orbital station. "
                   f"What is the net torque? Do cross-section or diameter matter? "
                   f"Must torque be applied to maintain this angular velocity?"),
            "zh": (f"一个外星转子（I = {I} kg·m²，迎风截面积 A = {d0} cm²，外径 d = {d1} mm）"
                   f"在无摩擦轨道站中以 {omega} rad/s 匀速旋转。"
                   f"净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R7", 3, "D2_rotational",
     "Rotational 1st law: constant ω ⇒ zero net torque",
     "转动第一定律：匀角速度 ⇒ 净转矩为零",
     "constant ω ⇒ α = 0 ⇒ τ_net = 0", "D1F7",
     _draw_D2R7, _compute_D2R7, _q_D2R7,
     distractor_pools=[_XSEC_CM2, _DIAM_MM])


# ── D2R8  T4  Two-disc system ─────────────────────────────────────────────────

def _draw_D2R8(rng):
    I1    = float(rng.choice([1, 2, 3, 4]))
    I2    = float(rng.choice([1, 2, 3, 4]))
    while I2 == I1:
        I2 = float(rng.choice([1, 2, 3, 4]))
    alpha = float(rng.choice([2, 3, 4, 5]))
    tau   = (I1 + I2) * alpha
    return {"I1_kgm2": I1, "I2_kgm2": I2, "tau_N": tau}


def _compute_D2R8(p):
    I1, I2, tau = p["I1_kgm2"], p["I2_kgm2"], p["tau_N"]
    alpha   = tau / (I1 + I2)
    # Torque is applied to Disc 2 (rear), transmitted through the coupling to
    # Disc 1 (front). Disc 1 has no external torque acting on it directly, so
    # isolating Disc 1 gives the coupling torque in one step: τ_c = I1·α.
    # (Previously coded as I2*alpha — backwards; see D1F8's compute function
    # for the identical reasoning and how this was found.)
    tau_c   = I1 * alpha
    gt = [
        {"key": "alpha",     "value": alpha, "unit": "rad/s^2", "tol_pct": 2},
        {"key": "tau_coupling", "value": tau_c, "unit": "N·m",  "tol_pct": 2, "sign_insensitive": True},
    ]
    gi = []
    cen = (f"System α = τ/(I1+I2) = {nf(tau)}/({nf(I1)}+{nf(I2)}) = {nf(alpha)} rad/s². "
           f"Torque is applied to Disc 2 (rear), which drives Disc 1 (front) through the coupling; "
           f"Disc 1 has no external torque, so τ_c = I1·α = {nf(I1)}×{nf(alpha)} = {nf(tau_c)} N·m.")
    czh = (f"系统角加速度：α = τ/(I1+I2) = {nf(tau)}/({nf(I1)}+{nf(I2)}) = {nf(alpha)} rad/s²。"
           f"驱动转矩作用在圆盘2（后）上，通过耦合带动圆盘1（前）；"
           f"圆盘1不受外部转矩，故 τ耦合 = I1·α = {nf(I1)}×{nf(alpha)} = {nf(tau_c)} N·m。")
    return gt, gi, cen, czh, None, [alpha, tau_c]


def _q_D2R8(p, ds):
    I1, I2, tau = nf(p["I1_kgm2"]), nf(p["I2_kgm2"]), nf(p["tau_N"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"shaft torsional spring constant k_t = {d0} N·m/rad", f"coupling surface μ_k = {d1}"]
    ivz = [f"轴扭转弹簧系数 k_t = {d0} N·m/rad", f"耦合面摩擦系数 μ_k = {d1}"]
    return {
        "standard": {
            "en": (f"Two discs are coupled on a common frictionless shaft. "
                   f"A driving torque of {tau} N·m is applied to Disc 2 (rear, I = {I2} kg·m²), "
                   f"which drives Disc 1 (front, I = {I1} kg·m²) through the coupling. "
                   f"Find the system angular acceleration and the coupling torque between the discs."),
            "zh": (f"两个圆盘通过无摩擦轴耦合在一起。"
                   f"{tau} N·m 的驱动转矩作用在圆盘 2（后，I = {I2} kg·m²）上，"
                   f"圆盘2通过耦合带动圆盘 1（前，I = {I1} kg·m²）。"
                   f"求系统角加速度和两盘之间的耦合转矩。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"Two orbital rings are coupled by a frictionless conduit. "
                   f"A driving torque of {tau} N·m is applied to Ring 2 (rear, I = {I2} kg·m²), "
                   f"which drives Ring 1 (front, I = {I1} kg·m²) through the coupling. "
                   f"Find the system angular acceleration and coupling torque."),
            "zh": (f"两个轨道环通过无摩擦导管耦合。"
                   f"{tau} N·m 的驱动转矩作用在轨道环 2（后，I = {I2} kg·m²）上，"
                   f"环2通过耦合带动轨道环 1（前，I = {I1} kg·m²）。"
                   f"求系统角加速度和耦合转矩。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Two discs (shaft torsional spring constant k_t = {d0} N·m/rad, "
                   f"coupling surface friction coefficient μ_k = {d1}) are coupled on a common "
                   f"frictionless shaft. "
                   f"A driving torque of {tau} N·m is applied to Disc 2 (rear, I = {I2} kg·m²), "
                   f"which drives Disc 1 (front, I = {I1} kg·m²) through the coupling. "
                   f"Find system α and coupling torque. Which data are irrelevant?"),
            "zh": (f"两个圆盘（轴扭转弹簧系数 k_t = {d0} N·m/rad，耦合面摩擦系数 μ_k = {d1}）"
                   f"通过无摩擦共轴耦合在一起。"
                   f"{tau} N·m 的驱动转矩作用在圆盘 2（后，I = {I2} kg·m²）上，"
                   f"圆盘2通过耦合带动圆盘 1（前，I = {I1} kg·m²）。"
                   f"求系统角加速度和耦合转矩。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Two orbital rings (conduit torsional stiffness k_t = {d0} N·m/rad, "
                   f"coupling friction coefficient μ_k = {d1}) are coupled by a shared "
                   f"frictionless conduit. "
                   f"A driving torque of {tau} N·m is applied to Ring 2 (rear, I = {I2} kg·m²), "
                   f"which drives Ring 1 (front, I = {I1} kg·m²) through the coupling. "
                   f"Find system α and coupling torque. Which data are irrelevant?"),
            "zh": (f"两个轨道环（导管扭转刚度 k_t = {d0} N·m/rad，耦合摩擦系数 μ_k = {d1}）"
                   f"通过共用无摩擦导管耦合。"
                   f"{tau} N·m 的驱动转矩作用在轨道环 2（后，I = {I2} kg·m²）上，"
                   f"环2通过耦合带动轨道环 1（前，I = {I1} kg·m²）。"
                   f"求系统角加速度和耦合转矩。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D2R8", 4, "D2_rotational",
     "Two-disc system: system α + coupling torque",
     "两盘系统：系统角加速度 + 耦合转矩",
     "α = τ / (I1+I2) ;  τ_coupling = I1 · α", "D1F8",
     _draw_D2R8, _compute_D2R8, _q_D2R8,
     distractor_pools=[_SPRING_K, _MU_ROUGH])

# ── End of Phase 2 (D2 families). D3-RC families follow. ─────────────────────
# PHASE_CHECKPOINT_2

# ══════════════════════════════════════════════════════════════════════════════
# ── D3-RC: RC Circuit First-Order Dynamics (8 families) ──────────────────────
#  Familiar cover : resistor R (Ω) + capacitor C (μF) + battery V₀ (V)
#  Alien cover    : bioresistance conduit + biopulse storage cell + energy core
#  Structural iso : D3_RL (via R↔R, C↔L, Q↔Φ, τ_RC=RC ↔ τ_RL=L/R)
# ══════════════════════════════════════════════════════════════════════════════

def _draw_RC_base(rng):
    """Shared draw for RC families.  Returns (R_ohm, C_uF, V0_V, tau_s, tau_ms)."""
    R    = rng.choice([100, 200, 500, 1000, 2000])   # Ω
    C_uF = rng.choice([5, 10, 20, 50, 100])           # μF
    V0   = rng.choice([6, 9, 10, 12, 15, 20])         # V
    tau  = R * C_uF * 1e-6                             # seconds
    return float(R), float(C_uF), float(V0), tau, tau * 1000.0


# ── D3RC1  T1  Initial charging current: I(0⁺) = V₀ / R ─────────────────────

def _draw_D3RC1(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC1(p):
    R, V0 = p["R_ohm"], p["V0_V"]
    I0_mA = V0 / R * 1000.0          # initial current in mA
    gt = [{"key": "I_0", "value": I0_mA, "unit": "mA", "tol_pct": 2}]
    gi = []
    cen = (f"At t = 0⁺ the capacitor is uncharged (V_C = 0), so all voltage drops across R. "
           f"I(0⁺) = V₀/R = {nf(V0)}/{nf(R)} = {nf(I0_mA, 3)} mA.")
    czh = (f"t = 0⁺ 时电容未充电（V_C = 0），全部电压降在 R 上。"
           f"I(0⁺) = V₀/R = {nf(V0)}/{nf(R)} = {nf(I0_mA, 3)} mA。")
    return gt, gi, cen, czh, None, [I0_mA]


def _q_D3RC1(p, ds):
    R, C, V0 = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An uncharged capacitor C = {C} μF is connected in series with "
                   f"resistor R = {R} Ω and battery V₀ = {V0} V. "
                   f"Find the current flowing through the circuit the instant the switch is closed (t = 0⁺)."),
            "zh": (f"一个未充电的电容 C = {C} μF 与电阻 R = {R} Ω 和电源 V₀ = {V0} V 串联。"
                   f"求电路刚接通瞬间（t = 0⁺）流过电路的电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An inert biopulse storage cell (capacitance {C} μF) is connected through "
                   f"a bioresistance conduit ({R} Ω) to an energy core ({V0} V). "
                   f"Find the current the instant the system activates."),
            "zh": (f"一个惰性生物脉冲储能单元（电容 {C} μF）通过"
                   f"生物阻抗导管（{R} Ω）连接到能量核心（{V0} V）。"
                   f"求系统激活瞬间的电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"An uncharged capacitor (C = {C} μF, mass {d1} g) in series with "
                   f"R = {R} Ω and V₀ = {V0} V at ambient temperature {d0} °C. "
                   f"Find the initial current. Which data are irrelevant?"),
            "zh": (f"一个未充电的电容（C = {C} μF，质量 {d1} g）与"
                   f"R = {R} Ω 和 V₀ = {V0} V 串联，环境温度 {d0} ℃。"
                   f"求初始电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A biopulse cell ({C} μF, casing mass {d1} g) connected through "
                   f"a conduit ({R} Ω) to energy core ({V0} V) at {d0} °C. "
                   f"Find the initial current. Which data are irrelevant?"),
            "zh": (f"一个生物脉冲储能单元（{C} μF，外壳质量 {d1} g）通过"
                   f"导管（{R} Ω）连接到能量核心（{V0} V），环境温度 {d0} ℃。"
                   f"求初始电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC1", 1, "D3_RC",
     "RC circuit: initial charging current I(0⁺) = V₀/R",
     "RC电路：初始充电电流 I(0⁺) = V₀/R",
     "I(0⁺) = V₀ / R", None,
     _draw_D3RC1, _compute_D3RC1, _q_D3RC1)


# ── D3RC2  T1  Charge stored at full charge: Q = C·V₀ ───────────────────────

def _draw_D3RC2(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC2(p):
    C_uF, V0 = p["C_uF"], p["V0_V"]
    Q_uC = C_uF * V0                  # μC
    gt = [{"key": "Q", "value": Q_uC, "unit": "μC", "tol_pct": 2}]
    gi = []
    cen = (f"At full charge V_C = V₀, so Q = C·V₀ = {nf(C_uF)} μF × {nf(V0)} V = {nf(Q_uC)} μC.")
    czh = (f"充电完毕时 V_C = V₀，故 Q = C·V₀ = {nf(C_uF)} μF × {nf(V0)} V = {nf(Q_uC)} μC。")
    return gt, gi, cen, czh, None, [Q_uC]


def _q_D3RC2(p, ds):
    R, C, V0 = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"A capacitor C = {C} μF is fully charged by a battery V₀ = {V0} V "
                   f"through resistor R = {R} Ω. "
                   f"Find the total charge stored on the capacitor at full charge."),
            "zh": (f"一个电容 C = {C} μF 通过电阻 R = {R} Ω 被电源 V₀ = {V0} V 充满电。"
                   f"求电容在充满电时储存的总电荷量。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A biopulse storage cell (capacitance {C} μF) is fully charged by an energy core ({V0} V) "
                   f"through a bioresistance conduit ({R} Ω). "
                   f"Find the total charge stored when fully activated."),
            "zh": (f"一个生物脉冲储能单元（电容 {C} μF）通过生物阻抗导管（{R} Ω）"
                   f"被能量核心（{V0} V）充满电。求完全激活时储存的总电荷量。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A capacitor (C = {C} μF, mass {d1} g) fully charged by V₀ = {V0} V "
                   f"through R = {R} Ω at ambient {d0} °C. "
                   f"Find total charge stored. Which data are irrelevant?"),
            "zh": (f"一个电容（C = {C} μF，质量 {d1} g）通过 R = {R} Ω 被 V₀ = {V0} V 充满，"
                   f"环境温度 {d0} ℃。求储存的总电荷量。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A biopulse cell ({C} μF, casing mass {d1} g) fully charged by {V0} V "
                   f"through {R} Ω conduit at {d0} °C. "
                   f"Find total charge stored. Which data are irrelevant?"),
            "zh": (f"一个生物脉冲储能单元（{C} μF，外壳质量 {d1} g）通过 {R} Ω 导管"
                   f"被 {V0} V 充满，环境温度 {d0} ℃。求储存的总电荷量。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC2", 1, "D3_RC",
     "RC circuit: full-charge stored charge Q = C·V₀",
     "RC电路：充满电荷量 Q = C·V₀",
     "Q = C · V₀", None,
     _draw_D3RC2, _compute_D3RC2, _q_D3RC2)


# ── D3RC3  T2  Time constant: τ = R·C ────────────────────────────────────────

def _draw_D3RC3(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC3(p):
    R, C_uF, tau_ms = p["R_ohm"], p["C_uF"], p["tau_ms"]
    gt = [{"key": "tau", "value": tau_ms, "unit": "ms", "tol_pct": 2}]
    gi = []
    cen = (f"τ = R·C = {nf(R)} Ω × {nf(C_uF)} μF = {nf(R)} × {nf(C_uF)}×10⁻⁶ s = {nf(tau_ms)} ms. "
           f"τ governs how quickly V_C approaches V₀: larger τ → slower charging.")
    czh = (f"τ = R·C = {nf(R)} Ω × {nf(C_uF)} μF = {nf(R)} × {nf(C_uF)}×10⁻⁶ s = {nf(tau_ms)} ms。"
           f"τ 决定 V_C 趋近 V₀ 的速度：τ 越大充电越慢。")
    return gt, gi, cen, czh, None, [tau_ms]


def _q_D3RC3(p, ds):
    R, C, tm = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["tau_ms"])
    V0 = nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"A series RC circuit has R = {R} Ω and C = {C} μF connected to a battery V₀ = {V0} V. "
                   f"Find the time constant τ of this circuit (in ms)."),
            "zh": (f"一个串联 RC 电路，R = {R} Ω，C = {C} μF，连接到电源 V₀ = {V0} V。"
                   f"求该电路的时间常数 τ（单位 ms）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A bioresistance conduit ({R} Ω) is connected in series with "
                   f"a biopulse storage cell ({C} μF) and an energy core ({V0} V). "
                   f"Find the system's time constant (in ms)."),
            "zh": (f"一条生物阻抗导管（{R} Ω）与生物脉冲储能单元（{C} μF）"
                   f"和能量核心（{V0} V）串联。求系统的时间常数（单位 ms）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"An RC circuit (R = {R} Ω, C = {C} μF, V₀ = {V0} V, "
                   f"ambient temperature {d0} °C, capacitor mass {d1} g). "
                   f"Find the time constant τ in ms. Which data are irrelevant?"),
            "zh": (f"一个 RC 电路（R = {R} Ω，C = {C} μF，V₀ = {V0} V，"
                   f"环境温度 {d0} ℃，电容质量 {d1} g）。"
                   f"求时间常数 τ（ms）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A biopulse system ({R} Ω conduit, {C} μF cell, {V0} V core, "
                   f"ambient {d0} °C, cell mass {d1} g). "
                   f"Find the time constant in ms. Which data are irrelevant?"),
            "zh": (f"一个生物脉冲系统（{R} Ω 导管，{C} μF 储能单元，{V0} V 能量核心，"
                   f"环境 {d0} ℃，单元质量 {d1} g）。"
                   f"求时间常数（ms）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC3", 2, "D3_RC",
     "RC circuit: time constant τ = R·C",
     "RC电路：时间常数 τ = R·C",
     "τ = R · C", None,
     _draw_D3RC3, _compute_D3RC3, _q_D3RC3)


# ── D3RC4  T2  Capacitor voltage at t = τ (charging): V_C(τ) = V₀(1−1/e) ────

def _draw_D3RC4(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC4(p):
    V0, tau_ms = p["V0_V"], p["tau_ms"]
    Vc = round(V0 * INV_E1, 3)
    gt = [{"key": "V_C_at_tau", "value": Vc, "unit": "V", "tol_pct": 3}]
    gi = []
    cen = (f"V_C(τ) = V₀(1 − e⁻¹) = {nf(V0)} × {nf3(INV_E1)} ≈ {nf3(Vc)} V. "
           f"At t = τ the capacitor has charged to about 63.2 % of V₀.")
    czh = (f"V_C(τ) = V₀(1 − e⁻¹) = {nf(V0)} × {nf3(INV_E1)} ≈ {nf3(Vc)} V。"
           f"t = τ 时电容充电至 V₀ 的约 63.2%。")
    return gt, gi, cen, czh, None, [Vc]


def _q_D3RC4(p, ds):
    R, C, V0, tm = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["V0_V"]), nf(p["tau_ms"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An uncharged capacitor (C = {C} μF) is connected in series with "
                   f"R = {R} Ω and battery V₀ = {V0} V at t = 0. "
                   f"One time constant later (t = τ = {tm} ms), find the voltage across the capacitor."),
            "zh": (f"一个未充电的电容（C = {C} μF）与 R = {R} Ω 和电源 V₀ = {V0} V 在 t = 0 串联接通。"
                   f"经过一个时间常数（t = τ = {tm} ms）后，求电容两端的电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An uncharged biopulse cell ({C} μF) is connected through conduit ({R} Ω) "
                   f"to energy core ({V0} V) at t = 0. "
                   f"After one time constant (t = τ = {tm} ms), find the stored voltage."),
            "zh": (f"一个未充电的生物脉冲储能单元（{C} μF）通过导管（{R} Ω）"
                   f"在 t = 0 连接到能量核心（{V0} V）。"
                   f"经过一个时间常数（t = τ = {tm} ms）后，求储存的电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Capacitor C = {C} μF, initially uncharged, connected to V₀ = {V0} V "
                   f"through R = {R} Ω at t = 0; "
                   f"ambient {d0} °C, capacitor mass {d1} g. "
                   f"Find V_C at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"电容 C = {C} μF，初始未充电，在 t = 0 时通过 R = {R} Ω 接通 V₀ = {V0} V；"
                   f"环境温度 {d0} ℃，电容质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的 V_C。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Biopulse cell {C} μF, initially uncharged, connected to core {V0} V "
                   f"through conduit {R} Ω at t = 0; "
                   f"ambient {d0} °C, cell mass {d1} g. "
                   f"Find stored voltage at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"生物脉冲单元 {C} μF，初始未充电，在 t = 0 时通过导管 {R} Ω 接通能量核心 {V0} V；"
                   f"环境 {d0} ℃，单元质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的储存电压。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC4", 2, "D3_RC",
     "RC charging: V_C at t = τ",
     "RC充电：t = τ 时的电容电压",
     "V_C(τ) = V₀ · (1 − e⁻¹)  ≈  0.632 · V₀", None,
     _draw_D3RC4, _compute_D3RC4, _q_D3RC4)


# ── D3RC5  T2  Capacitor voltage at t = τ (discharging) ─────────────────────

def _draw_D3RC5(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC5(p):
    V0, tau_ms = p["V0_V"], p["tau_ms"]
    Vc = round(V0 * _E1, 3)
    gt = [{"key": "V_C_at_tau", "value": Vc, "unit": "V", "tol_pct": 3}]
    gi = []
    cen = (f"V_C(τ) = V₀ · e⁻¹ = {nf(V0)} × {nf3(_E1)} ≈ {nf3(Vc)} V. "
           f"At t = τ the capacitor has discharged to about 36.8 % of its initial voltage.")
    czh = (f"V_C(τ) = V₀ · e⁻¹ = {nf(V0)} × {nf3(_E1)} ≈ {nf3(Vc)} V。"
           f"t = τ 时电容已放电至初始电压的约 36.8%。")
    return gt, gi, cen, czh, None, [Vc]


def _q_D3RC5(p, ds):
    R, C, V0, tm = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["V0_V"]), nf(p["tau_ms"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"A capacitor (C = {C} μF) is initially charged to V₀ = {V0} V. "
                   f"At t = 0 the battery is disconnected and the capacitor discharges through R = {R} Ω. "
                   f"Find the capacitor voltage at t = τ = {tm} ms."),
            "zh": (f"一个电容（C = {C} μF）初始充电至 V₀ = {V0} V。"
                   f"t = 0 时断开电源，电容通过 R = {R} Ω 放电。"
                   f"求 t = τ = {tm} ms 时的电容电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A biopulse cell ({C} μF) is pre-charged to {V0} V. "
                   f"The energy core is disconnected and the cell discharges through conduit ({R} Ω). "
                   f"Find the stored voltage at t = τ = {tm} ms."),
            "zh": (f"一个生物脉冲储能单元（{C} μF）预充电至 {V0} V。"
                   f"断开能量核心后通过导管（{R} Ω）放电。"
                   f"求 t = τ = {tm} ms 时的储存电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Capacitor C = {C} μF pre-charged to {V0} V, discharges through R = {R} Ω; "
                   f"ambient {d0} °C, capacitor mass {d1} g. "
                   f"Find V_C at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"电容 C = {C} μF 预充至 {V0} V，通过 R = {R} Ω 放电；"
                   f"环境 {d0} ℃，电容质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的 V_C。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Biopulse cell {C} μF pre-charged to {V0} V, discharges through {R} Ω conduit; "
                   f"ambient {d0} °C, cell mass {d1} g. "
                   f"Find stored voltage at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"生物脉冲单元 {C} μF 预充至 {V0} V，通过 {R} Ω 导管放电；"
                   f"环境 {d0} ℃，单元质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的储存电压。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC5", 2, "D3_RC",
     "RC discharging: V_C at t = τ",
     "RC放电：t = τ 时的电容电压",
     "V_C(τ) = V₀ · e⁻¹  ≈  0.368 · V₀", None,
     _draw_D3RC5, _compute_D3RC5, _q_D3RC5)


# ── D3RC6  T3  V_C at t = 2τ (charging, temporal depth) ─────────────────────

def _draw_D3RC6(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC6(p):
    V0, tau_ms = p["V0_V"], p["tau_ms"]
    Vc = round(V0 * INV_E2, 3)
    gt = [{"key": "V_C_at_2tau", "value": Vc, "unit": "V", "tol_pct": 3}]
    gi = [{"key": "tau", "value": tau_ms, "unit": "ms"}]
    cen = (f"τ = {nf(tau_ms)} ms.  V_C(2τ) = V₀(1 − e⁻²) = {nf(V0)} × {nf3(INV_E2)} ≈ {nf3(Vc)} V. "
           f"At t = 2τ the capacitor has charged to about 86.5 % of V₀.")
    czh = (f"τ = {nf(tau_ms)} ms。V_C(2τ) = V₀(1 − e⁻²) = {nf(V0)} × {nf3(INV_E2)} ≈ {nf3(Vc)} V。"
           f"t = 2τ 时电容充电至 V₀ 的约 86.5%。")
    return gt, gi, cen, czh, None, [Vc, tau_ms]


def _q_D3RC6(p, ds):
    R, C, V0, tm = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["V0_V"]), nf(p["tau_ms"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An uncharged capacitor (C = {C} μF) is connected in series with "
                   f"R = {R} Ω and battery V₀ = {V0} V at t = 0. "
                   f"Two time constants after the switch is closed (t = 2τ), "
                   f"find the voltage across the capacitor."),
            "zh": (f"一个未充电的电容（C = {C} μF）与 R = {R} Ω 和电源 V₀ = {V0} V 在 t = 0 接通。"
                   f"经过两个时间常数（t = 2τ）后，求电容两端的电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An uncharged biopulse cell ({C} μF) is connected through conduit ({R} Ω) "
                   f"to energy core ({V0} V) at t = 0. "
                   f"Two time constants after activation (t = 2τ), find the stored voltage."),
            "zh": (f"一个未充电的生物脉冲储能单元（{C} μF）通过导管（{R} Ω）"
                   f"在 t = 0 连接到能量核心（{V0} V）。"
                   f"激活后经过两个时间常数（t = 2τ），求储存电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"RC circuit: C = {C} μF, R = {R} Ω, V₀ = {V0} V, "
                   f"initially uncharged, connected at t = 0, "
                   f"ambient {d0} °C, capacitor mass {d1} g. "
                   f"Find V_C at t = 2τ. Which data are irrelevant?"),
            "zh": (f"RC 电路：C = {C} μF，R = {R} Ω，V₀ = {V0} V，"
                   f"初始未充电，t = 0 时接通，"
                   f"环境 {d0} ℃，电容质量 {d1} g。"
                   f"求 t = 2τ 时的 V_C。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Biopulse system: {C} μF cell, {R} Ω conduit, {V0} V core, "
                   f"initially uncharged, connected at t = 0, "
                   f"ambient {d0} °C, cell mass {d1} g. "
                   f"Find stored voltage at t = 2τ. Which data are irrelevant?"),
            "zh": (f"生物脉冲系统：{C} μF 单元，{R} Ω 导管，{V0} V 能量核心，"
                   f"初始未充电，t = 0 时接通，"
                   f"环境 {d0} ℃，单元质量 {d1} g。"
                   f"求 t = 2τ 时的储存电压。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC6", 3, "D3_RC",
     "RC charging temporal depth: V_C at t = 2τ",
     "RC充电时间深度：t = 2τ 时的电容电压",
     "V_C(2τ) = V₀ · (1 − e⁻²)  ≈  0.865 · V₀", None,
     _draw_D3RC6, _compute_D3RC6, _q_D3RC6)


# ── D3RC7  T3  Energy stored in capacitor: E = ½·C·V² ───────────────────────

def _draw_D3RC7(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC7(p):
    C_uF, V0 = p["C_uF"], p["V0_V"]
    E_uJ = 0.5 * C_uF * V0 ** 2       # μJ  (C in μF, V in V → E in μJ)
    gt = [{"key": "E", "value": E_uJ, "unit": "μJ", "tol_pct": 2}]
    gi = []
    cen = (f"E = ½·C·V₀² = 0.5 × {nf(C_uF)} μF × ({nf(V0)})² = {nf(E_uJ)} μJ.")
    czh = (f"E = ½·C·V₀² = 0.5 × {nf(C_uF)} μF × ({nf(V0)})² = {nf(E_uJ)} μJ。")
    return gt, gi, cen, czh, None, [E_uJ]


def _q_D3RC7(p, ds):
    R, C, V0 = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"A capacitor C = {C} μF is fully charged by a battery V₀ = {V0} V "
                   f"through R = {R} Ω. Find the energy stored in the capacitor."),
            "zh": (f"电容 C = {C} μF 通过 R = {R} Ω 被 V₀ = {V0} V 充满电。"
                   f"求电容中储存的能量。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A biopulse storage cell ({C} μF) is fully activated by energy core ({V0} V) "
                   f"through conduit ({R} Ω). Find the energy stored in the cell."),
            "zh": (f"生物脉冲储能单元（{C} μF）通过导管（{R} Ω）被能量核心（{V0} V）充满。"
                   f"求储能单元中储存的能量。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Capacitor C = {C} μF charged to V₀ = {V0} V through R = {R} Ω; "
                   f"ambient {d0} °C, capacitor mass {d1} g. "
                   f"Find the stored energy. Which data are irrelevant?"),
            "zh": (f"电容 C = {C} μF 通过 R = {R} Ω 充至 V₀ = {V0} V；"
                   f"环境 {d0} ℃，电容质量 {d1} g。求储存的能量。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Biopulse cell {C} μF charged to {V0} V through {R} Ω conduit; "
                   f"ambient {d0} °C, cell mass {d1} g. "
                   f"Find stored energy. Which data are irrelevant?"),
            "zh": (f"生物脉冲单元 {C} μF 通过 {R} Ω 导管充至 {V0} V；"
                   f"环境 {d0} ℃，单元质量 {d1} g。求储存能量。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC7", 3, "D3_RC",
     "RC circuit: energy stored E = ½·C·V²",
     "RC电路：储存能量 E = ½·C·V²",
     "E = ½ · C · V₀²", None,
     _draw_D3RC7, _compute_D3RC7, _q_D3RC7)


# ── D3RC8  T4  Two-step: find τ, then V_C at t = 2τ (charging) ───────────────

def _draw_D3RC8(rng):
    R, C_uF, V0, tau, tau_ms = _draw_RC_base(rng)
    return {"R_ohm": R, "C_uF": C_uF, "V0_V": V0, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RC8(p):
    R, C_uF, V0, tau_ms = p["R_ohm"], p["C_uF"], p["V0_V"], p["tau_ms"]
    Vc = round(V0 * INV_E2, 3)
    gt = [{"key": "V_C_at_2tau", "value": Vc, "unit": "V", "tol_pct": 3}]
    gi = [{"key": "tau", "value": tau_ms, "unit": "ms"}]
    cen = (f"Step 1 — time constant: τ = R·C = {nf(R)} Ω × {nf(C_uF)} μF = {nf(tau_ms)} ms. "
           f"Step 2 — charging formula at t = 2τ: "
           f"V_C(2τ) = V₀(1−e⁻²) = {nf(V0)}×{nf3(INV_E2)} ≈ {nf3(Vc)} V.")
    czh = (f"第一步——时间常数：τ = R·C = {nf(R)} Ω × {nf(C_uF)} μF = {nf(tau_ms)} ms。"
           f"第二步——t = 2τ 时的充电公式："
           f"V_C(2τ) = V₀(1−e⁻²) = {nf(V0)}×{nf3(INV_E2)} ≈ {nf3(Vc)} V。")
    return gt, gi, cen, czh, None, [Vc, tau_ms]


def _q_D3RC8(p, ds):
    R, C, V0 = nf(p["R_ohm"]), nf(p["C_uF"]), nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"component mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"元件质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An uncharged capacitor (C = {C} μF) is connected in series with "
                   f"R = {R} Ω and battery V₀ = {V0} V at t = 0. "
                   f"(a) Find the time constant τ. "
                   f"(b) Find the capacitor voltage two time constants after the switch is closed (t = 2τ)."),
            "zh": (f"一个未充电的电容（C = {C} μF）与 R = {R} Ω 和电源 V₀ = {V0} V 在 t = 0 接通。"
                   f"(a) 求时间常数 τ。"
                   f"(b) 求电路接通后经过两个时间常数（t = 2τ）时电容两端的电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An uncharged biopulse cell ({C} μF) is connected through conduit ({R} Ω) "
                   f"to energy core ({V0} V) at t = 0. "
                   f"(a) Find the system time constant. "
                   f"(b) Find the stored voltage two time constants after activation (t = 2τ)."),
            "zh": (f"一个未充电的生物脉冲储能单元（{C} μF）通过导管（{R} Ω）"
                   f"在 t = 0 连接到能量核心（{V0} V）。"
                   f"(a) 求系统时间常数。"
                   f"(b) 求激活后两个时间常数（t = 2τ）时的储存电压。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"RC circuit: C = {C} μF, R = {R} Ω, V₀ = {V0} V, "
                   f"initially uncharged, connected at t = 0, "
                   f"ambient {d0} °C, capacitor mass {d1} g. "
                   f"(a) Find τ. (b) Find V_C at t = 2τ. Which data are irrelevant?"),
            "zh": (f"RC 电路：C = {C} μF，R = {R} Ω，V₀ = {V0} V，"
                   f"初始未充电，t = 0 时接通，"
                   f"环境 {d0} ℃，电容质量 {d1} g。"
                   f"(a) 求 τ。(b) 求 t = 2τ 时的 V_C。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Biopulse system: {C} μF cell, {R} Ω conduit, {V0} V core, "
                   f"initially uncharged, connected at t = 0, "
                   f"ambient {d0} °C, cell mass {d1} g. "
                   f"(a) Find time constant. (b) Find stored voltage at t = 2τ. "
                   f"Which data are irrelevant?"),
            "zh": (f"生物脉冲系统：{C} μF 单元，{R} Ω 导管，{V0} V 核心，"
                   f"初始未充电，t = 0 时接通，"
                   f"环境 {d0} ℃，单元质量 {d1} g。"
                   f"(a) 求时间常数。(b) 求 t = 2τ 时的储存电压。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RC8", 4, "D3_RC",
     "RC two-step: find τ, then V_C at t = 2τ",
     "RC两步法：求 τ，再求 t = 2τ 时的 V_C",
     "τ = R·C ;  V_C(2τ) = V₀·(1−e⁻²)", None,
     _draw_D3RC8, _compute_D3RC8, _q_D3RC8)

# ── End of Phase 3 (D3-RC families). D3-RL families follow. ──────────────────
# PHASE_CHECKPOINT_3

# ══════════════════════════════════════════════════════════════════════════════
# ── D3-RL: RL Circuit First-Order Dynamics (8 families) ──────────────────────
#  Structural isomorphs of D3-RC:  R↔R, C↔L, Q↔Φ, τ_RC=RC ↔ τ_RL=L/R
#  Familiar cover : resistor R (Ω) + inductor L (H or mH) + battery V₀ (V)
#  Alien cover    : resistance mesh + stellar flux coil + power node
# ══════════════════════════════════════════════════════════════════════════════

def _draw_RL_base(rng):
    """Shared draw for RL families.  Returns (R_ohm, L_H, L_mH, V0_V, tau_s, tau_ms)."""
    R   = rng.choice([10, 20, 50, 100])            # Ω
    L   = rng.choice([0.1, 0.2, 0.5, 1.0, 2.0])   # H
    V0  = rng.choice([6, 9, 10, 12, 15, 20])       # V
    tau = L / R                                     # seconds
    return float(R), float(L), float(L * 1000), float(V0), tau, tau * 1000.0


# ── D3RL1  T1  Steady-state current: I_ss = V₀ / R ──────────────────────────

def _draw_D3RL1(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL1(p):
    R, V0 = p["R_ohm"], p["V0_V"]
    I_ss_mA = V0 / R * 1000.0
    gt = [{"key": "I_ss", "value": I_ss_mA, "unit": "mA", "tol_pct": 2}]
    gi = []
    cen = (f"At steady state (t → ∞) the inductor acts as a short circuit (V_L = 0). "
           f"I_ss = V₀/R = {nf(V0)}/{nf(R)} = {nf(I_ss_mA, 3)} mA.")
    czh = (f"稳态时（t → ∞）电感相当于短路（V_L = 0）。"
           f"I_ss = V₀/R = {nf(V0)}/{nf(R)} = {nf(I_ss_mA, 3)} mA。")
    return gt, gi, cen, czh, None, [I_ss_mA]


def _q_D3RL1(p, ds):
    R, L, V0 = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An RL series circuit has R = {R} Ω, inductor L = {L} mH, "
                   f"and battery V₀ = {V0} V. "
                   f"Find the steady-state current (long after the switch is closed)."),
            "zh": (f"一个串联 RL 电路，R = {R} Ω，电感 L = {L} mH，电源 V₀ = {V0} V。"
                   f"求稳态电流（开关接通很长时间后）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) is connected through a resistance mesh ({R} Ω) "
                   f"to a power node ({V0} V). "
                   f"Find the steady-state current after the system fully activates."),
            "zh": (f"一个星际磁通量线圈（L = {L} mH）通过电阻网（{R} Ω）"
                   f"连接到电力节点（{V0} V）。"
                   f"求系统完全激活后的稳态电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"RL circuit: R = {R} Ω, L = {L} mH, V₀ = {V0} V, "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find steady-state current. Which data are irrelevant?"),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，V₀ = {V0} V，"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求稳态电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Stellar flux coil L = {L} mH, mesh {R} Ω, node {V0} V, "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find steady-state current. Which data are irrelevant?"),
            "zh": (f"星际磁通量线圈 L = {L} mH，电阻网 {R} Ω，电力节点 {V0} V，"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求稳态电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL1", 1, "D3_RL",
     "RL circuit: steady-state current I_ss = V₀/R",
     "RL电路：稳态电流 I_ss = V₀/R",
     "I_ss = V₀ / R", "D3RC1",
     _draw_D3RL1, _compute_D3RL1, _q_D3RL1)


# ── D3RL2  T1  Flux linkage: Φ = L·I (isomorph of Q = C·V) ──────────────────

def _draw_D3RL2(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    # Use steady-state current as the "given" current
    I_mA = V0 / R * 1000.0
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "I_ss_mA": I_mA, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL2(p):
    L, I_mA = p["L_H"], p["I_ss_mA"]
    I_A = I_mA / 1000.0
    Phi_mWb = L * I_A * 1000.0         # mWb
    gt = [{"key": "Phi", "value": Phi_mWb, "unit": "mWb", "tol_pct": 2}]
    gi = []
    cen = (f"Φ = L·I = {nf(L)} H × {nf(I_mA, 3)} mA = {nf(L)} × {nf(I_A, 4)} A = {nf(Phi_mWb, 3)} mWb.")
    czh = (f"Φ = L·I = {nf(L)} H × {nf(I_mA, 3)} mA = {nf(L)} × {nf(I_A, 4)} A = {nf(Phi_mWb, 3)} mWb。")
    return gt, gi, cen, czh, None, [Phi_mWb]


def _q_D3RL2(p, ds):
    R, L, V0 = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"])
    I_mA = nf(p["I_ss_mA"], 1)
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An inductor L = {L} mH carries a steady current of {I_mA} mA. "
                   f"Find the magnetic flux linkage stored in the inductor (in mWb)."),
            "zh": (f"一个电感 L = {L} mH 通有 {I_mA} mA 的稳定电流。"
                   f"求储存在电感中的磁通量（单位 mWb）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) carries a field current of {I_mA} mA. "
                   f"Find the flux linkage stored in the coil (in mWb)."),
            "zh": (f"一个星际磁通量线圈（L = {L} mH）通有 {I_mA} mA 的场电流。"
                   f"求线圈中储存的磁通量（mWb）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Inductor L = {L} mH, current {I_mA} mA; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find flux linkage in mWb. Which data are irrelevant?"),
            "zh": (f"电感 L = {L} mH，电流 {I_mA} mA；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求磁通量（mWb）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Stellar flux coil L = {L} mH, field current {I_mA} mA; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find flux linkage in mWb. Which data are irrelevant?"),
            "zh": (f"星际磁通量线圈 L = {L} mH，场电流 {I_mA} mA；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求磁通量（mWb）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL2", 1, "D3_RL",
     "RL circuit: flux linkage Φ = L·I",
     "RL电路：磁通量 Φ = L·I",
     "Φ = L · I", "D3RC2",
     _draw_D3RL2, _compute_D3RL2, _q_D3RL2)


# ── D3RL3  T2  Time constant: τ = L / R ──────────────────────────────────────

def _draw_D3RL3(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL3(p):
    tau_ms = p["tau_ms"]
    gt = [{"key": "tau", "value": tau_ms, "unit": "ms", "tol_pct": 2}]
    gi = []
    R, L_mH = p["R_ohm"], p["L_mH"]
    cen = (f"τ = L/R = {nf(L_mH)} mH / {nf(R)} Ω = {nf(L_mH)}×10⁻³/{nf(R)} s = {nf(tau_ms)} ms. "
           f"Larger τ → slower current build-up.")
    czh = (f"τ = L/R = {nf(L_mH)} mH / {nf(R)} Ω = {nf(L_mH)}×10⁻³/{nf(R)} s = {nf(tau_ms)} ms。"
           f"τ 越大，电流建立越慢。")
    return gt, gi, cen, czh, None, [tau_ms]


def _q_D3RL3(p, ds):
    R, L, V0 = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"A series RL circuit has R = {R} Ω and inductor L = {L} mH connected to V₀ = {V0} V. "
                   f"Find the time constant τ of this circuit (in ms)."),
            "zh": (f"一个串联 RL 电路，R = {R} Ω，电感 L = {L} mH，连接到 V₀ = {V0} V。"
                   f"求该电路的时间常数 τ（单位 ms）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) is connected through resistance mesh ({R} Ω) "
                   f"to power node ({V0} V). Find the system's time constant (in ms)."),
            "zh": (f"一个星际磁通量线圈（L = {L} mH）通过电阻网（{R} Ω）"
                   f"连接到电力节点（{V0} V）。求系统的时间常数（ms）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"RL circuit: R = {R} Ω, L = {L} mH, V₀ = {V0} V, "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find τ in ms. Which data are irrelevant?"),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，V₀ = {V0} V，"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求 τ（ms）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Flux coil L = {L} mH, mesh {R} Ω, node {V0} V, "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find time constant in ms. Which data are irrelevant?"),
            "zh": (f"磁通量线圈 L = {L} mH，电阻网 {R} Ω，电力节点 {V0} V，"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求时间常数（ms）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL3", 2, "D3_RL",
     "RL circuit: time constant τ = L/R",
     "RL电路：时间常数 τ = L/R",
     "τ = L / R", "D3RC3",
     _draw_D3RL3, _compute_D3RL3, _q_D3RL3)


# ── D3RL4  T2  I_L at t = τ (charging): I_L(τ) = I_ss·(1−1/e) ───────────────

def _draw_D3RL4(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL4(p):
    R, V0, tau_ms = p["R_ohm"], p["V0_V"], p["tau_ms"]
    I_ss_mA = V0 / R * 1000.0
    IL_mA   = round(I_ss_mA * INV_E1, 3)
    gt = [{"key": "I_L_at_tau", "value": IL_mA, "unit": "mA", "tol_pct": 3}]
    gi = [{"key": "I_ss", "value": I_ss_mA, "unit": "mA"}]
    cen = (f"I_ss = V₀/R = {nf(V0)}/{nf(R)} = {nf(I_ss_mA, 3)} mA. "
           f"I_L(τ) = I_ss·(1−e⁻¹) = {nf(I_ss_mA, 3)}×{nf3(INV_E1)} ≈ {nf3(IL_mA)} mA. "
           f"At t = τ the inductor current has risen to about 63.2 % of its steady-state value.")
    czh = (f"I_ss = V₀/R = {nf(V0)}/{nf(R)} = {nf(I_ss_mA, 3)} mA。"
           f"I_L(τ) = I_ss·(1−e⁻¹) = {nf(I_ss_mA, 3)}×{nf3(INV_E1)} ≈ {nf3(IL_mA)} mA。"
           f"t = τ 时电感电流已上升至稳态值的约 63.2%。")
    return gt, gi, cen, czh, None, [IL_mA, I_ss_mA]


def _q_D3RL4(p, ds):
    R, L, V0, tm = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"]), nf(p["tau_ms"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An RL circuit has R = {R} Ω, L = {L} mH, and battery V₀ = {V0} V. "
                   f"The switch is closed at t = 0. "
                   f"One time constant later (t = τ = {tm} ms), find the current through the inductor."),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，电源 V₀ = {V0} V。"
                   f"开关在 t = 0 闭合。"
                   f"经过一个时间常数（t = τ = {tm} ms）后，求流过电感的电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) is connected through resistance mesh ({R} Ω) "
                   f"to power node ({V0} V) at t = 0. "
                   f"After one time constant (t = τ = {tm} ms), find the coil current."),
            "zh": (f"星际磁通量线圈（L = {L} mH）通过电阻网（{R} Ω）"
                   f"在 t = 0 连接到电力节点（{V0} V）。"
                   f"经过一个时间常数（t = τ = {tm} ms）后，求线圈中的电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"RL circuit: R = {R} Ω, L = {L} mH, V₀ = {V0} V; "
                   f"the switch is closed at t = 0; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find I_L at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，V₀ = {V0} V；"
                   f"开关在 t = 0 闭合；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的 I_L。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Flux coil L = {L} mH, mesh {R} Ω, node {V0} V; "
                   f"the switch is closed at t = 0; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find coil current at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"磁通量线圈 L = {L} mH，电阻网 {R} Ω，电力节点 {V0} V；"
                   f"开关在 t = 0 闭合；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的线圈电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL4", 2, "D3_RL",
     "RL charging: I_L at t = τ",
     "RL充电：t = τ 时的电感电流",
     "I_L(τ) = (V₀/R)·(1−e⁻¹)  ≈  0.632·I_ss", "D3RC4",
     _draw_D3RL4, _compute_D3RL4, _q_D3RL4)


# ── D3RL5  T2  I_L at t = τ (discharging) ────────────────────────────────────

def _draw_D3RL5(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    I0_mA = V0 / R * 1000.0           # initial current = I_ss at t=0 for discharge
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "I0_mA": I0_mA, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL5(p):
    I0_mA, tau_ms = p["I0_mA"], p["tau_ms"]
    IL_mA = round(I0_mA * _E1, 3)
    gt = [{"key": "I_L_at_tau", "value": IL_mA, "unit": "mA", "tol_pct": 3}]
    gi = []
    cen = (f"I_L(τ) = I₀·e⁻¹ = {nf(I0_mA, 3)}×{nf3(_E1)} ≈ {nf3(IL_mA)} mA. "
           f"At t = τ the inductor current has decayed to about 36.8 % of its initial value.")
    czh = (f"I_L(τ) = I₀·e⁻¹ = {nf(I0_mA, 3)}×{nf3(_E1)} ≈ {nf3(IL_mA)} mA。"
           f"t = τ 时电感电流已衰减至初始值的约 36.8%。")
    return gt, gi, cen, czh, None, [IL_mA]


def _q_D3RL5(p, ds):
    R, L, V0, tm = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"]), nf(p["tau_ms"])
    I0 = nf(p["I0_mA"], 1)
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An inductor (L = {L} mH) carrying an initial current of {I0} mA "
                   f"is disconnected from its source and discharges through R = {R} Ω at t = 0. "
                   f"Find the inductor current at t = τ = {tm} ms."),
            "zh": (f"一个电感（L = {L} mH）初始通有 {I0} mA 的电流，"
                   f"在 t = 0 与电源断开并通过 R = {R} Ω 放电。"
                   f"求 t = τ = {tm} ms 时的电感电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) with initial field current {I0} mA "
                   f"is disconnected from its power node and decays through resistance mesh ({R} Ω). "
                   f"Find the coil current at t = τ = {tm} ms."),
            "zh": (f"一个星际磁通量线圈（L = {L} mH）初始场电流为 {I0} mA，"
                   f"从电力节点断开后通过电阻网（{R} Ω）衰减。"
                   f"求 t = τ = {tm} ms 时的线圈电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Inductor L = {L} mH, I₀ = {I0} mA, R = {R} Ω; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find I_L at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"电感 L = {L} mH，I₀ = {I0} mA，R = {R} Ω；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的 I_L。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Flux coil L = {L} mH, I₀ = {I0} mA, mesh {R} Ω; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find coil current at t = τ = {tm} ms. Which data are irrelevant?"),
            "zh": (f"磁通量线圈 L = {L} mH，I₀ = {I0} mA，电阻网 {R} Ω；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求 t = τ = {tm} ms 时的线圈电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL5", 2, "D3_RL",
     "RL discharging: I_L at t = τ",
     "RL放电：t = τ 时的电感电流",
     "I_L(τ) = I₀·e⁻¹  ≈  0.368·I₀", "D3RC5",
     _draw_D3RL5, _compute_D3RL5, _q_D3RL5)


# ── D3RL6  T3  I_L at t = 2τ (charging, temporal depth) ─────────────────────

def _draw_D3RL6(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL6(p):
    R, V0, tau_ms = p["R_ohm"], p["V0_V"], p["tau_ms"]
    I_ss_mA = V0 / R * 1000.0
    IL_mA   = round(I_ss_mA * INV_E2, 3)
    gt = [{"key": "I_L_at_2tau", "value": IL_mA, "unit": "mA", "tol_pct": 3}]
    gi = [{"key": "I_ss", "value": I_ss_mA, "unit": "mA"},
          {"key": "tau",  "value": tau_ms,   "unit": "ms"}]
    cen = (f"I_ss = V₀/R = {nf(I_ss_mA, 3)} mA.  "
           f"I_L(2τ) = I_ss·(1−e⁻²) = {nf(I_ss_mA, 3)}×{nf3(INV_E2)} ≈ {nf3(IL_mA)} mA.")
    czh = (f"I_ss = V₀/R = {nf(I_ss_mA, 3)} mA。"
           f"I_L(2τ) = I_ss·(1−e⁻²) = {nf(I_ss_mA, 3)}×{nf3(INV_E2)} ≈ {nf3(IL_mA)} mA。")
    return gt, gi, cen, czh, None, [IL_mA, I_ss_mA, tau_ms]


def _q_D3RL6(p, ds):
    R, L, V0, tm = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"]), nf(p["tau_ms"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An RL circuit has R = {R} Ω, L = {L} mH, and battery V₀ = {V0} V. "
                   f"The switch is closed at t = 0. "
                   f"Two time constants later (t = 2τ), find the inductor current."),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，电源 V₀ = {V0} V。"
                   f"开关在 t = 0 闭合。经过两个时间常数（t = 2τ），求电感电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) is connected through mesh ({R} Ω) "
                   f"to power node ({V0} V) at t = 0. "
                   f"Two time constants after activation (t = 2τ), find the coil current."),
            "zh": (f"星际磁通量线圈（L = {L} mH）通过电阻网（{R} Ω）"
                   f"在 t = 0 连接到电力节点（{V0} V）。"
                   f"激活后两个时间常数（t = 2τ）时，求线圈电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"RL circuit: R = {R} Ω, L = {L} mH, V₀ = {V0} V; "
                   f"the switch is closed at t = 0; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find I_L at t = 2τ. Which data are irrelevant?"),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，V₀ = {V0} V；"
                   f"开关在 t = 0 闭合；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求 t = 2τ 时的 I_L。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Flux coil L = {L} mH, mesh {R} Ω, node {V0} V; "
                   f"the switch is closed at t = 0; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find coil current at t = 2τ. Which data are irrelevant?"),
            "zh": (f"磁通量线圈 L = {L} mH，电阻网 {R} Ω，电力节点 {V0} V；"
                   f"开关在 t = 0 闭合；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求 t = 2τ 时的线圈电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL6", 3, "D3_RL",
     "RL charging temporal depth: I_L at t = 2τ",
     "RL充电时间深度：t = 2τ 时的电感电流",
     "I_L(2τ) = (V₀/R)·(1−e⁻²)  ≈  0.865·I_ss", "D3RC6",
     _draw_D3RL6, _compute_D3RL6, _q_D3RL6)


# ── D3RL7  T3  Energy stored in inductor: E = ½·L·I² ────────────────────────

def _draw_D3RL7(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    I_ss_mA = V0 / R * 1000.0
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "I_ss_mA": I_ss_mA, "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL7(p):
    L, I_mA = p["L_H"], p["I_ss_mA"]
    I_A  = I_mA / 1000.0
    E_mJ = 0.5 * L * I_A ** 2 * 1000.0    # mJ
    gt = [{"key": "E", "value": E_mJ, "unit": "mJ", "tol_pct": 2}]
    gi = []
    cen = (f"E = ½·L·I² = 0.5 × {nf(L)} H × ({nf(I_mA, 3)} mA)² = "
           f"0.5 × {nf(L)} × {nf(I_A**2, 6)} A² = {nf(E_mJ, 4)} mJ.")
    czh = (f"E = ½·L·I² = 0.5 × {nf(L)} H × ({nf(I_mA, 3)} mA)² = {nf(E_mJ, 4)} mJ。")
    return gt, gi, cen, czh, None, [E_mJ]


def _q_D3RL7(p, ds):
    R, L, V0 = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"])
    I_mA = nf(p["I_ss_mA"], 1)
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An inductor L = {L} mH carries a steady current of {I_mA} mA. "
                   f"Find the magnetic energy stored in the inductor (in mJ)."),
            "zh": (f"一个电感 L = {L} mH 通有 {I_mA} mA 的稳定电流。"
                   f"求储存在电感中的磁场能量（单位 mJ）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) carries a field current of {I_mA} mA. "
                   f"Find the field energy stored in the coil (in mJ)."),
            "zh": (f"一个星际磁通量线圈（L = {L} mH）通有 {I_mA} mA 的场电流。"
                   f"求线圈中储存的场能量（mJ）。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"Inductor L = {L} mH, steady current {I_mA} mA; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find stored energy in mJ. Which data are irrelevant?"),
            "zh": (f"电感 L = {L} mH，稳态电流 {I_mA} mA；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求储存能量（mJ）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Stellar flux coil L = {L} mH, field current {I_mA} mA; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"Find stored field energy in mJ. Which data are irrelevant?"),
            "zh": (f"星际磁通量线圈 L = {L} mH，场电流 {I_mA} mA；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"求储存场能量（mJ）。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL7", 3, "D3_RL",
     "RL circuit: magnetic energy E = ½·L·I²",
     "RL电路：磁场能量 E = ½·L·I²",
     "E = ½ · L · I²", "D3RC7",
     _draw_D3RL7, _compute_D3RL7, _q_D3RL7)


# ── D3RL8  T4  Two-step: find τ, then I_L at t = 2τ ─────────────────────────

def _draw_D3RL8(rng):
    R, L, L_mH, V0, tau, tau_ms = _draw_RL_base(rng)
    return {"R_ohm": R, "L_H": L, "L_mH": L_mH, "V0_V": V0,
            "tau_s": tau, "tau_ms": tau_ms}


def _compute_D3RL8(p):
    R, V0, tau_ms = p["R_ohm"], p["V0_V"], p["tau_ms"]
    I_ss_mA = V0 / R * 1000.0
    IL_mA   = round(I_ss_mA * INV_E2, 3)
    gt = [{"key": "I_L_at_2tau", "value": IL_mA, "unit": "mA", "tol_pct": 3}]
    gi = [{"key": "tau",  "value": tau_ms,   "unit": "ms"},
          {"key": "I_ss", "value": I_ss_mA,  "unit": "mA"}]
    cen = (f"Step 1 — τ = L/R = {nf(p['L_mH'])} mH/{nf(R)} Ω = {nf(tau_ms)} ms. "
           f"Step 2 — I_ss = {nf(I_ss_mA, 3)} mA; "
           f"I_L(2τ) = I_ss·(1−e⁻²) = {nf(I_ss_mA, 3)}×{nf3(INV_E2)} ≈ {nf3(IL_mA)} mA.")
    czh = (f"第一步——τ = L/R = {nf(p['L_mH'])} mH/{nf(R)} Ω = {nf(tau_ms)} ms。"
           f"第二步——I_ss = {nf(I_ss_mA, 3)} mA；"
           f"I_L(2τ) = I_ss·(1−e⁻²) = {nf(I_ss_mA, 3)}×{nf3(INV_E2)} ≈ {nf3(IL_mA)} mA。")
    return gt, gi, cen, czh, None, [IL_mA, tau_ms, I_ss_mA]


def _q_D3RL8(p, ds):
    R, L, V0 = nf(p["R_ohm"]), nf(p["L_mH"]), nf(p["V0_V"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"ambient temperature ({d0} °C)", f"coil mass ({d1} g)"]
    ivz = [f"环境温度（{d0} ℃）", f"线圈质量（{d1} g）"]
    return {
        "standard": {
            "en": (f"An RL circuit has R = {R} Ω, L = {L} mH, and battery V₀ = {V0} V. "
                   f"The switch is closed at t = 0. "
                   f"(a) Find the time constant τ. "
                   f"(b) Find the inductor current two time constants after the switch is closed (t = 2τ)."),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，电源 V₀ = {V0} V。开关在 t = 0 闭合。"
                   f"(a) 求时间常数 τ。"
                   f"(b) 求开关闭合后两个时间常数（t = 2τ）时的电感电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A stellar flux coil (L = {L} mH) is connected through mesh ({R} Ω) "
                   f"to power node ({V0} V) at t = 0. "
                   f"(a) Find the system time constant. "
                   f"(b) Find the coil current two time constants after activation (t = 2τ)."),
            "zh": (f"星际磁通量线圈（L = {L} mH）通过电阻网（{R} Ω）"
                   f"在 t = 0 连接到电力节点（{V0} V）。"
                   f"(a) 求系统时间常数。"
                   f"(b) 求激活后两个时间常数（t = 2τ）时的线圈电流。"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"RL circuit: R = {R} Ω, L = {L} mH, V₀ = {V0} V; "
                   f"the switch is closed at t = 0; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"(a) Find τ. (b) Find I_L at t = 2τ. Which data are irrelevant?"),
            "zh": (f"RL 电路：R = {R} Ω，L = {L} mH，V₀ = {V0} V；"
                   f"开关在 t = 0 闭合；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"(a) 求 τ。(b) 求 t = 2τ 时的 I_L。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"Flux coil L = {L} mH, mesh {R} Ω, node {V0} V; "
                   f"the switch is closed at t = 0; "
                   f"ambient {d0} °C, coil mass {d1} g. "
                   f"(a) Find time constant. (b) Find coil current at t = 2τ. "
                   f"Which data are irrelevant?"),
            "zh": (f"磁通量线圈 L = {L} mH，电阻网 {R} Ω，电力节点 {V0} V；"
                   f"开关在 t = 0 闭合；"
                   f"环境 {d0} ℃，线圈质量 {d1} g。"
                   f"(a) 求时间常数。(b) 求 t = 2τ 时的线圈电流。哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("D3RL8", 4, "D3_RL",
     "RL two-step: find τ, then I_L at t = 2τ",
     "RL两步法：求 τ，再求 t = 2τ 时的 I_L",
     "τ = L/R ;  I_L(2τ) = (V₀/R)·(1−e⁻²)", "D3RC8",
     _draw_D3RL8, _compute_D3RL8, _q_D3RL8)

# ── End of Phase 4 (D3-RL families). Build engine follows. ───────────────────
# PHASE_CHECKPOINT_4

# ══════════════════════════════════════════════════════════════════════════════
# ── Phase 5: Build engine, CLI, and Markdown writer ──────────────────────────
# ══════════════════════════════════════════════════════════════════════════════

_VARIANT_KEYS = ["standard", "isomorphic", "distractor_familiar", "distractor_alien"]
_ISOMORPH_TYPE = {          # isomorph_type tag per variant
    "standard":            None,
    "isomorphic":          "surface",
    "distractor_familiar": None,
    "distractor_alien":    "surface",
}
_VARIANT_FACTORS = {
    "standard":            {"context": "familiar", "noise": "clean"},
    "isomorphic":          {"context": "alien",    "noise": "clean"},
    "distractor_familiar": {"context": "familiar", "noise": "distractor"},
    "distractor_alien":    {"context": "alien",    "noise": "distractor"},
}
# Explicit, collision-free id suffix per variant. Do NOT derive this from
# vkey[0]+vkey[1] — "distractor_familiar" and "distractor_alien" both start
# with "di", so that formula silently assigned both the same id ("...-Di"),
# making their run_ids collide downstream (they hash off item_id). Found via
# a duplicate-run_id audit: all 1,728 affected rows in a historical results
# file were exactly familiar/alien pairs sharing one id.
_VARIANT_ID_SUFFIX = {
    "standard":            "St",
    "isomorphic":          "Iso",
    "distractor_familiar": "DF",
    "distractor_alien":    "DA",
}


def build_instance(fam: dict, rng: random.Random, instance_idx: int) -> dict:
    """Draw one parametric instance from a family template."""
    params = fam["draw"](rng)
    gold_targets, intermediates, chain_en, chain_zh, fallacy_guard, protected = \
        fam["compute"](params)

    # Forbidden set for distractors: all param values + gold values + intermediates
    param_vals  = [v for v in params.values() if isinstance(v, (int, float))]
    gold_vals   = [t["value"] for t in gold_targets]
    inter_vals  = [i["value"] for i in intermediates]
    forbidden   = param_vals + gold_vals + inter_vals

    # Draw 2 distractors using this family's designated pools
    d_pools = fam.get("distractor_pools", [_TEMP_C, _YEARS])
    d0 = _pool_pick(rng, d_pools[0], forbidden, tol=0.9)
    d1 = _pool_pick(rng, d_pools[1], forbidden, tol=0.9)
    distractors = [d0, d1]

    audit = audit_collision(gold_targets, intermediates, distractors)

    # Build question texts
    variant_texts = fam["questions"](params, distractors)

    # Compose variant items (schema-compatible with v2.1)
    iid = f"{fam['family_id']}_{instance_idx:03d}"
    variants = {}
    for vkey in _VARIANT_KEYS:
        vt = variant_texts[vkey]
        variants[vkey] = {
            "id":              f"{iid}-{_VARIANT_ID_SUFFIX[vkey]}",
            "factors":         _VARIANT_FACTORS[vkey],
            "isomorph_type":   _ISOMORPH_TYPE[vkey],
            "en":              vt["en"],
            "zh":              vt["zh"],
            "irrelevant_vars":    vt.get("irrelevant_vars", []),
            "irrelevant_vars_zh": vt.get("irrelevant_vars_zh", []),
        }

    return {
        # ── identity ──
        "family_id":              fam["family_id"],
        "instance_id":            iid,
        "domain":                 fam["domain"],
        "difficulty_tier":        fam["tier"],
        "concept":                fam["concept_en"],
        "concept_zh":             fam["concept_zh"],
        "physics_skeleton":       fam["physics_skeleton"],
        "structural_isomorph_of": fam["structural_isomorph_of"],
        # ── parameters (this draw) ──
        "params":                 {k: v for k, v in params.items()
                                   if not k.startswith("_")},
        # ── gold ──
        "gold_targets":           gold_targets,
        "gold_intermediates":     intermediates,
        "gold_causal_chain":      chain_en,
        "gold_causal_chain_zh":   chain_zh,
        "fallacy_guard":          fallacy_guard,
        "protected_numbers":      protected,
        # ── distractor audit ──
        "distractors_drawn":               distractors,
        "distractor_collision_audit":      audit,
        # ── variants ──
        "variants": variants,
    }


def build_benchmark(domains: List[str], n_instances: int, seed: int) -> dict:
    """Generate all instances for the requested domains."""
    rng = random.Random(seed)

    domain_set = set()
    for d in domains:
        d_up = d.upper()
        if d_up == "D1":
            domain_set.add("D1_linear_newton")
        elif d_up == "D2":
            domain_set.add("D2_rotational")
        elif d_up in ("D3", "D3RC", "D3_RC"):
            domain_set.add("D3_RC")
        elif d_up in ("D3RL", "D3_RL"):
            domain_set.add("D3_RL")
        else:
            domain_set.add(d)   # pass-through for full domain strings

    selected = [f for f in FAMILY_REGISTRY if f["domain"] in domain_set]
    if not selected:
        raise ValueError(f"No families matched domains={domains}. "
                         f"Available: {sorted({f['domain'] for f in FAMILY_REGISTRY})}")

    instances = []
    for fam in selected:
        for idx in range(1, n_instances + 1):
            inst = build_instance(fam, rng, idx)
            if inst["distractor_collision_audit"]["status"] != "PASS":
                # Re-draw up to 5 times to resolve collisions
                for _ in range(5):
                    inst = build_instance(fam, rng, idx)
                    if inst["distractor_collision_audit"]["status"] == "PASS":
                        break
            instances.append(inst)

    n_domains = len({i["domain"] for i in instances})
    n_items   = len(instances) * 4   # 4 variants per instance

    audit_summary = {
        "total_instances": len(instances),
        "total_items":     n_items,
        "collision_fails": sum(1 for i in instances
                               if i["distractor_collision_audit"]["status"] != "PASS"),
    }
    overall_audit = ("PASS" if audit_summary["collision_fails"] == 0 else
                     f"WARN — {audit_summary['collision_fails']} collision(s)")

    return {
        "benchmark_name": "Newton's-Laws Triplet Benchmark (NLTB)",
        "version": "v3.0",
        "supersedes": "v2.1",
        "generated_for": "Investigating Causal Reasoning in LLMs (Multi-Domain)",
        "languages": ["en", "zh"],
        "domains": sorted(domain_set),
        "seed": seed,
        "n_instances": len(instances),
        "n_items": n_items,
        "design": {
            "factorial": "2×2: context {familiar, alien} × noise {clean, distractor}",
            "cells": {
                "standard":            "familiar+clean",
                "isomorphic":          "alien+clean   [isomorph_type: surface]",
                "distractor_familiar": "familiar+distractor",
                "distractor_alien":    "alien+distractor  [isomorph_type: surface]",
            },
            "parametric": (
                "Numbers drawn per instance from constrained ranges; gold targets and "
                "intermediates recomputed per draw; distractor-collision audit run per draw."
            ),
            "isomorph_types": {
                "surface":    "alien cover story, same physics domain",
                "structural": "different domain, same causal structure (D2 iso D1; D3-RL iso D3-RC)",
            },
            "cross_domain_transfer": "EXPLORATORY — outside H1–H4 FDR confirmatory family",
            "distractor_collision_audit": overall_audit,
        },
        "families": instances,
    }


# ══════════════════════════════════════════════════════════════════════════════
# Markdown writer
# ══════════════════════════════════════════════════════════════════════════════

def write_markdown(data: dict) -> str:
    lines = []
    lines.append(f"# {data['benchmark_name']} — {data['version']}")
    lines.append(f"\n*{data['generated_for']}*  |  "
                 f"seed={data['seed']}  |  "
                 f"{data['n_instances']} instances  |  "
                 f"{data['n_items']} items\n")
    lines.append(f"Domains: {', '.join(data['domains'])}\n")
    lines.append("---\n")

    for inst in data["families"]:
        lines.append(f"## {inst['instance_id']}  (T{inst['difficulty_tier']}  {inst['domain']})")
        lines.append(f"**{inst['concept']}**  /  {inst['concept_zh']}")
        lines.append(f"`{inst['physics_skeleton']}`")
        if inst["structural_isomorph_of"]:
            lines.append(f"*Structural isomorph of {inst['structural_isomorph_of']}*")
        lines.append("")
        lines.append(f"**Params:** {inst['params']}")
        lines.append(f"**Gold targets:** "
                     + "  ".join(f"`{t['key']} = {t['value']} {t['unit']}`"
                                 for t in inst["gold_targets"]))
        if inst["gold_intermediates"]:
            lines.append(f"**Intermediates:** "
                         + "  ".join(f"`{i['key']} = {i['value']} {i['unit']}`"
                                     for i in inst["gold_intermediates"]))
        lines.append(f"**Causal chain (EN):** {inst['gold_causal_chain']}")
        lines.append(f"**Causal chain (ZH):** {inst['gold_causal_chain_zh']}")
        lines.append(f"**Distractor audit:** {inst['distractor_collision_audit']['status']}")
        lines.append("")

        for vkey, v in inst["variants"].items():
            tag = f"[{v['factors']['context']}+{v['factors']['noise']}]"
            if v["isomorph_type"]:
                tag += f"[{v['isomorph_type']}]"
            lines.append(f"### {inst['instance_id']}-{vkey}  {tag}")
            lines.append(f"**EN:** {v['en']}")
            lines.append(f"**ZH:** {v['zh']}")
            if v["irrelevant_vars"]:
                lines.append(f"*Irrelevant vars:* {v['irrelevant_vars']}")
            lines.append("")

        lines.append("---\n")

    return "\n".join(lines)


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════

def main():
    _here = __import__("os").path.dirname(__import__("os").path.abspath(__file__))

    ap = argparse.ArgumentParser(
        description="NLTB v3.0 Parametric Multi-Domain Benchmark Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    ap.add_argument(
        "--domains", nargs="+", default=["D1", "D2", "D3"],
        help="Domains to include: D1  D2  D3  (D3 = D3RC+D3RL).  Default: all three.",
    )
    ap.add_argument(
        "--instances", type=int, default=1,
        help="Number of parametric draws per template family (default: 1).",
    )
    ap.add_argument(
        "--seed", type=int, default=42,
        help="Random seed for reproducibility (default: 42).",
    )
    ap.add_argument(
        "--output", default=__import__("os").path.join(_here, "nltb_v3.0.json"),
        help="JSON output path.",
    )
    ap.add_argument(
        "--markdown", default=__import__("os").path.join(_here, "nltb_v3.0.md"),
        help="Markdown output path (pass 'none' to skip).",
    )
    ap.add_argument(
        "--list-families", action="store_true",
        help="Print all registered family IDs and exit.",
    )
    args = ap.parse_args()

    if args.list_families:
        for f in FAMILY_REGISTRY:
            iso = f"  iso_of={f['structural_isomorph_of']}" if f["structural_isomorph_of"] else ""
            print(f"  {f['family_id']:<8} T{f['tier']}  {f['domain']}{iso}")
        return

    # Expand "D3" shorthand
    domains = []
    for d in args.domains:
        if d.upper() == "D3":
            domains += ["D3_RC", "D3_RL"]
        else:
            domains.append(d)

    print(f"NLTB v3.0 generator")
    print(f"  domains   : {args.domains}")
    print(f"  instances : {args.instances} per family")
    print(f"  seed      : {args.seed}")

    data = build_benchmark(domains, args.instances, args.seed)

    # Audit summary
    fails = data["design"]["distractor_collision_audit"]
    n_inst = data["n_instances"]
    n_items = data["n_items"]
    print(f"  generated : {n_inst} instances × 4 variants = {n_items} items")
    print(f"  audit     : {fails}")

    # Write JSON
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  JSON  → {args.output}")

    # Write Markdown
    if args.markdown.lower() != "none":
        md = write_markdown(data)
        with open(args.markdown, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"  MD    → {args.markdown}")

    print("Done.")


if __name__ == "__main__":
    main()
