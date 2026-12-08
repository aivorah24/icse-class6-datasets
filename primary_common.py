"""Compact builder for ICSE primary classes (1-5).

CISCE gives a curriculum framework for the primary years and ICSE schools use
publisher textbooks, so chapters follow the common ICSE primary sequence.
All content is original study material; no textbook text or exercises are reproduced.
"""
from dataset_common import chapter, write_dataset


def P(title, overview, d, qa, facts=(), act="", k=None):
    """One primary chapter: definitions, questions with answers, key facts and one activity."""
    et = []
    if act:
        et.append((title, "Learning activity",
                   f"Hands-on learning for '{title}': {act}",
                   list(d.keys())[:4], [], [], act))
    return chapter(title, overview, d=d, k=k, ex=qa, kf=facts, et=et)


def build(class_no, subjects):
    """subjects: {key: (subject_name, textbook, chapters)}"""
    for key, (name, book, chs) in subjects.items():
        write_dataset(class_no, key, name, book, chs)
