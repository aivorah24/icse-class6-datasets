#!/usr/bin/env python3
"""
Build ICSE Class 7 Geography dataset in the same format as Class 6.
Generates:
  - class7/geography/icse_class7_geography_complete.json
  - class7/geography/icse_class7_geography_rag.csv
  - class7/geography/icse_class7_geography_enriched_rag.csv
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class7/geography")
OUT.mkdir(parents=True, exist_ok=True)

# ============================================================
# CHAPTER DATA — ICSE Class 7 Geography (Voyage / Ratna Sagar)
# ============================================================

CHAPTERS = [
    {
        "id": 1,
        "title": "Representation of Geographical Features (Maps)",
        "definitions": {
            "Geography": "The study of the Earth's physical features, climate, population, and the relationship between humans and their environment.",
            "Map": "A representation of the Earth's surface (or part of it) on a flat sheet of paper, drawn to a scale.",
            "Globe": "A true, three-dimensional miniature model of the Earth showing correct shapes, sizes, and positions of continents and oceans.",
            "Scale": "The ratio between distance on a map and the corresponding actual distance on the ground.",
            "Cardinal Points": "The four main directions: North, South, East, and West.",
            "Intercardinal Points": "The four intermediate directions: North-East, North-West, South-East, South-West.",
            "Conventional Symbols": "Standardized signs used on maps to represent features like roads, rivers, buildings.",
            "Atlas": "A book of maps collected together.",
            "Cadastral Map": "A large-scale map showing boundaries of fields, plots, and houses.",
            "Topographical Map": "A detailed large-scale map showing both natural and man-made features.",
            "Bearing": "The direction of one point from another, measured in degrees clockwise from North.",
            "Latitudes": "Imaginary horizontal lines running east-west, parallel to the Equator.",
            "Longitudes": "Imaginary vertical lines running north-south, meeting at the poles.",
            "Grid": "The network of latitudes and longitudes on a map or globe."
        },
        "key_concepts": {
            "map_vs_globe": "A globe is accurate for the whole Earth but not detailed; a map gives more detail of a small area but distorts shapes on large scales.",
            "three_elements_of_map": "Distance (scale), Direction (compass), and Symbols are the three essential elements.",
            "types_of_maps_by_purpose": "Physical maps (natural features), Political maps (boundaries), Thematic maps (specific themes like population, climate).",
            "types_of_maps_by_scale": "Large-scale maps (cadastral, topographical) show small areas in detail; Small-scale maps (wall maps, atlas) show large areas.",
            "latitude_lines": "Equator (0°), Tropic of Cancer (23.5°N), Tropic of Capricorn (23.5°S), Arctic Circle (66.5°N), Antarctic Circle (66.5°S).",
            "longitude_lines": "Prime Meridian (0°), International Date Line (180°). 360 longitudes total.",
            "heat_zones": "Torrid Zone (between tropics), Temperate Zone (between tropics and polar circles), Frigid Zone (polar regions).",
            "time_zones": "Earth rotates 360° in 24 hours = 15° per hour. Each 15° of longitude = 1 hour time difference.",
            "ist": "Indian Standard Time = 82.5°E longitude = UTC + 5:30."
        },
        "notable_figures": [
            "Anaximander (c. 610-546 BCE) - made one of the first known maps of the world",
            "Eratosthenes (c. 276-194 BCE) - calculated Earth's circumference, coined 'Geography'",
            "Claudius Ptolemy (c. 100-170 CE) - created maps using latitude and longitude",
            "Gerardus Mercator (1512-1594) - created the Mercator projection map (1569)"
        ],
        "important_events": [
            "c. 600 BCE - Anaximander's map of the known world",
            "c. 240 BCE - Eratosthenes calculates Earth's circumference",
            "c. 150 CE - Ptolemy's Geographia with grid of latitudes and longitudes",
            "1569 - Mercator projection published for navigation"
        ],
        "worked_examples": [
            "What is the difference between a map and a globe? A globe is a 3D model (accurate but not detailed); a map is a 2D drawing (detailed but with distortion).",
            "Name the three essential elements of a map: Distance (scale), Direction (compass), and Symbols.",
            "What is IST? Indian Standard Time based on 82.5°E longitude = UTC + 5:30.",
            "If it is 12:00 noon at Greenwich (0°), what time is it at 82.5°E? 82.5/15 = 5.5 hours ahead = 5:30 PM."
        ],
        "exercises": [
            {"question": "What is a map? What are its three essential elements?", "answer": "A representation of Earth's surface on paper to scale. Elements: Distance, Direction, Symbols."},
            {"question": "Differentiate between a globe and a map.", "answer": "Globe: 3D model, accurate but not detailed. Map: 2D drawing, detailed but with distortion."},
            {"question": "Name the five major lines of latitude.", "answer": "Equator (0°), Tropic of Cancer (23.5°N), Tropic of Capricorn (23.5°S), Arctic Circle (66.5°N), Antarctic Circle (66.5°S)."},
            {"question": "What is the Prime Meridian? What is its significance?", "answer": "The 0° longitude passing through Greenwich. It is the reference for time zones and IST."},
            {"question": "What are the three heat zones of the Earth?", "answer": "Torrid Zone (between tropics), Temperate Zone (between tropics and polar circles), Frigid Zone (polar regions)."},
            {"question": "How is time related to longitude?", "answer": "Earth rotates 360° in 24 hours = 15° per hour. Each 15° = 1 hour time difference."},
            {"question": "What is a conventional symbol? Give two examples.", "answer": "A standard sign on a map; e.g., blue line for river, red dot for city."},
            {"question": "What is the difference between a large-scale and small-scale map?", "answer": "Large-scale: small area, detailed (cadastral). Small-scale: large area, less detail (atlas)."}
        ],
        "key_facts": [
            "The word 'Geography' comes from Greek: 'geo' (Earth) + 'graphos' (description).",
            "Eratosthenes was the first to calculate Earth's circumference with remarkable accuracy.",
            "Blue on a map represents water; green represents vegetation; brown represents mountains.",
            "The Equator divides Earth into Northern and Southern Hemispheres.",
            "The Prime Meridian divides Earth into Eastern and Western Hemispheres.",
            "India's IST is based on 82.5°E longitude passing through Allahabad.",
            "The International Date Line is at 180° longitude.",
            "A topographical map shows contours, elevations, and both natural and man-made features."
        ],
        "enriched_topics": [
            {
                "topic": "Types of Maps and Their Uses",
                "sub_topic": "Physical, Political, and Thematic Maps",
                "detailed_content": "Maps are classified by purpose: (1) Physical maps show natural features like mountains, rivers, plains; (2) Political maps show countries, states, cities with boundaries; (3) Thematic maps focus on a specific theme like population, climate, or resources. By scale: large-scale (detailed, small area) and small-scale (general, large area). Understanding map types helps choose the right map for the right task.",
                "key_concepts": ["physical map", "political map", "thematic map", "scale", "purpose"],
                "formulas": [],
                "examples": ["Physical map of India shows Himalayas and Deccan Plateau", "Thematic map showing rainfall distribution"],
                "experiment": "Find three different types of maps (physical, political, thematic) and compare what each shows about the same region."
            }
        ]
    },
    {
        "id": 2,
        "title": "The Atmosphere",
        "definitions": {
            "Atmosphere": "The layer of gases that surrounds the Earth, held by gravity. It protects life and regulates temperature.",
            "Nitrogen": "The most abundant gas in the atmosphere (78%). Essential for plant growth.",
            "Oxygen": "The second most abundant gas (21%). Essential for respiration and combustion.",
            "Argon": "An inert gas present in the atmosphere (0.93%).",
            "Carbon Dioxide": "A greenhouse gas (0.04%) that traps heat and is essential for photosynthesis.",
            "Ozone": "A form of oxygen (O₃) found in the stratosphere that absorbs harmful UV radiation.",
            "Troposphere": "The lowest layer of the atmosphere (0-12 km) where weather occurs.",
            "Stratosphere": "The second layer (12-50 km) containing the ozone layer.",
            "Mesosphere": "The third layer (50-80 km) where meteors burn up.",
            "Thermosphere": "The fourth layer (80-700 km) with very high temperatures.",
            "Exosphere": "The outermost layer (700-10,000 km) where atmosphere merges with space.",
            "Air Pressure": "The force exerted by the weight of air on the Earth's surface.",
            "Greenhouse Effect": "The process by which greenhouse gases trap heat in the atmosphere, keeping Earth warm."
        },
        "key_concepts": {
            "composition_of_air": "Nitrogen 78%, Oxygen 21%, Argon 0.93%, Carbon Dioxide 0.04%, trace gases and water vapour.",
            "layers_of_atmosphere": "Five layers: Troposphere, Stratosphere, Mesosphere, Thermosphere, Exosphere (from lowest to highest).",
            "troposphere": "Lowest layer, 0-12 km. Contains 75% of atmospheric mass. Weather occurs here. Temperature decreases with height.",
            "stratosphere": "12-50 km. Contains ozone layer. Temperature increases with height. Good for aircraft.",
            "ozone_layer": "Located in stratosphere (20-30 km). Absorbs harmful UV radiation. Protects life on Earth.",
            "air_pressure": "Decreases with altitude. Highest at sea level. Measured in millibars or hectopascals.",
            "greenhouse_gases": "CO₂, methane, water vapour, ozone. They trap heat and keep Earth warm enough for life.",
            "global_warming": "Increase in Earth's average temperature due to increased greenhouse gases, mainly from burning fossil fuels."
        },
        "notable_figures": [
            "Jean-Baptiste Lamarck (1744-1829) - coined the term 'biology' and studied atmosphere",
            "Joseph Priestley (1733-1804) - discovered oxygen (1774)",
            "Carl Sagan (1934-1996) - studied planetary atmospheres and greenhouse effect"
        ],
        "important_events": [
            "1774 - Joseph Priestley discovered oxygen",
            "1783 - First hot air balloon flight (Montgolfier brothers)",
            "1985 - Discovery of ozone hole over Antarctica",
            "1997 - Kyoto Protocol to reduce greenhouse gas emissions"
        ],
        "worked_examples": [
            "What are the two most abundant gases in the atmosphere? Nitrogen (78%) and Oxygen (21%).",
            "Which layer of the atmosphere contains the ozone layer? The Stratosphere (12-50 km).",
            "Why is the ozone layer important? It absorbs harmful UV radiation from the Sun, protecting life on Earth.",
            "What is the greenhouse effect? Greenhouse gases trap heat in the atmosphere, keeping Earth warm enough for life."
        ],
        "exercises": [
            {"question": "What is the atmosphere? Name its two most abundant gases.", "answer": "The layer of gases surrounding Earth. Nitrogen (78%) and Oxygen (21%)."},
            {"question": "Name the five layers of the atmosphere in order.", "answer": "Troposphere, Stratosphere, Mesosphere, Thermosphere, Exosphere."},
            {"question": "Which layer is the lowest and where does weather occur?", "answer": "Troposphere (0-12 km). Weather occurs here."},
            {"question": "What is the ozone layer and where is it located?", "answer": "A layer of O₃ in the stratosphere (20-30 km) that absorbs harmful UV radiation."},
            {"question": "What is air pressure? How does it change with altitude?", "answer": "The force exerted by air weight. It decreases with altitude."},
            {"question": "What is the greenhouse effect? Name some greenhouse gases.", "answer": "Process where gases trap heat. Gases: CO₂, methane, water vapour, ozone."},
            {"question": "Why is carbon dioxide important despite being a pollutant?", "answer": "It is essential for photosynthesis and regulates Earth's temperature (greenhouse effect)."},
            {"question": "What is global warming? What causes it?", "answer": "Increase in Earth's average temperature due to increased greenhouse gases from burning fossil fuels."}
        ],
        "key_facts": [
            "The atmosphere extends up to about 10,000 km above Earth's surface.",
            "Nitrogen makes up 78% and Oxygen 21% of the atmosphere.",
            "The troposphere contains 75% of the atmosphere's mass and all weather phenomena.",
            "The ozone layer absorbs 97-99% of the Sun's harmful UV radiation.",
            "Air pressure at sea level is about 1013 millibars (1 atmosphere).",
            "The greenhouse effect keeps Earth about 33°C warmer than it would be otherwise.",
            "CFCs (chlorofluorocarbons) are responsible for ozone layer depletion.",
            "The International Date Line is at 180° longitude."
        ],
        "enriched_topics": [
            {
                "topic": "Layers of the Atmosphere",
                "sub_topic": "Characteristics of Each Layer",
                "detailed_content": "The atmosphere has five layers: (1) Troposphere (0-12 km) - weather occurs here, temperature decreases with height; (2) Stratosphere (12-50 km) - contains ozone layer, temperature increases with height, good for aircraft; (3) Mesosphere (50-80 km) - meteors burn up here, coldest layer; (4) Thermosphere (80-700 km) - very high temperatures, auroras occur here; (5) Exosphere (700-10,000 km) - outermost layer, merges with space. Each layer has unique characteristics important for life and technology.",
                "key_concepts": ["troposphere", "stratosphere", "mesosphere", "thermosphere", "exosphere", "ozone layer"],
                "formulas": [],
                "examples": ["Troposphere: weather, clouds, rain", "Stratosphere: ozone layer, jet aircraft", "Mesosphere: meteors burn up"],
                "experiment": "Draw a diagram of the five atmospheric layers with their heights and key features. Label the ozone layer in the stratosphere."
            }
        ]
    },
    {
        "id": 3,
        "title": "Weather and Climate",
        "definitions": {
            "Weather": "The state of the atmosphere at a particular place and time, including temperature, humidity, precipitation, wind, and pressure.",
            "Climate": "The average weather conditions of a place over a long period (30+ years).",
            "Temperature": "The degree of hotness or coldness of the air. Measured in °C or °F.",
            "Humidity": "The amount of water vapour in the air. Relative humidity is the percentage of moisture the air can hold.",
            "Precipitation": "Any form of water (rain, snow, hail, sleet) that falls from clouds to the ground.",
            "Rainfall": "Liquid precipitation. Measured in millimetres using a rain gauge.",
            "Wind": "Moving air from high pressure to low pressure areas.",
            "Clouds": "Visible masses of water droplets or ice crystals suspended in the atmosphere.",
            "Pressure": "The force exerted by the weight of air. Measured in millibars.",
            "Monsoon": "Seasonal wind system that brings heavy rainfall, especially in South and Southeast Asia.",
            "Equatorial Climate": "Hot and wet throughout the year, found near the Equator.",
            "Desert Climate": "Very hot and dry, found in subtropical regions.",
            "Mediterranean Climate": "Hot dry summers and mild wet winters, found around the Mediterranean Sea."
        },
        "key_concepts": {
            "weather_vs_climate": "Weather is short-term (day-to-day); climate is long-term (30+ years average).",
            "elements_of_weather": "Temperature, humidity, precipitation, wind, air pressure, cloud cover.",
            "temperature_factors": "Latitude, altitude, distance from sea, ocean currents, cloud cover affect temperature.",
            "types_of_rainfall": "Convectional (equatorial), Orographic (mountain), Cyclonic (frontal).",
            "types_of_clouds": "Cirruses (high, wispy), Cumulus (puffy, fair weather), Stratus (layered, overcast), Nimbus (rain-bearing).",
            "wind_types": "Permanent winds (trade winds, westerlies), Seasonal winds (monsoons), Local winds (sea breeze, land breeze).",
            "climate_zones": "Tropical (hot), Temperate (moderate), Polar (cold).",
            "greenhouse_effect": "Greenhouse gases trap heat, keeping Earth warm. Enhanced by human activities.",
            "climate_change": "Long-term changes in climate patterns, mainly due to human activities (burning fossil fuels, deforestation)."
        },
        "notable_figures": [
            "Vladimir Köppen (1846-1940) - developed the Köppen climate classification system",
            "Alfred Wegener (1880-1930) - proposed continental drift theory",
            "Gustave Eiffel (1832-1923) - built the Eiffel Tower with weather observation instruments"
        ],
        "important_events": [
            "1817 - Alexander von Humboldt published climate maps",
            "1924 - Köppen climate classification system published",
            "1988 - IPCC (Intergovernmental Panel on Climate Change) established",
            "2015 - Paris Agreement on climate change"
        ],
        "worked_examples": [
            "What is the difference between weather and climate? Weather is short-term (day-to-day); climate is the long-term average (30+ years).",
            "Name the three types of rainfall: Convectional, Orographic, and Cyclonic.",
            "What are the four main types of clouds? Cirrus, Cumulus, Stratus, and Nimbus.",
            "Why do coastal areas have moderate climate? Water heats and cools slowly, moderating temperature (sea breeze and land breeze)."
        ],
        "exercises": [
            {"question": "What is the difference between weather and climate?", "answer": "Weather is short-term (day-to-day); climate is long-term average (30+ years)."},
            {"question": "Name the elements of weather.", "answer": "Temperature, humidity, precipitation, wind, air pressure, cloud cover."},
            {"question": "Name the three types of rainfall.", "answer": "Convectional, Orographic, Cyclonic."},
            {"question": "What is humidity? How is it measured?", "answer": "Amount of water vapour in air. Measured as relative humidity (percentage)."},
            {"question": "Name the four main types of clouds.", "answer": "Cirrus, Cumulus, Stratus, Nimbus."},
            {"question": "What is a monsoon? Where is it found?", "answer": "Seasonal wind system bringing heavy rainfall. Found in South and Southeast Asia."},
            {"question": "Why do coastal areas have moderate climate?", "answer": "Water heats and cools slowly, moderating temperature through sea and land breezes."},
            {"question": "What is climate change? What causes it?", "answer": "Long-term changes in climate patterns due to human activities (burning fossil fuels, deforestation)."}
        ],
        "key_facts": [
            "Weather is the day-to-day state of the atmosphere; climate is the long-term average.",
            "Temperature decreases with altitude (about 1°C per 165 m).",
            "The Equator receives the most sunlight and is the hottest region.",
            "Rainfall is measured using a rain gauge in millimetres.",
            "Trade winds blow from east to west in the tropics.",
            "Westerlies blow from west to east in the temperate zones.",
            "The Köppen climate classification divides Earth into 5 main climate groups.",
            "Global warming is causing rising sea levels and extreme weather events."
        ],
        "enriched_topics": [
            {
                "topic": "Types of Rainfall",
                "sub_topic": "Convectional, Orographic, and Cyclonic",
                "detailed_content": "There are three main types of rainfall: (1) Convectional rainfall - caused by heating of the ground, air rises, cools, and condenses. Common in equatorial regions, occurs in the afternoon. (2) Orographic rainfall - when moist air is forced to rise over mountains, cools, and rains on the windward side. The leeward side is dry (rain shadow). (3) Cyclonic rainfall - caused by the meeting of warm and cold air masses (fronts). Common in temperate regions. Understanding these helps predict weather and plan agriculture.",
                "key_concepts": ["convectional", "orographic", "cyclonic", "rain shadow", "fronts"],
                "formulas": [],
                "examples": ["Convectional: equatorial rainforests, afternoon thunderstorms", "Orographic: Western Ghats, Himalayas", "Cyclonic: temperate regions, Europe"],
                "experiment": "Draw a diagram showing orographic rainfall: moist air rising over a mountain, rain on windward side, dry leeward side (rain shadow)."
            }
        ]
    },
    {
        "id": 4,
        "title": "Weathering and Soil Formation",
        "definitions": {
            "Weathering": "The breakdown of rocks at or near the Earth's surface by physical, chemical, or biological processes.",
            "Physical Weathering": "Mechanical breakdown of rocks without chemical change (e.g., freeze-thaw, thermal expansion).",
            "Chemical Weathering": "Breakdown of rocks through chemical reactions (e.g., oxidation, carbonation, hydrolysis).",
            "Biological Weathering": "Breakdown of rocks by living organisms (e.g., plant roots, burrowing animals).",
            "Erosion": "The removal and transport of weathered material by wind, water, ice, or gravity.",
            "Soil": "The upper layer of Earth's surface consisting of weathered rock, organic matter, water, and air.",
            "Humus": "Dark organic material in soil formed by the decomposition of plant and animal matter.",
            "Parent Rock": "The original rock from which soil is formed through weathering.",
            "Soil Profile": "A vertical section of soil showing different layers (horizons).",
            "Horizon": "A distinct layer of soil (O, A, B, C horizons).",
            "Alluvial Soil": "Soil deposited by rivers, rich in nutrients.",
            "Black Soil": "Clay-rich soil, good for cotton, found in Deccan Plateau.",
            "Red Soil": "Soil rich in iron oxide, found in tropical regions.",
            "Desert Soil": "Sandy, dry soil with little organic matter, found in deserts."
        },
        "key_concepts": {
            "weathering_types": "Three types: Physical (mechanical), Chemical, Biological.",
            "physical_weathering_processes": "Freeze-thaw (water freezes in cracks, expands), Thermal expansion (heating and cooling), Salt crystallization, Unloading.",
            "chemical_weathering_processes": "Oxidation (iron rusts), Carbonation (CO₂ + water = carbonic acid), Hydrolysis (water reacts with minerals), Solution (minerals dissolve).",
            "biological_weathering": "Plant roots grow in cracks, burrowing animals, lichens secrete acids.",
            "soil_formation_factors": "Parent rock, climate, topography, organisms, time (5 factors).",
            "soil_horizons": "O (organic), A (topsoil, rich in humus), B (subsoil, minerals), C (weathered parent rock).",
            "soil_types_india": "Alluvial, Black (regur), Red, Laterite, Desert, Mountain soils.",
            "soil_conservation": "Methods to prevent soil erosion: contour ploughing, terracing, afforestation, crop rotation."
        },
        "notable_figures": [
            "Vasily Dokuchaev (1846-1903) - father of soil science, defined soil formation factors",
            "Charles Darwin (1809-1882) - studied earthworms and soil formation",
            "John Wesley Powell (1834-1902) - studied erosion and landforms"
        ],
        "important_events": [
            "1883 - Dokuchaev published soil formation theory",
            "1930s - Dust Bowl in USA due to soil erosion",
            "1960s - Green Revolution improved soil management in India"
        ],
        "worked_examples": [
            "What is weathering? The breakdown of rocks at or near Earth's surface by physical, chemical, or biological processes.",
            "Name the three types of weathering: Physical, Chemical, and Biological.",
            "What is humus? Dark organic material in soil formed by decomposition of plant and animal matter.",
            "What are the factors of soil formation? Parent rock, climate, topography, organisms, and time."
        ],
        "exercises": [
            {"question": "What is weathering? Name its three types.", "answer": "Breakdown of rocks at Earth's surface. Types: Physical, Chemical, Biological."},
            {"question": "What is the difference between weathering and erosion?", "answer": "Weathering breaks down rocks; erosion removes and transports the weathered material."},
            {"question": "What is humus? Why is it important?", "answer": "Dark organic material from decomposition. It makes soil fertile and improves structure."},
            {"question": "Name the four horizons of a soil profile.", "answer": "O (organic), A (topsoil), B (subsoil), C (weathered parent rock)."},
            {"question": "What are the five factors of soil formation?", "answer": "Parent rock, climate, topography, organisms, and time."},
            {"question": "Name the main types of soil in India.", "answer": "Alluvial, Black, Red, Laterite, Desert, Mountain soils."},
            {"question": "What is soil conservation? Name two methods.", "answer": "Preventing soil erosion. Methods: contour ploughing, terracing, afforestation, crop rotation."},
            {"question": "How does freeze-thaw cause weathering?", "answer": "Water enters rock cracks, freezes and expands, widening cracks and breaking the rock."}
        ],
        "key_facts": [
            "Weathering is the breakdown of rocks; erosion is the transport of weathered material.",
            "Physical weathering includes freeze-thaw, thermal expansion, and salt crystallization.",
            "Chemical weathering includes oxidation, carbonation, hydrolysis, and solution.",
            "Humus makes soil fertile and improves its water-holding capacity.",
            "Soil formation is a slow process (takes hundreds to thousands of years).",
            "Alluvial soil is the most fertile soil in India, found in river valleys.",
            "Black soil (regur) is good for cotton and is found in the Deccan Plateau.",
            "Soil erosion can be prevented by afforestation, terracing, and contour ploughing."
        ],
        "enriched_topics": [
            {
                "topic": "Soil Formation and Horizons",
                "sub_topic": "Factors and Layers of Soil",
                "detailed_content": "Soil is formed from parent rock through weathering over hundreds to thousands of years. Five factors influence soil formation: parent rock (determines mineral content), climate (temperature and rainfall affect weathering rate), topography (slope affects erosion), organisms (plants, animals, microorganisms), and time. A soil profile has four horizons: O (organic layer), A (topsoil, rich in humus and nutrients), B (subsoil, minerals leached from above), C (weathered parent rock). Understanding soil horizons helps in agriculture and construction.",
                "key_concepts": ["soil formation", "horizons", "humus", "parent rock", "weathering", "factors"],
                "formulas": [],
                "examples": ["O horizon: leaves, twigs", "A horizon: dark, fertile topsoil", "B horizon: clay and minerals", "C horizon: broken parent rock"],
                "experiment": "Collect soil from different depths. Observe the colour and texture changes. Draw a soil profile showing O, A, B, C horizons."
            }
        ]
    },
    {
        "id": 5,
        "title": "Industries",
        "definitions": {
            "Industry": "An economic activity concerned with the production of goods, extraction of minerals, or provision of services.",
            "Manufacturing": "The process of converting raw materials into finished goods on a large scale.",
            "Raw Material": "The basic material used in manufacturing (e.g., cotton, iron ore, petroleum).",
            "Finished Product": "The final product ready for use or sale (e.g., cloth, steel, petrol).",
            "Agro-based Industry": "An industry that uses agricultural products as raw materials (e.g., textile, sugar).",
            "Mineral-based Industry": "An industry that uses minerals as raw materials (e.g., iron and steel, cement).",
            "Footloose Industry": "An industry that can be located anywhere (e.g., electronics, software).",
            "Sunrise Industry": "A new, rapidly growing industry (e.g., IT, biotechnology).",
            "Smokestack Industry": "Traditional heavy industry (e.g., steel, chemicals).",
            "Industrial Region": "An area with a high concentration of industries.",
            "Globalization": "The process of integration of economies and societies worldwide.",
            "Outsourcing": "Contracting work to an external party, often in another country."
        },
        "key_concepts": {
            "industrial_factors": "Factors affecting industry location: raw materials, labour, power, market, transport, capital, government policy.",
            "types_of_industries_by_size": "Small-scale (cottage, handicraft), Large-scale (steel, automobile).",
            "types_of_industries_by_raw_material": "Agro-based (textile, sugar), Mineral-based (iron and steel, cement), Marine-based (fish oil), Forest-based (paper).",
            "iron_and_steel": "The backbone of modern industry. Requires iron ore, coal, limestone. Major centres: Jamshedpur, Bhilai, Rourkela.",
            "information_technology": "Fastest growing industry. Includes software, hardware, telecommunications. Major centres: Bangalore, Hyderabad, Pune.",
            "industrial_pollution": "Industries cause air, water, and soil pollution. Need proper waste management and pollution control.",
            "industrial_disasters": "Bhopal Gas Tragedy (1984) - methyl isocyanate gas leak killed thousands.",
            "globalization_effects": "Increased trade, foreign investment, job creation, but also cultural homogenization and inequality."
        },
        "notable_figures": [
            "James Watt (1736-1819) - improved the steam engine, sparked the Industrial Revolution",
            "Henry Ford (1863-1947) - pioneered mass production and assembly line",
            "Jamsetji Tata (1839-1904) - father of Indian industry, founded TISCO"
        ],
        "important_events": [
            "1760s - Industrial Revolution began in Britain",
            "1907 - TISCO (Tata Iron and Steel Company) established at Jamshedpur",
            "1984 - Bhopal Gas Tragedy (worst industrial disaster)",
            "1991 - India's economic liberalization opened industries to foreign investment"
        ],
        "worked_examples": [
            "What is an industry? An economic activity concerned with production of goods, extraction of minerals, or provision of services.",
            "Name the factors affecting industrial location: Raw materials, labour, power, market, transport, capital, government policy.",
            "What is the Bhopal Gas Tragedy? In 1984, methyl isocyanate gas leaked from a Union Carbide plant, killing thousands.",
            "Why is the iron and steel industry called the backbone of modern industry? Because almost all other industries depend on steel for machinery and infrastructure."
        ],
        "exercises": [
            {"question": "What is an industry? Give two examples.", "answer": "Economic activity producing goods or services. Examples: textile, iron and steel."},
            {"question": "Name the factors affecting industrial location.", "answer": "Raw materials, labour, power, market, transport, capital, government policy."},
            {"question": "What is the difference between agro-based and mineral-based industries?", "answer": "Agro-based uses agricultural raw materials (textile, sugar); mineral-based uses minerals (iron and steel, cement)."},
            {"question": "What is the Bhopal Gas Tragedy? When did it happen?", "answer": "1984 methyl isocyanate gas leak from Union Carbide plant, killing thousands."},
            {"question": "Why is iron and steel called the backbone of modern industry?", "answer": "Almost all other industries depend on steel for machinery and infrastructure."},
            {"question": "What is globalization? What are its effects?", "answer": "Integration of economies worldwide. Effects: increased trade, investment, job creation, but also inequality."},
            {"question": "What is outsourcing? Give an example.", "answer": "Contracting work to an external party. Example: IT companies outsourcing to India."},
            {"question": "Name two major industrial regions in India.", "answer": "Mumbai-Pune region, Hooghly region (Kolkata), Bangalore-Chennai region."}
        ],
        "key_facts": [
            "The Industrial Revolution began in Britain in the 1760s.",
            "James Watt's steam engine (1769) powered the Industrial Revolution.",
            "Iron and steel is called the backbone of modern industry.",
            "The Bhopal Gas Tragedy (1984) was the world's worst industrial disaster.",
            "Bangalore is known as the 'Silicon Valley of India' for IT industry.",
            "Jamsetji Tata founded TISCO (now Tata Steel) in 1907.",
            "Industries cause pollution; proper waste management is essential.",
            "Globalization has increased trade and investment but also inequality."
        ],
        "enriched_topics": [
            {
                "topic": "Industrial Location Factors",
                "sub_topic": "Why Industries Set Up Where They Do",
                "detailed_content": "Industries choose their location based on several factors: (1) Raw materials - industries locate near raw material sources to reduce transport costs (e.g., sugar mills near sugarcane fields). (2) Labour - availability of skilled and unskilled workers. (3) Power - reliable and cheap energy supply. (4) Market - proximity to consumers. (5) Transport - good road, rail, and port connectivity. (6) Capital - availability of investment. (7) Government policy - incentives, tax breaks, special economic zones. Understanding these helps explain why industries cluster in certain regions.",
                "key_concepts": ["raw materials", "labour", "power", "market", "transport", "capital", "policy"],
                "formulas": [],
                "examples": ["Sugar mills near sugarcane fields", "Steel plants near iron ore and coal", "IT companies in Bangalore (skilled labour, infrastructure)"],
                "experiment": "Research why the iron and steel industry is located in Jamshedpur, Bhilai, and Rourkela. Identify the raw materials, power, and transport factors."
            }
        ]
    },
    {
        "id": 6,
        "title": "Study of Continents: North America and South America",
        "definitions": {
            "Continent": "A large continuous mass of land. There are seven continents on Earth.",
            "North America": "The third largest continent, located in the Northern and Western Hemispheres.",
            "South America": "The fourth largest continent, located mainly in the Southern Hemisphere.",
            "Panama Canal": "A man-made waterway connecting the Atlantic and Pacific Oceans through Panama.",
            "Rocky Mountains": "A major mountain range in western North America.",
            "Appalachian Mountains": "A mountain range in eastern North America.",
            "Andes Mountains": "The longest mountain range in the world, running along western South America.",
            "Amazon River": "The largest river by discharge volume, in South America.",
            "Mississippi River": "The major river of North America.",
            "Great Lakes": "Five large lakes in North America (Superior, Michigan, Huron, Erie, Ontario).",
            "Amazon Basin": "The drainage basin of the Amazon River, covering much of South America.",
            "Atacama Desert": "The driest desert in the world, in Chile.",
            "Prairies": "Temperate grasslands in North America.",
            "Pampas": "Temperate grasslands in South America (Argentina, Uruguay).",
            "Tundra": "Cold, treeless region in the far north with permafrost."
        },
        "key_concepts": {
            "north_america_location": "Bounded by Arctic Ocean (N), Atlantic (E), Pacific (W), South America (S). Area: 24.7 million km².",
            "south_america_location": "Bounded by Caribbean Sea (N), Atlantic (E), Pacific (W), Southern Ocean (S). Area: 17.8 million km².",
            "north_america_relief": "Western: Rocky Mountains; Central: Great Plains; Eastern: Appalachian Mountains; Coastal plains.",
            "south_america_relief": "Western: Andes Mountains (longest range); Eastern: Guiana and Brazilian Highlands; Central: Amazon Basin, Orinoco Basin, La Plata Basin.",
            "amazon_river": "Largest by discharge, 6,400 km long. Flows through Amazon rainforest (lungs of Earth).",
            "mississippi_river": "Major river of North America, 6,275 km long. Flows into Gulf of Mexico.",
            "climate_north_america": "Varies from Arctic (north) to tropical (south). Prairies have continental climate.",
            "climate_south_america": "Mostly tropical (Amazon), temperate (south), desert (Atacama).",
            "vegetation": "North America: Tundra, Taiga, Temperate forest, Prairie grasslands. South America: Amazon rainforest, Pampas, Atacama desert.",
            "economy": "North America: Highly developed (USA, Canada). South America: Developing (Brazil, Argentina). Agriculture, mining, manufacturing."
        },
        "notable_figures": [
            "Christopher Columbus (1451-1506) - reached America in 1492",
            "Amerigo Vespucci (1454-1512) - America named after him",
            "Ferdinand Magellan (1480-1521) - first to circumnavigate the globe",
            "Vasco Núñez de Balboa (1475-1519) - first European to see Pacific from Americas"
        ],
        "important_events": [
            "1492 - Christopher Columbus reached the Americas",
            "1519-1522 - Magellan's circumnavigation",
            "1914 - Panama Canal opened",
            "1867 - USA purchased Alaska from Russia"
        ],
        "worked_examples": [
            "What are the two continents in the Western Hemisphere? North America and South America.",
            "Name the longest mountain range in the world: The Andes Mountains (7,000 km) in South America.",
            "What is the Amazon River famous for? It is the largest river by discharge volume and flows through the Amazon rainforest.",
            "What is the Panama Canal? A man-made waterway connecting the Atlantic and Pacific Oceans through Panama."
        ],
        "exercises": [
            {"question": "Name the two continents in the Western Hemisphere.", "answer": "North America and South America."},
            {"question": "What are the major mountain ranges in North America?", "answer": "Rocky Mountains (west) and Appalachian Mountains (east)."},
            {"question": "What is the longest mountain range in the world? Where is it?", "answer": "The Andes Mountains (7,000 km) in western South America."},
            {"question": "Name the largest river in South America. What is special about it?", "answer": "The Amazon River. Largest by discharge volume; flows through Amazon rainforest."},
            {"question": "What is the Panama Canal? Why is it important?", "answer": "A man-made waterway connecting Atlantic and Pacific Oceans. Saves ships from going around South America."},
            {"question": "Name the grasslands of North America and South America.", "answer": "North America: Prairies. South America: Pampas."},
            {"question": "What is the climate of North America like?", "answer": "Varies from Arctic (north) to tropical (south). Prairies have continental climate."},
            {"question": "What is the Atacama Desert? Where is it?", "answer": "The driest desert in the world, in Chile (South America)."}
        ],
        "key_facts": [
            "North America is the 3rd largest continent (24.7 million km²).",
            "South America is the 4th largest continent (17.8 million km²).",
            "The Andes is the longest mountain range in the world (7,000 km).",
            "The Amazon River is the largest by discharge volume (6,400 km long).",
            "The Great Lakes (5) are the largest group of freshwater lakes in the world.",
            "The Panama Canal (1914) connects the Atlantic and Pacific Oceans.",
            "The Amazon rainforest is called the 'Lungs of the Earth'.",
            "Christopher Columbus reached America in 1492; America is named after Amerigo Vespucci."
        ],
        "enriched_topics": [
            {
                "topic": "The Amazon Rainforest",
                "sub_topic": "Lungs of the Earth and Biodiversity Hotspot",
                "detailed_content": "The Amazon rainforest is the largest tropical rainforest in the world, covering about 5.5 million km² across 9 countries (mostly Brazil). It is called the 'Lungs of the Earth' because it produces about 20% of the world's oxygen. It is home to 10% of the world's known species, including jaguars, sloths, toucans, and millions of insects. The Amazon River and its tributaries support diverse aquatic life. Deforestation for agriculture, logging, and mining threatens this ecosystem. Conservation is critical for global climate regulation and biodiversity.",
                "key_concepts": ["rainforest", "biodiversity", "oxygen", "deforestation", "conservation", "Amazon"],
                "formulas": [],
                "examples": ["Produces 20% of world's oxygen", "Home to 10% of known species", "Threats: deforestation, logging, mining"],
                "experiment": "Research the effects of deforestation on the Amazon. Create a poster showing the importance of the rainforest and ways to protect it."
            }
        ]
    }
]

# ============================================================
# BUILD JSON
# ============================================================

metadata = {
    "board": "ICSE",
    "class": 7,
    "subject": "Geography",
    "textbook": "ICSE Geography - 7 (Voyage / Ratna Sagar)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(CHAPTERS),
    "description": "Exhaustive chapter-level content with definitions, key concepts, examples, exercises, and enriched topics for ICSE Class 7 Geography RAG system",
    "enriched_topics_added": sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS),
    "enrichment_date": "2026-12-03"
}

merged_json = {"metadata": metadata, "chapters": CHAPTERS}

json_path = OUT / "icse_class7_geography_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(merged_json, f, indent=2, ensure_ascii=False)
print(f"Created: {json_path} ({len(CHAPTERS)} chapters)")

# ============================================================
# BUILD RAG CSV
# ============================================================

rag_headers = ["chapter", "topic", "sub_topic", "detailed_content",
               "key_concepts", "formulas", "examples", "experiment"]

rag_rows = []
for ch in CHAPTERS:
    cid = ch["id"]
    title = ch["title"]

    for term, defn in ch.get("definitions", {}).items():
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": f"Definition: {term}",
            "detailed_content": defn, "key_concepts": term, "formulas": "", "examples": "", "experiment": ""})

    for concept, desc in ch.get("key_concepts", {}).items():
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": f"Concept: {concept}",
            "detailed_content": desc, "key_concepts": concept, "formulas": "", "examples": "", "experiment": ""})

    for ex in ch.get("worked_examples", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Worked Example",
            "detailed_content": ex, "key_concepts": "", "formulas": "",
            "examples": ex, "experiment": ""})

    for ex in ch.get("exercises", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Exercise",
            "detailed_content": f"Q: {ex['question']} A: {ex['answer']}", "key_concepts": "", "formulas": "",
            "examples": ex.get("answer", ""), "experiment": ""})

    for fact in ch.get("key_facts", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Key Fact",
            "detailed_content": fact, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})

rag_csv_path = OUT / "icse_class7_geography_rag.csv"
with open(rag_csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rag_headers)
    writer.writeheader()
    writer.writerows(rag_rows)
print(f"Created: {rag_csv_path} ({len(rag_rows)} rows)")

# ============================================================
# BUILD ENRICHED RAG CSV
# ============================================================

enrich_rows = []
for ch in CHAPTERS:
    cid = ch["id"]
    title = ch["title"]
    for et in ch.get("enriched_topics", []):
        kc = et.get("key_concepts", [])
        if isinstance(kc, list):
            kc = ", ".join(kc)
        formulas = et.get("formulas", [])
        if isinstance(formulas, list):
            formulas = "; ".join(formulas)
        examples = et.get("examples", [])
        if isinstance(examples, list):
            examples = "; ".join(examples)
        enrich_rows.append({"chapter": cid, "topic": title, "sub_topic": et.get("sub_topic", ""),
            "detailed_content": et.get("detailed_content", ""), "key_concepts": kc, "formulas": formulas,
            "examples": examples, "experiment": et.get("experiment", "")})

enrich_csv_path = OUT / "icse_class7_geography_enriched_rag.csv"
with open(enrich_csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rag_headers)
    writer.writeheader()
    writer.writerows(enrich_rows)
print(f"Created: {enrich_csv_path} ({len(enrich_rows)} rows)")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "="*60)
print(" CLASS 7 GEOGRAPHY DATASET BUILT")
print("="*60)
print(f" Total chapters: {len(CHAPTERS)}")
print(f" Total enriched topics: {metadata['enriched_topics_added']}")
print(f" RAG rows: {len(rag_rows)}")
print(f" Enriched rows: {len(enrich_rows)}")
print("\n Files created in class7/geography/ folder:")
for fn in ["icse_class7_geography_complete.json", "icse_class7_geography_rag.csv", "icse_class7_geography_enriched_rag.csv"]:
    p = OUT / fn
    size = p.stat().st_size
    print(f"   • {fn}  ({size:,} bytes)")
print()
