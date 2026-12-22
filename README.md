# Termbridge

**Live site: https://lohithviswa.github.io/termbridge/**

Computer terms in plain English. Each one starts from something you already know.

> **If you know** Docker, **now meet** Kubernetes.
> Docker runs containers on one machine. Kubernetes looks after many across many machines.

## What it does

- **Over 700 terms** across AI, web, data, cloud, code, security, work and hardware.
- **A home page** with a word of the day, the most wanted job skills, terms people mix up and the newest ones.
- **How they connect:** every page says how the familiar thing and the new term are linked.
- **A learning route,** such as Excel tables > SQL > PostgreSQL.
- **Job demand:** how many of 406 UK tech job ads ask for the term. These were counted in December 2026 and don't update.
- **Snippets and common mistakes** on the most useful pages. More are added over time.
- **Search by question:** "what is rag in computing" works, and so do short names like "k8s". Typos get a "Did you mean" suggestion.
- **Share a term:** LinkedIn, WhatsApp, X, email or a copied link. Phones open their own share menu.
- **Missing terms get a page too:** a short Wikipedia summary, links and the closest terms on the site.

It's plain HTML, CSS and JavaScript, with no build step. The data is one JSON file, and GitHub Pages hosts it for free.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole website |
| `terms.json` | All the terms, one per line |
| `missing-terms.md` | Words people searched for that aren't here yet |
| `scripts/` | Checks the terms, tests the links and updates the missing words |
| `.github/` | Runs those scripts automatically |
| `backend/` | An optional FastAPI version of the data. The website doesn't use it |

## Run it on your computer

```bash
python -m http.server
```

Open http://localhost:8000. Opening `index.html` directly won't work, because browsers block it from loading `terms.json`.

## Add a term

Add a line to `terms.json`, with a comma between entries:

```json
{
  "id": "my-term",
  "name": "My term",
  "cat": "Data",
  "from": "Excel tables",
  "bridge": "One or two sentences on how the two are alike and how they differ.",
  "meaning": "One or two short sentences, under 350 characters.",
  "aliases": ["another name"],
  "example": "Where you'd see it in real life.",
  "when": "Finishes the sentence: You'll need it when...",
  "watch": "A common mistake.",
  "code": "line one\nline two",
  "link": {"label": "Official docs", "url": "https://example.com/"},
  "related": ["sql", "csv"]
}
```

- **Required:** `id`, `name`, `cat`, `from`, `bridge`, `meaning` and `related`. The rest are optional.
- `id` must be unique, in lowercase, with hyphens for spaces.
- `cat` must be AI, Web, Data, Cloud, Code, Security, Work or Hardware.
- If `from` is the exact name of another term, the learning route links to it.
- `related` uses the ids of other terms.
- `link` must start with `https://`.

Then check your work:

```bash
python scripts/check_terms.py
```

## How it looks after itself

| What | When | Who acts |
|---|---|---|
| Checks the terms and the API | Every change | Fix it if there's a red cross |
| Copies missing words into `missing-terms.md` | Every morning | Nobody |
| Claude writes or improves up to 10 terms and opens a pull request | Every Saturday | **A person reads it, then merges** |
| Tests every Read link | Every Monday | Fix the ones listed in the "Broken links" issue |
| Suggests tool updates | Monthly | Merge if the check is green |

Nothing Claude writes goes live until a person merges it. The Saturday task runs in Claude, not in this repo.

GitHub pauses its timed jobs in a public repo after 60 days with no activity. Turn them back on in the **Actions** tab.

## What happens to searches

When a search finds nothing, the site sends the word to a Google Form, which fills a Google Sheet. Each morning, GitHub copies the words and their counts into `missing-terms.md`, **which is public**.

- No names or accounts are saved with the word.
- Emails, links, long numbers and long text are not sent.
- A likely typo is only saved if the visitor says it's a real word.
- Mistake reports from the **Something wrong?** button go to a private part of the sheet. They are never published.
- The site also asks Wikipedia for a summary of the word.
- Ticks and colour choices stay in the visitor's own browser.

To add a word yourself, put it under **Added by hand** in `missing-terms.md`.

## Make your own copy

1. Fork this repo.
2. In **Settings > Pages**, choose `main` and `/ (root)`.
3. **Change the Google addresses,** or your visitors' searches will go to this project's list. They're `FORM` and the two `entry.` numbers in `index.html`, and `SHEET` in `scripts/update_missing.py`.

## Try the FastAPI backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

- http://localhost:8000/terms/fastapi
- http://localhost:8000/terms?cat=AI
- http://localhost:8000/docs for the docs page FastAPI makes for you

GitHub Pages only hosts files, so it can't run this part.

## Accuracy

The definitions were written with AI help and may contain mistakes. If you spot one, please open an issue.

## Licence

[MIT](LICENSE). You can use, change and share it, as long as you keep the copyright notice.
