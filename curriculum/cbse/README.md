# CBSE — Class 6 RAG datasets

Hierarchy: Curriculum → Board (CBSE) → Grade (Class 6) → Subject → Chapter → Topic.
Each topic has learning objectives, textbook explanation, simplified explanation,
storytelling script, static video outline, audio narration script, illustrations,
FAQs, question bank and assessment rubric. The format is the same as `class-6/english.json`.

| File | Textbook (NCERT, NCF-SE 2023) | Chapters | Topics |
|---|---|---|---|
| `class-6/english.json` | Poorvi | 16 | 28 |
| `class-6/mathematics.json` | Ganita Prakash | 10 | 20 |
| `class-6/science.json` | Curiosity | 12 | 23 |
| `class-6/social_science.json` | Exploring Society: India and Beyond | 14 | 16 |
| `class-6/hindi.json` | मल्हार | 13 | 13 |
| `class-6/sanskrit.json` | दीपकम् | 15 | 15 |

`class-6/manifest.json` lists the subjects with their counts.

## How the non-English files are made

`english.json` was written in full. The other subjects keep token cost low:
`seeds/<subject>.py` holds only the facts each topic needs (objectives, key points,
a simple explanation, a story hook, key terms and question items). Then
`build_class6.py` expands every seed into the full topic format:

```
python -I -X utf8 curriculum/cbse/build_class6.py            # all subjects
python -I -X utf8 curriculum/cbse/build_class6.py science    # one subject
```

To improve a topic, edit its seed and rebuild; don't hand-edit the JSON.

Topic fields by subject:
- Hindi and Sanskrit have the same extra fields as English: `word_meanings`, `themes`, `grammar_points`, `moral`. Their explanations are written in Hindi.
- Mathematics, Science and Social Science have `key_terms`, `key_points` and `real_life_connection` instead.

## Known limits

- The storytelling, video and audio scripts are built from templates around each topic's own facts. They are briefs to work from when recording, not finished scripts.
- Chapter lists follow the 2024 NCERT Class 6 books. Check the Sanskrit (दीपकम्) chapter titles and the Rahim dohe against the printed book before publishing.
- Not covered yet: Kriti (Arts), Khel Yatra (Physical Education) and Kaushal Bodh (Vocational Education).
