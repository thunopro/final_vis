"""Step 0 — Data collection from ONE source: PubMed (US National Library of Medicine, NIH).
(a) The analysed corpus: every English PubMed record with an abstract that matches QUERY
    (AI concept AND research/writing/publishing concept), 2019–2026 -> data/raw/pubmed_corpus.csv
(b) The statistics table for RQ1 is built from the same database (s2c_pubmed_stats.py).
Free NCBI E-utilities, no key, <=3 requests/second."""
import time, json
import xml.etree.ElementTree as ET
import pandas as pd
import requests
from config import RAW

EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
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
QUERY = f"{AI} AND {SCHOLARLY} AND hasabstract AND english[la]"
YEARS = range(2019, 2027)


def get(endpoint, **params):
    for k in range(6):
        try:
            time.sleep(0.4)
            r = requests.get(EU + endpoint, params=params, timeout=120)
            if r.status_code == 200:
                return r
        except requests.RequestException:
            pass
        time.sleep(2 + 2 * k)
    raise RuntimeError(endpoint)


def text(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def parse(xml):
    rows = []
    for a in ET.fromstring(xml).findall(".//PubmedArticle"):
        c = a.find("MedlineCitation"); art = c.find("Article")
        abst = " ".join(text(x) for x in art.findall("Abstract/AbstractText"))
        pd_ = art.find("Journal/JournalIssue/PubDate")
        year = text(pd_.find("Year")) if pd_ is not None else ""
        medline = text(pd_.find("MedlineDate")) if pd_ is not None else ""
        month = text(pd_.find("Month")) if pd_ is not None else ""
        ed = art.find("ArticleDate")
        hist = {h.get("PubStatus"): h for h in a.findall("PubmedData/History/PubMedPubDate")}
        ent = hist.get("pubmed") or hist.get("entrez")
        rows.append(dict(
            pmid=text(c.find("PMID")), title=text(art.find("ArticleTitle")), abstract=abst,
            journal=text(art.find("Journal/Title")), pub_year=year or medline[:4], pub_month=month,
            epub_date="-".join(text(ed.find(k)) for k in ("Year", "Month", "Day")) if ed is not None else "",
            pubmed_date="-".join(text(ent.find(k)) for k in ("Year", "Month", "Day")) if ent is not None else "",
            pub_types="|".join(text(p) for p in art.findall("PublicationTypeList/PublicationType")),
            mesh="|".join(text(m.find("DescriptorName")) for m in c.findall("MeshHeadingList/MeshHeading")),
            keywords="|".join(text(k) for k in c.findall("KeywordList/Keyword")),
            n_authors=len(art.findall("AuthorList/Author")),
            country=text(c.find("MedlineJournalInfo/Country")),
        ))
    return rows


def main():
    ids, counts = [], {}
    for y in YEARS:
        r = get("esearch.fcgi", db="pubmed", term=f"{QUERY} AND {y}[dp]", retmax=9999, retmode="json").json()
        ids += r["esearchresult"]["idlist"]; counts[y] = int(r["esearchresult"]["count"])
    print("search counts", counts, "ids", len(ids))
    rows = []
    for i in range(0, len(ids), 200):
        rows += parse(get("efetch.fcgi", db="pubmed", id=",".join(ids[i:i + 200]), retmode="xml").content)
    df = pd.DataFrame(rows)
    df.to_csv(RAW / "pubmed_corpus.csv", index=False)
    (RAW / "pubmed_query.json").write_text(json.dumps(dict(query=QUERY, years=[min(YEARS), max(YEARS)],
                                                           search_counts=counts, retrieved=time.strftime("%Y-%m-%d"),
                                                           n_records=len(df)), indent=1))
    print(len(df), "records saved")


if __name__ == "__main__":
    main()
