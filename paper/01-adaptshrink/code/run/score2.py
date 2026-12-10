"""Score the amended run (DESIGN_AMENDMENT.md). Writes results/tables2/*.csv.

Uses, for each generator, the largest number of replicates complete in every one of its 96 scenarios
(blocks of 10). Scenarios without selection ("shared") count for both generators."""
import json, sys
from common import *

RES = ROOT / "results" / "heldout2"
TAB = ROOT / "results" / "tables2"; TAB.mkdir(parents=True, exist_ok=True)
CELLS = __import__("heldout").grid()
BLOCK = 10
SEL = [i for i, c in enumerate(CELLS) if c["mechanism"] != "none"]
NON = [i for i, c in enumerate(CELLS) if c["mechanism"] == "none"]
NJACK = 50
MEAS = ["err", "sq", "cov", "width", "score"]


def complete_blocks(gen, i):
    n = 0
    while True:
        p = RES / gen / f"cell_{i:03d}" / f"block_{n:03d}.csv"
        if not p.exists() or pd.read_csv(p, usecols=["rep"]).rep.nunique() < BLOCK:
            return n
        n += 1


def load(gen):
    blocks = min([complete_blocks(gen, i) for i in SEL] + [complete_blocks("shared", i) for i in NON])
    frames = []
    for i in range(96):
        g = gen if i in SEL else "shared"
        frames += [pd.read_csv(RES / g / f"cell_{i:03d}" / f"block_{b:03d}.csv") for b in range(blocks)]
    d = pd.concat(frames, ignore_index=True)
    d = d.drop(columns="gen")
    return d, blocks * BLOCK


def usable(d):
    return d.converged.astype(bool) & np.isfinite(d.mu_hat) & np.isfinite(d.ci_low) & np.isfinite(d.ci_high)


def comparators(d):
    """The three width-matched random-effects intervals."""
    d = d[["cell", "rep", "method", "true_mu", "mu_hat", "ci_low", "ci_high", "converged"]]
    re = d[d.method == "reml_hksj"].set_index(["cell", "rep"])
    out = []
    for target, suffix in (("adaptshrink_auto", ""), ("adaptshrink_ens_calib", "_calib"), ("adaptshrink_ens", "_ens")):
        a = d[d.method == target].set_index(["cell", "rep"]).reindex(re.index)
        ok = usable(a) & usable(re)
        wa = (a.ci_high - a.ci_low).where(ok)
        wr = (re.ci_high - re.ci_low).where(ok)
        cell_factor = wa.groupby(level="cell").mean() / wr.groupby(level="cell").mean()
        one = wa.groupby(level="cell").mean().mean() / wr.groupby(level="cell").mean().mean()
        half = (re.ci_high - re.ci_low) / 2
        variants = [("re_matched", half * cell_factor.reindex(re.index.get_level_values("cell")).to_numpy())]
        if not suffix:
            variants += [("re_same_width", wa / 2), ("re_one_factor", half * one)]
        for name, h in variants:
            t = re.copy()
            t["ci_low"], t["ci_high"] = t.mu_hat - h, t.mu_hat + h
            t["method"] = name + suffix
            out.append(t.reset_index())
    return pd.concat(out, ignore_index=True)


def measures(d):
    d = d[usable(d)].copy()
    d["err"] = d.mu_hat - d.true_mu
    d["sq"] = d.err ** 2
    d["cov"] = ((d.ci_low <= d.true_mu) & (d.true_mu <= d.ci_high)).astype(float)
    d["width"] = d.ci_high - d.ci_low
    d["score"] = d.width + 40 * (np.maximum(d.ci_low - d.true_mu, 0) + np.maximum(d.true_mu - d.ci_high, 0))
    return d[["cell", "rep", "method"] + MEAS]


STRATA = {"all": lambda c: ("all",), "quality_mechanism": lambda c: (c["quality"], c["mechanism"]),
          "tau": lambda c: (c["tau"],), "k": lambda c: (c["k"],), "mechanism": lambda c: (c["mechanism"],),
          "quality": lambda c: (c["quality"],), "outcome": lambda c: (c["outcome"],), "mu": lambda c: (c["mu"],)}


def groups(name):
    out = {}
    for i, c in enumerate(CELLS):
        out.setdefault("|".join(str(x) for x in STRATA[name](c)), []).append(i)
    return out


