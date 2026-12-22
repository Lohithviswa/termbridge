"""Turns a "New term" issue into an entry in terms.json. The issue text comes from the ISSUE_BODY setting."""
import json
import os
import re
import sys

from check_terms import FILE, check

LABELS = {"Term": "name", "Topic": "cat", "If you know": "from", "How they connect": "bridge", "Meaning": "meaning",
          "Other names": "aliases", "Example": "example", "Watch out": "watch", "Link": "link"}


def read_form(body):
    """GitHub writes a form as '### Question', a blank line, then the answer."""
    answers = {}
    for part in re.split(r"(?m)^### ", body.replace("\r", ""))[1:]:
        label, _, text = part.partition("\n")
        text = " ".join(text.split())
        if label.strip() in LABELS and text and text != "_No response_":
            answers[LABELS[label.strip()]] = text
    return answers


def build(a, terms):
    name = a.get("name", "")
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    by_name = {t["name"].lower(): t["id"] for t in terms}
    parent = by_name.get(a.get("from", "").lower())
    siblings = [t["id"] for t in terms if t["from"].lower() == a.get("from", "").lower()]
    term = {"id": slug, "name": name, "cat": a.get("cat", ""), "from": a.get("from", ""),
            "bridge": a.get("bridge", ""), "meaning": a.get("meaning", "")}
    if a.get("aliases"):
        term["aliases"] = [x.strip() for x in a["aliases"].split(",") if x.strip()]
    for field in ("example", "watch"):
        if a.get(field):
            term[field] = a[field]
    if a.get("link"):
        term["link"] = {"label": "Guide", "url": a["link"]}
    term["related"] = ([parent] if parent else []) + siblings[:3]
    term["roles"] = 0
    return term


if __name__ == "__main__":
    terms = json.loads(FILE.read_text(encoding="utf-8"))
    terms.append(build(read_form(os.environ.get("ISSUE_BODY", "")), terms))
    problems = check(terms)
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    FILE.write_text("[\n" + ",\n".join(json.dumps(t, ensure_ascii=False) for t in terms) + "\n]\n", encoding="utf-8")
    print("Added")
