"""Original grids, original seeds.
(a) regenerate every replicate and compare the as-submitted estimators with the saved output
    (all fast methods on every replicate; UBCMA, Henmi-Copas, Copas on replicates 0-1 of each cell);
(b) recompute the panel with corrected trim-and-fill and PET-PEESE, re-using saved UBCMA and
    Henmi-Copas values (their code is unchanged)."""
import sys, time
from multiprocessing import Pool
from common import *
from common import _run_method

SAVED = ROOT / "saved_output"
OUT = ROOT / "results" / "orig_grids"
FAST = ["dl_hksj", "reml_hksj", "vevea_hedges", "p_curve", "p_uniform_star", "adaptshrink_solo"]

def jobs():
    for tag, grid in (("v1", FB.build_grid()), ("c2", FB2.build_grid("continuous")),
                      ("l2", FB2.build_grid("logor"))):
        for i, c in enumerate(grid):
            yield tag, i, c
    for strength in ("strong", "moderate"):
        for i, mech in enumerate(["smooth", "step", "copas"]):
            yield f"mc_{strength}", i, dict(mu=0.2, tau=0.1, k=40, mechanism=mech, strength=strength)

def saved_rows(tag, cell):
    name = f"{tag}_perrep.csv"
    df = pd.read_csv(SAVED / (name if tag.startswith("mc") else
                              (f"field_{name}" if tag == "v1" else f"field2_{name}")))
    m = np.ones(len(df), bool)
    for k in ("mu", "tau", "k", "mechanism", "strength"):
        if k in df:
            m &= (df[k] == cell[k]).to_numpy()
    return df[m]

def work(job):
    tag, i, cell = job
    path = OUT / f"{tag}_{i:03d}.csv"
    if path.exists():
        return
    sav = saved_rows(tag, cell)
    idx = {(r.rep, r.method): r for r in sav.itertuples()}
    mc = tag.startswith("mc")
    spec = H.Spec() if mc else H.Spec(mu=cell["mu"], tau=cell["tau"], k=cell["k"], quality_bias="moderate")
    seed0 = H.BASE_SEED if mc else H.BASE_SEED + i * 100000
    rows, chk = [], []
    for rep in range(int(sav.rep.max()) + 1):
        gen = FB2.generate_logor if tag == "l2" else H.generate
        df, mu_true = gen(cell["mechanism"], cell["strength"], spec, seed0 + rep)
        y, se, qs = df.yi.to_numpy(), df.sei.to_numpy(), df.quality_score.to_numpy()
        # (a) reproduction of the as-submitted values
        old = {}
        for n, fn in (("trim_and_fill", ORIG.trim_and_fill), ("pet_peese", ORIG.pet_peese)):
            r = fn(y, se); old[n] = dict(mu_hat=r["mu"], ci_low=r["ci_low"], ci_high=r["ci_high"], converged=True)
        fast = {n: _run_method(n, y, se, qs, None) for n in FAST if (rep, n) in idx}
        old.update(fast)
        if rep < 2:
            data = dataset(df)
            for n in ("ubcma", "henmi_copas"):
                if (rep, n) in idx:
                    old[n] = _run_method(n, y, se, qs, data)
            if (rep, "copas") in idx:
                r = ORIG.copas_selection(y, se)
                old["copas"] = dict(mu_hat=r["mu"], ci_low=r["ci_low"], ci_high=r["ci_high"], converged=True)
        for n, r in old.items():
            if (rep, n) not in idx:
                continue
            s = idx[(rep, n)]
            a = np.array([r["mu_hat"], r["ci_low"], r["ci_high"]], float)
            b = np.array([s.mu_hat, s.ci_low, s.ci_high], float)
            d = np.abs(a - b); d[(np.isnan(a) & np.isnan(b)) | (a == b)] = 0
            chk.append(dict(tag=tag, cell=i, rep=rep, method=n, maxdiff=float(np.max(np.where(np.isnan(d), np.inf, d)))))
        # (b) corrected panel
        res = dict(fast)
        for n in ("dl_hksj", "reml_hksj", "vevea_hedges", "p_curve", "p_uniform_star", "adaptshrink_solo"):
            if n not in res:
                res[n] = _run_method(n, y, se, qs, None)
        res["trim_and_fill"] = _run_method("trim_and_fill", y, se, qs, None)
        res["pet_peese"] = _run_method("pet_peese", y, se, qs, None)
        data = None
        for n in ("ubcma", "henmi_copas"):
            if (rep, n) in idx:
                s = idx[(rep, n)]
                res[n] = dict(mu_hat=s.mu_hat, ci_low=s.ci_low, ci_high=s.ci_high, converged=bool(s.converged))
            else:  # the focused grids did not save Henmi-Copas
                data = data or dataset(df)
                res[n] = _run_method(n, y, se, qs, data)
        t1, th = derive(res, y, se)
        for n in PANEL + DERIVED:
            r = res[n]
            rows.append(dict(mu=cell["mu"], tau=cell["tau"], k=cell["k"], mechanism=cell["mechanism"],
                             strength=cell["strength"], outcome="logor" if tag == "l2" else "continuous",
                             rep=rep, method=n, true_mu=mu_true, mu_hat=r["mu_hat"], ci_low=r["ci_low"],
                             ci_high=r["ci_high"], converged=bool(r["converged"]), pet_t1=t1, tau_hat=th,
                             k_obs=len(y)))
    pd.DataFrame(chk).to_csv(OUT / f"{tag}_{i:03d}.check", index=False)
    pd.DataFrame(rows).to_csv(path, index=False)
    print(tag, i, "done", flush=True)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with Pool(int(sys.argv[1])) as p:
        p.map(work, list(jobs()), chunksize=1)
    print("ALL DONE")
