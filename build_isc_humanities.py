#!/usr/bin/env python3
"""ISC Class 11 and 12 humanities datasets: History, Political Science and Geography (CISCE ISC syllabus).
Original study material — textbook text and exercises are not reproduced.
Run: python build_isc_humanities.py   (writes all six datasets)"""
from dataset_common import chapter as C, write_dataset

HISTORY_11 = [
    C("Harappan Civilisation", "Discovery, town planning, economy, society, religion and decline of the Harappan (Indus Valley) civilisation.",
      d={"Harappan civilisation": "Bronze Age urban civilisation of the north-west Indian subcontinent (c. 2600–1900 BCE).", "Citadel": "Raised, fortified part of a Harappan city.", "Great Bath": "Large public bathing tank at Mohenjo-daro."},
      k={"town_planning": "Grid-pattern streets, covered drains, baked-brick houses and granaries.", "economy": "Agriculture, craft production (beads, seals), long-distance trade with Mesopotamia.", "decline": "Theories include climate change, shifting rivers, floods and decline of trade."},
      nf=["Daya Ram Sahni – excavated Harappa (1921).", "R.D. Banerji – excavated Mohenjo-daro (1922)."],
      ex=[("Name two Harappan sites in India.", "Lothal and Dholavira (also Kalibangan, Rakhigarhi)."), ("What does the dockyard at Lothal indicate?", "Maritime trade."), ("Why is the Harappan script undeciphered?", "No bilingual inscription and texts are very short."), ("State one theory of decline.", "Drying of the Ghaggar-Hakra river.")],
      et=[("Harappa", "Seals", "Steatite seals with animals and script were probably used in trade to mark goods.", ["seals"], [], [])]),
    C("Vedic Age and Emergence of Early States", "Early and later Vedic society, polity, economy, religion; sixteen Mahajanapadas and rise of Magadha.",
      k={"vedic": "Early Vedic pastoral tribes (sabha, samiti); later Vedic agriculture, iron, varna hardening.", "mahajanapadas": "Sixteen great states in 6th century BCE; Magadha rose due to fertile land, iron, rivers and able rulers (Bimbisara, Ajatashatru)."},
      ex=[("Earliest Veda?", "Rig Veda."), ("Name two Mahajanapadas.", "Magadha and Kosala."), ("Why did Magadha become powerful?", "Fertile land, iron ore, river routes and ambitious rulers."), ("What were sabha and samiti?", "Vedic tribal assemblies.")],
      et=[("Early states", "Second urbanisation", "Cities re-emerged in the Ganga valley with coins, trade and new religions (Buddhism, Jainism).", ["urbanisation"], [], [])]),
    C("The Mauryan Empire", "Chandragupta, Ashoka, dhamma, administration, economy and decline.",
      k={"sources": "Arthashastra, Megasthenes' Indica, Ashokan edicts.", "dhamma": "Ashoka's moral code of tolerance, non-violence and welfare after the Kalinga war.", "administration": "Centralised rule with provinces, spies and officials."},
      ex=[("Who wrote the Arthashastra?", "Kautilya (Chanakya)."), ("What made Ashoka adopt dhamma?", "Suffering of the Kalinga war."), ("Script of most Ashokan edicts?", "Brahmi."), ("Who was Megasthenes?", "Greek ambassador at Chandragupta's court.")],
      et=[("Mauryas", "Edicts as sources", "Rock and pillar edicts across India show the empire's extent and Ashoka's ideas.", ["inscriptions"], [], [])]),
    C("Post-Mauryan Period and the Guptas", "Kushanas, Satavahanas, Sangam age; Gupta rulers, administration, art, science and literature.",
      k={"kushanas": "Kanishka patronised Buddhism; Gandhara and Mathura art.", "guptas": "Samudragupta's conquests, Chandragupta II; flowering of Sanskrit literature (Kalidasa), science (Aryabhata), temple architecture."},
      ex=[("Which Gupta ruler is called the 'Napoleon of India'?", "Samudragupta."), ("Name a work of Kalidasa.", "Abhijnanashakuntalam."), ("Who was Aryabhata?", "Gupta-period mathematician and astronomer."), ("Two art schools of the Kushana period?", "Gandhara and Mathura.")],
      et=[("Guptas", "Golden age debate", "Gupta achievements in culture are celebrated, but historians note growing caste rigidity and land grants.", ["historiography"], [], [])]),
    C("Delhi Sultanate and Regional Kingdoms", "Establishment and administration of the Sultanate; Vijayanagara empire; Bhakti and Sufi movements.",
      k={"sultanate": "Iqta system, Alauddin's market reforms, Muhammad Tughlaq's experiments.", "vijayanagara": "Nayaka system, Hampi, Krishnadeva Raya.", "movements": "Bhakti and Sufi saints promoted devotion and harmony."},
      ex=[("What was the iqta system?", "Assignment of land revenue to officers in lieu of salary."), ("Greatest Vijayanagara ruler?", "Krishnadeva Raya."), ("Name a Sufi silsila.", "Chishti."), ("Who wrote dohas against ritualism?", "Kabir.")],
      et=[("Medieval India", "Architecture", "Indo-Islamic architecture introduced the true arch and dome, as in the Qutb complex.", ["architecture"], [], [])]),
    C("The Mughal Empire", "Babur to Aurangzeb; mansabdari and zabt systems; religious policy; art and architecture; decline.",
      k={"administration": "Mansabdari (rank and cavalry), zabt/dahsala revenue system of Todar Mal.", "religious_policy": "Akbar's sulh-i-kul; Aurangzeb's orthodox policies.", "decline": "Wars in the Deccan, jagirdari crisis, regional powers and invasions."},
      ex=[("What was the dahsala system?", "Revenue fixed on average produce and prices of ten years."), ("Who was Todar Mal?", "Akbar's finance minister."), ("Name two Mughal monuments.", "Taj Mahal and Fatehpur Sikri."), ("State one cause of Mughal decline.", "Prolonged Deccan wars.")],
      et=[("Mughals", "Ain-i-Akbari", "Abul Fazl's Ain-i-Akbari records Akbar's administration and society.", ["sources"], [], [])]),
]

