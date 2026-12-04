#!/usr/bin/env python3
"""
Build ICSE Class 7 General Knowledge dataset.
Output: class7/general_knowledge/ with JSON + CSV files.
Format matches Class 6 General Knowledge structure.
Based on IGKO Class 7 syllabus + standard ICSE GK textbooks.
"""

import json
import csv
import os

CHAPTERS = [
    {
        "id": 1,
        "title": "Our Universe and Space Exploration",
        "definitions": {
            "Universe": "The vast expanse that contains all matter, energy, galaxies, stars, planets, and everything that exists.",
            "Galaxy": "A huge collection of stars, gas, dust, and dark matter held together by gravity.",
            "Milky Way": "The spiral galaxy that contains our Solar System; it has about 100-400 billion stars.",
            "Solar System": "The Sun and all the celestial bodies (planets, moons, asteroids, comets) that orbit around it.",
            "Sun": "The star at the center of our Solar System; it provides light and heat to all the planets.",
            "Planet": "A large celestial body that orbits a star, is spherical in shape, and has cleared its orbit of other debris.",
            "Dwarf Planet": "A celestial body that orbits the Sun and is spherical but has not cleared its orbit (e.g., Pluto, Ceres).",
            "Mercury": "The smallest and closest planet to the Sun; it has no atmosphere and extreme temperature variations.",
            "Venus": "The second planet from the Sun; the hottest planet due to its thick atmosphere of carbon dioxide.",
            "Earth": "The third planet from the Sun; the only known planet to support life, with liquid water and an oxygen-rich atmosphere.",
            "Mars": "The fourth planet from the Sun; known as the 'Red Planet' due to iron oxide on its surface.",
            "Jupiter": "The largest planet in the Solar System; a gas giant with a Great Red Spot.",
            "Saturn": "The sixth planet from the Sun; famous for its spectacular ring system made of ice and rock.",
            "Uranus": "The seventh planet from the Sun; an ice giant that rotates on its side.",
            "Neptune": "The eighth and farthest planet from the Sun; a cold ice giant with strong winds.",
            "Moon": "Earth's only natural satellite; it affects tides and has no atmosphere.",
            "Asteroid Belt": "A region between Mars and Jupiter where most asteroids orbit the Sun.",
            "Comet": "An icy body that develops a glowing tail when it approaches the Sun; e.g., Halley's Comet.",
            "Meteor": "A space rock that burns up in Earth's atmosphere, creating a streak of light ('shooting star').",
            "Meteorite": "A meteor that survives passage through the atmosphere and lands on Earth's surface.",
            "Light Year": "The distance light travels in one year (about 9.46 trillion km).",
            "Black Hole": "A region in space where gravity is so strong that nothing, not even light, can escape.",
            "Nebula": "A giant cloud of dust and gas in space; often a star-forming region.",
            "Satellite": "Any object that orbits a planet; can be natural (Moon) or artificial (ISS).",
            "Orbit": "The curved path of a celestial object or spacecraft around a star, planet, or moon."
        },
        "key_concepts": {
            "planets_order": "The 8 planets in order from the Sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune (Mnemonic: 'My Very Educated Mother Just Served Us Noodles').",
            "inner_vs_outer": "Inner (terrestrial) planets: Mercury, Venus, Earth, Mars (rocky, small). Outer (gas/ice) planets: Jupiter, Saturn, Uranus, Neptune (gaseous, large).",
            "why_earth_has_life": "Earth has liquid water, a breathable atmosphere (oxygen), suitable temperature, and protection from harmful radiation.",
            "day_and_night": "Day and night are caused by Earth's rotation on its axis (once every 24 hours).",
            "seasons": "Seasons are caused by Earth's tilt (23.5°) and its revolution around the Sun (365.25 days).",
            "phases_of_moon": "The Moon's phases (new, crescent, quarter, gibbous, full) are caused by its position relative to Earth and the Sun.",
            "eclipse": "A solar eclipse occurs when the Moon blocks the Sun; a lunar eclipse occurs when Earth blocks sunlight from reaching the Moon.",
            "pluto_reclassification": "Pluto was reclassified as a 'dwarf planet' by the IAU in 2006 because it has not cleared its orbit.",
            "space_missions": "India's Chandrayaan (Moon) and Mangalyaan (Mars) missions made India a leading space power.",
            "iss": "The International Space Station (ISS) is a habitable artificial satellite orbiting Earth since 1998."
        },
        "notable_figures": [
            "Nicolaus Copernicus (1473-1543) - Proposed the heliocentric model (Sun at the center)",
            "Galileo Galilei (1564-1642) - First to use a telescope to observe planets and moons",
            "Johannes Kepler (1571-1630) - Discovered the three laws of planetary motion",
            "Isaac Newton (1643-1727) - Formulated the law of universal gravitation",
            "Edwin Hubble (1889-1953) - Discovered that the universe is expanding",
            "Neil Armstrong (1930-2012) - First human to walk on the Moon (1969)",
            "Kalpana Chawla (1962-2003) - First Indian-origin woman in space; died in the Space Shuttle Columbia disaster",
            "Rakesh Sharma (b. 1949) - First Indian in space (1984, aboard Soyuz T-11)",
            "Sunita Williams (b. 1965) - Indian-American astronaut with record spacewalks",
            "Valentina Tereshkova (b. 1937) - First woman in space (1963)"
        ],
        "important_events": [
            "1957 - Sputnik 1, the first artificial satellite, launched by the USSR",
            "1961 - Yuri Gagarin becomes the first human in space",
            "1969 - Apollo 11: Neil Armstrong and Buzz Aldrin walk on the Moon",
            "1977 - Voyager 1 and 2 launched to explore the outer planets",
            "1990 - Hubble Space Telescope launched into orbit",
            "1998 - International Space Station (ISS) assembly begins",
            "2006 - Pluto reclassified as a dwarf planet by the IAU",
            "2013 - India's Mangalyaan (Mars Orbiter Mission) reaches Mars",
            "2019 - First image of a black hole captured by the Event Horizon Telescope",
            "2021 - James Webb Space Telescope launched; Perseverance rover lands on Mars",
            "2023 - Chandrayaan-3 successfully lands on the Moon's south pole"
        ],
        "worked_examples": [
            "Name the largest and smallest planets in the Solar System. Largest: Jupiter; Smallest: Mercury.",
            "Why is Venus called the 'Evening Star' or 'Morning Star'? Because it is the brightest object in the sky after the Sun and Moon, visible at dawn or dusk.",
            "What causes day and night? Earth's rotation on its axis once every 24 hours.",
            "What is the difference between a meteor and a meteorite? A meteor burns up in the atmosphere; a meteorite reaches the ground.",
            "Why was Pluto reclassified? In 2006, the IAU reclassified Pluto as a 'dwarf planet' because it has not cleared its orbit of other debris.",
            "What is India's Mars mission called? Mangalyaan (Mars Orbiter Mission), launched in 2013."
        ],
        "exercises": [
            {
                "question": "What is the Solar System?",
                "answer": "The Sun and all the celestial bodies (planets, moons, asteroids, comets) that orbit around it."
            },
            {
                "question": "Name the planet closest to the Sun.",
                "answer": "Mercury."
            },
            {
                "question": "Which planet is known as the 'Red Planet'?",
                "answer": "Mars."
            },
            {
                "question": "Which is the largest planet in the Solar System?",
                "answer": "Jupiter."
            },
            {
                "question": "Why was Pluto reclassified as a dwarf planet?",
                "answer": "In 2006, the IAU reclassified Pluto because it has not cleared its orbit of other debris."
            },
            {
                "question": "What is a light year?",
                "answer": "The distance light travels in one year (about 9.46 trillion km)."
            },
            {
                "question": "What causes the seasons on Earth?",
                "answer": "Earth's tilt (23.5°) and its revolution around the Sun."
            },
            {
                "question": "What is a black hole?",
                "answer": "A region in space where gravity is so strong that nothing, not even light, can escape."
            },
            {
                "question": "Who was the first Indian in space?",
                "answer": "Rakesh Sharma (1984, aboard Soyuz T-11)."
            },
            {
                "question": "What is India's Mars mission called?",
                "answer": "Mangalyaan (Mars Orbiter Mission), launched in 2013."
            },
            {
                "question": "What is the International Space Station (ISS)?",
                "answer": "A habitable artificial satellite orbiting Earth since 1998, used for scientific research."
            },
            {
                "question": "What is a nebula?",
                "answer": "A giant cloud of dust and gas in space; often a star-forming region."
            },
            {
                "question": "Which planet rotates on its side?",
                "answer": "Uranus."
            },
            {
                "question": "What was the first artificial satellite?",
                "answer": "Sputnik 1, launched by the USSR in 1957."
            },
            {
                "question": "What is the asteroid belt?",
                "answer": "A region between Mars and Jupiter where most asteroids orbit the Sun."
            }
        ],
        "key_facts": [
            "The Sun is about 4.6 billion years old and is a medium-sized star.",
            "Light from the Sun takes about 8 minutes to reach Earth.",
            "Venus is the hottest planet (462°C) even though Mercury is closer to the Sun.",
            "A day on Venus is longer than its year (243 Earth days to rotate, 225 Earth days to orbit).",
            "Jupiter's Great Red Spot is a storm larger than Earth that has raged for centuries.",
            "Saturn's rings are made of billions of pieces of ice and rock.",
            "Uranus rotates on its side, likely due to a massive collision in its past.",
            "Neptune has the strongest winds in the Solar System (up to 2,100 km/h).",
            "The Milky Way is about 100,000 light years across.",
            "There are estimated to be over 2 trillion galaxies in the observable universe.",
            "India's Chandrayaan-3 (2023) made India the first country to land near the Moon's south pole.",
            "The Moon has no atmosphere, which is why there is no sound or weather on the Moon.",
            "Comet Halley appears every 76 years; it was last seen in 1986 and will return in 2061.",
            "The James Webb Space Telescope (2021) can see galaxies formed just after the Big Bang."
        ],
        "enriched_topics": [
            {
                "topic": "Space Exploration: Missions and Discoveries",
                "sub_topic": "How Humanity Has Studied the Cosmos",
                "detailed_content": "Space exploration has revealed incredible discoveries: (1) The Apollo missions (1969-1972) landed 12 astronauts on the Moon; (2) The Voyager probes (1977) are now in interstellar space, carrying the Golden Record with messages from Earth; (3) The Hubble Space Telescope (1990) has captured stunning images of distant galaxies; (4) Mars rovers (Spirit, Opportunity, Curiosity, Perseverance) have explored the Red Planet, searching for signs of past life; (5) The James Webb Space Telescope (2021) observes the earliest galaxies; (6) India's Chandrayaan and Mangalyaan missions made India a leading space power. Space exploration helps us understand our origins, search for habitable worlds, and develop new technologies.",
                "key_concepts": [
                    "space exploration",
                    "Apollo missions",
                    "Voyager",
                    "Mars rovers",
                    "Hubble",
                    "Chandrayaan"
                ],
                "formulas": [],
                "examples": [
                    "Apollo 11 (1969) - First Moon landing with Neil Armstrong and Buzz Aldrin",
                    "Chandrayaan-3 (2023) - India's successful Moon landing near the south pole",
                    "Mangalyaan (2014) - India's Mars Orbiter Mission, first Asian nation to reach Mars orbit"
                ],
                "experiment": "Create a model of the Solar System using balls of different sizes to represent the planets, placed at proportional distances. Label each planet and note one unique fact about it."
            }
        ]
    },
    {
        "id": 2,
        "title": "Science, Technology and Inventions",
        "definitions": {
            "Technology": "The application of scientific knowledge for practical purposes, especially in industry.",
            "Invention": "A unique or novel device, method, or process created for the first time.",
            "Discovery": "The finding of something that already exists but was previously unknown.",
            "Artificial Intelligence (AI)": "The simulation of human intelligence by computer systems, including learning and problem-solving.",
            "Robot": "A machine capable of carrying out complex actions automatically, often programmable by a computer.",
            "Internet": "A global system of interconnected computer networks that uses the Internet protocol suite (TCP/IP).",
            "Smartphone": "A mobile phone with advanced features like internet access, apps, and a touch screen.",
            "Computer": "An electronic device that stores, retrieves, and processes data, and can be programmed with instructions.",
            "Software": "The programs and other operating information used by a computer.",
            "Hardware": "The physical parts of a computer (monitor, keyboard, CPU, etc.).",
            "Programming": "The process of creating a set of instructions that tell a computer how to perform a task.",
            "Electricity": "A form of energy resulting from the existence of charged particles, used as a source of power.",
            "Steam Engine": "A heat engine that performs mechanical work using steam as its working fluid.",
            "Telephone": "A telecommunications device that transmits sound (usually voice) over a distance.",
            "Radio": "A device that receives and decodes radio waves to produce sound.",
            "Television": "A telecommunication medium for transmitting moving images and sound.",
            "Vaccination": "The administration of a vaccine to help the body develop immunity to a disease.",
            "Penicillin": "The first true antibiotic, discovered by Alexander Fleming in 1928, used to treat bacterial infections.",
            "X-ray": "A form of electromagnetic radiation used to view the internal structure of objects, especially bones.",
            "Microscope": "An instrument used to see objects that are too small to be seen by the naked eye."
        },
        "key_concepts": {
            "industrial_revolution": "The transition to new manufacturing processes (1760-1840), starting in Britain with the steam engine.",
            "digital_revolution": "The shift from mechanical and analog electronic technology to digital electronics (1950s-present).",
            "ai_applications": "AI is used in voice assistants (Siri, Alexa), self-driving cars, medical diagnosis, and recommendation systems.",
            "internet_history": "The internet began as ARPANET (1969) and evolved into the World Wide Web (1989, Tim Berners-Lee).",
            "renewable_energy": "Solar, wind, hydro, and geothermal energy are renewable sources that don't deplete natural resources.",
            "genetic_engineering": "The direct manipulation of an organism's genes using biotechnology (e.g., CRISPR, GMOs).",
            "nanotechnology": "The manipulation of matter on an atomic and molecular scale (1-100 nanometers).",
            "3d_printing": "A process of making three-dimensional solid objects from a digital file by adding material layer by layer."
        },
        "notable_figures": [
            "Thomas Edison (1847-1931) - Invented the practical light bulb, phonograph, and motion picture camera",
            "Alexander Graham Bell (1847-1922) - Invented the telephone (1876)",
            "Nikola Tesla (1856-1943) - Pioneered alternating current (AC) electricity and wireless transmission",
            "Marie Curie (1867-1934) - Discovered radium and polonium; first woman to win a Nobel Prize",
            "Albert Einstein (1879-1955) - Developed the theory of relativity (E=mc²)",
            "Alexander Fleming (1881-1955) - Discovered penicillin (1928), the first antibiotic",
            "Tim Berners-Lee (b. 1955) - Invented the World Wide Web (1989)",
            "Steve Jobs (1955-2011) - Co-founded Apple; revolutionized personal computing and smartphones",
            "Elon Musk (b. 1971) - Founded SpaceX, Tesla; pioneering electric vehicles and space travel",
            "Grace Hopper (1906-1992) - Pioneered computer programming; developed the first compiler"
        ],
        "important_events": [
            "1769 - James Watt patents the steam engine",
            "1876 - Alexander Graham Bell patents the telephone",
            "1879 - Thomas Edison demonstrates the practical light bulb",
            "1903 - Wright brothers make the first powered flight",
            "1928 - Alexander Fleming discovers penicillin",
            "1947 - The transistor is invented at Bell Labs",
            "1969 - ARPANET (precursor to the internet) is launched",
            "1989 - Tim Berners-Lee invents the World Wide Web",
            "1991 - The internet becomes publicly available",
            "2007 - Apple releases the first iPhone",
            "2012 - The Higgs boson is discovered at CERN"
        ],
        "worked_examples": [
            "Who invented the telephone? Alexander Graham Bell (1876).",
            "What is the difference between an invention and a discovery? An invention is something created for the first time; a discovery is finding something that already exists.",
            "What is AI? Artificial Intelligence is the simulation of human intelligence by computer systems.",
            "Who invented the World Wide Web? Tim Berners-Lee (1989).",
            "What is penicillin? The first true antibiotic, discovered by Alexander Fleming in 1928.",
            "What is 3D printing? A process of making 3D objects from a digital file by adding material layer by layer."
        ],
        "exercises": [
            {
                "question": "Who invented the light bulb?",
                "answer": "Thomas Edison (1879)."
            },
            {
                "question": "What is the difference between an invention and a discovery?",
                "answer": "An invention is something created for the first time; a discovery is finding something that already exists."
            },
            {
                "question": "What is AI? Give two examples.",
                "answer": "Artificial Intelligence is the simulation of human intelligence by computers. Examples: Siri, self-driving cars."
            },
            {
                "question": "Who invented the telephone?",
                "answer": "Alexander Graham Bell (1876)."
            },
            {
                "question": "What is the World Wide Web? Who invented it?",
                "answer": "A system of interlinked hypertext documents accessed via the internet. Invented by Tim Berners-Lee (1989)."
            },
            {
                "question": "What is penicillin? Who discovered it?",
                "answer": "The first true antibiotic. Discovered by Alexander Fleming in 1928."
            },
            {
                "question": "What is renewable energy? Name two types.",
                "answer": "Energy from sources that don't deplete. Examples: solar, wind, hydro."
            },
            {
                "question": "What is 3D printing?",
                "answer": "A process of making 3D objects from a digital file by adding material layer by layer."
            },
            {
                "question": "Who discovered radium and polonium?",
                "answer": "Marie Curie."
            },
            {
                "question": "What is the theory of relativity? Who proposed it?",
                "answer": "A theory describing gravity as a curvature of spacetime. Proposed by Albert Einstein (1915)."
            },
            {
                "question": "What was ARPANET?",
                "answer": "The precursor to the internet, launched in 1969."
            },
            {
                "question": "Who invented the first iPhone?",
                "answer": "Apple, under Steve Jobs, released the first iPhone in 2007."
            }
        ],
        "key_facts": [
            "Thomas Edison held over 1,000 patents in his lifetime.",
            "The first computer (ENIAC, 1945) weighed 30 tons and filled a large room.",
            "The transistor (1947) is the building block of all modern electronics.",
            "Marie Curie is the only person to win Nobel Prizes in two different sciences (Physics and Chemistry).",
            "The internet was originally called ARPANET (1969).",
            "The first iPhone (2007) revolutionized the smartphone industry.",
            "The Higgs boson (2012) is called the 'God particle' and explains how particles get mass.",
            "CRISPR is a gene-editing technology that allows precise DNA modifications.",
            "The James Webb Space Telescope cost about $10 billion and is the most powerful space telescope.",
            "SpaceX's Falcon 9 is the first orbital-class rocket capable of reflight."
        ],
        "enriched_topics": [
            {
                "topic": "The Digital Revolution",
                "sub_topic": "How Technology Changed Our World",
                "detailed_content": "The Digital Revolution (1950s-present) transformed society: (1) The transistor (1947) replaced vacuum tubes, making electronics smaller and more reliable; (2) The microprocessor (1971) put a computer on a single chip; (3) The personal computer (1970s-80s) brought computing to homes; (4) The internet (1990s) connected the world; (5) The smartphone (2007) put a computer in every pocket; (6) AI and machine learning (2010s-present) are transforming industries. Each innovation built on the previous, creating an exponentially accelerating pace of change.",
                "key_concepts": [
                    "transistor",
                    "microprocessor",
                    "personal computer",
                    "internet",
                    "smartphone",
                    "AI"
                ],
                "formulas": [],
                "examples": [
                    "ENIAC (1945) - First general-purpose electronic computer",
                    "iPhone (2007) - Revolutionized mobile computing",
                    "ChatGPT (2022) - AI language model that can generate human-like text"
                ],
                "experiment": "Research how a smartphone works. Create a diagram showing its main components (CPU, memory, camera, battery, screen) and explain what each does."
            }
        ]
    },
    {
        "id": 3,
        "title": "Indian Culture, Heritage and Great Leaders",
        "definitions": {
            "Culture": "The customs, arts, social institutions, and achievements of a particular nation or group.",
            "Heritage": "Valued objects and qualities such as historic buildings and cultural traditions passed down from previous generations.",
            "Civilization": "A complex human society with cities, government, religion, and writing (e.g., Indus Valley Civilization).",
            "Veda": "Ancient sacred texts of Hinduism (Rig, Yajur, Sama, Atharva Vedas).",
            "Upanishad": "Ancient Indian philosophical texts that form the theoretical basis of Hindu philosophy.",
            "Guru": "A spiritual teacher or guide in Hinduism, Buddhism, and Sikhism.",
            "Ashoka": "The Mauryan emperor (268-232 BCE) who spread Buddhism after the Kalinga War.",
            "Gandhiji": "Mahatma Gandhi (1869-1948), leader of India's independence movement, advocate of non-violence.",
            "Nehru": "Jawaharlal Nehru (1889-1964), India's first Prime Minister.",
            "Ambedkar": "B.R. Ambedkar (1891-1956), architect of the Indian Constitution.",
            "Taj Mahal": "A white marble mausoleum in Agra, built by Shah Jahan for his wife Mumtaz Mahal (1632-1653).",
            "Qutub Minar": "A 73-meter tall minaret in Delhi, built in 1199, a UNESCO World Heritage Site.",
            "Ajanta Ellora": "Ancient rock-cut cave temples in Maharashtra, UNESCO World Heritage Sites.",
            "Bharatanatyam": "A classical dance form from Tamil Nadu.",
            "Kathak": "A classical dance form from North India.",
            "Yoga": "A spiritual and physical practice originating in ancient India, focusing on body, mind, and spirit.",
            "Ayurveda": "A traditional system of medicine from India, focusing on balance of body, mind, and spirit.",
            "Sanskrit": "An ancient Indo-Aryan language, the liturgical language of Hinduism.",
            "Unity in Diversity": "India's principle of maintaining unity despite vast cultural, linguistic, and religious diversity.",
            "Panchsheel": "The five principles of peaceful coexistence between nations, proposed by India."
        },
        "key_concepts": {
            "indus_valley": "One of the world's earliest civilizations (2500-1500 BCE) in present-day Pakistan and northwest India.",
            "vedic_period": "The period (1500-500 BCE) when the Vedas were composed; foundation of Hindu culture.",
            "golden_age": "The Gupta Empire (320-550 CE) is called India's 'Golden Age' for advances in science, math, and art.",
            "independence_movement": "India's struggle for independence (1857-1947), led by Gandhi, Nehru, Bose, and others.",
            "non_violence": "Gandhi's principle of Ahimsa (non-violence) as a tool for social and political change.",
            "bhoodan_movement": "Vinoba Bhave's land gift movement (1951) to redistribute land to the landless.",
            "space_program": "ISRO (Indian Space Research Organisation) has achieved milestones like Chandrayaan and Mangalyaan.",
            "digital_india": "A government program to transform India into a digitally empowered society (2015)."
        },
        "notable_figures": [
            "Mahatma Gandhi (1869-1948) - Father of the Nation; led India's independence movement through non-violence",
            "Jawaharlal Nehru (1889-1964) - India's first Prime Minister; architect of modern India",
            "B.R. Ambedkar (1891-1956) - Architect of the Indian Constitution; champion of social justice",
            "Subhas Chandra Bose (1897-1945) - Led the Indian National Army for India's independence",
            "Sardar Vallabhbhai Patel (1875-1950) - Integrated 562 princely states into India",
            "Rabindranath Tagore (1861-1941) - First Asian Nobel laureate (Literature, 1913); wrote India's national anthem",
            "C.V. Raman (1888-1970) - Discovered the Raman Effect; first Asian to win a Nobel Prize in Science",
            "Homi Bhabha (1909-1966) - Father of India's nuclear program",
            "Vikram Sarabhai (1919-1971) - Father of India's space program",
            "APJ Abdul Kalam (1931-2015) - Missile man of India; 11th President of India"
        ],
        "important_events": [
            "2500 BCE - Indus Valley Civilization flourishes",
            "1500 BCE - Vedic period begins; Vedas composed",
            "322 BCE - Maurya Empire founded by Chandragupta Maurya",
            "261 BCE - Kalinga War; Ashoka embraces Buddhism",
            "1857 - First War of Indian Independence (Sepoy Mutiny)",
            "1915 - Gandhi returns to India from South Africa",
            "1930 - Dandi March (Salt Satyagraha)",
            "1947 - India gains independence (August 15)",
            "1950 - Indian Constitution comes into effect (January 26)",
            "1969 - ISRO (Indian Space Research Organisation) established",
            "2013 - India's Mangalyaan reaches Mars orbit"
        ],
        "worked_examples": [
            "Who is the Father of the Nation? Mahatma Gandhi.",
            "What is the Indus Valley Civilization? One of the world's earliest civilizations (2500-1500 BCE) in present-day Pakistan and northwest India.",
            "Who wrote India's national anthem? Rabindranath Tagore.",
            "What is the Raman Effect? The change in wavelength of light when it is deflected by molecules, discovered by C.V. Raman.",
            "Who is the architect of the Indian Constitution? B.R. Ambedkar.",
            "What is 'Unity in Diversity'? India's principle of maintaining unity despite vast cultural, linguistic, and religious diversity."
        ],
        "exercises": [
            {
                "question": "Who is the Father of the Nation?",
                "answer": "Mahatma Gandhi."
            },
            {
                "question": "What is the Indus Valley Civilization?",
                "answer": "One of the world's earliest civilizations (2500-1500 BCE) in present-day Pakistan and northwest India."
            },
            {
                "question": "Who wrote India's national anthem?",
                "answer": "Rabindranath Tagore."
            },
            {
                "question": "What is the Raman Effect?",
                "answer": "The change in wavelength of light when it is deflected by molecules, discovered by C.V. Raman."
            },
            {
                "question": "Who is the architect of the Indian Constitution?",
                "answer": "B.R. Ambedkar."
            },
            {
                "question": "What is Yoga? Where did it originate?",
                "answer": "A spiritual and physical practice focusing on body, mind, and spirit. Originated in ancient India."
            },
            {
                "question": "Who led the Indian National Army?",
                "answer": "Subhas Chandra Bose."
            },
            {
                "question": "What is ISRO? When was it established?",
                "answer": "Indian Space Research Organisation. Established in 1969."
            },
            {
                "question": "Who is the Father of India's space program?",
                "answer": "Vikram Sarabhai."
            },
            {
                "question": "What is the Taj Mahal? Who built it?",
                "answer": "A white marble mausoleum in Agra. Built by Shah Jahan for his wife Mumtaz Mahal (1632-1653)."
            },
            {
                "question": "What is Ayurveda?",
                "answer": "A traditional system of medicine from India, focusing on balance of body, mind, and spirit."
            },
            {
                "question": "When did India gain independence?",
                "answer": "August 15, 1947."
            }
        ],
        "key_facts": [
            "The Indus Valley Civilization had planned cities with drainage systems (Harappa, Mohenjo-daro).",
            "India is the largest democracy in the world with over 900 million voters.",
            "The Indian Constitution is the longest written constitution of any sovereign country.",
            "Rabindranath Tagore wrote both India's and Bangladesh's national anthems.",
            "C.V. Raman was the first Asian to win a Nobel Prize in Science (Physics, 1930).",
            "The Qutub Minar is 73 meters tall and was built in 1199.",
            "India has 22 officially recognized languages.",
            "The Taj Mahal takes about 22 years to build and employs 20,000 workers.",
            "India's space program has achieved Moon and Mars missions at low cost.",
            "Yoga Day is celebrated internationally on June 21st."
        ],
        "enriched_topics": [
            {
                "topic": "India's Scientific Heritage",
                "sub_topic": "Ancient and Modern Contributions to Science",
                "detailed_content": "India has a rich scientific heritage: (1) Ancient: Aryabhata (476-550 CE) calculated the value of pi and proposed that Earth rotates on its axis; Brahmagupta (598-668 CE) introduced the concept of zero and negative numbers; Sushruta (600 BCE) performed complex surgeries. (2) Modern: C.V. Raman discovered the Raman Effect (1928); Homi Bhabha built India's nuclear program; Vikram Sarabhai founded ISRO; APJ Abdul Kalam developed India's missile program. India's space program has achieved remarkable milestones like Chandrayaan (Moon) and Mangalyaan (Mars) at low cost.",
                "key_concepts": [
                    "Aryabhata",
                    "zero",
                    "Raman Effect",
                    "nuclear program",
                    "space program",
                    "ISRO"
                ],
                "formulas": [],
                "examples": [
                    "Aryabhata calculated pi = 3.1416 (5th century CE)",
                    "Brahmagupta introduced zero as a number (7th century CE)",
                    "Chandrayaan-3 (2023) - India's successful Moon landing"
                ],
                "experiment": "Research the contributions of ancient Indian scientists. Create a timeline showing their discoveries and inventions."
            }
        ]
    },
    {
        "id": 4,
        "title": "World Geography and Famous Landmarks",
        "definitions": {
            "Continent": "A large continuous mass of land. There are seven continents on Earth.",
            "Ocean": "A vast body of salt water. There are five oceans: Pacific, Atlantic, Indian, Southern, Arctic.",
            "Mountain": "A large natural elevation of the Earth's surface rising abruptly from the surrounding land.",
            "River": "A large natural stream of water flowing in a channel to the sea, a lake, or another stream.",
            "Desert": "A barren area of landscape with little precipitation and sparse vegetation.",
            "Island": "A piece of land surrounded by water.",
            "Peninsula": "A piece of land almost surrounded by water or projecting out into a body of water.",
            "Plateau": "A flat, elevated landform that rises sharply above the surrounding area on at least one side.",
            "Volcano": "A mountain or hill with a crater through which lava, rock fragments, hot vapor, and gas are ejected.",
            "Rainforest": "A dense forest in a tropical area with high rainfall, rich biodiversity.",
            "Everest": "The highest mountain in the world (8,849 m), located in the Himalayas on the Nepal-China border.",
            "Nile": "The longest river in the world (6,650 km), flowing through northeastern Africa.",
            "Amazon": "The largest river by discharge volume, in South America.",
            "Sahara": "The largest hot desert in the world, in northern Africa.",
            "Great Barrier Reef": "The world's largest coral reef system, off the coast of Australia.",
            "Eiffel Tower": "A wrought-iron lattice tower in Paris, France, built in 1889.",
            "Pyramids of Giza": "Ancient Egyptian tombs, the only surviving Wonder of the Ancient World.",
            "Great Wall of China": "A series of fortifications built to protect Chinese states from invasions.",
            "Taj Mahal": "A white marble mausoleum in Agra, India, a UNESCO World Heritage Site.",
            "Colosseum": "An oval amphitheatre in Rome, Italy, the largest ancient amphitheatre ever built."
        },
        "key_concepts": {
            "seven_continents": "Asia, Africa, North America, South America, Antarctica, Europe, Australia (Oceania).",
            "five_oceans": "Pacific (largest), Atlantic, Indian, Southern (Antarctic), Arctic (smallest).",
            "seven_wonders": "Great Wall of China, Petra, Colosseum, Chichen Itza, Machu Picchu, Taj Mahal, Christ the Redeemer.",
            "tallest_mountains": "Everest (8,849 m), K2 (8,611 m), Kangchenjunga (8,586 m), Lhotse (8,516 m), Makalu (8,485 m).",
            "longest_rivers": "Nile (6,650 km), Amazon (6,400 km), Yangtze (6,300 km), Mississippi (6,275 km).",
            "largest_deserts": "Antarctic (polar), Sahara (hot, 9.2 million km²), Arabian, Gobi, Kalahari.",
            "climate_zones": "Tropical (near equator), Temperate (mid-latitudes), Polar (near poles).",
            "plate_tectonics": "The Earth's lithosphere is divided into plates that move, causing earthquakes and volcanoes."
        },
        "notable_figures": [
            "Alexander von Humboldt (1769-1859) - Pioneer of biogeography and physical geography",
            "Carl Ritter (1779-1859) - One of the founders of modern geography",
            "Ferdinand Magellan (1480-1521) - First to circumnavigate the globe",
            "Christopher Columbus (1451-1506) - Reached the Americas in 1492",
            "Edmund Hillary (1919-2008) - First to climb Mount Everest (1953) with Tenzing Norgay",
            "Tenzing Norgay (1914-1986) - Sherpa guide, first to climb Mount Everest (1953)",
            "Jacques Cousteau (1910-1997) - Pioneer of marine exploration and conservation",
            "Neil deGrasse Tyson (b. 1958) - Astrophysicist and science communicator"
        ],
        "important_events": [
            "1492 - Christopher Columbus reaches the Americas",
            "1519-1522 - Magellan's expedition circumnavigates the globe",
            "1953 - Edmund Hillary and Tenzing Norgay first climb Mount Everest",
            "1969 - First human Moon landing (Apollo 11)",
            "1985 - Discovery of the ozone hole over Antarctica",
            "2015 - Paris Agreement on climate change",
            "2019 - First image of a black hole captured"
        ],
        "worked_examples": [
            "What is the highest mountain in the world? Mount Everest (8,849 m).",
            "What is the longest river in the world? The Nile (6,650 km).",
            "What is the largest desert in the world? The Sahara (hot desert).",
            "Name the seven continents. Asia, Africa, North America, South America, Antarctica, Europe, Australia.",
            "What is the Great Barrier Reef? The world's largest coral reef system, off the coast of Australia.",
            "Who was the first person to climb Mount Everest? Edmund Hillary and Tenzing Norgay (1953)."
        ],
        "exercises": [
            {
                "question": "Name the seven continents.",
                "answer": "Asia, Africa, North America, South America, Antarctica, Europe, Australia (Oceania)."
            },
            {
                "question": "What is the highest mountain in the world?",
                "answer": "Mount Everest (8,849 m)."
            },
            {
                "question": "What is the longest river in the world?",
                "answer": "The Nile (6,650 km)."
            },
            {
                "question": "What is the largest ocean?",
                "answer": "The Pacific Ocean."
            },
            {
                "question": "What is the largest hot desert?",
                "answer": "The Sahara Desert."
            },
            {
                "question": "What is the Great Barrier Reef?",
                "answer": "The world's largest coral reef system, off the coast of Australia."
            },
            {
                "question": "Who was the first person to climb Mount Everest?",
                "answer": "Edmund Hillary and Tenzing Norgay (1953)."
            },
            {
                "question": "What is the Seven Wonders of the World?",
                "answer": "Great Wall of China, Petra, Colosseum, Chichen Itza, Machu Picchu, Taj Mahal, Christ the Redeemer."
            },
            {
                "question": "What is a peninsula? Give an example.",
                "answer": "A piece of land almost surrounded by water. Example: Indian Peninsula, Florida."
            },
            {
                "question": "What is the Amazon River famous for?",
                "answer": "It is the largest river by discharge volume and flows through the Amazon rainforest."
            },
            {
                "question": "What is the Eiffel Tower? Where is it?",
                "answer": "A wrought-iron lattice tower in Paris, France, built in 1889."
            },
            {
                "question": "What are the Pyramids of Giza?",
                "answer": "Ancient Egyptian tombs, the only surviving Wonder of the Ancient World."
            }
        ],
        "key_facts": [
            "Asia is the largest continent (44.6 million km²); Australia is the smallest (8.6 million km²).",
            "The Pacific Ocean is larger than all the land area on Earth combined.",
            "Mount Everest grows about 4 mm taller each year due to tectonic activity.",
            "The Great Barrier Reef is visible from space and is home to 1,500 species of fish.",
            "The Sahara Desert is about the size of the United States (9.2 million km²).",
            "The Nile River flows through 11 countries in Africa.",
            "The Great Wall of China is about 21,196 km long.",
            "Antarctica is the coldest, driest, and windiest continent.",
            "The Amazon rainforest produces about 20% of the world's oxygen.",
            "There are about 200,000 islands in the world; Indonesia has the most (17,000+)."
        ],
        "enriched_topics": [
            {
                "topic": "The Seven Natural Wonders of the World",
                "sub_topic": "Earth's Most Spectacular Natural Phenomena",
                "detailed_content": "The Seven Natural Wonders of the World are: (1) The Aurora (Northern and Southern Lights) - spectacular light displays in the polar regions; (2) The Grand Canyon - a steep-sided canyon carved by the Colorado River in Arizona, USA; (3) The Great Barrier Reef - the world's largest coral reef system; (4) Mount Everest - the highest mountain on Earth; (5) Harbor Bay (Harbour) - natural harbors like Sydney Harbour; (6) Parícutin - a volcano in Mexico that grew from a cornfield in 1943; (7) Victoria Falls - the largest curtain of falling water in the world, on the Zambezi River. These wonders showcase the incredible diversity and power of natural processes.",
                "key_concepts": [
                    "Aurora",
                    "Grand Canyon",
                    "Great Barrier Reef",
                    "Mount Everest",
                    "Victoria Falls",
                    "natural wonders"
                ],
                "formulas": [],
                "examples": [
                    "Aurora Borealis - Northern Lights caused by solar particles interacting with Earth's atmosphere",
                    "Grand Canyon - 446 km long, up to 1.8 km deep, carved by the Colorado River",
                    "Victoria Falls - 1,708 m wide and 108 m high, on the Zambezi River"
                ],
                "experiment": "Research one of the Seven Natural Wonders of the World. Create a poster showing where it is, how it was formed, and why it is special."
            }
        ]
    },
    {
        "id": 5,
        "title": "Sports, Games and Olympics",
        "definitions": {
            "Sport": "An activity involving physical exertion and skill in which an individual or team competes against another.",
            "Olympics": "The world's foremost sports event, featuring summer and winter sports competitions.",
            "Olympic Rings": "The five interlocking rings (blue, yellow, black, green, red) representing the five continents.",
            "Football (Soccer)": "A team sport played with a spherical ball between two teams of 11 players.",
            "Cricket": "A bat-and-ball game played between two teams of 11 players, popular in India, England, Australia.",
            "Hockey": "A team sport played with a stick and a ball (field hockey) or puck (ice hockey).",
            "Tennis": "A racket sport played between two (singles) or four (doubles) players.",
            "Badminton": "A racket sport played with a shuttlecock instead of a ball.",
            "Athletics": "A group of sporting events involving running, jumping, and throwing.",
            "Marathon": "A long-distance running event with an official distance of 42.195 km.",
            "World Cup": "An international sports tournament, most famously for football (soccer).",
            "Commonwealth Games": "A multi-sport event involving athletes from the Commonwealth of Nations.",
            "Asian Games": "A multi-sport event held every four years among athletes from Asia.",
            "Referee": "An official who enforces the rules of a sport during a game.",
            "Gold Medal": "The first-place prize in a competition, typically a medal made of or plated with gold.",
            "Stadium": "A venue with tiered seating for spectators to watch sports events.",
            "Olympic Flame": "A flame lit in Olympia, Greece, and carried to the Olympic host city.",
            "Doping": "The use of banned performance-enhancing drugs by athletes.",
            "Sportsmanship": "Fair and generous behavior or treatment of others in a sport.",
            "Record": "The best performance or achievement in a particular sport, never before surpassed."
        },
        "key_concepts": {
            "olympic_history": "The ancient Olympics began in 776 BCE in Greece; the modern Olympics started in 1896 in Athens.",
            "olympic_motto": "'Citius, Altius, Fortius' (Faster, Higher, Stronger) - later added 'Communitas' (Together).",
            "world_cup_football": "The FIFA World Cup is held every 4 years; Brazil has won the most (5 times).",
            "cricket_world_cup": "The Cricket World Cup is held every 4 years; India won in 1983 and 2011.",
            "ipl": "The Indian Premier League (2008) is the world's most popular cricket league.",
            "f1": "Formula 1 is the highest class of international auto racing.",
            "esports": "Competitive video gaming, growing rapidly in popularity and prize money.",
            "paralympics": "The Paralympic Games are for athletes with disabilities, held alongside the Olympics."
        },
        "notable_figures": [
            "Pierre de Coubertin (1863-1937) - Founder of the modern Olympic Games",
            "Jesse Owens (1913-1980) - American track and field athlete, won 4 gold medals at 1936 Olympics",
            "Pelé (1940-2022) - Brazilian football legend, scored over 1,000 career goals",
            "Michael Jordan (1963-2025) - Basketball legend, 6-time NBA champion",
            "Serena Williams (b. 1981) - Tennis legend, 23 Grand Slam singles titles",
            "Usain Bolt (b. 1986) - Fastest man alive, 8-time Olympic gold medalist in sprinting",
            "Sachin Tendulkar (b. 1973) - 'God of Cricket', scored 100 international centuries",
            "PV Sindhu (b. 1995) - Indian badminton player, Olympic silver and gold medalist",
            "Neeraj Chopra (b. 1997) - Indian javelin thrower, Olympic gold medalist (2020 Tokyo)",
            "Viswanathan Anand (b. 1969) - Indian chess grandmaster, 5-time World Chess Champion"
        ],
        "important_events": [
            "776 BCE - First ancient Olympic Games in Olympia, Greece",
            "1896 - First modern Olympic Games in Athens, Greece",
            "1928 - FIFA World Cup inaugurated (first held in 1930)",
            "1930 - First FIFA World Cup won by Uruguay",
            "1983 - India wins its first Cricket World Cup",
            "2008 - Beijing Olympics; Usain Bolt sets 100m world record",
            "2011 - India wins the Cricket World Cup",
            "2016 - Rio Olympics; India wins first Olympic gold in javelin (later, 2020)",
            "2020 - Tokyo Olympics; Neeraj Chopra wins India's first athletics gold",
            "2022 - Qatar hosts the FIFA World Cup (first in the Middle East)"
        ],
        "worked_examples": [
            "When were the first modern Olympic Games held? 1896 in Athens, Greece.",
            "What is the Olympic motto? 'Citius, Altius, Fortius' (Faster, Higher, Stronger).",
            "Who is the fastest man alive? Usain Bolt (9.58 seconds in 100m).",
            "What is the FIFA World Cup? An international football tournament held every 4 years.",
            "Who won India's first Olympic gold in athletics? Neeraj Chopra (javelin, 2020 Tokyo Olympics).",
            "What is the IPL? The Indian Premier League, the world's most popular cricket league (2008)."
        ],
        "exercises": [
            {
                "question": "When were the first modern Olympic Games held?",
                "answer": "1896 in Athens, Greece."
            },
            {
                "question": "What is the Olympic motto?",
                "answer": "'Citius, Altius, Fortius' (Faster, Higher, Stronger)."
            },
            {
                "question": "Who is the fastest man alive?",
                "answer": "Usain Bolt (9.58 seconds in 100m)."
            },
            {
                "question": "What is the FIFA World Cup?",
                "answer": "An international football tournament held every 4 years."
            },
            {
                "question": "Who won India's first Olympic gold in athletics?",
                "answer": "Neeraj Chopra (javelin, 2020 Tokyo Olympics)."
            },
            {
                "question": "What does the five Olympic rings represent?",
                "answer": "The five continents: Africa, Americas, Asia, Europe, and Oceania."
            },
            {
                "question": "Who is the 'God of Cricket'?",
                "answer": "Sachin Tendulkar."
            },
            {
                "question": "What is the IPL?",
                "answer": "The Indian Premier League, the world's most popular cricket league (2008)."
            },
            {
                "question": "What is the Paralympics?",
                "answer": "The Paralympic Games are for athletes with disabilities, held alongside the Olympics."
            },
            {
                "question": "How often is the FIFA World Cup held?",
                "answer": "Every 4 years."
            },
            {
                "question": "What is esports?",
                "answer": "Competitive video gaming, growing rapidly in popularity and prize money."
            },
            {
                "question": "Who is a referee?",
                "answer": "An official who enforces the rules of a sport during a game."
            }
        ],
        "key_facts": [
            "The ancient Olympic Games were held every 4 years in Olympia, Greece, from 776 BCE to 393 CE.",
            "The Olympic flame is lit in Olympia, Greece, using the sun's rays.",
            "Usain Bolt's 100m world record (9.58 seconds) was set in 2009.",
            "Sachin Tendulkar scored 100 international centuries in his career.",
            "India won its first Olympic gold medal in hockey (1928 Amsterdam).",
            "Neeraj Chopra won India's first Olympic gold in athletics (2020 Tokyo).",
            "Brazil has won the FIFA World Cup a record 5 times.",
            "The 2022 FIFA World Cup was the first held in the Middle East (Qatar).",
            "The Paralympic Games started in 1960 in Rome, Italy.",
            "The Olympic Games have both Summer and Winter editions, held 2 years apart."
        ],
        "enriched_topics": [
            {
                "topic": "Olympic Games: History and Significance",
                "sub_topic": "From Ancient Greece to the Modern World",
                "detailed_content": "The Olympic Games have a rich history: (1) Ancient Olympics (776 BCE - 393 CE) were held in Olympia, Greece, to honor Zeus; only Greek men could compete; (2) The modern Olympics were revived by Pierre de Coubertin in 1896 in Athens; (3) The Olympics promote peace, friendship, and respect among nations; (4) The Olympic Truce is a tradition of ceasing war during the Games; (5) The Winter Olympics started in 1924; (6) The Paralympics (1960) give athletes with disabilities a platform; (7) The Youth Olympics (2010) inspire young athletes. The Olympics are more than just sports; they are a celebration of human achievement and unity.",
                "key_concepts": [
                    "ancient Olympics",
                    "modern Olympics",
                    "Olympic Truce",
                    "Winter Olympics",
                    "Paralympics",
                    "Youth Olympics"
                ],
                "formulas": [],
                "examples": [
                    "Ancient Olympics (776 BCE) - Only Greek men could compete",
                    "Modern Olympics (1896) - Revived by Pierre de Coubertin in Athens",
                    "Winter Olympics (1924) - First held in Chamonix, France"
                ],
                "experiment": "Research the history of the Olympic Games. Create a timeline showing the ancient and modern Olympics, including key milestones like the first Winter Olympics and Paralympics."
            }
        ]
    },
    {
        "id": 6,
        "title": "Famous Personalities, Awards and Honors",
        "definitions": {
            "Nobel Prize": "Prestigious international awards in Physics, Chemistry, Medicine, Literature, Peace, and Economic Sciences.",
            "Oscar": "The Academy Award, given for excellence in cinematic achievements.",
            "Bharat Ratna": "India's highest civilian award, awarded for exceptional service/performance of the highest order.",
            "Padma Vibhushan": "India's second-highest civilian award.",
            "Padma Bhushan": "India's third-highest civilian award.",
            "Padma Shri": "India's fourth-highest civilian award.",
            "Ramon Magsaysay Award": "An Asian award for excellence in public service, journalism, and literature.",
            "Templeton Prize": "An award for contributions to affirming life's spiritual dimension.",
            "Pulitzer Prize": "An American award for achievements in newspaper, magazine, and online journalism, literature, and musical composition.",
            "Grammy Award": "An award presented by the Recording Academy for achievements in the music industry.",
            "Man Booker Prize": "A literary prize for the best original novel written in English.",
            "Fields Medal": "Often described as the 'Nobel Prize of Mathematics'.",
            "Abel Prize": "A Norwegian prize for outstanding contributions to mathematics.",
            "Time Person of the Year": "An annual designation by Time magazine of a person who had the most influence on events.",
            "Honorary Degree": "An academic degree awarded to a person without requiring them to complete the usual academic requirements.",
            "Knighthood": "A title of honor bestowed by a monarch, typically for service to the nation.",
            "Legion of Honour": "The highest French order of merit for military and civil merits.",
            "Medal of Freedom": "The highest civilian award in the United States.",
            "Victoria Cross": "The highest military decoration for valor in the British and Commonwealth armed forces.",
            "Ashoka Chakra": "India's highest peacetime military decoration for gallantry."
        },
        "key_concepts": {
            "nobel_prize_history": "Alfred Nobel established the Nobel Prizes in 1895; first awarded in 1901.",
            "nobel_categories": "Physics, Chemistry, Medicine, Literature, Peace, and Economic Sciences (added 1968).",
            "indian_nobel_laureates": "Rabindranath Tagore (1913, Literature), C.V. Raman (1930, Physics), Mother Teresa (1979, Peace), APJ Abdul Kalam (Bharat Ratna), Amartya Sen (1998, Economics), Venkatraman Ramakrishnan (2009, Chemistry), Abhijit Banerjee (2019, Economics).",
            "bharat_ratna": "India's highest civilian award, established in 1954. Recipients include C. Rajagopalachari, Sarvepalli Radhakrishnan, C.V. Raman, Indira Gandhi, APJ Abdul Kalam.",
            "oscars": "The Academy Awards (Oscars) have been given since 1929; most awarded for acting, directing, and filmmaking.",
            "booker_prize": "The Man Booker Prize is for the best original novel in English, awarded since 1969.",
            "grammy_awards": "The Grammy Awards have been given since 1959 for achievements in the music industry."
        },
        "notable_figures": [
            "Alfred Nobel (1833-1896) - Swedish chemist, inventor of dynamite, established the Nobel Prizes",
            "Rabindranath Tagore (1861-1941) - First Asian Nobel laureate (Literature, 1913)",
            "Mother Teresa (1910-1997) - Won Nobel Peace Prize (1979) for humanitarian work",
            "Martin Luther King Jr. (1929-1968) - Won Nobel Peace Prize (1964) for civil rights",
            "Albert Einstein (1879-1955) - Won Nobel Prize in Physics (1921) for the photoelectric effect",
            "Malala Yousafzai (b. 1997) - Youngest Nobel laureate (2014, Peace) for education advocacy",
            "APJ Abdul Kalam (1931-2015) - Received Bharat Ratna (1997); Missile man of India",
            "Amartya Sen (b. 1933) - Won Nobel Prize in Economics (1998) for welfare economics",
            "Elon Musk (b. 1971) - Time Person of the Year (2021); founder of SpaceX, Tesla",
            "Aung San Suu Kyi (b. 1945) - Nobel Peace Prize (1991) for non-violent struggle for democracy"
        ],
        "important_events": [
            "1901 - First Nobel Prizes awarded",
            "1913 - Rabindranath Tagore becomes first Asian Nobel laureate",
            "1929 - First Academy Awards (Oscars) ceremony",
            "1954 - Bharat Ratna established in India",
            "1964 - Martin Luther King Jr. wins Nobel Peace Prize",
            "1969 - First Man Booker Prize awarded",
            "1979 - Mother Teresa wins Nobel Peace Prize",
            "1998 - Amartya Sen wins Nobel Prize in Economics",
            "2014 - Malala Yousafzai becomes youngest Nobel laureate",
            "2019 - Abhijit Banerjee wins Nobel Prize in Economics"
        ],
        "worked_examples": [
            "Who was the first Asian to win a Nobel Prize? Rabindranath Tagore (1913, Literature).",
            "What is India's highest civilian award? Bharat Ratna.",
            "Who is the youngest Nobel laureate? Malala Yousafzai (2014, Peace, age 17).",
            "What is the Fields Medal? Often described as the 'Nobel Prize of Mathematics'.",
            "Who won the Nobel Peace Prize in 1979? Mother Teresa.",
            "What is the Man Booker Prize? A literary prize for the best original novel written in English."
        ],
        "exercises": [
            {
                "question": "What is the Nobel Prize? Who established it?",
                "answer": "Prestigious international awards in Physics, Chemistry, Medicine, Literature, Peace, and Economics. Established by Alfred Nobel (1901)."
            },
            {
                "question": "Who was the first Asian to win a Nobel Prize?",
                "answer": "Rabindranath Tagore (1913, Literature)."
            },
            {
                "question": "What is India's highest civilian award?",
                "answer": "Bharat Ratna."
            },
            {
                "question": "Who is the youngest Nobel laureate?",
                "answer": "Malala Yousafzai (2014, Peace, age 17)."
            },
            {
                "question": "What is the Fields Medal?",
                "answer": "Often described as the 'Nobel Prize of Mathematics'."
            },
            {
                "question": "What is the Oscar?",
                "answer": "The Academy Award, given for excellence in cinematic achievements."
            },
            {
                "question": "Who won the Nobel Peace Prize in 1979?",
                "answer": "Mother Teresa."
            },
            {
                "question": "What is the Man Booker Prize?",
                "answer": "A literary prize for the best original novel written in English."
            },
            {
                "question": "Name three Indian Nobel laureates.",
                "answer": "Rabindranath Tagore (1913), C.V. Raman (1930), Mother Teresa (1979), Amartya Sen (1998), Venkatraman Ramakrishnan (2009), Abhijit Banerjee (2019)."
            },
            {
                "question": "What is the Grammy Award?",
                "answer": "An award presented by the Recording Academy for achievements in the music industry."
            },
            {
                "question": "What is the Medal of Freedom?",
                "answer": "The highest civilian award in the United States."
            },
            {
                "question": "What is the Ramon Magsaysay Award?",
                "answer": "An Asian award for excellence in public service, journalism, and literature."
            }
        ],
        "key_facts": [
            "Alfred Nobel invented dynamite and established the Nobel Prizes in his will (1895).",
            "Rabindranath Tagore was the first Asian Nobel laureate (1913, Literature).",
            "Malala Yousafzai is the youngest Nobel laureate (2014, Peace, age 17).",
            "Mother Teresa won the Nobel Peace Prize in 1979 for her humanitarian work.",
            "The Bharat Ratna was established in 1954; first recipients were C. Rajagopalachari, Sarvepalli Radhakrishnan, and C.V. Raman.",
            "The Oscar (Academy Award) has been given since 1929.",
            "The Fields Medal is awarded every 4 years to mathematicians under 40.",
            "Amartya Sen won the Nobel Prize in Economics (1998) for his contributions to welfare economics.",
            "The Man Booker Prize is one of the most prestigious literary awards in the English-speaking world.",
            "India has had 6 Nobel laureates: Tagore, Raman, Mother Teresa, Hargovind Khorana, Amartya Sen, Venkatraman Ramakrishnan, Abhijit Banerjee."
        ],
        "enriched_topics": [
            {
                "topic": "Indian Nobel Laureates",
                "sub_topic": "Indians Who Won the World's Most Prestigious Award",
                "detailed_content": "India has produced several Nobel laureates: (1) Rabindranath Tagore (1913, Literature) - for his collection of poems 'Gitanjali'; (2) C.V. Raman (1930, Physics) - for the Raman Effect (scattering of light); (3) Hargovind Khorana (1968, Medicine) - for work on genetic code; (4) Mother Teresa (1979, Peace) - for humanitarian work with the poor; (5) Amartya Sen (1998, Economics) - for contributions to welfare economics; (6) Venkatraman Ramakrishnan (2009, Chemistry) - for studies of the structure and function of the ribosome; (7) Abhijit Banerjee (2019, Economics) - for experimental approach to alleviating global poverty. These laureates have brought pride to India and advanced human knowledge.",
                "key_concepts": [
                    "Tagore",
                    "C.V. Raman",
                    "Khorana",
                    "Mother Teresa",
                    "Amartya Sen",
                    "Ramakrishnan",
                    "Banerjee"
                ],
                "formulas": [],
                "examples": [
                    "Rabindranath Tagore (1913) - Literature, for 'Gitanjali'",
                    "C.V. Raman (1930) - Physics, for the Raman Effect",
                    "Amartya Sen (1998) - Economics, for welfare economics"
                ],
                "experiment": "Research the life and work of one Indian Nobel laureate. Create a biography poster showing their contributions and the impact of their work."
            }
        ]
    },
    {
        "id": 7,
        "title": "Current Affairs and Environment",
        "definitions": {
                       "Current Affairs": "Recent news and events happening around the world, including politics, science, sports, and culture.",
            "Environment": "The natural world around us, including air, water, land, and all living organisms.",
            "Climate Change": "Long-term shifts in global temperatures and weather patterns, mainly caused by human activities.",
            "Global Warming": "The gradual increase in Earth's average temperature due to greenhouse gas emissions.",
            "Greenhouse Gases": "Gases like CO₂, methane, and water vapour that trap heat in the atmosphere.",
            "Renewable Energy": "Energy from sources that are naturally replenished, such as solar, wind, and hydro.",
            "Non-Renewable Energy": "Energy from finite sources like coal, oil, and natural gas that cannot be replaced.",
            "Biodiversity": "The variety of life on Earth, including plants, animals, and microorganisms.",
            "Endangered Species": "Species at risk of extinction due to habitat loss, poaching, or climate change.",
            "Conservation": "The protection and preservation of natural resources and wildlife.",
            "Pollution": "The introduction of harmful substances into the environment.",
            "Recycling": "The process of converting waste materials into reusable materials.",
            "Sustainable Development": "Development that meets present needs without compromising future generations.",
            "Carbon Footprint": "The total amount of greenhouse gases produced by human activities.",
            "Ozone Depletion": "The thinning of the ozone layer due to CFCs and other chemicals."
        },
        "key_concepts": {
            "climate_change_causes": "Burning fossil fuels, deforestation, industrial activities, and agriculture release greenhouse gases.",
            "renewable_vs_nonrenewable": "Renewable energy (solar, wind, hydro) is sustainable; non-renewable (coal, oil, gas) will run out.",
            "biodiversity_importance": "Biodiversity supports ecosystems, food chains, medicine, and economic activities.",
            "endangered_species_india": "Bengal tiger, Indian elephant, one-horned rhinoceros, snow leopard, giant panda.",
            "pollution_types": "Air pollution, water pollution, soil pollution, noise pollution, light pollution.",
            "sustainable_practices": "Reduce, Reuse, Recycle; using public transport; conserving water and energy.",
            "international_environmental_agreements": "Paris Agreement (2015), Kyoto Protocol (1997), Montreal Protocol (1987).",
            "world_environment_day": "Celebrated on June 5 every year to raise awareness about environmental protection."
        },
        "notable_figures": [
            "Wangari Maathai (1940-2011) - Kenyan environmentalist, Nobel Peace Prize winner, founded Green Belt Movement",
            "Chico Mendes (1944-1988) - Brazilian rubber tapper and environmental activist",
            "Aruna Roy (b. 1946) - Indian social activist, promoted right to information and rural development",
            "Sunderlal Bahuguna (1927-2021) - Indian environmentalist, led the Chipko Movement",
            "Greta Thunberg (b. 2003) - Swedish climate activist, started the Friday for Future movement",
            "A.P.J. Abdul Kalam (1931-2015) - Former President of India, promoted renewable energy and science education"
        ],
        "important_events": [
            "1987 - Montreal Protocol signed to protect the ozone layer",
            "1992 - Earth Summit (Rio de Janeiro) - Agenda 21 for sustainable development",
            "1997 - Kyoto Protocol adopted to reduce greenhouse gas emissions",
            "2005 - Kyoto Protocol came into force",
            "2015 - Paris Agreement on climate change (195 countries)",
            "2015 - India launched the International Solar Alliance",
            "2021 - COP26 climate summit in Glasgow",
            "2023 - COP28 climate summit in Dubai"
        ],
        "worked_examples": [
            "What is climate change? Long-term shifts in global temperatures and weather patterns, mainly caused by human activities.",
            "Name three renewable energy sources: Solar, wind, and hydroelectric power.",
            "What is the Paris Agreement? A 2015 international treaty to limit global warming to 1.5-2°C above pre-industrial levels.",
            "What is World Environment Day? Celebrated on June 5 every year to raise environmental awareness."
        ],
        "exercises": [
            {
                "question": "What is climate change? What causes it?",
                "answer": "Long-term shifts in global temperatures and weather patterns. Caused by greenhouse gas emissions from burning fossil fuels, deforestation, and industrial activities."
            },
            {
                "question": "Name three renewable energy sources.",
                "answer": "Solar, wind, and hydroelectric power."
            },
            {
                "question": "What is biodiversity? Why is it important?",
                "answer": "The variety of life on Earth. It supports ecosystems, food chains, medicine, and economic activities."
            },
            {
                "question": "Name three endangered species in India.",
                "answer": "Bengal tiger, Indian elephant, one-horned rhinoceros."
            },
            {
                "question": "What is the Paris Agreement? When was it signed?",
                "answer": "A 2015 international treaty to limit global warming to 1.5-2°C above pre-industrial levels."
            },
            {
                "question": "What is the difference between renewable and non-renewable energy?",
                "answer": "Renewable energy (solar, wind) is naturally replenished; non-renewable (coal, oil) is finite and will run out."
            },
            {
                "question": "What is World Environment Day? When is it celebrated?",
                "answer": "A day to raise environmental awareness. Celebrated on June 5 every year."
            },
            {
                "question": "What is the Chipko Movement? Who led it?",
                "answer": "A forest conservation movement in India where villagers hugged trees to prevent cutting. Led by Sunderlal Bahuguna."
            }
        ],
        "key_facts": [
            "Global temperatures have risen by about 1.1°C since pre-industrial times.",
            "The Amazon rainforest produces about 20% of the world's oxygen.",
            "The Bengal tiger population in India is about 3,000 (2023 census).",
            "India is the world's 3rd largest emitter of greenhouse gases.",
            "The ozone layer is recovering thanks to the Montreal Protocol.",
            "Recycling one tonne of paper saves about 17 trees.",
            "Solar energy is the most abundant renewable energy source.",
            "World Ozone Day is celebrated on September 16."
        ],
        "enriched_topics": [
            {
                "topic": "Climate Change and Global Action",
                "sub_topic": "How the World is Fighting Climate Change",
                "detailed_content": "Climate change is one of the biggest challenges facing humanity. Global temperatures have risen by about 1.1°C since pre-industrial times, causing melting ice caps, rising sea levels, and extreme weather. International efforts include: (1) The Paris Agreement (2015) - 195 countries committed to limit warming to 1.5-2°C; (2) The Kyoto Protocol (1997) - first binding emissions reduction targets; (3) The Montreal Protocol (1987) - successfully phased out CFCs and is healing the ozone layer; (4) India's International Solar Alliance - promoting solar energy in sunny countries. Individual actions like reducing energy use, recycling, and using public transport also help. Youth activists like Greta Thunberg have raised global awareness through movements like Friday for Future.",
                "key_concepts": [
                    "climate change",
                    "Paris Agreement",
                    "Kyoto Protocol",
                    "Montreal Protocol",
                    "solar energy",
                    "carbon footprint"
                ],
                "formulas": [],
                "examples": [
                    "Paris Agreement (2015) - limit warming to 1.5-2°C",
                    "Montreal Protocol (1987) - phased out CFCs",
                    "India's International Solar Alliance - promoting solar energy"
                ],
                "experiment": "Calculate your family's carbon footprint using an online calculator. Identify three ways to reduce it and track your progress for one month."
            }
        ]
    },
    {
        "id": 8,
        "title": "Brain Teasers and World Facts",
        "definitions": {
            "Brain Teaser": "A puzzle or question that requires creative thinking and problem-solving skills.",
            "Riddle": "A statement or question that has a double meaning and requires thought to understand.",
            "Logic Puzzle": "A puzzle that requires logical reasoning to solve.",
            "World Record": "The best or highest achievement in a particular activity, officially recognized.",
            "Geography Facts": "Interesting facts about countries, capitals, rivers, mountains, and other geographical features.",
            "Science Facts": "Interesting and surprising facts about science, nature, and the universe.",
            "History Facts": "Fascinating facts about historical events, people, and civilizations.",
            "Animal Facts": "Surprising facts about animals, their behaviour, and characteristics.",
            "Human Body Facts": "Interesting facts about the human body, its functions, and capabilities.",
            "Space Facts": "Astonishing facts about planets, stars, galaxies, and the universe.",
            "Food Facts": "Interesting facts about food, nutrition, and culinary traditions.",
            "Technology Facts": "Facts about inventions, innovations, and technological advancements."
        },
        "key_concepts": {
            "types_of_brain_teasers": "Riddles, logic puzzles, mathematical puzzles, word puzzles, visual puzzles.",
            "solving_strategies": "Read carefully, identify patterns, think laterally, eliminate impossible options.",
            "world_records_categories": "Sports, science, nature, human achievements, technology, arts.",
            "geography_superlatives": "Largest country (Russia), smallest country (Vatican City), longest river (Nile), highest mountain (Everest).",
            "animal_superlatives": "Largest animal (blue whale), fastest land animal (cheetah), tallest animal (giraffe), strongest animal (dung beetle).",
            "human_body_facts": "The brain uses 20% of the body's energy; bones are stronger than steel; the heart beats about 100,000 times a day.",
            "space_superlatives": "Largest planet (Jupiter), hottest planet (Venus), closest star (Sun), largest galaxy (IC 1101).",
            "critical_thinking": "The ability to analyze information objectively and make reasoned judgments."
        },
        "notable_figures": [
            "Albert Einstein (1879-1955) - Developed the theory of relativity, known for his thought experiments",
            "Leonardo da Vinci (1452-1519) - Polymath, artist, inventor, and scientist",
            "Marie Curie (1867-1934) - First woman to win a Nobel Prize, discovered radium and polonium",
            "Stephen Hawking (1942-2018) - Theoretical physicist, worked on black holes and cosmology",
            "Kalpana Chawla (1962-2003) - First Indian-origin woman in space",
            "Ramanujan (1887-1920) - Self-taught mathematical genius"
        ],
        "important_events": [
            "1969 - First human Moon landing (Apollo 11)",
            "1905 - Einstein's 'Miracle Year' - published four groundbreaking papers",
            "1928 - Alexander Fleming discovered penicillin",
            "1961 - Yuri Gagarin became the first human in space",
            "2012 - Discovery of the Higgs boson at CERN",
            "2019 - First image of a black hole captured"
        ],
        "worked_examples": [
            "I have cities, but no houses. I have mountains, but no trees. I have water, but no fish. What am I? A map.",
            "What is the largest planet in the Solar System? Jupiter.",
            "What is the smallest country in the world? Vatican City (0.44 km²).",
            "What is the longest river in the world? The Nile (about 6,650 km)."
        ],
        "exercises": [
            {
                "question": "I speak without a mouth and hear without ears. I have no body, but I come alive with wind. What am I?",
                "answer": "An echo."
            },
            {
                "question": "What is the largest ocean on Earth?",
                "answer": "The Pacific Ocean."
            },
            {
                "question": "What is the fastest land animal?",
                "answer": "The cheetah (up to 120 km/h)."
            },
            {
                "question": "How many bones are in the adult human body?",
                "answer": "206 bones."
            },
            {
                "question": "What is the tallest mountain in the world?",
                "answer": "Mount Everest (8,849 m)."
            },
            {
                "question": "What is the largest mammal in the world?",
                "answer": "The blue whale (up to 30 m long, 150 tonnes)."
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "answer": "Mars."
            },
            {
                "question": "What is the hardest natural substance on Earth?",
                "answer": "Diamond."
            },
            {
                "question": "How many continents are there on Earth?",
                "answer": "7 continents (Asia, Africa, North America, South America, Antarctica, Europe, Australia)."
            },
            {
                "question": "What is the currency of Japan?",
                "answer": "The Yen."
            },
            {
                "question": "Who painted the Mona Lisa?",
                "answer": "Leonardo da Vinci."
            },
            {
                "question": "What is the largest desert in the world?",
                "answer": "The Antarctic Desert (or Sahara if considering hot deserts only)."
            },
            {
                "question": "What gas do plants absorb from the atmosphere?",
                "answer": "Carbon dioxide (CO₂)."
            },
            {
                "question": "What is the chemical symbol for gold?",
                "answer": "Au."
            },
            {
                "question": "How many colours are in a rainbow?",
                "answer": "7 colours (Red, Orange, Yellow, Green, Blue, Indigo, Violet)."
            }
        ],
        "key_facts": [
            "The human brain contains about 86 billion neurons.",
            "The Great Wall of China is not visible from space with the naked eye.",
            "Honey never spoils; archaeologists have found edible honey in ancient Egyptian tombs.",
            "A day on Venus is longer than its year.",
            "The shortest war in history was between Britain and Zanzibar (38-45 minutes in 1896).",
            "Octopuses have three hearts and blue blood.",
            "The Eiffel Tower can grow by up to 15 cm in summer due to thermal expansion.",
            "Bananas are berries, but strawberries are not.",
            "The world's oldest known living tree is a Great Basin Bristlecone Pine (over 5,000 years old).",
            "Light travels at about 300,000 km per second."
        ],
        "enriched_topics": [
            {
                "topic": "Amazing World Records",
                "sub_topic": "Extraordinary Achievements and Superlatives",
                "detailed_content": "The world is full of amazing records and superlatives: (1) Largest country by area - Russia (17.1 million km²); (2) Smallest country - Vatican City (0.44 km²); (3) Tallest building - Burj Khalifa, Dubai (828 m); (4) Longest river - Nile (6,650 km); (5) Largest ocean - Pacific (165.25 million km²); (6) Largest animal ever - Blue whale (up to 30 m, 150 tonnes); (7) Fastest land animal - Cheetah (120 km/h); (8) Oldest living tree - Great Basin Bristlecone Pine (5,000+ years); (9) Deepest ocean trench - Mariana Trench (10,994 m); (10) Most populous country - India (1.4+ billion, 2023). These records help us understand the scale and diversity of our world.",
                "key_concepts": [
                    "world records",
                    "superlatives",
                    "geography",
                    "animals",
                    "achievements"
                ],
                "formulas": [],
                "examples": [
                    "Largest country: Russia (17.1 million km²)",
                    "Tallest building: Burj Khalifa (828 m)",
                    "Largest animal: Blue whale (30 m, 150 tonnes)"
                ],
                "experiment": "Create a 'World Records' scrapbook with 10 interesting records from different categories (geography, animals, science, sports). Include pictures and facts for each."
            }
        ]
    },
    {
        "id": 9,
        "title": "Indian Polity, Economy, and National Symbols",
        "definitions": {
            "Constitution": "The supreme law of a country that defines the structure, powers, and functions of government.",
            "Parliament": "The supreme legislative body of India, consisting of the President, Rajya Sabha, and Lok Sabha.",
            "Lok Sabha": "The lower house of India's Parliament, directly elected by the people.",
            "Rajya Sabha": "The upper house of India's Parliament, representing the states.",
            "Prime Minister": "The head of the government in India, leading the Council of Ministers.",
            "President": "The head of state in India, the first citizen of the country.",
            "Judiciary": "The system of courts that interprets and applies the law.",
            "Fundamental Rights": "Basic rights guaranteed to all citizens by the Constitution.",
            "Directive Principles": "Guidelines for the government to establish a just society.",
            "GDP": "Gross Domestic Product - the total value of goods and services produced in a country.",
            "Inflation": "The rate at which the general level of prices for goods and services rises.",
            "Budget": "The government's estimate of revenue and expenditure for a financial year.",
            "National Anthem": "A patriotic song that represents a country, 'Jana Gana Mana' for India.",
            "National Emblem": "The State Emblem of India, adapted from the Lion Capital of Ashoka.",
            "National Flower": "The Lotus, symbolizing purity and spiritual awakening.",
            "National Animal": "The Bengal Tiger, symbolizing strength and courage.",
            "National Bird": "The Indian Peacock, symbolizing beauty and grace.",
            "Panchayat Raj": "The system of local self-government in rural India."
        },
        "key_concepts": {
            "indian_constitution": "Adopted on November 26, 1949; came into effect on January 26, 1950. Drafted by Dr. B.R. Ambedkar.",
            "three_tiers_of_government": "Union (Central), State, and Local (Panchayati Raj and Municipalities).",
            "fundamental_rights": "Right to Equality, Freedom, Against Exploitation, Freedom of Religion, Cultural and Educational Rights, Constitutional Remedies.",
            "independence_day": "August 15, 1947 - India gained independence from British rule.",
            "republic_day": "January 26, 1950 - The Constitution came into effect, making India a republic.",
            "gandhi_jayanti": "October 2, 1869 - Birth anniversary of Mahatma Gandhi.",
            "indian_economy_sectors": "Primary (agriculture), Secondary (industry), Tertiary (services).",
            "planning_commission_to_niti_aayog": "NITI Aayog replaced the Planning Commission in 2015 to promote cooperative federalism.",
            "make_in_india": "Launched in 2014 to promote manufacturing and investment in India.",
            "digital_india": "Initiative to transform India into a digitally empowered society."
        },
        "notable_figures": [
            "Dr. B.R. Ambedkar (1891-1956) - Chief architect of the Indian Constitution",
            "Jawaharlal Nehru (1889-1964) - First Prime Minister of India",
            "Dr. Rajendra Prasad (1884-1963) - First President of India",
            "Mahatma Gandhi (1869-1948) - Father of the Nation, led India's independence movement",
            "Sardar Vallabhbhai Patel (1875-1950) - Iron Man of India, integrated princely states",
            "Indira Gandhi (1917-1984) - First female Prime Minister of India",
            "A.P.J. Abdul Kalam (1931-2015) - 11th President, known as the Missile Man of India"
        ],
        "important_events": [
            "1857 - First War of Indian Independence (Sepoy Mutiny)",
            "1930 - Dandi March (Salt Satyagraha) by Mahatma Gandhi",
            "1942 - Quit India Movement",
            "1947 - Independence from British rule (August 15)",
            "1950 - Constitution came into effect (January 26)",
            "1962 - Sino-Indian War",
            "1971 - Indo-Pak War, creation of Bangladesh",
            "1991 - Economic liberalization in India"
        ],
        "worked_examples": [
            "When did India become a republic? January 26, 1950, when the Constitution came into effect.",
            "Who is the head of the government in India? The Prime Minister.",
            "What are the three tiers of government in India? Union (Central), State, and Local (Panchayati Raj).",
            "Who drafted the Indian Constitution? Dr. B.R. Ambedkar, chairman of the Drafting Committee."
        ],
        "exercises": [
            {
                "question": "When was the Indian Constitution adopted and when did it come into effect?",
                "answer": "Adopted on November 26, 1949; came into effect on January 26, 1950."
            },
            {
                "question": "Who is the head of state and who is the head of government in India?",
                "answer": "Head of state: President. Head of government: Prime Minister."
            },
            {
                "question": "Name the two houses of the Indian Parliament.",
                "answer": "Lok Sabha (lower house) and Rajya Sabha (upper house)."
            },
            {
                "question": "What are the Fundamental Rights? Name any three.",
                "answer": "Basic rights guaranteed by the Constitution. Examples: Right to Equality, Right to Freedom, Right to Constitutional Remedies."
            },
            {
                "question": "What is NITI Aayog? When was it established?",
                "answer": "A policy think tank that replaced the Planning Commission. Established in 2015."
            },
            {
                "question": "What is the Panchayati Raj system?",
                "answer": "The system of local self-government in rural India at village, block, and district levels."
            },
            {
                "question": "Name India's national symbols (animal, bird, flower, anthem).",
                "answer": "Animal: Bengal Tiger. Bird: Indian Peacock. Flower: Lotus. Anthem: Jana Gana Mana."
            },
            {
                "question": "Who was the first Prime Minister of India?",
                "answer": "Jawaharlal Nehru (1947-1964)."
            }
        ],
        "key_facts": [
            "India is the world's largest democracy with over 900 million voters.",
            "The Indian Constitution is the longest written constitution in the world.",
            "India has 28 states and 8 Union Territories (as of 2024).",
            "The national song 'Vande Mataram' was written by Bankim Chandra Chatterjee.",
            "The Ashoka Chakra on the Indian flag has 24 spokes.",
            "India's GDP is one of the fastest-growing in the world.",
            "The Reserve Bank of India (RBI) is the central banking institution.",
            "India launched its first satellite, Aryabhata, in 1975."
        ],
        "enriched_topics": [
            {
                "topic": "Indian Democracy and Governance",
                "sub_topic": "How India's Democratic System Works",
                "detailed_content": "India is the world's largest democracy. The Constitution (1950) established a parliamentary democratic system with three branches: (1) Legislature (Parliament) - makes laws, consists of President, Rajya Sabha (250 members), and Lok Sabha (543 elected members); (2) Executive - implements laws, headed by the President (head of state) and Prime Minister (head of government); (3) Judiciary - interprets laws, with the Supreme Court at the top. India also has a federal structure with three tiers of government: Union, State, and Local (Panchayati Raj in villages, Municipalities in towns). Fundamental Rights guarantee equality, freedom, and justice to all citizens. Regular free and fair elections ensure democratic accountability.",
                "key_concepts": [
                    "democracy",
                    "parliament",
                    "constitution",
                    "fundamental rights",
                    "federalism",
                    "elections"
                ],
                "formulas": [],
                "examples": [
                    "Lok Sabha: 543 elected members",
                    "Rajya Sabha: 250 members (238 elected, 12 nominated)",
                    "Supreme Court: highest judicial authority"
                ],
                "experiment": "Research the election process in India. Create a flowchart showing how a bill becomes a law in the Indian Parliament."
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
    output_dir = 'class7/general_knowledge'
    os.makedirs(output_dir, exist_ok=True)

    # Build complete JSON
    complete = {
        'metadata': {
            'board': 'ICSE',
            'class': 7,
            'subject': 'General Knowledge',
            'textbook': 'General Knowledge for Class 7 (Comprehensive / IGKO-aligned)',
            'academic_year': '2026-27',
            'data_type': 'complete_chapter_content',
            'total_chapters': len(CHAPTERS),
            'description': 'Exhaustive chapter-level content with definitions, key concepts, examples, exercises, and enriched topics for ICSE Class 7 General Knowledge RAG system',
            'enriched_topics_added': sum(len(ch['enriched_topics']) for ch in CHAPTERS),
            'enrichment_date': '2026-12-03'
        },
        'chapters': CHAPTERS
    }

    json_path = os.path.join(output_dir, 'icse_class7_general_knowledge_complete.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(complete, f, indent=2, ensure_ascii=False)
    print(f'Created: {json_path} ({os.path.getsize(json_path) // 1024} KB)')

    # Build and write RAG CSV
    rag_rows = build_rag_rows(CHAPTERS)
    rag_csv_path = os.path.join(output_dir, 'icse_class7_general_knowledge_rag.csv')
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
    enriched_csv_path = os.path.join(output_dir, 'icse_class7_general_knowledge_enriched_rag.csv')
    enriched_fieldnames = ['chapter', 'topic', 'sub_topic', 'detailed_content',
                           'key_concepts', 'formulas', 'examples', 'experiment']
    with open(enriched_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=enriched_fieldnames)
        writer.writeheader()
        writer.writerows(enriched_rows)
    print(f'Created: {enriched_csv_path} ({len(enriched_rows)} rows)')

    # Summary
    print()
    print('=== CLASS 7 GENERAL KNOWLEDGE DATASET SUMMARY ===')
    for ch in CHAPTERS:
        defs = len(ch['definitions'])
        enrich = len(ch['enriched_topics'])
        print(f"  {ch['id']}. {ch['title'][:55]:58s} ({defs} defs, {enrich} enriched)")
    print(f"\nTotal: {len(CHAPTERS)} chapters, {len(rag_rows)} RAG rows, {len(enriched_rows)} enriched rows")


if __name__ == '__main__':
    main()
