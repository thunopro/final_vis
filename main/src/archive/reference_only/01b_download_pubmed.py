"""Step 1b — PubMed (US National Library of Medicine / NIH), free E-utilities, no key.
(1) Monthly counts 2019-01..2025-12 on the WHOLE PubMed: all papers, AI papers, generative-AI/LLM papers,
    papers on AI in research & scientific writing  -> pubmed_counts.json ("monthly")
(2) Yearly counts of abstracts containing LLM 'marker' words (Kobak et al. 2025) and control words
    -> pubmed_counts.json ("markers")
(3) The topical corpus (title, abstract, MeSH, journal, dates) of records matching CORPUS_QUERY
    -> pubmed_corpus.csv + pubmed_query.json
Existing files are kept (delete them to re-download)."""
import json, time
import xml.etree.ElementTree as ET
import pandas as pd
import requests
from paths import PUBMED

EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
SERIES = {
    "all": "",
    "ai": '("artificial intelligence"[tiab] OR "machine learning"[tiab] OR "deep learning"[tiab] OR "neural network"[tiab] OR "natural language processing"[tiab])',
    "genai": '(chatgpt[tiab] OR "large language model"[tiab] OR "large language models"[tiab] OR "generative AI"[tiab] OR "generative artificial intelligence"[tiab] OR GPT-4[tiab])',
    "ai_research": '(("artificial intelligence"[tiab] OR chatgpt[tiab] OR "large language model*"[tiab] OR "generative AI"[tiab] OR "machine learning"[tiab] OR "natural language processing"[tiab]) AND '
                   '("scientific writing"[tiab] OR "academic writing"[tiab] OR "medical writing"[tiab] OR "peer review"[tiab] OR "scientific publishing"[tiab] OR "scholarly publishing"[tiab] '
                   'OR "research integrity"[tiab] OR plagiarism[tiab] OR authorship[tiab] OR "systematic review automation"[tiab] OR "literature screening"[tiab] OR "manuscript writing"[tiab]))',
}
MARKERS = ["delve", "intricate", "underscore", "showcasing", "pivotal", "meticulous", "commendable", "realm"]
CONTROLS = ["methodology", "patients", "significant"]
AI = ('("Artificial Intelligence"[MeSH] OR "Natural Language Processing"[MeSH] OR "Generative Artificial Intelligence"[MeSH] '
      'OR chatgpt[tiab] OR "large language model"[tiab] OR "large language models"[tiab] OR "generative AI"[tiab] '
      'OR "artificial intelligence"[tiab] OR "machine learning"[tiab] OR "natural language processing"[tiab])')
SCHOLARLY = ('("Writing"[Majr] OR "Publishing"[Majr] OR "Peer Review, Research"[Majr] OR "Authorship"[Majr] OR "Plagiarism"[Majr] '
             'OR "Scientific Misconduct"[Majr] OR "Editorial Policies"[Majr] OR "Periodicals as Topic"[Majr] '
             'OR "scientific writing"[ti] OR "academic writing"[ti] OR "medical writing"[ti] OR "peer review"[ti] '
             'OR "scientific publishing"[ti] OR "academic publishing"[ti] OR "scholarly publishing"[ti] OR plagiarism[ti] '
             'OR authorship[ti] OR "research integrity"[ti] OR "scientific integrity"[ti] OR "academic integrity"[ti] '
             'OR "scientific manuscripts"[ti] OR "scientific papers"[ti] OR "research papers"[ti] OR "scientific abstracts"[ti] '
             'OR "journal editors"[ti] OR "scientific literature"[ti] '
             'OR ((systematic review*[ti] OR "literature review"[ti]) AND (screening[ti] OR automat*[ti])))')
CORPUS_QUERY = f"{AI} AND {SCHOLARLY} AND hasabstract AND english[la]"


