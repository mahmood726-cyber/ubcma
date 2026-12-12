"""Score check 2. Usage: python -B check2_score.py <cache dir>"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:2]
import check1_shrink as C1  # noqa: E402

blind = pd.concat([pd.read_csv(p) for p in sorted((HERE / "ubcma_blind").glob("part_*.csv"))], ignore_index=True)
assert not blind.duplicated(["gen", "cell", "rep"]).any() and len(blind) == 160000
k = C1.constants(C1.development())


def rows_for(gen):
    d = C1.heldout_rows(gen)
    s = C1.heldout_rows("shared")
    d = pd.concat([d[d.cell.isin(C1.SEL)], s[s.cell.isin(C1.NON)]], ignore_index=True)
    b = blind[((blind.gen == gen) & blind.cell.isin(C1.SEL)) | (blind.gen == "shared")]
    b = b.set_index(["cell", "rep"]).sort_index()
    frames = {}
    for tag, m in (("auto_given", C1.AS), ("reml", C1.RE), ("ubcma_given", "ubcma")):
        frames[tag] = d[d.method == m].set_index(["cell", "rep"]).sort_index()[
            ["true_mu", "mu_hat", "ci_low", "ci_high", "converged"]]
    truth = frames["reml"].true_mu
    for tag, p in (("auto_blind", "a"), ("ubcma_blind", "u")):
        f = b[[f"{p}_mu", f"{p}_lo", f"{p}_hi", f"{p}_conv"]].copy()
        f.columns = ["mu_hat", "ci_low", "ci_high", "converged"]
        f["true_mu"] = truth.reindex(f.index)
        frames[tag] = f
    r = frames["reml"]
    half = (r.ci_high - r.ci_low) / 2
    for tag, c, f in (("shrunk_dev_widened", k["c_A"], k["f"]),):
        frames[tag] = r.assign(mu_hat=c * r.mu_hat, ci_low=c * r.mu_hat - f * half, ci_high=c * r.mu_hat + f * half)
    for tag, a in (("reml_matched_given", "auto_given"), ("reml_matched_blind", "auto_blind")):
        a = frames[a]
        fac = ((a.ci_high - a.ci_low).groupby(level="cell").mean() / (2 * half).groupby(level="cell").mean())
        h = half * fac.reindex(half.index.get_level_values("cell")).to_numpy()
        frames[tag] = r.assign(ci_low=r.mu_hat - h, ci_high=r.mu_hat + h)
    return frames


def measures(f):
    f = f[C1.usable(f)]
    err = f.mu_hat - f.true_mu
    w = f.ci_high - f.ci_low
    return pd.DataFrame({"sq": err ** 2, "err": err,
                         "cov": ((f.ci_low <= f.true_mu) & (f.true_mu <= f.ci_high)).astype(float), "width": w,
                         "score": w + 40 * (np.maximum(f.ci_low - f.true_mu, 0) + np.maximum(f.true_mu - f.ci_high, 0))})


out, pairs = [], []
for gen in ("amended", "original"):
    M = {t: measures(f) for t, f in rows_for(gen).items()}
    subsets = {"all": range(96),
               "quality present": [i for i, c in enumerate(C1.CELLS) if c["quality"] != "none"],
               "quality absent": [i for i, c in enumerate(C1.CELLS) if c["quality"] == "none"]}
    for sub, cells in subsets.items():
        for t, m in M.items():
            g = m.groupby(level="cell").mean().loc[list(cells)].mean()
            out.append(dict(gen=gen, subset=sub, estimator=t, rmse=np.sqrt(g.sq), bias=g.err, coverage=g["cov"],
                            width=g.width, interval_score=g.score))
        for a, b in (("auto_blind", "reml_matched_blind"), ("auto_given", "reml_matched_given"),
                     ("auto_blind", "shrunk_dev_widened"), ("auto_given", "shrunk_dev_widened"),
                     ("auto_blind", "reml"), ("auto_blind", "auto_given")):
            j = M[a].join(M[b], how="inner", lsuffix="_a", rsuffix="_b")
            j = j[j.index.get_level_values("cell").isin(cells)]
            diff = pd.DataFrame({v: j[v + "_a"] - j[v + "_b"] for v in ("sq", "cov", "score")})
            st = diff.groupby(level="cell").agg(["mean", "var", "count"])
            msq = j.groupby(level="cell")[["sq_a", "sq_b"]].mean().mean()
            n = len(st)
            se = {v: np.sqrt((st[(v, "var")] / st[(v, "count")]).sum()) / n for v in ("sq", "cov", "score")}
            ra, rb = np.sqrt(msq.sq_a), np.sqrt(msq.sq_b)
            pairs.append(dict(gen=gen, subset=sub, first=a, second=b, d_rmse=ra - rb, d_rmse_mcse=se["sq"] / (ra + rb),
                              d_cov=st[("cov", "mean")].mean(), d_cov_mcse=se["cov"],
                              d_score=st[("score", "mean")].mean(), d_score_mcse=se["score"]))
o, p = pd.DataFrame(out), pd.DataFrame(pairs)
o.to_csv(HERE / "check2_results.csv", index=False)
p.to_csv(HERE / "check2_paired.csv", index=False)
pd.set_option("display.width", 200)
print(o.round(4).to_string(index=False))
print(p.round(4).to_string(index=False))
