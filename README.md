# Google Patents Scraper API

Scrape Google Patents with a JSON API. This repo has working Python examples for DataGuru's Google Patents scraper APIs: Google Patents Patent Details and Google Patents Patent Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Patents APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Patents Patent Details](#google-patents-patent-details) | Get a patent's full record from its Google Patents URL or publication number, including abstract, claims, description, inventors, assignees, key dates, legal status and expiration, CPC classifications, citations, cited-by, similar documents, legal events, family and drawings. | $0.0022 | [https://dataguru.cc/apis/googlepatents-patent-details/](https://dataguru.cc/apis/googlepatents-patent-details/) |
| [Google Patents Patent Search](#google-patents-patent-search) | Search Google Patents by keyword and get matching patents and applications with publication numbers, titles, snippets, inventors, assignees, priority, filing, grant and publication dates, PDF and drawing links, family status by country and the top assignees, inventors and CPC classes. | $0.0012 | [https://dataguru.cc/apis/googlepatents-patent-search/](https://dataguru.cc/apis/googlepatents-patent-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/google-patents-scraper-api.git
cd google-patents-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py googlepatents-patent-details
```

## Examples

Every example covers all 2 Google Patents APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O google-patents.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Google Patents Patent Details

Get a patent's full record from its Google Patents URL or publication number, including abstract, claims, description, inventors, assignees, key dates, legal status and expiration, CPC classifications, citations, cited-by, similar documents, legal events, family and drawings.

- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/googlepatents-patent-details/
- Documentation: https://dataguru.cc/documentation/googlepatents-patent-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `patent_url` | string | yes | Google Patents URL (e.g. https://patents.google.com/patent/US5812678A/en) or a publication number such as US5812678A. |

**Response fields:** `publication_number`, `title`, `url`, `country_code`, `country_name`, `kind_code`, `publication_type`, `application_number`, `inventors`, `original_assignees`, `current_assignees`, `priority_date`, `filing_date`, `publication_date`, `grant_date`, `expiration_date`, `legal_status`, `translated_from`, `abstract`, `claims_count`, `claims`, `description`, `prior_art_keywords`, `prior_art_date`, `classifications`, `landscapes`, `pdf_url`, `images`, `external_links`, `events`, `citations`, `cited_by`, `non_patent_citations`, `similar_documents`, `legal_events`, `family`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlepatents/patents/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"patent_url": "https://patents.google.com/patent/US5812678A/en"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "publication_number": "string",
  "title": "string",
  "url": "https://example.com/...",
  "country_code": "string",
  "country_name": "string",
  "kind_code": "string",
  "publication_type": "string",
  "application_number": "string",
  "inventors": [
    "string"
  ],
  "original_assignees": [
    "string"
  ],
  "current_assignees": [
    "string"
  ],
  "priority_date": "2026-01-01T12:00:00Z",
  "filing_date": "2026-01-01T12:00:00Z",
  "publication_date": "2026-01-01T12:00:00Z",
  "grant_date": "2026-01-01T12:00:00Z",
  "expiration_date": "2026-01-01T12:00:00Z",
  "legal_status": "string",
  "translated_from": "string",
  "abstract": "string",
  "claims_count": 0,
  "claims": [
    {
      "number": 0,
      "text": "string",
      "dependent": false,
      "depends_on": [
        0
      ]
    }
  ],
  "description": "string",
  "prior_art_keywords": [
    "string"
  ],
  "prior_art_date": "2026-01-01T12:00:00Z",
  "classifications": [
    {
      "code": "string",
      "description": "string",
      "is_first": false,
      "hierarchy": [
        {
          "code": "string",
          "description": "string"
        }
      ]
    }
  ],
  "landscapes": [
    "string"
  ],
  "pdf_url": "https://example.com/...",
  "images": [
    {
      "thumbnail_url": "https://example.com/...",
      "full_url": "https://example.com/..."
    }
  ],
  "external_links": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "events": [
    {
      "date": "2026-01-01T12:00:00Z",
      "title": "string",
      "type": "string",
      "critical": false,
      "current": false
    }
  ],
  "citations": [
    {
      "publication_number": "string",
      "url": "https://example.com/...",
      "examiner_cited": false,
      "priority_date": "2026-01-01T12:00:00Z",
      "publication_date": "2026-01-01T12:00:00Z",
      "assignee": "string",
      "title": "string"
    }
  ],
  "cited_by": [
    {
      "publication_number": "string",
      "url": "https://example.com/...",
      "examiner_cited": false,
      "priority_date": "2026-01-01T12:00:00Z",
      "publication_date": "2026-01-01T12:00:00Z",
      "assignee": "string",
      "title": "string"
    }
  ],
  "non_patent_citations": [
    "string"
  ],
  "similar_documents": [
    {
      "publication_number": "string",
      "is_patent": false,
      "url": "https://example.com/...",
      "publication_date": "2026-01-01T12:00:00Z",
      "title": "string"
    }
  ],
  "legal_events": [
    {
      "date": "2026-01-01T12:00:00Z",
      "code": "string",
      "title": "string",
      "description": "string"
    }
  ],
  "family": {
    "family_id": "1234567890",
    "applications": [
      {
        "application_number": "string",
        "legal_status": "string",
        "representative_publication": "string",
        "priority_date": "2026-01-01T12:00:00Z",
        "filing_date": "2026-01-01T12:00:00Z",
        "title": "string"
      }
    ],
    "country_status": [
      {
        "country_code": "string",
        "count": 0,
        "publications": [
          "string"
        ]
      }
    ]
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Patents Patent Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Google Patents Patent Search

Search Google Patents by keyword and get matching patents and applications with publication numbers, titles, snippets, inventors, assignees, priority, filing, grant and publication dates, PDF and drawing links, family status by country and the top assignees, inventors and CPC classes.

- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/googlepatents-patent-search/
- Documentation: https://dataguru.cc/documentation/googlepatents-patent-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `assignee` | string | no | Only return publications assigned to this company or person, e.g. "Bose Corporation". |
| `country` | string | no | Only return publications from these patent offices, e.g. US, EP, WO or CN (comma-separated for several, e.g. "US,EP"). |
| `date_from` | string | no | Only return publications with a priority date on or after this date (YYYY-MM-DD). |
| `date_to` | string | no | Only return publications with a priority date on or before this date (YYYY-MM-DD). |
| `inventor` | string | no | Only return publications naming this inventor. |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `patent_type` | string | no | Only return utility patents (patent) or design patents (design). Allowed: `patent`, `design`. |
| `query` | string | yes | Search keywords, e.g. "noise cancellation headphones". |
| `sort` | string | no | Result order - relevance (best match first), new (newest first) or old (oldest first). Default: `relevance`. Allowed: `relevance`, `new`, `old`. |
| `status` | string | no | Only return granted patents (grant) or applications (application). Allowed: `grant`, `application`. |

**Response fields:** `query`, `page`, `total_results`, `total_pages`, `returned_results`, `search_url`, `results`, `top_assignees`, `top_inventors`, `top_cpc_classes`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlepatents/patents/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "noise cancellation headphones"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "page": 0,
  "total_results": 0,
  "total_pages": 0,
  "returned_results": 0,
  "search_url": "https://example.com/...",
  "results": [
    {
      "rank": 0,
      "publication_number": "string",
      "title": "string",
      "snippet": "string",
      "url": "https://example.com/...",
      "priority_date": "2026-01-01T12:00:00Z",
      "filing_date": "2026-01-01T12:00:00Z",
      "grant_date": "2026-01-01T12:00:00Z",
      "publication_date": "2026-01-01T12:00:00Z",
      "inventor": "string",
      "assignee": "string",
      "language": "string",
      "pdf_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/...",
      "figures": [
        {
          "thumbnail_url": "https://example.com/...",
          "full_url": "https://example.com/..."
        }
      ],
      "family_status": [
        {
          "country_code": "string",
          "state": "string"
        }
      ],
      "is_similar_document": false
    }
  ],
  "top_assignees": [
    {
      "name": "string",
      "count": 0
    }
  ],
  "top_inventors": [
    {
      "name": "string",
      "count": 0
    }
  ],
  "top_cpc_classes": [
    {
      "name": "string",
      "count": 0
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Patents Patent Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
