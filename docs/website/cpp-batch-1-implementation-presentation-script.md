# Cape Plaster & Pools — Batch 1 implementation presentation script

## Opening

We are upgrading the site in controlled batches instead of waiting for one giant rebuild. The working domain is `capeplasterandpools.co.za`. Domain renewal is paused, but the repository and site structure can still be prepared now.

## Batch 1 goal

Batch 1 creates the first commercial service layer. These pages are designed to rank for distinct service intent and to give future blog posts useful destinations.

The five initial routes are:

- `/services/pool-renovation/`
- `/services/pool-replastering/`
- `/services/pool-repairs/`
- `/services/plastering/`
- `/services/paving-stonework/`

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

We will not create thin suburb pages in Batch 1. Local references are used naturally in the service copy. Dedicated area pages come later when there is unique local proof or project evidence.

## Delivery sequence

First, create and inspect the pool renovation page source. Next, clone the approved template for the other four services and change the content, metadata and internal links. Then update the sitemap, run static checks, inspect the diff, commit the batch and push it to the `main` branch.

## Later batches

Batch 2 will add the remaining service pages, About, Contact/Get a Quote, and a real portfolio structure. Batch 3 will add blog templates and the first four articles. Batch 4 will connect and test HubSpot through the Cloudflare Pages Function and configure analytics and Search Console.
