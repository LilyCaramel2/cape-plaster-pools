# CPP Cloudflare Pages agent brief

**Task:** Connect `LilyCaramel2/cape-plaster-pools` to the confirmed Cloudflare Pages project, attach the replacement domain and verify the production HTML origin.

**Current repository:** Static HTML at the repository root, with a Cloudflare Pages Function at `functions/api/lead.js`.
**Current canonical origin:** `https://www.capeplasterandpools.co.za/`
**Proposed replacement:** `capeplasterandpools.homes`, pending registration and owner confirmation.

## Agent request

Ask the Cloudflare agent to perform the following operation:

> Connect GitHub repository `LilyCaramel2/cape-plaster-pools` to the intended Cloudflare Pages project. Use `main` for production and the repository root as the static output. Attach the confirmed replacement domain and establish one canonical HTTPS host. Preserve the route paths and Pages Function at `/api/lead`. Keep HubSpot credentials in encrypted Pages secrets. Pause or remove the unintended Vercel production integration. Deploy the reviewed `main` commit and return the Pages project name, `pages.dev` hostname, custom-domain status, DNS status, production deployment ID, deployed commit and response URLs.

## Required response from the Cloudflare agent

The Cloudflare agent should return these fields:

- Cloudflare Pages project name
- Pages hostname
- confirmed custom domain
- canonical host policy for apex and `www`
- DNS status and record or nameserver result
- production branch
- output directory
- production deployment ID
- deployed Git commit
- `/`, blog route, `/robots.txt` and `/sitemap.xml` response status
- remaining account dependency

## Website-build verification after the agent response

The website-build agent will run the live checks after the domain resolves:

- Follow redirects and confirm one HTTPS canonical host.
- Confirm the published blog route returns `200` with article text in raw HTML.
- Request an unknown route and confirm the approved missing-route status.
- Confirm canonical, `og:url`, schema URLs and sitemap URLs use the confirmed domain.
- Confirm `robots.txt` names the confirmed sitemap and allows intended public pages.
- Parse `sitemap.xml` and confirm absolute URLs use the confirmed domain.
- Confirm the deployed commit matches the reviewed `main` commit.
- Record the provider, environment, URL, commit, status and timestamp in Issue #2.

## Repository change gate

Keep the old canonical URLs until the owner confirms the exact registered replacement domain. After confirmation, update canonical URLs, Open Graph URLs, schema URLs, sitemap entries, `robots.txt`, `SITE_ORIGIN` and absolute references in one controlled website-build batch. Preserve the existing route paths.

## Current evidence and blocker

The repository contains no Wrangler configuration or Cloudflare project identifier. GitHub deployment records show Vercel deployments created by `vercel[bot]`. Public DNS checks on 8 December 2026 returned no A, CNAME or NS answer for the old `.co.za` host or proposed `.homes` host. The Cloudflare agent requires the registered domain and project access before DNS or live HTTP verification can succeed.
