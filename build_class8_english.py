#!/usr/bin/env python3
"""
ICSE Class 8 English Dataset Generator
Builds complete JSON + rag.csv + enriched_rag.csv files
Matches the format of existing Class 6/7 datasets.
"""
import json
import csv
import os

CHAPTERS = [
    {
        "id": 1,
        "title": "Parts of Speech: Comprehensive Revision",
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
            "Article": "A word used before a noun to limit or define it: 'a' and 'an' (indefinite), 'the' (definite).",
            "Determiner": "A word placed before a noun to specify or quantify it (e.g., this, that, some, any, each, every).",
            "Transitive Verb": "A verb that requires a direct object to complete its meaning (e.g., 'She reads a book').",
            "Intransitive Verb": "A verb that does not require a direct object (e.g., 'He sleeps', 'The sun rises').",
            "Linking Verb": "A verb that connects the subject to a subject complement (e.g., is, seem, become, appear).",
            "Auxiliary Verb": "A helping verb used with a main verb to form tenses, voices, or moods (e.g., is, has, will, can, may).",
            "Collective Noun": "A noun that refers to a group of things or people (e.g., team, flock, army, family).",
            "Abstract Noun": "A noun that names an idea, quality, or state (e.g., happiness, freedom, beauty, courage).",
            "Reflexive Pronoun": "A pronoun ending in -self or -selves used when the subject and object are the same (e.g., myself, yourself, themselves).",
            "Demonstrative Pronoun": "A pronoun that points to specific things (e.g., this, that, these, those).",
            "Relative Pronoun": "A pronoun that introduces a relative clause (e.g., who, whom, whose, which, that).",
            "Interrogative Pronoun": "A pronoun used to ask questions (e.g., who, what, which, whose, whom)."
        },
        "key_concepts": {
            "eight_parts_of_speech": "Noun, Pronoun, Verb, Adjective, Adverb, Preposition, Conjunction, Interjection.",
            "noun_types": "Common, Proper, Collective, Material, Abstract.",
            "pronoun_types": "Personal, Possessive, Reflexive, Demonstrative, Relative, Interrogative, Indefinite.",
            "verb_classification": "Main verbs (action/state) and auxiliary/helping verbs (is, have, will, can, do).",
            "adjective_degrees": "Positive (tall), Comparative (taller), Superlative (tallest).",
            "adverb_types": "Manner (quickly), Place (here), Time (now), Frequency (always), Degree (very).",
            "preposition_usage": "Shows time (at 5 pm), place (in the room), direction (to school), and relationship.",
            "conjunction_types": "Coordinating (and, but, or), Subordinating (because, although, if), Correlative (either...or, neither...nor).",
            "article_rules": "A/an before consonant/vowel sounds; 'the' for specific or previously mentioned nouns.",
            "interjection_examples": "Oh! (surprise), Alas! (sorrow), Hurrah! (joy), Ouch! (pain), Bravo! (praise)."
        },
        "notable_figures": [
            "P. C. Wren and H. Martin - Authors of 'High School English Grammar and Composition', a standard grammar reference",
            "Noam Chomsky (1928-) - Linguist who revolutionized the study of grammar and syntax",
            "Ferdinand de Saussure (1857-1913) - Father of modern linguistics",
            "L. G. Alexander (1907-1994) - Author of 'Longman English Grammar', widely used in schools",
            "Raymond Murphy (1936-) - Author of 'English Grammar in Use', the world's most popular grammar book"
        ],
        "important_events": [
            "1932 - Wren and Martin's 'High School English Grammar and Composition' first published",
            "1916 - Ferdinand de Saussure's 'Course in General Linguistics' published, founding structural linguistics",
            "1957 - Noam Chomsky's 'Syntactic Structures' transformed the study of grammar",
            "1980 - Raymond Murphy's 'English Grammar in Use' first published",
            "1988 - L. G. Alexander's 'Longman English Grammar' published"
        ],
        "worked_examples": [
            "Identify the part of speech: 'She quickly ran to the store.' Answer: 'She' (pronoun), 'quickly' (adverb), 'ran' (verb), 'to' (preposition), 'the' (article), 'store' (noun).",
            "Identify the interjection: 'Alas! I have failed.' Answer: 'Alas' is an interjection expressing sorrow.",
            "Identify the conjunction: 'I wanted to go, but I was too busy.' Answer: 'but' is a coordinating conjunction.",
            "Identify the auxiliary verb: 'She has finished her work.' Answer: 'has' is the auxiliary verb.",
            "Identify the type of noun: 'The team won the match.' Answer: 'team' is a collective noun.",
            "Identify the pronoun type: 'Each student received a prize.' Answer: 'Each' is an indefinite pronoun.",
            "Identify the article: 'She is an honest girl.' Answer: 'an' is used before the vowel sound 'o' in honest."
        ],
        "exercises": [
            {"question": "Name the eight parts of speech.", "answer": "Noun, Pronoun, Verb, Adjective, Adverb, Preposition, Conjunction, Interjection."},
            {"question": "What is a pronoun? Give three examples.", "answer": "A word used in place of a noun; e.g., he, she, it, they."},
            {"question": "What is the difference between a transitive and intransitive verb?", "answer": "A transitive verb requires a direct object (reads a book); an intransitive verb does not (sleeps)."},
            {"question": "Identify the adverb: 'He speaks softly.'", "answer": "Softly (adverb of manner)."},
            {"question": "What is an interjection? Give two examples.", "answer": "A word expressing sudden emotion; e.g., Oh! (surprise), Alas! (sorrow)."},
            {"question": "Identify the preposition: 'The book is on the table.'", "answer": "On."},
            {"question": "What are the three principal parts of the verb 'write'?", "answer": "Write (base), wrote (past), written (past participle)."},
            {"question": "Identify the conjunction: 'Either you come, or I go.'", "answer": "Either...or (correlative conjunction)."},
            {"question": "What is an auxiliary verb? Give two examples.", "answer": "A helping verb; e.g., is, has, will, can, may."},
            {"question": "Identify the part of speech: 'The beautiful flower bloomed.'", "answer": "The (article), beautiful (adjective), flower (noun), bloomed (verb)."},
            {"question": "What is a collective noun? Give two examples.", "answer": "A noun referring to a group; e.g., team, flock, army, family."},
            {"question": "When do we use 'an' instead of 'a'?", "answer": "Before words starting with a vowel sound (an apple, an hour)."},
            {"question": "Identify the reflexive pronoun: 'She hurt herself.'", "answer": "Herself."},
            {"question": "What is a demonstrative pronoun? Give examples.", "answer": "A pronoun that points to specific things; e.g., this, that, these, those."},
            {"question": "Identify the relative pronoun: 'The boy who won is my friend.'", "answer": "Who."}
        ],
        "key_facts": [
            "The word 'grammar' comes from the Greek 'grammatike', meaning 'the art of letters'.",
            "Some words can function as different parts of speech depending on context (e.g., 'book' can be a noun or verb).",
            "Articles (a, an, the) are sometimes considered a type of determiner.",
            "Interjections are the only part of speech not grammatically connected to the rest of the sentence.",
            "The verb 'to be' (am, is, are, was, were) is the most commonly used verb in English.",
            "Adverbs often end in '-ly' (quickly, happily), but not always (fast, hard, very).",
            "Prepositions are always followed by a noun or pronoun (the object of the preposition).",
            "Conjunctions can connect words, phrases, or entire clauses.",
            "A sentence must have at least one subject and one verb to be complete.",
            "Homophones are words that sound the same but have different meanings and spellings (e.g., to, too, two)."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Parts of Speech",
                "sub_topic": "A Complete Guide to Word Classes",
                "detailed_content": "Parts of speech are the foundation of English grammar. To master them: (1) Nouns name things - practice identifying common, proper, collective, material, and abstract nouns; (2) Pronouns replace nouns - learn personal, possessive, reflexive, demonstrative, relative, and interrogative pronouns; (3) Verbs show action or state - understand transitive, intransitive, and linking verbs; (4) Adjectives describe nouns - practice positive, comparative, and superlative degrees; (5) Adverbs modify verbs, adjectives, or other adverbs - learn manner, place, time, frequency, and degree; (6) Prepositions show relationships - practice time, place, and direction; (7) Conjunctions connect - learn coordinating, subordinating, and correlative conjunctions; (8) Interjections express emotion - recognize common interjections. Practice by analysing sentences and identifying each word's part of speech.",
                "key_concepts": ["eight parts of speech", "noun types", "pronoun types", "verb types", "adverb types", "preposition usage"],
                "formulas": [],
                "examples": ["Noun: The teacher (common), Delhi (proper), team (collective)", "Verb: runs (intransitive), reads a book (transitive), is (linking)"],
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
            "Auxiliary Verbs for Tenses": "Helper verbs used to form tenses: be (am, is, are, was, were, being, been), have (have, has, had), do (do, does, did), will, shall.",
            "Signal Words": "Words that indicate the tense: always, usually, now, today (present); yesterday, last week, ago (past); tomorrow, next week, soon (future)."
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
            "signal_words": "Present: always, usually, now, today. Past: yesterday, last week, ago, in 2010. Future: tomorrow, next week, soon, in the future.",
            "tense_consistency": "In a sentence or paragraph, maintain consistent tense unless there is a logical reason to shift."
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
            "Identify the tense: 'I have been waiting for two hours.' Answer: Present Perfect Continuous.",
            "Change to Past Continuous: 'He sleeps when I called.' Answer: 'He was sleeping when I called.'",
            "Change to Future Perfect: 'I finish my work by 5 pm.' Answer: 'I will have finished my work by 5 pm.'",
            "Identify the tense: 'They had been playing for an hour when it started raining.' Answer: Past Perfect Continuous."
        ],
        "exercises": [
            {"question": "What is the Present Simple tense used for? Give two examples.", "answer": "Habitual actions and general truths; e.g., 'I play cricket', 'The sun rises in the east'."},
            {"question": "Change to Present Continuous: 'He writes a letter.'", "answer": "He is writing a letter."},
            {"question": "What is the difference between Present Perfect and Past Simple?", "answer": "Present Perfect connects past to present (I have eaten); Past Simple is for completed past actions (I ate yesterday)."},
            {"question": "Change to Past Perfect: 'She finished her work. Then she went home.'", "answer": "She had finished her work before she went home."},
            {"question": "What is the Future Continuous tense used for?", "answer": "Actions that will be in progress at a specific time in the future; e.g., 'I will be studying at 8 pm'."},
            {"question": "Identify the tense: 'We have lived here for ten years.'", "answer": "Present Perfect."},
            {"question": "Change to Past Simple: 'They are playing football now.' (Change to a past action)", "answer": "They played football yesterday."},
            {"question": "What signal words are used with the Present Perfect tense?", "answer": "Already, yet, just, ever, never, since, for."},
            {"question": "Change to Future Perfect: 'She completes the project by Friday.'", "answer": "She will have completed the project by Friday."},
            {"question": "What is the Past Perfect Continuous tense? Give an example.", "answer": "An action that was ongoing up to a point in the past; e.g., 'He had been working for hours'."},
            {"question": "When do we use 'shall' instead of 'will'?", "answer": "Traditionally with 'I' and 'we' in formal English; e.g., 'I shall go'."},
            {"question": "Identify the tense: 'The sun was setting when we reached home.'", "answer": "Past Continuous."},
            {"question": "Change to Present Perfect Continuous: 'She studies for three hours.'", "answer": "She has been studying for three hours."},
            {"question": "What is the structure of the Future Continuous tense?", "answer": "Subject + will/shall + be + verb-ing."},
            {"question": "Correct the error: 'I have seen him yesterday.'", "answer": "I saw him yesterday. (Past Simple, not Present Perfect, with 'yesterday')."}
        ],
        "key_facts": [
            "English has 12 tenses in total (4 aspects × 3 times).",
            "The Present Simple is the most commonly used tense in English.",
            "Irregular verbs do not follow the standard -ed pattern for past forms (e.g., go-went-gone).",
            "The Present Perfect tense connects the past to the present.",
            "Signal words help identify which tense to use.",
            "Stative verbs (know, love, believe) are rarely used in continuous tenses.",
            "The Past Perfect is often called the 'past of the past'.",
            "Future can be expressed with 'will', 'shall', or 'be going to'."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering the 12 Tenses",
                "sub_topic": "A Systematic Approach to Verb Tenses",
                "detailed_content": "To master English tenses: (1) Learn the 3 times - Past, Present, Future; (2) Learn the 4 aspects - Simple, Continuous, Perfect, Perfect Continuous; (3) Practice the formula for each: Simple (subject + base/past verb), Continuous (subject + be + verb-ing), Perfect (subject + have/has/had + past participle), Perfect Continuous (subject + have/has/had + been + verb-ing); (4) Learn signal words for each tense; (5) Practice converting sentences between tenses; (6) Understand when to use each tense with real-life examples. Common mistakes: using Present Perfect with specific past time words (use Past Simple instead), confusing Past Simple and Past Perfect, and using stative verbs in continuous forms.",
                "key_concepts": ["12 tenses", "present simple", "past continuous", "future perfect", "signal words", "tense consistency"],
                "formulas": ["Present Simple: S + V1 (s/es)", "Present Continuous: S + am/is/are + V-ing", "Present Perfect: S + have/has + V3", "Past Simple: S + V2", "Future Simple: S + will + V1"],
                "examples": ["Present Perfect: I have visited Paris three times.", "Past Perfect: She had left before I arrived.", "Future Continuous: I will be studying at 8 pm."],
                "experiment": "Write 12 sentences about your day, one for each tense. Read them aloud and identify the time and aspect of each."
            }
        ]
    },
    {
        "id": 3,
        "title": "Sentences: Types, Structure, and Transformation",
        "definitions": {
            "Sentence": "A group of words that expresses a complete thought. It must contain a subject and a predicate.",
            "Subject": "The part of a sentence that tells us who or what the sentence is about.",
            "Predicate": "The part of a sentence that tells us something about the subject; it contains the verb.",
            "Assertive/Declarative Sentence": "A sentence that makes a statement (e.g., 'The sky is blue.').",
            "Interrogative Sentence": "A sentence that asks a question (e.g., 'Is the sky blue?').",
            "Imperative Sentence": "A sentence that gives a command, request, or instruction (e.g., 'Close the door.').",
            "Exclamatory Sentence": "A sentence that expresses strong emotion (e.g., 'What a beautiful day!').",
            "Affirmative Sentence": "A sentence that states a fact positively (e.g., 'She is a doctor.').",
            "Negative Sentence": "A sentence that denies a fact (e.g., 'She is not a doctor.').",
            "Simple Sentence": "A sentence with one independent clause (e.g., 'I like ice cream.').",
            "Compound Sentence": "A sentence with two or more independent clauses joined by a conjunction (e.g., 'I like ice cream, and she likes cake.').",
            "Complex Sentence": "A sentence with one independent clause and at least one dependent clause (e.g., 'I like ice cream because it is sweet.').",
            "Clause": "A group of words that contains a subject and a verb.",
            "Phrase": "A group of words that does not contain a subject-verb pair.",
            "Coordinating Conjunction": "A conjunction that joins equal elements (FANBOYS: for, and, nor, but, or, yet, so).",
            "Subordinating Conjunction": "A conjunction that introduces a dependent clause (e.g., because, although, if, when, since)."
        },
        "key_concepts": {
            "four_types_by_purpose": "Declarative, Interrogative, Imperative, Exclamatory.",
            "two_types_by_polarity": "Affirmative and Negative.",
            "three_types_by_structure": "Simple, Compound, Complex.",
            "subject_predicate": "Every complete sentence has a subject (who/what) and a predicate (what is said about the subject).",
            "compound_complex": "A sentence with two or more independent clauses and at least one dependent clause.",
            "negative_formation": "Add 'not' after the auxiliary verb, or use 'do/does/did + not' with main verbs.",
            "question_formation": "Invert the subject and auxiliary verb, or add 'do/does/did' for questions.",
            "conjunction_rules": "Use commas before coordinating conjunctions joining independent clauses.",
            "sentence_fragment": "An incomplete sentence missing a subject, verb, or complete thought.",
            "run_on_sentence": "Two or more independent clauses joined without proper punctuation or conjunction."
        },
        "notable_figures": [
            "Noam Chomsky - Developed transformational-generative grammar, explaining sentence structure",
            "Ferdinand de Saussure - Founded structural linguistics",
            "Randolph Quirk - Co-author of the definitive 'A Comprehensive Grammar of the English Language'"
        ],
        "important_events": [
            "1957 - Chomsky's 'Syntactic Structures' introduced transformational grammar",
            "1985 - 'A Comprehensive Grammar of the English Language' published by Quirk et al.",
            "1972 - 'The Cambridge Grammar of the English Language' framework developed"
        ],
        "worked_examples": [
            "Change to negative: 'She is a teacher.' Answer: 'She is not a teacher.'",
            "Change to interrogative: 'He is coming.' Answer: 'Is he coming?'",
            "Identify the type: 'What a lovely song!' Answer: Exclamatory sentence.",
            "Combine into compound: 'He is tired. He continues working.' Answer: 'He is tired, but he continues working.'",
            "Combine into complex: 'He is tired. He continues working.' Answer: 'Although he is tired, he continues working.'",
            "Change to imperative: 'You should clean your room.' Answer: 'Clean your room.'",
            "Identify the clause type: 'I know that he is honest.' Answer: 'that he is honest' is a noun clause."
        ],
        "exercises": [
            {"question": "What are the four types of sentences based on purpose?", "answer": "Declarative, Interrogative, Imperative, Exclamatory."},
            {"question": "Change to negative: 'They play cricket.'", "answer": "They do not play cricket."},
            {"question": "What is a compound sentence? Give an example.", "answer": "A sentence with two or more independent clauses; e.g., 'I like tea, and she likes coffee'."},
            {"question": "Change to interrogative: 'She is a doctor.'", "answer": "Is she a doctor?"},
            {"question": "What is the difference between a phrase and a clause?", "answer": "A clause has a subject and verb; a phrase does not."},
            {"question": "Identify the sentence type: 'Please open the window.'", "answer": "Imperative sentence."},
            {"question": "Combine: 'He studied hard. He passed the exam.' (Use 'because')", "answer": "He passed the exam because he studied hard."},
            {"question": "What is a simple sentence? Give an example.", "answer": "A sentence with one independent clause; e.g., 'The sun rises in the east'."},
            {"question": "Change to exclamatory: 'It is very hot today.'", "answer": "How hot it is today! / What a hot day it is!"},
            {"question": "What are coordinating conjunctions? Name them.", "answer": "Conjunctions joining equal elements: for, and, nor, but, or, yet, so (FANBOYS)."},
            {"question": "Identify the dependent clause: 'When the rain stopped, we went out.'", "answer": "When the rain stopped."},
            {"question": "What is a run-on sentence? How do you fix it?", "answer": "Two independent clauses joined incorrectly. Fix with a period, semicolon, or conjunction."},
            {"question": "Change to affirmative: 'He is not dishonest.'", "answer": "He is honest."},
            {"question": "What is a complex sentence? Give an example.", "answer": "A sentence with one independent and one or more dependent clauses; e.g., 'I know that you are right'."},
            {"question": "Identify the subject: 'Running in the morning is good for health.'", "answer": "Running in the morning (gerund phrase as subject)."}
        ],
        "key_facts": [
            "Every complete sentence must have a subject and a predicate.",
            "The imperative sentence often has an implied subject 'you'.",
            "A sentence can be simple, compound, complex, or compound-complex.",
            "Exclamatory sentences end with an exclamation mark.",
            "Interrogative sentences usually begin with a helping verb or question word.",
            "A sentence fragment is an incomplete sentence that cannot stand alone.",
            "Coordinating conjunctions join words, phrases, or clauses of equal rank.",
            "Subordinating conjunctions create dependent clauses that cannot stand alone."
        ],
        "enriched_topics": [
            {
                "topic": "Sentence Construction and Transformation",
                "sub_topic": "Building and Converting Sentences Effectively",
                "detailed_content": "To master sentence construction: (1) Learn the four types by purpose (declarative, interrogative, imperative, exclamatory) and practice converting between them; (2) Understand the three structures (simple, compound, complex) and how to combine sentences; (3) Practice affirmative-negative transformations using 'not', 'never', 'no', 'without'; (4) Learn subordinating conjunctions (because, although, if, when, since, while, unless) to create complex sentences; (5) Identify subjects and predicates in various sentence types; (6) Avoid common errors like fragments and run-ons. Practice by taking simple sentences and transforming them into different types and structures.",
                "key_concepts": ["sentence types", "sentence structure", "transformation", "clauses", "conjunctions", "subject-predicate"],
                "formulas": [],
                "examples": ["Simple: The dog barked. Compound: The dog barked, and the cat ran. Complex: When the dog barked, the cat ran."],
                "experiment": "Take 5 simple sentences. Transform each into interrogative, negative, and exclamatory forms. Then combine pairs into compound and complex sentences."
            }
        ]
    },
    {
        "id": 4,
        "title": "Subject-Verb Agreement",
        "definitions": {
            "Subject-Verb Agreement": "The rule that the subject and verb in a sentence must agree in number (singular subject takes singular verb, plural subject takes plural verb).",
            "Singular Verb": "A verb form used with a singular subject (e.g., 'He runs', 'The dog barks').",
            "Plural Verb": "A verb form used with a plural subject (e.g., 'They run', 'The dogs bark').",
            "Collective Noun": "A noun that refers to a group (e.g., team, family, committee) - can take singular or plural verb depending on context.",
            "Indefinite Pronoun": "A pronoun that does not refer to a specific person or thing (e.g., everyone, somebody, nothing) - usually takes singular verb.",
            "Compound Subject": "Two or more subjects joined by 'and' - usually takes a plural verb.",
            "Intervening Phrase": "Words between the subject and verb that do not affect agreement (e.g., 'The boy, along with his friends, is playing').",
            "Correlative Conjunctions": "Pairs like 'either...or', 'neither...nor', 'not only...but also' - verb agrees with the nearer subject."
        },
        "key_concepts": {
            "basic_rule": "Singular subject → singular verb; Plural subject → plural verb.",
            "and_rule": "Subjects joined by 'and' usually take a plural verb (Tom and Jerry are friends).",
            "or_nor_rule": "With 'either...or' or 'neither...nor', the verb agrees with the subject closer to it.",
            "collective_noun_rule": "If the group acts as one unit, use singular; if individuals act separately, use plural.",
            "indefinite_pronoun_rule": "Everyone, everybody, someone, somebody, no one, nobody, each, either, neither take singular verbs.",
            "amounts_and_quantities": "Amounts of money, time, and distance usually take singular verbs (Ten dollars is enough).",
            "titles_and_names": "Titles of books, movies, and names of countries take singular verbs even if plural in form.",
            "relative_pronouns": "With 'who', 'which', 'that', the verb agrees with the antecedent of the pronoun.",
            "there_is_there_are": "With 'there is/are', the verb agrees with the noun that follows it.",
            "each_and_every": "'Each' and 'every' take singular verbs."
        },
        "notable_figures": [
            "Randolph Quirk - Leading authority on English grammar and subject-verb agreement",
            "Sidney Greenbaum - Co-author of 'A Comprehensive Grammar of the English Language'",
            "H. W. Fowler (1858-1933) - Author of 'A Dictionary of Modern English Usage'"
        ],
        "important_events": [
            "1926 - H. W. Fowler's 'A Dictionary of Modern English Usage' first published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published"
        ],
        "worked_examples": [
            "Correct: 'The list of items are on the table.' Answer: 'The list of items is on the table.' (subject is 'list', singular).",
            "Correct: 'Neither the teacher nor the students was present.' Answer: 'Neither the teacher nor the students were present.' (verb agrees with nearer subject 'students').",
            "Correct: 'Everyone have finished their work.' Answer: 'Everyone has finished their work.' (indefinite pronoun takes singular verb).",
            "Correct: 'The committee are divided in their opinions.' Answer: Correct as is (committee acting as individuals).",
            "Correct: 'Ten miles are a long distance.' Answer: 'Ten miles is a long distance.' (amount takes singular verb).",
            "Correct: 'Each of the boys have a book.' Answer: 'Each of the boys has a book.' ('each' takes singular verb)."
        ],
        "exercises": [
            {"question": "What is the basic rule of subject-verb agreement?", "answer": "A singular subject takes a singular verb; a plural subject takes a plural verb."},
            {"question": "Correct: 'The news are shocking.'", "answer": "The news is shocking. ('news' is singular)."},
            {"question": "Correct: 'Neither the cats nor the dog are hungry.'", "answer": "Neither the cats nor the dog is hungry. (verb agrees with nearer subject 'dog')."},
            {"question": "Correct: 'Everyone have completed the test.'", "answer": "Everyone has completed the test. (indefinite pronoun takes singular verb)."},
            {"question": "Correct: 'The team are playing well.'", "answer": "Correct if individuals are acting separately; 'The team is playing well' if acting as a unit."},
            {"question": "Correct: 'Bread and butter are my favourite breakfast.'", "answer": "Bread and butter is my favourite breakfast. (treated as a single item)."},
            {"question": "Correct: 'Each of the students have a textbook.'", "answer": "Each of the students has a textbook."},
            {"question": "Correct: 'Ten rupees are too much for this.'", "answer": "Ten rupees is too much for this. (amount takes singular verb)."},
            {"question": "Correct: 'The United Nations have many member countries.'", "answer": "The United Nations has many member countries. (name of organisation takes singular verb)."},
            {"question": "Correct: 'Not only the students but also the teacher were absent.'", "answer": "Not only the students but also the teacher was absent. (verb agrees with nearer subject 'teacher')."},
            {"question": "What verb form is used with 'each'?", "answer": "Singular verb form."},
            {"question": "Correct: 'There is many reasons for this.'", "answer": "There are many reasons for this. (verb agrees with 'reasons')."},
            {"question": "Correct: 'The police is investigating the case.'", "answer": "The police are investigating the case. ('police' is plural)."},
            {"question": "What is the rule for 'either...or' and 'neither...nor'?", "answer": "The verb agrees with the subject closer to it."},
            {"question": "Correct: 'Mathematics are my favourite subject.'", "answer": "Mathematics is my favourite subject. (subject ending in -s but singular)."}
        ],
        "key_facts": [
            "Subject-verb agreement is one of the most common grammar errors.",
            "Words like 'news', 'physics', 'mathematics' end in -s but are singular.",
            "Collective nouns can take singular or plural verbs depending on meaning.",
            "Indefinite pronouns (everyone, somebody) always take singular verbs.",
            "With 'there is/are', the verb agrees with the noun that follows.",
            "Amounts of money, time, and distance usually take singular verbs.",
            "Titles of works and names of countries take singular verbs.",
            "The verb should agree with the true subject, not intervening phrases."
        ],
        "enriched_topics": [
            {
                "topic": "Subject-Verb Agreement Mastery",
                "sub_topic": "Rules and Exceptions for Correct Agreement",
                "detailed_content": "To master subject-verb agreement: (1) Identify the true subject - ignore intervening phrases; (2) Apply the basic rule: singular subject → singular verb, plural subject → plural verb; (3) Handle compound subjects: 'and' usually takes plural, 'or/nor' takes verb agreeing with nearer subject; (4) Learn indefinite pronouns that take singular verbs (everyone, somebody, each, either, neither); (5) Understand collective nouns - singular when acting as a unit, plural when individuals act separately; (6) Recognise words ending in -s that are singular (news, mathematics, physics); (7) Practice with 'there is/are' constructions. Common pitfalls: confusing the subject with words in prepositional phrases, misidentifying collective nouns, and forgetting that amounts take singular verbs.",
                "key_concepts": ["agreement rules", "collective nouns", "indefinite pronouns", "compound subjects", "correlative conjunctions"],
                "formulas": [],
                "examples": ["Singular: The dog barks. Plural: The dogs bark. Collective (unit): The team is winning. Collective (individuals): The team are arguing."],
                "experiment": "Write 10 sentences with tricky subject-verb agreement (collective nouns, indefinite pronouns, compound subjects). Exchange with a friend and check each other's agreement."
            }
        ]
    },
    {
        "id": 5,
        "title": "Prepositions",
        "definitions": {
            "Preposition": "A word placed before a noun or pronoun to show its relation to another word in the sentence.",
            "Prepositional Phrase": "A phrase consisting of a preposition, its object, and any modifiers (e.g., 'in the house', 'on the table').",
            "Preposition of Time": "Prepositions used to show when something happens (e.g., at, on, in, since, for, during).",
            "Preposition of Place": "Prepositions used to show where something is (e.g., in, on, at, under, above, between).",
            "Preposition of Direction": "Prepositions used to show movement or direction (e.g., to, into, onto, towards, through, across).",
            "Phrasal Verb": "A verb combined with a preposition or adverb to create a new meaning (e.g., give up, look after, run into).",
            "Dependent Preposition": "A preposition that naturally follows a particular verb, adjective, or noun (e.g., 'interested in', 'afraid of', 'depend on')."
        },
        "key_concepts": {
            "at_for_time": "'At' for specific times (at 5 pm, at noon); 'on' for days/dates (on Monday, on 3rd December); 'in' for months/years/seasons (in December, in 2024, in summer).",
            "in_on_at_place": "'In' for enclosed spaces (in the room); 'on' for surfaces (on the table); 'at' for specific points (at the bus stop).",
            "between_vs_among": "'Between' for two things; 'among' for three or more.",
            "since_vs_for": "'Since' for a point in time (since Monday); 'for' for a duration (for two hours).",
            "into_vs_in": "'Into' shows movement towards the inside; 'in' shows position.",
            "common_phrasal_verbs": "Give up (quit), look after (take care of), run into (meet by chance), get along (have a good relationship).",
            "preposition_end": "It is acceptable to end a sentence with a preposition in modern English (e.g., 'What are you talking about?').",
            "dependent_prepositions": "Many verbs, adjectives, and nouns require specific prepositions (agree with, good at, reason for).",
            "by_vs_with": "'By' shows the agent or method (written by Shakespeare, travel by bus); 'with' shows accompaniment or instrument (cut with a knife).",
            "during_vs_for": "'During' is followed by a noun (during the night); 'for' is followed by a period of time (for three hours)."
        },
        "notable_figures": [
            "Randolph Quirk - Leading authority on English prepositions and usage",
            "David Crystal - Linguist who has written extensively on English prepositions",
            "H. W. Fowler - Author of 'A Dictionary of Modern English Usage'"
        ],
        "important_events": [
            "1926 - H. W. Fowler's 'A Dictionary of Modern English Usage' published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published",
            "1995 - David Crystal's 'The Cambridge Encyclopedia of the English Language' published"
        ],
        "worked_examples": [
            "Fill in: 'The meeting is ___ 3 pm.' Answer: 'at' (specific time).",
            "Fill in: 'My birthday is ___ December.' Answer: 'in' (month).",
            "Fill in: 'The book is ___ the table.' Answer: 'on' (surface).",
            "Fill in: 'She has lived here ___ 2010.' Answer: 'since' (point in time).",
            "Fill in: 'I have been waiting ___ two hours.' Answer: 'for' (duration).",
            "Fill in: 'He is interested ___ music.' Answer: 'in' (dependent preposition).",
            "Fill in: 'The cat jumped ___ the table.' Answer: 'onto' (movement to a surface)."
        ],
        "exercises": [
            {"question": "Which preposition: 'The shop is open ___ Monday to Saturday.'", "answer": "from (or 'on')."},
            {"question": "Fill in: 'We will meet ___ the afternoon.'", "answer": "in."},
            {"question": "Fill in: 'She has been working here ___ five years.'", "answer": "for."},
            {"question": "Fill in: 'The picture is hanging ___ the wall.'", "answer": "on."},
            {"question": "What is the difference between 'between' and 'among'?", "answer": "'Between' is for two things; 'among' is for three or more."},
            {"question": "Fill in: 'He is afraid ___ dogs.'", "answer": "of."},
            {"question": "Fill in: 'The train arrived ___ the station.'", "answer": "at."},
            {"question": "What phrasal verb means 'to tolerate'?", "answer": "Put up with."},
            {"question": "Fill in: 'She divided the sweets ___ the children.'", "answer": "among."},
            {"question": "Fill in: 'I will see you ___ Friday.'", "answer": "on."},
            {"question": "What is a dependent preposition? Give an example.", "answer": "A preposition that follows a specific verb, adjective, or noun; e.g., 'interested in', 'afraid of'."},
            {"question": "Fill in: 'He walked ___ the bridge.'", "answer": "across."},
            {"question": "What is the difference between 'in' and 'into'?", "answer": "'In' shows position; 'into' shows movement towards the inside."},
            {"question": "Fill in: 'The letter was written ___ Shakespeare.'", "answer": "by."},
            {"question": "Fill in: 'She is good ___ mathematics.'", "answer": "at."}
        ],
        "key_facts": [
            "Prepositions show relationships of time, place, direction, and manner.",
            "Many prepositional usages must be memorised as they are often idiomatic.",
            "Phrasal verbs combine a verb with a preposition to create new meanings.",
            "Some prepositions have multiple meanings depending on context.",
            "Dependent prepositions must be learned with their verbs, adjectives, or nouns.",
            "It is acceptable to end a sentence with a preposition in modern English.",
            "Prepositions are small words but crucial for clear communication.",
            "The same preposition can have different meanings in different contexts."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Prepositions",
                "sub_topic": "Time, Place, Direction, and Dependent Prepositions",
                "detailed_content": "To master prepositions: (1) Learn prepositions of time - 'at' for specific times, 'on' for days/dates, 'in' for months/years/seasons; (2) Learn prepositions of place - 'in' for enclosed spaces, 'on' for surfaces, 'at' for specific points; (3) Learn prepositions of direction - 'to', 'into', 'onto', 'towards', 'through', 'across'; (4) Learn dependent prepositions that follow specific verbs, adjectives, and nouns; (5) Practice phrasal verbs and their meanings; (6) Understand the difference between similar prepositions (since/for, during/for, between/among, in/into). Practice by filling in blanks and writing sentences with different prepositions.",
                "key_concepts": ["prepositions of time", "prepositions of place", "prepositions of direction", "dependent prepositions", "phrasal verbs"],
                "formulas": [],
                "examples": ["Time: at 5 pm, on Monday, in December. Place: in the room, on the table, at the station. Direction: into the house, across the road, towards the park."],
                "experiment": "Describe your room using at least 10 different prepositions of place. Then describe your daily routine using prepositions of time."
            }
        ]
    },
    {
        "id": 6,
        "title": "Articles and Determiners",
        "definitions": {
            "Article": "A word used before a noun to limit or define it. There are three articles: 'a', 'an' (indefinite), and 'the' (definite).",
            "Definite Article": "The word 'the', used to refer to specific or previously mentioned nouns.",
            "Indefinite Article": "The words 'a' and 'an', used to refer to non-specific or general nouns.",
            "Determiner": "A word placed before a noun to specify, quantify, or limit it (e.g., this, that, some, any, each, every, my, your).",
            "Demonstrative Determiner": "Determiners that point to specific things (this, that, these, those).",
            "Possessive Determiner": "Determiners that show ownership (my, your, his, her, its, our, their).",
            "Quantifier": "A determiner that expresses quantity (some, any, many, much, few, little, several).",
            "Countable Noun": "A noun that can be counted (e.g., book, apple, student).",
            "Uncountable Noun": "A noun that cannot be counted (e.g., water, information, advice, furniture).",
            "Generic Article": "Use of 'the' or zero article to refer to a whole class (e.g., 'The tiger is endangered', 'Dogs are loyal')."
        },
        "key_concepts": {
            "a_vs_an": "Use 'a' before consonant sounds (a book, a university); use 'an' before vowel sounds (an apple, an hour).",
            "the_rules": "Use 'the' for specific nouns, previously mentioned nouns, superlatives, ordinals, and unique things (the sun, the moon).",
            "zero_article": "No article is used with general plural nouns, uncountable nouns in general sense, proper nouns, and names of meals.",
            "some_vs_any": "'Some' in affirmative sentences; 'any' in negative and interrogative sentences.",
            "many_vs_much": "'Many' with countable nouns; 'much' with uncountable nouns.",
            "few_vs_a_few": "'Few' has a negative sense (not many); 'a few' has a positive sense (some).",
            "little_vs_a_little": "'Little' has a negative sense (not much); 'a little' has a positive sense (some).",
            "each_vs_every": "'Each' emphasizes individual items; 'every' emphasizes the group as a whole.",
            "demonstrative_usage": "'This/These' for near things; 'That/Those' for far things.",
            "possessive_usage": "Possessive determiners agree with the owner, not the thing owned (his book, her book, their book)."
        },
        "notable_figures": [
            "Randolph Quirk - Leading authority on English articles and determiners",
            "David Crystal - Linguist who has written extensively on English determiners",
            "H. W. Fowler - Author of 'A Dictionary of Modern English Usage'"
        ],
        "important_events": [
            "1926 - H. W. Fowler's 'A Dictionary of Modern English Usage' published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published"
        ],
        "worked_examples": [
            "Fill in: 'She is ___ honest girl.' Answer: 'an' (vowel sound).",
            "Fill in: '___ sun rises in ___ east.' Answer: 'The, the' (unique things).",
            "Fill in: 'I need ___ water.' Answer: 'some' (uncountable, affirmative).",
            "Fill in: 'Do you have ___ questions?' Answer: 'any' (interrogative).",
            "Fill in: '___ students in my class are hardworking.' Answer: 'The' (specific group).",
            "Fill in: 'He has ___ money left.' Answer: 'little' (negative sense, uncountable).",
            "Fill in: '___ book on the table is mine.' Answer: 'The' (specific book).",
            "Fill in: 'She is ___ university student.' Answer: 'a' (consonant sound 'yoo')."
        ],
        "exercises": [
            {"question": "When do we use 'an' instead of 'a'?", "answer": "Before words starting with a vowel sound (an apple, an hour, an umbrella)."},
            {"question": "Fill in: 'I saw ___ elephant at the zoo.'", "answer": "an."},
            {"question": "When do we use the definite article 'the'?", "answer": "For specific, previously mentioned, unique, superlative, and ordinal nouns."},
            {"question": "Fill in: '___ Ganga is a holy river.'", "answer": "The."},
            {"question": "What is the difference between 'few' and 'a few'?", "answer": "'Few' means not many (negative); 'a few' means some (positive)."},
            {"question": "Fill in: 'There are ___ apples in the basket.'", "answer": "some (or 'a few')."},
            {"question": "What is a determiner? Give three examples.", "answer": "A word that specifies or quantifies a noun; e.g., this, some, my, each."},
            {"question": "Fill in: 'She has ___ patience.'", "answer": "little (or 'a little')."},
            {"question": "When is no article used (zero article)?", "answer": "With general plurals, uncountable nouns in general sense, proper nouns, and names of meals."},
            {"question": "Fill in: '___ children love ice cream.'", "answer": "No article (general statement)."},
            {"question": "What is the difference between 'many' and 'much'?", "answer": "'Many' is used with countable nouns; 'much' with uncountable nouns."},
            {"question": "Fill in: 'I don't have ___ time.'", "answer": "much."},
            {"question": "Fill in: 'This is ___ best movie I have ever seen.'", "answer": "the (superlative)."},
            {"question": "What is the difference between 'each' and 'every'?", "answer": "'Each' emphasizes individual items; 'every' emphasizes the group as a whole."},
            {"question": "Fill in: '___ of the students has a book.'", "answer": "Each."}
        ],
        "key_facts": [
            "Articles are a type of determiner.",
            "The choice between 'a' and 'an' depends on sound, not spelling (a university, an hour).",
            "'The' is the most commonly used word in English.",
            "Some nouns are always countable; some are always uncountable.",
            "Abstract nouns are usually uncountable (happiness, knowledge, information).",
            "Some nouns can be both countable and uncountable with different meanings (light, time, work).",
            "Possessive determiners never use an article (not 'my a book').",
            "Generic statements can use 'the', 'a', or zero article depending on the noun type."
        ],
        "enriched_topics": [
            {
                "topic": "Articles and Determiners",
                "sub_topic": "Mastering A, An, The, and Quantifiers",
                "detailed_content": "To master articles and determiners: (1) Learn when to use 'a' vs 'an' - based on sound, not spelling; (2) Learn when to use 'the' - for specific, unique, superlative, and previously mentioned nouns; (3) Learn when to use zero article - general plurals, uncountable nouns in general sense, proper nouns; (4) Learn quantifiers - some/any, many/much, few/a few, little/a little; (5) Understand countable vs uncountable nouns; (6) Practice demonstratives (this/that/these/those) and possessives (my/your/his/her); (7) Learn the difference between each and every. Practice by filling in blanks and identifying errors in sentences.",
                "key_concepts": ["definite article", "indefinite article", "zero article", "quantifiers", "countable/uncountable", "demonstratives"],
                "formulas": [],
                "examples": ["A/An: a book, an apple, a university, an hour. The: the sun, the best, the book I mentioned. Quantifiers: some water, many books, a few friends, little time."],
                "experiment": "Write a paragraph about your family using at least 5 different determiners. Then rewrite it replacing the determiners and see how the meaning changes."
            }
        ]
    },
    {
        "id": 7,
        "title": "Conjunctions",
        "definitions": {
            "Conjunction": "A word used to connect words, phrases, clauses, or sentences.",
            "Coordinating Conjunction": "A conjunction that joins words, phrases, or clauses of equal rank (FANBOYS: for, and, nor, but, or, yet, so).",
            "Subordinating Conjunction": "A conjunction that introduces a dependent clause and shows its relationship to the independent clause (e.g., because, although, if, when, since, while).",
            "Correlative Conjunction": "A pair of conjunctions that work together (e.g., either...or, neither...nor, both...and, not only...but also).",
            "Compound Conjunction": "A conjunction made of two or more words (e.g., as long as, in order that, provided that).",
            "Adverbial Conjunction": "A word that connects two independent clauses and shows a relationship (e.g., however, therefore, moreover, nevertheless).",
            "Parallel Structure": "The use of matching grammatical patterns connected by conjunctions."
        },
        "key_concepts": {
            "fanboys": "For, And, Nor, But, Or, Yet, So - the seven coordinating conjunctions.",
            "comma_before_coordinating": "Use a comma before a coordinating conjunction joining two independent clauses.",
            "subordinating_examples": "Because (reason), although (contrast), if (condition), when (time), since (time/reason), while (contrast/time), unless (condition), though (contrast).",
            "correlative_pairs": "Either...or, neither...nor, both...and, not only...but also, whether...or, hard...hardly.",
            "parallel_structure": "Elements joined by conjunctions should be in the same grammatical form (e.g., 'She likes reading and writing', not 'She likes reading and to write').",
            "yet_vs_but": "'Yet' is more formal and emphasizes contrast; 'but' is more common.",
            "so_vs_therefore": "'So' is a coordinating conjunction; 'therefore' is an adverbial conjunction requiring different punctuation.",
            "although_vs_despite": "'Although' is followed by a clause; 'despite' is followed by a noun or gerund.",
            "in_case_vs_if": "'In case' means 'as a precaution'; 'if' means 'on the condition that'.",
            "as_long_as": "Means 'provided that' or 'on the condition that'."
        },
        "notable_figures": [
            "Randolph Quirk - Leading authority on English conjunctions and clause structure",
            "Sidney Greenbaum - Co-author of 'A Comprehensive Grammar of the English Language'",
            "H. W. Fowler - Author of 'A Dictionary of Modern English Usage'"
        ],
        "important_events": [
            "1926 - H. W. Fowler's 'A Dictionary of Modern English Usage' published",
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published"
        ],
        "worked_examples": [
            "Combine: 'He is tired. He continues working.' (Use 'but') Answer: 'He is tired, but he continues working.'",
            "Combine: 'You can have tea. You can have coffee.' (Use 'either...or') Answer: 'You can have either tea or coffee.'",
            "Combine: 'She studied hard. She passed.' (Use 'so') Answer: 'She studied hard, so she passed.'",
            "Combine: 'It was raining. We went out.' (Use 'although') Answer: 'Although it was raining, we went out.'",
            "Combine: 'You must work hard. You will fail.' (Use 'or') Answer: 'Work hard, or you will fail.'",
            "Correct: 'She not only sings but also dances.' Answer: Correct (parallel structure).",
            "Correct: 'He is both intelligent and hardworking.' Answer: Correct (correlative conjunction with parallel adjectives)."
        ],
        "exercises": [
            {"question": "What are the seven coordinating conjunctions (FANBOYS)?", "answer": "For, And, Nor, But, Or, Yet, So."},
            {"question": "Combine: 'She is smart. She is kind.' (Use 'and')", "answer": "She is smart, and she is kind. (or 'She is both smart and kind.')"},
            {"question": "What is a subordinating conjunction? Give three examples.", "answer": "A conjunction introducing a dependent clause; e.g., because, although, if, when, since."},
            {"question": "Combine: 'You study. You will pass.' (Use 'if')", "answer": "If you study, you will pass. (or 'You will pass if you study.')"},
            {"question": "What are correlative conjunctions? Give two examples.", "answer": "Pairs of conjunctions that work together; e.g., either...or, neither...nor, both...and."},
            {"question": "Combine: 'He is not rich. He is happy.' (Use 'although')", "answer": "Although he is not rich, he is happy. (or 'He is happy, although he is not rich.')"},
            {"question": "What is parallel structure? Give an example.", "answer": "Using matching grammatical forms; e.g., 'She likes reading and writing' (not 'reading and to write')."},
            {"question": "Combine: 'You must hurry. You will miss the train.' (Use 'or')", "answer": "Hurry, or you will miss the train."},
            {"question": "What is the difference between 'although' and 'despite'?", "answer": "'Although' is followed by a clause; 'despite' is followed by a noun or gerund."},
            {"question": "Combine: 'She not only sings ___ dances.' (Use correlative)", "answer": "not only...but also: 'She not only sings but also dances.'"},
            {"question": "When do we use a comma before a coordinating conjunction?", "answer": "When it joins two independent clauses."},
            {"question": "Combine: 'He worked hard. He did not succeed.' (Use 'yet')", "answer": "He worked hard, yet he did not succeed."},
            {"question": "What does 'unless' mean? Give an example.", "answer": "It means 'if not'; e.g., 'You will fail unless you study' = 'You will fail if you do not study'."},
            {"question": "Combine: 'You can come with me. You can stay here.' (Use 'either...or')", "answer": "You can either come with me or stay here."},
            {"question": "What is an adverbial conjunction? Give two examples.", "answer": "A word connecting independent clauses showing a relationship; e.g., however, therefore, moreover, nevertheless."}
        ],
        "key_facts": [
            "Coordinating conjunctions join equal elements; subordinating conjunctions create dependent clauses.",
            "The seven coordinating conjunctions are remembered by FANBOYS.",
            "Correlative conjunctions always come in pairs.",
            "Parallel structure is essential when using conjunctions.",
            "Some conjunctions can change meaning depending on placement in the sentence.",
            "Adverbial conjunctions require semicolons or periods, not commas, to join independent clauses.",
            "Conjunctions are essential for creating complex and compound sentences.",
            "The choice of conjunction affects the logical relationship between ideas."
        ],
        "enriched_topics": [
            {
                "topic": "Conjunctions and Sentence Linking",
                "sub_topic": "Coordinating, Subordinating, and Correlative Conjunctions",
                "detailed_content": "To master conjunctions: (1) Learn the three types - coordinating (FANBOYS), subordinating (because, although, if, when), and correlative (either...or, neither...nor); (2) Practice combining simple sentences into compound and complex sentences; (3) Understand parallel structure - elements joined by conjunctions must be grammatically equal; (4) Learn the punctuation rules - comma before coordinating conjunction joining independent clauses; (5) Practice correlative conjunctions in pairs; (6) Understand the logical relationships each conjunction expresses (cause, contrast, condition, time, addition). Practice by rewriting pairs of sentences using different conjunctions.",
                "key_concepts": ["coordinating conjunctions", "subordinating conjunctions", "correlative conjunctions", "parallel structure", "FANBOYS"],
                "formulas": [],
                "examples": ["Coordinating: I wanted to go, but I was busy. Subordinating: Although it rained, we went out. Correlative: She is both smart and kind."],
                "experiment": "Take 5 pairs of simple sentences. Combine each pair using a different type of conjunction (coordinating, subordinating, correlative). Compare how the meaning changes."
            }
        ]
    },
    {
        "id": 8,
        "title": "Active and Passive Voice",
        "definitions": {
            "Active Voice": "A sentence in which the subject performs the action (e.g., 'The cat chased the mouse.').",
            "Passive Voice": "A sentence in which the subject receives the action (e.g., 'The mouse was chased by the cat.').",
            "Agent": "The doer of the action in a passive sentence, usually introduced by 'by'.",
            "Transitive Verb": "A verb that takes a direct object (required for passive voice).",
            "Intransitive Verb": "A verb that does not take a direct object (cannot be made passive).",
            "Auxiliary Verb 'Be'": "The verb (am, is, are, was, were, be, being, been) used to form the passive voice.",
            "Past Participle": "The third form of a verb (V3) used in passive voice constructions."
        },
        "key_concepts": {
            "passive_formula": "Object (of active) + be (in correct tense) + past participle (V3) + by + subject (of active).",
            "tense_changes": "Present Simple: am/is/are + V3; Past Simple: was/were + V3; Present Perfect: have/has + been + V3; Past Perfect: had + been + V3; Future: will + be + V3; Continuous: be + being + V3.",
            "when_to_use_passive": "When the doer is unknown, unimportant, or obvious; for formal or scientific writing; to emphasise the action or recipient.",
            "intransitive_verbs": "Verbs like sleep, arrive, die, happen cannot be made passive (no direct object).",
            "by_vs_with": "'By' introduces the agent (doer); 'with' introduces the instrument (e.g., 'The door was opened with a key').",
            "double_objects": "With verbs like give, send, show, either object can become the subject of the passive.",
            "modal_passive": "Modal + be + past participle (e.g., 'can be done', 'should be completed').",
            "imperative_passive": "Let + object + be + past participle (e.g., 'Let the work be done.').",
            "question_passive": "Form the question in passive using the appropriate auxiliary (e.g., 'Was the work done?').",
                       "question_passive": "Form the question in passive using the appropriate auxiliary (e.g., 'Was the work done?').",
            "negative_passive": "Add 'not' after the auxiliary verb in passive voice.",
            "tense_consistency": "The tense of the verb must be preserved when changing from active to passive."
        },
        "notable_figures": [
            "Randolph Quirk (1920-2017) - Linguist who co-authored 'A Comprehensive Grammar of the English Language'",
            "Sidney Greenbaum - Co-author of Quirk's comprehensive grammar",
            "Geoffrey Leech (1936-2014) - Co-author of 'A Comprehensive Grammar of the English Language'",
            "Jan Svartvik - Co-author of Quirk's comprehensive grammar"
        ],
        "important_events": [
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published",
            "1972 - Randolph Quirk's 'The English Language' published",
            "1980 - Sidney Greenbaum's 'The Oxford Reference Grammar' published"
        ],
        "worked_examples": [
            "Change to passive: 'The cat chased the mouse.' Answer: 'The mouse was chased by the cat.'",
            "Change to passive: 'Someone stole my bicycle.' Answer: 'My bicycle was stolen.' (agent omitted)",
            "Change to passive: 'They have completed the work.' Answer: 'The work has been completed by them.'",
            "Change to passive: 'She will finish the project.' Answer: 'The project will be finished by her.'",
            "Change to passive: 'The teacher is teaching the students.' Answer: 'The students are being taught by the teacher.'",
            "Change to passive: 'Someone has eaten the apple.' Answer: 'The apple has been eaten.'",
            "Change to passive: 'They should follow the rules.' Answer: 'The rules should be followed by them.'",
            "Change to passive: 'The dog bit the postman.' Answer: 'The postman was bitten by the dog.'"
        ],
        "exercises": [
            {
                "question": "Change to passive: 'The boy kicked the ball.'",
                "answer": "The ball was kicked by the boy."
            },
            {
                "question": "Change to passive: 'They are building a house.'",
                "answer": "A house is being built by them."
            },
            {
                "question": "Change to passive: 'She has written a letter.'",
                "answer": "A letter has been written by her."
            },
            {
                "question": "Change to passive: 'Someone broke the window.'",
                "answer": "The window was broken."
            },
            {
                "question": "Change to passive: 'The chef will cook the meal.'",
                "answer": "The meal will be cooked by the chef."
            },
            {
                "question": "Change to passive: 'They had finished the work.'",
                "answer": "The work had been finished by them."
            },
            {
                "question": "Change to passive: 'You must obey the law.'",
                "answer": "The law must be obeyed by you."
            },
            {
                "question": "Change to passive: 'The storm destroyed the village.'",
                "answer": "The village was destroyed by the storm."
            },
            {
                "question": "Change to passive: 'She is reading a book.'",
                "answer": "A book is being read by her."
            },
            {
                "question": "Change to passive: 'They will have completed the task.'",
                "answer": "The task will have been completed by them."
            }
        ],
        "key_facts": [
            "Only transitive verbs (verbs with a direct object) can be made passive.",
            "In passive voice, the focus shifts from the doer to the action or the recipient.",
            "The agent (by-phrase) can be omitted when it is unknown, obvious, or unimportant.",
            "In questions, the auxiliary verb comes before the subject in passive voice.",
            "Some sentences can have two passive forms (e.g., 'He was given a book' / 'A book was given to him').",
            "Passive voice is common in scientific and formal writing.",
            "The past participle (V3) is always used in passive voice constructions.",
            "Continuous tenses use 'being' in passive voice (e.g., 'is being done')."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Active and Passive Voice",
                "sub_topic": "Complete Transformation Guide",
                "detailed_content": "Active and passive voice transformation requires understanding the relationship between subject, verb, and object. In active voice, the subject performs the action. In passive voice, the subject receives the action. To convert: (1) Identify the object of the active sentence — it becomes the subject of the passive; (2) Use the correct form of 'be' matching the tense; (3) Use the past participle (V3) of the main verb; (4) Add 'by' + the original subject (agent) if needed. Key rules: Present Simple uses am/is/are + V3; Past Simple uses was/were + V3; Present Perfect uses have/has + been + V3; Past Perfect uses had + been + V3; Future uses will + be + V3; Continuous uses be + being + V3. Modal verbs use modal + be + V3. Practice by converting sentences in all tenses and checking that the meaning remains the same.",
                "key_concepts": [
                    "active vs passive",
                    "transitive verbs",
                    "past participle",
                    "auxiliary be",
                    "tense preservation",
                    "agent omission"
                ],
                "formulas": [],
                "examples": [
                    "Active: The dog bit the man. Passive: The man was bitten by the dog.",
                    "Active: They have completed the work. Passive: The work has been completed by them."
                ],
                "experiment": "Take a news article. Rewrite 10 sentences from active voice to passive voice. Note how the emphasis changes from the doer to the action or recipient."
            }
        ]
    },
    {
        "id": 9,
        "title": "Reported Speech (Indirect Speech)",
        "definitions": {
            "Direct Speech": "The exact words spoken by someone, enclosed in quotation marks (e.g., 'I am happy,' she said).",
            "Indirect/Reported Speech": "A report of what someone said without using their exact words (e.g., She said that she was happy).",
            "Reporting Verb": "The verb used to introduce reported speech (e.g., said, told, asked, ordered).",
            "Reporting Clause": "The part of the sentence that indicates who spoke and how (e.g., 'he said to me').",
            "Quoted Speech": "The exact words within quotation marks in direct speech.",
            "Backshift": "The change of tense when converting from direct to indirect speech.",
            "Pronoun Change": "The adjustment of pronouns to reflect the change in perspective when reporting speech."
        },
        "key_concepts": {
            "tense_backshift": "Present Simple → Past Simple; Present Continuous → Past Continuous; Present Perfect → Past Perfect; Past Simple → Past Perfect; Past Continuous → Past Perfect Continuous; will → would; can → could; may → might; must → had to.",
            "no_backshift": "If the reporting verb is in present or future tense, or if the statement is a general truth, the tense does not change.",
            "pronoun_changes": "I → he/she; we → they; my → his/her; our → their; me → him/her; us → them.",
            "time_changes": "now → then; today → that day; yesterday → the previous day; tomorrow → the next day; here → there; this → that; these → those; ago → before; last week → the previous week.",
            "question_conversion": "Use 'asked' as reporting verb; change to statement word order; use 'if/whether' for yes/no questions; use the question word for wh-questions.",
            "command_conversion": "Use 'ordered', 'commanded', 'requested', or 'told' as reporting verb; use 'to' + infinitive for commands; use 'not to' for negative commands.",
            "exclamations": "Change exclamatory sentences to statements; use verbs like 'exclaimed with joy/sorrow'.",
            "punctuation": "Remove quotation marks and the comma before the reported clause.",
            "said_vs_told": "Use 'told' when there is an object (told me); use 'said' when there is no object (said that)."
        },
        "notable_figures": [
            "Randolph Quirk (1920-2017) - Linguist who co-authored comprehensive English grammar",
            "Sidney Greenbaum - Co-author of Quirk's comprehensive grammar",
            "Geoffrey Leech (1936-2014) - Author of 'Meaning and the English Verb'"
        ],
        "important_events": [
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published",
            "1989 - Geoffrey Leech's 'Meaning and the English Verb' published"
        ],
        "worked_examples": [
            "Change to indirect: He said, 'I am reading a book.' Answer: He said that he was reading a book.",
            "Change to indirect: She said, 'I will come tomorrow.' Answer: She said that she would come the next day.",
            "Change to indirect: He said, 'I have finished my work.' Answer: He said that he had finished his work.",
            "Change to indirect: She said, 'I am tired.' Answer: She said that she was tired.",
            "Change to indirect: He said to me, 'Where are you going?' Answer: He asked me where I was going.",
            "Change to indirect: The teacher said, 'Open your books.' Answer: The teacher told the students to open their books.",
            "Change to indirect: He said, 'I visited Paris last year.' Answer: He said that he had visited Paris the previous year.",
            "Change to indirect: She said, 'I can swim.' Answer: She said that she could swim."
        ],
        "exercises": [
            {
                "question": "Change to indirect: He said, 'I am happy.'",
                "answer": "He said that he was happy."
            },
            {
                "question": "Change to indirect: She said, 'I will call you tomorrow.'",
                "answer": "She said that she would call me the next day."
            },
            {
                "question": "Change to indirect: He said to me, 'Where do you live?'",
                "answer": "He asked me where I lived."
            },
            {
                "question": "Change to indirect: The teacher said, 'Sit down.'",
                "answer": "The teacher told the students to sit down."
            },
            {
                "question": "Change to indirect: She said, 'I have completed my homework.'",
                "answer": "She said that she had completed her homework."
            },
            {
                "question": "Change to indirect: He said, 'I can help you.'",
                "answer": "He said that he could help me."
            },
            {
                "question": "Change to indirect: She said, 'I am reading a novel.'",
                "answer": "She said that she was reading a novel."
            },
            {
                "question": "Change to indirect: He said, 'I went to Delhi yesterday.'",
                "answer": "He said that he had gone to Delhi the previous day."
            },
            {
                "question": "Change to indirect: The captain said, 'Well done, team!'",
                "answer": "The captain praised the team for their good work."
            },
            {
                "question": "Change to indirect: She said, 'I must leave now.'",
                "answer": "She said that she had to leave then."
            }
        ],
        "key_facts": [
            "Reported speech is also called indirect speech.",
            "The reporting verb is usually in the past tense (said, told, asked).",
            "General truths and universal facts do not change tense in reported speech.",
            "Yes/No questions use 'if' or 'whether' in reported speech.",
            "Wh-questions retain the question word in reported speech.",
            "Commands and requests use 'to' + infinitive in reported speech.",
            "The pronouns change to reflect the change in speaker and listener.",
            "Time and place words change (now → then, here → there, today → that day)."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Reported Speech",
                "sub_topic": "Complete Transformation Rules",
                "detailed_content": "Reported speech requires systematic changes in tense, pronouns, and time/place words. Rules: (1) If the reporting verb is in past tense, backshift the tense of the reported clause one step into the past. (2) Change pronouns to reflect the new perspective. (3) Change time and place expressions (now → then, today → that day, yesterday → the previous day, tomorrow → the next day, here → there). For questions: use 'asked', change to statement word order, use 'if/whether' for yes/no questions. For commands: use 'told/ordered/requested', use 'to' + infinitive. For exclamations: convert to statements with appropriate reporting verbs. Exceptions: no tense change if the reporting verb is in present/future tense or if the statement is a universal truth.",
                "key_concepts": [
                    "tense backshift",
                    "pronoun changes",
                    "time expressions",
                    "question conversion",
                    "command conversion",
                    "exclamations"
                ],
                "formulas": [],
                "examples": [
                    "Direct: He said, 'I am busy.' Indirect: He said that he was busy.",
                    "Direct: She said, 'I will come.' Indirect: She said that she would come."
                ],
                "experiment": "Record a short conversation with a friend. Then write it in reported speech. Compare how the meaning is preserved despite the changes in tense and pronouns."
            }
        ]
    },
    {
        "id": 10,
        "title": "Modals",
        "definitions": {
            "Modal Verb": "A helping verb that expresses ability, possibility, permission, obligation, or advice (e.g., can, could, may, might, must, should, will, would, shall).",
            "Can": "Used to express ability, possibility, or permission (e.g., 'I can swim', 'Can I go?').",
            "Could": "Past form of 'can'; used for past ability, polite requests, or possibility (e.g., 'I could run fast', 'Could you help me?').",
            "May": "Used to express permission or possibility (e.g., 'May I come in?', 'It may rain').",
            "Might": "Past form of 'may'; used for weaker possibility (e.g., 'It might snow tomorrow').",
            "Must": "Used to express strong obligation, necessity, or certainty (e.g., 'You must wear a seatbelt').",
            "Should": "Used to express advice, recommendation, or mild obligation (e.g., 'You should study hard').",
            "Ought to": "Similar to 'should'; expresses moral obligation or advice (e.g., 'You ought to respect your elders').",
            "Will": "Used to express future tense, willingness, or promise (e.g., 'I will help you').",
            "Would": "Past form of 'will'; used for polite requests, hypothetical situations, or past habits (e.g., 'Would you mind?').",
            "Shall": "Used with 'I' and 'we' for future tense, suggestions, or offers (e.g., 'Shall we go?').",
            "Need": "Used to express necessity (e.g., 'You need not worry').",
            "Dare": "Used to express courage or challenge (e.g., 'He dare not lie')."
        },
        "key_concepts": {
            "ability": "Can (present): I can swim. Could (past): I could swim when I was young.",
            "permission": "Can/Could/May: Can I go? Could I use your phone? May I come in?",
            "possibility": "May/Might/Could: It may rain. It might snow. This could be true.",
            "obligation": "Must/Have to: You must wear a uniform. I have to finish this.",
            "advice": "Should/Ought to: You should see a doctor. You ought to apologise.",
            "prohibition": "Must not: You must not smoke here.",
            "offers_and_suggestions": "Shall: Shall I help you? Shall we go?",
            "polite_requests": "Could/Would: Could you pass the salt? Would you mind opening the window?",
            "hypothetical": "Would/Could: I would travel if I had money. I could help if you asked.",
            "no_infinitive": "Modals do not take 'to' (except ought to, have to, need to) and have no -s, -ing, or -ed forms.",
            "perfect_modals": "Modal + have + past participle: should have done, could have gone, must have been."
        },
        "notable_figures": [
            "Randolph Quirk (1920-2017) - Linguist who co-authored comprehensive English grammar",
            "Sidney Greenbaum - Co-author of Quirk's comprehensive grammar",
            "Geoffrey Leech (1936-2014) - Author of 'Meaning and the English Verb'"
        ],
        "important_events": [
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published",
            "1989 - Geoffrey Leech's 'Meaning and the English Verb' published"
        ],
        "worked_examples": [
            "Express ability: 'I ___ swim.' Answer: can.",
            "Express permission politely: '___ I use your pen?' Answer: Could/May.",
            "Express obligation: 'You ___ wear a helmet.' Answer: must/should.",
            "Express possibility: 'It ___ rain tomorrow.' Answer: may/might.",
            "Express advice: 'You ___ see a doctor.' Answer: should/ought to.",
            "Express prohibition: 'You ___ smoke here.' Answer: must not.",
            "Express offer: '___ I help you?' Answer: Shall.",
            "Express hypothetical: 'I ___ go if I had time.' Answer: would/could."
        ],
        "exercises": [
            {
                "question": "Fill in: 'You ___ wear a seatbelt while driving.'",
                "answer": "must / should"
            },
            {
                "question": "Fill in: '___ I open the window?'",
                "answer": "Can / Could / May"
            },
            {
                "question": "Fill in: 'It ___ rain tomorrow.'",
                "answer": "may / might / could"
            },
            {
                "question": "Fill in: 'You ___ respect your elders.'",
                "answer": "should / ought to"
            },
            {
                "question": "Fill in: 'I ___ swim when I was five.'",
                "answer": "could"
            },
            {
                "question": "Fill in: 'You ___ not park here.'",
                "answer": "must"
            },
            {
                "question": "Fill in: '___ we go for a walk?'",
                "answer": "Shall"
            },
            {
                "question": "Fill in: 'He ___ have told me the truth.'",
                "answer": "should / ought to"
            },
            {
                "question": "Fill in: 'You ___ not worry about it.'",
                "answer": "need / don't have to"
            },
            {
                "question": "Fill in: '___ you please pass the salt?'",
                "answer": "Could / Would"
            }
        ],
        "key_facts": [
            "Modals are auxiliary verbs that add meaning to the main verb.",
            "Modals do not change form (no -s, -ing, or -ed endings).",
            "Modals are followed by the base form of the main verb (without 'to', except ought to).",
            "Each modal has multiple uses depending on context.",
            "Perfect modals (modal + have + V3) express past possibility, obligation, or regret.",
            "Can/could express ability; may/might express possibility; must/should express obligation/advice.",
            "Would is used for polite requests and hypothetical situations.",
            "Must not expresses prohibition; need not expresses absence of necessity."
        ],
        "enriched_topics": [
            {
                "topic": "Understanding Modal Verbs",
                "sub_topic": "Complete Usage Guide",
                "detailed_content": "Modal verbs express the speaker's attitude toward the action. Key categories: (1) Ability: can (present), could (past). (2) Permission: can, could, may. (3) Possibility: may, might, could. (4) Obligation: must (strong), have to (external), should/ought to (advice). (5) Prohibition: must not. (6) Offers/Suggestions: shall. (7) Polite requests: could, would. (8) Hypothetical: would, could. Rules: Modals are followed by the base verb (no 'to'). They have no -s, -ing, or -ed forms. Perfect modals (modal + have + V3) refer to the past. Practice by identifying the function of each modal in context.",
                "key_concepts": [
                    "ability modals",
                    "permission modals",
                    "possibility modals",
                    "obligation modals",
                    "prohibition",
                    "perfect modals"
                ],
                "formulas": [],
                "examples": [
                    "Ability: I can swim. Permission: May I come in? Obligation: You must wear a helmet.",
                    "Advice: You should study. Prohibition: You must not smoke."
                ],
                "experiment": "Write 10 sentences using different modals. Identify the function of each modal (ability, permission, possibility, obligation, advice, etc.)."
            }
        ]
    },
    {
        "id": 11,
        "title": "Phrases and Clauses",
        "definitions": {
            "Phrase": "A group of words that does not contain a subject and a verb (e.g., 'in the morning', 'a red car').",
            "Clause": "A group of words that contains a subject and a verb (e.g., 'when I arrived', 'which I bought').",
            "Independent Clause": "A clause that can stand alone as a complete sentence (e.g., 'She went home.').",
            "Dependent/Subordinate Clause": "A clause that cannot stand alone and depends on an independent clause (e.g., 'because she was tired.').",
            "Noun Clause": "A dependent clause that functions as a noun (e.g., 'What he said is true.').",
            "Adjective Clause": "A dependent clause that functions as an adjective, modifying a noun (e.g., 'The book that I bought is interesting.').",
            "Adverb Clause": "A dependent clause that functions as an adverb, modifying a verb, adjective, or adverb (e.g., 'I will go when I finish.').",
            "Prepositional Phrase": "A phrase beginning with a preposition (e.g., 'on the table', 'in the garden').",
            "Verb Phrase": "A phrase consisting of a main verb and its helpers (e.g., 'has been studying').",
            "Infinitive Phrase": "A phrase beginning with an infinitive (e.g., 'to go home', 'to study hard')."
        },
        "key_concepts": {
            "phrase_vs_clause": "A phrase has no subject-verb pair; a clause always has a subject and a verb.",
            "noun_clause_functions": "Subject, object, or complement in a sentence (e.g., 'What she said surprised me.' — subject).",
            "adjective_clause_markers": "Relative pronouns: who, whom, whose, which, that; relative adverbs: where, when, why.",
            "adverb_clause_types": "Time (when, while, after, before), Place (where), Cause (because, since), Purpose (so that, in order that), Result (so...that, such...that), Condition (if, unless), Concession (although, though), Manner (as, as if).",
            "compound_sentence": "Two or more independent clauses joined by a coordinating conjunction (and, but, or, so).",
            "complex_sentence": "One independent clause + one or more dependent clauses.",
            "reduced_clause": "A clause reduced to a phrase (e.g., 'When I was young' → 'When young').",
            "participial_phrase": "A phrase starting with a present or past participle (e.g., 'Running fast, he won.', 'Broken by the storm, the tree fell.')."
        },
        "notable_figures": [
            "Randolph Quirk (1920-2017) - Linguist who co-authored comprehensive English grammar",
            "Sidney Greenbaum - Co-author of Quirk's comprehensive grammar",
            "Noam Chomsky (1928-) - Linguist who developed transformational grammar"
        ],
        "important_events": [
            "1985 - 'A Comprehensive Grammar of the English Language' by Quirk et al. published",
            "1957 - Noam Chomsky's 'Syntactic Structures' published"
        ],
        "worked_examples": [
            "Identify the clause type: 'I know what he wants.' Answer: Noun clause (object of 'know').",
            "Identify the clause type: 'The man who called is my uncle.' Answer: Adjective clause (modifies 'man').",
            "Identify the clause type: 'I will call you when I arrive.' Answer: Adverb clause of time.",
            "Identify the phrase type: 'The girl in red is my sister.' Answer: Prepositional phrase.",
            "Identify the phrase type: 'To win the race, he trained hard.' Answer: Infinitive phrase.",
            "Combine: 'I saw a man. The man was wearing a hat.' Answer: 'I saw a man who was wearing a hat.'",
            "Combine: 'She was tired. She went to bed.' Answer: 'Because she was tired, she went to bed.'",
            "Identify: 'Having finished his work, he went home.' Answer: Participial phrase."
        ],
        "exercises": [
            {
                "question": "Identify: 'The book on the table is mine.'",
                "answer": "Phrase: Prepositional phrase ('on the table')."
            },
            {
                "question": "Identify the clause type: 'I don't know where he lives.'",
                "answer": "Noun clause (object of 'know')."
            },
            {
                "question": "Identify the clause type: 'The boy who won the prize is my friend.'",
                "answer": "Adjective clause (modifies 'boy')."
            },
            {
                "question": "Identify the clause type: 'I will help you if you ask.'",
                "answer": "Adverb clause of condition."
            },
            {
                "question": "Identify the phrase type: 'She is interested in music.'",
                "answer": "Prepositional phrase ('in music')."
            },
            {
                "question": "Identify the phrase type: 'To succeed, you must work hard.'",
                "answer": "Infinitive phrase ('To succeed')."
            },
            {
                "question": "Combine using a clause: 'I saw a dog. The dog was barking.'",
                "answer": "I saw a dog that was barking."
            },
            {
                "question": "Combine using a clause: 'He was sick. He did not come.'",
                "answer": "Because he was sick, he did not come."
            },
            {
                "question": "Identify: 'Walking down the street, I met an old friend.'",
                "answer": "Participial phrase ('Walking down the street')."
            },
            {
                "question": "Identify the clause type: 'What she said was surprising.'",
                "answer": "Noun clause (subject of 'was')."
            }
        ],
        "key_facts": [
            "A phrase does not have a subject-verb pair; a clause always does.",
            "Independent clauses can stand alone as sentences.",
            "Dependent clauses need an independent clause to form a complete sentence.",
            "Noun clauses can function as subjects, objects, or complements.",
            "Adjective clauses modify nouns and usually begin with relative pronouns.",
            "Adverb clauses modify verbs, adjectives, or adverbs and show time, place, cause, etc.",
            "A compound sentence has two or more independent clauses.",
            "A complex sentence has one independent clause and one or more dependent clauses."
        ],
        "enriched_topics": [
            {
                "topic": "Understanding Phrases and Clauses",
                "sub_topic": "Complete Structural Guide",
                "detailed_content": "Phrases and clauses are building blocks of sentences. A phrase is a group of words without a subject-verb pair (e.g., prepositional, infinitive, participial phrases). A clause has a subject and a verb. Clauses are either independent (complete sentences) or dependent (subordinate). Dependent clauses are classified by function: noun clauses (act as nouns), adjective clauses (modify nouns, use relative pronouns), and adverb clauses (modify verbs/adjectives/adverbs, show time/place/cause/condition). Understanding these helps in constructing complex sentences and improving writing style. Practice by identifying phrases and clauses in sentences and combining simple sentences into complex ones.",
                "key_concepts": [
                    "phrase vs clause",
                    "independent clause",
                    "dependent clause",
                    "noun clause",
                    "adjective clause",
                    "adverb clause"
                ],
                "formulas": [],
                "examples": [
                    "Noun clause: I know what he wants. Adjective clause: The book that I read was good.",
                    "Adverb clause: I will go when I finish. Phrase: in the morning."
                ],
                "experiment": "Take a paragraph from a book. Identify all phrases and clauses. Classify each clause as independent or dependent, and each dependent clause as noun, adjective, or adverb."
            }
        ]
    },
    {
        "id": 12,
        "title": "Comprehension and Summary Writing",
        "definitions": {
            "Comprehension": "The ability to understand and interpret a passage of text, including its main ideas, details, and implied meanings.",
            "Reading Comprehension": "Understanding what you read by identifying key information, making inferences, and drawing conclusions.",
            "Summary": "A brief statement of the main points of a text, in your own words, without unnecessary details.",
            "Main Idea": "The central point or most important thought in a passage.",
            "Supporting Details": "Facts, examples, or explanations that develop and support the main idea.",
            "Inference": "A conclusion reached on the basis of evidence and reasoning, not directly stated in the text.",
            "Title": "A concise phrase that captures the essence of a passage.",
            "Word Limit": "The maximum number of words allowed for a summary (usually one-third of the original).",
            "Paraphrase": "Restating text in different words while keeping the original meaning.",
            "Topic Sentence": "The sentence that expresses the main idea of a paragraph.",
            "Implicit Meaning": "Meaning that is suggested or implied but not directly stated."
        },
        "key_concepts": {
            "reading_strategies": "Skim for main idea, scan for details, read carefully for comprehension, underline key points.",
            "question_types": "Factual (directly stated), Inferential (require reasoning), Vocabulary (word meaning in context), Main idea, Title giving.",
            "summary_rules": "Use your own words; include only main points; maintain the original order; stay within word limit; write in third person; avoid examples and details.",
            "finding_main_idea": "Look at the title, first and last sentences of paragraphs, and repeated ideas.",
            "identifying_details": "Note who, what, when, where, why, and how in the passage.",
            "making_inferences": "Use clues from the text plus your own knowledge to draw conclusions.",
            "giving_title": "Choose a short, catchy phrase that reflects the central theme.",
            "vocabulary_in_context": "Determine word meaning from surrounding words and sentences.",
            "summarising_steps": "Read the passage, identify main ideas, note key points, draft summary, check word limit, edit and refine.",
            "common_mistakes": "Copying exact sentences, including too many details, exceeding word limit, changing the meaning, using first person."
        },
        "notable_figures": [
            "Marie Clay (1926-2007) - Educator who developed reading recovery methods",
            "Rumelhart and McClelland - Pioneers of connectionist models of reading comprehension",
            "W. E. Gray (1896-1987) - Educational researcher on reading comprehension"
        ],
        "important_events": [
            "1960s - Development of modern reading comprehension theory",
            "1980s - Rumelhart's work on schema theory and reading comprehension",
            "1990s - Integration of comprehension strategies in language curricula"
        ],
        "worked_examples": [
            "Read: 'The sun rises in the east and sets in the west.' Question: Where does the sun rise? Answer: In the east.",
            "Read: 'Ravi was late for school. He had missed the bus.' Question: Why was Ravi late? Answer: He missed the bus.",
            "Give a title: A passage about saving water. Answer: 'Save Water' or 'The Importance of Water Conservation'.",
            "Summarise: A 150-word passage about pollution. Answer: Write 50 words covering causes, effects, and solutions.",
            "Find the main idea: 'Plants need sunlight, water, and soil to grow. Without these, they cannot survive.' Answer: Plants need specific conditions to grow.",
            "Infer: 'Sneha closed her umbrella and wiped her shoes.' What happened? Answer: It stopped raining.",
            "Vocabulary: 'The man was elated at the news.' What does 'elated' mean? Answer: Very happy.",
            "Find supporting detail: 'Exercise is good for health. It strengthens the heart, improves circulation, and reduces stress.' Answer: Strengthens heart, improves circulation, reduces stress."
        ],
        "exercises": [
            {
                "question": "What is a summary?",
                "answer": "A brief statement of the main points of a text in your own words."
            },
            {
                "question": "What is the difference between factual and inferential questions?",
                "answer": "Factual questions are answered directly from the text; inferential questions require reasoning and drawing conclusions."
            },
            {
                "question": "Give two rules for writing a good summary.",
                "answer": "Use your own words; stay within the word limit."
            },
            {
                "question": "What is a topic sentence?",
                "answer": "The sentence that expresses the main idea of a paragraph."
            },
            {
                "question": "How do you find the main idea of a passage?",
                "answer": "Look at the title, first and last sentences, and repeated ideas."
            },
            {
                "question": "What is inference?",
                "answer": "A conclusion based on evidence and reasoning, not directly stated in the text."
            },
            {
                "question": "What should you avoid in a summary?",
                "answer": "Copying exact sentences, including too many details, exceeding word limit, changing the meaning."
            },
            {
                "question": "What is paraphrasing?",
                "answer": "Restating text in different words while keeping the original meaning."
            },
            {
                "question": "What is the usual word limit for a summary?",
                "answer": "About one-third of the original passage length."
            },
            {
                "question": "Give a title for a passage about friendship.",
                "answer": "'The Value of Friendship' or 'A True Friend'."
            }
        ],
        "key_facts": [
            "Comprehension is the primary goal of reading.",
            "A good summary is concise, accurate, and in the reader's own words.",
            "The main idea is often found in the first or last sentence of a paragraph.",
            "Inferences require combining text clues with prior knowledge.",
            "Titles should be short and reflect the central theme.",
            "Vocabulary in context can be determined from surrounding words.",
            "Summary writing tests understanding, not memorisation.",
            "Reading comprehension improves with regular practice and active reading."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Reading Comprehension",
                "sub_topic": "Complete Strategy Guide",
                "detailed_content": "Reading comprehension requires active engagement with text. Strategies: (1) Preview — read the title, headings, and first sentences. (2) Read actively — underline key points, note unfamiliar words. (3) Question — ask who, what, when, where, why, how. (4) Summarise — after each paragraph, state the main idea in one sentence. (5) Infer — use clues to understand implied meanings. (6) Review — reread difficult parts, check understanding. For summaries: identify main ideas, note key points, draft in your own words, stay within word limit, and edit for clarity. Practice with varied passages to build speed and accuracy.",
                "key_concepts": [
                    "active reading",
                    "main idea identification",
                    "inference skills",
                    "summary writing",
                    "vocabulary in context",
                    "question types"
                ],
                "formulas": [],
                "examples": [
                    "Main idea: The first sentence often states it. Inference: Use text clues + knowledge.",
                    "Summary: 50 words from 150-word passage covering key points only."
                ],
                "experiment": "Read a news article. Write a 50-word summary. Then compare with a friend's summary. Discuss which main points each of you included and why."
            }
        ]
    },
    {
        "id": 13,
        "title": "Homonyms and Homophones",
        "definitions": {
            "Homonyms": "Words that have the same spelling or sound but different meanings (e.g., 'bat' the animal and 'bat' for cricket).",
            "Homophones": "Words that sound the same but have different spellings and meanings (e.g., 'to', 'two', 'too').",
            "Homographs": "Words that are spelled the same but have different meanings (e.g., 'bank' of a river and 'bank' for money).",
            "Polysemy": "A single word with multiple related meanings (e.g., 'head' of a person and 'head' of a company).",
            "Context": "The words surrounding a word that help determine its meaning.",
            "Pronunciation": "The way a word is spoken, which may differ for homographs.",
            "Spelling": "The correct arrangement of letters in a word.",
            "Meaning": "The definition or sense of a word in a particular context."
        },
        "key_concepts": {
            "homophone_examples": "to/two/too, there/their/they're, its/it's, your/you're, here/here, sea/see, flower/flour, right/write/rite, peace/piece, bare/bear.",
            "homograph_examples": "bat (animal/cricket), bank (river/financial), date (fruit/calendar), lead (metal/guide), tear (drop/rip), wind (air/turn).",
            "context_clues": "The surrounding words usually make the meaning clear (e.g., 'The bat flew' vs 'The bat hit the ball').",
            "pronunciation_differences": "Some homographs are pronounced differently (e.g., 'lead' the metal vs 'lead' to guide).",
            "common_confusions": "affect/effect, accept/except, complement/compliment, principal/principle, advice/advise.",
            "importance": "Using the correct word is essential for clear communication and avoiding misunderstandings.",
            "memory_techniques": "Create associations or sentences to remember the correct usage of confusing words.",
            "spelling_vs_sound": "Homophones differ in spelling; homographs differ in meaning; homonyms share both spelling and sound."
        },
        "notable_figures": [
            "Noam Chomsky (1928-) - Linguist who studied meaning and language",
            "Michael Swan - Author of 'Practical English Usage' covering common confusions",
            "Ferdinand de Saussure (1857-1913) - Studied the relationship between signifier and signified"
        ],
        "important_events": [
            "1916 - Saussure's 'Course in General Linguistics' published",
            "1995 - Michael Swan's 'Practical English Usage' first published"
        ],
        "worked_examples": [
            "Choose the correct word: 'I ___ to go.' Answer: want.",
            "Choose the correct word: '___ is my book.' Answer: This.",
            "Choose the correct word: 'The ___ is beautiful.' Answer: sea/see (context needed).",
            "Identify the homophone pair: 'to' and 'two'.",
            "Identify the homograph: 'bat' (animal and sports equipment).",
            "Correct the sentence: 'Their going to the park.' Answer: 'They're going to the park.'",
            "Correct the sentence: 'Its a beautiful day.' Answer: 'It's a beautiful day.'",
            "Correct the sentence: 'I need to buy some flour.' Answer: Correct (flour for baking)."
        ],
        "exercises": [
            {
                "question": "Choose: 'I have ___ books.' (to / two / too)",
                "answer": "two"
            },
            {
                "question": "Choose: '___ is my friend.' (Their / There / They're)",
                "answer": "They're"
            },
            {
                "question": "Choose: 'It is ___ a beautiful day.' (to / two / too)",
                "answer": "too"
            },
            {
                "question": "Choose: '___ book is on the table.' (Your / You're)",
                "answer": "Your"
            },
            {
                "question": "Choose: '___ is the way to the station.' (Here / Hear)",
                "answer": "Here"
            },
            {
                "question": "Identify the homophone of 'sea'.",
                "answer": "see"
            },
            {
                "question": "Identify the homophone of 'flower'.",
                "answer": "flour"
            },
            {
                "question": "Choose: 'The ___ is playing.' (bat / bat)",
                "answer": "bat (context determines meaning)"
            },
            {
                "question": "Correct: 'I can't wait to here from you.'",
                "answer": "hear"
            },
            {
                "question": "Correct: 'The cat sat on the ___.' (mat / mat)",
                "answer": "mat (same spelling, context needed)"
            }
        ],
        "key_facts": [
            "Homophones sound the same but have different spellings and meanings.",
            "Homographs are spelled the same but may have different meanings and pronunciations.",
            "Homonyms share both spelling and sound but have different meanings.",
            "Context usually makes the meaning of homonyms clear.",
            "Common confusions include affect/effect, accept/except, advice/advise.",
            "Using the wrong homophone can change the meaning of a sentence entirely.",
            "Learning homophones improves spelling and writing accuracy.",
            "Many homophones have different origins but converged in sound over time."
        ],
        "enriched_topics": [
            {
                "topic": "Understanding Homonyms and Homophones",
                "sub_topic": "Complete Guide to Confusing Words",
                "detailed_content": "Homonyms, homophones, and homographs are words that sound alike or look alike but have different meanings. Homophones (same sound, different spelling/meaning): to/two/too, there/their/they're, its/it's, your/you're, sea/see, flower/flour. Homographs (same spelling, different meaning): bat, bank, date, lead, tear, wind. Context is key to determining meaning. Common confusions to master: affect (verb) vs effect (noun), accept (receive) vs except (exclude), advice (noun) vs advise (verb), principal (main/head) vs principle (rule). Practice by writing sentences that use each word correctly.",
                "key_concepts": [
                    "homophones",
                    "homographs",
                    "homonyms",
                    "context clues",
                    "common confusions",
                    "spelling accuracy"
                ],
                "formulas": [],
                "examples": [
                    "Homophones: to/two/too, there/their/they're, sea/see.",
                    "Homographs: bat (animal/cricket), bank (river/money), lead (metal/guide)."
                ],
                "experiment": "Write a short paragraph using at least 5 pairs of homophones correctly. Then exchange with a friend and check if they can identify each pair."
            }
        ]
    }
]

