#!/usr/bin/env python3
"""
Shared writer for the ICSE (Class 6-10) and ISC (Class 11-12) datasets.

Every subject build script defines CHAPTERS (same chapter structure as the
existing Class 6-10 datasets) and calls write_dataset(...), which writes, in
class<N>/<subject_key>/:
  - <prefix>_class<N>_<subject_key>_complete.json
  - <prefix>_class<N>_<subject_key>_rag.csv           (granular rows)
  - <prefix>_class<N>_<subject_key>_enriched_rag.csv  (deep conceptual rows)
where <prefix> is "icse" for Class 6-10 and "isc" for Class 11-12.

Chapter structure (all keys optional except id and title):
  id, title, overview,
  definitions        {term: definition}
  key_concepts       {name: explanation}
  formulas           {name: formula}
  notable_figures    [str]
  important_events   [str]
  worked_examples    [{topic, question, answer}]
  exercises          [{question, answer, type?, marks?}]
  key_facts          [str]
  enriched_topics    [{topic, sub_topic, detailed_content, key_concepts[], formulas[], examples[], experiment}]

All content is original study material written to the official CISCE
syllabus and the chapter order of the commonly used textbooks; it does not
reproduce textbook text or textbook exercises.
"""
import csv
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEADERS = ["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"]


def _row(cid, title, sub_topic, content, key_concepts="", formulas="", examples="", experiment=""):
    return {
        "chapter": cid, "topic": title, "sub_topic": sub_topic, "detailed_content": content,
        "key_concepts": key_concepts, "formulas": formulas, "examples": examples, "experiment": experiment,
    }


def rag_rows(chapters):
    rows = []
    for ch in chapters:
        cid, title = ch["id"], ch["title"]
        if ch.get("overview"):
            rows.append(_row(cid, title, "Chapter Overview", ch["overview"]))
        for term, defn in ch.get("definitions", {}).items():
            rows.append(_row(cid, title, f"Definition: {term}", defn, key_concepts=term))
        for name, val in ch.get("key_concepts", {}).items():
            rows.append(_row(cid, title, f"Concept: {name.replace('_', ' ').title()}", val, key_concepts=name))
        for name, formula in ch.get("formulas", {}).items():
            rows.append(_row(cid, title, f"Formula: {name}", formula, key_concepts=name, formulas=formula))
        for fig in ch.get("notable_figures", []):
            rows.append(_row(cid, title, "Notable Figure", fig))
        for evt in ch.get("important_events", []):
            rows.append(_row(cid, title, "Important Event", evt))
        for we in ch.get("worked_examples", []):
            rows.append(_row(cid, title, f"Worked Example: {we.get('topic', '')}",
                             f"Q: {we['question']} A: {we['answer']}", key_concepts=we.get("topic", "")))
        for ex in ch.get("exercises", []):
            label = "Exercise" + (f" ({ex['type']})" if ex.get("type") else "")
            rows.append(_row(cid, title, label, f"Q: {ex['question']} A: {ex['answer']}"))
        for fact in ch.get("key_facts", []):
            rows.append(_row(cid, title, "Key Fact", fact))
    return rows


def enriched_rows(chapters):
    rows = []
    for ch in chapters:
        for et in ch.get("enriched_topics", []):
            rows.append(_row(
                ch["id"], ch["title"], f"{et.get('topic', '')} — {et.get('sub_topic', '')}".strip(" —"),
                et.get("detailed_content", ""),
                key_concepts="; ".join(et.get("key_concepts", [])),
                formulas="; ".join(et.get("formulas", [])),
                examples="; ".join(et.get("examples", [])),
                experiment=et.get("experiment", ""),
            ))
    return rows


def chapter(title, overview="", d=None, k=None, f=None, we=(), ex=(), kf=(), et=(), nf=(), ev=()):
    """Compact chapter builder; ids are assigned by number_chapters().
    we: [(topic, question, answer)]   ex: [(question, answer)] or [(question, answer, type)]
    et: [(topic, sub_topic, content, [key_concepts], [formulas], [examples], experiment)]"""
    c = {"title": title, "overview": overview, "definitions": dict(d or {}), "key_concepts": dict(k or {}),
         "formulas": dict(f or {}), "notable_figures": list(nf), "important_events": list(ev),
         "worked_examples": [{"topic": t, "question": q, "answer": a} for t, q, a in we],
         "exercises": [], "key_facts": list(kf), "enriched_topics": []}
    for e in ex:
        item = {"question": e[0], "answer": e[1]}
        if len(e) > 2:
            item["type"] = e[2]
        c["exercises"].append(item)
    for e in et:
        e = list(e) + [[], [], [], ""][: max(0, 7 - len(e))]
        c["enriched_topics"].append({"topic": e[0], "sub_topic": e[1], "detailed_content": e[2], "key_concepts": e[3],
                                     "formulas": e[4], "examples": e[5], "experiment": e[6]})
    return c


def number_chapters(chapters):
    out = []
    for i, c in enumerate(chapters, 1):
        out.append({"id": i, **c})
    return out


def check(chapters):
    """Basic consistency checks; raises on a malformed chapter."""
    ids = [c["id"] for c in chapters]
    assert ids == list(range(1, len(chapters) + 1)), f"chapter ids must be 1..n, got {ids}"
    for c in chapters:
        assert c.get("title"), f"chapter {c['id']} has no title"
        for ex in c.get("exercises", []) + c.get("worked_examples", []):
            assert ex.get("question") and ex.get("answer"), f"chapter {c['id']}: question/answer missing"


def write_dataset(class_no, subject_key, subject_name, textbook, chapters, description=None, board=None, academic_year="2026-27"):
    if chapters and "id" not in chapters[0]:
        chapters = number_chapters(chapters)
    check(chapters)
    board = board or ("ICSE" if class_no <= 10 else "ISC")
    prefix = "icse" if class_no <= 10 else "isc"
    out = ROOT / f"class{class_no}" / subject_key
    out.mkdir(parents=True, exist_ok=True)
    base = f"{prefix}_class{class_no}_{subject_key}"
    data = {
        "metadata": {
            "board": board,
            "class": class_no,
            "subject": subject_name,
            "textbook": textbook,
            "academic_year": academic_year,
            "data_type": "complete_chapter_content",
            "total_chapters": len(chapters),
            "description": description or (
                f"{board} Class {class_no} {subject_name} dataset following the CISCE syllabus: definitions, key concepts, "
                "formulas, worked examples, practice questions with answers, key facts and enriched topics for every chapter. "
                "Original study material; textbook text and exercises are not reproduced."),
            "enriched_topics_added": sum(len(c.get("enriched_topics", [])) for c in chapters),
            "enrichment_date": date.today().isoformat(),
        },
        "chapters": chapters,
    }
    with open(out / f"{base}_complete.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    rag = rag_rows(chapters)
    enr = enriched_rows(chapters)
    for name, rows in ((f"{base}_rag.csv", rag), (f"{base}_enriched_rag.csv", enr)):
        with open(out / name, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=HEADERS)
            w.writeheader()
            w.writerows(rows)
    questions = sum(len(c.get("exercises", [])) + len(c.get("worked_examples", [])) for c in chapters)
    print(f"{board} Class {class_no} {subject_name}: {len(chapters)} chapters, {questions} questions, "
          f"{len(rag)} RAG rows, {len(enr)} enriched rows -> {out.relative_to(ROOT)}")
    return out
