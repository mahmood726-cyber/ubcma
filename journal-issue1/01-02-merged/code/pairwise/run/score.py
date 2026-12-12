"""Score (a) the saved as-submitted output and (b) the corrected original grids with the
original functions; plus standard performance measures for (b) and (c) the held-out runs.
Usage: python score.py [orig|heldout]"""
import json, sys
from common import *

SAVED, RES = ROOT / "saved_output", ROOT / "results"
TAB = RES / "tables"; TAB.mkdir(parents=True, exist_ok=True)
HEAD = ["adaptshrink_ens", "adaptshrink_ens_calib", "adaptshrink_fast", "adaptshrink_petgate", "adaptshrink_auto"]

def dom_counts(df, keys, heads):
    old = FB.CELL_KEYS; FB.CELL_KEYS = keys
    try:
        sc = FB.score_tables(df)
        out = {}
        for h in heads:
            pw = FB.bootstrap_pairwise(df, h)
            d = FB.field_domination(sc, pw, h)
            if not len(d):
                continue
            v = pw[pw.comp_conv >= 0.8]
            loss = v[v.verdict == "as_loss"].groupby(keys).size()
            win_all = v.groupby(keys).verdict.apply(lambda s: bool((s == "as_win").all()))
            out[h] = dict(scored=int(len(d)), dominated=int(d[[c for c in d.columns if c.startswith("dominates")][0]].sum()),
                          cells_with_a_loss=int(len(loss)), beats_every_comparator=int(win_all.sum()),
                          mean_cov=float(d.raw_cov.mean()),
                          by_tau={str(t): [int(g[[c for c in g.columns if c.startswith("dominates")][0]].sum()), int(len(g))]
                                  for t, g in d.groupby("tau")})
        return sc, out
    finally:
        FB.CELL_KEYS = old

def performance(df, by):
    d = df[df.converged & np.isfinite(df.mu_hat) & np.isfinite(df.ci_low) & np.isfinite(df.ci_high)].copy()
    d["err"] = d.mu_hat - d.true_mu
    d["sq"] = d.err ** 2
    d["cov"] = ((d.ci_low <= d.true_mu) & (d.true_mu <= d.ci_high)).astype(float)
    d["width"] = d.ci_high - d.ci_low
    cell = [c for c in ("mu", "tau", "k", "mechanism", "outcome", "quality", "strength") if c in d]
    # per-cell means first (equal weight per cell), then average over the cells in each group
    pc = d.groupby(list(dict.fromkeys(by + cell + ["method"])))[["err", "sq", "cov", "width"]].agg(["mean", "var", "size"])
    pc.columns = ["_".join(c) for c in pc.columns]
    pc = pc.reset_index()
    rows = []
    for key, g in pc.groupby(by + ["method"]):
        key = key if isinstance(key, tuple) else (key,)
        m = len(g)
        mse = g.sq_mean.mean()
        rows.append(dict(zip(by + ["method"], key), cells=m, n=int(g.err_size.sum()),
                         bias=g.err_mean.mean(), bias_mcse=np.sqrt((g.err_var / g.err_size).sum()) / m,
                         rmse=np.sqrt(mse), rmse_mcse=np.sqrt((g.sq_var / g.sq_size).sum()) / m / (2 * np.sqrt(mse)),
                         coverage=g.cov_mean.mean(), coverage_mcse=np.sqrt((g.cov_var / g.cov_size).sum()) / m,
                         width=g.width_mean.mean()))
    return pd.DataFrame(rows)

def mc_table(df):
    rows = []
    for (strength, mech, method), g in df.groupby(["strength", "mechanism", "method"]):
        err = (g.mu_hat - g.true_mu).to_numpy(); a = np.abs(err)
        cal = g.rep.to_numpy() % 2 == 0
        c = np.quantile(a[cal], 0.95)
        rows.append(dict(strength=strength, mechanism=mech, method=method, bias=err.mean(),
                         rmse=np.sqrt(np.mean(err ** 2)),
                         coverage=np.mean((g.ci_low <= g.true_mu) & (g.true_mu <= g.ci_high)),
                         width=np.mean(g.ci_high - g.ci_low), mciw0=2 * c, test_cov=np.mean(a[~cal] <= c)))
    return pd.DataFrame(rows)

