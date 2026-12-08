"""Build the CBSE Class 6 RAG files from short topic seeds.

Each subject's seed file (seeds/<subject>.py) holds only the facts a topic
needs: objectives, key points, a simple explanation, a story hook, key terms
and the question items. This script expands every seed into the same topic
format as class-6/english.json (textbook explanation, storytelling script,
static video outline, audio narration script, illustrations, FAQs, question
bank, assessment rubric), so new subjects cost a fraction of the tokens.

Run:  python -I -X utf8 curriculum/cbse/build_class6.py
"""
import importlib.util
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "class-6"
SUBJECTS = ["mathematics", "science", "social_science", "hindi", "sanskrit"]

# ---------------------------------------------------------------- wording ----
EN = dict(
    intro="'{ch}' is Chapter {n} of the NCERT Class 6 {subj} textbook '{book}' (NCF-SE 2023). This part, '{t}', covers the following ideas.",
    terms="Key terms: {x}.",
    activity="Try this: {x}",
    scene=["As the story unfolds, we learn: {x}", "Next, we find out: {x}", "Then it becomes clear: {x}", "Finally, we see: {x}"],
    transition="Our explorers now want to find out more about {t}.",
    cliff="Can you work this out before the next lesson? {x}",
    welcome="Welcome! Today we are learning about {t}, from the chapter '{ch}'.",
    remember="Remember these points.",
    think="Here is something to think about: {x}",
    title_slide="Title card '{t}' over a bright classroom scene: {x}",
    point_slide="Labelled illustration explaining: {x}",
    check_slide="Quick Check",
    check_visual="Question card with four answer options",
    summary_slide="Summary",
    summary_visual="Recap board listing the key terms with small icons",
    term_q="What does the term '{x}' mean?",
    faq_term="What is meant by '{x}'?",
    ill_scene="Scene illustration: {x}",
    ill_diagram="Labelled diagram showing: {x}",
    ill_map="Concept map linking: {x}",
    voice="Clear, friendly teacher voice; slow down on key terms",
    sfx="Soft classroom ambience",
    music="Light, upbeat instrumental",
    fade="Fade between slides",
    tone="friendly, curious, encouraging",
    true="True", false="False",
)
HI = dict(
    intro="'{ch}' एनसीईआरटी कक्षा 6 की {subj} पाठ्यपुस्तक '{book}' (एनसीएफ-एसई 2023) का पाठ {n} है। इस भाग '{t}' में ये मुख्य बातें हैं।",
    terms="मुख्य शब्द: {x}।",
    activity="गतिविधि: {x}",
    scene=["कहानी आगे बढ़ती है और हम जानते हैं कि {x}", "फिर पता चलता है कि {x}", "तब समझ आता है कि {x}", "अंत में हम देखते हैं कि {x}"],
    transition="अब हमारे साथी '{t}' के बारे में और जानना चाहते हैं।",
    cliff="अगली कक्षा से पहले सोचिए: {x}",
    welcome="नमस्ते! आज हम '{ch}' पाठ से '{t}' के बारे में पढ़ेंगे।",
    remember="ये बातें याद रखिए।",
    think="सोचिए: {x}",
    title_slide="'{t}' शीर्षक कार्ड, पृष्ठभूमि में दृश्य: {x}",
    point_slide="चित्र सहित व्याख्या: {x}",
    check_slide="जाँचिए",
    check_visual="चार विकल्पों वाला प्रश्न कार्ड",
    summary_slide="सारांश",
    summary_visual="मुख्य शब्दों की सूची, छोटे चित्रों के साथ",
    term_q="'{x}' का अर्थ क्या है?",
    faq_term="'{x}' से क्या तात्पर्य है?",
    ill_scene="दृश्य चित्र: {x}",
    ill_diagram="नामांकित चित्र: {x}",
    ill_map="शब्द-जाल: {x}",
    voice="स्पष्ट, स्नेहपूर्ण शिक्षक स्वर; मुख्य शब्दों पर रुककर बोलें",
    sfx="हल्का कक्षा-वातावरण",
    music="हल्का भारतीय वाद्य संगीत (बाँसुरी या सितार)",
    fade="स्लाइडों के बीच फ़ेड",
    tone="स्नेहपूर्ण, जिज्ञासु, उत्साहवर्धक",
    true="सत्य", false="असत्य",
)

RUBRICS = {
    "stem": [("Conceptual Understanding", "Explains the idea correctly"),
             ("Problem Solving", "Chooses and applies a correct method"),
             ("Reasoning", "Justifies each step or claim"),
             ("Vocabulary", "Uses subject terms accurately"),
             ("Application", "Connects the idea to real life")],
    "social": [("Knowledge", "Recalls facts, places and terms accurately"),
               ("Understanding", "Explains causes, links and ideas"),
               ("Use of Sources", "Reads maps, timelines and sources"),
               ("Critical Thinking", "Compares, questions and reasons"),
               ("Expression", "Writes clear, organised answers")],
    "language": [("बोध", "पाठ की विषय-वस्तु को समझता है"),
                 ("शब्द-भंडार", "नए शब्दों का सही प्रयोग करता है"),
                 ("व्याकरण", "व्याकरण के नियम सही लागू करता है"),
                 ("चिंतन", "भाव और संदेश पर विचार करता है"),
                 ("अभिव्यक्ति", "अपने शब्दों में स्पष्ट लिखता/बोलता है")],
}


