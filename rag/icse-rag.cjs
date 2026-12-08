#!/usr/bin/env node
/**
 * ICSE/ISC retrieval collection builder.
 *
 *   node icse-rag.cjs build                      chunk every dataset → out/chunks.jsonl, print counts
 *   node icse-rag.cjs embed                      embed chunks locally → out/vectors.f32 (cached by text hash)
 *   node icse-rag.cjs search "question" [--grade 10] [--subject Physics] [--limit 5] [--qdrant]
 *                                                search the local vectors (default) or the live collection
 *   node icse-rag.cjs index --qdrant [--recreate] upload to Qdrant (needs QDRANT_URL + QDRANT_API_KEY)
 *
 * Model: Xenova/all-MiniLM-L6-v2, mean pooling, normalised — the exact settings
 * aivorah-ai-coach-service uses for queries, so the services can search this
 * collection with their existing query vectors. Writes only to ICSE_COLLECTION.
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { buildAllChunks } = require('./chunker.cjs');

const ICSE_COLLECTION = 'icse';
const PROTECTED = ['aivorah_curriculum_chunks_v1', 'aivorah_curriculum_vault_v1', 'aivorah_curriculum', 'ai_mentor_content', 'cisce_curriculum_v1', 'school_quizzes'];
const MODEL = 'Xenova/all-MiniLM-L6-v2';
const DIM = 384;
const OUT = path.join(__dirname, 'out');
const KEYWORD_INDEXES = ['curriculum', 'programme', 'subject', 'subject_aliases', 'subject_key', 'topic', 'content_type', 'source'];

const args = process.argv.slice(2);
const cmd = args[0];
const flag = (k) => args.includes(k);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };

if (PROTECTED.includes(ICSE_COLLECTION)) throw new Error('refusing to write to a protected collection');

let pipe;
async function embedder() {
  if (!pipe) {
    const { pipeline } = await import('@xenova/transformers');
    pipe = await pipeline('feature-extraction', MODEL);
  }
  return pipe;
}
async function embed(texts) {
  const p = await embedder();
  const out = await p(texts, { pooling: 'mean', normalize: true });
  const flat = Array.from(out.data);
  return texts.map((_, i) => flat.slice(i * DIM, (i + 1) * DIM));
}

const hashOf = (t) => crypto.createHash('sha1').update(t).digest('hex');

function writeChunks() {
  const chunks = buildAllChunks();
  const ids = new Set();
  for (const c of chunks) {
    if (ids.has(c.id)) throw new Error(`duplicate chunk id ${c.id} (${c.payload.source})`);
    ids.add(c.id);
  }
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, 'chunks.jsonl'), chunks.map((c) => JSON.stringify(c)).join('\n'));
  return chunks;
}

function readChunks() {
  const f = path.join(OUT, 'chunks.jsonl');
  if (!fs.existsSync(f)) return writeChunks();
  return fs.readFileSync(f, 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l));
}

function stats(chunks) {
  const by = (k) => chunks.reduce((m, c) => ((m[c.payload[k]] = (m[c.payload[k]] || 0) + 1), m), {});
  console.log(`${chunks.length} chunks`);
  console.log('by grade:', by('grade'));
  console.log('by content_type:', by('content_type'));
  console.log('subjects:', Object.keys(by('subject')).sort().join(', '));
}

// Vector cache: out/vectors.f32 (Float32, DIM per row) + out/vectors.json (text hashes, row order).
function loadCache() {
  const idx = path.join(OUT, 'vectors.json');
  const bin = path.join(OUT, 'vectors.f32');
  if (!fs.existsSync(idx) || !fs.existsSync(bin)) return new Map();
  const hashes = JSON.parse(fs.readFileSync(idx, 'utf8'));
  const buf = fs.readFileSync(bin);
  const all = new Float32Array(buf.buffer, buf.byteOffset, buf.byteLength / 4);
  const m = new Map();
  hashes.forEach((h, i) => m.set(h, Array.from(all.subarray(i * DIM, (i + 1) * DIM))));
  return m;
}

async function embedAll(chunks) {
  const cache = loadCache();
  const todo = chunks.filter((c) => !cache.has(hashOf(c.text)));
  console.log(`${chunks.length} chunks, ${chunks.length - todo.length} cached, embedding ${todo.length}`);
  const t0 = Date.now();
  for (let i = 0; i < todo.length; i += 32) {
    const batch = todo.slice(i, i + 32);
    const vecs = await embed(batch.map((c) => c.text));
    batch.forEach((c, j) => cache.set(hashOf(c.text), vecs[j]));
    if ((i / 32) % 20 === 0) console.log(`  ${Math.min(i + 32, todo.length)}/${todo.length} (${Math.round((Date.now() - t0) / 1000)}s)`);
  }
  const hashes = chunks.map((c) => hashOf(c.text));
  const arr = new Float32Array(hashes.length * DIM);
  hashes.forEach((h, i) => arr.set(cache.get(h), i * DIM));
  fs.writeFileSync(path.join(OUT, 'vectors.f32'), Buffer.from(arr.buffer));
  fs.writeFileSync(path.join(OUT, 'vectors.json'), JSON.stringify(hashes));
  return chunks.map((c, i) => ({ ...c, vector: Array.from(arr.subarray(i * DIM, (i + 1) * DIM)) }));
}

function matches(c, { grade, subject }) {
  if (grade && c.payload.grade !== grade) return false;
  if (subject && !c.payload.subject_aliases.includes(subject)) return false;
  return true;
}

async function search(question, { grade, subject, limit, useQdrant }) {
  const [qv] = await embed([question]);
  if (useQdrant) {
    const client = qdrantClient();
    const must = [{ key: 'curriculum', match: { value: 'ICSE' } }];
    if (grade) must.push({ key: 'grade', match: { value: grade } });
    if (subject) must.push({ key: 'subject_aliases', match: { value: subject } });
    const res = await client.query(ICSE_COLLECTION, { query: qv, limit, filter: { must }, with_payload: true });
    return res.points.map((p) => ({ score: p.score, payload: p.payload }));
  }
  const chunks = readChunks();
  const cache = loadCache();
  return chunks
    .filter((c) => matches(c, { grade, subject }) && cache.has(hashOf(c.text)))
    .map((c) => { const v = cache.get(hashOf(c.text)); let s = 0; for (let i = 0; i < DIM; i++) s += v[i] * qv[i]; return { score: s, payload: c.payload }; })
    .sort((a, b) => b.score - a.score)
    .slice(0, limit);
}

// QDRANT_URL / QDRANT_API_KEY can come from rag/.env (git-ignored) or the environment.
function loadEnv() {
  const f = path.join(__dirname, '.env');
  if (!fs.existsSync(f)) return;
  for (const line of fs.readFileSync(f, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z_]+)\s*=\s*(.*?)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
}

function qdrantClient() {
  loadEnv();
  if (!process.env.QDRANT_URL || !process.env.QDRANT_API_KEY) throw new Error('Set QDRANT_URL and QDRANT_API_KEY');
  const { QdrantClient } = require('@qdrant/js-client-rest');
  return new QdrantClient({ url: process.env.QDRANT_URL, apiKey: process.env.QDRANT_API_KEY, checkCompatibility: false });
}

async function index({ recreate }) {
  const client = qdrantClient();
  const chunks = await embedAll(writeChunks());
  const { collections } = await client.getCollections();
  const exists = collections.some((c) => c.name === ICSE_COLLECTION);
  if (exists && recreate) { await client.deleteCollection(ICSE_COLLECTION); console.log('deleted', ICSE_COLLECTION); }
  if (!exists || recreate) {
    await client.createCollection(ICSE_COLLECTION, { vectors: { size: DIM, distance: 'Cosine' } });
    for (const f of KEYWORD_INDEXES) await client.createPayloadIndex(ICSE_COLLECTION, { field_name: f, field_schema: 'keyword', wait: true });
    await client.createPayloadIndex(ICSE_COLLECTION, { field_name: 'grade', field_schema: 'integer', wait: true });
    console.log('created', ICSE_COLLECTION);
  }
  const now = new Date().toISOString();
  for (let i = 0; i < chunks.length; i += 128) {
    const points = chunks.slice(i, i + 128).map((c) => ({ id: c.id, vector: c.vector, payload: { ...c.payload, embedding_model: MODEL, ingested_at: now } }));
    await client.upsert(ICSE_COLLECTION, { points, wait: true });
    if ((i / 128) % 20 === 0) console.log(`  upserted ${Math.min(i + 128, chunks.length)}/${chunks.length}`);
  }
  // Remove points from earlier runs whose chunk no longer exists.
  const keep = new Set(chunks.map((c) => c.id));
  const stale = [];
  let offset;
  do {
    const res = await client.scroll(ICSE_COLLECTION, { limit: 1000, offset, with_payload: false, with_vector: false });
    for (const p of res.points) if (!keep.has(p.id)) stale.push(p.id);
    offset = res.next_page_offset;
  } while (offset);
  if (stale.length) await client.delete(ICSE_COLLECTION, { points: stale, wait: true });
  const info = await client.getCollection(ICSE_COLLECTION);
  console.log(`done: ${info.points_count} points in ${ICSE_COLLECTION} (${stale.length} stale removed)`);
}

(async () => {
  if (cmd === 'build') stats(writeChunks());
  else if (cmd === 'embed') { const c = await embedAll(readChunks()); console.log(`embedded ${c.length} chunks → out/vectors.f32`); }
  else if (cmd === 'search') {
    const q = args[1];
    if (!q) throw new Error('usage: search "question" [--grade N] [--subject S]');
    const res = await search(q, { grade: opt('--grade') ? parseInt(opt('--grade'), 10) : null, subject: opt('--subject'), limit: parseInt(opt('--limit', '5'), 10), useQdrant: flag('--qdrant') });
    for (const r of res) console.log(`${r.score.toFixed(3)}  [Class ${r.payload.grade} ${r.payload.subject} · ${r.payload.topic} · ${r.payload.content_type}]\n       ${r.payload.content.replace(/\s+/g, ' ').slice(0, 160)}`);
  } else if (cmd === 'index') {
    if (!flag('--qdrant')) throw new Error('index writes to Qdrant; pass --qdrant to confirm');
    await index({ recreate: flag('--recreate') });
  } else {
    console.log(fs.readFileSync(__filename, 'utf8').split('\n').slice(2, 12).join('\n'));
  }
})().catch((e) => { console.error(e.message || e); process.exit(1); });

module.exports = { ICSE_COLLECTION, PROTECTED };
