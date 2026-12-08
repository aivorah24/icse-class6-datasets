const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { buildAllChunks, chunksForDataset, listDatasets, toText } = require('../chunker.cjs');

function fixture() {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'icse-rag-'));
  const dir = path.join(root, 'class11', 'physics');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'isc_class11_physics_complete.json'), JSON.stringify({
    metadata: { subject: 'Physics', textbook: 'Test book' },
    chapters: [{
      id: 1, title: 'Waves', overview: 'Wave motion.',
      definitions: { Wave: 'A disturbance.', Node: 'Zero displacement point.' },
      key_concepts: { doppler: 'Apparent frequency changes.' },
      formulas: { 'Wave speed': 'v = fλ' },
      worked_examples: [{ topic: 'Beats', question: '256 and 260 Hz?', answer: '4 beats' }, 'Plain string example'],
      exercises: [{ question: 'Is sound longitudinal?', answer: 'Yes.' }],
      key_facts: ['Sound needs a medium.'],
      enriched_topics: [{ topic: 'Waves', sub_topic: 'Music', detailed_content: 'Strings vibrate.', key_concepts: 'harmonics', formulas: [], examples: [], experiment: '' }],
      lever_classes: { first: 'fulcrum in middle' },
      total_exercises: 1,
    }],
  }));
  return root;
}

test('chunks every section with NCERT-style payload fields', () => {
  const root = fixture();
  const [ds] = listDatasets(root);
  assert.deepStrictEqual({ grade: ds.grade, key: ds.key }, { grade: 11, key: 'physics' });
  const chunks = chunksForDataset(ds, root);
  const types = chunks.map((c) => c.payload.content_type);
  assert.deepStrictEqual(types, ['overview', 'definition', 'explanation', 'formula', 'worked_example', 'worked_example', 'exercise', 'key_facts', 'explanation', 'explanation']);
  const p = chunks[0].payload;
  assert.strictEqual(p.curriculum, 'ICSE');
  assert.strictEqual(p.programme, 'ISC');
  assert.strictEqual(p.grade, 11);
  assert.strictEqual(p.subject, 'Physics');
  assert.ok(p.subject_aliases.includes('Science'));
  assert.strictEqual(p.topic, 'Waves');
  assert.ok(chunks[0].text.startsWith('Physics — Class 11 (ISC) — Chapter 1: Waves'));
  const ex = chunks.find((c) => c.payload.content_type === 'exercise').payload;
  assert.deepStrictEqual([ex.question, ex.answer], ['Is sound longitudinal?', 'Yes.']);
  assert.ok(!types.includes(undefined));
});

test('ids are stable and unique', () => {
  const root = fixture();
  const a = buildAllChunks(root).map((c) => c.id);
  const b = buildAllChunks(root).map((c) => c.id);
  assert.deepStrictEqual(a, b);
  assert.strictEqual(new Set(a).size, a.length);
});

test('toText flattens nested structures', () => {
  assert.strictEqual(toText({ a_b: ['x', 'y'] }), 'A B: x; y');
});
