# Cape Plaster & Pools: Batch 1 implementation presentation script

## Opening

We are upgrading the site in controlled batches instead of waiting for one giant rebuild. The working domain is `capeplasterandpools.co.za`. Domain renewal is paused, but the repository and site structure can still be prepared now.

## Batch 1 goal

Batch 1 creates the first commercial service layer. These pages are designed to rank for distinct service intent and to give future blog posts useful destinations.

The six initial routes are:

- `/services/pool-renovation/`
- `/services/pool-replastering/`
- `/services/pool-repairs/`
- `/services/plastering/`
- `/services/paving-stonework/`
- `/services/home-maintenance/`

## Repository structure

```text
index.html
styles.css
assets/
partials/
  header.html
  footer.html
  include.js
services/
  pool-renovation/index.html
  pool-replastering/index.html
  pool-repairs/index.html
  plastering/index.html
  paving-stonework/index.html
  home-maintenance/index.html
functions/
  api/lead.js
docs/
  seo/cpp-se-ranking-keyword-plan-month-1.md
  website/cpp-batch-1-implementation-presentation-script.md
sitemap.xml
robots.txt
```

## Page template

Every service page contains crawler-visible HTML, a unique title and description, canonical URL, Open Graph metadata, one clear H1, supporting H2 sections, service-specific FAQs, internal links and a quote CTA. Tailwind utility classes are used through the CDN for this first visual pass, while the existing `styles.css` remains available for the locked brand system and shared site components.

## SEO logic

Each URL owns one keyword family. Pool renovation targets renovation intent. Pool replastering targets finish and resurfacing intent. Pool repairs targets cracks, leaks and coping. Plastering targets interior and exterior surface work. Paving and stonework targets pool surrounds, patios and natural stone.

Batch 1 excludes thin suburb pages. Local references are used naturally in the service copy. Dedicated area pages can follow when unique local proof or project evidence exists.

## Delivery sequence

The delivery sequence created and inspected the pool renovation page first, cloned the approved template for the remaining five services, updated content, metadata and internal links, updated the sitemap, ran static checks, inspected the diff, committed the batch and pushed it to the `main` branch.

## Later batches

Batch 2 adds SEO blog drafts, keyword clusters and deployment documentation. Later batches can add About, Contact/Get a Quote, a real portfolio structure, blog templates, analytics and Search Console after the relevant evidence and access are available.

## Batch 1 implementation review

### Implemented routes

The repository contains six service routes: pool renovation, pool replastering, pool repairs, plastering, paving and stonework, and home maintenance. Each route has a distinct page title, meta description, canonical URL, Open Graph fields, Twitter card fields, one H1, supporting headings, service-specific FAQs, internal links and a quote CTA.

### Technical decisions

Tailwind utility classes remain loaded through the CDN for the first visual pass. The existing `styles.css` remains available for the locked CPP brand system and shared components. This choice keeps the first batch quick to inspect and easy to revise. A later build step can pin or bundle Tailwind after the visual system and deployment pipeline have stabilised.

### Validation evidence

Batch 1 validation covered HTML metadata, one-H1 structure, JSON-LD, local links, sitemap XML and HubSpot JavaScript syntax. The six service URLs were added to `sitemap.xml`, and the homepage links point to the service layer. The repository remained static and crawler-readable.

### Remaining deployment risks

Live Cloudflare Pages deployment still requires the production project configuration, custom-domain status and deploy verification. Live HubSpot testing requires a private-app access token, pipeline ID, stage ID and any required owner ID stored as encrypted Cloudflare secrets. Form submission, contact creation, deal creation, association behaviour, error responses and duplicate handling require a controlled test after credentials are available. Domain renewal remains an external account dependency.
