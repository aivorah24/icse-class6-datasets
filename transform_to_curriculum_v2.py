#!/usr/bin/env python3
"""
Rebuild the ICSE curriculum dataset as ONE file per subject per class.

Output layout:
  curriculum/<board>/<grade>/<subject>.json

Each subject file contains the full hierarchy:
  Board → Grade → Subject → Chapter → Topic → 10 content fields
"""

import json
import re
import sys
from pathlib import Path

BOARD = "ICSE"


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def chapter_subject_phrase(subject_key: str) -> str:
    mapping = {
        "physics": "Physics", "chemistry": "Chemistry", "biology": "Biology",
        "mathematics": "Mathematics", "history_civics": "History & Civics",
        "geography": "Geography", "computer_applications": "Computer Applications",
        "general_knowledge": "General Knowledge", "english": "English",
        "hindi": "Hindi", "sanskrit": "Sanskrit",
    }
    return mapping.get(subject_key, subject_key.title())


def build_learning_objectives(topic: dict, subject_key: str) -> list:
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    objectives = []
    if concepts:
        objectives.append(
            f"Explain the concept of {concepts[0]} and its significance in {chapter_subject_phrase(subject_key).lower()}."
        )
    objectives.append("Define the key terms introduced in this topic and use them correctly in context.")
    if topic.get("examples"):
        objectives.append("Apply the principles learned to solve problems and analyze real-world examples.")
    else:
        objectives.append("Apply the principles learned to analyze real-world situations and examples.")
    if len(concepts) > 1:
        objectives.append("Compare and contrast related concepts to understand their relationships and differences.")
    if subject_key in ("physics", "chemistry", "biology") and topic.get("experiment"):
        objectives.append("Perform and interpret simple experiments that demonstrate the concepts covered.")
    return objectives[:5]


def build_textbook_explanation(topic: dict) -> str:
    detailed = topic.get("detailed_content", "")
    definitions = topic.get("definitions", {})
    defs_text = ""
    if isinstance(definitions, dict):
        for term, desc in list(definitions.items())[:4]:
            if isinstance(desc, str):
                defs_text += f"\n\n**{term}**: {desc}"
    formulas = topic.get("formulas", [])
    formula_text = ""
    if isinstance(formulas, list) and formulas:
        formula_text = "\n\n**Key Formulas**:" + "".join(f"\n- {f}" for f in formulas)
    elif isinstance(formulas, str) and formulas:
        formula_text = f"\n\n**Key Formulas**: {formulas}"
    examples = topic.get("examples", [])
    ex_text = ""
    if isinstance(examples, list) and examples:
        ex_text = "\n\n**Examples**:" + "".join(f"\n- {e}" for e in examples[:4])
    explanation = detailed.strip()
    if explanation and not explanation.endswith("."):
        explanation += "."
    return f"{explanation}{defs_text}{formula_text}{ex_text}"


def build_simplified_explanation(topic: dict, subject_key: str) -> str:
    detailed = topic.get("detailed_content", "")
    sentences = re.split(r"(?<=[.!?])\s+", detailed)
    simplified = []
    for s in sentences:
        s = s.strip()
        if not s:
            continue
        if len(s) > 150:
            parts = s.split(", ")
            s = parts[0] + "."
            if len(parts) > 1:
                simplified.append(s)
                s = " ".join(parts[1:]) + "."
        simplified.append(s)
    intro = "Let's understand this in simple words:\n\n"
    body = " ".join(simplified[:6])
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, list) and concepts:
        analogy = f"\n\n**Think of it like this**: Just like everyday things around us, "
        analogy += f"the idea of '{concepts[0]}' helps us understand how {chapter_subject_phrase(subject_key).lower()} works."
    else:
        analogy = ""
    return intro + body + analogy


