"""Checks for the public virtual llms-full.txt aggregate (no network access here)."""
import hashlib
import json
import re
from collections import Counter

BEGIN = "# WikiAI.hu — Full Machine Context"
END = "# End of WikiAI.hu full machine context"
MARKER = re.compile(r"^<!-- (BEGIN|END) WIKIAI (STRUCTURED )?SOURCE: ([^\r\n]+?) -->\r?$", re.M)
JSON_BLOCK = re.compile(r"^\x60\x60\x60json\s*\n(.*?)\n\x60\x60\x60$", re.S)


def strict_json(value):
    """JSON with no duplicate keys or nonstandard NaN/Infinity constants."""
    def object_pairs(pairs):
        obj = {}
        for key, item in pairs:
            if key in obj:
                raise ValueError("Duplicate JSON key: " + key)
            obj[key] = item
        return obj

    def reject_constant(value):
        raise ValueError("Nonstandard JSON constant: " + value)

    return json.loads(value, object_pairs_hook=object_pairs, parse_constant=reject_constant)


def normalized_payload(value, structured):
    if structured:
        return json.dumps(strict_json(value), ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False)
    return value.replace("\r\n", "\n").replace("\r", "\n").strip()


def fingerprint(value, structured):
    return hashlib.sha256(normalized_payload(value, structured).encode("utf-8")).hexdigest()


def full_document_issues(body, expected_paths, expected_payloads=None):
    """Report absent, duplicate, malformed and unclosed source blocks.

    Do not silently accept partial responses or modify the source. Expected paths
    are derived by the caller from the current published repository manifests.
    Optional checked-out source payloads detect stale or changed aggregate records.
    A mismatch may be cache/version lag; it does not by itself prove corruption.
    """
    issues = []
    if not body.lstrip().startswith(BEGIN):
        issues.append("Missing full machine context heading")
    if END not in body.splitlines():
        issues.append("Missing end-of-document marker (possible truncation)")
    if expected_payloads is not None and set(expected_payloads) != set(expected_paths):
        raise ValueError("Source payload inventory must match expected_paths")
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
        payload = content
        valid = True
        opened = None
        if not content:
            issues.append("Empty source block: " + path)
            valid = False
        elif structured:
            block = JSON_BLOCK.fullmatch(content)
            try:
                if block is None:
                    raise ValueError("Missing JSON fence")
                payload = block.group(1)
                if not isinstance(strict_json(payload), (dict, list)):
                    raise ValueError("JSON root is not an object or array")
            except ValueError as exc:
                valid = False
                issues.append("Invalid structured source " + path + ": " + str(exc)[:160])
        elif path.endswith((".json", ".jsonld")):
            valid = False
            issues.append("Structured source marked as plain text: " + path)
        if valid and expected_payloads is not None and path in expected_payloads:
            structured_path = path.endswith((".json", ".jsonld"))
            if bool(structured) != structured_path:
                issues.append("Unexpected structured marker for source: " + path)
                continue
            try:
                actual = fingerprint(payload, structured_path)
                expected = fingerprint(expected_payloads[path], structured_path)
                if actual != expected:
                    issues.append(f"Source snapshot mismatch (possible cache/version lag): {path} "
                                  f"(live SHA-256 {actual[:12]}, checkout {expected[:12]})")
            except ValueError as exc:
                issues.append("Cannot fingerprint source: " + path + ": " + str(exc)[:160])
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
