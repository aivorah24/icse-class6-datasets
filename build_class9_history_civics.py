#!/usr/bin/env python3
"""Build comprehensive ICSE Class 9 History & Civics dataset matching existing format."""
import json, csv, os

BASE = "/opt/sandbox/workspace/icse-class6-datasets"
OUT = f"{BASE}/class9/history_civics"
os.makedirs(OUT, exist_ok=True)

chapters = [
    # ==================== HISTORY (13 chapters) ====================
    {
        "id": 1,
        "title": "The Harappan Civilisation",
        "definitions": {
            "Harappan Civilisation": "One of the world's earliest urban civilisations (c. 2500-1750 BCE), also called the Indus Valley Civilisation.",
            "Indus Valley": "The region along the Indus River where the civilisation flourished.",
            "Urbanisation": "The process of development of cities with planned layout, drainage, and public buildings.",
            "Citadel": "The raised, fortified upper part of a Harappan city.",
            "Lower Town": "The lower, residential part of a Harappan city.",
            "Great Bath": "A large public bath at Mohenjo-daro, possibly used for ritual bathing.",
            "Seal": "A small stone block with carved animals and script, used for trade and identification.",
            "Script": "The undeciphered writing system of the Harappan people.",
            "Terracotta": "Baked clay used to make figurines, toys, and pots.",
            "Standardised Weights": "Uniform weights used for trade across the civilisation."
        },
        "key_concepts": {
            "discovery": "Discovered in 1921 by Daya Ram Sahni at Harappa and 1922 by R.D. Banerji at Mohenjo-daro.",
            "planning": "Cities were well-planned with grid-pattern streets, covered drainage, and baked-brick houses.",
            "economy": "Based on agriculture (wheat, barley, rice), cattle-rearing, and trade (with Mesopotamia).",
            "crafts": "Skilled in pottery, bead-making, metalwork (copper, bronze), and seal-carving.",
            "decline": "Possible causes: floods, drying of rivers (Saraswati), deforestation, invasion, climate change."
        },
        "notable_figures": [
            "Daya Ram Sahni - discovered Harappa (1921)",
            "R.D. Banerji - discovered Mohenjo-daro (1922)",
            "John Marshall - Director-General of ASI who published the findings",
            "Mortimer Wheeler - excavated at Mohenjo-daro and Harappa"
        ],
        "important_events": [
            "c. 2500 BCE - Harappan Civilisation flourishes",
            "1921 - Harappa excavated by Daya Ram Sahni",
            "1922 - Mohenjo-daro excavated by R.D. Banerji",
            "c. 1750 BCE - Decline of the civilisation"
        ],
        "worked_examples": [
            "What is the Harappan Civilisation also called? - The Indus Valley Civilisation.",
            "Name two important Harappan sites: Mohenjo-daro and Harappa.",
            "What was the Great Bath used for? - Possibly for ritual bathing.",
            "Why are Harappan seals important? - They show trade connections and the undeciphered script."
        ],
        "exercises": [
            {"question": "When did the Harappan Civilisation flourish?", "answer": "Between c. 2500 BCE and 1750 BCE."},
            {"question": "Who discovered Harappa and Mohenjo-daro?", "answer": "Daya Ram Sahni (Harappa, 1921) and R.D. Banerji (Mohenjo-daro, 1922)."},
            {"question": "What is the Great Bath? Where is it located?", "answer": "A large public bath at Mohenjo-daro, possibly used for ritual bathing."},
            {"question": "How were Harappan cities planned?", "answer": "With grid-pattern streets, covered drainage, baked-brick houses, and division into citadel and lower town."},
            {"question": "What crops did the Harappans grow?", "answer": "Wheat, barley, rice, peas, and cotton."},
            {"question": "Name two Harappan sites.", "answer": "Mohenjo-daro, Harappa, Lothal, Kalibangan, Rakhigarhi."},
            {"question": "Why did the Harappan Civilisation decline?", "answer": "Possible causes: floods, drying of rivers, deforestation, invasion, climate change."},
            {"question": "What script did the Harappans use?", "answer": "A pictographic script that is still undeciphered."}
        ],
        "key_facts": [
            "The Harappan script is still undeciphered.",
            "Mohenjo-daro means 'Mound of the Dead'.",
            "The Great Bath is the earliest public water tank known.",
            "Harappans traded with Mesopotamia (modern Iraq).",
            "The 'Dancing Girl' and 'Priest-King' are famous sculptures.",
            "Lothal had a dockyard, showing maritime trade.",
            "Cotton was first cultivated in the Indus Valley region.",
            "The largest Harappan site is Rakhigarhi (Haryana)."
        ],
        "enriched_topics": [
            {
                "topic": "Urban Planning of the Harappan Cities",
                "sub_topic": "How the Harappans Built Their Cities",
                "detailed_content": "Harappan cities were marvels of urban planning. They had a grid-pattern layout with streets running north-south and east-west. Houses were made of baked bricks of standard size. A sophisticated covered drainage system ran along the streets. The cities were divided into two parts: the raised Citadel (for public buildings) and the Lower Town (for residences). Public buildings like the Great Bath and granaries show advanced civic organisation. The standardisation of bricks, weights, and measures across a vast area indicates a strong central authority or shared cultural norms.",
                "key_concepts": ["grid pattern", "baked bricks", "drainage system", "citadel", "lower town", "standardisation"],
                "formulas": [],
                "examples": ["Great Bath at Mohenjo-daro", "Granary at Harappa", "Dockyard at Lothal"],
                "experiment": "Create a model of a Harappan city using clay bricks, showing the citadel, lower town, and drainage system."
            }
        ]
    },
    {
        "id": 2,
        "title": "The Vedic Period",
        "definitions": {
            "Vedic Period": "The period (c. 1500-500 BCE) when the Vedas were composed in India.",
            "Vedas": "The oldest sacred texts of Hinduism: Rig, Sama, Yajur, and Atharva.",
            "Rig Veda": "The oldest Veda, containing 1,028 hymns dedicated to various gods.",
            "Aryans": "Indo-European people who migrated to India and composed the Vedas.",
            "Yajna": "A sacrificial ritual performed to please the gods.",
            "Rishi": "A sage or seer who composed the Vedic hymns.",
            "Brahmana": "Texts explaining the rituals and ceremonies of the Vedas.",
            "Upanishad": "Philosophical texts that form the end part of the Vedas (Vedanta).",
            "Sapta Sindhu": "The land of seven rivers where the early Aryans settled.",
            "Varna": "The four-fold social division: Brahmins, Kshatriyas, Vaishyas, Shudras."
        },
        "key_concepts": {
            "early_vedic": "Early Vedic (c. 1500-1000 BCE): Rig Veda composed; pastoral society; tribal polity; gods like Indra, Agni, Varuna.",
            "later_vedic": "Later Vedic (c. 1000-500 BCE): New Vedas composed; settled agriculture; kingdom formation; Varna system rigidified.",
            "gods": "Indra (war god), Agni (fire), Varuna (cosmic order), Soma (sacred drink), Saraswati (goddess of learning).",
            "society": "Patriarchal; family (griha) was the basic unit; position of women declined in later Vedic period.",
            "economy": "Early: pastoral (cattle-rearing); Later: agriculture (wheat, barley, rice) and trade developed."
        },
        "notable_figures": [
            "Veda Vyasa - traditionally credited with compiling the Vedas",
            "Rishi Vasishtha - composer of many Rig Veda hymns",
            "Rishi Vishwamitra - another prominent Vedic sage",
            "Queen Gargi - a learned woman philosopher in the Upanishads"
        ],
        "important_events": [
            "c. 1500 BCE - Arrival of Aryans in India",
            "c. 1500-1000 BCE - Early Vedic Period (Rig Veda composed)",
            "c. 1000-500 BCE - Later Vedic Period",
            "c. 600 BCE - Rise of Mahajanapadas (16 great kingdoms)"
        ],
        "worked_examples": [
            "What are the four Vedas? - Rig, Sama, Yajur, and Atharva.",
            "Who was the chief god of the Early Vedic period? - Indra, the god of war and rain.",
            "What is the difference between Early and Later Vedic periods? - Early: pastoral, tribal; Later: agricultural, kingdoms, rigid Varna system.",
            "What is a Yajna? - A sacrificial ritual performed to please the gods."
        ],
        "exercises": [
            {"question": "What are the four Vedas?", "answer": "Rig Veda, Sama Veda, Yajur Veda, and Atharva Veda."},
            {"question": "Which is the oldest Veda?", "answer": "The Rig Veda is the oldest Veda."},
            {"question": "Who were the Aryans?", "answer": "Indo-European people who migrated to India and composed the Vedas."},
            {"question": "Name three important Vedic gods.", "answer": "Indra (war), Agni (fire), Varuna (cosmic order)."},
            {"question": "What is the Varna system?", "answer": "The four-fold social division: Brahmins (priests), Kshatriyas (warriors), Vaishyas (traders), Shudras (servants)."},
            {"question": "What is the difference between Early and Later Vedic periods?", "answer": "Early Vedic: pastoral, tribal polity, women had better status. Later Vedic: agriculture, kingdoms, rigid Varna system, women's status declined."},
            {"question": "What is a Yajna?", "answer": "A sacrificial ritual performed to please the gods."},
            {"question": "What are the Upanishads?", "answer": "Philosophical texts that form the end part of the Vedas (Vedanta), dealing with the nature of reality and the self."}
        ],
        "key_facts": [
            "The Rig Veda contains 1,028 hymns.",
            "The word 'Veda' means 'knowledge'.",
            "Indra was the most important god in the Early Vedic period.",
            "The Saraswati River was mentioned frequently in the Rig Veda.",
            "The Upanishads are also called Vedanta (end of the Vedas).",
            "Horses were very important in Vedic society.",
            "The Later Vedic period saw the rise of the Mahajanapadas.",
            "Queen Gargi was a famous female philosopher in the Upanishads."
        ],
        "enriched_topics": [
            {
                "topic": "Vedic Society and Religion",
                "sub_topic": "Life and Beliefs in the Vedic Period",
                "detailed_content": "Vedic society evolved from a pastoral, tribal structure in the Early Vedic period to a settled, agricultural society with kingdoms in the Later Vedic period. The family (griha) was the basic unit, headed by the father (grihapati). The Varna system divided society into four groups: Brahmins (priests and teachers), Kshatriyas (warriors and rulers), Vaishyas (farmers, traders, cattle-herders), and Shudras (servants). In the Early Vedic period, women had a respectable position and could attend assemblies, but their status declined in the Later Vedic period. Religion centred on nature gods like Indra, Agni, and Varuna, worshipped through Yajnas (sacrifices). The Upanishads introduced profound philosophical ideas about the soul (Atman) and the ultimate reality (Brahman).",
                "key_concepts": ["Varna system", "griha", "Yajna", "Atman", "Brahman", "Upanishads"],
                "formulas": [],
                "examples": ["Indra = god of war and rain", "Agni = god of fire", "Atman = individual soul; Brahman = universal soul"],
                "experiment": "Create a chart showing the four Varnas and their duties, and compare the position of women in Early and Later Vedic periods."
            }
        ]
    },
    {
        "id": 3,
        "title": "Jainism and Buddhism",
        "definitions": {
            "Jainism": "An ancient Indian religion founded by Vardhamana Mahavira, emphasising non-violence (ahimsa).",
            "Buddhism": "A religion founded by Siddhartha Gautama (the Buddha), teaching the Four Noble Truths and the Eightfold Path.",
            "Ahimsa": "Non-violence; not harming any living being.",
            "Tirthankara": "A spiritual teacher in Jainism who shows the path to liberation; 24 Tirthankaras, Mahavira was the 24th.",
            "Buddha": "The 'Enlightened One'; Siddhartha Gautama who attained enlightenment at Bodh Gaya.",
            "Four Noble Truths": "The core teaching of Buddhism: suffering, cause of suffering, end of suffering, path to end suffering.",
            "Eightfold Path": "The path to end suffering: right view, resolve, speech, conduct, livelihood, effort, mindfulness, concentration.",
            "Nirvana": "Liberation from the cycle of birth and death; the ultimate goal in both Jainism and Buddhism.",
            "Tripitaka": "The sacred texts of Buddhism ('three baskets': Vinaya, Sutta, Abhidhamma).",
            "Agamas": "The sacred texts of Jainism."
        },
        "key_concepts": {
            "jainism_origin": "Founded by Rishabhanatha (1st Tirthankara); Mahavira (24th Tirthankara) reformulated it in 6th century BCE.",
            "buddhism_origin": "Founded by Siddhartha Gautama (563-483 BCE); attained enlightenment at Bodh Gaya; first sermon at Sarnath.",
            "jain_teachings": "Ahimsa, Anekantavada (many-sided reality), Aparigraha (non-possessiveness); three jewels: right faith, knowledge, conduct.",
            "buddha_teachings": "Four Noble Truths, Eightfold Path, Middle Way (between asceticism and indulgence).",
            "spread": "Buddhism spread widely under Emperor Ashoka; Jainism remained stronger in Gujarat, Rajasthan, and Karnataka."
        },
        "notable_figures": [
            "Vardhamana Mahavira (540-468 BCE) - 24th Tirthankara, founder of Jainism as we know it",
            "Siddhartha Gautama (563-483 BCE) - the Buddha, founder of Buddhism",
            "Emperor Ashoka (268-232 BCE) - spread Buddhism across India and abroad",
            "Buddhaghosa - compiled and commented on Buddhist texts"
        ],
        "important_events": [
            "c. 540 BCE - Birth of Mahavira",
            "c. 528 BCE - Buddha attains enlightenment at Bodh Gaya",
            "c. 528 BCE - Buddha's first sermon at Sarnath (Dhammacakkappavattana Sutta)",
            "c. 250 BCE - Third Buddhist Council under Ashoka; Buddhism spreads",
            "c. 100 CE - Fourth Buddhist Council under Kanishka"
        ],
        "worked_examples": [
            "Who founded Jainism? - Mahavira (24th Tirthankara), though Jainism traces back to Rishabhanatha.",
            "What is the main teaching of Buddhism? - The Four Noble Truths and the Eightfold Path.",
            "What is Ahimsa? - Non-violence; the core principle of both Jainism and Buddhism.",
            "Where did Buddha attain enlightenment? - At Bodh Gaya."
        ],
        "exercises": [
            {"question": "Who was Mahavira?", "answer": "Vardhamana Mahavira was the 24th Tirthankara and the founder of Jainism as we know it."},
            {"question": "What are the Four Noble Truths of Buddhism?", "answer": "1. Life is suffering. 2. Suffering is caused by desire. 3. Suffering can end. 4. The Eightfold Path leads to the end of suffering."},
            {"question": "What is Ahimsa? Why is it important?", "answer": "Ahimsa is non-violence. It is the core principle of both Jainism and Buddhism."},
            {"question": "Where did Buddha give his first sermon?", "answer": "At Sarnath, near Varanasi."},
            {"question": "What is Nirvana?", "answer": "Liberation from the cycle of birth and death; the ultimate goal in both Jainism and Buddhism."},
            {"question": "How did Ashoka help spread Buddhism?", "answer": "Ashoka embraced Buddhism after the Kalinga War and sent missionaries to Sri Lanka, Central Asia, and Greece."},
            {"question": "What are the three jewels of Jainism?", "answer": "Right faith, right knowledge, and right conduct."},
            {"question": "What is the Middle Way in Buddhism?", "answer": "The path between extreme asceticism and self-indulgence, taught by the Buddha."}
        ],
        "key_facts": [
            "Mahavira was a contemporary of the Buddha.",
            "Buddha's real name was Siddhartha Gautama.",
            "The Buddhist sacred texts are called Tripitaka.",
            "Jain sacred texts are called Agamas.",
            "Emperor Ashoka's conversion to Buddhism after the Kalinga War was a turning point.",
            "Buddhism split into Theravada and Mahayana schools.",
            "Jainism has two main sects: Digambara and Svetambara.",
            "The Sanchi Stupa was built by Emperor Ashoka."
        ],
        "enriched_topics": [
            {
                "topic": "Spread and Impact of Buddhism and Jainism",
                "sub_topic": "How These Religions Changed Indian Society",
                "detailed_content": "Jainism and Buddhism emerged in the 6th century BCE as reform movements against the rigid Varna system and elaborate Vedic rituals. Both emphasised Ahimsa (non-violence), equality, and personal spiritual effort. Buddhism spread widely under Emperor Ashoka, who sent missionaries to Sri Lanka, Central Asia, and the Mediterranean. Jainism remained stronger in western and southern India. Both religions contributed to art, architecture (stupas, chaityas, viharas), and literature. They challenged the authority of the Brahmins and the caste system, offering a more egalitarian path. The teachings of the Buddha and Mahavira continue to influence millions worldwide.",
                "key_concepts": ["reform movement", "Ahimsa", "equality", "stupa", "missionaries", "Theravada", "Mahayana"],
                "formulas": [],
                "examples": ["Sanchi Stupa - built by Ashoka", "Ajanta and Ellora caves - Buddhist and Jain art", "Sri Lanka - first major spread of Buddhism outside India"],
                "experiment": "Create a comparison chart of Jainism and Buddhism covering their founders, teachings, sacred texts, and spread."
            }
        ]
    },
    {
        "id": 4,
        "title": "The Mauryan Empire",
        "definitions": {
            "Mauryan Empire": "The first large empire in India (c. 322-185 BCE), founded by Chandragupta Maurya.",
            "Chandragupta Maurya": "Founder of the Mauryan Empire; defeated the Nandas and the Greeks.",
            "Bindusara": "Second Mauryan emperor; expanded the empire southwards.",
            "Ashoka": "The greatest Mauryan emperor; embraced Buddhism after the Kalinga War.",
            "Kalinga War": "A bloody war (c. 261 BCE) that led to Ashoka's conversion to Buddhism.",
            "Dhamma": "Ashoka's code of conduct based on moral and ethical principles.",
            "Arthashastra": "A treatise on statecraft by Kautilya (Chanakya).",
            "Rock Edicts": "Inscriptions by Ashoka on rocks and pillars conveying his Dhamma.",
            "Pataliputra": "The capital of the Mauryan Empire (modern Patna).",
            "Megasthenes": "A Greek ambassador who wrote 'Indica' about Mauryan India."
        },
        "key_concepts": {
            "founding": "Chandragupta Maurya founded the empire (322 BCE) with the help of Chanakya (Kautilya), defeating the Nanda dynasty.",
            "expansion": "Bindusara expanded the empire to most of India; Ashoka added Kalinga (261 BCE).",
            "administration": "Centralised; divided into provinces (janapadas) ruled by princes; efficient bureaucracy; spy system.",
            "ashoka_dhamma": "After Kalinga, Ashoka adopted Buddhism and propagated Dhamma (non-violence, tolerance, obedience to parents, welfare of subjects).",
            "decline": "After Ashoka's death (232 BCE), the empire weakened due to weak successors, financial strain, and administrative overreach; ended 185 BCE."
        },
        "notable_figures": [
            "Chandragupta Maurya (340-297 BCE) - founder of the Mauryan Empire",
            "Chanakya (Kautilya) - mentor of Chandragupta; author of Arthashastra",
            "Bindusara (320-272 BCE) - second Mauryan emperor",
            "Ashoka (304-232 BCE) - the greatest Mauryan emperor; 'Devanampiya Piyadasi'"
        ],
        "important_events": [
            "322 BCE - Chandragupta Maurya founds the Mauryan Empire",
            "c. 305 BCE - Chandragupta defeats Seleucus Nicator (Greek general)",
            "261 BCE - Kalinga War; Ashoka's conversion to Buddhism",
            "250 BCE - Third Buddhist Council at Pataliputra",
            "185 BCE - End of the Mauryan Empire; Pushyamitra Shunga takes over"
        ],
        "worked_examples": [
            "Who founded the Mauryan Empire? - Chandragupta Maurya with the help of Chanakya.",
            "What was the Kalinga War? - A bloody war (261 BCE) that led to Ashoka's conversion to Buddhism.",
            "What is Dhamma? - Ashoka's code of conduct based on moral and ethical principles.",
            "Who wrote the Arthashastra? - Kautilya (Chanakya), the mentor of Chandragupta Maurya."
        ],
        "exercises": [
            {"question": "Who founded the Mauryan Empire?", "answer": "Chandragupta Maurya founded the Mauryan Empire in 322 BCE with the help of Chanakya."},
            {"question": "What was the Kalinga War? Why is it significant?", "answer": "A bloody war in 261 BCE. It is significant because Ashoka was horrified by the violence and converted to Buddhism."},
            {"question": "What is Dhamma? What did Ashoka teach through it?", "answer": "Dhamma was Ashoka's code of conduct based on non-violence, tolerance, obedience to parents, and welfare of subjects."},
            {"question": "Who was Megasthenes? What did he write?", "answer": "Megasthenes was a Greek ambassador who wrote 'Indica' about Mauryan India."},
            {"question": "What was the capital of the Mauryan Empire?", "answer": "Pataliputra (modern Patna)."},
            {"question": "How was the Mauryan Empire administered?", "answer": "Centralised administration with provinces (janapadas) ruled by princes, an efficient bureaucracy, and a spy system."},
            {"question": "Why did the Mauryan Empire decline?", "answer": "Weak successors after Ashoka, financial strain, and administrative overreach led to its decline by 185 BCE."},
            {"question": "What are Ashoka's Rock Edicts?", "answer": "Inscriptions on rocks and pillars conveying his Dhamma, found across India."}
        ],
        "key_facts": [
            "The Mauryan Empire was the first large empire in India.",
            "Chanakya (Kautilya) wrote the Arthashastra, a treatise on statecraft.",
            "Ashoka is also known as 'Devanampiya Piyadasi' (Beloved of the Gods).",
            "The Lion Capital of Ashoka at Sarnath is India's national emblem.",
            "Ashoka sent his son Mahinda and daughter Sanghamitta to Sri Lanka to spread Buddhism.",
            "Megasthenes' 'Indica' is a valuable source for Mauryan history.",
            "The Mauryan empire covered most of the Indian subcontinent.",
            "Ashoka's edicts are written in Prakrit (Brahmi script), Greek, and Aramaic."
        ],
        "enriched_topics": [
            {
                "topic": "Ashoka's Dhamma and Its Impact",
                "sub_topic": "How Ashoka Transformed His Empire Through Moral Rule",
                "detailed_content": "After the Kalinga War, Ashoka was deeply affected by the suffering and violence. He embraced Buddhism and adopted a policy of Dhamma (righteousness). Dhamma was not a religion but a code of conduct based on moral principles: non-violence (ahimsa), tolerance of all religions, obedience to parents and elders, generous treatment of servants and slaves, and welfare of subjects. Ashoka propagated Dhamma through Rock Edicts and Pillar Edicts across his empire. He built roads, rest houses, hospitals for humans and animals, and planted trees. He sent Buddhist missionaries to Sri Lanka, Central Asia, and the Mediterranean. Ashoka's rule marked a unique period in history where an emperor governed through moral persuasion rather than force.",
                "key_concepts": ["Dhamma", "ahimsa", "edicts", "welfare", "missionaries", "moral rule"],
                "formulas": [],
                "examples": ["Rock Edict XII - tolerance of all religions", "Sarnath Lion Capital - national emblem", "Sanghamitta - brought the Bodhi tree sapling to Sri Lanka"],
                "experiment": "Create a poster showing Ashoka's Dhamma principles and how they were spread through edicts."
            }
        ]
    },
    {
        "id": 5,
        "title": "The Sangam Age",
        "definitions": {
            "Sangam Age": "A period (c. 300 BCE-300 CE) in South Indian history when Tamil literature (Sangam texts) was composed.",
            "Sangam": "An assembly of Tamil scholars and poets patronised by the Chera, Chola, and Pandya kings.",
            "Chera": "A Tamil dynasty in the western Tamil Nadu and Kerala region.",
            "Chola": "A Tamil dynasty in the eastern Tamil Nadu (Kaveri valley).",
            "Pandya": "A Tamil dynasty in the southern Tamil Nadu.",
            "Tolkappiyam": "The oldest Tamil grammar text.",
            "Ettuthogai": "A collection of eight anthologies of Sangam poetry.",
            "Pattupattu": "A collection of ten long poems of the Sangam age.",
            "Silappadikaram": "A Tamil epic by Ilango Adigal.",
            "Manimekalai": "A Tamil epic by Sithalai Sathanar."
        },
        "key_concepts": {
            "three_kings": "The Chera (west), Chola (east), and Pandya (south) were the three main Tamil dynasties.",
            "literature": "Sangam literature (Ettuthogai, Pattupattu) describes war, love, and daily life.",
            "economy": "Based on agriculture (rice), trade (with Rome), and maritime commerce.",
            "society": "Divided into five landscapes (tinai): kurinji (hills), mullai (forests), marutham (plains), neytal (coast), palai (desert).",
            "rome_trade": "Extensive trade with the Roman Empire; Roman coins and pottery found in South India."
        },
        "notable_figures": [
            "Ilango Adigal - author of Silappadikaram",
            "Sithalai Sathanar - author of Manimekalai",
            "Senguttuvan - famous Chera king",
            "Karikala Chola - famous Chola king"
        ],
        "important_events": [
            "c. 300 BCE - Beginning of the Sangam Age",
            "c. 100 CE - Peak of Sangam literature",
            "c. 200 CE - Silappadikaram composed by Ilango Adigal",
            "c. 300 CE - End of the Sangam Age"
        ],
        "worked_examples": [
            "What is the Sangam Age? - A period (c. 300 BCE-300 CE) when Tamil literature was composed.",
            "Name the three Tamil dynasties: Chera, Chola, and Pandya.",
            "What is Silappadikaram? - A Tamil epic by Ilango Adigal.",
            "What was the main trade of the Sangam age? - Trade with the Roman Empire."
        ],
        "exercises": [
            {"question": "What is the Sangam Age?", "answer": "A period (c. 300 BCE-300 CE) in South Indian history when Tamil literature (Sangam texts) was composed."},
            {"question": "Name the three Tamil dynasties of the Sangam Age.", "answer": "Chera (west), Chola (east), and Pandya (south)."},
            {"question": "What is Sangam literature? Name two works.", "answer": "Tamil literature composed by assemblies of scholars. Examples: Ettuthogai, Pattupattu, Silappadikaram, Manimekalai."},
            {"question": "Who wrote Silappadikaram?", "answer": "Ilango Adigal."},
            {"question": "What was the main source of income in the Sangam Age?", "answer": "Agriculture (rice), trade (with Rome), and maritime commerce."},
            {"question": "What are the five tinai (landscapes) in Sangam literature?", "answer": "Kurinji (hills), Mullai (forests), Marutham (plains), Neytal (coast), Palai (desert)."},
            {"question": "What evidence shows trade with Rome?", "answer": "Roman coins and pottery found in South India."},
            {"question": "Who was Karikala Chola?", "answer": "A famous Chola king known for his military conquests and irrigation works."}
        ],
        "key_facts": [
            "The word 'Sangam' means 'assembly' or 'academy'.",
            "Tolkappiyam is the oldest Tamil grammar text.",
            "The Cheras were known for their naval power.",
            "The Cholas controlled the Kaveri delta, a fertile region.",
            "The Pandyas were known for their pearl fisheries.",
            "Roman Emperor Augustus received an embassy from a Pandya king.",
            "Silappadikaram tells the story of Kannagi and Kovalan.",
            "The Sangam Age is also called the 'Golden Age' of Tamil literature."
        ],
        "enriched_topics": [
            {
                "topic": "Sangam Literature and Society",
                "sub_topic": "The Cultural Heritage of South India",
                "detailed_content": "Sangam literature is the oldest body of Tamil literature, composed between 300 BCE and 300 CE. It was produced by assemblies (Sangams) of scholars patronised by the Chera, Chola, and Pandya kings. The literature is divided into Ettuthogai (eight anthologies) and Pattupattu (ten long poems). The poems describe two main themes: 'Akam' (inner life, love) and 'Puram' (outer life, war, kingship). The five tinai (landscapes) - kurinji, mullai, marutham, neytal, palai - each have associated deities, occupations, and moods. Sangam society was prosperous, with agriculture, trade (especially with Rome), and maritime commerce. The discovery of Roman coins and pottery in South India confirms the extensive trade links.",
                "key_concepts": ["Sangam", "Ettuthogai", "Pattupattu", "Akam", "Puram", "tinai", "Rome trade"],
                "formulas": [],
                "examples": ["Silappadikaram - epic of Kannagi", "Kaveri delta - Chola heartland", "Arikamedu - Roman trade centre"],
                "experiment": "Create a map of South India showing the territories of the Chera, Chola, and Pandya dynasties and trade routes to Rome."
            }
        ]
    },
    {
        "id": 6,
        "title": "The Age of the Guptas",
        "definitions": {
            "Gupta Empire": "A golden age in Indian history (c. 320-550 CE) known for achievements in science, art, and literature.",
            "Chandragupta I": "Founder of the Gupta Empire (320 CE).",
            "Samudragupta": "The 'Napoleon of India'; expanded the empire through conquests.",
            "Chandragupta II (Vikramaditya)": "The greatest Gupta ruler; patron of arts and learning.",
            "Kalidasa": "The greatest Sanskrit poet and playwright of the Gupta age.",
            "Aryabhatta": "A famous mathematician and astronomer of the Gupta age.",
            "Varahamihira": "An astronomer and mathematician of the Gupta age.",
            "Nalanda": "A famous Buddhist university of ancient India.",
            "Gold Coins (Dinara)": "Gupta gold coins showing the king's achievements.",
            "Golden Age": "The period of great cultural, scientific, and literary achievements under the Guptas."
        },
        "key_concepts": {
            "founding": "Chandragupta I founded the Gupta Empire (320 CE) through marriage to the Lichchhavi princess.",
            "samudragupta": "Samudragupta expanded the empire through military conquests; his Allahabad Pillar inscription records his achievements.",
            "chandragupta_ii": "Chandragupta II (Vikramaditya) was the golden age; Fa-Hien, the Chinese traveller, visited India during his reign.",
            "literature": "Kalidasa wrote Abhijnanashakuntalam, Meghaduta, and Kumarasambhava; other works: Vishakhadatta's Mudrarakshasa.",
            "science": "Aryabhatta calculated pi, explained eclipses, and proposed Earth's rotation; decimal system and zero were developed."
        },
        "notable_figures": [
            "Chandragupta I - founder of the Gupta Empire",
            "Samudragupta - 'Napoleon of India'; expanded the empire",
            "Chandragupta II (Vikramaditya) - greatest Gupta ruler",
            "Kalidasa - greatest Sanskrit poet of the age"
        ],
        "important_events": [
            "320 CE - Chandragupta I founds the Gupta Empire",
            "c. 335-375 CE - Reign of Samudragupta",
            "c. 380-415 CE - Reign of Chandragupta II (Vikramaditya)",
            "5th century CE - Aryabhatta writes the Aryabhatiya"
        ],
        "worked_examples": [
            "Who founded the Gupta Empire? - Chandragupta I (320 CE).",
            "Who is called the 'Napoleon of India'? - Samudragupta.",
            "Name the greatest Sanskrit poet of the Gupta age. - Kalidasa.",
            "What did Aryabhatta contribute? - He calculated pi, explained eclipses, and proposed Earth's rotation."
        ],
        "exercises": [
            {"question": "Who founded the Gupta Empire?", "answer": "Chandragupta I founded the Gupta Empire in 320 CE."},
            {"question": "Why is Samudragupta called the 'Napoleon of India'?", "answer": "Because of his extensive military conquests that expanded the Gupta Empire."},
            {"question": "Name the greatest Gupta ruler. What was his title?", "answer": "Chandragupta II, also known as Vikramaditya."},
            {"question": "Who was Kalidasa? Name his works.", "answer": "Kalidasa was the greatest Sanskrit poet. His works: Abhijnanashakuntalam, Meghaduta, Kumarasambhava, Raghuvamsha."},
            {"question": "What were Aryabhatta's contributions to science?", "answer": "He calculated pi, explained solar and lunar eclipses, and proposed that the Earth rotates on its axis."},
            {"question": "Who was Fa-Hien? When did he visit India?", "answer": "Fa-Hien was a Chinese Buddhist pilgrim who visited India during the reign of Chandragupta II (c. 400 CE)."},
            {"question": "Why is the Gupta period called the 'Golden Age'?", "answer": "Because of great achievements in science, mathematics, astronomy, literature, art, and architecture."},
            {"question": "What was Nalanda? Why is it important?", "answer": "Nalanda was a famous Buddhist university of ancient India, a centre of learning."}
        ],
        "key_facts": [
            "The Gupta period is called the 'Golden Age' of Indian history.",
            "Samudragupta's achievements are recorded in the Allahabad Pillar inscription (by Harishena).",
            "Kalidasa's Abhijnanashakuntalam is one of the greatest Sanskrit plays.",
            "Aryabhatta calculated pi to four decimal places (3.1416).",
            "The decimal system and the concept of zero were developed in India.",
            "Fa-Hien visited India during Chandragupta II's reign.",
            "Gupta gold coins are called 'Dinara'.",
            "The Ajanta and Ellora caves were begun during the Gupta period."
        ],
        "enriched_topics": [
            {
                "topic": "Science and Mathematics in the Gupta Age",
                "sub_topic": "India's Contributions to the World",
                "detailed_content": "The Gupta Age saw remarkable achievements in science and mathematics. Aryabhatta (476-550 CE) wrote the Aryabhatiya, where he calculated pi (3.1416), explained solar and lunar eclipses scientifically, and proposed that the Earth rotates on its axis. Varahamihira wrote the Brihat Samhita, an encyclopedia of astronomy, mathematics, and geography. The concept of zero and the decimal system were developed during this period, which revolutionised mathematics worldwide. In medicine, Sushruta and Charaka's works were compiled. In astronomy, the heliocentric theory was hinted at. These achievements made the Gupta Age a true Golden Age of Indian science.",
                "key_concepts": ["Aryabhatta", "pi", "zero", "decimal system", "eclipses", "Brihat Samhita"],
                "formulas": ["Pi ≈ 3.1416", "Earth rotates on its axis"],
                "examples": ["Aryabhatiya - astronomical treatise", "Brihat Samhita - encyclopedia", "Decimal system - India's gift to the world"],
                "experiment": "Create a timeline of Indian mathematicians and their contributions, starting from Aryabhatta."
            }
        ]
    },
    {
        "id": 7,
        "title": "Medieval India (A) - The Cholas",
        "definitions": {
            "Chola Empire": "A powerful Tamil dynasty (c. 850-1279 CE) that ruled South India and had a strong navy.",
            "Rajaraja I": "The great Chola king who expanded the empire and built the Brihadeeswarar Temple.",
            "Rajendra Chola": "Son of Rajaraja I; expanded the empire to the Ganga and Southeast Asia.",
            "Brihadeeswarar Temple": "A magnificent Shiva temple at Thanjavur built by Rajaraja I.",
            "Village Assembly (Sabha)": "The self-governing body of the Chola villages.",
            "Nagarattar": "The merchant guild of the Cholas.",
            "Ur": "The ordinary village assembly in the Chola kingdom.",
            "Naval Power": "The Cholas had a strong navy that controlled the Bay of Bengal.",
            "Southeast Asia": "The Cholas conducted expeditions to Srivijaya (Indonesia) and other Southeast Asian kingdoms.",
            "Temple Economy": "Temples were centres of economic activity, land ownership, and employment."
        },
        "key_concepts": {
            "rise": "The Cholas rose to power under Vijayalaya (c. 850 CE) and reached their peak under Rajaraja I and Rajendra Chola.",
            "administration": "Highly developed; village self-government (Sabha and Ur); efficient bureaucracy; land surveys.",
            "military": "Strong army and navy; Rajendra Chola's naval expeditions to Southeast Asia.",
            "temples": "Temples were the centre of life; Brihadeeswarar Temple at Thanjavur is a masterpiece of Chola architecture.",
            "economy": "Agriculture (rice), trade (with Southeast Asia, China, Sri Lanka), and handicrafts."
        },
        "notable_figures": [
            "Vijayalaya - founder of the medieval Chola dynasty (c. 850 CE)",
            "Rajaraja I (985-1014 CE) - expanded the empire; built Brihadeeswarar Temple",
            "Rajendra Chola (1014-1044 CE) - conquered the Ganga region and Southeast Asia",
            "Kulottunga I - restored Chola power in the 11th century"
        ],
        "important_events": [
            "c. 850 CE - Vijayalaya founds the medieval Chola dynasty",
            "985-1014 CE - Reign of Rajaraja I",
            "1014-1044 CE - Reign of Rajendra Chola",
            "1025 CE - Rajendra Chola's naval expedition to Srivijaya"
        ],
        "worked_examples": [
            "Who built the Brihadeeswarar Temple? - Rajaraja I at Thanjavur.",
            "What was unique about Chola administration? - Village self-government (Sabha and Ur).",
            "Who was Rajendra Chola? - Son of Rajaraja I; conquered the Ganga region and Southeast Asia.",
            "What was the Chola navy known for? - Controlling the Bay of Bengal and expeditions to Southeast Asia."
        ],
        "exercises": [
            {"question": "Who founded the medieval Chola dynasty?", "answer": "Vijayalaya founded the medieval Chola dynasty (c. 850 CE)."},
            {"question": "Who built the Brihadeeswarar Temple? Where is it?", "answer": "Rajaraja I built the Brihadeeswarar Temple at Thanjavur."},
            {"question": "What was unique about Chola village administration?", "answer": "Village self-government through the Sabha (Brahmin assembly) and Ur (ordinary village assembly)."},
            {"question": "Who was Rajendra Chola? What did he achieve?", "answer": "Son of Rajaraja I; he conquered the Ganga region and led naval expeditions to Southeast Asia (Srivijaya)."},
            {"question": "Why were Chola temples important?", "answer": "Temples were centres of economic activity, land ownership, employment, and art."},
            {"question": "What was the Chola navy known for?", "answer": "Controlling the Bay of Bengal and conducting naval expeditions to Southeast Asia."},
            {"question": "Name two important Chola kings.", "answer": "Rajaraja I and Rajendra Chola."},
            {"question": "What was the Nagarattar?", "answer": "The merchant guild of the Cholas that controlled trade."}
        ],
        "key_facts": [
            "The Brihadeeswarar Temple is a UNESCO World Heritage Site.",
            "Rajendra Chola built a new capital called Gangaikonda Cholapuram.",
            "The Chola bronze sculptures (Nataraja) are world-famous.",
            "The Chola village assemblies (Sabha) are an early example of democracy.",
            "The Cholas had trade relations with China and Southeast Asia.",
            "Rajaraja I's conquests extended from the Ganga to Sri Lanka.",
            "The Chola navy was the strongest in South India.",
            "The Uttaramerur inscriptions describe the Chola village administration."
        ],
        "enriched_topics": [
            {
                "topic": "Chola Village Administration",
                "sub_topic": "Early Democracy in India",
                "detailed_content": "The Chola administration is famous for its village self-government. The Uttaramerur inscriptions describe how village assemblies (Sabha) were formed. Members were elected through a lottery system (kudavolai). The Sabha had committees (variyam) for different tasks: the Eruvari (finance), Tottavari (garden), and Ponvari (gold). This system of local self-government is considered an early form of democracy. The ordinary village assembly was called 'Ur'. The Chola administration was highly efficient, with land surveys, tax collection, and public works. This system ensured that the villagers had a say in their own governance.",
                "key_concepts": ["Sabha", "Ur", "kudavolai", "variyam", "self-government", "democracy"],
                "formulas": [],
                "examples": ["Uttaramerur inscriptions - describe village administration", "kudavolai - ballot system", "variyam - village committees"],
                "experiment": "Create a flowchart showing the Chola village administration structure (Sabha, Ur, variyams)."
            }
        ]
    },
    {
        "id": 8,
        "title": "Medieval India (B) - The Delhi Sultanate",
        "definitions": {
            "Delhi Sultanate": "A Muslim kingdom based in Delhi (1206-1526 CE) that ruled most of North India.",
            "Qutb-ud-din Aibak": "Founder of the Delhi Sultanate; established the Slave (Mamluk) Dynasty.",
            "Iltutmish": "The real founder of the Delhi Sultanate; added Iqta system.",
            "Razia Sultana": "The only female ruler of the Delhi Sultanate (1236-1240).",
            "Balban": "Strengthened the Sultanate; introduced the 'theory of kingship'.",
            "Alauddin Khalji": "Second Khalji ruler; expanded the empire; introduced market reforms.",
            "Muhammad bin Tughlaq": "An ambitious but controversial ruler; moved the capital to Daulatabad.",
            "Firoz Tughlaq": "Built canals, hospitals, and public works; a benevolent ruler.",
            "Iqta": "A land grant given to officials in lieu of salary.",
            "Jizya": "A tax on non-Muslims."
        },
        "key_concepts": {
            "dynasties": "Five dynasties: Slave (1206-90), Khalji (1290-1320), Tughlaq (1320-1414), Sayyid (1414-51), Lodi (1451-1526).",
            "qutb_shahi": "Qutb-ud-din Aibak started the Qutb Minar; Iltutmish completed it.",
            "alauddin": "Alauddin Khalji introduced market reforms, fixed prices, and built a large standing army.",
            "tughlaq": "Muhammad bin Tughlaq's experiments (capital shift, token currency) failed; Firoz Tughlaq was a builder.",
            "administration": "Centralised; the Sultan was the supreme head; Iqta system for revenue collection."
        },
        "notable_figures": [
            "Qutb-ud-din Aibak - founder of the Delhi Sultanate (1206)",
            "Iltutmish - real founder; completed the Qutb Minar",
            "Razia Sultana - the only female ruler",
            "Alauddin Khalji - expanded the empire; market reforms"
        ],
        "important_events": [
            "1206 - Qutb-ud-din Aibak founds the Delhi Sultanate",
            "1296-1316 - Reign of Alauddin Khalji",
            "1325-1351 - Reign of Muhammad bin Tughlaq",
            "1398 - Timur's invasion of India"
        ],
        "worked_examples": [
            "Who founded the Delhi Sultanate? - Qutb-ud-din Aibak (1206).",
            "Who was the only female ruler of the Delhi Sultanate? - Razia Sultana.",
            "What was the Iqta system? - A land grant given to officials in lieu of salary.",
            "Name the five dynasties of the Delhi Sultanate: Slave, Khalji, Tughlaq, Sayyid, Lodi."
        ],
        "exercises": [
            {"question": "Who founded the Delhi Sultanate?", "answer": "Qutb-ud-din Aibak founded the Delhi Sultanate in 1206."},
            {"question": "Name the five dynasties of the Delhi Sultanate.", "answer": "Slave, Khalji, Tughlaq, Sayyid, and Lodi."},
            {"question": "Who was Razia Sultana? Why is she significant?", "answer": "She was the only female ruler of the Delhi Sultanate (1236-1240)."},
            {"question": "What was the Iqta system?", "answer": "A land grant given to officials in lieu of salary."},
            {"question": "What were Alauddin Khalji's market reforms?", "answer": "He fixed prices of goods, introduced a strong currency, and maintained a large standing army."},
            {"question": "Why did Muhammad bin Tughlaq move the capital to Daulatabad?", "answer": "To control the Deccan better and to be away from Mongol threats in the north."},
            {"question": "Who built the Qutb Minar? Who completed it?", "answer": "Qutb-ud-din Aibak started it; Iltutmish completed it."},
            {"question": "What was the Jizya tax?", "answer": "A tax on non-Muslims."}
        ],
        "key_facts": [
            "The Qutb Minar is a UNESCO World Heritage Site.",
            "Razia Sultana was the daughter of Iltutmish.",
            "Alauddin Khalji's general Malik Kafur led expeditions to South India.",
            "Muhammad bin Tughlaq's token currency experiment failed.",
            "Firoz Tughlaq built many canals, hospitals, and public works.",
            "Timur invaded India in 1398 and looted Delhi.",
            "The Slave Dynasty is also called the Mamluk Dynasty.",
            "The Delhi Sultanate lasted for 320 years (1206-1526)."
        ],
        "enriched_topics": [
            {
                "topic": "The Delhi Sultanate Administration",
                "sub_topic": "How the Sultans Ruled India",
                "detailed_content": "The Delhi Sultanate had a centralised administration. The Sultan was the supreme head, assisted by ministers (Wazir for finance, Diwan-i-Arz for military, Diwan-i-Rasalat for religious affairs). The Iqta system was the backbone of revenue collection: land was assigned to officials (Iqtadars) in lieu of salary, and they collected revenue for the state. The army was maintained through the Iqta system and direct payment. Alauddin Khalji introduced market reforms to control prices and maintain a large standing army. The Sultanate also introduced new institutions like the Diwan-i-Kohi (agriculture department) under Muhammad bin Tughlaq. The legal system was based on Islamic law (Sharia) and customary law (Zawabit).",
                "key_concepts": ["Sultan", "Wazir", "Iqta", "Iqtadar", "Sharia", "Zawabit", "Diwan"],
                "formulas": [],
                "examples": ["Wazir = finance minister", "Diwan-i-Arz = military department", "Iqta = land grant"],
                "experiment": "Create a chart of the Delhi Sultanate's administrative structure (Sultan, ministers, Iqta system)."
            }
        ]
    },
    {
        "id": 9,
        "title": "Medieval India (C) - The Mughal Empire",
        "definitions": {
            "Mughal Empire": "A powerful empire in India (1526-1857 CE) founded by Babur.",
            "Babur": "Founder of the Mughal Empire; won the First Battle of Panipat (1526).",
            "Humayun": "Second Mughal emperor; lost and regained his throne.",
            "Akbar": "The greatest Mughal emperor; expanded the empire; introduced religious tolerance.",
            "Jahangir": "Fourth Mughal emperor; known for justice and art.",
            "Shah Jahan": "Fifth Mughal emperor; built the Taj Mahal.",
            "Aurangzeb": "Sixth Mughal emperor; expanded the empire to its greatest extent.",
            "Taj Mahal": "A white marble mausoleum built by Shah Jahan for his wife Mumtaz Mahal.",
            "Mansabdar": "A Mughal official with a rank (mansab) determining his status and salary.",
            "Zamindar": "A local landowner who collected revenue for the Mughal state."
        },
        "key_concepts": {
            "founding": "Babur founded the Mughal Empire after winning the First Battle of Panipat (1526) against Ibrahim Lodi.",
            "akbar": "Akbar (1556-1605) was the greatest Mughal; he introduced Sulh-i-Kul (universal tolerance), Mansabdari system, and abolished Jizya.",
            "shah_jahan": "Shah Jahan (1628-1658) was the 'Prince of Builders'; built the Taj Mahal, Red Fort, and Jama Masjid.",
            "aurangzeb": "Aurangzeb (1658-1707) expanded the empire to its greatest extent but his policies led to its decline.",
            "administration": "Mansabdari system (rank-based administration); Zabt system (revenue); provincial governors (Subahdars)."
        },
        "notable_figures": [
            "Babur (1483-1530) - founder of the Mughal Empire",
            "Akbar (1542-1605) - the greatest Mughal emperor",
            "Shah Jahan (1592-1666) - builder of the Taj Mahal",
            "Aurangzeb (1618-1707) - expanded the empire to its greatest extent"
        ],
        "important_events": [
            "1526 - First Battle of Panipat; Babur founds the Mughal Empire",
            "1556 - Second Battle of Panipat; Akbar becomes emperor",
            "1632-1653 - Construction of the Taj Mahal",
            "1707 - Death of Aurangzeb; beginning of Mughal decline"
        ],
        "worked_examples": [
            "Who founded the Mughal Empire? - Babur after the First Battle of Panipat (1526).",
            "Who built the Taj Mahal? - Shah Jahan for his wife Mumtaz Mahal.",
            "What was Akbar's Sulh-i-Kul? - A policy of universal tolerance and peace with all religions.",
            "What was the Mansabdari system? - A rank-based administrative system where officials (Mansabdars) were given ranks determining their status and salary."
        ],
        "exercises": [
            {"question": "Who founded the Mughal Empire? When?", "answer": "Babur founded the Mughal Empire in 1526 after the First Battle of Panipat."},
            {"question": "Who built the Taj Mahal? Why?", "answer": "Shah Jahan built the Taj Mahal as a mausoleum for his wife Mumtaz Mahal."},
            {"question": "What was Akbar's Sulh-i-Kul policy?", "answer": "A policy of universal tolerance and peace with all religions; he abolished Jizya and promoted harmony."},
            {"question": "What was the Mansabdari system?", "answer": "A rank-based administrative system where officials (Mansabdars) were given ranks (mansab) determining their status and salary."},
            {"question": "Name the six great Mughal emperors.", "answer": "Babur, Humayun, Akbar, Jahangir, Shah Jahan, and Aurangzeb."},
            {"question": "What were Akbar's major achievements?", "answer": "Expanded the empire, introduced religious tolerance (Sulh-i-Kul), abolished Jizya, established the Mansabdari system, and promoted art and culture."},
            {"question": "Why did the Mughal Empire decline after Aurangzeb?", "answer": "Weak successors, religious intolerance, costly wars, and the rise of regional powers (Marathas, Sikhs, etc.)."},
            {"question": "What is the Red Fort? Where is it?", "answer": "A fort built by Shah Jahan in Delhi; it was the main residence of the Mughal emperors."}
        ],
        "key_facts": [
            "The Taj Mahal is a UNESCO World Heritage Site and one of the Seven Wonders of the World.",
            "Babur wrote his memoirs, the Baburnama, in Chagatai Turkish.",
            "Akbar's capital was Fatehpur Sikri.",
            "Akbar's Navaratnas (nine jewels) included Tansen, Birbal, and Abu'l-Fazl.",
            "Shah Jahan was imprisoned by his son Aurangzeb in the Agra Fort.",
            "The Mughal Empire lasted for 331 years (1526-1857).",
            "Aurangzeb's reign marked the greatest extent of the Mughal Empire.",
            "The last Mughal emperor was Bahadur Shah Zafar (deposed by the British in 1857)."
        ],
        "enriched_topics": [
            {
                "topic": "Akbar's Religious Policies",
                "sub_topic": "Sulh-i-Kul and the Din-i-Ilahi",
                "detailed_content": "Akbar was known for his religious tolerance and policies of harmony. He abolished the Jizya tax on non-Muslims and the pilgrimage tax on Hindus. He married a Rajput princess (Jodha Bai) and gave high positions to Hindus (like Todar Mal and Man Singh). He established the Ibadat Khana (House of Worship) where scholars of different religions discussed their beliefs. He introduced Sulh-i-Kul (universal tolerance) as the state policy. Later, he founded the Din-i-Ilahi (Divine Faith), a new religion that combined elements of Islam, Hinduism, Zoroastrianism, and Christianity. Though it did not survive, it reflected Akbar's vision of religious harmony. His policies earned him the loyalty of his Hindu subjects and strengthened the empire.",
                "key_concepts": ["Sulh-i-Kul", "Jizya", "Ibadat Khana", "Din-i-Ilahi", "religious tolerance", "Rajput alliance"],
                "formulas": [],
                "examples": ["Abolition of Jizya (1564)", "Ibadat Khana at Fatehpur Sikri", "Rajput marriages and alliances"],
                "experiment": "Create a chart comparing Akbar's religious policies with those of Aurangzeb."
            }
        ]
    },
    {
        "id": 10,
        "title": "Medieval India (D) - Composite Culture",
        "definitions": {
            "Composite Culture": "The blend of Hindu and Islamic cultures that developed in medieval India.",
            "Bhakti Movement": "A devotional movement that emphasised personal devotion to God, transcending caste and religion.",
            "Sufi Movement": "A mystical Islamic movement that emphasised love and devotion to God.",
            "Sikhism": "A religion founded by Guru Nanak in the 15th century, combining elements of Hinduism and Islam.",
            "Guru Nanak": "The founder of Sikhism (1469-1539).",
            "Kabir": "A saint-poet who preached love, devotion, and equality (1440-1518).",
            "Mirabai": "A devotee of Krishna; a famous Bhakti saint.",
            "Tulsidas": "Author of the Ramcharitmanas (Hindi version of the Ramayana).",
            "Urdu": "A language that developed from the blend of Hindi and Persian.",
            "Indo-Islamic Architecture": "Architecture that blends Indian and Islamic styles (e.g., Qutb Minar, Taj Mahal)."
        },
        "key_concepts": {
            "bhakti": "The Bhakti Movement (15th-17th centuries) emphasised personal devotion, rejected caste, and used vernacular languages. Saints: Kabir, Nanak, Mirabai, Tulsidas, Chaitanya.",
            "sufi": "The Sufi Movement emphasised love and devotion to God; Sufi saints (pirs) attracted followers of all religions; dargahs became centres of devotion.",
            "sikhism": "Sikhism was founded by Guru Nanak; it taught one God, equality, and service; the Guru Granth Sahib is the holy book.",
            "language": "Urdu developed from the blend of Hindi (Khari Boli) and Persian; it became the language of the Muslim courts.",
            "architecture": "Indo-Islamic architecture blended Indian (domes, arches) and Islamic (minarets, geometric patterns) styles."
        },
        "notable_figures": [
            "Guru Nanak (1469-1539) - founder of Sikhism",
            "Kabir (1440-1518) - saint-poet who preached love and equality",
            "Mirabai (1498-1547) - devotee of Krishna",
            "Tulsidas (1532-1623) - author of Ramcharitmanas"
        ],
        "important_events": [
            "15th century - Rise of the Bhakti and Sufi Movements",
            "1469 - Birth of Guru Nanak",
            "1604 - Guru Arjan compiled the Adi Granth (Guru Granth Sahib)",
            "17th century - Urdu develops as a blend of Hindi and Persian"
        ],
        "worked_examples": [
            "What is Composite Culture? - The blend of Hindu and Islamic cultures in medieval India.",
            "Who founded Sikhism? - Guru Nanak in the 15th century.",
            "What was the Bhakti Movement? - A devotional movement that emphasised personal devotion to God, transcending caste and religion.",
            "What is Urdu? - A language that developed from the blend of Hindi and Persian."
        ],
        "exercises": [
            {"question": "What is Composite Culture?", "answer": "The blend of Hindu and Islamic cultures that developed in medieval India."},
            {"question": "Who founded Sikhism? When?", "answer": "Guru Nanak founded Sikhism in the 15th century (1469-1539)."},
            {"question": "What was the Bhakti Movement? Name two saints.", "answer": "A devotional movement that emphasised personal devotion to God, transcending caste and religion. Saints: Kabir, Mirabai, Tulsidas, Chaitanya."},
            {"question": "What was the Sufi Movement?", "answer": "A mystical Islamic movement that emphasised love and devotion to God; Sufi saints attracted followers of all religions."},
            {"question": "What is Urdu? How did it develop?", "answer": "A language that developed from the blend of Hindi (Khari Boli) and Persian; it became the language of the Muslim courts."},
            {"question": "What is Indo-Islamic Architecture? Give an example.", "answer": "Architecture that blends Indian and Islamic styles. Example: Qutb Minar, Taj Mahal, Red Fort."},
            {"question": "Who wrote the Ramcharitmanas?", "answer": "Tulsidas wrote the Ramcharitmanas, a Hindi version of the Ramayana."},
            {"question": "What is the Guru Granth Sahib?", "answer": "The holy book of the Sikhs, compiled by Guru Arjan in 1604."}
        ],
        "key_facts": [
            "Kabir's dohas (couplets) are still popular in India.",
            "Guru Nanak's teachings are recorded in the Guru Granth Sahib.",
            "Mirabai was a Rajput princess who became a devotee of Krishna.",
            "Tulsidas wrote the Ramcharitmanas in Awadhi (a dialect of Hindi).",
            "The Qutb Minar is an example of Indo-Islamic architecture.",
            "Sufi dargahs (shrines) are visited by people of all religions.",
            "Urdu is written in the Perso-Arabic script.",
            "The Bhakti and Sufi Movements promoted religious harmony."
        ],
        "enriched_topics": [
            {
                "topic": "The Bhakti and Sufi Movements",
                "sub_topic": "How Devotion Transcended Religion and Caste",
                "detailed_content": "The Bhakti and Sufi Movements were two of the most important religious and social movements in medieval India. The Bhakti Movement (15th-17th centuries) emphasised personal devotion to God, rejected caste distinctions, and used vernacular languages. Saints like Kabir, Mirabai, Tulsidas, and Chaitanya attracted followers from all sections of society. The Sufi Movement, the Islamic counterpart, emphasised love and devotion to God; Sufi saints (pirs) taught that God could be reached through love and devotion, not through rituals. Sufi dargahs (shrines) became centres of devotion for people of all religions. Both movements promoted religious harmony and social equality, leaving a lasting impact on Indian culture and society. Their teachings are still relevant today.",
                "key_concepts": ["Bhakti", "Sufi", "devotion", "equality", "vernacular", "dargah", "harmony"],
                "formulas": [],
                "examples": ["Kabir's dohas", "Mirabai's bhajans", "Sufi dargahs at Ajmer and Nizamuddin"],
                "experiment": "Create a poster showing the teachings of Kabir and a Sufi saint, highlighting their common ideas of love and equality."
            }
        ]
    },
    {
        "id": 11,
        "title": "The Modern Age in Europe (A) - Renaissance",
        "definitions": {
            "Renaissance": "A cultural and intellectual movement (14th-17th centuries) that marked the 'rebirth' of classical learning in Europe.",
            "Humanism": "A philosophical outlook that emphasised human potential, reason, and achievements.",
            "Classical Learning": "The study of ancient Greek and Roman texts, art, and philosophy.",
            "Printing Press": "Invented by Johannes Gutenberg (c. 1440); revolutionised the spread of knowledge.",
            "Leonardo da Vinci": "A Renaissance polymath (artist, scientist, inventor); painted the Mona Lisa.",
            "Michelangelo": "A Renaissance artist; painted the Sistine Chapel ceiling and sculpted David.",
            "Galileo": "An astronomer who supported the heliocentric theory; improved the telescope.",
            "Columbus": "A navigator who reached America in 1492, thinking it was India.",
            "Vasco da Gama": "A Portuguese navigator who reached India by sea (1498).",
            "Reformation": "A religious movement (16th century) that led to the split in the Christian Church."
        },
        "key_concepts": {
            "origin": "The Renaissance began in Italy (Florence) in the 14th century, spreading to the rest of Europe.",
            "causes": "Fall of Constantinople (1453) brought Greek scholars to Italy; wealth from trade funded art; rediscovery of classical texts.",
            "humanism": "Humanism emphasised human potential, reason, and individual achievement, moving away from medieval religious focus.",
            "art": "Renaissance art showed realism, perspective, and human emotion (Leonardo, Michelangelo, Raphael).",
            "science": "Copernicus (heliocentric theory), Galileo (telescope, support for heliocentrism), and Newton (laws of motion) revolutionised science."
        },
        "notable_figures": [
            "Johannes Gutenberg - invented the printing press (c. 1440)",
            "Leonardo da Vinci (1452-1519) - painter of the Mona Lisa",
            "Michelangelo (1475-1564) - sculptor of David, painter of the Sistine Chapel",
            "Galileo Galilei (1564-1642) - astronomer who supported heliocentrism"
        ],
        "important_events": [
            "1440 - Gutenberg invents the printing press",
            "1453 - Fall of Constantinople; Greek scholars flee to Italy",
            "1492 - Columbus reaches America",
            "1498 - Vasco da Gama reaches India by sea"
        ],
        "worked_examples": [
            "What is the Renaissance? - A cultural and intellectual movement (14th-17th centuries) that marked the 'rebirth' of classical learning in Europe.",
            "Who invented the printing press? - Johannes Gutenberg (c. 1440).",
            "Who painted the Mona Lisa? - Leonardo da Vinci.",
            "What was Humanism? - A philosophical outlook that emphasised human potential, reason, and achievements."
        ],
        "exercises": [
            {"question": "What is the Renaissance? When did it begin?", "answer": "A cultural and intellectual movement that marked the 'rebirth' of classical learning. It began in Italy in the 14th century."},
            {"question": "Who invented the printing press? What was its impact?", "answer": "Johannes Gutenberg (c. 1440). It revolutionised the spread of knowledge by making books cheaper and more accessible."},
            {"question": "Name two famous Renaissance artists. What did they create?", "answer": "Leonardo da Vinci (Mona Lisa, The Last Supper) and Michelangelo (Sistine Chapel ceiling, David)."},
            {"question": "What was Humanism?", "answer": "A philosophical outlook that emphasised human potential, reason, and individual achievement, moving away from medieval religious focus."},
            {"question": "Who was Galileo? What did he contribute?", "answer": "Galileo was an astronomer who supported the heliocentric theory and improved the telescope."},
            {"question": "What caused the Renaissance?", "answer": "Fall of Constantinople (1453), wealth from trade, rediscovery of classical texts, and the growth of cities in Italy."},
            {"question": "Who reached India by sea in 1498?", "answer": "Vasco da Gama, a Portuguese navigator, reached India by sea in 1498."},
            {"question": "What was the heliocentric theory? Who proposed it?", "answer": "The theory that the Earth and planets revolve around the Sun. Proposed by Copernicus and supported by Galileo."}
        ],
        "key_facts": [
            "The word 'Renaissance' means 'rebirth' in French.",
            "The Renaissance began in Florence, Italy.",
            "The printing press made books cheaper and spread knowledge rapidly.",
            "Leonardo da Vinci was a painter, scientist, inventor, and engineer.",
            "The Mona Lisa is now in the Louvre Museum in Paris.",
            "Columbus reached America in 1492, thinking it was India.",
            "Vasco da Gama's voyage opened a direct sea route to India.",
            "The Renaissance led to the Scientific Revolution and the Age of Exploration."
        ],
        "enriched_topics": [
            {
                "topic": "The Impact of the Renaissance",
                "sub_topic": "How the Renaissance Changed Europe and the World",
                "detailed_content": "The Renaissance (14th-17th centuries) was a period of great cultural, intellectual, and artistic achievement. It began in Italy and spread to the rest of Europe. The Renaissance emphasised Humanism - the belief in human potential, reason, and individual achievement. This led to revolutionary advances in art (realism, perspective), science (heliocentric theory, telescope), and literature. The invention of the printing press by Gutenberg (c. 1440) made books cheaper and spread knowledge rapidly, leading to higher literacy rates. The Renaissance also led to the Age of Exploration (Columbus, Vasco da Gama) and the Scientific Revolution (Copernicus, Galileo, Newton). It marked the transition from the medieval to the modern world and laid the foundations for modern science, art, and democracy.",
                "key_concepts": ["Humanism", "printing press", "heliocentric theory", "Age of Exploration", "Scientific Revolution", "realism"],
                "formulas": [],
                "examples": ["Mona Lisa - realism and perspective", "Printing press - spread of knowledge", "Columbus - Age of Exploration"],
                "experiment": "Create a timeline of the Renaissance showing key events, inventions, and figures."
            }
        ]
    },
    {
        "id": 12,
        "title": "The Modern Age in Europe (B) - Reformation",
        "definitions": {
            "Reformation": "A religious movement (16th century) that led to the split in the Christian Church and the rise of Protestantism.",
            "Martin Luther": "A German monk who started the Reformation (1517) by criticising the Catholic Church.",
            "Protestantism": "The branch of Christianity that emerged from the Reformation.",
            "Catholic Church": "The Roman Catholic Church, which dominated medieval Europe.",
            "Indulgence": "A certificate sold by the Catholic Church, claiming to reduce punishment for sins.",
            "95 Theses": "Martin Luther's list of criticisms against the Church, nailed to the church door in Wittenberg (1517).",
            "Calvin": "A French theologian who developed Calvinism (predestination).",
            "Henry VIII": "The English king who broke with the Catholic Church and established the Church of England.",
            "Counter-Reformation": "The Catholic Church's response to the Reformation, including the Council of Trent.",
            "Wars of Religion": "Wars fought between Catholics and Protestants in Europe (16th-17th centuries)."
        },
        "key_concepts": {
            "luther": "Martin Luther nailed his 95 Theses to the church door in Wittenberg (1517), criticising the sale of indulgences and Church corruption.",
            "protestantism": "Protestantism emphasised faith alone (sola fide), scripture alone (sola scriptura), and the priesthood of all believers.",
            "calvin": "John Calvin developed the doctrine of predestination (God has already decided who will be saved).",
            "anglican": "Henry VIII broke with the Catholic Church (1534) to annul his marriage, establishing the Church of England (Anglican Church).",
            "impact": "The Reformation led to religious wars, the Counter-Reformation, and the decline of the Catholic Church's political power."
        },
        "notable_figures": [
            "Martin Luther (1483-1546) - started the Reformation with the 95 Theses",
            "John Calvin (1509-1564) - developed Calvinism (predestination)",
            "Henry VIII (1491-1547) - established the Church of England",
            "Ignatius of Loyola (1491-1556) - founded the Jesuits (Counter-Reformation)"
        ],
        "important_events": [
            "1517 - Martin Luther nails the 95 Theses",
            "1534 - Henry VIII establishes the Church of England",
            "1545-1563 - Council of Trent (Counter-Reformation)",
            "1588 - Spanish Armada defeated by England"
        ],
        "worked_examples": [
            "What was the Reformation? - A religious movement (16th century) that led to the split in the Christian Church.",
            "Who started the Reformation? - Martin Luther (1517).",
            "What were the 95 Theses? - Martin Luther's list of criticisms against the Catholic Church.",
            "What is Protestantism? - The branch of Christianity that emerged from the Reformation."
        ],
        "exercises": [
            {"question": "What was the Reformation? When did it begin?", "answer": "A religious movement that led to the split in the Christian Church. It began in 1517 with Martin Luther's 95 Theses."},
            {"question": "Who started the Reformation? What did he do?", "answer": "Martin Luther started the Reformation by nailing his 95 Theses to the church door in Wittenberg (1517)."},
            {"question": "What were the 95 Theses?", "answer": "Martin Luther's list of criticisms against the Catholic Church, especially the sale of indulgences."},
            {"question": "What is Protestantism?", "answer": "The branch of Christianity that emerged from the Reformation, emphasising faith alone and scripture alone."},
            {"question": "Why did Henry VIII break with the Catholic Church?", "answer": "He wanted to annul his marriage, which the Pope refused. He established the Church of England (1534)."},
            {"question": "What was the Counter-Reformation?", "answer": "The Catholic Church's response to the Reformation, including the Council of Trent and the Jesuits."},
            {"question": "What was Calvin's doctrine of predestination?", "answer": "The belief that God has already decided who will be saved (the 'elect') and who will be damned."},
            {"question": "What was the impact of the Reformation?", "answer": "Religious wars, the decline of the Catholic Church's political power, and the rise of Protestantism."}
        ],
        "key_facts": [
            "Martin Luther was a German monk and theologian.",
            "The 95 Theses were nailed to the church door in Wittenberg (1517).",
            "The printing press helped spread Luther's ideas rapidly.",
            "Henry VIII established the Church of England (Anglican Church) in 1534.",
            "John Calvin developed the doctrine of predestination.",
            "The Council of Trent (1545-1563) was the Catholic Church's response to the Reformation.",
            "The Jesuits (founded by Ignatius of Loyola) were a key part of the Counter-Reformation.",
            "The Reformation led to the Thirty Years' War (1618-1648)."
        ],
        "enriched_topics": [
            {
                "topic": "The Impact of the Reformation",
                "sub_topic": "How the Reformation Changed Europe",
                "detailed_content": "The Reformation (16th century) was a religious movement that split the Christian Church into Catholic and Protestant branches. Martin Luther's 95 Theses (1517) criticised the sale of indulgences and Church corruption. The printing press helped spread his ideas rapidly. Protestantism emphasised faith alone (sola fide), scripture alone (sola scriptura), and the priesthood of all believers. John Calvin developed the doctrine of predestination. Henry VIII established the Church of England. The Reformation led to religious wars (Thirty Years' War), the Counter-Reformation (Council of Trent, Jesuits), and the decline of the Catholic Church's political power. It also promoted literacy (as people were encouraged to read the Bible) and individual conscience, laying the foundations for modern democracy and religious freedom.",
                "key_concepts": ["Protestantism", "sola fide", "sola scriptura", "predestination", "Counter-Reformation", "religious freedom"],
                "formulas": [],
                "examples": ["95 Theses - start of the Reformation", "Church of England - Henry VIII", "Council of Trent - Counter-Reformation"],
                "experiment": "Create a comparison chart of Catholic and Protestant beliefs (authority, salvation, rituals)."
            }
        ]
    },
    {
        "id": 13,
        "title": "The Modern Age in Europe (C) - Industrial Revolution",
        "definitions": {
            "Industrial Revolution": "A period (1760-1840) of major industrialisation that began in Britain, transforming agriculture, manufacturing, and transport.",
            "Factory System": "A system of mass production using machines and wage labour in factories.",
            "Steam Engine": "Invented by James Watt (1769); powered factories, trains, and ships.",
            "Spinning Jenny": "Invented by James Hargreaves (1764); a machine for spinning cotton.",
            "Power Loom": "Invented by Edmund Cartwright (1785); a machine for weaving cloth.",
            "Railway": "Steam-powered trains that revolutionised transport (first railway: 1825, England).",
            "Urbanisation": "The movement of people from rural areas to cities for factory work.",
            "Capitalism": "An economic system based on private ownership and profit.",
            "Luddites": "Workers who destroyed machines, fearing unemployment.",
            "Trade Unions": "Organisations of workers formed to protect their rights and improve working conditions."
        },
        "key_concepts": {
            "origins": "The Industrial Revolution began in Britain (1760) due to abundant coal and iron, capital, colonies, and a stable government.",
            "textiles": "The textile industry was the first to be mechanised (Spinning Jenny, Power Loom, flying shuttle).",
            "steam_power": "James Watt's steam engine (1769) powered factories, trains (Stephenson's Rocket, 1829), and ships.",
            "transport": "Canals, roads (Macadam), and railways revolutionised transport and trade.",
            "social_impact": "Urbanisation, poor working conditions, child labour, and the rise of the working class led to trade unions and labour movements."
        },
        "notable_figures": [
            "James Watt (1736-1819) - improved the steam engine (1769)",
            "James Hargreaves (1720-1778) - invented the Spinning Jenny (1764)",
            "Richard Arkwright (1732-1792) - invented the water frame",
            "George Stephenson (1781-1848) - built the first steam locomotive (Rocket, 1829)"
        ],
        "important_events": [
            "1764 - James Hargreaves invents the Spinning Jenny",
            "1769 - James Watt improves the steam engine",
            "1825 - First public railway (Stockton-Darlington, England)",
            "1829 - George Stephenson's Rocket wins the Rainhill Trials"
        ],
        "worked_examples": [
            "What is the Industrial Revolution? - A period (1760-1840) of major industrialisation that began in Britain.",
            "Who invented the steam engine? - James Watt (1769).",
            "What was the Spinning Jenny? - A machine for spinning cotton, invented by James Hargreaves (1764).",
            "Why did the Industrial Revolution begin in Britain? - Abundant coal and iron, capital, colonies, and a stable government."
        ],
        "exercises": [
            {"question": "What is the Industrial Revolution? When did it begin?", "answer": "A period of major industrialisation that transformed agriculture, manufacturing, and transport. It began in Britain in 1760."},
            {"question": "Who invented the steam engine? What was its impact?", "answer": "James Watt (1769). It powered factories, trains, and ships, revolutionising industry and transport."},
            {"question": "What was the Spinning Jenny? Who invented it?", "answer": "A machine for spinning cotton, invented by James Hargreaves (1764)."},
            {"question": "Why did the Industrial Revolution begin in Britain?", "answer": "Abundant coal and iron, capital from trade and colonies, a stable government, and a large workforce."},
            {"question": "What was the Factory System?", "answer": "A system of mass production using machines and wage labour in factories."},
            {"question": "What was Urbanisation? What caused it?", "answer": "The movement of people from rural areas to cities for factory work, caused by the growth of factories."},
            {"question": "What were the social impacts of the Industrial Revolution?", "answer": "Urbanisation, poor working conditions, child labour, and the rise of the working class led to trade unions and labour movements."},
            {"question": "Who built the first steam locomotive?", "answer": "George Stephenson built the Rocket (1829), which won the Rainhill Trials."}
        ],
        "key_facts": [
            "The Industrial Revolution began in Britain in 1760.",
            "James Watt's steam engine (1769) was the key invention.",
            "The Spinning Jenny (1764) revolutionised the textile industry.",
            "The first public railway was the Stockton-Darlington line (1825).",
            "George Stephenson's Rocket (1829) was the first successful steam locomotive.",
            "The Industrial Revolution led to rapid urbanisation.",
            "Child labour was common in factories during the Industrial Revolution.",
            "The Industrial Revolution led to the rise of capitalism and trade unions."
        ],
        "enriched_topics": [
            {
                "topic": "Social Impact of the Industrial Revolution",
                "sub_topic": "How Industrialisation Changed Society",
                "detailed_content": "The Industrial Revolution had a profound social impact. People moved from rural areas to cities (urbanisation) to work in factories. Working conditions were harsh: long hours (14-16 hours), low wages, dangerous machinery, and child labour. Families lived in overcrowded, unsanitary slums. However, over time, conditions improved through labour laws and trade unions. The Industrial Revolution also created a new middle class (bourgeoisie) and working class (proletariat). It led to the rise of capitalism, socialism, and labour movements. The demand for raw materials and markets led to imperialism. The Industrial Revolution transformed society, economy, and the environment, laying the foundations for the modern industrial world.",
                "key_concepts": ["urbanisation", "factory system", "child labour", "trade unions", "capitalism", "socialism"],
                "formulas": [],
                "examples": ["14-16 hour workdays", "Child labour in factories", "Trade unions - protection of workers' rights"],
                "experiment": "Create a before-and-after chart showing life in rural and urban areas during the Industrial Revolution."
            }
        ]
    },
    # ==================== CIVICS (5 chapters) ====================
    {
        "id": 14,
        "title": "Our Constitution",
        "definitions": {
            "Constitution": "The supreme law of a country that defines the structure, powers, and functions of government and the rights of citizens.",
            "India": "The world's largest democracy; a sovereign, socialist, secular, democratic republic.",
            "Constituent Assembly": "The body that drafted the Constitution of India (1946-1949).",
            "Dr. B.R. Ambedkar": "The Chairman of the Drafting Committee of the Indian Constitution.",
            "Dr. Rajendra Prasad": "The President of the Constituent Assembly.",
            "Preamble": "The introductory statement of the Constitution that states its philosophy and goals.",
            "Fundamental Rights": "The basic rights guaranteed to all citizens by the Constitution.",
            "Directive Principles": "Guidelines for the government to create a just society (non-justiciable).",
            "Fundamental Duties": "The duties of citizens towards the nation (added by the 42nd Amendment, 1976).",
            "Sovereign": "India is independent and not subject to any external authority."
        },
        "key_concepts": {
            "making": "The Constituent Assembly was formed in 1946; the Constitution was adopted on 26 November 1949 and came into force on 26 January 1950.",
            "ambedkar": "Dr. B.R. Ambedkar was the Chairman of the Drafting Committee; he is called the 'Father of the Indian Constitution'.",
            "preamble": "The Preamble declares India as a Sovereign, Socialist, Secular, Democratic Republic and secures justice, liberty, equality, and fraternity.",
            "parts_schedules": "The Constitution has 25 Parts, 12 Schedules, and 448 Articles (originally 395 Articles).",
            "sources": "The Constitution drew from the Government of India Act 1935, British Parliament, US (Fundamental Rights), Ireland (Directive Principles), and more."
        },
        "notable_figures": [
            "Dr. B.R. Ambedkar - Chairman of the Drafting Committee; 'Father of the Indian Constitution'",
            "Dr. Rajendra Prasad - President of the Constituent Assembly",
            "Jawaharlal Nehru - moved the 'Objectives Resolution' (1946)",
            "Sardar Vallabhbhai Patel - integrated the princely states"
        ],
        "important_events": [
            "1946 - Constituent Assembly formed",
            "22 January 1947 - Objectives Resolution moved by Nehru",
            "26 November 1949 - Constitution adopted",
            "26 January 1950 - Constitution came into force; Republic Day"
        ],
        "worked_examples": [
            "What is a Constitution? - The supreme law of a country that defines the structure, powers, and functions of government and the rights of citizens.",
            "Who was the Chairman of the Drafting Committee? - Dr. B.R. Ambedkar.",
            "When did the Constitution come into force? - 26 January 1950.",
            "What does the Preamble declare India to be? - A Sovereign, Socialist, Secular, Democratic Republic."
        ],
        "exercises": [
            {"question": "What is a Constitution?", "answer": "The supreme law of a country that defines the structure, powers, and functions of government and the rights of citizens."},
            {"question": "When was the Indian Constitution adopted? When did it come into force?", "answer": "Adopted on 26 November 1949; came into force on 26 January 1950."},
            {"question": "Who was the Chairman of the Drafting Committee?", "answer": "Dr. B.R. Ambedkar, who is called the 'Father of the Indian Constitution'."},
            {"question": "What does the Preamble declare India to be?", "answer": "A Sovereign, Socialist, Secular, Democratic Republic."},
            {"question": "What are the four words added to the Preamble by the 42nd Amendment?", "answer": "Socialist, Secular, and Integrity (the original Preamble had Sovereign, Democratic, Republic)."},
            {"question": "How many Parts, Schedules, and Articles does the Constitution have?", "answer": "25 Parts, 12 Schedules, and 448 Articles (originally 395 Articles)."},
            {"question": "What are Fundamental Rights? Name two.", "answer": "Basic rights guaranteed to all citizens. Examples: Right to Equality, Right to Freedom, Right against Exploitation, Right to Freedom of Religion, Cultural and Educational Rights, Right to Constitutional Remedies."},
            {"question": "Why is 26 January celebrated as Republic Day?", "answer": "Because the Constitution came into force on 26 January 1950, making India a republic."}
        ],
        "key_facts": [
            "The Indian Constitution is the longest written constitution in the world.",
            "Dr. B.R. Ambedkar is called the 'Father of the Indian Constitution'.",
            "The Constitution was adopted on 26 November 1949 (Constitution Day).",
            "The Constitution came into force on 26 January 1950 (Republic Day).",
            "The Preamble was amended by the 42nd Amendment (1976) to add 'Socialist', 'Secular', and 'Integrity'.",
            "The Objectives Resolution was moved by Jawaharlal Nehru in 1946.",
            "The Constitution drew from many sources, including the Government of India Act 1935.",
            "Dr. Rajendra Prasad was the first President of India."
        ],
        "enriched_topics": [
            {
                "topic": "The Preamble - The Soul of the Constitution",
                "sub_topic": "Understanding India's Constitutional Philosophy",
                "detailed_content": "The Preamble is the introductory statement of the Constitution that states its philosophy and goals. It declares India to be a 'Sovereign, Socialist, Secular, Democratic Republic'. 'Sovereign' means India is independent; 'Socialist' means the government works for the welfare of all (added 1976); 'Secular' means the state has no official religion and treats all religions equally (added 1976); 'Democratic' means the government is elected by the people; 'Republic' means the head of state (President) is elected, not hereditary. The Preamble also secures 'Justice, Liberty, Equality, and Fraternity' for all citizens. It is based on the 'Objectives Resolution' moved by Jawaharlal Nehru in 1946. The Preamble is the soul of the Constitution and reflects the vision of India's founders.",
                "key_concepts": ["Sovereign", "Socialist", "Secular", "Democratic", "Republic", "Justice", "Liberty", "Equality", "Fraternity"],
                "formulas": [],
                "examples": ["Sovereign = independent", "Secular = no official religion", "Republic = elected head of state"],
                "experiment": "Create a poster of the Preamble with explanations of each key word (Sovereign, Socialist, Secular, Democratic, Republic)."
            }
        ]
    },
    {
        "id": 15,
        "title": "Salient Features of the Constitution (1)",
        "definitions": {
            "Federal System": "A system of government where power is divided between the central (Union) and state governments.",
            "Parliamentary System": "A system where the executive (Prime Minister and Council of Ministers) is responsible to the legislature (Parliament).",
            "Fundamental Rights": "Six basic rights guaranteed to all citizens (Part III of the Constitution).",
            "Directive Principles of State Policy (DPSP)": "Guidelines for the government to create a just society (Part IV, non-justiciable).",
            "Fundamental Duties": "The duties of citizens towards the nation (Part IV-A, added by 42nd Amendment, 1976).",
            "Independent Judiciary": "The judiciary is independent of the executive and legislature.",
            "Universal Adult Franchise": "The right to vote for all citizens above 18 years (61st Amendment, 1988, reduced from 21).",
            "Single Citizenship": "All Indians are citizens of India only, not of individual states.",
            "Emergency Provisions": "Provisions that allow the central government to take special powers during emergencies.",
            "Amendment Procedure": "The process by which the Constitution can be changed (Article 368)."
        },
        "key_concepts": {
            "federal": "India has a federal system with a strong centre; power is divided between the Union and States (Union List, State List, Concurrent List).",
            "parliamentary": "India has a parliamentary system; the Prime Minister and Council of Ministers are responsible to the Lok Sabha.",
            "fundamental_rights": "Six Fundamental Rights: Right to Equality, Right to Freedom, Right against Exploitation, Right to Freedom of Religion, Cultural and Educational Rights, Right to Constitutional Remedies.",
            "dpsp": "The Directive Principles are guidelines for the government; they are non-justiciable (cannot be enforced by courts) but are fundamental in governance.",
            "judiciary": "The judiciary is independent; the Supreme Court is the highest court; it has the power of judicial review."
        },
        "notable_figures": [
            "Dr. B.R. Ambedkar - Chairman of the Drafting Committee",
            "Jawaharlal Nehru - first Prime Minister",
            "Dr. Rajendra Prasad - first President",
            "H.J. Khandubhai - member of the Drafting Committee"
        ],
        "important_events": [
            "1949 - Constitution adopted with Fundamental Rights and DPSP",
            "1950 - Constitution came into force",
            "1976 - 42nd Amendment added Fundamental Duties",
            "1988 - 61st Amendment reduced voting age from 21 to 18"
        ],
        "worked_examples": [
            "What is a Federal System? - A system where power is divided between the central (Union) and state governments.",
            "What is a Parliamentary System? - A system where the executive (Prime Minister and Council of Ministers) is responsible to the legislature (Parliament).",
            "Name the six Fundamental Rights: Right to Equality, Right to Freedom, Right against Exploitation, Right to Freedom of Religion, Cultural and Educational Rights, Right to Constitutional Remedies.",
            "What is Universal Adult Franchise? - The right to vote for all citizens above 18 years."
        ],
        "exercises": [
            {"question": "What is a Federal System? How does it work in India?", "answer": "A system where power is divided between the central (Union) and state governments. In India, power is divided into Union List, State List, and Concurrent List."},
            {"question": "What is a Parliamentary System? How does it work in India?", "answer": "A system where the executive (Prime Minister and Council of Ministers) is responsible to the legislature (Parliament)."},
            {"question": "Name the six Fundamental Rights.", "answer": "Right to Equality, Right to Freedom, Right against Exploitation, Right to Freedom of Religion, Cultural and Educational Rights, Right to Constitutional Remedies."},
            {"question": "What are the Directive Principles of State Policy (DPSP)?", "answer": "Guidelines for the government to create a just society; they are non-justiciable (cannot be enforced by courts)."},
            {"question": "What is Universal Adult Franchise? When was the voting age reduced to 18?", "answer": "The right to vote for all citizens above 18 years. The voting age was reduced from 21 to 18 by the 61st Amendment (1988)."},
            {"question": "What is Single Citizenship? Why is it important?", "answer": "All Indians are citizens of India only, not of individual states. It promotes national unity and identity."},
            {"question": "What is the power of Judicial Review?", "answer": "The power of the judiciary to review and strike down laws that violate the Constitution."},
            {"question": "What are Fundamental Duties? When were they added?", "answer": "The duties of citizens towards the nation. They were added by the 42nd Amendment (1976)."}
        ],
        "key_facts": [
            "India has a Federal System with a strong centre.",
            "The power is divided into Union List (97 subjects), State List (66 subjects), and Concurrent List (47 subjects).",
            "India has a Parliamentary System (Westminster model).",
            "The six Fundamental Rights are in Part III of the Constitution.",
            "The Directive Principles are in Part IV of the Constitution.",
            "Fundamental Duties were added by the 42nd Amendment (1976) on the recommendation of the Swaran Singh Committee.",
            "The voting age was reduced from 21 to 18 by the 61st Amendment (1988).",
            "The Supreme Court is the highest court in India."
        ],
        "enriched_topics": [
            {
                "topic": "Fundamental Rights - The Pillars of Democracy",
                "sub_topic": "Understanding the Six Fundamental Rights",
                "detailed_content": "The Fundamental Rights (Part III) are the basic rights guaranteed to all citizens of India. They are justiciable (can be enforced by courts). The six Fundamental Rights are: (1) Right to Equality (Articles 14-18) - equality before law, no discrimination, abolition of untouchability and titles; (2) Right to Freedom (Articles 19-22) - freedom of speech, assembly, association, movement, residence, profession, and protection of life and liberty; (3) Right against Exploitation (Articles 23-24) - prohibition of traffic in human beings, forced labour, and child labour; (4) Right to Freedom of Religion (Articles 25-28) - freedom of conscience, practice, and propagation of religion; (5) Cultural and Educational Rights (Articles 29-30) - protection of minorities' culture, language, and script; (6) Right to Constitutional Remedies (Article 32) - the right to move the Supreme Court for enforcement of Fundamental Rights (Dr. Ambedkar called it the 'heart and soul' of the Constitution).",
                "key_concepts": ["Right to Equality", "Right to Freedom", "Right against Exploitation", "Right to Freedom of Religion", "Cultural and Educational Rights", "Right to Constitutional Remedies"],
                "formulas": [],
                "examples": ["Article 17 - abolition of untouchability", "Article 21 - protection of life and liberty", "Article 32 - right to move the Supreme Court"],
                "experiment": "Create a chart of the six Fundamental Rights with their Articles and examples."
            }
        ]
    },
    {
        "id": 16,
        "title": "Salient Features of the Constitution (2)",
        "definitions": {
            "Independent Judiciary": "The judiciary is independent of the executive and legislature; judges are appointed and removed through a special process.",
            "Judicial Review": "The power of the judiciary to review and strike down laws that violate the Constitution.",
            "Basic Structure Doctrine": "The principle that the Parliament cannot amend the 'basic structure' of the Constitution (Kesavananda Bharati case, 1973).",
            "Election Commission": "An independent body that conducts free and fair elections in India.",
            "Comptroller and Auditor General (CAG)": "An independent body that audits the government's finances.",
            "Union Public Service Commission (UPSC)": "An independent body that conducts examinations for recruitment to the central government services.",
            "Emergency Provisions": "Provisions (Articles 352-360) that allow the central government to take special powers during emergencies.",
            "National Emergency": "Declared during war, external aggression, or armed rebellion (Article 352).",
            "President's Rule": "Declared in a state when the constitutional machinery fails (Article 356).",
            "Financial Emergency": "Declared during a financial crisis (Article 360)."
        },
        "key_concepts": {
            "judiciary": "The judiciary is independent; the Supreme Court is the highest court; it has the power of judicial review and can strike down unconstitutional laws.",
            "basic_structure": "The Kesavananda Bharati case (1973) established that the Parliament cannot amend the 'basic structure' of the Constitution (e.g., democracy, secularism, federalism).",
            "election_commission": "The Election Commission is an independent body that conducts free and fair elections; the Chief Election Commissioner is appointed by the President.",
            "emergency": "India has three types of emergencies: National (Article 352), President's Rule (Article 356), and Financial (Article 360).",
            "cag_upsc": "The CAG audits the government's finances; the UPSC conducts examinations for central government services; both are independent bodies."
        },
        "notable_figures": [
            "Dr. B.R. Ambedkar - Chairman of the Drafting Committee",
            "Hans Kelsen - jurist whose ideas influenced the Indian Constitution",
            "Kesavananda Bharati - the petitioner in the landmark 1973 case",
            "Sardar Patel - integrated the princely states"
        ],
        "important_events": [
            "1950 - Constitution came into force with Emergency Provisions",
            "1973 - Kesavananda Bharati case (Basic Structure Doctrine)",
            "1975-1977 - The Emergency (National Emergency declared by Indira Gandhi)",
            "1993 - 73rd and 74th Amendments (Panchayati Raj and Municipalities)"
        ],
        "worked_examples": [
            "What is Judicial Review? - The power of the judiciary to review and strike down laws that violate the Constitution.",
            "What is the Basic Structure Doctrine? - The principle that the Parliament cannot amend the 'basic structure' of the Constitution (Kesavananda Bharati case, 1973).",
            "What are the three types of emergencies in India? - National Emergency (Article 352), President's Rule (Article 356), and Financial Emergency (Article 360).",
            "What is the role of the Election Commission? - To conduct free and fair elections in India."
        ],
        "exercises": [
            {"question": "What is an Independent Judiciary? Why is it important?", "answer": "The judiciary is independent of the executive and legislature. It is important to ensure justice and protect the Constitution."},
            {"question": "What is Judicial Review?", "answer": "The power of the judiciary to review and strike down laws that violate the Constitution."},
            {"question": "What is the Basic Structure Doctrine? When was it established?", "answer": "The principle that the Parliament cannot amend the 'basic structure' of the Constitution. Established in the Kesavananda Bharati case (1973)."},
            {"question": "What are the three types of emergencies in India?", "answer": "National Emergency (Article 352), President's Rule (Article 356), and Financial Emergency (Article 360)."},
            {"question": "What is the role of the Election Commission?", "answer": "To conduct free and fair elections in India; it is an independent body."},
            {"question": "What is the role of the CAG?", "answer": "To audit the government's finances; it is an independent body."},
            {"question": "What is President's Rule? When is it declared?", "answer": "President's Rule is declared in a state when the constitutional machinery fails (Article 356)."},
            {"question": "What is the 73rd and 74th Amendment? What did it do?", "answer": "The 73rd and 74th Amendments (1993) gave constitutional status to Panchayati Raj (rural) and Municipalities (urban) institutions."}
        ],
        "key_facts": [
            "The Supreme Court is the highest court in India.",
            "The Kesavananda Bharati case (1973) established the Basic Structure Doctrine.",
            "The Emergency (1975-1977) was declared by Prime Minister Indira Gandhi.",
            "The 73rd and 74th Amendments (1993) gave constitutional status to Panchayati Raj and Municipalities.",
            "The Election Commission is an independent body.",
            "The CAG audits the government's finances.",
            "The UPSC conducts examinations for central government services.",
            "National Emergency can be declared on grounds of war, external aggression, or armed rebellion."
        ],
        "enriched_topics": [
            {
                "topic": "The Basic Structure Doctrine",
                "sub_topic": "Protecting the Core of the Constitution",
                "detailed_content": "The Basic Structure Doctrine is a judicial principle established in the Kesavananda Bharati case (1973). The Supreme Court held that while the Parliament has the power to amend the Constitution (Article 368), it cannot amend the 'basic structure' of the Constitution. The basic structure includes: supremacy of the Constitution, sovereignty, secularism, democracy, federalism, separation of powers, and judicial review. This doctrine ensures that the core values of the Constitution are protected from political manipulation. It is one of the most important contributions of the Indian judiciary to constitutional law. The doctrine has been used to strike down constitutional amendments that threatened the basic structure (e.g., the 24th and 25th Amendments).",
                "key_concepts": ["Basic Structure", "Kesavananda Bharati", "Article 368", "judicial review", "supremacy of the Constitution", "separation of powers"],
                "formulas": [],
                "examples": ["Kesavananda Bharati case (1973) - established the doctrine", "Supremacy of the Constitution = basic structure", "Secularism = basic structure"],
                "experiment": "Create a chart of the 'basic structure' elements of the Constitution and explain why each is important."
            }
        ]
    },
    {
        "id": 17,
        "title": "Elections",
        "definitions": {
            "Election": "A process of choosing representatives by voting.",
            "Election Commission": "An independent body that conducts free and fair elections in India.",
            "Chief Election Commissioner (CEC)": "The head of the Election Commission, appointed by the President.",
            "Lok Sabha": "The House of the People; the lower house of the Indian Parliament.",
            "Rajya Sabha": "The Council of States; the upper house of the Indian Parliament.",
            "Universal Adult Franchise": "The right to vote for all citizens above 18 years.",
            "Secret Ballot": "A voting system where the voter's choice is confidential.",
            "Electronic Voting Machine (EVM)": "A machine used for casting votes in elections.",
            "Model Code of Conduct": "A set of guidelines for political parties and candidates during elections.",
            "Free and Fair Election": "An election conducted without rigging, booth capturing, or malpractices."
        },
        "key_concepts": {
            "election_commission": "The Election Commission is an independent body that conducts free and fair elections; the CEC is appointed by the President and has security of tenure.",
            "lok_sabha": "The Lok Sabha has 543 elected members; members are elected for 5 years; the party with a majority forms the government.",
            "rajya_sabha": "The Rajya Sabha has 250 members (238 elected, 12 nominated by the President); members are elected by state legislatures for 6 years.",
            "voting": "Voting is done through EVMs; the voting age is 18 (61st Amendment, 1988); the vote is secret.",
            "process": "The election process includes: notification, nomination, scrutiny, campaigning, polling, counting, and declaration of results."
        },
        "notable_figures": [
            "Sukumar Sen - the first Chief Election Commissioner of India",
            "Dr. B.R. Ambedkar - championed Universal Adult Franchise",
            "Jawaharlal Nehru - first Prime Minister elected through general elections",
            "Mani Shankar Aiyar - Election Commissioner"
        ],
        "important_events": [
            "1951-1952 - First general elections in India",
            "1988 - 61st Amendment reduced voting age from 21 to 18",
            "1998 - EVMs first used in some constituencies",
            "2009 - EVMs used in all constituencies"
        ],
        "worked_examples": [
            "What is an Election? - A process of choosing representatives by voting.",
            "Who conducts elections in India? - The Election Commission.",
            "What is Universal Adult Franchise? - The right to vote for all citizens above 18 years.",
            "How many members are in the Lok Sabha? - 543 elected members."
        ],
        "exercises": [
            {"question": "What is an Election?", "answer": "A process of choosing representatives by voting."},
            {"question": "Who conducts elections in India? What is its role?", "answer": "The Election Commission conducts elections in India. Its role is to ensure free and fair elections."},
            {"question": "What is Universal Adult Franchise? When was the voting age reduced to 18?", "answer": "The right to vote for all citizens above 18 years. The voting age was reduced from 21 to 18 by the 61st Amendment (1988)."},
            {"question": "How many members are in the Lok Sabha? How are they elected?", "answer": "543 elected members; they are elected by the people for 5 years."},
            {"question": "How many members are in the Rajya Sabha? How are they elected?", "answer": "250 members (238 elected by state legislatures, 12 nominated by the President); members serve for 6 years."},
            {"question": "What is a Secret Ballot? Why is it important?", "answer": "A voting system where the voter's choice is confidential. It is important to protect the voter from intimidation."},
            {"question": "What is an EVM? When was it first used?", "answer": "An Electronic Voting Machine used for casting votes. It was first used in some constituencies in 1998 and in all constituencies in 2009."},
            {"question": "What is the Model Code of Conduct?", "answer": "A set of guidelines for political parties and candidates during elections to ensure free and fair elections."}
        ],
        "key_facts": [
            "The first general elections in India were held in 1951-1952.",
            "Sukumar Sen was the first Chief Election Commissioner of India.",
            "The Lok Sabha has 543 elected members.",
            "The Rajya Sabha has 250 members (238 elected, 12 nominated).",
            "The voting age was reduced from 21 to 18 by the 61st Amendment (1988).",
            "EVMs were used in all constituencies from 2009.",
            "The Election Commission is an independent body.",
            "India holds the largest democratic elections in the world."
        ],
        "enriched_topics": [
            {
                "topic": "The Election Process in India",
                "sub_topic": "How Free and Fair Elections are Conducted",
                "detailed_content": "The election process in India is conducted by the Election Commission, an independent body. The process includes: (1) Notification - the Election Commission announces the election schedule; (2) Nomination - candidates file their nominations; (3) Scrutiny - nominations are scrutinised and rejected if invalid; (4) Campaigning - candidates campaign within the Model Code of Conduct; (5) Polling - voters cast their votes using EVMs; (6) Counting - votes are counted; (7) Declaration - the results are declared. The Election Commission ensures free and fair elections by enforcing the Model Code of Conduct, preventing rigging and booth capturing, and using EVMs with VVPAT (Voter Verifiable Paper Audit Trail). India holds the largest democratic elections in the world, with over 900 million eligible voters.",
                "key_concepts": ["Election Commission", "Model Code of Conduct", "EVM", "VVPAT", "polling", "counting", "free and fair"],
                "formulas": [],
                "examples": ["EVM = Electronic Voting Machine", "VVPAT = Voter Verifiable Paper Audit Trail", "Model Code of Conduct = guidelines for parties"],
                "experiment": "Create a flowchart of the election process from notification to declaration of results."
            }
        ]
    },
    {
        "id": 18,
        "title": "The State Legislatures",
        "definitions": {
            "State Legislature": "The legislative body of a state in India; makes laws for the state.",
            "Vidhan Sabha": "The State Legislative Assembly; the lower house of the state legislature.",
            "Vidhan Parishad": "The State Legislative Council; the upper house of the state legislature (in some states).",
            "Governor": "The constitutional head of a state, appointed by the President.",
            "Chief Minister": "The head of the state government; leader of the majority party in the Vidhan Sabha.",
            "Council of Ministers": "The body of ministers headed by the Chief Minister; responsible to the Vidhan Sabha.",
            "MLA": "Member of the Legislative Assembly; elected by the people of a constituency.",
            "MLC": "Member of the Legislative Council; elected or nominated.",
            "Bicameral": "A legislature with two houses (Vidhan Sabha and Vidhan Parishad).",
            "Unicameral": "A legislature with one house (only Vidhan Sabha)."
        },
        "key_concepts": {
            "vidhan_sabha": "The Vidhan Sabha (Legislative Assembly) has 60-500 members; members are elected for 5 years; the party with a majority forms the state government.",
            "vidhan_parishad": "The Vidhan Parishad (Legislative Council) is the upper house; it is a permanent body (1/3 members retire every 2 years); only 6 states have it (Uttar Pradesh, Bihar, Maharashtra, Karnataka, Andhra Pradesh, Telangana).",
            "governor": "The Governor is the constitutional head of a state, appointed by the President for 5 years; he appoints the Chief Minister.",
            "chief_minister": "The Chief Minister is the head of the state government; he is the leader of the majority party in the Vidhan Sabha.",
            "law_making": "A bill can be introduced in the Vidhan Sabha; it becomes an Act when passed by both houses (if bicameral) and assented to by the Governor."
        },
        "notable_figures": [
            "Sardar Vallabhbhai Patel - integrated the princely states",
            "C. Rajagopalachari - first Governor-General of India",
            "Dr. Rajendra Prasad - first President of India",
            "Jyoti Basu - longest-serving Chief Minister of West Bengal"
        ],
        "important_events": [
            "1950 - Constitution came into force with provisions for State Legislatures",
            "1951-1952 - First state elections in India",
            "1956 - States Reorganisation Act (reorganisation of states on linguistic basis)",
            "2019 - Andhra Pradesh re-organised; Telangana has a Legislative Council"
        ],
        "worked_examples": [
            "What is a State Legislature? - The legislative body of a state in India; makes laws for the state.",
            "What is the Vidhan Sabha? - The State Legislative Assembly; the lower house of the state legislature.",
            "Who is the constitutional head of a state? - The Governor, appointed by the President.",
            "Who is the head of the state government? - The Chief Minister, leader of the majority party in the Vidhan Sabha."
        ],
        "exercises": [
            {"question": "What is a State Legislature? What are its two houses?", "answer": "The legislative body of a state in India. Its two houses are the Vidhan Sabha (Legislative Assembly) and the Vidhan Parishad (Legislative Council)."},
            {"question": "What is the Vidhan Sabha? How many members does it have?", "answer": "The State Legislative Assembly; the lower house. It has 60-500 members, elected for 5 years."},
            {"question": "What is the Vidhan Parishad? Which states have it?", "answer": "The State Legislative Council; the upper house. Only 6 states have it: Uttar Pradesh, Bihar, Maharashtra, Karnataka, Andhra Pradesh, and Telangana."},
            {"question": "Who is the constitutional head of a state? How is he appointed?", "answer": "The Governor. He is appointed by the President for 5 years."},
            {"question": "Who is the head of the state government? How is he chosen?", "answer": "The Chief Minister. He is the leader of the majority party in the Vidhan Sabha."},
            {"question": "What is the difference between a Bicameral and Unicameral legislature?", "answer": "Bicameral has two houses (Vidhan Sabha and Vidhan Parishad); Unicameral has one house (only Vidhan Sabha)."},
            {"question": "What is an MLA? What is an MLC?", "answer": "MLA = Member of the Legislative Assembly (elected by the people). MLC = Member of the Legislative Council (elected or nominated)."},
            {"question": "How does a bill become an Act in a state?", "answer": "A bill is introduced in the Vidhan Sabha; it is passed by both houses (if bicameral) and assented to by the Governor."}
        ],
        "key_facts": [
            "The Vidhan Sabha has 60-500 members.",
            "The Vidhan Parishad has 1/3 of the members of the Vidhan Sabha (not less than 40).",
            "Only 6 states have a Vidhan Parishad (Legislative Council).",
            "The Governor is appointed by the President for 5 years.",
            "The Chief Minister is the head of the state government.",
            "The Vidhan Sabha members are elected for 5 years.",
            "The Vidhan Parishad is a permanent body (1/3 members retire every 2 years).",
            "The States Reorganisation Act (1956) reorganised states on a linguistic basis."
        ],
        "enriched_topics": [
            {
                "topic": "State Legislature - Law Making Process",
                "sub_topic": "How Laws are Made in a State",
                "detailed_content": "The State Legislature makes laws for the state on subjects in the State List (e.g., police, public health, agriculture, land). The Vidhan Sabha (Legislative Assembly) is the primary law-making body. A bill can be introduced in the Vidhan Sabha (except money bills, which can only be introduced with the Governor's recommendation). The bill is discussed, debated, and voted on. If passed, it goes to the Vidhan Parishad (if the state has one). The Vidhan Parishad can suggest amendments or delay the bill (but not reject it permanently). Once both houses pass the bill, it is sent to the Governor for assent. The Governor can give assent, withhold assent, or return the bill for reconsideration. Once assented, the bill becomes an Act. The Chief Minister and Council of Ministers are responsible to the Vidhan Sabha and can be removed by a no-confidence motion.",
                "key_concepts": ["Vidhan Sabha", "Vidhan Parishad", "bill", "Act", "Governor", "money bill", "no-confidence motion"],
                "formulas": [],
                "examples": ["State List = police, public health, agriculture", "Money bill = only in Vidhan Sabha", "No-confidence motion = remove the government"],
                "experiment": "Create a flowchart of the law-making process in a state legislature."
            }
        ]
    }
]