HISTORY_12 = [
    C("Constitutional Developments (1909–1935)", "Morley–Minto reforms, Montagu–Chelmsford reforms, Simon Commission, Round Table Conferences and Government of India Act 1935.",
      k={"1909": "Separate electorates for Muslims.", "1919": "Dyarchy in provinces.", "1935": "Provincial autonomy, proposed federation, bicameral legislature."},
      ex=[("What was dyarchy?", "Division of provincial subjects into reserved and transferred."), ("Why was the Simon Commission boycotted?", "It had no Indian member."), ("Key feature of the 1935 Act?", "Provincial autonomy."), ("Which Act introduced separate electorates?", "Indian Councils Act 1909.")],
      et=[("Constitution", "Legacy of 1935", "Much of India's Constitution's administrative framework drew on the 1935 Act.", ["continuity"], [], [])]),
    C("Indian National Movement (1916–1947)", "Lucknow Pact, Gandhian movements, revolutionary nationalism, Cripps and Cabinet Missions, independence and partition.",
      k={"movements": "Non-Cooperation (1920), Civil Disobedience (1930), Quit India (1942).", "revolutionaries": "Bhagat Singh, Chandrashekhar Azad and the HSRA.", "partition": "Mountbatten Plan (3 June 1947) and Indian Independence Act."},
      ex=[("Who formed the HSRA?", "Bhagat Singh, Chandrashekhar Azad and others."), ("What did the Cripps Mission offer?", "Dominion status after the war."), ("When was Quit India launched?", "August 1942."), ("Date of independence?", "15 August 1947.")],
      et=[("Nationalism", "Role of women", "Women like Sarojini Naidu and Aruna Asaf Ali led protests and picketing, widening the movement.", ["participation"], [], [])]),
    C("Post-Independence India (1947–1966)", "Integration of princely states, linguistic reorganisation, Nehru's planning and foreign policy, wars with China (1962) and Pakistan (1965).",
      k={"integration": "Sardar Patel and V.P. Menon integrated princely states; Hyderabad, Junagadh and Kashmir were special cases.", "states": "States Reorganisation Act 1956 on linguistic lines.", "foreign_policy": "Non-alignment and Panchsheel."},
      ex=[("Who integrated the princely states?", "Sardar Vallabhbhai Patel."), ("When were states reorganised linguistically?", "1956."), ("What is Panchsheel?", "Five principles of peaceful coexistence (India–China, 1954)."), ("Which agreement ended the 1965 war?", "Tashkent Agreement.")],
      et=[("Nation-building", "Planning", "Five-Year Plans emphasised heavy industry and public sector under the Mahalanobis model.", ["planning"], [], [])]),
    C("World War II and Decolonisation", "Causes and consequences of World War II; decolonisation in Asia and Africa.",
      k={"causes": "Versailles treaty, appeasement, dictatorships, failure of the League.", "decolonisation": "Weakened European powers, nationalist movements and UN pressure led to independence of many nations."},
      ex=[("Immediate cause of WWII?", "German invasion of Poland (1939)."), ("Name two countries decolonised after WWII.", "India and Indonesia."), ("What was appeasement?", "Conceding to Hitler to avoid war."), ("Which organisation replaced the League?", "United Nations.")],
      et=[("World", "Ghana", "Ghana (1957) under Kwame Nkrumah was the first sub-Saharan African colony to win independence.", ["Africa"], [], [])]),
    C("The Cold War and the Contemporary World", "Origins and phases of the Cold War, NATO and Warsaw Pact, Cuban missile crisis, end of the Cold War; Arab–Israeli conflict; civil rights movement in the USA.",
      k={"cold_war": "Ideological rivalry between USA and USSR without direct war; arms race and proxy wars.", "end": "Gorbachev's reforms, fall of the Berlin Wall (1989), dissolution of USSR (1991).", "civil_rights": "Martin Luther King Jr led non-violent protests against segregation."},
      ex=[("What was the Cuban missile crisis?", "1962 standoff over Soviet missiles in Cuba."), ("When did the Berlin Wall fall?", "1989."), ("Name Gorbachev's reform policies.", "Glasnost and perestroika."), ("Who led the Montgomery bus boycott?", "Martin Luther King Jr.")],
      et=[("Cold War", "Non-alignment", "Newly independent nations like India stayed out of blocs through the Non-Aligned Movement.", ["NAM"], [], [])]),
]

