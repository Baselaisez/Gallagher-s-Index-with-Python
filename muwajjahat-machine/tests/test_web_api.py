import json

import pytest

pytest.importorskip("httpx")
from fastapi.testclient import TestClient

from muwajjahat_machine import cli
from muwajjahat_machine.web.app import app

client = TestClient(app)
MOOD = {"figure": 2, "minor_form": "A", "minor_modality": "daruriyya_mutlaqa", "major_form": "E", "major_modality": "daruriyya_mutlaqa"}


def test_umur():
    idx = client.get("/api/umur").json()
    ids = [q["id"] for ch in idx["chapters"] for q in ch["questions"]]
    assert len(idx["chapters"]) == 5 and "dawr" in ids
    for i in ids:
        for school in ("shamsiyya_gelenbevi", "qudama", "farabi_imkan"):
            assert client.get(f"/api/umur/{i}", params={"school": school}).status_code == 200
    assert client.get("/api/umur/nope").status_code == 404
    assert client.get("/api/umur/dawr", params={"school": "nope"}).status_code == 400


def test_ask():
    r = client.get("/api/ask", params={"q": "can two things cause each other"}).json()
    assert [c["book"] for c in r["main"]] == ["tahdhib", "tahrir", "gelenbevi"] and r["questions"][0]["id"] == "dawr"
    assert client.get("/api/ask", params={"q": "x" * 401}).status_code == 422


def test_study_round_trip():
    history = []
    for _ in range(6):
        q = client.post("/api/study/next", json={"history": history}).json()
        g = client.post("/api/study/grade", json={"skill": q["skill"], "seed": q["seed"], "answer": q["options"][0]["id"]}).json()
        history.append({"skill": q["skill"], "right": g["right"], "mistake": g["mistake"]})
    lessons = client.post("/api/study/path", json={"history": history}).json()["lessons"]
    assert len(lessons) == 10
    assert client.post("/api/study/next", json={"lesson": "nope"}).status_code == 404
    assert client.post("/api/study/grade", json={"skill": "simple", "seed": 1, "answer": "nope"}).status_code == 404


def test_audit():
    s = client.get("/api/audit").json()["schools"]
    assert (s["shamsiyya_gelenbevi"]["refuted"], s["qudama"]["refuted"], s["farabi_imkan"]["refuted"]) == (0, 4, 1359)
    for v in s.values():
        assert v["confirmed"] + v["refuted"] + v["clashing"] == v["productive"]
    rows = client.get("/api/audit/list", params={"school": "qudama", "kind": "refuted", "figure": 2}).json()
    assert rows["total"] == 3
    rows = client.get("/api/audit/list", params={"school": "farabi_imkan", "kind": "refuted"}).json()
    assert rows["total"] == 1359 and len(rows["rows"]) == 40
    assert client.post("/api/audit/mood", json={**MOOD, "school": "qudama"}).json()["verdict"] == "refuted"
    assert client.post("/api/audit/mood", json=MOOD).json()["verdict"] == "agree"
    assert client.post("/api/audit/mood", json={**MOOD, "minor_modality": "nope"}).status_code == 400


def test_global_search_finds_the_new_questions():
    hits = client.get("/api/search/global", params={"q": "devir", "limit": 50}).json()["results"]
    assert any(h["kind"] == "umur" and h["id"] == "dawr" for h in hits)


def test_responses_hold_no_personal_path():
    for url in ("/api/analytics", "/api/ml", "/api/audit", "/api/umur"):
        text = json.dumps(client.get(url).json())
        assert "Users" not in text and "/home/" not in text


@pytest.mark.parametrize("argv", [["umur"], ["umur", "dawr", "--lang", "en"], ["ask", "teselsül"], ["verify"]])
def test_cli(argv, capsys):
    assert cli.main(argv) == 0
    assert capsys.readouterr().out.strip()