def build_storytelling_script(topic: dict, chapter_title: str, subject_key: str) -> dict:
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    examples = topic.get("examples", [])
    experiment = topic.get("experiment", "")

    narrative_intro = (
        f"Once upon a time, in a world where {chapter_subject_phrase(subject_key).lower()} comes alive, "
        f"there lived a curious young explorer named [NARRATOR/CHARACTER]. "
        f"Today, our explorer discovers the fascinating world of {concepts[0] if concepts else chapter_title}..."
    )

    scenes = [
        {
            "scene_number": 1, "scene_title": "The Curious Beginning",
            "setting": "A bright, welcoming classroom or outdoor setting that feels friendly and safe for young learners.",
            "characters": ["Narrator (warm, friendly voice)", "Curious Kid (optional, age 10-12)"],
            "dialogue": narrative_intro,
            "visual_direction": "Open with an animated title card. Show the narrator in a colorful, engaging environment. Use bright colors and friendly animations.",
            "duration_seconds": 30, "tone": "Wonder and curiosity",
            "background_music": "Light, playful instrumental — soft piano or music box quality"
        },
        {
            "scene_number": 2, "scene_title": "Discovering the Concept",
            "setting": "A magical learning space where concepts come to life visually.",
            "characters": ["Narrator"],
            "dialogue": f"Did you know? {detailed[:200] if detailed else f'Let us learn about {concepts[0] if concepts else chapter_title}.'} Let me tell you more...",
            "visual_direction": "Animate the key concept with simple, clear graphics. Use metaphors kids can relate to. Highlight key terms with on-screen text.",
            "duration_seconds": 45, "tone": "Informative and engaging",
            "background_music": "Continue light background, slightly more upbeat"
        },
        {
            "scene_number": 3, "scene_title": "Seeing It in Real Life",
            "setting": "Real-world scenarios relevant to the topic.",
            "characters": ["Narrator"],
            "dialogue": f"Now, let's see where we can find this in our daily lives. "
                       + (f"For instance, " + "; for example, ".join(str(e) for e in examples[:2]) + "." if examples else " This concept appears all around us in everyday life."),
            "visual_direction": "Show relatable real-world examples with illustrations or short live-action clips. Use split-screen to compare.",
            "duration_seconds": 40, "tone": "Relatable and practical",
            "background_music": "Warm, reassuring melody"
        },
    ]
    if experiment:
        scenes.append({
            "scene_number": len(scenes) + 1, "scene_title": "Let's Try It Ourselves",
            "setting": "A safe home or lab setting with simple materials.",
            "characters": ["Narrator", "Demonstrator (hands visible)"],
            "dialogue": f"Here's a fun experiment you can try! {experiment}",
            "visual_direction": "Step-by-step demonstration with clear close-ups of materials and actions. Add safety reminders on screen.",
            "duration_seconds": 60, "tone": "Exciting and hands-on",
            "background_music": "Upbeat, encouraging tune"
        })
    scenes.append({
        "scene_number": len(scenes) + 1, "scene_title": "What We Learned Today",
        "setting": "Return to the opening setting, now filled with visual summaries.",
        "characters": ["Narrator"],
        "dialogue": f"Wow! Today we discovered the amazing world of {concepts[0] if concepts else chapter_title}. "
                    f"Remember, {chapter_subject_phrase(subject_key).lower()} is all around us, waiting to be explored. "
                    f"See you in the next adventure!",
        "visual_direction": "Recap key points with animated summary cards. End with a friendly sign-off and a preview of the next topic.",
        "duration_seconds": 25, "tone": "Encouraging and warm",
        "background_music": "Gentle, uplifting conclusion melody"
    })

    full_narration = " ".join(s["dialogue"] for s in scenes)
    return {
        "script_title": f"The Story of {chapter_title}",
        "target_audience": "ICSE Class 6 students (ages 11-12)",
        "estimated_total_duration_seconds": sum(s["duration_seconds"] for s in scenes),
        "estimated_word_count": len(full_narration.split()),
        "narration_style": "Friendly, warm, conversational — like a knowledgeable older sibling or favorite teacher",
        "voice_recommendations": {
            "narrator": "Clear, warm, engaging voice. Moderate pace (130-150 words per minute). Emphasize key terms.",
            "optional_character": "Younger, energetic voice if a child character is included."
        },
        "full_narration_transcript": full_narration,
        "scenes": scenes,
        "production_notes": [
            "Keep total runtime between 3-5 minutes for optimal student attention.",
            "Use consistent character designs and color palette throughout the series.",
            "Add subtitles/captions for accessibility and reinforcement.",
            "Include a 2-second pause between scenes for visual transitions.",
            "Ensure all scientific/technical terms are pronounced clearly and correctly."
        ],
        "assets_to_prepare": [
            "Animated title card", "Character illustrations (narrator + optional kid)",
            "Concept graphics for each key term", "Real-world example illustrations",
            "Experiment demonstration footage or animation", "Summary/recap cards",
            "Background music tracks (5 mood variations)"
        ]
    }


