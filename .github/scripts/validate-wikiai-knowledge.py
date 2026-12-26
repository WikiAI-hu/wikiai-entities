#!/usr/bin/env python3
"""Validate the generated organizational knowledge mirror before every push."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
HOST = "www.wikiai.hu"
CORE = {
    "wikiai/services.md": (101, "/szolgaltatasok/"),
    "wikiai/pricing.md": (202, "/arak/"),
    "wikiai/about.md": (21, "/rolunk/"),
    "wikiai/team.md": (22, "/szakertok/"),
    "wikiai/contact.md": (23, "/kapcsolat/"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def field(front, key):
    match = re.search(r"^" + re.escape(key) + r":\s*(.*?)\s*$", front, re.M)
    return match.group(1).strip("\"'") if match else None


def validate(root):
    root = Path(root)
    manifest = json.loads((root / "wikiai/manifest.json").read_text(encoding="utf-8"))
    docs, people = manifest["documents"], manifest["people"]
    require(len(docs) == len(CORE) and {x["path"] for x in docs} == set(CORE),
            "WikiAI core documents are incomplete or duplicated")
    require(bool(people), "Published personnel index unexpectedly empty")
    index = (root / "wikiai/index.md").read_text(encoding="utf-8")
    records = docs + people
    require(len({x["wordpress_post_id"] for x in records}) == len(records), "Duplicate WordPress ID")
    require(len({x["path"] for x in records}) == len(records), "Duplicate Markdown path")
    for entry in records:
        rel, post_id, canonical = entry["path"], entry["wordpress_post_id"], entry["canonical_url"]
        url = urlsplit(canonical)
        require(url.scheme == "https" and url.netloc == HOST and not url.query and not url.fragment,
                "Invalid canonical URL: " + rel)
        if rel in CORE:
            require((post_id, url.path) == CORE[rel], "Core page ID/URL mismatch: " + rel)
        else:
            match = re.fullmatch(r"wikiai/people/([a-z0-9-]+)\.md", rel)
            require(match is not None, "Unexpected expert path: " + rel)
            require(url.path == "/szakertok/" + match.group(1) + "/", "Expert path/URL mismatch: " + rel)
            require("(people/" + Path(rel).name + ")" in index, "Missing published person from index: " + rel)
        path = root / rel
        require(path.is_file(), "Missing Markdown mirror: " + rel)
        body = path.read_text(encoding="utf-8")
        front = body.split("\n---\n", 1)[0] if body.startswith("---\n") else ""
        require(field(front, "source_post_id") == str(post_id), "Markdown source ID mismatch: " + rel)
        require(field(front, "canonical_url") == canonical, "Markdown canonical mismatch: " + rel)
        require(field(front, "status") == "published", "Markdown not published: " + rel)
        if entry in people:
            require(field(front, "relationship_to_wikiai") == entry.get("relationship_to_wikiai"),
                    "Expert role mismatch: " + rel)
    for rel in ("wikiai/about.md", "wikiai/contact.md", "wikiai/pricing.md"):
        body = (root / rel).read_text(encoding="utf-8")
        digits = re.sub(r"[^0-9]", "", body)
        require("36707784012" not in digits, "Retired contact number present: " + rel)
    contact = (root / "wikiai/contact.md").read_text(encoding="utf-8")
    require("+36 70 226 4545" in contact and "info@wikiai.hu" in contact,
            "Current central contact missing: wikiai/contact.md")
    for path, kind in (("wikiai/services.md", "editorial_mission"),
                       ("wikiai/pricing.md", "editorial_publication")):
        entry = next(x for x in docs if x["path"] == path)
        require(entry["document_type"] == kind, "Outdated portal document type: " + path)
        require("currency" not in entry and "valid_as_of" not in entry,
                "Outdated portal price metadata: " + path)
    print("Knowledge mirror verified:", len(docs), "core pages and", len(people), "published people")


if __name__ == "__main__":
    validate(ROOT)
