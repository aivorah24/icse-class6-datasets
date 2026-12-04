#!/usr/bin/env python3
"""
ICSE Class 6 Datasets - Demonstration Script
Loads and displays all subject datasets from this repository.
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
    """Load the complete JSON dataset for a subject."""
    path = REPO_ROOT / subject / f"icse_class6_{subject}_complete.json"
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_csv(subject, csv_type="rag"):
    """Load a RAG CSV file for a subject."""
    path = REPO_ROOT / subject / f"icse_class6_{subject}_{csv_type}.csv"
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def demo_subject(subject):
    """Show a summary of a single subject dataset."""
    print(f"\n{'='*70}")
    print(f" SUBJECT: {subject.replace('_', ' ').title()}")
    print(f"{'='*70}")

    data = load_json(subject)
    meta = data["metadata"]
    print(f" Textbook: {meta['textbook']}")
    print(f" Academic Year: {meta['academic_year']}")
    print(f" Total Chapters: {meta['total_chapters']}")
    print(f" Enriched Topics Added: {meta['enriched_topics_added']}")
    print(f" Data Type: {meta['data_type']}")

    # Show chapters
    print(f"\n Chapters:")
    for ch in data["chapters"]:
        extra = ""
        if "definitions" in ch:
            extra += f" ({len(ch['definitions'])} definitions)"
        if "enriched_topics" in ch:
            extra += f", {len(ch['enriched_topics'])} enriched topics"
        print(f"   {ch['id']}. {ch['title']}{extra}")

    # Show CSV stats
    rag_rows = load_csv(subject, "rag")
    enrich_rows = load_csv(subject, "enriched_rag")
    print(f"\n RAG CSV rows: {len(rag_rows)}")
    print(f" Enriched RAG CSV rows: {len(enrich_rows)}")

    # Sample one RAG row
    if rag_rows:
        sample = rag_rows[0]
        print(f"\n Sample RAG entry:")
        print(f"   Chapter: {sample['chapter']} | Topic: {sample['topic']} | Sub-topic: {sample['sub_topic']}")
        content = sample['detailed_content']
        if len(content) > 150:
            content = content[:150] + "..."
        print(f"   Content: {content}")


def demo_search(subject, keyword):
    """Search for a keyword across a subject's dataset."""
    print(f"\n{'='*70}")
    print(f" SEARCH: '{keyword}' in {subject.replace('_', ' ').title()}")
    print(f"{'='*70}")

    data = load_json(subject)
    matches = []

    for ch in data["chapters"]:
        # Search definitions
        if isinstance(ch.get("definitions"), dict):
            for term, defn in ch.get("definitions", {}).items():
                if keyword.lower() in term.lower() or keyword.lower() in defn.lower():
                    matches.append(f"  [Ch {ch['id']}] Definition: {term} — {defn[:120]}...")
        # Search key facts
        for fact in ch.get("key_facts", []):
            if isinstance(fact, str) and keyword.lower() in fact.lower():
                matches.append(f"  [Ch {ch['id']}] Fact: {fact[:120]}...")
            elif isinstance(fact, dict):
                if keyword.lower() in str(fact).lower():
                    matches.append(f"  [Ch {ch['id']}] Fact: {str(fact)[:120]}...")
        # Search enriched topics
        for et in ch.get("enriched_topics", []):
            if keyword.lower() in json.dumps(et, ensure_ascii=False).lower():
                topic_name = et.get("topic", "unknown")
                matches.append(f"  [Ch {ch['id']}] Enriched Topic: {topic_name}")

    if matches:
        print(f" Found {len(matches)} match(es):")
        for m in matches[:10]:
            print(m)
        if len(matches) > 10:
            print(f"  ... and {len(matches) - 10} more")
    else:
        print(" No matches found.")


def main():
    print("="*70)
    print(" ICSE CLASS 6 RAG DATASETS - DEMONSTRATION")
    print("="*70)

    # Overview of all subjects
    print("\n Available subjects and their datasets:")
    for subject in SUBJECTS:
        data = load_json(subject)
        meta = data["metadata"]
        rag_rows = load_csv(subject, "rag")
        enrich_rows = load_csv(subject, "enriched_rag")
        print(f"   • {subject.replace('_', ' ').title():25s} "
              f"{meta['total_chapters']:2d} chapters, "
              f"{len(rag_rows):5d} RAG rows, "
              f"{len(enrich_rows):5d} enriched rows")

    # Demo detailed view of Physics
    demo_subject("physics")

    # Demo search example
    demo_search("physics", "molecule")
    demo_search("mathematics", "algebra")

    print("\n" + "="*70)
    print(" DEMONSTRATION COMPLETE")
    print("="*70)
    print("\n Usage:")
    print("   python demo.py                      # Full demonstration")
    print("   python demo.py list                 # List all subjects")
    print("   python demo.py show physics         # Show a subject in detail")
    print("   python demo.py search physics force # Search a keyword")
    print()


if __name__ == "__main__":
    import sys
    args = sys.argv[1:]

    if not args:
        main()
    elif args[0] == "list":
        print("\n Available subjects:")
        for s in SUBJECTS:
            print(f"   • {s}")
    elif args[0] == "show" and len(args) > 1:
        demo_subject(args[1])
    elif args[0] == "search" and len(args) > 2:
        demo_search(args[1], args[2])
    else:
        main()
