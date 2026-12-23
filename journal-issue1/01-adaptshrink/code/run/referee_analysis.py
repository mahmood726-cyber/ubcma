"""Analyses added after the independent review (12 December 2026). Reads saved results only, except
for regenerating a few data sets to diagnose extreme estimates. Writes ../results/referee/*.csv.

Usage: python -B referee_analysis.py [cache dir]"""
import sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
from common import *  # noqa: F403
import amended as A

SAVED = ROOT / "results" / "heldout2"
REF = ROOT / "results" / "referee"
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.gettempdir()) / "adaptshrink_cache"
CACHE.mkdir(parents=True, exist_ok=True)
CELLS = A.CELLS
SEL = [i for i, c in enumerate(CELLS) if c["mechanism"] != "none"]
NON = [i for i, c in enumerate(CELLS) if c["mechanism"] == "none"]
ALL = list(range(96))
AS, RE = "adaptshrink_auto", "reml_hksj"
COLS = ["true_mu", "mu_hat", "ci_low", "ci_high", "converged"]
DEV_METHODS = ["adaptshrink_auto", "adaptshrink_ens", "adaptshrink_ens_calib", "trim_and_fill", "pet_peese",
               "henmi_copas", "ubcma"]


def usable(d):
    return d.converged.astype(bool) & np.isfinite(d.mu_hat) & np.isfinite(d.ci_low) & np.isfinite(d.ci_high)


# ------------------------------------------------------------------ loading
def saved_rows(folder):
    p = CACHE / f"heldout_{folder}.pkl"
    if p.exists():
        return pd.read_pickle(p)
    files = sorted((SAVED / folder).glob("cell_*/block_*.csv"))
    d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True).drop(columns="gen")
    d.to_pickle(p)
    return d


def refit_rows(mode):
    d = pd.concat([pd.read_csv(p) for p in sorted((REF / f"ubcma_{mode}").glob("part_*.csv"))], ignore_index=True)
    assert not d.duplicated(["gen", "cell", "rep"]).any()
    assert d.saved_reproduction_diff.max() < 1e-10
    return d


def load(gen):
    """dict estimator -> frame indexed by (cell, rep) for one generator."""
    d = saved_rows("amended" if gen == "amended" else "original")
    s = saved_rows("shared")
    d = pd.concat([d[d.cell.isin(SEL)], s[s.cell.isin(NON)]], ignore_index=True)
    M = {m: g.set_index(["cell", "rep"])[COLS].sort_index() for m, g in d.groupby("method", sort=False)}
    truth = M[RE].true_mu
    modes = {"blind": gen} if gen == "original" else {"blind": gen, "noisy": gen}
    for mode in modes:
        r = refit_rows(mode)
        if mode == "noisy" and len(r) < 9600:
            print("misclassified arm incomplete, left out:", len(r))
            continue
        r = r[((r.gen == gen) & r.cell.isin(SEL)) | ((r.gen == "shared") & r.cell.isin(NON))]
        r = r.set_index(["cell", "rep"]).sort_index()
        for name, p in ((f"auto_{mode}", "a"), (f"ubcma_{mode}", "u")):
            f = r[[f"{p}_mu", f"{p}_lo", f"{p}_hi", f"{p}_conv"]].copy()
            f.columns = COLS[1:]
            f.insert(0, "true_mu", truth.reindex(f.index))
            M[name] = f
    if gen == "amended":
        r = pd.concat([pd.read_csv(p) for p in sorted((REF / "r_comparators").glob("r_*.csv"))])
        assert not r.duplicated(["cell", "rep", "method"]).any()
        cop = pd.read_csv(REF / "copas_reps.csv").assign(method="copas_shi")
        lim = pd.read_csv(REF / "limit_reps.csv").assign(method="limitmeta")   # added 17 December 2026
        for m, g in pd.concat([r, cop, lim]).groupby("method"):
            g = g.set_index(["cell", "rep"]).sort_index()[COLS[1:]].copy()
            g.insert(0, "true_mu", truth.reindex(g.index))
            M[m] = g
        rob = sorted((REF / "robma").glob("robma_*.csv"))                        # added 17 December 2026
        if rob:
            g = pd.concat([pd.read_csv(p) for p in rob])
            assert not g.duplicated(["cell", "rep"]).any()
            count = g.groupby("rep").cell.size()                                  # only complete repeats are used
            n = 0
            while count.get(n, 0) == 96:
                n += 1
            if n:
                g = g[g.rep < n].set_index(["cell", "rep"]).sort_index()[COLS[1:]].copy()
                g.insert(0, "true_mu", truth.reindex(g.index))
                M["robma"] = g
    return M


