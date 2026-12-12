"""Check 3: which comparators are numerically broken, from the saved amended-generator results.

Usage: python -B check3_broken.py <cache dir>  (cache written by check1_shrink.py)"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
CACHE = Path(sys.argv[1])
sys.path.insert(0, str(HERE.parents[1] / "code" / "pairwise" / "run"))
import heldout  # noqa: E402

CELLS = heldout.grid()
NON = [i for i, c in enumerate(CELLS) if c["mechanism"] == "none"]
d = pd.concat([pd.read_pickle(CACHE / "heldout_amended.pkl"),
               pd.read_pickle(CACHE / "heldout_shared.pkl").query("cell in @NON")], ignore_index=True)
d = d[~((d.cell.isin(NON)) & d.duplicated(["cell", "rep", "method"]))]
d["method"] = d.method.astype(str)
ok = d.converged.astype(bool) & np.isfinite(d.mu_hat) & np.isfinite(d.ci_low) & np.isfinite(d.ci_high)
reml = d[d.method == "reml_hksj"].set_index(["cell", "rep"]).mu_hat
rows = []
for m, g in d.groupby("method"):
    u = g[ok.loc[g.index]]
    err = (u.mu_hat - u.true_mu).abs()
    sq = err ** 2
    far = (u.mu_hat.to_numpy() - reml.reindex(pd.MultiIndex.from_frame(u[["cell", "rep"]])).to_numpy())
    width = u.ci_high - u.ci_low
    rows.append(dict(method=m, data_sets=len(g), no_usable_fit_pct=100 * (1 - len(u) / len(g)),
                     not_converged_pct=100 * (1 - g.converged.astype(bool).mean()),
                     nonfinite_pct=100 * (~(np.isfinite(g.mu_hat) & np.isfinite(g.ci_low) & np.isfinite(g.ci_high))).mean(),
                     rmse=np.sqrt(sq.groupby(u.cell).mean().mean()), median_abs_error=err.median(),
                     abs_error_over_1=int((err > 1).sum()), abs_error_over_5=int((err > 5).sum()),
                     max_abs_error=err.max(), share_sq_error_from_over_1=float(sq[err > 1].sum() / sq.sum()),
                     rmse_without_over_1=np.sqrt(sq[err <= 1].groupby(u.cell[err <= 1]).mean().mean()),
                     differs_from_reml_by_over_1=int((np.abs(far) > 1).sum()),
                     width_over_5=int((width > 5).sum())))
res = pd.DataFrame(rows).sort_values("rmse", ascending=False)
res.to_csv(HERE / "check3_broken.csv", index=False)
pd.set_option("display.width", 250)
print(res.round(4).to_string(index=False))
