"""Compare the fast code (fast.py) with the saved output of the original code on the
held-out data sets computed on 8 December 2026 (same seeds). Prints and saves agreement only.
Usage: python validate_fast.py <first_rep> <n_reps>"""
import sys, time
from common import *
import fast
import heldout as OLD

fast.install()
first, n = int(sys.argv[1]), int(sys.argv[2])
rows, t0 = [], time.time()
cells = OLD.grid()
for rep in range(first, first + n):
    for i, c in enumerate(cells):
        saved = pd.read_csv(OLD.OUT / f"rep{rep:02d}" / f"cell_{i:03d}.csv").set_index("method")
        spec = H.Spec(mu=c["mu"], tau=c["tau"], k=c["k"], quality_bias=c["quality"])
        gen = FB2.generate_logor if c["outcome"] == "logor" else H.generate
        df, mu_true = gen(c["mechanism"], "strong", spec, OLD.SEED + i * 100000 + rep)
        y, se, qs = df.yi.to_numpy(), df.sei.to_numpy(), df.quality_score.to_numpy()
        data = dataset(df)
        res = {m: fast.run_method(m, y, se, qs, data) for m in PANEL}
        derive(res, y, se)
        for m in PANEL + DERIVED:
            s, r = saved.loc[m], res[m]
            rows.append(dict(rep=rep, cell=i, method=m, conv_saved=bool(s.converged), conv_fast=bool(r["converged"]),
                             mu_saved=s.mu_hat, mu_fast=r["mu_hat"], lo_saved=s.ci_low, lo_fast=r["ci_low"],
                             hi_saved=s.ci_high, hi_fast=r["ci_high"], true_mu=mu_true))
d = pd.DataFrame(rows)
(ROOT / "validation").mkdir(exist_ok=True)
d.to_csv(ROOT / "validation" / f"fast_vs_original_rep{first:02d}_{n}.csv", index=False)
secs = time.time() - t0
print(f"{n * len(cells)} data sets, {secs / (n * len(cells)):.3f} s each")
for m, g in d.groupby("method", sort=False):
    out = []
    for a in ("mu", "lo", "hi"):
        x, z = g[a + "_saved"].to_numpy(float), g[a + "_fast"].to_numpy(float)
        both = np.isfinite(x) & np.isfinite(z)
        diff = np.abs(x[both] - z[both])
        out.append((a, float(np.median(diff)), float(np.quantile(diff, 0.99)), float(diff.max()),
                    int((np.isfinite(x) != np.isfinite(z)).sum())))
    cov = lambda s: ((g["lo_" + s] <= g.true_mu) & (g.true_mu <= g["hi_" + s]) & g["conv_" + s])
    print(f"{m:22s} conv mismatch {int((g.conv_saved != g.conv_fast).sum()):3d} cover mismatch {int((cov('saved') != cov('fast')).sum()):3d} | "
          + " ".join(f"{a}: med {md:.1e} p99 {p9:.1e} max {mx:.1e} nan {nn}" for a, md, p9, mx, nn in out))
