# ICSE Curriculum Dataset — RAG Training Structure

This directory contains the ICSE curriculum dataset restructured into a hierarchical format optimized for training a RAG (Retrieval-Augmented Generation) system and for producing educational media (storytelling videos, static videos, and audio narration).

## Layout

**One file per subject per grade.** Each subject JSON file contains the full curriculum hierarchy inside it.

```
curriculum/
└── <board>/              (e.g. icse)
    └── <grade>/          (e.g. class-6)
        ├── manifest.json          ← summary for the whole grade
        ├── physics.json           ← ONE file = full Physics subject
        ├── chemistry.json
        ├── biology.json
        ├── mathematics.json
        ├── history_civics.json
        ├── geography.json
        ├── computer_applications.json
        ├── general_knowledge.json
        ├── english.json
        ├── hindi.json
        └── sanskrit.json
```

## Hierarchy Inside Each Subject File

```
Board → Grade → Subject → Chapter → Topic → 10 content fields
```

Each subject file has:
- `metadata` — board, grade, subject, academic year, total chapters
- `chapters` — array of chapters, each with:
  - `chapter_id`, `chapter_index`, `chapter` (title), `total_topics`
  - `topics` — array of topics, each with the 10 content fields below

## Topic Content Fields (the 10 leaves)

| # | Field | Description |
|---|-------|-------------|
| 1 | `1_learning_objectives` | 3–5 measurable learning objectives for the topic |
| 2 | `2_textbook_explanation` | Formal, textbook-style explanation with definitions, formulas, examples |
| 3 | `3_simplified_explanation` | Child-friendly explanation in simple language with analogies |
| 4 | `4_storytelling_script` | **Production-ready brief** for a narrative/story video (scenes, dialogue, visual direction, music cues, full narration transcript) |
| 5 | `5_static_video` | **Production-ready storyboard** for a slideshow-style video (frames, on-screen text, animation, narration) |
| 6 | `6_audio_narration` | **Production-ready audio brief** (full script, segments with tone/pace/emphasis cues, music cues, format specs) |
| 7 | `7_illustrations` | Production-ready illustration briefs (cover, diagrams, infographics with style, dimensions, elements) |
| 8 | `8_faqs` | Frequently asked questions with answers |
| 9 | `9_question_bank` | Questions by type (MCQ, True/False, Short Answer, Long Answer, Application) with difficulty & marks |
| 10 | `10_assessment_rubric` | Assessment criteria with weighted levels (Conceptual Understanding, Application, Analysis, Communication) |

### Example topic structure

```json
{
  "topic_id": "matter-intermolecular-spacing",
  "topic_index": 1,
  "topic": "Intermolecular Spacing",
  "sub_topic": "Scale of Molecular Distance",
  "1_learning_objectives": [ ... ],
  "2_textbook_explanation": "The average distance between molecules...",
  "3_simplified_explanation": "Let's understand this in simple words...",
  "4_storytelling_script": { "script_title": "...", "scenes": [ ... ], "full_narration_transcript": "..." },
  "5_static_video": { "video_title": "...", "frames": [ ... ], "full_narration_transcript": "..." },
  "6_audio_narration": { "audio_title": "...", "segments": [ ... ], "full_script": "..." },
  "7_illustrations": [ ... ],
  "8_faqs": [ ... ],
  "9_question_bank": { "questions": { ... } },
  "10_assessment_rubric": { "assessment_criteria": [ ... ] }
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
Load one subject file (e.g. `physics.json`), iterate `chapters → topics`. The metadata (`board`, `grade`, `subject`, `chapter`, `topic`) enables precise filtering. Fields `2_textbook_explanation` and `3_simplified_explanation` are ideal for retrieval chunks.

### For Media Production
Use fields 4, 5, and 6 as briefs to produce:
- **Storytelling videos** → from `4_storytelling_script`
- **Static/slideshow videos** → from `5_static_video`
- **Audio narration** → from `6_audio_narration`

### Regeneration
Run the transformation script to rebuild:
```bash
python3 transform_to_curriculum_v2.py <class_source_dir> <class_number> <output_base_dir>
```

Example:
```bash
python3 transform_to_curriculum_v2.py class6 6 /opt/sandbox/workspace/icse-class6-datasets-main
```

## Class 6 Summary

| Subject | Chapters | Topics | File |
|---------|----------|--------|------|
| Physics | 6 | 28 | `physics.json` |
| Chemistry | 5 | 60 | `chemistry.json` |
| Biology | 5 | 26 | `biology.json` |
| Mathematics | 22 | 23 | `mathematics.json` |
| History & Civics | 8 | 9 | `history_civics.json` |
| Geography | 6 | 6 | `geography.json` |
| Computer Applications | 8 | 8 | `computer_applications.json` |
| General Knowledge | 8 | 8 | `general_knowledge.json` |
| English | 8 | 8 | `english.json` |
| Hindi | 8 | 8 | `hindi.json` |
| Sanskrit | 8 | 8 | `sanskrit.json` |
| **Total** | **92** | **192** | **11 files** |

## License
Original ICSE curriculum content. See repository root for terms.
