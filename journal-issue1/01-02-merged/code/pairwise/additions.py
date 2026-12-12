"""Added analyses on the pairwise study (ANALYSIS_ADDITIONS.md, parts A and C) and re-run checks.

python additions.py export <dir>   regenerate replicates 0-24 of the amended generator, check REML against saved
python additions.py refit          refit every method on replicate 0 of all 96 scenarios, compare with saved
python additions.py score <dir>    score Copas-Shi (copas_*.csv in <dir>, made by copas_run.R)
python additions.py failures       coverage with failed fits counted as not covering
Writes aggregate files to ../../results/pairwise/."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "run"))
from common import *  # noqa: E402,F403
import amended as A  # noqa: E402
import fast  # noqa: E402

SAVED = HERE.parents[2] / "01-adaptshrink" / "code" / "results" / "heldout2"
OUT = HERE.parents[1] / "results" / "pairwise"
NREP_SUB = 25
SEL = {i for i, c in enumerate(A.CELLS) if c["mechanism"] != "none"}


def folder(i):
    return SAVED / ("amended" if i in SEL else "shared") / f"cell_{i:03d}"


def saved(i, blocks):
    return pd.concat([pd.read_csv(folder(i) / f"block_{b:03d}.csv") for b in range(blocks)], ignore_index=True)


def export(dest):
    fast.install()
    rows, meta, maxdiff = [], [], 0.0
    for i in range(96):
        s = saved(i, 3)
        s = s[(s.method == "reml_hksj") & (s.rep < NREP_SUB)].set_index("rep")
        for rep in range(NREP_SUB):
            df, mu, _ = A.make_data("amended" if i in SEL else "shared", i, rep)
            y, se, qs = df.yi.to_numpy(), df.sei.to_numpy(), df.quality_score.to_numpy()
            r = fast.run_method("reml_hksj", y, se, qs, dataset(df))
            for k in ("mu_hat", "ci_low", "ci_high"):
                maxdiff = max(maxdiff, abs(r[k] - s.loc[rep, k]))
            assert len(y) == s.loc[rep, "k_obs"], (i, rep)
            rows.append(pd.DataFrame(dict(cell=i, rep=rep, yi=y, sei=se)))
        print("cell", i, flush=True)
    assert maxdiff < 1e-10, maxdiff
    pd.concat(rows).to_csv(Path(dest) / "subset_data.csv", index=False)
    (OUT / "regeneration_check.txt").write_text(
        f"data sets regenerated: {96 * NREP_SUB}\nmax abs difference in REML estimate/limits vs saved: {maxdiff:.3g}\n")


def refit():
    fast.install()
    out = []
    for i in range(96):
        gen = "amended" if i in SEL else "shared"
        new = pd.DataFrame(A.one(gen, i, 0), columns=A.COLS)
        old = saved(i, 1)
        old = old[old.rep == 0]
        m = new.merge(old, on=["cell", "rep", "method"], suffixes=("_new", "_old"))
        assert len(m) == len(new)
        for r in m.itertuples():
            d = max(abs(getattr(r, k + "_new") - getattr(r, k + "_old")) for k in ("mu_hat", "ci_low", "ci_high"))
            out.append(dict(cell=i, method=r.method, maxdiff=d,
                            same_flag=int(r.converged_new) == int(r.converged_old)))
        print("cell", i, flush=True)
    o = pd.DataFrame(out)
    g = o.groupby("method").agg(n=("maxdiff", "size"), median_diff=("maxdiff", "median"), max_diff=("maxdiff", "max"),
                                within_1e_8=("maxdiff", lambda x: int((x < 1e-8).sum())),
                                flag_differs=("same_flag", lambda x: int((~x).sum())))
    g.to_csv(OUT / "refit_check.csv")
    print(g.to_string())


def _meas(d):
    d = d.copy()
    ok = d.converged.astype(bool) & np.isfinite(d.mu_hat) & np.isfinite(d.ci_low) & np.isfinite(d.ci_high)
    d = d[ok]
    d["err"] = d.mu_hat - d.true_mu
    d["sq"] = d.err ** 2
    d["cov"] = ((d.ci_low <= d.true_mu) & (d.true_mu <= d.ci_high)).astype(float)
    d["width"] = d.ci_high - d.ci_low
    d["score"] = d.width + 40 * (np.maximum(d.ci_low - d.true_mu, 0) + np.maximum(d.true_mu - d.ci_high, 0))
    return d


def score(dest):
    cp = pd.concat([pd.read_csv(p) for p in sorted(Path(dest).glob("copas_*.csv"))], ignore_index=True)
    assert len(cp) == 96 * NREP_SUB and not cp.duplicated(["cell", "rep"]).any(), len(cp)
    # width-matched REML: per-scenario factor from all replicates of the main run, as in score2.py
    frames = []
    for i in range(96):
        s = saved(i, 100)
        s = s[s.method.isin(["reml_hksj", "adaptshrink_auto"])]
        re_ = s[s.method == "reml_hksj"].set_index("rep")
        au = s[s.method == "adaptshrink_auto"].set_index("rep").reindex(re_.index)
        ok = au.converged.astype(bool) & np.isfinite(au.ci_low) & np.isfinite(au.ci_high)
        f = (au.ci_high - au.ci_low)[ok].mean() / (re_.ci_high - re_.ci_low)[ok].mean()
        sub = s[s.rep < NREP_SUB].drop(columns="gen")
        wm = sub[sub.method == "reml_hksj"].copy()
        h = (wm.ci_high - wm.ci_low) / 2 * f
        wm["ci_low"], wm["ci_high"], wm["method"] = wm.mu_hat - h, wm.mu_hat + h, "re_matched"
        truth = wm.set_index("rep").true_mu
        c = cp[cp.cell == i].copy()
        c["true_mu"] = truth.reindex(c.rep).to_numpy()
        c["method"] = "copas_shi"
        frames += [sub, wm, c]
    d = pd.concat(frames, ignore_index=True)
    m = _meas(d)
    methods = ["reml_hksj", "re_matched", "adaptshrink_auto", "copas_shi"]
    common = m[m.method == "copas_shi"][["cell", "rep"]]          # data sets where Copas-Shi returned a result
    m = m.merge(common, on=["cell", "rep"])
    mech = {i: c["mechanism"] for i, c in enumerate(A.CELLS)}
    m["selection"] = m.cell.map(mech)
    rows = []
    for stratum, g in [("all", m)] + [(k, v) for k, v in m.groupby("selection")]:
        cell = g.groupby(["method", "cell"])[["err", "sq", "cov", "width", "score"]].mean()
        nrep = g.groupby(["method", "cell"]).size()
        var = g.groupby(["method", "cell"])["cov"].var(ddof=1) / nrep
        for name in methods:
            c = cell.loc[name]
            rows.append(dict(stratum=stratum, method=name, scenarios=len(c), datasets=int(nrep.loc[name].sum()),
                             bias=c.err.mean(), rmse=np.sqrt(c.sq.mean()), cov=c["cov"].mean(),
                             cov_mcse=np.sqrt(var.loc[name].sum()) / len(c), width=c.width.mean(),
                             score=c.score.mean()))
    pd.DataFrame(rows).to_csv(OUT / "copas_subset.csv", index=False)
    # paired differences, Copas-Shi minus each comparator
    w = m.set_index(["cell", "rep", "method"])[["cov", "sq", "score"]].unstack("method")
    pr = []
    for other in methods[:3]:
        for meas in ("cov", "sq", "score"):
            diff = (w[(meas, "copas_shi")] - w[(meas, other)]).dropna()
            gm = diff.groupby(level="cell")
            pr.append(dict(other=other, measure=meas, diff=gm.mean().mean(),
                           mcse=np.sqrt((gm.var(ddof=1) / gm.size()).sum()) / gm.ngroups))
    pd.DataFrame(pr).to_csv(OUT / "copas_paired.csv", index=False)
    c = cp
    fail = int((~(c.converged.astype(bool) & np.isfinite(c.mu_hat) & np.isfinite(c.ci_low))).sum())
    allcov = _meas(c.assign(true_mu=d[d.method == "copas_shi"].set_index(["cell", "rep"]).true_mu
                            .reindex(pd.MultiIndex.from_frame(c[["cell", "rep"]])).to_numpy()))
    cov_fail = allcov.groupby("cell")["cov"].sum().reindex(range(96), fill_value=0).div(NREP_SUB).mean()
    pd.DataFrame([dict(datasets=len(c), failed=fail, failed_pct=100 * fail / len(c),
                       coverage_failures_counted=cov_fail)]).to_csv(OUT / "copas_failures.csv", index=False)
    print(pd.DataFrame(rows).round(4).to_string(index=False))
    print(pd.DataFrame(pr).round(4).to_string(index=False), "\nfailed", fail)


def failures():
    frames = [saved(i, 100) for i in range(96)]
    d = pd.concat(frames, ignore_index=True)
    ok = d.converged.astype(bool) & np.isfinite(d.mu_hat) & np.isfinite(d.ci_low) & np.isfinite(d.ci_high)
    d["cov_fail"] = (ok & (d.ci_low <= d.true_mu) & (d.true_mu <= d.ci_high)).astype(float)
    d["usable"] = ok.astype(float)
    g = d.groupby(["method", "cell"])[["cov_fail", "usable"]].mean().groupby("method").mean()
    g.to_csv(OUT / "failures_as_failures.csv")
    print(g.round(4).to_string())


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    cmd = sys.argv[1]
    {"export": lambda: export(sys.argv[2]), "refit": refit, "score": lambda: score(sys.argv[2]),
     "failures": failures}[cmd]()