# ============================================================
# BUILD COMPLETE JSON
# ============================================================

total_enriched = sum(len(ch.get("enriched_topics", [])) for ch in chapters)

metadata = {
    "board": "ICSE",
    "class": 9,
    "subject": "History & Civics",
    "textbook": "Morning Star Total History & Civics - 9 (ICSE)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(chapters),
    "description": "Exhaustive chapter-level content with definitions, key concepts, notable figures, important events, exercises, and enriched topics for ICSE Class 9 History & Civics RAG system",
    "enriched_topics_added": total_enriched,
    "enrichment_date": "2026-12-04"
}

dataset = {"metadata": metadata, "chapters": chapters}

complete_path = f"{OUT}/icse_class9_history_civics_complete.json"
with open(complete_path, "w", encoding="utf-8") as f:
    json.dump(dataset, f, ensure_ascii=False, indent=2)

# ============================================================
# BUILD RAG CSV
# ============================================================

rag_rows = []
for ch in chapters:
    for term, defn in ch["definitions"].items():
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "definition", "term": term, "content": defn,
            "key_concepts": "; ".join(ch["key_concepts"].values()),
            "enriched_topic": ch["enriched_topics"][0]["topic"] if ch["enriched_topics"] else ""
        })
    for cid, cdesc in ch["key_concepts"].items():
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "key_concept", "term": cid, "content": cdesc,
            "key_concepts": "", "enriched_topic": ""
        })
    for fig in ch["notable_figures"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "notable_figure", "term": "", "content": fig,
            "key_concepts": "", "enriched_topic": ""
        })
    for ev in ch["important_events"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "important_event", "term": "", "content": ev,
            "key_concepts": "", "enriched_topic": ""
        })
    for ex in ch["worked_examples"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "worked_example", "term": "", "content": ex,
            "key_concepts": "", "enriched_topic": ""
        })
    for q in ch["exercises"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "exercise", "term": q["question"], "content": q["answer"],
            "key_concepts": "", "enriched_topic": ""
        })
    for fact in ch["key_facts"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "key_fact", "term": "", "content": fact,
            "key_concepts": "", "enriched_topic": ""
        })

