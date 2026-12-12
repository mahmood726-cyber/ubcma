"""Figures 1 and 2, drawn from checks/records_checks.json and checks/misspecification.csv."""
import json
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = Path(__file__).resolve().parent
F = H.parent / "figures"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
J = json.load(open(H / "checks" / "records_checks.json"))
LAM = json.load(open(H / "original" / "borrowing" / "class_lambda.json"))
CL = ["metformin", "SGLT2", "DPP4", "GLP1", "TZD", "insulin", "AGI", "SU"]
OFF = [{"metformin": (6, 3), "SGLT2": (6, 3), "DPP4": (6, 3), "GLP1": (8, 7), "TZD": (-30, -17), "insulin": (8, -13), "AGI": (-24, 8), "SU": (7, 2)},
       {"metformin": (-4, 22), "SGLT2": (9, -2), "DPP4": (-18, 10), "GLP1": (9, -11), "TZD": (-30, -22), "insulin": (9, 3), "AGI": (-24, 6), "SU": (7, 2)}]
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.4), sharey=True)
for a, key, title, slope in ((ax[0], "per_analysis", "A. One record per analysis", J["per_analysis"]["summary"]["slope"]),
                             (ax[1], "per_trial", "B. One record per trial", J["per_trial_same_seven"]["slope"])):
    for c in CL:
        v = J[key]["classes"][c]
        x, y, n = 1 - LAM[c], v["kappa"], min(v["n_pub"], v["n_reg"])
        a.scatter(x, y, s=14 + 3 * min(n, 30), c="#999999" if c == "SU" else "#0b5394", zorder=3)
        a.annotate(f"{c} ({v['n_pub']}/{v['n_reg']})", (x, y), xytext=OFF[int(key == "per_trial")][c], textcoords="offset points", fontsize=7,
                   arrowprops=dict(arrowstyle="-", lw=0.4, color="#777777", shrinkA=0, shrinkB=3) if key == "per_trial" and c in ("metformin", "TZD") else None)
    xs = np.linspace(0, 0.9, 2)
    a.plot(xs, slope * xs, c="#b45f06", lw=1.2, label=f"slope through origin = {slope:.2f}")
    a.axhline(0, c="black", lw=0.6); a.set_ylim(-0.72, 0.52)
    a.set_xlim(0.48, 0.86); a.set_title(title, fontsize=9, loc="left")
    a.set_xlabel("1 − λ (share without posted results)")
    a.legend(frameon=False, fontsize=7, loc="upper left")
ax[0].set_ylabel("Relative gap (published / unlinked − 1)")
fig.tight_layout(); fig.savefig(F / "figure1_registry_gap.png", dpi=300); plt.close(fig)

d = pd.read_csv(H / "checks" / "misspecification.csv")
S = [("none", 0.0), ("proportional to 1-lambda", 0.15), ("proportional to 1-lambda", 0.30), ("equal for all classes", 0.15),
     ("equal for all classes", 0.30), ("proportional to lambda", 0.15), ("proportional to lambda", 0.30)]
LAB = ["no bias", "∝ 1−λ, 0.15", "∝ 1−λ, 0.30", "equal, 0.15", "equal, 0.30", "∝ λ, 0.15", "∝ λ, 0.30"]
M = [("unadjusted", "o", "#444444"), ("registry", "s", "#0b5394"), ("equal shrinkage", "^", "#b45f06")]
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.6), sharey=True)
for a, tau, title in ((ax[0], 0.0, "A. No between-study heterogeneity"), (ax[1], 0.33, "B. τ = 0.33")):
    for j, (m, mk, col) in enumerate(M):
        v = [d[(d.tau.round(2) == tau) & (d.bias_model == s) & (d.B.round(2) == b) & (d.method == m)].rmse.iloc[0] for s, b in S]
        a.plot(v, np.arange(len(S)) + (j - 1) * 0.18, mk, color=col, ms=4.5, label=m)
    a.set_yticks(range(len(S)), LAB); a.set_title(title, fontsize=9, loc="left"); a.set_xlabel("Root mean squared error (HbA1c %)")
    a.grid(axis="x", color="#dddddd", lw=0.6)
ax[0].invert_yaxis(); ax[1].legend(frameon=False, fontsize=7, loc="upper right")
fig.tight_layout(); fig.savefig(F / "figure2_rmse.png", dpi=300); plt.close(fig)
print("ok")