def build_static_video(topic: dict, chapter_title: str, subject_key: str) -> dict:
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        definitions = list(definitions.items())[:5]
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    frames = [
        {
            "frame_number": 1, "slide_type": "title",
            "on_screen_text": f"{chapter_title}\nICSE Class 6 — {chapter_subject_phrase(subject_key)}",
            "visual_description": "Vibrant title slide with the chapter name prominently displayed. Include the ICSE Class 6 logo/branding. Use a background illustration relevant to the subject.",
            "animation": "Title fades in, then subtitle slides up from bottom.",
            "duration_seconds": 5,
            "narration": f"Welcome! In this video, we will learn about {chapter_title}."
        },
        {
            "frame_number": 2, "slide_type": "objectives",
            "on_screen_text": "What We Will Learn Today:\n" + "\n".join(f"• {c}" for c in concepts[:4]),
            "visual_description": "Clean slide listing the key concepts as bullet points. Each bullet appears with a small icon.",
            "animation": "Bullets appear one by one with a gentle pop.",
            "duration_seconds": 8,
            "narration": f"Today we'll explore: {', '.join(concepts[:4])}."
        },
    ]
    fn = 3
    for term, desc in definitions:
        frames.append({
            "frame_number": fn, "slide_type": "concept",
            "on_screen_text": f"{term}:\n{desc}",
            "visual_description": f"Slide with the term '{term}' as a heading. Below, the definition in clear, large text. Include a relevant illustration or diagram on one side.",
            "animation": "Term heading slides in from left, definition fades in, illustration grows from center.",
            "duration_seconds": 12,
            "narration": f"{term}. {desc}"
        })
        fn += 1
    if examples:
        frames.append({
            "frame_number": fn, "slide_type": "examples",
            "on_screen_text": "Real-World Examples:\n" + "\n".join(f"• {e}" for e in examples[:3]),
            "visual_description": "Slide showing real-world examples with small images or icons next to each.",
            "animation": "Each example appears with its icon in sequence.",
            "duration_seconds": 10,
            "narration": "Here are some real-world examples: " + "; ".join(str(e) for e in examples[:3]) + "."
        })
        fn += 1
    if experiment:
        frames.append({
            "frame_number": fn, "slide_type": "experiment",
            "on_screen_text": f"Try This Experiment!\n{experiment}",
            "visual_description": "Step-by-step experiment slide. Show materials needed and steps with numbered illustrations.",
            "animation": "Steps appear sequentially with checkmark animations.",
            "duration_seconds": 15,
            "narration": f"Here's a fun experiment: {experiment}"
        })
        fn += 1
    frames.append({
        "frame_number": fn, "slide_type": "summary",
        "on_screen_text": f"Key Takeaways from {chapter_title}:\n" + "\n".join(f"• {c}" for c in concepts[:4]),
        "visual_description": "Recap slide with all key concepts and a summary graphic. Include a 'Well Done!' message.",
        "animation": "Concepts appear as a checklist being ticked off.",
        "duration_seconds": 8,
        "narration": f"Let's recap: {', '.join(concepts[:4])}. Great job learning about {chapter_title}!"
    })

    full_narration = " ".join(f["narration"] for f in frames)
    return {
        "video_title": f"Static Video: {chapter_title}",
        "video_type": "Static slideshow video with narration",
        "target_audience": "ICSE Class 6 students (ages 11-12)",
        "total_frames": len(frames),
        "estimated_total_duration_seconds": sum(f["duration_seconds"] for f in frames),
        "estimated_word_count": len(full_narration.split()),
        "format_recommendations": {
            "resolution": "1920x1080 (Full HD) or 1080x1920 (vertical for mobile)",
            "aspect_ratio": "16:9 (landscape) or 9:16 (vertical)",
            "font": "Clear, child-friendly font (e.g., Comic Sans, Nunito, or Poppins)",
            "font_size": "Minimum 24pt for body, 48pt+ for headings",
            "color_scheme": "Bright, high-contrast colors. Avoid visual clutter.",
            "file_format": "MP4 (H.264 codec)"
        },
        "voice_recommendations": {
            "style": "Clear, friendly, moderate pace (130-150 wpm)",
            "tone": "Enthusiastic and encouraging",
            "pronunciation": "Emphasize technical terms clearly"
        },
        "full_narration_transcript": full_narration,
        "frames": frames,
        "production_notes": [
            "Maintain consistent slide template throughout the video series.",
            "Use smooth transitions between frames (fade or slide, not flashy).",
            "Ensure text is readable on small screens (mobile-first design).",
            "Add progress indicator (e.g., 'Slide 3 of 8').",
            "Include end screen with 'Next Topic' preview and subscribe/call-to-action."
        ],
        "assets_to_prepare": [
            "Slide template (master design)", "Subject-specific background illustrations",
            "Concept diagrams and icons", "Real-world example images",
            "Experiment step illustrations", "Background music (optional, low volume)",
            "End screen template"
        ]
    }