# ------------------------------------------------------------------ development constants
def development():
    parts = []
    for name in ("v1", "c2", "l2"):
        d = pd.read_csv(ROOT / "results" / "orig_grids_corrected" / f"{name}.csv")
        d["scen"] = name + "|" + d[["mu", "tau", "k", "mechanism", "strength", "outcome"]].astype(str).agg("|".join, axis=1)
        parts.append(d[["scen", "rep", "method"] + COLS].assign(grid=name))
    return pd.concat(parts, ignore_index=True)


def dev_constants(dev, method):
    """c (shrinkage), f (width factor), c_ls (least squares), shifts; equal weight per scenario."""
    a = dev[(dev.method == method) & usable(dev)].set_index(["scen", "rep"])
    r = dev[(dev.method == RE) & usable(dev)].set_index(["scen", "rep"])
    j = r[["true_mu", "mu_hat", "ci_low", "ci_high"]].join(a[["mu_hat", "ci_low", "ci_high"]], rsuffix="_m", how="inner")
    t = pd.DataFrame(dict(r=j.mu_hat, m=j.mu_hat_m, rr=j.mu_hat ** 2, rm=j.mu_hat * j.true_mu,
                          d=j.mu_hat - j.mu_hat_m, b=j.mu_hat - j.true_mu, w=j.ci_high - j.ci_low,
                          wm=j.ci_high_m - j.ci_low_m)).groupby(level="scen").mean().mean()
    return dict(method=method, c=t.m / t.r, c_ls=t.rm / t.rr, shift_to_method=t.d, shift_to_truth=t.b, f=t.wm / t.w,
                scenarios=j.index.get_level_values("scen").nunique(), data_sets=len(j))


# ------------------------------------------------------------------ scoring
def measures(f):
    f = f[usable(f)]
    err = f.mu_hat - f.true_mu
    w = f.ci_high - f.ci_low
    return pd.DataFrame({"sq": err ** 2, "err": err,
                         "cov": ((f.ci_low <= f.true_mu) & (f.true_mu <= f.ci_high)).astype(float), "width": w,
                         "score": w + 40 * (np.maximum(f.ci_low - f.true_mu, 0) + np.maximum(f.true_mu - f.ci_high, 0))})


def summary(m, cells=ALL):
    st = m.groupby(level="cell").agg(["mean", "var", "count"])
    st = st.loc[st.index.intersection(cells)]
    n = len(st)
    out = {}
    for v in ("sq", "err", "cov", "width", "score"):
        out[v] = st[(v, "mean")].mean()
        out[v + "_se"] = np.sqrt((st[(v, "var")] / st[(v, "count")]).sum()) / n
    rmse = np.sqrt(out["sq"])
    return dict(rmse=rmse, rmse_mcse=out["sq_se"] / (2 * rmse), bias=out["err"], bias_mcse=out["err_se"],
                coverage=out["cov"], coverage_mcse=out["cov_se"], width=out["width"],
                score=out["score"], score_mcse=out["score_se"], scenarios=n,
                data_sets=int(st[("sq", "count")].sum()))


