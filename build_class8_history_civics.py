#!/usr/bin/env python3
"""Build comprehensive ICSE Class 8 History & Civics dataset matching existing format."""
import json, csv, os

BASE = "/opt/sandbox/workspace/icse-class6-datasets"
OUT = f"{BASE}/class8/history_civics"
os.makedirs(OUT, exist_ok=True)

chapters = [
    {
        "id": 1,
        "title": "The First War of Independence (1857)",
        "definitions": {
            "First War of Independence": "The 1857 uprising against the British, also called the Sepoy Mutiny or Indian Rebellion.",
            "Sepoy": "An Indian soldier serving in the army of the British East India Company.",
            "East India Company": "A British trading company that established political control over India.",
            "Doctrine of Lapse": "Lord Dalhousie's policy to annex Indian states without a natural male heir.",
            "Greased Cartridges": "Rifle cartridges rumored to be coated with cow and pig fat, offending Hindu and Muslim sepoys.",
            "Manifesto": "A public declaration of policies and intentions.",
            "Annexation": "The forcible acquisition of a state's territory by another state.",
            "Rebellion": "Open resistance or defiance of authority.",
            "Bahadur Shah Zafar": "The last Mughal emperor, declared leader of the 1857 rebellion.",
            "Rani of Jhansi": "Lakshmi Bai, who led the rebellion in Jhansi against British annexation."
        },
        "key_concepts": {
            "causes_1857": "Political (Doctrine of Lapse, annexations), economic (heavy taxation, destruction of handicrafts), social/religious (sati abolition, widow remarriage, interference with customs), and military (greased cartridges, discrimination).",
            "outbreak": "The rebellion began at Meerut on 10 May 1857 when sepoys refused to use the greased cartridges and were imprisoned.",
            "centers": "Major centers: Meerut, Delhi, Kanpur (Nana Sahib), Lucknow (Begum Hazrat Mahal), Jhansi (Rani Lakshmi Bai), Bihar (Kunwar Singh).",
            "failure_reasons": "Lack of unity, no central leadership, limited spread (mainly North and Central India), superior British weapons and organization.",
            "consequences": "End of East India Company rule; Government of India Act 1858; Queen's Proclamation; reorganization of the army."
        },
        "notable_figures": [
            "Mangal Pandey - sepoy at Barrackpore who attacked British officers on 29 March 1857",
            "Bahadur Shah Zafar - last Mughal emperor, symbolic leader of the rebellion",
            "Rani Lakshmi Bai of Jhansi - led the fight against British annexation",
            "Nana Sahib - led the rebellion at Kanpur",
            "Begum Hazrat Mahal - led the rebellion at Lucknow",
            "Kunwar Singh - old Rajput leader from Bihar who fought the British"
        ],
        "important_events": [
            "29 March 1857 - Mangal Pandey's revolt at Barrackpore",
            "10 May 1857 - The rebellion begins at Meerut",
            "1857 - Capture of Delhi; Bahadur Shah Zafar declared Emperor",
            "1858 - End of the rebellion; Government of India Act passed",
            "1 November 1858 - Queen Victoria's Proclamation announced"
        ],
        "worked_examples": [
            "What were the immediate causes of the 1857 rebellion? - The introduction of the greased Enfield rifle cartridges, which sepoys had to bite open, offended both Hindus (cow fat) and Muslims (pig fat).",
            "Name two leaders of the 1857 rebellion: Rani Lakshmi Bai of Jhansi and Nana Sahib of Kanpur.",
            "Why did the 1857 rebellion fail? - Lack of unity, no central leadership, limited geographic spread, and superior British military organization.",
            "What was the Doctrine of Lapse? - Lord Dalhousie's policy that if an Indian ruler died without a natural male heir, his kingdom would pass to the British."
        ],
        "exercises": [
            {"question": "What was the immediate cause of the 1857 rebellion?", "answer": "The introduction of the greased Enfield rifle cartridges, which offended Hindu and Muslim sepoys."},
            {"question": "Where did the 1857 rebellion begin?", "answer": "The rebellion began at Meerut on 10 May 1857."},
            {"question": "Who was Mangal Pandey?", "answer": "Mangal Pandey was a sepoy at Barrackpore who attacked British officers on 29 March 1857, sparking the rebellion."},
            {"question": "What was the Doctrine of Lapse?", "answer": "Lord Dalhousie's policy to annex Indian states that had no natural male heir."},
            {"question": "Name the centers of the 1857 rebellion.", "answer": "Meerut, Delhi, Kanpur, Lucknow, Jhansi, and Bihar."},
            {"question": "What were the consequences of the 1857 rebellion?", "answer": "End of East India Company rule, Government of India Act 1858, Queen's Proclamation, and reorganization of the army."},
            {"question": "Why did the 1857 rebellion fail?", "answer": "Lack of unity, no central leadership, limited spread, and superior British weapons and organization."},
            {"question": "Who was the Rani of Jhansi?", "answer": "Lakshmi Bai, the Rani of Jhansi, led the rebellion against British annexation of her kingdom."}
        ],
        "key_facts": [
            "The 1857 rebellion is also called the Sepoy Mutiny, Indian Rebellion, or First War of Independence.",
            "Mangal Pandey's revolt at Barrackpore on 29 March 1857 is considered the spark of the rebellion.",
            "Bahadur Shah Zafar, the last Mughal emperor, was exiled to Rangoon after the rebellion.",
            "The Government of India Act 1858 transferred power from the East India Company to the British Crown.",
            "Queen Victoria's Proclamation (1858) promised non-interference in religious matters and equal treatment.",
            "The British reorganized the army to prevent future rebellions, reducing the number of Indian soldiers."
        ],
        "enriched_topics": [
            {
                "topic": "Causes of the 1857 Rebellion",
                "sub_topic": "Political, Economic, Social, and Military Causes",
                "detailed_content": "The 1857 rebellion had multiple causes. Politically, the Doctrine of Lapse and aggressive annexations (Awadh, Satara, Jhansi) angered Indian rulers. Economically, heavy taxation and the destruction of Indian handicrafts impoverished the people. Socially and religiously, reforms like the abolition of sati and the Widow Remarriage Act (1856) were seen as interference in Indian customs. Militarily, the greased cartridges and discrimination against Indian sepoys were the immediate trigger. Religious conversions and the introduction of Western education also created resentment.",
                "key_concepts": ["Doctrine of Lapse", "annexation", "greased cartridges", "heavy taxation", "religious interference"],
                "formulas": [],
                "examples": ["Annexation of Awadh (1856) on grounds of misgovernance", "Jhansi annexed in 1854 after the death of its ruler"],
                "experiment": "Create a cause-and-effect chart showing how each type of cause contributed to the 1857 rebellion."
            }
        ]
    },
    {
        "id": 2,
        "title": "Formation of the Indian National Congress",
        "definitions": {
            "Indian National Congress (INC)": "Founded in 1885, the oldest political party in India, leading the freedom movement.",
            "A.O. Hume": "A retired British civil servant who founded the Indian National Congress.",
            "W.C. Bonnerjee": "The first president of the Indian National Congress (1885).",
            "Moderates": "Early Congress leaders who believed in petitions, prayers, and peaceful methods.",
            "Safdar Ali": "One of the early Indian leaders who supported the formation of INC.",
            "Sedition Committee": "A British committee to curb nationalist activities.",
            "Ilbert Bill": "A bill (1883) allowing Indian judges to try Europeans, which faced strong opposition.",
            "Nationalism": "Love and devotion to one's nation; a sense of national identity.",
            "Political Association": "An organization formed to promote political awareness and demand rights.",
            "British Raj": "The period of direct British rule over India (1858-1947)."
        },
        "key_concepts": {
            "formation": "The Indian National Congress was founded in December 1885 by A.O. Hume, with the support of Indian leaders. The first session was held at Gokuldas Tejpal Sanskrit College, Bombay.",
            "objectives": "To promote friendly relations among nationalist political workers, develop and consolidate the feeling of national unity, and formulate popular demands for presentation before the government.",
            "moderates_methods": "The Moderates used prayers, petitions, and protests. They believed in constitutional and peaceful methods to achieve reforms.",
            "early_demands": "Early demands included Indianization of civil services, reduction of military expenditure, and separate electorates for Indians.",
            "significance": "The INC provided a common platform for Indians to express their political grievances and united people across regions and communities."
        },
        "notable_figures": [
            "Allan Octavian Hume - retired British civil servant, founder of INC",
            "W.C. Bonnerjee - first president of INC (1885)",
            "Dadabhai Naoroji - 'Grand Old Man of India', early Congress leader and economist",
            "Dinshaw Wacha - early Congress president",
            "Surendranath Banerjee - founded the Indian National Association (1876)"
        ],
        "important_events": [
            "1876 - Indian National Association founded by Surendranath Banerjee",
            "1883 - Ilbert Bill introduced and faced opposition",
            "December 1885 - First session of INC at Bombay",
            "1886 - Second session of INC at Calcutta",
            "1887 - Third session of INC at Madras"
        ],
        "worked_examples": [
            "Who founded the Indian National Congress? - A.O. Hume, a retired British civil servant, founded the INC in 1885.",
            "Where and when was the first session of INC held? - The first session was held at Bombay in December 1885.",
            "Who was the first president of INC? - W.C. Bonnerjee was the first president of INC.",
            "What were the methods of the Moderates? - Prayers, petitions, and protests; they believed in constitutional and peaceful methods."
        ],
        "exercises": [
            {"question": "Who founded the Indian National Congress?", "answer": "A.O. Hume, a retired British civil servant, founded the Indian National Congress in 1885."},
            {"question": "Where was the first session of INC held?", "answer": "The first session of INC was held at Gokuldas Tejpal Sanskrit College, Bombay, in December 1885."},
            {"question": "Who was the first president of INC?", "answer": "W.C. Bonnerjee was the first president of the Indian National Congress."},
            {"question": "What were the objectives of INC?", "answer": "To promote friendly relations among political workers, develop national unity, and formulate popular demands."},
            {"question": "What were the methods of the Moderates?", "answer": "Prayers, petitions, and protests; they believed in constitutional and peaceful methods."},
            {"question": "Who was Dadabhai Naoroji?", "answer": "Dadabhai Naoroji, the 'Grand Old Man of India', was an early Congress leader and economist who wrote 'Poverty and Un-British Rule in India'."},
            {"question": "What was the Ilbert Bill?", "answer": "The Ilbert Bill (1883) allowed Indian judges to try Europeans, but faced strong opposition from the European community."},
            {"question": "Why was the INC formed?", "answer": "To provide a common platform for Indians to express political grievances and unite people across regions and communities."}
        ],
        "key_facts": [
            "The Indian National Congress was founded in December 1885.",
            "A.O. Hume, a retired British civil servant, is credited with founding the INC.",
            "W.C. Bonnerjee was the first president of INC.",
            "Dadabhai Naoroji was known as the 'Grand Old Man of India'.",
            "The INC provided a common platform for Indians across regions and communities.",
            "The early Congress leaders were called the Moderates."
        ],
        "enriched_topics": [
            {
                "topic": "The Moderates and Their Methods",
                "sub_topic": "Constitutional Agitation for Reforms",
                "detailed_content": "The Moderates were the early leaders of the Indian National Congress (1885-1905). They believed in constitutional and peaceful methods to achieve political reforms. Their methods included prayers, petitions, and protests. They sent delegations to England, published pamphlets, and used the press to spread awareness. Leaders like Dadabhai Naoroji, W.C. Bonnerjee, and Surendranath Banerjee were prominent Moderates. They demanded Indianization of civil services, reduction of military expenditure, and separation of the judiciary from the executive. Though criticized for being too温和, they laid the foundation for the freedom movement.",
                "key_concepts": ["Moderates", "constitutional methods", "petitions", "national unity", "political reforms"],
                "formulas": [],
                "examples": ["Dadabhai Naoroji's 'Drain Theory' - explaining how Britain drained India's wealth", "Surendranath Banerjee's Indian National Association (1876)"],
                "experiment": "Write a petition in the style of the Moderates demanding a specific reform."
            }
        ]
    },
    {
        "id": 3,
        "title": "The Extremists and the Swadeshi Movement",
        "definitions": {
            "Extremists": "Congress leaders (1905-1920) who believed in more aggressive methods like boycott and swaraj.",
            "Bal Gangadhar Tilak": "Leader of the Extremists; 'Lokmanya' Tilak; slogan 'Swaraj is my birthright'.",
            "Lala Lajpat Rai": "Extremist leader from Punjab; part of the Lal-Bal-Pal trio.",
            "Bipin Chandra Pal": "Extremist leader from Bengal; part of the Lal-Bal-Pal trio.",
            "Swadeshi": "The policy of using indigenous (Indian-made) goods and boycotting British products.",
            "Boycott": "Refusing to buy or use British goods as a form of protest.",
            "Swaraj": "Self-rule; independence from British rule.",
            "Partition of Bengal": "Lord Curzon's division of Bengal in 1905, which sparked the Swadeshi Movement.",
            "National Education": "Promotion of Indian-run educational institutions during the Swadeshi Movement.",
            "Lal-Bal-Pal": "The trio of Extremist leaders: Lala Lajpat Rai, Bal Gangadhar Tilak, and Bipin Chandra Pal."
        },
        "key_concepts": {
            "extremist_methods": "The Extremists believed in self-reliance, boycott of British goods, and passive resistance. They wanted swaraj (self-rule) as a goal.",
            "partition_bengal": "Lord Curzon partitioned Bengal in 1905, dividing it into East Bengal (Muslim majority) and West Bengal (Hindu majority), which was seen as a divide-and-rule policy.",
            "swadeshi_movement": "The Swadeshi Movement (1905-1908) promoted the use of Indian-made goods and boycott of British products, especially in Bengal.",
            "lal_bal_pal": "The trio of Extremist leaders (Lal-Bal-Pal) led the aggressive nationalist movement.",
            "consequences": "The Swadeshi Movement led to the growth of Indian industries, national education, and increased political awareness."
        },
        "notable_figures": [
            "Bal Gangadhar Tilak - 'Lokmanya' Tilak; slogan 'Swaraj is my birthright and I shall have it'",
            "Lala Lajpat Rai - Extremist leader from Punjab; 'Punjab Kesari'",
            "Bipin Chandra Pal - Extremist leader from Bengal",
            "Aurobindo Ghosh - philosopher and nationalist who supported the Swadeshi Movement",
            "Lord Curzon - Viceroy who partitioned Bengal in 1905"
        ],
        "important_events": [
            "1905 - Partition of Bengal by Lord Curzon",
            "1905-1908 - Swadeshi Movement in Bengal",
            "1906 - INC session at Calcutta under Dadabhai Naoroji",
            "1907 - Split of INC at Surat (Moderates vs Extremists)",
            "1911 - Annulment of the Partition of Bengal"
        ],
        "worked_examples": [
            "What was the Swadeshi Movement? - The Swadeshi Movement (1905-1908) promoted the use of Indian-made goods and boycott of British products, especially in Bengal.",
            "Who were the Extremist leaders? - Bal Gangadhar Tilak, Lala Lajpat Rai, and Bipin Chandra Pal (Lal-Bal-Pal trio).",
            "Why was Bengal partitioned in 1905? - Lord Curzon partitioned Bengal to divide Hindus and Muslims (divide and rule policy).",
            "What was Tilak's famous slogan? - 'Swaraj is my birthright and I shall have it.'"
        ],
        "exercises": [
            {"question": "What was the Swadeshi Movement?", "answer": "The Swadeshi Movement (1905-1908) promoted the use of Indian-made goods and boycott of British products."},
            {"question": "Who were the Extremist leaders?", "answer": "Bal Gangadhar Tilak, Lala Lajpat Rai, and Bipin Chandra Pal (Lal-Bal-Pal trio)."},
            {"question": "Why was Bengal partitioned in 1905?", "answer": "Lord Curzon partitioned Bengal to divide Hindus and Muslims (divide and rule policy)."},
            {"question": "What was Tilak's famous slogan?", "answer": "Swaraj is my birthright and I shall have it."},
            {"question": "What were the methods of the Extremists?", "answer": "Self-reliance, boycott of British goods, passive resistance, and the goal of swaraj."},
            {"question": "When was the Partition of Bengal annulled?", "answer": "The Partition of Bengal was annulled in 1911."},
            {"question": "What was the Surat Split (1907)?", "answer": "The INC split at Surat in 1907 into Moderates and Extremists due to differences in methods and goals."},
            {"question": "What was the impact of the Swadeshi Movement?", "answer": "Growth of Indian industries, national education, and increased political awareness among Indians."}
        ],
        "key_facts": [
            "The Partition of Bengal (1905) was a turning point in the freedom movement.",
            "Tilak's slogan 'Swaraj is my birthright' inspired millions of Indians.",
            "The Lal-Bal-Pal trio led the Extremist movement.",
            "The Swadeshi Movement led to the growth of Indian industries like textiles and soap.",
            "The Surat Split (1907) divided the INC into Moderates and Extremists.",
            "The Partition of Bengal was annulled in 1911 due to the Swadeshi Movement."
        ],
        "enriched_topics": [
            {
                "topic": "The Swadeshi Movement and Its Impact",
                "sub_topic": "Boycott, National Education, and Indigenous Industries",
                "detailed_content": "The Swadeshi Movement (1905-1908) was a major turning point in India's freedom struggle. It began as a protest against the Partition of Bengal and evolved into a mass movement. The movement promoted the use of Indian-made goods (swadeshi) and boycott of British products. It led to the establishment of national schools and colleges, the growth of Indian industries (textiles, soap, matches), and the revival of Indian crafts. The movement also saw the rise of revolutionary activities and the participation of students and women. Though the Partition was annulled in 1911, the Swadeshi Movement left a lasting impact on India's political consciousness.",
                "key_concepts": ["swadeshi", "boycott", "national education", "indigenous industries", "mass movement"],
                "formulas": [],
                "examples": ["Establishment of National Council of Education (1906) in Bengal", "Growth of Swadeshi textile mills in Bombay and Ahmedabad"],
                "experiment": "Design a poster promoting swadeshi (Indian-made) goods in the style of the 1905 movement."
            }
        ]
    },
    {
        "id": 4,
        "title": "Lord Curzon and the Partition of Bengal",
        "definitions": {
            "Lord Curzon": "Viceroy of India (1899-1905) who partitioned Bengal in 1905.",
            "Partition of Bengal": "The division of Bengal into East Bengal (Dhaka) and West Bengal (Calcutta) in 1905.",
            "Divide and Rule": "A British policy of dividing Indians along religious and communal lines to weaken the nationalist movement.",
            "Dhaka": "The capital of East Bengal after the 1905 partition.",
            "Calcutta": "The capital of West Bengal and the political center of India at the time.",
            "Viceroy": "The representative of the British Crown in India.",
            "Administrative Reasons": "The official justification given by Curzon for partitioning Bengal (large size, administrative efficiency).",
            "Nationalist Opposition": "The strong resistance from Indians to the Partition of Bengal.",
            "East Bengal": "The new province created in 1905 with Dhaka as its capital (Muslim majority).",
            "West Bengal": "The remaining part of Bengal with Calcutta as its capital (Hindu majority)."
        },
        "key_concepts": {
            "curzon_policy": "Lord Curzon pursued a policy of divide and rule, partitioning Bengal to weaken the growing nationalist movement in Bengal.",
            "official_reason": "Curzon claimed the partition was for administrative efficiency as Bengal was too large to govern effectively.",
            "real_reason": "The real reason was to divide Hindus and Muslims and weaken the nationalist movement (divide and rule).",
            "opposition": "The partition faced strong opposition from Indians, leading to the Swadeshi Movement and mass protests.",
            "annulment": "Due to sustained protest, the partition was annulled in 1911, and the capital was shifted from Calcutta to Delhi."
        },
        "notable_figures": [
            "Lord Curzon - Viceroy who partitioned Bengal in 1905",
            "Dadabhai Naoroji - INC president (1906) who condemned the partition",
            "Bal Gangadhar Tilak - Extremist leader who supported the Swadeshi Movement",
            "Bipin Chandra Pal - leader of the Swadeshi Movement in Bengal",
            "Aurobindo Ghosh - philosopher and nationalist who supported the movement"
        ],
        "important_events": [
            "1899 - Lord Curzon becomes Viceroy of India",
            "16 October 1905 - Partition of Bengal implemented",
            "1905-1908 - Swadeshi Movement against the partition",
            "1906 - INC session at Calcutta under Dadabhai Naoroji",
            "1911 - Partition of Bengal annulled; capital shifted to Delhi"
        ],
        "worked_examples": [
            "Why did Lord Curzon partition Bengal? - Officially for administrative efficiency, but the real reason was to divide Hindus and Muslims (divide and rule).",
            "When was the Partition of Bengal annulled? - The partition was annulled in 1911.",
            "What was the impact of the Partition of Bengal? - It sparked the Swadeshi Movement and increased political awareness among Indians.",
            "What was the 'Divide and Rule' policy? - A British policy of dividing Indians along religious and communal lines to weaken the nationalist movement."
        ],
        "exercises": [
            {"question": "Who was Lord Curzon?", "answer": "Lord Curzon was the Viceroy of India (1899-1905) who partitioned Bengal in 1905."},
            {"question": "When was the Partition of Bengal implemented?", "answer": "The Partition of Bengal was implemented on 16 October 1905."},
            {"question": "What was the official reason for the partition?", "answer": "The official reason was administrative efficiency as Bengal was too large to govern effectively."},
            {"question": "What was the real reason for the partition?", "answer": "The real reason was to divide Hindus and Muslims and weaken the nationalist movement (divide and rule)."},
            {"question": "When was the Partition of Bengal annulled?", "answer": "The partition was annulled in 1911 due to sustained protest."},
            {"question": "What was the impact of the partition?", "answer": "It sparked the Swadeshi Movement and increased political awareness among Indians."},
            {"question": "What was the 'Divide and Rule' policy?", "answer": "A British policy of dividing Indians along religious and communal lines to weaken the nationalist movement."},
            {"question": "What happened to the capital after the annulment?", "answer": "After the annulment, the capital was shifted from Calcutta to Delhi in 1911."}
        ],
        "key_facts": [
            "Lord Curzon was Viceroy of India from 1899 to 1905.",
            "The Partition of Bengal was implemented on 16 October 1905.",
            "The official reason was administrative efficiency, but the real reason was divide and rule.",
            "The partition sparked the Swadeshi Movement (1905-1908).",
            "The partition was annulled in 1911 due to sustained protest.",
            "After the annulment, the capital was shifted from Calcutta to Delhi."
        ],
        "enriched_topics": [
            {
                "topic": "The Divide and Rule Policy",
                "sub_topic": "British Strategy to Weaken Nationalism",
                "detailed_content": "The 'Divide and Rule' policy was a British strategy to weaken the growing nationalist movement by dividing Indians along religious, communal, and regional lines. The Partition of Bengal (1905) was a classic example: it divided the province into East Bengal (Muslim majority) and West Bengal (Hindu majority). The British hoped this would create communal tension and weaken the nationalist movement. However, the partition backfired and united Indians in the Swadeshi Movement. The policy continued with the Morley-Minto Reforms (1909), which introduced separate electorates for Muslims, further dividing the communities.",
                "key_concepts": ["divide and rule", "communal division", "separate electorates", "nationalist unity", "Swadeshi Movement"],
                "formulas": [],
                "examples": ["Morley-Minto Reforms (1909) - introduced separate electorates for Muslims", "Partition of Bengal (1905) - divided Hindus and Muslims"],
                "experiment": "Analyze how the 'Divide and Rule' policy affected Indian unity and how Indians responded."
            }
        ]
    }
,
    {
        "id": 5,
        "title": "Mahatma Gandhi and the National Movement",
        "definitions": {
            "Mahatma Gandhi": "The 'Father of the Nation' who led India's freedom movement using non-violence (ahimsa) and truth (satya).",
            "Ahimsa": "Non-violence; the principle of not harming any living being.",
            "Satyagraha": "Truth-force or soul-force; Gandhi's method of non-violent resistance.",
            "Non-Cooperation Movement": "A movement (1920-1922) launched by Gandhi to boycott British institutions and goods.",
            "Civil Disobedience Movement": "A movement (1930-1934) involving the breaking of unjust laws, started with the Dandi March.",
            "Quit India Movement": "A movement (1942) demanding immediate British withdrawal from India.",
            "Dandi March": "Gandhi's 240-mile march to the sea (1930) to make salt, defying the British salt tax.",
            "Salt Law": "A British law that gave the government a monopoly on salt production and taxation.",
            "Khadi": "Hand-spun and hand-woven cloth, promoted by Gandhi as a symbol of self-reliance.",
            "Charkha": "A spinning wheel used to make khadi; a symbol of the freedom movement."
        },
        "key_concepts": {
            "gandhi_methods": "Gandhi used non-violence (ahimsa) and truth (satyagraha) as weapons against British rule. He believed in peaceful resistance and self-reliance.",
            "non_cooperation": "The Non-Cooperation Movement (1920-1922) asked Indians to boycott British schools, courts, and goods, and to resign from government jobs.",
            "dandi_march": "The Dandi March (1930) was a 240-mile march to the sea to make salt, defying the British salt tax. It started the Civil Disobedience Movement.",
            "quit_india": "The Quit India Movement (1942) was launched with the slogan 'Do or Die', demanding immediate British withdrawal from India.",
            "khadi_movement": "Gandhi promoted khadi (hand-spun cloth) and the charkha as symbols of self-reliance and resistance to British textiles."
        },
        "notable_figures": [
            "Mahatma Gandhi - 'Father of the Nation'; leader of the freedom movement using non-violence",
            "Jawaharlal Nehru - Gandhi's close associate; first Prime Minister of India",
            "Sardar Vallabhbhai Patel - 'Iron Man of India'; organizer of the freedom movement",
            "Subhas Chandra Bose - leader of the Indian National Army (INA); 'Netaji'",
            "Sarojini Naidu - poet and freedom fighter; 'Nightingale of India'"
        ],
        "important_events": [
            "1915 - Gandhi returns to India from South Africa",
            "1917 - Champaran Satyagraha (Gandhi's first satyagraha in India)",
            "1919 - Jallianwala Bagh Massacre; Gandhi launches non-cooperation",
            "1920-1922 - Non-Cooperation Movement",
            "1930 - Dandi March; Civil Disobedience Movement begins",
            "1942 - Quit India Movement launched"
        ],
        "worked_examples": [
            "What is Satyagraha? - Satyagraha is Gandhi's method of non-violent resistance based on truth and soul-force.",
            "What was the Dandi March? - The Dandi March (1930) was a 240-mile march to the sea to make salt, defying the British salt tax.",
            "What was the Quit India Movement? - The Quit India Movement (1942) demanded immediate British withdrawal from India with the slogan 'Do or Die'.",
            "Why did Gandhi promote khadi? - Khadi (hand-spun cloth) was a symbol of self-reliance and resistance to British textiles."
        ],
        "exercises": [
            {"question": "What is Satyagraha?", "answer": "Satyagraha is Gandhi's method of non-violent resistance based on truth and soul-force."},
            {"question": "What was the Dandi March?", "answer": "The Dandi March (1930) was a 240-mile march to the sea to make salt, defying the British salt tax."},
            {"question": "What was the Quit India Movement?", "answer": "The Quit India Movement (1942) demanded immediate British withdrawal from India with the slogan 'Do or Die'."},
            {"question": "Why did Gandhi promote khadi?", "answer": "Khadi (hand-spun cloth) was a symbol of self-reliance and resistance to British textiles."},
            {"question": "What was the Non-Cooperation Movement?", "answer": "The Non-Cooperation Movement (1920-1922) asked Indians to boycott British schools, courts, and goods."},
            {"question": "What is Ahimsa?", "answer": "Ahimsa is non-violence; the principle of not harming any living being."},
            {"question": "When did Gandhi return to India?", "answer": "Gandhi returned to India from South Africa in 1915."},
            {"question": "What was the Jallianwala Bagh Massacre?", "answer": "On 13 April 1919, British troops fired on a peaceful gathering at Jallianwala Bagh, Amritsar, killing hundreds."}
        ],
        "key_facts": [
            "Gandhi returned to India from South Africa in 1915.",
            "The Champaran Satyagraha (1917) was Gandhi's first satyagraha in India.",
            "The Jallianwala Bagh Massacre (1919) was a turning point in the freedom movement.",
            "The Dandi March (1930) was 240 miles long.",
            "The Quit India Movement (1942) was launched with the slogan 'Do or Die'.",
            "Gandhi is known as the 'Father of the Nation' in India."
        ],
        "enriched_topics": [
            {
                "topic": "Gandhi's Philosophy of Non-Violence",
                "sub_topic": "Ahimsa, Satyagraha, and Truth",
                "detailed_content": "Mahatma Gandhi's philosophy was based on three core principles: Ahimsa (non-violence), Satyagraha (truth-force), and Satya (truth). He believed that non-violence was the strongest weapon against oppression. Satyagraha meant resisting injustice through peaceful means, without hatred or violence. Gandhi developed this philosophy in South Africa and applied it in India. His movements - Non-Cooperation, Civil Disobedience, and Quit India - were all based on non-violent resistance. He also promoted self-reliance through khadi and the charkha. Gandhi's philosophy influenced freedom movements worldwide, including those led by Martin Luther King Jr. and Nelson Mandela.",
                "key_concepts": ["ahimsa", "satyagraha", "truth", "non-violent resistance", "self-reliance"],
                "formulas": [],
                "examples": ["Champaran Satyagraha (1917) - Gandhi's first satyagraha in India", "Dandi March (1930) - non-violent defiance of the salt law"],
                "experiment": "Write an essay on how Gandhi's philosophy of non-violence influenced freedom movements worldwide."
            }
        ]
    },
    {
        "id": 6,
        "title": "The Government of India Act 1935 and Provincial Autonomy",
        "definitions": {
            "Government of India Act 1935": "A major British law that introduced provincial autonomy and a federal structure in India.",
            "Provincial Autonomy": "The system where provinces had their own elected governments with significant powers.",
            "Federal Structure": "A system of government where power is divided between a central authority and constituent units (provinces).",
            "Dyarchy": "A system of dual government introduced in provinces by the 1919 Act (transferred and reserved subjects).",
            "Reserved Subjects": "Subjects like defense, foreign affairs, and finance that remained under British control.",
            "Transferred Subjects": "Subjects like education, health, and agriculture that were given to Indian ministers.",
            "All-India Federation": "A proposed federation of British Indian provinces and princely states under the 1935 Act.",
            "Governor's Special Powers": "The powers of the Governor to override the elected government in certain circumstances.",
            "Legislative Assembly": "The elected body that made laws for the provinces under the 1935 Act.",
            "Council of State": "The upper house of the federal legislature under the 1935 Act."
        },
        "key_concepts": {
            "provisions": "The Government of India Act 1935 introduced provincial autonomy, a federal structure, and a bicameral legislature at the center.",
            "provincial_autonomy": "Provinces were given their own elected governments with significant powers over transferred subjects.",
            "federal_structure": "The Act proposed an All-India Federation of British Indian provinces and princely states, but it never came into being.",
            "reserved_transferred": "Subjects were divided into reserved (under British control) and transferred (under Indian ministers).",
            "impact": "The Act was the basis for the Indian Constitution (1950) and introduced democratic principles to India."
        },
        "notable_figures": [
            "Lord Linlithgow - Viceroy during the implementation of the 1935 Act",
            "Rajendra Prasad - leader who became the first President of India",
            "Jawaharlal Nehru - Congress leader who criticized the 1935 Act",
            "B.R. Ambedkar - leader who contributed to the drafting of the Indian Constitution",
            "Sir Tej Bahadur Sapru - liberal leader who supported constitutional reforms"
        ],
        "important_events": [
            "1919 - Government of India Act 1919 (Montagu-Chelmsford Reforms)",
            "1930-1932 - Round Table Conferences in London",
            "1935 - Government of India Act 1935 passed",
            "1937 - Provincial elections held; Congress formed governments in 7 provinces",
            "1939 - Congress ministries resigned in protest of India's involvement in WWII"
        ],
        "worked_examples": [
            "What was the Government of India Act 1935? - A major British law that introduced provincial autonomy and a federal structure in India.",
            "What was provincial autonomy? - The system where provinces had their own elected governments with significant powers.",
            "What were reserved and transferred subjects? - Reserved subjects (defense, foreign affairs) remained under British control; transferred subjects (education, health) were given to Indian ministers.",
            "What was the impact of the 1935 Act? - It was the basis for the Indian Constitution (1950) and introduced democratic principles to India."
        ],
        "exercises": [
            {"question": "What was the Government of India Act 1935?", "answer": "A major British law that introduced provincial autonomy and a federal structure in India."},
            {"question": "What was provincial autonomy?", "answer": "The system where provinces had their own elected governments with significant powers."},
            {"question": "What were reserved and transferred subjects?", "answer": "Reserved subjects (defense, foreign affairs) remained under British control; transferred subjects (education, health) were given to Indian ministers."},
            {"question": "What was the impact of the 1935 Act?", "answer": "It was the basis for the Indian Constitution (1950) and introduced democratic principles to India."},
            {"question": "When were the provincial elections held under the 1935 Act?", "answer": "The provincial elections were held in 1937; the Congress formed governments in 7 provinces."},
            {"question": "Why did Congress ministries resign in 1939?", "answer": "Congress ministries resigned in 1939 in protest of India's involvement in World War II without consultation."},
            {"question": "What was dyarchy?", "answer": "A system of dual government introduced in provinces by the 1919 Act, dividing subjects into transferred and reserved."},
            {"question": "What was the All-India Federation?", "answer": "A proposed federation of British Indian provinces and princely states under the 1935 Act, which never came into being."}
        ],
        "key_facts": [
            "The Government of India Act 1935 was the longest act passed by the British Parliament.",
            "The Act introduced provincial autonomy and a federal structure.",
            "The 1935 Act was the basis for the Indian Constitution (1950).",
            "The Congress formed governments in 7 provinces after the 1937 elections.",
            "The All-India Federation never came into being because princely states did not join.",
            "The Act divided subjects into reserved and transferred categories."
        ],
        "enriched_topics": [
            {
                "topic": "Provincial Autonomy and Its Impact",
                "sub_topic": "Democratic Principles and Indian Self-Governance",
                "detailed_content": "The Government of India Act 1935 introduced provincial autonomy, giving provinces their own elected governments with significant powers. This was a major step towards self-governance. The Act divided subjects into reserved (under British control) and transferred (under Indian ministers). In 1937, provincial elections were held, and the Congress formed governments in 7 provinces. The Congress ministries introduced important reforms in education, agriculture, and labor. However, the ministries resigned in 1939 in protest of India's involvement in World War II without consultation. The Act was criticized for its complex structure and the Governor's special powers, but it introduced democratic principles that became the basis for the Indian Constitution.",
                "key_concepts": ["provincial autonomy", "elected government", "democratic principles", "self-governance", "Congress ministries"],
                "formulas": [],
                "examples": ["1937 elections - Congress formed governments in 7 provinces", "Congress ministries introduced reforms in education and agriculture"],
                "experiment": "Compare the provincial autonomy under the 1935 Act with the federal structure of the Indian Constitution."
            }
        ]
    },
    {
        "id": 7,
        "title": "The Indian Independence Act 1947 and Partition",
        "definitions": {
            "Indian Independence Act 1947": "The British law that granted independence to India and Pakistan on 15 August 1947.",
            "Partition": "The division of British India into two independent dominions: India and Pakistan.",
            "Mountbatten Plan": "The plan proposed by Lord Mountbatten for the partition of India and transfer of power.",
            "Radcliffe Line": "The boundary line drawn by Sir Cyril Radcliffe dividing India and Pakistan.",
            "Dominion": "A self-governing territory under the British Crown; India and Pakistan became dominions in 1947.",
            "Lord Mountbatten": "The last Viceroy of India who oversaw the transfer of power and partition.",
            "Sir Cyril Radcliffe": "A British lawyer who drew the boundary line between India and Pakistan.",
            "Communal Violence": "Violence between Hindus and Muslims during the partition.",
            "Refugees": "People who fled their homes during the partition, crossing the new borders.",
            "Transfer of Power": "The handover of authority from the British to the Indian and Pakistani governments."
        },
        "key_concepts": {
            "independence_act": "The Indian Independence Act 1947 granted independence to India and Pakistan on 15 August 1947, ending British rule.",
            "partition": "British India was divided into two independent dominions: India (Hindu majority) and Pakistan (Muslim majority).",
            "mountbatten_plan": "Lord Mountbatten proposed the plan for partition and transfer of power in June 1947.",
            "radcliffe_line": "Sir Cyril Radcliffe drew the boundary line between India and Pakistan in just 5 weeks.",
            "consequences": "The partition led to communal violence, mass migration, and the displacement of millions of people."
        },
        "notable_figures": [
            "Lord Mountbatten - last Viceroy of India; oversaw the transfer of power and partition",
            "Sir Cyril Radcliffe - British lawyer who drew the boundary line between India and Pakistan",
            "Jawaharlal Nehru - first Prime Minister of India",
            "Muhammad Ali Jinnah - leader of the Muslim League; first Governor-General of Pakistan",
            "Mahatma Gandhi - opposed the partition and worked for Hindu-Muslim unity"
        ],
        "important_events": [
            "February 1947 - Attlee announces British withdrawal from India",
            "3 June 1947 - Mountbatten Plan announced",
            "15 August 1947 - India and Pakistan gain independence",
            "17 August 1947 - Radcliffe Line announced",
            "1947-1948 - Communal violence and mass migration during partition"
        ],
        "worked_examples": [
            "What was the Indian Independence Act 1947? - The British law that granted independence to India and Pakistan on 15 August 1947.",
            "What was the Partition? - The division of British India into two independent dominions: India and Pakistan.",
            "Who drew the Radcliffe Line? - Sir Cyril Radcliffe, a British lawyer, drew the boundary line between India and Pakistan.",
            "What were the consequences of the partition? - Communal violence, mass migration, and the displacement of millions of people."
        ],
        "exercises": [
            {"question": "What was the Indian Independence Act 1947?", "answer": "The British law that granted independence to India and Pakistan on 15 August 1947."},
            {"question": "What was the Partition?", "answer": "The division of British India into two independent dominions: India and Pakistan."},
            {"question": "Who drew the Radcliffe Line?", "answer": "Sir Cyril Radcliffe, a British lawyer, drew the boundary line between India and Pakistan."},
            {"question": "What were the consequences of the partition?", "answer": "Communal violence, mass migration, and the displacement of millions of people."},
            {"question": "Who was Lord Mountbatten?", "answer": "Lord Mountbatten was the last Viceroy of India who oversaw the transfer of power and partition."},
            {"question": "When did India gain independence?", "answer": "India gained independence on 15 August 1947."},
            {"question": "What was the Mountbatten Plan?", "answer": "The plan proposed by Lord Mountbatten in June 1947 for the partition of India and transfer of power."},
            {"question": "Who was Muhammad Ali Jinnah?", "answer": "Muhammad Ali Jinnah was the leader of the Muslim League and the first Governor-General of Pakistan."}
        ],
        "key_facts": [
            "India and Pakistan gained independence on 15 August 1947.",
            "The Indian Independence Act 1947 was passed by the British Parliament.",
            "Lord Mountbatten was the last Viceroy of India.",
            "Sir Cyril Radcliffe drew the boundary line in just 5 weeks.",
            "The partition led to the displacement of about 15 million people.",
            "Jawaharlal Nehru became the first Prime Minister of India."
        ],
        "enriched_topics": [
            {
                "topic": "The Human Cost of Partition",
                "sub_topic": "Communal Violence, Migration, and Refugees",
                "detailed_content": "The partition of India in 1947 was one of the largest mass migrations in human history. About 15 million people crossed the new borders - Hindus and Sikhs moving to India, and Muslims moving to Pakistan. The partition was accompanied by horrific communal violence, with estimates of 200,000 to 2 million deaths. Women were particularly vulnerable, with thousands abducted and assaulted. The refugee crisis overwhelmed both new nations, and the process of rehabilitation took years. The trauma of partition left a lasting impact on the subcontinent, shaping India-Pakistan relations for decades. Despite the violence, many individuals risked their lives to save people of other communities, showing the best of human nature in the worst of times.",
                "key_concepts": ["partition", "communal violence", "mass migration", "refugees", "rehabilitation"],
                "formulas": [],
                "examples": ["15 million people displaced during partition", "200,000 to 2 million deaths estimated"],
                "experiment": "Research and write about the personal stories of partition refugees and their experiences."
            }
        ]
    },
    {
        "id": 8,
        "title": "The Making of the Indian Constitution",
        "definitions": {
            "Constitution": "The supreme law of a country that defines the structure, powers, and functions of government.",
            "Constituent Assembly": "The body elected to draft the Constitution of India (1946-1949).",
            "Dr. Rajendra Prasad": "The President of the Constituent Assembly.",
            "Dr. B.R. Ambedkar": "The Chairman of the Drafting Committee of the Constitution.",
            "Preamble": "The introductory statement of the Constitution that states its guiding principles.",
            "Fundamental Rights": "The basic rights guaranteed to all citizens by the Constitution.",
            "Directive Principles": "Guidelines for the government to establish a just society (non-justiciable).",
            "Fundamental Duties": "The duties of citizens towards the nation (added by the 42nd Amendment, 1976).",
            "Sovereign": "The country is independent and has supreme authority over its territory.",
            "Republic": "A country where the head of state is elected, not hereditary."
        },
        "key_concepts": {
            "constituent_assembly": "The Constituent Assembly was elected in 1946 and drafted the Constitution over 2 years, 11 months, and 18 days.",
            "ambedkar_committee": "Dr. B.R. Ambedkar chaired the Drafting Committee and is known as the 'Father of the Indian Constitution'.",
            "preamble": "The Preamble declares India as a Sovereign, Socialist, Secular, Democratic Republic.",
            "fundamental_rights": "The Constitution guarantees 6 Fundamental Rights to all citizens (Right to Equality, Freedom, etc.).",
            "directive_principles": "The Directive Principles of State Policy guide the government to establish a just society."
        },
        "notable_figures": [
            "Dr. Rajendra Prasad - President of the Constituent Assembly; first President of India",
            "Dr. B.R. Ambedkar - Chairman of the Drafting Committee; 'Father of the Indian Constitution'",
            "Jawaharlal Nehru - moved the 'Objectives Resolution' in the Constituent Assembly",
            "Sardar Vallabhbhai Patel - integrated the princely states into India",
            "H.C. Mookherjee - Vice-Chairman of the Constituent Assembly"
        ],
        "important_events": [
            "1946 - Constituent Assembly elected",
            "December 1946 - First meeting of the Constituent Assembly",
            "January 1947 - Objectives Resolution moved by Nehru",
            "November 1949 - Constitution adopted by the Constituent Assembly",
            "26 January 1950 - Constitution came into effect; Republic Day"
        ],
        "worked_examples": [
            "What is the Constitution? - The supreme law of a country that defines the structure, powers, and functions of government.",
            "Who chaired the Drafting Committee? - Dr. B.R. Ambedkar chaired the Drafting Committee and is known as the 'Father of the Indian Constitution'.",
            "What does the Preamble declare? - The Preamble declares India as a Sovereign, Socialist, Secular, Democratic Republic.",
            "When did the Constitution come into effect? - The Constitution came into effect on 26 January 1950 (Republic Day)."
        ],
        "exercises": [
            {"question": "What is the Constitution?", "answer": "The supreme law of a country that defines the structure, powers, and functions of government."},
            {"question": "Who chaired the Drafting Committee?", "answer": "Dr. B.R. Ambedkar chaired the Drafting Committee and is known as the 'Father of the Indian Constitution'."},
            {"question": "What does the Preamble declare?", "answer": "The Preamble declares India as a Sovereign, Socialist, Secular, Democratic Republic."},
            {"question": "When did the Constitution come into effect?", "answer": "The Constitution came into effect on 26 January 1950 (Republic Day)."},
            {"question": "What are Fundamental Rights?", "answer": "The basic rights guaranteed to all citizens by the Constitution (Right to Equality, Freedom, etc.)."},
            {"question": "What are Directive Principles?", "answer": "Guidelines for the government to establish a just society (non-justiciable)."},
            {"question": "How long did it take to draft the Constitution?", "answer": "The Constitution was drafted over 2 years, 11 months, and 18 days."},
            {"question": "Who was the President of the Constituent Assembly?", "answer": "Dr. Rajendra Prasad was the President of the Constituent Assembly."}
        ],
        "key_facts": [
            "The Constitution was drafted over 2 years, 11 months, and 18 days.",
            "Dr. B.R. Ambedkar is known as the 'Father of the Indian Constitution'.",
            "The Constitution came into effect on 26 January 1950 (Republic Day).",
            "The Preamble declares India as a Sovereign, Socialist, Secular, Democratic Republic.",
            "The Constitution guarantees 6 Fundamental Rights to all citizens.",
            "Dr. Rajendra Prasad was the first President of India."
        ],
        "enriched_topics": [
            {
                "topic": "The Preamble and Its Significance",
                "sub_topic": "Sovereign, Socialist, Secular, Democratic, Republic",
                "detailed_content": "The Preamble is the introductory statement of the Indian Constitution that states its guiding principles. It declares India as a Sovereign, Socialist, Secular, Democratic Republic. 'Sovereign' means India is independent and has supreme authority. 'Socialist' (added by 42nd Amendment, 1976) means the government works towards economic equality. 'Secular' (added by 42nd Amendment, 1976) means the state treats all religions equally. 'Democratic' means the government is elected by the people. 'Republic' means the head of state is elected, not hereditary. The Preamble is often called the 'identity card' of the Constitution and reflects the ideals of the freedom struggle.",
                "key_concepts": ["preamble", "sovereign", "socialist", "secular", "democratic", "republic"],
                "formulas": [],
                "examples": ["Sovereign - India is independent and has supreme authority", "Secular - the state treats all religions equally"],
                "experiment": "Write an essay on the significance of the Preamble in the Indian Constitution."
            }
        ]
    }
]

