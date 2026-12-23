"""Live search in al-Maktaba al-Shāmila through its public, read-only MCP server.

Runs only when the user asks for it: the Arabic search phrases then leave this computer and go to
mcp.shamela.ws. Nothing else is sent, and nothing that comes back is stored.
"""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from collections.abc import Callable
from typing import Any

from .meaning_search import CONCEPTS, concepts_in, norm

ENDPOINT = "https://mcp.shamela.ws"
TIMEOUT = 25
MAX_REPLY = 4 * 1024 * 1024

# Named books come first: a search of the whole creed category is dominated by works against kalām.
SCOPES: dict[str, dict[str, Any]] = {
    "mantiq": {"tr": "Mantık kitapları", "en": "Books on logic", "category_ids": [13],
               "only": (266, 708, 719, 1028, 1112, 1113, 9707, 26538, 26575, 36056, 36107, 36124),
               "book_queries": ["المختصر في المنطق", "الجمل في المنطق", "معيار العلم في فن المنطق", "محك النظر",
                                "التقريب لحد المنطق"]},
    "kalam": {"tr": "Kelâm kitapları", "en": "Books of kalām", "only": (6364, 6372, 9217, 11055, 6398, 6371, 6389, 6365, 6461),
              "book_queries": ["غاية المرام في علم الكلام", "معالم أصول الدين", "تهافت الفلاسفة", "الاقتصاد في الاعتقاد",
                               "تمهيد الأوائل", "لمع الأدلة"]},
    "all": {"tr": "Bütün kütüphâne", "en": "The whole library"},
}
_ARABIC = re.compile(r"[\u0621-\u064A][\u0621-\u0652\u0670]*")
_MARKS = re.compile(r"[\u064B-\u0652\u0670\u0640]")

Transport = Callable[[dict[str, Any], str | None], tuple[dict[str, Any] | None, str | None]]


class ShamelaUnavailable(RuntimeError):
    """The library could not be reached or answered in a form we do not understand."""


def _post(body: dict[str, Any], session: str | None) -> tuple[dict[str, Any] | None, str | None]:
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "muwajjahat-machine"}
    if session:
        headers["Mcp-Session-Id"] = session
    req = urllib.request.Request(ENDPOINT, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:  # noqa: S310 - fixed https address
        text = r.read(MAX_REPLY).decode("utf-8", "replace")
        session = r.headers.get("Mcp-Session-Id") or session
    if not text.lstrip().startswith("{"):  # server-sent events: the reply is the last data line
        data = [line[5:] for line in text.splitlines() if line.startswith("data:")]
        text = data[-1] if data else ""
    return (json.loads(text) if text.strip() else None), session


def phrases_for(query: str) -> list[str]:
    """Arabic words are used as typed; otherwise the shared concept lexicon supplies the Arabic terms."""
    arabic = " ".join(_MARKS.sub("", w) for w in _ARABIC.findall(query))
    if arabic:
        return [arabic[:120]]
    found = [k for k, _ in sorted(concepts_in(query).items(), key=lambda kv: -kv[1])][:4]
    # The lexicon is normalised (final ة written ه); the library is searched with the usual spelling.
    terms = {k: re.sub(r"ه(?= |$)", "ة", CONCEPTS[k][1].split("|")[0]) for k in found}
    if "aks" in terms and len(terms) > 1:  # "conversion of X" is how the books put it
        return [f"انعكاس {t}" for k, t in terms.items() if k != "aks"]
    return list(terms.values())


def _excerpt(text: str, phrases: list[str], width: int = 420) -> str:
    text = re.sub(r"\s+", " ", _MARKS.sub("", text)).strip()
    words = [w for p in phrases for w in p.split() if len(w) > 3]
    at = next((i for i in (text.find(p) for p in [*phrases, *words]) if i >= 0), 0)
    start = max(0, at - width // 3)
    if start:  # begin and end on whole words
        start = text.find(" ", start) + 1
    return ("… " if start else "") + (text[start:start + width].rsplit(" ", 1)[0] + " …" if start + width < len(text) else text[start:])


def _rank(text: str, phrases: list[str]) -> tuple[int, int]:
    n = norm(text)
    return sum(norm(p) in n for p in phrases), sum(norm(w) in n for p in phrases for w in p.split())


def search(query: str, scope: str = "mantiq", limit: int = 8, transport: Transport = _post) -> dict[str, Any]:
    """Pages of the library for a question in Turkish, Arabic or English."""
    if scope not in SCOPES:
        raise KeyError(scope)
    phrases = phrases_for(query.strip()[:400])
    out: dict[str, Any] = {"query": query, "scope": scope, "sent": phrases, "server": ENDPOINT, "hits": []}
    if not phrases:
        return out
    s = SCOPES[scope]
    args = {"keywords": phrases, "difficulty": "medium", **{k: s[k] for k in ("category_ids", "book_queries") if k in s}}
    try:
        _, sid = transport({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "muwajjahat-machine", "version": "1.9"}}}, None)
        transport({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
        reply, _ = transport({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "shamela_find", "arguments": args}}, sid)
        result = (reply or {})["result"]
        if result.get("isError"):
            raise ShamelaUnavailable("the library refused the search")
        data = result.get("structuredContent") or json.loads(result["content"][0]["text"])
        sources = (data.get("evidence") or {}).get("sources") or []
        rows = []
        for r in sources:
            book, page = int(r["book_id"]), int(r["page_id"])
            if "only" in s and book not in s["only"]:
                continue
            label = re.match(r"\[(.+?)\]\(", (r.get("citation") or {}).get("markdown", ""))
            text = str(r.get("text") or "")
            # The address is built from the two numbers, never taken from the reply.
            rows.append((_rank(text, phrases), {"citation": label[1] if label else f"{book}/{page}", "text": _excerpt(text, phrases),
                                                "url": f"https://shamela.ws/book/{book}/{page}"}))
    except ShamelaUnavailable:
        raise
    except (urllib.error.URLError, OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
        raise ShamelaUnavailable(str(exc) or type(exc).__name__) from exc
    rows.sort(key=lambda x: x[0], reverse=True)
    out["hits"] = [r for rank, r in rows if rank[1]][:limit]
    return out