def main():
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'class8', 'english')
    os.makedirs(output_dir, exist_ok=True)

    # Build metadata
    metadata = {
        "board": "ICSE",
        "class": 8,
        "subject": "English",
        "textbook": "ICSE English Grammar & Composition (Wren & Martin) + Gems English Reader 8",
        "academic_year": "2026-27",
        "data_type": "complete_chapter_content",
        "total_chapters": len(CHAPTERS),
        "description": "Exhaustive chapter-level content with definitions, key concepts, examples, exercises, and enriched topics for ICSE Class 8 English RAG system",
        "enriched_topics_added": len(CHAPTERS),
        "enrichment_date": "2026-12-03"
    }

    dataset = {
        "metadata": metadata,
        "chapters": CHAPTERS
    }

    # Write JSON
    json_path = os.path.join(output_dir, 'icse_class8_english_complete.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)
    print(f"✓ JSON written: {json_path} ({os.path.getsize(json_path):,} bytes)")

    # Write rag.csv
    rag_path = os.path.join(output_dir, 'icse_class8_english_rag.csv')
    with open(rag_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['chapter', 'topic', 'sub_topic', 'detailed_content', 'key_concepts', 'formulas', 'examples', 'experiment'])
        for ch in CHAPTERS:
            chapter_title = ch['title']
            # definitions rows
            for term, definition in ch.get('definitions', {}).items():
                writer.writerow([
                    chapter_title,
                    term,
                    'Definition',
                    definition,
                    '; '.join(ch.get('key_concepts', {}).values())[:200],
                    '',
                    '',
                    ''
                ])
            # key concepts rows
            for concept, explanation in ch.get('key_concepts', {}).items():
                writer.writerow([
                    chapter_title,
                    concept.replace('_', ' ').title(),
                    'Key Concept',
                    explanation,
                    '',
                    '',
                    '',
                    ''
                ])
            # worked examples rows
            for example in ch.get('worked_examples', []):
                writer.writerow([
                    chapter_title,
                    'Worked Example',
                    'Example',
                    example,
                    '',
                    '',
                    '',
                    ''
                ])
            # exercises rows
            for ex in ch.get('exercises', []):
                writer.writerow([
                    chapter_title,
                    'Exercise',
                    'Question & Answer',
                    f"Q: {ex['question']} A: {ex['answer']}",
                    '',
                    '',
                    '',
                    ''
                ])
            # key facts rows
            for fact in ch.get('key_facts', []):
                writer.writerow([
                    chapter_title,
                    'Key Fact',
                    'Fact',
                    fact,
                    '',
                    '',
                    '',
                    ''
                ])
    print(f"✓ RAG CSV written: {rag_path} ({os.path.getsize(rag_path):,} bytes)")

    # Write enriched_rag.csv
    enriched_path = os.path.join(output_dir, 'icse_class8_english_enriched_rag.csv')
    with open(enriched_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['chapter', 'topic', 'sub_topic', 'detailed_content', 'key_concepts', 'formulas', 'examples', 'experiment'])
        for ch in CHAPTERS:
            chapter_title = ch['title']
            for et in ch.get('enriched_topics', []):
                writer.writerow([
                    chapter_title,
                    et.get('topic', ''),
                    et.get('sub_topic', ''),
                    et.get('detailed_content', ''),
                    '; '.join(et.get('key_concepts', [])),
                    '; '.join(et.get('formulas', [])),
                    '; '.join(et.get('examples', [])),
                    et.get('experiment', '')
                ])
    print(f"✓ Enriched CSV written: {enriched_path} ({os.path.getsize(enriched_path):,} bytes)")

    # Summary
    total_defs = sum(len(ch.get('definitions', {})) for ch in CHAPTERS)
    total_concepts = sum(len(ch.get('key_concepts', {})) for ch in CHAPTERS)
    total_exercises = sum(len(ch.get('exercises', [])) for ch in CHAPTERS)
    total_worked = sum(len(ch.get('worked_examples', [])) for ch in CHAPTERS)
    print(f"\n✓ Summary: {len(CHAPTERS)} chapters, {total_defs} definitions, {total_concepts} key concepts, {total_worked} worked examples, {total_exercises} exercises")

if __name__ == '__main__':
    main()
