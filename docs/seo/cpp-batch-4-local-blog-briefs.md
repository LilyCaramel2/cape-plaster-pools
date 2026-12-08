# Cape Plaster & Pools, Batch 4 local blog implementation briefs

**Owner boundary:** SEO and content agents own keyword validation, research, article copy, tone, local context and editorial approval. The website-build agent owns route creation, metadata implementation, internal linking, sitemap updates, static HTML validation and deployment checks.

**Source status:** Briefs use area names already present in CPP repository material. Climate claims, project evidence, materials, service boundaries and customer language require approval from the content or business owner.

## Brief 1, Noordhoek and Kommetjie pool repairs

- **Proposed route:** `/blog/pool-repairs-noordhoek-kommetjie/`
- **Primary keyword:** `pool repairs Noordhoek Kommetjie`
- **Search intent:** High-intent service investigation
- **Destination:** `/services/pool-repairs/`
- **Required content-agent evidence:** approved service coverage, one repair example or process detail, local evidence supporting both areas
- **Required website-build elements:** unique title and description, one H1, canonical URL, article schema, service link, related-article link when available, sitemap entry
- **Technical release gate:** content approval, route-link validation, JSON-LD validation, sitemap XML validation

## Brief 2, Fish Hoek and Simon’s Town pool renovation

- **Proposed route:** `/blog/pool-renovation-fish-hoek-simons-town/`
- **Primary keyword:** `pool renovation Fish Hoek`
- **Search intent:** Commercial investigation
- **Destination:** `/services/pool-renovation/`
- **Required content-agent evidence:** approved renovation scope, project evidence or photographs, service coverage for both areas
- **Required website-build elements:** route metadata, canonical, article schema, service and related-content links, sitemap entry
- **Technical release gate:** confirm apostrophe and slug conventions, validate absolute URLs and image references

## Brief 3, Scarborough pool maintenance

- **Proposed route:** `/blog/pool-maintenance-scarborough-cape-town/`
- **Primary keyword:** `pool maintenance Scarborough`
- **Search intent:** Commercial investigation
- **Destination:** `/services/home-maintenance/`
- **Required content-agent evidence:** approved maintenance scope, verified local context, approved exposure or climate material before any environmental claim
- **Required website-build elements:** route metadata, canonical, article schema, service link, sitemap entry
- **Technical release gate:** content claims review and image alt-text review

## Brief 4, Constantia and Tokai pool replastering

- **Proposed route:** `/blog/pool-replastering-constantia-tokai/`
- **Primary keyword:** `pool replastering Constantia`
- **Search intent:** Commercial service investigation
- **Destination:** `/services/pool-replastering/`
- **Required content-agent evidence:** approved finish and preparation information, service coverage, material examples or project evidence
- **Required website-build elements:** route metadata, canonical, article schema, service and related-content links, sitemap entry
- **Technical release gate:** confirm every material claim against approved source material

## Brief 5, Hout Bay pool paving

- **Proposed route:** `/blog/pool-paving-hout-bay-cape-town/`
- **Primary keyword:** `pool paving Hout Bay`
- **Search intent:** Commercial investigation
- **Destination:** `/services/paving-stonework/`
- **Required content-agent evidence:** approved material list, installation scope, drainage and access guidance, photographs where available
- **Required website-build elements:** route metadata, canonical, article schema, service link, sitemap entry
- **Technical release gate:** verify image dimensions, alt text, local links and structured data

## Brief 6, Muizenberg and Lakeside pool repairs

- **Proposed route:** `/blog/pool-repair-muizenberg-lakeside/`
- **Primary keyword:** `pool repair Muizenberg`
- **Search intent:** High-intent service investigation
- **Destination:** `/services/pool-repairs/`
- **Required content-agent evidence:** approved service coverage, local repair evidence and any climate material required for the article angle
- **Required website-build elements:** route metadata, canonical, article schema, service and related-content links, sitemap entry
- **Technical release gate:** check duplicate-intent risk against the pool leak assessment route before publication

## Shared build acceptance criteria

- The content agent supplies final approved copy and keyword evidence.
- Each route has one search intent, one H1 and unique metadata.
- Raw HTML contains the article body before JavaScript executes.
- Canonical, Open Graph URL, schema URL and sitemap URL use the approved production origin.
- Each article links to its destination service page.
- Each article receives a related-content link only after the related route exists.
- The website-build agent runs HTML, link, schema, sitemap, JavaScript and whitespace checks.
- Deployment verification records provider, environment, URL, commit, status and timestamp in Issue #2.
