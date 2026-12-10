"""Manuscript Tables 2-6 (Markdown) from results/tables2 -> results/tables2/manuscript_tables.md"""
from pathlib import Path
import json, pandas as pd, numpy as np
ROOT = Path(__file__).resolve().parents[1]; T = ROOT / "results" / "tables2"
N = {"dl_hksj": "DL + HKSJ", "reml_hksj": "REML + HKSJ", "re_matched": "REML, width-matched (scenario)", "re_same_width": "REML centre, AS-auto width (same data set)",
     "re_one_factor": "REML, one width factor", "trim_and_fill": "Trim and fill", "pet_peese": "PET-PEESE", "henmi_copas": "Henmi-Copas",
     "vevea_hedges": "Step selection model", "p_curve": "p-curve", "p_uniform_star": "p-uniform*-type", "ubcma": "UBCMA",
     "adaptshrink_solo": "AS-solo", "adaptshrink_ens": "AS-ensemble", "adaptshrink_fast": "AS-fast", "adaptshrink_ens_calib": "AS-calibrated",
     "adaptshrink_petgate": "AS-gated", "adaptshrink_auto": "AS-auto"}
def load(g): return pd.read_csv(T / f"{g}_performance.csv"), pd.read_csv(T / f"{g}_paired.csv"), pd.read_csv(T / f"{g}_usable.csv", index_col=0).iloc[:, 0]
out = {}
pa, da, ua = load("amended"); po, do, uo = load("original")
def overall(p, u, order):
    a = p[p.stratum == "all"].set_index("method")
    rows = ["| Method | Usable fits (%) | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Mean width | Interval score (MCSE) |", "|---|---|---|---|---|---|---|"]
    for m in order:
        r = a.loc[m]; us = f"{100 * u[m]:.1f}" if m in u.index else "100.0"
        rows.append(f"| {N[m]} | {us} | {r.bias:.3f} ({r.bias_mcse:.4f}) | {r.rmse:.3f} ({r.rmse_mcse:.4f}) | {100 * r['cov']:.1f} ({100 * r.cov_mcse:.1f}) | {r.width:.3f} | {r.score:.2f} ({r.score_mcse:.2f}) |")
    return "\n".join(rows)
ORD = ["dl_hksj", "reml_hksj", "trim_and_fill", "pet_peese", "henmi_copas", "vevea_hedges", "p_curve", "p_uniform_star", "ubcma", "adaptshrink_solo",
       "adaptshrink_ens", "adaptshrink_fast", "adaptshrink_ens_calib", "adaptshrink_petgate", "adaptshrink_auto", "re_matched", "re_same_width", "re_one_factor"]
out["T2"] = overall(pa, ua, ORD)
out["T6"] = overall(po, uo, ["reml_hksj", "re_matched", "trim_and_fill", "pet_peese", "henmi_copas", "ubcma", "adaptshrink_ens", "adaptshrink_auto"])

# attribution
jk = pd.concat([pd.read_csv(T / f"{g}_jackknife.csv").assign(gen=g) for g in ("amended", "original")])
def att():
    rows = ["| Comparison | Coverage difference, points (MCSE) amended | Interval score difference (MCSE) amended | Coverage difference, points (MCSE) original | Interval score difference (MCSE) original |", "|---|---|---|---|---|"]
    def cell(d, ref, other, v):
        r = d[(d.stratum == "all") & (d.ref == ref) & (d.other == other)].iloc[0]; return r["d_" + v], r["d_" + v + "_mcse"]
    pairs = [("Width effect: REML width-matched minus REML", "reml_hksj", "re_matched", True),
             ("AS-auto minus REML (total)", "adaptshrink_auto", "reml_hksj", False),
             ("AS-auto minus REML width-matched (scenario)", "adaptshrink_auto", "re_matched", False),
             ("AS-auto minus REML with one width factor", "adaptshrink_auto", "re_one_factor", False),
             ("AS-auto minus REML centre with AS-auto width", "adaptshrink_auto", "re_same_width", False)]
    for lab, a, b, rev in pairs:
        cs = []
        for d in (da, do):
            if rev:   # re_matched - reml = -(reml - re_matched); paired table has ref=auto only, so use performance table
                p = pa if d is da else po
                x = p[p.stratum == "all"].set_index("method")
                dc = x.loc["re_matched", "cov"] - x.loc["reml_hksj", "cov"]; ds = x.loc["re_matched", "score"] - x.loc["reml_hksj", "score"]
                cs += [f"{100 * dc:+.1f} (not computed)", f"{ds:+.3f} (not computed)"]
            else:
                c, mc = cell(d, a, b, "cov"); s_, ms = cell(d, a, b, "score")
                if b == "re_matched":   # jackknife MCSE includes estimating the factors
                    g = "amended" if d is da else "original"
                    j = jk[(jk.gen == g) & (jk.stratum == "all") & (jk.other == "re_matched")].set_index("measure").jackknife_mcse
                    mc, ms = j["cov"], j["score"]
                cs += [f"{100 * c:+.1f} ({100 * mc:.1f})", f"{s_:+.3f} ({ms:.3f})"]
        rows.append(f"| {lab} | " + " | ".join([cs[0], cs[1], cs[2], cs[3]]) + " |")
    return "\n".join(rows)
