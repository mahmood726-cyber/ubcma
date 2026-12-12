"""AdaptShrink-auto with other risk-of-bias ratings given to UBCMA (added after review, 12 December 2026).

  blind  all three ratings set to zero; all 1000 replicates of both generators
  noisy  each rating of each study flipped with probability 0.2; replicates 0-99 of the amended generator

Data are regenerated from the recorded seeds; PET-PEESE, trim-and-fill and REML rows are the saved
ones (they never see the ratings). Resumable: each call runs for about <seconds> and appends finished
blocks to ../results/referee/ubcma_<mode>/part_NNN.csv.

Usage: python -B referee_ubcma.py <blind|noisy> <workers> <seconds>"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, time, warnings, ctypes
from multiprocessing import Pool
sys.dont_write_bytecode = True
from common import *  # noqa: F403
import amended as A
import fast

SAVED = ROOT / "results" / "heldout2"
SEL = [i for i, c in enumerate(A.CELLS) if c["mechanism"] != "none"]
NON = [i for i, c in enumerate(A.CELLS) if c["mechanism"] == "none"]
QCOLS = ["rob_selection", "rob_measurement", "rob_reporting"]
KEYS = ("mu_hat", "ci_low", "ci_high", "converged")
FLIP, FLIP_SEED = 0.2, 20261212
GEN_CODE = {"amended": 0, "shared": 1, "original": 2}
STOP = MODE = None


def tasks(mode):
    main = [("amended", i) for i in SEL] + [("shared", i) for i in NON]
    out = [(g, i, b) for b in range(100 if mode == "blind" else 10) for g, i in main]
    if mode == "blind":
        out += [("original", i, b) for b in range(100) for i in SEL]
    return out


def init(stop, mode):
    global STOP, MODE
    STOP, MODE = stop, mode
    warnings.filterwarnings("ignore")
    k32 = ctypes.windll.kernel32
    k32.GetCurrentProcess.restype = ctypes.c_void_p
    k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000)
    fast.install()


def ratings(df, gen, i, rep):
    out = df.copy()
    if MODE == "blind":
        out[QCOLS] = 0.0
    else:
        rng = np.random.default_rng([FLIP_SEED, GEN_CODE[gen], i, rep])
        flip = rng.random((len(df), 3)) < FLIP
        out[QCOLS] = np.where(flip, 1.0 - df[QCOLS].to_numpy(), df[QCOLS].to_numpy())
    return out


def work(task):
    gen, i, block = task
    if time.time() > STOP:
        return task, None
    saved = pd.read_csv(SAVED / gen / f"cell_{i:03d}" / f"block_{block:03d}.csv")
    rows = []
    for rep in range(block * A.BLOCK, (block + 1) * A.BLOCK):
        s = saved[saved.rep == rep].set_index("method")
        df, mu_true, _ = A.make_data(gen, i, rep)
        y, se = df.yi.to_numpy(), df.sei.to_numpy()
        res = {m: {k: s.at[m, k] for k in KEYS} for m in ("reml_hksj", "trim_and_fill", "pet_peese", "ubcma")}
        for r in res.values():
            r["converged"] = bool(r["converged"])
        _, tau_hat = derive(res, y, se)                  # saved inputs must give back the saved result
        given = res["adaptshrink_auto"]
        chk = max(abs(tau_hat - s.at["adaptshrink_auto", "tau_hat"]),
                  abs(np.nan_to_num(given["mu_hat"] - s.at["adaptshrink_auto", "mu_hat"])),
                  abs(np.nan_to_num(given["ci_high"] - s.at["adaptshrink_auto", "ci_high"])),
                  abs(len(y) - s.at["adaptshrink_auto", "k_obs"]))
        u = fast.fast_ubcma(dataset(ratings(df, gen, i, rep)))
        res["ubcma"] = u
        derive(res, y, se)
        a = res["adaptshrink_auto"]
        rows.append((gen, i, rep, mu_true, u["mu_hat"], u["ci_low"], u["ci_high"], int(bool(u["converged"])),
                     a["mu_hat"], a["ci_low"], a["ci_high"], int(bool(a["converged"])), chk))
    return task, rows


COLS = ["gen", "cell", "rep", "true_mu", "u_mu", "u_lo", "u_hi", "u_conv", "a_mu", "a_lo", "a_hi", "a_conv",
        "saved_reproduction_diff"]

if __name__ == "__main__":
    mode, workers, seconds = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    assert mode in ("blind", "noisy")
    t0 = time.time()
    OUT = ROOT / "results" / "referee" / f"ubcma_{mode}"
    OUT.mkdir(parents=True, exist_ok=True)
    parts = sorted(OUT.glob("part_*.csv"))
    done = set()
    for p in parts:
        d = pd.read_csv(p, usecols=["gen", "cell", "rep"])
        done |= set(zip(d.gen, d.cell, d.rep // A.BLOCK))
    todo = [t for t in tasks(mode) if t not in done]
    path = OUT / f"part_{len(parts):03d}.csv"
    n, worst = 0, 0.0
    with Pool(workers, initializer=init, initargs=(t0 + seconds, mode)) as pool:
        for task, rows in pool.imap_unordered(work, todo[:4000], chunksize=1):
            if rows is None:
                continue
            frame = pd.DataFrame(rows, columns=COLS)
            frame.to_csv(path, mode="a", header=not path.exists(), index=False)
            n += 1
            worst = max(worst, frame.saved_reproduction_diff.max())
    print(f"this call {n} blocks in {time.time() - t0:.0f}s; done {len(done) + n}/{len(tasks(mode))}; "
          f"worst reproduction diff {worst:.2e}")
