#!/usr/bin/env python3
"""Validate the committed CPP CDS-SIOS bridge bundle."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRIDGE = ROOT / "skills/cds-sios/SKILL.md"
AGENTS = ROOT / "AGENTS.md"
ROLE_DIR = ROOT / "skills/cds-sios/agents"
SCHEMA_DIR = ROOT / "skills/cds-sios/schemas"

ROLES = {
    "A1": ROLE_DIR / "A1-RESEARCH-INTELLIGENCE.md",
    "A2": ROLE_DIR / "A2-SEO-GEO-CONTENT.md",
    "A3": ROLE_DIR / "A3-EDITORIAL-AUTHORITY-COMPLIANCE.md",
    "A4": ROLE_DIR / "A4-TECHNICAL-SEO-PUBLISHING.md",
}
SCHEMAS = {
    "research": SCHEMA_DIR / "research-opportunity.schema.json",
    "content": SCHEMA_DIR / "content-package.schema.json",
    "editorial": SCHEMA_DIR / "editorial-decision.schema.json",
    "publication": SCHEMA_DIR / "publication-record.schema.json",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> int:
    for path in (BRIDGE, AGENTS, *ROLES.values(), *SCHEMAS.values()):
        if not path.exists():
            fail(f"missing committed CDS-SIOS file: {path.relative_to(ROOT)}")

    bridge = BRIDGE.read_text()
    agents = AGENTS.read_text()
    if "A1 Research Intelligence -> A2 SEO/GEO Content -> A3 Editorial Authority & Compliance -> A4 Technical SEO & Publishing" not in bridge:
        fail("bridge does not contain the A1-to-A4 route")
    if "skills/cds-sios/SKILL.md" not in agents:
        fail("AGENTS.md does not register the bridge skill")
    for role, path in ROLES.items():
        text = path.read_text()
        if f"{role}" not in text:
            fail(f"role file does not identify {role}: {path.relative_to(ROOT)}")
        if "skills/cds-sios/schemas/" not in text:
            fail(f"role file does not use repository-local schema paths: {path.relative_to(ROOT)}")

    for name, path in SCHEMAS.items():
        try:
            json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            fail(f"invalid {name} schema: {exc}")

    if re.search(r"—", "\n".join(path.read_text() for path in (*ROLES.values(), BRIDGE))):
        fail("CDS-SIOS bundle contains an em dash")
    print("PASS: CDS-SIOS bridge, A1-A4 roles, local schema paths and four schemas are present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
