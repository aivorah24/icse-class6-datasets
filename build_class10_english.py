#!/usr/bin/env python3
"""
Build ICSE Class 10 English Language dataset in the same format as Class 6/7/8/9/10 Science.
Generates:
  - class10/english/icse_class10_english_complete.json
  - class10/english/icse_class10_english_rag.csv
  - class10/english/icse_class10_english_enriched_rag.csv

ICSE Class 10 English Language syllabus covers Grammar, Composition/Writing Skills,
and Comprehension. Chapters follow the ICSE Class 10 English Language curriculum.
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/pokee_claw_workspace_20261204/icse-class6-datasets/class10/english")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "Tenses: Present, Past, and Future",
        "definitions": {
            "Tense": "The form of a verb that shows the time of an action or state (past, present, or future).",
            "Present Tense": "A tense that expresses an action happening now, a habit, or a general truth.",
            "Past Tense": "A tense that expresses an action that has already happened or a state that existed before now.",
            "Future Tense": "A tense that expresses an action that will happen after now.",
            "Simple Present Tense": "Formed with the base verb (add -s/-es for 3rd person singular); used for habits, general truths, fixed schedules.",
            "Present Continuous Tense": "Formed with am/is/are + verb-ing; used for actions happening at the moment of speaking or temporary situations.",
            "Present Perfect Tense": "Formed with have/has + past participle; used for actions completed recently or with present relevance.",
            "Present Perfect Continuous Tense": "Formed with have/has been + verb-ing; used for actions that started in the past and continue to the present.",
            "Simple Past Tense": "Formed with the past form (V2) of the verb; used for completed actions in the past.",
            "Past Continuous Tense": "Formed with was/were + verb-ing; used for actions in progress at a past time.",
            "Past Perfect Tense": "Formed with had + past participle; used for an action completed before another past action.",
            "Past Perfect Continuous Tense": "Formed with had been + verb-ing; used for a continuous action up to a point in the past.",
            "Simple Future Tense": "Formed with will/shall + base verb; used for future actions, predictions, promises.",
            "Future Continuous Tense": "Formed with will/shall be + verb-ing; used for actions in progress at a future time.",
            "Future Perfect Tense": "Formed with will/shall have + past participle; used for actions completed before a future time.",
        },
        "key_concepts": {
            "signal_words_present": "Always, usually, often, sometimes, every day, now, at the moment indicate present tenses.",
            "signal_words_past": "Yesterday, last week, ago, in 2010, when I was young indicate past tenses.",
            "signal_words_future": "Tomorrow, next week, soon, later, in the future indicate future tenses.",
            "present_perfect_vs_simple_past": "Present perfect connects past to present (I have eaten); simple past is finished (I ate).",
            "past_perfect_sequence": "Past perfect shows which of two past actions happened first (When I arrived, the train had left).",
            "continuous_tenses": "Continuous tenses emphasize the ongoing nature of an action (is running, was sleeping).",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Fill in: 'She ___ (read) a book every evening.'", "answer": "reads (simple present — habit)"},
            {"question": "Fill in: 'They ___ (play) football when it started raining.'", "answer": "were playing (past continuous)"},
            {"question": "Fill in: 'I ___ (finish) my homework already.'", "answer": "have finished (present perfect)"},
        ],
        "exercises": [
            {"question": "Fill in: 'He ___ (go) to school every day.'", "answer": "goes"},
            {"question": "Fill in: 'Look! It ___ (snow).'", "answer": "is snowing"},
            {"question": "Fill in: 'We ___ (visit) Paris last summer.'", "answer": "visited"},
            {"question": "Fill in: 'She ___ (live) here since 2015.'", "answer": "has lived"},
            {"question": "Fill in: 'By the time we arrived, the movie ___ (start).'", "answer": "had started"},
            {"question": "Fill in: 'Tomorrow I ___ (meet) my friend.'", "answer": "will meet"},
            {"question": "Fill in: 'At 8 PM yesterday, I ___ (watch) TV.'", "answer": "was watching"},
            {"question": "Fill in: 'They ___ (wait) for an hour when the bus came.'", "answer": "had been waiting"},
            {"question": "Fill in: 'The sun ___ (rise) in the east.'", "answer": "rises (general truth)"},
            {"question": "Fill in: 'This time next week, we ___ (lie) on the beach.'", "answer": "will be lying"},
        ],
        "key_facts": [
            "There are 12 tenses in English: 3 times (past, present, future) × 4 aspects (simple, continuous, perfect, perfect continuous).",
            "Stative verbs (know, believe, love) are rarely used in continuous forms.",
            "Signal words (time markers) help identify the correct tense.",
        ],
        "enriched_topics": [
            {
                "topic": "Tense Formation Table",
                "sub_topic": "How to form each of the 12 tenses",
                "detailed_content": "Present Simple: V1/s (I play). Present Continuous: am/is/are + V-ing (I am playing). Present Perfect: have/has + V3 (I have played). Present Perfect Cont: have/has been + V-ing. Past Simple: V2 (I played). Past Continuous: was/were + V-ing. Past Perfect: had + V3. Past Perfect Cont: had been + V-ing. Future Simple: will + V1. Future Cont: will be + V-ing. Future Perfect: will have + V3.",
                "key_concepts": ["tense formation", "verb forms", "grammar"],
                "formulas": [],
                "examples": ["'She works' (present simple)", "'She is working' (present continuous)"],
                "experiment": "Write the same verb (e.g., 'eat') in all 12 tenses.",
            },
            {
                "topic": "Present Perfect vs Simple Past",
                "sub_topic": "When to use each tense",
                "detailed_content": "Present Perfect: action has present relevance, no specific time, experience (I have been to India). Simple Past: action finished at a specific time in the past (I went to India in 2019). Key difference: present perfect = unfinished/unspecified time; simple past = finished/specified time.",
                "key_concepts": ["present perfect", "simple past", "difference"],
                "formulas": [],
                "examples": ["'I have lost my key' (still lost) vs 'I lost my key yesterday' (specific time)"],
                "experiment": "Write 5 sentences in present perfect and 5 in simple past about your experiences.",
            },
            {
                "topic": "Sequence of Tenses in Narration",
                "sub_topic": "How tenses work together in stories",
                "detailed_content": "In narration, past tenses dominate. Simple past for main events, past continuous for background/actions in progress, past perfect for earlier events. Example: 'I was walking (past continuous) when I saw (simple past) a dog. The dog had bitten (past perfect) someone earlier.'",
                "key_concepts": ["narration", "tense sequence", "storytelling"],
                "formulas": [],
                "examples": ["'She was reading when the phone rang.'"],
                "experiment": "Write a 5-sentence story using simple past, past continuous, and past perfect.",
            },
        ],
    },
    {
        "id": 2,
        "title": "Modals: Can, Could, May, Might, Must, Should, Will, Would, Shall, Ought to",
        "definitions": {
            "Modal verb": "A helping verb that expresses ability, possibility, permission, obligation, or advice (e.g., can, must, should).",
            "Can": "A modal expressing ability, permission, or possibility in the present.",
            "Could": "Past form of 'can'; also used for polite requests, suggestions, and hypothetical situations.",
            "May": "A modal expressing permission, possibility, or wish (e.g., 'May I come in?').",
            "Might": "Past form of 'may'; expresses weaker possibility or suggestion.",
            "Must": "A modal expressing strong obligation, necessity, or certainty.",
            "Should": "A modal expressing advice, recommendation, or mild obligation.",
            "Will": "A modal expressing future tense, willingness, or promise.",
            "Would": "Past form of 'will'; used for polite requests, hypotheticals, and habits in the past.",
            "Shall": "A modal used with 'I' and 'we' for future, suggestions, or offers (more formal/British).",
            "Ought to": "A semi-modal expressing moral obligation or advice (similar to 'should').",
        },
        "key_concepts": {
            "ability": "Can = present ability ('I can swim'); Could = past ability ('I could swim when I was young').",
            "permission": "Can/May = ask/give permission ('Can I leave?'); Could/Might = more polite.",
            "possibility": "May/Might = possible ('It may rain'); Must = near certainty ('He must be tired').",
            "obligation": "Must = strong necessity ('You must wear a seatbelt'); Should/Ought to = advice ('You should study').",
            "offers_suggestions": "Shall = offer/suggestion ('Shall I help?'); Would = polite request ('Would you mind?').",
            "no_infinitive": "Modals have no 'to' (except ought to), no -s, -ing, or -ed forms; followed by base verb.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Fill in: 'You ___ wear a helmet while riding a bike.' (obligation)", "answer": "must / should"},
            {"question": "Fill in: '___ I borrow your pen?' (polite request)", "answer": "Can / Could / May"},
            {"question": "Fill in: 'It ___ rain later; the sky is dark.' (possibility)", "answer": "may / might"},
        ],
        "exercises": [
            {"question": "Fill in: 'She ___ speak three languages.' (ability)", "answer": "can"},
            {"question": "Fill in: 'You ___ see a doctor about that cough.' (advice)", "answer": "should / ought to"},
            {"question": "Fill in: '___ you please pass the salt?' (polite request)", "answer": "Could / Would"},
            {"question": "Fill in: 'He ___ be at home; his car is parked outside.' (certainty)", "answer": "must"},
            {"question": "Fill in: 'We ___ go to the party tomorrow.' (future)", "answer": "will / shall"},
            {"question": "Fill in: '___ it be true?' (possibility)", "answer": "Can / Could / May / Might"},
            {"question": "Fill in: 'You ___ not park here.' (prohibition)", "answer": "must / can"},
            {"question": "Fill in: 'I ___ swim when I was five.' (past ability)", "answer": "could"},
            {"question": "Fill in: '___ we go for a walk?' (suggestion)", "answer": "Shall / Should"},
            {"question": "Fill in: 'You ___ respect your elders.' (moral obligation)", "answer": "should / ought to / must"},
        ],
        "key_facts": [
            "Modals are always followed by the base form of the main verb (no 'to' except 'ought to').",
            "Modals do not change form for person or number (he can, not he cans).",
            "'Must' has no past form; 'had to' is used for past obligation.",
        ],
        "enriched_topics": [
            {
                "topic": "Modal Functions Table",
                "sub_topic": "What each modal expresses with examples",
                "detailed_content": "Can: ability (I can run), permission (Can I go?), possibility (It can get cold). Could: past ability (I could run fast), polite request (Could you help?), suggestion (You could try). May: permission (May I leave?), possibility (It may snow). Might: weak possibility (It might rain). Must: obligation (You must stop), certainty (She must be busy). Should: advice (You should rest). Would: polite (Would you mind?), habit (He would read daily).",
                "key_concepts": ["modal", "function", "usage"],
                "formulas": [],
                "examples": ["'Can you help me?' (request)", "'You must wear a mask.' (obligation)"],
                "experiment": "Write one sentence for each modal expressing ability, permission, and obligation.",
            },
            {
                "topic": "Modals of Obligation and Advice",
                "sub_topic": "Must, should, ought to, have to",
                "detailed_content": "Must = internal obligation (I must study). Have to = external obligation (I have to wear a uniform). Should/Ought to = advice (You should see a doctor). Must not = prohibition (You must not smoke here). Should not = advice against (You shouldn't eat too much).",
                "key_concepts": ["obligation", "advice", "prohibition"],
                "formulas": [],
                "examples": ["'Students must not use phones in class.'", "'You should exercise daily.'"],
                "experiment": "Write 5 rules for a school using must/must not/should.",
            },
            {
                "topic": "Modals of Possibility and Certainty",
                "sub_topic": "May, might, could, must",
                "detailed_content": "May/Might/Could = possibility (It may/might/could rain). Must = logical certainty (He must be at home). Can't = logical certainty negative (He can't be at home — his car is gone). The degree of certainty: must (95%) > may/might/could (50%) > can't (95% impossible).",
                "key_concepts": ["possibility", "certainty", "deduction"],
                "formulas": [],
                "examples": ["'She must be tired after the long journey.'", "'It might snow tonight.'"],
                "experiment": "Make deductions about 5 situations using must/can't/might.",
            },
        ],
    },
    {
        "id": 3,
        "title": "Reported Speech (Direct and Indirect Speech)",
        "definitions": {
            "Direct speech": "Quoting the exact words of a speaker, enclosed in quotation marks (e.g., He said, 'I am happy.')",
            "Indirect (Reported) speech": "Reporting the meaning of what someone said without using their exact words (e.g., He said that he was happy.)",
            "Reporting verb": "The verb used to introduce reported speech (e.g., said, told, asked, requested).",
            "Reporting clause": "The part of the sentence that tells who spoke and how (e.g., 'She said to me').",
            "Quoted speech": "The exact words spoken, within quotation marks in direct speech.",
            "Backshift": "Moving the tense one step back in reported speech (present → past).",
        },
        "key_concepts": {
            "tense_changes": "Present simple → past simple; Present continuous → past continuous; Present perfect → past perfect; Will → would; Can → could; May → might; Must → had to.",
            "pronoun_changes": "First person pronouns change according to the subject of the reporting verb; second person according to the object.",
            "time_place_changes": "Now → then; Today → that day; Tomorrow → the next day; Here → there; This → that; Come → go.",
            "say_vs_tell": "Say (to) + clause; Tell + object + clause (Tell me that...).",
            "questions_in_reported": "Use 'asked' + if/whether (yes/no) or wh- word; change to statement word order; no auxiliary 'do'.",
            "commands_requests": "Use 'told/asked/requested + object + to + verb' (He told me to wait).",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Change to indirect: He said, 'I am tired.'", "answer": "He said that he was tired."},
            {"question": "Change to indirect: She said to me, 'Where do you live?'", "answer": "She asked me where I lived."},
            {"question": "Change to indirect: The teacher said, 'Open your books.'", "answer": "The teacher told the students to open their books."},
        ],
        "exercises": [
            {"question": "Change: He said, 'I will come tomorrow.'", "answer": "He said that he would come the next day."},
            {"question": "Change: She said, 'I have finished my work.'", "answer": "She said that she had finished her work."},
            {"question": "Change: He said to me, 'Are you happy?'", "answer": "He asked me if/whether I was happy."},
            {"question": "Change: The doctor said, 'Take rest.'", "answer": "The doctor advised/told me to take rest."},
            {"question": "Change: She said, 'I can swim.'", "answer": "She said that she could swim."},
            {"question": "Change: He said, 'It is raining now.'", "answer": "He said that it was raining then."},
            {"question": "Change: Mother said, 'Do your homework.'", "answer": "Mother told me to do my homework."},
            {"question": "Change: He said, 'I visited Paris last year.'", "answer": "He said that he had visited Paris the previous year."},
            {"question": "Change: She asked, 'What is your name?'", "answer": "She asked what my name was."},
            {"question": "Change: The teacher said, 'The earth is round.'", "answer": "The teacher said that the earth is round (universal truth — no tense change)."},
        ],
        "key_facts": [
            "Universal truths and habitual facts do not change tense in reported speech.",
            "If the reporting verb is in present/future, the tense of the reported speech does not change.",
            "Exclamatory sentences are reported using verbs like 'exclaimed with joy/sorrow'.",
        ],
        "enriched_topics": [
            {
                "topic": "Tense Change Rules Table",
                "sub_topic": "How tenses shift in reported speech",
                "detailed_content": "Present Simple → Past Simple (I play → he said he played). Present Continuous → Past Continuous (I am playing → he said he was playing). Present Perfect → Past Perfect (I have played → he said he had played). Present Perfect Continuous → Past Perfect Continuous. Past Simple → Past Perfect (I played → he said he had played). Will → Would, Can → Could, May → Might, Must → Had to.",
                "key_concepts": ["tense shift", "backshift", "reported speech"],
                "formulas": [],
                "examples": ["'I eat apples' → He said he ate apples.", "'I will go' → He said he would go."],
                "experiment": "Convert 10 direct speech sentences in present tense to indirect speech.",
            },
            {
                "topic": "Reporting Questions and Commands",
                "sub_topic": "How to report interrogative and imperative sentences",
                "detailed_content": "Yes/No questions: Use asked + if/whether + statement order. Wh- questions: Use asked + wh- word + statement order (no 'do/does/did'). Commands: Use told/asked/ordered/requested + object + to + base verb. Negative commands: told + not to + verb.",
                "key_concepts": ["questions", "commands", "reporting"],
                "formulas": [],
                "examples": ["'Do you like tea?' → He asked if I liked tea.", "'Sit down' → He told me to sit down."],
                "experiment": "Convert 5 questions and 5 commands to reported speech.",
            },
            {
                "topic": "Exceptions and Special Cases",
                "sub_topic": "When tense does NOT change in reported speech",
                "detailed_content": "1. Universal truths: 'The sun rises in the east' → He said the sun rises in the east. 2. Reporting verb in present/future: He says, 'I am busy' → He says he is busy. 3. Habitual facts. 4. When the reported situation is still true at the time of reporting (optional change).",
                "key_concepts": ["exceptions", "universal truth", "no backshift"],
                "formulas": [],
                "examples": ["'Water boils at 100°C' → She said water boils at 100°C."],
                "experiment": "Find 5 universal truths and report them without changing tense.",
            },
        ],
    },
    {
        "id": 4,
        "title": "Active and Passive Voice",
        "definitions": {
            "Active voice": "A sentence where the subject performs the action (e.g., 'The cat chased the mouse.')",
            "Passive voice": "A sentence where the subject receives the action (e.g., 'The mouse was chased by the cat.')",
            "Agent": "The doer of the action, introduced by 'by' in passive voice.",
            "Transitive verb": "A verb that takes a direct object (can be made passive).",
            "Intransitive verb": "A verb that does not take a direct object (cannot be made passive).",
            "Auxiliary 'be'": "The helping verb used to form passive voice (am, is, are, was, were, be, being, been).",
        },
        "key_concepts": {
            "basic_rule": "Object of active becomes subject of passive; add appropriate form of 'be' + past participle; subject of active becomes agent (by...).",
            "tense_passive_forms": "Present simple: am/is/are + V3. Past simple: was/were + V3. Present perfect: have/has been + V3. Past perfect: had been + V3. Future: will be + V3. Continuous: am/is/are being + V3.",
            "modal_passive": "Modal + be + past participle (can be done, should be followed, must be obeyed).",
            "two_objects": "With verbs like give, tell, show — either object can become subject (He gave me a book → I was given a book / A book was given to me).",
            "intransitive_no_passive": "Verbs like sleep, arrive, die, happen cannot be made passive (no object).",
            "by_phrase_optional": "The agent is omitted when unknown or unimportant (The thief was arrested).",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Change to passive: 'The chef cooked the meal.'", "answer": "The meal was cooked by the chef."},
            {"question": "Change to passive: 'They are building a house.'", "answer": "A house is being built by them."},
            {"question": "Change to passive: 'Someone has stolen my bag.'", "answer": "My bag has been stolen."},
        ],
        "exercises": [
            {"question": "Change: 'She writes a letter.'", "answer": "A letter is written by her."},
            {"question": "Change: 'He will finish the work.'", "answer": "The work will be finished by him."},
            {"question": "Change: 'They had completed the project.'", "answer": "The project had been completed by them."},
            {"question": "Change: 'You must obey the rules.'", "answer": "The rules must be obeyed."},
            {"question": "Change: 'The rain is damaging the crops.'", "answer": "The crops are being damaged by the rain."},
            {"question": "Change: 'Who wrote this book?'", "answer": "By whom was this book written?"},
            {"question": "Change: 'People speak English worldwide.'", "answer": "English is spoken worldwide."},
            {"question": "Change: 'She gave me a gift.'", "answer": "I was given a gift by her. / A gift was given to me by her."},
            {"question": "Change: 'Someone is cleaning the room.'", "answer": "The room is being cleaned."},
            {"question": "Change: 'They should respect the elderly.'", "answer": "The elderly should be respected."},
        ],
        "key_facts": [
            "Only sentences with transitive verbs (direct object) can be changed to passive.",
            "Passive voice is used when the doer is unknown, obvious, or unimportant.",
            "Interrogative and imperative sentences can also be changed to passive.",
        ],
        "enriched_topics": [
            {
                "topic": "Passive Voice by Tense",
                "sub_topic": "Formula and examples for each tense",
                "detailed_content": "Present Simple: am/is/are + V3 (The book is read). Present Continuous: am/is/are being + V3 (The book is being read). Present Perfect: have/has been + V3 (The book has been read). Past Simple: was/were + V3 (The book was read). Past Continuous: was/were being + V3 (The book was being read). Past Perfect: had been + V3 (The book had been read). Future: will be + V3 (The book will be read).",
                "key_concepts": ["passive", "tense", "form"],
                "formulas": [],
                "examples": ["Active: 'They build houses.' Passive: 'Houses are built.'"],
                "experiment": "Convert one active sentence into passive for each of the 8 tenses.",
            },
            {
                "topic": "Passive with Modals and Infinitives",
                "sub_topic": "How to form passive with modal verbs",
                "detailed_content": "Modal + be + past participle: can be done, could be done, may be done, might be done, must be done, should be done, ought to be done, will be done, would be done, shall be done. Infinitive passive: to be done. Gerund passive: being done / having been done.",
                "key_concepts": ["modal passive", "infinitive passive", "gerund passive"],
                "formulas": [],
                "examples": ["'You must do it' → 'It must be done.'", "'I want to finish it' → 'I want it to be finished.'"],
                "experiment": "Convert 10 sentences with modals to passive voice.",
            },
            {
                "topic": "Special Cases in Passive Voice",
                "sub_topic": "Questions, imperatives, and double objects",
                "detailed_content": "Questions: 'Do you know him?' → 'Is he known to you?' Wh- questions: 'Who broke the glass?' → 'By whom was the glass broken?' Imperatives: 'Close the door' → 'Let the door be closed.' Double object: 'He gave me a pen' → 'I was given a pen' or 'A pen was given to me.'",
                "key_concepts": ["special cases", "questions", "imperatives"],
                "formulas": [],
                "examples": ["'Please help me' → 'Let me be helped, please.'"],
                "experiment": "Convert 5 questions and 5 commands to passive voice.",
            },
        ],
    },
    {
        "id": 5,
        "title": "Degrees of Comparison (Adjectives)",
        "definitions": {
            "Adjective": "A word that describes or modifies a noun (e.g., big, beautiful, intelligent).",
            "Positive degree": "The base form of an adjective describing one thing (e.g., big, tall).",
            "Comparative degree": "Compares two things, usually with '-er' or 'more' (e.g., bigger, more beautiful).",
            "Superlative degree": "Compares three or more things, usually with '-est' or 'most' (e.g., biggest, most beautiful).",
            "Irregular comparison": "Adjectives that do not follow the -er/-est or more/most pattern (e.g., good, better, best).",
        },
        "key_concepts": {
            "one_syllable": "Add -er/-est (tall → taller → tallest). If ends in e, add -r/-st (large → larger → largest).",
            "consonant_y": "Change y to i and add -er/-est (happy → happier → happiest).",
            "CVC_doubling": "One vowel + one consonant at end: double consonant (big → bigger → biggest).",
            "two_or_more_syllables": "Use more/most (beautiful → more beautiful → most beautiful).",
            "irregular_adjectives": "good/well → better → best; bad → worse → worst; much/many → more → most; little → less → least; far → farther/further → farthest/furthest.",
            "as...as": "Positive comparison: 'as tall as'; not so/as...as for negative.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Give the comparative and superlative of 'happy'.", "answer": "happier, happiest"},
            {"question": "Give the comparative and superlative of 'good'.", "answer": "better, best"},
            {"question": "Complete: 'Ravi is ___ (tall) than his brother.'", "answer": "taller"},
        ],
        "exercises": [
            {"question": "Positive, comparative, superlative of 'big'.", "answer": "big, bigger, biggest"},
            {"question": "Positive, comparative, superlative of 'beautiful'.", "answer": "beautiful, more beautiful, most beautiful"},
            {"question": "Positive, comparative, superlative of 'bad'.", "answer": "bad, worse, worst"},
            {"question": "Positive, comparative, superlative of 'little'.", "answer": "little, less, least"},
            {"question": "Complete: 'This is the ___ (interesting) book I have read.'", "answer": "most interesting"},
            {"question": "Complete: 'She is ___ (intelligent) than her sister.'", "answer": "more intelligent"},
            {"question": "Positive, comparative, superlative of 'far'.", "answer": "far, farther/further, farthest/furthest"},
            {"question": "Complete: 'Mount Everest is the ___ (high) mountain in the world.'", "answer": "highest"},
            {"question": "Positive, comparative, superlative of 'thin'.", "answer": "thin, thinner, thinnest"},
            {"question": "Complete: 'He is not ___ (smart) as his brother.'", "answer": "as smart"},
        ],
        "key_facts": [
            "Adjectives with 2+ syllables (except those ending in -y) typically use more/most.",
            "Some adjectives have two forms for comparative/superlative (farther/further).",
            "Double comparison is incorrect (more better, most best).",
        ],
        "enriched_topics": [
            {
                "topic": "Rules for Forming Comparison",
                "sub_topic": "Step-by-step rules with examples",
                "detailed_content": "1. One syllable: add -er/-est (fast → faster → fastest). 2. Ends in e: add -r/-st (nice → nicer → nicest). 3. CVC: double final consonant (hot → hotter → hottest). 4. Consonant + y: change y to i (happy → happier → happiest). 5. Two+ syllables: use more/most (careful → more careful → most careful). 6. Irregular: memorize (good → better → best).",
                "key_concepts": ["comparison rules", "adjective forms", "grammar"],
                "formulas": [],
                "examples": ["'big → bigger → biggest'", "'careful → more careful → most careful'"],
                "experiment": "List 20 adjectives and write all three degrees.",
            },
            {
                "topic": "Irregular Adjectives List",
                "sub_topic": "Common adjectives with irregular comparison",
                "detailed_content": "Good/Well → Better → Best. Bad/Badly → Worse → Worst. Much/Many → More → Most. Little → Less → Least. Far → Farther/Further → Farthest/Furthest. Old → Older/Older → Oldest/Eld (elder/eldest for family). Late → Later → Latest/Last.",
                "key_concepts": ["irregular", "comparison", "memorization"],
                "formulas": [],
                "examples": ["'This is the best cake I have ever tasted.'"],
                "experiment": "Write 10 sentences using irregular adjectives in all three degrees.",
            },
            {
                "topic": "Comparative Structures",
                "sub_topic": "Different ways to make comparisons",
                "detailed_content": "1. -er than: 'She is taller than me.' 2. more...than: 'He is more patient than her.' 3. as...as: 'He is as tall as his father.' 4. not so/as...as: 'He is not as tall as his father.' 5. the...-est / the most: 'She is the smartest student.' 6. comparative + and + comparative: 'It is getting colder and colder.' 7. the + comparative, the + comparative: 'The older, the wiser.'",
                "key_concepts": ["comparative structures", "as...as", "double comparative"],
                "formulas": [],
                "examples": ["'The more you practice, the better you get.'"],
                "experiment": "Write 5 sentences using 'the...the...' comparative structure.",
            },
        ],
    },
    {
        "id": 6,
        "title": "Determiners (Articles, Demonstratives, Quantifiers, Possessives)",
        "definitions": {
            "Determiner": "A word placed before a noun to clarify, quantify, or specify it (e.g., the, a, some, this, my).",
            "Article": "A determiner (a, an, the) that introduces a noun; 'a/an' = indefinite, 'the' = definite.",
            "Demonstrative": "A determiner that points to specific things (this, that, these, those).",
            "Quantifier": "A determiner expressing quantity (some, any, many, few, several, much, little).",
            "Possessive": "A determiner showing ownership (my, your, his, her, its, our, their).",
            "Distributive": "A determiner referring to members of a group individually (each, every, either, neither).",
        },
        "key_concepts": {
            "a_vs_an": "Use 'a' before consonant sounds; 'an' before vowel sounds (a book, an apple, a university, an hour).",
            "definite_the": "Use 'the' for specific/known nouns, superlatives, ordinals, unique things (the sun, the best).",
            "zero_article": "No article with general plural/uncountable nouns, proper nouns, meals, languages.",
            "this_that": "This/these = near; that/those = far. This/these = singular/plural present; that/those = singular/plural past/far.",
            "some_any": "Some = affirmative; any = negative/questions. Some can be used in polite offers/requests.",
            "many_much_few_little": "Many/few = countable; much/little = uncountable. A few/a little = some (positive); few/little = almost none (negative).",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Fill in: 'She is ___ honest woman.'", "answer": "an (h is silent, vowel sound)"},
            {"question": "Fill in: 'I have ___ books on the table.' (affirmative)", "answer": "some"},
            {"question": "Fill in: '___ students passed the exam.' (near, plural)", "answer": "These"},
        ],
        "exercises": [
            {"question": "Fill in: 'He is ___ university student.'", "answer": "a (university starts with 'y' sound)"},
            {"question": "Fill in: '___ water is essential for life.'", "answer": "No article (general uncountable)"},
            {"question": "Fill in: 'I don't have ___ money.'", "answer": "any"},
            {"question": "Fill in: 'There are ___ apples in the basket.' (a small number, positive)", "answer": "a few"},
            {"question": "Fill in: '___ book you gave me is interesting.' (specific)", "answer": "The / That"},
            {"question": "Fill in: 'She has ___ patience.' (uncountable, positive)", "answer": "some / a little"},
            {"question": "Fill in: '___ of the two options is correct.'", "answer": "Either / Neither"},
            {"question": "Fill in: '___ student must bring a pen.'", "answer": "Each / Every"},
            {"question": "Fill in: 'I saw ___ elephant at the zoo.'", "answer": "an"},
            {"question": "Fill in: '___ mountains are covered with snow.' (specific)", "answer": "The"},
        ],
        "key_facts": [
            "The definite article 'the' is the most commonly used word in English.",
            "Some determiners work with countable nouns, others with uncountable, and some with both.",
            "Articles are not used before names of meals, sports, subjects, and most proper nouns.",
        ],
        "enriched_topics": [
            {
                "topic": "Article Usage Rules",
                "sub_topic": "When to use a, an, the, or no article",
                "detailed_content": "A/An: first mention, general singular countable (a dog). The: specific, second mention, unique (the moon), superlatives (the best), ordinals (the first), musical instruments (play the piano). No article: general plurals/uncountables (Dogs are loyal), proper nouns (India), languages (Hindi), meals (breakfast), sports (cricket), titles + name (Doctor Smith).",
                "key_concepts": ["articles", "a/an/the", "usage"],
                "formulas": [],
                "examples": ["'I saw a cat. The cat was black.'"],
                "experiment": "Write 10 sentences using a, an, the, and zero article correctly.",
            },
            {
                "topic": "Quantifiers Chart",
                "sub_topic": "Which quantifiers go with countable vs uncountable nouns",
                "detailed_content": "Countable: many, few, a few, several, a number of. Uncountable: much, little, a little, a great deal of. Both: some, any, most, all, enough, plenty of. Positive: some, a few, a little. Negative: any, few, little. Large amount: many/much, a lot of, lots of.",
                "key_concepts": ["quantifiers", "countable", "uncountable"],
                "formulas": [],
                "examples": ["'Many people' (countable), 'Much water' (uncountable)"],
                "experiment": "Fill in 15 blanks with the correct quantifier.",
            },
            {
                "topic": "Demonstratives and Possessives",
                "sub_topic": "Pointing and ownership determiners",
                "detailed_content": "Demonstratives: This (near singular), That (far singular), These (near plural), Those (far plural). Possessives: My, Your, His, Her, Its, Our, Their. Demonstrative + noun agreement: This book, These books, That car, Those cars. Possessives agree with the owner, not the object (Her books, Their house).",
                "key_concepts": ["demonstratives", "possessives", "agreement"],
                "formulas": [],
                "examples": ["'This is my book. Those are their books.'"],
                "experiment": "Write 10 sentences using demonstratives and possessives.",
            },
        ],
    },
    {
        "id": 7,
        "title": "Concord (Subject-Verb Agreement)",
        "definitions": {
            "Concord": "The agreement between the subject and the verb in number and person.",
            "Singular subject": "A subject referring to one person, thing, or idea (takes a singular verb).",
            "Plural subject": "A subject referring to more than one (takes a plural verb).",
            "Third person": "He, she, it (singular) and they (plural); in present tense, third person singular adds -s/-es.",
            "Collective noun": "A noun referring to a group (team, family, committee, audience).",
        },
        "key_concepts": {
            "basic_rule": "Singular subject → singular verb; Plural subject → plural verb (The boy runs; The boys run).",
            "compound_subject_and": "Two subjects joined by 'and' take a plural verb (Tom and Jerry are friends).",
            "either_neither": "Either/neither + singular noun → singular verb; Either of + plural → singular.",
            "with_together_with": "Subject + with/along with/together with/as well as → verb agrees with main subject (e.g. The teacher, along with students, is...).",
            "collective_nouns": "If the group acts as one → singular (The team is winning); if individuals act separately → plural (The team are arguing).",
            "uncountable_nouns": "Treated as singular (Water is precious; Information is useful).",
            "plural_form_singular_meaning": "News, physics, mathematics, politics → singular (The news is good).",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Fill in: 'The list of items ___ on the table.'", "answer": "is (subject is 'list', not 'items')"},
            {"question": "Fill in: 'Neither of the boys ___ present.'", "answer": "is"},
            {"question": "Fill in: 'Bread and butter ___ my favorite breakfast.'", "answer": "is (one item/idea)"},
        ],
        "exercises": [
            {"question": "Fill in: 'The committee ___ divided in its opinions.'", "answer": "is"},
            {"question": "Fill in: 'The police ___ investigating the case.'", "answer": "are"},
            {"question": "Fill in: 'Each of the students ___ a book.'", "answer": "has"},
            {"question": "Fill in: 'Neither John nor his friends ___ coming.'", "answer": "are (nearest subject rule)"},
            {"question": "Fill in: 'The news ___ shocking.'", "answer": "is"},
            {"question": "Fill in: 'Ten miles ___ a long distance.'", "answer": "is (amount as one unit)"},
            {"question": "Fill in: 'The jury ___ reached a verdict.'", "answer": "has (acting as one)"},
            {"question": "Fill in: 'Mathematics ___ my favorite subject.'", "answer": "is"},
            {"question": "Fill in: 'The crew ___ working hard.'", "answer": "is / are (both acceptable depending on meaning)"},
            {"question": "Fill in: 'One of the boys ___ absent.'", "answer": "is"},
        ],
        "key_facts": [
            "The nearest subject rule applies with 'either/or' and 'neither/nor'.",
            "Some nouns look plural but are singular (news, physics, economics).",
            "Collective nouns can take singular or plural verbs depending on context.",
        ],
        "enriched_topics": [
            {
                "topic": "Rules of Subject-Verb Agreement",
                "sub_topic": "Key rules for concord with examples",
                "detailed_content": "1. Basic: Singular subject → singular verb. 2. And: Compound subject → plural verb (unless one unit). 3. Or/Nor: Verb agrees with nearest subject. 4. With/As well as: Verb agrees with main subject. 5. Collective nouns: Singular if group acts as one, plural if individuals act. 6. Indefinite pronouns (each, everyone, somebody): singular. 7. Plural-form singulars (news, physics): singular.",
                "key_concepts": ["concord", "agreement", "rules"],
                "formulas": [],
                "examples": ["'The dog and the cat are playing.'", "'The dog, as well as the cat, is playing.'"],
                "experiment": "Correct 15 sentences with subject-verb agreement errors.",
            },
            {
                "topic": "Indefinite Pronouns and Concord",
                "sub_topic": "Agreement with each, every, someone, none, etc.",
                "detailed_content": "Singular: each, every, everybody, everyone, someone, somebody, no one, nobody, either, neither, one. Plural: both, few, many, several. Either/Neither/None: traditionally singular, but plural acceptable with plural noun ('None of the students are...'). Each of + plural noun → singular verb.",
                "key_concepts": ["indefinite pronouns", "concord", "singular/plural"],
                "formulas": [],
                "examples": ["'Each of the girls has a book.'", "'Both of them are coming.'"],
                "experiment": "Write 10 sentences using indefinite pronouns with correct verbs.",
            },
            {
                "topic": "Special Cases and Exceptions",
                "sub_topic": "Tricky concord situations",
                "detailed_content": "1. Amounts/measurements as one unit → singular (Ten dollars is enough). 2. Titles of books/movies → singular ('The Adventures of Tom Sawyer is...'). 3. 'The + adjective' for a class → plural (The poor need help). 4. Numbers/percentages → depends on noun (50% of students are... / 50% of water is...). 5. 'A number of' → plural; 'The number of' → singular.",
                "key_concepts": ["special cases", "exceptions", "concord"],
                "formulas": [],
                "examples": ["'A number of people are waiting.' vs 'The number of people is large.'"],
                "experiment": "Write 10 sentences covering special concord cases.",
            },
        ],
    },
    {
        "id": 8,
        "title": "Non-finites (Infinitives, Gerunds, Participles)",
        "definitions": {
            "Non-finite": "A verb form that does not act as the main verb (infinitive, gerund, participle); not limited by tense, person, or number.",
            "Infinitive": "The base form of a verb, often with 'to' (to run, to eat); can act as noun, adjective, or adverb.",
            "Gerund": "A verb form ending in -ing that functions as a noun (Swimming is fun).",
            "Participle": "A verb form used as an adjective (Present: -ing; Past: -ed/-en/etc.).",
            "Present participle": "Verb + -ing used as adjective or in continuous tenses (The running water).",
            "Past participle": "Verb + -ed/-en/etc. used as adjective or in perfect tenses/passive (The broken window).",
        },
        "key_concepts": {
            "infinitive_uses": "As subject (To err is human), object (I want to sleep), adjective (a book to read), adverb (She came to help).",
            "gerund_uses": "As subject (Reading is fun), object (I enjoy swimming), after prepositions (interested in learning).",
            "verbs_followed_by_infinitive": "Want, hope, decide, promise, agree, plan, refuse, manage, offer, seem, appear.",
            "verbs_followed_by_gerund": "Enjoy, avoid, finish, mind, suggest, consider, practice, deny, admit, keep.",
            "verbs_both": "Some verbs take both with meaning change: stop, remember, forget, try, regret.",
            "participle_phrases": "Present participle phrase = active (The man standing there); Past participle phrase = passive (The book written by him).",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Identify the non-finite: 'I want to eat an apple.'", "answer": "to eat (infinitive)"},
            {"question": "Identify the non-finite: 'Swimming is good exercise.'", "answer": "Swimming (gerund)"},
            {"question": "Fill in: 'She is interested ___ (learn) French.'", "answer": "in learning (preposition + gerund)"},
        ],
        "exercises": [
            {"question": "Fill in: 'I enjoy ___ (read) books.'", "answer": "reading (gerund)"},
            {"question": "Fill in: 'He decided ___ (go) home.'", "answer": "to go (infinitive)"},
            {"question": "Fill in: '___ (smoke) is harmful.'", "answer": "Smoking (gerund as subject)"},
            {"question": "Fill in: 'The ___ (cry) baby needed milk.'", "answer": "crying (present participle)"},
            {"question": "Fill in: 'I stopped ___ (smoke) last year.' (quit)", "answer": "smoking"},
            {"question": "Fill in: 'I stopped ___ (smoke) during the meeting.' (paused)", "answer": "to smoke"},
            {"question": "Fill in: 'She avoided ___ (meet) him.'", "answer": "meeting"},
            {"question": "Fill in: 'The ___ (break) vase was on the floor.'", "answer": "broken (past participle)"},
            {"question": "Fill in: 'He promised ___ (help) me.'", "answer": "to help"},
            {"question": "Fill in: 'Thank you for ___ (come).'", "answer": "coming"},
        ],
        "key_facts": [
            "Gerunds and infinitives are both verb forms that can function as nouns.",
            "Some verbs change meaning depending on whether they take a gerund or infinitive.",
            "After prepositions, always use a gerund (verb + -ing).",
        ],
        "enriched_topics": [
            {
                "topic": "Verbs Followed by Infinitive vs Gerund",
                "sub_topic": "Lists of verbs and their patterns",
                "detailed_content": "Infinitive only: want, hope, decide, promise, agree, plan, refuse, manage, offer, seem, appear, expect, wish, fail, pretend. Gerund only: enjoy, avoid, finish, mind, suggest, consider, practice, deny, admit, keep, quit, risk, miss. Both (same meaning): start, begin, continue, love, like, hate, prefer. Both (different meaning): stop, remember, forget, try, regret.",
                "key_concepts": ["infinitive", "gerund", "verb patterns"],
                "formulas": [],
                "examples": ["'I want to go' (infinitive)", "'I enjoy going' (gerund)"],
                "experiment": "Write 10 sentences using verbs followed by infinitives and 10 with gerunds.",
            },
            {
                "topic": "Participle Usage",
                "sub_topic": "How present and past participles function",
                "detailed_content": "Present participle (-ing): as adjective (a boring movie), in continuous tenses (is running), in participle phrases (Walking down the street, I saw...). Past participle (-ed/-en): as adjective (a bored student, broken glass), in perfect tenses (has eaten), in passive (was written). Dangling participle error: the participle must modify the subject (Walking home, the rain started → wrong).",
                "key_concepts": ["participle", "adjective", "dangling modifier"],
                "formulas": [],
                "examples": ["'The sleeping cat' (present participle adjective)", "'The cooked food' (past participle adjective)"],
                "experiment": "Write 10 sentences using participles as adjectives.",
            },
            {
                "topic": "Non-finite as Subject and Object",
                "sub_topic": "Using infinitives and gerunds in sentence positions",
                "detailed_content": "Gerund as subject: 'Reading builds vocabulary.' Infinitive as subject: 'To learn is to grow.' Gerund as object: 'I like swimming.' Infinitive as object: 'I want to swim.' Gerund after preposition: 'He is good at drawing.' Infinitive of purpose: 'I study to learn.'",
                "key_concepts": ["non-finite", "subject", "object"],
                "formulas": [],
                "examples": ["'To err is human; to forgive, divine.'", "'Smoking causes cancer.'"],
                "experiment": "Write 5 sentences with non-finites as subjects and 5 as objects.",
            },
        ],
    },
    {
        "id": 9,
        "title": "Punctuation",
        "definitions": {
            "Punctuation": "Symbols used in writing to separate sentences, clauses, and ideas, and to clarify meaning.",
            "Period (Full stop)": "A dot (.) used at the end of a declarative sentence or abbreviation.",
            "Comma": "A mark (,) used to separate items, clauses, or elements in a sentence.",
            "Question mark": "A mark (?) used at the end of a direct question.",
            "Exclamation mark": "A mark (!) used to express strong emotion or emphasis.",
            "Colon": "A mark (:) used to introduce a list, explanation, or quotation.",
            "Semicolon": "A mark (;) used to connect closely related independent clauses.",
            "Apostrophe": "A mark (') used for contractions and possession.",
            "Quotation marks": "Marks (\" \") used to enclose direct speech or titles.",
        },
        "key_concepts": {
            "comma_uses": "Lists (apples, oranges, bananas), after introductory elements, before conjunctions in compound sentences, with direct address, with non-essential clauses.",
            "semicolon_uses": "Between related independent clauses without conjunction; before conjunctive adverbs (however, therefore).",
            "colon_uses": "Before a list, before an explanation/definition, between hours and minutes, before a formal quotation.",
            "apostrophe_uses": "Possession (John's book, the dogs' toys), contractions (don't, it's), not with possessive pronouns (its, yours).",
            "quotation_rules": "Comma before opening quote; punctuation inside quotes for direct speech; double for direct, single for quote within quote.",
            "hyphen_vs_dash": "Hyphen (-) joins compound words (mother-in-law); en dash (–) shows range (1990–2000); em dash (—) shows break in thought.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Punctuate: 'my favorite fruits are apples oranges and bananas'", "answer": "My favorite fruits are apples, oranges, and bananas."},
            {"question": "Punctuate: 'she asked where are you going'", "answer": "She asked, 'Where are you going?'"},
            {"question": "Correct: 'The dogs bone is missing.'", "answer": "The dog's bone is missing."},
        ],
        "exercises": [
            {"question": "Punctuate: 'wow that was an amazing performance'", "answer": "Wow! That was an amazing performance."},
            {"question": "Punctuate: 'i bought apples oranges grapes and mangoes'", "answer": "I bought apples, oranges, grapes, and mangoes."},
            {"question": "Correct: 'Its a beautiful day.'", "answer": "It's a beautiful day. (contraction of 'it is')"},
            {"question": "Punctuate: 'the students who studied hard passed the exam'", "answer": "The students, who studied hard, passed the exam. (non-essential) OR The students who studied hard passed the exam. (essential — no commas)"},
            {"question": "Punctuate: 'he said i will be there'", "answer": "He said, 'I will be there.'"},
            {"question": "Correct: 'the childrens toys are broken.'", "answer": "The children's toys are broken."},
            {"question": "Punctuate: 'however we decided to stay'", "answer": "However, we decided to stay."},
            {"question": "Punctuate: 'she has many hobbies reading cooking and painting'", "answer": "She has many hobbies: reading, cooking, and painting."},
            {"question": "Correct: 'whos book is this.'", "answer": "Who's book is this? → Whose book is this?"},
            {"question": "Punctuate: 'the meeting is at 9 00 am'", "answer": "The meeting is at 9:00 a.m."},
        ],
        "key_facts": [
            "The Oxford comma (comma before 'and' in a list) is preferred in formal writing.",
            "Its = possessive; It's = it is/it has. Their = possessive; They're = they are; There = place.",
            "Apostrophes are never used to make nouns plural (the 1990s, not the 1990's).",
        ],
        "enriched_topics": [
            {
                "topic": "Comma Rules",
                "sub_topic": "When and how to use commas correctly",
                "detailed_content": "1. Lists: separate items (red, white, and blue). 2. Introductory elements: After introductory words/phrases (However, ...; In the morning, ...). 3. Compound sentences: Before FANBOYS (for, and, nor, but, or, yet, so). 4. Non-essential clauses: Set off with commas (My brother, who lives in Delhi, ...). 5. Direct address: (John, please come here). 6. Dates/addresses: (July 4, 2026; Mumbai, India).",
                "key_concepts": ["comma", "rules", "punctuation"],
                "formulas": [],
                "examples": ["'I wanted to go, but I was too tired.'"],
                "experiment": "Write 10 sentences each using a different comma rule.",
            },
            {
                "topic": "Apostrophe and Possession",
                "sub_topic": "Rules for using apostrophes correctly",
                "detailed_content": "Singular: add 's (the cat's tail). Plural ending in s: add ' (the cats' toys). Plural not ending in s: add 's (the children's books). Irregular: add 's (the men's room). Contractions: don't (do not), it's (it is), I'm (I am). Never use apostrophe for possessive pronouns (its, his, hers, theirs, yours).",
                "key_concepts": ["apostrophe", "possession", "contraction"],
                "formulas": [],
                "examples": ["'James's book' or 'James' book' (both acceptable)", "'The dogs' food' (plural)"],
                "experiment": "Write 15 sentences using apostrophes for possession and contractions.",
            },
            {
                "topic": "Colons, Semicolons, and Quotation Marks",
                "sub_topic": "Advanced punctuation marks",
                "detailed_content": "Colon: introduce lists (three fruits: apples, oranges, bananas), explanations, quotations. Semicolon: join related independent clauses (I came; I saw); before conjunctive adverbs (I was tired; however, I continued). Quotation marks: direct speech (She said, 'Hello.'), titles of short works (the poem 'Ozymandias'), quotes within quotes (single marks).",
                "key_concepts": ["colon", "semicolon", "quotation marks"],
                "formulas": [],
                "examples": ["'I have one goal: to win.'", "'She said, \"I'm happy.\"'"],
                "experiment": "Write 10 sentences using colons, semicolons, and quotation marks.",
            },
        ],
    },
    {
        "id": 10,
        "title": "Prefixes and Suffixes (Word Formation)",
        "definitions": {
            "Prefix": "A group of letters added to the beginning of a word to change its meaning (e.g., un- in unhappy).",
            "Suffix": "A group of letters added to the end of a word to change its meaning or grammatical function (e.g., -ness in happiness).",
            "Root word": "The base form of a word to which affixes (prefixes/suffixes) are added.",
            "Affix": "A general term for prefixes and suffixes — bound morphemes attached to a root.",
            "Derivation": "The process of forming a new word by adding an affix to a root word.",
            "Inflection": "Adding an ending (usually a suffix) to a word to express grammatical categories like tense, number, or case without changing its core meaning.",
        },
        "key_concepts": {
            "negative_prefixes": "un-, in-/im-/il-/ir-, non-, dis-, mis- express negation or reversal (unhappy, impossible, disagree).",
            "prefix_repetition": "re- means again (rewrite), pre- means before (preview), over- means too much (overdo).",
            "noun_suffixes": "-ness, -tion/-sion, -ment, -er/-or, -ity, -ship form nouns (happiness, action, development).",
            "adjective_suffixes": "-ful, -less, -ous, -ive, -able/-ible, -al form adjectives (hopeful, careless, dangerous).",
            "verb_suffixes": "-ize/-ise, -en, -ify form verbs (realize, weaken, simplify).",
            "adverb_suffix": "-ly turns adjectives into adverbs (quick → quickly).",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Add a prefix to 'happy' to mean 'not happy'.", "answer": "unhappy (prefix un-)"},
            {"question": "Add a suffix to 'care' to form an adjective meaning 'full of care'.", "answer": "careful (suffix -ful)"},
            {"question": "Form a noun from 'develop'.", "answer": "development (suffix -ment)"},
        ],
        "exercises": [
            {"question": "Add a prefix to make the opposite: 'possible'", "answer": "impossible"},
            {"question": "Add a suffix to 'kind' to form a noun.", "answer": "kindness"},
            {"question": "Add a suffix to 'create' to form a noun meaning 'the act of creating'.", "answer": "creation"},
            {"question": "Add a prefix meaning 'again' to 'write'.", "answer": "rewrite"},
            {"question": "Add a suffix to 'beauty' to form an adjective.", "answer": "beautiful"},
            {"question": "Add a prefix meaning 'not' to 'regular'.", "answer": "irregular"},
            {"question": "Add a suffix to 'strong' to form a noun.", "answer": "strength"},
            {"question": "Add a prefix to 'agree' to mean 'disagree'.", "answer": "disagree"},
            {"question": "Add a suffix to 'quick' to form an adverb.", "answer": "quickly"},
            {"question": "Add a suffix to 'danger' to form an adjective.", "answer": "dangerous"},
        ],
        "key_facts": [
            "Over 50 common prefixes and suffixes cover most English word formation.",
            "Some words can take both prefixes and suffixes (e.g., un-happy-ness → unhappiness).",
            "The suffix -ly is the most common adverb-forming suffix in English.",
        ],
        "enriched_topics": [
            {
                "topic": "Common Prefixes Table",
                "sub_topic": "Meanings and examples of frequently used prefixes",
                "detailed_content": "un- (not/reverse): unhappy, undo; in-/im-/il-/ir- (not): inactive, impossible, illegal, irregular; non- (not): nonfiction; dis- (not/reverse): disagree, disappear; mis- (wrongly): misunderstand, misbehave; re- (again): redo, replay; pre- (before): preview, predict; inter- (between): international; super- (above): supernatural; sub- (under): submarine.",
                "key_concepts": ["prefix", "negation", "word formation"],
                "formulas": [],
                "examples": ["un + happy = unhappy", "re + write = rewrite", "im + possible = impossible"],
                "experiment": "List 10 words using each of the prefixes un-, re-, and dis-.",
            },
            {
                "topic": "Common Suffixes Table",
                "sub_topic": "Meanings and examples of frequently used suffixes",
                "detailed_content": "-ness (state/quality): kindness, darkness; -tion/-sion (action/state): action, decision; -ment (result/state): movement, agreement; -er/-or (person who): teacher, actor; -ity (quality): ability, activity; -ship (state/relationship): friendship, leadership; -ful (full of): hopeful, careful; -less (without): hopeless, careless; -ous (full of): famous, dangerous; -ly (in a manner): quickly, happily.",
                "key_concepts": ["suffix", "noun formation", "adjective formation"],
                "formulas": [],
                "examples": ["kind + ness = kindness", "teach + er = teacher", "hope + less = hopeless"],
                "experiment": "Convert 10 adjectives to adverbs using -ly and 10 verbs to nouns using -tion/-ment.",
            },
            {
                "topic": "Spelling Rules for Adding Suffixes",
                "sub_topic": "Doubling, dropping 'e', and changing 'y' to 'i'",
                "detailed_content": "Rule 1 (drop silent e): hope + -ing = hoping (but hope + -ful = hopeful). Rule 2 (double final consonant): run + -ing = running (short vowel + single consonant). Rule 3 (y to i): happy + -ness = happiness (but happy + -ly = happily). Rule 4 (c to ck): panic + -ed = panicked.",
                "key_concepts": ["spelling", "suffix rules", "doubling"],
                "formulas": [],
                "examples": ["run → running", "happy → happiness", "hope → hoping"],
                "experiment": "Apply the doubling rule to 10 one-syllable verbs before adding -ing.",
            },
        ],
    },
    {
        "id": 11,
        "title": "Idioms and Phrasal Verbs",
        "definitions": {
            "Idiom": "A phrase whose meaning cannot be understood from the literal definitions of its individual words (e.g., 'break a leg' = good luck).",
            "Phrasal Verb": "A verb combined with a preposition or adverb (or both) that creates a meaning different from the original verb (e.g., 'give up' = quit).",
            "Figurative language": "Language that uses words in a non-literal way to create special effects or meanings.",
            "Literal meaning": "The exact, primary meaning of a word or phrase, without metaphor or exaggeration.",
            "Separable phrasal verb": "A phrasal verb where the object can come between the verb and particle (e.g., 'turn off the light' / 'turn the light off').",
            "Inseparable phrasal verb": "A phrasal verb where the object must come after the particle (e.g., 'look after the baby' — not 'look the baby after').",
        },
        "key_concepts": {
            "idiom_nature": "Idioms are culturally specific and must be learned as whole units; translating word-for-word gives nonsense.",
            "phrasal_verb_formation": "Verb + particle (up, down, in, out, on, off, over, away, etc.) creates new meanings.",
            "common_idioms": "Break a leg (good luck), piece of cake (easy), hit the nail on the head (exactly right), once in a blue moon (rarely).",
            "common_phasal_verbs": "Give up (quit), look after (take care of), run out of (deplete), come across (find by chance), put off (postpone).",
            "context_clues": "The meaning of idioms and phrasal verbs is usually clear from the surrounding context.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "What does 'spill the beans' mean?", "answer": "To reveal a secret (idiom)"},
            {"question": "What does 'look forward to' mean?", "answer": "To anticipate with pleasure (phrasal verb)"},
            {"question": "Rewrite: 'She gave up smoking.' using a synonym.", "answer": "She quit smoking."},
        ],
        "exercises": [
            {"question": "What does 'kick the bucket' mean?", "answer": "To die (idiom)"},
            {"question": "What does 'break the ice' mean?", "answer": "To relieve tension or start a conversation"},
            {"question": "Give a phrasal verb meaning 'to discover'.", "answer": "come across / find out"},
            {"question": "Give a phrasal verb meaning 'to tolerate'.", "answer": "put up with"},
            {"question": "What does 'under the weather' mean?", "answer": "Feeling ill/sick"},
            {"question": "What does 'call it a day' mean?", "answer": "To stop working on something"},
            {"question": "Give a phrasal verb meaning 'to cancel'.", "answer": "call off"},
            {"question": "What does 'bite the bullet' mean?", "answer": "To face a difficult situation with courage"},
            {"question": "Give a phrasal verb meaning 'to invent'.", "answer": "come up with"},
            {"question": "What does 'the ball is in your court' mean?", "answer": "It is your turn to take action"},
        ],
        "key_facts": [
            "English has thousands of idioms; native speakers use them constantly in casual speech.",
            "Phrasal verbs are especially common in informal English and British English.",
            "The same phrasal verb can have multiple meanings (e.g., 'take off' = remove, depart, become successful).",
        ],
        "enriched_topics": [
            {
                "topic": "Common Idioms List",
                "sub_topic": "Frequently used English idioms with meanings",
                "detailed_content": "Break a leg = good luck; Bite the bullet = face difficulty bravely; Piece of cake = very easy; Hit the sack = go to bed; Spill the beans = reveal a secret; Once in a blue moon = very rarely; Under the weather = feeling ill; The best of both worlds = ideal situation; Cost an arm and a leg = very expensive; Let the cat out of the bag = reveal a secret accidentally.",
                "key_concepts": ["idiom", "figurative meaning", "expression"],
                "formulas": [],
                "examples": ["'Good luck with your exam — break a leg!'", "'This test is a piece of cake.'"],
                "experiment": "Use 5 idioms in original sentences.",
            },
            {
                "topic": "Common Phrasal Verbs List",
                "sub_topic": "Frequently used phrasal verbs with meanings",
                "detailed_content": "Give up = quit; Look after = take care of; Run out of = deplete; Come across = find by chance; Put off = postpone; Call off = cancel; Figure out = understand/solve; Get along = have a good relationship; Look into = investigate; Turn down = refuse/reject.",
                "key_concepts": ["phrasal verb", "verb + particle", "informal English"],
                "formulas": [],
                "examples": ["'I need to look after my younger sister.'", "'They called off the meeting.'"],
                "experiment": "Rewrite 10 formal sentences using appropriate phrasal verbs.",
            },
            {
                "topic": "Idioms vs Phrasal Verbs",
                "sub_topic": "Understanding the difference between the two",
                "detailed_content": "An idiom is a fixed phrase with a figurative meaning (break a leg). A phrasal verb is a verb + particle combination with a new meaning (give up). Idioms are usually not grammatically flexible; phrasal verbs often are (separable/inseparable). Both are essential for fluent, natural-sounding English.",
                "key_concepts": ["idiom", "phrasal verb", "difference"],
                "formulas": [],
                "examples": ["Idiom: 'It's raining cats and dogs.' Phrasal verb: 'The rain died down.'"],
                "experiment": "Write a short paragraph using 3 idioms and 3 phrasal verbs.",
            },
        ],
    },
    {
        "id": 12,
        "title": "One-Word Substitutes and Synonyms/Antonyms",
        "definitions": {
            "One-word substitute": "A single word that replaces a phrase or group of words without changing the meaning (e.g., 'omnivore' = one who eats both plants and meat).",
            "Synonym": "A word that has the same or nearly the same meaning as another word (e.g., happy, glad, cheerful).",
            "Antonym": "A word that has the opposite meaning of another word (e.g., hot vs cold).",
            "Homonym": "Words that sound alike but have different meanings (e.g., bear/bare, flower/flour).",
            "Homophone": "Words that sound the same but differ in meaning and often spelling.",
            "Connotation": "The emotional or cultural association a word carries beyond its literal meaning.",
        },
        "key_concepts": {
            "one_word_substitution_categories": "People (doctor, artist), animals (lion, eagle), places (library, museum), concepts (philosophy, democracy), time (morning, midnight).",
            "synonym_shades": "Synonyms often differ in intensity, formality, or connotation (big, large, huge, enormous).",
            "antonym_types": "Gradable (hot/cold), complementary (alive/dead), relational (buy/sell), reverse actions (enter/exit).",
            "context_matters": "The correct synonym/antonym depends on the context and register of the sentence.",
            "vocabulary_building": "Reading widely and learning word roots (Latin/Greek) helps build synonyms and antonyms.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "Give a one-word substitute for 'one who cannot be corrected'.", "answer": "incorrigible"},
            {"question": "Give a synonym for 'abundant'.", "answer": "plentiful / ample / copious"},
            {"question": "Give an antonym for 'benevolent'.", "answer": "malevolent / cruel"},
        ],
        "exercises": [
            {"question": "One-word substitute: 'a person who loves books'.", "answer": "bibliophile"},
            {"question": "One-word substitute: 'fear of heights'.", "answer": "acrophobia"},
            {"question": "Synonym for 'enormous'.", "answer": "gigantic / massive / huge"},
            {"question": "Antonym for 'ancient'.", "answer": "modern / new"},
            {"question": "One-word substitute: 'one who eats human flesh'.", "answer": "cannibal"},
            {"question": "Synonym for 'brave'.", "answer": "courageous / valiant"},
            {"question": "Antonym for 'generous'.", "answer": "stingy / miserly"},
            {"question": "One-word substitute: 'a place where birds are kept'.", "answer": "aviary"},
            {"question": "Synonym for 'begin'.", "answer": "commence / initiate / start"},
            {"question": "Antonym for 'optimistic'.", "answer": "pessimistic"},
        ],
        "key_facts": [
            "English has one of the largest vocabularies of any language (over 170,000 words in current use).",
            "Learning Latin and Greek roots helps decode unfamiliar words and their synonyms.",
            "Many one-word substitutes end in -phobia (fear), -phile (lover), -cracy (rule).",
        ],
        "enriched_topics": [
            {
                "topic": "Common One-Word Substitutes",
                "sub_topic": "Frequently tested one-word substitutions",
                "detailed_content": "Omnivore = eats both plants and meat; Vegetarian = eats no meat; Insomniac = cannot sleep; Bibliophile = loves books; Philanthropist = donates to charity; Altruist = selfless concern for others; Misery = state of great suffering; Nostalgia = longing for the past; Innocuous = harmless; Taciturn = silent/reserved.",
                "key_concepts": ["one-word substitute", "vocabulary", "precision"],
                "formulas": [],
                "examples": ["'She is a bibliophile — her house is full of books.'"],
                "experiment": "Learn 20 one-word substitutes and use each in a sentence.",
            },
            {
                "topic": "Common Synonym Groups",
                "sub_topic": "Groups of words with similar meanings",
                "detailed_content": "Happy: glad, cheerful, joyful, delighted, content. Sad: unhappy, sorrowful, melancholy, gloomy. Big: large, huge, enormous, massive, gigantic. Smart: intelligent, clever, brilliant, sharp, astute. Beautiful: pretty, attractive, lovely, gorgeous, stunning.",
                "key_concepts": ["synonym", "vocabulary", "nuance"],
                "formulas": [],
                "examples": ["'The beautiful/lovely/gorgeous sunset captivated everyone.'"],
                "experiment": "For 10 common adjectives, list 3 synonyms each.",
            },
            {
                "topic": "Common Antonym Pairs",
                "sub_topic": "Frequently tested antonym pairs",
                "detailed_content": "Ancient/modern, generous/stingy, brave/cowardly, honest/dishonest, optimistic/pessimistic, begin/end, create/destroy, advance/retreat, expand/contract, ascend/descend, appear/disappear, build/demolish, confident/hesitant, diligent/lazy, eloquent/taciturn.",
                "key_concepts": ["antonym", "opposite", "vocabulary"],
                "formulas": [],
                "examples": ["'The brave soldier was not cowardly.'"],
                "experiment": "Write 10 sentences, each using a word and its antonym.",
            },
        ],
    },
    {
        "id": 13,
        "title": "Letter Writing (Formal and Informal)",
        "definitions": {
            "Formal letter": "A letter written to an authority, official, or organization in a professional tone (e.g., to a principal, editor, or manager).",
            "Informal letter": "A personal letter written to family or friends in a casual, friendly tone.",
            "Sender's address": "The address of the person writing the letter, placed at the top.",
            "Date": "The day the letter is written, placed below the sender's address.",
            "Salutation": "The greeting at the beginning of a letter (e.g., 'Dear Sir/Madam' or 'Dear John').",
            "Subscription/Complimentary close": "The closing phrase before the signature (e.g., 'Yours faithfully' or 'Yours sincerely').",
        },
        "key_concepts": {
            "formal_letter_format": "Sender's address → Date → Receiver's address → Subject → Salutation → Body → Subscription → Signature.",
            "informal_letter_format": "Sender's address → Date → Salutation → Body → Subscription → Signature (no receiver's address or subject).",
            "formal_salutation": "Use 'Dear Sir/Madam' if name unknown; 'Dear Mr./Ms. [Name]' if known.",
            "formal_close": "Use 'Yours faithfully' (name unknown) or 'Yours sincerely' (name known).",
            "body_paragraphs": "Formal letters: introduction (purpose), main body (details), conclusion (action expected). Informal: flexible, conversational.",
            "subject_line": "In formal letters, a concise subject line states the letter's purpose clearly.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "What is the correct close when you know the recipient's name in a formal letter?", "answer": "Yours sincerely"},
            {"question": "What goes in the subject line of a formal letter?", "answer": "A brief statement of the letter's purpose, e.g., 'Subject: Complaint about poor road conditions'"},
            {"question": "What salutation is used when the recipient's name is unknown?", "answer": "Dear Sir/Madam"},
        ],
        "exercises": [
            {"question": "Write the subject line for a letter complaining about noise pollution.", "answer": "Subject: Complaint regarding noise pollution in our locality"},
            {"question": "What is the appropriate close for 'Dear Sir/Madam'?", "answer": "Yours faithfully"},
            {"question": "What tone should a formal letter use?", "answer": "Polite, professional, and concise"},
            {"question": "Where does the sender's address go in a letter?", "answer": "Top-left corner, first line"},
            {"question": "What is the difference between 'Yours faithfully' and 'Yours sincerely'?", "answer": "Faithfully = name unknown; Sincerely = name known"},
            {"question": "Write a salutation for a letter to your friend.", "answer": "Dear [Friend's Name],"},
            {"question": "How many paragraphs should a formal letter body have?", "answer": "Typically 3: introduction, main content, conclusion"},
            {"question": "What should the first paragraph of a formal letter state?", "answer": "The purpose/reason for writing"},
            {"question": "Is the receiver's address needed in an informal letter?", "answer": "No, only in formal letters"},
            {"question": "What follows the subscription in a formal letter?", "answer": "The sender's signature and printed name"},
        ],
        "key_facts": [
            "ICSE Class 10 English Paper 1 includes letter writing (formal and informal) worth significant marks.",
            "Formal letters must follow a strict format; informal letters are more flexible.",
            "Word limit for letters in ICSE exams is typically 100–150 words.",
        ],
        "enriched_topics": [
            {
                "topic": "Formal Letter Format",
                "sub_topic": "Complete layout of a formal/official letter",
                "detailed_content": "1. Sender's Address (top left). 2. Date. 3. Receiver's Address. 4. Subject (concise, underlined optional). 5. Salutation (Dear Sir/Madam or Dear Mr./Ms. X). 6. Body Para 1: Purpose. 7. Body Para 2: Details. 8. Body Para 3: Action expected/conclusion. 9. Subscription (Yours faithfully/sincerely). 10. Signature + Name + Designation.",
                "key_concepts": ["formal letter", "format", "layout"],
                "formulas": [],
                "examples": ["Subject: Request for issuance of transfer certificate"],
                "experiment": "Write a formal letter to your principal requesting a school trip.",
            },
            {
                "topic": "Informal Letter Format",
                "sub_topic": "Layout and tone of a personal letter",
                "detailed_content": "1. Sender's Address (top right or left). 2. Date. 3. Salutation (Dear [Name],). 4. Body: Opening (how are you), main news, personal thoughts, closing wishes. 5. Subscription (Yours lovingly, With love, Best wishes). 6. Signature + First name. Tone is warm, conversational, and personal.",
                "key_concepts": ["informal letter", "personal", "tone"],
                "formulas": [],
                "examples": ["'I hope this letter finds you well. I have some exciting news to share!'"],
                "experiment": "Write an informal letter to a friend describing your last vacation.",
            },
            {
                "topic": "Common Formal Letter Types",
                "sub_topic": "Frequently asked letter writing topics in ICSE",
                "detailed_content": "Complaint letter (to editor/authority), order/book order letter, application for a job, request for information, letter to editor (opinion on a social issue), letter to principal (leave application, complaint, suggestion), inquiry letter, acknowledgment letter.",
                "key_concepts": ["formal letter types", "ICSE topics", "application"],
                "formulas": [],
                "examples": ["Complaint about defective product; Application for library membership"],
                "experiment": "Write a letter to the editor about the importance of recycling.",
            },
        ],
    },
    {
        "id": 14,
        "title": "Notice and Email Writing",
        "definitions": {
            "Notice": "A formal written announcement displayed on a notice board to inform a group of people about an event, meeting, or important information.",
            "Email": "A digital message sent electronically, following a standard format with subject, salutation, body, and close.",
            "Heading": "The word 'NOTICE' written in bold/centered at the top of a notice.",
            "Name of organization": "The institution/organization issuing the notice, placed below the heading.",
            "Date": "The date of issuing the notice, placed below the organization's name.",
            "Body": "The main content answering Who, What, When, Where, and Why.",
        },
        "key_concepts": {
            "notice_format": "Heading (NOTICE) → Organization name → Date → Body (5 Ws) → Signature + Designation.",
            "notice_body": "Answer: What (event), When (date/time), Where (venue), Who (target audience), Why (purpose). Keep concise (50 words).",
            "email_format": "To, From, Date, Subject → Salutation → Body → Close → Signature.",
            "email_subject": "Clear, specific subject line summarizing the email's purpose.",
            "email_tone": "Formal emails use professional language; informal emails are casual.",
            "notice_word_limit": "ICSE notices are limited to approximately 50 words.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "What is the maximum word limit for a notice in ICSE?", "answer": "50 words"},
            {"question": "What 5 questions must a notice body answer?", "answer": "Who, What, When, Where, Why"},
            {"question": "What should the subject line of an email contain?", "answer": "A concise summary of the email's purpose"},
        ],
        "exercises": [
            {"question": "Write the heading for a school notice.", "answer": "NOTICE (centered, bold)"},
            {"question": "What goes below the heading in a notice?", "answer": "Name of the organization/school"},
            {"question": "Where is the date placed in a notice?", "answer": "Below the organization's name"},
            {"question": "What is the word limit for an email in ICSE?", "answer": "Approximately 120–150 words"},
            {"question": "What should an email subject line avoid?", "answer": "Vagueness — it must be specific and clear"},
            {"question": "How should a formal email begin?", "answer": "With a proper salutation (Dear Mr./Ms. X)"},
            {"question": "What is the closing for a formal email?", "answer": "Sincerely / Best regards + name"},
            {"question": "What must a notice about a sports day include?", "answer": "Date, time, venue, participants, purpose"},
            {"question": "Can a notice use abbreviations?", "answer": "Yes, common ones like PTM, STD, but avoid excessive use"},
            {"question": "Who signs a notice?", "answer": "The issuing authority (e.g., Head Boy/Head Girl, Secretary)"},
        ],
        "key_facts": [
            "Notices must be concise, clear, and informative — typically 50 words in ICSE.",
            "Emails have replaced many formal letters but must still follow professional conventions.",
            "A good notice grabs attention and conveys all essential information at a glance.",
        ],
        "enriched_topics": [
            {
                "topic": "Notice Format and Example",
                "sub_topic": "Complete layout of an ICSE-style notice",
                "detailed_content": "Heading: NOTICE (bold, centered). Organization: Sunshine Public School. Date: 4 December 2026. Body: 'The school will organize an Inter-House Debate Competition on 10 December 2026 in the auditorium at 10 AM. All students of Classes 6–10 are invited to participate. Contact the undersigned for registration. — Rohan, Head Boy.'",
                "key_concepts": ["notice", "format", "5 Ws"],
                "formulas": [],
                "examples": ["NOTICE — Annual Sports Day — 15 Dec, 9 AM, School Ground — All students welcome."],
                "experiment": "Write a notice about a book fair at your school.",
            },
            {
                "topic": "Email Format and Example",
                "sub_topic": "Complete layout of a formal email",
                "detailed_content": "To: recipient@organization.com. From: sender@email.com. Date: 4 December 2026. Subject: Request for Information About Summer Course. Salutation: Dear Sir/Madam. Body: State purpose clearly, provide details, request specific action. Close: Sincerely, [Name]. Keep language formal, concise, and error-free.",
                "key_concepts": ["email", "format", "formal tone"],
                "formulas": [],
                "examples": ["Subject: Inquiry Regarding Admission Process"],
                "experiment": "Write a formal email to a publisher inquiring about a textbook.",
            },
            {
                "topic": "Common Notice Topics",
                "sub_topic": "Frequently asked notice writing topics in ICSE",
                "detailed_content": "Sports day, annual function, cultural program, exhibition, workshop/seminar, blood donation camp, cleanliness drive, lost and found, change of timings, holiday announcement, election of student council, fundraising drive, guest lecture.",
                "key_concepts": ["notice topics", "ICSE", "announcement"],
                "formulas": [],
                "examples": ["Notice for a cleanliness drive; Notice for a guest lecture by a scientist"],
                "experiment": "Write a notice announcing a charity fundraising event.",
            },
        ],
    },
    {
        "id": 15,
        "title": "Paragraph Writing and Story Writing",
        "definitions": {
            "Paragraph": "A distinct section of writing dealing with one particular theme or idea, consisting of related sentences.",
            "Topic sentence": "The main sentence of a paragraph that states its central idea, usually the first sentence.",
            "Supporting sentences": "Sentences that provide details, examples, and explanations to develop the topic sentence.",
            "Concluding sentence": "The final sentence that summarizes the paragraph or provides a closing thought.",
            "Story writing": "Composing a narrative with a beginning (introduction), middle (climax/conflict), and end (resolution).",
            "Narrative": "A spoken or written account of connected events; a story.",
        },
        "key_concepts": {
            "paragraph_structure": "Topic sentence → Supporting details (examples, facts, explanations) → Concluding sentence.",
            "cohesion": "Use linking words (however, therefore, moreover, furthermore, in addition) to connect ideas smoothly.",
            "unity": "Every sentence in a paragraph must relate to the topic sentence; avoid irrelevant information.",
            "story_elements": "Characters, setting, plot (exposition, rising action, climax, falling action, resolution), theme, conflict.",
            "story_tense": "Stories are typically written in past tense; use vivid verbs and descriptive language.",
            "dialogue": "Direct speech makes stories engaging; punctuate dialogue correctly with quotation marks.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "What is the function of a topic sentence?", "answer": "It states the main idea of the paragraph and guides the reader."},
            {"question": "What are the three parts of a story's plot?", "answer": "Beginning (introduction), middle (climax), end (resolution)."},
            {"question": "What tense is typically used in story writing?", "answer": "Past tense"},
        ],
        "exercises": [
            {"question": "Write a topic sentence for a paragraph on 'Pollution'.", "answer": "Pollution is one of the most serious threats to our environment and health."},
            {"question": "Name three linking words for adding information.", "answer": "Moreover, furthermore, in addition"},
            {"question": "What is the climax of a story?", "answer": "The most intense or turning point of the narrative"},
            {"question": "Write a concluding sentence for a paragraph on 'Reading'.", "answer": "In conclusion, reading is a habit that enriches the mind and broadens one's perspective."},
            {"question": "What should a story's setting include?", "answer": "Time and place where the story occurs"},
            {"question": "How do you introduce dialogue in a story?", "answer": "Use quotation marks and a comma before the spoken words"},
            {"question": "What is the word limit for a paragraph in ICSE?", "answer": "Approximately 150–200 words"},
            {"question": "What is the word limit for a story in ICSE?", "answer": "Approximately 200–250 words"},
            {"question": "Name two types of conflict in a story.", "answer": "Man vs. man, man vs. nature, man vs. self, man vs. society"},
            {"question": "What makes a story engaging?", "answer": "Vivid description, dialogue, suspense, relatable characters"},
        ],
        "key_facts": [
            "A well-structured paragraph has unity, coherence, and adequate development.",
            "Story writing tests creativity, grammar, vocabulary, and narrative skills.",
            "ICSE Paper 1 includes composition tasks (paragraph, story, article, speech) worth significant marks.",
        ],
        "enriched_topics": [
            {
                "topic": "Paragraph Writing Structure",
                "sub_topic": "How to write a well-organized paragraph",
                "detailed_content": "1. Topic Sentence: Introduce the main idea clearly. 2. Supporting Sentences: Provide 3–5 details, examples, facts, or explanations. 3. Concluding Sentence: Summarize or give a final thought. Use transition words (first, moreover, however, in conclusion) for flow. Keep it focused on one idea.",
                "key_concepts": ["paragraph", "topic sentence", "structure"],
                "formulas": [],
                "examples": ["Topic: 'Social media has transformed communication.' Supporting: examples of platforms, speed, global reach. Conclusion: 'Thus, social media is a powerful tool.'"],
                "experiment": "Write a 150-word paragraph on 'The Importance of Exercise'.",
            },
            {
                "topic": "Story Writing Structure",
                "sub_topic": "How to write an engaging short story",
                "detailed_content": "1. Introduction: Introduce characters, setting, and situation. 2. Rising Action: Build tension through events and conflicts. 3. Climax: The turning point — most intense moment. 4. Falling Action: Events after the climax. 5. Resolution: How the conflict is resolved. Use descriptive language, dialogue, and sensory details.",
                "key_concepts": ["story", "plot", "narrative arc"],
                "formulas": [],
                "examples": ["A story about a boy who finds a magic pen: intro (finds pen), rising (writes things that come true), climax (writes something dangerous), resolution (learns responsibility)."],
                "experiment": "Write a 200-word story beginning with 'It was a dark and stormy night...'",
            },
            {
                "topic": "Common Composition Topics",
                "sub_topic": "Frequently asked paragraph and story topics in ICSE",
                "detailed_content": "Paragraphs: Pollution, Technology, My Hobby, Importance of Education, Climate Change, Social Media, Health and Fitness, Women Empowerment. Stories: A brave act, An unforgettable experience, A lesson learned, The magic of kindness, A journey gone wrong, An encounter with a wild animal.",
                "key_concepts": ["composition topics", "ICSE", "writing"],
                "formulas": [],
                "examples": ["Paragraph: 'The Value of Time'; Story: 'The Dog Who Saved His Master'"],
                "experiment": "Write a paragraph and a short story on topics of your choice.",
            },
        ],
    },
    {
        "id": 16,
        "title": "Reading Comprehension and Unseen Passages",
        "definitions": {
            "Reading comprehension": "The ability to read a text, understand its meaning, and answer questions based on it.",
            "Unseen passage": "A passage not previously studied, given in an exam to test reading and interpretation skills.",
            "Inference": "A conclusion reached on the basis of evidence and reasoning rather than explicit statement.",
            "Main idea": "The central point or most important thought of a passage.",
            "Supporting details": "Facts, examples, and information that support the main idea.",
            "Context clue": "Information in the surrounding text that helps determine the meaning of an unfamiliar word.",
        },
        "key_concepts": {
            "skimming": "Reading quickly to get the general idea or main theme of a passage.",
            "scanning": "Reading quickly to find specific information (names, dates, numbers).",
            "types_of_questions": "Factual (directly stated), inferential (implied), vocabulary (word meaning), main idea, title, summary, reference questions.",
            "answer_technique": "Read questions first, then the passage; answer in your own words; quote only when asked; stay within word limits.",
            "vocabulary_in_context": "Deduce word meaning from surrounding sentences rather than memorizing dictionaries.",
            "tone_and_mood": "Tone = author's attitude; mood = the atmosphere felt by the reader.",
        },
        "notable_figures": [],
        "important_events": [],
        "worked_examples": [
            {"question": "How should you approach an unseen passage in an exam?", "answer": "Read the questions first, then skim the passage, then re-read carefully for answers."},
            {"question": "What is the difference between skimming and scanning?", "answer": "Skimming = general idea; Scanning = specific details."},
            {"question": "How do you find the meaning of an unknown word in a passage?", "answer": "Use context clues from the surrounding sentences."},
        ],
        "exercises": [
            {"question": "What is a 'reference question' in comprehension?", "answer": "A question asking what a pronoun (it, they, he) refers to in the passage."},
            {"question": "How do you identify the main idea of a passage?", "answer": "Look for the topic sentence, often in the first or last paragraph."},
            {"question": "What is an inferential question?", "answer": "A question requiring you to read between the lines and draw conclusions."},
            {"question": "Should you copy exact sentences from the passage to answer?", "answer": "Only when asked to quote; otherwise, use your own words."},
            {"question": "What is the 'tone' of a passage?", "answer": "The author's attitude toward the subject (e.g., serious, humorous, critical)."},
            {"question": "How do you write a suitable title for a passage?", "answer": "Capture the main idea in a few words; make it concise and relevant."},
            {"question": "What is a 'summary' question?", "answer": "A question asking you to condense the passage into a brief overview."},
            {"question": "Why is it important to stay within the word limit?", "answer": "Exceeding the limit may lead to loss of marks in exams."},
            {"question": "What skill does comprehension testing primarily assess?", "answer": "Reading understanding, interpretation, and critical thinking."},
            {"question": "How can you improve comprehension skills?", "answer": "Read regularly, practice unseen passages, expand vocabulary, and analyze texts."},
        ],
        "key_facts": [
            "Reading comprehension is a major component of ICSE English Paper 1.",
            "Passages may be factual, descriptive, or discursive in nature.",
            "Practicing 10–15 unseen passages before exams significantly improves performance.",
        ],
        "enriched_topics": [
            {
                "topic": "Comprehension Question Types",
                "sub_topic": "Different kinds of questions asked in unseen passages",
                "detailed_content": "1. Factual/Direct: Answer is explicitly in the text. 2. Inferential: Requires reading between the lines. 3. Vocabulary: Meaning of a word/phrase in context. 4. Reference: What a pronoun refers to. 5. Main Idea/Title: Central theme. 6. Summary: Condense the passage. 7. Opinion/Analysis: Your interpretation of the author's view.",
                "key_concepts": ["comprehension", "question types", "technique"],
                "formulas": [],
                "examples": ["Factual: 'What is the capital of France?' Inferential: 'What can you infer about the character's feelings?'"],
                "experiment": "Read a news article and answer 5 comprehension questions of different types.",
            },
            {
                "topic": "Reading Strategies",
                "sub_topic": "Techniques for effective reading comprehension",
                "detailed_content": "1. Preview: Skim headings, first sentences, and conclusion. 2. Read actively: Underline key points, note unfamiliar words. 3. Predict: Guess what comes next. 4. Question: Ask yourself what the author is saying. 5. Summarize: Restate each paragraph in one line. 6. Review: Re-read difficult parts.",
                "key_concepts": ["reading strategy", "active reading", "comprehension"],
                "formulas": [],
                "examples": ["Preview a passage about climate change: skim headings, note statistics, read conclusion first."],
                "experiment": "Practice the SQ3R method (Survey, Question, Read, Recite, Review) on one passage.",
            },
            {
                "topic": "Common Passage Themes",
                "sub_topic": "Frequently appearing topics in comprehension passages",
                "detailed_content": "Environment and climate change, technology and society, health and wellness, historical events, biographies of notable people, social issues (poverty, education, equality), science discoveries, cultural traditions, travel and geography, animal behavior, inspirational stories.",
                "key_concepts": ["passage themes", "topics", "ICSE"],
                "formulas": [],
                "examples": ["A passage on the benefits of renewable energy; A biography of Dr. A.P.J. Abdul Kalam"],
                "experiment": "Read one passage each on environment, technology, and biography.",
            },
        ],
    },
]

METADATA = {
    "board": "ICSE",
    "class": 10,
    "subject": "English Language",
    "textbook": "Grammar and Composition / Wren & Martin (ICSE Class 10 English Language Syllabus)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(CHAPTERS),
    "description": "Exhaustive chapter-level content with definitions, key concepts, worked examples, exercises, and Q&A for ICSE Class 10 English Language RAG system",
    "enriched_topics_added": sum(len(c.get("enriched_topics", [])) for c in CHAPTERS),
    "enrichment_date": "2026-12-04",
}

def build_json():
    data = {"metadata": METADATA, "chapters": CHAPTERS}
    json_path = OUT / "icse_class10_english_complete.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return json_path

def build_rag_csv():
    headers = ["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"]
    rows = []
    for ch in CHAPTERS:
        cid = ch["id"]
        title = ch["title"]
        for term, content in ch.get("definitions", {}).items():
            rows.append({
                "chapter": cid, "topic": title,
                "sub_topic": f"Definition: {term}",
                "detailed_content": content,
                "key_concepts": "", "formulas": "", "examples": "", "experiment": ""
            })
        for concept, content in ch.get("key_concepts", {}).items():
            rows.append({
                "chapter": cid, "topic": title,
                "sub_topic": f"Concept: {concept.replace('_', ' ').title()}",
                "detailed_content": content,
                "key_concepts": "", "formulas": "", "examples": "", "experiment": ""
            })
        for ex in ch.get("worked_examples", []):
            rows.append({
                "chapter": cid, "topic": title,
                "sub_topic": "Worked Example",
                "detailed_content": f"Q: {ex['question']}\nA: {ex['answer']}",
                "key_concepts": "", "formulas": "", "examples": "", "experiment": ""
            })
        for ex in ch.get("exercises", []):
            rows.append({
                "chapter": cid, "topic": title,
                "sub_topic": "Exercise",
                "detailed_content": f"Q: {ex['question']}\nA: {ex['answer']}",
                "key_concepts": "", "formulas": "", "examples": "", "experiment": ""
            })
        for fact in ch.get("key_facts", []):
            rows.append({
                "chapter": cid, "topic": title,
                "sub_topic": "Key Fact",
                "detailed_content": fact,
                "key_concepts": "", "formulas": "", "examples": "", "experiment": ""
            })
    csv_path = OUT / "icse_class10_english_rag.csv"
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    return csv_path, len(rows)

def build_enriched_csv():
    headers = ["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"]
    rows = []
    for ch in CHAPTERS:
        cid = ch["id"]
        title = ch["title"]
        for et in ch.get("enriched_topics", []):
            formulas = "; ".join(et.get("formulas", []))
            examples = "; ".join(et.get("examples", []))
            concepts = ", ".join(et.get("key_concepts", []))
            rows.append({
                "chapter": cid, "topic": title,
                "sub_topic": et.get("sub_topic", et.get("topic", "")),
                "detailed_content": et.get("detailed_content", ""),
                "key_concepts": concepts,
                "formulas": formulas,
                "examples": examples,
                "experiment": et.get("experiment", "")
            })
    csv_path = OUT / "icse_class10_english_enriched_rag.csv"
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    return csv_path, len(rows)

if __name__ == "__main__":
    print("="*60)
    print(" BUILDING ICSE CLASS 10 ENGLISH LANGUAGE DATASET")
    print("="*60)

    json_path = build_json()
    print(f"Created: {json_path}")

    rag_path, rag_count = build_rag_csv()
    print(f"Created: {rag_path} ({rag_count:,} rows)")

    enrich_path, enrich_count = build_enriched_csv()
    print(f"Created: {enrich_path} ({enrich_count:,} rows)")

    print("\n" + "="*60)
    print(" BUILD COMPLETE - Class 10 English Language")
    print("="*60)
    print(f" Chapters:        {METADATA['total_chapters']}")
    print(f" Enriched topics: {METADATA['enriched_topics_added']}")
    print(f" RAG rows:        {rag_count:,}")
    print(f" Enriched rows:   {enrich_count:,}")
    print("\n Files in class10/english/:")
    for p in [json_path, rag_path, enrich_path]:
        print(f"   • {p.name}  ({p.stat().st_size:,} bytes)")
    print()
