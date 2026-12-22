"""Termbridge API. Run from the backend folder: uvicorn main:app --reload"""
import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DATA = Path(__file__).resolve().parent.parent / "terms.json"


class Link(BaseModel):
    label: str
    url: str


class Term(BaseModel):
    """The shape of one term. FastAPI uses this for checks and for the docs page."""
    id: str
    name: str
    cat: str
    # "from" is a reserved word in Python, so we call it from_ here.
    from_: str = Field(alias="from")
    bridge: str = ""
    meaning: str
    example: str = ""
    related: list[str] = []
    aliases: list[str] = []
    roles: int = 0
    link: Link | None = None
    when: str = ""
    watch: str = ""
    code: str = ""


TERMS = {t["id"]: Term(**t) for t in json.loads(DATA.read_text(encoding="utf-8"))}

app = FastAPI(title="Termbridge API")
# Lets a web page on another address read this API.
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])


@app.get("/terms")
def list_terms(q: str = "", cat: str = "") -> list[Term]:
    """All terms. Narrow them with ?q=docker or ?cat=AI"""
    q, cat = q.lower(), cat.lower()
    return [
        t for t in TERMS.values()
        if q in f"{t.name} {' '.join(t.aliases)} {t.meaning}".lower() and (not cat or t.cat.lower() == cat)
    ]


@app.get("/terms/{term_id}")
def get_term(term_id: str) -> Term:
    """One term, for example /terms/fastapi"""
    term = TERMS.get(term_id.lower())
    if term is None:
        raise HTTPException(status_code=404, detail="Term not found")
    return term
