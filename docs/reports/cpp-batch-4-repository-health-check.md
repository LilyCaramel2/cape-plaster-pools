# CPP Batch 4 repository health check

**Date:** 8 December 2026  
**Branch:** `batch-3-audit-local-plan`  
**Scope:** Batch 4 blog briefs, keyword-cluster alignment, content-agent contract, root metadata, sitemap, robots and static route health.

## Result

The repository health check passed. Batch 4 remains a planning and handover batch. The six proposed article routes remain absent from the public sitemap until SEO evidence, approved content, local evidence and website-build implementation exist. The published pool leak assessment route remains present in the sitemap.

## Validation evidence

The repeatable validator is `scripts/validate_cpp_content_handover.py`. The validator passed these checks:

- Six Batch 4 keyword-cluster rows match six implementation briefs by route, primary keyword and destination service.
- The content-agent YAML example contains the confirmed A3-to-A4 fields: content identity, client, objective, sending and receiving agents, handover status, route and keyword data, intent, metadata, destination, related routes, approved areas, local evidence, claims, headings, copy status, article copy, images, SEO validation, source references, A1/A2 upstream outputs, A3 editorial decision and human publication approval.
- Root canonical, Open Graph, Twitter, schema, sitemap and robots URLs use the current `.co.za` origin.
- `robots.txt` contains the public allow rule and the matching sitemap URL.
- `sitemap.xml` parses as XML, contains unique URLs and maps eight published URLs to existing repository files.
- The published pool leak assessment route appears in the sitemap.
- All six proposed Batch 4 routes remain absent from the sitemap.
- Every proposed destination service route exists in the repository.
- Eight static HTML pages contain a title, meta description and one H1.
- The Cloudflare Pages Function passes `node --check`.
- The repository diff passes `git diff --check`.

The validator does not claim that the uploaded CDS-SIOS agents have executed a content task. The repository contract now maps A1 research, A2 SEO/GEO content, A3 editorial authority and A4 technical publishing. A5 search and AI-visibility measurement remains downstream of publication.

## Synchronisation finding

The current origin is internally consistent at repository level:

```text
https://www.capeplasterandpools.co.za/
```

The replacement domain remains pending registration and Cloudflare connection. Canonical URLs, Open Graph URLs, schema URLs, sitemap entries and robots sitemap directives remain unchanged until the owner confirms the exact live domain.

## Cloudflare AI execution boundary

This session has no Cloudflare AI connector, authenticated Cloudflare browser or Cloudflare account tool. The repository contains the concise Cloudflare AI request in `docs/operations/cpp-cloudflare-domain-migration.md`. The external operation remains pending Cloudflare AI execution and a response containing the Pages project, custom-domain status, DNS status, deployment ID, deployed commit and response URLs.

No external deployment trigger or DNS change is claimed in this report.

## Files checked

- `index.html`
- `robots.txt`
- `sitemap.xml`
- `blog/pool-leak-assessment-cape-town/index.html`
- `docs/seo/cpp-batch-4-local-keyword-clusters.md`
- `docs/seo/cpp-batch-4-local-blog-briefs.md`
- `docs/seo/cpp-batch-4-content-agent-handover.md`
- `docs/operations/cpp-cloudflare-domain-migration.md`
- `scripts/validate_cpp_content_handover.py`
- `skills/cpp-site-batch-governance/SKILL.md`
