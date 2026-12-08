# Cape Plaster & Pools repository agent board

## Read first

Every agent reads this file before inspecting or changing the repository. Every agent checks the current agents-board issue before starting work. Issue #1 is occupied by the repository's first pull request. GitHub assigned the agents board to Issue #2. Issue #2 records current work, completed work, active work, open risks, branch previews, test status and next actions.

## Current repository state

- Repository: `LilyCaramel2/cape-plaster-pools`
- Production origin: `https://www.capeplasterandpools.co.za/`
- Hosting authority: Cloudflare Pages
- Primary branch: `main`
- Batch 1 commit: `1f23882 Build Batch 1 core service pages`
- Batch 1 routes: pool renovation, pool replastering, pool repairs, plastering, paving and stonework, home maintenance
- Batch 1 status: pushed to `origin/main`; static checks passed
- HubSpot function: `functions/api/lead.js`; deployment and live CRM tests remain open
- SEO plan: `docs/seo/cpp-se-ranking-keyword-plan-month-1.md`
- Batch 1 presentation script: `docs/website/cpp-batch-1-implementation-presentation-script.md`
- Remote preview branch found at first governance check: `origin/copilot/scaffold-nextjs-15-project`

## Mandatory agent workflow

1. Read `AGENTS.md`.
2. Read GitHub Issue #2, the agents board. Review Issue #1 only as the repository's first pull request when relevant.
3. Check `git status`, local branches and remote branches.
4. Check the latest commits and review files related to the requested change.
5. Add a work-start entry to the log in this file and to Issue #2.
6. Work on a named branch for changes beyond a small documentation correction.
7. Keep each batch narrow. Record the file list and purpose before editing.
8. Run targeted validation after editing.
9. Review the diff, changed routes, links, metadata and deployment impact.
10. Add a work-finished entry to this file and Issue #2.
11. Commit with a specific message. Push the branch. Merge into `main` only when authorised by the task owner.
12. Update Issue #2 with the commit, preview branch and test evidence.

## Change control

- Keep Cloudflare Pages as the single HTML origin.
- Use `capeplasterandpools.co.za` in canonical URLs, sitemap entries, Open Graph URLs and schema.
- Keep public HTML crawler-readable without client-side rendering.
- Give each indexable page one clear search intent, one H1, unique metadata and useful internal links.
- Use real approved business facts. Mark unknown values for confirmation.
- Keep secrets outside public files. Use Cloudflare secrets for HubSpot credentials.
- Avoid thin suburb pages. Add local pages only with unique service evidence.
- Preserve the locked CPP colour palette and logo assets unless a task owner approves a change.
- Review `policy/ai_precommit_guardrail.yaml` before infrastructure or shared partial changes.

## Language protocol

Apply the supplied Caramel Digital Studio language protocol to all copy, comments, documentation, issue updates and presentation scripts.

- Use UK English spelling and punctuation.
- Use plain, active, impersonal voice.
- Keep each sentence clear, concrete and useful.
- Name the actual page, service, file, route, date, dependency or action.
- Use commas, colons and semicolons where grammar requires them.
- Exclude long em dashes. Use full stops, commas, colons, semicolons or parentheses.
- Exclude stock AI language, inflated claims, vague promises, filler openings and slogan fragments.
- Exclude the three-letter negative term formed from the letters n, o and t from client-facing studio copy.
- Avoid personal pronouns unless the task owner explicitly requests personal voice.
- Prefer subject-led sentences such as: `The service page contains a local business schema block.`
- Apply a final editing pass for claims, clarity, word filters and sentence rhythm.

## Agent role boundary

- The website-build agent owns repository structure, static HTML routes, metadata implementation, internal links, sitemap updates, validation and deployment evidence.
- SEO agents own keyword research, SERP analysis and search prioritisation.
- Content agents own article copy, tone, local climate interpretation, brand voice and editorial approval.
- The website-build agent supplies technical briefs and acceptance criteria, then implements approved copy. Public article prose remains with the content agents.
- CDS-SIOS routing: A1 Research Intelligence -> A2 SEO/GEO Content -> A3 Editorial Authority & Compliance -> A4 Technical SEO & Publishing. A5 handles later search and AI-visibility measurement.
- A4 accepts production content only after an A3 PASS decision and explicit human publication approval. A4 returns an auditable publication record.

## Committed skill registry

