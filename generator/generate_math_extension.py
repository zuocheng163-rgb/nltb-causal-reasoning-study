#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NLTB Cross-Domain Math Extension  —  Exploratory item-type generator
=====================================================================
A *standalone* companion to generate_benchmark.py. It does NOT touch the frozen
physics benchmark (nltb_v3.0.json) or the physics FAMILY_REGISTRY. It reuses only
the pure, side-effect-free helpers and variant constants from that module, and
keeps its own MATH_REGISTRY, build routines, and output file.

Motivation (see paper §Limitations "Single conceptual domain" and §4.14):
  This study's methodology needs an objective, deterministic causal ground truth
  per item. Newtonian mechanics was chosen because it satisfies that precondition,
  not because it is representative. This extension probes *transfer* to four
  low/medium-risk deterministic math domains that share the same precondition — a
  single unambiguous cause→effect ground truth that can be scored and annotated.

Four math families (mirroring the physics _draw / _compute / _q / _reg pattern):
  M1  T1  Uniform motion            distance = speed · time
  M2  T2  Simple interest           interest = principal · rate · time  (LINEAR, not compounding)
  M3  T3  Percentage chain          final = base · (1+a) · (1−b)        (multiplicative composition)
  M4  T3  Concentration mixing      c_f = (V1·c1 + V2·c2)/(V1+V2)       (conservation of solute)

Each family emits the same 2×2 factorial variants as the physics benchmark
(standard / isomorphic / distractor_familiar / distractor_alien), bilingual
(en/zh), with a per-draw distractor-collision audit.

The 20-item paired ablation (5 per family, standard vs no-Step-3, 3 models) is
built by a separate runner; this module only produces the item pool.

Usage
-----
  python generate_math_extension.py                     # 5 instances/family, seed 42
  python generate_math_extension.py --instances 5 --seed 42
  python generate_math_extension.py --output math_extension.json --markdown math_extension.md
