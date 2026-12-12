"""Figures for the revised paper. Usage: python -B figures.py"""
import sys
sys.dont_write_bytecode = True
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from paper_build import PAPER, REF, NAMES, P, csv

ESTS = ["shrunk_reml_dev", "adaptshrink_auto", "auto_blind", "adaptshrink_petgate", "adaptshrink_ens_calib",
        "adaptshrink_ens", "trim_and_fill", "henmi_copas", "reml_matched", "reml_hksj", "dl_hksj", "ubcma",
        "ubcma_blind", "adaptshrink_solo", "pet_peese"]
fig, axes = plt.subplots(1, 2, figsize=(9, 5.5), sharey=True)
y = range(len(ESTS))[::-1]
for ax, col, se, scale, label in ((axes[0], "rmse", "rmse_mcse", 1, "Root mean squared error"),
                                  (axes[1], "coverage", "coverage_mcse", 100, "Coverage of 95% intervals (%)")):
    for yi, e in zip(y, ESTS):
        colour = "#b2182b" if e.startswith(("shrunk", "reml_matched")) else ("#2166ac" if "auto" in e or "adaptshrink" in e else "#555555")
        ax.errorbar(scale * P(e, col), yi, xerr=1.96 * scale * P(e, se), fmt="o", color=colour, ms=5)
    ax.axvline(scale * P("adaptshrink_auto", col), color="#2166ac", lw=0.8, ls=":")
    ax.set_xlabel(label)
    ax.grid(axis="x", alpha=0.3)
axes[1].axvline(95, color="black", lw=0.8, ls="--")
axes[0].set_yticks(list(y), [NAMES[e] for e in ESTS])
fig.tight_layout()
fig.savefig(PAPER / "figures" / "review_figure1.png", dpi=200)
plt.close(fig)

s = csv(REF / "shrink_sensitivity.csv")
fig, ax = plt.subplots(figsize=(7, 4))
for col, label, ls in (("rmse", "All settings", "-"), ("rmse_mu0.0", "True effect 0", "--"),
                       ("rmse_mu0.3", "True effect 0.3", "-."), ("rmse_mu0.5", "True effect 0.5", ":")):
    ax.plot(s.c, s[col], ls=ls, color="black", label=label)
ax.axhline(P("adaptshrink_auto", "rmse"), color="#2166ac", label="AS-auto, all settings")
ax.set_xlabel("Factor c applied to the REML estimate")
ax.set_ylabel("Root mean squared error")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(PAPER / "figures" / "review_figure2.png", dpi=200)
print("figures written")