- `skills/cds-sios/SKILL.md`: repository bridge for the A1-to-A4 SEO and publishing workflow. The next SEO instance reads this file instead of unpacking the operating-system pack again.
- `skills/cds-sios/agents/`: committed A1, A2, A3 and A4 role definitions.
- `skills/cds-sios/schemas/`: committed research-opportunity, content-package, editorial-decision and publication-record schemas.
- `skills/cpp-site-batch-governance/SKILL.md`: CPP repository, Cloudflare, HubSpot and technical release controls.
- `docs/seo/cpp-batch-4-content-agent-handover.md`: CPP-specific per-route A3-to-A4 contract.
- `scripts/validate_cpp_content_handover.py`: repeatable contract, route, origin and sitemap validator.
- `scripts/validate_cds_sios_bundle.py`: repeatable bridge, role-file and schema-bundle validator.

The next SEO instance should read `AGENTS.md`, `skills/cds-sios/SKILL.md`, the relevant A1-A3 role files, the Batch 4 handover contract and the schemas before dividing work into sub-agents.

## Work log format

Append every agent action to the log. Include the date, agent or task name, branch, action, files, result and next action. Keep entries factual and brief.

## Work log

### 2026-11-28, repository governance setup

- Agent or task: Manus, CPP website upgrade
- Branch: `main`
- Action: Inspected repository state, confirmed no `AGENTS.md`, confirmed no GitHub issues, confirmed Batch 1 commit and remote preview branch.
- Files: repository inspection only
- Result: Governance file required. Issue #1 required. Batch 1 remains pushed on `main`.
- Next action: Create the agents board and draft Batch 2 content on a named branch.

### 2026-11-28, agents board and Batch 2 start

- Agent or task: Manus, CPP website upgrade
- Branch: `batch-2-seo-content`
- Action: Created `AGENTS.md`, confirmed Issue #1 is the first pull request, created agents board Issue #2, initialised the reusable `cpp-site-batch-governance` skill, and drafted Batch 2 SEO content and deployment documentation.
- Files: `AGENTS.md`, four files under `blog/`, `docs/seo/cpp-batch-2-keyword-clusters.md`, `docs/operations/cpp-hubspot-cloudflare-deployment-v1.md`
- Result: Batch 2 draft content exists locally. Static checks remain pending. Live Cloudflare and HubSpot checks remain account-dependent.
- Next action: Review the Batch 1 presentation script, run content and source checks, commit and push the branch, then update Issue #2.

### 2026-11-28, Batch 2 review and validation

- Agent or task: Manus, CPP website upgrade
- Branch: `batch-2-seo-content`
- Action: Replaced the reusable skill template, reviewed the four blog drafts, added the Batch 1 implementation review, corrected the deployment checklist, and ran the repository checks.
- Files: `/home/ubuntu/skills/cpp-site-batch-governance/SKILL.md`, `docs/website/cpp-batch-1-implementation-presentation-script.md`, `docs/operations/cpp-hubspot-cloudflare-deployment-v1.md`, Batch 2 Markdown files
- Result: Skill validator passed. Markdown language and local-link checks passed. HTML metadata, H1, local-link, sitemap XML and HubSpot JavaScript checks passed. Commit `0933f4f` was pushed to `origin/batch-2-seo-content`, and Issue #2 was updated.
- Next action: Review the pushed branch, validate live SE Ranking data, deploy a Cloudflare preview when credentials are available, and merge into `main` only after approval.

### 2026-11-28, Batch 2 merge and Batch 3 planning

- Agent or task: Manus, CPP website upgrade
- Branch: `batch-3-seo-plan`
- Action: Reviewed the `main...batch-2-seo-content` diff, created PR #3, ran the merge-gate checks, merged PR #3 into `main`, and prepared the Batch 3 keyword-cluster plan, blog-draft outline and Batch 2 summary report. Applied the supplied Caramel writing audit as an editorial control.
- Files: `docs/seo/cpp-batch-3-keyword-clusters.md`, `docs/seo/cpp-batch-3-blog-drafts-outline.md`, `docs/reports/cpp-batch-2-validation-and-deployment-summary.md`
- Result: PR #3 merged with SHA `57c3083e438e3cfac1b20daddee607defb6136d0`. Batch 3 planning files exist on the named branch. Live SE Ranking, Cloudflare Pages and HubSpot checks remain account-dependent.
- Next action: Validate the Batch 3 clusters in SE Ranking, collect approved evidence and draft the selected articles in a separate content batch.

