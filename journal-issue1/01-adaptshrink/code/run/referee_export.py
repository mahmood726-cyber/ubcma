"""Regenerate replicates 0..N-1 of all 96 scenarios of the amended generator, for the R comparators.

Usage: python -B referee_export.py <N> <out.csv>   (checks REML against the saved rows)"""
import sys, warnings
from pathlib import Path
sys.dont_write_bytecode = True
from common import *  # noqa: F403
from common import _run_method
import amended as A

warnings.filterwarnings("ignore")
n, dest = int(sys.argv[1]), Path(sys.argv[2])
saved_root = ROOT / "results" / "heldout2"
rows, worst = [], 0.0
for i, c in enumerate(A.CELLS):
    gen = "amended" if c["mechanism"] != "none" else "shared"
    s = pd.concat([pd.read_csv(saved_root / gen / f"cell_{i:03d}" / f"block_{b:03d}.csv")
                   for b in range((n + 9) // 10)])
    s = s[s.method == "reml_hksj"].set_index("rep")
    for rep in range(n):
        df, _, _ = A.make_data(gen, i, rep)
        y, se = df.yi.to_numpy(), df.sei.to_numpy()
        assert len(y) == s.loc[rep, "k_obs"]
        if rep < 2:
            r = _run_method("reml_hksj", y, se, df.quality_score.to_numpy(), dataset(df))
            worst = max(worst, abs(r["mu_hat"] - s.loc[rep, "mu_hat"]))
        rows.append(pd.DataFrame(dict(cell=i, rep=rep, yi=y, sei=se)))
assert worst < 1e-10, worst
pd.concat(rows).to_csv(dest, index=False)
print("data sets", len(rows), "worst REML difference", worst)
