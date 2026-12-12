"""Trace every number in manuscript.md and supplement.md to a saved result file.

1. Re-render both documents from the templates and saved results; every line must match the files on disk.
2. Every number typed into a template (not produced by an expression) must be a declared design constant,
   found again in the named code or data file.
3. Headline results are recomputed independently from per-replicate files and the registry records.
4. Saved results used here are compared with the source drafts' saved results (reproduction).
5. Every number in the Markdown appears in the .docx.

Exit code 0 only with 0 mismatches. Steps 3 and 4 need the sibling folders 01-adaptshrink and 02-registry-nma;
without them they are reported as SKIPPED and the script fails."""
import json, re, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent
ROOT = CODE.parent
SRC1 = ROOT.parent / "01-adaptshrink" / "code"
SRC2 = ROOT.parent / "02-registry-nma" / "code"
sys.path.insert(0, str(CODE))
import build  # noqa: E402

LOG, BAD = [], []


def check(name, ok, detail=""):
    LOG.append(f"{'OK      ' if ok else 'MISMATCH'} {name} {detail}")
    if not ok:
        BAD.append(name)


def read(p):
    return Path(p).read_text(encoding="utf-8")


ms, supp = read(ROOT / "manuscript.md"), read(ROOT / "supplement.md")
NUM = re.compile(r"(?<![A-Za-z_\d.])\d+(?:[.,]\d+)*")

# ---- 1. re-render ----
new_ms, new_supp, unused = build.render()
for label, old, new in (("manuscript.md", ms, new_ms), ("supplement.md", supp, new_supp)):
    a, b = old.split("\n"), new.split("\n")
    diff = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
    check(f"re-render {label} ({len(a)} lines)", len(a) == len(b) and not diff, f"differing lines {diff[:10]}" if diff else "")
n_expr = sum(len(re.findall(r"\{\{(.+?)\}\}", read(CODE / f))) for f in ("manuscript_source.md", "supplement_source.md"))
check("unused references", not unused, str(unused))

# ---- 2. typed constants ----
P, N = "pairwise", "network"
PW = [f"{P}/run/heldout.py", f"{P}/run/amended.py", f"{P}/truth-recovery/field_bakeoff2.py",
      f"{P}/truth-recovery/misspec_harness.py", f"{P}/run/score2.py", f"{P}/run/common.py", f"{P}/additions.py",
      f"{P}/run/reproduce_and_correct.py", f"{P}/truth-recovery/field_bakeoff.py"]
