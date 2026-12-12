"""Figures 1 and 2 from results/tables2 (amended generator, 1000 replicates per scenario)."""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
TAB, F = ROOT / "results" / "tables2", ROOT.parent / "figures"
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
NAMES = {"dl_hksj": "DL + HKSJ", "reml_hksj": "REML + HKSJ", "re_matched": "REML, width-matched", "trim_and_fill": "Trim and fill",
         "pet_peese": "PET-PEESE", "henmi_copas": "Henmi-Copas", "vevea_hedges": "Step selection model", "p_curve": "p-curve",
         "p_uniform_star": "p-uniform*-type", "ubcma": "UBCMA", "adaptshrink_solo": "AS-solo", "adaptshrink_ens": "AS-ensemble",
         "adaptshrink_fast": "AS-fast", "adaptshrink_ens_calib": "AS-calibrated", "adaptshrink_petgate": "AS-gated",
         "adaptshrink_auto": "AS-auto"}
ORDER = list(NAMES)
col = lambda m: "#0b5394" if m.startswith("adaptshrink") else ("#cc0000" if m == "re_matched" else "#666666")
p = pd.read_csv(TAB / "amended_performance.csv")
o = p[p.stratum == "all"].set_index("method")
fig, ax = plt.subplots(1, 3, figsize=(7.2, 4.0), sharey=True)
pos = np.arange(len(ORDER))[::-1]
for a, (v, lab, lim) in zip(ax, [("bias", "Mean bias", (-0.15, 0.26)), ("rmse", "RMSE", (0, 0.5)), ("cov", "Coverage of 95% CI", (0, 1.02))]):
    for q, m in zip(pos, ORDER):
        x = o.loc[m, v]
        if lim[0] <= x <= lim[1]:
            a.errorbar(x, q, xerr=1.96 * o.loc[m, v + "_mcse"], fmt="o", ms=4, color=col(m), capsize=1.5)
        else:
            a.annotate(f"{x:.2f} (off scale)", (lim[1] if x > lim[1] else lim[0], q), fontsize=6, ha="right" if x > lim[1] else "left", va="center")
    a.set_xlim(*lim); a.set_xlabel(lab)
    if v == "bias": a.axvline(0, color="black", lw=0.6)
    if v == "cov": a.axvline(0.95, color="black", lw=0.6, ls="--")
ax[0].set_yticks(pos, [NAMES[m] for m in ORDER])
fig.tight_layout(); fig.savefig(F / "figure1_heldout_overall.png", dpi=300); plt.close(fig)

q = p[p.stratum == "quality_mechanism"]
SHOW = [("reml_hksj", "o", "#666666"), ("re_matched", "X", "#cc0000"), ("henmi_copas", "s", "#999999"), ("trim_and_fill", "v", "#b45f06"),
        ("pet_peese", "^", "#bf9000"), ("ubcma", "D", "#38761d"), ("adaptshrink_ens", "P", "#3d85c6"), ("adaptshrink_auto", "*", "#0b5394")]
groups = [f"{qb}|{m}" for qb in ["none", "moderate"] for m in ["none", "step", "copas"]]
labels = [f"{'no' if g.split('|')[0] == 'none' else 'with'} quality bias\n{'no selection' if g.split('|')[1] == 'none' else g.split('|')[1]}" for g in groups]
fig, ax = plt.subplots(2, 1, figsize=(7.2, 5.2), sharex=True)
for a, v, lab in zip(ax, ["cov", "rmse"], ["Coverage of 95% CI", "RMSE"]):
    for j, (meth, mk, c) in enumerate(SHOW):
        ys = [q[(q.level == g) & (q.method == meth)][v].iloc[0] for g in groups]
        a.plot(np.arange(6) + (j - 3.5) * 0.09, ys, mk, color=c, ms=5, label=NAMES[meth])
    a.set_ylabel(lab); a.axvline(2.5, color="#cccccc", lw=0.8)
ax[0].axhline(0.95, color="black", lw=0.6, ls="--"); ax[0].set_ylim(0, 1.02)
ax[1].set_xticks(range(6), labels)
ax[0].legend(ncol=4, frameon=False, loc="lower left", fontsize=7)
fig.tight_layout(); fig.savefig(F / "figure2_heldout_strata.png", dpi=300); plt.close(fig)
print("ok")
