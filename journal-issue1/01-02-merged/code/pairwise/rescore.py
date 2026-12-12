"""Re-score the saved per-replicate files of the main run into ../../results/pairwise/tables2."""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "run"))
import score2  # noqa: E402
score2.RES = HERE.parents[2] / "01-adaptshrink" / "code" / "results" / "heldout2"
score2.TAB = HERE.parents[1] / "results" / "pairwise" / "tables2"
score2.TAB.mkdir(parents=True, exist_ok=True)
for gen in ("amended", "original"):
    score2.score(gen)