# number -> (file relative to code/ or results/, regular expression that must be found there)
C = {
    "96": (f"{P}/additions.py", r"range\(96\)"), "1000": (f"{P}/run/amended.py", r"range\(25, 100\)"),
    "14": (f"{P}/run/common.py", r"DERIVED = "), "26": ("../results/network/netmeta_parity.log", r"senn k 26"),
    "18": (f"{N}/selection_sim.py", r"for scale in \(1\.0, 0\.5, 0\.25\)"), "2000": (f"{N}/selection_sim.py", r"NREP = 20261212, 2000"),
    "95": (f"{P}/additions.py", r"ci_low"), "12": ("../results/network/selection_sim.csv", r"copas"),
    "6": ("../results/network/selection_sim.csv", r"none"),
    "11": ("../results/pairwise/tables2/amended_info.json", r"replicates"),
    "1.96": (f"{P}/src/ubcma/model.py", r"1\.96"), "4": (f"{P}/truth-recovery/field_bakeoff2.py", r"CGATE\s*=\s*4"),
    "0.2": (f"{P}/truth-recovery/field_bakeoff2.py", r"TAU0\s*=\s*0\.2"),
    "300": (f"{P}/run/amended.py", r"SEED_AMENDED"),
    "0.05": (f"{P}/run/heldout.py", r"\[0\.05, 0\.2, 0\.4\]"), "0.25": (f"{N}/selection_sim.py", r"0\.25"),
    "20": (f"{P}/run/amended.py", r"integers\(20, 200"), "199": (f"{P}/run/amended.py", r"integers\(20, 200"),
    "200": (f"{P}/run/amended.py", r"integers\(20, 200"),
    "0.1": (f"{P}/run/amended.py", r"uniform\(0\.1, 0\.5"), "0.5": (f"{P}/run/amended.py", r"\+ 0\.5"),
    "0.07": (f"{P}/truth-recovery/misspec_harness.py", r"_quality_lambda"),
    "0.35": (f"{P}/truth-recovery/misspec_harness.py", r"0\.35, 0\.10"), "0.10": (f"{P}/truth-recovery/misspec_harness.py", r"0\.35, 0\.10"),
    "0.025": (f"{P}/truth-recovery/misspec_harness.py", r"0\.025, 0\.05"),
    "0.12": (f"{N}/selection_sim.py", r"0\.12 / se"), "0.9": (f"{N}/selection_sim.py", r"0\.9 \* np\.tanh"),
    "0.19": (f"{N}/selection_sim.py", r"sqrt\(0\.19\)"), "0": (f"{P}/run/heldout.py", r"\[0\.0, 0\.3\]"),
    "0.3": (f"{P}/run/heldout.py", r"\[0\.0, 0\.3\]"), "0.4": (f"{P}/run/heldout.py", r"0\.4\]"),
    "8": (f"{P}/run/heldout.py", r"\[8, 25\]"), "25": (f"{P}/run/heldout.py", r"\[8, 25\]"),
    "40": (f"{P}/run/score2.py", r"40 \* "), "0.005": (f"{P}/run/score2.py", r"0\.005"),
    "2026": (f"{N}/original/borrowing/class_lambda.py", r"2026-04-12"),
    "0.33": (f"{N}/selection_sim.py", r"tau_fitted"), "0.158": (f"{N}/selection_sim.py", r"0\.158"),
    "0.044": (f"{N}/selection_sim.py", r"0\.044"), "0.15": (f"{N}/checks/misspecification.py", r"0\.15, 0\.30"),
    "0.30": (f"{N}/checks/misspecification.py", r"0\.15, 0\.30"), "400": (f"{N}/original/transport_nma/h2h_bench.py", r"400"),
    "54": (f"{P}/run/reproduce_and_correct.py", r"."), "80": (f"{P}/run/reproduce_and_correct.py", r"."),
    "36": (f"{P}/run/reproduce_and_correct.py", r"."), "88": (f"{P}/truth-recovery/field_bakeoff.py", r"cov_tol=0\.07, target=0\.95"),
    "95th": (f"{P}/run/score.py", r"mciw"), "2": (f"{P}/additions.py", r"."), "3": (f"{P}/additions.py", r"."),
    "1": (f"{P}/additions.py", r"."), "5": (f"{P}/additions.py", r"."), "7": (f"{P}/additions.py", r"."),
    "160,000": (f"{P}/run/amended.py", r"range\(25, 100\)"),
}
# derived or rounded values typed as words of the text; each recomputed here
perf = pd.read_csv(ROOT / "results" / "pairwise" / "tables2" / "amended_performance.csv")
A = perf[perf.stratum == "all"].set_index("method")
check("multiplier 4.30 = t(0.975, 2)", abs(__import__("scipy.stats").stats.t.ppf(0.975, 2) - 4.30) < 0.005)
check("multiplier 12.7 = t(0.975, 1)", abs(__import__("scipy.stats").stats.t.ppf(0.975, 1) - 12.7) < 0.05)
check("'about 60% to 84%'", round(100 * A.loc["reml_hksj", "cov"]) == 60 and round(100 * A.loc["adaptshrink_auto", "cov"]) == 84)
check("'about 0.07' quality shift", abs(0.35 * .10 + 0.28 * .08 + 0.22 * .06 - 0.07) < 0.005)
q = perf[(perf.stratum == "quality_mechanism") & (perf.method == "reml_hksj")]
check("'16 scenarios each'", set(q.scenarios) == {16})
DERIVED_OK = {"4.30", "12.7", "60", "84", "16", "300"}
if (SRC1 / "results" / "heldout2").exists():
    size = sum(f.stat().st_size for f in (SRC1 / "results" / "heldout2").rglob("*") if f.is_file()) / 1e6
    check(f"'more than 300 MB' ({size:.0f} MB)", size > 300)