def build_audio_narration(topic: dict, chapter_title: str, subject_key: str) -> dict:
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        definitions = list(definitions.items())
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]

    segments = [
        {
            "segment": 1, "cue": "[MUSIC FADE IN — light, playful]", "speaker": "Narrator",
            "text": f"Hello, young learners! Welcome back to our {chapter_subject_phrase(subject_key).lower()} adventure. "
                    f"I'm so excited to explore something amazing with you today.",
            "tone": "Warm, welcoming, energetic", "pace": "Moderate, with a smile in the voice",
            "emphasis": "Stress 'excited' and 'amazing'", "duration_seconds": 10
        },
        {
            "segment": 2, "cue": "[MUSIC FADE OUT]", "speaker": "Narrator",
            "text": f"Today, we're diving into a very important topic: {chapter_title}. "
                    f"Are you ready? Let's begin!",
            "tone": "Building anticipation", "pace": "Slightly faster, enthusiastic",
            "emphasis": f"Stress the topic name '{chapter_title}'", "duration_seconds": 8
        },
    ]
    sn = 3
    for term, desc in definitions[:4]:
        segments.append({
            "segment": sn, "cue": "[PAUSE 1 second]", "speaker": "Narrator",
            "text": f"First, let's understand what we mean by {term}. {desc}",
            "tone": "Clear, instructional", "pace": "Slower for technical terms",
            "emphasis": f"Stress '{term}' — say it clearly and let it ring", "duration_seconds": 12
        })
        sn += 1
    if examples:
        segments.append({
            "segment": sn, "cue": "[MUSIC — very soft, under narration]", "speaker": "Narrator",
            "text": "Now, let's see this in action. " + " ".join(str(e) + "." for e in examples[:2]),
            "tone": "Conversational, relatable", "pace": "Natural, like telling a story",
            "emphasis": "Stress the key part of each example", "duration_seconds": 15
        })
        sn += 1
    if experiment := topic.get("experiment", ""):
        segments.append({
            "segment": sn, "cue": "[MUSIC — upbeat, curious]", "speaker": "Narrator",
            "text": f"And here's the best part — you can try this yourself! {experiment}",
            "tone": "Excited, encouraging", "pace": "Enthusiastic but clear",
            "emphasis": "Stress 'you can try this yourself'", "duration_seconds": 15
        })
        sn += 1
    segments.append({
        "segment": sn, "cue": "[MUSIC FADE IN — uplifting]", "speaker": "Narrator",
        "text": f"Wow! You've done an amazing job learning about {chapter_title} today. "
                f"Remember, {chapter_subject_phrase(subject_key).lower()} is everywhere around us. "
                f"Keep exploring, keep asking questions, and I'll see you in the next lesson. Bye!",
        "tone": "Warm, encouraging, friendly farewell", "pace": "Moderate, with warmth",
        "emphasis": "Stress 'amazing job' and 'keep exploring'", "duration_seconds": 12
    })

    full_script = " ".join(s["text"] for s in segments)
    return {
        "audio_title": f"Audio Narration: {chapter_title}",
        "audio_type": "Educational narration with music cues",
        "target_audience": "ICSE Class 6 students (ages 11-12)",
        "estimated_total_duration_seconds": sum(s["duration_seconds"] for s in segments),
        "estimated_word_count": len(full_script.split()),
        "audio_format_recommendations": {
            "format": "MP3 or WAV", "sample_rate": "44100 Hz",
            "bitrate": "192 kbps (MP3) or 16-bit/44.1kHz (WAV)",
            "channels": "Stereo",
            "normalization": "-16 LUFS (podcast standard) or -14 LUFS (YouTube standard)"
        },
        "voice_cast": {
            "narrator": {
                "description": "Primary narrator — warm, clear, engaging",
                "voice_type": "Adult, gender-neutral or as per brand",
                "pace_wpm": "130-150", "tone": "Friendly teacher / older sibling"
            }
        },
        "music_cues": [
            {"timing": "0:00", "action": "Fade in light playful music", "duration": "5s", "fade": "2s"},
            {"timing": "0:10", "action": "Fade out music", "duration": "2s"},
            {"timing": "varies", "action": "Very soft background music under examples", "duration": "varies", "volume": "-25dB"},
            {"timing": "end", "action": "Fade in uplifting music", "duration": "5s", "fade": "3s"}
        ],
        "full_script": full_script,
        "segments": segments,
        "production_notes": [
            "Record in a quiet, acoustically treated space.",
            "Use a quality condenser microphone (e.g., Blue Yeti, Rode NT-USB).",
            "Apply light noise reduction and compression in post.",
            "Ensure consistent volume across all segments.",
            "Add subtle reverb for a polished sound (not too much).",
            "Review for correct pronunciation of all technical terms before finalizing.",
            "Include a 2-second silence at start and end for editing flexibility."
        ],
        "assets_to_prepare": [
            "Background music track 1 (light, playful) — intro",
            "Background music track 2 (uplifting) — outro",
            "Optional ambient sound effects (subtle)",
            "Voice recording of full script", "Audio editing (mixing, mastering)"
        ]
    }


