"""Is the UBCMA convergence flag stable in the ORIGINAL code? Re-run the original code on the data sets
where fast.py and the saved output disagreed, with the outcomes multiplied by 1 + 1e-12."""
import warnings
from common import *
from common import _run_method
import heldout as OLD
warnings.filterwarnings("ignore")
d = pd.read_csv(ROOT / "validation" / "fast_vs_original_rep00_3.csv")
m = d[(d.method == "ubcma") & (d.conv_saved != d.conv_fast)]
cells, rows = OLD.grid(), []
for r in m.itertuples():
    c = cells[r.cell]
    spec = H.Spec(mu=c["mu"], tau=c["tau"], k=c["k"], quality_bias=c["quality"])
    gen = FB2.generate_logor if c["outcome"] == "logor" else H.generate
    df, _ = gen(c["mechanism"], "strong", spec, OLD.SEED + r.cell * 100000 + r.rep)
    for factor in (1 + 1e-12, 1 - 1e-12):
        data = dataset(df); data.y = data.y * factor
        o = _run_method("ubcma", data.y, data.se, None, data)
        rows.append(dict(rep=r.rep, cell=r.cell, factor=factor, conv_saved=r.conv_saved, conv_fast=r.conv_fast,
                         conv_perturbed=o["converged"], mu_saved=r.mu_saved, mu_perturbed=o["mu_hat"]))
out = pd.DataFrame(rows)
out.to_csv(ROOT / "validation" / "ubcma_flag_stability_original_code.csv", index=False)
g = out.groupby(["rep", "cell"]).apply(lambda x: bool((x.conv_perturbed != x.conv_saved).any()), include_groups=False)
print(f"original code changed its own flag after a 1e-12 perturbation in {int(g.sum())} of {len(g)} data sets")
