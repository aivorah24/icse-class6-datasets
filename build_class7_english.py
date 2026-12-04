#!/usr/bin/env python3
"""
Build ICSE Class 7 English dataset.
Output: class7/english/ with JSON + CSV files.
Format matches Class 6 English structure.
Based on ICSE Class 7 English syllabus (Wren & Martin / Total English).
"""

import json
import csv
import os

CHAPTERS = [
    {
        "id": 1,
        "title": "Parts of Speech: A Comprehensive Review",
        "definitions": {
            "Parts of Speech": "The eight classes into which words are divided according to their function in a sentence: Noun, Pronoun, Verb, Adjective, Adverb, Preposition, Conjunction, and Interjection.",
            "Noun": "A word used as the name of a person, place, animal, thing, or idea (e.g., Ram, Delhi, dog, book, happiness).",
            "Pronoun": "A word used in place of a noun (e.g., he, she, it, they, we, you, I).",
            "Verb": "A word used to express an action, state, or occurrence (e.g., run, is, become, think).",
            "Adjective": "A word used to describe or modify a noun or pronoun (e.g., good, beautiful, tall, red).",
            "Adverb": "A word used to modify a verb, adjective, or another adverb (e.g., quickly, very, well, here).",
            "Preposition": "A word placed before a noun or pronoun to show its relation to another word (e.g., in, on, at, by, for).",
            "Conjunction": "A word used to connect words, phrases, or clauses (e.g., and, but, or, because, although).",
            "Interjection": "A word or phrase used to express sudden emotion or feeling (e.g., oh, alas, hurrah, wow).",
            "Auxiliary Verb": "A helping verb used with a main verb to form tenses, voices, or moods (e.g., is, has, will, can, may).",
            "Main Verb": "The principal verb in a sentence that expresses the main action or state.",
            "Transitive Verb": "A verb that requires a direct object to complete its meaning (e.g., 'She reads a book').",
            "Intransitive Verb": "A verb that does not require a direct object (e.g., 'He sleeps', 'The sun rises').",
            "Linking Verb": "A verb that connects the subject to a subject complement (e.g., is, seem, become, appear).",
            "Degree of Adjective": "The different forms of an adjective to express comparison: positive, comparative, superlative."
        },
        "key_concepts": {
            "eight_parts_of_speech": "Noun, Pronoun, Verb, Adjective, Adverb, Preposition, Conjunction, Interjection.",
            "noun_functions": "Nouns can be subjects, objects, or complements in a sentence.",
            "pronoun_types": "Personal (I, you), Possessive (my, your), Reflexive (myself), Demonstrative (this, that), Relative (who, which), Interrogative (who, what).",
            "verb_forms": "Every verb has three principal parts: base form (go), past simple (went), past participle (gone).",
            "adjective_positions": "Adjectives usually come before nouns (a red car) or after linking verbs (the car is red).",
            "adverb_types": "Adverbs of manner (quickly), place (here), time (now), frequency (always), degree (very).",
            "preposition_usage": "Prepositions show time (at 5 pm), place (in the room), direction (to school), and relationship.",
            "conjunction_types": "Coordinating (and, but, or), Subordinating (because, although, if), Correlative (either...or, neither...nor).",
            "interjection_examples": "Oh! (surprise), Alas! (sorrow), Hurrah! (joy), Ouch! (pain), Bravo! (praise)."
        },
        "notable_figures": [
            "P. C. Wren and H. Martin - Authors of 'High School English Grammar and Composition', a standard grammar reference",
            "Noam Chomsky (1928-) - Linguist who revolutionized the study of grammar and syntax",
            "Ferdinand de Saussure (1857-1913) - Father of modern linguistics",
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar', widely used in schools"
        ],
        "important_events": [
            "1932 - Wren and Martin's 'High School English Grammar and Composition' first published",
            "1916 - Ferdinand de Saussure's 'Course in General Linguistics' published, founding structural linguistics",
            "1957 - Noam Chomsky's 'Syntactic Structures' transformed the study of grammar",
            "1988 - L. G. Alexander's 'Longman English Grammar' published"
        ],
        "worked_examples": [
            "Identify the part of speech: 'She quickly ran to the store.' Answer: 'She' (pronoun), 'quickly' (adverb), 'ran' (verb), 'to' (preposition), 'the' (article/adjective), 'store' (noun).",
            "Identify the interjection: 'Alas! I have failed.' Answer: 'Alas' is an interjection expressing sorrow.",
            "Identify the conjunction: 'I wanted to go, but I was too busy.' Answer: 'but' is a coordinating conjunction.",
            "Identify the auxiliary verb: 'She has finished her work.' Answer: 'has' is the auxiliary verb."
        ],
        "exercises": [
            {
                "question": "Name the eight parts of speech.",
                "answer": "Noun, Pronoun, Verb, Adjective, Adverb, Preposition, Conjunction, Interjection."
            },
            {
                "question": "What is a pronoun? Give three examples.",
                "answer": "A word used in place of a noun; e.g., he, she, it, they."
            },
            {
                "question": "What is the difference between a transitive and intransitive verb?",
                "answer": "A transitive verb requires a direct object (reads a book); an intransitive verb does not (sleeps)."
            },
            {
                "question": "Identify the adverb: 'He speaks softly.'",
                "answer": "Softly (adverb of manner)."
            },
            {
                "question": "What is an interjection? Give two examples.",
                "answer": "A word expressing sudden emotion; e.g., Oh! (surprise), Alas! (sorrow)."
            },
            {
                "question": "Identify the preposition: 'The book is on the table.'",
                "answer": "On."
            },
            {
                "question": "What are the three principal parts of the verb 'write'?",
                "answer": "Write (base), wrote (past), written (past participle)."
            },
            {
                "question": "Identify the conjunction: 'Either you come, or I go.'",
                "answer": "Either...or (correlative conjunction)."
            },
            {
                "question": "What is an auxiliary verb? Give two examples.",
                "answer": "A helping verb; e.g., is, has, will, can, may."
            },
            {
                "question": "Identify the part of speech: 'The beautiful flower bloomed.'",
                "answer": "The (article), beautiful (adjective), flower (noun), bloomed (verb)."
            }
        ],
        "key_facts": [
            "The word 'grammar' comes from the Greek 'grammatike', meaning 'the art of letters'.",
            "Some words can function as different parts of speech depending on context (e.g., 'book' can be a noun or verb).",
            "Articles (a, an, the) are sometimes considered a type of adjective.",
            "Interjections are the only part of speech that is not grammatically connected to the rest of the sentence.",
            "The verb 'to be' (am, is, are, was, were) is the most commonly used verb in English.",
            "Adverbs often end in '-ly' (quickly, happily), but not always (fast, hard, very).",
            "Prepositions are always followed by a noun or pronoun (the object of the preposition).",
            "Conjunctions can connect words, phrases, or entire clauses."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Parts of Speech",
                "sub_topic": "A Complete Guide to Word Classes",
                "detailed_content": "Parts of speech are the foundation of English grammar. To master them: (1) Nouns name things - practice identifying common, proper, collective, material, and abstract nouns; (2) Pronouns replace nouns - learn personal, possessive, reflexive, demonstrative, relative, and interrogative pronouns; (3) Verbs show action or state - understand transitive, intransitive, and linking verbs; (4) Adjectives describe nouns - practice positive, comparative, and superlative degrees; (5) Adverbs modify verbs, adjectives, or other adverbs - learn manner, place, time, frequency, and degree; (6) Prepositions show relationships - practice time, place, and direction; (7) Conjunctions connect - learn coordinating, subordinating, and correlative conjunctions; (8) Interjections express emotion - recognize common interjections. Practice by analysing sentences and identifying each word's part of speech.",
                "key_concepts": [
                    "eight parts of speech",
                    "noun types",
                    "pronoun types",
                    "verb types",
                    "adverb types",
                    "preposition usage"
                ],
                "formulas": [],
                "examples": [
                    "Noun: The teacher (common), Delhi (proper), team (collective)",
                    "Verb: runs (intransitive), reads a book (transitive), is (linking)"
                ],
                "experiment": "Take a paragraph from a newspaper. Underline nouns in blue, pronouns in red, verbs in green, adjectives in orange, and adverbs in purple. Count how many of each you find."
            }
        ]
    },
    {
        "id": 2,
        "title": "Tenses: Present, Past, and Future",
        "definitions": {
            "Tense": "The form of a verb that shows the time of an action or state (past, present, or future).",
            "Present Simple Tense": "Used for habitual actions, general truths, and fixed arrangements (e.g., 'She reads every day', 'The sun rises in the east').",
            "Present Continuous Tense": "Used for actions happening now or around now (e.g., 'She is reading a book').",
            "Present Perfect Tense": "Used for actions completed recently or with present relevance (e.g., 'I have finished my homework').",
            "Present Perfect Continuous Tense": "Used for actions that started in the past and continue to the present (e.g., 'I have been studying for two hours').",
            "Past Simple Tense": "Used for actions completed in the past (e.g., 'She visited Delhi last year').",
            "Past Continuous Tense": "Used for actions that were in progress at a specific time in the past (e.g., 'I was sleeping when he called').",
            "Past Perfect Tense": "Used for actions completed before another past action (e.g., 'She had left before I arrived').",
            "Past Perfect Continuous Tense": "Used for actions that were ongoing up to a point in the past (e.g., 'He had been working for hours').",
            "Future Simple Tense": "Used for actions that will happen in the future (e.g., 'I will go to school tomorrow').",
            "Future Continuous Tense": "Used for actions that will be in progress at a specific time in the future (e.g., 'I will be studying at 8 pm').",
            "Future Perfect Tense": "Used for actions that will be completed before a specific time in the future (e.g., 'I will have finished by noon').",
            "Future Perfect Continuous Tense": "Used for actions that will have been ongoing up to a point in the future (e.g., 'By 2025, I will have been living here for 10 years').",
            "Auxiliary Verbs for Tenses": "Helper verbs used to form tenses: be (am, is, are, was, were, being, been), have (have, has, had), do (do, does, did), will, shall."
        },
        "key_concepts": {
            "twelve_tenses": "4 tenses × 3 times = 12 tenses: Present Simple, Present Continuous, Present Perfect, Present Perfect Continuous, Past Simple, Past Continuous, Past Perfect, Past Perfect Continuous, Future Simple, Future Continuous, Future Perfect, Future Perfect Continuous.",
            "present_simple_usage": "Habitual actions (I play cricket), general truths (Water boils at 100°C), fixed schedules (The train leaves at 6 pm).",
            "present_continuous_usage": "Actions happening now (I am eating), temporary actions (I am staying with my friend), future arrangements (I am meeting him tomorrow).",
            "present_perfect_usage": "Recent completion (I have eaten), life experience (I have been to Paris), actions with present result (I have lost my keys).",
            "past_simple_usage": "Completed past actions (I visited Delhi), past habits (I played cricket every day), past facts (He lived here in 2010).",
            "past_perfect_usage": "Earlier past action (She had left before I came), used with 'before', 'after', 'when'.",
            "future_with_will": "Predictions (It will rain), promises (I will help you), spontaneous decisions (I will answer the phone).",
            "future_with_going_to": "Plans (I am going to study), predictions with evidence (Look at the clouds - it is going to rain).",
            "signal_words": "Present: always, usually, now, today. Past: yesterday, last week, ago, in 2010. Future: tomorrow, next week, soon, in the future."
        },
        "notable_figures": [
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar', influential in teaching tenses",
            "Raymond Murphy (1936-) - Author of 'English Grammar in Use', the world's most popular grammar book",
            "Quirk, Greenbaum, Leech, and Svartvik - Authors of 'A Comprehensive Grammar of the English Language'"
        ],
        "important_events": [
            "1960 - L. G. Alexander's 'Longman English Grammar' published",
            "1980 - Raymond Murphy's 'English Grammar in Use' first published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published"
        ],
        "worked_examples": [
            "Change to Present Continuous: 'She reads a book.' Answer: 'She is reading a book.'",
            "Change to Past Perfect: 'She left. I arrived.' Answer: 'She had left before I arrived.'",
            "Change to Future Simple: 'I go to school tomorrow.' Answer: 'I will go to school tomorrow.'",
            "Identify the tense: 'I have been waiting for two hours.' Answer: Present Perfect Continuous."
        ],
        "exercises": [
            {
                "question": "What is the Present Simple tense used for? Give two examples.",
                "answer": "Habitual actions and general truths; e.g., 'I play cricket', 'The sun rises in the east'."
            },
            {
                "question": "Change to Present Continuous: 'He writes a letter.'",
                "answer": "He is writing a letter."
            },
            {
                "question": "What is the difference between Present Perfect and Past Simple?",
                "answer": "Present Perfect connects past to present (I have eaten); Past Simple is for completed past actions (I ate yesterday)."
            },
            {
                "question": "Change to Past Perfect: 'She finished her work. Then she went home.'",
                "answer": "She had finished her work before she went home."
            },
            {
                "question": "What is the Future Continuous tense? Give an example.",
                "answer": "Actions in progress at a future time; e.g., 'I will be studying at 8 pm'."
            },
            {
                "question": "Identify the tense: 'They have been playing cricket for two hours.'",
                "answer": "Present Perfect Continuous."
            },
            {
                "question": "Change to Future Simple: 'I am going to the market tomorrow.'",
                "answer": "I will go to the market tomorrow."
            },
            {
                "question": "What are the signal words for Past Simple tense?",
                "answer": "Yesterday, last week, ago, in 2010, the other day."
            },
            {
                "question": "Change to Past Continuous: 'I sleep when he calls.'",
                "answer": "I was sleeping when he called."
            },
            {
                "question": "What is the Future Perfect tense? Give an example.",
                "answer": "Actions completed before a future time; e.g., 'I will have finished by noon'."
            }
        ],
        "key_facts": [
            "English has 12 tenses in total (4 aspects × 3 times).",
            "The Present Simple is the most commonly used tense in English.",
            "The Past Perfect is often called the 'past of the past'.",
            "The Future Simple uses 'will' or 'shall' (shall is less common in modern English).",
            "The Present Perfect Continuous emphasizes the duration of an action.",
            "Signal words help identify the correct tense (yesterday → Past Simple, now → Present Continuous).",
            "Some verbs (stative verbs) are rarely used in continuous tenses (know, love, believe, understand).",
            "The Present Continuous can express future arrangements (I am meeting him tomorrow)."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering the 12 Tenses",
                "sub_topic": "A Complete Guide to English Tenses",
                "detailed_content": "English has 12 tenses formed by combining 3 times (past, present, future) with 4 aspects (simple, continuous, perfect, perfect continuous). To master them: (1) Present Simple - habits and truths (I play); (2) Present Continuous - happening now (I am playing); (3) Present Perfect - completed with present relevance (I have played); (4) Present Perfect Continuous - started in past, continues now (I have been playing); (5) Past Simple - completed past (I played); (6) Past Continuous - was in progress (I was playing); (7) Past Perfect - earlier past (I had played); (8) Past Perfect Continuous - was ongoing (I had been playing); (9) Future Simple - will happen (I will play); (10) Future Continuous - will be in progress (I will be playing); (11) Future Perfect - will be completed (I will have played); (12) Future Perfect Continuous - will have been ongoing (I will have been playing). Practice with signal words and timelines.",
                "key_concepts": [
                    "12 tenses",
                    "present simple",
                    "past perfect",
                    "future continuous",
                    "signal words",
                    "stative verbs"
                ],
                "formulas": [
                    "Present Simple: Subject + V1 (s/es)",
                    "Present Continuous: Subject + is/am/are + V-ing",
                    "Present Perfect: Subject + has/have + V3",
                    "Past Simple: Subject + V2",
                    "Future Simple: Subject + will + V1"
                ],
                "examples": [
                    "Present Perfect: I have visited Paris (life experience)",
                    "Past Perfect: She had left before I arrived (earlier past)",
                    "Future Continuous: I will be studying at 8 pm (future in progress)"
                ],
                "experiment": "Create a 'Tense Chart' with 12 rows (one for each tense). For each tense, write: the formula, an example sentence, and a signal word. Display it in your study room."
            }
        ]
    },
    {
        "id": 3,
        "title": "Articles and Prepositions",
        "definitions": {
            "Article": "A word (a, an, the) used before a noun to indicate whether it is specific or general.",
            "Definite Article": "The word 'the' used to refer to a specific or particular noun (e.g., 'the book on the table').",
            "Indefinite Article": "The words 'a' and 'an' used to refer to a non-specific noun (e.g., 'a book', 'an apple').",
            "Zero Article": "The absence of an article, used with plural and uncountable nouns in general sense (e.g., 'Cats are cute', 'Water is essential').",
            "Preposition": "A word placed before a noun or pronoun to show its relation to another word in the sentence.",
            "Preposition of Time": "Prepositions used with time: at (at 5 pm), on (on Monday), in (in July, in 2024).",
            "Preposition of Place": "Prepositions used with place: at (at the station), on (on the table), in (in the room).",
            "Preposition of Direction": "Prepositions used with movement: to (go to school), into (jump into the pool), onto (climb onto the roof).",
            "Prepositional Phrase": "A phrase consisting of a preposition and its object (e.g., 'in the morning', 'on the table').",
            "Idiomatic Preposition": "A preposition that is part of a fixed expression or idiom (e.g., 'afraid of', 'good at', 'interested in')."
        },
        "key_concepts": {
            "a_vs_an": "Use 'a' before consonant sounds (a book, a university); use 'an' before vowel sounds (an apple, an hour).",
            "the_usage": "Use 'the' for specific nouns, unique things (the sun), superlatives (the best), and previously mentioned items.",
            "no_article_rules": "No article with: proper nouns (Rahul), abstract nouns (honesty), plural general (dogs are loyal), uncountable general (water is life), meals, languages, sports.",
            "in_on_at_time": "In = months/years/seasons (in July, in 2024, in summer); On = days/dates (on Monday, on 5th December); At = specific times (at 5 pm, at noon).",
            "in_on_at_place": "In = enclosed spaces (in the room, in India); On = surfaces (on the table, on the wall); At = specific points (at the door, at the station).",
            "common_prepositions": "in, on, at, by, for, with, about, from, to, into, between, among, during, since, until, through, across, around.",
            "idiomatic_prepositions": "afraid of, good at, interested in, dependent on, responsible for, capable of, famous for, married to.",
            "preposition_end_of_sentence": "In informal English, prepositions can end a sentence (What are you talking about?)."
        },
        "notable_figures": [
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar', influential in teaching articles and prepositions",
            "Raymond Murphy (1936-) - Author of 'English Grammar in Use'",
            "Henry Watson Fowler (1858-1933) - Author of 'A Dictionary of Modern English Usage'"
        ],
        "important_events": [
            "1960 - L. G. Alexander's 'Longman English Grammar' published",
            "1980 - Raymond Murphy's 'English Grammar in Use' first published",
            "1926 - H. W. Fowler's 'A Dictionary of Modern English Usage' first published"
        ],
        "worked_examples": [
            "Fill in the article: '___ sun rises in ___ east.' Answer: 'The sun rises in the east.'",
            "Fill in the preposition: 'She is good ___ mathematics.' Answer: 'She is good at mathematics.'",
            "Fill in the article: 'I saw ___ elephant at ___ zoo.' Answer: 'I saw an elephant at the zoo.'",
            "Fill in the preposition: 'The meeting is ___ 3 pm ___ Monday.' Answer: 'The meeting is at 3 pm on Monday.'"
        ],
        "exercises": [
            {
                "question": "When do we use 'a' and when do we use 'an'?",
                "answer": "Use 'a' before consonant sounds (a book); use 'an' before vowel sounds (an apple, an hour)."
            },
            {
                "question": "Fill in the article: '___ Ganga is a holy river.'",
                "answer": "The Ganga is a holy river."
            },
            {
                "question": "Fill in the preposition: 'The book is ___ the table.'",
                "answer": "On the table."
            },
            {
                "question": "Fill in the preposition: 'She is afraid ___ dogs.'",
                "answer": "Afraid of dogs."
            },
            {
                "question": "When do we not use any article?",
                "answer": "With proper nouns, abstract nouns, plural general nouns, uncountable general nouns, meals, languages, and sports."
            },
            {
                "question": "Fill in the preposition: 'The meeting is ___ Monday ___ 5 pm.'",
                "answer": "On Monday at 5 pm."
            },
            {
                "question": "Fill in the article: 'He is ___ honest man.'",
                "answer": "He is an honest man (h is silent)."
            },
            {
                "question": "Fill in the preposition: 'I have been waiting ___ two hours.'",
                "answer": "For two hours."
            },
            {
                "question": "What is the difference between 'in' and 'at' for place?",
                "answer": "In = enclosed spaces (in the room); At = specific points (at the door)."
            },
            {
                "question": "Fill in the article: '___ rich should help ___ poor.'",
                "answer": "The rich should help the poor (adjectives used as nouns)."
            }
        ],
        "key_facts": [
            "The word 'the' is the most commonly used word in English.",
            "'A' and 'an' are called indefinite articles; 'the' is the definite article.",
            "Some words start with a silent 'h' (hour, honest, heir) and take 'an'.",
            "Some words start with a 'u' that sounds like 'you' (university, union) and take 'a'.",
            "Prepositions of time: in (long periods), on (days/dates), at (specific times).",
            "Prepositions of place: in (enclosed), on (surfaces), at (points).",
            "Some prepositions are idiomatic and must be memorized (good at, interested in).",
            "The zero article is used when speaking in general terms (Dogs are loyal)."
        ],
        "enriched_topics": [
            {
                "topic": "Articles and Prepositions: Common Mistakes",
                "sub_topic": "Avoiding Typical Errors",
                "detailed_content": "Articles and prepositions are common sources of errors. Key rules: (1) Use 'an' before silent 'h' (an hour, an honest man); (2) Use 'a' before 'u' that sounds like 'you' (a university, a union); (3) Use 'the' with superlatives (the best, the tallest); (4) Use 'the' with unique things (the sun, the moon, the earth); (5) No article with proper nouns (India, Rahul), abstract nouns (honesty), and general plurals (Dogs are loyal); (6) Prepositions of time: in (in July, in 2024), on (on Monday, on 5th December), at (at 5 pm, at noon); (7) Prepositions of place: in (in the room), on (on the table), at (at the station); (8) Idiomatic prepositions: good at, interested in, afraid of, responsible for. Practice with fill-in-the-blank exercises.",
                "key_concepts": [
                    "a vs an",
                    "definite article",
                    "in on at time",
                    "in on at place",
                    "idiomatic prepositions",
                    "zero article"
                ],
                "formulas": [],
                "examples": [
                    "an hour (silent h), a university (u sounds like you)",
                    "in July, on Monday, at 5 pm",
                    "good at, interested in, afraid of"
                ],
                "experiment": "Create a list of 20 sentences with missing articles and prepositions. Exchange with a friend and fill in the blanks. Compare answers and discuss any differences."
            }
        ]
    },
    {
        "id": 4,
        "title": "Conjunctions and Subject-Verb Agreement",
        "definitions": {
            "Conjunction": "A word used to connect words, phrases, or clauses (e.g., and, but, or, because, although).",
            "Coordinating Conjunction": "A conjunction that connects words, phrases, or independent clauses of equal importance (e.g., and, but, or, so, yet, for, nor).",
            "Subordinating Conjunction": "A conjunction that connects a dependent clause to an independent clause (e.g., because, although, if, when, while, since, unless).",
            "Correlative Conjunction": "A pair of conjunctions that work together (e.g., either...or, neither...nor, both...and, not only...but also).",
            "Subject-Verb Agreement": "The rule that a subject and verb must agree in number (singular subject → singular verb, plural subject → plural verb).",
            "Singular Verb": "A verb form used with a singular subject (e.g., 'He goes', 'She reads').",
            "Plural Verb": "A verb form used with a plural subject (e.g., 'They go', 'We read').",
            "Collective Noun": "A noun that names a group (e.g., team, army, family, class) - can take singular or plural verb depending on context.",
            "Compound Subject": "Two or more subjects connected by a conjunction (e.g., 'Ram and Shyam', 'Bread and butter').",
            "Indefinite Pronoun": "A pronoun that does not refer to a specific person or thing (e.g., everyone, somebody, nothing, each, all)."
        },
        "key_concepts": {
            "fanboys": "Coordinating conjunctions: For, And, Nor, But, Or, Yet, So (FANBOYS).",
            "subordinating_conjunctions": "Common ones: because, although, though, if, unless, when, while, since, until, as, after, before, whereas, even though.",
            "either_or_agreement": "With either...or and neither...nor, the verb agrees with the subject closer to it (Either Ram or his friends are coming).",
            "subject_verb_agreement_basic": "Singular subject → singular verb (He goes); Plural subject → plural verb (They go).",
            "collective_noun_agreement": "Singular verb when the group acts as one (The team is winning); Plural verb when members act individually (The team are arguing).",
            "indefinite_pronoun_agreement": "Everyone, everybody, someone, somebody, no one, nobody, each, either, neither → singular verb (Everyone is here).",
            "compound_subject_with_and": "Usually takes plural verb (Ram and Shyam are friends); exception: when it refers to one thing (Bread and butter is my breakfast).",
            "distance_and_number": "Phrases like 'along with', 'as well as', 'together with' do not change the subject's number (The teacher, along with students, is going)."
        },
        "notable_figures": [
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar'",
            "Raymond Murphy (1936-) - Author of 'English Grammar in Use'",
            "H. W. Fowler (1858-1933) - Author of 'A Dictionary of Modern English Usage'"
        ],
        "important_events": [
            "1960 - L. G. Alexander's 'Longman English Grammar' published",
            "1980 - Raymond Murphy's 'English Grammar in Use' first published",
            "1926 - H. W. Fowler's 'A Dictionary of Modern English Usage' first published"
        ],
        "worked_examples": [
            "Choose the correct verb: 'The team (is/are) winning.' Answer: 'The team is winning' (acting as one).",
            "Fill in the conjunction: 'I wanted to go, ___ I was too busy.' Answer: 'but'",
            "Choose the correct verb: 'Everyone (is/are) here.' Answer: 'Everyone is here' (indefinite pronoun = singular).",
            "Fill in the correlative conjunction: '___ Ram ___ Shyam is coming.' Answer: 'Either Ram or Shyam is coming' (verb agrees with closer subject)."
        ],
        "exercises": [
            {
                "question": "What is a coordinating conjunction? Name them.",
                "answer": "Connects equal clauses; FANBOYS: For, And, Nor, But, Or, Yet, So."
            },
            {
                "question": "Fill in the conjunction: 'I will call you ___ I reach home.'",
                "answer": "When I reach home."
            },
            {
                "question": "Choose the correct verb: 'The committee (has/have) decided.'",
                "answer": "The committee has decided (acting as one)."
            },
            {
                "question": "Fill in the correlative conjunction: '___ you ___ I am wrong.'",
                "answer": "Either you or I am wrong."
            },
            {
                "question": "What is subject-verb agreement?",
                "answer": "A singular subject takes a singular verb; a plural subject takes a plural verb."
            },
            {
                "question": "Choose the correct verb: 'Everyone (is/are) present.'",
                "answer": "Everyone is present."
            },
            {
                "question": "Fill in the conjunction: 'He is rich ___ unhappy.'",
                "answer": "But unhappy."
            },
            {
                "question": "Choose the correct verb: 'Bread and butter (is/are) my breakfast.'",
                "answer": "Bread and butter is my breakfast (one item)."
            },
            {
                "question": "What is a subordinating conjunction? Give three examples.",
                "answer": "Connects a dependent clause to an independent clause; e.g., because, although, if, when, since."
            },
            {
                "question": "Choose the correct verb: 'The news (is/are) shocking.'",
                "answer": "The news is shocking (uncountable noun = singular)."
            }
        ],
        "key_facts": [
            "The acronym FANBOYS helps remember the 7 coordinating conjunctions.",
            "With 'either...or' and 'neither...nor', the verb agrees with the closer subject.",
            "Collective nouns can take singular or plural verbs depending on whether the group acts as one or as individuals.",
            "Indefinite pronouns (everyone, somebody, each, either, neither) always take singular verbs.",
            "Phrases like 'along with', 'as well as', 'together with' do not change the subject's number.",
            "Some nouns are always plural (scissors, trousers, glasses) and take plural verbs.",
            "The word 'news' is uncountable and takes a singular verb.",
            "Correlative conjunctions always come in pairs (both...and, either...or, neither...nor)."
        ],
        "enriched_topics": [
            {
                "topic": "Conjunctions and Agreement: Advanced Rules",
                "sub_topic": "Mastering Complex Sentence Structures",
                "detailed_content": "Conjunctions and subject-verb agreement are crucial for correct writing. Key rules: (1) Coordinating conjunctions (FANBOYS) connect equal elements; (2) Subordinating conjunctions (because, although, if, when) introduce dependent clauses; (3) Correlative conjunctions (either...or, neither...nor, both...and) work in pairs; (4) With 'either...or' and 'neither...nor', the verb agrees with the closer subject; (5) Collective nouns take singular verbs when acting as one, plural when acting as individuals; (6) Indefinite pronouns (everyone, each, somebody) always take singular verbs; (7) Phrases like 'along with', 'as well as' do not change the subject's number; (8) Some nouns are always plural (scissors, trousers) and take plural verbs. Practice by analysing complex sentences.",
                "key_concepts": [
                    "coordinating conjunctions",
                    "subordinating conjunctions",
                    "correlative conjunctions",
                    "subject-verb agreement",
                    "collective nouns",
                    "indefinite pronouns"
                ],
                "formulas": [],
                "examples": [
                    "FANBOYS: For, And, Nor, But, Or, Yet, So",
                    "Either Ram or his friends are coming (verb agrees with closer subject)",
                    "The team is winning (as one); The team are arguing (as individuals)"
                ],
                "experiment": "Write 10 complex sentences using different types of conjunctions. Underline the subject and circle the verb. Check that they agree in number."
            }
        ]
    },
    {
        "id": 5,
        "title": "Active and Passive Voice",
        "definitions": {
            "Voice": "The form of a verb that shows whether the subject performs the action (active) or receives the action (passive).",
            "Active Voice": "The voice in which the subject performs the action (e.g., 'Ram eats an apple').",
            "Passive Voice": "The voice in which the subject receives the action (e.g., 'An apple is eaten by Ram').",
            "Agent": "The doer of the action in a passive sentence, usually introduced by 'by' (e.g., 'by Ram').",
            "Auxiliary Verb 'Be'": "The verb (am, is, are, was, were, be, being, been) used to form the passive voice.",
            "Past Participle": "The third form of a verb (V3) used in passive voice (e.g., eaten, written, gone).",
            "Transitive Verb": "A verb that takes a direct object and can be changed to passive voice.",
            "Intransitive Verb": "A verb that does not take a direct object and cannot be changed to passive voice.",
            "Modal Passive": "Passive voice with modal verbs (can, could, should, must, may, might) + be + V3.",
            "Double Object": "Verbs that take two objects (give, send, show) - either object can become the subject in passive."
        },
        "key_concepts": {
            "active_to_passive_rule": "Object of active → Subject of passive; Add 'be' + V3; Subject of active → Agent (by + object).",
            "present_simple_passive": "Active: 'She writes a letter.' Passive: 'A letter is written by her.'",
            "past_simple_passive": "Active: 'She wrote a letter.' Passive: 'A letter was written by her.'",
            "present_continuous_passive": "Active: 'She is writing a letter.' Passive: 'A letter is being written by her.'",
            "past_continuous_passive": "Active: 'She was writing a letter.' Passive: 'A letter was being written by her.'",
            "present_perfect_passive": "Active: 'She has written a letter.' Passive: 'A letter has been written by her.'",
            "past_perfect_passive": "Active: 'She had written a letter.' Passive: 'A letter had been written by her.'",
            "future_simple_passive": "Active: 'She will write a letter.' Passive: 'A letter will be written by her.'",
            "modal_passive": "Active: 'She can write a letter.' Passive: 'A letter can be written by her.'",
            "when_to_use_passive": "When the doer is unknown, unimportant, or obvious; to emphasize the action or receiver."
        },
        "notable_figures": [
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar'",
            "Raymond Murphy (1936-) - Author of 'English Grammar in Use'",
            "Quirk, Greenbaum, Leech, and Svartvik - Authors of 'A Comprehensive Grammar of the English Language'"
        ],
        "important_events": [
            "1960 - L. G. Alexander's 'Longman English Grammar' published",
            "1980 - Raymond Murphy's 'English Grammar in Use' first published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published"
        ],
        "worked_examples": [
            "Change to passive: 'Ram eats an apple.' Answer: 'An apple is eaten by Ram.'",
            "Change to passive: 'She wrote a letter.' Answer: 'A letter was written by her.'",
            "Change to passive: 'They are building a house.' Answer: 'A house is being built by them.'",
            "Change to passive: 'She has finished the work.' Answer: 'The work has been finished by her.'"
        ],
        "exercises": [
            {
                "question": "What is the difference between active and passive voice?",
                "answer": "Active: subject performs the action (Ram eats). Passive: subject receives the action (An apple is eaten by Ram)."
            },
            {
                "question": "Change to passive: 'She writes a letter.'",
                "answer": "A letter is written by her."
            },
            {
                "question": "Change to passive: 'They built a house.'",
                "answer": "A house was built by them."
            },
            {
                "question": "Change to passive: 'He is cooking food.'",
                "answer": "Food is being cooked by him."
            },
            {
                "question": "Change to passive: 'She has completed the work.'",
                "answer": "The work has been completed by her."
            },
            {
                "question": "Change to passive: 'You must do this.'",
                "answer": "This must be done by you."
            },
            {
                "question": "Why can't intransitive verbs be changed to passive?",
                "answer": "Because they do not have a direct object to become the subject."
            },
            {
                "question": "Change to passive: 'They will finish the project.'",
                "answer": "The project will be finished by them."
            },
            {
                "question": "Change to passive: 'Someone stole my bike.'",
                "answer": "My bike was stolen (by someone)."
            },
            {
                "question": "When is passive voice preferred?",
                "answer": "When the doer is unknown, unimportant, or obvious; to emphasize the action or receiver."
            }
        ],
        "key_facts": [
            "Only transitive verbs (verbs with objects) can be changed to passive voice.",
            "The passive voice always uses a form of 'be' + past participle (V3).",
            "In passive voice, the agent (by + doer) can be omitted if it is unknown or unimportant.",
            "The present continuous passive uses 'is/are being' + V3.",
            "The past continuous passive uses 'was/were being' + V3.",
            "Modal verbs in passive: modal + be + V3 (can be done, should be followed).",
            "Verbs with double objects (give, send, show) can form two passive sentences.",
            "Passive voice is common in formal and scientific writing."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Voice Change",
                "sub_topic": "Converting Active to Passive in All Tenses",
                "detailed_content": "Voice change is a fundamental grammar skill. To convert active to passive: (1) Make the object the subject; (2) Add the appropriate form of 'be' + past participle (V3); (3) Add 'by' + the original subject (agent). Tense-wise: Present Simple (is/are + V3), Past Simple (was/were + V3), Present Continuous (is/are being + V3), Past Continuous (was/were being + V3), Present Perfect (has/have been + V3), Past Perfect (had been + V3), Future Simple (will be + V3), Modals (modal + be + V3). Rules: Only transitive verbs can be passive; the agent can be omitted if unknown; verbs with double objects can form two passives. Practice with sentences in all tenses.",
                "key_concepts": [
                    "active voice",
                    "passive voice",
                    "transitive verb",
                    "past participle",
                    "voice change rules",
                    "modal passive"
                ],
                "formulas": [
                    "Present Simple Passive: is/are + V3",
                    "Past Simple Passive: was/were + V3",
                    "Present Continuous Passive: is/are being + V3",
                    "Present Perfect Passive: has/have been + V3",
                    "Future Simple Passive: will be + V3"
                ],
                "examples": [
                    "Active: She writes a letter. Passive: A letter is written by her.",
                    "Active: They are building a house. Passive: A house is being built by them.",
                    "Active: She has finished the work. Passive: The work has been finished by her."
                ],
                "experiment": "Take 10 active sentences in different tenses. Convert each to passive voice. Then convert them back to active. Check that the meaning stays the same."
            }
        ]
    },
    {
        "id": 6,
        "title": "Direct and Indirect Speech (Narration)",
        "definitions": {
            "Direct Speech": "The exact words spoken by a person, enclosed in quotation marks (e.g., 'I am happy,' she said).",
            "Indirect Speech": "The reported or turned speech of a person without quotation marks (e.g., She said that she was happy).",
            "Reporting Verb": "The verb that introduces the reported speech (e.g., said, told, asked, exclaimed).",
            "Reported Clause": "The clause that contains the reported speech (e.g., 'that he was tired').",
            "Quotation Marks": "The marks (' ' or \" \") used to enclose direct speech.",
            "Tense Change Rule": "In indirect speech, the tense of the reported clause usually shifts back (present → past, past → past perfect).",
            "Pronoun Change Rule": "Pronouns in the reported clause change according to the subject, verb, and object of the reporting verb.",
            "Time Expression Change": "Time words change in indirect speech (now → then, today → that day, tomorrow → the next day).",
            "Interrogative Sentence": "A question sentence; in indirect speech, 'said' changes to 'asked' and 'that' is not used.",
            "Imperative Sentence": "A command or request; in indirect speech, 'said' changes to 'ordered', 'requested', 'advised', etc."
        },
        "key_concepts": {
            "direct_to_indirect_basic": "Remove quotation marks, add 'that' (for statements), change tense and pronouns.",
            "tense_shift": "Present Simple → Past Simple; Present Continuous → Past Continuous; Present Perfect → Past Perfect; Past Simple → Past Perfect.",
            "pronoun_changes": "I → he/she, we → they, my → his/her, our → their, me → him/her, us → them.",
            "time_changes": "now → then, today → that day, tomorrow → the next day, yesterday → the previous day, here → there, this → that.",
            "question_to_indirect": "Use 'asked', remove '?', use 'if/whether' for yes-no questions, use question word for wh-questions, change to statement order.",
            "command_to_indirect": "Use 'ordered/requested/advised/told', change verb to 'to + infinitive' (or 'not to + infinitive' for negative).",
            "exclamation_to_indirect": "Remove '!', use 'exclaimed with joy/sorrow/wonder', change to statement.",
            "no_tense_change": "If the reporting verb is in present or future tense, or if the reported speech is a universal truth, tense does not change.",
            "universal_truth_rule": "Universal truths and habitual facts keep their original tense (He said that the sun rises in the east).",
            "common_reporting_verbs": "said, told, asked, exclaimed, ordered, requested, advised, warned, offered, promised."
        },
        "notable_figures": [
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar'",
            "Raymond Murphy (1936-) - Author of 'English Grammar in Use'",
            "Quirk, Greenbaum, Leech, and Svartvik - Authors of 'A Comprehensive Grammar of the English Language'"
        ],
        "important_events": [
            "1960 - L. G. Alexander's 'Longman English Grammar' published",
            "1980 - Raymond Murphy's 'English Grammar in Use' first published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published"
        ],
        "worked_examples": [
            "Change to indirect: He said, 'I am happy.' Answer: He said that he was happy.",
            "Change to indirect: She said, 'I will come tomorrow.' Answer: She said that she would come the next day.",
            "Change to indirect: He said, 'Do not touch the wire.' Answer: He ordered me not to touch the wire.",
            "Change to indirect: She asked, 'Are you coming?' Answer: She asked if I was coming."
        ],
        "exercises": [
            {
                "question": "What is the difference between direct and indirect speech?",
                "answer": "Direct speech quotes exact words with quotation marks; indirect speech reports the meaning without quotation marks."
            },
            {
                "question": "Change to indirect: He said, 'I am a student.'",
                "answer": "He said that he was a student."
            },
            {
                "question": "Change to indirect: She said, 'I will call you tomorrow.'",
                "answer": "She said that she would call me the next day."
            },
            {
                "question": "Change to indirect: He said, 'Do not make noise.'",
                "answer": "He ordered me not to make noise."
            },
            {
                "question": "Change to indirect: She asked, 'Where do you live?'",
                "answer": "She asked where I lived."
            },
            {
                "question": "Change to indirect: He said, 'The sun rises in the east.'",
                "answer": "He said that the sun rises in the east (universal truth, no tense change)."
            },
            {
                "question": "Change to indirect: They said, 'We are playing cricket.'",
                "answer": "They said that they were playing cricket."
            },
            {
                "question": "Change to indirect: The teacher said, 'Read your lessons.'",
                "answer": "The teacher told us to read our lessons."
            },
            {
                "question": "Change to indirect: He said, 'Hurrah! We have won the match.'",
                "answer": "He exclaimed with joy that they had won the match."
            },
            {
                "question": "When does the tense not change in indirect speech?",
                "answer": "When the reporting verb is in present/future tense, or when the reported speech is a universal truth."
            }
        ],
        "key_facts": [
            "Direct speech uses quotation marks; indirect speech does not.",
            "In indirect speech, the reporting verb 'said' often changes to 'told' when there is an object.",
            "The conjunction 'that' is used for statements but not for questions or commands.",
            "Yes-no questions use 'if' or 'whether' in indirect speech.",
            "Wh-questions keep the question word (what, where, when, why, how) in indirect speech.",
            "Commands and requests use 'to + infinitive' in indirect speech.",
            "Time words change: now → then, today → that day, tomorrow → the next day.",
            "If the reporting verb is in past tense, the reported clause tense shifts back one step."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Narration",
                "sub_topic": "Converting Direct to Indirect Speech",
                "detailed_content": "Narration is the process of reporting what someone said. To convert direct to indirect speech: (1) Remove quotation marks; (2) Add 'that' for statements (not for questions/commands); (3) Change the reporting verb (said → told/asked/ordered); (4) Change pronouns (I → he/she, we → they); (5) Shift tense back (present → past, past → past perfect); (6) Change time/place words (now → then, today → that day, here → there). Special cases: Questions use 'if/whether' or keep the wh-word; commands use 'to + infinitive'; exclamations use 'exclaimed with...'. Exceptions: Universal truths and present/future reporting verbs keep the original tense. Practice with all sentence types.",
                "key_concepts": [
                    "direct speech",
                    "indirect speech",
                    "tense shift",
                    "pronoun change",
                    "time change",
                    "question to indirect"
                ],
                "formulas": [
                    "Statement: said that + changed clause",
                    "Question: asked if/whether + statement order",
                    "Command: ordered/told + to + infinitive"
                ],
                "examples": [
                    "Direct: He said, 'I am happy.' Indirect: He said that he was happy.",
                    "Direct: She asked, 'Are you coming?' Indirect: She asked if I was coming.",
                    "Direct: He said, 'Do this.' Indirect: He told me to do this."
                ],
                "experiment": "Interview 3 friends and write down their exact words (direct speech). Then rewrite what they said in indirect speech. Compare the two versions."
            }
        ]
    },
    {
        "id": 7,
        "title": "Sentence Structure: Types, Clauses, and Phrases",
        "definitions": {
            "Sentence": "A group of words that expresses a complete thought, containing a subject and a predicate.",
            "Subject": "The part of a sentence that tells us who or what the sentence is about.",
            "Predicate": "The part of a sentence that tells us something about the subject (contains the verb).",
            "Declarative Sentence": "A statement that declares or asserts something (e.g., 'The sun is hot.').",
            "Interrogative Sentence": "A sentence that asks a question (e.g., 'Is the sun hot?').",
            "Imperative Sentence": "A sentence that gives a command, request, or instruction (e.g., 'Close the door.').",
            "Exclamatory Sentence": "A sentence that expresses strong emotion (e.g., 'What a beautiful flower!').",
            "Phrase": "A group of words that does not contain a subject and a verb (e.g., 'in the morning', 'the tall boy').",
            "Clause": "A group of words that contains a subject and a verb (e.g., 'because he was late').",
            "Independent Clause": "A clause that can stand alone as a complete sentence.",
            "Dependent Clause": "A clause that cannot stand alone and depends on an independent clause.",
            "Noun Clause": "A dependent clause that functions as a noun (e.g., 'What he said is true.').",
            "Adjective Clause": "A dependent clause that functions as an adjective (e.g., 'The boy who won is my friend.').",
            "Adverb Clause": "A dependent clause that functions as an adverb (e.g., 'I will go when I finish.')."
        },
        "key_concepts": {
            "four_types_of_sentences": "Declarative (statement), Interrogative (question), Imperative (command), Exclamatory (emotion).",
            "simple_sentence": "A sentence with one independent clause (e.g., 'I go to school.').",
            "compound_sentence": "A sentence with two or more independent clauses joined by a coordinating conjunction (e.g., 'I went to school and she went to market.').",
            "complex_sentence": "A sentence with one independent clause and one or more dependent clauses (e.g., 'I went to school because I had to study.').",
            "phrase_types": "Noun phrase (the tall boy), Verb phrase (has been studying), Adjective phrase (very happy), Adverb phrase (quite quickly), Prepositional phrase (in the room).",
            "clause_types": "Noun clause (functions as noun), Adjective clause (functions as adjective), Adverb clause (functions as adverb).",
            "coordinating_conjunctions": "For, And, Nor, But, Or, Yet, So (FANBOYS) - join independent clauses.",
            "subordinating_conjunctions": "Because, although, if, when, while, since, until, as, after, before - introduce dependent clauses.",
            "subject_predicate": "Every sentence has a subject (who/what) and a predicate (what is said about the subject).",
            "sentence_elements": "Subject, verb, object, complement, and adverbial are the main elements of a sentence."
        },
        "notable_figures": [
            "Noam Chomsky (1928-) - Developed transformational-generative grammar and sentence structure theory",
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar'",
            "Quirk, Greenbaum, Leech, and Svartvik - Authors of 'A Comprehensive Grammar of the English Language'"
        ],
        "important_events": [
            "1957 - Noam Chomsky's 'Syntactic Structures' revolutionized sentence structure analysis",
            "1960 - L. G. Alexander's 'Longman English Grammar' published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published"
        ],
        "worked_examples": [
            "Identify the type: 'What a beautiful day!' Answer: Exclamatory sentence.",
            "Identify the clause: 'The boy who won the prize is my friend.' Answer: 'who won the prize' is an adjective clause.",
            "Combine into compound: 'He worked hard. He passed.' Answer: 'He worked hard, so he passed.'",
            "Identify the phrase: 'The girl in the red dress is my sister.' Answer: 'in the red dress' is a prepositional phrase."
        ],
        "exercises": [
            {
                "question": "Name the four types of sentences.",
                "answer": "Declarative (statement), Interrogative (question), Imperative (command), Exclamatory (emotion)."
            },
            {
                "question": "What is the difference between a phrase and a clause?",
                "answer": "A phrase has no subject-verb; a clause has a subject and a verb."
            },
            {
                "question": "Identify the type: 'Close the window.'",
                "answer": "Imperative sentence."
            },
            {
                "question": "What is a simple sentence? Give an example.",
                "answer": "A sentence with one independent clause; e.g., 'I go to school.'"
            },
            {
                "question": "What is a compound sentence? Give an example.",
                "answer": "A sentence with two or more independent clauses; e.g., 'I went to school and she went to market.'"
            },
            {
                "question": "What is a complex sentence? Give an example.",
                "answer": "A sentence with one independent and one or more dependent clauses; e.g., 'I went because I had to study.'"
            },
            {
                "question": "Identify the clause: 'I know what he wants.'",
                "answer": "What he wants (noun clause)."
            },
            {
                "question": "Identify the phrase: 'The book on the table is mine.'",
                "answer": "On the table (prepositional phrase)."
            },
            {
                "question": "What is an adjective clause? Give an example.",
                "answer": "A dependent clause that functions as an adjective; e.g., 'The boy who won is my friend.'"
            },
            {
                "question": "Combine: 'It was raining. We went out.' (Use 'although')",
                "answer": "Although it was raining, we went out."
            }
        ],
        "key_facts": [
            "Every complete sentence has a subject and a predicate.",
            "A simple sentence has one independent clause.",
            "A compound sentence has two or more independent clauses joined by FANBOYS.",
            "A complex sentence has one independent and at least one dependent clause.",
            "A phrase is a group of words without a subject-verb pair.",
            "A clause always has a subject and a verb.",
            "Noun clauses can function as subjects, objects, or complements.",
            "Adverb clauses can show time, place, reason, condition, purpose, or contrast."
        ],
        "enriched_topics": [
            {
                "topic": "Sentence Structure Mastery",
                "sub_topic": "Building Correct and Varied Sentences",
                "detailed_content": "Understanding sentence structure is essential for clear writing. Types of sentences: (1) Declarative - makes a statement; (2) Interrogative - asks a question; (3) Imperative - gives a command; (4) Exclamatory - expresses emotion. Sentence complexity: (1) Simple - one independent clause; (2) Compound - two or more independent clauses (FANBOYS); (3) Complex - one independent + dependent clause(s). Phrases vs Clauses: A phrase has no subject-verb (in the morning); a clause has a subject-verb (because I was late). Clause types: Noun clause (What he said is true), Adjective clause (The boy who won), Adverb clause (I will go when I finish). Good writing uses a mix of simple, compound, and complex sentences for variety and clarity.",
                "key_concepts": [
                    "four sentence types",
                    "simple compound complex",
                    "phrase vs clause",
                    "noun clause",
                    "adjective clause",
                    "adverb clause"
                ],
                "formulas": [],
                "examples": [
                    "Simple: I go to school.",
                    "Compound: I went to school and she went to market.",
                    "Complex: I went to school because I had to study."
                ],
                "experiment": "Write a paragraph (100 words) about your day. Identify and underline all simple, compound, and complex sentences. Count how many of each type you used."
            }
        ]
    },
    {
        "id": 8,
        "title": "Writing Skills: Compositions, Letters, Notices, and Emails",
        "definitions": {
            "Composition": "A piece of writing on a particular topic, organized into paragraphs with an introduction, body, and conclusion.",
            "Paragraph": "A distinct section of a piece of writing, usually dealing with a single theme and indicated by a new line or indentation.",
            "Topic Sentence": "The main sentence of a paragraph that states its central idea.",
            "Formal Letter": "A letter written to an authority, official, or organization in a formal tone (e.g., to a principal, editor, or manager).",
            "Informal Letter": "A letter written to friends or family in a casual, personal tone.",
            "Notice": "A short written announcement displayed publicly to inform people about an event, meeting, or important information.",
            "Email": "An electronic message sent over the internet, with a subject line, salutation, body, and closing.",
            "Invitation Card": "A formal or informal card inviting someone to an event (party, wedding, function).",
            "Report": "A written account of an event, investigation, or study, presenting facts and findings.",
            "Narrative Writing": "Writing that tells a story, with characters, setting, plot, and a sequence of events."
        },
        "key_concepts": {
            "paragraph_structure": "Topic sentence (main idea), supporting sentences (details, examples), concluding sentence (summary).",
            "composition_structure": "Introduction (hook, background), body (main points with examples), conclusion (summary, final thought).",
            "formal_letter_format": "Sender's address, date, recipient's address, subject, salutation (Dear Sir/Madam), body, closing (Yours faithfully), signature.",
            "informal_letter_format": "Sender's address, date, salutation (Dear friend), body (casual), closing (Yours lovingly), signature.",
            "notice_format": "Name of organization, 'NOTICE' heading, date, heading (topic), body (what, when, where, who), signature (name, designation).",
            "email_format": "To, From, Subject, Salutation, Body, Closing, Signature. Keep it concise and professional.",
            "invitation_format": "Host's name, request the pleasure of your company, event details (date, time, venue), RSVP details.",
            "report_format": "Title, date, introduction (purpose), body (findings, details), conclusion (summary, recommendations).",
            "writing_tips": "Use clear language, correct grammar, proper punctuation, and organize ideas logically. Proofread before submitting.",
            "narrative_elements": "Characters, setting, plot (beginning, middle, end), conflict, resolution, theme."
        },
        "notable_figures": [
            "George Orwell (1903-1950) - Essayist known for clear, powerful writing ('Politics and the English Language')",
            "William Strunk Jr. (1869-1946) - Co-author of 'The Elements of Style', a classic writing guide",
            "E. B. White (1899-1985) - Revised 'The Elements of Style', renowned essayist and author"
        ],
        "important_events": [
            "1918 - 'The Elements of Style' by William Strunk Jr. first published",
            "1959 - E. B. White revised and expanded 'The Elements of Style' (the 'Little Book')",
            "1946 - George Orwell's essay 'Politics and the English Language' published"
        ],
        "worked_examples": [
            "Write a topic sentence: 'Pollution is a serious problem.' Answer: A good topic sentence states the main idea clearly.",
            "Write a formal letter opening: 'Respected Sir, I am writing to inform you that...' Answer: Formal, respectful tone.",
            "Write a notice heading: 'NOTICE - Annual Sports Day' Answer: Clear, concise heading with the event name.",
            "Write an email subject: 'Request for Leave - 5th December 2024' Answer: Specific, informative subject line."
        ],
        "exercises": [
            {
                "question": "What are the three parts of a paragraph?",
                "answer": "Topic sentence (main idea), supporting sentences (details), concluding sentence (summary)."
            },
            {
                "question": "What is the difference between a formal and informal letter?",
                "answer": "Formal: to authorities, formal tone, 'Dear Sir/Madam', 'Yours faithfully'. Informal: to friends/family, casual tone, 'Dear friend', 'Yours lovingly'."
            },
            {
                "question": "What are the essential elements of a notice?",
                "answer": "Name of organization, 'NOTICE' heading, date, heading, body (what, when, where, who), signature (name, designation)."
            },
            {
                "question": "What should be included in an email subject line?",
                "answer": "A clear, concise summary of the email's purpose (e.g., 'Request for Leave - 5th December')."
            },
            {
                "question": "What are the three parts of a composition?",
                "answer": "Introduction (hook, background), body (main points), conclusion (summary, final thought)."
            },
            {
                "question": "Write the format of a formal letter.",
                "answer": "Sender's address, date, recipient's address, subject, salutation, body, closing, signature."
            },
            {
                "question": "What are the elements of a narrative?",
                "answer": "Characters, setting, plot (beginning, middle, end), conflict, resolution, theme."
            },
            {
                "question": "What is a topic sentence? Give an example.",
                "answer": "The main sentence of a paragraph; e.g., 'Pollution is a serious problem.'"
            },
            {
                "question": "What is the difference between a report and a composition?",
                "answer": "A report presents facts and findings of an investigation; a composition expresses ideas on a topic."
            },
            {
                "question": "Give three tips for good writing.",
                "answer": "Use clear language, correct grammar and punctuation, organize ideas logically, and proofread before submitting."
            }
        ],
        "key_facts": [
            "A paragraph should focus on one main idea (topic sentence).",
            "Formal letters use 'Yours faithfully' (when you don't know the name) or 'Yours sincerely' (when you know the name).",
            "Notices should be concise, clear, and include all essential information (what, when, where, who).",
            "Emails should have a clear subject line and be concise and professional.",
            "The Elements of Style (Strunk & White) is one of the most widely used writing guides.",
            "A good composition has a clear introduction, well-organized body, and strong conclusion.",
            "Narrative writing tells a story with characters, setting, and plot.",
            "Always proofread your writing for spelling, grammar, and punctuation errors."
        ],
        "enriched_topics": [
            {
                "topic": "Effective Writing Skills",
                "sub_topic": "Mastering Different Types of Writing",
                "detailed_content": "Writing is an essential skill for communication. Key types: (1) Paragraph - topic sentence, supporting details, conclusion; (2) Composition - introduction, body, conclusion; (3) Formal Letter - structured format, formal tone, to authorities; (4) Informal Letter - casual tone, to friends/family; (5) Notice - concise announcement with essential details; (6) Email - subject line, salutation, body, closing; (7) Report - facts and findings; (8) Narrative - story with characters, setting, plot. Tips for good writing: plan before writing, use clear language, correct grammar and punctuation, organize ideas logically, and proofread. Practice writing different types regularly to improve.",
                "key_concepts": [
                    "paragraph structure",
                    "composition",
                    "formal letter",
                    "notice",
                    "email",
                    "narrative writing"
                ],
                "formulas": [],
                "examples": [
                    "Formal letter: Dear Sir/Madam ... Yours faithfully",
                    "Notice: NOTICE - Annual Sports Day - 15th December",
                    "Email subject: Request for Leave - 5th December 2024"
                ],
                "experiment": "Write a formal letter to your principal requesting a school trip. Then write a notice announcing the trip. Compare the tone and format of both."
            }
        ]
    },
    {
        "id": 9,
        "title": "Literature: Poetry and Prose Comprehension",
        "definitions": {
            "Poetry": "A form of literature that uses aesthetic and rhythmic qualities of language to evoke meaning and emotion.",
            "Prose": "Ordinary written or spoken language, without a structured metrical pattern (e.g., stories, essays, articles).",
            "Stanza": "A grouped set of lines within a poem, separated by a blank line (like a paragraph in prose).",
            "Rhyme": "The repetition of similar sounding words, usually at the end of lines in a poem.",
            "Rhyme Scheme": "The pattern of rhymes at the end of each line of a poem (e.g., ABAB, AABB).",
            "Meter": "The rhythmic structure of a verse, determined by the number and type of feet per line.",
            "Imagery": "Descriptive language that appeals to the senses (sight, sound, touch, taste, smell).",
            "Theme": "The central idea or message of a literary work.",
            "Mood": "The atmosphere or feeling created by a literary work.",
            "Tone": "The author's attitude toward the subject or audience.",
            "Prose Comprehension": "The ability to understand, interpret, and analyse a passage of prose.",
            "Inference": "A conclusion reached on the basis of evidence and reasoning, not explicitly stated in the text."
        },
        "key_concepts": {
            "poetry_types": "Narrative (tells a story), Lyrical (expresses emotion), Haiku (3 lines, 5-7-5 syllables), Free verse (no fixed rhyme or meter).",
            "poetic_devices": "Simile (like/as), Metaphor (direct comparison), Personification (giving human qualities), Alliteration (repeated consonant sounds), Onomatopoeia (sound words).",
            "simile": "A comparison using 'like' or 'as' (e.g., 'as brave as a lion').",
            "metaphor": "A direct comparison without 'like' or 'as' (e.g., 'The world is a stage').",
            "personification": "Giving human qualities to non-human things (e.g., 'The wind whispered').",
            "alliteration": "Repetition of initial consonant sounds (e.g., 'Peter Piper picked a peck').",
            "prose_comprehension_steps": "Read carefully, identify main idea, note key details, make inferences, answer questions, summarise.",
            "literary_analysis": "Identify theme, characters, setting, plot, conflict, resolution, and the author's message.",
            "reading_strategies": "Predict, question, visualise, connect, summarise, infer, evaluate.",
            "context_clues": "Using surrounding words to understand the meaning of an unfamiliar word."
        },
        "notable_figures": [
            "William Shakespeare (1564-1616) - Greatest English playwright and poet",
            "Robert Frost (1874-1963) - American poet known for realistic depictions of rural life",
            "Rabindranath Tagore (1861-1941) - First non-European Nobel laureate in Literature (1913)",
            "Rudyard Kipling (1865-1936) - British-Indian author, Nobel laureate (1907)"
        ],
        "important_events": [
            "1913 - Rabindranath Tagore won the Nobel Prize in Literature for 'Gitanjali'",
            "1907 - Rudyard Kipling won the Nobel Prize in Literature",
            "1961 - Robert Frost read 'The Gift Outright' at President Kennedy's inauguration"
        ],
        "worked_examples": [
            "Identify the figure of speech: 'The wind whispered through the trees.' Answer: Personification (wind given human quality of whispering).",
            "Identify the figure of speech: 'Her smile is like sunshine.' Answer: Simile (comparison using 'like').",
            "Identify the figure of speech: 'The world is a stage.' Answer: Metaphor (direct comparison).",
            "What is the theme of a poem about nature? Answer: The beauty and importance of the natural world."
        ],
        "exercises": [
            {
                "question": "What is the difference between poetry and prose?",
                "answer": "Poetry has structured rhythm, rhyme, and meter; prose is ordinary written language without metrical structure."
            },
            {
                "question": "What is a stanza?",
                "answer": "A grouped set of lines within a poem, separated by a blank line (like a paragraph)."
            },
            {
                "question": "Identify the figure of speech: 'He is as strong as an ox.'",
                "answer": "Simile (comparison using 'as')."
            },
            {
                "question": "Identify the figure of speech: 'The flowers danced in the breeze.'",
                "answer": "Personification (flowers given human quality of dancing)."
            },
            {
                "question": "Identify the figure of speech: 'Her eyes are diamonds.'",
                "answer": "Metaphor (direct comparison without 'like' or 'as')."
            },
            {
                "question": "What is alliteration? Give an example.",
                "answer": "Repetition of initial consonant sounds; e.g., 'She sells seashells by the seashore.'"
            },
            {
                "question": "What is the theme of a literary work?",
                "answer": "The central idea or message of the work."
            },
            {
                "question": "What are the steps for prose comprehension?",
                "answer": "Read carefully, identify main idea, note key details, make inferences, answer questions, summarise."
            },
            {
                "question": "What is inference in reading?",
                "answer": "A conclusion reached based on evidence and reasoning, not explicitly stated in the text."
            },
            {
                "question": "Name two types of poetry.",
                "answer": "Narrative (tells a story) and Lyrical (expresses emotion). Also: Haiku, Free verse."
            }
        ],
        "key_facts": [
            "Poetry uses rhythm, rhyme, and meter to create aesthetic effects.",
            "A stanza is like a paragraph in a poem.",
            "Simile uses 'like' or 'as'; metaphor makes a direct comparison.",
            "Personification gives human qualities to non-human things.",
            "Alliteration is the repetition of initial consonant sounds.",
            "The theme is the central message or idea of a literary work.",
            "Rabindranath Tagore was the first non-European to win the Nobel Prize in Literature (1913).",
            "Prose comprehension requires careful reading, inference, and analysis."
        ],
        "enriched_topics": [
            {
                "topic": "Understanding Poetry and Prose",
                "sub_topic": "Analyzing Literary Works",
                "detailed_content": "Literature enriches our understanding of the world. Poetry uses rhythm, rhyme, and meter to evoke emotion and meaning. Types: Narrative (tells a story), Lyrical (expresses emotion), Haiku (3 lines, 5-7-5 syllables), Free verse (no fixed pattern). Poetic devices: Simile (like/as), Metaphor (direct comparison), Personification (human qualities), Alliteration (repeated sounds), Onomatopoeia (sound words). Prose includes stories, essays, and articles. Comprehension steps: read carefully, identify main idea, note details, make inferences, answer questions, summarise. Literary analysis: identify theme, characters, setting, plot, conflict, and the author's message. Practice by reading poems and prose passages, identifying figures of speech, and discussing themes.",
                "key_concepts": [
                    "poetry types",
                    "poetic devices",
                    "simile",
                    "metaphor",
                    "personification",
                    "prose comprehension"
                ],
                "formulas": [],
                "examples": [
                    "Simile: as brave as a lion",
                    "Metaphor: The world is a stage",
                    "Personification: The wind whispered"
                ],
                "experiment": "Read a poem and identify all figures of speech (simile, metaphor, personification, alliteration). Write a short paragraph explaining the theme of the poem."
            }
        ]
    },
    {
        "id": 10,
        "title": "Vocabulary, Spelling, Synonyms, Antonyms, and Figures of Speech",
        "definitions": {
            "Vocabulary": "The body of words known and used by a person or in a particular language.",
            "Synonym": "A word that has the same or nearly the same meaning as another word (e.g., happy/glad, big/large).",
            "Antonym": "A word that has the opposite meaning of another word (e.g., hot/cold, happy/sad).",
            "Homonym": "Words that sound alike but have different meanings (e.g., sea/see, flour/flower).",
            "Homophone": "Words that sound the same but have different spellings and meanings (e.g., to/too/two, there/their/they're).",
            "Homograph": "Words that are spelled the same but have different meanings (e.g., bat (animal)/(sports), tear (drop)/(rip)).",
            "Prefix": "A group of letters added to the beginning of a word to change its meaning (e.g., un- in unhappy, re- in redo).",
            "Suffix": "A group of letters added to the end of a word to change its meaning or part of speech (e.g., -ful in beautiful, -less in hopeless).",
            "Root Word": "The base form of a word to which prefixes and suffixes are added.",
            "Figure of Speech": "A word or phrase used in a non-literal way to create a special effect or meaning.",
            "Idiom": "A phrase whose meaning cannot be understood from the literal meanings of its words (e.g., 'break a leg', 'piece of cake').",
            "One-word Substitution": "A single word that expresses the meaning of a phrase or group of words (e.g., 'bibliophile' = lover of books)."
        },
        "key_concepts": {
            "synonym_usage": "Using synonyms avoids repetition and enriches writing (happy → joyful, delighted, content).",
            "antonym_usage": "Antonyms help understand word meanings by contrast (hot ↔ cold, light ↔ dark).",
            "common_prefixes": "un- (not), re- (again), pre- (before), dis- (not/opposite), im- (not), in- (not), non- (not), over- (excessive).",
            "common_suffixes": "-ful (full of), -less (without), -ness (state of), -ly (in a manner), -able (capable of), -tion (action/state).",
            "homophone_examples": "to/too/two, there/their/they're, sea/see, flour/flower, bare/bear, write/right, peace/piece.",
            "common_idioms": "Break a leg (good luck), Piece of cake (easy), Hit the nail on the head (exactly right), Under the weather (feeling ill).",
            "one_word_substitutions": "Bibliophile (book lover), Philanthropist (lover of humanity), Insomniac (unable to sleep), Vegetarian (eats no meat).",
            "spelling_rules": "i before e except after c (receive, believe); change y to i before adding suffix (happy → happiness); double consonant after short vowel (run → running).",
            "word_building": "Combine root + prefix + suffix to create new words (un + happy + ness = unhappiness).",
            "context_meaning": "Use context clues to determine the meaning of unfamiliar words."
        },
        "notable_figures": [
            "Samuel Johnson (1709-1784) - Compiled the first comprehensive English dictionary (1755)",
            "Noah Webster (1758-1843) - American lexicographer, created 'Webster's Dictionary'",
            "James Murray (1837-1915) - Primary editor of the Oxford English Dictionary"
        ],
        "important_events": [
            "1755 - Samuel Johnson's 'A Dictionary of the English Language' published",
            "1828 - Noah Webster's 'An American Dictionary of the English Language' published",
            "1884 - First fascicle of the Oxford English Dictionary published"
        ],
        "worked_examples": [
            "Give a synonym for 'happy': Answer: Glad, delighted, joyful, content.",
            "Give an antonym for 'brave': Answer: Cowardly, fearful, timid.",
            "Add a prefix to 'do' to mean 'do again': Answer: Redo (re- + do).",
            "Identify the homophone: 'I will see the sea.' Answer: See/sea (sound alike, different meanings)."
        ],
        "exercises": [
            {
                "question": "What is a synonym? Give two examples.",
                "answer": "A word with the same meaning; e.g., happy/glad, big/large, fast/quick."
            },
            {
                "question": "What is an antonym? Give two examples.",
                "answer": "A word with the opposite meaning; e.g., hot/cold, happy/sad, up/down."
            },
            {
                "question": "What is the difference between a homophone and a homograph?",
                "answer": "Homophone: sounds the same, different spelling/meaning (sea/see). Homograph: spelled the same, different meaning (bat-animal/bat-sport)."
            },
            {
                "question": "Add a prefix to 'appear' to mean 'not appear'.",
                "answer": "Disappear (dis- + appear)."
            },
            {
                "question": "Add a suffix to 'care' to mean 'full of care'.",
                "answer": "Careful (care + -ful)."
            },
            {
                "question": "What is an idiom? Give two examples.",
                "answer": "A phrase with a non-literal meaning; e.g., 'break a leg' (good luck), 'piece of cake' (easy)."
            },
            {
                "question": "Give a one-word substitution for 'a person who loves books'.",
                "answer": "Bibliophile."
            },
            {
                "question": "What is the spelling rule for 'i before e'?",
                "answer": "I before e, except after c (e.g., receive, believe; but weigh, neighbor)."
            },
            {
                "question": "Give synonyms for 'beautiful'.",
                "answer": "Pretty, lovely, attractive, gorgeous, handsome."
            },
            {
                "question": "Give antonyms for 'generous'.",
                "answer": "Selfish, stingy, mean, greedy."
            }
        ],
        "key_facts": [
            "English has over 170,000 words in current use.",
            "Synonyms help avoid repetition and make writing more interesting.",
            "Antonyms help understand word meanings by contrast.",
            "Homophones sound the same but have different spellings and meanings.",
            "Prefixes change the meaning of a word (un- = not, re- = again).",
            "Suffixes change the meaning or part of speech (-ful = full of, -less = without).",
            "Samuel Johnson published the first comprehensive English dictionary in 1755.",
            "Idioms are phrases whose meaning cannot be understood literally."
        ],
        "enriched_topics": [
            {
                "topic": "Building a Strong Vocabulary",
                "sub_topic": "Mastering Words, Spelling, and Figures of Speech",
                "detailed_content": "A strong vocabulary is essential for effective communication. Key concepts: (1) Synonyms - words with similar meanings (happy/glad); use them to avoid repetition; (2) Antonyms - words with opposite meanings (hot/cold); use them to understand contrasts; (3) Homophones - sound alike, different meanings (sea/see); (4) Homographs - spelled alike, different meanings (bat-animal/bat-sport); (5) Prefixes - added to beginning (un-, re-, dis-); (6) Suffixes - added to end (-ful, -less, -ness); (7) Idioms - phrases with non-literal meanings (break a leg); (8) One-word substitutions - single words for phrases (bibliophile = book lover). Spelling rules: i before e except after c, double consonant after short vowel. Practice by reading widely, learning new words daily, and using them in sentences.",
                "key_concepts": [
                    "synonyms",
                    "antonyms",
                    "homophones",
                    "prefixes",
                    "suffixes",
                    "idioms"
                ],
                "formulas": [],
                "examples": [
                    "Synonyms: happy/glad/joyful",
                    "Antonyms: hot/cold, up/down",
                    "Prefix: un- (unhappy), re- (redo)",
                    "Suffix: -ful (beautiful), -less (hopeless)"
                ],
                "experiment": "Create a 'Vocabulary Journal' with 5 new words each week. Write the word, meaning, synonym, antonym, and use it in a sentence. Review weekly."
            }
        ]
    }
]


