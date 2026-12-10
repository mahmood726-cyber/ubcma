"""Round 2: resolve every DOI in manuscript.md against Crossref and every PMID against NCBI esummary.
Compares year, first-author surname and a title fragment. Output: references_verified.json"""
import json, re, sys, urllib.request, urllib.parse, time
from pathlib import Path
H = Path(__file__).resolve().parent
md = (H.parent.parent / "manuscript.md").read_text(encoding="utf-8")
refs = [l for l in md.split("\n") if re.match(r"^\d+\. ", l) and "doi:" in l]
UA = {"User-Agent": "reference-check/1.0 (mailto:none@example.org)"}
def get(url):
    for a in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e:
            err = str(e); time.sleep(2)
    return {"error": err}
out = []
for line in refs:
    n = int(line.split(".")[0]); doi = re.search(r"doi:(\S+?)\.?(?:\s|$)", line).group(1).rstrip(".")
    pm = re.search(r"PMID: (\d+)", line)
    cr = get("https://api.crossref.org/works/" + urllib.parse.quote(doi)).get("message", {})
    title = (cr.get("title") or [""])[0]
    year = (cr.get("issued", {}).get("date-parts") or [[None]])[0][0]
    auth = [a.get("family", "") for a in cr.get("author", [])]
    first = line.split(". ", 1)[1].split(" ")[0].strip(",")
    rec = dict(n=n, doi=doi, crossref_ok=bool(cr), cr_title=title, cr_year=year, cr_first_author=auth[:1],
               year_in_ms=int(re.search(r"\b(19|20)\d\d\b", line).group(0)),
               title_match=bool(title) and re.sub(r"\W", "", title.lower())[:40] in re.sub(r"\W", "", line.lower()),
               first_author_match=bool(auth) and auth[0].lower().replace("ü", "u").replace("ue", "u")[:4] == first.lower().replace("ü", "u")[:4])
    if pm:
        es = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + pm.group(1))
        r = es.get("result", {}).get(pm.group(1), {})
        ids = {i["idtype"]: i["value"] for i in r.get("articleids", [])}
        rec.update(pmid=pm.group(1), pubmed_title=r.get("title", ""), pubmed_doi=ids.get("doi", ""),
                   pmid_doi_agree=ids.get("doi", "").lower() == doi.lower())
    out.append(rec); time.sleep(0.3)
json.dump(out, open(H / "references_verified.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for r in out:
    print(r["n"], "CR" if r["crossref_ok"] else "NO-CR", "title" if r["title_match"] else "TITLE?", "auth" if r["first_author_match"] else "AUTH?",
          "yr", r["cr_year"], r["year_in_ms"], "pmid-doi", r.get("pmid_doi_agree", "n/a"), "|", r["cr_title"][:60])
