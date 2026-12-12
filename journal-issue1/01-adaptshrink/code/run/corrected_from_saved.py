"""Original grids, original seeds, corrected trim-and-fill and PET-PEESE.

Data sets are regenerated from the original seeds. Estimators whose code did not change
(DL, REML, Henmi-Copas, Vevea-Hedges, p-curve, p-uniform*, AdaptShrink solo, UBCMA) are
taken from the saved per-replicate output; trim-and-fill and PET-PEESE are recomputed and
every ensemble, gate and selector is rebuilt. Focused (mc) grids: Henmi-Copas was not run
originally and is added by focused_hc.R. Check: the as-submitted trim-and-fill and
PET-PEESE must equal the saved values on every replicate, which verifies the regeneration."""
from common import *
from reproduce_and_correct import jobs, saved_rows, ROOT

OUT = ROOT / "results" / "orig_grids_corrected"
OUT.mkdir(parents=True, exist_ok=True)
cache, rows, chk, mcdata = {}, {}, [], []
for tag, i, cell in jobs():
    sav = saved_rows(tag, cell)
    idx = {(r.rep, r.method): r for r in sav.itertuples()}
    mc = tag.startswith("mc")
    spec = H.Spec() if mc else H.Spec(mu=cell["mu"], tau=cell["tau"], k=cell["k"], quality_bias="moderate")
    seed0 = H.BASE_SEED if mc else H.BASE_SEED + i * 100000
    for rep in range(int(sav.rep.max()) + 1):
        gen = FB2.generate_logor if tag == "l2" else H.generate
        df, mu_true = gen(cell["mechanism"], cell["strength"], spec, seed0 + rep)
        y, se = df.yi.to_numpy(), df.sei.to_numpy()
        for n, fn in (("trim_and_fill", ORIG.trim_and_fill), ("pet_peese", ORIG.pet_peese)):
            r, s = fn(y, se), idx[(rep, n)]
            chk.append((tag, i, rep, n, max(abs(r["mu"] - s.mu_hat), abs(r["ci_low"] - s.ci_low),
                                            abs(r["ci_high"] - s.ci_high))))
        res = {}
        for (rp, n) in [(rep, m) for m in PANEL + (["adaptshrink"] if mc else [])]:
            if (rp, n) in idx:
                s = idx[(rp, n)]
                res[n] = dict(mu_hat=s.mu_hat, ci_low=s.ci_low, ci_high=s.ci_high, converged=bool(s.converged))
        for n, fn in (("trim_and_fill", COR.trim_and_fill), ("pet_peese", COR.pet_peese)):
            r = fn(y, se)
            res[n] = dict(mu_hat=r["mu"], ci_low=r["ci_low"], ci_high=r["ci_high"], converged=True)
        base = dict(mu=0.2 if mc else cell["mu"], tau=0.1 if mc else cell["tau"], k=40 if mc else cell["k"],
                    mechanism=cell["mechanism"], strength=cell["strength"],
                    outcome="logor" if tag == "l2" else "continuous", rep=rep, true_mu=mu_true)
        if mc:
            mcdata.extend((tag, cell["mechanism"], rep, a, b) for a, b in zip(y, se))
            names = list(res)
        else:
            t1, th = derive(res, y, se)
            base.update(pet_t1=t1, tau_hat=th)
            names = PANEL + DERIVED
        for n in names:
            r = res[n]
            rows.setdefault(tag, []).append({**base, "method": n, "mu_hat": r["mu_hat"], "ci_low": r["ci_low"],
                                             "ci_high": r["ci_high"], "converged": r["converged"]})
    print(tag, i, flush=True)
for tag, v in rows.items():
    pd.DataFrame(v).to_csv(OUT / f"{tag}.csv", index=False)
c = pd.DataFrame(chk, columns=["tag", "cell", "rep", "method", "maxdiff"])
c.to_csv(OUT / "regeneration_check.csv", index=False)
print(c.groupby(["tag", "method"]).maxdiff.agg(["count", "max"]))
pd.DataFrame(mcdata, columns=["tag", "mechanism", "rep", "yi", "sei"]).to_csv(OUT / "focused_data.csv", index=False)
