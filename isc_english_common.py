"""Shared ISC English (Paper 1: Language) chapters used by Class 11 and Class 12 builds.
Original study material — no textbook text is reproduced."""
from dataset_common import chapter as C

LANGUAGE = [
    C("Composition (Essay Writing)", "Paper 1 Language: argumentative, descriptive, narrative and reflective compositions of about 450–500 words.",
      d={"Argumentative essay": "Presents a position on an issue supported by reasons and evidence, addressing counter-arguments.", "Descriptive essay": "Creates a vivid picture of a person, place or experience using sensory detail.",
         "Narrative essay": "Tells a story with a clear sequence, setting, characters and climax.", "Reflective essay": "Explores the writer's thoughts and insights on an idea."},
      k={"structure": "Introduction with a hook and thesis, body paragraphs each with one main idea, and a conclusion that does not merely repeat.", "marking": "Content, organisation, expression and accuracy are assessed."},
      ex=[("How should an argumentative essay end?", "By reaffirming the position and summarising key reasons convincingly."), ("What is a topic sentence?", "The opening sentence that states a paragraph's main idea."),
          ("Name two techniques to open a composition.", "An anecdote or a striking question."), ("Why plan before writing?", "To organise ideas logically and stay within the word limit.")],
      et=[("Writing", "Coherence devices", "Linkers like 'however', 'consequently' and 'in contrast' guide readers through the argument.", ["cohesion"], [], [])]),
    C("Directed Writing", "Paper 1: article, speech, report, review, letter and other functional writing based on a given situation.",
      k={"format": "Each task has a fixed format: headline and byline for articles, salutation for speeches, title/date/place for reports.", "audience": "Tone and register must suit the audience and purpose."},
      ex=[("What does a report usually contain?", "Heading, by-line, date and place, and an objective account."), ("Give one feature of a speech.", "Direct address to the audience."), ("What tone suits a formal letter?", "Polite and concise."), ("What is a review?", "An evaluation of a book, film or event with a recommendation.")],
      et=[("Writing", "Register", "Formal register avoids contractions and slang; informal register is conversational.", ["register"], [], [])]),
    C("Proposal Writing", "Paper 1: writing a proposal with title, introduction, objectives, action plan and conclusion, based on a given situation.",
      k={"structure": "Title, introduction (background and need), objectives, list of measures/action plan, conclusion.", "style": "Clear, concise, in bullet points or short paragraphs as required."},
      ex=[("What should the introduction of a proposal state?", "The problem and why action is needed."), ("Should objectives be specific?", "Yes; measurable objectives are better."), ("Name the final section of a proposal.", "Conclusion."), ("Why use an action plan?", "It shows concrete steps to achieve objectives.")],
      et=[("Writing", "Feasibility", "Good proposals consider cost, time and responsibility for each step.", ["planning"], [], [])]),
    C("Grammar and Usage", "Paper 1: transformation of sentences, prepositions, tenses, phrasal verbs, conditionals and correction.",
      k={"transformation": "Rewrite sentences without changing meaning — e.g. 'No sooner … than', 'Hardly … when', 'Despite …'.", "conditionals": "Zero, first, second and third conditionals express facts, real possibilities, imaginary situations and past regrets."},
      ex=[("Rewrite: As soon as he arrived, it rained. (Begin: No sooner)", "No sooner had he arrived than it rained."), ("Rewrite: Though he was tired, he worked. (Begin: Despite)", "Despite being tired, he worked."),
          ("Fill the preposition: She is good ___ maths.", "at."), ("Correct: If I was you, I would go.", "If I were you, I would go."), ("Meaning of 'put up with'?", "Tolerate.")],
      et=[("Grammar", "Inversion", "Negative adverbials at the start of a sentence cause subject–auxiliary inversion: 'Never have I seen…'.", ["inversion"], [], [])]),
    C("Comprehension and Summary", "Paper 1: answering questions on an unseen passage and writing a summary.",
      k={"approach": "Skim for gist, scan for details, answer in own words, respect word limits.", "summary": "Identify key points, omit examples and repetition, write in continuous prose."},
      ex=[("What is the first step in summarising?", "Identifying the main points."), ("Should you copy sentences from the passage?", "No; use your own words as far as possible."), ("How to infer word meaning?", "Use context clues."), ("What is a gist?", "The central idea of a passage.")],
      et=[("Reading", "Inference questions", "Inference requires reading between the lines — use clues in the text rather than outside knowledge.", ["inference"], [], [])]),
]