def paired(a, b, cells=ALL):
    """a - b on data sets where both are usable."""
    j = a.join(b, how="inner", lsuffix="_a", rsuffix="_b")
    j = j[j.index.get_level_values("cell").isin(cells)]
    diff = pd.DataFrame({v: j[v + "_a"] - j[v + "_b"] for v in ("sq", "cov", "score")})
    st = diff.groupby(level="cell").agg(["mean", "var", "count"])
    cm = j.groupby(level="cell")[["sq_a", "sq_b"]].mean()
    n = len(st)
    se = {v: np.sqrt((st[(v, "var")] / st[(v, "count")]).sum()) / n for v in ("sq", "cov", "score")}
    ra, rb = np.sqrt(cm.sq_a.mean()), np.sqrt(cm.sq_b.mean())
    return dict(d_rmse=ra - rb, d_rmse_mcse=se["sq"] / (ra + rb), d_cov=st[("cov", "mean")].mean(),
                d_cov_mcse=se["cov"], d_score=st[("score", "mean")].mean(), d_score_mcse=se["score"],
                scenarios_a_lower_rmse=int((cm.sq_a < cm.sq_b).sum()), scenarios=n)


def twin(reml, c=1.0, half_factor=1.0, shift=0.0, half=None):
    mu = c * reml.mu_hat - shift
    h = (reml.ci_high - reml.ci_low) / 2 * half_factor if half is None else half
    return reml.assign(mu_hat=mu, ci_low=mu - h, ci_high=mu + h)


def test_matched(reml, method):
    """REML shrunk by one constant (same mean estimate as the method over scenarios) and widened per
    scenario to the method's mean width. Uses the evaluation data: a benchmark, not a procedure."""
    j = reml.join(method[usable(method)][["mu_hat", "ci_low", "ci_high"]], rsuffix="_m", how="inner")
    t = pd.DataFrame(dict(r=j.mu_hat, m=j.mu_hat_m, w=j.ci_high - j.ci_low, wm=j.ci_high_m - j.ci_low_m))
    cell = t.groupby(level="cell").mean()
    c = cell.m.mean() / cell.r.mean()
    fac = (cell.wm / cell.w).reindex(j.index.get_level_values("cell")).to_numpy()
    base = j[["true_mu", "mu_hat", "ci_low", "ci_high", "converged"]]
    half = (base.ci_high - base.ci_low) / 2 * fac
    return c, twin(base, c=c, half=half), twin(base, half=half)


