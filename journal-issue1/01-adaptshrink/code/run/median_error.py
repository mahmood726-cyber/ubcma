"""Added 17 December 2026 (panel round 2). Median absolute error of each method in Table 1 and of its
matched shrunk REML, and AS-auto's RMSE on the same data sets. Reads saved per-repeat files only.
Usage: python -B median_error.py  ->  ../results/referee/median_error.csv"""
from pathlib import Path
import numpy as np, pandas as pd

RES = Path(__file__).resolve().parents[1] / "results"
REF = RES / "referee"
HELD = RES / "heldout2"
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import heldout  # noqa: E402

SEL = [i for i, c in enumerate(heldout.grid()) if c["mechanism"] != "none"]


def raw(folder, cells):
    return pd.concat([pd.read_csv(f) for i in cells for f in sorted((HELD / folder / f"cell_{i:03d}").glob("block_*.csv"))],
                     ignore_index=True)


def ok(f):
    f = f[f.converged.astype(float) == 1]
    return f[np.isfinite(f.mu_hat) & np.isfinite(f.ci_low) & np.isfinite(f.ci_high)]


d = pd.concat([raw("amended", SEL), raw("shared", [i for i in range(96) if i not in SEL])], ignore_index=True)
M = {m: g for m, g in d.groupby("method")}
reml = M["reml_hksj"]
truth = reml[["cell", "rep", "true_mu"]]
pk = pd.concat([pd.read_csv(f) for f in sorted((REF / "r_comparators").glob("r_*.csv"))])
extra = pd.concat([pk, pd.read_csv(REF / "copas_reps.csv").assign(method="copas_shi"),
                   pd.read_csv(REF / "limit_reps.csv").assign(method="limitmeta")])
for m, g in extra.groupby("method"):
    M[m] = g.drop(columns="method").merge(truth, on=["cell", "rep"])
bench = pd.read_csv(REF / "benchmarks.csv")
bench = bench[(bench.gen == "amended") & (bench.benchmark == "test_matched")].set_index("method")
auto = ok(M["adaptshrink_auto"])[["cell", "rep", "mu_hat"]].rename(columns={"mu_hat": "auto"})


def rmse(j, col):
    return np.sqrt(((j[col] - j.true_mu) ** 2).groupby(j.cell).mean().mean())


rows = []
for m in ("trim_and_fill", "trimfill_re", "pet_peese", "henmi_copas", "selmodel", "puni_star", "limitmeta", "copas_shi"):
    j = ok(M[m])[["cell", "rep", "mu_hat"]].merge(reml[["cell", "rep", "mu_hat", "true_mu"]].rename(columns={"mu_hat": "re"}),
                                                  on=["cell", "rep"]).merge(auto, on=["cell", "rep"])
    rows.append(dict(method=m, data_sets=len(j), medae=(j.mu_hat - j.true_mu).abs().median(),
                     medae_shrunk=(bench.c[m] * j.re - j.true_mu).abs().median(),
                     medae_auto=(j.auto - j.true_mu).abs().median(), rmse=rmse(j, "mu_hat"), rmse_auto=rmse(j, "auto")))
out = pd.DataFrame(rows)
out.to_csv(REF / "median_error.csv", index=False)
print(out.round(4).to_string(index=False))
