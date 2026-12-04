#!/usr/bin/env python3
"""
ICSE Class 9 General Knowledge Dataset Generator
Builds complete JSON + rag.csv + enriched_rag.csv files
Matches the format of existing Class 6/7/8/9 datasets.

ICSE Class 9 General Knowledge Chapters:
1. Current Affairs (National & International)
2. Science & Technology
3. Indian History & Culture
4. Geography & Environment
5. Sports
6. Literature & Arts
7. Countries, Capitals & Currencies
8. Computer & IT Awareness
9. Awards & Honours
10. Important Days & Dates
11. Books & Authors
12. Firsts in India & the World
"""
import json
import csv
import os
import re
from pathlib import Path
import pandas as pd

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class9/general_knowledge")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "Current Affairs: National & International",
        "definitions": {
            "Current Affairs": "Recent events and developments of national and international importance that shape public opinion and policy.",
            "G20": "A group of 19 countries plus the European Union and African Union, representing the world's major economies, that meets annually to discuss global economic governance.",
            "United Nations (UN)": "An international organization founded in 1945 to maintain international peace, security, and cooperation. Headquartered in New York City.",
            "UN Security Council": "The UN body responsible for maintaining international peace and security, with 15 members (5 permanent: USA, UK, France, Russia, China).",
            "Permanent Members (P5)": "The five permanent members of the UN Security Council with veto power: USA, UK, France, Russia, China.",
            "GDP (Gross Domestic Product)": "The total value of all goods and services produced in a country in a year. A key measure of economic performance.",
            "Inflation": "The rate at which the general level of prices for goods and services rises, reducing purchasing power.",
            "Diplomacy": "The practice of conducting negotiations and maintaining relations between nations.",
            "Summit": "A high-level meeting between heads of state or government to discuss important issues.",
            "Bilateral Relations": "Political, economic, and cultural relations between two countries.",
            "Multilateral": "Involving three or more countries in cooperation or agreements.",
            "Sanctions": "Penalties imposed by one or more countries on another to force a change in policy or behaviour.",
            "Refugee": "A person who has been forced to leave their country to escape war, persecution, or natural disaster.",
            "Sustainable Development": "Development that meets present needs without compromising the ability of future generations to meet their own needs.",
            "COP (Conference of Parties)": "The supreme decision-making body of the UN Framework Convention on Climate Change (UNFCCC), meeting annually.",
            "BRICS": "An association of five major emerging economies: Brazil, Russia, India, China, and South Africa (now including new members).",
            "SAARC": "South Asian Association for Regional Cooperation — an intergovernmental organization of 8 South Asian countries.",
            "Commonwealth": "A voluntary association of 56 independent countries, most formerly part of the British Empire."
        },
        "key_concepts": {
            "g20_purpose": "G20 brings together the world's largest economies to coordinate global economic policy, address financial stability, promote sustainable growth, and tackle challenges like climate change and pandemics. India held the G20 Presidency in 2023.",
            "un_structure": "The UN has six main organs: General Assembly, Security Council, Economic and Social Council (ECOSOC), Trusteeship Council (inactive), International Court of Justice, and Secretariat. The Secretary-General is the chief administrative officer.",
            "p5_veto_power": "The five permanent members of the UN Security Council (USA, UK, France, Russia, China) each have veto power — a single 'no' vote from any of them blocks a resolution, even if all others approve.",
            "gdp_meaning": "GDP measures a country's economic output. Per capita GDP = GDP / population. Nominal GDP uses current prices; real GDP adjusts for inflation. India is among the top 5 economies by GDP.",
            "inflation_impact": "High inflation reduces purchasing power, increases cost of living, and can destabilize economies. Central banks (like the Reserve Bank of India) use interest rates to control inflation. Moderate inflation (2-6%) is generally considered healthy.",
            "climate_agreements": "Key climate agreements: Paris Agreement (2015) — limit global warming to 1.5-2°C; Kyoto Protocol (1997) — binding emission targets; COP summits review progress. India committed to net-zero carbon emissions by 2070.",
            "brics_expansion": "BRICS originally had 5 members. In 2024, it expanded to include Egypt, Ethiopia, Iran, Saudi Arabia, and the UAE. It represents a significant share of global GDP and population, promoting cooperation among emerging economies.",
            "saarc_members": "SAARC has 8 member states: Afghanistan, Bangladesh, Bhutan, India, Maldives, Nepal, Pakistan, and Sri Lanka. It promotes economic and social development in South Asia. The SAARC Secretariat is in Kathmandu, Nepal.",
            "refugee_crisis": "The UNHCR (UN High Commissioner for Refugees) protects and supports refugees worldwide. Major refugee crises include those from Syria, Ukraine, Afghanistan, and Myanmar (Rohingya). Refugees have rights under international law.",
            "sustainable_goals": "The UN's 17 Sustainable Development Goals (SDGs), adopted in 2015, aim to end poverty, protect the planet, and ensure prosperity by 2030. They include no poverty, zero hunger, quality education, climate action, and peace/justice."
        },
        "notable_figures": [
            "António Guterres (1949-) - Current UN Secretary-General (since 2017, former Prime Minister of Portugal)",
            "Kofi Annan (1938-2018) - 7th UN Secretary-General (1997-2006), Nobel Peace Prize laureate",
            "Dag Hammarskjöld (1905-1961) - 2nd UN Secretary-General, Nobel Peace Prize posthumously",
            "U Thant (1909-1974) - Third UN Secretary-General, first from Asia (Burma/Myanmar)",
            "Salman Khurshid / S. Jaishankar - Indian diplomats representing India in international forums"
        ],
        "important_events": [
            "1945 - United Nations founded in San Francisco after World War II",
            "1949 - NATO (North Atlantic Treaty Organization) established",
            "1993 - World Trade Organization (WTO) established",
            "2015 - Paris Climate Agreement adopted at COP21",
            "2023 - India assumed the G20 Presidency and hosted the summit in New Delhi",
            "2024 - BRICS expanded to include 5 new member countries"
        ],
        "worked_examples": [
            {"topic": "G20", "question": "What is G20 and why is it important? Which country held the presidency in 2023?", "answer": "G20 is a group of 19 countries plus the EU and AU, representing the world's largest economies. It coordinates global economic policy and addresses challenges like climate change. India held the G20 Presidency in 2023 and hosted the summit in New Delhi."},
            {"topic": "UN Security Council", "question": "How many permanent members does the UN Security Council have? What special power do they have?", "answer": "The UN Security Council has 5 permanent members: USA, UK, France, Russia, and China. They have veto power — a single 'no' vote from any of them blocks a resolution."},
            {"topic": "Climate", "question": "What is the Paris Agreement? What target does it set?", "answer": "The Paris Agreement (2015) is a global climate accord under the UNFCCC. It aims to limit global warming to well below 2°C, preferably 1.5°C, compared to pre-industrial levels. India committed to net-zero by 2070."},
            {"topic": "BRICS", "question": "What does BRICS stand for? Which new countries joined in 2024?", "answer": "BRICS stands for Brazil, Russia, India, China, and South Africa. In 2024, it expanded to include Egypt, Ethiopia, Iran, Saudi Arabia, and the UAE."},
            {"topic": "SDGs", "question": "What are the Sustainable Development Goals (SDGs)? When were they adopted?", "answer": "The SDGs are 17 global goals adopted by the UN in 2015 to end poverty, protect the planet, and ensure prosperity by 2030. They include goals on education, health, climate, and peace."}
        ],
        "exercises": [
            {"question": "What is G20? Name any five member countries.", "answer": "G20 is a group of the world's largest economies that coordinates global economic policy. Members include USA, UK, France, Germany, Japan, China, India, Russia, Brazil, etc."},
            {"question": "Name the five permanent members of the UN Security Council.", "answer": "USA, UK, France, Russia, and China."},
            {"question": "What is the veto power? Who has it?", "answer": "Veto power allows a permanent member of the UN Security Council to block a resolution with a single 'no' vote. Only the P5 (USA, UK, France, Russia, China) have it."},
            {"question": "What is GDP? Why is it important?", "answer": "GDP (Gross Domestic Product) is the total value of all goods and services produced in a country in a year. It measures economic performance and growth."},
            {"question": "What is inflation? How does it affect people?", "answer": "Inflation is the rate at which prices of goods and services rise. It reduces purchasing power and increases the cost of living."},
            {"question": "What is the Paris Agreement? What is India's commitment?", "answer": "The Paris Agreement (2015) aims to limit global warming to 1.5-2°C. India committed to achieving net-zero carbon emissions by 2070."},
            {"question": "What does BRICS stand for? Which countries joined in 2024?", "answer": "BRICS = Brazil, Russia, India, China, South Africa. New members (2024): Egypt, Ethiopia, Iran, Saudi Arabia, UAE."},
            {"question": "What is SAARC? Name its member countries.", "answer": "SAARC (South Asian Association for Regional Cooperation) promotes development in South Asia. Members: Afghanistan, Bangladesh, Bhutan, India, Maldives, Nepal, Pakistan, Sri Lanka."},
            {"question": "What are the Sustainable Development Goals (SDGs)?", "answer": "17 global goals adopted by the UN in 2015 to end poverty, protect the planet, and ensure prosperity by 2030."},
            {"question": "Who is the current UN Secretary-General? When did he take office?", "answer": "António Guterres (Portugal). He took office in 2017 and was re-elected for a second term in 2021."}
        ],
        "key_facts": [
            "The UN was founded in 1945 after World War II to maintain international peace.",
            "The UN Security Council has 5 permanent members with veto power: USA, UK, France, Russia, China.",
            "India held the G20 Presidency in 2023 and hosted the summit in New Delhi.",
            "The Paris Agreement (2015) aims to limit global warming to 1.5-2°C.",
            "India committed to net-zero carbon emissions by 2070.",
            "BRICS expanded in 2024 to include Egypt, Ethiopia, Iran, Saudi Arabia, and UAE.",
            "The UN has 193 member states.",
            "The WTO was established in 1993 to regulate international trade.",
            "The 17 SDGs were adopted by the UN in 2015 with a target year of 2030.",
            "SAARC has 8 member countries in South Asia."
        ],
        "enriched_topics": [
            {
                "topic": "Global Governance and International Organizations",
                "sub_topic": "How the World Works Together",
                "detailed_content": "International organizations play a crucial role in maintaining global order. The United Nations (UN), founded in 1945, is the largest and most influential, with 193 member states. Its main organs include the General Assembly (all members), Security Council (peace and security, 5 permanent members with veto power), and the International Court of Justice. Other key organizations: WHO (health), UNESCO (education, science, culture), WTO (trade), IMF and World Bank (finance), UNHCR (refugees). Regional organizations include the EU (Europe), AU (Africa), ASEAN (Southeast Asia), SAARC (South Asia), and BRICS (emerging economies). G20 brings together the world's largest economies to coordinate policy. Understanding these organizations helps us comprehend how nations cooperate on issues like peace, trade, health, and climate. India is an active member of most of these organizations and plays a significant role in global governance.",
                "key_concepts": ["UN", "Security Council", "veto power", "G20", "BRICS", "SAARC", "regional organizations", "global governance"],
                "formulas": [],
                "examples": ["UN: 193 member states, founded 1945", "G20: 19 countries + EU + AU", "BRICS: expanded to 10 members in 2024"],
                "experiment": "Research one international organization (e.g., WHO, UNESCO, WTO) and prepare a short report on its purpose, membership, and major achievements. Present how it affects your daily life."
            },
            {
                "topic": "Climate Change and Global Cooperation",
                "sub_topic": "The World's Greatest Challenge",
                "detailed_content": "Climate change is one of the biggest challenges facing humanity. Rising global temperatures, caused by greenhouse gas emissions, lead to extreme weather, sea-level rise, and biodiversity loss. Key international responses: The UNFCCC (1992) established the framework; the Kyoto Protocol (1997) set binding emission targets for developed countries; the Paris Agreement (2015) aims to limit warming to 1.5-2°C. Countries submit Nationally Determined Contributions (NDCs) outlining their emission reduction plans. COP (Conference of Parties) summits review progress annually. India's commitments: net-zero by 2070, 500 GW of non-fossil energy by 2030, 50% of energy from renewable sources by 2030. The International Solar Alliance (ISA), launched by India, promotes solar energy worldwide. Climate finance, technology transfer, and capacity building are key issues in negotiations. Individual actions (reducing waste, using public transport, saving energy) also contribute to the solution.",
                "key_concepts": ["climate change", "Paris Agreement", "COP", "net-zero", "greenhouse gases", "renewable energy", "ISA", "NDC"],
                "formulas": [],
                "examples": ["Paris Agreement: limit warming to 1.5-2°C", "India: net-zero by 2070", "ISA: India-led solar energy alliance"],
                "experiment": "Calculate your household's carbon footprint using an online calculator. Identify three ways to reduce it (e.g., less driving, saving electricity, reducing waste). Track your progress for a month."
            },
            {
                "topic": "India's Role in International Affairs",
                "sub_topic": "A Rising Global Power",
                "detailed_content": "India plays an increasingly important role in international affairs. As the world's most populous country and fifth-largest economy, India is a key player in the UN, G20, BRICS, and other forums. India was a founding member of the Non-Aligned Movement (NAM) during the Cold War, advocating for independence from superpower blocs. India hosts the SAARC Secretariat and promotes regional cooperation. India's foreign policy principles include strategic autonomy, respect for sovereignty, and peaceful resolution of disputes. India is the third-largest contributor to UN peacekeeping missions. India launched the International Solar Alliance (ISA) to promote renewable energy. As G20 President in 2023, India championed issues like climate finance, digital public infrastructure, and inclusion of the African Union in G20. India's 'Vasudhaiva Kutumbakam' (the world is one family) philosophy guides its global engagement. India's growing economy, technological capabilities, and diplomatic influence make it a significant voice in shaping the 21st-century world order.",
                "key_concepts": ["India's foreign policy", "G20 Presidency 2023", "SAARC", "NAM", "UN peacekeeping", "ISA", "strategic autonomy", "Vasudhaiva Kutumbakam"],
                "formulas": [],
                "examples": ["India: 5th largest economy by GDP", "India: 3rd largest UN peacekeeping contributor", "G20 2023: African Union joined as a permanent member"],
                "experiment": "Research India's contribution to UN peacekeeping missions. Find out how many Indian personnel have served and how many have laid down their lives. Write a short tribute to Indian peacekeepers."
            }
        ]
    },
    {
        "id": 2,
        "title": "Science & Technology",
        "definitions": {
            "Artificial Intelligence (AI)": "The simulation of human intelligence by machines, including learning, reasoning, problem-solving, and decision-making.",
            "Machine Learning (ML)": "A subset of AI where systems learn and improve from data without being explicitly programmed.",
            "Robotics": "The branch of technology dealing with the design, construction, and operation of robots.",
            "Internet of Things (IoT)": "A network of physical devices (appliances, vehicles, sensors) connected to the internet, collecting and sharing data.",
            "Blockchain": "A decentralized, digital ledger that records transactions across many computers, ensuring security and transparency (used in cryptocurrencies).",
            "Cryptocurrency": "A digital or virtual currency using cryptography for security, operating independently of a central bank (e.g., Bitcoin, Ethereum).",
            "5G": "The fifth generation of mobile network technology, offering faster speeds, lower latency, and greater capacity than 4G.",
            "Cloud Computing": "Delivery of computing services (storage, processing, software) over the internet ('the cloud') instead of local servers.",
            "Virtual Reality (VR)": "A computer-generated simulation of a 3D environment that users can interact with using special equipment (headsets).",
            "Augmented Reality (AR)": "Technology that overlays digital information (images, sounds) onto the real world, enhancing perception.",
            "Nanotechnology": "The manipulation of matter at the atomic and molecular scale (1-100 nanometers) to create new materials and devices.",
            "Biotechnology": "The use of living systems and organisms to develop or make products (e.g., genetically modified crops, medicines).",
            "Genetic Engineering": "The direct manipulation of an organism's genes using biotechnology (e.g., CRISPR, gene therapy).",
            "Space Exploration": "The investigation of outer space through astronomy, robotic spacecraft, and human spaceflight.",
            "Satellite": "An object placed into orbit around a planet for communication, navigation, weather monitoring, or research.",
            "Renewable Energy": "Energy from sources that are naturally replenished (solar, wind, hydro, geothermal, biomass).",
            "Electric Vehicle (EV)": "A vehicle powered by one or more electric motors, using energy stored in rechargeable batteries.",
            "3D Printing": "A manufacturing process that creates three-dimensional objects by adding material layer by layer based on a digital model.",
            "Quantum Computing": "A type of computing that uses quantum-mechanical phenomena (superposition, entanglement) to perform calculations far faster than classical computers.",
            "Cybersecurity": "The practice of protecting systems, networks, and data from digital attacks, theft, and damage."
        },
        "key_concepts": {
            "ai_applications": "AI is used in voice assistants (Siri, Alexa), recommendation systems (Netflix, YouTube), self-driving cars, medical diagnosis, fraud detection, and chatbots. AI learns from data (machine learning) and can improve over time. Generative AI (like ChatGPT, DALL-E) can create text, images, and music. AI raises ethical concerns about privacy, job displacement, and bias.",
            "5g_benefits": "5G offers speeds up to 100x faster than 4G, ultra-low latency (delay), and massive device connectivity. It enables autonomous vehicles, remote surgery, smart cities, and immersive AR/VR. 5G uses higher frequency bands (millimeter waves) and small cells for coverage.",
            "blockchain_features": "Blockchain is decentralized (no single authority), transparent (all transactions visible), immutable (cannot be altered), and secure (cryptographic hashing). Beyond cryptocurrencies, it is used in supply chain tracking, voting systems, and digital identity. Bitcoin was the first blockchain-based cryptocurrency (2009).",
            "iot_examples": "IoT connects everyday devices to the internet: smart homes (lights, thermostats, security), wearables (fitness trackers, smartwatches), smart cities (traffic, waste management), and industrial IoT (machinery monitoring). IoT generates vast data that can be analyzed for efficiency and automation.",
            "renewable_energy_types": "Solar (from sunlight via photovoltaic cells), wind (from wind turbines), hydro (from flowing water), geothermal (from Earth's heat), biomass (from organic matter). Renewables are clean, sustainable, and reduce carbon emissions. India aims for 500 GW of non-fossil energy by 2030.",
            "space_missions": "Key space achievements: NASA's Apollo 11 (1969, first humans on the Moon), Mars rovers (Curiosity, Perseverance), James Webb Space Telescope (2021), India's Chandrayaan-3 (2023, first soft landing near the Moon's south pole), Mangalyaan (2014, Mars Orbiter Mission). ISRO is one of the most cost-effective space agencies.",
            "genetic_engineering": "Genetic engineering modifies an organism's DNA to add desirable traits. CRISPR-Cas9 is a revolutionary gene-editing tool. Applications: disease-resistant crops, gene therapy for genetic disorders, insulin production, cancer treatment. It raises ethical questions about 'designer babies' and biodiversity.",
            "cybersecurity_threats": "Common threats: malware (viruses, ransomware), phishing (fake emails stealing credentials), hacking, data breaches, DDoS attacks. Protection: strong passwords, two-factor authentication, antivirus software, encryption, regular updates. Cybersecurity is critical as more life moves online.",
            "electric_vehicles": "EVs produce zero tailpipe emissions, reducing air pollution. They use rechargeable batteries (lithium-ion) and electric motors. Challenges: high cost, charging infrastructure, battery disposal. Governments promote EVs through subsidies. India's FAME scheme encourages EV adoption.",
            "quantum_advantage": "Quantum computers use qubits (quantum bits) that can be 0, 1, or both simultaneously (superposition). This allows them to solve certain problems exponentially faster than classical computers. Applications: cryptography, drug discovery, optimization, AI. Still in early stages; Google and IBM have built prototype quantum computers."
        },
        "notable_figures": [
            "Alan Turing (1912-1954) - Father of computer science and artificial intelligence",
            "Elon Musk (1971-) - Founder of SpaceX, Tesla; pioneer of electric vehicles and space exploration",
            "Katalin Karikó (1955-) - Pioneer of mRNA technology, developed COVID-19 vaccines",
            "K. Sivan (1955-) - Former ISRO Chairman, led Chandrayaan-2 and Mangalyaan missions",
            "Tim Berners-Lee (1955-) - Inventor of the World Wide Web (1989)"
        ],
        "important_events": [
            "1969 - Apollo 11: First humans (Neil Armstrong, Buzz Aldrin) land on the Moon",
            "1989 - Tim Berners-Lee invents the World Wide Web at CERN",
            "2009 - Bitcoin, the first cryptocurrency, is launched",
            "2014 - India's Mars Orbiter Mission (Mangalyaan) reaches Mars",
            "2020 - COVID-19 mRNA vaccines (Pfizer, Moderna) are approved",
            "2023 - India's Chandrayaan-3 successfully lands near the Moon's south pole"
        ],
        "worked_examples": [
            {"topic": "AI", "question": "What is Artificial Intelligence? Give three examples of AI in daily life.", "answer": "AI is the simulation of human intelligence by machines. Examples: voice assistants (Siri, Alexa), recommendation systems (Netflix, YouTube), and self-driving cars."},
            {"topic": "Space", "question": "What was India's Chandrayaan-3 mission? Why was it significant?", "answer": "Chandrayaan-3 (2023) was India's lunar mission that successfully soft-landed near the Moon's south pole. India became the first country to land near the lunar south pole and the fourth country to land on the Moon."},
            {"topic": "Renewable Energy", "question": "Name three types of renewable energy. Why are they important?", "answer": "Solar, wind, and hydro are renewable energy sources. They are important because they are clean, sustainable, and reduce carbon emissions, helping fight climate change."},
            {"topic": "Blockchain", "question": "What is blockchain? What is its most famous application?", "answer": "Blockchain is a decentralized, secure digital ledger that records transactions. Its most famous application is Bitcoin, the first cryptocurrency."},
            {"topic": "5G", "question": "How is 5G different from 4G? What new possibilities does it enable?", "answer": "5G is faster, has lower latency, and supports more devices than 4G. It enables autonomous vehicles, remote surgery, smart cities, and immersive AR/VR."}
        ],
        "exercises": [
            {"question": "What is Artificial Intelligence? Give two examples.", "answer": "AI is the simulation of human intelligence by machines. Examples: voice assistants (Siri), recommendation systems (Netflix), self-driving cars."},
            {"question": "What is the difference between AI and Machine Learning?", "answer": "AI is the broad field of making machines intelligent. Machine Learning is a subset of AI where systems learn from data without being explicitly programmed."},
            {"question": "Name three types of renewable energy. Why are they important?", "answer": "Solar, wind, hydro. They are clean, sustainable, and reduce carbon emissions, helping fight climate change."},
            {"question": "What is 5G? How is it better than 4G?", "answer": "5G is the fifth generation of mobile networks. It is faster, has lower latency, and supports more devices than 4G."},
            {"question": "What is blockchain? What is it used for?", "answer": "Blockchain is a decentralized, secure digital ledger. It is used for cryptocurrencies (Bitcoin), supply chain tracking, and secure transactions."},
            {"question": "What was India's Chandrayaan-3 achievement?", "answer": "Chandrayaan-3 (2023) successfully soft-landed near the Moon's south pole. India became the first country to do so and the fourth to land on the Moon."},
            {"question": "What is genetic engineering? Give one application.", "answer": "Genetic engineering is the direct manipulation of an organism's DNA. Applications: disease-resistant crops, gene therapy, insulin production."},
            {"question": "What are the dangers of cybercrime? How can we stay safe?", "answer": "Cybercrime includes hacking, phishing, and data theft. Stay safe with strong passwords, two-factor authentication, antivirus software, and being cautious online."},
            {"question": "What is an Electric Vehicle (EV)? What are its advantages?", "answer": "An EV is powered by electric motors and rechargeable batteries. Advantages: zero emissions, lower running costs, less noise pollution."},
            {"question": "What is quantum computing? How is it different from classical computing?", "answer": "Quantum computing uses qubits (0, 1, or both simultaneously) to solve problems much faster than classical computers for certain tasks. It uses quantum phenomena like superposition and entanglement."}
        ],
        "key_facts": [
            "Alan Turing is considered the father of computer science and AI.",
            "The World Wide Web was invented by Tim Berners-Lee in 1989.",
            "India's Chandrayaan-3 (2023) made India the first country to land near the Moon's south pole.",
            "Bitcoin, the first cryptocurrency, was launched in 2009.",
            "India's Mars Orbiter Mission (Mangalyaan, 2014) made India the first Asian nation to reach Mars.",
            "5G offers speeds up to 100 times faster than 4G.",
            "India aims for 500 GW of non-fossil fuel energy capacity by 2030.",
            "CRISPR-Cas9 is a revolutionary gene-editing technology.",
            "The Internet of Things (IoT) connects everyday devices to the internet.",
            "Quantum computers use qubits that can be 0, 1, or both at the same time."
        ],
        "enriched_topics": [
            {
                "topic": "Artificial Intelligence and Its Impact",
                "sub_topic": "The Future of Intelligence",
                "detailed_content": "Artificial Intelligence (AI) is transforming every aspect of life. AI systems can learn (Machine Learning), understand language (NLP), recognize images (computer vision), and make decisions. Applications: healthcare (diagnosis, drug discovery), transportation (self-driving cars), finance (fraud detection), education (personalized learning), and entertainment (recommendation systems). Generative AI (ChatGPT, DALL-E, Midjourney) can create text, images, and music. AI raises ethical concerns: job displacement (automation), privacy (data collection), bias (unfair algorithms), and accountability (who is responsible for AI decisions?). AI safety and regulation are major topics. India is investing in AI through the National AI Mission, focusing on healthcare, agriculture, and education. Understanding AI is essential for the future workforce.",
                "key_concepts": ["AI", "machine learning", "NLP", "computer vision", "generative AI", "ethics", "automation", "National AI Mission"],
                "formulas": [],
                "examples": ["ChatGPT: AI that generates human-like text", "Self-driving cars: AI for transportation", "Medical AI: detecting diseases from X-rays"],
                "experiment": "Try a free AI tool (e.g., ChatGPT, DALL-E). Ask it to solve a math problem or create an image. Note its strengths and limitations. Discuss whether AI can replace human creativity."
            },
            {
                "topic": "Space Exploration and ISRO",
                "sub_topic": "India's Journey to the Stars",
                "detailed_content": "The Indian Space Research Organisation (ISRO), established in 1969, is one of the world's leading space agencies. Key achievements: Aryabhata (1975, first Indian satellite), INSAT series (communication), Chandrayaan-1 (2008, discovered water on the Moon), Mangalyaan (2014, Mars Orbiter — India became the first nation to succeed on its first Mars attempt), Chandrayaan-2 (2019, orbiter successful, lander crashed), Chandrayaan-3 (2023, successful soft landing near the Moon's south pole). ISRO is known for cost-effective missions (Mangalyaan cost less than the movie 'Gravity'). Future plans: Gaganyaan (human spaceflight), Chandrayaan-4, and a space station. Space exploration advances science, technology, and national pride. Satellites support communication, weather forecasting, navigation (NavIC), and disaster management.",
                "key_concepts": ["ISRO", "Chandrayaan", "Mangalyaan", "Gaganyaan", "NavIC", "satellites", "space exploration", "cost-effective"],
                "formulas": [],
                "examples": ["Chandrayaan-3 (2023): first landing near Moon's south pole", "Mangalyaan (2014): first successful Mars mission on first attempt", "Gaganyaan: upcoming Indian human spaceflight mission"],
                "experiment": "Research one ISRO mission (Chandrayaan, Mangalyaan, or Aditya-L1). Prepare a presentation on its objectives, achievements, and significance. Include a diagram of the mission."
            },
            {
                "topic": "Renewable Energy and Sustainability",
                "sub_topic": "Powering a Green Future",
                "detailed_content": "Renewable energy is essential for a sustainable future. Types: Solar (photovoltaic cells convert sunlight to electricity), Wind (turbines convert wind to electricity), Hydro (dam or run-of-river plants use flowing water), Geothermal (Earth's internal heat), Biomass (organic matter). Benefits: clean (no carbon emissions), sustainable (naturally replenished), and reduces dependence on fossil fuels. Challenges: intermittent (solar/wind depend on weather), storage (batteries), and initial cost. India is a global leader in renewables, with the International Solar Alliance (ISA) promoting solar energy. India aims for 500 GW of non-fossil capacity by 2030 and net-zero by 2070. Electric vehicles (EVs) complement renewables by reducing transport emissions. Individual actions (solar panels, energy efficiency, public transport) also contribute. Transitioning to renewables is critical to combat climate change.",
                "key_concepts": ["solar energy", "wind energy", "hydro energy", "renewable", "sustainability", "ISA", "EV", "net-zero"],
                "formulas": [],
                "examples": ["Solar panels: convert sunlight to electricity", "Wind turbines: generate power from wind", "India: 500 GW non-fossil capacity by 2030"],
                "experiment": "Visit a local solar installation or research one online. Calculate how much electricity a rooftop solar panel could generate. Discuss the benefits for your home and the environment."
            }
        ]
    },
    {
        "id": 3,
        "title": "Indian History & Culture",
        "definitions": {
            "Indus Valley Civilization": "One of the world's earliest urban civilizations (c. 2500-1750 BCE) in the Indus River valley, known for planned cities, drainage systems, and trade.",
            "Vedic Period": "The period (c. 1500-500 BCE) when the Vedas were composed, characterized by the rise of Vedic culture, caste system, and early Hinduism.",
            "Maurya Empire": "The first large empire in India (322-185 BCE), founded by Chandragupta Maurya, reaching its peak under Ashoka.",
            "Gupta Empire": "Known as the 'Golden Age of India' (c. 320-550 CE), marked by advances in science, mathematics, astronomy, and art.",
            "Ashoka the Great": "The Mauryan emperor (268-232 BCE) who embraced Buddhism after the Kalinga War and spread messages of peace and dharma.",
            "Buddhism": "A religion and philosophy founded by Siddhartha Gautama (the Buddha) in the 6th century BCE, teaching the Four Noble Truths and the Eightfold Path.",
            "Jainism": "An ancient Indian religion emphasizing non-violence (ahimsa), truth, and asceticism, founded by Mahavira (24th Tirthankara).",
            "Mughal Empire": "A Muslim empire that ruled much of India (1526-1857), known for architecture (Taj Mahal), art, and administrative efficiency.",
            "British Raj": "The period of British rule in India (1858-1947), ending with India's independence.",
            "Indian National Congress (INC)": "Founded in 1885, the oldest political party in India, central to the independence movement.",
            "Non-Cooperation Movement": "Launched by Gandhi in 1920, urging Indians to boycott British institutions and goods.",
            "Salt March (Dandi March)": "Gandhi's 1930 protest against the British salt tax, a 240-mile march that sparked civil disobedience.",
            "Quit India Movement": "Launched by Gandhi in 1942, demanding an end to British rule with the slogan 'Do or Die'.",
            "Independence Day": "August 15, 1947 — the day India gained independence from British rule.",
            "Republic Day": "January 26, 1950 — the day the Constitution of India came into effect.",
            "Constitution of India": "The supreme law of India, adopted on November 26, 1949, and effective from January 26, 1950. Drafted by the Constituent Assembly.",
            "Dr. B. R. Ambedkar": "The chairman of the Drafting Committee of the Constitution and a champion of social justice and Dalit rights.",
            "Subhas Chandra Bose": "A revolutionary leader who formed the Indian National Army (INA) to fight British rule with the slogan 'Give me blood, and I shall give you freedom'.",
            "Bhagat Singh": "A revolutionary freedom fighter executed in 1931 for his role in the independence movement.",
            "Sardar Vallabhbhai Patel": "Known as the 'Iron Man of India', he integrated 560+ princely states into the Indian Union."
        },
        "key_concepts": {
            "indus_valley": "The Indus Valley Civilization (Harappa, Mohenjo-daro) was one of the world's earliest urban cultures (c. 2500 BCE). Features: planned cities with grid streets, advanced drainage, standardized weights, and trade with Mesopotamia. Declined around 1750 BCE, possibly due to climate change or river shifts. Discovered in the 1920s.",
            "vedic_culture": "The Vedic Period (1500-500 BCE) saw the composition of the four Vedas (Rig, Yajur, Sama, Atharva). Society was organized into varnas (Brahmins, Kshatriyas, Vaishyas, Shudras). Early Vedic religion focused on nature deities (Agni, Indra, Varuna). Later Vedic period saw the rise of Upanishads and philosophical thought.",
            "maurya_ashoka": "Chandragupta Maurya founded the Maurya Empire (322 BCE) with the help of Chanakya (Kautilya). His grandson Ashoka (268-232 BCE) expanded the empire and, after the bloody Kalinga War, embraced Buddhism. He spread dharma (moral law) through edicts carved on rocks and pillars across India.",
            "gupta_golden_age": "The Gupta Empire (320-550 CE) is called the 'Golden Age of India'. Achievements: Aryabhata (mathematics, astronomy, concept of zero), Kalidasa (Sanskrit literature), Ayurveda (medicine), and exquisite art and temple architecture. Decimal system and the concept of zero were developed during this period.",
            "buddhism_jainism": "Buddhism (founded by Buddha, 6th century BCE) teaches the Four Noble Truths (suffering, cause, cessation, path) and the Eightfold Path. Jainism (founded by Mahavira) emphasizes ahimsa (non-violence), truth, and asceticism. Both religions rejected the caste system and promoted equality. They spread across Asia and influence Indian culture today.",
            "mughal_legacy": "The Mughal Empire (1526-1857) was founded by Babur. Notable rulers: Akbar (religious tolerance, efficient administration), Shah Jahan (Taj Mahal), and Aurangzeb (expanded the empire). Mughal architecture (Taj Mahal, Red Fort, Fatehpur Sikri) and miniature painting are enduring legacies. The empire declined after Aurangzeb.",
            "gandhi_nonviolence": "Mahatma Gandhi led India's independence movement through non-violent civil disobedience (Satyagraha). Key campaigns: Non-Cooperation (1920), Salt March (1930), and Quit India (1942). His principles of truth, non-violence, and self-reliance (Swadeshi) inspired freedom movements worldwide. Assassinated in 1948.",
            "independence_movement": "The Indian independence movement spanned decades, involving millions. Key events: formation of INC (1885), Partition of Bengal (1905), Jallianwala Bagh massacre (1919), Non-Cooperation (1920), Salt March (1930), Quit India (1942), and INA under Subhas Chandra Bose. India gained independence on August 15, 1947, but was partitioned into India and Pakistan.",
            "constitution_drafting": "The Constitution of India was drafted by the Constituent Assembly (1946-1949), with Dr. B. R. Ambedkar as chairman of the Drafting Committee. Adopted on November 26, 1949 (celebrated as Constitution Day), it came into effect on January 26, 1950 (Republic Day). It is the world's longest written constitution, with a Preamble, 470+ articles, and 25+ schedules (as originally framed).",
            "integration_princely": "After independence, India faced the challenge of integrating 560+ princely states. Sardar Vallabhbhai Patel, the Deputy Prime Minister, skillfully negotiated their accession to India. Key successes: integration of Hyderabad (Operation Polo), Junagadh, and Kashmir. Patel is known as the 'Iron Man of India' for this achievement."
        },
        "notable_figures": [
            "Mahatma Gandhi (1869-1948) - Leader of the Indian independence movement, advocate of non-violence",
            "Jawaharlal Nehru (1889-1964) - First Prime Minister of independent India",
            "Dr. B. R. Ambedkar (1891-1956) - Chairman of the Drafting Committee of the Constitution",
            "Subhas Chandra Bose (1897-1945) - Revolutionary leader, formed the Indian National Army",
            "Chanakya (c. 350-283 BCE) - Teacher and advisor to Chandragupta Maurya, author of Arthashastra"
        ],
        "important_events": [
            "c. 2500 BCE - Indus Valley Civilization flourished in the Indus River valley",
            "322 BCE - Chandragupta Maurya founded the Maurya Empire",
            "261 BCE - Kalinga War; Ashoka embraced Buddhism afterward",
            "1885 - Indian National Congress (INC) founded",
            "1930 - Gandhi's Salt March (Dandi March) against the British salt tax",
            "1947 - India gained independence from British rule (August 15)",
            "1950 - The Constitution of India came into effect (January 26)"
        ],
        "worked_examples": [
            {"topic": "Indus Valley", "question": "What were the main features of the Indus Valley Civilization?", "answer": "Planned cities (Harappa, Mohenjo-daro) with grid streets, advanced drainage systems, standardized weights, and trade with Mesopotamia. It flourished c. 2500-1750 BCE."},
            {"topic": "Ashoka", "question": "Why is Ashoka called 'the Great'? What changed his life?", "answer": "Ashoka is called 'the Great' because he embraced Buddhism and spread messages of peace and dharma after the bloody Kalinga War. He carved edicts on rocks and pillars across India."},
            {"topic": "Gandhi", "question": "What was the Salt March? Why was it significant?", "answer": "The Salt March (1930) was Gandhi's 240-mile protest against the British salt tax. It sparked civil disobedience and mobilized millions against British rule, becoming a turning point in the independence movement."},
            {"topic": "Constitution", "question": "Who drafted the Constitution of India? When did it come into effect?", "answer": "Dr. B. R. Ambedkar chaired the Drafting Committee. The Constitution was adopted on November 26, 1949, and came into effect on January 26, 1950 (Republic Day)."},
            {"topic": "Gupta Age", "question": "Why is the Gupta Period called the 'Golden Age of India'?", "answer": "The Gupta Period (320-550 CE) saw major advances in mathematics (zero, decimal system), astronomy (Aryabhata), literature (Kalidasa), and art. It was a time of prosperity and cultural achievement."}
        ],
        "exercises": [
            {"question": "Name two cities of the Indus Valley Civilization. What were they known for?", "answer": "Harappa and Mohenjo-daro. They were known for planned cities, advanced drainage, and standardized weights."},
            {"question": "Who founded the Maurya Empire? Who was his most famous grandson?", "answer": "Chandragupta Maurya founded the Maurya Empire. His most famous grandson was Ashoka the Great."},
            {"question": "What is the significance of the Kalinga War?", "answer": "The Kalinga War (261 BCE) was so bloody that Ashoka embraced Buddhism and dedicated his life to peace and dharma afterward."},
            {"question": "Who was the chairman of the Drafting Committee of the Constitution?", "answer": "Dr. B. R. Ambedkar was the chairman of the Drafting Committee of the Constitution of India."},
            {"question": "What was the Salt March? When did it happen?", "answer": "The Salt March (1930) was Gandhi's 240-mile protest against the British salt tax. It sparked civil disobedience across India."},
            {"question": "Why is the Gupta Period called the 'Golden Age of India'?", "answer": "It saw major advances in mathematics, astronomy, literature, and art, along with prosperity and cultural achievement."},
            {"question": "Who is known as the 'Iron Man of India'? Why?", "answer": "Sardar Vallabhbhai Patel is known as the 'Iron Man of India' for integrating 560+ princely states into the Indian Union."},
            {"question": "What were the main teachings of Buddhism?", "answer": "The Four Noble Truths (life involves suffering, suffering has a cause, suffering can end, the Eightfold Path leads to end of suffering) and the Eightfold Path."},
            {"question": "When did India gain independence? When did the Constitution come into effect?", "answer": "India gained independence on August 15, 1947. The Constitution came into effect on January 26, 1950."},
            {"question": "Who led the Indian National Army (INA)? What was his slogan?", "answer": "Subhas Chandra Bose led the INA. His slogan was 'Give me blood, and I shall give you freedom'."}
        ],
        "key_facts": [
            "The Indus Valley Civilization flourished around 2500-1750 BCE.",
            "Ashoka embraced Buddhism after the Kalinga War (261 BCE).",
            "The Gupta Period (320-550 CE) is called the 'Golden Age of India'.",
            "The concept of zero and the decimal system were developed in India.",
            "The Indian National Congress was founded in 1885.",
            "India gained independence on August 15, 1947.",
            "The Constitution of India came into effect on January 26, 1950.",
            "Dr. B. R. Ambedkar was the chairman of the Drafting Committee.",
            "Sardar Patel integrated 560+ princely states into India.",
            "Mahatma Gandhi led the independence movement through non-violence."
        ],
        "enriched_topics": [
            {
                "topic": "The Indus Valley Civilization",
                "sub_topic": "India's Ancient Urban Heritage",
                "detailed_content": "The Indus Valley Civilization (c. 2500-1750 BCE) was one of the world's three earliest urban civilizations (along with Mesopotamia and Egypt). Located in the Indus River valley (modern Pakistan and northwest India), its major cities were Harappa and Mohenjo-daro. Features: remarkably planned cities with grid-pattern streets, sophisticated drainage and sanitation systems, standardized baked bricks, and uniform weights and measures. The people engaged in trade (with Mesopotamia), agriculture (wheat, barley, cotton), and crafts (beads, pottery, metalwork). The famous 'Dancing Girl' statue and 'Priest-King' bust showcase their art. The script (undeciphered至今) remains a mystery. The civilization declined around 1750 BCE, possibly due to climate change, drying of the Saraswati River, or invasions. Its discovery in the 1920s rewrote Indian history, showing a sophisticated urban culture thousands of years ago.",
                "key_concepts": ["Harappa", "Mohenjo-daro", "urban planning", "drainage", "trade", "undeciphered script", "decline"],
                "formulas": [],
                "examples": ["Mohenjo-daro: Great Bath (ritual bathing)", "Standardized weights for trade", "Dancing Girl: bronze statue"],
                "experiment": "Research one aspect of the Indus Valley Civilization (urban planning, trade, art, or decline). Create a poster or model of a Harappan city showing its grid layout and drainage system."
            },
            {
                "topic": "The Freedom Struggle",
                "sub_topic": "India's Path to Independence",
                "detailed_content": "The Indian freedom struggle spanned over 90 years (1857-1947). It began with the Revolt of 1857 (First War of Independence) and evolved through various phases. The Indian National Congress (1885) and the Muslim League (1906) were key political organizations. Early leaders (Dadabhai Naoroji, Bal Gangadhar Tilak) demanded self-rule. Gandhi transformed the movement with mass non-violent civil disobedience: Non-Cooperation (1920), Salt March (1930), and Quit India (1942). Revolutionary leaders (Bhagat Singh, Chandrashekhar Azad, Subhas Chandra Bose) took a more aggressive path. Bose formed the Indian National Army (INA) with the slogan 'Do or Die'. The movement united millions across religion, caste, and class. Key events: Jallianwala Bagh massacre (1919), Chauri Chaura (1922), and theINA trials (1945-46). India finally gained independence on August 15, 1947, but at the cost of Partition, which created Pakistan and caused massive displacement and violence. The struggle inspired freedom movements worldwide.",
                "key_concepts": ["freedom struggle", "INC", "Gandhi", "non-violence", "Quit India", "INA", "Partition", "1857 revolt"],
                "formulas": [],
                "examples": ["1857: First War of Independence", "1930: Salt March", "1942: Quit India Movement"],
                "experiment": "Choose one freedom fighter (Gandhi, Bhagat Singh, Subhas Chandra Bose, or Sarojini Naidu). Research their life and contribution. Write a biographical sketch and present it to the class."
            },
            {
                "topic": "Indian Culture and Diversity",
                "sub_topic": "Unity in Diversity",
                "detailed_content": "India is a land of incredible diversity — languages, religions, cuisines, festivals, and traditions. Over 1,600 languages are spoken; the Constitution recognizes 22 official languages. Hindi and English are the official languages of the Union. Major religions: Hinduism, Islam, Christianity, Sikhism, Buddhism, Jainism, and others — all coexist. Festivals: Diwali, Eid, Christmas, Holi, Guru Nanak Jayanti, Durga Puja, Pongal, and many more are celebrated with enthusiasm. Indian classical arts include eight dance forms (Bharatanatyam, Kathak, Odissi, etc.) and two music systems (Hindustani and Carnatic). Cuisine varies by region: spicy South Indian, rich North Indian, seafood-heavy coastal, and more. India's philosophy of 'Vasudhaiva Kutumbakam' (the world is one family) and 'Unity in Diversity' reflects its inclusive ethos. Despite differences, Indians share a common national identity, symbolized by the tricolor flag, the national anthem, and shared values of democracy and secularism.",
                "key_concepts": ["diversity", "languages", "religions", "festivals", "classical arts", "cuisine", "Unity in Diversity", "Vasudhaiva Kutumbakam"],
                "formulas": [],
                "examples": ["22 official languages in the Constitution", "8 classical dance forms", "Diwali, Eid, Christmas celebrated together"],
                "experiment": "Research a festival from a culture or religion different from your own. Learn its significance, traditions, and foods. Share your findings with the class to promote understanding and respect."
            }
        ]
    },
    {
        "id": 4,
        "title": "Geography & Environment",
        "definitions": {
            "Continent": "One of the seven large landmasses on Earth: Asia, Africa, North America, South America, Antarctica, Europe, and Australia.",
            "Latitude": "Imaginary horizontal lines running east-west, measuring distance north or south of the Equator (0°).",
            "Longitude": "Imaginary vertical lines running north-south, measuring distance east or west of the Prime Meridian (0°).",
            "Equator": "The imaginary line at 0° latitude, dividing the Earth into the Northern and Southern Hemispheres.",
            "Prime Meridian": "The imaginary line at 0° longitude, passing through Greenwich, London, dividing the Earth into Eastern and Western Hemispheres.",
            "Climate": "The long-term pattern of weather in a particular area (temperature, humidity, precipitation, wind).",
            "Weather": "The short-term state of the atmosphere (today's temperature, rain, wind).",
            "Monsoon": "A seasonal wind pattern that brings heavy rainfall, especially in South and Southeast Asia.",
            "Biodiversity": "The variety of life (plants, animals, microorganisms) in a particular habitat or on Earth.",
            "Ecosystem": "A community of living organisms interacting with each other and their physical environment.",
            "Global Warming": "The long-term increase in Earth's average surface temperature due to greenhouse gas emissions.",
            "Deforestation": "The clearing of forests for agriculture, logging, or development, leading to habitat loss and climate change.",
            "Renewable Resource": "A natural resource that can be replenished naturally (solar energy, wind, water, forests).",
            "Non-renewable Resource": "A resource that exists in finite amounts and cannot be replenished quickly (coal, oil, natural gas).",
            "Greenhouse Effect": "The trapping of heat in Earth's atmosphere by greenhouse gases (CO2, methane), keeping the planet warm.",
            "Ozone Layer": "A layer in the stratosphere that absorbs most of the Sun's harmful ultraviolet (UV) radiation.",
            "Water Cycle": "The continuous movement of water on, above, and below the Earth's surface (evaporation, condensation, precipitation).",
            "Natural Disaster": "A catastrophic event caused by natural processes (earthquake, flood, cyclone, drought, volcanic eruption).",
            "Sustainable Development": "Development that meets present needs without compromising future generations' ability to meet theirs.",
            "Conservation": "The protection and careful management of natural resources and the environment."
        },
        "key_concepts": {
            "india_location": "India is the seventh-largest country by area and the most populous. It lies entirely in the Northern and Eastern Hemispheres. The Tropic of Cancer (23.5°N) passes through the middle. India is bounded by the Himalayas in the north, the Indian Ocean in the south, and the Arabian Sea and Bay of Bengal on the west and east respectively.",
            "india_physiography": "India has six physiographic divisions: (1) The Himalayas (young fold mountains), (2) The Northern Plains (Indus-Ganga-Brahmaputra), (3) The Peninsular Plateau (oldest landmass), (4) The Indian Desert (Thar), (5) The Coastal Plains (east and west), and (6) The Islands (Andaman & Nicobar, Lakshadweep).",
            "india_rivers": "Major rivers: Ganga (longest in India, sacred), Yamuna, Brahmaputra, Godavari (Dakshin Ganga), Krishna, Narmada, Tapi. The Ganga-Brahmaputra delta is the world's largest. Rivers provide water for irrigation, drinking, and hydroelectric power.",
            "india_climate": "India has a tropical monsoon climate with four seasons: winter (Dec-Feb), summer (Mar-May), monsoon (Jun-Sep), and post-monsoon (Oct-Nov). The monsoon (southwest monsoon) brings most of the rainfall. Climate varies from tropical in the south to alpine in the Himalayas.",
            "monsoon_mechanism": "The Indian monsoon is driven by differential heating of land and sea. In summer, land heats faster, creating low pressure; moist winds from the Indian Ocean blow inland, bringing rain. The monsoon splits into the Arabian Sea and Bay of Bengal branches. It is crucial for Indian agriculture (70% of farming depends on rain).",
            "biodiversity_hotspots": "India is one of 17 'megadiverse' countries. Four biodiversity hotspots: the Himalayas, Western Ghats, Indo-Burma, and Sundaland. India has 8% of the world's species despite having 2.4% of the land area. Home to tigers, elephants, one-horned rhinos, and lions.",
            "climate_change_impact": "Global warming is causing rising temperatures, melting glaciers, sea-level rise, and extreme weather. India is vulnerable: Himalayan glaciers are retreating (affecting rivers), coastal cities face flooding, and agriculture is threatened by erratic monsoons. India committed to net-zero by 2070 and 500 GW non-fossil energy by 2030.",
            "deforestation_consequences": "Deforestation leads to habitat loss, biodiversity decline, soil erosion, and climate change (trees absorb CO2). India's forest cover is about 24% of its area (target is 33%). Causes: agriculture, logging, urbanization, dams. Afforestation (planting trees) and conservation are essential.",
            "natural_disasters_india": "India is prone to earthquakes (Himalayan belt), floods (river valleys), cyclones (coastal regions), droughts (rain-shadow areas), and landslides. The 2004 Indian Ocean tsunami and 2005 Kashmir earthquake were devastating. Disaster management involves prediction, preparedness, response, and recovery.",
            "conservation_efforts": "India has 104 national parks and 566+ wildlife sanctuaries. Project Tiger (1973) saved the Bengal tiger from extinction. Project Elephant and Project Rhino protect other species. The Ganga Action Plan aims to clean the Ganga. India hosts the world's largest protected area network."
        },
        "notable_figures": [
            "A.P.J. Abdul Kalam (1931-2015) - Scientist and former President, advocate for sustainable development",
            "Sunderlal Bahuguna (1927-2021) - Leader of the Chipko Movement (forest conservation)",
            "Wangari Maathai (1940-2011) - Kenyan environmentalist, Nobel Peace Prize for tree planting",
            "Aristotle (384-322 BCE) - Early scholar of geography and natural history",
            "James Lovelock (1919-2022) - Proposed the Gaia Hypothesis (Earth as a self-regulating system)"
        ],
        "important_events": [
            "1971 - Chipko Movement began in Uttarakhand (villagers hugged trees to prevent logging)",
            "1973 - Project Tiger launched to protect the Bengal tiger",
            "1984 - Bhopal Gas Tragedy (world's worst industrial disaster)",
            "2004 - Indian Ocean tsunami killed over 230,000 people",
            "2005 - Kashmir earthquake (7.6 magnitude) killed over 75,000 people",
            "2021 - India ratified the Paris Climate Agreement"
        ],
        "worked_examples": [
            {"topic": "India's Location", "question": "Where is India located? Which hemisphere is it in?", "answer": "India is in the Northern and Eastern Hemispheres. The Tropic of Cancer (23.5°N) passes through its middle. It is bounded by the Himalayas (north), Indian Ocean (south), and seas on the west and east."},
            {"topic": "Monsoon", "question": "What is the monsoon? Why is it important for India?", "answer": "The monsoon is a seasonal wind pattern that brings heavy rainfall. It is crucial for India because 70% of agriculture depends on rain. The southwest monsoon (Jun-Sep) brings most of the rainfall."},
            {"topic": "Biodiversity", "question": "Why is India considered a 'megadiverse' country?", "answer": "India is one of 17 megadiverse countries, with 8% of the world's species despite having only 2.4% of the land area. It has four biodiversity hotspots and is home to tigers, elephants, and one-horned rhinos."},
            {"topic": "Climate Change", "question": "How is climate change affecting India? What is India doing about it?", "answer": "Climate change causes melting Himalayan glaciers, rising sea levels, and erratic monsoons. India committed to net-zero carbon emissions by 2070 and 500 GW of non-fossil energy by 2030."},
            {"topic": "Deforestation", "question": "What is deforestation? What are its consequences?", "answer": "Deforestation is the clearing of forests. Consequences: habitat loss, biodiversity decline, soil erosion, and climate change (trees absorb CO2). Afforestation and conservation are essential."}
        ],
        "exercises": [
            {"question": "Name the six physiographic divisions of India.", "answer": "The Himalayas, Northern Plains, Peninsular Plateau, Indian Desert, Coastal Plains, and Islands."},
            {"question": "What is the difference between weather and climate?", "answer": "Weather is the short-term state of the atmosphere (today's conditions). Climate is the long-term pattern of weather in an area."},
            {"question": "Why is the monsoon important for India?", "answer": "70% of Indian agriculture depends on rain. The monsoon (Jun-Sep) brings most of the rainfall, crucial for crops and the economy."},
            {"question": "Name two biodiversity hotspots in India.", "answer": "The Himalayas and the Western Ghats (also Indo-Burma and Sundaland)."},
            {"question": "What is global warming? What causes it?", "answer": "Global warming is the long-term increase in Earth's temperature. It is caused by greenhouse gas emissions (CO2, methane) from burning fossil fuels, deforestation, and industry."},
            {"question": "What is the Chipko Movement? When did it start?", "answer": "The Chipko Movement (1971) was a forest conservation movement in Uttarakhand where villagers hugged trees to prevent logging. It raised awareness about environmental protection."},
            {"question": "Name two projects launched by India for wildlife conservation.", "answer": "Project Tiger (1973) and Project Elephant. Project Tiger saved the Bengal tiger from extinction."},
            {"question": "What are renewable and non-renewable resources? Give examples.", "answer": "Renewable: replenished naturally (solar, wind, water, forests). Non-renewable: finite, cannot be replenished quickly (coal, oil, natural gas)."},
            {"question": "How does deforestation contribute to climate change?", "answer": "Trees absorb CO2. When forests are cut, CO2 builds up in the atmosphere, enhancing the greenhouse effect and global warming."},
            {"question": "What is India's commitment to climate action?", "answer": "India committed to net-zero carbon emissions by 2070, 500 GW of non-fossil energy by 2030, and 50% of energy from renewables by 2030."}
        ],
        "key_facts": [
            "India is the seventh-largest country by area and the most populous.",
            "The Tropic of Cancer (23.5°N) passes through the middle of India.",
            "India has six physiographic divisions: Himalayas, Northern Plains, Peninsular Plateau, Desert, Coastal Plains, and Islands.",
            "The Ganga is the longest and most sacred river in India.",
            "India has a tropical monsoon climate with four seasons.",
            "India is one of 17 'megadiverse' countries.",
            "The Chipko Movement (1971) was a landmark forest conservation movement.",
            "Project Tiger (1973) saved the Bengal tiger from extinction.",
            "India committed to net-zero carbon emissions by 2070.",
            "The Indian Ocean tsunami (2004) was one of the deadliest natural disasters."
        ],
        "enriched_topics": [
            {
                "topic": "The Himalayas and Northern Plains",
                "sub_topic": "India's Geographical Backbone",
                "detailed_content": "The Himalayas are the world's highest mountain range, forming India's northern frontier. They are young fold mountains, still rising, and act as a barrier against cold winds from Central Asia and trap monsoon rains. The Himalayas are the source of major rivers (Ganga, Yamuna, Brahmaputra) and are rich in biodiversity. The Northern Plains, formed by the alluvial deposits of the Indus, Ganga, and Brahmaputra rivers, are among the most fertile and densely populated regions in the world. They support intensive agriculture (wheat, rice, sugarcane). The Peninsular Plateau, India's oldest landmass, is rich in minerals (iron, coal, mica). The Western and Eastern Ghats flank the plateau. Understanding India's physical geography is essential to appreciate its agricultural wealth, water resources, and natural hazards (earthquakes, floods).",
                "key_concepts": ["Himalayas", "Northern Plains", "Peninsular Plateau", "alluvial soil", "rivers", "minerals", "geography"],
                "formulas": [],
                "examples": ["Himalayas: source of Ganga, Yamuna, Brahmaputra", "Northern Plains: most fertile and populated", "Peninsular Plateau: rich in minerals"],
                "experiment": "Draw a physical map of India showing the Himalayas, Northern Plains, Peninsular Plateau, and major rivers. Label each region and write one fact about it."
            },
            {
                "topic": "The Indian Monsoon System",
                "sub_topic": "The Breath of India",
                "detailed_content": "The Indian monsoon is one of the most powerful climate systems on Earth. It is driven by the differential heating of land and sea. In summer, the Indian subcontinent heats up faster than the Indian Ocean, creating low pressure over land. Moist winds from the ocean blow inland, bringing heavy rainfall (southwest monsoon, June-September). The monsoon splits into two branches: the Arabian Sea branch (west coast) and the Bay of Bengal branch (northeast India). In winter, the pattern reverses (northeast monsoon), bringing rain to Tamil Nadu. The monsoon is crucial for India's agriculture (70% of farming is rain-fed) and economy. A good monsoon boosts the economy; a weak one causes drought and economic hardship. Climate change is making monsoons erratic, posing a major challenge. The monsoon unites India — from Kashmir to Kanyakumari, people await its arrival.",
                "key_concepts": ["monsoon", "southwest monsoon", "northeast monsoon", "agriculture", "climate", "rainfall", "economy"],
                "formulas": [],
                "examples": ["Southwest monsoon: Jun-Sep, brings 75% of rainfall", "Bay of Bengal branch: northeast India", "Arabian Sea branch: west coast"],
                "experiment": "Track the monsoon's progress across India during June-July using news reports. Create a chart showing when it reaches different states. Discuss how the monsoon affects farming in your region."
            },
            {
                "topic": "Environmental Conservation in India",
                "sub_topic": "Protecting Our Natural Heritage",
                "detailed_content": "India is home to incredible biodiversity but faces environmental challenges: deforestation, pollution, and climate change. Conservation efforts: India has 104 national parks and 566+ wildlife sanctuaries. Project Tiger (1973) increased the tiger population from ~1,800 (2014) to ~3,000 (2023). Project Elephant and Project Rhino protect other species. The Chipko Movement (1971) and Appiko Movement inspired grassroots forest conservation. The Ganga Action Plan (1985) aims to clean the Ganga. India launched the National Green Tribunal (2010) for environmental justice. The Namami Gange program continues cleanup efforts. India's forest cover is ~24% (target 33%). Renewable energy (solar, wind) is expanding rapidly. Individual actions (reduce, reuse, recycle; save water; plant trees) also contribute. Conservation is essential for sustainable development and the survival of future generations.",
                "key_concepts": ["conservation", "national parks", "wildlife conservation", "Project Tiger", "Chipko Movement", "sustainable development"],
                "formulas": [],
                "examples": ["Project Tiger: tiger population ~3,000 (2023)", "Chipko Movement: grassroots forest conservation", "India's forest cover ~24%"],
                "experiment": "Visit a nearby park or green area. Document the plants and animals you see. Research one endangered species in your state and create a poster about conservation efforts."
            }
        ]
    },
    {
        "id": 5,
        "title": "Indian Polity and Governance",
        "definitions": {
            "Constitution": "The supreme law of India that defines the structure, principles, and functions of the government and the rights and duties of citizens. Adopted on 26 November 1949, came into effect on 26 January 1950.",
            "Republic": "A form of government where the head of state (President) is elected, not hereditary. India is a sovereign, socialist, secular, democratic republic.",
            "Parliament": "The supreme legislative body of India, consisting of the President, Rajya Sabha (Council of States), and Lok Sabha (House of the People).",
            "Lok Sabha": "The lower house of Parliament, directly elected by the people. Maximum 552 members; currently 543 elected members. The party/coalition with a majority forms the government.",
            "Rajya Sabha": "The upper house of Parliament, representing the states. 245 members (233 elected by state legislatures, 12 nominated by the President for expertise).",
            "President": "The head of state and supreme commander of the armed forces. Elected by an electoral college. Term: 5 years. Powers: executive, legislative, judicial, emergency.",
            "Vice-President": "Second-highest constitutional office. Ex-officio Chairman of the Rajya Sabha. Elected by members of both houses. Term: 5 years.",
            "Prime Minister": "The head of government and leader of the majority party/coalition in the Lok Sabha. Heads the Council of Ministers. The real executive power.",
            "Council of Ministers": "The body of ministers headed by the Prime Minister. Includes Cabinet Ministers, Ministers of State, and Deputy Ministers. Responsible to the Lok Sabha.",
            "Judiciary": "The system of courts that interprets and applies the law. Supreme Court at the top, followed by High Courts and subordinate courts.",
            "Supreme Court": "The highest court in India. 34 judges (1 Chief Justice + 33). Final court of appeal. Guardian of the Constitution.",
            "High Court": "The highest court in a state. Can hear appeals from lower courts. 25 High Courts in India.",
            "Fundamental Rights": "Six basic rights guaranteed to all citizens by the Constitution (Part III): Right to Equality, Freedom, Against Exploitation, Freedom of Religion, Cultural and Educational Rights, Constitutional Remedies.",
            "Directive Principles": "Guidelines for the government to create a just society (Part IV). Not enforceable by courts but fundamental in governance.",
            "Fundamental Duties": "Ten duties of citizens (Part IV-A, added 1976). Not enforceable but morally binding.",
            "Democracy": "A system of government where power rests with the people, exercised through free and fair elections. India is the world's largest democracy.",
            "Federalism": "Division of powers between the central (union) government and state governments. India has a quasi-federal structure.",
            "Secularism": "The state treats all religions equally and has no official state religion. All citizens have the right to profess, practice, and propagate any religion.",
            "Universal Adult Franchise": "The right of all adult citizens (18+) to vote, regardless of caste, creed, gender, or religion.",
            "Election Commission": "An independent body that conducts free and fair elections. Chief Election Commissioner + 2 Election Commissioners.",
            "Panchayati Raj": "The system of local self-government in rural areas. Three-tier: Gram Panchayat (village), Panchayat Samiti (block), Zila Parishad (district).",
            "Municipality": "Local self-government in urban areas. Nagar Panchayat (transitional), Municipal Council (smaller towns), Municipal Corporation (larger cities).",
            "Amendment": "A change to the Constitution. Requires special majority in Parliament. Some amendments also need ratification by half the states.",
            "Bill": "A proposed law presented in Parliament. Types: Ordinary Bill, Money Bill, Constitutional Amendment Bill, Finance Bill.",
            "Ordinary Bill": "A bill on any subject in the Union, State, or Concurrent List. Passed by simple majority in both houses.",
            "Money Bill": "A bill dealing with taxation, government spending, or borrowing. Introduced only in the Lok Sabha. Rajya Sabha can only recommend changes.",
            "Quorum": "The minimum number of members required to be present to conduct business in a house (1/10th of total members).",
            "Zero Hour": "The time in Parliament (after Question Hour) when members raise urgent public matters. Not mentioned in the Constitution.",
            "Question Hour": "The first hour of a parliamentary session when ministers answer questions from members.",
            "No-Confidence Motion": "A motion moved in the Lok Sabha to remove the Council of Ministers. If passed, the government must resign.",
            "Censure Motion": "A motion to criticize a minister or the government for a specific policy/action.",
            "Adjournment Motion": "A motion to discuss a matter of urgent public importance, interrupting normal business."
        },
        "key_concepts": {
            "constitution_overview": "India's Constitution is the longest written constitution in the world (470 articles, 25 parts, 12 schedules originally). Drafted by the Constituent Assembly, chaired by Dr. Rajendra Prasad. Drafting Committee chaired by Dr. B.R. Ambedkar. Adopted 26 Nov 1949, effective 26 Jan 1950. Celebrated as Constitution Day. The Preamble declares India a sovereign, socialist, secular, democratic republic, securing justice, liberty, equality, and fraternity.",
            "parliament_structure": "Bicameral Parliament: President + Rajya Sabha (245 members, 6-year terms, 1/3 retire every 2 years) + Lok Sabha (543 elected + 2 Anglo-Indian nominated, 5-year term). Lok Sabha is more powerful (Money Bills, no-confidence motion). Rajya Sabha represents states and provides continuity.",
            "executive_branch": "Two levels: Union Executive (President, Vice-President, PM, Council of Ministers) and State Executive (Governor, CM, State Council of Ministers). President is the nominal executive; PM and Council are the real executive. Council of Ministers is collectively responsible to the Lok Sabha.",
            "judicial_system": "Integrated judiciary: Supreme Court (Delhi) → High Courts (25) → Subordinate Courts (district and below). Independent judiciary. Supreme Court has original, appellate, and advisory jurisdiction. Judicial review: courts can declare laws unconstitutional. Public Interest Litigation (PIL) allows citizens to approach courts for public causes.",
            "fundamental_rights": "Six rights: (1) Right to Equality (Articles 14-18): equality before law, no discrimination, equality of opportunity, abolition of untouchability and titles. (2) Right to Freedom (19-22): speech, assembly, association, movement, residence, profession; protection of life and personal liberty. (3) Right against Exploitation (23-24): no trafficking, forced labor, child labor. (4) Freedom of Religion (25-28). (5) Cultural and Educational Rights (29-30). (6) Right to Constitutional Remedies (32): move Supreme Court for enforcement (Dr. Ambedkar called it the 'heart and soul' of the Constitution).",
            "directive_principles": "Guidelines for governance (Articles 36-51). Include: equal pay, uniform civil code, village panchayats, protection of environment, promotion of international peace. Not enforceable but guide law-making. Examples: Right to Education (implemented via 86th Amendment), Mid-day Meal Scheme.",
            "fundamental_duties": "Ten duties (Article 51-A, added by 42nd Amendment 1976): respect Constitution, national flag and anthem; cherish ideals of the freedom struggle; protect sovereignty and integrity; defend the country; promote harmony; protect environment; develop scientific temper; safeguard public property; strive for excellence. Not enforceable but morally binding.",
            "election_process": "Elections conducted by the Election Commission. Universal adult suffrage (18+). Lok Sabha elections: every 5 years (or earlier if government falls). State Assembly elections similarly. EVMs (Electronic Voting Machines) used. ECI ensures free and fair elections, enforces Model Code of Conduct.",
            "federal_structure": "India is quasi-federal (federal with unitary bias). Three lists: Union List (defense, foreign affairs, banking), State List (police, health, agriculture), Concurrent List (education, forests). Residuary powers with the Union. During emergencies, the structure becomes more unitary.",
            "local_governance": "73rd Amendment (1992): Panchayati Raj in rural areas (3 tiers). 74th Amendment (1992): Municipalities in urban areas. Reservation for SC/ST and women (1/3 seats). Gram Sabha (village assembly) is the base. Local governance brings democracy to the grassroots level.",
            "constitutional_amendments": "Constitution can be amended under Article 368. Types: (1) Simple majority (like ordinary law), (2) Special majority (2/3 of members present and voting, 50% of total membership), (3) Special majority + ratification by 50% of states (for federal features). Key amendments: 42nd (1976, 'mini-constitution'), 44th (1978, reversed some 42nd changes), 73rd/74th (1992, local governance), 86th (2002, Right to Education), 101st (2016, GST).",
            "preamble_meaning": "The Preamble is the introduction to the Constitution. It declares: Sovereign (independent), Socialist (reducing inequality), Secular (equal treatment of all religions), Democratic (government by people), Republic (elected head of state). Objectives: Justice (social, economic, political), Liberty (thought, expression, belief, faith, worship), Equality (status and opportunity), Fraternity (dignity of individuals, unity and integrity).",
            "president_powers": "Executive: appoints PM, ministers, governors, judges, CAG, EC. Legislative: summons/prorogues Parliament, addresses it, gives assent to bills (or return once), promulgates ordinances. Judicial: pardons/reduces sentences. Emergency: declares national, state, and financial emergencies. Commander-in-Chief of armed forces.",
            "pm_role": "The PM is the real head of government. Selected as leader of the majority party/coalition in Lok Sabha. Heads the Council of Ministers. Allocates portfolios. Chairs key committees (Cabinet Committee on Security, Planning Commission/NITI Aayog). Principal channel of communication between President and Council of Ministers. Can advise President to dissolve Lok Sabha.",
            "judicial_review": "The power of courts to examine the constitutionality of legislative and executive actions. If found violative of the Constitution, they can strike them down. Established in Kesavananda Bharati case (1973). The 'Basic Structure' doctrine: Parliament cannot amend the basic structure of the Constitution. This is a check on legislative power.",
            "emergency_provisions": "Three types: (1) National Emergency (Article 352): war, external aggression, armed rebellion. Fundamental rights (except 20, 21) suspended. (2) State Emergency/President's Rule (356): failure of constitutional machinery in a state. State assembly dissolved/suspended. (3) Financial Emergency (360): threat to financial stability. Never imposed in India so far. National Emergency imposed 1962 (China), 1971 (Pakistan), 1975 (internal).",
            "money_bill_process": "Money Bill (Article 110) deals with taxation, borrowing, expenditure. Introduced only in Lok Sabha, with President's recommendation. Passed by simple majority. Sent to Rajya Sabha for recommendations (14 days). Lok Sabha may accept or reject. If not returned in 14 days, deemed passed. Rajya Sabha cannot amend or reject a Money Bill.",
            "parliament_sessions": "Three sessions: Budget (Feb-May), Monsoon (Jul-Aug), Winter (Nov-Dec). Question Hour, Zero Hour, Starred/Unstarred questions. Adjournment, Censure, No-Confidence motions. Whips ensure party discipline. Quorum: 1/10th of total members.",
            "rights_vs_duties": "Fundamental Rights are enforceable by courts; Fundamental Duties are not. Rights and duties are complementary. Every right has a corresponding duty. The Constitution balances individual freedoms with social responsibilities. Dr. Ambedkar emphasized that rights and duties go together.",
            "secularism_indian": "Indian secularism means the state treats all religions equally (not separation of religion and state as in the West). The state can intervene in religious matters for reform (e.g., banning untouchability). All religions are protected. No state religion. Citizens can practice, profess, and propagate any religion."
        },
        "notable_figures": [
            "Dr. B.R. Ambedkar (1891-1956) - Chairman of the Drafting Committee, 'Father of the Indian Constitution'",
            "Dr. Rajendra Prasad (1884-1963) - Chairman of the Constituent Assembly, first President of India",
            "Jawaharlal Nehru (1889-1964) - First Prime Minister, moved the 'Objectives Resolution' in the Constituent Assembly",
            "Sardar Vallabhbhai Patel (1875-1950) - 'Iron Man of India', integrated princely states, first Deputy PM",
            "S. N. Banerjee (1858-1950) - Member of the Constituent Assembly",
            "Hansa Mehta (1897-1995) - Member of the Drafting Committee, advocated for women's rights",
            "T. T. Krishnamachari (1899-1968) - Member of the Drafting Committee",
            "Alladi Krishnaswamy Ayyar (1881-1953) - Member of the Drafting Committee, legal expert"
        ],
        "important_events": [
            "1946 - Constituent Assembly formed to draft the Constitution",
            "1947 - Independence; Constituent Assembly became sovereign",
            "26 November 1949 - Constitution adopted (celebrated as Constitution Day)",
            "26 January 1950 - Constitution came into effect (celebrated as Republic Day)",
            "1950 - First general elections held (1951-52)",
            "1976 - 42nd Amendment added Fundamental Duties and words 'Socialist, Secular' to Preamble",
            "1992 - 73rd and 74th Amendments established Panchayati Raj and Municipalities",
            "2002 - 86th Amendment made education a fundamental right (Article 21-A)",
            "2016 - 101st Amendment introduced GST",
            "2019 - 103rd Amendment introduced 10% reservation for economically weaker sections"
        ],
        "worked_examples": [
            {"topic": "Constitution", "question": "When was the Indian Constitution adopted and when did it come into effect? Why is 26 January chosen?", "answer": "Adopted on 26 November 1949; came into effect on 26 January 1950. 26 January was chosen to commemorate the 'Purna Swaraj' (Complete Independence) declaration of 1930 by the Indian National Congress."},
            {"topic": "Parliament", "question": "What are the two houses of Parliament? Which one is more powerful and why?", "answer": "Lok Sabha (lower house) and Rajya Sabha (upper house). Lok Sabha is more powerful: Money Bills can only be introduced there; it can pass a no-confidence motion to remove the government; Rajya Sabha's recommendations on Money Bills can be rejected."},
            {"topic": "Fundamental Rights", "question": "Name any four Fundamental Rights. Which right is called the 'heart and soul' of the Constitution?", "answer": "Right to Equality, Right to Freedom, Right against Exploitation, Freedom of Religion, Cultural and Educational Rights, Right to Constitutional Remedies. The Right to Constitutional Remedies (Article 32) is called the 'heart and soul' by Dr. Ambedkar."},
            {"topic": "President vs PM", "question": "What is the difference between the President and the Prime Minister of India?", "answer": "The President is the head of state (nominal executive), elected by an electoral college, with ceremonial powers. The PM is the head of government (real executive), leader of the majority party in Lok Sabha, with actual executive power. The President acts on the advice of the PM and Council of Ministers."},
            {"topic": "Amendment", "question": "How can the Constitution be amended? Name a key amendment.", "answer": "Under Article 368: most amendments need a special majority (2/3 present and voting, 50% total membership) in both houses. Federal amendments also need ratification by 50% of states. Key amendment: 73rd/74th (1992) established local self-government."}
        ],
        "exercises": [
            {"question": "What is the Constitution? Who was the Chairman of the Drafting Committee?", "answer": "The Constitution is the supreme law of India defining the government's structure and citizens' rights. Dr. B.R. Ambedkar was the Chairman of the Drafting Committee."},
            {"question": "Name the three parts of the Indian Parliament.", "answer": "The President, the Rajya Sabha (Council of States), and the Lok Sabha (House of the People)."},
            {"question": "List the six Fundamental Rights.", "answer": "Right to Equality, Right to Freedom, Right against Exploitation, Freedom of Religion, Cultural and Educational Rights, Right to Constitutional Remedies."},
            {"question": "What is the difference between the Lok Sabha and the Rajya Sabha?", "answer": "Lok Sabha: directly elected, 543 members, 5-year term, more powerful (Money Bills, no-confidence). Rajya Sabha: represents states, 245 members, 6-year terms (1/3 retire every 2 years), continuous body."},
            {"question": "Who is the head of state and who is the head of government in India?", "answer": "The President is the head of state; the Prime Minister is the head of government."},
            {"question": "What are Fundamental Duties? How many are there?", "answer": "Fundamental Duties are moral obligations of citizens (Article 51-A). There are 11 duties (10 originally, 11th added by 86th Amendment in 2002). They are not enforceable by courts."},
            {"question": "What is the Panchayati Raj system? Name its three tiers.", "answer": "Local self-government in rural areas (73rd Amendment, 1992). Three tiers: Gram Panchayat (village), Panchayat Samiti (block), Zila Parishad (district)."},
            {"question": "What is the role of the Election Commission?", "answer": "An independent body that conducts free and fair elections (Lok Sabha, Rajya Sabha, State Assemblies, President, Vice-President). Ensures the Model Code of Conduct and uses EVMs."},
            {"question": "What is Judicial Review? Why is it important?", "answer": "The power of courts to examine the constitutionality of laws and government actions. It protects the Constitution and citizens' rights by striking down unconstitutional laws. Established in the Kesavananda Bharati case (1973)."},
            {"question": "What are the three types of emergencies in the Constitution?", "answer": "National Emergency (Article 352), State Emergency/President's Rule (Article 356), and Financial Emergency (Article 360)."}
        ],
        "key_facts": [
            "The Indian Constitution is the longest written constitution in the world.",
            "Dr. B.R. Ambedkar is called the 'Father of the Indian Constitution'.",
            "The Constitution was adopted on 26 November 1949 and came into effect on 26 January 1950.",
            "The Preamble declares India a sovereign, socialist, secular, democratic republic.",
            "There are 25 parts, 12 schedules, and over 470 articles in the Constitution.",
            "The Lok Sabha has 543 elected members; the Rajya Sabha has 245 members.",
            "The Supreme Court has 34 judges (1 Chief Justice + 33).",
            "Universal adult franchise: all citizens 18+ can vote.",
            "The Right to Constitutional Remedies (Article 32) is the 'heart and soul' of the Constitution.",
            "India is the world's largest democracy by population."
        ],
        "enriched_topics": [
            {
                "topic": "The Making of the Indian Constitution",
                "sub_topic": "A Historic Endeavor",
                "detailed_content": "The Indian Constitution was drafted by the Constituent Assembly, formed in 1946. It had 299 members representing diverse regions, religions, and communities. Dr. Rajendra Prasad was the President of the Assembly; Dr. B.R. Ambedkar chaired the Drafting Committee. The Assembly met for 11 sessions over 2 years, 11 months, and 18 days. The Constitution was adopted on 26 November 1949 (celebrated as Constitution Day) and came into effect on 26 January 1950 (Republic Day). The date 26 January was chosen to honor the 1930 'Purna Swaraj' declaration. The Constitution drew from various sources: the Government of India Act 1935 (federal structure), the British Parliament (parliamentary system), the US Constitution (Fundamental Rights, judicial review), the Irish Constitution (Directive Principles), and more. It is a living document, amended over 100 times to adapt to changing needs. The Preamble reflects the vision of the founding fathers: justice, liberty, equality, and fraternity for all citizens.",
                "key_concepts": ["Constituent Assembly", "Drafting Committee", "Ambedkar", "Preamble", "sources of Constitution", "Republic Day", "Constitution Day"],
                "formulas": [],
                "examples": ["Constituent Assembly: 299 members, 11 sessions", "Adopted: 26 Nov 1949; Effective: 26 Jan 1950", "Sources: UK (parliament), US (rights), Ireland (DPSP)"],
                "experiment": "Read the Preamble of the Indian Constitution. Write down its key words (sovereign, socialist, secular, democratic, republic, justice, liberty, equality, fraternity) and explain what each means in your own words."
            },
            {
                "topic": "The Parliamentary System",
                "sub_topic": "How India's Government Works",
                "detailed_content": "India follows a parliamentary (Westminster) system inherited from the British. The executive (PM and Council of Ministers) is responsible to the legislature (Lok Sabha). The President is the nominal head; the PM is the real head. The party/coalition with a majority in the Lok Sabha forms the government. The Council of Ministers is collectively responsible to the Lok Sabha — if the Lok Sabha passes a no-confidence motion, the government must resign. This ensures accountability. The Parliament makes laws, controls finances, and oversees the executive. The opposition plays a crucial role in holding the government accountable. The parliamentary system promotes stability (majority government) and responsiveness (ministers answer to the people's representatives). Features: bicameralism (two houses), question hour, zero hour, debates, motions (no-confidence, censure, adjournment). The system balances efficiency with democratic accountability.",
                "key_concepts": ["parliamentary system", "collective responsibility", "no-confidence motion", "opposition", "accountability", "bicameralism", "Westminster model"],
                "formulas": [],
                "examples": ["PM and Council responsible to Lok Sabha", "No-confidence motion: removes the government", "Question Hour: ministers answer questions"],
                "experiment": "Watch a video of a Parliament session (Question Hour or a debate). Note how ministers respond to questions and how the opposition challenges the government. Write a short summary of what you observed."
            },
            {
                "topic": "Fundamental Rights and Duties",
                "sub_topic": "Citizenship in a Democracy",
                "detailed_content": "Fundamental Rights (Part III, Articles 12-35) are guaranteed to all citizens and are enforceable by courts. They protect individual liberty and dignity against state overreach. The six rights: Equality (Articles 14-18), Freedom (19-22), Against Exploitation (23-24), Religion (25-28), Cultural and Educational (29-30), and Constitutional Remedies (32). The Right to Constitutional Remedies allows citizens to move the Supreme Court (Article 32) or High Courts (Article 226) for enforcement through writs (Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo Warranto). Fundamental Duties (Article 51-A) are moral obligations — respect the Constitution, protect sovereignty, promote harmony, protect the environment, etc. They are not enforceable but guide citizens. Rights and duties are two sides of the same coin: enjoying rights entails respecting the rights of others and fulfilling duties. The 44th Amendment (1978) removed the Right to Property from Fundamental Rights (now a legal right under Article 300-A).",
                "key_concepts": ["Fundamental Rights", "Fundamental Duties", "writs", "Supreme Court", "Article 32", "Right to Property", "enforceability"],
                "formulas": [],
                "examples": ["Writ of Habeas Corpus: produce a detained person before court", "Right to Education (Article 21-A): free education for 6-14 years", "Duty to protect environment (Article 51-A(g))"],
                "experiment": "List your Fundamental Rights and Duties. For each right, identify a corresponding duty. Discuss with classmates how rights and duties are interconnected in daily life."
            }
        ]
    },
    {
        "id": 6,
        "title": "Indian Economy and Development",
        "definitions": {
            "Economy": "The system of production, distribution, and consumption of goods and services in a country or region.",
            "GDP (Gross Domestic Product)": "The total value of all final goods and services produced within a country in a year. A measure of economic size and growth.",
            "GNP (Gross National Product)": "GDP plus net income from abroad (income earned by citizens overseas minus income earned by foreigners domestically).",
            "Per Capita Income": "The average income per person, calculated by dividing the national income by the population. A measure of living standards.",
            "Inflation": "A sustained increase in the general price level of goods and services, reducing purchasing power.",
            "Deflation": "A sustained decrease in the general price level (opposite of inflation).",
            "Recession": "A period of temporary economic decline, typically identified by a fall in GDP in two successive quarters.",
            "Fiscal Policy": "Government's use of taxation and spending to influence the economy (budget, taxes, subsidies).",
            "Monetary Policy": "The Reserve Bank of India's control of money supply and interest rates to manage inflation and growth.",
            "Budget": "The government's annual financial statement of expected revenue and expenditure. Presented on 1 February.",
            "Revenue Budget": "The part of the budget dealing with regular government income (taxes, non-tax revenue) and expenditure (salaries, subsidies).",
            "Capital Budget": "The part of the budget dealing with capital receipts (loans, disinvestment) and capital expenditure (infrastructure, loans to states).",
            "Deficit Budget": "When government expenditure exceeds revenue. Common in India.",
            "Fiscal Deficit": "The difference between the government's total expenditure and its total receipts (excluding borrowings).",
            "Tax": "A compulsory contribution to state revenue, levied by the government. Types: Direct (income tax, corporate tax) and Indirect (GST, excise, customs).",
            "Direct Tax": "A tax paid directly by an individual or organization to the government (income tax, wealth tax, corporate tax). The burden cannot be shifted.",
            "Indirect Tax": "A tax collected by an intermediary (seller) from the person who bears the ultimate economic burden (GST, excise duty, customs duty). The burden can be shifted to consumers.",
            "GST (Goods and Services Tax)": "A comprehensive indirect tax on the manufacture, sale, and consumption of goods and services. Implemented on 1 July 2017. Replaced multiple taxes (VAT, excise, service tax). 'One Nation, One Tax'.",
            "RBI (Reserve Bank of India)": "The central bank of India, established in 1935. Controls monetary policy, issues currency, regulates banks, and manages foreign exchange.",
            "Repo Rate": "The rate at which the RBI lends money to commercial banks. A tool to control inflation (higher repo rate → less borrowing → less inflation).",
            "Reverse Repo Rate": "The rate at which the RBI borrows money from commercial banks.",
            "CRR (Cash Reserve Ratio)": "The percentage of a bank's total deposits that must be kept with the RBI. Controls money supply.",
            "SLR (Statutory Liquidity Ratio)": "The percentage of deposits that banks must maintain in the form of liquid assets (gold, government securities).",
            "SEBI (Securities and Exchange Board of India)": "Regulates the stock market and protects investors. Established in 1988, statutory powers in 1992.",
            "Stock Market": "A marketplace where shares of publicly listed companies are bought and sold. BSE (Bombay Stock Exchange, 1875) and NSE (National Stock Exchange, 1992) are the main exchanges.",
            "Sensex": "The index of 30 large, well-established companies on the BSE. A barometer of the Indian stock market.",
            "Nifty": "The index of 50 large companies on the NSE.",
            "Agriculture": "The primary sector of the economy, involving farming, livestock, fishing, and forestry. Employs ~45% of India's workforce.",
            "Industry": "The secondary sector, involving manufacturing and processing. Includes heavy industry, textiles, IT, etc.",
            "Services Sector": "The tertiary sector, involving services (banking, IT, tourism, education, healthcare). Contributes ~55% to India's GDP.",
            "Green Revolution": "The introduction of high-yielding variety (HYV) seeds, chemical fertilizers, and irrigation in the 1960s, dramatically increasing food grain production.",
            "White Revolution (Operation Flood)": "The dairy development program (1970s) that made India the world's largest milk producer. Led by Dr. Verghese Kurien.",
            "Liberalization": "The opening up of the economy (1991 reforms) by reducing government controls, lowering tariffs, and encouraging private and foreign investment.",
            "Privatization": "The transfer of ownership and management of public sector enterprises to the private sector.",
            "Globalization": "The integration of the Indian economy with the world economy through trade, investment, and technology flows.",
            "Poverty Line": "The minimum level of income deemed adequate. People below this line are considered poor. India uses the Tendulkar Committee methodology.",
            "BPL (Below Poverty Line)": "Families whose income is below the poverty line. Eligible for government welfare schemes.",
            "Human Development Index (HDI)": "A UN measure of a country's development based on life expectancy, education, and per capita income.",
            "Sustainable Development": "Development that meets present needs without compromising the ability of future generations to meet their own needs.",
            "Make in India": "A government initiative (2014) to promote manufacturing and attract foreign investment.",
            "Digital India": "A program (2015) to transform India into a digitally empowered society with e-governance, broadband connectivity, and digital literacy.",
            "Startup India": "A program (2016) to promote entrepreneurship and innovation by supporting startups with funding, tax benefits, and regulatory ease.",
            "MGNREGA": "Mahatma Gandhi National Rural Employment Guarantee Act (2005). Guarantees 100 days of wage employment per year to rural households."
        },
        "key_concepts": {
            "gdp_growth": "India's GDP is one of the largest in the world (5th largest by nominal GDP, 3rd by PPP). Growth rate has been ~6-7% in recent years. GDP measures economic activity; higher GDP means more goods and services produced. Per capita GDP indicates average living standards. India's GDP sectors: Services (~55%), Industry (~25%), Agriculture (~18%).",
            "three_sectors": "Primary (agriculture, mining, fishing) — provides raw materials. Secondary (manufacturing, construction) — processes raw materials. Tertiary (services: banking, IT, transport, education) — provides services. As economies develop, the share of the primary sector falls and the tertiary sector rises. India is unique: the services sector dominates while a large portion still depends on agriculture.",
            "fiscal_vs_monetary": "Fiscal policy (government): controls taxation and spending. A deficit budget (spending > revenue) stimulates growth but increases debt. Monetary policy (RBI): controls money supply and interest rates. To control inflation, RBI raises repo rate (borrowing becomes expensive, spending falls). To boost growth, RBI lowers repo rate (borrowing cheap, spending rises). Both work together for economic stability.",
            "taxation_system": "Direct taxes (income tax, corporate tax, capital gains tax) are paid directly to the government by individuals and companies. Progressive (higher income → higher rate). Indirect taxes (GST, excise, customs) are levied on goods and services; collected by sellers and passed to the government. GST (2017) unified multiple indirect taxes into one. GST slabs: 5%, 12%, 18%, 28% (plus cess on luxury items). Tax revenue funds public services (education, healthcare, infrastructure).",
            "budget_process": "The Union Budget is presented by the Finance Minister on 1 February. It has two parts: Revenue Budget (regular income and expenditure) and Capital Budget (loans, investments, infrastructure). Key components: tax revenue, non-tax revenue, grants, expenditure on defense, education, health, subsidies, interest payments. The budget is debated and voted on in Parliament. A deficit budget is common (expenditure > revenue), financed by borrowings (internal and external).",
            "rbi_functions": "The RBI is India's central bank. Functions: (1) Issuer of currency (prints and distributes notes and coins). (2) Banker to the government (manages government accounts). (3) Banker's bank (regulates commercial banks, lender of last resort). (4) Controller of credit (monetary policy: repo rate, CRR, SLR). (5) Manager of foreign exchange. (6) Supervisor of the banking system. The Monetary Policy Committee (MPC) sets the repo rate.",
            "green_revolution": "Launched in 1966-67 by M.S. Swaminathan and others. Introduced HYV seeds (wheat, rice), chemical fertilizers, pesticides, and expanded irrigation. Result: India became self-sufficient in food grains, ending dependence on imports. Punjab, Haryana, and western UP benefited most. Criticisms: environmental damage (soil degradation, water depletion), regional imbalance, increased inequality. Despite criticisms, it transformed India from a food-deficit to a food-surplus nation.",
            "economic_reforms_1991": "In 1991, India faced a balance of payments crisis (foreign reserves barely covered 3 weeks of imports). PM P.V. Narasimha Rao and Finance Minister Manmohan Singh introduced landmark reforms: Liberalization (reduced licensing, lower tariffs, easier business), Privatization (disinvestment in PSUs), Globalization (opened to foreign investment and trade). The 'License Raj' was dismantled. These reforms accelerated growth, integrated India with the global economy, and led to the rise of the IT sector. Critics argue reforms increased inequality; supporters credit them with lifting millions out of poverty.",
            "poverty_alleviation": "India has made significant progress in poverty reduction (poverty rate fell from ~45% in 1994 to ~22% in 2011, and lower since). Programs: MGNREGA (100 days of rural employment), PM Awas Yojana (housing), PM Jan Dhan Yojana (banking), PM Ujjwala Yojana (cooking gas), Mid-day Meal Scheme (school nutrition), Public Distribution System (subsidized food). Direct Benefit Transfer (DBT) delivers subsidies directly to bank accounts, reducing leakage. Challenges remain: unemployment, inflation, regional disparities.",
            "digital_economy": "India's digital transformation: Jio revolutionized mobile internet (cheap data), UPI (Unified Payments Interface) made digital payments ubiquitous, Aadhaar enabled identity-based service delivery, Digital India initiative expanded broadband and e-governance. India is the world's largest digital payment market by volume. E-commerce (Flipkart, Amazon India), fintech, and edtech have boomed. Digital literacy and internet penetration are growing rapidly, especially in rural areas.",
            "startup_ecosystem": "India has the 3rd largest startup ecosystem (after US and China). Startup India (2016) provides tax benefits, funding (Fund of Funds), and regulatory ease. Notable startups: Flipkart, Paytm, Zomato, Ola, Byju's, Swiggy. Many have become 'unicorns' (valued over $1 billion). Startups drive innovation, job creation, and economic growth. Challenges: funding, regulation, competition, profitability.",
            "sustainable_development": "India faces the challenge of balancing growth with environmental sustainability. Initiatives: International Solar Alliance (promoting solar energy), National Action Plan on Climate Change, renewable energy targets (175 GW by 2022, 500 GW by 2030), Swachh Bharat (cleanliness), afforestation programs. Sustainable Development Goals (SDGs): India is committed to the UN's 17 SDGs by 2030. Green finance, electric vehicles, and circular economy are emerging trends. Climate change poses a major threat (extreme weather, water scarcity).",
            "inflation_control": "Inflation erodes purchasing power. India uses the Consumer Price Index (CPI) to measure inflation. The RBI targets inflation at 4% (±2%). Tools: repo rate (raise to reduce inflation), CRR/SLR (increase to reduce money supply), open market operations (sell bonds to absorb liquidity). Supply-side measures: improve food supply chains, release buffer stocks, reduce import duties on essential items. High inflation hurts the poor most (food and fuel are a large part of their spending).",
            "banking_system": "India has a two-tier banking system: RBI (central bank) and commercial banks (public sector like SBI, private sector like HDFC, foreign banks). Public sector banks dominate. Functions: accept deposits, provide loans, facilitate payments, transfer money. Recent reforms: consolidation of public banks, Insolvency and Bankruptcy Code (IBC) to resolve bad loans, digital banking (mobile apps, UPI). Challenges: non-performing assets (NPAs/bad loans), financial inclusion, cybersecurity.",
            "international_trade": "India is a major trading nation. Exports: IT services, petroleum products, gems and jewelry, textiles, pharmaceuticals, agricultural products. Imports: crude oil, gold, electronics, machinery. Major trading partners: US, China, UAE, EU. Trade agreements: WTO, bilateral FTAs. India runs a trade deficit (imports > exports) due to oil imports. 'Make in India' and 'Atmanirbhar Bharat' (self-reliant India) aim to boost manufacturing and reduce dependence on imports.",
            "employment_challenges": "India adds ~12 million people to the workforce annually. Challenges: creating enough jobs, skill mismatch, informal sector dominance (90% of workers), underemployment, gender gap in labor force participation. Schemes: Skill India (vocational training), Stand Up India (loans for SC/ST/women entrepreneurs), PM Vishwakarma (traditional artisans). The gig economy (ride-sharing, delivery) is growing. Quality employment (formal, with benefits) remains a challenge."
        },
        "notable_figures": [
            "M.S. Swaminathan (1925-2023) - 'Father of the Green Revolution' in India",
            "Dr. Verghese Kurien (1921-2012) - 'Father of the White Revolution' (Operation Flood)",
            "Manmohan Singh (1932-2024) - Finance Minister (1991) who led economic reforms; later PM",
            "P. V. Narasimha Rao (1921-2004) - PM who implemented the 1991 economic reforms",
            "Amartya Sen (1933-) - Nobel Laureate in Economics, worked on poverty and famine",
            "C. Rangarajan (1938-) - Economist, former RBI Governor and Finance Commission chairman",
            "Raghuram Rajan (1963-) - Former RBI Governor, economist",
            "N. R. Narayana Murthy (1946-) - Co-founder of Infosys, pioneer of India's IT industry"
        ],
        "important_events": [
            "1935 - Reserve Bank of India established",
            "1951 - First Five-Year Plan launched (planned economic development)",
            "1966 - Green Revolution began (HYV seeds, fertilizers, irrigation)",
            "1970 - Operation Flood (White Revolution) launched",
            "1991 - Economic liberalization reforms (LPG: Liberalization, Privatization, Globalization)",
            "2005 - MGNREGA enacted (rural employment guarantee)",
            "2014 - Make in India and Startup India launched",
            "2016 - Demonetization (500 and 1000 rupee notes withdrawn)",
            "1 July 2017 - GST implemented (one nation, one tax)",
            "2020 - COVID-19 pandemic caused economic contraction (-7.3% GDP)"
        ],
        "worked_examples": [
            {"topic": "GDP", "question": "What is GDP? How is it different from GNP?", "answer": "GDP (Gross Domestic Product) is the total value of goods and services produced within a country in a year. GNP (Gross National Product) = GDP + net income from abroad. GDP measures domestic production; GNP measures income earned by a country's citizens (including abroad)."},
            {"topic": "GST", "question": "What is GST? When was it implemented? What problem did it solve?", "answer": "GST (Goods and Services Tax) is a comprehensive indirect tax on goods and services. Implemented on 1 July 2017. It replaced multiple taxes (VAT, excise, service tax, etc.), creating 'One Nation, One Tax, One Market'. It simplified taxation, reduced cascading (tax on tax), and created a unified national market."},
            {"topic": "1991 Reforms", "question": "Why did India introduce economic reforms in 1991? What were they?", "answer": "India faced a balance of payments crisis (foreign reserves covered only 3 weeks of imports). Reforms: Liberalization (reduced licensing, tariffs), Privatization (disinvestment in PSUs), Globalization (opened to foreign investment). Led by PM P.V. Narasimha Rao and Finance Minister Manmohan Singh. They accelerated growth and integrated India with the global economy."},
            {"topic": "RBI", "question": "What is the role of the Reserve Bank of India? How does it control inflation?", "answer": "The RBI is India's central bank. It issues currency, acts as banker to the government and banks, and controls monetary policy. To control inflation, it raises the repo rate (makes borrowing expensive, reducing spending and demand). It also adjusts CRR and SLR to control money supply."},
            {"topic": "Green Revolution", "question": "What was the Green Revolution? Who is called its father? What were its benefits and drawbacks?", "answer": "The Green Revolution (1966) introduced HYV seeds, fertilizers, and irrigation, dramatically increasing food grain production. M.S. Swaminathan is its father. Benefits: food self-sufficiency, ended imports. Drawbacks: environmental damage, regional imbalance, increased inequality."}
        ],
        "exercises": [
            {"question": "What is GDP? Why is it an important economic indicator?", "answer": "GDP (Gross Domestic Product) is the total value of goods and services produced in a country in a year. It measures economic size and growth. Higher GDP indicates a stronger economy and more production."},
            {"question": "Name the three sectors of the economy. Which sector contributes the most to India's GDP?", "answer": "Primary (agriculture), Secondary (industry), Tertiary (services). The services sector contributes the most (~55%) to India's GDP."},
            {"question": "What is the difference between direct and indirect taxes? Give an example of each.", "answer": "Direct tax: paid directly to the government (income tax, corporate tax). Indirect tax: levied on goods and services, collected by sellers (GST, excise). The burden of indirect tax can be shifted to consumers."},
            {"question": "What is the Reserve Bank of India? Name two of its functions.", "answer": "The RBI is India's central bank (established 1935). Functions: issues currency, controls monetary policy (repo rate, CRR, SLR), acts as banker to the government and banks, regulates the banking system."},
            {"question": "What was the Green Revolution? Name two of its impacts.", "answer": "The Green Revolution (1966) introduced HYV seeds, fertilizers, and irrigation, increasing food grain production. Impacts: India became food self-sufficient; environmental damage (soil degradation, water depletion)."},
            {"question": "What are the 1991 economic reforms? Who led them?", "answer": "The 1991 reforms (LPG: Liberalization, Privatization, Globalization) opened the Indian economy. Led by PM P.V. Narasimha Rao and Finance Minister Manmohan Singh during a balance of payments crisis."},
            {"question": "What is GST? When was it implemented?", "answer": "GST (Goods and Services Tax) is a comprehensive indirect tax on goods and services. Implemented on 1 July 2017. It replaced multiple taxes, creating 'One Nation, One Tax, One Market'."},
            {"question": "What is MGNREGA? What does it guarantee?", "answer": "MGNREGA (Mahatma Gandhi National Rural Employment Guarantee Act, 2005) guarantees 100 days of wage employment per year to rural households. It aims to provide livelihood security."},
            {"question": "What is inflation? How does the RBI control it?", "answer": "Inflation is a sustained increase in the general price level. The RBI controls it by raising the repo rate (making borrowing expensive, reducing demand), increasing CRR/SLR, and conducting open market operations."},
            {"question": "What is the Digital India initiative? Name two of its components.", "answer": "Digital India (2015) aims to transform India into a digitally empowered society. Components: broadband connectivity, e-governance, digital literacy, UPI (digital payments), Aadhaar-based services."}
        ],
        "key_facts": [
            "India is the 5th largest economy in the world by nominal GDP.",
            "The services sector contributes ~55% to India's GDP.",
            "The RBI was established in 1935 and is India's central bank.",
            "GST was implemented on 1 July 2017, replacing multiple indirect taxes.",
            "The Green Revolution began in 1966 and made India food self-sufficient.",
            "The 1991 economic reforms (LPG) were led by P.V. Narasimha Rao and Manmohan Singh.",
            "India has the 3rd largest startup ecosystem in the world.",
            "MGNREGA guarantees 100 days of wage employment to rural households.",
            "The repo rate is the rate at which the RBI lends to commercial banks.",
            "India's poverty rate has fallen significantly over the past three decades."
        ],
        "enriched_topics": [
            {
                "topic": "The 1991 Economic Reforms",
                "sub_topic": "Transforming India's Economy",
                "detailed_content": "In 1991, India faced a severe balance of payments crisis. Foreign exchange reserves fell to just $1.2 billion, enough for only 3 weeks of imports. The government had to pledge gold to secure a loan. In this context, PM P.V. Narasimha Rao and Finance Minister Manmohan Singh introduced landmark reforms. The three pillars: Liberalization (L) — removed the 'License Raj' (mandatory permits for business), reduced tariffs and quotas, simplified regulations, encouraged private enterprise. Privatization (P) — reduced the role of the public sector, disinvested in PSUs, allowed private competition in previously reserved sectors. Globalization (G) — opened the economy to foreign investment (FDI), reduced import restrictions, integrated with the global economy. The reforms accelerated GDP growth from ~4% to 6-8%. They led to the rise of the IT sector, consumerism, and a middle class. Critics argue reforms increased inequality and hurt small industries. However, they are widely credited with transforming India into one of the world's fastest-growing major economies and lifting millions out of poverty.",
                "key_concepts": ["1991 reforms", "liberalization", "privatization", "globalization", "License Raj", "FDI", "balance of payments crisis"],
                "formulas": [],
                "examples": ["License Raj removed: businesses no longer need permits", "FDI limits raised: foreign companies can invest", "IT sector boom: Infosys, Wipro, TCS grew globally"],
                "experiment": "Compare India's economy before and after 1991. Research GDP growth rates, foreign reserves, and the number of companies. Create a timeline of key economic events from 1991 to today."
            },
            {
                "topic": "GST: One Nation, One Tax",
                "sub_topic": "Tax Reform in India",
                "detailed_content": "Before GST, India had a complex web of indirect taxes: central excise duty, service tax, VAT (state-level), octroi, entry tax, etc. This created a 'cascading effect' (tax on tax) and fragmented the national market. GST (Goods and Services Tax), implemented on 1 July 2017, replaced these with a single, comprehensive tax. It is a destination-based consumption tax (tax goes to the state where goods/services are consumed). GST has four slabs: 5%, 12%, 18%, 28% (plus cess on luxury/sin goods). Essential items (food, agriculture) are mostly exempt or at 0%. GST is administered by the GST Council (Union Finance Minister + State Finance Ministers). Benefits: simplified taxation, reduced cascading, unified national market, easier inter-state trade, wider tax base, increased compliance (via digital filing). Challenges: initial compliance burden, technical issues with the portal, multiple slabs (some argue for a simpler structure), impact on small businesses (though they are mostly exempt below a threshold). GST is one of the most significant tax reforms since independence.",
                "key_concepts": ["GST", "indirect tax", "cascading effect", "GST Council", "slabs", "one nation one tax", "digital filing"],
                "formulas": [],
                "examples": ["GST slabs: 5%, 12%, 18%, 28%", "Before GST: excise + VAT + service tax (cascading)", "After GST: single tax, input tax credit available"],
                "experiment": "Calculate the price of a product with and without GST. Show how input tax credit reduces the final cost under GST. Interview a local shopkeeper about how GST has affected their business."
            },
            {
                "topic": "Digital India and the Digital Economy",
                "sub_topic": "Technology-Driven Transformation",
                "detailed_content": "Digital India (launched 2015) aims to transform India into a digitally empowered society and knowledge economy. Key pillars: broadband highways (connect all villages), universal access to mobile phones, e-governance (online government services), e-Kranti (digital delivery of services), digital literacy, and IT for jobs. The Jio revolution (2016) made mobile data cheap, bringing hundreds of millions online. UPI (Unified Payments Interface) revolutionized digital payments — India is the world's largest digital payment market by volume. Aadhaar (biometric ID) enables identity-based service delivery, reducing leakage in welfare schemes. Other initiatives: Digital Locker (document storage), e-Sign, Common Service Centres (rural internet access). The digital economy has spurred growth in e-commerce (Flipkart, Amazon), fintech (Paytm, PhonePe), edtech (Byju's), and healthtech. Challenges: digital divide (rural-urban, gender), cybersecurity, data privacy, digital literacy. Digital India is reshaping how Indians access services, conduct business, and participate in the economy.",
                "key_concepts": ["Digital India", "UPI", "Aadhaar", "e-governance", "digital payments", "Jio", "digital divide"],
                "formulas": [],
                "examples": ["UPI: billions of transactions monthly", "Jio: cheap data brought 400M+ users online", "Aadhaar: 1.3B+ biometric IDs"],
                "experiment": "Track your family's digital transactions in a week (UPI, online shopping, bill payments). Discuss how digital technology has changed daily life. Research the digital divide in rural vs urban India."
            }
        ]
    },
    {
        "id": 7,
        "title": "Science and Technology",
        "definitions": {
            "Science": "The systematic study of the natural world through observation and experiment. It seeks to understand how the universe works.",
            "Technology": "The application of scientific knowledge for practical purposes, especially in industry and everyday life.",
            "Artificial Intelligence (AI)": "The simulation of human intelligence by machines — learning, reasoning, problem-solving, perception, and language understanding.",
            "Machine Learning (ML)": "A subset of AI where machines learn from data without being explicitly programmed. Algorithms improve with experience.",
            "Deep Learning": "A subset of ML using neural networks with many layers to model complex patterns (e.g., image and speech recognition).",
            "Robotics": "The design, construction, and use of robots — machines that can perform tasks automatically or under human control.",
            "Internet of Things (IoT)": "A network of physical devices (appliances, vehicles, sensors) connected to the internet, collecting and exchanging data.",
            "Blockchain": "A decentralized, digital ledger that records transactions across many computers. Secure, transparent, and tamper-proof. Basis of cryptocurrencies.",
            "Cryptocurrency": "A digital currency using cryptography for security, operating on a blockchain (e.g., Bitcoin, Ethereum).",
            "Big Data": " Extremely large datasets that can be analyzed computationally to reveal patterns, trends, and associations.",
            "Cloud Computing": "The delivery of computing services (storage, processing, software) over the internet ('the cloud') instead of local servers.",
            "5G": "The fifth generation of mobile network technology. Faster speeds, lower latency, and support for more connected devices than 4G.",
            "Biotechnology": "The use of living systems and organisms to develop or make products (e.g., genetically modified crops, medicines).",
            "Genetic Engineering": "The direct manipulation of an organism's genes using biotechnology (e.g., CRISPR, GMOs).",
            "Nanotechnology": "The manipulation of matter at the atomic and molecular scale (1-100 nanometers) to create new materials and devices.",
            "Renewable Energy": "Energy from sources that are naturally replenished: solar, wind, hydro, geothermal, biomass.",
            "Solar Energy": "Energy from the sun, harnessed using solar panels (photovoltaic cells) or solar thermal systems.",
            "Wind Energy": "Energy from wind, harnessed using wind turbines to generate electricity.",
            "Nuclear Energy": "Energy released from nuclear reactions (fission or fusion). Used to generate electricity in nuclear power plants.",
            "Space Technology": "Technology used for space exploration, satellite communication, and research (rockets, satellites, space stations).",
            "Satellite": "An object placed into orbit around a celestial body. Communication, weather, navigation, and remote sensing satellites serve various purposes.",
            "ISRO (Indian Space Research Organisation)": "India's space agency, established in 1969. Responsible for space research, satellite launches, and space exploration.",
            "Rockets": "Vehicles that obtain thrust from a rocket engine, used to launch satellites and spacecraft into space.",
            "Remote Sensing": "The acquisition of information about an object or area from a distance, typically using satellites or aircraft.",
            "GPS (Global Positioning System)": "A satellite-based navigation system that provides location and time information anywhere on Earth.",
            "Telemedicine": "The remote diagnosis and treatment of patients using telecommunications technology (video calls, remote monitoring).",
            "E-Health": "Healthcare practices supported by electronic processes and communication (electronic health records, health apps).",
            "3D Printing": "A process of creating three-dimensional objects from a digital file by adding material layer by layer (additive manufacturing).",
            "Virtual Reality (VR)": "A computer-generated simulation of a 3D environment that can be interacted with using special electronic equipment (headsets).",
            "Augmented Reality (AR)": "A technology that overlays digital information (images, text) onto the real world, viewed through a device (phone, glasses).",
            "Autonomous Vehicles": "Self-driving cars or vehicles that use sensors, AI, and GPS to navigate without human input.",
            "Electric Vehicle (EV)": "A vehicle powered by an electric motor and battery, producing zero tailpipe emissions.",
            "Green Technology": "Technology that is environmentally friendly and helps conserve natural resources (renewable energy, recycling, energy efficiency).",
            "Sustainable Technology": "Technology designed to meet present needs without compromising future generations (renewable, efficient, recyclable).",
            "Scientific Method": "A systematic approach to research: observation, hypothesis, experiment, analysis, conclusion.",
            "Hypothesis": "A proposed explanation for a phenomenon, tested through experiments.",
            "Innovation": "The introduction of new ideas, methods, or products. The practical application of inventions.",
            "Invention": "The creation of a new device, method, or process (e.g., the telephone, the light bulb).",
            "Research and Development (R&D)": "Activities aimed at creating new knowledge, products, or processes."
        },
        "key_concepts": {
            "ai_ml_dl": "AI (Artificial Intelligence) enables machines to mimic human intelligence. ML (Machine Learning) is a subset where machines learn from data. Deep Learning uses neural networks (inspired by the human brain) with many layers to solve complex problems. Applications: voice assistants (Siri, Alexa), recommendation systems (Netflix, YouTube), self-driving cars, medical diagnosis, fraud detection. AI is transforming industries but raises ethical concerns (job displacement, bias, privacy).",
            "internet_of_things": "IoT connects everyday devices (thermostats, lights, refrigerators, cars, wearables) to the internet, allowing them to send and receive data. Smart homes, smart cities, industrial IoT (Industry 4.0), and healthcare monitoring are key applications. Benefits: convenience, efficiency, data-driven decisions. Challenges: security (vulnerable devices), privacy, interoperability. Billions of devices are expected to be connected.",
            "blockchain_cryptocurrency": "Blockchain is a decentralized, digital ledger. Each 'block' contains a batch of transactions, linked to the previous block (chain). It is secure (cryptographic hashing), transparent (all participants see the ledger), and tamper-proof (altering a block requires changing all subsequent blocks). Cryptocurrencies (Bitcoin, Ethereum) use blockchain for secure, decentralized transactions without a central bank. Applications: finance (payments, remittances), supply chain (tracking), voting, healthcare records. Challenges: volatility, energy consumption, regulation.",
            "cloud_computing": "Cloud computing delivers computing services over the internet. Types: Infrastructure as a Service (IaaS — servers, storage), Platform as a Service (PaaS — development platforms), Software as a Service (SaaS — applications like Gmail, Google Docs). Benefits: cost-effective (no hardware investment), scalable, accessible from anywhere, automatic updates. Providers: AWS, Microsoft Azure, Google Cloud. Used by businesses and individuals for storage, backup, collaboration, and running applications.",
            "renewable_energy": "Renewable energy comes from natural sources that replenish: solar (sun), wind (air currents), hydro (water), geothermal (heat from Earth), biomass (organic matter). Benefits: clean (low emissions), sustainable, reduces dependence on fossil fuels. India aims for 500 GW of renewable capacity by 2030. Solar power is growing rapidly (International Solar Alliance led by India). Challenges: intermittency (sun doesn't always shine), storage (batteries), initial cost. Transition to renewables is critical for combating climate change.",
            "space_program": "India's space program, led by ISRO (est. 1969), is one of the most cost-effective in the world. Achievements: Chandrayaan-1 (2008, Moon), Mangalyaan (2014, Mars — first country to succeed on first attempt), Chandrayaan-3 (2023, soft-landed on the Moon's south pole), Gaganyaan (upcoming human spaceflight). ISRO launches satellites for communication, weather, navigation (NavIC), and remote sensing. The PSLV and GSLV rockets are reliable launch vehicles. Space technology benefits: communication, disaster management, agriculture, national security.",
            "biotechnology_healthcare": "Biotechnology uses living organisms to develop products. Applications: genetically modified (GM) crops (Bt cotton, Bt brinjal) for higher yield and pest resistance; medicines (insulin, vaccines) produced using recombinant DNA technology; gene therapy; stem cell research; CRISPR gene editing. The COVID-19 vaccines (Covishield, Covaxin) were developed using biotechnology. Biotechnology holds promise for curing genetic diseases, improving agriculture, and producing biofuels. Ethical concerns: GM foods, gene editing, cloning.",
            "nanotechnology": "Nanotechnology manipulates matter at the atomic/molecular scale (1-100 nm). At this scale, materials have unique properties. Applications: medicine (targeted drug delivery, cancer treatment), electronics (smaller, faster chips), materials (stronger, lighter), energy (solar cells, batteries), environment (water purification). Nanoparticles are used in sunscreens, stain-resistant fabrics, and medical imaging. Potential risks: toxicity, environmental impact (still being studied).",
            "5g_technology": "5G is the 5th generation of mobile networks. Key features: faster speeds (up to 100x 4G), lower latency (near real-time), and support for massive device connectivity. Applications: autonomous vehicles, remote surgery, smart cities, industrial automation, augmented/virtual reality. 5G enables the IoT at scale. Challenges: infrastructure (more cell towers), cost, security, health concerns (being studied). India launched 5G in 2022.",
            "digital_india_tech": "India's digital transformation: UPI (digital payments), Aadhaar (biometric ID), Jio (cheap internet), Digital India initiative. India is a global leader in digital public infrastructure. Tech startups (Flipkart, Paytm, Byju's) have flourished. The IT sector (Bangalore, Hyderabad, Pune) is a major employer and exporter. 'Make in India' and 'Startup India' promote manufacturing and innovation. Challenges: digital divide, skill gap, cybersecurity.",
            "scientific_method": "The scientific method is a systematic approach: (1) Observation (notice a phenomenon), (2) Question (ask why), (3) Hypothesis (propose an explanation), (4) Experiment (test the hypothesis), (5) Analysis (interpret data), (6) Conclusion (accept, reject, or modify the hypothesis). It is the foundation of scientific inquiry. Reproducibility (others can repeat the experiment) and peer review (experts evaluate the work) ensure reliability. This method has driven all scientific progress.",
            "ev_sustainability": "Electric Vehicles (EVs) are powered by batteries and electric motors, producing zero tailpipe emissions. Benefits: reduced air pollution, lower operating costs, energy efficiency. Challenges: battery cost, charging infrastructure, battery disposal. India promotes EVs through FAME (Faster Adoption and Manufacturing of Electric Vehicles) scheme. Green technology (renewable energy, energy efficiency, recycling) is essential for sustainable development. The transition to EVs and renewables is critical for combating climate change.",
            "3d_printing_additive": "3D printing (additive manufacturing) creates objects layer by layer from a digital file. Applications: prototyping, healthcare (prosthetics, dental implants, tissue engineering), aerospace (lightweight parts), construction (houses), education. Benefits: customization, reduced waste, rapid prototyping. Limitations: speed, material constraints, size. 3D printing is revolutionizing manufacturing and enabling personalized products.",
            "vr_ar_mixed": "VR (Virtual Reality) creates a fully immersive digital environment (via headsets). Applications: gaming, training (flight simulators, medical surgery), virtual tours, education. AR (Augmented Reality) overlays digital information on the real world (via phones or glasses). Applications: navigation, retail (trying clothes), gaming (Pokémon GO), maintenance. MR (Mixed Reality) blends VR and AR. These technologies are transforming entertainment, education, and industry.",
            "cybersecurity": "Cybersecurity protects computers, networks, and data from digital attacks (hacking, malware, phishing, ransomware). As the world digitizes, cyber threats increase. Measures: firewalls, antivirus, encryption, strong passwords, two-factor authentication, regular updates. India's National Cyber Security Policy aims to protect infrastructure and citizens. Cybersecurity is critical for businesses, governments, and individuals. Awareness and training are essential to prevent attacks.",
            "isro_achievements": "ISRO (est. 1969) is one of the world's leading space agencies. Key achievements: Aryabhata (1975, first Indian satellite), SLV-3 (1980, first satellite launch), Chandrayaan-1 (2008, Moon), Mangalyaan (2014, Mars — cheapest Mars mission), Chandrayaan-2 (2019, partial success), Chandrayaan-3 (2023, first country to soft-land on the Moon's south pole), Aditya-L1 (2023, solar observatory). ISRO is cost-effective (Mangalyaan cost less than the movie 'Gravity'). Upcoming: Gaganyaan (human spaceflight), Chandrayaan-4, Venus mission.",
            "tech_ethics": "Rapid technological advancement raises ethical questions: AI bias and discrimination, job displacement due to automation, privacy (data collection), surveillance, deepfakes, autonomous weapons, gene editing (designer babies), digital divide. Society must balance innovation with ethics and regulation. Governments, companies, and individuals share responsibility. Ethical frameworks and laws (like India's Digital Personal Data Protection Act, 2023) aim to protect citizens while fostering innovation.",
            "innovation_india": "India's innovation ecosystem: startups (3rd largest globally), research institutions (IITs, IISc, ISRO), government initiatives (Startup India, Make in India, Atal Innovation Mission). India is strong in IT, pharmaceuticals ('pharmacy of the world'), and space. Challenges: R&D spending (low compared to developed nations), patent filing, commercialization of research. Innovation drives economic growth, job creation, and problem-solving (affordable healthcare, clean energy, education)."
        },
        "notable_figures": [
            "A. P. J. Abdul Kalam (1931-2015) - 'Missile Man of India', architect of India's space and missile programs, 11th President",
            "Vikram Sarabhai (1919-1971) - 'Father of the Indian Space Program', founded ISRO",
            "Homi J. Bhabha (1909-1966) - 'Father of India's Nuclear Program', founded TIFR and BARC",
            "C. V. Raman (1888-1970) - Nobel Laureate, discovered the Raman Effect (light scattering)",
            "Hargobind Khorana (1922-2011) - Nobel Laureate in Medicine, cracked the genetic code",
            "Subrahmanyan Chandrasekhar (1910-1995) - Nobel Laureate in Physics, worked on stellar evolution",
            "Satish Dhawan (1920-2002) - 'Father of Indian Space Research', ISRO chairman",
            "K. Sivan (1957-) - 'Space Man of India', ISRO chairman during Chandrayaan-3"
        ],
        "important_events": [
            "1969 - ISRO established",
            "1975 - Aryabhata, India's first satellite, launched",
            "1980 - SLV-3 successfully launched Rohini satellite",
            "1998 - India conducted nuclear tests at Pokhran (Pokhran-II)",
            "2008 - Chandrayaan-1 (Moon mission) launched",
            "2014 - Mangalyaan (Mars Orbiter Mission) reached Mars",
            "2016 - UPI (Unified Payments Interface) launched",
            "2017 - One nation, 101 satellites launched in a single mission",
            "2023 - Chandrayaan-3 soft-landed on the Moon's south pole",
            "2023 - Aditya-L1 (solar observatory) launched"
        ],
        "worked_examples": [
            {"topic": "AI", "question": "What is Artificial Intelligence? Give two real-world applications.", "answer": "AI is the simulation of human intelligence by machines (learning, reasoning, problem-solving). Applications: voice assistants (Siri, Alexa), recommendation systems (Netflix, YouTube), self-driving cars, medical diagnosis."},
            {"topic": "ISRO", "question": "What is ISRO? Name two of its major achievements.", "answer": "ISRO (Indian Space Research Organisation) is India's space agency (est. 1969). Achievements: Chandrayaan-3 (2023, first country to soft-land on the Moon's south pole), Mangalyaan (2014, Mars mission — first country to succeed on the first attempt)."},
            {"topic": "Renewable Energy", "question": "What is renewable energy? Name", "answer": "Renewable energy comes from sources that are naturally replenished: solar, wind, hydro, geothermal, biomass. Benefits: clean, sustainable, reduces fossil fuel dependence. India aims for 500 GW renewable capacity by 2030."},
            {"topic": "Blockchain", "question": "What is blockchain? How is it used?", "answer": "A blockchain is a decentralized, digital ledger recording transactions across many computers. Secure, transparent, and tamper-proof. Used for cryptocurrencies (Bitcoin), supply chain tracking, and secure record-keeping."},
            {"topic": "Scientific Method", "question": "What are the steps of the scientific method?", "answer": "Observation, Question, Hypothesis, Experiment, Analysis, Conclusion. It is a systematic approach to scientific inquiry, ensuring reliability through reproducibility and peer review."}
        ],
        "exercises": [
            {"question": "What is Artificial Intelligence? Name three applications.", "answer": "AI is the simulation of human intelligence by machines. Applications: voice assistants (Siri, Alexa), recommendation systems, self-driving cars, medical diagnosis, fraud detection."},
            {"question": "What is the difference between AI, ML, and Deep Learning?", "answer": "AI is the broad field of machine intelligence. ML is a subset where machines learn from data. Deep Learning is a subset of ML using neural networks with many layers for complex patterns."},
            {"question": "What is ISRO? Name two major achievements.", "answer": "ISRO (Indian Space Research Organisation) is India's space agency (est. 1969). Achievements: Chandrayaan-3 (soft-landed on Moon's south pole, 2023), Mangalyaan (Mars mission, 2014)."},
            {"question": "What is renewable energy? Why is it important?", "answer": "Energy from naturally replenished sources (solar, wind, hydro). Important because it is clean, sustainable, and reduces dependence on fossil fuels, helping combat climate change."},
            {"question": "What is the Internet of Things (IoT)? Give two examples.", "answer": "IoT is a network of physical devices connected to the internet, exchanging data. Examples: smart homes (connected lights, thermostats), wearables (smartwatches), industrial sensors."},
            {"question": "What is blockchain? Name one use.", "answer": "A decentralized, digital ledger of transactions, secure and tamper-proof. Used for cryptocurrencies (Bitcoin), supply chain tracking, secure voting, and healthcare records."},
            {"question": "What is 5G? How is it different from 4G?", "answer": "5G is the 5th generation of mobile networks. Faster speeds (up to 100x 4G), lower latency (near real-time), and support for more connected devices. Enables autonomous vehicles, remote surgery, smart cities."},
            {"question": "What is biotechnology? Give two applications.", "answer": "Using living organisms to develop products. Applications: GM crops (Bt cotton), medicines (insulin, vaccines), gene therapy, CRISPR gene editing, COVID-19 vaccines."},
            {"question": "Who is the 'Father of the Indian Space Program'?", "answer": "Vikram Sarabhai (1919-1971) is called the Father of the Indian Space Program. He founded ISRO in 1969."},
            {"question": "What is the scientific method? List its steps.", "answer": "A systematic approach to research: Observation, Question, Hypothesis, Experiment, Analysis, Conclusion. Ensures reliability through reproducibility and peer review."}
        ],
        "key_facts": [
            "ISRO was established in 1969; Vikram Sarabhai is its founder.",
            "Chandrayaan-3 (2023) made India the first country to soft-land on the Moon's south pole.",
            "Mangalyaan (2014) was the first mission to succeed at Mars on the first attempt.",
            "A. P. J. Abdul Kalam is called the 'Missile Man of India' and was the 11th President.",
            "AI enables machines to mimic human intelligence (learning, reasoning, problem-solving).",
            "Blockchain is a decentralized, tamper-proof digital ledger used for cryptocurrencies.",
            "India aims for 500 GW of renewable energy capacity by 2030.",
            "UPI (2016) made India the world's largest digital payment market by volume.",
            "5G offers faster speeds, lower latency, and massive device connectivity.",
            "The scientific method ensures reliable knowledge through observation and experimentation."
        ],
        "enriched_topics": [
            {
                "topic": "India's Space Achievements",
                "sub_topic": "ISRO's Historic Missions",
                "detailed_content": "India's space program, led by ISRO (est. 1969 by Vikram Sarabhai), is one of the most cost-effective in the world. Milestones: Aryabhata (1975, first Indian satellite), SLV-3 (1980, first satellite launch), INSAT series (communication), Chandrayaan-1 (2008, Moon — discovered water on the Moon), Mangalyaan (2014, Mars Orbiter Mission — first country to succeed on the first attempt, cheapest Mars mission at ~$74 million), Chandrayaan-2 (2019, partial success), Chandrayaan-3 (2023, first country to soft-land on the Moon's south pole), Aditya-L1 (2023, solar observatory at Lagrange point 1). ISRO's PSLV and GSLV rockets are reliable launch vehicles, used by international customers. Upcoming: Gaganyaan (human spaceflight), Chandrayaan-4, Venus mission (Shukrayaan). Space technology benefits India: communication, weather forecasting, disaster management, agriculture (crop monitoring), navigation (NavIC), and national security. ISRO's success has inspired a new generation and put India on the global space map.",
                "key_concepts": ["ISRO", "Chandrayaan", "Mangalyaan", "PSLV", "GSLV", "space technology", "cost-effective"],
                "formulas": [],
                "examples": ["Chandrayaan-3: Moon's south pole (2023)", "Mangalyaan: Mars on first attempt (2014)", "PSLV: reliable launch vehicle for international customers"],
                "experiment": "Research one ISRO mission (Chandrayaan, Mangalyaan, or Aditya-L1). Create a poster showing its objectives, achievements, and significance. Present it to your class."
            },
            {
                "topic": "Artificial Intelligence and Its Impact",
                "sub_topic": "The Future of Technology",
                "detailed_content": "Artificial Intelligence (AI) is the simulation of human intelligence by machines. Machine Learning (ML) is a subset where machines learn from data without explicit programming. Deep Learning uses neural networks (inspired by the human brain) with many layers to solve complex problems. Applications: voice assistants (Siri, Alexa), recommendation systems (Netflix, YouTube), self-driving cars, medical diagnosis (detecting diseases from scans), fraud detection in banking, chatbots, and image recognition. AI is transforming every industry — healthcare, finance, education, transportation, and entertainment. Benefits: efficiency, accuracy, automation of repetitive tasks, data-driven decisions. Challenges: job displacement (automation), bias (AI trained on biased data), privacy (data collection), ethical concerns (autonomous weapons, deepfakes). India is investing in AI through the National AI Strategy, with focus on healthcare, agriculture, and education. The future of AI depends on responsible development — balancing innovation with ethics, regulation, and social impact. Understanding AI is essential for the next generation.",
                "key_concepts": ["AI", "ML", "deep learning", "neural networks", "automation", "ethics", "bias", "future of work"],
                "formulas": [],
                "examples": ["Voice assistants: Siri, Alexa use NLP (natural language processing)", "Netflix recommendations: ML algorithms analyze viewing history", "Medical AI: detects cancer from X-rays with high accuracy"],
                "experiment": "Use a free AI tool (like a chatbot or image generator). Observe how it works and its limitations. Discuss with classmates: what jobs might AI automate? What new jobs might it create?"
            },
            {
                "topic": "Renewable Energy and Sustainability",
                "sub_topic": "Powering a Green Future",
                "detailed_content": "Renewable energy comes from sources that are naturally replenished: solar (sun), wind (air currents), hydro (water), geothermal (Earth's heat), and biomass (organic matter). Unlike fossil fuels (coal, oil, gas), renewables produce little or no greenhouse gas emissions, making them critical for combating climate change. India is a global leader in renewable energy: it launched the International Solar Alliance (ISA) to promote solar power, aims for 500 GW of renewable capacity by 2030, and has one of the largest solar programs in the world (e.g., the Bhadla Solar Park in Rajasthan). Wind energy is strong in Tamil Nadu and Gujarat. Hydropower provides baseload power. Challenges: intermittency (sun doesn't always shine, wind doesn't always blow), storage (batteries are expensive), initial investment cost, and grid integration. Green technology also includes electric vehicles (EVs), energy efficiency, and recycling. The transition to renewable energy is essential for a sustainable future — reducing pollution, creating green jobs, and ensuring energy security. Every individual can contribute: use energy-efficient appliances, reduce consumption, support renewable initiatives.",
                "key_concepts": ["solar energy", "wind energy", "hydro energy", "climate change", "sustainability", "electric vehicles", "green jobs"],
                "formulas": [],
                "examples": ["Bhadla Solar Park (Rajasthan): one of the world's largest", "International Solar Alliance: led by India, 120+ member countries", "EVs: zero tailpipe emissions, lower operating costs"],
                "experiment": "Calculate your home's energy consumption for a week. Identify ways to reduce it (turn off lights, use LED bulbs, unplug devices). Research solar panels for homes — how much could they save?"
            }
        ]
    },
    {
        "id": 8,
        "title": "Global Affairs and International Organizations",
        "definitions": {
            "United Nations (UN)": "An international organization founded in 1945 to maintain international peace and security, develop friendly relations among nations, and promote social progress. Headquartered in New York.",
            "UN Security Council (UNSC)": "The UN body responsible for maintaining international peace and security. 15 members: 5 permanent (P5: US, UK, France, Russia, China) with veto power, 10 non-permanent elected for 2-year terms.",
            "UN General Assembly (UNGA)": "The main deliberative body of the UN, with all 193 member states. Each state has one vote. Discusses and makes recommendations on international issues.",
            "Veto Power": "The power of the 5 permanent members of the UNSC to block any resolution, even if it has majority support.",
            "Secretary-General": "The chief administrative officer of the UN, appointed by the General Assembly on the recommendation of the Security Council. Current: António Guterres (Portugal).",
            "WHO (World Health Organization)": "A UN agency responsible for international public health. Headquartered in Geneva. Coordinated the global response to COVID-19.",
            "UNICEF (United Nations Children's Fund)": "A UN agency providing humanitarian and developmental aid to children worldwide. Headquartered in New York.",
            "UNESCO (United Nations Educational, Scientific and Cultural Organization)": "A UN agency promoting world peace through international collaboration in education, science, and culture. Headquartered in Paris.",
            "World Bank": "An international financial institution providing loans and grants to developing countries for capital programs. Headquartered in Washington, D.C.",
            "IMF (International Monetary Fund)": "An international organization promoting global monetary cooperation, financial stability, and international trade. Headquartered in Washington, D.C.",
            "WTO (World Trade Organization)": "An international organization dealing with global rules of trade between nations. Headquartered in Geneva. Settles trade disputes.",
            "NATO (North Atlantic Treaty Organization)": "A military alliance of 32 North American and European countries. Founded in 1949 for collective defense. Headquartered in Brussels.",
            "BRICS": "An association of major emerging economies: Brazil, Russia, India, China, and South Africa (expanded in 2024 to include Egypt, Ethiopia, Iran, UAE).",
            "G20 (Group of Twenty)": "A forum of 19 countries + the EU + African Union, representing ~85% of global GDP. Discusses global economic governance.",
            "G7 (Group of Seven)": "An intergovernmental organization of 7 advanced economies: US, UK, France, Germany, Italy, Japan, Canada.",
            "SAARC (South Asian Association for Regional Cooperation)": "A regional intergovernmental organization of 8 South Asian countries (India, Pakistan, Bangladesh, Sri Lanka, Nepal, Bhutan, Maldives, Afghanistan).",
            "ASEAN (Association of Southeast Asian Nations)": "A regional intergovernmental organization of 10 Southeast Asian countries promoting economic and political cooperation.",
            "European Union (EU)": "A political and economic union of 27 European countries. Has a single market, single currency (euro for 20 members), and common policies.",
            "Diplomacy": "The practice of conducting negotiations between representatives of states. Managing international relations through dialogue and compromise.",
            "Treaty": "A formally concluded and ratified agreement between countries. Binding under international law.",
            "Sanctions": "Penalties applied by one or more countries against another to force a change in behavior (economic, diplomatic, military).",
            "Refugee": "A person who has been forced to leave their country to escape war, persecution, or natural disaster. Protected under international law (1951 Refugee Convention).",
            "Human Rights": "Basic rights and freedoms to which all humans are entitled, regardless of nationality, sex, ethnicity, religion, or other status. Defined in the Universal Declaration of Human Rights (1948).",
            "Genocide": "The deliberate killing of a large number of people from a particular nation or ethnic group with the aim of destroying that group.",
            "Climate Change": "Long-term shifts in temperatures and weather patterns, primarily caused by human activities (burning fossil fuels). A global challenge requiring international cooperation.",
            "Paris Agreement": "A 2015 international treaty on climate change, aiming to limit global warming to well below 2°C (preferably 1.5°C) above pre-industrial levels.",
            "Sustainable Development Goals (SDGs)": "17 global goals adopted by the UN in 2015 to end poverty, protect the planet, and ensure prosperity for all by 2030.",
            "Soft Power": "The ability to influence others through attraction (culture, values, policies) rather than coercion (military, economic force).",
            "Hard Power": "The use of military and economic means to influence the behavior or interests of other political bodies.",
            "Geopolitics": "The study of the effects of geography (human and physical) on international politics and relations.",
            "Globalization": "The process of interaction and integration among people, companies, and governments worldwide, driven by trade, investment, and technology.",
            "Non-Aligned Movement (NAM)": "A group of states not formally aligned with or against any major power bloc. Founded in 1961; India was a founding member.",
            "Peacekeeping": "UN missions to help countries torn by conflict create conditions for lasting peace. Blue Helmets (UN peacekeepers) monitor ceasefires and protect civilians."
        },
        "key_concepts": {
            "un_structure": "The UN has 6 main organs: (1) General Assembly (all 193 members, deliberative), (2) Security Council (15 members, maintains peace, 5 permanent with veto), (3) Economic and Social Council (ECOSOC, 54 members, economic/social issues), (4) Trusteeship Council (suspended in 1994), (5) International Court of Justice (ICJ, The Hague, settles disputes), (6) Secretariat (led by the Secretary-General, administrative). Founded 24 October 1945 (UN Day) after WWII, replacing the League of Nations. Goals: peace, security, human rights, development.",
            "security_council_veto": "The UNSC has 5 permanent members (P5: US, UK, France, Russia, China) with veto power — any one can block a resolution. 10 non-permanent members are elected for 2-year terms. The veto has been controversial (e.g., used to block action in Syria). Calls for reform (adding permanent members like India, Germany, Japan, Brazil) are ongoing. The UNSC authorizes peacekeeping missions, sanctions, and military action.",
            "specialized_agencies": "The UN has many specialized agencies: WHO (health), UNICEF (children), UNESCO (education/science/culture), UNHCR (refugees), WFP (food), ILO (labor), IMF and World Bank (finance), WTO (trade), ICAO (aviation), IMO (shipping). Each focuses on a specific area but works toward the UN's goals. These agencies provide humanitarian aid, set international standards, and coordinate global responses to crises.",
            "human_rights": "The Universal Declaration of Human Rights (UDHR, 1948) proclaims 30 fundamental rights: life, liberty, freedom of speech and religion, education, work, and more. It is not legally binding but has inspired binding treaties (International Covenant on Civil and Political Rights, International Covenant on Economic, Social and Cultural Rights). Human rights violations include genocide, torture, slavery, discrimination, and suppression of free speech. The UN Human Rights Council monitors violations. India is a signatory to major human rights treaties.",
            "climate_change_global": "Climate change is the defining challenge of our time. Caused by greenhouse gas emissions (CO2, methane) from burning fossil fuels, deforestation, and industry. Effects: rising temperatures, melting ice caps, sea-level rise, extreme weather (hurricanes, droughts, floods), biodiversity loss. The Paris Agreement (2015) aims to limit warming to 1.5-2°C. Countries submit Nationally Determined Contributions (NDCs) to reduce emissions. India committed to net-zero by 2070, 500 GW renewable by 2030. Challenges: developed vs developing country responsibilities, financing, enforcement. Climate justice: the poor and vulnerable are hit hardest despite contributing least to emissions.",
            "sdgs_overview": "The 17 Sustainable Development Goals (2015-2030) are a universal call to action: (1) No Poverty, (2) Zero Hunger, (3) Good Health, (4) Quality Education, (5) Gender Equality, (6) Clean Water, (7) Affordable Energy, (8) Decent Work, (9) Industry/Innovation, (10) Reduced Inequalities, (11) Sustainable Cities, (12) Responsible Consumption, (13) Climate Action, (14) Life Below Water, (15) Life on Land, (16) Peace/Justice, (17) Partnerships. They build on the Millennium Development Goals (2000-2015). Progress is uneven; COVID-19 reversed some gains. India is working toward the SDGs with focus on poverty, education, health, and clean energy.",
            "geopolitics_india": "India is a rising global power. Key relationships: US (strategic partner, defense, technology), Russia (traditional defense partner), China (rival, border disputes, trade deficit), EU (trade partner), Middle East (energy, diaspora). India leads the Global South, champions multilateralism, and seeks a permanent UNSC seat. Regional: SAARC (limited by India-Pakistan tensions), BIMSTEC (Bay of Bengal), IORA (Indian Ocean). India's foreign policy: strategic autonomy, non-alignment legacy, active engagement. Initiatives: Act East Policy (ASEAN), SAGAR (Indian Ocean security), Quad (US, India, Japan, Australia — counter China).",
            "globalization_impact": "Globalization has connected the world through trade, investment, technology, and culture. Benefits: economic growth, access to goods and services, cultural exchange, spread of ideas, job creation in developing countries. Drawbacks: inequality (rich get richer), loss of local cultures, environmental damage, exploitation of labor, job losses in developed countries (outsourcing). The internet and social media have accelerated globalization. Backlash: protectionism, nationalism, Brexit. India benefited from globalization (1991 reforms, IT boom, FDI) but faces challenges (inequality, cultural homogenization).",
            "refugee_crisis": "There are over 100 million forcibly displaced people worldwide (UNHCR, 2023): refugees, internally displaced, asylum-seekers. Causes: war (Syria, Ukraine, Yemen), persecution (Rohingya, Uighurs), climate change. The 1951 Refugee Convention protects refugees (non-refoulement: not returning them to danger). Major host countries: Turkey, Colombia, Pakistan, Uganda, Germany. India hosts refugees (Tibetans, Sri Lankans, Afghans, Rohingya) but is not a signatory to the Refugee Convention. Challenges: integration, funding, xenophobia, security concerns. Solutions: peacebuilding, resettlement, addressing root causes.",
            "international_trade": "Global trade is governed by the WTO (164 members). It sets rules, reduces tariffs, and settles disputes. Benefits: comparative advantage (countries specialize), lower prices, economic growth, job creation. Challenges: trade wars (US-China), protectionism, unfair practices (subsidies, dumping), impact on developing countries. India is a major trader (exports: IT, pharmaceuticals, textiles, gems; imports: oil, gold, electronics). Regional trade agreements (RCEP, India-EU FTA) shape trade. The COVID-19 pandemic disrupted supply chains, prompting 'near-shoring' and self-reliance (Atmanirbhar Bharat).",
            "peacekeeping_operations": "UN peacekeeping missions (Blue Helmets) help countries transition from conflict to peace. First mission: 1948 (Middle East). Peacekeepers monitor ceasefires, protect civilians, disarm combatants, support elections, and rebuild institutions. ~80,000 peacekeepers from 120+ countries serve in 12 missions (as of 2023). India is the largest contributor (one of the top troop-contributing countries), with over 200,000 personnel served since 1950. Peacekeepers have won the Nobel Peace Prize (1988). Challenges: safety (peacekeepers are attacked), funding, mandate limitations, sexual exploitation scandals. Peacekeeping is vital for global stability.",
            "soft_vs_hard_power": "Hard power is coercion through military force or economic sanctions (e.g., US military, EU sanctions on Russia). Soft power is attraction through culture, values, and policies (e.g., Hollywood, K-pop, democracy, yoga). 'Smart power' combines both. India's soft power: yoga, Ayurveda, Bollywood, cuisine, democracy, IT expertise, spiritual traditions. India leverages soft power through initiatives like the International Day of Yoga (UN-recognized) and diaspora engagement. In a globalized world, soft power is increasingly important for influence and diplomacy.",
            "pandemic_global_response": "The COVID-19 pandemic (2020-2023) was a global crisis. Caused by the SARS-CoV-2 virus, it infected over 700 million and killed ~7 million. Response: WHO coordinated global efforts; countries imposed lockdowns, travel restrictions; vaccines were developed rapidly (Pfizer, Moderna, Covishield, Covaxin). COVAX aimed to ensure equitable vaccine access. Impacts: economic recession, disruption of education, mental health crisis, supply chain breakdowns, rise in inequality. Lessons: need for global health security, vaccine equity, strong health systems, international cooperation. The pandemic highlighted both the benefits and limitations of globalization."
        },
        "notable_figures": [
            "Dag Hammarskjöld (1905-1961) - 2nd UN Secretary-General, Nobel Peace Prize laureate (posthumous)",
            "Kofi Annan (1938-2018) - 7th UN Secretary-General, Nobel Peace Prize laureate, champion of human rights",
            "U Thant (1909-1974) - 3rd UN Secretary-General, first from Asia (Myanmar)",
            "António Guterres (1949-) - 9th and current UN Secretary-General (Portugal)",
            "Margaret Chan (1947-) - Former Director-General of WHO, led response to Ebola and Zika",
            "Tedros Adhanom (1965-) - Current Director-General of WHO, led COVID-19 response",
            "Indira Gandhi (1917-1984) - Indian PM, prominent voice in the Non-Aligned Movement",
            "Jawaharlal Nehru (1889-1964) - Indian PM, founding member of the Non-Aligned Movement"
        ],
        "important_events": [
            "1945 - United Nations founded (24 October, UN Day) after World War II",
            "1948 - Universal Declaration of Human Rights adopted by the UN",
            "1951 - Refugee Convention adopted",
            "1961 - Non-Aligned Movement founded (Belgrade)",
            "1988 - UN Peacekeeping Forces awarded the Nobel Peace Prize",
            "2015 - Paris Agreement on climate change adopted; SDGs launched",
            "2016 - Paris Agreement entered into force",
            "2020 - COVID-19 declared a global pandemic by WHO",
            "2022 - Ukraine war triggered global energy and food crisis",
            "2024 - BRICS expanded to include Egypt, Ethiopia, Iran, UAE"
        ],
        "worked_examples": [
            {"topic": "UN", "question": "What is the United Nations? Name its main organs.", "answer": "The UN is an international organization (founded 1945) to maintain peace, security, and cooperation. Main organs: General Assembly, Security Council, ECOSOC, Trusteeship Council (suspended), International Court of Justice, Secretariat."},
            {"topic": "Security Council", "question": "What is the UN Security Council? Who are the permanent members?", "answer": "The UNSC maintains international peace and security. 15 members: 5 permanent (US, UK, France, Russia, China) with veto power, 10 non-permanent elected for 2 years. The veto allows any P5 member to block a resolution."},
            {"topic": "Climate Change", "question": "What is the Paris Agreement? What is its goal?", "answer": "The Paris Agreement (2015) is an international treaty on climate change. Goal: limit global warming to well below 2°C (preferably 1.5°C) above pre-industrial levels. Countries submit NDCs to reduce emissions."},
            {"topic": "SDGs", "question": "What are the Sustainable Development Goals? How many are there?", "answer": "The SDGs are 17 global goals (2015-2030) to end poverty, protect the planet, and ensure prosperity. Examples: No Poverty, Zero Hunger, Quality Education, Climate Action, Peace and Justice."},
            {"topic": "Human Rights", "question": "What is the Universal Declaration of Human Rights? When was it adopted?", "answer": "The UDHR (1948) proclaims 30 fundamental rights for all humans: life, liberty, freedom of speech and religion, education, and more. It is a milestone in human rights history, though not legally binding."}
        ],
        "exercises": [
            {"question": "What is the United Nations? When and why was it founded?", "answer": "The UN is an international organization founded on 24 October 1945 after WWII to maintain peace, security, and cooperation among nations. It replaced the ineffective League of Nations."},
            {"question": "Name the 5 permanent members of the UN Security Council. What is veto power?", "answer": "P5: US, UK, France, Russia, China. Veto power allows any P5 member to block a resolution, even with majority support. It has been controversial (e.g., Syria)."},
            {"question": "What is the difference between the UN General Assembly and the Security Council?", "answer": "The General Assembly has all 193 member states (one vote each), is deliberative, and makes recommendations. The Security Council (15 members) maintains peace and security, with binding resolutions and veto power for P5."},
            {"question": "What is the Paris Agreement? What is its main goal?", "answer": "The Paris Agreement (2015) is an international treaty on climate change. Goal: limit global warming to well below 2°C (preferably 1.5°C) above pre-industrial levels through national emission reductions."},
            {"question": "What are the Sustainable Development Goals (SDGs)? Name any four.", "answer": "17 global goals (2015-2030) to end poverty, protect the planet, and ensure prosperity. Examples: No Poverty, Zero Hunger, Quality Education, Gender Equality, Climate Action, Peace and Justice."},
            {"question": "What is the Universal Declaration of Human Rights? What rights does it protect?", "answer": "Adopted by the UN in 1948, the UDHR proclaims 30 fundamental rights: life, liberty, freedom of speech and religion, education, work, and more. It applies to all humans regardless of nationality, race, or religion."},
            {"question": "What is BRICS? Name the member countries.", "answer": "BRICS is an association of major emerging economies: Brazil, Russia, India, China, South Africa. In 2024, it expanded to include Egypt, Ethiopia, Iran, and the UAE."},
            {"question": "What is the Non-Aligned Movement (NAM)? Why was it formed?", "answer": "NAM (founded 1961) is a group of states not aligned with any major power bloc (US or USSR during the Cold War). India was a founding member. It promotes independence, peace, and cooperation among developing nations."},
            {"question": "What is globalization? Name two benefits and two drawbacks.", "answer": "Globalization is the integration of economies and societies worldwide through trade, investment, and technology. Benefits: economic growth, access to goods, cultural exchange. Drawbacks: inequality, loss of local cultures, environmental damage."},
            {"question": "What is UN peacekeeping? What is India's role?", "answer": "UN peacekeeping (Blue Helmets) helps countries transition from conflict to peace. India is one of the largest contributors, with over 200,000 personnel served since 1950. Peacekeepers monitor ceasefires, protect civilians, and support elections."}
        ],
        "key_facts": [
            "The UN was founded on 24 October 1945 (UN Day) with 51 original members; now 193.",
            "The 5 permanent UNSC members (P5) are the US, UK, France, Russia, and China.",
            "The Universal Declaration of Human Rights was adopted in 1948.",
            "The Paris Agreement (2015) aims to limit global warming to 1.5-2°C.",
            "There are 17 Sustainable Development Goals (2015-2030).",
            "India is one of the largest contributors to UN peacekeeping missions.",
            "The Non-Aligned Movement was founded in 1961; India was a founding member.",
            "WHO coordinated the global response to the COVID-19 pandemic (2020-2023).",
            "BRICS expanded in 2024 to include Egypt, Ethiopia, Iran, and the UAE.",
            "The UN Peacekeeping Forces won the Nobel Peace Prize in 1988."
        ],
        "enriched_topics": [
            {
                "topic": "The United Nations and Global Peace",
                "sub_topic": "Maintaining International Order",
                "detailed_content": "The United Nations was founded in 1945 after the devastation of World War II, with the goal of preventing another global conflict. It has 193 member states and 6 main organs. The General Assembly is the deliberative body where all members have one vote. The Security Council is the most powerful, with 15 members (5 permanent with veto power) responsible for maintaining peace. The International Court of Justice settles legal disputes. The Secretariat, led by the Secretary-General, handles administration. The UN has prevented World War III, mediated countless conflicts, and provided humanitarian aid to millions. However, it faces criticism: the veto power allows P5 self-interest to block action (e.g., Syria, Ukraine); reform is stalled; enforcement is weak. Peacekeeping missions (Blue Helmets) are a major achievement, winning the Nobel Peace Prize in 1988. The UN also addresses global challenges: climate change (UNFCCC), health (WHO), children (UNICEF), refugees (UNHCR). Despite flaws, the UN remains essential for multilateral cooperation in an interconnected world. India, a founding member, contributes significantly to peacekeeping and advocates for UNSC reform (a permanent seat).",
                "key_concepts": ["UN", "Security Council", "veto power", "peacekeeping", "multilateralism", "reform", "General Assembly"],
                "formulas": [],
                "examples": ["UN founded: 24 Oct 1945, 51 original members → 193 today", "P5 veto: any one can block a resolution", "India: top troop contributor to peacekeeping"],
                "experiment": "Research a current UN peacekeeping mission (e.g., in South Sudan or Mali). Find out which countries contribute troops, what the mission does, and its challenges. Present your findings."
            },
            {
                "topic": "Climate Change and Global Cooperation",
                "sub_topic": "The Defining Challenge of Our Time",
                "detailed_content": "Climate change is the long-term shift in global temperatures and weather patterns, primarily caused by human activities (burning fossil fuels, deforestation, industry). Greenhouse gases (CO2, methane) trap heat, causing global warming. Effects: rising temperatures, melting ice caps, sea-level rise, extreme weather (hurricanes, droughts, floods), biodiversity loss, and threats to food and water security. The Paris Agreement (2015) is the landmark international response: 196 countries committed to limit warming to well below 2°C (preferably 1.5°C). Each country submits Nationally Determined Contributions (NDCs) to reduce emissions. India's commitments: net-zero by 2070, 500 GW renewable energy by 2030, 50% energy from non-fossil sources by 2030. Challenges: developed vs. developing country responsibilities (historical emissions), financing for developing nations, enforcement (no penalties for missing targets), and the gap between commitments and action. Climate justice: the poor and vulnerable (who contribute least to emissions) are hit hardest. Solutions: renewable energy, energy efficiency, reforestation, carbon capture, lifestyle changes. Individual actions matter, but systemic change (government policy, corporate responsibility) is essential. The next generation will bear the consequences of today's decisions.",
                "key_concepts": ["climate change", "greenhouse gases", "Paris Agreement", "NDCs", "net-zero", "climate justice", "renewable energy"],
                "formulas": [],
                "examples": ["Paris Agreement: limit warming to 1.5-2°C", "India: net-zero by 2070, 500 GW renewable by 2030", "Extreme weather: more frequent hurricanes, droughts, floods"],
                "experiment": "Calculate your carbon footprint (use an online calculator). Identify ways to reduce it (transport, energy, diet). Research India's climate commitments and track progress. Discuss: what more can be done?"
            },
            {
                "topic": "Human Rights and Global Justice",
                "sub_topic": "Dignity for All",
                "detailed_content": "Human rights are basic rights and freedoms to which all humans are entitled, regardless of nationality, sex, ethnicity, religion, or other status. The Universal Declaration of Human Rights (UDHR, 1948) proclaims 30 rights: life, liberty, security, freedom from slavery and torture, freedom of opinion and expression, education, work, and more. It was a response to the atrocities of WWII. Though not legally binding, it has inspired binding treaties (International Covenants on Civil/Political and Economic/Social/Cultural Rights). Human rights violations persist: genocide (Rwanda, Rohingya), torture, slavery, child labor, discrimination, suppression of free speech, and political persecution. The UN Human Rights Council monitors violations, but enforcement is weak. Regional courts (European Court of Human Rights, Inter-American Court) provide remedies. India is a signatory to major human rights treaties and has a strong democratic tradition, but faces challenges (caste discrimination, religious tensions, freedom of press). Activists (Nelson Mandela, Martin Luther King Jr., Malala Yousafzai) have advanced human rights. Protecting human rights requires vigilance, education, and global solidarity. Every individual has a role to play in defending the dignity of others.",
                "key_concepts": ["human rights", "UDHR", "freedom", "equality", "genocide", "discrimination", "activism"],
                "formulas": [],
                "examples": ["UDHR: 30 rights, adopted 1948", "Activists: Nelson Mandela, Malala Yousafzai", "Violations: genocide, torture, child labor, censorship"],
                "experiment": "Choose one human right from the UDHR. Research a current violation of that right somewhere in the world. Write a short report and suggest how the international community can respond."
            }
        ]
    },
    {
        "id": 9,
        "title": "Indian History and Heritage",
        "definitions": {
            "Indus Valley Civilization (IVC)": "A Bronze Age civilization (c. 3300-1300 BCE) in the northwestern Indian subcontinent. Known for planned cities (Harappa, Mohenjo-daro), drainage systems, and trade. Also called the Harappan Civilization.",
            "Vedic Period": "The period (c. 1500-500 BCE) when the Vedas were composed. Marked by the arrival of the Aryans, the rise of Vedic culture, and the composition of sacred texts.",
            "Vedas": "The oldest sacred texts of Hinduism (Rig, Yajur, Sama, Atharva), composed in Sanskrit. They contain hymns, rituals, and philosophical teachings.",
            "Maurya Empire": "The first major empire in India (322-185 BCE), founded by Chandragupta Maurya. Reached its peak under Ashoka, who spread Buddhism after the Kalinga War.",
            "Gupta Empire": "The 'Golden Age' of India (c. 320-550 CE), marked by advances in science, mathematics, astronomy, literature, and art. Chandragupta I, Samudragupta, and Chandragupta II were notable rulers.",
            "Buddhism": "A religion and philosophy founded by Siddhartha Gautama (the Buddha) in the 6th century BCE. Teaches the Four Noble Truths and the Eightfold Path. Spread across Asia.",
            "Jainism": "An ancient Indian religion emphasizing non-violence (ahimsa), truth, and asceticism. Founded by Vardhamana Mahavira (24th Tirthankara).",
            "Kalinga War": "A war in 261 BCE between the Maurya Empire (Ashoka) and Kalinga. The massive death and suffering led Ashoka to embrace Buddhism and non-violence.",
            "Ashoka": "The Mauryan emperor (268-232 BCE) who spread Buddhism and promoted dhamma (moral law). His edicts are inscribed on rocks and pillars across India.",
            "Mughal Empire": "A Muslim empire that ruled most of India (1526-1857). Founded by Babur. Peak under Akbar. Known for architecture (Taj Mahal), art, and administration.",
            "Akbar": "The Mughal emperor (1556-1605) who expanded the empire, promoted religious tolerance (Din-i-Ilahi), and established a centralized administration.",
            "Shah Jahan": "The Mughal emperor (1628-1658) who built the Taj Mahal in memory of his wife Mumtaz Mahal.",
            "Aurangzeb": "The Mughal emperor (1658-1707) who expanded the empire to its greatest extent but faced rebellions due to his orthodox policies.",
            "British Raj": "The period of British rule in India (1858-1947), after the 1857 Revolt. Ended with India's independence in 1947.",
            "1857 Revolt": "The first major uprising against British rule (also called the First War of Independence). Led by sepoys, peasants, and rulers. Suppressed by the British but marked the end of East India Company rule.",
            "Indian National Congress (INC)": "Founded in 1885, it was the main political party leading the independence movement. Leaders: Dadabhai Naoroji, Gopal Krishna Gokhale, Bal Gangadhar Tilak, Mahatma Gandhi, Jawaharlal Nehru.",
            "Mahatma Gandhi (1869-1948)": "The leader of the Indian independence movement. Advocated non-violence (ahimsa) and civil disobedience. Led movements: Non-Cooperation, Civil Disobedience (Dandi March), Quit India.",
            "Subhas Chandra Bose (1897-1945)": "A radical nationalist who formed the Indian National Army (INA) with Japanese support to fight British rule. 'Give me blood, and I shall give you freedom'.",
            "Jawaharlal Nehru (1889-1964)": "The first Prime Minister of independent India (1947-1964). A key leader of the independence movement and architect of modern India.",
            "Partition of India": "The division of British India into two independent dominions (India and Pakistan) in 1947. Accompanied by massive communal violence and migration.",
            "Independence Day": "15 August 1947, when India gained independence from British rule.",
            "Republic Day": "26 January 1950, when the Constitution of India came into effect.",
            "Non-Cooperation Movement (1920-22)": "Gandhi's first major nationwide movement, urging Indians to boycott British institutions, schools, courts, and goods. Withdrawn after the Chauri Chaura incident.",
            "Civil Disobedience Movement (1930-34)": "Launched with the Dandi March (Salt March) in 1930, defying the British salt tax. Millions participated in breaking the salt law.",
            "Quit India Movement (1942)": "Gandhi's call for the British to 'Quit India'. Demanded immediate independence. Led to mass arrests and a powerful mass movement.",
            "Bhagat Singh (1907-1931)": "A revolutionary freedom fighter who bombed the Legislative Assembly (1929) to protest repressive laws. Executed at age 23. 'Inquilab Zindabad'.",
            "Rani Lakshmibai (1828-1858)": "The Queen of Jhansi, a leader in the 1857 Revolt. Fought bravely against the British. Symbol of Indian resistance.",
            "Taj Mahal": "A white marble mausoleum in Agra, built by Shah Jahan (1632-1653) in memory of his wife Mumtaz Mahal. A UNESCO World Heritage Site and one of the Seven Wonders of the World.",
            "Qutub Minar": "A 73-meter tall minaret in Delhi, built by Qutub-ud-din Aibak (1199). The tallest brick minaret in the world.",
            "Ajanta and Ellora Caves": "Ancient rock-cut cave monuments in Maharashtra. Ajanta (Buddhist, 2nd century BCE-6th century CE) has paintings; Ellora has Buddhist, Hindu, and Jain caves.",
            "Sanchi Stupa": "A Buddhist monument in Madhya Pradesh, built by Ashoka (3rd century BCE). One of the oldest stone structures in India.",
            "Hampi": "The ruins of the Vijayanagara Empire's capital (14th-16th century) in Karnataka. A UNESCO World Heritage Site.",
            "Khajuraho": "A group of medieval temples in Madhya Pradesh (10th-11th century), known for their intricate sculptures. A UNESCO World Heritage Site."
        },
        "key_concepts": {
            "indus_valley": "The Indus Valley Civilization (c. 3300-1300 BCE) was one of the world's earliest urban civilizations, alongside Egypt and Mesopotamia. Cities: Harappa, Mohenjo-daro, Dholavira, Lothal, Rakhigarhi. Features: grid-planned cities, advanced drainage and sanitation, standardized bricks, granaries, the Great Bath (Mohenjo-daro), undeciphered script, trade with Mesopotamia, worship of a 'mother goddess' and 'Pashupati' (proto-Shiva). Decline: possibly due to climate change (drying of the Saraswati River), floods, or invasions. Legacy: urban planning, trade, and cultural continuity.",
            "vedic_civilization": "The Vedic Period (c. 1500-500 BCE) began with the arrival of the Aryans, who composed the Vedas (Rig, Yajur, Sama, Atharva) in Sanskrit. Early Vedic (Rigvedic) society was pastoral, with a tribal structure. Later Vedic society became agricultural, with a caste system (varnas: Brahmins, Kshatriyas, Vaishyas, Shudras) and monarchies. Key texts: Upanishads (philosophy), Brahmanas (rituals), Aranyakas. Religion: worship of nature deities (Indra, Agni, Varuna). This period laid the foundation of Hindu culture, philosophy, and social structure.",
            "mahajanapadas_buddhism_jainism": "By the 6th century BCE, India had 16 mahajanapadas (great kingdoms/republics). This period saw the rise of new religions: Buddhism (founded by Siddhartha Gautama, the Buddha) and Jainism (24th Tirthankara, Mahavira). Both rejected the caste system and Vedic rituals, emphasizing ethics, non-violence, and spiritual liberation. Buddhism spread across Asia (Sri Lanka, China, Japan, Southeast Asia) under Ashoka. Jainism remained strong in India. These religions challenged the orthodox Brahmanical order and promoted social reform.",
            "maurya_ashoka": "The Maurya Empire (322-185 BCE) was India's first large empire. Chandragupta Maurya (with Chanakya's help) overthrew the Nandas. Bindusara expanded it. Ashoka (268-232 BCE) conquered Kalinga (261 BCE); the war's carnage led him to embrace Buddhism and dhamma (moral law). He spread Buddhism, built stupas and pillars with edicts, and promoted welfare (hospitals, roads, rest houses). His edicts (in Brahmi, Kharosthi, Greek, Aramaic) are among India's oldest inscriptions. The empire declined after Ashoka. Legacy: administrative unity, spread of Buddhism, rock-cut architecture.",
            "gupta_golden_age": "The Gupta Empire (c. 320-550 CE) is called India's 'Golden Age'. Rulers: Chandragupta I, Samudragupta ('Napoleon of India'), Chandragupta II (Vikramaditya). Achievements: advances in mathematics (Aryabhata: concept of zero, decimal system; calculus precursors), astronomy (heliocentric ideas), literature (Kalidasa: Abhijnanasakuntalam), medicine (Sushruta: surgery), art (Ajanta paintings), and architecture (temples). Coinage, trade, and diplomacy flourished. The Gupta period exemplifies India's intellectual and cultural achievements.",
            "mughal_empire": "The Mughal Empire (1526-1857) was founded by Babur (victor of Panipat, 1526). Notable rulers: Humayun, Akbar (expansion, religious tolerance, Din-i-Ilahi, administrative reforms), Jahangir (art, justice), Shah Jahan (Taj Mahal, red sandstone architecture), Aurangzeb (greatest extent, orthodox, rebellions). Features: centralized administration, mansabdari system (military-bureaucratic ranks), land revenue (zabt), syncretic culture (Hindu-Muslim fusion in art, architecture, music). Decline: weak successors, regional powers (Marathas, Sikhs, Rajputs), and British encroachment. Legacy: Taj Mahal, Red Fort, Humayun's Tomb, Urdu language, Mughal cuisine.",
            "british_colonialism": "The British East India Company arrived in 1600 (trade). After the Battle of Plassey (1757) and Buxar (1764), it gained political control. The 1857 Revolt (Sepoy Mutiny) ended Company rule; the British Crown took over (British Raj, 1858-1947). Colonial policies: economic exploitation (drain of wealth), deindustrialization (textiles), famines, and social reforms (abolition of sati, widow remarriage). The freedom movement grew: INC (1885), Swadeshi, Non-Cooperation, Civil Disobedience, Quit India. Partition (1947) created India and Pakistan. Legacy: English language, railways, democracy, but also poverty and division.",
            "gandhi_nonviolence": "Mahatma Gandhi (1869-1948) led the Indian independence movement through non-violent civil disobedience (satyagraha). Key campaigns: Non-Cooperation (1920-22, boycott of British institutions), Civil Disobedience (1930, Dandi March against salt tax), Quit India (1942, 'Do or Die'). He mobilized millions, including peasants, workers, and women. His principles: ahimsa (non-violence), truth (satya), simplicity, communal harmony. He is the 'Father of the Nation'. Assassinated in 1948 by Nathuram Godse. His methods inspired civil rights movements worldwide (Martin Luther King Jr., Nelson Mandela).",
            "freedom_struggle": "The Indian freedom struggle (1857-1947) involved diverse movements and leaders. Early: 1857 Revolt, social reformers (Raja Ram Mohan Roy, Swami Vivekananda). Moderate phase (INC, 1885-1905): petitions, demands for reforms. Extremist phase (Tilak, Bipin Chandra Pal, Lala Lajpat Rai): 'Swaraj is my birthright'. Gandhi's mass movements (1920s-40s) mobilized the nation. Revolutionaries (Bhagat Singh, Chandrashekhar Azad, Subhas Chandra Bose/INA) used armed struggle. Women (Sarojini Naidu, Rani Lakshmibai, Kasturba Gandhi) participated actively. The struggle combined non-violence, revolution, and diplomacy, culminating in independence on 15 August 1947.",
            "architectural_heritage": "India's architectural heritage spans millennia. Indus Valley: planned cities, drainage. Mauryan: Sanchi Stupa, Ashokan pillars. Gupta: temples (Deogarh), Ajanta/Ellora caves. Mughal: Taj Mahal, Red Fort, Humayun's Tomb, Fatehpur Sikri (syncretic Indo-Islamic style). Rajput: forts (Amber, Chittorgarh, Mehrangarh). Dravidian: temples (Meenakshi, Brihadeeswarar). Colonial: Victoria Memorial, Gateway of India. UNESCO World Heritage Sites: Taj Mahal, Qutub Minar, Khajuraho, Hampi, Ajanta, Ellora, Kaziranga, etc. These monuments reflect India's diverse cultures, religions, and artistic achievements.",
            "cultural_diversity": "India is a land of incredible diversity: languages (22 official, 19,500+ mother tongues), religions (Hindu, Muslim, Christian, Sikh, Buddhist, Jain, Parsi, Jewish), cuisines, festivals (Diwali, Eid, Christmas, Guru Nanak Jayanti, Pongal, Onam), clothing, and traditions. This diversity is unified by shared values (family, respect, hospitality) and a civilizational continuity spanning 5,000+ years. 'Unity in Diversity' is India's hallmark. Challenges: communalism, linguistic tensions, but the pluralistic tradition has endured. Festivals, food, music, dance (Bharatnatyam, Kathak, Odissi), and art forms reflect this richness."
        },
        "notable_figures": [
            "Chandragupta Maurya (c. 340-297 BCE) - Founder of the Maurya Empire, mentored by Chanakya",
            "Ashoka (c. 268-232 BCE) - Mauryan emperor, spread Buddhism, promoted dhamma",
            "Chanakya (c. 375-283 BCE) - Teacher and strategist of Chandragupta, author of Arthashastra",
            "Samudragupta (c. 335-375 CE) - Gupta emperor, 'Napoleon of India', expanded the empire",
            "Kalidasa (c. 4th-5th century CE) - Greatest Sanskrit poet and dramatist (Abhijnanasakuntalam)",
            "Aryabhata (476-550 CE) - Mathematician and astronomer, concept of zero, heliocentric ideas",
            "Babur (1483-1530) - Founder of the Mughal Empire, author of Baburnama",
            "Akbar (1542-1605) - Mughal emperor, promoted religious tolerance and administrative reforms",
            "Shah Jahan (1592-1666) - Mughal emperor, built the Taj Mahal",
            "Mahatma Gandhi (1869-1948) - Leader of the independence movement, 'Father of the Nation'",
            "Jawaharlal Nehru (1889-1964) - First PM of India, architect of modern India",
            "Subhas Chandra Bose (1897-1945) - Founded the Indian National Army, 'Give me blood...'",
            "Bhagat Singh (1907-1931) - Revolutionary, 'Inquilab Zindabad', executed at 23"
        ],
        "important_events": [
            "c. 2500 BCE - Indus Valley Civilization flourished (Harappa, Mohenjo-daro)",
            "c. 1500 BCE - Vedic Period began (composition of the Rig Veda)",
            "c. 563 BCE - Birth of Siddhartha Gautama (the Buddha)",
            "322 BCE - Chandragupta Maurya founded the Maurya Empire",
            "261 BCE - Kalinga War; Ashoka embraced Buddhism",
            "c. 320 CE - Gupta Empire began (Golden Age of India)",
            "1526 - Babur founded the Mughal Empire (Battle of Panipat)",
            "1857 - The Great Revolt (First War of Independence)",
            "1885 - Indian National Congress founded",
            "1930 - Dandi March (Civil Disobedience Movement)",
            "1942 - Quit India Movement launched",
            "15 August 1947 - India gained independence",
            "26 January 1950 - Constitution came into effect (Republic Day)"
        ],
        "worked_examples": [
            {"topic": "Indus Valley", "question": "What were the main features of the Indus Valley Civilization?", "answer": "Planned cities (grid layout), advanced drainage and sanitation, standardized bricks, granaries, the Great Bath, undeciphered script, trade with Mesopotamia, and worship of a mother goddess and Pashupati (proto-Shiva)."},
            {"topic": "Ashoka", "question": "How did the Kalinga War change Ashoka? What did he do afterward?", "answer": "The Kalinga War (261 BCE) caused massive death and suffering, leading Ashoka to embrace Buddhism and non-violence. He spread Buddhism, promoted dhamma (moral law), built stupas and pillars with edicts, and established a welfare state."},
            {"topic": "Gandhi", "question": "What was Gandhi's philosophy? Name two movements he led.", "answer": "Gandhi's philosophy: non-violence (ahimsa), truth (satya), and civil disobedience (satyagraha). Movements: Non-Cooperation (1920-22), Civil Disobedience (Dandi March, 1930), Quit India (1942)."},
            {"topic": "Mughal", "question": "Name two Mughal emperors and one achievement of each.", "answer": "Akbar: religious tolerance (Din-i-Ilahi), administrative reforms, expanded the empire. Shah Jahan: built the Taj Mahal in memory of his wife Mumtaz Mahal."},
            {"topic": "Independence", "question": "When did India gain independence? What happened in 1947?", "answer": "India gained independence on 15 August 1947. British India was partitioned into two dominions: India and Pakistan. The partition was accompanied by massive communal violence and migration (millions displaced)."}
        ],
        "exercises": [
            {"question": "What was the Indus Valley Civilization? Name two of its cities.", "answer": "A Bronze Age civilization (c. 3300-1300 BCE) in northwestern India. Known for planned cities, drainage, and trade. Cities: Harappa, Mohenjo-daro, Dholavira, Lothal."},
            {"question": "Who was Ashoka? How did the Kalinga War change him?", "answer": "Ashoka was the Mauryan emperor (268-232 BCE). The Kalinga War (261 BCE) caused massive suffering, leading him to embrace Buddhism and non-violence. He spread Buddhism and promoted dhamma."},
            {"question": "What is the 'Golden Age' of India? Which empire is associated with it?", "answer": "The Gupta Empire (c. 320-550 CE) is called India's 'Golden Age'. Advances in mathematics (Aryabhata, zero), astronomy, literature (Kalidasa), art (Ajanta), and science."},
            {"question": "Who founded the Mughal Empire? Name two Mughal emperors.", "answer": "Babur founded the Mughal Empire (1526). Notable emperors: Akbar (religious tolerance), Shah Jahan (Taj Mahal), Aurangzeb (greatest extent)."},
            {"question": "What was the Dandi March? Why was it significant?", "answer": "The Dandi March (1930) was Gandhi's 240-mile march to the sea to make salt, defying the British salt tax. It launched the Civil Disobedience Movement and mobilized millions against British rule."},
            {"question": "When did India gain independence? What was the Partition?", "answer": "India gained independence on 15 August 1947. The Partition divided British India into India and Pakistan, accompanied by massive communal violence and migration."},
            {"question": "Who was Subhas Chandra Bose? What was his famous slogan?", "answer": "Subhas Chandra Bose (1897-1945) was a radical nationalist who formed the Indian National Army (INA) with Japanese support. His slogan: 'Give me blood, and I shall give you freedom'."},
            {"question": "Name three UNESCO World Heritage Sites in India.", "answer": "Taj Mahal, Qutub Minar, Khajuraho Temples, Ajanta Caves, Ellora Caves, Hampi, Sanchi Stupa, Kaziranga National Park (any three)."},
            {"question": "What is 'Unity in Diversity' in the Indian context?", "answer": "India's incredible diversity (languages, religions, cuisines, festivals, clothing) unified by shared values and a 5,000+ year civilizational continuity. It is India's hallmark."},
            {"question": "Who was Chanakya? What is his contribution?", "answer": "Chanakya (c. 375-283 BCE) was the teacher and strategist of Chandragupta Maurya. He authored the Arthashastra (treatise on statecraft, economics, and military strategy) and helped establish the Maurya Empire."}
        ],
        "key_facts": [
            "The Indus Valley Civilization (c. 3300-1300 BCE) had planned cities with advanced drainage.",
            "Ashoka embraced Buddhism after the Kalinga War (261 BCE).",
            "The Gupta Empire (c. 320-550 CE) is India's 'Golden Age' (Aryabhata, Kalidasa).",
            "Babur founded the Mughal Empire in 1526 after the Battle of Panipat.",
            "The Taj Mahal was built by Shah Jahan (1632-1653) in memory of Mumtaz Mahal.",
            "The Indian National Congress was founded in 1885.",
            "Gandhi led the independence movement through non-violent civil disobedience.",
            "India gained independence on 15 August 1947; the Constitution came into effect on 26 January 1950.",
            "Bhagat Singh was executed at age 23; his slogan was 'Inquilab Zindabad'.",
            "India is a land of 'Unity in Diversity' — many languages, religions, and cultures."
        ],
        "enriched_topics": [
            {
                "topic": "The Indus Valley Civilization",
                "sub_topic": "India's Ancient Urban Heritage",
                "detailed_content": "The Indus Valley Civilization (IVC, c. 3300-1300 BCE) was one of the world's earliest urban civilizations, contemporary with Egypt and Mesopotamia. It flourished in the basins of the Indus and Ghaggar-Hakra (Saraswati) rivers, covering present-day Pakistan, northwest India, and Afghanistan. Major cities: Harappa (Punjab, Pakistan), Mohenjo-daro (Sindh, Pakistan), Dholavira, Lothal, Rakhigarhi (India). Features: grid-planned cities with standardized baked bricks, advanced drainage and sanitation systems (covered drains, bathrooms), granaries (food storage), the Great Bath (Mohenjo-daro, possibly for ritual bathing), and a uniform system of weights and measures. The people engaged in trade (with Mesopotamia, evidenced by seals), practiced agriculture (wheat, barley, cotton), and domesticated animals. Artifacts: the 'Dancing Girl' statue, 'Priest-King' bust, seals with undeciphered script (still unread), and terracotta figurines. Religion: worship of a 'mother goddess' and a 'Pashupati' seal (proto-Shiva, seated in yogic posture). Decline: theories include climate change (drying of the Saraswati), floods, deforestation, or Aryan invasions (now disputed). Legacy: urban planning, trade, and possible cultural continuity into later Indian traditions. The IVC demonstrates India's ancient sophistication and ingenuity.",
                "key_concepts": ["Indus Valley", "Harappa", "Mohenjo-daro", "urban planning", "drainage", "undeciphered script", "trade"],
                "formulas": [],
                "examples": ["Great Bath: ritual bathing at Mohenjo-daro", "Dholavira: sophisticated water management", "Seals: undeciphered script, trade with Mesopotamia"],
                "experiment": "Visit a museum (or use online resources) to study Indus Valley artifacts. Draw a map showing the major IVC sites. Research why the script remains undeciphered and what it might reveal about the civilization."
            },
            {
                "topic": "The Mughal Empire and Indo-Islamic Architecture",
                "sub_topic": "A Syncretic Legacy",
                "detailed_content": "The Mughal Empire (1526-1857) left an enduring legacy in Indian architecture, art, and culture. Founded by Babur (victor of the First Battle of Panipat, 1526), it reached its peak under Akbar, Jahangir, and Shah Jahan. Mughal architecture blends Persian, Islamic, and Indian (Hindu) styles — a syncretic Indo-Islamic tradition. Masterpieces: Humayun's Tomb (Delhi, precursor to the Taj), the Red Fort (Delhi), Fatehpur Sikri (Akbar's capital, with Buland Darwaza), and the Taj Mahal (Agra, Shah Jahan's mausoleum for Mumtaz Mahal, 1632-1653). The Taj Mahal, a white marble mausoleum with a grand dome, minarets, and intricate inlay work (pietra dura), is a UNESCO World Heritage Site and one of the Seven Wonders of the World. Other contributions: Urdu language (Persian + Hindi), Mughal cuisine (biryani, kebabs), miniature painting, and music. Akbar's policy of religious tolerance (Sulh-i-kul, 'peace with all') and his Din-i-Ilahi (a syncretic faith) exemplified the empire's pluralism. The Mughals also established an efficient administration (mansabdari system, zabt revenue). The empire declined after Aurangzeb (weak successors, regional rebellions, British encroachment). Legacy: iconic monuments, cultural synthesis, and a model of pluralistic governance.",
                "key_concepts": ["Mughal Empire", "Taj Mahal", "Indo-Islamic architecture", "Akbar", "syncretism", "Urdu", "mansabdari"],
                "formulas": [],
                "examples": ["Taj Mahal: white marble, pietra dura inlay, UNESCO site", "Akbar: religious tolerance, Din-i-Ilahi", "Fatehpur Sikri: Akbar's capital with Buland Darwaza"],
                "experiment": "Study the architecture of the Taj Mahal (or a local Mughal monument). Identify its features (dome, minarets, inlay, symmetry). Research the story of Mumtaz Mahal and Shah Jahan. Create a model or drawing of the monument."
            },
            {
                "topic": "Gandhi and the Philosophy of Non-Violence",
                "sub_topic": "Satyagraha and the Freedom Struggle",
                "detailed_content": "Mahatma Gandhi (1869-1948) transformed the Indian independence movement into a mass struggle through his philosophy of non-violence (ahimsa) and truth (satya). His method, satyagraha ( 'truth-force' or 'soul-force'), involved non-violent resistance to injustice. Key campaigns: Non-Cooperation Movement (1920-22) — boycotting British institutions, schools, courts, and goods; Civil Disobedience Movement (1930) — launched with the Dandi March (240 miles to make salt, defying the salt tax); Quit India Movement (1942) — 'Do or Die' call for immediate British withdrawal. Gandhi mobilized millions, including peasants, workers, and women, making the struggle truly national. His principles: simplicity (khadi, spinning wheel), communal harmony, self-reliance (swadeshi), and moral purity. He fasted to protest injustice and promote unity. Assassinated in 1948 by Nathuram Godse, a Hindu extremist. Gandhi's methods inspired civil rights movements worldwide: Martin Luther King Jr. (US), Nelson Mandela (South Africa), Aung San Suu Kyi (Myanmar). His legacy: non-violence as a powerful tool for social change, the 'Father of the Nation', and a moral compass for India. His teachings remain relevant for resolving conflicts and building a just society.",
                "key_concepts": ["Gandhi", "ahimsa", "satyagraha", "non-violence", "Dandi March", "Quit India", "civil rights"],
                "formulas": [],
                "examples": ["Dandi March (1930): 240 miles to make salt", "Quit India (1942): 'Do or Die'", "Inspired: Martin Luther King Jr., Nelson Mandela"],
                "experiment": "Read a biography of Gandhi (or watch a documentary). Identify a modern social movement that used non-violent methods. Compare it to Gandhi's approach. Write a reflection on the relevance of non-violence today."
            }
        ]
    },
    {
        "id": 10,
        "title": "Sports and Games",
        "definitions": {
            "Olympic Games": "The world's foremost international sporting event, featuring summer and winter sports. Held every 4 years. Originated in ancient Greece (776 BCE); revived in 1896 by Pierre de Coubertin.",
            "Summer Olympics": "The summer edition of the Olympic Games, featuring sports like athletics, swimming, gymnastics, and boxing. Held every 4 years.",
            "Winter Olympics": "The winter edition, featuring ice and snow sports (skiing, skating, hockey). Held 2 years before/after the Summer Olympics.",
            "Gold, Silver, Bronze Medals": "The three medals awarded at the Olympics and many competitions: gold (1st), silver (2nd), bronze (3rd).",
            "FIFA (Fédération Internationale de Football Association)": "The international governing body of football (soccer). Founded 1904, headquartered in Zurich. Organizes the FIFA World Cup.",
            "FIFA World Cup": "The premier international football tournament, held every 4 years. First held in 1930. Brazil has won the most (5 times).",
            "Cricket": "A bat-and-ball game played between two teams of 11. Popular in India, England, Australia, and other Commonwealth nations. Formats: Test, ODI, T20.",
            "IPL (Indian Premier League)": "A professional Twenty20 cricket league in India, started in 20010, featuring top Indian and international players. Known for its high entertainment value.",
            "Khelo India": "A national program (2018) to promote sports at the grassroots level, with annual games and scholarships for young athletes.",
            "Arjuna Award": "A national sports award (1961) for outstanding performance in sports over 4 years. Includes a medal, certificate, and cash prize.",
            "Dronacharya Award": "A national award for coaches (1985) for producing medal winners at international events.",
            "Rajiv Gandhi Khel Ratna": "India's highest sporting honour (1991-92), now called the Major Dhyan Chand Khel Ratna Award (2021).",
            "Padma Shri in Sports": "The fourth-highest civilian award, given to sportspersons for distinguished service.",
            "Sports Authority of India (SAI)": "The premier national sports development body, established in 1984, for nurturing sporting talent.",
            "Olympic Village": "The accommodation for athletes during the Olympic Games.",
            "Anti-Doping": "Measures to prevent the use of performance-enhancing drugs in sports. WADA (World Anti-Doping Agency) sets global standards.",
            "Esports": "Competitive video gaming, recognized as a sport in many countries. Growing rapidly with large prize pools and audiences."
        },
        "key_concepts": {
            "olympic_history": "The modern Olympic Games were revived by Pierre de Coubertin in 1896 (Athens). Ancient Olympics were held in Olympia, Greece (776 BC - 393 AD) to honour Zeus. The Olympics are held every 4 years (Summer and Winter alternately). The Olympic symbols: five interlocking rings (blue, yellow, black, green, red) representing the five continents; the Olympic flame; the Olympic oath. The motto: 'Citius, Altius, Fortius' (Faster, Higher, Stronger) - now 'Citius, Altius, Fortius - Communiter' (Together). India first participated in 1900 (Norman Pritchard). India has won 39 Olympic medals (as of 2024), mostly in hockey (8 golds).",
            "indian_olympic_medals": "India's Olympic journey: Field hockey dominated (8 golds: 1928-1980). Individual medals: Norman Pritchard (2 silvers, 1900), Leander Paes (bronze tennis, 1996), Karnam Malleswari (bronze weightlifting, 2000 - first Indian woman), Rajyavardhan Singh Rathore (silver shooting, 2004), Abhinav Bindra (gold shooting, 2008 - first individual gold), Sushil Kumar (bronze wrestling, 2008; silver, 2012), Vijay Kumar (silver shooting, 2012), Yogeshwar Dutt (bronze wrestling, 2012), Saina Nehwal (bronze badminton, 2012), PV Sindhu (silver badminton, 2016; bronze, 2021), Sakshi Malik (bronze wrestling, 2016), Dipa Karmakar (4th, gymnastics, 2016 - first Indian woman gymnast to reach Olympics final), Mirabai Chanu (silver weightlifting, 2020), Neeraj Chopra (gold javelin, 2020 - first individual gold in athletics), Ravi Kumar Dahiya (silver wrestling, 2020), and the men's hockey team (bronze, 2020). Tokyo 2020: 7 medals (1 gold, 2 silver, 4 bronze) - India's best ever.",
            "commonwealth_games": "The Commonwealth Games (est. 1930, formerly British Empire Games) are held every 4 years among athletes from the Commonwealth of Nations. India has performed well, especially in wrestling, weightlifting, boxing, and badminton. Delhi hosted in 2010. Gold Coast 2018: India won 66 medals (26 gold).",
            "asian_games": "The Asian Games (est. 1951) are the largest multi-sport event in Asia, held every 4 years. India hosted in 1951 and 1982 (Delhi). India's performance has improved: Jakarta 2018 - 69 medals (13 gold), the best ever. Sports: athletics, shooting, wrestling, weightlifting, badminton, hockey.",
            "indian_sports_achievements": "India's sports achievements beyond Olympics: Hockey - 8 Olympic golds (record for India), world cup wins (1975). Cricket - 1983 and 2011 World Cup (ODI), 2007 T20 World Cup. Badminton - PV Sindhu (Olympic silver/bronze, World Championship gold), Saina Nehwal (World Championship bronze). Wrestling - Sushil Kumar, Yogeshwar Dutt, Bajrang Punia, Ravi Kumar Dahiya (Olympic medallists). Boxing - Mary Kom (6-time World Champion, Olympic bronze), Vijender Singh (Olympic bronze). Shooting - Abhinav Bindra (Olympic gold), Manu Bhaker, Saurabh Chaudhary. Athletics - Neeraj Chopra (Olympic gold, World Championship gold, Asian Games gold). Chess - Viswanathan Anand (5-time World Champion), Dronavalli Harika, Tania Sachdev.",
            "cricket_formats": "Cricket formats: Test (5 days, two innings each, the traditional form), One Day International (ODI, 50 overs per side, 1975 first World Cup), Twenty20 (T20, 20 overs per side, fastest form, 2003 first championship). India won the 1983 ODI World Cup (Kapil Dev), 2007 T20 World Cup (MS Dhoni), and 2011 ODI World Cup (MS Dhoni). IPL (2008) is the world's richest T20 league. Cricket is India's most popular sport.",
            "hockey_legacy": "Field hockey is India's national game (unofficially) and a source of pride. India dominated Olympic hockey: 8 golds (1928, 1932, 1936, 1948, 1952, 1956, 1964, 1980), 1 silver, 2 bronzes. The 1936 Berlin Olympics final (India vs Germany) is legendary (Dhyan Chand's performance). India's dominance declined after the 1970s (Pakistan and Netherlands rose, artificial turfs changed the game). India won the Hockey World Cup in 1975. Recent resurgence: bronze at Tokyo 2020, strong performances in World Cup and Asian Games.",
            "sports_development": "India is investing in sports development: Khelo India (grassroots talent identification and support), SAI (training centres), Pro Kabaddi League, Indian Super League (football), Pro Basketball League. Scholarships for young athletes. Infrastructure development (stadiums, academies). Private initiatives (Reliance, Adani). Challenges: limited funding, inadequate infrastructure in rural areas, lack of coaching, academic pressure. Success stories (Neeraj Chopra, PV Sindhu) inspire the next generation.",
            "major_sports_events_india": "India has hosted: 1951 & 1982 Asian Games (Delhi), 2010 Commonwealth Games (Delhi), 1987 & 1996 & 2011 Cricket World Cup (co-hosted), 2023 Cricket World Cup, 2017 FIFA U-17 World Cup, 2021 BWF World Championships. Upcoming: 2036 Olympics bid. Hosting events boosts infrastructure, tourism, and national pride.",
            "famous_indian_athletes": "Cricket: Sachin Tendulkar (100 centuries, 'God of Cricket'), MS Dhoni (3 World Cup wins as captain), Virat Kohli (modern great), Kapil Dev (1983 World Cup). Hockey: Dhyan Chand ('Wizard', 3 Olympic golds), Balbir Singh Sr. (5 goals in 1952 final). Badminton: PV Sindhu, Saina Nehwal. Wrestling: Sushil Kumar, Bajrang Punia. Boxing: Mary Kom, Vijender Singh. Athletics: Neeraj Chopra, PT Usha ('Payyoli Express', 4 Asian Games golds 1985). Tennis: Leander Paes, Mahesh Bhupathi, Sania Mirza. Chess: Viswanathan Anand (5-time World Champion). Swimming: Sajan Prakash. These athletes are role models for Indian youth.",
            "olympic_values": "The Olympic values: Excellence (do your best), Respect (for yourself, others, and the rules), Friendship (building a better world through sport). The Olympics promote peace, unity, and fair play. Athletes from rival nations compete as friends. The Olympic Truce (Ekecheiria) calls for peace during the Games. Sports teach discipline, teamwork, perseverance, and resilience.",
            "anti_doping_wada": "Doping (using performance-enhancing drugs) is banned in sports. WADA (World Anti-Doping Agency, 1999) sets the World Anti-Doping Code. The Prohibited List includes steroids, stimulants, hormones, and more. Athletes are tested before and after competitions. Consequences: disqualification, bans, loss of medals. India's National Anti-Doping Agency (NADA) enforces these rules. Fair play and clean sport are essential for integrity.",
            "esports_growth": "Esports (competitive gaming) is growing rapidly. Games: Dota 2, League of Legends, Counter-Strike, PUBG/BGMI, Fortnite. Prize pools in the millions. Professional players, teams, and leagues. Recognized as a sport by many countries (and the Asian Games 2022/2023). India's esports scene is emerging (BGMI, Fantasy Sports). Benefits: strategic thinking, teamwork, reflexes. Concerns: addiction, screen time. Esports offers career opportunities (players, coaches, streamers, analysts)."
        },
        "notable_figures": [
            "Pierre de Coubertin (1863-1937) - French educator who revived the modern Olympic Games",
            "Dhyan Chand (1905-1979) - 'The Wizard' of hockey, scored 1000+ career goals, 3 Olympic golds",
            "Sachin Tendulkar (1973-) - 'God of Cricket', 100 international centuries, played 24 years",
            "MS Dhoni (1981-) - Captain of India's 2007 T20 and 2011 ODI World Cup wins",
            "Kapil Dev (1959-) - Led India to the 1983 Cricket World Cup victory",
            "PV Sindhu (1995-) - Olympic silver (2016) and bronze (2021), World Championship gold (2019)",
            "Neeraj Chopra (1997-) - Olympic gold in javelin (2020), World Championship gold (2023)",
            "Mary Kom (1982-) - 6-time World Amateur Boxing Champion, Olympic bronze (2012)",
            "Viswanathan Anand (1969-) - 5-time World Chess Champion, 'Lightning Kid'",
            "PT Usha (1964-) - 'Payyoli Express', 4 Asian Games golds (1985), Olympic semi-finalist"
        ],
        "important_events": [
            "776 BC - First Ancient Olympic Games in Olympia, Greece",
            "1896 - First modern Olympic Games in Athens",
            "1928 - India's first Olympic hockey gold (Amsterdam)",
            "1983 - India won the Cricket World Cup (Kapil Dev)",
            "1985 - PT Usha won 4 golds at the Asian Games",
            "2008 - Abhinav Bindra won India's first individual Olympic gold (shooting)",
            "2011 - India won the Cricket World Cup (MS Dhoni)",
            "2014 - India hosted the Youth Olympic Games (Delhi)",
            "2020 - Tokyo Olympics: India's best performance (7 medals, including Neeraj Chopra's gold)",
            "2023 - Neeraj Chopra won the World Athletics Championship gold"
        ],
        "worked_examples": [
            {"topic": "Olympics", "question": "When and where were the first modern Olympic Games held? Who revived them?", "answer": "The first modern Olympic Games were held in Athens, Greece, in 1896. They were revived by Pierre de Coubertin, a French educator, who believed sport could promote peace and international understanding."},
            {"topic": "Hockey", "question": "How many Olympic gold medals has India won in field hockey? Name one legendary player.", "answer": "India has won 8 Olympic gold medals in field hockey (1928, 1932, 1936, 1948, 1952, 1956, 1964, 1980). Dhyan Chand, known as 'The Wizard', is a legendary player who scored over 1000 career goals."},
            {"topic": "Cricket", "question": "When did India win the Cricket World Cup? Who were the captains?", "answer": "India won the ODI World Cup in 1983 (captain: Kapil Dev) and 2011 (captain: MS Dhoni). India also won the T20 World Cup in 2007 (captain: MS Dhoni)."},
            {"topic": "Olympic Medals", "question": "Who was the first Indian to win an individual Olympic gold medal? In which sport?", "answer": "Abhinav Bindra was the first Indian to win an individual Olympic gold medal, in shooting (10m air rifle) at the 2008 Beijing Olympics."},
            {"topic": "Sports Awards", "question": "Name India's highest sporting honour and a coach's award.", "answer": "India's highest sporting honour is the Major Dhyan Chand Khel Ratna Award (formerly Rajiv Gandhi Khel Ratna). The Dronacharya Award is given to coaches for producing medal-winning athletes."}
        ],
        "exercises": [
            {"question": "When and where were the first modern Olympic Games held?", "answer": "The first modern Olympic Games were held in Athens, Greece, in 1896, revived by Pierre de Coubertin."},
            {"question": "How many Olympic gold medals has India won in field hockey? Name the years of the first three.", "answer": "India has won 8 Olympic golds in hockey: 1928, 1932, 1936, 1948, 1952, 1956, 1964, 1980. First three: 1928, 1932, 1936."},
            {"question": "Who led India to the 1983 Cricket World Cup victory?", "answer": "Kapil Dev led India to the 1983 Cricket World Cup victory, defeating the West Indies in the final."},
            {"question": "Who was the first Indian to win an individual Olympic gold? In which event?", "answer": "Abhinav Bindra won the first individual Olympic gold for India, in the 10m air rifle shooting event at the 2008 Beijing Olympics."},
            {"question": "What are the five Olympic rings represent? What is the Olympic motto?", "answer": "The five rings represent the five continents (Africa, Americas, Asia, Europe, Oceania). The Olympic motto is 'Citius, Altius, Fortius' (Faster, Higher, Stronger), now 'Faster, Higher, Stronger - Together'."},
            {"question": "Name three Indian sports awards. What is each for?", "answer": "Khel Ratna (highest sporting honour for outstanding performance), Arjuna Award (for consistent outstanding performance over 4 years), Dronacharya Award (for coaches)."},
            {"question": "What is the IPL? When did it start?", "answer": "The IPL (Indian Premier League) is a professional Twenty20 cricket league in India, started in 2008. It features top Indian and international players and is one of the world's richest sports leagues."},
            {"question": "Who is known as 'The Wizard' of hockey? Why?", "answer": "Dhyan Chand is known as 'The Wizard' of hockey for his exceptional ball control and goal-scoring ability. He scored over 1000 career goals and won 3 Olympic golds (1928, 1932, 1936)."},
            {"question": "What is the Khelo India program? What is its aim?", "answer": "Khelo India is a national program (2018) to promote sports at the grassroots level. Its aim is to identify and nurture young sporting talent through annual games, training, and scholarships."},
            {"question": "What is esports? Is it recognized as a sport?", "answer": "Esports is competitive video gaming (e.g., Dota 2, League of Legends, BGMI). It is recognized as a sport in many countries and was included in the Asian Games 2022/2023. It has professional players, teams, and large prize pools."}
        ],
        "key_facts": [
            "The modern Olympic Games were revived in 1896 in Athens by Pierre de Coubertin.",
            "India has won 8 Olympic gold medals in field hockey (a record for India).",
            "Dhyan Chand is known as 'The Wizard' of hockey.",
            "India won the Cricket World Cup in 1983 (Kapil Dev) and 2011 (MS Dhoni).",
            "Abhinav Bindra was the first Indian to win an individual Olympic gold (2008, shooting).",
            "Neeraj Chopra won India's first Olympic gold in athletics (javelin, 2020).",
            "The Olympic motto is 'Citius, Altius, Fortius - Communiter' (Faster, Higher, Stronger - Together).",
            "PV Sindhu is the first Indian woman to win two Olympic medals (silver 2016, bronze 2021).",
            "The Khel Ratna (now Major Dhyan Chand Khel Ratna) is India's highest sporting honour.",
            "India hosted the Asian Games (1951, 1982) and Commonwealth Games (2010) in Delhi."
        ],
        "enriched_topics": [
            {
                "topic": "The Olympic Movement",
                "sub_topic": "Sport for Peace and Unity",
                "detailed_content": "The Olympic Movement, founded by Pierre de Coubertin, aims to build a better and more peaceful world through sport. The ancient Olympics (776 BC - 393 AD) were held in Olympia, Greece, to honour Zeus. Coubertin revived them in 1896 (Athens) to promote international understanding and physical education. The Olympics are held every 4 years (Summer and Winter alternately). The Olympic symbols: five interlocking rings (blue, yellow, black, green, red) representing the five continents; the Olympic flame (lit in Olympia); the Olympic oath (athletes and officials pledge fair play). The motto 'Citius, Altius, Fortius - Communiter' (Faster, Higher, Stronger - Together) reflects the pursuit of excellence and unity. The Olympic values: Excellence, Respect, and Friendship. The Games bring together athletes from over 200 nations, promoting peace and friendship even among rival countries. The Olympic Truce calls for an end to conflict during the Games. India's Olympic journey began in 1900 (Norman Pritchard). The country's hockey dominance (8 golds) is a source of national pride. Recent individual successes (Bindra, Sindhu, Chopra) mark a new era.",
                "key_concepts": ["Olympics", "Coubertin", "five rings", "Olympic flame", "motto", "values", "peace", "India's medals"],
                "formulas": [],
                "examples": ["Five rings: 5 continents united", "Olympic flame: lit in Olympia, Greece", "India: 8 hockey golds, 39 total medals"],
                "experiment": "Research the history of the Olympic Games. Create a timeline showing the ancient and modern Olympics, host cities, and India's medal wins. Discuss how the Olympics promote peace and international friendship."
            },
            {
                "topic": "India's Sporting Journey",
                "sub_topic": "From Hockey Dominance to Individual Glory",
                "detailed_content": "India's sporting history is a story of dominance, decline, and resurgence. Field hockey was India's golden sport: 8 Olympic golds (1928-1980), led by legends like Dhyan Chand. India's dominance declined after the 1970s due to the introduction of artificial turfs (which favoured European techniques) and lack of investment. Cricket emerged as India's most popular sport: 1983 World Cup (Kapil Dev) and 2011 World Cup (MS Dhoni) are national celebrations. The IPL (2008) transformed cricket into a billion-dollar industry. Individual sports saw breakthroughs: Abhinav Bindra (2008 shooting gold - first individual), Sushil Kumar (wrestling), PV Sindhu (badminton), Sakshi Malik (wrestling), Neeraj Chopra (2020 javelin gold - first athletics gold). Tokyo 2020: India's best Olympics (7 medals). The government and private sector are investing in sports: Khelo India, SAI, Pro Leagues (Kabaddi, Football, Basketball). The next generation (inspired by these successes) is breaking barriers in athletics, swimming, and more. India aims for a strong showing at the 2024 Paris Olympics and beyond.",
                "key_concepts": ["hockey dominance", "cricket", "individual medals", "Tokyo 2020", "sports investment", "Khelo India", "resurgence"],
                "formulas": [],
                "examples": ["Hockey: 8 Olympic golds (1928-1980)", "Cricket: 1983, 2011 World Cup wins", "Tokyo 2020: 7 medals (best ever)"],
                "experiment": "Create a poster showing India's Olympic medals over the years. Highlight the shift from team (hockey) to individual (shooting, wrestling, badminton, athletics) success. Interview a sports enthusiast about their favourite Indian athlete."
            },
            {
                "topic": "Sports and National Identity",
                "sub_topic": "How Sport Unites a Nation",
                "detailed_content": "Sports play a crucial role in shaping national identity and unity. In India, cricket is more than a game - it is a unifying force that transcends language, religion, and region. When India wins the World Cup, the entire nation celebrates. Field hockey's golden era (1928-1980) gave Indians pride and a sense of superiority on the world stage. Individual successes (Bindra, Sindhu, Chopra) inspire millions of young athletes. Sports teach values: discipline, teamwork, perseverance, fair play, and resilience. They also promote health and fitness. Major events (Olympics, World Cup, Asian Games) foster national pride and international goodwill. The government's investment in sports (Khelo India, SAI, infrastructure) reflects the importance of sports in national development. Sports also have economic impact: broadcasting rights, sponsorships, tourism, and job creation. However, challenges remain: limited funding for non-cricket sports, inadequate infrastructure in rural areas, and the pressure to succeed. Despite this, sports continue to unite and inspire Indians, creating heroes and memories that last a lifetime.",
                "key_concepts": ["national identity", "cricket", "unity", "values", "health", "economic impact", "challenges"],
                "formulas": [],
                "examples": ["Cricket World Cup: entire nation celebrates", "Hockey golds: national pride (1928-1980)", "Khelo India: government investment in sports"],
                "experiment": "Discuss with your class how sports unite people. Write an essay on 'The Role of Sports in National Unity'. Research how a major sporting event (like the World Cup or Olympics) affected India's national morale."
            }
        ]
    }
]