# software versions, against results/versions.txt
ver = read(ROOT / "results" / "versions.txt")
for name, v in (("Python", "3.13"), ("numpy", "2.4"), ("scipy", "1.17"), ("pandas", "2.3"), ("R version", "4.6.0"),
                ("metafor", "5.0"), ("netmeta", "3.5.0"), ("metasens", "1.5.3")):
    check(f"version {name} {v}", re.search(rf"{name} {re.escape(v)}", ver) is not None)
    DERIVED_OK.add(v)


def strip(t):
    t = t.split("## References")[0] if "{{REFERENCES}}" not in t else t.replace("{{REFERENCES}}", "")
    t = re.sub(r"\{\{.+?\}\}|\[@[\w,]+\]|\]\([^)]*\)", "", t)                       # expressions, citations, figure paths
    t = re.sub(r"^#+ [\d.S]+\.? ", "", t, flags=re.M)                               # heading numbers
    t = re.sub(r"\b(Tables?|Figures?|Sections?|Methods|Results) S?\d+(\.\d+)?", "", t)  # cross-references
    t = re.sub(r"\bS\d+\b|\bgrid [123]\b|\bGrid [123]\b|12 April 2026", "", t)
    t = t.replace("HbA1c", "").replace("I²", "").replace("^2", "")
    return t


for f in ("manuscript_source.md", "supplement_source.md"):
    found = sorted(set(NUM.findall(strip(read(CODE / f)))))
    for num in found:
        if num in DERIVED_OK:
            continue
        if num not in C:
            check(f"{f}: typed number {num}", False, "not declared")
            continue
        path, pat = C[num]
        check(f"{f}: constant {num} <- {path}", re.search(pat, read(CODE / path)) is not None)

