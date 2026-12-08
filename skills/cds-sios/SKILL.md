---
name: cpp-cds-sios
description: Run the Cape Plaster & Pools A1-to-A4 SEO, content, editorial and technical publishing workflow from committed repository files. Use when an SEO or content instance must divide work into specialist sub-agents without reloading the operating-system pack.
---

# CPP CDS-SIOS repository bridge

This repository contains the project-specific subset of the Caramel Digital Studio Search Intelligence and Organic Search system. Do not ask the owner to re-upload or re-explain the operating-system pack before reading these files.

## Read first

1. Read the repository root `AGENTS.md`.
2. Read GitHub Issue #2 when GitHub access exists.
3. Read the relevant role file under `skills/cds-sios/agents/`.
4. Read `docs/seo/cpp-batch-4-content-agent-handover.md` before producing an article package.
5. Read the relevant schema under `skills/cds-sios/schemas/` before returning structured output.

## Routing

Use the production loop:

`A1 Research Intelligence -> A2 SEO/GEO Content -> A3 Editorial Authority & Compliance -> A4 Technical SEO & Publishing -> A5 Search Intelligence & AI Visibility`

For the SEO/content task, divide work into four specialist sub-agents or equivalent stages:

- A1 researches demand, customer questions, competitors, SERP evidence and opportunities.
- A2 converts approved research into a content brief and draft package. A2 must not approve its own work.
- A3 independently checks evidence, claims, originality, usefulness and compliance, then returns `PASS`, `REVISE` or `REJECT`.
- A4 implements only A3-approved content in the static website and returns a publication record. A4 owns the repository and technical release gate, not article voice.

A5 is downstream measurement and is not required before the first content handover.

## CPP boundaries

- Do not invent search volume, rankings, climate evidence, projects, claims or local facts.
- Keep article prose, local interpretation, tone and brand voice with A2 and A3.
- Send one package per route and one search intent.
- A4 must receive A1/A2 source references, the A3 decision, unresolved risks and human publication approval before production release.
- Keep proposed Batch 4 routes out of the sitemap until the package and implementation pass the repository validator.
- Use UK English, plain active impersonal language and no em dashes in repository-facing output.
- Record work in `AGENTS.md` and Issue #2.

## Handover files

- A1-A4 role definitions: `skills/cds-sios/agents/`
- Machine-readable handover schemas: `skills/cds-sios/schemas/` including `research-opportunity.schema.json`, `content-package.schema.json`, `editorial-decision.schema.json` and `publication-record.schema.json`.
- CPP article handover contract: `docs/seo/cpp-batch-4-content-agent-handover.md`
- CPP validator: `scripts/validate_cpp_content_handover.py`
- CDS-SIOS bundle validator: `scripts/validate_cds_sios_bundle.py`
- Technical publishing governance: `skills/cpp-site-batch-governance/SKILL.md`

The repository is the durable handoff. The next instance should read these committed files rather than unpacking the original operating-system ZIP again.