POLSCI_11 = [
    C("Introduction to Political Science", "Meaning, nature and scope of political science; its relation with other social sciences.",
      d={"Political science": "Study of the state, government, power and political behaviour."},
      ex=[("Who is called the father of political science?", "Aristotle."), ("Relation of political science with history?", "History provides the material; political science analyses it."), ("Is political science a science?", "It is a social science using systematic study, though less exact than natural sciences.")],
      et=[("Basics", "Approaches", "Traditional (philosophical, historical) and modern (behavioural) approaches study politics differently.", ["approaches"], [], [])]),
    C("The State", "Meaning and essential elements of the state; distinction between state, government, society and nation.",
      k={"elements": "Population, territory, government and sovereignty.", "distinction": "Government is the agency of the state; the state is permanent, governments change."},
      ex=[("Four elements of a state?", "Population, territory, government, sovereignty."), ("Is the UN a state?", "No; it lacks sovereignty and territory."), ("Difference between state and government?", "State is permanent and abstract; government is temporary and concrete.")],
      et=[("State", "Theories of origin", "Divine origin, force, social contract (Hobbes, Locke, Rousseau) and evolutionary theories explain the state's origin.", ["social contract"], [], [])]),
    C("Sovereignty", "Meaning, characteristics and kinds of sovereignty; Austin's theory and its criticism.",
      d={"Sovereignty": "Supreme power of the state over its people and territory, free from external control."},
      k={"kinds": "Legal, political, popular, de jure and de facto sovereignty.", "austin": "Sovereign is a determinate human superior whose command is law; criticised for ignoring custom and popular will."},
      ex=[("Who propounded the monistic theory of sovereignty?", "John Austin."), ("What is popular sovereignty?", "Supreme power rests with the people."), ("Characteristics of sovereignty?", "Permanence, universality, indivisibility, absoluteness.")],
      et=[("Sovereignty", "Globalisation", "International bodies and treaties limit states' freedom in practice, raising debates about sovereignty today.", ["globalisation"], [], [])]),
    C("Nation, Nationality and Citizenship", "Concepts of nation and nationality; acquisition and loss of citizenship; rights and duties of citizens.",
      k={"citizenship": "Acquired by birth (jus soli, jus sanguinis) or naturalisation.", "duties": "Obeying laws, paying taxes, voting, respecting others."},
      ex=[("What is jus sanguinis?", "Citizenship by descent."), ("How can citizenship be lost?", "By renunciation or deprivation."), ("Difference between nation and state?", "Nation is a cultural-psychological unity; state is a political-legal entity.")],
      et=[("Citizenship", "Good citizen", "Education, tolerance and civic participation make a good citizen.", ["civic virtue"], [], [])]),
    C("Rights, Liberty, Equality and Justice", "Theories of rights; kinds of liberty and equality; dimensions of justice.",
      k={"liberty": "Negative (absence of restraint) and positive (opportunity to develop).", "equality": "Legal, political, social and economic equality.", "justice": "Social, economic and political justice; Rawls' theory of justice."},
      ex=[("What is positive liberty?", "Freedom to develop one's abilities with the state's help."), ("Who wrote 'A Theory of Justice'?", "John Rawls."), ("Give an example of political equality.", "Universal adult franchise.")],
      et=[("Concepts", "Liberty and equality", "Some see them as conflicting; others argue equality of opportunity strengthens real liberty.", ["debate"], [], [])]),
    C("Democracy, Elections and Political Parties", "Forms of democracy; electoral systems; party systems and pressure groups.",
      k={"democracy": "Direct and representative; parliamentary and presidential.", "electoral": "First-past-the-post and proportional representation.", "parties": "One-party, two-party and multi-party systems."},
      ex=[("Electoral system used for Lok Sabha?", "First-past-the-post."), ("Give one merit of proportional representation.", "Minorities get representation."), ("Function of political parties?", "Contesting elections and forming government/opposition."), ("What is a pressure group?", "Organised group influencing policy without contesting elections.")],
      et=[("Democracy", "Election Commission", "An independent Election Commission conducts free and fair elections in India.", ["ECI"], [], [])]),
]

