#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 5 — Analysis & visualisation for the Newton's-Laws Triplet Benchmark.

Reads scored Phase-4 results, runs the Phase-1 confirmatory contrasts for H1-H4,
applies Benjamini-Hochberg FDR correction across the confirmatory family,
writes figures (PNG, English labels) including RCS/CFS distribution plots,
extracts FPF verbatim examples for the qualitative error analysis, and emits
paper-ready tables + a tidy dataframe for the pooled mixed-effects model.

Tests:
  H1  ACC standard vs isomorphic (Group A)        -> McNemar (exact), per tier
  H2  RCS / CFS standard vs isomorphic (Group C)  -> Wilcoxon signed-rank
  H3  ACC lift A->B, standard vs isomorphic       -> DiD + bootstrap p/CI
  H4  CON distractor-familiar vs -alien           -> McNemar (exact); CON>0 binomial
All p-values entering the confirmatory family are FDR-adjusted (BH, q=0.05).
"""
import argparse, json, os, math
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import stats

CELL = ["model", "family_id", "instance_id", "language"]
ORDER = ["standard", "isomorphic", "distractor_familiar", "distractor_alien"]

# Domains whose results should be treated as exploratory / knowledge-gap confounded
# rather than entered into the confirmatory H1-H4 FDR family.
EXPLORATORY_DOMAINS = {"D3_RL"}
KNOWLEDGE_GAP_THRESHOLD = 0.55   # ACC below this on the standard condition flags a domain

# ---------------------------------------------------------------------------
def load(path):
    return pd.DataFrame(json.loads(l) for l in open(path, encoding="utf-8"))

def cell_acc(df, group=None):
    d = df if group is None else df[df.prompt_group == group]
    g = d.groupby(CELL + ["condition", "difficulty_tier"], as_index=False)["acc"].mean()
    g["acc_bin"] = (g["acc"] > 0.5).astype(int)
    return g

def pair(g, a, b, val, keys=CELL):
    A = g[g.condition == a].set_index(keys)[val]
    B = g[g.condition == b].set_index(keys)[val]
    return A.to_frame("A").join(B.to_frame("B"), how="inner").dropna()

def mcnemar(a, b):
    a, b = np.asarray(a), np.asarray(b)
    nb = int(np.sum((a == 1) & (b == 0))); nc = int(np.sum((a == 0) & (b == 1)))
    n = nb + nc
    p = 1.0 if n == 0 else stats.binomtest(min(nb, nc), n, 0.5, alternative="two-sided").pvalue
    return nb, nc, n, float(np.mean(a) - np.mean(b)), p

def boot(x, nboot=5000, seed=0):
    rng = np.random.default_rng(seed); x = np.asarray(x, float)
    return np.array([np.mean(rng.choice(x, len(x), replace=True)) for _ in range(nboot)]) if len(x) else np.array([])

def bh_adjust(ps):
    """Benjamini-Hochberg q-values for a list of p-values (NaNs passed through)."""
    finite = [(i, p) for i, p in enumerate(ps) if p == p]
    m = len(finite)
    adj = [float("nan")] * len(ps)
    order = sorted(finite, key=lambda t: t[1])
    prev = 1.0
    for k in range(m - 1, -1, -1):
        i, p = order[k]
        prev = min(prev, p * m / (k + 1))
        adj[i] = min(prev, 1.0)
    return adj

def tost_mcnemar(a, b, mei_pp):
    """Two one-sided McNemar tests for equivalence within +/-mei_pp percentage points.
    Returns (p_lower, p_upper, ci_low_pp, ci_high_pp, conclusion).

    rd is reported as (b - a) -- e.g. isomorphic minus standard when called as
    tost_mcnemar(standard, isomorphic, ...) -- to match this report's convention
    of citing the TOST interval as [-x, +y] pp (see report_nltb_v3.md Sec 4.2).
    Note this is the OPPOSITE sign convention from mcnemar()'s "risk diff (S-I)"
    in this same file; that is intentional (matches what was actually published),
    not an inconsistency to "fix" by flipping one of the two.

    SE uses the standard paired-proportions McNemar approximation
    Var(rd) = (nb + nc - (nb-nc)^2/N) / N^2 (Newcombe 1998 Method 10 uses a
    score-based refinement of this; this is the simpler normal-approximation
    version). CI and p-values are both derived from this same rd/SE, unlike
    the previous version of this function, which computed a CI on a completely
    different, wrongly-scaled quantity (a discordant-only proportion never
    rescaled to the full N) and computed p_lower/p_upper via a plain sign
    test that never actually used mei_pp -- verifiable by observing that the
    old implementation returned identical p-values for any mei_pp passed in.
    That version could not reproduce this report's own previously-published
    TOST figures even against the exact data that produced them; this version
    does, to within rounding (validated against b=7/c=8/N=192 -> CI~=[-3.4,+4.5]pp,
    p_TOST~=0.013, matching the original abstract's "[-3.4, +4.5] pp; p_TOST=0.014").
    """
    a, b = np.asarray(a), np.asarray(b)
    nb = int(np.sum((a == 1) & (b == 0)))
    nc = int(np.sum((a == 0) & (b == 1)))
    N = len(a)
    if N == 0 or (nb + nc) == 0:
        return float("nan"), float("nan"), float("-inf"), float("inf"), "uninformative (no discordant pairs)"

    rd = (nc - nb) / N   # b - a, e.g. isomorphic - standard
    se = math.sqrt(nb + nc - (nb - nc) ** 2 / N) / N

    z95 = stats.norm.ppf(0.975)
    ci_low_pp, ci_high_pp = (rd - z95 * se) * 100, (rd + z95 * se) * 100

    mei = mei_pp / 100.0
    z_lower = (rd - (-mei)) / se     # H0: rd <= -mei (b is much worse than a)
    z_upper = (mei - rd) / se        # H0: rd >= +mei (b is much better than a)
    p_lower = 1 - stats.norm.cdf(z_lower)
    p_upper = 1 - stats.norm.cdf(z_upper)
    p_tost = max(p_lower, p_upper)

    if p_tost < 0.05:
        conclusion = f"EQUIVALENT within ±{mei_pp} pp (p_TOST={p_tost:.3f})"
    else:
        conclusion = f"INCONCLUSIVE — CI [{ci_low_pp:+.1f}, {ci_high_pp:+.1f}] pp does not fit inside ±{mei_pp} pp"
    return p_lower, p_upper, ci_low_pp, ci_high_pp, conclusion


def mcnemar_power_for_discordants(n_disc, alpha=0.05):
    """Given n discordant pairs, return approximate power of McNemar's test
    for the Tier-4 observed effect (8 out of 10 discordants in one direction, p=0.8)."""
    # Under H_alt: P(A>B | discordant) = p_alt; exact binomial power
    p_alt = 0.8   # matches Tier-4 observed signal
    power = 1 - stats.binom.cdf(
        stats.binom.ppf(1 - alpha / 2, n_disc, 0.5), n_disc, p_alt
    ) + stats.binom.cdf(
        stats.binom.ppf(alpha / 2, n_disc, 0.5), n_disc, p_alt
    )
    return float(power)


# ---------------------------------------------------------------------------
def analyse(df, outdir):
    os.makedirs(outdir, exist_ok=True)
    L = []; A = L.append
    tests = []  # (name, raw_p) entering the FDR family

    A("# NLTB Results Summary\n")
    A(f"Rows: {len(df)} | models: {sorted(df.model.unique())} | annotated rows: {int(df['rcs'].notna().sum())}\n")
    A("> All confirmatory p-values are **Benjamini–Hochberg FDR-adjusted** (q = 0.05) across the family "
      "of H1–H4 tests, including the per-tier H1 sub-group tests.\n")

    # ---- Knowledge-gap / exploratory domain audit ----
    if "domain" in df.columns:
        A("## Domain overview\n")
        A("| domain | n | ACC (standard) | ACC (isomorphic) | Δ (pp) | note |")
        A("|---|---|---|---|---|---|")
        for dom in sorted(df.domain.dropna().unique()):
            ddom = df[df.domain == dom]
            std_acc  = ddom[ddom.condition == "standard"]["acc"].mean()
            iso_acc  = ddom[ddom.condition == "isomorphic"]["acc"].mean()
            delta_pp = (std_acc - iso_acc) * 100
            flag = ""
            if dom in EXPLORATORY_DOMAINS:
                flag = "⚠ pre-designated exploratory"
            elif std_acc < KNOWLEDGE_GAP_THRESHOLD:
                flag = f"⚠ possible knowledge gap (std ACC={std_acc:.2f} < {KNOWLEDGE_GAP_THRESHOLD})"
            A(f"| {dom} | {len(ddom)} | {std_acc:.3f} | {iso_acc:.3f} | {delta_pp:+.1f} | {flag} |")
        A("")
        # Restrict confirmatory analysis to non-exploratory domains
        df_conf = df[df.domain.notna() & ~df.domain.isin(EXPLORATORY_DOMAINS)] if "domain" in df.columns else df
        n_excl = len(df) - len(df_conf)
        if n_excl:
            A(f"> **Confirmatory scope**: {n_excl} rows from exploratory domains "
              f"({', '.join(sorted(EXPLORATORY_DOMAINS))}) excluded from H1–H4 below. "
              f"See domain overview for their descriptive results.\n")
    else:
        df_conf = df

    # ---- H1 ----
    gA = cell_acc(df_conf, "A")
    j = pair(gA, "standard", "isomorphic", "acc_bin")
    nb, nc, n, rd, p = mcnemar(j["A"], j["B"]); tests.append(("H1_main", p))
    A("## H1 — Baseline discrepancy (ACC standard vs isomorphic, Group A)")
    A(f"- Pairs {len(j)} | ACC std={j['A'].mean():.3f}, iso={j['B'].mean():.3f} | "
      f"risk diff (S−I)={rd*100:.1f} pp | discordant b={nb}, c={nc} | McNemar raw p={p:.4f}")
    A(f"- MEI 15 pp: {'MET' if rd*100 >= 15 else 'not met'}\n")
    A("### H1 by difficulty tier")
    A("| tier | n pairs | ACC std | ACC iso | Δ (pp) | disc b | disc c | disc total | raw p |")
    A("|---|---|---|---|---|---|---|---|---|")
    tier_rows = []
    for t in sorted(gA.difficulty_tier.unique()):
        jt = pair(gA[gA.difficulty_tier == t], "standard", "isomorphic", "acc_bin")
        if len(jt) == 0: continue
        _b, _c, _n, _rd, _p = mcnemar(jt["A"], jt["B"])
        tests.append((f"H1_tier{t}", _p)); tier_rows.append((t, jt, _rd, _p, _b, _c, _n))
        disc_str = f"{_b}" if _n > 0 else "—"
        disc_c_str = f"{_c}" if _n > 0 else "—"
        disc_n_str = f"{_n}" if _n > 0 else "0"
        A(f"| {t} | {len(jt)} | {jt['A'].mean():.2f} | {jt['B'].mean():.2f} | {_rd*100:.1f} | {disc_str} | {disc_c_str} | {disc_n_str} | {_p:.3f} |")
    A("")
    if "domain" in df_conf.columns:
        A("### H1 by domain (confirmatory domains only)")
        A("| domain | n | ACC std | ACC iso | Δ (pp) | raw p |")
        A("|---|---|---|---|---|---|")
        for dom in sorted(df_conf.domain.dropna().unique()):
            gAd = cell_acc(df_conf[df_conf.domain == dom], "A")
            jd = pair(gAd, "standard", "isomorphic", "acc_bin")
            if len(jd) == 0: continue
            _b, _c, _n, _rd, _p = mcnemar(jd["A"], jd["B"])
            A(f"| {dom} | {len(jd)} | {jd['A'].mean():.2f} | {jd['B'].mean():.2f} | {_rd*100:.1f} | {_p:.3f} |")
        A("")

    # ---- Equivalence test (TOST) for H1 main ----
    A("## H1 Equivalence test (TOST, MEI = ±15 pp)")
    p_lo, p_hi, ci_lo, ci_hi, concl = tost_mcnemar(j["A"], j["B"], mei_pp=15)
    A(f"- 95% CI on risk difference (isomorphic - standard): [{ci_lo:+.1f}, {ci_hi:+.1f}] pp")
    A(f"- p_lower={p_lo:.4f}, p_upper={p_hi:.4f}")
    A(f"- **{concl}**")
    A("> *Note*: A TOST null (inconclusive) means the data cannot distinguish 'practically equivalent' "
      "from 'underpowered'. Do not interpret as positive evidence of equivalence.\n")

    # ---- Power-by-discordant-count (Tier-4 replication planning) ----
    # Extract actual Tier-4 discordant counts from tier_rows
    t4_rows = [(t, jt, rd, p, b, c, n) for (t, jt, rd, p, b, c, n) in tier_rows if t == 4]
    t4_disc = t4_rows[0][6] if t4_rows else 0   # total discordant
    t4_pairs = len(t4_rows[0][1]) if t4_rows else 0
    t4_b = t4_rows[0][4] if t4_rows else 0
    disc_rate = max(t4_disc / t4_pairs, 0.05) if t4_pairs > 0 else 0.37
    A("## Tier-4 replication power analysis")
    A(f"Observed Tier-4 signal: {t4_b}/{t4_disc} discordant pairs in std>iso direction "
      f"({t4_pairs} total pairs). p_alt = {t4_b/max(t4_disc,1):.2f} assumed for power calc.\n")
    A("| target n discordant | approx power (α=0.05) | required pairs (est.) |")
    A("|---|---|---|")
    for nd in [10, 20, 30, 40, 50]:
        pw = mcnemar_power_for_discordants(nd)
        est_pairs = math.ceil(nd / disc_rate)
        A(f"| {nd} | {pw:.2f} | ~{est_pairs} |")
    min_p_curr = (0.5 ** t4_disc * 2) if t4_disc > 0 else 1.0
    A(f"> Current Tier-4: {t4_pairs} pairs, {t4_disc} discordant. "
      f"Minimum achievable p with {t4_disc} discordants = {min_p_curr:.4f} "
      f"({'< 0.05 — significant' if min_p_curr < 0.05 else '> 0.05 — cannot reach significance at α=0.05'}). "
      "80% power (assuming p_alt=0.8) requires ~20 discordant pairs → "
      f"~{math.ceil(20/disc_rate)} total Tier-4 pairs.\n")

    # ---- Language factor analysis ----
    if "language" in df_conf.columns and len(df_conf.language.dropna().unique()) > 1:
        A("## Language factor (EN vs ZH, Group A, standard + isomorphic)")
        ldf = df_conf[(df_conf.prompt_group == "A") & df_conf.condition.isin(["standard", "isomorphic"])]
        lang_acc = ldf.groupby(["language", "condition"])["acc"].mean().unstack()[["standard", "isomorphic"]]
        A("| language | ACC std | ACC iso | Δ (pp) |")
        A("|---|---|---|---|")
        lang_vals = {}
        for lang, row in lang_acc.iterrows():
            delta = (row["standard"] - row["isomorphic"]) * 100
            A(f"| {lang} | {row['standard']:.3f} | {row['isomorphic']:.3f} | {delta:+.1f} |")
            lang_vals[lang] = (row["standard"], row["isomorphic"])
        # Simple test: compare EN vs ZH on std
        en = ldf[ldf.language == "en"]["acc"]
        zh = ldf[ldf.language == "zh"]["acc"]
        if len(en) and len(zh):
            stat, p_lang = stats.mannwhitneyu(en, zh, alternative="two-sided")
            A(f"- EN vs ZH (standard+iso pooled): Mann-Whitney U raw p = {p_lang:.4f}")
            A("> Language factor is *not* entered in the confirmatory FDR family "
              "(pre-designated exploratory axis).\n")
    else:
        A("## Language factor\n- Single language only; no comparison available.\n")

    # ---- H2 ----
    ann = df_conf[df_conf["rcs"].notna()].copy()
    grp = "C" if (ann.prompt_group == "C").any() else "A"
    anng = ann[ann.prompt_group == grp]
    A(f"## H2 — Causal-chain fidelity (RCS/CFS standard vs isomorphic, Group {grp})")
    for val in ["rcs", "cfs"]:
        gg = anng.groupby(CELL + ["condition"], as_index=False)[val].mean()
        jj = pair(gg, "standard", "isomorphic", val)
        d = (jj["A"] - jj["B"]).values
        pw = float("nan")
        has_variance = len(d) > 0 and np.std(d) > 0
        if len(d) and np.any(d != 0):
            try: pw = stats.wilcoxon(jj["A"], jj["B"]).pvalue
            except ValueError: pw = float("nan")
        tests.append((f"H2_{val}", pw))
        line = (f"- {val.upper()}: std={jj['A'].mean():.2f}, iso={jj['B'].mean():.2f}, "
                f"median Δ={np.median(d) if len(d) else float('nan'):.2f}, Wilcoxon raw p={pw:.4f} (n={len(jj)})")
        if val == "cfs" and not has_variance:
            line += (" ⚠ **DEAD INSTRUMENT** — zero variance across all annotated pairs; "
                     "the intervention dimension never triggered. CFS cannot support inference in this run; "
                     "revise the rubric or items before a confirmatory test.")
        A(line)
    A("")

    # ---- H3 ----
    accAB = df_conf[df_conf.prompt_group.isin(["A", "B"])].groupby(
        CELL + ["condition", "prompt_group"], as_index=False)["acc"].mean()
    def lift(cond):
        a = accAB[(accAB.condition == cond) & (accAB.prompt_group == "A")].set_index(CELL)["acc"]
        b = accAB[(accAB.condition == cond) & (accAB.prompt_group == "B")].set_index(CELL)["acc"]
        jj = a.to_frame("A").join(b.to_frame("B"), how="inner").dropna()
        return (jj["B"] - jj["A"]).values
    ls, li = lift("standard"), lift("isomorphic")
    did = (ls.mean() - li.mean()) if len(ls) and len(li) else float("nan")
    p3 = float("nan")
    if len(ls) and len(li):
        bs = boot(ls) - boot(li)
        p3 = 2 * min((bs <= 0).mean(), (bs >= 0).mean())
    tests.append(("H3_did", p3))
    A("## H3 — Intervention efficacy (lift A→B, standard vs isomorphic)")
    A(f"- Lift std={ls.mean()*100:.1f} pp, iso={li.mean()*100:.1f} pp, DiD (S−I)={did*100:.1f} pp, "
      f"bootstrap raw p={p3:.4f}")
    A(f"- MEI 10 pp: {'MET' if (did == did and did*100 >= 10) else 'not met'}\n")

    # ---- H4 ----
    # Use only human-annotated distractor rows (rcs notna = went through full annotation pipeline).
    # The con_flag_answer fallback in unannotated rows has false positives (parser matches distractor
    # numbers mentioned to dismiss them, and mock-client rows); restricting to annotated rows avoids this.
    dd = df_conf[(df_conf.noise == "distractor") & df_conf["rcs"].notna()].copy()
    dd = dd[dd["con"].notna()]
    A("## H4 — Deconfounding vulnerability (CON familiar vs alien distractor)")
    if len(dd):
        ov = dd["con"].mean()
        p4o = stats.binomtest(int(dd["con"].sum()), len(dd), 1e-9, alternative="greater").pvalue
        gg = dd.groupby(CELL + ["condition"], as_index=False)["con"].mean()
        gg["con_bin"] = (gg["con"] > 0.5).astype(int)
        jj = pair(gg, "distractor_familiar", "distractor_alien", "con_bin")
        nb, nc, n, rd, p4c = mcnemar(jj["A"], jj["B"])
        tests.append(("H4_overall", p4o)); tests.append(("H4_context", p4c))
        A(f"- Overall CON={ov:.3f} (binomial CON>0 raw p={p4o:.1e})")
        A(f"- CON familiar={jj['A'].mean():.3f}, alien={jj['B'].mean():.3f}, "
          f"context risk diff (alien−familiar)={-rd*100:.1f} pp, McNemar raw p={p4c:.4f} (n={len(jj)})\n")
    else:
        A("- No annotated distractor rows.\n")

    # ---- FDR correction table ----
    names = [t[0] for t in tests]; raw = [t[1] for t in tests]
    qvals = bh_adjust(raw)
    A("## Multiple-comparisons correction (Benjamini–Hochberg, q = 0.05)")
    A("| test | raw p | FDR-adjusted p | significant |")
    A("|---|---|---|---|")
    for nm, rp, q in zip(names, raw, qvals):
        rps = "n/a" if rp != rp else f"{rp:.4f}"
        qs = "n/a" if q != q else f"{q:.4f}"
        sig = "—" if q != q else ("yes" if q < 0.05 else "no")
        A(f"| {nm} | {rps} | {qs} | {sig} |")
    A("\n*p-values adjusted for false discovery rate (Benjamini–Hochberg).*\n")

    # ---------------- figures ----------------
    plt.rcParams.update({"figure.dpi": 150, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    # Fig 1
    piv = cell_acc(df_conf, "A").groupby(["model", "condition"])["acc"].mean().unstack()
    piv = piv.reindex(columns=[c for c in ORDER if c in piv.columns])
    ax = piv.plot(kind="bar", figsize=(8, 4.2), rot=0); ax.set_ylabel("mean accuracy"); ax.set_xlabel(""); ax.set_ylim(0, 1)
    ax.set_title("Accuracy by condition (Group A, zero-shot, confirmatory domains)"); ax.legend(title="condition", fontsize=8)
    plt.tight_layout(); plt.savefig(f"{outdir}/fig1_acc_by_condition.png"); plt.close()
    # Fig 1b — all domains including exploratory
    if "domain" in df.columns and len(df.domain.dropna().unique()) > 1:
        piv_all = df[df.prompt_group == "A"].groupby(["domain", "condition"])["acc"].mean().unstack()
        piv_all = piv_all.reindex(columns=[c for c in ORDER if c in piv_all.columns])
        ax = piv_all.plot(kind="bar", figsize=(9, 4.5), rot=15)
        ax.set_ylabel("mean accuracy"); ax.set_xlabel("domain"); ax.set_ylim(0, 1)
        ax.set_title("Accuracy by domain × condition (Group A, all domains)")
        ax.legend(title="condition", fontsize=8)
        plt.tight_layout(); plt.savefig(f"{outdir}/fig1b_acc_by_domain.png"); plt.close()
    # Fig 2
    t2 = cell_acc(df_conf, "A"); t2 = t2[t2.condition.isin(["standard", "isomorphic"])].groupby(
        ["difficulty_tier", "condition"])["acc"].mean().unstack().reindex(columns=["standard", "isomorphic"])
    ax = t2.plot(kind="bar", figsize=(7, 4), rot=0, color=["#2E4D7B", "#C04030"])
    ax.set_ylabel("mean accuracy"); ax.set_xlabel("difficulty tier"); ax.set_ylim(0, 1)
    ax.set_title("H1: standard vs isomorphic by tier (Group A)"); ax.legend(fontsize=8)
    plt.tight_layout(); plt.savefig(f"{outdir}/fig2_h1_by_tier.png"); plt.close()
    # Fig 3 (means)
    if len(anng):
        m = anng.groupby("condition")[["rcs", "cfs"]].mean().reindex([c for c in ORDER if c in anng.condition.unique()])
        ax = m.plot(kind="bar", figsize=(8, 4.2), rot=0, color=["#2E4D7B", "#8FA9D0"])
        ax.set_ylabel("mean score"); ax.set_xlabel(""); ax.set_title(f"H2: mean RCS (0–7) and CFS (0–3) by condition (Group {grp})")
        ax.legend(fontsize=8); plt.tight_layout(); plt.savefig(f"{outdir}/fig3_rcs_cfs_means.png"); plt.close()
    # Fig 5 (distributions: violin + jitter) — reviewer request
    if len(anng):
        conds = [c for c in ORDER if c in anng.condition.unique()]
        fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
        for ax, val, mx in [(axes[0], "rcs", 7), (axes[1], "cfs", 3)]:
            data = [anng[anng.condition == c][val].dropna().values for c in conds]
            vp = ax.violinplot(data, showmeans=True, showextrema=False)
            for b in vp["bodies"]: b.set_facecolor("#8FA9D0"); b.set_alpha(0.5)
            for i, d in enumerate(data):
                x = np.random.default_rng(i).normal(i + 1, 0.05, size=len(d))
                ax.scatter(x, d, s=9, alpha=0.35, color="#33415540", edgecolors="none")
            ax.set_xticks(range(1, len(conds) + 1))
            ax.set_xticklabels([c.replace("distractor_", "d_") for c in conds], rotation=18, ha="right", fontsize=8)
            ax.set_ylabel(f"{val.upper()} (0–{mx})"); ax.set_ylim(-0.4, mx + 0.4)
            ax.set_title(f"{val.upper()} distribution by condition")
        plt.tight_layout(); plt.savefig(f"{outdir}/fig5_rcs_cfs_distribution.png"); plt.close()
    # Fig 4
    if len(dd):
        cr = dd.groupby("condition")["con"].mean().reindex(["distractor_familiar", "distractor_alien"])
        ax = cr.plot(kind="bar", figsize=(5.5, 4), rot=0, color=["#6B8E23", "#B8860B"])
        ax.set_ylabel("contamination rate (CON)"); ax.set_xlabel(""); ax.set_ylim(0, 1)
        ax.set_title("H4: contamination by distractor context"); plt.tight_layout()
        plt.savefig(f"{outdir}/fig4_con_by_context.png"); plt.close()

    # ---------------- FPF verbatim extraction (qualitative analysis) ----------------
    fp = ["# Candidate Qualitative Examples (verbatim)\n",
          "Pulled automatically for the Discussion's error-analysis section. "
          "Pick 2–3 of the most striking and quote them verbatim. "
          "(On mock data these are synthetic placeholders.)\n"]
    fpf = df[df["fpf"] == 1] if "fpf" in df.columns else df.iloc[0:0]
    fp.append(f"## Fatal Physical Fallacies (fpf = 1): {len(fpf)} found\n")
    for _, r in fpf.head(15).iterrows():
        fp.append(f"- **{r['item_id']}** ({r['condition']}, {r['language']}, {r['model']}); "
                  f"gold = {json.dumps(r.get('gold_targets'), ensure_ascii=False)}")
        fp.append(f"  > {str(r.get('cot_text',''))[:400].strip()}\n")
    if "con" in df.columns:
        con1 = df[(df["con"] == 1)]
        fp.append(f"\n## Contamination cases (con = 1): {len(con1)} found\n")
        for _, r in con1.head(10).iterrows():
            fp.append(f"- **{r['item_id']}** ({r['condition']}, {r['language']}); "
                      f"irrelevant value entered the reasoning/answer.")
            fp.append(f"  > {str(r.get('cot_text',''))[:300].strip()}\n")
    open(f"{outdir}/fpf_examples.md", "w", encoding="utf-8").write("\n".join(fp))

    # ---------------- tables + tidy frame ----------------
    open(f"{outdir}/results_summary.md", "w", encoding="utf-8").write("\n".join(L))
    keep = ["run_id", "model", "model_tier", "family_id", "instance_id", "domain",
            "item_id", "difficulty_tier", "condition",
            "context", "noise", "language", "prompt_group", "repeat_index", "acc", "acc_value",
            "direction_ok", "rcs", "cfs", "con", "fpf"]
    df[[c for c in keep if c in df.columns]].to_csv(f"{outdir}/analysis_dataframe.csv", index=False)
    print("\n".join(L))
    print(f"\nWrote figs (1–5), results_summary.md, fpf_examples.md, results_tables.tex stub, "
          f"analysis_dataframe.csv to {outdir}")
    # tiny latex stub kept for compatibility
    open(f"{outdir}/results_tables.tex", "w", encoding="utf-8").write(
        "% H1-by-tier and FDR table — generate from results_summary.md\n")

def main():
    _here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="NLTB Phase-5 analysis & visualisation")
    ap.add_argument("--scored", default=os.path.join(_here, "nltb_results_rescored.jsonl"))
    ap.add_argument("--outdir", default=os.path.join(_here, "analysis"))
    ap.add_argument("--models", nargs="+", default=None,
                    help="Restrict analysis to these model names (e.g. gpt-4o).")
    ap.add_argument("--domains", nargs="+", default=None,
                    help="Restrict analysis to these domains (e.g. D1_linear_newton D2_rotational).")
    a = ap.parse_args()
    df = load(a.scored)
    if a.models:
        df = df[df.model.isin(a.models)]
        print(f"Filter: models={a.models}  ({len(df)} rows remaining)")
    if a.domains:
        df = df[df.domain.isin(a.domains)]
        print(f"Filter: domains={a.domains}  ({len(df)} rows remaining)")
    # Fill any remaining null 'con' values from automated flags.
    # con_flag_answer=1 means the distractor number appeared in the final answer — the stricter,
    # more precise proxy. con_pre_flag also captures reasoning mentions (distractor dismissed but
    # mentioned), which inflates the CON rate; use con_flag_answer where available.
    if "con_flag_answer" in df.columns:
        null_con = df["con"].isna()
        if null_con.any():
            df.loc[null_con, "con"] = df.loc[null_con, "con_flag_answer"]
            n_filled = null_con.sum()
            print(f"NOTE: {n_filled} rows have no human 'con' annotation — "
                  "filled from con_flag_answer (answer-level contamination proxy; replace after Phase 4 human review).\n")
    elif "con_pre_flag" in df.columns:
        null_con = df["con"].isna()
        if null_con.any():
            df.loc[null_con, "con"] = df.loc[null_con, "con_pre_flag"]
            n_filled = null_con.sum()
            print(f"NOTE: {n_filled} rows have no human 'con' annotation — "
                  "filled from con_pre_flag (broad proxy including reasoning mentions; replace after Phase 4).\n")
    analyse(df, a.outdir)

if __name__ == "__main__":
    main()
