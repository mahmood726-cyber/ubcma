"""Render manuscript.md and supplement.md from the *_source.md files. Every result in the text comes
from a {{...}} expression that reads a saved result file. Usage: python -B paper_build.py"""
import hashlib, json, re, sys
from functools import lru_cache
from pathlib import Path
import numpy as np, pandas as pd

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from references import R  # noqa: E402

CODE = HERE.parent
PAPER = CODE.parent
RES = CODE / "results"
REF = RES / "referee"
T2 = RES / "tables2"
AS, RE = "adaptshrink_auto", "reml_hksj"


@lru_cache(None)
def csv(p):
    d = pd.read_csv(p)
    if "level" in d:
        d["level"] = d.level.astype(str)
    return d


@lru_cache(None)
def js(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def one(d, **kw):
    for k, v in kw.items():
        d = d[d[k] == v]
    assert len(d) == 1, (kw, len(d))
    return d.iloc[0]


# ---------------------------------------------------------------- formats
def _f(x, k):
    s = f"{x:.{k}f}"
    return s[1:] if s.startswith("-") and float(s) == 0 else s


def f1(x): return _f(x, 1)
def f2(x): return _f(x, 2)
def f3(x): return _f(x, 3)
def f4(x): return _f(x, 4)
def pc(x): return _f(100 * x, 1)
def n(x): return f"{int(round(x)):,}"
def sg1(x): return f"{x:+.1f}"
def sg3(x): return f"{x:+.3f}"


# ---------------------------------------------------------------- values
def P(est, col, gen="amended", set="all"):
    return one(csv(REF / "performance.csv"), gen=gen, set=set, estimator=est)[col]


def PR(a, b, col, gen="amended", set="all"):
    return one(csv(REF / "paired.csv"), gen=gen, set=set, first=a, second=b)[col]


def B(method, col, bench="test_matched", gen="amended"):
    return one(csv(REF / "benchmarks.csv"), gen=gen, method=method, benchmark=bench)[col]


def S(stratum, level, est, col, gen="amended"):
    return one(csv(REF / "strata.csv"), gen=gen, stratum=stratum, level=str(level), estimator=est)[col]


def C(col, method=AS):
    return one(csv(REF / "dev_constants.csv"), method=method)[col]


def BR(method, col, set="all"):
    return one(csv(REF / "broken.csv"), method=method, set=set)[col]


def DG(set, col):
    return one(csv(REF / "broken_diagnosis.csv"), set=set)[col]


def SN(c, col="rmse"):
    d = csv(REF / "shrink_sensitivity.csv")
    return one(d.assign(c=d.c.round(2)), c=c)[col]


def W(other, col, gen="amended"):
    d = csv(T2 / f"{gen}_paired.csv")
    return one(d, stratum="all", ref=AS, other=other)[col]


def SC(other, measure, col, gen="amended"):
    return one(csv(T2 / f"{gen}_scenario_counts.csv"), ref=AS, other=other, measure=measure)[col]


def INFO(key, gen="amended"):
    return js(T2 / f"{gen}_info.json")[key]


def MG(method, key="logor"):
    return js(RES / "magnesium_corrected.json")["estimates"][method][key]


def MGM(key):
    return js(RES / "magnesium_corrected.json")["meta"][key]


def FF(method):
    return one(csv(REF / "failures_as_failures.csv"), method=method).cov_fail


def CPF(col):
    d = csv(REF / "copas_reps.csv")
    bad = int((d.converged != 1).sum())
    return {"datasets": len(d), "failed": bad}[col]


MISSING_HASHED = []  # files whose hash could only be copied from the committed supplement


def SHA(rel):
    f = PAPER / rel
    if f.exists():
        return hashlib.sha256(f.read_bytes()).hexdigest()
    # File absent from the repository (e.g. RULES_17dec.md): reuse the hash already recorded in the committed
    # supplement so the rest of the render can be checked. This is NOT a verification of that file.
    m = re.search(re.escape("`" + Path(rel).name + "`") + r".{0,200}?`([0-9a-f]{64})`", (PAPER / "supplement.md").read_text(encoding="utf-8"), re.S)
    if not m:
        raise FileNotFoundError(f"{rel} is absent and no recorded hash was found in supplement.md")
    MISSING_HASHED.append(rel)
    return m.group(1)


def SEED(which):
    """Random seeds, read from the run scripts."""
    old = (CODE / "run" / "heldout.py").read_text(encoding="utf-8")
    new = (CODE / "run" / "amended.py").read_text(encoding="utf-8")
    text, pat = {"main": (new, r"^SEED_AMENDED = (\d+)"), "original": (old, r"^SEED = (\d+)"),
                 "step": (new, r"OLD\.SEED \+ i \* (\d+) \+ rep")}[which]
    return re.search(pat, text, re.M).group(1)


# ---------------------------------------------------------------- tables
def md(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


NAMES = {
    "adaptshrink_auto": "AS-auto, true ratings", "auto_blind": "AS-auto, no ratings", "auto_noisy": "AS-auto, ratings 20% wrong",
    "reml_hksj": "REML + HKSJ", "dl_hksj": "DL + HKSJ", "reml_matched": "REML, widened to AS-auto width",
    "shrunk_reml_dev": "REML, shrunk and widened", "shrunk_reml_dev_narrow": "REML, shrunk, not widened",
    "shrunk_reml_ls": "REML, shrunk (least squares), widened", "shifted_reml_method": "REML, shifted to AS-auto mean, widened",
    "shifted_reml_truth": "REML, shifted by its development bias, widened",
    "adaptshrink_ens": "AS-ensemble", "adaptshrink_ens_calib": "AS-calibrated", "adaptshrink_petgate": "AS-gated",
    "adaptshrink_solo": "AS-solo", "adaptshrink_fast": "AS-fast", "ubcma": "UBCMA, true ratings",
    "ubcma_blind": "UBCMA, no ratings", "ubcma_noisy": "UBCMA, ratings 20% wrong", "trim_and_fill": "Trim and fill (fixed effect)",
    "trimfill_re": "Trim and fill (REML, metafor)", "pet_peese": "PET-PEESE", "henmi_copas": "Henmi-Copas",
    "selmodel": "Step selection model (metafor)", "puni_star": "p-uniform* (puniform)", "copas_shi": "Copas-Shi (metasens)",
    "limitmeta": "Limit meta-analysis (metasens)", "robma": "RoBMA (default settings)",
    "vevea_hedges": "Step selection model (own code)", "p_uniform_star": "p-uniform*-type (own code)", "p_curve": "p-curve",
}


def perf_row(est, gen="amended", set="all"):
    g = lambda c: P(est, c, gen, set)
    return [NAMES[est], pc(g("usable")), f"{f3(g('bias'))} ({f4(g('bias_mcse'))})", f"{f3(g('rmse'))} ({f4(g('rmse_mcse'))})",
            f"{pc(g('coverage'))} ({f2(100 * g('coverage_mcse'))})", f3(g("width")), f"{f2(g('score'))} ({f3(g('score_mcse'))})"]


PERF_HEAD = ["Estimator", "Usable %", "Bias (MCSE)", "RMSE (MCSE)", "Coverage % (MCSE)", "Width", "Interval score (MCSE)"]


def T_perf(ests, gen="amended", set="all"):
    return md(PERF_HEAD, [perf_row(e, gen, set) for e in ests])


def T_width():
    rows = []
    for other, label in (("re_matched", "Same mean width in each scenario"),
                         ("re_same_width", "Same width in each data set"),
                         ("re_one_factor", "One widening factor for all scenarios")):
        row = [label]
        for gen in ("amended", "original"):
            row += [sg1(100 * W(other, "d_cov", gen)), sg3(W(other, "d_score", gen))]
        rows.append(row)
    return md(["REML interval widened to", "Coverage difference, points (main)", "Interval score difference (main)",
               "Coverage difference, points (original)", "Interval score difference (original)"], rows)


SHRINK_ROWS = [("shrunk_reml_dev", "Multiplied by {c}, widened (primary)"),
               ("shrunk_reml_dev_narrow", "Multiplied by {c}, not widened"),
               ("shifted_reml_method", "Minus {d}, widened"),
               ("shrunk_reml_ls", "Multiplied by {cl} (least squares), widened"),
               ("shifted_reml_truth", "Minus {db} (development bias), widened")]


def T_shrink(gen="amended"):
    rows = []
    for other, label in SHRINK_ROWS:
        label = label.format(c=f2(C("c")), d=f3(C("shift_to_method")), cl=f2(C("c_ls")), db=f3(C("shift_to_truth")))
        g = lambda c: PR(AS, other, c, gen)
        rows.append([label, f3(P(other, "rmse", gen)), pc(P(other, "coverage", gen)), f2(P(other, "score", gen)),
                     f"{sg3(g('d_rmse'))} ({f4(g('d_rmse_mcse'))})", f"{sg1(100 * g('d_cov'))} ({f2(100 * g('d_cov_mcse'))})",
                     f"{g('d_score'):+.2f}"])
    rows.insert(0, ["(AS-auto, true ratings)", f3(P(AS, "rmse", gen)), pc(P(AS, "coverage", gen)), f2(P(AS, "score", gen)),
                    "-", "-", "-"])
    return md(["REML estimate", "RMSE", "Coverage %", "Interval score", "AS-auto minus this: RMSE (MCSE)",
               "Coverage, points (MCSE)", "Interval score"], rows)


def T_bench(bench="test_matched", gen="amended"):
    d = csv(REF / "benchmarks.csv")
    d = d[(d.benchmark == bench) & (d.gen == gen)]
    rows = []
    for r in d.itertuples():
        rows.append([NAMES[r.method], n(r.data_sets if hasattr(r, "data_sets") else r.method_data_sets), f2(r.c),
                     f3(r.method_rmse), f3(r.bench_rmse), f"{sg3(r.d_rmse)} ({f4(r.d_rmse_mcse)})",
                     pc(r.method_coverage), pc(r.bench_coverage), f2(r.method_score), f2(r.bench_score)])
    return md(["Method (M)", "Data sets", "Shrinkage factor", "RMSE, M", "RMSE, shrunk REML", "Difference (MCSE)",
               "Coverage %, M", "Coverage %, shrunk REML", "Interval score, M", "Interval score, shrunk REML"], rows)


ESTABLISHED = ["trim_and_fill", "trimfill_re", "pet_peese", "henmi_copas", "selmodel", "puni_star", "limitmeta",
               "copas_shi", "robma"]
OWN = ["adaptshrink_auto", "auto_blind", "adaptshrink_ens", "adaptshrink_ens_calib", "ubcma", "ubcma_blind"]


def established(gen="amended"):
    have = set(csv(REF / "benchmarks.csv").method)
    return [m for m in ESTABLISHED if m in have]


def T_checks(which="established", gen="amended"):
    rows = []
    for m in (established(gen) if which == "established" else OWN):
        w = lambda c: B(m, c, "widen_only", gen)
        t = lambda c: B(m, c, "test_matched", gen)
        rows.append([NAMES[m], n(t("method_data_sets")), pc(t("method_coverage")), pc(w("bench_coverage")),
                     pc(t("bench_coverage")), f3(t("method_rmse")), f3(w("bench_rmse")), f3(t("bench_rmse")),
                     f"{sg3(t('d_rmse'))} ({f4(t('d_rmse_mcse'))})", f2(t("method_score")), f2(w("bench_score")),
                     f2(t("bench_score")), f2(t("c"))])
    return md(["Method (M)", "Data sets", "Coverage %: M", "Coverage %: REML widened", "Coverage %: REML shrunk and widened",
               "RMSE: M", "RMSE: REML", "RMSE: shrunk REML", "RMSE, M minus shrunk (MCSE)", "Interval score: M",
               "Interval score: REML widened", "Interval score: REML shrunk and widened", "Shrinkage factor"], rows)


def NM(cond, which="established"):
    """Names of the methods meeting a condition on the two checks, joined for running text."""
    names = []
    for m in (established() if which == "established" else OWN):
        if cond(lambda c, b="test_matched": B(m, c, b)):
            names.append(NAMES[m].replace(" (default settings)", ""))
    return names


def JOIN(names):
    return "none" if not names else names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def RV(level, est, col):
    d = csv(REF / "reverse.csv")
    return one(d.assign(level=d.level.astype(str)), level=level, estimator=est)[col]


def RP(level, method, col, bench="dev_fixed"):
    d = csv(REF / "reverse_paired.csv")
    return one(d.assign(level=d.level.astype(str)), level=level, method=method, benchmark=bench)[col]


def _reverse(ests):
    rows = []
    for e in ests:
        rows.append([NAMES[e]] + [f3(RV(lv, e, "rmse")) for lv in ("-0.5", "-0.3", "0.8")]
                    + [f3(RV(lv, e, "bias")) for lv in ("-0.5", "-0.3", "0.8")]
                    + [pc(RV(lv, e, "coverage")) for lv in ("-0.5", "-0.3", "0.8")])
    return md(["Estimator"] + [f"{a}, effect {b}" for a in ("RMSE", "Bias", "Coverage %") for b in ("-0.5", "-0.3", "0.8")], rows)


def T_reverse():
    return _reverse(["reml_hksj", "reml_matched", "shrunk_reml_dev", "adaptshrink_auto", "trim_and_fill", "pet_peese",
                     "henmi_copas"])


def T_reverse_full():
    return _reverse(["reml_hksj", "dl_hksj", "reml_matched", "shrunk_reml_dev", "henmi_copas", "trim_and_fill", "pet_peese",
                     "ubcma", "adaptshrink_ens", "adaptshrink_ens_calib", "adaptshrink_petgate", "adaptshrink_auto"])


def T_reverse_pairs():
    rows = []
    for lv in ("-0.5", "-0.3", "0.8"):
        for m in ("adaptshrink_auto", "adaptshrink_ens", "adaptshrink_ens_calib", "ubcma", "trim_and_fill", "pet_peese",
                  "henmi_copas"):
            g = lambda c: RP(lv, m, c)
            rows.append([lv, NAMES[m], f"{sg3(g('d_rmse'))} ({f4(g('d_rmse_mcse'))})",
                         f"{sg1(100 * g('d_cov'))} ({f2(100 * g('d_cov_mcse'))})", f"{g('d_score'):+.2f}"])
    return md(["True effect", "Method", "RMSE, method minus shrunk REML (MCSE)", "Coverage difference, points (MCSE)",
               "Interval score difference"], rows)


def ROBMA(part):
    """Sentences about RoBMA that depend on how many complete repeats were run."""
    have = "robma" in set(csv(REF / "benchmarks.csv").method)
    if not have:
        return ("Robust Bayesian meta-analysis [@robma] was not evaluated: at more than half a minute per data set on the computer used, "
                "a run was started and stopped after 10 data sets (Supplement S12).") if part == "methods" else \
               ("Robust Bayesian meta-analysis, a close relative of AdaptShrink, was not evaluated." if part == "limit" else "")
    files = sorted((REF / "robma").glob("robma_*.csv"))
    d = pd.concat([pd.read_csv(f) for f in files])
    count, k = d.groupby("rep").cell.size(), 0
    while count.get(k, 0) == 96:
        k += 1
    if part == "version":
        return ", RoBMA 4.0.0 with JAGS 4.3.2"
    if part == "limit":
        return f"RoBMA, a close relative of AdaptShrink, was run on the first {k} repeats only, so its results are imprecise and at default settings."
    return (f"Robust Bayesian meta-analysis [@robma] (RoBMA 4.0.0, package defaults, with selection direction set to favour positive "
            f"results; posterior mean and 95% interval) was run on the first {k} repeats of each setting; more was out of reach on the computer used.")


def T_strata(gen="amended"):
    ests = [RE, "shrunk_reml_dev", AS, "auto_blind"]
    rows = []
    for st, levels, label in (("quality", ["none", "moderate"], "Quality bias"), ("mechanism", ["none", "step", "copas"], "Selection"),
                              ("mu", ["0.0", "0.3", "0.5"], "True mean effect"), ("tau", ["0.05", "0.2", "0.4"], "tau"),
                              ("k", ["8", "25"], "Studies"), ("outcome", ["continuous", "logor"], "Outcome")):
        for lv in levels:
            name = {"moderate": "present", "none": "absent" if st == "quality" else "none", "copas": "Copas", "logor": "log odds ratio"}.get(lv, lv)
            rows.append([f"{label}: {name}"] + [f3(S(st, lv, e, "rmse", gen)) for e in ests]
                        + [pc(S(st, lv, e, "coverage", gen)) for e in ests])
    head = ["Condition"] + [f"RMSE: {x}" for x in ("REML", "shrunk REML", "AS-auto", "AS-auto, no ratings")] \
        + [f"Coverage %: {x}" for x in ("REML", "shrunk REML", "AS-auto", "AS-auto, no ratings")]
    return md(head, rows)


def MD(method, col):
    return one(csv(REF / "median_error.csv"), method=method)[col]


def T_medae():
    rows = [[NAMES[m], n(MD(m, "data_sets")), f3(MD(m, "medae")), f3(MD(m, "medae_shrunk")), f3(MD(m, "medae_auto")),
             f3(MD(m, "rmse")), f3(MD(m, "rmse_auto"))] for m in csv(REF / "median_error.csv").method]
    return md(["Method (M)", "Data sets", "Median absolute error: M", "Median absolute error: shrunk REML",
               "Median absolute error: AS-auto", "RMSE: M", "RMSE: AS-auto"], rows)


def T_broken():
    rows = []
    for m, st in (("p_uniform_star", "all"), ("vevea_hedges", "all"), ("adaptshrink_fast", "all"), ("p_curve", "all"),
                  ("p_uniform_star", "first100"), ("puni_star", "first100"), ("vevea_hedges", "first100"),
                  ("selmodel", "first100")):
        g = lambda c: BR(m, c, st)
        rows.append([NAMES[m], n(g("data_sets")), pc(g("no_estimate")), f3(g("rmse")), f3(g("median_abs_error")),
                     n(g("over_1")), n(g("over_5")), f1(g("max_abs_error"))])
    return md(["Estimator", "Data sets", "No estimate %", "RMSE", "Median absolute error", "Errors over 1",
               "Errors over 5", "Largest error"], rows)


def T_dev():
    d = js(REF / "dev_domination.json")

    def cell(grid, version, m):
        e = d[f"{grid}_{version}"].get(m)
        return "not scored" if e is None else f"{e['dominated']}/{e['scored']} ({f2(e['mean_cov'])})"
    rows = []
    for m, name in (("adaptshrink_auto", "AS-auto"), ("adaptshrink_ens", "AS-ensemble"),
                    ("adaptshrink_ens_calib", "AS-calibrated"), ("adaptshrink_petgate", "AS-gated"),
                    ("adaptshrink_fast", "AS-fast"), ("ubcma", "UBCMA"), ("reml_hksj", "REML + HKSJ"),
                    ("henmi_copas", "Henmi-Copas"), ("trim_and_fill", "Trim and fill")):
        rows.append([name] + [cell(g, v, m) for g in ("v1", "c2", "l2") for v in ("as_submitted", "corrected")])
    return md(["Method", "Grid 1, first code", "Grid 1, corrected", "Grid 2, first code", "Grid 2, corrected",
               "Grid 3, first code", "Grid 3, corrected"], rows)


def T_constants():
    d = csv(REF / "dev_constants.csv")
    rows = []
    for r in d.itertuples():
        base = r.method.split(" (")
        name = {"adaptshrink_auto": "AS-auto", "ubcma": "UBCMA", "trim_and_fill": "Trim and fill"}.get(base[0], NAMES[base[0]])
        if len(base) > 1:
            name += " (" + base[1].replace("v1", "grid 1").replace("c2", "grid 2").replace("l2", "grid 3")
        rows.append([name, f3(r.c), f3(r.f), n(r.scenarios), n(r.data_sets)])
    return md(["Method matched", "Shrinkage factor c", "Width factor f", "Scenarios", "Data sets"], rows)


def T_magnesium():
    rows = []
    for m in ("dl_hksj", "reml_hksj", "trim_and_fill", "pet_peese", "henmi_copas", "ubcma", "adaptshrink_ens",
              "adaptshrink_auto"):
        name = {"adaptshrink_auto": "AS-auto", "ubcma": "UBCMA (no ratings available)", "trim_and_fill": "Trim and fill (fixed effect)"}.get(m, NAMES[m])
        rows.append([name, f"{f2(MG(m))}", f"{f2(MG(m, 'lo'))} to {f2(MG(m, 'hi'))}"])
    return md(["Method", "Log odds ratio", "95% interval"], rows)


def render():
    order = []

    def cite(m):
        nums = []
        for k in m.group(1).split(","):
            assert k in R, k
            if k not in order:
                order.append(k)
            nums.append(order.index(k) + 1)
        return "[" + ",".join(str(x) for x in sorted(nums)) + "]"

    def evaluate(text):
        return re.sub(r"\{\{(.+?)\}\}", lambda m: str(eval(m.group(1), globals())), text)

    main = (HERE / "manuscript_source.md").read_text(encoding="utf-8")
    body, tail = main.split("{{REFERENCES}}")
    body = re.sub(r"\[@([\w,]+)\]", cite, evaluate(body))
    supp = evaluate(re.sub(r"\[@([\w,]+)\]", cite, (HERE / "supplement_source.md").read_text(encoding="utf-8")))
    refs = []
    for i, k in enumerate(order, 1):
        text, doi, pmid = R[k]
        refs.append(f"{i}. {text} doi:{doi}." + (f" PMID: {pmid}." if pmid else ""))
    return body + "\n".join(refs) + tail, supp, order


if __name__ == "__main__":
    ms, supp, order = render()
    (PAPER / "manuscript.md").write_text(ms, encoding="utf-8")
    (PAPER / "supplement.md").write_text(supp, encoding="utf-8")
    a = ms.split("## Abstract")[1].split("**Keywords")[0]
    print("references:", len(order), "| abstract words:", len(a.split()), "| total words:", len(ms.split()))
