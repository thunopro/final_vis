#!/usr/bin/env python3
"""
download_openalex_data.py
Retrieves academic publications related to AI in academic writing, scientific research,
and scholarly publishing from OpenAlex (2019-2025).
Uses topic and concept filters for fast, rate-limit-safe harvesting.
"""

import os
import sys
import time
import json
import requests
import pandas as pd
from typing import List, Dict, Any

# Ensure proper PYTHONPATH
sys.path.insert(0, '/home/khacthu/snap/antigravity-cli/common/local/lib/python3.14/dist-packages')

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

OUTPUT_RAW_JSON = os.path.join(DATA_DIR, 'openalex_raw_sample.json')
OUTPUT_CSV = os.path.join(DATA_DIR, 'openalex_ai_academic_research_2019_2025.csv')

def reconstruct_abstract(inverted_index: Dict[str, List[int]]) -> str:
    """Reconstructs text from OpenAlex inverted index representation."""
    if not inverted_index or not isinstance(inverted_index, dict):
        return ""
    pos_word = []
    for word, positions in inverted_index.items():
        for pos in positions:
            pos_word.append((pos, word))
    pos_word.sort(key=lambda x: x[0])
    return " ".join([word for _, word in pos_word])

def fetch_topic_works(
    topic_id: str,
    topic_label: str,
    concept_filter: str = "C154945302",  # Artificial Intelligence
    max_count: int = 1200,
    per_page: int = 50
) -> List[Dict[str, Any]]:
    """
    Paginates through works for a given primary topic and concept.
    """
    base_url = "https://api.openalex.org/works"
    headers = {"User-Agent": "AcademicResearchProject/1.0 (mailto:khacthukhacthu@gmail.com)"}
    
    works = []
    page = 1
    max_pages = (max_count // per_page) + 2
    
    print(f"\n[Harvesting] {topic_label} ({topic_id}) | Max: {max_count}")
    
    while len(works) < max_count and page <= max_pages:
        filter_str = f"primary_topic.id:{topic_id},publication_year:2019-2025,has_abstract:true,language:en"
        if concept_filter:
            filter_str += f",concepts.id:{concept_filter}"
            
        params = {
            "filter": filter_str,
            "per_page": per_page,
            "page": page,
            "select": "id,doi,title,publication_year,publication_date,abstract_inverted_index,cited_by_count,type,open_access,primary_location,primary_topic,concepts,keywords,authorships"
        }
        
        try:
            resp = requests.get(base_url, params=params, headers=headers, timeout=25)
            if resp.status_code == 429:
                retry_after = int(resp.headers.get("Retry-After", 5))
                print(f"  [429] Rate limit hit. Pausing {retry_after}s...")
                time.sleep(retry_after + 1)
                continue
            elif resp.status_code != 200:
                print(f"  [Error {resp.status_code}] {resp.text[:100]}")
                break
                
            data = resp.json()
            results = data.get("results", [])
            if not results:
                print("  No further records returned.")
                break
                
            works.extend(results)
            print(f"  Page {page:02d}: retrieved {len(results)} works (Subtotal: {len(works)})")
            
            if len(results) < per_page:
                break
                
            page += 1
            time.sleep(0.1)  # safe polite pause
            
        except Exception as e:
            print(f"  Exception on page {page}: {e}")
            time.sleep(2)
            page += 1
            
    return works[:max_count]

def parse_work_record(w: Dict[str, Any]) -> Dict[str, Any]:
    """Extracts analytical fields from an OpenAlex work record."""
    work_id = w.get("id", "")
    doi = w.get("doi", "") or ""
    title = (w.get("title", "") or "").strip()
    pub_year = w.get("publication_year")
    pub_date = (w.get("publication_date", "") or "").strip()
    cited_by_count = w.get("cited_by_count", 0)
    work_type = w.get("type", "article")
    
    # Open Access
    oa_info = w.get("open_access", {}) or {}
    is_oa = oa_info.get("is_oa", False)
    oa_status = oa_info.get("oa_status", "closed")
    
    # Primary Source / Venue
    primary_loc = w.get("primary_location", {}) or {}
    source = (primary_loc.get("source", {}) or {}) if isinstance(primary_loc, dict) else {}
    venue_name = source.get("display_name", "") if isinstance(source, dict) else ""
    venue_type = source.get("type", "") if isinstance(source, dict) else ""
    
    # Topic hierarchy
    primary_topic = w.get("primary_topic", {}) or {}
    topic_name = primary_topic.get("display_name", "") if isinstance(primary_topic, dict) else ""
    subfield = (primary_topic.get("subfield", {}) or {}).get("display_name", "") if isinstance(primary_topic, dict) else ""
    field = (primary_topic.get("field", {}) or {}).get("display_name", "") if isinstance(primary_topic, dict) else ""
    domain = (primary_topic.get("domain", {}) or {}).get("display_name", "") if isinstance(primary_topic, dict) else ""
    
    # Concepts and Keywords
    concepts = [c.get("display_name", "") for c in w.get("concepts", []) if isinstance(c, dict) and c.get("score", 0) > 0.4]
    keywords = [kw.get("keyword", "") for kw in w.get("keywords", []) if isinstance(kw, dict)]
    
    # Abstract
    abstract = reconstruct_abstract(w.get("abstract_inverted_index", {})).strip()
    
    # Author details
    authorships = w.get("authorships", []) or []
    author_count = len(authorships)
    first_author_country = ""
    first_author_institution = ""
    if authorships and isinstance(authorships[0], dict):
        insts = authorships[0].get("institutions", [])
        if insts and isinstance(insts[0], dict):
            first_author_institution = insts[0].get("display_name", "")
            first_author_country = insts[0].get("country_code", "")
            
    # Pre-ChatGPT vs Post-ChatGPT Era segmentation
    # ChatGPT release date: November 30, 2022
    if pub_date:
        era = "Pre-ChatGPT" if pub_date < "2022-12-01" else "Post-ChatGPT"
    elif pub_year:
        era = "Pre-ChatGPT" if pub_year <= 2022 else "Post-ChatGPT"
    else:
        era = "Unknown"

    return {
        "id": work_id,
        "doi": doi,
        "title": title,
        "publication_year": pub_year,
        "publication_date": pub_date,
        "era": era,
        "abstract": abstract,
        "abstract_word_count": len(abstract.split()),
        "cited_by_count": cited_by_count,
        "work_type": work_type,
        "is_oa": is_oa,
        "oa_status": oa_status,
        "venue_name": venue_name,
        "venue_type": venue_type,
        "topic_name": topic_name,
        "subfield": subfield,
        "field": field,
        "domain": domain,
        "concepts": "; ".join(concepts),
        "keywords": "; ".join(keywords),
        "author_count": author_count,
        "first_author_country": first_author_country,
        "first_author_institution": first_author_institution
    }

def main():
    print("=" * 70)
    print("OpenAlex Academic Dataset Harvest (2019-2025)")
    print("Investigating: Impact of Generative AI on Academic Research & Writing")
    print("=" * 70)
    
    # Harvest targets across complementary core scholarly communication and AI education topics
    topic_configs = [
        ("T12648", "Academic Writing and Publishing", "C154945302", 1100),
        ("T13516", "Publishing and Scholarly Communication", "C154945302", 1000),
        ("T14414", "Artificial Intelligence in Education", "C154945302", 1200),
        ("T11636", "AI in Healthcare and Clinical Education", "C154945302", 600),
        ("T10181", "Natural Language Processing Techniques", "C154945302", 500)
    ]
    
    all_raw_works = []
    for tid, tname, cid, max_cnt in topic_configs:
        works = fetch_topic_works(tid, tname, concept_filter=cid, max_count=max_cnt)
        all_raw_works.extend(works)
        print(f"Done with {tname}. Cumulative collected: {len(all_raw_works)}")
        
    print(f"\nTotal raw works pulled: {len(all_raw_works)}")
    
    # Deduplication
    unique_works = {}
    for w in all_raw_works:
        wid = w.get("id")
        if wid and wid not in unique_works:
            unique_works[wid] = w
            
    print(f"Unique works after ID deduplication: {len(unique_works)}")
    
    # Parse and quality filter
    parsed = []
    for wid, w in unique_works.items():
        rec = parse_work_record(w)
        # Quality gates: substantial title (>15 chars), substantive abstract (>200 chars or >30 words)
        if len(rec["title"]) > 15 and rec["abstract_word_count"] >= 30:
            parsed.append(rec)
            
    print(f"High-quality records passing quality filters: {len(parsed)}")
    
    df = pd.DataFrame(parsed)
    
    # Statistical breakdown
    print("\n--- Distribution by Era ---")
    print(df["era"].value_counts())
    
    print("\n--- Distribution by Publication Year ---")
    print(df["publication_year"].value_counts().sort_index())
    
    print("\n--- Distribution by Work Type ---")
    print(df["work_type"].value_counts().head(5))
    
    print("\n--- Top Venues ---")
    print(df["venue_name"].replace("", "Unknown").value_counts().head(5))
    
    # Export clean dataset
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"\n[Saved CSV] {OUTPUT_CSV} ({len(df)} rows, {len(df.columns)} columns)")
    
    # Export sample JSON for reproducibility audit
    sample_raw = [unique_works[k] for k in list(unique_works.keys())[:200]]
    with open(OUTPUT_RAW_JSON, "w", encoding="utf-8") as f:
        json.dump(sample_raw, f, ensure_ascii=False, indent=2)
    print(f"[Saved Sample JSON] {OUTPUT_RAW_JSON}")
    
    print("\nData harvesting completed successfully!")

if __name__ == "__main__":
    main()
