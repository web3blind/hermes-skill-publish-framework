#!/usr/bin/env python3
"""Validate a publish-framework JSONL registry for schema shape and secret leaks."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ALLOWED_STATES = {
    "idea", "draft_ready", "preview_ready", "confirmed", "scheduled",
    "published", "failed", "blocked", "manual_fallback", "skipped",
}
REQUIRED = {"id", "title", "platform", "target_label", "status"}
SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|access[_-]?token|refresh[_-]?token|secret|password|passwd|cookie)"),
    re.compile(r"(?i)bearer\s+[a-z0-9._~+/=-]{12,}"),
    re.compile(r"(?i)vk1\.[a-z0-9._-]{20,}"),
    re.compile(r"(?i)xox[baprs]-[a-z0-9-]{10,}"),

]


def scan_secret(text: str) -> str | None:
    for pattern in SECRET_PATTERNS:
        if pattern.search(text):
            return pattern.pattern
    return None


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_publication_registry.py <registry.jsonl>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    errors: list[str] = []
    count = 0
    seen: set[str] = set()
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        count += 1
        secret = scan_secret(line)
        if secret:
            errors.append(f"line {lineno}: possible secret pattern {secret}")
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {lineno}: invalid JSON: {exc}")
            continue
        missing = REQUIRED - set(row)
        if missing:
            errors.append(f"line {lineno}: missing required fields: {sorted(missing)}")
        rid = str(row.get("id", ""))
        if rid in seen:
            errors.append(f"line {lineno}: duplicate id {rid!r}")
        seen.add(rid)
        status = row.get("status")
        if status not in ALLOWED_STATES:
            errors.append(f"line {lineno}: invalid status {status!r}")
    if errors:
        print("FAIL")
        for err in errors:
            print(f"- {err}")
        return 1
    print(f"OK: {count} records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
