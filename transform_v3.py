#!/usr/bin/env python3
"""
Transform ICSE dataset into curriculum hierarchy with enriched content.

Topic structure:
  Topic
   ├── Learning objectives
   ├── Textbook explanation
   ├── Simplified explanation
   ├── Storytelling script
   ├── Static video
   ├── Audio narration
   ├── Illustrations
   └── Important Key Points
        ├── FAQs
        ├── Question Bank
        └── Assessment Rubric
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


def subject_display(subject_key: str) -> str:
    mapping = {
        "physics": "Physics", "chemistry": "Chemistry", "biology": "Biology",
        "mathematics": "Mathematics", "history_civics": "History & Civics",
        "geography": "Geography", "computer_applications": "Computer Applications",
        "general_knowledge": "General Knowledge", "english": "English",
        "hindi": "Hindi", "sanskrit": "Sanskrit",
    }
    return mapping.get(subject_key, subject_key.title())


def subject_lower(subject_key: str) -> str:
    return subject_display(subject_key).lower()


# ---------------------------------------------------------------------------
# Content builders
# ---------------------------------------------------------------------------

def build_learning_objectives(topic: dict, subject_key: str, chapter_title: str) -> list:
    """Generate 5 specific, measurable learning objectives."""
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    detailed = topic.get("detailed_content", "")
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        term_list = list(definitions.keys())
    else:
        term_list = []

    objectives = []

    # 1. Core concept definition
    if concepts:
        objectives.append(
            f"Define and explain the concept of {concepts[0]} as it relates to {chapter_title} in {subject_lower(subject_key)}."
        )
    elif term_list:
        objectives.append(
            f"Define the key terms introduced in this topic ({', '.join(term_list[:3])}) and explain their significance."
        )

    # 2. Identify & describe
    if len(concepts) > 1:
        objectives.append(
            f"Identify and describe the relationship between {concepts[0]} and {concepts[1]}."
        )
    elif term_list and len(term_list) > 1:
        objectives.append(
            f"Identify and describe the relationship between {term_list[0]} and {term_list[1]}."
        )
    else:
        objectives.append(
            "Identify and describe the main components and characteristics of the topic."
        )

    # 3. Real-world application
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    if examples:
        objectives.append(
            f"Apply the concept of {concepts[0] if concepts else chapter_title} to explain real-world phenomena such as {examples[0]}."
        )
    else:
        objectives.append(
            f"Apply the principles of {chapter_title} to analyze and explain real-world situations."
        )

    # 4. Science subjects — experiment
    if subject_key in ("physics", "chemistry", "biology"):
        experiment = topic.get("experiment", "")
        if experiment:
            objectives.append(
                f"Perform and interpret simple experiments demonstrating {concepts[0] if concepts else chapter_title}, such as: {experiment}"
            )
        else:
            objectives.append(
                "Perform and interpret simple experiments that demonstrate the concepts covered in this topic."
            )

    # 5. Compare/contrast & importance
    objectives.append(
        f"Compare different aspects of {chapter_title} and explain why this topic is important in the study of {subject_lower(subject_key)}."
    )

    return objectives[:5]


def build_textbook_explanation(topic: dict, chapter_title: str, subject_key: str) -> str:
    """Generate a comprehensive textbook-style explanation."""
    detailed = topic.get("detailed_content", "")
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        defs = list(definitions.items())
    else:
        defs = []
    formulas = topic.get("formulas", [])
    if isinstance(formulas, str):
        formulas = [f.strip() for f in formulas.split(";") if f.strip()]
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    parts = []

    # Main content
    if detailed:
        parts.append(detailed.strip())

    # Definitions section
    if defs:
        def_lines = ["**Definitions:**"]
        for term, desc in defs[:6]:
            if isinstance(desc, str):
                def_lines.append(f"- **{term}**: {desc}")
        parts.append("\n".join(def_lines))

    # Key concepts expansion
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    if concepts:
        concept_lines = ["**Key Concepts:**"]
        for c in concepts[:6]:
            concept_lines.append(f"- {c}")
        parts.append("\n".join(concept_lines))

    # Formulas
    if formulas:
        formula_lines = ["**Key Formulas / Relations:**"]
        for f in formulas[:5]:
            formula_lines.append(f"- {f}")
        parts.append("\n".join(formula_lines))

    # Examples
    if examples:
        ex_lines = ["**Examples:**"]
        for e in examples[:5]:
            ex_lines.append(f"- {e}")
        parts.append("\n".join(ex_lines))

    # Experiment
    if experiment:
        parts.append(f"**Experiment:** {experiment}")

    return "\n\n".join(parts)


def build_simplified_explanation(topic: dict, chapter_title: str, subject_key: str) -> str:
    """Generate a child-friendly explanation with analogy."""
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]

    # Break into simple sentences
    sentences = re.split(r"(?<=[.!?])\s+", detailed)
    simple = []
    for s in sentences:
        s = s.strip()
        if not s:
            continue
        if len(s) > 140:
            parts = s.split(", ")
            s = parts[0] + "."
            if len(parts) > 1:
                simple.append(s)
                s = " ".join(parts[1:]) + "."
        simple.append(s)

    intro = f"Let's understand **{chapter_title}** in simple words:\n\n"
    body = " ".join(simple[:6])

    # Analogy
    if concepts:
        analogy = (
            f"\n\n**Think of it like this:** Imagine {concepts[0]} is like something you see every day. "
            f"Just as everyday things have their own rules, {concepts[0]} follows the rules of {subject_lower(subject_key)}. "
        )
    else:
        analogy = f"\n\n**Think of it like this:** {chapter_title} is all around us in everyday life. "

    # Real-life connection
    if examples:
        connection = f" For example, {examples[0]}."
    else:
        connection = " You can find examples of this all around you!"

    return intro + body + analogy + connection


def build_storytelling_script(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Production-ready storytelling script brief."""
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    concept_name = concepts[0] if concepts else chapter_title

    scenes = [
        {
            "scene_number": 1,
            "scene_title": "The Curious Beginning",
            "setting": "A bright, welcoming classroom or outdoor setting that feels friendly and safe for young learners.",
            "characters": ["Narrator (warm, friendly voice)", "Curious Kid (optional, age 10-12)"],
            "dialogue": (
                f"Once upon a time, in a world where {subject_lower(subject_key)} comes alive, "
                f"there lived a curious young explorer named [NARRATOR]. "
                f"Today, our explorer discovers the fascinating world of {concept_name}..."
            ),
            "visual_direction": "Open with an animated title card. Show the narrator in a colorful, engaging environment. Use bright colors and friendly animations.",
            "duration_seconds": 30,
            "tone": "Wonder and curiosity",
            "background_music": "Light, playful instrumental — soft piano or music box quality"
        },
        {
            "scene_number": 2,
            "scene_title": "Discovering the Concept",
            "setting": "A magical learning space where concepts come to life visually.",
            "characters": ["Narrator"],
            "dialogue": (
                f"Did you know? {detailed[:180] if detailed else f'Let us learn about {concept_name}.'} "
                f"Let me tell you more..."
            ),
            "visual_direction": "Animate the key concept with simple, clear graphics. Use metaphors kids can relate to. Highlight key terms with on-screen text.",
            "duration_seconds": 45,
            "tone": "Informative and engaging",
            "background_music": "Continue light background, slightly more upbeat"
        },
        {
            "scene_number": 3,
            "scene_title": "Seeing It in Real Life",
            "setting": "Real-world scenarios relevant to the topic.",
            "characters": ["Narrator"],
            "dialogue": (
                f"Now, let's see where we can find this in our daily lives. "
                + (f"For instance, {examples[0]}. " if examples else "This concept appears all around us. ")
                + (f"And did you know? {examples[1]}. " if len(examples) > 1 else "")
            ),
            "visual_direction": "Show relatable real-world examples with illustrations or short live-action clips. Use split-screen to compare.",
            "duration_seconds": 40,
            "tone": "Relatable and practical",
            "background_music": "Warm, reassuring melody"
        },
    ]

    if experiment:
        scenes.append({
            "scene_number": len(scenes) + 1,
            "scene_title": "Let's Try It Ourselves",
            "setting": "A safe home or lab setting with simple materials.",
            "characters": ["Narrator", "Demonstrator (hands visible)"],
            "dialogue": f"Here's a fun experiment you can try! {experiment}",
            "visual_direction": "Step-by-step demonstration with clear close-ups of materials and actions. Add safety reminders on screen.",
            "duration_seconds": 60,
            "tone": "Exciting and hands-on",
            "background_music": "Upbeat, encouraging tune"
        })

    scenes.append({
        "scene_number": len(scenes) + 1,
        "scene_title": "What We Learned Today",
        "setting": "Return to the opening setting, now filled with visual summaries.",
        "characters": ["Narrator"],
        "dialogue": (
            f"Wow! Today we discovered the amazing world of {concept_name}. "
            f"Remember, {subject_lower(subject_key)} is all around us, waiting to be explored. "
            f"See you in the next adventure!"
        ),
        "visual_direction": "Recap key points with animated summary cards. End with a friendly sign-off and a preview of the next topic.",
        "duration_seconds": 25,
        "tone": "Encouraging and warm",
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
            "Animated title card",
            "Character illustrations (narrator + optional kid)",
            "Concept graphics for each key term",
            "Real-world example illustrations",
            "Experiment demonstration footage or animation",
            "Summary/recap cards",
            "Background music tracks (5 mood variations)"
        ]
    }


