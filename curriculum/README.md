# ICSE Curriculum Dataset — RAG Training Structure

This directory contains the ICSE curriculum dataset restructured into a hierarchical format optimized for training a RAG (Retrieval-Augmented Generation) system and for producing educational media (storytelling videos, static videos, and audio narration).

## Hierarchy

```
curriculum/
└── <board>/              (e.g. icse)
    └── <grade>/          (e.g. class-6)
        ├── manifest.json                 ← top-level summary for the grade
        └── <subject>/                    (e.g. physics, mathematics, english)
            ├── manifest.json             ← subject-level summary
            ├── <chapter-slug>.json       ← chapter container (metadata + topic list)
            └── <chapter-slug>/
                ├── topic-01-<topic-slug>.json
                ├── topic-02-<topic-slug>.json
                └── ...
```

## Topic File Schema

Each topic JSON file contains **10 content fields**, organized as `N_field_name`:

| # | Field | Description |
|---|-------|-------------|
| 1 | `1_learning_objectives` | 3–5 measurable learning objectives for the topic |
| 2 | `2_textbook_explanation` | Formal, textbook-style explanation with definitions, formulas, examples |
| 3 | `3_simplified_explanation` | Child-friendly explanation in simple language with analogies |
| 4 | `4_storytelling_script` | **Production-ready brief** for a narrative/story video (scenes, dialogue, visual direction, music cues) |
| 5 | `5_static_video` | **Production-ready storyboard** for a slideshow-style video (frames, on-screen text, narration, animation) |
| 6 | `6_audio_narration` | **Production-ready audio brief** (full script, segments with tone/pace/emphasis cues, music cues, format specs) |
| 7 | `7_illustrations` | Production-ready illustration briefs (cover, diagrams, infographics with style, dimensions, elements) |
| 8 | `8_faqs` | Frequently asked questions with answers |
| 9 | `9_question_bank` | Questions by type (MCQ, True/False, Short Answer, Long Answer, Application) with difficulty & marks |
| 10 | `10_assessment_rubric` | Assessment criteria with weighted levels (Conceptual Understanding, Application, Analysis, Communication) |

### Metadata

Each topic file begins with a `metadata` block:

```json
{
  "board": "ICSE",
  "grade": 6,
  "subject": "physics",
  "subject_key": "physics",
  "chapter": "Matter",
  "topic": "Intermolecular Spacing",
  "sub_topic": "Scale of Molecular Distance",
  "topic_index": 1,
  "topic_id": "matter-intermolecular-spacing",
  "academic_year": "2026-27",
  "curriculum_version": "1.0"
}
```

## Media Production Fields (4, 5, 6)

These three fields are designed so you can produce the actual audio/video **later** using the embedded material. Each contains everything a producer needs:

### `4_storytelling_script`
- Scene-by-scene breakdown (setting, characters, dialogue, visual direction, duration, tone, background music)
- Full narration transcript (concatenated dialogue)
- Voice recommendations (pace, tone, emphasis)
- Production notes and assets-to-prepare checklist
- Estimated runtime and word count

### `5_static_video`
- Frame-by-frame storyboard (on-screen text, visual description, animation, duration, narration)
- Format recommendations (resolution, aspect ratio, font, color scheme)
- Full narration transcript
- Production notes and assets-to-prepare checklist

### `6_audio_narration`
- Full script broken into segments with timing cues
- Each segment: speaker, text, tone, pace, emphasis, duration
- Music cues (fade in/out timing, volume levels)
- Audio format specs (sample rate, bitrate, normalization)
- Voice cast description
- Production notes and assets-to-prepare checklist

## Usage

### For RAG Training
Index the topic JSON files. The hierarchical metadata (`board`, `grade`, `subject`, `chapter`, `topic`) enables precise filtering. The `2_textbook_explanation` and `3_simplified_explanation` fields are ideal for retrieval chunks.

### For Media Production
Use fields 4, 5, and 6 as briefs to produce:
- **Storytelling videos** → from `4_storytelling_script`
- **Static/slideshow videos** → from `5_static_video`
- **Audio narration** → from `6_audio_narration`

### Regeneration
Run the transformation script to rebuild:
```bash
python3 transform_to_curriculum.py <class_source_dir> <output_base_dir> <class_number>
```

Example:
```bash
python3 transform_to_curriculum.py class6 /opt/sandbox/workspace/icse-class6-datasets-main 6
```

## Class 6 Summary

| Subject | Chapters | Topics |
|---------|----------|--------|
| Physics | 6 | 28 |
| Chemistry | 5 | 60 |
| Biology | 5 | 26 |
| Mathematics | 22 | 23 |
| History & Civics | 8 | 9 |
| Geography | 6 | 6 |
| Computer Applications | 8 | 8 |
| General Knowledge | 8 | 8 |
| English | 8 | 8 |
| Hindi | 8 | 8 |
| Sanskrit | 8 | 8 |
| **Total** | **92** | **192** |

## License
Original ICSE curriculum content. See repository root for terms.
