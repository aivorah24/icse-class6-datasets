#!/usr/bin/env python3
"""
Deep rebuild of ICSE curriculum dataset into enriched educational format.

Research-informed design:
  - Learning objectives use Bloom's Revised Taxonomy (Remember→Create) with measurable verbs
  - Question bank follows assessment best practices (3-4 MCQ options, aligned cognitive levels)
  - Video storyboards follow three-part structure (hook/body/conclusion), one-shot-per-sentence
  - Audio narration uses podcast-format cues (music fades, emphasis marks, pacing)

Topic structure (exact format requested):
  Topic
   ├── Learning objectives          (5 objectives across Bloom's levels)
   ├── Textbook explanation         (formal: definitions/formulas/examples)
   ├── Simplified explanation       (child-friendly with analogy)
   ├── Storytelling script          (production-ready: scenes/dialogue/visuals/music)
   ├── Static video                 (production-ready: frames/narration/animation)
   ├── Audio narration              (production-ready: segments/cues/format specs)
   ├── Illustrations                (production-ready briefs: cover/diagrams/infographics)
   └── Important Key Points
        ├── FAQs                    (5 substantive Q&As)
        ├── Question Bank            (10 questions: MCQ/True-False/Short/Long/Application)
        └── Assessment Rubric        (4 weighted criteria)
"""

import json
import re
import sys
from pathlib import Path

BOARD = "ICSE"
GRADE = 6

# Bloom's Revised Taxonomy levels with verbs suitable for class 6
BLOOM_LEVELS = {
    "Remember": ["define", "list", "identify", "name", "recall", "state", "recognize"],
    "Understand": ["explain", "describe", "summarize", "interpret", "classify", "discuss", "paraphrase"],
    "Apply": ["use", "demonstrate", "solve", "apply", "calculate", "illustrate", "construct"],
    "Analyze": ["compare", "contrast", "distinguish", "examine", "categorize", "differentiate"],
    "Evaluate": ["judge", "assess", "justify", "defend", "argue", "support", "rate"],
    "Create": ["design", "construct", "produce", "compose", "develop", "plan", "formulate"],
}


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


# ===========================================================================
# 1. LEARNING OBJECTIVES (Bloom's Taxonomy aligned)
# ===========================================================================

def build_learning_objectives(topic: dict, subject_key: str, chapter_title: str) -> list:
    """Generate 5 learning objectives spanning Bloom's cognitive levels."""
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        term_list = list(definitions.keys())
    else:
        term_list = []
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    objectives = []

    # Level 1: Remember (define/identify)
    if concepts:
        objectives.append(
            f"Remember: Define {concepts[0]} and identify its key characteristics in the context of {chapter_title}."
        )
    elif term_list:
        objectives.append(
            f"Remember: List and define the key terms introduced in this topic ({', '.join(term_list[:3])})."
        )
    else:
        objectives.append(
            f"Remember: Identify and name the main components of {chapter_title}."
        )

    # Level 2: Understand (explain/describe)
    if len(concepts) > 1:
        objectives.append(
            f"Understand: Explain in your own words the relationship between {concepts[0]} and {concepts[1]}."
        )
    elif term_list and len(term_list) > 1:
        objectives.append(
            f"Understand: Describe how {term_list[0]} and {term_list[1]} are connected in {subject_lower(subject_key)}."
        )
    else:
        objectives.append(
            f"Understand: Explain the main idea of {chapter_title} and why it matters in {subject_lower(subject_key)}."
        )

    # Level 3: Apply (use/demonstrate)
    if examples:
        objectives.append(
            f"Apply: Use the concept of {concepts[0] if concepts else chapter_title} to explain the real-world example: {examples[0]}."
        )
    elif subject_key in ("physics", "chemistry", "biology") and experiment:
        objectives.append(
            f"Apply: Demonstrate the concept through the experiment: {experiment[:100]}..."
        )
    else:
        objectives.append(
            f"Apply: Use the principles of {chapter_title} to solve a simple problem or analyze a new situation."
        )

    # Level 4: Analyze (compare/distinguish)
    if len(concepts) > 2:
        objectives.append(
            f"Analyze: Compare and contrast {concepts[0]}, {concepts[1]}, and {concepts[2]} to distinguish their unique features."
        )
    elif len(concepts) > 1:
        objectives.append(
            f"Analyze: Distinguish between {concepts[0]} and {concepts[1]} by examining their differences and similarities."
        )
    else:
        objectives.append(
            f"Analyze: Examine the different aspects of {chapter_title} and categorize them by their characteristics."
        )

    # Level 5: Evaluate/Create (judge/design)
    objectives.append(
        f"Create: Design or justify a real-life application of {concepts[0] if concepts else chapter_title} and explain its importance in {subject_lower(subject_key)}."
    )

    return objectives


