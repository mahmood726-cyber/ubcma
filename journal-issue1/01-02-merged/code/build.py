"""Render manuscript.md and supplement.md from the *_source.md templates and the saved result files.

Every {{expression}} in a template is evaluated here; each accessor below names the file it reads."""
import json, re, sys
from pathlib import Path
import pandas as pd

sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent
ROOT = CODE.parent
RP, RN = ROOT / "results" / "pairwise", ROOT / "results" / "network"
NC = CODE / "network"
sys.path.insert(0, str(CODE))
from references import R  # noqa: E402


def csv(path):
    return pd.read_csv(path)


def js(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def one(d, **kw):
    for k, v in kw.items():
        d = d[d[k].astype(str) == str(v)]
    assert len(d) == 1, (kw, len(d))
    return d.iloc[0]


# ---- formats ----
def _f(x, k):
    s = f"{x:.{k}f}"
    return s[1:] if s.startswith("-") and float(s) == 0 else s


def f1(x): return _f(x, 1)
def f2(x): return _f(x, 2)
def f3(x): return _f(x, 3)
def f4(x): return _f(x, 4)
def pc(x): return _f(100 * x, 1)
def n(x): return f"{int(round(x))}"
def signed1(x): return f"{x:+.1f}"


# ---- study 1 ----
def P(method, col, gen="amended", stratum="all", level="all"):
    return one(csv(RP / "tables2" / f"{gen}_performance.csv"), method=method, stratum=stratum, level=level)[col]


def PR(other, col, ref="adaptshrink_auto", gen="amended", stratum="all", level="all"):
    return one(csv(RP / "tables2" / f"{gen}_paired.csv"), ref=ref, other=other, stratum=stratum, level=level)[col]


def JK(other, measure, gen="amended"):
    return one(csv(RP / "tables2" / f"{gen}_jackknife.csv"), other=other, measure=measure, stratum="all")["jackknife_mcse"]


def SC(other, measure, col, gen="amended"):
    return one(csv(RP / "tables2" / f"{gen}_scenario_counts.csv"), ref="adaptshrink_auto", other=other, measure=measure)[col]


def INFO(key, gen="amended"):
    return js(RP / "tables2" / f"{gen}_info.json")[key]


def CP(method, col, stratum="all"):
    return one(csv(RP / "copas_subset.csv"), method=method, stratum=stratum)[col]


def CPF(col):
    return csv(RP / "copas_failures.csv").iloc[0][col]


def FF(method):
    return one(csv(RP / "failures_as_failures.csv"), method=method)["cov_fail"]


def MG(method, key):
    return js(RP / "magnesium_corrected.json")["estimates"][method][key]


def MGM(key):
    return js(RP / "magnesium_corrected.json")["meta"][key]


def REGEN(_):
    return int(re.search(r"regenerated: (\d+)", (RP / "regeneration_check.txt").read_text()).group(1))


# ---- study 2 ----
def REC(*path):
    d = js(NC / "checks" / "records_checks.json")
    for p in path:
        d = d[p]
    return d


def R2(key, i):
    return js(NC / "checks" / "round2_checks.json")["bootstrap"][key][i]


def LAM():
    d = js(NC / "original" / "borrowing" / "class_lambda.json")
    return {k: v for k, v in d.items() if k != "glinide"}


def CORR(key, i=None):
    v = js(NC / "original" / "transport_nma" / "aact_kappa_corr_ci_result.json")[key]
    return v if i is None else v[i]


def PEER(label, kind):
    line = next(l for l in (RN / "peer_review_sensitivity.log").read_text().splitlines() if l.startswith(label + " "))
    return float(re.search(kind + r" (-?[\d.]+)", line).group(1))


def SCR(i):
    d = js(NC / "checks" / "scramble_classed_only.json")[i]
    return d["scr_mean"] - d["d_real"]


def NS(scale, tau, sel, method, col):
    d = csv(RN / "selection_sim.csv")
    d = d[(d.effect_scale == scale) & ((d.tau > 0) == (tau > 0)) & (d.selection == sel) & (d.method == method)]
    assert len(d) == 1
    return d.iloc[0][col]


def max_ns(col):
    return csv(RN / "selection_sim.csv")[col].max()


def _pairs(a, b):
    d = csv(RN / "selection_sim_paired.csv")
    return d[(d.method == a) & (d.comparator == b)]


def maxabs_class_equal():
    return max(_pairs(f"registry, {l}-level kappa", f"equal shrinkage, {l}-level kappa").rmse_diff.abs().max()
               for l in ("record", "trial"))


def count_vs_unadj(level, selection, direction):
    d = _pairs(f"registry, {level}-level kappa", "unadjusted")
    d = d[(d.selection != "none") == selection]
    material = (d.rmse_diff.abs() > 1.96 * d.mcse) & (d.rmse_diff.abs() >= 0.005)
    return int((material & ((d.rmse_diff < 0) if direction == "lower" else (d.rmse_diff > 0))).sum())


def equal_counts_phrase():
    """Text is produced only if equal shrinkage really gives the same material counts (kappa 0.158)."""
    d = csv(RN / "selection_sim.csv")
    key = ["effect_scale", "tau", "selection"]
    base = d[d.method == "unadjusted"].set_index(key).rmse
    diff = d[d.method == "equal shrinkage, record-level kappa"].set_index(key).rmse - base
    sel = diff.index.get_level_values("selection") != "none"
    for selection, mask in ((True, sel), (False, ~sel)):
        assert int((diff[mask] <= -0.005).sum()) == count_vs_unadj("record", selection, "lower")
        assert int((diff[mask] >= 0.005).sum()) == count_vs_unadj("record", selection, "higher")
    return "equal shrinkage gave the same counts"


def NET(key):
    text = (RN / "netmeta_parity.log").read_text()
    head = re.search(r"tau ([\d.]+) I2 ([\d.]+) Q", text)
    between = re.search(r"Between designs\s+([\d.]+)\s+(\d+)\s+([\d.e+-]+)", text)
    return float({"tau": head.group(1), "I2": head.group(2), "Qb": between.group(1), "dfb": between.group(2),
                  "pb": between.group(3)}[key])


def MCSE_COV_MAX():
    d = csv(RP / "tables2" / "amended_performance.csv")
    return d[(d.stratum == "all") & (d.method == "adaptshrink_auto")].cov_mcse.max()


# ---- tables ----
def md(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
                     + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


NAMES = [("dl_hksj", "DL + HKSJ"), ("reml_hksj", "REML + HKSJ"), ("trim_and_fill", "Trim and fill"),
         ("pet_peese", "PET-PEESE"), ("henmi_copas", "Henmi-Copas"), ("vevea_hedges", "Step selection model"),
         ("p_curve", "p-curve"), ("p_uniform_star", "p-uniform*-type"), ("ubcma", "UBCMA"),
         ("adaptshrink_solo", "AS-solo"), ("adaptshrink_ens", "AS-ensemble"), ("adaptshrink_fast", "AS-fast"),
         ("adaptshrink_ens_calib", "AS-calibrated"), ("adaptshrink_petgate", "AS-gated"),
         ("adaptshrink_auto", "AS-auto"), ("re_matched", "REML, width-matched"),
         ("re_same_width", "REML, AS-auto width per data set"), ("re_one_factor", "REML, one width factor")]


def T_overall(gen):
    u = csv(RP / "tables2" / f"{gen}_usable.csv").set_index("method")["u"]
    rows = []
    for m, name in NAMES:
        rows.append([name, pc(u[m]) if m in u.index else "-", f3(P(m, "bias", gen)), f3(P(m, "rmse", gen)),
                     pc(P(m, "cov", gen)), f3(P(m, "width", gen)), f2(P(m, "score", gen))])
    return md(["Method", "Usable fits %", "Bias", "RMSE", "Coverage %", "Mean width", "Interval score"], rows)


def T_condition():
    rows = []
    for q, ql in (("none", "absent"), ("moderate", "present")):
        for s in ("none", "step", "copas"):
            k = dict(stratum="quality_mechanism", level=f"{q}|{s}")
            rows.append([ql, "Copas" if s == "copas" else s, pc(P("reml_hksj", "cov", **k)),
                         pc(P("re_matched", "cov", **k)), pc(P("adaptshrink_auto", "cov", **k)),
                         signed1(100 * PR("re_matched", "d_cov", **k)), f3(P("reml_hksj", "rmse", **k)),
                         f3(P("adaptshrink_auto", "rmse", **k))])
    return md(["Quality bias", "Selection", "REML coverage %", "Width-matched coverage %", "AS-auto coverage %",
               "Difference", "REML RMSE", "AS-auto RMSE"], rows)


def T_copas():
    rows = []
    for s, sl in (("all", "All"), ("none", "No selection"), ("step", "Step"), ("copas", "Copas rule")):
        for m, name in (("reml_hksj", "REML + HKSJ"), ("re_matched", "REML, width-matched"),
                        ("adaptshrink_auto", "AS-auto"), ("copas_shi", "Copas-Shi")):
            rows.append([sl, name, n(CP(m, "datasets", s)), f3(CP(m, "bias", s)), f3(CP(m, "rmse", s)),
                         pc(CP(m, "cov", s)), f3(CP(m, "width", s)), f2(CP(m, "score", s))])
    return md(["Selection", "Method", "Data sets", "Bias", "RMSE", "Coverage %", "Mean width", "Interval score"], rows)


def T_copas_paired():
    d = csv(RP / "copas_paired.csv")
    rows = []
    for o, name in (("reml_hksj", "REML + HKSJ"), ("re_matched", "REML, width-matched"), ("adaptshrink_auto", "AS-auto")):
        g = lambda m: one(d, other=o, measure=m)
        rows.append([name, f"{f1(100 * g('cov')['diff'])} ({f1(100 * g('cov').mcse)})",
                     f"{f4(g('sq')['diff'])} ({f4(g('sq').mcse)})", f"{f3(g('score')['diff'])} ({f3(g('score').mcse)})"])
    return md(["Comparator", "Coverage, points", "Mean squared error", "Interval score"], rows)


def T_dev():
    d = js(RP / "dev" / "domination.json")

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


def T_paired():
    rows = []
    for other, label in (("reml_hksj", "AS-auto minus REML"), ("re_matched", "AS-auto minus width-matched"),
                         ("re_one_factor", "AS-auto minus one width factor"),
                         ("re_same_width", "AS-auto minus REML with AS-auto width")):
        row = [label]
        for gen in ("amended", "original"):
            row += [f1(100 * PR(other, "d_cov", gen=gen)), f3(PR(other, "d_score", gen=gen))]
        rows.append(row)
    return md(["Comparison", "Coverage, amended", "Interval score, amended", "Coverage, original",
               "Interval score, original"], rows)


def T_strata():
    rows = []
    for st, levels, label in (("tau", ["0.05", "0.2", "0.4"], "tau"), ("k", ["8", "25"], "k"),
                              ("outcome", ["continuous", "logor"], "outcome")):
        for lv in levels:
            k = dict(stratum=st, level=lv)
            rows.append([f"{label}: {'log odds ratio' if lv == 'logor' else lv}", n(P("reml_hksj", "scenarios", **k)),
                         pc(P("reml_hksj", "cov", **k)), pc(P("re_matched", "cov", **k)),
                         pc(P("adaptshrink_auto", "cov", **k)), f3(P("reml_hksj", "rmse", **k)),
                         f3(P("adaptshrink_auto", "rmse", **k))])
    return md(["Subset", "Scenarios", "REML coverage %", "Width-matched coverage %", "AS-auto coverage %",
               "REML RMSE", "AS-auto RMSE"], rows)


def T_magnesium():
    rows = []
    names = dict(NAMES)
    for m, v in js(RP / "magnesium_corrected.json")["estimates"].items():
        rows.append([names.get(m, m), f2(v["logor"]), f"{f2(v['lo'])} to {f2(v['hi'])}"])
    return md(["Method", "Log odds ratio", "95% interval"], rows)


CLASSES = [("metformin", "Metformin"), ("SGLT2", "SGLT2 inhibitor"), ("DPP4", "DPP-4 inhibitor"),
           ("GLP1", "GLP-1 agonist"), ("TZD", "Thiazolidinedione"), ("insulin", "Insulin"),
           ("AGI", "Alpha-glucosidase inhibitor"), ("SU", "Sulfonylurea")]


def T_gap():
    rows = []
    for c, name in CLASSES:
        row = [name, f2(LAM()[c])]
        for unit in ("per_analysis", "per_trial"):
            e = REC(unit, "classes", c)
            row += [f"{e['n_pub']}/{e['n_reg']}", f"{f2(e['mean_pub'])}/{f2(e['mean_reg'])}", f2(e["kappa"])]
        rows.append(row)
    return md(["Class", "λ", "Records n", "Means", "Gap", "Trials n", "Means", "Gap"], rows)


def T_selection(level):
    rows = []
    reg, eq = f"registry, {level}-level kappa", f"equal shrinkage, {level}-level kappa"
    pairs = _pairs(reg, eq)
    for scale in (1.0, 0.5, 0.25):
        for tau in (0.0, 0.33):
            for s in ("none", "step", "copas"):
                diff = pairs[(pairs.effect_scale == scale) & ((pairs.tau > 0) == (tau > 0)) & (pairs.selection == s)]
                rows.append([f"{scale:g}", f"{tau:g}", "Copas" if s == "copas" else s,
                             f3(NS(scale, tau, s, "unadjusted", "bias_toward_benefit")),
                             f3(NS(scale, tau, s, reg, "bias_toward_benefit")),
                             f3(NS(scale, tau, s, "unadjusted", "rmse")), f3(NS(scale, tau, s, reg, "rmse")),
                             f3(NS(scale, tau, s, eq, "rmse")), f4(diff.iloc[0].rmse_diff)])
    return md(["Effect multiple", "tau", "Selection", "Bias, unadjusted", "Bias, class weights", "RMSE, unadjusted",
               "RMSE, class weights", "RMSE, equal shrinkage", "Class minus equal"], rows)


def T_network():
    text = (RN / "netmeta_parity.log").read_text()
    lam = LAM()
    cls = dict(rosiglitazone="TZD", pioglitazone="TZD", metformin="metformin", miglitol="AGI", acarbose="AGI",
               benfluorex=None, vildagliptin="DPP4", sitagliptin="DPP4", sulfonylurea="SU")
    kappa = REC("per_analysis", "summary", "pooled_clamped")
    rows = []
    for t, c in cls.items():
        te, se = (float(x) for x in re.search(rf"^{t}\s+(-?[\d.]+)\s+([\d.]+)", text, re.M).groups())
        adj = te * (1 - (kappa * (1 - lam[c]) if c else 0))
        rows.append([t.capitalize(), f"{f2(te)} ({f2(te - 1.959964 * se)} to {f2(te + 1.959964 * se)})",
                     f2(lam[c]) if c else "no class", f2(adj)])
    return md(["Treatment", "Network estimate (95% CI)", "λ", "Adjusted"], rows)


def T_h2h():
    sweep = js(NC / "original" / "transport_nma" / "h2h_result.json")["sweep"]
    cols = [(0.0, "A"), (0.15, "A"), (0.3, "A"), (0.15, "B"), (0.3, "B")]
    rows = []
    for key, name in (("registry_oracle", "True size (benchmark)"), ("registry_ext0.158", "Registry, κ = 0.158"),
                      ("registry_fix0.5", "Fixed κ = 0.5"), ("PET", "PET"), ("TF", "Trim and fill"),
                      ("HC", "Henmi-Copas point estimate")):
        rows.append([name] + [f3(next(s for s in sweep if s["B"] == b and s["regime"] == g)["rows"][key]["dmciw0"])
                              for b, g in cols])
    return md(["Method", "A, B=0", "A, B=0.15", "A, B=0.30", "B, B=0.15", "B, B=0.30"], rows)


def T_estimated():
    d = csv(NC / "checks" / "round2_checks.csv")
    rows = []
    for tau in sorted(d.tau.unique()):
        for b in sorted(d.B.unique()):
            g = lambda m: f3(one(d[d.tau == tau], B=b, method=m).rmse)
            rows.append([f"{tau:.2f}", f"{b:g}", g("unadjusted"), g("oracle (kappa x msev = B x msev)"),
                         g("registry, record-level kappa_hat"), g("registry, trial-level kappa_hat")])
    return md(["tau", "B", "Unadjusted", "True size", "Registry, record draws", "Registry, trial draws"], rows)


def T_misspec():
    d = csv(NC / "checks" / "misspecification.csv")
    rows = []
    for model, b in (("none", 0.0), ("proportional to 1-lambda", 0.15), ("proportional to 1-lambda", 0.3),
                     ("equal for all classes", 0.15), ("equal for all classes", 0.3),
                     ("proportional to lambda", 0.15), ("proportional to lambda", 0.3)):
        row = [model.replace("lambda", "λ"), f"{b:g}"]
        for tau in (False, True):
            for m in ("unadjusted", "registry", "equal shrinkage"):
                e = d[(d.bias_model == model) & (d.B == b) & ((d.tau > 0) == tau) & (d.method == m)]
                assert len(e) == 1
                row.append(f3(e.iloc[0].rmse))
        rows.append(row)
    return md(["Bias pattern", "B", "tau 0: unadjusted", "tau 0: class", "tau 0: equal", "tau 0.33: unadjusted",
               "tau 0.33: class", "tau 0.33: equal"], rows)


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

    main = (CODE / "manuscript_source.md").read_text(encoding="utf-8")
    body, tail = main.split("{{REFERENCES}}")
    body = evaluate(re.sub(r"\[@([\w,]+)\]", cite, body))
    supp = evaluate(re.sub(r"\[@([\w,]+)\]", cite, (CODE / "supplement_source.md").read_text(encoding="utf-8")))
    refs = []
    for i, k in enumerate(order, 1):
        text, doi, pmid = R[k]
        refs.append(f"{i}. {text} doi:{doi}." + (f" PMID: {pmid}." if pmid else ""))
    unused = sorted(set(R) - set(order))
    return body + "\n".join(refs) + tail, supp, unused


if __name__ == "__main__":
    ms, supp, unused = render()
    (ROOT / "manuscript.md").write_text(ms, encoding="utf-8")
    (ROOT / "supplement.md").write_text(supp, encoding="utf-8")
    print("unused references:", unused)
    a = ms.split("## Abstract")[1].split("**Keywords")[0]
    print("abstract words:", len(a.split()), "| total words:", len(ms.split()))
