#!/usr/bin/env python3
"""Validate CPP Batch 4 handover, proposed routes and current SEO origin files."""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://www.capeplasterandpools.co.za"
CLUSTER = ROOT / "docs/seo/cpp-batch-4-local-keyword-clusters.md"
BRIEFS = ROOT / "docs/seo/cpp-batch-4-local-blog-briefs.md"
HANDOVER = ROOT / "docs/seo/cpp-batch-4-content-agent-handover.md"
INDEX = ROOT / "index.html"
SITEMAP = ROOT / "sitemap.xml"
ROBOTS = ROOT / "robots.txt"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def extract_cluster_rows() -> dict[str, tuple[str, str]]:
    rows: dict[str, tuple[str, str]] = {}
    pattern = re.compile(
        r"\|\s*\d+\s*\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|.*?\|\s*`([^`]+)`\s*\|"
    )
    for line in CLUSTER.read_text().splitlines():
        match = pattern.search(line)
        if match:
            route, keyword, destination = match.groups()
            rows[route.strip()] = (keyword.strip(), destination.strip())
    if len(rows) != 6:
        fail(f"expected 6 Batch 4 cluster rows, found {len(rows)}")
    return rows


def extract_brief_rows() -> dict[str, tuple[str, str]]:
    text = BRIEFS.read_text()
    pattern = re.compile(
        r"\*\*Proposed route:\*\*\s*`([^`]+)`.*?"
        r"\*\*Primary keyword:\*\*\s*`([^`]+)`.*?"
        r"\*\*Destination:\*\*\s*`([^`]+)`",
        re.S,
    )
    rows = {route: (keyword, destination) for route, keyword, destination in pattern.findall(text)}
    if len(rows) != 6:
        fail(f"expected 6 Batch 4 implementation briefs, found {len(rows)}")
    return rows


def validate_handover_schema() -> None:
    text = HANDOVER.read_text()
    blocks = re.findall(r"```yaml\n(.*?)\n```", text, re.S)
    if len(blocks) != 1:
        fail(f"expected one YAML example block, found {len(blocks)}")
    block = blocks[0]
    required = {
        "content_id", "task_id", "client_id", "project_id", "objective", "sending_agent", "receiving_agent",
        "next_agent", "handover_status", "route", "primary_keyword", "supporting_terms", "search_intent", "title",
        "meta_description", "destination_service", "related_routes", "approved_areas",
        "local_evidence", "approved_claims", "headings", "copy_status", "article_copy",
        "images", "seo_validation", "source_refs", "upstream_outputs", "a3_editorial_decision",
        "human_publication_approval", "content_approval",
    }
    keys = set(re.findall(r"^([a-z0-9_]+):", block, re.M))
    missing = sorted(required - keys)
    if missing:
        fail(f"handover schema missing fields: {', '.join(missing)}")
    for field in ("supporting_terms", "related_routes", "approved_areas", "local_evidence", "approved_claims", "headings", "images"):
        if not re.search(rf"^{field}:\s*$", block, re.M):
            fail(f"handover field {field} must start a list")
    if not re.search(r"^seo_validation:\s*$", block, re.M):
        fail("handover field seo_validation must start a mapping")
    if not re.search(r"^upstream_outputs:\s*$", block, re.M):
        fail("handover field upstream_outputs must start a mapping")
    for field in ("a1_research", "a2_content_package"):
        if not re.search(rf"^  {field}:", block, re.M):
            fail(f"handover upstream_outputs missing field: {field}")
    if not re.search(r"^a3_editorial_decision:\s*$", block, re.M):
        fail("handover field a3_editorial_decision must start a mapping")
    for field in ("decision", "overall_score", "critical_failures", "corrections"):
        if not re.search(rf"^  {field}:", block, re.M):
            fail(f"handover editorial decision missing field: {field}")
    for field in ("volume", "difficulty", "serp_notes"):
        if not re.search(rf"^  {field}:", block, re.M):
            fail(f"handover SEO validation missing field: {field}")


def validate_origin_files() -> None:
    index = INDEX.read_text()
    sitemap = SITEMAP.read_text()
    robots = ROBOTS.read_text()
    index_urls = re.findall(r"(?:canonical|og:url|twitter:url)[^>]+href=\"([^\"]+)|(?:canonical|og:url|twitter:url)[^>]+content=\"([^\"]+)", index)
    flattened = [a or b for a, b in index_urls]
    flattened.extend(re.findall(r'"(?:@id|url|image|logo)":\s*"(https?://[^" ]+)', index))
    if not flattened:
        fail("root metadata URLs are absent")
    bad_index = [url for url in flattened if url.startswith("http") and not url.startswith(ORIGIN)]
    if bad_index:
        fail(f"root metadata contains an unexpected origin: {bad_index[0]}")
    if f"{ORIGIN}/sitemap.xml" not in robots:
        fail("robots.txt sitemap does not match the current origin")
    if "Allow: /" not in robots:
        fail("robots.txt lacks the public allow rule")
    ET.parse(SITEMAP)
    sitemap_urls = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    if not sitemap_urls or any(not url.startswith(ORIGIN + "/") for url in sitemap_urls):
        fail("sitemap contains an unexpected or missing origin")
    if f"{ORIGIN}/" not in sitemap_urls:
        fail("sitemap lacks the root route")
    if f"{ORIGIN}/blog/pool-leak-assessment-cape-town/" not in sitemap_urls:
        fail("sitemap lacks the published pool-leak route")
    if len(sitemap_urls) != len(set(sitemap_urls)):
        fail("sitemap contains duplicate URLs")
    return sitemap_urls


def validate_routes(cluster_rows: dict[str, tuple[str, str]], brief_rows: dict[str, tuple[str, str]], sitemap_urls: list[str]) -> None:
    if cluster_rows != brief_rows:
        fail(f"cluster and brief route data differ: clusters={cluster_rows}, briefs={brief_rows}")
    sitemap_paths = {urlparse(url).path for url in sitemap_urls}
    proposed = set(cluster_rows)
    published_proposed = proposed & sitemap_paths
    if published_proposed:
        fail(f"proposed Batch 4 routes already appear in sitemap: {sorted(published_proposed)}")
    for route, (_, destination) in cluster_rows.items():
        if not (ROOT / destination.strip("/") / "index.html").exists():
            fail(f"service destination is missing from repository: {destination}")


def main() -> int:
    cluster_rows = extract_cluster_rows()
    brief_rows = extract_brief_rows()
    validate_handover_schema()
    sitemap_urls = validate_origin_files()
    validate_routes(cluster_rows, brief_rows, sitemap_urls)
    print("PASS: Batch 4 cluster rows match implementation briefs")
    print("PASS: content-agent YAML contract contains all required fields")
    print("PASS: root metadata, robots.txt and sitemap.xml share the current origin")
    print("PASS: published route is in the sitemap and proposed Batch 4 routes remain unpublished")
    print("PASS: all Batch 4 service destinations exist")
    return 0


if __name__ == "__main__":
    sys.exit(main())