# ===========================================================================
# 2. TEXTBOOK EXPLANATION (formal, structured)
# ===========================================================================

def build_textbook_explanation(topic: dict, chapter_title: str, subject_key: str) -> str:
    """Generate a comprehensive textbook-style explanation with structured sections."""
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
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]

    parts = []

    # Introduction
    intro = f"**{chapter_title}** is an important topic in {subject_display(subject_key)} for Class 6. "
    if detailed:
        intro += detailed.strip()
        if not intro.endswith("."):
            intro += "."
    else:
        intro += f"This chapter covers the fundamental ideas of {chapter_title}."
    parts.append(intro)

    # Definitions
    if defs:
        def_lines = ["\n**Definitions:**"]
        for term, desc in defs[:6]:
            if isinstance(desc, str):
                def_lines.append(f"- **{term}**: {desc}")
        parts.append("\n".join(def_lines))

    # Key concepts
    if concepts:
        concept_lines = ["\n**Key Concepts:**"]
        for c in concepts[:6]:
            concept_lines.append(f"- {c}")
        parts.append("\n".join(concept_lines))

    # Formulas/Relations
    if formulas:
        formula_lines = ["\n**Key Formulas / Relations:**"]
        for f in formulas[:5]:
            formula_lines.append(f"- {f}")
        parts.append("\n".join(formula_lines))

    # Examples
    if examples:
        ex_lines = ["\n**Examples:**"]
        for e in examples[:5]:
            ex_lines.append(f"- {e}")
        parts.append("\n".join(ex_lines))

    # Experiment
    if experiment:
        parts.append(f"\n**Experiment:** {experiment}")

    # Summary sentence
    if concepts:
        parts.append(
            f"\n**Summary:** {chapter_title} introduces the concepts of {', '.join(concepts[:4])}, "
            f"which are essential for understanding {subject_lower(subject_key)} at the Class 6 level."
        )

    return "\n\n".join(parts)


# ===========================================================================
# 3. SIMPLIFIED EXPLANATION (child-friendly with analogy)
# ===========================================================================

def build_simplified_explanation(topic: dict, chapter_title: str, subject_key: str) -> str:
    """Generate a child-friendly explanation with analogy and real-life connection."""
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]

    sentences = re.split(r"(?<=[.!?])\s+", detailed)
    simple = []
    for s in sentences:
        s = s.strip()
        if not s:
            continue
        if len(s) > 130:
            parts = s.split(", ")
            s = parts[0] + "."
            if len(parts) > 1:
                simple.append(s)
                s = " ".join(parts[1:]) + "."
        simple.append(s)

    intro = f"Let's understand **{chapter_title}** in simple words:\n\n"
    body = " ".join(simple[:6])

    # Analogy based on subject
    if concepts:
        analogy_map = {
            "physics": "like the rules that govern how things move and interact in the world around you",
            "chemistry": "like a recipe that tells us how different ingredients mix and change",
            "biology": "like the instruction manual that tells living things how to grow and work",
            "mathematics": "like a set of tools that help us count, measure, and solve puzzles",
        }
        analogy_desc = analogy_map.get(subject_key, "like something you see and use every day")
        analogy = (
            f"\n\n**Think of it like this:** Imagine {concepts[0]} is like something you see every day. "
            f"{chapter_title} is {analogy_desc}. "
        )
    else:
        analogy = f"\n\n**Think of it like this:** {chapter_title} is all around us in everyday life. "

    # Real-life connection
    if examples:
        connection = f" For example, {examples[0]}."
    else:
        connection = " You can find examples of this all around you!"

    # Why it matters
    closing = f"\n\n**Why is this important?** Understanding {chapter_title} helps you make sense of the world and prepares you for bigger ideas in {subject_lower(subject_key)}."

    return intro + body + analogy + connection + closing


# ===========================================================================
# 4. STORYTELLING SCRIPT (production-ready)
# ===========================================================================