POLSCI_12 = [
    C("Constitution and Federalism", "Classification of constitutions; federal and unitary systems; features of Indian federalism.",
      k={"types": "Written/unwritten, rigid/flexible.", "indian_federalism": "Federal with unitary bias: strong Centre, single citizenship, emergency provisions, all-India services."},
      ex=[("Is the Indian Constitution rigid or flexible?", "A blend of both."), ("Give one unitary feature of India.", "Single citizenship."), ("What are the three lists?", "Union, State and Concurrent lists.")],
      et=[("Federalism", "Cooperative federalism", "Bodies like the GST Council show Centre and states sharing decisions.", ["GST Council"], [], [])]),
    C("The Union Legislature", "Composition, powers and functions of Parliament; law-making procedure; parliamentary committees.",
      ex=[("Minimum age for Rajya Sabha?", "30 years."), ("Who presides over a joint sitting?", "Speaker of Lok Sabha."), ("What is a Money Bill?", "Bill only on taxation/expenditure, introduced in Lok Sabha."), ("Name a financial committee.", "Public Accounts Committee.")],
      et=[("Parliament", "Decline of Parliament debate", "Frequent disruptions and fewer sitting days raise concerns about parliamentary effectiveness.", ["accountability"], [], [])]),
    C("The Union Executive", "President, Vice-President, Prime Minister and Council of Ministers; emergency powers.",
      ex=[("Who elects the President?", "Elected members of Parliament and state legislative assemblies."), ("Under which Article is national emergency declared?", "Article 352."), ("Real executive head?", "Prime Minister."), ("What is collective responsibility?", "Ministers are jointly responsible to the Lok Sabha.")],
      et=[("Executive", "Coalition governments", "Coalitions weaken PM dominance and increase bargaining among allies.", ["coalition"], [], [])]),
    C("The Judiciary", "Supreme Court and High Courts; judicial review, judicial activism, PIL.",
      ex=[("What is judicial review?", "Power to declare laws unconstitutional."), ("What is PIL?", "Litigation filed in public interest."), ("Retirement age of SC judges?", "65 years."), ("Name a writ to produce a detained person.", "Habeas corpus.")],
      et=[("Judiciary", "Basic structure", "In Kesavananda Bharati (1973) the Court held Parliament cannot alter the Constitution's basic structure.", ["basic structure"], [], [])]),
    C("Fundamental Rights and Directive Principles", "Fundamental Rights, Directive Principles of State Policy, Fundamental Duties and their relationship.",
      ex=[("Which Article gives Right to Constitutional Remedies?", "Article 32."), ("Are DPSPs justiciable?", "No."), ("When were Fundamental Duties added?", "42nd Amendment, 1976."), ("Give a Gandhian DPSP.", "Organisation of village panchayats.")],
      et=[("Rights", "Balancing", "Courts read FRs and DPSPs together — e.g. Right to Life includes right to education and a clean environment.", ["harmonious construction"], [], [])]),
    C("Local Self-Government", "73rd and 74th Amendments; Panchayati Raj and urban local bodies.",
      ex=[("Three tiers of Panchayati Raj?", "Gram, block (samiti) and district (zila parishad)."), ("Reservation for women?", "At least one-third of seats."), ("Which amendment covers municipalities?", "74th Amendment."), ("Who conducts local elections?", "State Election Commission.")],
      et=[("Local government", "Gram Sabha", "All adult voters of a village form the Gram Sabha, the base of grassroots democracy.", ["Gram Sabha"], [], [])]),
]

