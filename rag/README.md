# ICSE RAG collection

Builds the Qdrant collection **`icse`** from the class datasets in this repo. It gives ICSE and ISC students their own textbook-style retrieval collection, the same way CBSE students use the NCERT collection `aivorah_curriculum_chunks_v1`.

| | CBSE (existing) | ICSE (this) |
|---|---|---|
| Collection | `aivorah_curriculum_chunks_v1` | `icse` |
| `curriculum` | `NCERT` | `ICSE` (all of Classes 1–12; `programme` is `ICSE` or `ISC`) |
| `grade` | integer | integer |
| Model | `Xenova/all-MiniLM-L6-v2`, 384-d, cosine | same |
| Subject filter | `subject` | `subject_aliases` ("Science" also finds Physics, Chemistry, Biology) |

## Chunks

Each chapter becomes:
- an overview chunk;
- definition groups (4 per chunk);
- one chunk per key concept and per enriched topic;
- a formulas chunk and a key-facts chunk;
- one chunk per worked example and per exercise, with `question` and `answer` in the payload for quiz grounding.

Main payload fields:
- `curriculum`, `programme`, `board`
- `grade`, `grade_label`, `class_label`
- `subject`, `subject_aliases`, `subject_key`
- `topic` (the chapter title), `chapter_no`, `content_type`
- `content`, `text`, `key_terms`
- `source` (the dataset file), `textbook`, `content_origin`, `dataset_version`

Point ids are derived from the source file, chapter, content type and position, so re-running the build updates the same points.

## Commands

```
cd rag
npm install
node icse-rag.cjs build                  # chunk all datasets → out/chunks.jsonl and print counts
node icse-rag.cjs embed                  # embed locally → out/vectors.f32 (only new or changed text is re-embedded)
node icse-rag.cjs search "what is refraction" --grade 10 --subject Physics
node icse-rag.cjs index --qdrant         # upload (needs QDRANT_URL and QDRANT_API_KEY)
npm test                                 # chunker tests
```

`index` writes only to `icse` and refuses to touch the other collections. It creates the payload indexes, upserts in batches, and removes points whose chunk no longer exists. Take a Qdrant snapshot first if the cluster is close to its limits (see `aivorah-handover/01-overview/architecture/QDRANT_COLLECTIONS.md`).

## Services that read it

`aivorah-ai-coach-service`, `aivorah-assignments-service`, `aivorah-teacher-dashboard-service` and `aivorah-leaderboard-service` route ICSE and ISC to this collection in `resolveCollection()`. If it has nothing for a grade, `searchGrounding()` falls back to the older ICSE outline in `ai_mentor_content`.
