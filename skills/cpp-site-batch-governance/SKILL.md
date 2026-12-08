---
name: cpp-site-batch-governance
description: Govern Cape Plaster & Pools website-build batches across GitHub, static HTML, SEO handovers, Cloudflare Pages and HubSpot. Use for repository changes, route implementation, technical blog briefs, deployment checks and release validation.
---

# CPP website-build batch governance

## Begin with repository state

Read the repository `AGENTS.md` and GitHub Issue #2 before every change. Check status, local branches, remote branches, recent commits and active preview branches. Record work start, scope, files and risks in the agents board.

## Role boundary

This repository agent operates as CDS-SIOS A4, Technical SEO & Publishing. A1 owns research intelligence and search opportunity prioritisation. A2 owns SEO/GEO briefs, drafting and optimisation. A3 owns evidence, accuracy, originality, compliance and the PASS/REVISE/REJECT editorial decision. A4 owns repository structure, static HTML routes, metadata implementation, internal links, sitemap updates, validation and deployment evidence. A5 owns later search and AI-visibility measurement. Implement only A3-approved copy after handover. Keep public article prose with A2 and the editorial decision with A3.

## Work in narrow batches

Create a named branch for multi-file work. Define the route list and file list before editing. Keep the approved production origin in one configuration source. Change canonical, Open Graph, schema and sitemap URLs only after the domain owner confirms the exact replacement domain.

## Build crawler-readable pages

Use static HTML with meaningful body content in the initial response. Give each indexable route a unique title, meta description, canonical URL, Open Graph fields, Twitter card, one H1, useful H2 sections, internal links, descriptive image alt text and appropriate JSON-LD. Keep one search intent per URL. Avoid thin suburb pages.

## Language and copy boundary

Apply the supplied Caramel Digital Studio language protocol to repository documentation and technical copy: use UK English, plain active impersonal sentences, concrete claims, correct punctuation and no em dashes. SEO and content agents own public article tone, local interpretation and brand voice.

## Technical handover contract

Accept a complete A3-to-A4 handover before route implementation. A1 and A2 outputs may be attached as evidence, but A4 must receive:

- canonical handover identity: task, client, project, content ID, sending agent and receiving agent
- A1/A2 source references and search evidence
- approved route, primary keyword, search intent and destination service route
- approved title, meta description, headings and final article copy
- approved local evidence, images and alt text
- A3 editorial decision, score, critical-failure result and corrections
- internal-link targets, schema candidates, claims and unresolved risks
- human publication approval where production release is requested

Return these fields after implementation:

- branch and commit
- route list
- canonical and sitemap URLs
- validation results
- deployment provider, environment, URL, status and timestamp
- remaining account or DNS dependencies
- A4 publication record with URL, implementation status, tests, timestamp and rollback note

## Verify before commit

Run HTML metadata and link checks, sitemap XML validation, JavaScript syntax checks, JSON-LD validation, restricted-term and em-dash scans, and `git diff --check`. Review the full diff and staged file list. Commit with a specific message, push the branch, and update `AGENTS.md` and Issue #2.

When Batch 4 handover files are in scope, run `python3 scripts/validate_cpp_content_handover.py`. Treat a failed cluster, schema, origin, sitemap or destination check as a release blocker.

## Cloudflare and domain controls

Treat Cloudflare Pages as the sole HTML origin. Verify the Pages project, production branch, build output, custom domain and DNS records before claiming publication. A GitHub deployment created by another provider leaves Cloudflare publication unverified. A missing DNS answer blocks live HTTP validation. Record the exact domain, Pages project hostname, DNS record type, provider, environment, URL, commit, status and timestamp.

## HubSpot security

Keep HubSpot credentials in Cloudflare Pages secrets. Use a Pages Function for private API calls. Validate origin, request size, fields, email and approved service values. Create or update the contact, create the deal, associate records and return safe public responses. Never place a private token in HTML, browser JavaScript, Markdown or logs.

## Reusable work log

Record date, task, branch, action, files, result, test evidence and next action in `AGENTS.md` and Issue #2. Keep the record brief and factual.
