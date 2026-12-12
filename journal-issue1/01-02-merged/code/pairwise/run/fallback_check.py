"""How often did the generator keep every study in a 'selection' cell? (It does so after
repeated failures to retain the minimum number.) Original seeds and held-out data."""
from common import *
from reproduce_and_correct import jobs, saved_rows

rows = []
for tag, i, cell in jobs():
    if cell["mechanism"] == "none":
        continue
    mc = tag.startswith("mc")
    spec = H.Spec() if mc else H.Spec(mu=cell["mu"], tau=cell["tau"], k=cell["k"], quality_bias="moderate")
    seed0 = H.BASE_SEED if mc else H.BASE_SEED + i * 100000
    n = int(saved_rows(tag, cell).rep.max()) + 1
    for rep in range(n):
        gen = FB2.generate_logor if tag == "l2" else H.generate
        df, _ = gen(cell["mechanism"], cell["strength"], spec, seed0 + rep)
        rows.append((tag, i, spec.k, cell["mechanism"], len(df) == spec.k))
d = pd.DataFrame(rows, columns=["grid", "cell", "k", "mechanism", "all_kept"])
d.groupby(["grid", "k", "mechanism"]).all_kept.mean().reset_index().to_csv(ROOT / "results" / "tables" / "fallback_dev.csv", index=False)
print(d.groupby(["grid", "k", "mechanism"]).all_kept.mean().round(2).to_string())
c = d.groupby(["grid", "cell"]).all_kept.mean()
print("cells with >10% unselected:", (c > 0.1).groupby("grid").sum().to_dict(), "of", c.groupby("grid").size().to_dict())
h = pd.read_csv(ROOT / "results" / "tables" / "heldout_perrep.csv")
h = h[(h.method == "reml_hksj") & (h.mechanism != "none")]
hc = (h.k_obs == h.k).groupby(h.cell).mean()
print("held-out cells with >10% unselected:", int((hc > 0.1).sum()), "of", len(hc), "| datasets:", round(float((h.k_obs == h.k).mean()), 3))
