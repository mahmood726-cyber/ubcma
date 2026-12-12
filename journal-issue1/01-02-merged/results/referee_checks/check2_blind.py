"""Check 2: AdaptShrink-auto with the quality indicators withheld from UBCMA (all set to zero).

Data are regenerated from the recorded seeds; PET-PEESE, trim-and-fill and REML rows are the saved
ones (they never see the indicators). Resumable: each call runs for about <seconds> and appends
finished tasks to ubcma_blind/part_NNN.csv.

Usage: python -B check2_blind.py <workers> <seconds>"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, time, warnings, ctypes
from multiprocessing import Pool
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
MERGED = HERE.parents[1]
sys.path.insert(0, str(MERGED / "code" / "pairwise" / "run"))
from common import *  # noqa: E402,F403
import amended as A   # noqa: E402
import fast           # noqa: E402

SAVED = MERGED.parent / "01-adaptshrink" / "code" / "results" / "heldout2"
OUT = HERE / "ubcma_blind"
SEL = [i for i, c in enumerate(A.CELLS) if c["mechanism"] != "none"]
NON = [i for i, c in enumerate(A.CELLS) if c["mechanism"] == "none"]
QCOLS = ["rob_selection", "rob_measurement", "rob_reporting"]
KEYS = ("mu_hat", "ci_low", "ci_high", "converged")
STOP = None


def tasks():
    """All 96 scenarios of one block of 10 replicates before the next block; main generator first."""
    main = [("amended", i) for i in SEL] + [("shared", i) for i in NON]
    out = [(g, i, b) for b in range(100) for g, i in main]
    return out + [("original", i, b) for b in range(100) for i in SEL]


def init(stop):
    global STOP
    STOP = stop
    warnings.filterwarnings("ignore")
    k32 = ctypes.windll.kernel32
    k32.GetCurrentProcess.restype = ctypes.c_void_p
    k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000)
    fast.install()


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
        zero = df.copy()
        zero[QCOLS] = 0.0
        u = fast.fast_ubcma(dataset(zero))
        res["ubcma"] = u
        derive(res, y, se)
        a = res["adaptshrink_auto"]
        rows.append((gen, i, rep, mu_true, u["mu_hat"], u["ci_low"], u["ci_high"], int(bool(u["converged"])),
                     a["mu_hat"], a["ci_low"], a["ci_high"], int(bool(a["converged"])), chk))
    return task, rows


COLS = ["gen", "cell", "rep", "true_mu", "u_mu", "u_lo", "u_hi", "u_conv", "a_mu", "a_lo", "a_hi", "a_conv",
        "saved_reproduction_diff"]

if __name__ == "__main__":
    workers, seconds = int(sys.argv[1]), float(sys.argv[2])
    t0 = time.time()
    OUT.mkdir(exist_ok=True)
    parts = sorted(OUT.glob("part_*.csv"))
    done = set()
    for p in parts:
        d = pd.read_csv(p, usecols=["gen", "cell", "rep"])
        done |= set(zip(d.gen, d.cell, d.rep // A.BLOCK))
    todo = [t for t in tasks() if t not in done]
    path = OUT / f"part_{len(parts):03d}.csv"
    n, worst = 0, 0.0
    with Pool(workers, initializer=init, initargs=(t0 + seconds,)) as pool:
        for task, rows in pool.imap_unordered(work, todo[:4000], chunksize=1):
            if rows is None:
                continue
            frame = pd.DataFrame(rows, columns=COLS)
            frame.to_csv(path, mode="a", header=not path.exists(), index=False)
            n += 1
            worst = max(worst, frame.saved_reproduction_diff.max())
    total = len(tasks())
    print(f"this call {n} tasks ({n * A.BLOCK} data sets) in {time.time() - t0:.0f}s; "
          f"done {len(done) + n}/{total}; worst reproduction diff {worst:.2e}")