def orig():
    out = {}
    specs = {"v1": ("field_v1_perrep.csv", FB.CELL_KEYS[:], ["adaptshrink_ens", "adaptshrink_fast", "adaptshrink_solo", "ubcma",
                    "dl_hksj", "reml_hksj", "henmi_copas", "trim_and_fill", "pet_peese", "copas", "vevea_hedges", "p_uniform_star", "p_curve"]),
             "c2": ("field2_c2_perrep.csv", FB2.CELL_KEYS[:], HEAD),
             "l2": ("field2_l2_perrep.csv", FB2.CELL_KEYS[:], HEAD)}
    for tag, (f, keys, heads) in specs.items():
        a = pd.read_csv(SAVED / f)
        sc, d = dom_counts(a, keys, heads)
        out[f"{tag}_as_submitted"] = d
        print(tag, "as submitted", json.dumps(d), flush=True)
        c = pd.read_csv(RES / "orig_grids_corrected" / f"{tag}.csv")
        heads_c = ["adaptshrink_ens", "adaptshrink_ens_calib", "adaptshrink_fast", "adaptshrink_petgate", "adaptshrink_auto",
                   "adaptshrink_solo", "ubcma", "reml_hksj", "henmi_copas", "trim_and_fill", "pet_peese", "vevea_hedges"]
        sc, d = dom_counts(c, keys, heads_c)
        out[f"{tag}_corrected"] = d
        print(tag, "corrected", json.dumps(d), flush=True)
        sc.to_csv(TAB / f"{tag}_corrected_cells.csv", index=False)
        performance(a, ["mechanism"]).to_csv(TAB / f"{tag}_as_submitted_by_mechanism.csv", index=False)
        performance(c, ["mechanism"]).to_csv(TAB / f"{tag}_corrected_by_mechanism.csv", index=False)
        for src, df in (("as_submitted", a), ("corrected", c)):
            df = df.assign(all="all")
            performance(df, ["all"]).to_csv(TAB / f"{tag}_{src}_overall.csv", index=False)
    json.dump(out, open(TAB / "domination.json", "w"), indent=1)
    # focused grids: see focused_score.py (run after this script)

def heldout():
    reps = []
    for r in range(100):
        files = sorted((RES / "heldout" / f"rep{r:02d}").glob("cell_*.csv"))
        if len(files) != 96:
            break
        reps += [pd.read_csv(f) for f in files]
    d = pd.concat(reps, ignore_index=True)
    nrep = d.rep.nunique()
    d.to_csv(TAB / "heldout_perrep.csv", index=False)
    performance(d.assign(all="all"), ["all"]).to_csv(TAB / "heldout_overall.csv", index=False)
    for by in ("mechanism", "tau", "quality", "k", "outcome", "mu"):
        performance(d, [by]).to_csv(TAB / f"heldout_by_{by}.csv", index=False)
    performance(d, ["quality", "mechanism"]).to_csv(TAB / "heldout_by_quality_mechanism.csv", index=False)
    conv = d.groupby("method").converged.mean()
    conv.to_csv(TAB / "heldout_convergence.csv")
    # paired difference in squared error, auto minus comparator, equal weight per cell
    d["sq"] = (d.mu_hat - d.true_mu) ** 2
    w = d.pivot_table(index=["cell", "rep"], columns="method", values="sq")
    rows = []
    for m in w.columns:
        if m == "adaptshrink_auto":
            continue
        diff = (w["adaptshrink_auto"] - w[m]).dropna()
        g = diff.groupby(level="cell")
        rows.append(dict(comparator=m, mse_diff=g.mean().mean(), mcse=np.sqrt((g.var() / g.size()).sum()) / g.ngroups,
                         cells_auto_lower=int((g.mean() < 0).sum()), cells=int(g.ngroups)))
    pd.DataFrame(rows).to_csv(TAB / "heldout_paired_mse.csv", index=False)
    print("held-out replicates per cell:", nrep)
    print(performance(d.assign(all="all"), ["all"]).sort_values("rmse").round(3).to_string(index=False))

if __name__ == "__main__":
    {"orig": orig, "heldout": heldout}[sys.argv[1]]()
