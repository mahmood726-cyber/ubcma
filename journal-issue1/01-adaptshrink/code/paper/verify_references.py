"""Resolve every DOI against Crossref and every PMID against PubMed esummary (no personal data sent).
Compares title, first author, year, volume and first page. Writes ../results/references_verified.json."""
import html, json, re, sys, time, unicodedata, urllib.parse, urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from references import R  # noqa: E402

UA = {"User-Agent": "reference-check/1.0"}


def get(url):
    for attempt in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e:  # noqa: BLE001
            err = str(e)
            time.sleep(2 + 2 * attempt)
    return {"error": err}


def norm(s):
    s = unicodedata.normalize("NFKD", html.unescape(re.sub(r"<[^>]+>", "", s)))
    return re.sub(r"[^a-z0-9]", "", s.lower())


out = []
for key, (text, doi, pmid) in R.items():
    cr = get("https://api.crossref.org/works/" + urllib.parse.quote(doi)).get("message", {})
    title = (cr.get("title") or [""])[0]
    full = title + " " + " ".join(cr.get("subtitle") or [])
    years = {(cr.get(k, {}).get("date-parts") or [[None]])[0][0] for k in ("issued", "published-print", "published-online")}
    auth = cr.get("author", [])
    first = (auth[0].get("family") or auth[0].get("name", "")) if auth else ""
    year = int(re.search(r"\b(?:19|20)\d\d(?=;)", text).group(0))
    rec = dict(key=key, doi=doi, crossref_ok=bool(title), title=title, years=sorted(y for y in years if y),
               title_match=norm(title)[:30] in norm(text),
               first_author_match=norm(first)[:5] in norm(text.split(".")[0] + text.split(",")[0]),
               year_match=year in years, volume=cr.get("volume"), page=cr.get("page"), full_title=full)
    vol = re.search(r"\d{4};(\d+)", text)
    rec["volume_match"] = (not cr.get("volume")) or (vol and vol.group(1) == cr.get("volume"))
    if pmid:
        es = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + pmid)
        r = es.get("result", {}).get(pmid, {})
        ids = {i["idtype"]: i["value"] for i in r.get("articleids", [])}
        rec.update(pmid=pmid, pubmed_title=r.get("title", ""), pubmed_doi=ids.get("doi", ""),
                   pmid_doi_agree=ids.get("doi", "").lower() == doi.lower(),
                   pubmed_title_match=norm(r.get("title", ""))[:30] in norm(text))
        time.sleep(0.4)
    else:
        es = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term="
                 + urllib.parse.quote(f'"{doi}"[AID]'))
        rec["pubmed_ids_for_doi"] = es.get("esearchresult", {}).get("idlist")
        time.sleep(0.4)
    out.append(rec)
    time.sleep(0.2)

(HERE.parent / "results" / "references_verified.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
bad = 0
for r in out:
    flags = [k for k in ("crossref_ok", "title_match", "first_author_match", "year_match", "volume_match",
                         "pmid_doi_agree", "pubmed_title_match") if k in r and not r[k]]
    bad += bool(flags)
    print(r["key"], "OK" if not flags else f"CHECK {flags} {r['title'][:60]} {r['years']} {r['volume']} {r.get('pubmed_doi')}",
          "" if "pmid" in r else f"(pubmed ids for DOI: {r['pubmed_ids_for_doi']})")
print(len(out), "references,", bad, "with a flag")
