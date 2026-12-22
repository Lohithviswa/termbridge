"""Checks terms.json for mistakes. Run: python scripts/check_terms.py"""
import json
import sys
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "terms.json"
TOPICS = {"AI", "Web", "Data", "Cloud", "Code", "Security", "Work", "Hardware"}
NEEDED = ["id", "name", "cat", "from", "bridge", "meaning", "related"]


def check(terms):
    """Returns a list of problems. An empty list means all is well."""
    problems, ids, names = [], set(), {}
    for t in terms:
        who = t.get("name") or t.get("id") or "a term with no name"
        for field in NEEDED:
            if field not in t or (field != "related" and not str(t[field]).strip()):
                problems.append(f"{who}: '{field}' is missing")
        if t.get("cat") not in TOPICS:
            problems.append(f"{who}: topic must be one of {', '.join(sorted(TOPICS))}")
        if t.get("id") in ids:
            problems.append(f"{who}: the id '{t.get('id')}' is used twice")
        ids.add(t.get("id"))
        for n in [t.get("name", ""), *t.get("aliases", [])]:
            other = names.setdefault(n.lower(), who)
            if other != who:
                problems.append(f"'{n}' is used by both {other} and {who}")
        if "link" in t and not str(t["link"].get("url", "")).startswith("https://"):
            problems.append(f"{who}: the link must start with https://")
        if len(t.get("meaning", "")) > 350:
            problems.append(f"{who}: the meaning is too long. Keep it under 350 characters")
    for t in terms:
        for r in t.get("related", []):
            if r not in ids or r == t.get("id"):
                problems.append(f"{t.get('name')}: related term '{r}' doesn't exist or is itself")
    return problems


if __name__ == "__main__":
    terms = json.loads(FILE.read_text(encoding="utf-8"))
    found = check(terms)
    print("\n".join(found) or f"All {len(terms)} terms look good.")
    sys.exit(bool(found))