def clip(s, n=110):
    s = s.strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def load_seed(name):
    spec = importlib.util.spec_from_file_location(f"seed_{name}", HERE / "seeds" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build_topic(S, W, ch, n, tid, s, rng):
    t, pts, terms = s["t"], s["p"], s["k"]
    term_list = list(terms.items())
    fill = dict(ch=ch["title"], n=n, subj=S.get("name_local", S["name"]), book=S["textbook"], t=t)

    textbook = " ".join([W["intro"].format(**fill), *pts,
                         W["terms"].format(x="; ".join(f"{a} — {b}" for a, b in term_list)),
                         W["activity"].format(x=s["a"])])

    scenes = [W["scene"][i].format(x=p) for i, p in enumerate(pts[-4:])]  # first point is usually the chapter intro
    scenes += [""] * (5 - len(scenes))
    story = dict(narrator_opening=s["h"], **{f"scene_{i+1}": sc for i, sc in enumerate(scenes)},
                 narrator_transition=W["transition"].format(t=t),
                 cliffhanger=W["cliff"].format(x=s["l"][0]),
                 tone=W["tone"], estimated_duration_seconds=30 * (2 + sum(1 for x in scenes if x)))

    slides = [dict(title=f"{ch['title']} — {t}", visual_description=W["title_slide"].format(t=t, x=s["h"]),
                   text_on_screen=t)]
    for p in pts[:5]:
        slides.append(dict(title=clip(p, 48), visual_description=W["point_slide"].format(x=p),
                           text_on_screen=clip(p)))
    mq = s["m"][0]
    slides.append(dict(title=W["check_slide"], visual_description=W["check_visual"],
                       text_on_screen=mq[0]))
    slides.append(dict(title=W["summary_slide"], visual_description=W["summary_visual"],
                       text_on_screen=" • ".join(a for a, _ in term_list)))
    slides = [dict(slide_number=i + 1, **x) for i, x in enumerate(slides)]
    video = dict(slides=slides, background_music_suggestion=W["music"], transition_style=W["fade"],
                 estimated_duration_seconds=25 * len(slides))

    audio_txt = " ".join([W["welcome"].format(**fill), s["s"], W["remember"], *pts[:3],
                          W["think"].format(x=s["q"][0][0])])
    audio = dict(script=audio_txt, voice_direction=W["voice"], background_sfx=W["sfx"],
                 estimated_duration_seconds=max(45, round(len(audio_txt.split()) / 2.2)))

    style = S["art_style"]
    ills = [dict(description=W["ill_scene"].format(x=s["h"]), style=style, elements=s.get("e") or [a for a, _ in term_list[:4]]),
            dict(description=W["ill_diagram"].format(x=pts[1] if len(pts) > 1 else pts[0]), style=style, elements=[a for a, _ in term_list[:4]]),
            dict(description=W["ill_map"].format(x=", ".join(a for a, _ in term_list)), style=style, elements=[a for a, _ in term_list])]
    ills = [dict(id=f"{tid}-I{i+1:02d}", **x) for i, x in enumerate(ills)]

    faqs = [dict(question=q, answer=a) for q, a in s["q"]]
    faqs += [dict(question=W["faq_term"].format(x=a), answer=b) for a, b in term_list[:3]]
    faqs.append(dict(question=s["l"][0], answer=s["l"][1]))

    qb = []
    for i, (q, ans, *wrong) in enumerate(s["m"]):
        opts = [ans, *wrong]
        rng.shuffle(opts)
        qb.append(dict(type="MCQ", question=q, options=opts, correct_answer=ans,
                       difficulty="easy" if i < 2 else "medium"))
    for stmt, val in s["f"]:
        qb.append(dict(type="True/False", question=stmt, options=[W["true"], W["false"]],
                       correct_answer=W["true"] if val else W["false"], difficulty="easy"))
    for q, a in s["q"]:
        qb.append(dict(type="Short Answer", question=q, expected_answer=a, difficulty="medium"))
    qb.append(dict(type="Long Answer", question=s["l"][0], expected_answer=s["l"][1], difficulty="hard"))
    a0, b0 = term_list[0]
    qb.append(dict(type="Vocabulary", question=W["term_q"].format(x=a0), expected_answer=b0, difficulty="easy"))
    qb = [dict(id=f"{tid}-Q{i+1:02d}", **q) for i, q in enumerate(qb)]

    crit = RUBRICS[S["kind"]]
    rubric = dict(criteria=[dict(name=a, description=b, points=20) for a, b in crit],
                  total_points=100, passing_score=60)

    topic = dict(id=tid, title=t, learning_objectives=s["o"], textbook_explanation=textbook,
                 simplified_explanation=s["s"], storytelling_script=story, static_video_outline=video,
                 audio_narration_script=audio, illustrations=ills, faqs=faqs, question_bank=qb,
                 assessment_rubric=rubric)
    if S["kind"] == "language":   # same extra fields as english.json
        topic.update(word_meanings=[dict(word=a, meaning=b) for a, b in term_list],
                     themes=s.get("th", []), grammar_points=s.get("g", []), moral=s.get("mo", ""))
    else:
        topic.update(key_terms=[dict(term=a, meaning=b) for a, b in term_list],
                     key_points=pts, real_life_connection=s["a"])
    return topic


def build_subject(name):
    mod = load_seed(name)
    S, W = mod.SUBJECT, (HI if mod.SUBJECT["lang"] == "hi" else EN)
    rng = random.Random(name)
    units, chapters = [], []
    for n, ch in enumerate(mod.CHAPTERS, 1):
        cid = f"C{n:02d}"
        unit = next((u for u in units if u["name"] == ch["unit"]), None)
        if unit is None:
            unit = dict(id=f"U{len(units)+1}", name=ch["unit"], chapters=[])
            units.append(unit)
        unit["chapters"].append(cid)
        topics = [build_topic(S, W, ch, n, f"{cid}-T{i+1:02d}", s, rng) for i, s in enumerate(ch["topics"])]
        chapters.append(dict(id=cid, unit_id=unit["id"], unit_name=ch["unit"], title=ch["title"],
                             type=ch["type"], **({"author": ch["author"]} if ch.get("author") else {}),
                             source=f"NCERT {S['textbook']} Grade 6", topics=topics))
    fields = list(chapters[0]["topics"][0].keys())
    n_topics = sum(len(c["topics"]) for c in chapters)
    data = dict(curriculum=dict(
        name=f"CBSE Class 6 {S['name']} RAG Training Dataset",
        version="1.0-SEEDED",
        description=(f"RAG training dataset for the CBSE Class 6 {S['name']} textbook '{S['textbook']}' "
                     f"(NCERT, NCF-SE 2023). Covers all {len(chapters)} chapters with storytelling scripts, "
                     "static video outlines and audio narration scripts per topic. Built from compact topic "
                     "seeds by curriculum/cbse/build_class6.py."),
        board=dict(name="CBSE", full_name="Central Board of Secondary Education",
                   grade=dict(name="Class 6", stage="Middle Stage", framework="NCF-SE 2023",
                              subject=dict(name=S["name"], textbook=S["textbook"], textbook_full=S["textbook_full"],
                                           language=S["lang"], total_units=len(units),
                                           total_chapters=len(chapters), units=units))),
        metadata=dict(total_chapters=len(chapters), total_topics=n_topics,
                      content_types=sorted({c["type"] for c in chapters}), fields_per_topic=fields)),
        chapters=chapters)
    return data


def check(name, d):
    errs = []
    for c in d["chapters"]:
        for t in c["topics"]:
            for k, v in t.items():
                if v in ("", [], {}) and k not in ("grammar_points", "themes", "moral"):
                    errs.append(f"{t['id']} empty {k}")
            for q in t["question_bank"]:
                if q["type"] == "MCQ" and (len(set(q["options"])) != 4 or q["correct_answer"] not in q["options"]):
                    errs.append(f"{q['id']} bad MCQ options")
            if len(t["learning_objectives"]) < 3 or len(t["key_points"] if "key_points" in t else t["word_meanings"]) < 3:
                errs.append(f"{t['id']} too few objectives/points")
    return errs


def main():
    OUT.mkdir(exist_ok=True)
    only = sys.argv[1:] or SUBJECTS
    manifest_path = OUT / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf8")) if manifest_path.exists() else \
        dict(board="CBSE", grade=6, framework="NCF-SE 2023", subjects={})
    bad = False
    for name in only:
        d = build_subject(name)
        errs = check(name, d)
        if errs:
            bad = True
            print(name, "PROBLEMS:", *errs[:20], sep="\n  ")
            continue
        (OUT / f"{name}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf8")
        md = d["curriculum"]["metadata"]
        sub = d["curriculum"]["board"]["grade"]["subject"]
        manifest["subjects"][name] = dict(display=sub["name"], textbook=sub["textbook"],
                                          chapters=md["total_chapters"], topics=md["total_topics"],
                                          file=f"{name}.json")
        print(f"{name}: {md['total_chapters']} chapters, {md['total_topics']} topics")
    eng = json.loads((OUT / "english.json").read_text(encoding="utf8"))["curriculum"]
    manifest["subjects"]["english"] = dict(display="English", textbook="Poorvi",
                                           chapters=eng["metadata"]["total_chapters"],
                                           topics=eng["metadata"]["total_topics"], file="english.json")
    manifest["subjects"] = dict(sorted(manifest["subjects"].items()))
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf8")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