def build_illustrations(topic: dict, chapter_title: str, subject_key: str) -> list:
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        definitions = list(definitions.items())
    examples = topic.get("examples", [])

    illustrations = [
        {
            "illustration_id": 1, "type": "cover",
            "title": f"Cover: {chapter_title}",
            "description": f"A vibrant, child-friendly cover illustration for the topic '{chapter_title}'. "
                          f"Include visual metaphors related to {chapter_subject_phrase(subject_key).lower()} and the key concept '{concepts[0] if concepts else chapter_title}'. "
                          f"Use bright, engaging colors that appeal to 11-12 year olds.",
            "style": "Flat vector illustration, colorful, clean lines",
            "dimensions": "1920x1080 (landscape) or 1080x1920 (vertical)",
            "elements": ["Topic title prominently displayed", "Subject-themed background",
                        "Friendly mascot or character (optional)", "ICSE Class 6 branding"]
        },
    ]
    for i, (term, desc) in enumerate(definitions[:4], start=2):
        illustrations.append({
            "illustration_id": i, "type": "diagram",
            "title": f"Diagram: {term}",
            "description": f"An educational diagram illustrating '{term}'. {desc} "
                          f"Use labels, arrows, and clear visual hierarchy to explain the concept.",
            "style": "Educational diagram, clean and labeled", "dimensions": "1200x800",
            "elements": [f"Central concept: {term}", "Supporting elements with labels",
                        "Arrows showing relationships/processes", "Color-coded sections"]
        })
    if examples:
        illustrations.append({
            "illustration_id": len(illustrations) + 1, "type": "infographic",
            "title": "Real-World Examples",
            "description": f"An infographic showing real-world examples of the concept. "
                          f"Include {', '.join(str(e) for e in examples[:2])}.",
            "style": "Infographic style, icon-based", "dimensions": "1080x1920 (vertical for social/mobile)",
            "elements": ["Icons representing each example", "Short captions", "Connecting visual flow"]
        })
    return illustrations