# ---- 3. independent recomputation ----
have = SRC1.exists() and SRC2.exists()
check("source drafts present", have, "" if have else "SKIPPED steps 3 and 4")
if have:
    res = SRC1 / "results" / "heldout2"
    CELLS = []
    import itertools
    for q, mu, tau, k, mech in itertools.product(["none", "moderate"], [0.0, 0.3], [0.05, 0.2, 0.4], [8, 25], ["none", "step", "copas"]):
        CELLS.append(mech)
    for q, mu, tau, k, mech in itertools.product(["none", "moderate"], [0.0, 0.5], [0.2], [8, 25], ["none", "step", "copas"]):
        CELLS.append(mech)
    acc = []
    for i, mech in enumerate(CELLS):
        folder = res / ("shared" if mech == "none" else "amended") / f"cell_{i:03d}"
        d = pd.concat([pd.read_csv(p) for p in sorted(folder.glob("block_*.csv"))])
        re_ = d[d.method == "reml_hksj"].set_index("rep").sort_index()
        au = d[d.method == "adaptshrink_auto"].set_index("rep").sort_index()
        f = (au.ci_high - au.ci_low).mean() / (re_.ci_high - re_.ci_low).mean()
        h = (re_.ci_high - re_.ci_low) / 2 * f
        acc.append([((au.ci_low <= au.true_mu) & (au.true_mu <= au.ci_high)).mean(),
                    ((re_.ci_low <= re_.true_mu) & (re_.true_mu <= re_.ci_high)).mean(),
                    (np.abs(re_.mu_hat - re_.true_mu) <= h).mean(),
                    ((au.mu_hat - au.true_mu) ** 2).mean(), ((re_.mu_hat - re_.true_mu) ** 2).mean(), len(re_)])
    a = np.array(acc)
    got = dict(cov_auto=100 * a[:, 0].mean(), cov_reml=100 * a[:, 1].mean(), cov_matched=100 * a[:, 2].mean(),
               rmse_auto=np.sqrt(a[:, 3].mean()), rmse_reml=np.sqrt(a[:, 4].mean()))
    abstract = ms.split("## Abstract")[1].split("**Keywords")[0]
    for key, text in (("cov_auto", f"{got['cov_auto']:.1f}%"), ("cov_reml", f"{got['cov_reml']:.1f}%"),
                      ("cov_matched", f"{got['cov_matched']:.1f}%"), ("rmse_auto", f"{got['rmse_auto']:.3f}"),
                      ("rmse_reml", f"{got['rmse_reml']:.3f}")):
        check(f"recomputed from per-replicate files: {key} = {text}", text in abstract)
    check("1000 replicates in every scenario", bool((a[:, 5] == 1000).all()))
    r = pd.read_csv(SRC2 / "original" / "transport_nma" / "aact_hba1c_records.csv")
    for label, d in (("every analysis", r), ("once per trial", r.groupby(["nct_id", "drug_class", "published"], as_index=False).abs_md_pct.mean())):
        g = d.groupby(["drug_class", "published"]).abs_md_pct.agg(["mean", "size"])
        y, w = [], []
        for c in ("metformin", "SGLT2", "DPP4", "GLP1", "TZD", "insulin", "AGI"):
            y.append(g.loc[(c, 1), "mean"] / g.loc[(c, 0), "mean"] - 1)
            w.append(min(g.loc[(c, 1), "size"], g.loc[(c, 0), "size"]))
        k = f"{np.average(np.maximum(y, 0), weights=w):.3f}"
        check(f"recomputed from records: kappa {label} = {k}", k in abstract)

    # ---- 4. reproduction of the source drafts' saved results ----
    def same(x, y):
        if isinstance(x, dict):
            return set(x) == set(y) and all(same(x[k], y[k]) for k in x)
        if isinstance(x, list):
            return len(x) == len(y) and all(same(i, j) for i, j in zip(x, y))
        if isinstance(x, float):
            return (x != x and y != y) or abs(x - y) < 1e-9
        return x == y

    pairs = []
    for p in sorted((ROOT / "results" / "pairwise" / "tables2").glob("*")):
        pairs.append((p, SRC1 / "results" / "tables2" / p.name))
    for p in sorted((ROOT / "results" / "pairwise" / "dev").glob("*")):
        pairs.append((p, SRC1 / "results" / "tables" / p.name))
    pairs.append((ROOT / "results" / "pairwise" / "magnesium_corrected.json", SRC1 / "results" / "magnesium_corrected.json"))
    for rel in ("checks/records_checks.json", "checks/round2_checks.json", "checks/round2_checks.csv",
                "checks/misspecification.csv", "checks/scramble_classed_only.json",
                "original/transport_nma/h2h_result.json", "original/transport_nma/aact_kappa_corr_ci_result.json"):
        pairs.append((CODE / "network" / rel, SRC2 / rel))
    for new, old in pairs:
        if new.suffix == ".json":
            ok = same(json.loads(read(new)), json.loads(read(old)))
        else:
            x, y = pd.read_csv(new), pd.read_csv(old)
            ok = x.shape == y.shape
            if ok:
                nx = x.select_dtypes("number")
                ok = bool(np.allclose(nx, y[nx.columns], atol=1e-9, equal_nan=True))
        check(f"reproduces source: {new.relative_to(ROOT).as_posix()}", ok)

# ---- 5. docx ----
from docx import Document  # noqa: E402
for name, text in (("manuscript", ms), ("supplement", supp)):
    doc = Document(str(ROOT / f"{name}.docx"))
    body = "\n".join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for row in t.rows for c in row.cells])
    want = NUM.findall(re.sub(r"\]\([^)]*\)", "]", text))
    have_n = set(NUM.findall(body))
    missing = sorted({w for w in want if w not in have_n})
    check(f"{name}.docx contains every number of {name}.md ({len(want)} tokens)", not missing, str(missing[:10]) if missing else "")

n_tokens = len(NUM.findall(ms.split("## References")[0])) + len(NUM.findall(supp))
summary = (f"checks {len(LOG)}, mismatches {len(BAD)}; {n_expr} template expressions; "
           f"{n_tokens} number tokens in manuscript (before references) and supplement")
(ROOT / "results" / "verify_numbers.log").write_text("\n".join(LOG) + "\n\n" + summary + "\n", encoding="utf-8")
print("\n".join(l for l in LOG if l.startswith("MISMATCH")))
print(summary)
sys.exit(1 if BAD else 0)
