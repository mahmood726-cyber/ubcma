"""Check 1: REML shrunk by a constant chosen on development data only, against AdaptShrink-auto.

Usage: python -B check1_shrink.py <cache dir>"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
MERGED = HERE.parents[1]
SRC = MERGED.parent / "01-adaptshrink" / "code"
sys.path.insert(0, str(MERGED / "code" / "pairwise" / "run"))
import heldout  # noqa: E402  (scenario grid)

CACHE = Path(sys.argv[1])
CELLS = heldout.grid()
SEL = [i for i, c in enumerate(CELLS) if c["mechanism"] != "none"]
NON = [i for i, c in enumerate(CELLS) if c["mechanism"] == "none"]
AS, RE = "adaptshrink_auto", "reml_hksj"


def usable(d):
    return d.converged.astype(bool) & np.isfinite(d.mu_hat) & np.isfinite(d.ci_low) & np.isfinite(d.ci_high)


def heldout_rows(gen):
    """All saved rows of one folder, cached outside the project."""
    p = CACHE / f"heldout_{gen}.pkl"
    if p.exists():
        return pd.read_pickle(p)
    files = sorted((SRC / "results" / "heldout2" / gen).glob("cell_*/block_*.csv"))
    d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True).drop(columns="gen")
    d["method"] = d.method.astype("category")
    d.to_pickle(p)
    return d


# ---------------------------------------------------------------- development constants
def development():
    parts = []
    for name in ("v1", "c2", "l2"):
        d = pd.read_csv(SRC / "results" / "orig_grids_corrected" / f"{name}.csv")
        d["scen"] = name + "|" + d[["mu", "tau", "k", "mechanism", "strength", "outcome"]].astype(str).agg("|".join, axis=1)
        d = d[d.method.isin([AS, RE]) & usable(d)]
        a = d[d.method == AS].set_index(["scen", "rep"])
        r = d[d.method == RE].set_index(["scen", "rep"])
        j = r[["true_mu", "mu_hat", "ci_low", "ci_high"]].join(a[["mu_hat", "ci_low", "ci_high"]], rsuffix="_as", how="inner")
        j["grid"] = name
        parts.append(j.reset_index())
    return pd.concat(parts, ignore_index=True)


def constants(j):
    j = j.assign(rr=j.mu_hat ** 2, rm=j.mu_hat * j.true_mu, diff=j.mu_hat - j.mu_hat_as, bias=j.mu_hat - j.true_mu,
                 w=j.ci_high - j.ci_low, wa=j.ci_high_as - j.ci_low_as)
    m = j.groupby("scen")[["mu_hat", "mu_hat_as", "rr", "rm", "diff", "bias", "w", "wa"]].mean().mean()
    return dict(c_A=m.mu_hat_as / m.mu_hat, c_B=m.rm / m.rr, d_C=m["diff"], d_D=m.bias, f=m.wa / m.w,
                scenarios=j.scen.nunique(), data_sets=len(j))


# ---------------------------------------------------------------- held-out scoring
def score(d, lo, hi, est):
    err = est - d.true_mu.to_numpy()
    cov = ((lo <= d.true_mu.to_numpy()) & (d.true_mu.to_numpy() <= hi)).astype(float)
    isc = (hi - lo) + 40 * (np.maximum(lo - d.true_mu.to_numpy(), 0) + np.maximum(d.true_mu.to_numpy() - hi, 0))
    return pd.DataFrame({"cell": d.cell.to_numpy(), "sq": err ** 2, "err": err, "cov": cov,
                         "width": hi - lo, "score": isc})


def variants(a, r, k):
    """a, r: AS-auto and REML rows of the same data sets (both usable)."""
    mu = r.mu_hat.to_numpy()
    half = ((r.ci_high - r.ci_low) / 2).to_numpy()
    half_as = ((a.ci_high - a.ci_low) / 2).to_numpy()
    out = {"adaptshrink_auto": (a.ci_low.to_numpy(), a.ci_high.to_numpy(), a.mu_hat.to_numpy()),
           "reml": (mu - half, mu + half, mu)}
    ests = {"A": k["c_A"] * mu, "B": k["c_B"] * mu, "C": mu - k["d_C"], "D": mu - k["d_D"]}
    for tag, e in ests.items():
        for iv, h in (("reml_width", half), ("dev_widened", half * k["f"]), ("as_width", half_as)):
            out[f"{tag}_{iv}"] = (e - h, e + h, e)
    return out


STRATA = {"all": lambda c: "all", "mu": lambda c: c["mu"], "mechanism": lambda c: c["mechanism"],
          "quality": lambda c: c["quality"], "tau": lambda c: c["tau"], "k": lambda c: c["k"],
          "outcome": lambda c: c["outcome"]}


def heldout_eval(gen, k):
    d = heldout_rows("amended" if gen == "amended" else "original")
    s = heldout_rows("shared")
    d = pd.concat([d[d.cell.isin(SEL)], s[s.cell.isin(NON)]], ignore_index=True)
    d = d[d.method.isin([AS, RE]) & usable(d)]
    a = d[d.method == AS].set_index(["cell", "rep"]).sort_index()
    r = d[d.method == RE].set_index(["cell", "rep"]).sort_index()
    idx = a.index.intersection(r.index)
    a, r = a.loc[idx].reset_index(), r.loc[idx].reset_index()
    V = variants(a, r, k)
    base = score(a, *V["adaptshrink_auto"])
    rows = []
    for name, v in V.items():
        t = score(r, *v)
        g = t.groupby("cell")[["sq", "err", "cov", "width", "score"]].mean()
        diff = (base[["sq", "cov", "score"]] - t[["sq", "cov", "score"]]).assign(cell=base.cell)
        dg = diff.groupby("cell").agg(["mean", "var", "count"])
        gb = base.groupby("cell").sq.mean()
        for sname, fn in STRATA.items():
            levels = {}
            for i, c in enumerate(CELLS):
                levels.setdefault(str(fn(c)), []).append(i)
            for level, cells in levels.items():
                m = g.loc[cells].mean()
                n = len(cells)
                se = {v2: np.sqrt((dg.loc[cells, (v2, "var")] / dg.loc[cells, (v2, "count")]).sum()) / n
                      for v2 in ("sq", "cov", "score")}
                rmse, rmse_as = np.sqrt(m.sq), np.sqrt(gb.loc[cells].mean())
                rows.append(dict(gen=gen, stratum=sname, level=level, estimator=name, scenarios=n,
                                 data_sets=int(dg.loc[cells, ("sq", "count")].sum()),
                                 rmse=rmse, bias=m.err, coverage=m["cov"], width=m.width, interval_score=m.score,
                                 as_minus_this_rmse=rmse_as - rmse,
                                 as_minus_this_rmse_mcse=se["sq"] / (rmse + rmse_as),
                                 as_minus_this_cov_mcse=se["cov"], as_minus_this_score_mcse=se["score"],
                                 scenarios_as_lower_rmse=int((np.sqrt(gb.loc[cells]) < np.sqrt(g.loc[cells, "sq"])).sum())))
    return rows


if __name__ == "__main__":
    j = development()
    k = constants(j)
    per_grid = {n: constants(j[j.grid == n]) for n in ("v1", "c2", "l2")}
    pd.DataFrame([dict(source="all", **k)] + [dict(source=n, **v) for n, v in per_grid.items()]).to_csv(
        HERE / "check1_dev_constants.csv", index=False)
    print(pd.read_csv(HERE / "check1_dev_constants.csv").to_string(index=False))
    rows = []
    for gen in ("amended", "original"):
        rows += heldout_eval(gen, k)
    res = pd.DataFrame(rows)
    res.to_csv(HERE / "check1_results.csv", index=False)
    cols = ["estimator", "data_sets", "rmse", "bias", "coverage", "width", "interval_score",
            "as_minus_this_rmse", "as_minus_this_rmse_mcse", "scenarios_as_lower_rmse"]
    for gen in ("amended", "original"):
        print("\n==", gen, "all")
        print(res[(res.gen == gen) & (res.stratum == "all")][cols].to_string(index=False))
    # sensitivity (uses held-out data, labelled as such): how wide is the range of constants that beats AS-auto?
    d = heldout_rows("amended"); s = heldout_rows("shared")
    d = pd.concat([d[d.cell.isin(SEL)], s[s.cell.isin(NON)]], ignore_index=True)
    r = d[(d.method == RE) & usable(d)]
    a = d[(d.method == AS) & usable(d)]
    target = np.sqrt(((a.mu_hat - a.true_mu) ** 2).groupby(a.cell).mean().mean())
    sens = [dict(c=c, rmse=np.sqrt(((c * r.mu_hat - r.true_mu) ** 2).groupby(r.cell).mean().mean()), as_auto=target)
            for c in np.round(np.arange(0.60, 1.001, 0.02), 2)]
    pd.DataFrame(sens).to_csv(HERE / "check1_heldout_sensitivity.csv", index=False)
    print(pd.DataFrame(sens).to_string(index=False))