if __name__ == "__main__":
    dev = development()
    K = {m: dev_constants(dev, m) for m in DEV_METHODS}
    consts = [K[m] for m in DEV_METHODS]
    for g in ("v1", "c2", "l2"):
        consts.append(dict(dev_constants(dev[dev.grid == g], AS), method=f"{AS} ({g} only)"))
    pd.DataFrame(consts).to_csv(REF / "dev_constants.csv", index=False)
    k = K[AS]

    perf, pairs, bench, strata_rows = [], [], [], []
    for gen in ("amended", "original"):
        M = load(gen)
        r = M[RE]
        full_twins = {
            "shrunk_reml_dev": twin(r, k["c"], k["f"]),
            "shrunk_reml_dev_narrow": twin(r, k["c"], 1.0),
            "shrunk_reml_ls": twin(r, k["c_ls"], k["f"]),
            "shifted_reml_method": twin(r, 1.0, k["f"], k["shift_to_method"]),
            "shifted_reml_truth": twin(r, 1.0, k["f"], k["shift_to_truth"]),
        }
        M.update(full_twins)
        for name, target in (("reml_matched", AS), ("reml_matched_blind", "auto_blind")):
            M[name] = test_matched(r, M[target])[2]
        ms = {n: measures(f) for n, f in M.items()}
        has_noisy = "auto_noisy" in ms

        subset_only = {"selmodel", "puni_star", "trimfill_re", "copas_shi", "limitmeta", "robma", "auto_noisy", "ubcma_noisy"}
        for n, m in ms.items():
            total = len(M[n])
            perf.append(dict(gen=gen, set="all", estimator=n, usable=len(m) / total, **summary(m)))
        # common data sets: full methods, then the subsets
        if gen == "amended":
            for label, reps, names in (
                    ("first100", 100, [RE, AS, "auto_blind", "auto_noisy", "shrunk_reml_dev", "trim_and_fill",
                                       "trimfill_re", "vevea_hedges", "selmodel", "p_uniform_star", "puni_star", "limitmeta", "robma",
                                       "henmi_copas", "pet_peese", "ubcma", "ubcma_blind", "ubcma_noisy"]),
                    ("first25", 25, [RE, AS, "auto_blind", "shrunk_reml_dev", "copas_shi"])):
                for n in [x for x in names if x in ms]:
                    m = ms[n][ms[n].index.get_level_values("rep") < reps]
                    total = (M[n].index.get_level_values("rep") < reps).sum()
                    perf.append(dict(gen=gen, set=label, estimator=n, usable=len(m) / total, **summary(m)))
                    if n != AS:
                        ref = ms[AS][ms[AS].index.get_level_values("rep") < reps]
                        pairs.append(dict(gen=gen, set=label, first=AS, second=n, **paired(ref, m)))
        common_names = [n for n in ms if n not in subset_only and not n.startswith(("reml_matched", "shifted", "shrunk_reml_l", "shrunk_reml_dev_n"))]
        idx = None
        for n in common_names:
            idx = ms[n].index if idx is None else idx.intersection(ms[n].index)
        for n in common_names:
            perf.append(dict(gen=gen, set="common", estimator=n, usable=1.0, **summary(ms[n].loc[idx])))

        for a, b in ((AS, RE), (AS, "reml_matched"), (AS, "shrunk_reml_dev"), (AS, "shrunk_reml_dev_narrow"),
                     (AS, "shrunk_reml_ls"), (AS, "shifted_reml_method"), (AS, "shifted_reml_truth"),
                     ("auto_blind", RE), ("auto_blind", "reml_matched_blind"), ("auto_blind", "shrunk_reml_dev"),
                     ("auto_blind", AS)):
            pairs.append(dict(gen=gen, set="all", first=a, second=b, **paired(ms[a], ms[b])))

        # every method against its own shrunk and widened REML
        methods = [AS, "auto_blind", "adaptshrink_ens", "adaptshrink_ens_calib", "ubcma", "ubcma_blind",
                   "trim_and_fill", "pet_peese", "henmi_copas"]
        if gen == "amended":
            methods += ["selmodel", "puni_star", "trimfill_re", "copas_shi", "limitmeta"] + (["robma"] if "robma" in ms else []) \
                       + (["auto_noisy"] if has_noisy else [])
        for n in methods:
            c, shr, wid = test_matched(r, M[n])
            for kind, t, cval, ff in (("test_matched", shr, c, np.nan),):
                p = paired(ms[n], measures(t))
                bench.append(dict(gen=gen, method=n, benchmark=kind, c=cval, f=ff,
                                  **{f"method_{a}": b for a, b in summary(ms[n][ms[n].index.isin(t.index)]).items()},
                                  **{f"bench_{a}": b for a, b in summary(measures(t)).items()}, **p))
            # widening alone: REML kept, widened in each setting to the method's mean width (added 17 December 2026)
            p = paired(ms[n], measures(wid))
            bench.append(dict(gen=gen, method=n, benchmark="widen_only", c=1.0, f=np.nan,
                              **{f"method_{a}": b for a, b in summary(ms[n][ms[n].index.isin(wid.index)]).items()},
                              **{f"bench_{a}": b for a, b in summary(measures(wid)).items()}, **p))
            if n in K:
                t = twin(r, K[n]["c"], K[n]["f"]).loc[lambda x: x.index.isin(M[n][usable(M[n])].index)]
                p = paired(ms[n], measures(t))
                bench.append(dict(gen=gen, method=n, benchmark="dev_fixed", c=K[n]["c"], f=K[n]["f"],
                                  **{f"method_{a}": b for a, b in summary(ms[n]).items()},
                                  **{f"bench_{a}": b for a, b in summary(measures(t)).items()}, **p))

        # strata
        fn = {"mu": lambda c: c["mu"], "mechanism": lambda c: c["mechanism"], "quality": lambda c: c["quality"],
              "tau": lambda c: c["tau"], "k": lambda c: c["k"], "outcome": lambda c: c["outcome"],
              "quality_mechanism": lambda c: f"{c['quality']}|{c['mechanism']}"}
        for sname, f in fn.items():
            levels = {}
            for i, c in enumerate(CELLS):
                levels.setdefault(str(f(c)), []).append(i)
            for level, cells in levels.items():
                for n in (RE, "reml_matched", AS, "auto_blind", "shrunk_reml_dev", "shifted_reml_method"):
                    strata_rows.append(dict(gen=gen, stratum=sname, level=level, estimator=n,
                                            **summary(ms[n], cells)))
        if gen == "amended":
            # range of shrinkage constants that beats AS-auto (uses evaluation data; sensitivity only)
            sens = []
            u = r[usable(r)]
            for c in np.round(np.arange(0.60, 1.001, 0.02), 2):
                sq = (c * u.mu_hat - u.true_mu) ** 2
                row = dict(c=c, rmse=np.sqrt(sq.groupby(level="cell").mean().mean()))
                for mu in (0.0, 0.3, 0.5):
                    cells = [i for i, cc in enumerate(CELLS) if cc["mu"] == mu]
                    row[f"rmse_mu{mu}"] = np.sqrt(sq.groupby(level="cell").mean().loc[cells].mean())
                sens.append(row)
            pd.DataFrame(sens).to_csv(REF / "shrink_sensitivity.csv", index=False)

    pd.DataFrame(perf).to_csv(REF / "performance.csv", index=False)
    pd.DataFrame(pairs).to_csv(REF / "paired.csv", index=False)
    pd.DataFrame(bench).to_csv(REF / "benchmarks.csv", index=False)
    pd.DataFrame(strata_rows).to_csv(REF / "strata.csv", index=False)

    # ------------------------------------------------ broken comparators (amended generator)
    M = load("amended")
    rows, extreme = [], {}
    for n in ("p_uniform_star", "vevea_hedges", "adaptshrink_fast", "p_curve", "puni_star", "selmodel",
              "trimfill_re", "limitmeta", RE, AS):
        for label, reps in (("all", 1000), ("first100", 100)):
            f = M[n][M[n].index.get_level_values("rep") < reps]
            u = f[usable(f)]
            if label == "all" and n == "limitmeta" and len(M[n]) < 96000:
                continue
            err = (u.mu_hat - u.true_mu).abs()
            sq = err ** 2
            rows.append(dict(method=n, set=label, data_sets=len(f), no_estimate=1 - len(u) / len(f),
                             rmse=np.sqrt(sq.groupby(level="cell").mean().mean()), median_abs_error=err.median(),
                             over_1=int((err > 1).sum()), over_5=int((err > 5).sum()), max_abs_error=err.max(),
                             share_sq_error_over_1=sq[err > 1].sum() / sq.sum()))
            if label == "all" and n in ("p_uniform_star", "vevea_hedges"):
                extreme[n] = err[err > 1].index
    pd.DataFrame(rows).to_csv(REF / "broken.csv", index=False)

    def n_nonsig(cell, rep):
        df, _, _ = A.make_data("amended" if cell in SEL else "shared", int(cell), int(rep))
        return int((df.yi / df.sei < 1.959964).sum()), len(df)

    rng = np.random.default_rng(1)
    sample = [(int(rng.integers(96)), int(rng.integers(1000))) for _ in range(5000)]
    diag = []
    for label, keys in [("random sample", sample)] + [(f"{n} error over 1", list(v)) for n, v in extreme.items()]:
        x = np.array([n_nonsig(*key) for key in keys])
        diag.append(dict(set=label, data_sets=len(x), share_at_most_1_nonsignificant=(x[:, 0] <= 1).mean(),
                         share_at_most_1_significant=(x[:, 1] - x[:, 0] <= 1).mean(),
                         median_nonsignificant=np.median(x[:, 0])))
    pd.DataFrame(diag).to_csv(REF / "broken_diagnosis.csv", index=False)
    print("done")
