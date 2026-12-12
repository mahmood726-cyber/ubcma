"""Figure 3: network selection simulation. Reads results/network/selection_sim.csv."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
d = pd.read_csv(ROOT / "results" / "network" / "selection_sim.csv")
series = [("unadjusted", "Unadjusted", "o", "black"),
          ("registry, record-level kappa", "Registry class weights", "s", "#1f5fa8"),
          ("equal shrinkage, record-level kappa", "Equal shrinkage", "x", "#c0392b")]
scales = [1.0, 0.5, 0.25]
taus = sorted(d.tau.unique())
keys = [(s, t, m) for s in scales for t in taus for m in ("none", "step", "copas")]
labels = [f"effect x{s:g}, tau {t:g}, {m if m != 'copas' else 'Copas'}" for s, t, m in keys]
fig, axes = plt.subplots(1, 2, figsize=(10, 7), sharey=True)
for ax, col, title in zip(axes, ("bias_toward_benefit", "rmse"), ("A. Mean bias toward benefit", "B. Root mean squared error")):
    for method, name, marker, colour in series:
        g = d[d.method == method].set_index(["effect_scale", "tau", "selection"])
        ax.plot([g.loc[k, col] for k in keys], range(len(keys)), marker, color=colour, label=name,
                mfc="none", linestyle="none", markersize=7 if marker != "x" else 6)
    ax.set_title(title, fontsize=11)
    ax.grid(axis="y", alpha=0.3)
    ax.set_xlabel("HbA1c percentage points")
axes[0].axvline(0, color="grey", linewidth=0.8)
axes[0].set_yticks(range(len(keys)), labels, fontsize=8)
axes[0].invert_yaxis()
axes[1].legend(fontsize=8, loc="lower right")
fig.tight_layout()
fig.savefig(ROOT / "figures" / "figure3_network_selection.png", dpi=600)