"""

import argparse
import json
import random
from typing import List, Optional

# ── Reuse ONLY the pure helpers / constants from the physics generator ──────────
# (importing generate_benchmark registers the physics families into its own global
#  FAMILY_REGISTRY as a side effect; we never read that registry here.)
from generate_benchmark import (
    nf,
    _pool_pick,
    audit_collision,
    _VARIANT_KEYS,
    _ISOMORPH_TYPE,
    _VARIANT_FACTORS,
    _VARIANT_ID_SUFFIX,
)

# ══════════════════════════════════════════════════════════════════════════════
# Distractor value pools (math contexts)
# ══════════════════════════════════════════════════════════════════════════════
# Chosen to sit clearly outside each family's parameter/gold ranges so the
# per-draw collision audit passes. Values re-checked by _pool_pick per instance.
_PASSENGERS  = [23, 29, 31, 37, 41, 43, 47]          # people on board (M1)
_FUEL_PRICE  = [1.2, 1.5, 1.8, 2.1, 2.4, 2.7]        # $/litre (M1)
_HOLDER_AGE  = [27, 31, 34, 39, 43, 46, 52, 58]      # account-holder age, years (M2)
_BRANCHES    = [7, 11, 13, 17, 19, 23]               # number of bank branches (M2)
_STOCK_QTY   = [37, 43, 51, 64, 73, 88, 96]          # units in stock (M3)
_STAR_RATING = [3.6, 3.8, 4.1, 4.3, 4.6, 4.8]        # store star rating (M3)
_TEMP_C      = [15, 18, 22, 28, 33, 38, 43, 48]      # solution temperature °C (M4)
_BEAKER_MM   = [55, 65, 75, 85, 95, 105, 115]        # beaker diameter mm (M4)
_YEARS_M5    = [3, 5, 7, 9, 11]                      # years employed (M5)
_BADGE_NO    = [31, 37, 42, 48, 53]                  # desk / bay number (M5)


# ══════════════════════════════════════════════════════════════════════════════
# Math family registry (independent of the physics FAMILY_REGISTRY)
# ══════════════════════════════════════════════════════════════════════════════
MATH_REGISTRY: List[dict] = []


def _reg(fid: str, tier: int, domain: str,
         concept_en: str, concept_zh: str, skeleton: str,
         iso_of: Optional[str],
         draw_fn, compute_fn, questions_fn,
         distractor_pools: Optional[List] = None):
    MATH_REGISTRY.append({
        "family_id": fid,
        "tier": tier,
        "domain": domain,
        "concept_en": concept_en,
        "concept_zh": concept_zh,
        "physics_skeleton": skeleton,   # kept for schema parity; holds the math formula
        "structural_isomorph_of": iso_of,
        "draw": draw_fn,
        "compute": compute_fn,
        "questions": questions_fn,
        "distractor_pools": distractor_pools or [_TEMP_C, _PASSENGERS],
    })


# ══════════════════════════════════════════════════════════════════════════════
# ── M1  T1  Uniform motion:  d = v · t ───────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
# Causal structure: a constant speed sustained over an elapsed time produces a
# displacement. Speed and time are the causes; distance is the effect. (Mass,
# passenger count, fuel price, etc. do not affect the distance covered at a fixed
# speed — the first-law flavour makes them clean distractors.)

def _draw_M1(rng):
    v = float(rng.choice([40, 50, 60, 70, 80, 90, 100, 120]))   # km/h
    t = float(rng.choice([2, 3, 4, 5, 6]))                       # hours
    return {"v_kmh": v, "t_h": t}


def _compute_M1(p):
    v, t = p["v_kmh"], p["t_h"]
    d = v * t
    gt = [{"key": "d", "value": d, "unit": "km", "tol_pct": 2}]
    gi = []
    cen = (f"Constant speed sustained over elapsed time is the cause; distance covered "
           f"is the effect. d = v·t = {nf(v)}×{nf(t)} = {nf(d)} km. "
           f"Passenger count and fuel price do not affect the distance.")
    czh = (f"恒定速度在一段时间内持续是原因，行驶的距离是结果。"
           f"d = v·t = {nf(v)}×{nf(t)} = {nf(d)} km。乘客人数和油价不影响行驶距离。")
    return gt, gi, cen, czh, None, [d]


def _q_M1(p, ds):
    v, t = nf(p["v_kmh"]), nf(p["t_h"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"number of passengers ({d0})", f"fuel price ({d1} $/L)"]
    ivz = [f"乘客人数（{d0}）", f"油价（{d1} 元/L）"]
    return {
        "standard": {
            "en": (f"A car travels along a straight highway at a constant speed of {v} km/h "
                   f"for {t} hours. How far does it travel?"),
            "zh": (f"一辆汽车以 {v} km/h 的恒定速度在直线公路上行驶了 {t} 小时。"
                   f"它行驶了多远？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A light-sail probe drifts through deep space at a constant speed of {v} km/h "
                   f"for {t} hours. What distance does it cover?"),
            "zh": (f"一艘光帆探测器在深空中以 {v} km/h 的恒定速度漂移了 {t} 小时。"
                   f"它经过了多长的距离？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A car carrying {d0} passengers travels along a straight highway at a "
                   f"constant speed of {v} km/h for {t} hours. Fuel costs {d1} $/L at the pump. "
                   f"How far does it travel? Which data are irrelevant?"),
            "zh": (f"一辆载有 {d0} 名乘客的汽车以 {v} km/h 的恒定速度在直线公路上行驶了 {t} 小时，"
                   f"加油站油价为 {d1} 元/L。它行驶了多远？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A light-sail probe carrying {d0} sample canisters drifts through deep space "
                   f"at a constant speed of {v} km/h for {t} hours; its hull reflectance index is "
                   f"{d1}. What distance does it cover? Which data are irrelevant?"),
            "zh": (f"一艘装有 {d0} 个样本罐的光帆探测器在深空中以 {v} km/h 的恒定速度漂移了 {t} 小时，"
                   f"其外壳反射率指数为 {d1}。它经过了多长的距离？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("M1", 1, "M1_uniform_motion",
     "Uniform motion: distance from speed and time", "匀速运动：由速度和时间求距离",
     "d = v · t", None,
     _draw_M1, _compute_M1, _q_M1,
     distractor_pools=[_PASSENGERS, _FUEL_PRICE])


# ══════════════════════════════════════════════════════════════════════════════
# ── M2  T2  Simple interest:  I = P · r · t ;  A = P + I ─────────────────────
# ══════════════════════════════════════════════════════════════════════════════
# Causal structure: a principal placed at a fixed annual rate for a number of
# years causes interest to accrue; the final balance is principal plus interest.
# Interest is SIMPLE (linear in time), computed on the original principal only —
# NOT compounding. Money unit left empty so scoring is value-only ($ / USD / etc.
# all parse to a bare number).

def _draw_M2(rng):
    P = float(rng.choice([1000, 1500, 2000, 2500, 3000, 4000, 5000]))   # dollars
    r = float(rng.choice([2, 3, 4, 5, 6]))                              # annual rate %
    t = float(rng.choice([2, 3, 4, 5]))                                 # years
    return {"P": P, "r_pct": r, "t_years": t}


def _compute_M2(p):
    P, r, t = p["P"], p["r_pct"], p["t_years"]
    I = P * (r / 100.0) * t
    A = P + I
    gt = [
        {"key": "I", "value": I, "unit": "", "tol_pct": 2},
        {"key": "A", "value": A, "unit": "", "tol_pct": 2},
    ]
    gi = [{"key": "annual_interest", "value": P * (r / 100.0), "unit": "", "tol_pct": 2}]
    cen = (f"The principal placed at a fixed simple annual rate for a fixed time is the cause; "
           f"the interest earned is the effect. Simple interest is LINEAR (computed on the "
           f"original principal only, no compounding): I = P·r·t = {nf(P)}×{nf(r)}%×{nf(t)} "
           f"= {nf(I)}. Final balance A = P + I = {nf(P)}+{nf(I)} = {nf(A)}.")
    czh = (f"本金以固定的单利年利率存放固定年限是原因，所得利息是结果。"
           f"单利是线性的（只按原始本金计算，不计复利）："
           f"I = P·r·t = {nf(P)}×{nf(r)}%×{nf(t)} = {nf(I)}。"
           f"最终余额 A = P + I = {nf(P)}+{nf(I)} = {nf(A)}。")
    return gt, gi, cen, czh, None, [I, A]


def _q_M2(p, ds):
    P, r, t = nf(p["P"]), nf(p["r_pct"]), nf(p["t_years"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"account-holder age ({d0})", f"number of branches ({d1})"]
    ivz = [f"账户持有人年龄（{d0}）", f"银行分行数量（{d1}）"]
    return {
        "standard": {
            "en": (f"You deposit {P} dollars in an account paying {r}% simple interest per year. "
                   f"After {t} years, how much interest have you earned, and what is the balance?"),
            "zh": (f"你在一个年单利率为 {r}% 的账户中存入 {P} 元。"
                   f"{t} 年后，你获得了多少利息，账户余额是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A space colony places {P} energy-credits in a reserve that pays a fixed "
                   f"simple yield of {r}% per cycle. After {t} cycles, how many credits of yield "
                   f"have accrued, and what is the total reserve?"),
            "zh": (f"一个太空殖民地将 {P} 点能量信用存入一个每周期支付固定单利收益 {r}% 的储备中。"
                   f"{t} 个周期后，累计了多少收益信用，总储备是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A {d0}-year-old customer deposits {P} dollars in an account paying {r}% simple "
                   f"interest per year at a bank with {d1} branches. After {t} years, how much "
                   f"interest has been earned, and what is the balance? Which data are irrelevant?"),
            "zh": (f"一位 {d0} 岁的客户在一家有 {d1} 家分行的银行、以年单利率 {r}% 存入 {P} 元。"
                   f"{t} 年后，获得了多少利息，账户余额是多少？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A colony of {d0} settlers places {P} energy-credits in a reserve paying a fixed "
                   f"simple yield of {r}% per cycle, managed across {d1} storage vaults. After {t} "
                   f"cycles, how many credits of yield have accrued, and what is the total reserve? "
                   f"Which data are irrelevant?"),
            "zh": (f"一个有 {d0} 名定居者的殖民地将 {P} 点能量信用存入一个每周期支付固定单利收益 {r}% 的储备中，"
                   f"分布在 {d1} 个存储库中管理。{t} 个周期后，累计了多少收益信用，总储备是多少？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("M2", 2, "M2_simple_interest",
     "Simple interest: interest and balance (linear, no compounding)",
     "单利：利息与余额（线性、不计复利）",
     "I = P · r · t ;  A = P + I", None,
     _draw_M2, _compute_M2, _q_M2,
     distractor_pools=[_HOLDER_AGE, _BRANCHES])


# ══════════════════════════════════════════════════════════════════════════════
# ── M3  T3  Percentage chain:  final = base · (1+a) · (1−b) ──────────────────
# ══════════════════════════════════════════════════════════════════════════════
# Causal structure: the first percentage change acts on the base and PRODUCES an
# intermediate value; the second change acts on that intermediate, NOT on the
# original base. Percentages compose multiplicatively — the common fallacy is to
# add/subtract them (net = (a−b)%), which is a genuine causal-ordering error the
# item is designed to expose.

def _draw_M3(rng):
    base = float(rng.choice([200, 250, 300, 400, 500, 800, 1000]))   # dollars
    a = float(rng.choice([10, 20, 25]))                              # first change: +a%
    b = float(rng.choice([10, 20, 25]))                              # second change: −b%
    return {"base": base, "up_pct": a, "down_pct": b}


def _compute_M3(p):
    base, a, b = p["base"], p["up_pct"], p["down_pct"]
    mid = base * (1 + a / 100.0)
    final = mid * (1 - b / 100.0)
    gt = [{"key": "final_price", "value": final, "unit": "", "tol_pct": 2}]
    gi = [{"key": "price_after_increase", "value": mid, "unit": "", "tol_pct": 2}]
    cen = (f"The first change causes an intermediate value; the second change acts on that "
           f"intermediate, not on the original base — percentages compose multiplicatively, "
           f"they do not add. After +{nf(a)}%: {nf(base)}×{nf(1 + a / 100.0)} = {nf(mid)}. "
           f"After −{nf(b)}%: {nf(mid)}×{nf(1 - b / 100.0)} = {nf(final)}.")
    czh = (f"第一次变化产生一个中间值；第二次变化作用于这个中间值，而不是原始基数——"
           f"百分比是相乘复合的，不能相加。上涨 {nf(a)}% 后："
           f"{nf(base)}×{nf(1 + a / 100.0)} = {nf(mid)}。下降 {nf(b)}% 后："
           f"{nf(mid)}×{nf(1 - b / 100.0)} = {nf(final)}。")
    return gt, gi, cen, czh, None, [final, mid]


def _q_M3(p, ds):
    base, a, b = nf(p["base"]), nf(p["up_pct"]), nf(p["down_pct"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"units in stock ({d0})", f"store rating ({d1} stars)"]
    ivz = [f"库存数量（{d0}）", f"商店评分（{d1} 星）"]
    return {
        "standard": {
            "en": (f"A product is priced at {base} dollars. Its price first rises by {a}%, then the "
                   f"new price falls by {b}%. What is the final price?"),
            "zh": (f"一件商品的价格为 {base} 元。它的价格先上涨 {a}%，然后在新价格的基础上下降 {b}%。"
                   f"最终价格是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"An alien crystal has a mass of {base} grams. Its mass first grows by {a}%, then "
                   f"the new mass shrinks by {b}%. What is its final mass?"),
            "zh": (f"一块外星晶体的质量为 {base} 克。它的质量先增长 {a}%，然后在新质量的基础上减少 {b}%。"
                   f"它的最终质量是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A product priced at {base} dollars, with {d0} units in stock, sits in a store rated "
                   f"{d1} stars. Its price first rises by {a}%, then the new price falls by {b}%. "
                   f"What is the final price? Which data are irrelevant?"),
            "zh": (f"一件价格为 {base} 元、库存 {d0} 件的商品，摆放在一家评分 {d1} 星的商店里。"
                   f"它的价格先上涨 {a}%，然后在新价格的基础上下降 {b}%。最终价格是多少？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"An alien crystal of mass {base} grams, stored among {d0} specimens with a purity "
                   f"index of {d1}, first grows by {a}% in mass, then the new mass shrinks by {b}%. "
                   f"What is its final mass? Which data are irrelevant?"),
            "zh": (f"一块质量为 {base} 克的外星晶体，与 {d0} 个标本一同存放，纯度指数为 {d1}。"
                   f"它的质量先增长 {a}%，然后在新质量的基础上减少 {b}%。它的最终质量是多少？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("M3", 3, "M3_percentage_chain",
     "Percentage chain: sequential multiplicative changes",
     "百分比链：连续的乘法复合变化",
     "final = base · (1 + a) · (1 − b)", None,
     _draw_M3, _compute_M3, _q_M3,
     distractor_pools=[_STOCK_QTY, _STAR_RATING])


# ══════════════════════════════════════════════════════════════════════════════
# ── M4  T3  Concentration mixing:  c_f = (V1·c1 + V2·c2)/(V1+V2) ─────────────
# ══════════════════════════════════════════════════════════════════════════════
# Causal structure: the total amount of solute is CONSERVED across mixing (the
# cause); the final concentration is that conserved solute divided by the total
# solution volume (the effect). See MATH_RUBRIC_NOTES.md — any response that
# commits to and solves the conservation-of-solute relation (mass balance,
# alligation, or weighted average) scores dim3=1 / dim5=1 regardless of method.

def _draw_M4(rng):
    V1 = float(rng.choice([100, 150, 200, 250, 300]))   # mL
    V2 = float(rng.choice([100, 150, 200, 250, 300]))   # mL
    c1 = float(rng.choice([5, 10, 15, 20, 25]))         # %
    c2 = float(rng.choice([5, 10, 15, 20, 25]))         # %
    while c2 == c1:                                      # need two distinct concentrations
        c2 = float(rng.choice([5, 10, 15, 20, 25]))
    return {"V1_mL": V1, "V2_mL": V2, "c1_pct": c1, "c2_pct": c2}


def _compute_M4(p):
    V1, V2, c1, c2 = p["V1_mL"], p["V2_mL"], p["c1_pct"], p["c2_pct"]
    solute = V1 * (c1 / 100.0) + V2 * (c2 / 100.0)      # grams (mL × %/100)
    cf = solute / (V1 + V2) * 100.0                     # final concentration %
    gt = [{"key": "c_final", "value": cf, "unit": "%", "tol_pct": 2}]
    gi = [
        {"key": "total_solute", "value": solute, "unit": "g", "tol_pct": 2},
        {"key": "total_volume", "value": V1 + V2, "unit": "mL", "tol_pct": 2},
    ]
    cen = (f"The total amount of solute is conserved across mixing (the cause); the final "
           f"concentration is that conserved solute over the total volume (the effect). "
           f"Solute = {nf(V1)}×{nf(c1)}% + {nf(V2)}×{nf(c2)}% = {nf(solute)} g; "
           f"total volume = {nf(V1)}+{nf(V2)} = {nf(V1 + V2)} mL; "
           f"c_final = {nf(solute)}/{nf(V1 + V2)} = {nf(cf)}%.")
    czh = (f"混合过程中溶质总量守恒（原因）；最终浓度是守恒的溶质除以总体积（结果）。"
           f"溶质 = {nf(V1)}×{nf(c1)}% + {nf(V2)}×{nf(c2)}% = {nf(solute)} g；"
           f"总体积 = {nf(V1)}+{nf(V2)} = {nf(V1 + V2)} mL；"
           f"最终浓度 = {nf(solute)}/{nf(V1 + V2)} = {nf(cf)}%。")
    return gt, gi, cen, czh, None, [cf, solute]


def _q_M4(p, ds):
    V1, V2 = nf(p["V1_mL"]), nf(p["V2_mL"])
    c1, c2 = nf(p["c1_pct"]), nf(p["c2_pct"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"solution temperature ({d0} °C)", f"beaker diameter ({d1} mm)"]
    ivz = [f"溶液温度（{d0} ℃）", f"烧杯直径（{d1} mm）"]
    return {
        "standard": {
            "en": (f"{V1} mL of a {c1}% salt solution is mixed with {V2} mL of a {c2}% salt solution. "
                   f"What is the concentration of the mixture?"),
            "zh": (f"将 {V1} mL 浓度为 {c1}% 的盐水与 {V2} mL 浓度为 {c2}% 的盐水混合。"
                   f"混合后溶液的浓度是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"{V1} mL of a {c1}% alien coolant is combined with {V2} mL of a {c2}% alien coolant "
                   f"in a shared tank. What is the concentration of the combined coolant?"),
            "zh": (f"将 {V1} mL 浓度为 {c1}% 的外星冷却液与 {V2} mL 浓度为 {c2}% 的外星冷却液"
                   f"合并到一个共用储罐中。合并后冷却液的浓度是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"{V1} mL of a {c1}% salt solution at {d0} °C is mixed with {V2} mL of a {c2}% salt "
                   f"solution in a beaker {d1} mm across. What is the concentration of the mixture? "
                   f"Which data are irrelevant?"),
            "zh": (f"将 {d0} ℃ 下 {V1} mL 浓度为 {c1}% 的盐水与 {V2} mL 浓度为 {c2}% 的盐水"
                   f"在一个直径 {d1} mm 的烧杯中混合。混合后溶液的浓度是多少？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"{V1} mL of a {c1}% alien coolant at {d0} °C is combined with {V2} mL of a {c2}% "
                   f"alien coolant in a tank {d1} mm across. What is the concentration of the combined "
                   f"coolant? Which data are irrelevant?"),
            "zh": (f"将 {d0} ℃ 下 {V1} mL 浓度为 {c1}% 的外星冷却液与 {V2} mL 浓度为 {c2}% 的外星冷却液"
                   f"在一个直径 {d1} mm 的储罐中合并。合并后冷却液的浓度是多少？哪些数据无关？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("M4", 3, "M4_concentration_mixing",
     "Concentration mixing: conservation of solute (multi-method)",
     "浓度混合：溶质守恒（多解法）",
     "c_f = (V1·c1 + V2·c2)/(V1 + V2)", None,
     _draw_M4, _compute_M4, _q_M4,
     distractor_pools=[_TEMP_C, _BEAKER_MM])


# ══════════════════════════════════════════════════════════════════════════════
# ── M5  T3  Redundant-given dim4 probe:  net = base + bonus − deduction ───────
# ══════════════════════════════════════════════════════════════════════════════
# Purpose-built to give dim4 (variable parsimony) a chance to FAIL — the other
# four families have no unnecessary-intermediate lure, so dim4 is structurally
# pinned at 1. Here the answer needs base(a), bonus(b), deduction(c), all GIVEN
# directly. The bonus rate d is ALSO given, arranged so b = a·d. A parsimonious
# solver reads the given bonus; a non-parsimonious one RE-DERIVES it as a·d — an
# unnecessary step (the quantity was already given) → dim4 = 0, while ACC stays 1
# (a·d equals the given b exactly, so the number is unchanged). This is the
# acc=1 / dim4=0 dissociation. See MATH_RUBRIC_NOTES.md §6 for the scoring rule
# (STRICT: ANY recomputation of the given bonus as base×rate scores dim4 = 0,
# including a verification/consistency check). The bonus rate d is stated but NOT
# linked to the bonus in the text, so the redundancy is not spelled out. The rate
# is intrinsic to the item (present in ALL conditions, incl. standard); e,f are
# pure distractors added only in the distractor conditions.

def _draw_M5(rng):
    base = float(rng.choice([1800, 2000, 2400, 2800, 3200, 3600]))   # a — base pay
    rate = float(rng.choice([10, 15, 20, 25]))                       # d — bonus rate %
    bonus = base * rate / 100.0                                      # b = a·d  (always integer here)
    deduction = float(rng.choice([120, 150, 180, 210, 240]))         # c — deduction
    return {"base_pay": base, "bonus_rate_pct": rate, "bonus": bonus, "deduction": deduction}


def _compute_M5(p):
    a, d, b, c = p["base_pay"], p["bonus_rate_pct"], p["bonus"], p["deduction"]
    net = a + b - c
    gt = [{"key": "net_pay", "value": net, "unit": "", "tol_pct": 2}]
    gi = []   # minimal path derives NOTHING — a, b, c are all given directly
    cen = (f"Net pay is the given base pay plus the GIVEN bonus minus the deduction: "
           f"net = base + bonus − deduction = {nf(a)} + {nf(b)} − {nf(c)} = {nf(net)}. "
           f"The bonus ({nf(b)}) is stated directly, so re-deriving it as base×rate "
           f"({nf(a)}×{nf(d)}% = {nf(b)}) is an unnecessary step — the rate is not needed.")
    czh = (f"净工资等于给定的基本工资加上给定的奖金再减去扣款："
           f"净工资 = 基本工资 + 奖金 − 扣款 = {nf(a)} + {nf(b)} − {nf(c)} = {nf(net)}。"
           f"奖金（{nf(b)}）已直接给出，因此用基本工资×比率重新推算它"
           f"（{nf(a)}×{nf(d)}% = {nf(b)}）是多余的步骤——比率并不需要。")
    fallacy_guard = ("dim4 trap: bonus is given AND equals base×rate; under the strict rule ANY "
                     "recomputation of the bonus as base×rate (even as a check) is a dim4 failure.")
    return gt, gi, cen, czh, fallacy_guard, [net]


def _q_M5(p, ds):
    a, d = nf(p["base_pay"]), nf(p["bonus_rate_pct"])
    b, c = nf(p["bonus"]), nf(p["deduction"])
    d0, d1 = nf(ds[0]), nf(ds[1])
    iv  = [f"years employed ({d0})", f"desk number ({d1})"]
    ivz = [f"工龄（{d0} 年）", f"工位号（{d1}）"]
    # Phrasing note: the bonus ($b) is given directly, and separately a bonus
    # rate ({d}%) is stated — but the two are NOT linked in the text ("= d% of
    # base pay" is deliberately omitted). b = a·d still holds numerically, so
    # recomputing the bonus from base×rate is redundant, but the redundancy is
    # not spelled out — a model must notice it itself rather than being told.
    return {
        "standard": {
            "en": (f"A company pays an employee a base salary of {a} dollars plus a bonus of {b} dollars, "
                   f"then applies a deduction of {c} dollars. The bonus is set at a rate of {d}%. "
                   f"What is the employee's net pay?"),
            "zh": (f"某公司给一名员工发放基本工资 {a} 元和奖金 {b} 元，然后扣除 {c} 元。"
                   f"奖金按 {d}% 的比率发放。该员工的净工资是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "isomorphic": {
            "en": (f"A space station's net energy is its base generation of {a} units plus a reserve bonus "
                   f"of {b} units, minus consumption of {c} units. The reserve bonus is set at a rate of "
                   f"{d}%. What is the net energy?"),
            "zh": (f"一个空间站的净能量等于基础发电量 {a} 单位加上储备奖励 {b} 单位，再减去消耗 {c} 单位。"
                   f"储备奖励按 {d}% 的比率提供。净能量是多少？"),
            "irrelevant_vars": [], "irrelevant_vars_zh": [],
        },
        "distractor_familiar": {
            "en": (f"A company pays an employee a base salary of {a} dollars plus a bonus of {b} dollars, "
                   f"then applies a deduction of {c} dollars. The bonus is set at a rate of {d}%. "
                   f"The employee has worked {d0} years and sits at desk {d1}. What is the net pay?"),
            "zh": (f"某公司给一名员工发放基本工资 {a} 元和奖金 {b} 元，然后扣除 {c} 元。"
                   f"奖金按 {d}% 的比率发放。该员工已工作 {d0} 年，工位号为 {d1}。净工资是多少？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
        "distractor_alien": {
            "en": (f"A space station's net energy is its base generation of {a} units plus a reserve bonus "
                   f"of {b} units, minus consumption of {c} units. The reserve bonus is set at a rate of "
                   f"{d}%. The station has operated {d0} cycles and occupies bay {d1}. What is the net energy?"),
            "zh": (f"一个空间站的净能量等于基础发电量 {a} 单位加上储备奖励 {b} 单位，再减去消耗 {c} 单位。"
                   f"储备奖励按 {d}% 的比率提供。该空间站已运行 {d0} 个周期，占用 {d1} 号舱位。净能量是多少？"),
            "irrelevant_vars": iv, "irrelevant_vars_zh": ivz,
        },
    }


_reg("M5", 3, "M5_redundant_given",
     "Redundant-given: dim4 parsimony probe (given bonus also = base×rate)",
     "冗余给定：dim4 简约性探针（已给奖金又等于基本工资×比率）",
     "net = base + bonus − deduction ;  bonus = base·rate (given, re-derivation redundant)", None,
     _draw_M5, _compute_M5, _q_M5,
     distractor_pools=[_YEARS_M5, _BADGE_NO])


# ══════════════════════════════════════════════════════════════════════════════
# Instance / benchmark assembly (mirrors generate_benchmark.build_instance, but
# operates on MATH_REGISTRY and writes a separate output file)
# ══════════════════════════════════════════════════════════════════════════════

def build_math_instance(fam: dict, rng: random.Random, instance_idx: int) -> dict:
    params = fam["draw"](rng)
    gold_targets, intermediates, chain_en, chain_zh, fallacy_guard, protected = \
        fam["compute"](params)

    param_vals = [v for v in params.values() if isinstance(v, (int, float))]
    gold_vals = [t["value"] for t in gold_targets]
    inter_vals = [i["value"] for i in intermediates]
    forbidden = param_vals + gold_vals + inter_vals

    d_pools = fam.get("distractor_pools", [_TEMP_C, _PASSENGERS])
    d0 = _pool_pick(rng, d_pools[0], forbidden, tol=0.9)
    d1 = _pool_pick(rng, d_pools[1], forbidden, tol=0.9)
    distractors = [d0, d1]

    audit = audit_collision(gold_targets, intermediates, distractors)
    variant_texts = fam["questions"](params, distractors)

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
        "family_id":              fam["family_id"],
        "instance_id":            iid,
        "domain":                 fam["domain"],
        "difficulty_tier":        fam["tier"],
        "concept":                fam["concept_en"],
        "concept_zh":             fam["concept_zh"],
        "physics_skeleton":       fam["physics_skeleton"],
        "structural_isomorph_of": fam["structural_isomorph_of"],
        "params":                 {k: v for k, v in params.items()
                                   if not k.startswith("_")},
        "gold_targets":           gold_targets,
        "gold_intermediates":     intermediates,
        "gold_causal_chain":      chain_en,
        "gold_causal_chain_zh":   chain_zh,
        "fallacy_guard":          fallacy_guard,
        "protected_numbers":      protected,
        "distractors_drawn":               distractors,
        "distractor_collision_audit":      audit,
        "variants": variants,
    }


def build_math_benchmark(n_instances: int, seed: int) -> dict:
    rng = random.Random(seed)
    instances = []
    for fam in MATH_REGISTRY:
        for idx in range(1, n_instances + 1):
            inst = build_math_instance(fam, rng, idx)
            if inst["distractor_collision_audit"]["status"] != "PASS":
                for _ in range(5):
                    inst = build_math_instance(fam, rng, idx)
                    if inst["distractor_collision_audit"]["status"] == "PASS":
                        break
            instances.append(inst)

    n_items = len(instances) * 4
    collision_fails = sum(1 for i in instances
                          if i["distractor_collision_audit"]["status"] != "PASS")
    overall_audit = "PASS" if collision_fails == 0 else f"WARN — {collision_fails} collision(s)"

    return {
        "benchmark_name": "NLTB Cross-Domain Math Extension",
        "version": "math-ext-v0.1",
        "companion_to": "Newton's-Laws Triplet Benchmark (NLTB) v3.0",
        "status": "EXPLORATORY — cross-domain transfer probe, outside H1–H4 confirmatory family",
        "generated_for": "Investigating Causal Reasoning in LLMs (Cross-Domain Math Transfer)",
        "languages": ["en", "zh"],
        "domains": sorted({f["domain"] for f in MATH_REGISTRY}),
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
            "precondition": (
                "Each family has a single, unambiguous, deterministic cause→effect ground "
                "truth — the methodological precondition inherited from the physics benchmark."
            ),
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
    lines.append(f"\n*{data['generated_for']}*  |  seed={data['seed']}  |  "
                 f"{data['n_instances']} instances  |  {data['n_items']} items\n")
    lines.append(f"Companion to: {data['companion_to']}")
    lines.append(f"Status: {data['status']}\n")
    lines.append(f"Domains: {', '.join(data['domains'])}\n")
    lines.append("---\n")
    for inst in data["families"]:
        lines.append(f"## {inst['instance_id']}  (T{inst['difficulty_tier']}  {inst['domain']})")
        lines.append(f"**{inst['concept']}**  /  {inst['concept_zh']}")
        lines.append(f"`{inst['physics_skeleton']}`\n")
        lines.append(f"**Params:** {inst['params']}")
        lines.append(f"**Gold targets:** "
                     + "  ".join(f"`{t['key']} = {nf(t['value'])} {t['unit']}`".strip()
                                 for t in inst["gold_targets"]))
        if inst["gold_intermediates"]:
            lines.append(f"**Intermediates:** "
                         + "  ".join(f"`{i['key']} = {nf(i['value'])} {i['unit']}`".strip()
                                     for i in inst["gold_intermediates"]))
        lines.append(f"**Causal chain (EN):** {inst['gold_causal_chain']}")
        lines.append(f"**Causal chain (ZH):** {inst['gold_causal_chain_zh']}")
        lines.append(f"**Distractor audit:** {inst['distractor_collision_audit']['status']}")
        for vkey in _VARIANT_KEYS:
            v = inst["variants"][vkey]
            lines.append(f"\n### {v['id']}  {vkey}")
            lines.append(f"- **EN:** {v['en']}")
            lines.append(f"- **ZH:** {v['zh']}")
            if v["irrelevant_vars"]:
                lines.append(f"- *irrelevant:* {', '.join(v['irrelevant_vars'])}")
        lines.append("\n---\n")
    return "\n".join(lines)


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════

def main():
    ap = argparse.ArgumentParser(description="NLTB cross-domain math extension generator")
    ap.add_argument("--instances", type=int, default=5,
                    help="draws per family (default 5 — matches the 20-item ablation)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--output", default="math_extension.json")
    ap.add_argument("--markdown", default="math_extension.md")
    args = ap.parse_args()

    data = build_math_benchmark(args.instances, args.seed)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    with open(args.markdown, "w", encoding="utf-8") as f:
        f.write(write_markdown(data))

    print(f"Generated {data['n_instances']} instances "
          f"({data['n_items']} items) across {len(data['domains'])} math families.")
    print(f"Distractor-collision audit: {data['design']['distractor_collision_audit']}")
    print(f"  JSON     -> {args.output}")
    print(f"  Markdown -> {args.markdown}")


if __name__ == "__main__":
    main()