### 2026-11-28, Batch 3 first blog publication

- Agent or task: Manus, CPP website upgrade
- Branch: `batch-3-seo-plan`
- Action: Built the reusable static blog template, created the first crawler-readable pool leak assessment route, and added the route to the sitemap.
- Files: `docs/website/cpp-blog-static-template.html`, `blog/pool-leak-assessment-cape-town/index.html`, `sitemap.xml`
- Result: HTML metadata, one-H1, local-link, asset, JSON-LD, sitemap XML, JavaScript syntax and writing-audit checks passed. The route uses the existing CPP partials, stylesheet, Tailwind CDN, canonical metadata, social metadata, BlogPosting JSON-LD, internal service links and a WhatsApp enquiry CTA.
- Next action: Commit and push the publication batch, then deploy through Cloudflare Pages when project access is available.

### 2026-12-08, Batch 3 deployment audit and Batch 4 technical briefs

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Checked Issue #2, repository branches, deployment `8372411474`, the intended production route, sitemap and robots URL, and the successful provider target. Created the SEO audit and Batch 4 local technical briefs. Recorded the website-build, SEO and content ownership boundary.
- Files: `docs/reports/cpp-pool-leak-page-seo-audit.md`, `docs/seo/cpp-batch-4-local-keyword-clusters.md`, `docs/seo/cpp-batch-4-local-blog-briefs.md`, `AGENTS.md`
- Result: GitHub reported a successful Production status created by `vercel[bot]` with a Vercel preview target. The intended custom domain failed DNS resolution from the audit environment, and the live fetch channel returned no extractable content for the custom domain. Cloudflare publication and canonical-domain indexing readiness remain unverified.
- Next action: Confirm Cloudflare Pages project and DNS ownership, then re-run raw HTTP checks. Receive approved SEO and content-agent copy before creating any further public article route.

### 2026-12-08, replacement-domain and content-agent handover preparation

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Reviewed the Batch 4 local keyword plan and technical briefs, inspected repository provider configuration and GitHub deployment records, checked public DNS for the old and proposed domains, created a Cloudflare replacement-domain runbook, created a content-agent handover contract, and added the CPP governance skill to the repository.
- Files: `docs/operations/cpp-cloudflare-domain-migration.md`, `docs/seo/cpp-batch-4-content-agent-handover.md`, `docs/seo/cpp-batch-4-local-keyword-clusters.md`, `skills/cpp-site-batch-governance/SKILL.md`, `AGENTS.md`
- Result: No Wrangler or Cloudflare project configuration exists in the repository. Recent GitHub deployments were created by `vercel[bot]`. Public DNS returned no A, CNAME or NS answers for the old `.co.za` host or proposed `.homes` host. Skill validation, static route checks, sitemap XML parsing, JavaScript syntax and whitespace checks passed.
- Next action: Register and confirm the replacement domain, connect the confirmed Cloudflare Pages project, configure DNS, then update canonical and sitemap URLs in a separate controlled batch. Await the SEO and content-agent handover package before implementing routes.

### 2026-12-08, handover contract and Cloudflare brief review

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Reviewed the Batch 4 keyword clusters against the content-agent contract, added an exact per-article YAML return structure, and replaced the manual Cloudflare tutorial with a concise Cloudflare-agent request and response contract.
- Files: `docs/seo/cpp-batch-4-content-agent-handover.md`, `docs/operations/cpp-cloudflare-domain-migration.md`, `AGENTS.md`
- Result: The handover now separates SEO fields, content approval, local evidence, article copy and website-build acceptance criteria. The Cloudflare brief requests repository connection, domain attachment, canonical-host control, Vercel integration cleanup, deployment and live response evidence from the Cloudflare agent.
- Next action: Commit the review batch. Await the registered replacement domain and the Cloudflare agent response before changing canonical URLs or running live validation.

### 2026-12-08, Batch 4 repository health check

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Checked all Batch 4 cluster rows and implementation briefs, validated the content-agent contract, checked root metadata against `robots.txt` and `sitemap.xml`, created a repeatable repository validator and saved the health report.
- Files: `scripts/validate_cpp_content_handover.py`, `docs/reports/cpp-batch-4-repository-health-check.md`, `AGENTS.md`
- Result: Validator passed. Six cluster rows match six briefs, the handover schema contains all required fields, eight published sitemap routes map to repository files, proposed Batch 4 routes remain unpublished, root metadata and crawl files share the current origin, eight static pages pass title, description and one-H1 checks, JavaScript syntax passes and whitespace checks pass.
- Next action: Send the Cloudflare AI brief through the user’s Cloudflare session. Await the registered replacement domain and Cloudflare response before changing canonical URLs or running live production validation.