def build():
    complete = {
        "metadata": {
            "board": "ICSE",
            "class": 9,
            "subject": "General Knowledge",
            "textbook": "ICSE General Knowledge Curriculum",
            "academic_year": "2026-27",
            "data_type": "complete",
            "total_chapters": len(CHAPTERS),
            "description": "Comprehensive General Knowledge dataset covering Current Affairs, Indian Geography, Polity, Economy, Science & Technology, History & Heritage, and Sports.",
            "enriched_topics_added": sum(len(c.get("enriched_topics", [])) for c in CHAPTERS),
            "enrichment_date": "2026-12-03"
        },
        "chapters": CHAPTERS
    }
    
    with open(OUT / "icse_class9_general_knowledge_complete.json", "w", encoding="utf-8") as f:
        json.dump(complete, f, indent=2, ensure_ascii=False)
    
    rag_rows = []
    for ch in CHAPTERS:
        for term, definition in ch.get("definitions", {}).items():
            rag_rows.append({
                "chapter_id": ch["id"], "chapter_title": ch["title"],
                "type": "definition", "term": term, "content": definition,
                "question": f"What is {term}?", "answer": definition
            })
        for concept, explanation in ch.get("key_concepts", {}).items():
            rag_rows.append({
                "chapter_id": ch["id"], "chapter_title": ch["title"],
                "type": "key_concept", "term": concept.replace("_", " ").title(),
                "content": explanation,
                "question": f"Explain {concept.replace('_', ' ')}", "answer": explanation
            })
        for fact in ch.get("key_facts", []):
            rag_rows.append({
                "chapter_id": ch["id"], "chapter_title": ch["title"],
                "type": "key_fact", "term": "", "content": fact,
                "question": f"State a key fact about {ch['title']}", "answer": fact
            })
        for ex in ch.get("exercises", []):
            rag_rows.append({
                "chapter_id": ch["id"], "chapter_title": ch["title"],
                "type": "exercise", "term": "", "content": ex["question"] + " | " + ex["answer"],
                "question": ex["question"], "answer": ex["answer"]
            })
    
    pd.DataFrame(rag_rows).to_csv(OUT / "icse_class9_general_knowledge_rag.csv", index=False)
    
    enriched_rows = []
    for ch in CHAPTERS:
        for et in ch.get("enriched_topics", []):
            enriched_rows.append({
                "chapter_id": ch["id"], "chapter_title": ch["title"],
                "topic": et["topic"], "sub_topic": et["sub_topic"],
                "detailed_content": et["detailed_content"],
                "key_concepts": "; ".join(et.get("key_concepts", [])),
                "examples": " | ".join(et.get("examples", [])),
                "experiment": et.get("experiment", "")
            })
    
    pd.DataFrame(enriched_rows).to_csv(OUT / "icse_class9_general_knowledge_enriched_rag.csv", index=False)
    
    print(f"Complete JSON: {OUT / 'icse_class9_general_knowledge_complete.json'} ({len(CHAPTERS)} chapters)")
    print(f"RAG CSV: {OUT / 'icse_class9_general_knowledge_rag.csv'} ({len(rag_rows)} rows)")
    print(f"Enriched CSV: {OUT / 'icse_class9_general_knowledge_enriched_rag.csv'} ({len(enriched_rows)} rows)")

if __name__ == "__main__":
    build()