def build_faqs(topic: dict, chapter_title: str, subject_key: str) -> list:
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    detailed = topic.get("detailed_content", "")
    faqs = [
        {
            "question": f"What is {concepts[0] if concepts else chapter_title}?",
            "answer": detailed[:200] + "..." if len(detailed) > 200 else detailed
        },
        {
            "question": f"Why is {concepts[0] if concepts else chapter_title} important in {chapter_subject_phrase(subject_key).lower()}?",
            "answer": f"{concepts[0] if concepts else chapter_title} is fundamental to understanding {chapter_subject_phrase(subject_key).lower()} because it forms the basis for many other concepts you will learn later."
        },
        {
            "question": f"How does {concepts[0] if concepts else chapter_title} appear in everyday life?",
            "answer": f"You can observe {concepts[0] if concepts else chapter_title} in many daily activities. Pay attention to your surroundings and you'll find examples everywhere!"
        },
    ]
    if len(concepts) > 1:
        faqs.append({
            "question": f"What is the difference between {concepts[0]} and {concepts[1]}?",
            "answer": f"While both {concepts[0]} and {concepts[1]} are related to {chapter_subject_phrase(subject_key).lower()}, they differ in specific aspects. {concepts[0]} refers to..., whereas {concepts[1]} refers to..."
        })
    return faqs


def build_question_bank(topic: dict, chapter_title: str, subject_key: str) -> dict:
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        definitions = list(definitions.items())
    examples = topic.get("examples", [])

    questions = {"multiple_choice": [], "true_false": [], "short_answer": [], "long_answer": [], "application": []}
    if concepts:
        questions["multiple_choice"].append({
            "question": f"Which of the following best describes {concepts[0]}?",
            "options": [
                f"The concept explained in this chapter about {concepts[0]}",
                "An unrelated concept", "A different topic entirely", "None of the above"
            ],
            "correct_answer": 0, "difficulty": "easy"
        })
    for term, desc in definitions[:2]:
        questions["true_false"].append({
            "question": f"{desc} (True/False)", "correct_answer": "True", "difficulty": "medium"
        })
    if concepts:
        questions["short_answer"].append({
            "question": f"Define {concepts[0]} in your own words.",
            "expected_length": "2-3 sentences", "difficulty": "easy"
        })
        questions["short_answer"].append({
            "question": f"List any two key features of {concepts[0] if concepts else chapter_title}.",
            "expected_length": "Bullet points", "difficulty": "easy"
        })
    questions["long_answer"].append({
        "question": f"Explain {chapter_title} in detail with suitable examples.",
        "expected_length": "150-200 words", "difficulty": "hard", "marks": 5
    })
    if examples:
        questions["application"].append({
            "question": f"Using the example of '{examples[0]}', explain how the concept of {concepts[0] if concepts else chapter_title} applies.",
            "difficulty": "hard", "marks": 5
        })
    return {
        "chapter": chapter_title,
        "total_questions": sum(len(v) for v in questions.values()),
        "questions": questions,
        "answer_key_available": True,
        "notes": "Answers to MCQs and True/False are provided. Short/Long answer keys should reference the textbook explanation and simplified explanation fields."
    }


