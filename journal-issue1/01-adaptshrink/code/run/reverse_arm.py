"""Post hoc arm of 17 December 2026 (../../RULES_17dec.md, item 1): bias towards no effect and larger effects.
Same generator, estimators and constants as amended.py; only the true effects and seeds differ.
Usage: python -B reverse_arm.py <workers>"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, itertools, warnings
from multiprocessing import Pool
sys.dont_write_bytecode = True
from common import *  # noqa: F403
import amended as A
import fast

OUT = ROOT / "results" / "reverse"
SEED = 20261217
REPS, BLOCK = 250, 10


def grid():
    cells = []
    for q, mu, tau, k, mech in itertools.product(["none", "moderate"], [-0.5, -0.3, 0.8], [0.05, 0.2, 0.4], [8, 25],
                                                 ["none", "step", "copas"]):
        cells.append(dict(outcome="continuous", quality=q, mu=mu, tau=tau, k=k, mechanism=mech))
    for q, mu, tau, k, mech in itertools.product(["none", "moderate"], [-0.5, 0.8], [0.2], [8, 25],
                                                 ["none", "step", "copas"]):
        cells.append(dict(outcome="logor", quality=q, mu=mu, tau=tau, k=k, mechanism=mech))
    return cells


def init():
    warnings.filterwarnings("ignore")
    A.CELLS, A.SEED_AMENDED = grid(), SEED
    fast.install()


def work(task):
    i, block = task
    path = OUT / f"cell_{i:03d}" / f"block_{block:03d}.csv"
    if path.exists():
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    frames = [pd.DataFrame(A.one("amended", i, rep), columns=A.COLS)
              for rep in range(block * BLOCK, (block + 1) * BLOCK)]
    tmp = path.with_suffix(".tmp")
    pd.concat(frames, ignore_index=True).to_csv(tmp, index=False)
    tmp.replace(path)
    return BLOCK


if __name__ == "__main__":
    tasks = [(i, b) for b in range(REPS // BLOCK) for i in range(len(grid()))]
    OUT.mkdir(parents=True, exist_ok=True)
    with Pool(int(sys.argv[1]), initializer=init) as p:
        for j, _ in enumerate(p.imap(work, tasks, chunksize=1), 1):
            if j % 330 == 0:
                print("tasks", j, "/", len(tasks), flush=True)
    print("ALL DONE")
