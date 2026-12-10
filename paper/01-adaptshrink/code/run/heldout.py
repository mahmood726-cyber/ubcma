"""Held-out evaluation: parameter values and seeds not used while the three constants
(a = 2.0, c = 4, tau0 = 0.2) were chosen. Constants frozen. Design fixed before any run."""
import sys, itertools
from multiprocessing import Pool
from common import *
from common import _run_method

OUT = ROOT / "results" / "heldout"
SEED = 20261208
REPS = 20

def grid():
    cells = []
    for q, mu, tau, k, mech in itertools.product(["none", "moderate"], [0.0, 0.3], [0.05, 0.2, 0.4], [8, 25],
                                                 ["none", "step", "copas"]):
        cells.append(dict(outcome="continuous", quality=q, mu=mu, tau=tau, k=k, mechanism=mech))
    for q, mu, tau, k, mech in itertools.product(["none", "moderate"], [0.0, 0.5], [0.2], [8, 25],
                                                 ["none", "step", "copas"]):
        cells.append(dict(outcome="logor", quality=q, mu=mu, tau=tau, k=k, mechanism=mech))
    return cells

def work(job):
    rep, i, c = job
    path = OUT / f"rep{rep:02d}" / f"cell_{i:03d}.csv"
    if path.exists():
        return
    spec = H.Spec(mu=c["mu"], tau=c["tau"], k=c["k"], quality_bias=c["quality"])
    gen = FB2.generate_logor if c["outcome"] == "logor" else H.generate
    df, mu_true = gen(c["mechanism"], "strong", spec, SEED + i * 100000 + rep)
    y, se, qs = df.yi.to_numpy(), df.sei.to_numpy(), df.quality_score.to_numpy()
    data = dataset(df)
    res = {n: _run_method(n, y, se, qs, data) for n in PANEL}
    t1, th = derive(res, y, se)
    rows = [{**c, "cell": i, "strength": "strong", "rep": rep, "method": n, "true_mu": mu_true,
             "mu_hat": res[n]["mu_hat"], "ci_low": res[n]["ci_low"], "ci_high": res[n]["ci_high"],
             "converged": bool(res[n]["converged"]), "pet_t1": t1, "tau_hat": th, "k_obs": len(y)}
            for n in PANEL + DERIVED]
    tmp = path.with_suffix(".tmp")
    pd.DataFrame(rows).to_csv(tmp, index=False)
    tmp.replace(path)

if __name__ == "__main__":
    # Replicate-major order: every completed replicate covers all 96 cells, so stopping early
    # (a wall-clock decision, taken without looking at results) leaves a balanced design.
    jobs = [(rep, i, c) for rep in range(REPS) for i, c in enumerate(grid())]
    for rep in range(REPS):
        (OUT / f"rep{rep:02d}").mkdir(parents=True, exist_ok=True)
    with Pool(int(sys.argv[1])) as p:
        for n, _ in enumerate(p.imap(work, jobs, chunksize=1), 1):
            if n % 96 == 0:
                print("replicates complete:", n // 96, flush=True)
    print("ALL DONE")