out["T3"] = att()

# by quality x mechanism
q = pa[pa.stratum == "quality_mechanism"]; dq = da[(da.stratum == "quality_mechanism") & (da.ref == "adaptshrink_auto") & (da.other == "re_matched")].set_index("level")
rows = ["| Quality bias | Selection | REML coverage % | REML RMSE | Width-matched REML coverage % | AS-auto coverage % | AS-auto minus width-matched, points (MCSE) | AS-auto RMSE | Henmi-Copas RMSE | Trim-and-fill RMSE |", "|---|---|---|---|---|---|---|---|---|---|"]
for lv in [f"{a}|{b}" for a in ("none", "moderate") for b in ("none", "step", "copas")]:
    g = q[q.level == lv].set_index("method"); a, b = lv.split("|")
    rows.append(f"| {'absent' if a == 'none' else 'present'} | {'none' if b == 'none' else b} | {100 * g.loc['reml_hksj', 'cov']:.1f} | {g.loc['reml_hksj', 'rmse']:.3f} | {100 * g.loc['re_matched', 'cov']:.1f} | {100 * g.loc['adaptshrink_auto', 'cov']:.1f} | {100 * dq.loc[lv, 'd_cov']:+.1f} ({100 * dq.loc[lv, 'd_cov_mcse']:.1f}) | {g.loc['adaptshrink_auto', 'rmse']:.3f} | {g.loc['henmi_copas', 'rmse']:.3f} | {g.loc['trim_and_fill', 'rmse']:.3f} |")
out["T4"] = "\n".join(rows)

rows = ["| Subset | Scenarios | REML coverage % | Width-matched REML coverage % | AS-auto coverage % | AS-auto minus width-matched, points (MCSE) | REML RMSE | AS-auto RMSE |", "|---|---|---|---|---|---|---|---|"]
for st, lab in (("tau", "tau"), ("k", "k"), ("outcome", "Outcome")):
    for lv in sorted(pa[pa.stratum == st].level.unique(), key=lambda x: (x not in ("continuous",), float(x) if x.replace('.', '').isdigit() else 0)):
        g = pa[(pa.stratum == st) & (pa.level == lv)].set_index("method"); d = da[(da.stratum == st) & (da.level == lv) & (da.ref == "adaptshrink_auto") & (da.other == "re_matched")].iloc[0]
        rows.append(f"| {lab} = {lv} | {int(g.loc['reml_hksj', 'scenarios'])} | {100 * g.loc['reml_hksj', 'cov']:.1f} | {100 * g.loc['re_matched', 'cov']:.1f} | {100 * g.loc['adaptshrink_auto', 'cov']:.1f} | {100 * d.d_cov:+.1f} ({100 * d.d_cov_mcse:.1f}) | {g.loc['reml_hksj', 'rmse']:.3f} | {g.loc['adaptshrink_auto', 'rmse']:.3f} |")
out["T5"] = "\n".join(rows)
(T / "manuscript_tables.md").write_text("".join(f"{k}\n{v}\n\n" for k, v in out.items()), encoding="utf-8")
print("\n\n".join(f"{k}\n{v}" for k, v in out.items() if k in ("T3", "T4", "T5")))