def build_assessment_rubric(topic: dict, chapter_title: str, subject_key: str) -> dict:
    return {
        "topic": chapter_title, "subject": chapter_subject_phrase(subject_key), "class": 6,
        "assessment_criteria": [
            {
                "criterion": "Conceptual Understanding",
                "description": "Ability to explain key concepts in own words", "weight_percent": 30,
                "levels": {
                    "Excellent (4-5)": "Clearly explains all key concepts with accurate terminology",
                    "Good (3)": "Explains most concepts correctly with minor errors",
                    "Satisfactory (2)": "Explains basic concepts but misses details",
                    "Needs Improvement (0-1)": "Struggles to explain core concepts"
                }
            },
            {
                "criterion": "Application",
                "description": "Ability to apply concepts to new situations and examples", "weight_percent": 25,
                "levels": {
                    "Excellent (4-5)": "Applies concepts correctly to novel situations with creative examples",
                    "Good (3)": "Applies concepts to familiar situations correctly",
                    "Satisfactory (2)": "Applies concepts with guidance",
                    "Needs Improvement (0-1)": "Cannot apply concepts independently"
                }
            },
            {
                "criterion": "Analysis",
                "description": "Ability to compare, contrast, and analyze relationships between concepts", "weight_percent": 25,
                "levels": {
                    "Excellent (4-5)": "Provides insightful comparisons and identifies subtle relationships",
                    "Good (3)": "Makes correct comparisons between main concepts",
                    "Satisfactory (2)": "Identifies basic similarities and differences",
                    "Needs Improvement (0-1)": "Struggles to compare concepts"
                }
            },
            {
                "criterion": "Communication",
                "description": "Clarity, structure, and use of subject-specific terminology", "weight_percent": 20,
                "levels": {
                    "Excellent (4-5)": "Well-structured, clear, uses terminology accurately",
                    "Good (3)": "Mostly clear with appropriate terminology",
                    "Satisfactory (2)": "Understandable but lacks structure or precise terms",
                    "Needs Improvement (0-1)": "Unclear or incorrect use of terminology"
                }
            }
        ],
        "total_marks": 100,
        "recommended_question_types": ["Multiple choice", "Short answer", "Long answer", "Application-based"],
        "learning_objectives_assessed": build_learning_objectives(topic, subject_key)
    }


def transform_topic(topic: dict, chapter_title: str, subject_key: str, topic_idx: int) -> dict:
    topic_title = topic.get("topic", f"Topic {topic_idx}")
    return {
        "topic_id": f"{slugify(chapter_title)}-{slugify(topic_title)}",
        "topic_index": topic_idx,
        "topic": topic_title,
        "sub_topic": topic.get("sub_topic", ""),
        "1_learning_objectives": build_learning_objectives(topic, subject_key),
        "2_textbook_explanation": build_textbook_explanation(topic),
        "3_simplified_explanation": build_simplified_explanation(topic, subject_key),
        "4_storytelling_script": build_storytelling_script(topic, chapter_title, subject_key),
        "5_static_video": build_static_video(topic, chapter_title, subject_key),
        "6_audio_narration": build_audio_narration(topic, chapter_title, subject_key),
        "7_illustrations": build_illustrations(topic, chapter_title, subject_key),
        "8_faqs": build_faqs(topic, chapter_title, subject_key),
        "9_question_bank": build_question_bank(topic, chapter_title, subject_key),
        "10_assessment_rubric": build_assessment_rubric(topic, chapter_title, subject_key)
    }