def aggregate(cell_stats, cells):
    """Equal weight per scenario. cell_stats: mean/var/count per cell for one method."""
    g = cell_stats.loc[cells]
    m = len(g)
    row = {}
    for v in MEAS:
        row[v] = g[(v, "mean")].mean()
        row[v + "_mcse"] = np.sqrt((g[(v, "var")] / g[(v, "count")]).sum()) / m
    rmse = np.sqrt(row.pop("sq"))
    row["rmse"], row["rmse_mcse"] = rmse, row.pop("sq_mcse") / (2 * rmse)
    row["bias"], row["bias_mcse"] = row.pop("err"), row.pop("err_mcse")
    row["scenarios"], row["n"] = m, int(g[("err", "count")].sum())
    return row


def paired(m, ref, other):
    """Per-scenario paired differences ref - other on data sets where both are usable."""
    a = m[m.method == ref].set_index(["cell", "rep"])[MEAS]
    b = m[m.method == other].set_index(["cell", "rep"])[MEAS]
    j = a.join(b, how="inner", lsuffix="_a", rsuffix="_b")
    diff = pd.DataFrame({v: j[v + "_a"] - j[v + "_b"] for v in MEAS})
    st = diff.groupby(level="cell").agg(["mean", "var", "count"])
    msq = pd.DataFrame({"a": j.sq_a, "b": j.sq_b}).groupby(level="cell").mean()
    return st, msq


def jackknife(d, ref):
    """Grouped jackknife over replicates (re-estimating the width factors each time)."""
    keep = d[d.method.isin([ref, "reml_hksj"])]
    stats = []
    for j in range(NJACK):
        s = keep[keep.rep % NJACK != j]
        m = measures(pd.concat([s, comparators_auto(s)], ignore_index=True))
        cm = m.groupby(["method", "cell"])[["cov", "score", "width"]].mean()
        stats.append(cm)
    return stats


def comparators_auto(s):
    re = s[s.method == "reml_hksj"].set_index(["cell", "rep"])
    a = s[s.method == "adaptshrink_auto"].set_index(["cell", "rep"]).reindex(re.index)
    wa = a.ci_high - a.ci_low
    wr = re.ci_high - re.ci_low
    cf = wa.groupby(level="cell").mean() / wr.groupby(level="cell").mean()
    one = wa.groupby(level="cell").mean().mean() / wr.groupby(level="cell").mean().mean()
    half = wr / 2
    out = []
    for name, h in (("re_matched", half * cf.reindex(re.index.get_level_values("cell")).to_numpy()),
                    ("re_one_factor", half * one)):
        t = re.copy()
        t["ci_low"], t["ci_high"] = t.mu_hat - h, t.mu_hat + h
        t["method"] = name
        out.append(t.reset_index())
    return pd.concat(out, ignore_index=True)


