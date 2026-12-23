# -*- coding: utf-8 -*-
"""iarab_prompt.py — (v372-LLM) ONE definition of the iʿrāb-line model's prompt, shared by the dataset (iarab_sft.py), the training and
generation script (iarab_train.py, the Colab notebook) and the evaluator (iarab_eval.py), so the three can never drift.

Task A (iʿrāb line): the sentence as the author wrote it, the target word marked ⟦…⟧ and named again, optionally the engines' analysis of
that word as JSON → the authored iʿrāb line, in the house style.
Task B (rule explanation): a course rule id + its matn / example sentence + the language → the course's explanation (en or tr).
No third-party dependency: this file is imported by plain python3 here and on Colab.
"""
import json

SYSTEM_A = "أعرب الكلمة المعلمة بـ⟦ ⟧ وحدها على طريقة كتب المدرسة."   # short and bare: 22 tokens (the vowelled wording cost 142 on every row)
SYSTEM_B = ("You explain a rule of the madrasa grammar course to a student, in the course's own words and length. "
            "Answer in the language asked for. Explain the rule; do not add rulings the matn does not state.")
WINDOW = 12          # a sentence longer than 2·WINDOW+1 words is cut to the target's neighbourhood (±12: mean 111 tokens; ±24 cost 131)
ENGINE_KEYS = ("kind", "pk", "tense", "form", "voice", "lemma", "root", "claim", "rule")


def sentence_text(words, i, window=WINDOW):
    """words: [{full, punct?, qb?, qa?}] → the sentence with words[i] marked ⟦…⟧ (cut to ±window words, «…» at a cut)"""
    a, b = 0, len(words)
    if len(words) > 2 * window + 1:
        a, b = max(0, i - window), min(len(words), i + window + 1)
    out = []
    for j in range(a, b):
        w = words[j]; s = w.get("full", "")
        if j == i: s = "⟦" + s + "⟧"
        if w.get("qb"): s = "«" + s
        if w.get("qa"): s = s + "»"
        if w.get("punct"): s = s + w["punct"]
        out.append(s)
    return ("… " if a > 0 else "") + " ".join(out) + (" …" if b < len(words) else "")


def engine_json(e):
    if not e: return ""
    d = {k: e[k] for k in ENGINE_KEYS if e.get(k) not in (None, "", [])}
    return json.dumps(d, ensure_ascii=False, separators=(",", ":"))


def messages_a(row, with_engine=False):
    """→ [system, user] for an iʿrāb-line row ({words, i, word, engine?})"""
    u = "الجملة: " + sentence_text(row["words"], row["i"]) + "\nالكلمة: " + row["word"]
    if with_engine and row.get("engine"):
        u += "\nتحليل الآلة: " + engine_json(row["engine"])
    return [{"role": "system", "content": SYSTEM_A}, {"role": "user", "content": u}]


LANG = {"en": "English", "tr": "Türkçe"}


def messages_b(row):
    """→ [system, user] for a rule row ({rule, example, lang})"""
    u = "Rule: %s\nMatn / example: %s\nExplain in: %s" % (row["rule"], row["example"], LANG[row["lang"]])
    return [{"role": "system", "content": SYSTEM_B}, {"role": "user", "content": u}]


# ── (v376-LLM) the educational tasks: tools/llm/edu_sft.py writes the user text into the row; the system line is here, one per task ──
SYSTEM_EDU = {
    "why": "You teach Arabic grammar in a madrasa. Say why the marked word ends as it does: its role, the rule, what governs it, the sign. Answer in the language asked for.",
    "hint": "You teach Arabic grammar in a madrasa. Give the student a hint for the marked word. Do NOT name its role, its state or its sign. Answer in the language asked for.",
    "fix": "You teach Arabic grammar in a madrasa. One ending in the sentence may be wrong. Name the wrong word, write it right and say why; or say that there is no mistake. Answer in the language asked for.",
    "ask": "You teach Arabic grammar in a madrasa. Answer the student's question as the course does. Answer in the language asked for.",
    "ex": "You write exercises for a madrasa course of Arabic grammar. The facts are given; add none. Answer in the language asked for, in the form asked for.",
    "ladder": "You write hints for a madrasa course of Arabic grammar. The facts are given; add none, and never give the answer away. Answer in the language asked for, in the form asked for.",
    "book": "أعرب الكلمة المعلمة بـ⟦ ⟧ بعبارة كتب الإعراب القديمة.",
}


def messages(row, with_engine=False):
    t = row.get("task")
    if t in SYSTEM_EDU: return [{"role": "system", "content": SYSTEM_EDU[t]}, {"role": "user", "content": row["user"]}]
    return messages_b(row) if t == "rule" else messages_a(row, with_engine)


def target(row):
    return row["output"]
