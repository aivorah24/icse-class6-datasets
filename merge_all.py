#!/usr/bin/env python3
"""
Merge all ICSE Class 6 subject datasets into one consolidated "class6" dataset.
Creates:
  - class6/icse_class6_complete.json   (merged JSON)
  - class6/icse_class6_rag.csv          (merged RAG CSV)
  - class6/icse_class6_enriched_rag.csv (merged enriched RAG CSV)
"""

import json
import csv
import os
from pathlib import Path

REPO_ROOT = Path(__file__).parent

SUBJECTS = [
    "physics", "chemistry", "biology", "mathematics",
    "history_civics", "geography", "computer_applications",
    "general_knowledge", "english", "hindi", "sanskrit"
]


def load_json(subject):
    path = REPO_ROOT / subject / f"icse_class6_{subject}_complete.json"
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_csv(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def merge():
    out_dir = REPO_ROOT / "class6"
    out_dir.mkdir(exist_ok=True)

    # ---- Merge JSON ----
    merged_metadata = {
        "board": "ICSE",
        "class": 6,
        "subject": "ALL",
        "textbook": "ICSE Class 6 Complete (All Subjects)",
        "academic_year": "2026-27",
        "data_type": "complete_chapter_content_merged",
        "total_chapters": 0,
        "description": "Merged chapter-level content across all ICSE Class 6 subjects for unified RAG system",
        "subjects_included": [],
        "enriched_topics_added": 0,
        "enrichment_date": "2026-12-03"
    }

    all_chapters = []
    total_enriched = 0
    subject_summaries = []

    for subject in SUBJECTS:
        data = load_json(subject)
        meta = data["metadata"]
        subj_chapters = data["chapters"]

        # Tag each chapter with subject info
        for ch in subj_chapters:
            ch["subject"] = subject.replace("_", " ").title()
            ch["subject_key"] = subject
            enriched_count = len(ch.get("enriched_topics", []))
            total_enriched += enriched_count

        all_chapters.extend(subj_chapters)
        merged_metadata["total_chapters"] += len(subj_chapters)
        merged_metadata["subjects_included"].append(subject)
        merged_metadata["enriched_topics_added"] += meta.get("enriched_topics_added", 0)

        subject_summaries.append({
            "subject": subject,
            "subject_display": subject.replace("_", " ").title(),
            "chapters": len(subj_chapters),
            "enriched_topics": meta.get("enriched_topics_added", 0),
            "textbook": meta["textbook"]
        })

    merged_metadata["subject_summaries"] = subject_summaries

    merged_json = {
        "metadata": merged_metadata,
        "chapters": all_chapters
    }

    json_path = out_dir / "icse_class6_complete.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(merged_json, f, indent=2, ensure_ascii=False)
    print(f"Created: {json_path} ({len(all_chapters)} chapters)")

    # ---- Merge RAG CSV ----
    rag_headers = ["chapter", "topic", "sub_topic", "detailed_content",
                   "key_concepts", "formulas", "examples", "experiment"]
    merged_rag = []
    for subject in SUBJECTS:
        rows = load_csv(out_dir.parent / subject / f"icse_class6_{subject}_rag.csv")
        for row in rows:
            row["subject"] = subject.replace("_", " ").title()
            row["subject_key"] = subject
        merged_rag.extend(rows)

    rag_csv_path = out_dir / "icse_class6_rag.csv"
    with open(rag_csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rag_headers + ["subject", "subject_key"])
        writer.writeheader()
        writer.writerows(merged_rag)
    print(f"Created: {rag_csv_path} ({len(merged_rag)} rows)")

    # ---- Merge Enriched RAG CSV ----
    merged_enriched = []
    for subject in SUBJECTS:
        rows = load_csv(out_dir.parent / subject / f"icse_class6_{subject}_enriched_rag.csv")
        for row in rows:
            row["subject"] = subject.replace("_", " ").title()
            row["subject_key"] = subject
        merged_enriched.extend(rows)

    enriched_csv_path = out_dir / "icse_class6_enriched_rag.csv"
    with open(enriched_csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rag_headers + ["subject", "subject_key"])
        writer.writeheader()
        writer.writerows(merged_enriched)
    print(f"Created: {enriched_csv_path} ({len(merged_enriched)} rows)")

    # ---- Summary ----
    print("\n" + "="*60)
    print(" MERGE COMPLETE - class6 dataset")
    print("="*60)
    print(f" Subjects merged: {len(SUBJECTS)}")
    print(f" Total chapters:  {merged_metadata['total_chapters']}")
    print(f" Total enriched topics: {total_enriched}")
    print(f" RAG rows:        {len(merged_rag)}")
    print(f" Enriched rows:   {len(merged_enriched)}")
    print("\n Files created in class6/ folder:")
    for fn in ["icse_class6_complete.json", "icse_class6_rag.csv", "icse_class6_enriched_rag.csv"]:
        p = out_dir / fn
        size = p.stat().st_size
        print(f"   • {fn}  ({size:,} bytes)")
    print()


if __name__ == "__main__":
    merge()