def build_static_video(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Production-ready static video storyboard."""
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        defs = list(definitions.items())[:5]
    else:
        defs = []
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    frames = [
        {
            "frame_number": 1,
            "slide_type": "title",
            "on_screen_text": f"{chapter_title}\nICSE Class 6 — {subject_display(subject_key)}",
            "visual_description": "Vibrant title slide with the chapter name prominently displayed. Include the ICSE Class 6 logo/branding. Use a background illustration relevant to the subject.",
            "animation": "Title fades in, then subtitle slides up from bottom.",
            "duration_seconds": 5,
            "narration": f"Welcome! In this video, we will learn about {chapter_title}."
        },
        {
            "frame_number": 2,
            "slide_type": "objectives",
            "on_screen_text": "What We Will Learn Today:\n" + "\n".join(f"• {c}" for c in concepts[:4]),
            "visual_description": "Clean slide listing the key concepts as bullet points. Each bullet appears with a small icon.",
            "animation": "Bullets appear one by one with a gentle pop.",
            "duration_seconds": 8,
            "narration": f"Today we'll explore: {', '.join(concepts[:4])}."
        },
    ]

    fn = 3
    for term, desc in defs:
        frames.append({
            "frame_number": fn,
            "slide_type": "concept",
            "on_screen_text": f"{term}:\n{desc}",
            "visual_description": f"Slide with the term '{term}' as a heading. Below, the definition in clear, large text. Include a relevant illustration or diagram on one side.",
            "animation": "Term heading slides in from left, definition fades in, illustration grows from center.",
            "duration_seconds": 12,
            "narration": f"{term}. {desc}"
        })
        fn += 1

    if examples:
        frames.append({
            "frame_number": fn,
            "slide_type": "examples",
            "on_screen_text": "Real-World Examples:\n" + "\n".join(f"• {e}" for e in examples[:3]),
            "visual_description": "Slide showing real-world examples with small images or icons next to each.",
            "animation": "Each example appears with its icon in sequence.",
            "duration_seconds": 10,
            "narration": "Here are some real-world examples: " + "; ".join(str(e) for e in examples[:3]) + "."
        })
        fn += 1

    if experiment:
        frames.append({
            "frame_number": fn,
            "slide_type": "experiment",
            "on_screen_text": f"Try This Experiment!\n{experiment}",
            "visual_description": "Step-by-step experiment slide. Show materials needed and steps with numbered illustrations.",
            "animation": "Steps appear sequentially with checkmark animations.",
            "duration_seconds": 15,
            "narration": f"Here's a fun experiment: {experiment}"
        })
        fn += 1

    frames.append({
        "frame_number": fn,
        "slide_type": "summary",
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
            "Slide template (master design)",
            "Subject-specific background illustrations",
            "Concept diagrams and icons",
            "Real-world example images",
            "Experiment step illustrations",
            "Background music (optional, low volume)",
            "End screen template"
        ]
    }


def build_audio_narration(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Production-ready audio narration brief."""
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        defs = list(definitions.items())
    else:
        defs = []
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    segments = [
        {
            "segment": 1,
            "cue": "[MUSIC FADE IN — light, playful]",
            "speaker": "Narrator",
            "text": f"Hello, young learners! Welcome back to our {subject_lower(subject_key)} adventure. "
                    f"I'm so excited to explore something amazing with you today.",
            "tone": "Warm, welcoming, energetic",
            "pace": "Moderate, with a smile in the voice",
            "emphasis": "Stress 'excited' and 'amazing'",
            "duration_seconds": 10
        },
        {
            "segment": 2,
            "cue": "[MUSIC FADE OUT]",
            "speaker": "Narrator",
            "text": f"Today, we're diving into a very important topic: {chapter_title}. "
                    f"Are you ready? Let's begin!",
            "tone": "Building anticipation",
            "pace": "Slightly faster, enthusiastic",
            "emphasis": f"Stress the topic name '{chapter_title}'",
            "duration_seconds": 8
        },
    ]

    sn = 3
    for term, desc in defs[:4]:
        segments.append({
            "segment": sn,
            "cue": "[PAUSE 1 second]",
            "speaker": "Narrator",
            "text": f"First, let's understand what we mean by {term}. {desc}",
            "tone": "Clear, instructional",
            "pace": "Slower for technical terms",
            "emphasis": f"Stress '{term}' — say it clearly and let it ring",
            "duration_seconds": 12
        })
        sn += 1

    if examples:
        segments.append({
            "segment": sn,
            "cue": "[MUSIC — very soft, under narration]",
            "speaker": "Narrator",
            "text": "Now, let's see this in action. " + " ".join(str(e) + "." for e in examples[:2]),
            "tone": "Conversational, relatable",
            "pace": "Natural, like telling a story",
            "emphasis": "Stress the key part of each example",
            "duration_seconds": 15
        })
        sn += 1

    if experiment:
        segments.append({
            "segment": sn,
            "cue": "[MUSIC — upbeat, curious]",
            "speaker": "Narrator",
            "text": f"And here's the best part — you can try this yourself! {experiment}",
            "tone": "Excited, encouraging",
            "pace": "Enthusiastic but clear",
            "emphasis": "Stress 'you can try this yourself'",
            "duration_seconds": 15
        })
        sn += 1

    segments.append({
        "segment": sn,
        "cue": "[MUSIC FADE IN — uplifting]",
        "speaker": "Narrator",
        "text": f"Wow! You've done an amazing job learning about {chapter_title} today. "
                f"Remember, {subject_lower(subject_key)} is everywhere around us. "
                f"Keep exploring, keep asking questions, and I'll see you in the next lesson. Bye!",
        "tone": "Warm, encouraging, friendly farewell",
        "pace": "Moderate, with warmth",
        "emphasis": "Stress 'amazing job' and 'keep exploring'",
        "duration_seconds": 12
    })

    full_script = " ".join(s["text"] for s in segments)

    return {
        "audio_title": f"Audio Narration: {chapter_title}",
        "audio_type": "Educational narration with music cues",
        "target_audience": "ICSE Class 6 students (ages 11-12)",
        "estimated_total_duration_seconds": sum(s["duration_seconds"] for s in segments),
        "estimated_word_count": len(full_script.split()),
        "audio_format_recommendations": {
            "format": "MP3 or WAV",
            "sample_rate": "44100 Hz",
            "bitrate": "192 kbps (MP3) or 16-bit/44.1kHz (WAV)",
            "channels": "Stereo",
            "normalization": "-16 LUFS (podcast standard) or -14 LUFS (YouTube standard)"
        },
        "voice_cast": {
            "narrator": {
                "description": "Primary narrator — warm, clear, engaging",
                "voice_type": "Adult, gender-neutral or as per brand",
                "pace_wpm": "130-150",
                "tone": "Friendly teacher / older sibling"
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
            "Voice recording of full script",
            "Audio editing (mixing, mastering)"
        ]
    }


def build_illustrations(topic: dict, chapter_title: str, subject_key: str) -> list:
    """Production-ready illustration briefs."""
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        defs = list(definitions.items())
    else:
        defs = []
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]

    illustrations = [
        {
            "illustration_id": 1,
            "type": "cover",
            "title": f"Cover: {chapter_title}",
            "description": f"A vibrant, child-friendly cover illustration for the topic '{chapter_title}'. "
                          f"Include visual metaphors related to {subject_lower(subject_key)} and the key concept '{concepts[0] if concepts else chapter_title}'. "
                          f"Use bright, engaging colors that appeal to 11-12 year olds.",
            "style": "Flat vector illustration, colorful, clean lines",
            "dimensions": "1920x1080 (landscape) or 1080x1920 (vertical)",
            "elements": [
                "Topic title prominently displayed",
                "Subject-themed background",
                "Friendly mascot or character (optional)",
                "ICSE Class 6 branding"
            ]
        },
    ]

    for i, (term, desc) in enumerate(defs[:4], start=2):
        illustrations.append({
            "illustration_id": i,
            "type": "diagram",
            "title": f"Diagram: {term}",
            "description": f"An educational diagram illustrating '{term}'. {desc} "
                          f"Use labels, arrows, and clear visual hierarchy to explain the concept.",
            "style": "Educational diagram, clean and labeled",
            "dimensions": "1200x800",
            "elements": [
                f"Central concept: {term}",
                "Supporting elements with labels",
                "Arrows showing relationships/processes",
                "Color-coded sections"
            ]
        })

    if examples:
        illustrations.append({
            "illustration_id": len(illustrations) + 1,
            "type": "infographic",
            "title": "Real-World Examples",
            "description": f"An infographic showing real-world examples of the concept. "
                          f"Include {', '.join(str(e) for e in examples[:2])}.",
            "style": "Infographic style, icon-based",
            "dimensions": "1080x1920 (vertical for social/mobile)",
            "elements": [
                "Icons representing each example",
                "Short captions",
                "Connecting visual flow"
            ]
        })

    return illustrations


# ---------------------------------------------------------------------------
# Important Key Points (nested section)
# ---------------------------------------------------------------------------

def build_faqs(topic: dict, chapter_title: str, subject_key: str) -> list:
    """Generate substantive FAQs."""
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    detailed = topic.get("detailed_content", "")
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        term_list = list(definitions.keys())
    else:
        term_list = []
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]

    faqs = [
        {
            "question": f"What is {concepts[0] if concepts else chapter_title}?",
            "answer": detailed[:250] + ("..." if len(detailed) > 250 else "") or f"{concepts[0] if concepts else chapter_title} is a key concept in {subject_lower(subject_key)} covered in this chapter."
        },
        {
            "question": f"Why is {concepts[0] if concepts else chapter_title} important?",
            "answer": f"{concepts[0] if concepts else chapter_title} is fundamental to understanding {subject_lower(subject_key)} because it forms the basis for many other concepts you will learn later. It helps explain how things work in the natural world."
        },
        {
            "question": f"Where do we see {concepts[0] if concepts else chapter_title} in everyday life?",
            "answer": (
                f"You can observe {concepts[0] if concepts else chapter_title} in many daily activities. "
                + (f"For example, {examples[0]}. " if examples else "")
                + "Pay attention to your surroundings and you'll find examples everywhere!"
            )
        },
    ]

    if len(concepts) > 1:
        faqs.append({
            "question": f" What is the difference between {concepts[0]} and {concepts[1]}?",
            "answer": (
                f"While both {concepts[0]} and {concepts[1]} are related to {subject_lower(subject_key)}, "
                f"they differ in important ways. {concepts[0]} refers to {term_list[0] if term_list else 'the first concept'}, "
                f"whereas {concepts[1]} refers to {term_list[1] if len(term_list) > 1 else 'a related but distinct concept'}. "
                "Understanding both helps you build a complete picture of the topic."
            )
        })

    faqs.append({
        "question": f"Can you give a simple example of {concepts[0] if concepts else chapter_title}?",
        "answer": (
            f"Sure! {examples[0] if examples else 'A simple example is observing the concept in action around you.'} "
            "This shows how the concept applies in a real situation."
        )
    })

    return faqs


