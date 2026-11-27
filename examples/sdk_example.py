"""Google Patents scraper API: DataGuru Python SDK example.

Runs DataGuru's Google Patents APIs and prints the JSON they return:
  - Google Patents Patent Details: $0.0022 per successful request ($2.20 per 1,000)
  - Google Patents Patent Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py googlepatents-patent-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def googlepatents_patent_details(dg):
    """Google Patents Patent Details: Get a patent's full record from its Google Patents URL or publication number, including abstract, claims, description, inventors, assignees, key dates, legal status and expiration, CPC classifications, citations, cited-by, similar documents, legal events, family and drawings."""
    return dg.call(
        "googlepatents-patent-details",
        patent_url="https://patents.google.com/patent/US5812678A/en",
    )


def googlepatents_patent_search(dg):
    """Google Patents Patent Search: Search Google Patents by keyword and get matching patents and applications with publication numbers, titles, snippets, inventors, assignees, priority, filing, grant and publication dates, PDF and drawing links, family status by country and the top assignees, inventors and CPC classes."""
    return dg.call(
        "googlepatents-patent-search",
        query="noise cancellation headphones",
    )


EXAMPLES = {
    "googlepatents-patent-details": googlepatents_patent_details,
    "googlepatents-patent-search": googlepatents_patent_search,
}
DEFAULT = ['googlepatents-patent-details', 'googlepatents-patent-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
