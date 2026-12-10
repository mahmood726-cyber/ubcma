"""Figures from results/tables and results/magnesium_corrected.json."""
import json
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
TAB, F = ROOT / "results" / "tables", ROOT.parent / "figures"
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
NAMES = {"dl_hksj": "DL + HKSJ", "reml_hksj": "REML + HKSJ", "trim_and_fill": "Trim and fill", "pet_peese": "PET-PEESE",
         "henmi_copas": "Henmi-Copas", "vevea_hedges": "Step selection model", "p_curve": "p-curve",
         "p_uniform_star": "p-uniform*-type", "ubcma": "UBCMA", "adaptshrink_solo": "AS-solo", "adaptshrink_ens": "AS-ensemble",
         "adaptshrink_fast": "AS-fast", "adaptshrink_ens_calib": "AS-calibrated", "adaptshrink_petgate": "AS-gated",
         "adaptshrink_auto": "AS-auto"}
ORDER = list(NAMES)

def col(m):
    return "#0b5394" if m.startswith("adaptshrink") else "#666666"

# Figures 1 and 2 (held-out evaluation) are made by make_figures2.py from results/tables2.
pos = np.arange(len(ORDER))[::-1]

# Figure 3: magnesium
mg = json.load(open(ROOT / "results" / "magnesium_corrected.json"))
est, meta = mg["estimates"], mg["meta"]
fig, a = plt.subplots(figsize=(7.2, 3.8))
for p, m in zip(pos, ORDER):
    e = est[m]
    lo, hi = max(e["lo"], -1.2), min(e["hi"], 0.6)
    a.plot([lo, hi], [p, p], color=col(m), lw=1.2)
    a.plot(e["logor"], p, "o", ms=4, color=col(m))
    if e["hi"] > 0.6:
        a.annotate("", (0.65, p), (0.58, p), arrowprops=dict(arrowstyle="->", color=col(m)))
a.axvline(0, color="black", lw=0.6)
a.axvline(meta["mega_logor"], color="#990000", lw=1, ls="--")
a.set_yticks(pos, [NAMES[m] for m in ORDER]); a.set_xlim(-1.2, 0.7)
a.set_xlabel("Log odds ratio for death, magnesium vs control (below 0 favours magnesium)")
fig.tight_layout(); fig.savefig(F / "figure3_magnesium.png", dpi=300); plt.close(fig)
print("ok")