rag_path = f"{OUT}/icse_class9_history_civics_rag.csv"
with open(rag_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "type", "term", "content", "key_concepts", "enriched_topic"])
    w.writeheader()
    w.writerows(rag_rows)

# ============================================================
# BUILD ENRICHED RAG CSV
# ============================================================

enriched_rows = []
for ch in chapters:
    for et in ch["enriched_topics"]:
        enriched_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "topic": et["topic"], "sub_topic": et["sub_topic"],
            "detailed_content": et["detailed_content"],
            "key_concepts": "; ".join(et["key_concepts"]),
            "formulas": "; ".join(et["formulas"]),
            "examples": "; ".join(et["examples"]),
            "experiment": et["experiment"]
        })

enriched_path = f"{OUT}/icse_class9_history_civics_enriched_rag.csv"
with open(enriched_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

# ============================================================
# SUMMARY
# ============================================================

print(f"✓ Complete JSON: {complete_path} ({os.path.getsize(complete_path)} bytes)")
print(f"✓ RAG CSV: {rag_path} ({os.path.getsize(rag_path)} bytes, {len(rag_rows)} rows)")
print(f"✓ Enriched CSV: {enriched_path} ({os.path.getsize(enriched_path)} bytes, {len(enriched_rows)} rows)")
print(f"\nTotal chapters: {len(chapters)} (13 History + 5 Civics)")
print(f"Total enriched topics: {total_enriched}")