def build_question_bank(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Generate a substantive question bank."""
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        defs = list(definitions.items())
    else:
        defs = []
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]

    questions = {
        "multiple_choice": [],
        "true_false": [],
        "short_answer": [],
        "long_answer": [],
        "application": []
    }

    # MCQs
    if concepts:
        questions["multiple_choice"].append({
            "question": f"Which of the following best describes {concepts[0]}?",
            "options": [
                f"The concept explained in this chapter about {concepts[0]}",
                "An unrelated concept from a different topic",
                "A completely different subject",
                "None of the above"
            ],
            "correct_answer": 0,
            "difficulty": "easy"
        })
        questions["multiple_choice"].append({
            "question": f"What is the significance of {concepts[0]} in {subject_lower(subject_key)}?",
            "options": [
                f"It is a fundamental concept that explains many phenomena related to {concepts[0]}",
                "It has no practical significance",
                "It is only theoretical",
                "It is unrelated to the subject"
            ],
            "correct_answer": 0,
            "difficulty": "medium"
        })

    # True/False from definitions
    for term, desc in defs[:3]:
        questions["true_false"].append({
            "question": f"{desc} (True/False)",
            "correct_answer": "True",
            "difficulty": "medium"
        })
    questions["true_false"].append({
        "question": f"{concepts[0] if concepts else chapter_title} has no real-world applications. (True/False)",
        "correct_answer": "False",
        "difficulty": "easy"
    })

    # Short answer
    if concepts:
        questions["short_answer"].append({
            "question": f"Define {concepts[0]} in your own words.",
            "expected_length": "2-3 sentences",
            "difficulty": "easy"
        })
        questions["short_answer"].append({
            "question": f"List any three key features of {concepts[0] if concepts else chapter_title}.",
            "expected_length": "Bullet points",
            "difficulty": "easy"
        })
        questions["short_answer"].append({
            "question": f"Explain the difference between two related concepts in this topic.",
            "expected_length": "3-4 sentences",
            "difficulty": "medium"
        })

    # Long answer
    questions["long_answer"].append({
        "question": f"Explain {chapter_title} in detail with suitable examples.",
        "expected_length": "150-200 words",
        "difficulty": "hard",
        "marks": 5
    })
    questions["long_answer"].append({
        "question": f"Describe the importance of {concepts[0] if concepts else chapter_title} in {subject_lower(subject_key)} with real-life examples.",
        "expected_length": "200-250 words",
        "difficulty": "hard",
        "marks": 5
    })

    # Application
    if examples:
        questions["application"].append({
            "question": f"Using the example of '{examples[0]}', explain how the concept of {concepts[0] if concepts else chapter_title} applies.",
            "difficulty": "hard",
            "marks": 5
        })
    questions["application"].append({
        "question": f"Think of a situation in your daily life where {concepts[0] if concepts else chapter_title} is relevant. Describe it and explain the connection.",
        "difficulty": "hard",
        "marks": 5
    })

    return {
        "chapter": chapter_title,
        "total_questions": sum(len(v) for v in questions.values()),
        "questions": questions,
        "answer_key_available": True,
        "notes": "Answers to MCQs and True/False are provided. Short/Long answer keys should reference the textbook explanation and simplified explanation fields."
    }


def build_assessment_rubric(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Generate assessment rubric."""
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]

    return {
        "topic": chapter_title,
        "subject": subject_display(subject_key),
        "class": 6,
        "assessment_criteria": [
            {
                "criterion": "Conceptual Understanding",
                "description": "Ability to explain key concepts in own words",
                "weight_percent": 30,
                "levels": {
                    "Excellent (4-5)": "Clearly explains all key concepts with accurate terminology and depth",
                    "Good (3)": "Explains most concepts correctly with minor errors",
                    "Satisfactory (2)": "Explains basic concepts but misses details",
                    "Needs Improvement (0-1)": "Struggles to explain core concepts"
                }
            },
            {
                "criterion": "Application",
                "description": "Ability to apply concepts to new situations and examples",
                "weight_percent": 25,
                "levels": {
                    "Excellent (4-5)": "Applies concepts correctly to novel situations with creative examples",
                    "Good (3)": "Applies concepts to familiar situations correctly",
                    "Satisfactory (2)": "Applies concepts with guidance",
                    "Needs Improvement (0-1)": "Cannot apply concepts independently"
                }
            },
            {
                "criterion": "Analysis",
                "description": "Ability to compare, contrast, and analyze relationships between concepts",
                "weight_percent": 25,
                "levels": {
                    "Excellent (4-5)": "Provides insightful comparisons and identifies subtle relationships",
                    "Good (3)": "Makes correct comparisons between main concepts",
                    "Satisfactory (2)": "Identifies basic similarities and differences",
                    "Needs Improvement (0-1)": "Struggles to compare concepts"
                }
            },
            {
                "criterion": "Communication",
                "description": "Clarity, structure, and use of subject-specific terminology",
                "weight_percent": 20,
                "levels": {
                    "Excellent (4-5)": "Well-structured, clear, uses terminology accurately",
                    "Good (3)": "Mostly clear with appropriate terminology",
                    "Satisfactory (2)": "Understandable but lacks structure or precise terms",
                    "Needs Improvement (0-1)": "Unclear or incorrect use of terminology"
                }
            }
        ],
        "total_marks": 100,
        "recommended_question_types": ["Multiple choice", "True/False", "Short answer", "Long answer", "Application-based"],
        "learning_objectives_assessed": build_learning_objectives(topic, subject_key, chapter_title)
    }


