"""Opens every Read link and writes the broken ones to broken-links.md."""
import json
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENT = {"User-Agent": "Mozilla/5.0 (compatible; TermbridgeLinkCheck/1.0)"}


def status(url):
    """'ok', 'broken' or 'unsure'. Some sites block robots, so a block isn't a broken link."""
    for _ in range(2):  # a second try avoids false alarms
        try:
            urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=20).close()
            return "ok"
        except urllib.error.HTTPError as e:
            result = "broken" if e.code in (404, 410) else "unsure"
        except Exception:
            result = "unsure"
    return result


def main():
    terms = [t for t in json.loads((ROOT / "terms.json").read_text(encoding="utf-8")) if "link" in t]
    with ThreadPoolExecutor(8) as pool:
        results = list(zip(terms, pool.map(lambda t: status(t["link"]["url"]), terms)))
    for kind in ("ok", "unsure", "broken"):
        print(kind, sum(r == kind for _, r in results))
    lines = [f"- **{t['name']}**: {t['link']['url']}" for t, r in results if r == "broken"]
    out = ROOT / "broken-links.md"
    out.unlink(missing_ok=True)
    if lines:
        out.write_text("These links are broken. Fix them in `terms.json`.\n\n" + "\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
