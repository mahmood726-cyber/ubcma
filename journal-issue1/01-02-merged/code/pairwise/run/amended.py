"""Amended held-out run (see ../../DESIGN_AMENDMENT.md).

Every replicate is saved as soon as it finishes; re-running skips what exists.
Usage: python amended.py <workers> <stop "YYYY-MM-DD HH:MM">"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, time, warnings, ctypes, datetime as dt
from multiprocessing import Pool
sys.dont_write_bytecode = True
from common import *
from scipy.special import expit
import fast
import heldout as OLD

OUT = ROOT / "results" / "heldout2"
SEED_AMENDED = 20261209
BLOCK = 10
CELLS = OLD.grid()


def _draw_logor(rng, spec, n):
    """Candidate 2x2 trials, same distributions as field_bakeoff2.generate_logor."""
    n_ctrl = rng.integers(20, 200, size=n)
    n_trt = rng.integers(20, 200, size=n)
    p_c = rng.uniform(0.1, 0.5, size=n)
    quality = rng.binomial(1, p=np.array([0.35, 0.28, 0.22]), size=(n, 3)).astype(float)
    internal_bias = quality @ np.array(H._quality_lambda(spec.quality_bias))
    theta = spec.mu + (rng.normal(0, spec.tau, size=n) if spec.tau > 0 else 0.0)
    p_t = expit(np.log(p_c / (1 - p_c)) + theta + internal_bias)
    a = rng.binomial(n_trt, p_t); c = rng.binomial(n_ctrl, p_c)
    b = n_trt - a; d = n_ctrl - c
    y = np.log((a + 0.5) * (d + 0.5) / ((b + 0.5) * (c + 0.5)))
    se = np.sqrt(1/(a+0.5) + 1/(b+0.5) + 1/(c+0.5) + 1/(d+0.5))
    return y, se, quality, quality.mean(axis=1)


def generate_amended(c, spec, cell, rep, batch=64):
    """Draw candidates until spec.k are published. Returns (data frame, candidates needed)."""
    rng = np.random.default_rng([SEED_AMENDED, cell, rep])
    keep, got, drawn = [], 0, 0
    while got < spec.k:
        if c["outcome"] == "logor":
            y, se, quality, qs = _draw_logor(rng, spec, batch)
        else:
            y, se, quality, qs = H._base_draw(rng, H.Spec(mu=spec.mu, tau=spec.tau, k=batch, quality_bias=spec.quality_bias))
        sel = FB2._apply_selection(y, se, qs, c["mechanism"], "strong", spec, rng)
        idx = np.flatnonzero(sel)[: spec.k - got]
        keep.append((y[idx], se[idx], quality[idx], qs[idx]))
        got += len(idx)
        if got >= spec.k:
            n_candidates = drawn + int(idx[-1]) + 1
        drawn += batch
        if drawn > 1_000_000:
            raise RuntimeError("selection too severe")
    y, se, quality, qs = (np.concatenate([k[j] for k in keep]) for j in range(4))
    df = H._make_df(y, se, quality, qs, np.ones(len(y), bool))
    return df, n_candidates


def make_data(gen, i, rep):
    c = CELLS[i]
    spec = H.Spec(mu=c["mu"], tau=c["tau"], k=c["k"], quality_bias=c["quality"])
    if gen == "amended":
        df, ncand = generate_amended(c, spec, i, rep)
    else:                                   # "original" and "shared" (no selection)
        f = FB2.generate_logor if c["outcome"] == "logor" else H.generate
        df, _ = f(c["mechanism"], "strong", spec, OLD.SEED + i * 100000 + rep)
        ncand = -1
    return df, spec.mu, ncand


def one(gen, i, rep):
    df, mu_true, ncand = make_data(gen, i, rep)
    y, se, qs = df.yi.to_numpy(), df.sei.to_numpy(), df.quality_score.to_numpy()
    data = dataset(df)
    res = {m: fast.run_method(m, y, se, qs, data) for m in PANEL}
    t1, th = derive(res, y, se)
    return [(gen, i, rep, m, mu_true, res[m]["mu_hat"], res[m]["ci_low"], res[m]["ci_high"],
             int(bool(res[m]["converged"])), t1, th, len(y), ncand) for m in PANEL + DERIVED]


COLS = ["gen", "cell", "rep", "method", "true_mu", "mu_hat", "ci_low", "ci_high", "converged",
        "pet_t1", "tau_hat", "k_obs", "n_candidates"]


def path_for(gen, i, block):
    return OUT / gen / f"cell_{i:03d}" / f"block_{block:03d}.csv"


STOP = None


def init(stop):
    global STOP
    STOP = stop
    warnings.filterwarnings("ignore")
    k32 = ctypes.windll.kernel32
    k32.GetCurrentProcess.restype = ctypes.c_void_p
    k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000)        # below normal
    fast.install()


def work(task):
    gen, i, block = task
    path = path_for(gen, i, block)
    done = pd.read_csv(path) if path.exists() else None
    have = set(done.rep) if done is not None else set()
    todo = [r for r in range(block * BLOCK, (block + 1) * BLOCK) if r not in have]
    if not todo or time.time() > STOP:
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    frames = [done] if done is not None else []
    for rep in todo:
        frames.append(pd.DataFrame(one(gen, i, rep), columns=COLS))
        tmp = path.with_suffix(".tmp")
        pd.concat(frames, ignore_index=True).to_csv(tmp, index=False)
        for attempt in range(20):
            try:
                tmp.replace(path); break
            except PermissionError:                       # file briefly locked by a scanner
                time.sleep(0.5)
    return len(todo)


def tasks():
    sel = [i for i, c in enumerate(CELLS) if c["mechanism"] != "none"]
    non = [i for i, c in enumerate(CELLS) if c["mechanism"] == "none"]
    amended = [("amended", i) for i in sel] + [("shared", i) for i in non]
    original = [("original", i) for i in sel]
    out = []
    for b in range(25):                                    # stage 1
        out += [(g, i, b) for g, i in amended + original]
    for b in range(25, 100):                               # stage 2
        out += [(g, i, b) for g, i in amended]
    for b in range(25, 100):                               # stage 3
        out += [(g, i, b) for g, i in original]
    return out


if __name__ == "__main__":
    n_workers = int(sys.argv[1])
    stop = dt.datetime.strptime(sys.argv[2], "%Y-%m-%d %H:%M").timestamp()
    # keep the computer from idle-sleeping while this process runs
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)
    OUT.mkdir(parents=True, exist_ok=True)
    todo, n, t0 = tasks(), 0, time.time()
    print(f"start {dt.datetime.now():%H:%M} tasks {len(todo)}", flush=True)
    with Pool(n_workers, initializer=init, initargs=(stop,)) as p:
        for j, m in enumerate(p.imap(work, todo, chunksize=1), 1):
            n += m
            if j % 160 == 0:
                print(f"{dt.datetime.now():%H:%M} tasks {j}/{len(todo)} new data sets {n} rate {n / (time.time() - t0):.2f}/s", flush=True)
    print(f"finished {dt.datetime.now():%H:%M} new data sets {n}")