def build_important_key_points(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Build the nested Important Key Points section containing FAQs, Question Bank, Assessment Rubric."""
    return {
        "FAQs": build_faqs(topic, chapter_title, subject_key),
        "Question Bank": build_question_bank(topic, chapter_title, subject_key),
        "Assessment Rubric": build_assessment_rubric(topic, chapter_title, subject_key)
    }


# ---------------------------------------------------------------------------
# Topic builder (final structure)
# ---------------------------------------------------------------------------

def transform_topic(topic: dict, chapter_title: str, subject_key: str, topic_idx: int) -> dict:
    """Transform a single topic into the final structure."""
    topic_title = topic.get("topic", f"Topic {topic_idx}")

    return {
        "topic_id": f"{slugify(chapter_title)}-{slugify(topic_title)}",
        "topic_index": topic_idx,
        "topic": topic_title,
        "sub_topic": topic.get("sub_topic", ""),
        "Learning objectives": build_learning_objectives(topic, subject_key, chapter_title),
        "Textbook explanation": build_textbook_explanation(topic, chapter_title, subject_key),
        "Simplified explanation": build_simplified_explanation(topic, chapter_title, subject_key),
        "Storytelling script": build_storytelling_script(topic, chapter_title, subject_key),
        "Static video": build_static_video(topic, chapter_title, subject_key),
        "Audio narration": build_audio_narration(topic, chapter_title, subject_key),
        "Illustrations": build_illustrations(topic, chapter_title, subject_key),
        "Important Key Points": build_important_key_points(topic, chapter_title, subject_key)
    }


def transform_chapter(chapter: dict, subject_key: str, chapter_idx: int) -> dict:
    """Transform a chapter into the final structure."""
    chapter_title = chapter.get("title", "Untitled Chapter")
    topics = chapter.get("enriched_topics", [])
    if not topics:
        topics = [{
            "topic": chapter_title,
            "sub_topic": "Overview",
            "detailed_content": str(chapter.get("definitions", {})),
            "key_concepts": list(chapter.get("definitions", {}).keys())[:5],
            "examples": [],
            "experiment": ""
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
    """Process one class and write one file per subject."""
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
        "board": BOARD,
        "grade": grade,
        "curriculum_version": "1.1",
        "generated_from": f"icse_class{grade}_complete.json",
        "subjects": {},
        "total_chapters": len(chapters),
        "total_topics": 0
    }

    for subject_key, subject_chs in subject_chapters.items():
        subject_display_name = subject_display(subject_key)
        subject_data = {
            "metadata": {
                "board": BOARD,
                "grade": grade,
                "subject": subject_display_name,
                "subject_key": subject_key,
                "academic_year": "2026-27",
                "curriculum_version": "1.1",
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
            "display": subject_display_name,
            "chapters": len(subject_chs),
            "topics": total_topics
        }
        manifest["total_topics"] += total_topics
        print(f"  {subject_display_name}: {len(subject_chs)} chapters, {total_topics} topics → {subject_file.name}")

    with open(out_root / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"\nDone! One file per subject written to: {out_root}")
    print(f"Total: {manifest['total_chapters']} chapters, {manifest['total_topics']} topics, {len(manifest['subjects'])} subject files")
    return out_root


def main():
    if len(sys.argv) < 3:
        print("Usage: python transform_v3.py <class_source_dir> <class_number> <output_base_dir>")
        sys.exit(1)

    src_dir = sys.argv[1]
    grade = int(sys.argv[2])
    dest_dir = sys.argv[3]
    process_class(src_dir, grade, dest_dir)


if __name__ == "__main__":
    main()
