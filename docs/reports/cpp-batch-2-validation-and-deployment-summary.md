# Cape Plaster & Pools, Batch 2 validation and deployment summary

**Branch merged:** `batch-2-seo-content`
**Pull request:** [#3](https://github.com/LilyCaramel2/cape-plaster-pools/pull/3)
**Merge commit:** `57c3083e438e3cfac1b20daddee607defb6136d0`
**Agents board:** [Issue #2](https://github.com/LilyCaramel2/cape-plaster-pools/issues/2)

## Executive summary

Batch 2 added repository governance, four SEO blog drafts, a keyword-cluster plan, a HubSpot and Cloudflare Pages deployment checklist, and a formal review of the Batch 1 implementation script. Fresh merge-gate checks passed before PR #3 merged into `main`. Live SE Ranking, Cloudflare Pages and HubSpot verification remain account-dependent.

## Delivered files

- `AGENTS.md`, including the Issue #2 agents-board workflow and work log.
- Four files under `blog/` covering pool renovation, replastering, cracks and leaks, and pool finishes.
- `docs/seo/cpp-batch-2-keyword-clusters.md`.
- `docs/operations/cpp-hubspot-cloudflare-deployment-v1.md`.
- `docs/website/cpp-batch-1-implementation-presentation-script.md`, including the implementation review.

## Validation evidence

| Check | Result | Evidence |
|---|---|---|
| Skill package | Passed | `quick_validate.py --path /home/ubuntu/skills/cpp-site-batch-governance` |
| Markdown language scan | Passed | Eight Markdown files checked for em dashes, restricted terms and blog links |
| HTML metadata | Passed | Titles and descriptions checked on public HTML pages |
| H1 structure | Passed | One H1 checked on public HTML pages |
| Local links | Passed | Service-page links resolved against repository files |
| Sitemap | Passed | `sitemap.xml` parsed and public origin checked |
| HubSpot Function syntax | Passed | `node --check functions/api/lead.js` |
| Git diff quality | Passed | `git diff --check` returned no whitespace errors |
| Pull request mergeability | Passed | PR #3 reported `mergeable: true` and `mergeable_state: clean` |

## HubSpot and Cloudflare deployment checklist

1. Create or confirm the HubSpot private app with contact and deal write scopes.
2. Confirm the custom contact and deal properties listed in the deployment document.
3. Record the HubSpot pipeline ID, `New enquiry` stage ID and optional owner ID.
4. Add `HUBSPOT_ACCESS_TOKEN`, `HUBSPOT_PIPELINE_ID`, `HUBSPOT_NEW_LEAD_STAGE`, optional `HUBSPOT_OWNER_ID` and `SITE_ORIGIN` as Cloudflare Pages variables. Keep the access token encrypted.
5. Deploy a Cloudflare Pages preview containing the Pages Function at `/api/lead` and the matching front-end form.
6. Submit a controlled test lead with a dedicated test email address.
7. Confirm contact creation, deal creation, pipeline stage, association and safe error responses in HubSpot.
8. Test origin validation, required fields, approved service values, oversized requests and the honeypot field.
9. Record deployment URL, test timestamp and HubSpot record IDs in Issue #2.
10. Confirm the production domain and DNS or renewal status before live launch.

## Current deployment risk

Source syntax and repository validation provide implementation evidence. Account-level behaviour remains unverified until Cloudflare Pages access, HubSpot credentials and a reachable production domain are available. The repository contains no production token.

## Next batch

Batch 3 begins with keyword validation in SE Ranking, followed by evidence collection and eight planned blog drafts. The Caramel writing audit is applied as an editorial control for direct, grounded and human-reviewed copy.