def build_rag_rows(chapters):
    """Convert chapters to RAG CSV rows."""
    rows = []
    for ch in chapters:
        # Definitions
        for term, definition in ch['definitions'].items():
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Definition: {term}',
                'detailed_content': definition,
                'key_concepts': term,
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Key Concepts
        for concept, content in ch['key_concepts'].items():
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Key Concept: {concept.replace("_", " ").title()}',
                'detailed_content': content,
                'key_concepts': concept,
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Worked Examples
        for i, example in enumerate(ch['worked_examples'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Worked Example {i}',
                'detailed_content': example,
                'key_concepts': '',
                'formulas': '',
                'examples': example,
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Exercises
        for i, ex in enumerate(ch['exercises'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Exercise {i}',
                'detailed_content': f"Q: {ex['question']}\nA: {ex['answer']}",
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Key Facts
        for i, fact in enumerate(ch['key_facts'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Key Fact {i}',
                'detailed_content': fact,
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': fact
            })
        # Notable Figures
        for i, figure in enumerate(ch['notable_figures'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Notable Figure {i}',
                'detailed_content': figure,
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': figure,
                'important_events': '',
                'key_facts': ''
            })
        # Important Events
        for i, event in enumerate(ch['important_events'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Important Event {i}',
                'detailed_content': event,
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': event,
                'key_facts': ''
            })
    return rows


def build_enriched_rows(chapters):
    """Convert enriched topics to enriched RAG CSV rows."""
    rows = []
    for ch in chapters:
        for topic in ch['enriched_topics']:
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f"{topic['topic']}: {topic['sub_topic']}",
                'detailed_content': topic['detailed_content'],
                'key_concepts': '; '.join(topic['key_concepts']),
                'formulas': '; '.join(topic['formulas']) if topic['formulas'] else '',
                'examples': '; '.join(topic['examples']) if topic['examples'] else '',
                'experiment': topic['experiment']
            })
    return rows


def main():
    output_dir = 'class7/english'
    os.makedirs(output_dir, exist_ok=True)

    # Build complete JSON
    complete = {
        'metadata': {
            'board': 'ICSE',
            'class': 7,
            'subject': 'English',
            'textbook': 'ICSE English Grammar & Composition (Wren & Martin / Total English)',
            'academic_year': '2026-27',
            'data_type': 'complete_chapter_content',
            'total_chapters': len(CHAPTERS),
            'description': 'Exhaustive chapter-level content with definitions, key concepts, examples, exercises, and enriched topics for ICSE Class 7 English RAG system',
            'enriched_topics_added': sum(len(ch['enriched_topics']) for ch in CHAPTERS),
            'enrichment_date': '2026-12-03'
        },
        'chapters': CHAPTERS
    }

    json_path = os.path.join(output_dir, 'icse_class7_english_complete.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(complete, f, indent=2, ensure_ascii=False)
    print(f'Created: {json_path} ({os.path.getsize(json_path) // 1024} KB)')

    # Build and write RAG CSV
    rag_rows = build_rag_rows(CHAPTERS)
    rag_csv_path = os.path.join(output_dir, 'icse_class7_english_rag.csv')
    fieldnames = ['chapter', 'topic', 'sub_topic', 'detailed_content', 'key_concepts',
                  'formulas', 'examples', 'experiment', 'notable_figures',
                  'important_events', 'key_facts']
    with open(rag_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rag_rows)
    print(f'Created: {rag_csv_path} ({len(rag_rows)} rows)')

    # Build and write enriched RAG CSV
    enriched_rows = build_enriched_rows(CHAPTERS)
    enriched_csv_path = os.path.join(output_dir, 'icse_class7_english_enriched_rag.csv')
    enriched_fieldnames = ['chapter', 'topic', 'sub_topic', 'detailed_content',
                           'key_concepts', 'formulas', 'examples', 'experiment']
    with open(enriched_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=enriched_fieldnames)
        writer.writeheader()
        writer.writerows(enriched_rows)
    print(f'Created: {enriched_csv_path} ({len(enriched_rows)} rows)')

    # Summary
    print()
    print('=== CLASS 7 ENGLISH DATASET SUMMARY ===')
    for ch in CHAPTERS:
        defs = len(ch['definitions'])
        enrich = len(ch['enriched_topics'])
        print(f"  {ch['id']}. {ch['title'][:55]:58s} ({defs} defs, {enrich} enriched)")
    print(f"\nTotal: {len(CHAPTERS)} chapters, {len(rag_rows)} RAG rows, {len(enriched_rows)} enriched rows")


if __name__ == '__main__':
    main()
