# CPP Cloudflare Pages and replacement-domain verification

**Purpose:** Provide the exact release sequence for a replacement domain after registration.  
**Current repository origin:** `https://www.capeplasterandpools.co.za/`  
**Proposed replacement:** `capeplasterandpools.homes`, pending registration and owner confirmation.

## Current evidence

The repository contains static HTML, a Cloudflare Pages Function and canonical URLs for `capeplasterandpools.co.za`. The repository contains no Wrangler configuration or Cloudflare project identifier. GitHub deployment records show Vercel deployments created by `vercel[bot]`, including the Batch 3 Production deployment. The GitHub integration token cannot inspect repository webhooks. Cloudflare project settings and DNS ownership remain account-level evidence.

Public DNS checks on 8 December 2026 returned no A, CNAME or NS answer for the old `.co.za` host, its `www` host, the proposed `.homes` host or its `www` host. HTTP validation therefore remains blocked until registration and DNS configuration exist.

## Cloudflare Pages setup

1. Register the replacement domain and confirm the exact spelling with the owner.
2. Confirm the Cloudflare account and Pages project that must serve the repository.
3. Connect `LilyCaramel2/cape-plaster-pools` to the Cloudflare Pages project.
4. Set the production branch to `main`.
5. Set the static output directory to the repository root. Keep the build command empty unless the project owner approves a build step.
6. Add the custom domain in Pages. Record the Pages hostname shown by Cloudflare, such as `project.pages.dev`.
7. Choose one DNS route: delegate the domain nameservers to Cloudflare, or add the Cloudflare-required CNAME record for the chosen host. Follow the exact target shown in the Pages dashboard.
8. Keep the HTML origin singular. Pause or remove unintended Vercel production integration before claiming a Cloudflare release.
9. Add `SITE_ORIGIN` and HubSpot secrets in the Cloudflare Pages environment. Keep tokens encrypted.
10. Deploy `main`, record the commit and wait for a successful Cloudflare Production status.

## Domain content update gate

The website-build agent will keep the old canonical URLs until the owner confirms that the replacement domain is registered, connected to Cloudflare Pages and ready for publication. After confirmation, update canonical URLs, Open Graph URLs, schema URLs, sitemap entries, `robots.txt`, `SITE_ORIGIN`, structured-data URLs and any absolute internal references in one controlled batch. Preserve the same route paths.

## Live validation commands

Run these commands after DNS propagation and Cloudflare deployment:

```bash
DOMAIN="capeplasterandpools.homes"
BLOG="https://${DOMAIN}/blog/pool-leak-assessment-cape-town/"

curl -sS -I -L "https://${DOMAIN}/"
curl -sS -I -L "${BLOG}"
curl -sS -I -L "https://${DOMAIN}/sitemap.xml"
curl -sS -I -L "https://${DOMAIN}/robots.txt"
curl -sS -L "${BLOG}" -o /tmp/cpp-blog.html
curl -sS -L "https://${DOMAIN}/sitemap.xml" -o /tmp/cpp-sitemap.xml
curl -sS -L "https://${DOMAIN}/robots.txt" -o /tmp/cpp-robots.txt
```

Check the following results:

- HTTPS resolves for the apex and chosen `www` policy.
- The blog route returns `200` with article text in raw HTML.
- An unknown route returns a real `404` or the approved static miss response.
- Redirects lead to one canonical host and HTTPS scheme.
- The canonical tag, `og:url`, schema URL and sitemap URL use the confirmed domain.
- `robots.txt` permits public pages and names the confirmed sitemap.
- `sitemap.xml` parses as XML and contains the confirmed absolute route URLs.
- Cloudflare response headers identify the expected Pages delivery path.
- The deployed commit matches the reviewed `main` commit.

## Release record for Issue #2

Record the domain, Cloudflare Pages project, Pages hostname, DNS record or nameserver change, production commit, deployment ID, deployment status, validation timestamp and any remaining HubSpot dependency. Keep screenshots or dashboard exports with the project evidence when available.

## Current blocker

Domain registration, Cloudflare project access, Pages hostname and DNS control are unavailable in the current session. No DNS repair claim can be made before those account-level inputs exist.
