# Batch 4 content-agent handover contract

**Website-build owner:** Cape Plaster & Pools repository agent  
**SEO owner:** Keyword validation, SERP evidence and search prioritisation  
**Content owner:** Article research, copy, tone, local context, climate interpretation and editorial approval

## Handover package

The SEO and content agents should return one package per proposed article. One package must cover one route and one search intent. The package must contain the approved route, primary keyword, supporting terms, search intent, title, meta description, article headings, final copy, local evidence, approved claims, image files or image requirements, alt text, destination service route and related-link targets.

The website-build agent will use the package as implementation input. Article prose, local information and approved wording remain with the content agents.

## Exact return format

Return each article package using this structure:

```yaml
route: "/blog/example-slug/"
primary_keyword: "approved keyword"
supporting_terms:
  - "supporting term"
search_intent: "high-intent service investigation"
title: "Approved page title"
meta_description: "Approved description under 160 characters"
destination_service: "/services/example/"
related_routes:
  - "/blog/pool-leak-assessment-cape-town/"
approved_areas:
  - "Verified area"
local_evidence:
  - "Source file, project record or owner-approved observation"
approved_claims:
  - "Claim with source or owner approval"
headings:
  - "Approved H2"
  - "Approved H2"
copy_status: "approved"
article_copy: "Final content supplied by the content agent"
images:
  - file: "assets/example.webp"
    alt: "Approved descriptive alt text"
    source: "Repository asset or approved delivery asset"
seo_validation:
  volume: "SE Ranking value"
  difficulty: "SE Ranking value"
  serp_notes: "Short SERP evidence summary"
source_refs:
  - "Repository path, approved source URL or evidence identifier"
workflow:
  seo_stage: "approved"
  local_evidence_stage: "approved"
  content_stage: "approved"
  editorial_stage: "approved"
handoff_status: "ready_for_website_build"
content_approval: "approved"
```

The content agent may supply the same fields in Markdown when the values remain clearly labelled. The `copy_status`, `content_approval`, local evidence, source references, workflow stages and SEO validation fields must be present before implementation. The stage labels remain provider-neutral so the external four-agent skill can map its own agent names to the same handoff contract.

## Batch 4 route structure

The current technical routes are:

| Route | Primary keyword | Destination |
|---|---|---|
| `/blog/pool-repairs-noordhoek-kommetjie/` | pool repairs Noordhoek Kommetjie | `/services/pool-repairs/` |
| `/blog/pool-renovation-fish-hoek-simons-town/` | pool renovation Fish Hoek | `/services/pool-renovation/` |
| `/blog/pool-maintenance-scarborough-cape-town/` | pool maintenance Scarborough | `/services/home-maintenance/` |
| `/blog/pool-replastering-constantia-tokai/` | pool replastering Constantia | `/services/pool-replastering/` |
| `/blog/pool-paving-hout-bay-cape-town/` | pool paving Hout Bay | `/services/paving-stonework/` |
| `/blog/pool-repair-muizenberg-lakeside/` | pool repair Muizenberg | `/services/pool-repairs/` |

These routes remain proposed. Publication requires approved keyword evidence, content, service coverage and local evidence.

## Website-build acceptance criteria

Each approved route receives one static HTML file, one H1, unique title and description, canonical metadata, Open Graph and Twitter fields, BlogPosting JSON-LD, raw HTML body content, approved image alt text, a service-page link, related-content links where routes exist, and a sitemap entry.

The website-build agent will validate local links, absolute URLs, XML, JSON-LD, JavaScript syntax, whitespace, restricted wording and one-H1 structure. Deployment validation will record the provider, environment, URL, commit, status and timestamp.

## Domain dependency

The current repository uses the lost `.co.za` origin. The owner must confirm the exact replacement domain before canonical, schema, social and sitemap URLs change. The proposed `.homes` domain remains unregistered or unresolved in the current DNS checks.
