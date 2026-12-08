# Batch 4 content-agent handover contract

**A1 owner:** Research Intelligence, search demand, customer questions, competitors and opportunity prioritisation
**A2 owner:** SEO/GEO Content, content brief, drafting and optimisation
**A3 owner:** Editorial Authority & Compliance, evidence, accuracy, originality and PASS/REVISE/REJECT decision
**A4 owner:** Technical SEO & Publishing, repository implementation, release QA and publication record

## Handover package

The A1-to-A3 workflow should produce one approved package per proposed article. One package must cover one route and one search intent. A4 receives the package only after the A3 editorial decision is `PASS` and human publication approval exists for production release. The package must contain the approved route, primary keyword, supporting terms, search intent, title, meta description, article headings, final copy, local evidence, approved claims, image files or image requirements, alt text, destination service route and related-link targets.

The A4 website-build agent uses the package as implementation input. Article prose, local information and approved wording remain with A2 and A3. A4 must not rewrite article copy while implementing the route.

## Exact return format

Return each article package using this structure:

```yaml
content_id: "CPP-B4-example"
task_id: "CPP-B4-example"
client_id: "cape-plaster-pools"
project_id: "cpp-website"
objective: "Support an approved service investigation and enquiry"
sending_agent: "A3"
receiving_agent: "A4"
next_agent: "A4"
handover_status: "APPROVED"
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
upstream_outputs:
  a1_research: "Research opportunity path or identifier"
  a2_content_package: "Content package path or identifier"
a3_editorial_decision:
  decision: "PASS"
  overall_score: 8.0
  critical_failures: []
  corrections: []
human_publication_approval: "pending_or_approved_owner_decision"
content_approval: "approved"
```

The package may be supplied in Markdown when values remain clearly labelled, but the machine-readable A1/A2/A3 records remain authoritative. The `copy_status`, `content_approval`, local evidence, source references, upstream outputs, A3 decision and SEO validation fields must be present before implementation. Production publication also requires explicit human approval. A4 returns a separate publication record after implementation.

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