def build_storytelling_script(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Production-ready storytelling script brief with three-act structure."""
    detailed = topic.get("detailed_content", "")
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        term_list = list(definitions.keys())
    else:
        term_list = []

    concept_name = concepts[0] if concepts else chapter_title
    subject = subject_lower(subject_key)

    # Three-act structure: Hook → Body → Conclusion
    scenes = [
        {
            "scene_number": 1,
            "scene_title": "HOOK — The Curious Beginning",
            "setting": "A bright, welcoming environment (classroom, garden, or home) that feels safe and friendly for young learners.",
            "characters": ["Narrator (warm, friendly voice)", "Curious Kid (optional, age 10-12)"],
            "dialogue": (
                f"Have you ever wondered about {concept_name}? Well, today we're going on an adventure to discover "
                f"the amazing world of {chapter_title}! I'm your guide, and together we'll unlock some cool secrets "
                f"about {subject}. Are you ready? Let's go!"
            ),
            "visual_direction": "Open with a vibrant animated title card. Show the narrator in a colorful environment. Use a 'zoom-in' effect on the topic name to create excitement.",
            "duration_seconds": 25,
            "tone": "Curious, energetic, inviting",
            "background_music": "Light, playful instrumental — soft piano or music box quality",
            "on_screen_text": f"Today's Adventure: {chapter_title}"
        },
        {
            "scene_number": 2,
            "scene_title": "BODY — Discovering the Concept",
            "setting": "A magical learning space where concepts come to life visually.",
            "characters": ["Narrator"],
            "dialogue": (
                f"So, what exactly is {concept_name}? Simply put, {detailed[:160] if detailed else f'{concept_name} is a key idea in {subject}.'} "
                f"Let me break it down for you..."
            ),
            "visual_direction": "Animate the key concept with simple, clear graphics. Use metaphors kids can relate to. Highlight key terms with on-screen text. One shot per sentence for clarity.",
            "duration_seconds": 40,
            "tone": "Informative, engaging, clear",
            "background_music": "Continue light background, slightly more upbeat",
            "on_screen_text": f"Key Idea: {concept_name}"
        },
    ]

    # Add definition scenes
    for i, (term, desc) in enumerate(list(definitions.items())[:2], start=3):
        if isinstance(desc, str):
            scenes.append({
                "scene_number": i,
                "scene_title": f"BODY — Understanding '{term}'",
                "setting": "A clean, focused visual space with the term displayed prominently.",
                "characters": ["Narrator"],
                "dialogue": f"Here's an important word: {term}. It means {desc}. See? Not so scary, right?",
                "visual_direction": f"Display '{term}' as a large heading. Show the definition below with a relevant illustration. Use color coding to highlight the term.",
                "duration_seconds": 20,
                "tone": "Clear, encouraging",
                "background_music": "Soft, steady background",
                "on_screen_text": f"{term}: {desc[:60]}..."
            })

    # Real-life examples scene
    if examples:
        scenes.append({
            "scene_number": len(scenes) + 1,
            "scene_title": "BODY — Seeing It in Real Life",
            "setting": "Real-world scenarios relevant to the topic.",
            "characters": ["Narrator"],
            "dialogue": (
                f"Now, you might be thinking — where do I see this in real life? Great question! "
                + (f"Look no further than {examples[0]}. " if examples else "")
                + (f"Another example is {examples[1]}. " if len(examples) > 1 else "")
                + "See? It's everywhere around you!"
            ),
            "visual_direction": "Show 2-3 relatable real-world examples with illustrations or short clips. Use split-screen to compare. Add labels to each example.",
            "duration_seconds": 35,
            "tone": "Relatable, enthusiastic",
            "background_music": "Warm, reassuring melody",
            "on_screen_text": "Real-World Examples"
        })

    # Experiment scene (science subjects)
    if experiment:
        scenes.append({
            "scene_number": len(scenes) + 1,
            "scene_title": "BODY — Let's Try It Ourselves",
            "setting": "A safe home or lab setting with simple, visible materials.",
            "characters": ["Narrator", "Demonstrator (hands visible)"],
            "dialogue": f"Here's the fun part — you can try this yourself! {experiment}",
            "visual_direction": "Step-by-step demonstration with clear close-ups of materials and actions. Add numbered steps and safety reminders on screen.",
            "duration_seconds": 50,
            "tone": "Exciting, hands-on, encouraging",
            "background_music": "Upbeat, curious tune",
            "on_screen_text": "Try This Experiment!"
        })

    # Conclusion scene
    scenes.append({
        "scene_number": len(scenes) + 1,
        "scene_title": "CONCLUSION — What We Learned Today",
        "setting": "Return to the opening setting, now filled with visual summaries.",
        "characters": ["Narrator"],
        "dialogue": (
            f"Wow! What an amazing journey! Today we discovered the world of {concept_name}. "
            f"Remember, {subject} is all around us, and now you know a little more about how it works. "
            f"Keep asking questions and stay curious — I'll see you in the next adventure! Bye!"
        ),
        "visual_direction": "Recap key points with animated summary cards. End with a friendly sign-off and a teaser for the next topic. Include a 'Well Done!' celebration graphic.",
        "duration_seconds": 25,
        "tone": "Encouraging, warm, celebratory",
        "background_music": "Gentle, uplifting conclusion melody",
        "on_screen_text": f"Key Takeaway: {concept_name}"
    })

    full_narration = " ".join(s["dialogue"] for s in scenes)

    return {
        "script_title": f"The Story of {chapter_title}",
        "target_audience": "ICSE Class 6 students (ages 11-12)",
        "estimated_total_duration_seconds": sum(s["duration_seconds"] for s in scenes),
        "estimated_word_count": len(full_narration.split()),
        "narration_style": "Conversational, warm, like a knowledgeable older sibling or favorite teacher. Pace: 130-150 wpm.",
        "three_act_structure": {
            "act_1_hook": "Scenes 1 — Grab attention, introduce the topic with curiosity",
            "act_2_body": "Scenes 2 to N-1 — Explain concepts, definitions, examples, experiment",
            "act_3_conclusion": "Final scene — Recap, celebrate learning, tease next topic"
        },
        "voice_recommendations": {
            "narrator": "Clear, warm, engaging voice. Moderate pace (130-150 words per minute). Emphasize key terms. Smile while speaking to add warmth.",
            "optional_character": "Younger, energetic voice if a child character is included."
        },
        "full_narration_transcript": full_narration,
        "scenes": scenes,
        "production_notes": [
            "Keep total runtime between 3-5 minutes for optimal student attention.",
            "Use consistent character designs and color palette throughout the series.",
            "Add subtitles/captions for accessibility and reinforcement.",
            "Include a 2-second pause between scenes for visual transitions.",
            "Ensure all scientific/technical terms are pronounced clearly and correctly.",
            "Follow one-shot-per-sentence guideline for visual clarity.",
            "Read the script aloud before recording to catch tongue twisters and gauge timing."
        ],
        "assets_to_prepare": [
            "Animated title card",
            "Character illustrations (narrator + optional kid)",
            "Concept graphics for each key term",
            "Real-world example illustrations",
            "Experiment demonstration footage or animation",
            "Summary/recap cards",
            "Background music tracks (5 mood variations)",
            "End screen with 'Next Topic' teaser"
        ]
    }


# ===========================================================================
# 5. STATIC VIDEO (production-ready storyboard)
# ===========================================================================

def build_static_video(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Production-ready static video storyboard with frames."""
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
            "Include end screen with 'Next Topic' preview and subscribe/call-to-action.",
            "Avoid text-heavy scenes — match narration to visuals."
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


# ===========================================================================
# 6. AUDIO NARRATION (production-ready podcast format)
# ===========================================================================

def build_audio_narration(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Production-ready audio narration brief in podcast script format."""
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
            "cue": "[MUSIC FADE IN — light, playful — 2s fade]",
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
            "cue": "[MUSIC FADE OUT — 2s fade]",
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
            "cue": "[MUSIC — very soft, under narration — -25dB]",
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
        "cue": "[MUSIC FADE IN — uplifting — 2s fade]",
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
        "audio_type": "Educational narration with music cues (podcast format)",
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
            "Include a 2-second silence at start and end for editing flexibility.",
            "Read the script aloud before recording to catch tongue twisters and gauge timing."
        ],
        "assets_to_prepare": [
            "Background music track 1 (light, playful) — intro",
            "Background music track 2 (uplifting) — outro",
            "Optional ambient sound effects (subtle)",
            "Voice recording of full script",
            "Audio editing (mixing, mastering)"
        ]
    }


# ===========================================================================
# 7. ILLUSTRATIONS (production-ready briefs)
# ===========================================================================

def build_illustrations(topic: dict, chapter_title: str, subject_key: str) -> list:
    """Production-ready illustration briefs — cover, labeled diagrams, process diagram, comparison, infographic."""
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
    formulas = topic.get("formulas", [])
    if isinstance(formulas, str):
        formulas = [f.strip() for f in formulas.split(";") if f.strip()]

    illustrations = []
    ill_id = 1

    # 1. Cover illustration
    illustrations.append({
        "illustration_id": ill_id,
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
    })
    ill_id += 1

    # 2. Labeled diagram for each key definition (up to 4)
    for term, desc in defs[:4]:
        if isinstance(desc, str):
            illustrations.append({
                "illustration_id": ill_id,
                "type": "labeled_diagram",
                "title": f"Diagram: {term}",
                "description": f"An educational labeled diagram illustrating '{term}'. {desc} "
                              f"Show the main structure/components with clear labels and callouts. "
                              f"Use color coding to distinguish different parts.",
                "style": "Educational diagram, clean and labeled, color-coded",
                "dimensions": "1200x800",
                "elements": [
                    f"Central subject: {term}",
                    "Labeled parts with leader lines",
                    "Brief descriptions next to each label",
                    "Color-coded sections for clarity"
                ]
            })
            ill_id += 1

    # 3. Process/flow diagram (if experiment or steps exist)
    if experiment:
        illustrations.append({
            "illustration_id": ill_id,
            "type": "process_diagram",
            "title": f"Process: {chapter_title} Experiment",
            "description": f"A step-by-step process/flow diagram showing the experiment: {experiment}. "
                          f"Use numbered boxes with arrows showing the sequence. Include materials and expected results.",
            "style": "Flowchart / step diagram, numbered, with arrows",
            "dimensions": "1600x900",
            "elements": [
                "Numbered step boxes in sequence",
                "Arrows showing flow/direction",
                "Materials list in a side panel",
                "Expected result / observation callout"
            ]
        })
        ill_id += 1

    # 4. Comparison diagram (if multiple concepts)
    if len(concepts) > 1:
        illustrations.append({
            "illustration_id": ill_id,
            "type": "comparison_diagram",
            "title": f"Comparison: {concepts[0]} vs {concepts[1]}",
            "description": f"A side-by-side comparison diagram showing the differences and similarities between "
                          f"'{concepts[0]}' and '{concepts[1]}'. Use a two-column layout with a Venn diagram or table.",
            "style": "Two-column comparison or Venn diagram",
            "dimensions": "1400x900",
            "elements": [
                f"Left column: {concepts[0]} features",
                f"Right column: {concepts[1]} features",
                "Shared characteristics in the middle (if Venn)",
                "Icons for quick visual reference"
            ]
        })
        ill_id += 1

    # 5. Formula/equation illustration (science/math subjects)
    if formulas:
        illustrations.append({
            "illustration_id": ill_id,
            "type": "formula_card",
            "title": f"Key Formula: {chapter_title}",
            "description": f"An illustrated formula/equation card showing: {'; '.join(formulas[:3])}. "
                          f"Display each formula large and clear, with variable definitions below.",
            "style": "Clean formula card with large equation and legend",
            "dimensions": "1200x800",
            "elements": [
                "Large, centered formula/equation",
                "Legend defining each variable/symbol",
                "Example calculation (optional)",
                "Subject-themed border/background"
            ]
        })
        ill_id += 1

    # 6. Real-world examples infographic
    if examples:
        illustrations.append({
            "illustration_id": ill_id,
            "type": "infographic",
            "title": "Real-World Examples",
            "description": f"An infographic showing real-world examples of the concept. "
                          f"Include {', '.join(str(e) for e in examples[:3])}. Use icons and short captions.",
            "style": "Infographic style, icon-based, vertical",
            "dimensions": "1080x1920 (vertical for social/mobile)",
            "elements": [
                "Icons representing each example",
                "Short captions under each icon",
                "Connecting visual flow",
                "Header: 'Where You See This'"
            ]
        })
        ill_id += 1

    return illustrations


# ===========================================================================
# IMPORTANT KEY POINTS (nested section)
# ===========================================================================

def _clean(s: str) -> str:
    """Clean up a definition/explanation string for use in answers."""
    if not s:
        return ""
    s = s.strip()
    # Remove leading "X is/are" redundancy if answer already starts with concept
    return s


def build_faqs(topic: dict, chapter_title: str, subject_key: str) -> list:
    """Generate 5 substantive FAQs with detailed, topic-specific answers drawn from definitions/content."""
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    detailed = topic.get("detailed_content", "")
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        term_list = list(definitions.keys())
        defs_dict = definitions
    else:
        term_list = []
        defs_dict = {}
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    first_concept = concepts[0] if concepts else chapter_title

    # FAQ 1: What is it? — use the actual definition if available, else detailed content
    if first_concept in defs_dict and isinstance(defs_dict[first_concept], str) and defs_dict[first_concept].strip():
        def_text = defs_dict[first_concept].strip()
        # Ensure it reads as a full answer
        if not def_text.endswith("."):
            def_text += "."
        answer1 = f"{first_concept} means {def_text}"
        if detailed and detailed not in def_text:
            answer1 += f" In this chapter on {chapter_title}, it is explained as: {detailed[:180].strip()}."
    elif detailed:
        answer1 = detailed[:280].strip()
        if not answer1.endswith("."):
            answer1 += "."
    else:
        answer1 = f"{first_concept} is a key concept in {subject_lower(subject_key)} that is covered in this chapter on {chapter_title}."

    # FAQ 2: Why important? — connect to subject and real life concretely
    if examples:
        ex_phrase = " such as " + "; ".join(str(e) for e in examples[:2]) + "."
    else:
        ex_phrase = " in the study of " + subject_lower(subject_key) + "."
    answer2 = (
        f"{first_concept} is important because it is a foundational idea in {subject_lower(subject_key)}{ex_phrase} "
        f"Without understanding {first_concept}, it becomes difficult to grasp later topics that build on it. "
        f"Mastering this concept helps you answer questions, solve problems, and connect what you learn to real-world situations."
    )

    # FAQ 3: Everyday life — concrete examples from the topic
    if examples:
        ex_list = "; ".join(str(e) for e in examples[:3])
        answer3 = (
            f"You can see {first_concept} in everyday life in several ways. "
            f"Real examples include: {ex_list}. "
            f"Once you know what to look for, you will notice {first_concept} around you — at home, in nature, and in everyday objects."
        )
    elif detailed:
        answer3 = (
            f"{first_concept} appears in many everyday situations. "
            f"From the content of this topic ({detailed[:120].strip()}...), you can find examples in your daily routine. "
            f"Try observing your surroundings to spot {first_concept} in action."
        )
    else:
        answer3 = (
            f"{first_concept} appears in many everyday situations. "
            f"Think about your daily routine and the world around you — {first_concept} plays a role in many of them. "
            f"Try observing your surroundings with this concept in mind!"
        )

    faqs = [
        {"question": f"What is {first_concept}?", "answer": answer1},
        {"question": f"Why is {first_concept} important to learn?", "answer": answer2},
        {"question": f"Where do we see {first_concept} in everyday life?", "answer": answer3},
    ]

    # FAQ 4: Difference between two concepts — use actual definitions
    if len(concepts) > 1:
        c1, c2 = concepts[0], concepts[1]
        d1 = defs_dict.get(c1, "").strip() if c1 in defs_dict else ""
        d2 = defs_dict.get(c2, "").strip() if c2 in defs_dict else ""
        diff = ""
        if d1 and d2:
            diff = f"{c1} means {d1} In contrast, {c2} means {d2}"
        elif d1:
            diff = f"{c1} means {d1} {c2}, on the other hand, is a related but distinct idea covered in this topic."
        elif detailed:
            diff = f"Both are part of {chapter_title}. {c1} focuses on one aspect while {c2} focuses on another, as explained in this chapter."
        answer4 = (
            f"{c1} and {c2} are both important in {subject_lower(subject_key)}, but they are not the same. {diff} "
            f"Learning the difference helps you understand {chapter_title} more deeply and avoid confusing the two."
        )
        faqs.append({"question": f"What is the difference between {c1} and {c2}?", "answer": answer4})
    elif term_list and len(term_list) > 1:
        d1 = defs_dict.get(term_list[0], "").strip() if term_list[0] in defs_dict else ""
        d2 = defs_dict.get(term_list[1], "").strip() if term_list[1] in defs_dict else ""
        diff = ""
        if d1 and d2:
            diff = f"{d1} {d2}"
        answer4 = (
            f"{term_list[0]} and {term_list[1]} are related concepts in {subject_lower(subject_key)}. "
            + (f"{diff} " if diff else f"{term_list[0]} refers to one aspect of {chapter_title}, while {term_list[1]} refers to another. ")
            + "Understanding both gives you a complete picture of the topic."
        )
        faqs.append({"question": f"What is the difference between {term_list[0]} and {term_list[1]}?", "answer": answer4})

    # FAQ 5: Simple example / experiment — concrete
    if experiment:
        answer5 = (
            f"Here's a simple way to see {first_concept} in action: {experiment} "
            f"Try this experiment (with supervision) to observe the concept yourself and confirm what you have learned."
        )
    elif examples:
        answer5 = (
            f"Sure! A simple example is: {examples[0]}. "
            f"This shows how {first_concept} works in a real situation you can relate to."
        )
    else:
        answer5 = (
            f"Sure! Think about everyday situations related to {chapter_title}. "
            f"{first_concept} shows up in many common activities — observe your surroundings to find examples."
        )
    faqs.append({"question": f"Can you give a simple example of {first_concept}?", "answer": answer5})

    return faqs


def build_question_bank(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Generate a substantive question bank aligned with Bloom's levels.
    MCQ distractors are drawn from actual concepts in the topic (not generic filler).
    """
    concepts = topic.get("key_concepts", [])
    if isinstance(concepts, str):
        concepts = [c.strip() for c in concepts.split(",") if c.strip()]
    detailed = topic.get("detailed_content", "")
    definitions = topic.get("definitions", {})
    if isinstance(definitions, dict):
        defs = list(definitions.items())
        defs_dict = definitions
    else:
        defs = []
        defs_dict = {}
    examples = topic.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    experiment = topic.get("experiment", "")

    first_concept = concepts[0] if concepts else chapter_title

    questions = {
        "multiple_choice": [],
        "true_false": [],
        "short_answer": [],
        "long_answer": [],
        "application": []
    }

    # --- Build a pool of plausible distractors from other concepts/terms in the topic ---
    distractor_pool = [c for c in concepts[1:5]] + [t for t in list(defs_dict.keys())[1:5]]
    distractor_pool = [d for d in distractor_pool if d != first_concept]

    def distractor(i):
        """Return a topic-relevant distractor, or a generic-but-plausible one."""
        if distractor_pool and i < len(distractor_pool):
            return distractor_pool[i]
        generic = [
            f"A concept from a different chapter of {subject_lower(subject_key)}",
            f"An unrelated term not covered in this topic",
            "A term from a completely different subject",
        ]
        return generic[i % len(generic)]

    # --- MCQs (3-4 options each, distractors from topic) ---
    # MCQ 1: Definition recall
    questions["multiple_choice"].append({
        "question": f"Which of the following best describes {first_concept}?",
        "options": [
            _clean(defs_dict.get(first_concept, "")) if first_concept in defs_dict else f"The concept explained in this chapter about {first_concept}",
            distractor(0),
            distractor(1),
            distractor(2)
        ],
        "correct_answer": 0,
        "difficulty": "easy",
        "bloom_level": "Remember"
    })

    # MCQ 2: Understanding significance
    questions["multiple_choice"].append({
        "question": f"Why is {first_concept} important in {subject_lower(subject_key)}?",
        "options": [
            f"It is a foundational concept that helps explain other ideas related to {chapter_title}",
            f"It is the same as {distractor(0) if distractor_pool else 'another unrelated term'}",
            "It has no significance in the subject",
            "It is only a historical term with no modern use"
        ],
        "correct_answer": 0,
        "difficulty": "medium",
        "bloom_level": "Understand"
    })

    # MCQ 3: Application / example
    if examples:
        questions["multiple_choice"].append({
            "question": f"Which of the following is an example of {first_concept}?",
            "options": [
                str(examples[0]),
                distractor(0) + " (an example of a different concept)",
                distractor(1) + " (unrelated to this topic)",
                "None of the above"
            ],
            "correct_answer": 0,
            "difficulty": "medium",
            "bloom_level": "Apply"
        })
    elif concepts:
        questions["multiple_choice"].append({
            "question": f"Which statement about {first_concept} is correct?",
            "options": [
                f"{first_concept} is related to {chapter_title} and is important in {subject_lower(subject_key)}",
                f"{first_concept} is the same as {distractor(0) if distractor_pool else 'an unrelated term'}",
                f"{first_concept} has no connection to {subject_lower(subject_key)}",
                "None of the above"
            ],
            "correct_answer": 0,
            "difficulty": "medium",
            "bloom_level": "Understand"
        })

    # MCQ 4: Comparison (if multiple concepts)
    if len(concepts) > 1:
        questions["multiple_choice"].append({
            "question": f"Which of these is NOT the same as {concepts[0]}?",
            "options": [
                concepts[0],
                concepts[1] if len(concepts) > 1 else distractor(0),
                concepts[2] if len(concepts) > 2 else distractor(1),
                distractor(0) if len(concepts) <= 2 else concepts[3] if len(concepts) > 3 else distractor(2)
            ],
            "correct_answer": 1,
            "difficulty": "medium",
            "bloom_level": "Analyze"
        })

    # --- True/False (factual recall from definitions, avoid absolutes) ---
    tf_count = 0
    for term, desc in defs[:2]:
        if isinstance(desc, str) and desc.strip():
            questions["true_false"].append({
                "question": f"{desc.strip()} (True/False)",
                "correct_answer": "True",
                "difficulty": "medium",
                "bloom_level": "Remember"
            })
            tf_count += 1
    # Add a false statement based on a common misconception
    questions["true_false"].append({
        "question": f"{first_concept} has no real-world applications and is only a theoretical idea. (True/False)",
        "correct_answer": "False",
        "difficulty": "easy",
        "bloom_level": "Understand"
    })
    tf_count += 1
    # Add another true statement if available
    if len(defs) > 2:
        term, desc = defs[2]
        if isinstance(desc, str) and desc.strip():
            questions["true_false"].append({
                "question": f"{desc.strip()} (True/False)",
                "correct_answer": "True",
                "difficulty": "medium",
                "bloom_level": "Remember"
            })
            tf_count += 1

    # --- Short answer (recall + application) ---
    if concepts:
        questions["short_answer"].append({
            "question": f"Define {first_concept} in your own words.",
            "expected_length": "2-3 sentences",
            "difficulty": "easy",
            "bloom_level": "Remember",
            "sample_answer": defs_dict.get(first_concept, "") if first_concept in defs_dict else detailed[:150]
        })
        questions["short_answer"].append({
            "question": f"List any three key features or characteristics of {first_concept}.",
            "expected_length": "Bullet points",
            "difficulty": "easy",
            "bloom_level": "Remember"
        })
        if len(concepts) > 1:
            questions["short_answer"].append({
                "question": f"Explain the difference between {concepts[0]} and {concepts[1]}.",
                "expected_length": "3-4 sentences",
                "difficulty": "medium",
                "bloom_level": "Analyze"
            })
        else:
            questions["short_answer"].append({
                "question": f"Explain why {first_concept} is important in {subject_lower(subject_key)}.",
                "expected_length": "3-4 sentences",
                "difficulty": "medium",
                "bloom_level": "Understand"
            })

    # --- Long answer (synthesis/evaluation) ---
    questions["long_answer"].append({
        "question": f"Explain {chapter_title} in detail with suitable examples.",
        "expected_length": "150-200 words",
        "difficulty": "hard",
        "marks": 5,
        "bloom_level": "Evaluate"
    })
    questions["long_answer"].append({
        "question": f"Describe the importance of {first_concept} in {subject_lower(subject_key)} with real-life examples.",
        "expected_length": "200-250 words",
        "difficulty": "hard",
        "marks": 5,
        "bloom_level": "Evaluate"
    })

    # --- Application (create/apply) ---
    if examples:
        questions["application"].append({
            "question": f"Using the example '{examples[0]}', explain how the concept of {first_concept} applies.",
            "difficulty": "hard",
            "marks": 5,
            "bloom_level": "Apply"
        })
    if experiment:
        questions["application"].append({
            "question": f"Describe the experiment '{experiment[:60]}...' and explain what it demonstrates about {first_concept}.",
            "difficulty": "hard",
            "marks": 5,
            "bloom_level": "Apply"
        })
    questions["application"].append({
        "question": f"Think of a situation in your daily life where {first_concept} is relevant. Describe it and explain the connection.",
        "difficulty": "hard",
        "marks": 5,
        "bloom_level": "Create"
    })

    return {
        "chapter": chapter_title,
        "total_questions": sum(len(v) for v in questions.values()),
        "questions": questions,
        "answer_key_available": True,
        "notes": "Answers to MCQs and True/False are provided. Short/Long answer keys should reference the textbook explanation and simplified explanation fields. Questions are aligned to Bloom's cognitive levels."
    }


def build_assessment_rubric(topic: dict, chapter_title: str, subject_key: str) -> dict:
    """Generate a 4-criterion analytic rubric."""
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
    """Build the nested Important Key Points section."""
    return {
        "FAQs": build_faqs(topic, chapter_title, subject_key),
        "Question Bank": build_question_bank(topic, chapter_title, subject_key),
        "Assessment Rubric": build_assessment_rubric(topic, chapter_title, subject_key)
    }


# ===========================================================================
# TOPIC & CHAPTER BUILDERS
# ===========================================================================

def transform_topic(topic: dict, chapter_title: str, subject_key: str, topic_idx: int) -> dict:
    """Transform a single topic into the final structure (only the 10 content fields)."""
    return {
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

    topic_names = [t.get("topic", f"Topic {i}") for i, t in enumerate(topics, 1)]

    return {
        "chapter_id": f"ch{chapter_idx:02d}-{slugify(chapter_title)}",
        "chapter_index": chapter_idx,
        "chapter": chapter_title,
        "total_topics": len(topics),
        "topic_names": topic_names,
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
        "curriculum_version": "2.0",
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
                "curriculum_version": "2.0",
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
        print("Usage: python transform_deep.py <class_source_dir> <class_number> <output_base_dir>")
        sys.exit(1)

    src_dir = sys.argv[1]
    grade = int(sys.argv[2])
    dest_dir = sys.argv[3]
    process_class(src_dir, grade, dest_dir)


if __name__ == "__main__":
    main()