GEOGRAPHY_11 = [
    C("The Earth: Interior, Rocks and Plate Tectonics", "Structure of the Earth's interior, types of rocks and rock cycle, continental drift and plate tectonics.",
      k={"interior": "Crust, mantle and core, identified by seismic waves.", "rocks": "Igneous, sedimentary, metamorphic and the rock cycle.", "plates": "Divergent, convergent and transform boundaries cause earthquakes, volcanoes and mountains."},
      ex=[("Who proposed continental drift?", "Alfred Wegener."), ("Example of a metamorphic rock?", "Marble."), ("Which waves cannot pass through liquids?", "S-waves."), ("What forms fold mountains?", "Convergence of plates.")],
      et=[("Earth", "Himalayas", "The Himalayas formed by collision of the Indian and Eurasian plates and are still rising.", ["collision"], [], [])]),
    C("Landforms: Endogenic and Exogenic Processes", "Earthquakes and volcanoes; weathering, mass wasting, erosion and landforms of rivers, glaciers, wind and waves.",
      ex=[("Landform made by river near its mouth?", "Delta."), ("What is mass wasting?", "Downslope movement of rock and soil under gravity."), ("Landform made by wind deposition?", "Sand dune."), ("U-shaped valley is made by?", "Glacier.")],
      et=[("Landforms", "Karst topography", "Limestone dissolves to form caves, stalactites and sinkholes.", ["karst"], [], [])]),
    C("Atmosphere and Climate", "Composition and structure of the atmosphere, insolation, heat budget, pressure belts, winds, humidity and precipitation, climate classification.",
      ex=[("Layer with the ozone layer?", "Stratosphere."), ("What are trade winds?", "Winds blowing from subtropical highs to the equatorial low."), ("Name a type of rainfall.", "Orographic rainfall."), ("What is the heat budget?", "Balance between incoming solar energy and outgoing radiation.")],
      et=[("Climate", "Climate change", "Rising greenhouse gases raise temperatures, melt glaciers and intensify extreme weather.", ["global warming"], [], [])]),
    C("Hydrosphere", "Ocean relief, temperature and salinity, waves, tides and ocean currents.",
      ex=[("What causes tides?", "Gravitational pull of the Moon and Sun."), ("Name a warm current.", "Gulf Stream."), ("Average ocean salinity?", "About 35 parts per thousand."), ("What is a continental shelf?", "Shallow submerged edge of a continent.")],
      et=[("Oceans", "El Niño", "Warming of the eastern Pacific can weaken the Indian monsoon.", ["El Niño"], [], [])]),
    C("Biosphere and Map Work", "Ecosystems and biomes, biodiversity and conservation; map projections, scale and topographical sheets.",
      ex=[("What is a biome?", "Large community of plants and animals in a climatic region."), ("What is a map projection?", "Method of showing the curved Earth on a flat surface."), ("Name a method of showing relief.", "Contours."), ("Example of in-situ conservation?", "National park.")],
      et=[("Maps", "GIS", "Geographic Information Systems combine maps and data for planning and disaster management.", ["GIS"], [], [])]),
]

