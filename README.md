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
  "publication_number": "US5812678A",
  "title": "Auscultation augmentation device",
  "url": "https://patents.google.com/patent/US5812678A/en",
  "country_code": "US",
  "country_name": "United States",
  "kind_code": "A",
  "publication_type": "Patent",
  "application_number": "US08/606,567",
  "inventors": [
    "Stanley J. Scalise",
    "Adele Scalise Rainone",
    "Dennis W. Davis"
  ],
  "original_assignees": [
    "Individual"
  ],
  "current_assignees": [
    "Individual"
  ],
  "priority_date": "1996-02-26",
  "filing_date": "1996-02-26",
  "publication_date": "1998-09-22",
  "grant_date": "1998-09-22",
  "expiration_date": "2016-02-26",
  "legal_status": "Expired - Fee Related",
  "translated_from": null,
  "abstract": "A noise-canceling biological sound monitoring system provides electronic noise cancellation at the pickup head by using a primary transducer to sense anatomy sounds and a secondary sensor as a noise monitor. The system philosophy emphasizes the capability to provide the medical practitioner with an improved signal-to-noise ratio while at the same time maintaining the character of the sound to…",
  "claims_count": 26,
  "claims": [
    {
      "number": 2,
      "text": "2. A system as claimed in claim 1, wherein said means for delivering output of said processing system to said sound transducer is an electrical connection.",
      "dependent": true,
      "depends_on": [
        1
      ]
    },
    {
      "number": 3,
      "text": "3. A system as claimed in claim 2, wherein said processing system provides an audio output for the purpose of recording sounds and an audio input for the replay of recorded sounds through said sound transducer.",
      "dependent": true,
      "depends_on": [
        2
      ]
    },
    {
      "number": 4,
      "text": "4. A system as claimed in claim 2, wherein said processing system provides an audio output, said audio output connected to transmitting means for transmission of said audio to remote recording means.",
      "dependent": true,
      "depends_on": [
        2
      ]
    }
  ],
  "description": "BACKGROUND\n1. Field of the Invention\nThis invention relates to stethoscopes in general and in particular to stethoscope aids including electronic amplification circuitry. More specifically, this invention relates to improved electronic stethoscope aids having robust noise cancellation and high fidelity signal amplification.\n2. Description of the Prior Art\nDuring the course of using a stethoscope…",
  "prior_art_keywords": [
    "noise",
    "sounds",
    "sound",
    "receiving",
    "anatomy"
  ],
  "prior_art_date": "1996-02-26",
  "classifications": [
    {
      "code": "A61B7/003",
      "description": "Detecting lung or respiration noise",
      "is_first": true,
      "hierarchy": [
        {
          "code": "A",
          "description": "HUMAN NECESSITIES"
        },
        {
          "code": "A61",
          "description": "MEDICAL OR VETERINARY SCIENCE; HYGIENE"
        }
      ]
    }
  ],
  "landscapes": [
    "Health & Medical Sciences",
    "Life Sciences & Earth Sciences",
    "Medical Informatics",
    "Engineering & Computer Science",
    "Biomedical Technology"
  ],
  "pdf_url": "https://patentimages.storage.googleapis.com/19/b9/38/955201456ac0f1/US5812678.pdf",
  "images": [
    {
      "thumbnail_url": "https://patentimages.storage.googleapis.com/fb/51/b4/3e906f30282656/US5812678-drawings-page-2.png",
      "full_url": "https://patentimages.storage.googleapis.com/89/2f/42/db2c0e9e1d0209/US5812678-drawings-page-2.png"
    },
    {
      "thumbnail_url": "https://patentimages.storage.googleapis.com/8b/cd/c4/76b9e5f8473aa2/US5812678-drawings-page-3.png",
      "full_url": "https://patentimages.storage.googleapis.com/50/e4/56/1ec47594044c8a/US5812678-drawings-page-3.png"
    },
    {
      "thumbnail_url": "https://patentimages.storage.googleapis.com/d5/0a/29/a4c7957594bc35/US5812678-drawings-page-4.png",
      "full_url": "https://patentimages.storage.googleapis.com/dc/73/9c/805221ccb41bfd/US5812678-drawings-page-4.png"
    }
  ],
  "external_links": [
    {
      "name": "USPTO",
      "url": "https://patft.uspto.gov/netacgi/nph-Parser?Sect1=PTO1&Sect2=HITOFF&p=1&u=/netahtml/PTO/srchnum.html&r=1&f=G&l=50&d=PALL&s1=5812678.PN."
    },
    {
      "name": "USPTO PatentCenter",
      "url": "https://patentcenter.uspto.gov/applications/08606567"
    },
    {
      "name": "USPTO Assignment",
      "url": "https://assignment.uspto.gov/patent/index.html#/patent/search/resultFilter?searchInput=5812678"
    }
  ],
  "events": [
    {
      "date": "1996-02-26",
      "title": "Application filed by Individual",
      "type": "filed",
      "critical": true,
      "current": false
    },
    {
      "date": "1996-02-26",
      "title": "Priority to US08/606,567",
      "type": "priority",
      "critical": true,
      "current": false
    },
    {
      "date": "1998-09-22",
      "title": "Application granted",
      "type": "granted",
      "critical": true,
      "current": false
    }
  ],
  "citations": [
    {
      "publication_number": "US4248241A",
      "url": "https://patents.google.com/patent/US4248241A/en",
      "examiner_cited": true,
      "priority_date": "1979-08-17",
      "publication_date": "1981-02-03",
      "assignee": "Tacchi Ernest J",
      "title": "Patient monitoring apparatus"
    },
    {
      "publication_number": "US4981139A",
      "url": "https://patents.google.com/patent/US4981139A/en",
      "examiner_cited": true,
      "priority_date": "1983-08-11",
      "publication_date": "1991-01-01",
      "assignee": "Pfohl Robert L",
      "title": "Vital signs monitoring and communication system"
    },
    {
      "publication_number": "US4847903A",
      "url": "https://patents.google.com/patent/US4847903A/en",
      "examiner_cited": true,
      "priority_date": "1987-05-22",
      "publication_date": "1989-07-11",
      "assignee": "Recoton Corporation",
      "title": "Wireless remote speaker system"
    }
  ],
  "cited_by": [
    {
      "publication_number": "US6324289B2",
      "url": "https://patents.google.com/patent/US6324289B2/en",
      "examiner_cited": true,
      "priority_date": "1995-11-16",
      "publication_date": "2001-11-27",
      "assignee": "Meditron A/S",
      "title": "Pick-up head for an electronic stethoscope"
    },
    {
      "publication_number": "US5909495A",
      "url": "https://patents.google.com/patent/US5909495A/en",
      "examiner_cited": true,
      "priority_date": "1996-11-05",
      "publication_date": "1999-06-01",
      "assignee": "Andrea Electronics Corporation",
      "title": "Noise canceling improvement to stethoscope"
    },
    {
      "publication_number": "US6198830B1",
      "url": "https://patents.google.com/patent/US6198830B1/en",
      "examiner_cited": true,
      "priority_date": "1997-01-29",
      "publication_date": "2001-03-06",
      "assignee": "Siemens Audiologische Technik Gmbh",
      "title": "Method and circuit for the amplification of input signals of a hearing aid"
    }
  ],
  "non_patent_citations": [],
  "similar_documents": [
    {
      "publication_number": "US5003605A",
      "is_patent": true,
      "url": "https://patents.google.com/patent/US5003605A/en",
      "publication_date": "1991-03-26",
      "title": "Electronically augmented stethoscope with timing sound"
    },
    {
      "publication_number": "US10980507B2",
      "is_patent": true,
      "url": "https://patents.google.com/patent/US10980507B2/en",
      "publication_date": "2021-04-20",
      "title": "Physiological acoustic monitoring system"
    },
    {
      "publication_number": "US4770189A",
      "is_patent": true,
      "url": "https://patents.google.com/patent/US4770189A/en",
      "publication_date": "1988-09-13",
      "title": "Real time multitask electronic stethoscopy system"
    }
  ],
  "legal_events": [
    {
      "date": "2002-10-23",
      "code": "LAPS",
      "title": "Lapse for failure to pay maintenance fees",
      "description": "Free format text: PATENT EXPIRED FOR FAILURE TO PAY MAINTENANCE FEES (ORIGINAL EVENT CODE: EXP.); ENTITY STATUS OF PATENT OWNER: SMALL ENTITY"
    },
    {
      "date": "2002-10-23",
      "code": "STCH",
      "title": "Information on status: patent discontinuation",
      "description": "Free format text: PATENT EXPIRED DUE TO NONPAYMENT OF MAINTENANCE FEES UNDER 37 CFR 1.362"
    },
    {
      "date": "2002-11-19",
      "code": "FP",
      "title": "Lapsed due to failure to pay maintenance fee",
      "description": "Effective date: 20020922"
    }
  ],
  "family": {
    "family_id": "24428494",
    "applications": [
      {
        "application_number": "US08/606,567",
        "legal_status": "Expired - Fee Related",
        "representative_publication": "US5812678A",
        "priority_date": "1996-02-26",
        "filing_date": "1996-02-26",
        "title": "Auscultation augmentation device"
      }
    ],
    "country_status": [
      {
        "country_code": "US",
        "count": 1,
        "publications": [
          "US5812678A"
        ]
      }
    ]
  },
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
  "query": "noise cancellation headphones",
  "page": 1,
  "total_results": 115105,
  "total_pages": 50,
  "returned_results": 20,
  "search_url": "https://patents.google.com/?q=%28noise+cancellation+headphones%29",
  "results": [
    {
      "rank": 4,
      "publication_number": "JP7605221B2",
      "title": "Sound System",
      "snippet": "M is an integer equal to or greater than 1; a control system that generates a control signal for canceling noise from a signal of noise at a position close to the head of a user using a seat (hereinafter referred to as a noise signal); a silent speaker system including M speaker units (hereinafter …",
      "url": "https://patents.google.com/patent/JP7605221B2/en",
      "priority_date": "2020-10-28",
      "filing_date": "2020-10-28",
      "grant_date": "2024-12-24",
      "publication_date": "2024-12-24",
      "inventor": "勝宏 福井",
      "assignee": "日本電信電話株式会社",
      "language": "en",
      "pdf_url": "https://patentimages.storage.googleapis.com/52/09/6e/1d2bb849d178e5/JP7605221B2.pdf",
      "thumbnail_url": "https://patentimages.storage.googleapis.com/f4/8b/51/534c749724b97e/0007605221000001.png",
      "figures": [
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/55/cb/d1/73689daba2ea7f/0007605221000001.png",
          "full_url": "https://patentimages.storage.googleapis.com/5e/76/84/8918a83fdfc28a/0007605221000001.png"
        },
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/4d/42/b2/3586e8b5f08344/0007605221000002.png",
          "full_url": "https://patentimages.storage.googleapis.com/10/b7/b6/e23bd593826d9c/0007605221000002.png"
        }
      ],
      "family_status": [
        {
          "country_code": "WO",
          "state": "NOT_ACTIVE"
        },
        {
          "country_code": "US",
          "state": "ACTIVE"
        }
      ],
      "is_similar_document": true
    },
    {
      "rank": 10,
      "publication_number": "KR20220155305A",
      "title": "Sound reproduction device, signal processing device, signal processing method",
      "snippet": "A sound reproducing apparatus comprising: a first microphone used for noise canceling processing by a feedback method; a second microphone having a sound collecting surface in a direction different from that of the first microphone and used for noise canceling processing by a feedback method; and …",
      "url": "https://patents.google.com/patent/KR20220155305A/en",
      "priority_date": "2020-03-31",
      "filing_date": "2021-02-16",
      "grant_date": null,
      "publication_date": "2022-11-22",
      "inventor": "쇼고 신카이",
      "assignee": "소니그룹주식회사",
      "language": "en",
      "pdf_url": "https://patentimages.storage.googleapis.com/cf/bd/2b/bcc6bc9f64ef50/KR20220155305A.pdf",
      "thumbnail_url": "https://patentimages.storage.googleapis.com/62/b7/a9/12dbb3bd388336/pct00001.png",
      "figures": [
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/a8/13/ae/bcdbb8cd78ea6f/pct00001.png",
          "full_url": "https://patentimages.storage.googleapis.com/cc/47/b8/ec587699bac76c/pct00001.png"
        },
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/56/6d/12/d147428ddd61a8/pct00002.png",
          "full_url": "https://patentimages.storage.googleapis.com/c4/0c/5d/d77cecf6b34bb1/pct00002.png"
        }
      ],
      "family_status": [
        {
          "country_code": "WO",
          "state": "NOT_ACTIVE"
        },
        {
          "country_code": "EP",
          "state": "ACTIVE"
        }
      ],
      "is_similar_document": true
    },
    {
      "rank": 17,
      "publication_number": "US8675884B2",
      "title": "Method and a system for processing signals",
      "snippet": "A system for processing sound, the system including: (a) a processor, configured to process a first input signal that is detected by a first microphone at a detection moment, a second input signal that is detected by a second microphone at the detection moment, and a third input signal that is …",
      "url": "https://patents.google.com/patent/US8675884B2/en",
      "priority_date": "2008-05-22",
      "filing_date": "2009-05-24",
      "grant_date": "2014-03-18",
      "publication_date": "2014-03-18",
      "inventor": "Uri Yehuday",
      "assignee": "DSP Group",
      "language": "en",
      "pdf_url": "https://patentimages.storage.googleapis.com/6a/67/d3/19883ac2c7ff63/US8675884.pdf",
      "thumbnail_url": "https://patentimages.storage.googleapis.com/45/30/a2/02f2ae41706882/US08675884-20140318-D00000.png",
      "figures": [
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/84/e7/8a/498d4273cc4b16/US08675884-20140318-D00000.png",
          "full_url": "https://patentimages.storage.googleapis.com/fb/cf/3b/4093be6ea06a77/US08675884-20140318-D00000.png"
        },
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/a1/db/6f/5240f5b6302ea6/US08675884-20140318-D00001.png",
          "full_url": "https://patentimages.storage.googleapis.com/41/c8/75/ef2ea00ece0625/US08675884-20140318-D00001.png"
        }
      ],
      "family_status": [
        {
          "country_code": "WO",
          "state": "NOT_ACTIVE"
        },
        {
          "country_code": "EP",
          "state": "NOT_ACTIVE"
        }
      ],
      "is_similar_document": false
    }
  ],
  "top_assignees": [
    {
      "name": "Bose Corporation",
      "count": 44
    },
    {
      "name": "Apple Inc.",
      "count": 35
    },
    {
      "name": "伯斯有限公司",
      "count": 28
    }
  ],
  "top_inventors": [
    {
      "name": "宏平 浅田",
      "count": 16
    },
    {
      "name": "李倩",
      "count": 10
    },
    {
      "name": "浅田宏平",
      "count": 10
    }
  ],
  "top_cpc_classes": [
    {
      "name": "H04R",
      "count": 729
    },
    {
      "name": "G10K",
      "count": 464
    },
    {
      "name": "G10L",
      "count": 192
    }
  ],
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