metadata = {
    "board": "ICSE",
    "class": 8,
    "subject": "History & Civics",
    "textbook": "Morning Star History & Civics - 8 (Indian National Movement & Civics)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(chapters),
    "description": "Exhaustive chapter-level content with definitions, key concepts, notable figures, important events, exercises, and enriched topics for ICSE Class 8 History & Civics RAG system",
    "enriched_topics_added": len(chapters),
    "enrichment_date": "2026-12-03"
}

dataset = {"metadata": metadata, "chapters": chapters}

complete_path = f"{OUT}/icse_class8_history_civics_complete.json"
with open(complete_path, "w", encoding="utf-8") as f:
    json.dump(dataset, f, ensure_ascii=False, indent=2)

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

rag_path = f"{OUT}/icse_class8_history_civics_rag.csv"
with open(rag_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "type", "term", "content", "key_concepts", "enriched_topic"])
    w.writeheader()
    w.writerows(rag_rows)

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

enriched_path = f"{OUT}/icse_class8_history_civics_enriched_rag.csv"
with open(enriched_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

print(f"✓ Complete JSON: {complete_path} ({os.path.getsize(complete_path)} bytes)")
print(f"✓ RAG CSV: {rag_path} ({os.path.getsize(rag_path)} bytes, {len(rag_rows)} rows)")
print(f"✓ Enriched CSV: {enriched_path} ({os.path.getsize(enriched_path)} bytes, {len(enriched_rows)} rows)")
print(f"✓ Total chapters: {len(chapters)}")