def transform_chapter(chapter: dict, subject_key: str, chapter_idx: int) -> dict:
    chapter_title = chapter.get("title", "Untitled Chapter")
    topics = chapter.get("enriched_topics", [])
    if not topics:
        topics = [{
            "topic": chapter_title, "sub_topic": "Overview",
            "detailed_content": str(chapter.get("definitions", {})),
            "key_concepts": list(chapter.get("definitions", {}).keys())[:5],
            "examples": [], "experiment": ""
        }]
    return {
        "chapter_id": f"ch{chapter_idx:02d}-{slugify(chapter_title)}",
        "chapter_index": chapter_idx,
        "chapter": chapter_title,
        "total_topics": len(topics),
        "topics": [
            transform_topic(t, chapter_title, subject_key, i)
            for i, t in enumerate(topics, 1)
        ]
    }


def process_class(src_dir: str, grade: int, dest_dir: str):
    json_file = Path(src_dir) / f"icse_class{grade}_complete.json"
    with open(json_file) as f:
        data = json.load(f)

    chapters = data.get("chapters", [])
    print(f"Processing {len(chapters)} chapters from Class {grade}...")

    subject_chapters = {}
    for ch in chapters:
        sk = ch.get("subject_key", "unknown")
        subject_chapters.setdefault(sk, []).append(ch)

    out_root = Path(dest_dir) / "curriculum" / BOARD.lower() / f"class-{grade}"
    out_root.mkdir(parents=True, exist_ok=True)

    manifest = {
        "board": BOARD, "grade": grade, "curriculum_version": "1.0",
        "generated_from": f"icse_class{grade}_complete.json",
        "subjects": {}, "total_chapters": len(chapters), "total_topics": 0
    }

    for subject_key, subject_chs in subject_chapters.items():
        subject_display = chapter_subject_phrase(subject_key)
        subject_data = {
            "metadata": {
                "board": BOARD, "grade": grade,
                "subject": subject_display, "subject_key": subject_key,
                "academic_year": "2026-27", "curriculum_version": "1.0",
                "total_chapters": len(subject_chs)
            },
            "chapters": []
        }
        total_topics = 0
        for ch_idx, ch in enumerate(subject_chs, 1):
            transformed = transform_chapter(ch, subject_key, ch_idx)
            subject_data["chapters"].append(transformed)
            total_topics += transformed["total_topics"]

        subject_file = out_root / f"{subject_key}.json"
        with open(subject_file, "w", encoding="utf-8") as f:
            json.dump(subject_data, f, indent=2, ensure_ascii=False)

        manifest["subjects"][subject_key] = {
            "display": subject_display, "chapters": len(subject_chs), "topics": total_topics
        }
        manifest["total_topics"] += total_topics
        print(f"  {subject_display}: {len(subject_chs)} chapters, {total_topics} topics → {subject_file.name}")

    with open(out_root / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"\nDone! One file per subject written to: {out_root}")
    print(f"Total: {manifest['total_chapters']} chapters, {manifest['total_topics']} topics, {len(manifest['subjects'])} subject files")
    return out_root


def main():
    if len(sys.argv) < 3:
        print("Usage: python transform_to_curriculum_v2.py <class_source_dir> <class_number> <output_base_dir>")
        sys.exit(1)

    src_dir = sys.argv[1]
    grade = int(sys.argv[2])
    dest_dir = sys.argv[3]
    process_class(src_dir, grade, dest_dir)


if __name__ == "__main__":
    main()