### 2026-12-08, multi-agent handover and governance skill review

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Sanity-checked the Cloudflare migration parameters, reviewed the Batch 4 handover against the four expected responsibilities, added provider-neutral workflow stages and source references, and extended the repository governance skill with language, security and validator controls.
- Files: `docs/seo/cpp-batch-4-content-agent-handover.md`, `scripts/validate_cpp_content_handover.py`, `docs/reports/cpp-batch-4-repository-health-check.md`, `skills/cpp-site-batch-governance/SKILL.md`, `AGENTS.md`
- Result: The validator passes the expanded contract. The contract is ready for a separate content-agent skill, but this session has not executed or verified that external skill. Broad legacy scans remain unsuitable for release evidence because partial HTML files and pre-existing em dashes exist outside this narrow batch; targeted route and changed-file checks remain the applicable gate.
- Next action: Commit and push this narrow governance and handover batch, update Issue #2, then await the Cloudflare agent response and approved content packages.

### 2026-12-08, uploaded CDS-SIOS operating-system alignment

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Inspected the uploaded Caramel Agency Operating System pack and aligned the repository handover with A1 Research Intelligence, A2 SEO/GEO Content, A3 Editorial Authority & Compliance and A4 Technical SEO & Publishing.
- Files: `skills/cpp-site-batch-governance/SKILL.md`, `docs/seo/cpp-batch-4-content-agent-handover.md`, `scripts/validate_cpp_content_handover.py`, `AGENTS.md`
- Result: The repository contract now requires canonical handover identity, A1/A2 upstream outputs, an A3 PASS decision, human publication approval for production and an A4 publication record. The uploaded pack remains the external source system; only the CPP-specific controls are copied into the repository.
- Next action: Run the updated validator, commit and push the alignment batch, then keep Issue #2 current.

### 2026-12-08, committed CDS-SIOS bridge skill

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Added a repository-native CDS-SIOS bridge skill, copied the A1-A4 role definitions and content, editorial and publication schemas from the uploaded operating-system pack, and registered the paths in `AGENTS.md`.
- Files: `skills/cds-sios/SKILL.md`, `skills/cds-sios/agents/`, `skills/cds-sios/schemas/`, `AGENTS.md`
- Result: The next SEO instance can clone the repository and read the committed workflow without unpacking the original ZIP. The bridge preserves A1 -> A2 -> A3 -> A4 routing and directs A4 to the CPP validator and handover contract.
- Next action: Validate both repository skills and the Batch 4 contract, commit and push the bridge batch, then update Issue #2.

### 2026-12-08, CDS-SIOS readiness probe correction

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Ran four read-only A1, A2, A3 and A4 initialisation probes against the committed bridge skill. Added the missing A1 research-opportunity schema and changed imported role references to repository-local schema paths.
- Files: `skills/cds-sios/SKILL.md`, `skills/cds-sios/agents/`, `skills/cds-sios/schemas/research-opportunity.schema.json`, `AGENTS.md`
- Result: A1 failed only because its referenced research schema was absent; A3 and A4 passed. A2 correctly identified that validated SE Ranking/SERP output and approved local evidence are work inputs, not missing skill files.
- Next action: Re-run all four read-only probes and the full repository validation, then commit and update Issue #2.

### 2026-12-08, CDS-SIOS readiness re-test

- Agent or task: Manus, CPP website-build agent
- Branch: `batch-3-audit-local-plan`
- Action: Re-ran the four read-only A1, A2, A3 and A4 initialisation probes after adding the A1 research schema. Added a repeatable bundle validator.
- Files: `scripts/validate_cds_sios_bundle.py`, `skills/cds-sios/SKILL.md`, `AGENTS.md`
- Result: A1, A2, A3 and A4 all returned PASS. Pending campaign inputs remain explicit: client brief, A1 research evidence, local evidence, A2 content, A3 decision, human publication approval and Cloudflare deployment evidence.
- Next action: Run the bundle validator and full repository checks, commit and push the schema and readiness correction, then update Issue #2.
