/**
 * Turns the class datasets (class<N>/<subject>/*_complete.json) into retrieval
 * chunks for the ICSE collection, shaped like the NCERT collection that CBSE
 * students use (aivorah_curriculum_chunks_v1): integer `grade`, plain
 * `subject`, `topic` = chapter title, `content_type`, `content` / `text`.
 *
 * Extra fields for ICSE:
 *   curriculum      always "ICSE" (Classes 1–12; the app stores ISC students as ICSE)
 *   programme       "ICSE" for Classes 1–10, "ISC" for 11–12
 *   subject_aliases the subject plus its umbrella names ("Physics", "Science"),
 *                   so a "Science" filter finds Physics, Chemistry and Biology
 *   question/answer on exercise and worked-example chunks (for quiz grounding)
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = path.resolve(__dirname, '..');
const DATASET_VERSION = 1;

const SUBJECTS = {
  mathematics: ['Mathematics', ['Maths', 'Math']],
  physics: ['Physics', ['Science']],
  chemistry: ['Chemistry', ['Science']],
  biology: ['Biology', ['Science']],
  science: ['Science', []],
  evs: ['EVS', ['Environmental Studies', 'Science']],
  english: ['English', ['English Language']],
  english_literature: ['English Literature', ['English']],
  hindi: ['Hindi', []],
  sanskrit: ['Sanskrit', []],
  history_civics: ['History & Civics', ['History and Civics', 'History', 'Civics', 'Social Science', 'Social Studies']],
  history: ['History', ['Social Science', 'Social Studies']],
  geography: ['Geography', ['Social Science', 'Social Studies']],
  political_science: ['Political Science', ['Civics', 'Social Science']],
  social_studies: ['Social Studies', ['Social Science']],
  computer: ['Computer', ['Computer Science', 'Computer Applications', 'Computers']],
  computer_applications: ['Computer Applications', ['Computer Science', 'Computer', 'Computers']],
  computer_science: ['Computer Science', ['Computer Applications', 'Computer', 'Computers']],
  general_knowledge: ['General Knowledge', ['GK']],
  accounts: ['Accounts', ['Accountancy', 'Commerce']],
  commerce: ['Commerce', ['Business Studies']],
  economics: ['Economics', ['Commerce']],
};

const STANDARD_KEYS = new Set([
  'id', 'title', 'subtitle', 'overview', 'definitions', 'key_concepts', 'formulas', 'notable_figures',
  'important_events', 'worked_examples', 'exercises', 'key_facts', 'enriched_topics',
]);
const DEF_GROUP = 4;
const MAX_CHARS = 1800;

const ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];

function uuidFrom(key) {
  const h = crypto.createHash('sha1').update(key).digest('hex');
  return `${h.slice(0, 8)}-${h.slice(8, 12)}-5${h.slice(13, 16)}-a${h.slice(17, 20)}-${h.slice(20, 32)}`;
}

const humanise = (k) => String(k).replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase());

// Any JSON value → readable text (nested dicts/lists from the older class datasets).
function toText(v, depth = 0) {
  if (v == null) return '';
  if (typeof v === 'string') return v.trim();
  if (typeof v === 'number' || typeof v === 'boolean') return String(v);
  if (Array.isArray(v)) {
    return v.map((x) => toText(x, depth + 1)).filter(Boolean).map((t) => (depth === 0 ? `- ${t}` : t)).join(depth === 0 ? '\n' : '; ');
  }
  return Object.entries(v)
    .map(([k, x]) => { const t = toText(x, depth + 1); return t ? `${humanise(k)}: ${t}` : ''; })
    .filter(Boolean).join(depth === 0 ? '\n' : '; ');
}

// Older datasets store some list fields as a single string or a dict.
function asList(v) {
  if (v == null || v === '') return [];
  if (Array.isArray(v)) return v;
  if (typeof v === 'object') return Object.entries(v).map(([k, x]) => `${k}: ${toText(x)}`);
  return [v];
}

function clip(s) {
  return s.length > MAX_CHARS ? `${s.slice(0, MAX_CHARS - 1)}…` : s;
}

function listDatasets(root = ROOT) {
  const out = [];
  for (const cls of fs.readdirSync(root)) {
    const m = cls.match(/^class(\d{1,2})$/);
    if (!m) continue;
    const grade = parseInt(m[1], 10);
    const classDir = path.join(root, cls);
    for (const key of fs.readdirSync(classDir)) {
      const dir = path.join(classDir, key);
      if (!fs.statSync(dir).isDirectory()) continue;
      for (const f of fs.readdirSync(dir)) {
        if (f.endsWith('_complete.json')) out.push({ grade, key, file: path.join(dir, f) });
      }
    }
  }
  return out.sort((a, b) => a.grade - b.grade || a.key.localeCompare(b.key));
}

function subjectInfo(key, metaSubject) {
  const [name, aliases] = SUBJECTS[key] || [metaSubject || humanise(key), []];
  const all = new Set([name, ...aliases]);
  if (metaSubject) all.add(metaSubject);
  return { subject: name, subject_aliases: [...all] };
}

/** Chunks (no vectors) for one dataset file. */
function chunksForDataset({ grade, key, file }, root = ROOT) {
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  const meta = data.metadata || data;
  const { subject, subject_aliases } = subjectInfo(key, meta.subject);
  const programme = grade <= 10 ? 'ICSE' : 'ISC';
  const source = path.relative(root, file).replace(/\\/g, '/');
  const chunks = [];

  for (const ch of data.chapters || []) {
    const chapterNo = Number(ch.id) || chunks.length + 1;
    const title = String(ch.title || `Chapter ${chapterNo}`).trim();
    const heading = `${subject} — Class ${grade} (${programme}) — Chapter ${chapterNo}: ${title}`;
    let seq = 0;
    const add = (contentType, body, extra = {}) => {
      const content = clip(String(body || '').trim());
      if (!content) return;
      const id = uuidFrom(`${source}|${chapterNo}|${contentType}|${seq++}`);
      chunks.push({
        id,
        text: `${heading}\n${content}`,
        payload: {
          curriculum: 'ICSE',
          programme,
          board: 'CISCE',
          grade,
          grade_label: `Grade ${grade}`,
          class_label: `Class ${ROMAN[grade] || grade}`,
          subject,
          subject_aliases,
          subject_key: key,
          topic: title,
          unit: title,
          chapter_no: chapterNo,
          content_type: contentType,
          content,
          text: `${heading}\n${content}`,
          key_terms: extra.key_terms || [],
          ...(extra.question ? { question: extra.question, answer: extra.answer } : {}),
          ...(extra.sub_topic ? { sub_topic: extra.sub_topic } : {}),
          source,
          textbook: meta.textbook || '',
          content_origin: 'original_study_material',
          dataset_version: DATASET_VERSION,
        },
      });
    };

    // Overview: what the chapter covers, plus the terms it defines.
    const defs = Object.entries(ch.definitions || {});
    const overview = [ch.subtitle, ch.overview].filter(Boolean).join('. ');
    const terms = defs.map(([t]) => t);
    if (overview || terms.length) {
      add('overview', [overview, terms.length ? `Key terms: ${terms.join(', ')}.` : ''].filter(Boolean).join('\n'), { key_terms: terms.slice(0, 20) });
    }
    for (let i = 0; i < defs.length; i += DEF_GROUP) {
      const group = defs.slice(i, i + DEF_GROUP);
      add('definition', group.map(([t, d]) => `${t}: ${toText(d)}`).join('\n'), { key_terms: group.map(([t]) => t) });
    }
    for (const [name, val] of Object.entries(ch.key_concepts || {})) {
      add('explanation', `${humanise(name)}: ${toText(val)}`, { key_terms: [humanise(name)], sub_topic: humanise(name) });
    }
    const formulas = Object.entries(ch.formulas || {});
    if (formulas.length) add('formula', `Formulas:\n${formulas.map(([n, f]) => `${n}: ${toText(f)}`).join('\n')}`, { key_terms: formulas.map(([n]) => n) });
    for (const we of asList(ch.worked_examples)) {
      if (typeof we === 'string') { add('worked_example', we); continue; }
      const q = toText(we.question); const a = toText(we.answer);
      add('worked_example', `${we.topic ? `${we.topic}\n` : ''}Question: ${q}\nSolution: ${a}`, { question: q, answer: a, sub_topic: we.topic });
    }
    for (const ex of asList(ch.exercises)) {
      if (typeof ex === 'string') { add('exercise', ex); continue; }
      const q = toText(ex.question); const a = toText(ex.answer);
      add('exercise', `Question: ${q}\nAnswer: ${a}`, { question: q, answer: a });
    }
    const facts = [
      ...asList(ch.key_facts).map(toText),
      ...asList(ch.notable_figures).map((x) => `Notable figure — ${toText(x)}`),
      ...asList(ch.important_events).map((x) => `Event — ${toText(x)}`),
    ].filter(Boolean);
    if (facts.length) add('key_facts', facts.map((f) => `- ${f}`).join('\n'));
    for (const et of asList(ch.enriched_topics).filter((x) => x && typeof x === "object")) {
      const body = [
        [et.topic, et.sub_topic].filter(Boolean).join(' — '),
        toText(et.detailed_content || et.detaileddetailed_content),
        asList(et.key_concepts).length ? `Key concepts: ${toText(asList(et.key_concepts), 1)}` : '',
        asList(et.formulas).length ? `Formulas: ${toText(asList(et.formulas), 1)}` : '',
        asList(et.examples).length ? `Examples: ${toText(asList(et.examples), 1)}` : '',
        et.experiment ? `Activity/experiment: ${toText(et.experiment)}` : '',
      ].filter(Boolean).join('\n');
      add('explanation', body, { sub_topic: et.sub_topic || et.topic, key_terms: asList(et.key_concepts).map(toText).slice(0, 10) });
    }
    // Older datasets carry extra topic-specific blocks (e.g. "lever_classes").
    for (const [k, v] of Object.entries(ch)) {
      if (STANDARD_KEYS.has(k) || k.startsWith('total_')) continue;
      add('explanation', `${humanise(k)}:\n${toText(v)}`, { key_terms: [humanise(k)], sub_topic: humanise(k) });
    }
  }
  return chunks;
}

function buildAllChunks(root = ROOT) {
  return listDatasets(root).flatMap((d) => chunksForDataset(d, root));
}

module.exports = { buildAllChunks, chunksForDataset, listDatasets, subjectInfo, toText, uuidFrom, SUBJECTS, DATASET_VERSION };