def score(gen):
    d, nrep = load(gen)
    print(gen, "replicates per scenario:", nrep, flush=True)
    full = pd.concat([d, comparators(d)], ignore_index=True)
    m = measures(full)
    cs = m.groupby(["method", "cell"])[MEAS].agg(["mean", "var", "count"])
    rows = []
    for sname in STRATA:
        for level, cells in groups(sname).items():
            for method in cs.index.get_level_values(0).unique():
                rows.append(dict(stratum=sname, level=level, method=method, **aggregate(cs.loc[method], cells)))
    pd.DataFrame(rows).to_csv(TAB / f"{gen}_performance.csv", index=False)

    percell = cs.copy(); percell.columns = ["_".join(c) for c in percell.columns]
    meta = pd.DataFrame(CELLS).rename_axis("cell").reset_index()
    percell.reset_index().merge(meta, on="cell").to_csv(TAB / f"{gen}_per_scenario.csv", index=False)

    # usable fits
    d.assign(u=usable(d)).groupby("method").u.mean().to_csv(TAB / f"{gen}_usable.csv")

    # paired differences
    rows, cellrows = [], []
    for ref in ("adaptshrink_auto", "adaptshrink_ens_calib", "adaptshrink_ens"):
        suffix = {"adaptshrink_auto": "", "adaptshrink_ens_calib": "_calib", "adaptshrink_ens": "_ens"}[ref]
        others = ["reml_hksj", "re_matched" + suffix, "henmi_copas", "trim_and_fill", "pet_peese", "ubcma"]
        if not suffix:
            others += ["re_same_width", "re_one_factor", "adaptshrink_ens", "adaptshrink_ens_calib", "adaptshrink_petgate"]
        for other in others:
            st, msq = paired(m, ref, other)
            for sname in STRATA:
                for level, cells in groups(sname).items():
                    g, q = st.loc[cells], msq.loc[cells]
                    n = len(cells)
                    r = dict(stratum=sname, level=level, ref=ref, other=other)
                    for v in MEAS:
                        r["d_" + v] = g[(v, "mean")].mean()
                        r["d_" + v + "_mcse"] = np.sqrt((g[(v, "var")] / g[(v, "count")]).sum()) / n
                    ra, rb = np.sqrt(q.a.mean()), np.sqrt(q.b.mean())
                    r["rmse_ref"], r["rmse_other"], r["d_rmse"] = ra, rb, ra - rb
                    r["d_rmse_mcse"] = r["d_sq_mcse"] / (ra + rb)
                    rows.append(r)
            for v, thr in (("cov", 0.02), ("sq", 0.0), ("score", 0.005)):
                se = np.sqrt(st[(v, "var")] / st[(v, "count")])
                diff = st[(v, "mean")]
                if v == "sq":      # materiality on the RMSE scale
                    diff_r = np.sqrt(msq.a) - np.sqrt(msq.b)
                    pos = (diff > 1.96 * se) & (diff_r >= 0.005)
                    neg = (diff < -1.96 * se) & (diff_r <= -0.005)
                else:
                    pos = (diff > 1.96 * se) & (diff >= thr)
                    neg = (diff < -1.96 * se) & (diff <= -thr)
                cellrows.append(dict(ref=ref, other=other, measure=v, scenarios=len(diff),
                                     ref_materially_higher=int(pos.sum()), ref_materially_lower=int(neg.sum())))
    pd.DataFrame(rows).to_csv(TAB / f"{gen}_paired.csv", index=False)
    pd.DataFrame(cellrows).to_csv(TAB / f"{gen}_scenario_counts.csv", index=False)

    # jackknife MCSE for the width-matched differences (includes estimation of the factors)
    jk = jackknife(d, "adaptshrink_auto")
    rows = []
    for other in ("re_matched", "re_one_factor"):
        for sname in STRATA:
            for level, cells in groups(sname).items():
                for v in ("cov", "score"):
                    vals = np.array([cm.loc["adaptshrink_auto"].loc[cells, v].mean() - cm.loc[other].loc[cells, v].mean() for cm in jk])
                    rows.append(dict(stratum=sname, level=level, other=other, measure=v,
                                     jackknife_mcse=np.sqrt((NJACK - 1) / NJACK * ((vals - vals.mean()) ** 2).sum())))
    pd.DataFrame(rows).to_csv(TAB / f"{gen}_jackknife.csv", index=False)

    # selection actually applied, width factors, ensemble members lost
    one = d[d.method == "reml_hksj"]
    sel = one.groupby("cell").agg(k_obs=("k_obs", "mean"), candidates=("n_candidates", "mean"))
    k = pd.Series([c["k"] for c in CELLS])
    kept = pd.Series(one.k_obs.to_numpy() == k.to_numpy()[one.cell.to_numpy()], index=one.cell.to_numpy())
    sel["share_all_kept"] = kept.groupby(level=0).mean()      # original generator: no study removed
    sel.join(pd.DataFrame(CELLS)).to_csv(TAB / f"{gen}_selection.csv")
    a = full[full.method == "adaptshrink_auto"].set_index(["cell", "rep"])
    r = full[full.method == "reml_hksj"].set_index(["cell", "rep"])
    u = d[d.method == "ubcma"].set_index(["cell", "rep"])
    lost = ~(u.converged.astype(bool) & np.isfinite(u.mu_hat) & np.isfinite(u.ci_low) & np.isfinite(u.ci_high))
    lost = lost.reindex(a.index)
    wa, wr = a.ci_high - a.ci_low, r.ci_high.reindex(a.index) - r.ci_low.reindex(a.index)
    info = dict(replicates=nrep, ubcma_member_lost=float(lost.mean()),
                auto_mean_width=float(wa.mean()), auto_median_width=float(wa.median()),
                auto_mean_width_member_lost=float(wa[lost].mean()), auto_mean_width_member_kept=float(wa[~lost].mean()),
                reml_mean_width=float(wr.mean()), reml_median_width=float(wr.median()),
                width_factor_one=float(wa.groupby(level="cell").mean().mean() / wr.groupby(level="cell").mean().mean()))
    json.dump(info, open(TAB / f"{gen}_info.json", "w"), indent=1)
    print(json.dumps(info))


if __name__ == "__main__":
    for gen in sys.argv[1:] or ["amended", "original"]:
        score(gen)
