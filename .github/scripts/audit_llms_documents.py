"""Checks for the public virtual llms-full.txt aggregate (no network access here)."""
import json
import re
from collections import Counter

BEGIN = "# WikiAI.hu — Full Machine Context"
END = "# End of WikiAI.hu full machine context"
MARKER = re.compile(r"^<!-- (BEGIN|END) WIKIAI (STRUCTURED )?SOURCE: ([^\r\n]+?) -->\r?$", re.M)
JSON_BLOCK = re.compile(r"^\x60\x60\x60json\s*\n(.*?)\n\x60\x60\x60$", re.S)


def full_document_issues(body, expected_paths):
    """Report absent, duplicate, malformed and unclosed source blocks.

    Do not silently accept partial responses or modify the source. Expected paths
    are derived by the caller from the current published repository manifests.
    """
    issues = []
    if not body.lstrip().startswith(BEGIN):
        issues.append("Missing full machine context heading")
    if END not in body.splitlines():
        issues.append("Missing end-of-document marker (possible truncation)")
    counts = Counter()
    opened = None
    for marker in MARKER.finditer(body):
        action, structured, path = marker.groups()
        key = (bool(structured), path)
        if action == "BEGIN":
            if opened is not None:
                issues.append("Unclosed source before " + path + ": " + opened[0][1])
            counts[path] += 1
            opened = (key, marker.end())
            continue
        if opened is None or opened[0] != key:
            issues.append("Unexpected or mismatched END marker: " + path)
            opened = None
            continue
        content = body[opened[1]:marker.start()].strip()
        opened = None
        if not content:
            issues.append("Empty source block: " + path)
        elif structured:
            block = JSON_BLOCK.fullmatch(content)
            try:
                if block is None:
                    raise ValueError("Missing JSON fence")
                if not isinstance(json.loads(block.group(1)), (dict, list)):
                    raise ValueError("JSON root is not an object or array")
            except ValueError as exc:
                issues.append("Invalid structured source " + path + ": " + str(exc)[:160])
        elif path.endswith((".json", ".jsonld")):
            issues.append("Structured source marked as plain text: " + path)
    if opened is not None:
        issues.append("Unclosed source block: " + opened[0][1])
    for path in sorted(set(expected_paths) - counts.keys()):
        issues.append("Missing published source: " + path)
    for path, count in sorted(counts.items()):
        if count != 1:
            issues.append(f"Duplicate source block: {path} ({count})")
    if "wikiai/people/molnar-andras.md" in counts:
        issues.append("Retired person present as a source block")
    return issues