def get(endpoint, **params):
    for k in range(6):
        try:
            time.sleep(0.4)                                    # < 3 requests / second without key
            r = requests.get(EU + endpoint, params=params, timeout=120)
            if r.status_code == 200:
                return r
        except requests.RequestException:
            pass
        time.sleep(2 + 2 * k)
    raise RuntimeError(endpoint)


def count(term):
    return int(get("esearch.fcgi", db="pubmed", term=term, rettype="count", retmode="json").json()["esearchresult"]["count"])


def counts():
    path = PUBMED / "pubmed_counts.json"
    if path.exists():
        return
    d = {"retrieved": time.strftime("%Y-%m-%d"), "series": SERIES, "monthly": {}, "markers": {}}
    for key, q in SERIES.items():
        for y in range(2019, 2026):
            for m in range(1, 13):
                dp = f"{y}/{m:02d}[dp]"
                d["monthly"][f"{key}|{y}-{m:02d}"] = count(f"{q} AND {dp}" if q else dp)
    for w in MARKERS + CONTROLS:
        for y in range(2019, 2026):
            d["markers"][f"{w}|{y}"] = count(f"{w}[tiab] AND {y}[dp]")
    for y in range(2019, 2026):
        d["markers"][f"_all_abstract|{y}"] = count(f"hasabstract AND {y}[dp]")
    path.write_text(json.dumps(d, indent=1))


def text(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def parse(xml):
    rows = []
    for a in ET.fromstring(xml).findall(".//PubmedArticle"):
        c = a.find("MedlineCitation"); art = c.find("Article")
        pdate = art.find("Journal/JournalIssue/PubDate")
        hist = {h.get("PubStatus"): h for h in a.findall("PubmedData/History/PubMedPubDate")}
        ent = hist.get("pubmed") if hist.get("pubmed") is not None else hist.get("entrez")
        ed = art.find("ArticleDate")
        rows.append(dict(
            pmid=text(c.find("PMID")), title=text(art.find("ArticleTitle")),
            abstract=" ".join(text(x) for x in art.findall("Abstract/AbstractText")),
            journal=text(art.find("Journal/Title")),
            pub_year=(text(pdate.find("Year")) or text(pdate.find("MedlineDate"))[:4]) if pdate is not None else "",
            pub_month=text(pdate.find("Month")) if pdate is not None else "",
            epub_date="-".join(text(ed.find(k)) for k in ("Year", "Month", "Day")) if ed is not None else "",
            pubmed_date="-".join(text(ent.find(k)) for k in ("Year", "Month", "Day")) if ent is not None else "",
            pub_types="|".join(text(p) for p in art.findall("PublicationTypeList/PublicationType")),
            mesh="|".join(text(m.find("DescriptorName")) for m in c.findall("MeshHeadingList/MeshHeading")),
            keywords="|".join(text(k) for k in c.findall("KeywordList/Keyword")),
            n_authors=len(art.findall("AuthorList/Author")),
            country=text(c.find("MedlineJournalInfo/Country"))))
    return rows


def corpus():
    if (PUBMED / "pubmed_corpus.csv").exists():
        return
    ids, n = [], {}
    for y in range(2019, 2027):
        r = get("esearch.fcgi", db="pubmed", term=f"{CORPUS_QUERY} AND {y}[dp]", retmax=9999, retmode="json").json()
        ids += r["esearchresult"]["idlist"]; n[y] = int(r["esearchresult"]["count"])
    rows = []
    for i in range(0, len(ids), 200):
        rows += parse(get("efetch.fcgi", db="pubmed", id=",".join(ids[i:i + 200]), retmode="xml").content)
    pd.DataFrame(rows).to_csv(PUBMED / "pubmed_corpus.csv", index=False)
    (PUBMED / "pubmed_query.json").write_text(json.dumps(dict(query=CORPUS_QUERY, search_counts=n,
                                                              retrieved=time.strftime("%Y-%m-%d"), n_records=len(rows)), indent=1))


if __name__ == "__main__":
    counts(); corpus(); print("PubMed data ready in", PUBMED)
