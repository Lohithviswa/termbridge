# Termbridge

Computer terms in plain English. Each one is explained from something you already know.

## Files

- `index.html`: the website
- `terms.json`: all the terms
- `.github/` and `scripts/`: the automatic checks. See the last section.
- `backend/`: an optional FastAPI version of the data. The website does not need it.

## Put it online for free

1. Create a **public** repository on GitHub called `termbridge`.
2. Click **uploading an existing file** and drag in everything from this folder. Commit.
3. Open **Settings**, then **Pages**.
4. Under **Branch**, choose `main` and `/ (root)`. Save.
5. After a minute or two, visit `https://YOUR-USERNAME.github.io/termbridge/`.

## Run it on your computer

```bash
python -m http.server
```

Open http://localhost:8000. Opening `index.html` directly won't work, because browsers block it from loading `terms.json`.

## Add a term

Copy an entry in `terms.json` and change it:

```json
{
  "id": "numpy",
  "name": "NumPy",
  "cat": "Data",
  "from": "Python lists",
  "bridge": "Both hold a row of numbers. NumPy does maths on all of them at once.",
  "meaning": "A Python library for fast maths on large arrays of numbers.",
  "example": "Multiply a million numbers without writing a loop.",
  "related": ["pandas", "library"],
  "link": {"label": "NumPy docs", "url": "https://numpy.org/doc/stable/"},
  "when": "You do maths on lots of numbers.",
  "watch": "Slices share memory with the original array. Use .copy() if you need a separate one.",
  "code": "import numpy as np\n\nnp.array([1, 2, 3]) * 2  # [2 4 6]"
}
```

Put a comma between entries. `id` must be unique, in lowercase, with hyphens for spaces. `related` uses the ids of other terms. `bridge` says how `from` and the new term connect. `aliases` lists other names people search for, and `roles` is how many tracked job ads ask for it. Only `id`, `name`, `cat`, `from`, `meaning` and `related` are required. `link` must start with `https://`. In `code`, write a new line as `\n`. If `from` matches another term's name, the learning route links to it. A new `cat` gets its own filter button.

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

## How the repo looks after itself

| What | When | What you do |
|---|---|---|
| Checks `terms.json` and the API | Every change | Fix it if you see a red cross |
| Tests every Read link | Every Monday | Fix the links listed in the "Broken links" issue |
| Copies searches that found nothing into `missing-terms.md` | Every day | Nothing |
| Claude writes up to 10 terms and opens a pull request | Every Saturday | Read it, then merge |
| Suggests tool updates | Monthly | Merge if the check is green |

### How missing terms are collected

When a search finds nothing, the site sends the word to a Google Form. It lands in a Google Sheet. Words searched at least twice appear on the sheet's public tab, and GitHub copies them from there. Emails, links, long numbers and long text are never sent.

You can add words yourself under **Added by hand** in `missing-terms.md`.

GitHub pauses the timed jobs in a public repo after 60 days with no activity. Turn them back on in the **Actions** tab.