GEOGRAPHY_12 = [
    C("India: Physical Setting and Climate", "Location, physiographic divisions, drainage system and monsoon climate of India.",
      ex=[("Name two Himalayan rivers.", "Ganga and Brahmaputra."), ("Why are peninsular rivers seasonal?", "They depend on rainfall."), ("What is the 'burst of monsoon'?", "Sudden onset of heavy rain in early June."), ("Highest peak in India?", "Kangchenjunga.")],
      et=[("India", "Western Ghats", "The Ghats cause heavy orographic rain on the west coast and a rain shadow in the Deccan.", ["rain shadow"], [], [])]),
    C("Natural Resources: Soil, Water, Forests, Minerals and Energy", "Distribution and conservation of resources; water management; energy sources.",
      ex=[("Soil good for cotton?", "Black soil."), ("Name a multipurpose project.", "Bhakra-Nangal."), ("Largest coal field?", "Jharia."), ("Name a renewable energy source used widely in Rajasthan.", "Solar energy.")],
      et=[("Resources", "Rainwater harvesting", "Collecting rooftop rain recharges groundwater in cities.", ["conservation"], [], [])]),
    C("Agriculture in India", "Types of farming, cropping patterns, major crops, Green Revolution and problems of agriculture.",
      ex=[("Leading rice-producing state?", "West Bengal."), ("What is the Green Revolution?", "Use of HYV seeds, fertilisers and irrigation to raise yields."), ("Give one problem of Indian agriculture.", "Small landholdings."), ("What is dryland farming?", "Farming in low-rainfall areas without irrigation.")],
      et=[("Agriculture", "Food security", "Buffer stocks and the Public Distribution System ensure food access.", ["PDS"], [], [])]),
    C("Industries and Transport", "Location factors and distribution of major industries; transport and communication networks.",
      ex=[("Why is Jamshedpur suited for steel?", "Nearness to iron ore, coal and water."), ("Name an IT hub.", "Bengaluru."), ("Longest national highway corridor programme?", "Golden Quadrilateral."), ("Major port on the east coast?", "Visakhapatnam.")],
      et=[("Industry", "Industrial corridors", "Corridors like Delhi–Mumbai link industries with freight lines and ports.", ["corridors"], [], [])]),
    C("Population and Regional Development", "Population distribution, density, growth, migration, urbanisation; regional planning.",
      ex=[("Most populous state?", "Uttar Pradesh."), ("What is migration?", "Movement of people from one place to another."), ("Name a cause of urbanisation.", "Jobs in industries and services."), ("What is regional planning?", "Planning to reduce imbalances between regions.")],
      et=[("Population", "Demographic dividend", "A large working-age population can boost growth if educated and employed.", ["dividend"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(11, "history", "History", "ISC History Class XI (CISCE syllabus)", HISTORY_11)
    write_dataset(12, "history", "History", "ISC History Class XII (CISCE syllabus)", HISTORY_12)
    write_dataset(11, "political_science", "Political Science", "ISC Political Science Class XI (CISCE syllabus)", POLSCI_11)
    write_dataset(12, "political_science", "Political Science", "ISC Political Science Class XII (CISCE syllabus)", POLSCI_12)
    write_dataset(11, "geography", "Geography", "ISC Geography Class XI (CISCE syllabus)", GEOGRAPHY_11)
    write_dataset(12, "geography", "Geography", "ISC Geography Class XII (CISCE syllabus)", GEOGRAPHY_12)
