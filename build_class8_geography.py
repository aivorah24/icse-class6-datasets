#!/usr/bin/env python3
"""
Build ICSE Class 8 Geography dataset in the same format as Class 6/7.
Generates:
  - class8/geography/icse_class8_geography_complete.json
  - class8/geography/icse_class8_geography_rag.csv
  - class8/geography/icse_class8_geography_enriched_rag.csv
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class8/geography")
OUT.mkdir(parents=True, exist_ok=True)

# ============================================================
# CHAPTER DATA — ICSE Class 8 Geography (Voyage / Ratna Sagar)
# ============================================================

CHAPTERS = [
    {
        "id": 1,
        "title": "The Earth and Its Structure",
        "definitions": {
            "Geography": "The study of the Earth's physical features, climate, population, and the relationship between humans and their environment.",
            "Earth": "The third planet from the Sun; the only known planet to support life, with liquid water and an oxygen-rich atmosphere.",
            "Geosphere": "The solid part of the Earth, including the crust, mantle, and core.",
            "Crust": "The outermost solid layer of the Earth, varying in thickness from 5-70 km.",
            "Mantle": "The thick layer between the crust and the core, made of hot, semi-solid rock.",
            "Core": "The innermost layer of the Earth, made of iron and nickel, divided into outer (liquid) and inner (solid) core.",
            "Lithosphere": "The rigid outer part of the Earth, consisting of the crust and upper mantle.",
            "Asthenosphere": "The weak, ductile layer of the upper mantle below the lithosphere.",
            "Continental Crust": "The thicker part of the Earth's crust, made of granite, forming the continents.",
            "Oceanic Crust": "The thinner part of the Earth's crust, made of basalt, forming the ocean floors.",
            "Plate Tectonics": "The theory that the Earth's lithosphere is divided into plates that move over the asthenosphere.",
            "Pangaea": "The supercontinent that existed about 300 million years ago before breaking apart.",
            "Continental Drift": "The hypothesis that continents move slowly over the Earth's surface, proposed by Alfred Wegener.",
            "Earthquake": "A sudden shaking of the Earth's surface caused by the movement of tectonic plates.",
            "Volcano": "A mountain or hill with a crater through which lava, rock fragments, hot vapor, and gas are ejected.",
            "Magma": "Molten rock beneath the Earth's surface.",
            "Lava": "Molten rock that has erupted onto the Earth's surface.",
            "Seismic Waves": "Waves of energy that travel through the Earth during an earthquake.",
            "Focus": "The point within the Earth where an earthquake originates.",
            "Epicentre": "The point on the Earth's surface directly above the focus of an earthquake."
        },
        "key_concepts": {
            "earth_layers": "The Earth has three main layers: Crust (outermost), Mantle (middle), and Core (innermost).",
            "crust_thickness": "Continental crust is 30-70 km thick; oceanic crust is 5-10 km thick.",
            "mantle_composition": "The mantle is about 2,900 km thick and made of silicate rocks rich in iron and magnesium.",
            "core_composition": "The core is made of iron and nickel. Outer core is liquid; inner core is solid due to extreme pressure.",
            "plate_tectonics": "The Earth's lithosphere is divided into 7 major and several minor tectonic plates that move 2-10 cm per year.",
            "continental_drift": "Alfred Wegener proposed that all continents were once joined in a supercontinent called Pangaea.",
            "earthquake_causes": "Earthquakes are caused by the sudden release of energy when tectonic plates move or slip.",
            "volcano_types": "Active (erupting regularly), Dormant (not erupting but could), Extinct (no longer erupting).",
            "ring_of_fire": "The Pacific Ring of Fire is a zone of frequent earthquakes and volcanic eruptions around the Pacific Ocean.",
            "seismic_zones_india": "India is divided into 4 seismic zones (II, III, IV, V) based on earthquake risk."
        },
        "notable_figures": [
            "Alfred Wegener (1880-1930) - Proposed the continental drift theory (1912)",
            "Harry Hess (1906-1969) - Proposed the seafloor spreading theory",
            "Charles Richter (1900-1985) - Developed the Richter scale for measuring earthquake magnitude",
            "J. Tuzo Wilson (1908-1993) - Contributed to the theory of plate tectonics"
        ],
        "important_events": [
            "1912 - Alfred Wegener proposes the continental drift theory",
            "1960 - Harry Hess proposes the seafloor spreading theory",
            "1960 - The Great Chilean Earthquake (magnitude 9.5), the strongest ever recorded",
            "2004 - Indian Ocean tsunami caused by a magnitude 9.1 earthquake",
            "2005 - Kashmir earthquake (magnitude 7.6) killed over 75,000 people",
            "2015 - Nepal earthquake (magnitude 7.8) killed nearly 9,000 people"
        ],
        "worked_examples": [
            "What are the three main layers of the Earth? Crust, Mantle, and Core.",
            "What is the difference between magma and lava? Magma is molten rock beneath the surface; lava is molten rock that has erupted onto the surface.",
            "What is the Ring of Fire? A zone of frequent earthquakes and volcanic eruptions around the Pacific Ocean.",
            "Who proposed the continental drift theory? Alfred Wegener in 1912."
        ],
        "exercises": [
            {"question": "What are the three main layers of the Earth?", "answer": "Crust, Mantle, and Core."},
            {"question": "What is the difference between continental and oceanic crust?", "answer": "Continental crust is thicker (30-70 km) and made of granite; oceanic crust is thinner (5-10 km) and made of basalt."},
            {"question": "What is plate tectonics?", "answer": "The theory that the Earth's lithosphere is divided into plates that move over the asthenosphere."},
            {"question": "What is the difference between magma and lava?", "answer": "Magma is molten rock beneath the Earth's surface; lava is molten rock that has erupted onto the surface."},
            {"question": "What causes an earthquake?", "answer": "The sudden release of energy when tectonic plates move or slip."},
            {"question": "What is the Ring of Fire?", "answer": "A zone of frequent earthquakes and volcanic eruptions around the Pacific Ocean."},
            {"question": "Who proposed the continental drift theory?", "answer": "Alfred Wegener in 1912."},
            {"question": "What is Pangaea?", "answer": "The supercontinent that existed about 300 million years ago before breaking apart."},
            {"question": "What is the difference between the focus and epicentre of an earthquake?", "answer": "The focus is the point within the Earth where an earthquake originates; the epicentre is the point on the surface directly above the focus."},
            {"question": "Name the three types of volcanoes based on activity.", "answer": "Active, Dormant, and Extinct."}
        ],
        "key_facts": [
            "The Earth's radius is about 6,371 km.",
            "The inner core is solid despite extreme heat because of the immense pressure.",
            "The temperature at the Earth's core is about 5,000-6,000°C, similar to the surface of the Sun.",
            "The Pacific Ring of Fire contains about 75% of the world's active volcanoes.",
            "The 2004 Indian Ocean tsunami was caused by a magnitude 9.1 earthquake off the coast of Sumatra.",
            "India's most earthquake-prone state is Assam (Zone V).",
            "The Earth's crust makes up less than 1% of the Earth's volume.",
            "The mantle makes up about 84% of the Earth's volume."
        ],
        "enriched_topics": [
            {
                "topic": "Plate Tectonics and Landform Formation",
                "sub_topic": "How Moving Plates Shape the Earth",
                "detailed_content": "Plate tectonics explains how the Earth's surface is shaped: (1) Divergent boundaries - plates move apart, creating new crust (e.g., Mid-Atlantic Ridge); (2) Convergent boundaries - plates collide, creating mountains, volcanoes, and trenches (e.g., Himalayas formed by Indian-Eurasian collision); (3) Transform boundaries - plates slide past each other, causing earthquakes (e.g., San Andreas Fault). The movement of plates (2-10 cm/year) has shaped continents, oceans, and mountain ranges over millions of years.",
                "key_concepts": ["divergent boundary", "convergent boundary", "transform boundary", "Himalayas", "Mid-Atlantic Ridge", "San Andreas Fault"],
                "formulas": [],
                "examples": [
                    "Mid-Atlantic Ridge - divergent boundary where new oceanic crust is formed",
                    "Himalayas - convergent boundary where Indian and Eurasian plates collide",
                    "San Andreas Fault - transform boundary in California"
                ],
                "experiment": "Create a model showing how tectonic plates move. Use two pieces of cardboard to represent plates and demonstrate divergent, convergent, and transform boundaries."
            }
        ]
    },
    {
        "id": 2,
        "title": "Interior of the Earth and Rocks",
        "definitions": {
            "Rock": "A naturally occurring solid aggregate of one or more minerals.",
            "Mineral": "A naturally occurring inorganic solid with a definite chemical composition and crystalline structure.",
            "Igneous Rock": "Rock formed from the cooling and solidification of magma or lava.",
            "Sedimentary Rock": "Rock formed by the accumulation and cementation of mineral and organic particles.",
            "Metamorphic Rock": "Rock that has been transformed by heat, pressure, or chemical processes.",
            "Granite": "A coarse-grained ignous rock made of quartz, feldspar, and mica.",
            "Basalt": "A fine-grained igneous rock formed from rapidly cooled lava.",
            "Sandstone": "A sedimentary rock made of sand-sized mineral particles.",
            "Limestone": "A sedimentary rock made of calcium carbonate, often from marine organisms.",
            "Shale": "A fine-grained sedimentary rock formed from clay and mud.",
            "Marble": "A metamorphic rock formed from limestone.",
            "Slate": "A metamorphic rock formed from shale.",
            "Gneiss": "A metamorphic rock with a banded appearance, formed from granite.",
            "Rock Cycle": "The continuous process by which rocks are created, changed, and destroyed.",
            "Fossil": "The preserved remains or traces of ancient organisms found in sedimentary rocks.",
            "Erosion": "The removal and transport of weathered material by wind, water, ice, or gravity.",
            "Weathering": "The breakdown of rocks at or near the Earth's surface.",
            "Mineral Resources": "Naturally occurring materials that are economically useful (e.g., iron, copper, gold).",
            "Fossil Fuels": "Natural fuels formed from the remains of ancient organisms (coal, oil, natural gas).",
            "Gemstone": "A precious or semi-precious stone used in jewelry (e.g., diamond, ruby, emerald)."
        },
        "key_concepts": {
            "igneous_formation": "Igneous rocks form when magma or lava cools and solidifies. Intrusive (slow cooling, coarse-grained) vs. Extrusive (fast cooling, fine-grained).",
            "sedimentary_formation": "Sedimentary rocks form through weathering, erosion, deposition, compaction, and cementation of sediments.",
            "metamorphic_formation": "Metamorphic rocks form when existing rocks are changed by heat, pressure, or chemical processes without melting.",
            "rock_cycle": "The rock cycle shows how igneous, sedimentary, and metamorphic rocks are transformed into one another over time.",
            "fossils_in_sedimentary": "Fossils are found only in sedimentary rocks because the process of forming igneous and metamorphic rocks destroys organic remains.",
            "mineral_properties": "Minerals are identified by colour, streak, hardness (Mohs scale), luster, cleavage, and density.",
            " Mohs_hardness": "The Mohs scale measures mineral hardness from 1 (talc) to 10 (diamond).",
            "indian_minerals": "India has rich mineral resources: iron ore (Odisha, Jharkhand), bauxite (Odisha), coal (Jharkhand, Odisha), mica (Andhra Pradesh).",
            "fossil_fuel_formation": "Fossil fuels form over millions of years from the remains of ancient plants and animals under heat and pressure.",
            "mining_methods": "Surface mining (open-pit, strip) and underground mining are used to extract minerals."
        },
        "notable_figures": [
            "James Hutton (1726-1797) - Father of modern geology, proposed the rock cycle",
            "Charles Lyell (1797-1875) - Popularized uniformitarianism in geology",
            "Niels Stensen (1638-1686) - Founded the principles of stratigraphy",
            "Mohs, Friedrich (1773-1839) - Developed the Mohs scale of mineral hardness"
        ],
        "important_events": [
            "1785 - James Hutton publishes 'Theory of the Earth', founding modern geology",
            "1830 - Charles Lyell publishes 'Principles of Geology'",
            "1912 - Alfred Wegener proposes continental drift",
            "1960s - Plate tectonics theory is widely accepted"
        ],
        "worked_examples": [
            "What are the three main types of rocks? Igneous, Sedimentary, and Metamorphic.",
            "How are igneous rocks formed? From the cooling and solidification of magma or lava.",
            "Why are fossils found only in sedimentary rocks? Because the heat and pressure that form igneous and metamorphic rocks destroy organic remains.",
            "What is the difference between intrusive and extrusive igneous rocks? Intrusive rocks cool slowly beneath the surface (coarse-grained); extrusive rocks cool quickly on the surface (fine-grained)."
        ],
        "exercises": [
            {"question": "What are the three main types of rocks?", "answer": "Igneous, Sedimentary, and Metamorphic."},
            {"question": "How are igneous rocks formed?", "answer": "From the cooling and solidification of magma or lava."},
            {"question": "What is the difference between intrusive and extrusive igneous rocks?", "answer": "Intrusive rocks cool slowly beneath the surface (coarse-grained); extrusive rocks cool quickly on the surface (fine-grained)."},
            {"question": "How are sedimentary rocks formed?", "answer": "Through weathering, erosion, deposition, compaction, and cementation of sediments."},
            {"question": "Why are fossils found only in sedimentary rocks?", "answer": "Because the heat and pressure that form igneous and metamorphic rocks destroy organic remains."},
            {"question": "What is the rock cycle?", "answer": "The continuous process by which igneous, sedimentary, and metamorphic rocks are transformed into one another over time."},
            {"question": "Name two examples of each type of rock.", "answer": "Igneous: Granite, Basalt. Sedimentary: Sandstone, Limestone. Metamorphic: Marble, Slate."},
            {"question": "What is the Mohs scale?", "answer": "A scale that measures mineral hardness from 1 (talc) to 10 (diamond)."},
            {"question": "Name three fossil fuels.", "answer": "Coal, Oil, and Natural Gas."},
            {"question": "What are the main mineral resources of India?", "answer": "Iron ore (Odisha, Jharkhand), bauxite (Odisha), coal (Jharkhand, Odisha), mica (Andhra Pradesh)."}
        ],
        "key_facts": [
            "The word 'geology' comes from Greek: 'geo' (Earth) + 'logos' (study).",
            "Diamond is the hardest natural substance (Mohs hardness 10).",
            "Talc is the softest mineral (Mohs hardness 1).",
            "The Earth's crust contains about 90 different elements, but only 8 make up 98% of it.",
            "Oxygen and silicon are the two most abundant elements in the Earth's crust.",
            "Coal is formed from the remains of ancient plants that lived millions of years ago.",
            "The Deccan Traps in India are made of basalt, formed by volcanic eruptions about 66 million years ago.",
            "India is one of the world's largest producers of mica and iron ore."
        ],
        "enriched_topics": [
            {
                "topic": "The Rock Cycle",
                "sub_topic": "How Rocks Are Transformed Over Time",
                "detailed_content": "The rock cycle is a continuous process that transforms rocks from one type to another: (1) Igneous rocks form from cooling magma/lava; (2) Weathering and erosion break down rocks into sediments; (3) Sediments are deposited, compacted, and cemented to form sedimentary rocks; (4) Heat and pressure transform existing rocks into metamorphic rocks; (5) If melted, any rock becomes magma, which can cool to form igneous rocks again. This cycle has been occurring for billions of years, shaping the Earth's surface and creating valuable mineral resources.",
                "key_concepts": ["igneous", "sedimentary", "metamorphic", "weathering", "erosion", "compaction", "cementation", "heat", "pressure"],
                "formulas": [],
                "examples": [
                    "Granite (igneous) weathered to form sand (sediment) → Sandstone (sedimentary)",
                    "Limestone (sedimentary) subjected to heat and pressure → Marble (metamorphic)",
                    "Shale (sedimentary) subjected to heat and pressure → Slate (metamorphic)"
                ],
                "experiment": "Collect samples of different rock types (igneous, sedimentary, metamorphic). Observe their colour, texture, and hardness. Create a diagram showing how they are related in the rock cycle."
            }
        ]
    },    {
        "id": 3,
        "title": "Atmosphere and Weather",
        "definitions": {
            "Atmosphere": "The layer of gases that surrounds the Earth, held by gravity. It protects life and regulates temperature.",
            "Nitrogen": "The most abundant gas in the atmosphere (78%). Essential for plant growth.",
            "Oxygen": "The second most abundant gas (21%). Essential for respiration and combustion.",
            "Argon": "An inert gas present in the atmosphere (0.93%).",
            "Carbon Dioxide": "A greenhouse gas (0.04%) that traps heat and is essential for photosynthesis.",
            "Ozone": "A form of oxygen (O3) found in the stratosphere that absorbs harmful UV radiation.",
            "Troposphere": "The lowest layer of the atmosphere (0-12 km) where weather occurs.",
            "Stratosphere": "The second layer (12-50 km) containing the ozone layer.",
            "Mesosphere": "The third layer (50-80 km) where meteors burn up.",
            "Thermosphere": "The fourth layer (80-700 km) with very high temperatures.",
            "Exosphere": "The outermost layer (700-10,000 km) where atmosphere merges with space.",
            "Air Pressure": "The force exerted by the weight of air on the Earth's surface.",
            "Weather": "The state of the atmosphere at a particular place and time, including temperature, humidity, precipitation, wind, and pressure.",
            "Climate": "The average weather conditions of a place over a long period (30+ years).",
            "Temperature": "The degree of hotness or coldness of the air. Measured in degrees C or F.",
            "Humidity": "The amount of water vapour in the air. Relative humidity is the percentage of moisture the air can hold.",
            "Precipitation": "Any form of water (rain, snow, hail, sleet) that falls from clouds to the ground.",
            "Rainfall": "Liquid precipitation. Measured in millimetres using a rain gauge.",
            "Wind": "Moving air from high pressure to low pressure areas.",
            "Clouds": "Visible masses of water droplets or ice crystals suspended in the atmosphere.",
            "Monsoon": "Seasonal wind system that brings heavy rainfall, especially in South and Southeast Asia.",
            "Greenhouse Effect": "The process by which greenhouse gases trap heat in the atmosphere, keeping Earth warm."
        },
        "key_concepts": {
            "composition_of_air": "Nitrogen 78%, Oxygen 21%, Argon 0.93%, Carbon Dioxide 0.04%, trace gases and water vapour.",
            "layers_of_atmosphere": "Five layers: Troposphere, Stratosphere, Mesosphere, Thermosphere, Exosphere (from lowest to highest).",
            "troposphere": "Lowest layer, 0-12 km. Contains 75% of atmospheric mass. Weather occurs here. Temperature decreases with height.",
            "stratosphere": "12-50 km. Contains ozone layer. Temperature increases with height. Good for aircraft.",
            "ozone_layer": "Located in stratosphere (20-30 km). Absorbs harmful UV radiation. Protects life on Earth.",
            "air_pressure": "Decreases with altitude. Highest at sea level. Measured in millibars or hectopascals.",
            "greenhouse_gases": "CO2, methane, water vapour, ozone. They trap heat and keep Earth warm enough for life.",
            "weather_vs_climate": "Weather is short-term (day-to-day); climate is long-term (30+ years average).",
            "types_of_rainfall": "Convectional (equatorial), Orographic (mountain), Cyclonic (frontal).",
            "wind_types": "Permanent winds (trade winds, westerlies), Seasonal winds (monsoons), Local winds (sea breeze, land breeze)."
        },
        "notable_figures": [
            "Joseph Priestley (1733-1804) - Discovered oxygen (1774)",
            "Carl Sagan (1934-1996) - Studied planetary atmospheres and greenhouse effect",
            "Vladimir Koppen (1846-1940) - Developed the Koppen climate classification system"
        ],
        "important_events": [
            "1774 - Joseph Priestley discovered oxygen",
            "1783 - First hot air balloon flight (Montgolfier brothers)",
            "1985 - Discovery of ozone hole over Antarctica",
            "1997 - Kyoto Protocol to reduce greenhouse gas emissions",
            "2015 - Paris Agreement on climate change"
        ],
        "worked_examples": [
            "What are the two most abundant gases in the atmosphere? Nitrogen (78%) and Oxygen (21%).",
            "Which layer of the atmosphere contains the ozone layer? The Stratosphere (12-50 km).",
            "Why is the ozone layer important? It absorbs harmful UV radiation from the Sun, protecting life on Earth.",
            "What is the difference between weather and climate? Weather is short-term (day-to-day); climate is the long-term average (30+ years)."
        ],
        "exercises": [
            {"question": "What is the atmosphere? Name its two most abundant gases.", "answer": "The layer of gases surrounding Earth. Nitrogen (78%) and Oxygen (21%)."},
            {"question": "Name the five layers of the atmosphere in order.", "answer": "Troposphere, Stratosphere, Mesosphere, Thermosphere, Exosphere."},
            {"question": "Which layer is the lowest and where does weather occur?", "answer": "Troposphere (0-12 km). Weather occurs here."},
            {"question": "What is the ozone layer and where is it located?", "answer": "A layer of O3 in the stratosphere (20-30 km) that absorbs harmful UV radiation."},
            {"question": "What is air pressure? How does it change with altitude?", "answer": "The force exerted by air weight. It decreases with altitude."},
            {"question": "What is the greenhouse effect? Name some greenhouse gases.", "answer": "Process where gases trap heat. Gases: CO2, methane, water vapour, ozone."},
            {"question": "What is the difference between weather and climate?", "answer": "Weather is short-term (day-to-day); climate is long-term average (30+ years)."},
            {"question": "Name the three types of rainfall.", "answer": "Convectional, Orographic, Cyclonic."},
            {"question": "What is a monsoon? Where is it found?", "answer": "Seasonal wind system bringing heavy rainfall. Found in South and Southeast Asia."},
            {"question": "Why is carbon dioxide important despite being a pollutant?", "answer": "It is essential for photosynthesis and regulates Earth's temperature (greenhouse effect)."}
        ],
        "key_facts": [
            "The atmosphere extends up to about 10,000 km above Earth's surface.",
            "Nitrogen makes up 78% and Oxygen 21% of the atmosphere.",
            "The troposphere contains 75% of the atmosphere's mass and all weather phenomena.",
            "The ozone layer absorbs 97-99% of the Sun's harmful UV radiation.",
            "Air pressure at sea level is about 1013 millibars (1 atmosphere).",
            "The greenhouse effect keeps Earth about 33 degrees C warmer than it would be otherwise.",
            "CFCs (chlorofluorocarbons) are responsible for ozone layer depletion.",
            "Temperature decreases with altitude in the troposphere (about 1 degree C per 165 m)."
        ],
        "enriched_topics": [
            {
                "topic": "Layers of the Atmosphere",
                "sub_topic": "Characteristics of Each Layer",
                "detailed_content": "The atmosphere has five layers: (1) Troposphere (0-12 km) - weather occurs here, temperature decreases with height; (2) Stratosphere (12-50 km) - contains ozone layer, temperature increases with height, good for aircraft; (3) Mesosphere (50-80 km) - meteors burn up here, coldest layer; (4) Thermosphere (80-700 km) - very high temperatures, auroras occur here; (5) Exosphere (700-10,000 km) - outermost layer, merges with space. Each layer has unique characteristics important for life and technology.",
                "key_concepts": ["troposphere", "stratosphere", "mesosphere", "thermosphere", "exosphere", "ozone layer"],
                "formulas": [],
                "examples": [
                    "Troposphere: weather, clouds, rain",
                    "Stratosphere: ozone layer, jet aircraft",
                    "Mesosphere: meteors burn up"
                ],
                "experiment": "Draw a diagram of the five atmospheric layers with their heights and key features. Label the ozone layer in the stratosphere."
            }
        ]
    },
    {
        "id": 4,
        "title": "Hydrosphere and Water Cycle",
        "definitions": {
            "Hydrosphere": "All the water on Earth's surface, including oceans, seas, lakes, rivers, glaciers, and groundwater.",
            "Water Cycle": "The continuous movement of water on, above, and below the surface of the Earth.",
            "Evaporation": "The process by which water changes from liquid to gas (water vapour).",
            "Condensation": "The process by which water vapour changes back into liquid water, forming clouds.",
            "Precipitation": "Any form of water (rain, snow, hail, sleet) that falls from clouds to the ground.",
            "Infiltration": "The process by which water on the ground surface enters the soil.",
            "Runoff": "The flow of water over the Earth's surface into streams, rivers, and oceans.",
            "Transpiration": "The process by which plants release water vapour into the atmosphere.",
            "Ocean": "A vast body of salt water covering about 71% of the Earth's surface.",
            "Sea": "A smaller body of salt water, often partially enclosed by land.",
            "Current": "A continuous, directed movement of seawater.",
            "Tide": "The regular rise and fall of sea levels caused by the gravitational pull of the Moon and Sun.",
            "Wave": "A ridge or swell on the surface of a body of water.",
            "Freshwater": "Water with low salt concentration, found in rivers, lakes, and groundwater.",
            "Saltwater": "Water with high salt concentration, found in oceans and seas.",
            "Glacier": "A large, persistent body of ice formed from compacted snow.",
            "Groundwater": "Water found underground in the cracks and spaces in soil, sand, and rock.",
            "Aquifer": "An underground layer of water-bearing permeable rock or material.",
            "Watershed": "An area of land that drains all the streams and rainfall to a common outlet.",
            "Salinity": "The concentration of dissolved salts in water."
        },
        "key_concepts": {
            "water_distribution": "About 97% of Earth's water is saltwater (oceans); only 3% is freshwater, of which 2/3 is frozen in glaciers.",
            "water_cycle_stages": "Evaporation, Transpiration, Condensation, Precipitation, Infiltration, Runoff.",
            "ocean_currents": "Warm currents (Gulf Stream) and cold currents (Labrador Current) affect climate and weather patterns.",
            "tides_cause": "Tides are caused by the gravitational pull of the Moon (primary) and Sun (secondary) on Earth's oceans.",
            "spring_neap_tides": "Spring tides (higher) occur during full and new moon; Neap tides (lower) occur during quarter moons.",
            "types_of_waves": "Wind waves (caused by wind), Tsunamis (caused by underwater earthquakes), Swell (long-period waves).",
            "freshwater_sources": "Rivers, lakes, glaciers, groundwater. Only about 0.3% of Earth's water is easily accessible freshwater.",
            "ocean_basins": "Five oceans: Pacific (largest), Atlantic, Indian, Southern, Arctic (smallest).",
            "salinity_factors": "Evaporation increases salinity; precipitation and river inflow decrease it. Average ocean salinity is 35 parts per thousand.",
            "groundwater_importance": "Groundwater provides about 30% of the world's freshwater and is a major source for drinking and irrigation."
        },
        "notable_figures": [
            "Edmond Halley (1656-1742) - Studied the water cycle and ocean currents",
            "Pierre-Simon Laplace (1749-1827) - Developed the dynamic theory of tides",
            "Matthew Fontaine Maury (1806-1873) - Father of modern oceanography"
        ],
        "important_events": [
            "1600s - Edmond Halley demonstrates the water cycle",
            "1740s - Daniel Bernoulli develops the theory of tides",
            "1850s - Matthew Maury publishes 'The Physical Geography of the Sea'",
            "2004 - Indian Ocean tsunami (December 26) killed over 230,000 people"
        ],
        "worked_examples": [
            "What is the water cycle? The continuous movement of water on, above, and below the Earth's surface.",
            "What percentage of Earth's water is freshwater? About 3%, of which 2/3 is frozen in glaciers.",
            "What causes tides? The gravitational pull of the Moon (primary) and Sun (secondary) on Earth's oceans.",
            "What is the difference between spring and neap tides? Spring tides (higher) occur during full and new moon; Neap tides (lower) occur during quarter moons."
        ],
        "exercises": [
            {"question": "What is the hydrosphere?", "answer": "All the water on Earth's surface, including oceans, seas, lakes, rivers, glaciers, and groundwater."},
            {"question": "What is the water cycle? Name its main stages.", "answer": "The continuous movement of water on, above, and below the Earth's surface. Stages: Evaporation, Transpiration, Condensation, Precipitation, Infiltration, Runoff."},
            {"question": "What percentage of Earth's water is freshwater?", "answer": "About 3%, of which 2/3 is frozen in glaciers."},
            {"question": "What causes tides?", "answer": "The gravitational pull of the Moon (primary) and Sun (secondary) on Earth's oceans."},
            {"question": "What is the difference between spring and neap tides?", "answer": "Spring tides (higher) occur during full and new moon; Neap tides (lower) occur during quarter moons."},
            {"question": "Name the five oceans in order of size.", "answer": "Pacific (largest), Atlantic, Indian, Southern, Arctic (smallest)."},
            {"question": "What is salinity? What is the average ocean salinity?", "answer": "The concentration of dissolved salts in water. Average ocean salinity is 35 parts per thousand."},
            {"question": "What is groundwater? Why is it important?", "answer": "Water found underground in soil and rock. It provides about 30% of the world's freshwater."},
            {"question": "What causes ocean currents?", "answer": "Wind, temperature differences, salinity differences, and the Earth's rotation."},
            {"question": "What is a tsunami? What causes it?", "answer": "A series of ocean waves caused by underwater earthquakes, volcanic eruptions, or landslides."}
        ],
        "key_facts": [
            "Oceans cover about 71% of the Earth's surface.",
            "The Pacific Ocean is larger than all the land area on Earth combined.",
            "The average depth of the ocean is about 3,700 m.",
            "The Mariana Trench (10,994 m) is the deepest point in the ocean.",
            "Only about 0.3% of Earth's water is easily accessible freshwater.",
            "The Great Barrier Reef is the world's largest coral reef system.",
            "The Gulf Stream is a warm ocean current that affects the climate of Western Europe.",
            "The 2004 Indian Ocean tsunami was one of the deadliest natural disasters in history."
        ],
        "enriched_topics": [
            {
                "topic": "The Water Cycle and Its Importance",
                "sub_topic": "How Water Moves Through the Environment",
                "detailed_content": "The water cycle is essential for life on Earth: (1) Evaporation - water changes from liquid to vapour from oceans, lakes, and rivers; (2) Transpiration - plants release water vapour; (3) Condensation - water vapour cools and forms clouds; (4) Precipitation - water falls as rain, snow, or hail; (5) Infiltration - water soaks into the ground; (6) Runoff - water flows over the surface into streams and rivers. The water cycle distributes fresh water across the planet, supports plant and animal life, and shapes the landscape through erosion and deposition.",
                "key_concepts": ["evaporation", "transpiration", "condensation", "precipitation", "infiltration", "runoff"],
                "formulas": [],
                "examples": [
                    "Evaporation: water from oceans forms clouds",
                    "Transpiration: plants release water vapour",
                    "Precipitation: rain, snow, hail falling to Earth"
                ],
                "experiment": "Create a model of the water cycle using a plastic bag, water, and a sunny window. Observe evaporation, condensation, and precipitation."
            }
        ]
    },
    {
        "id": 5,
        "title": "Climate and Vegetation",
        "definitions": {
            "Climate": "The average weather conditions of a place over a long period (30+ years).",
            "Weather": "The state of the atmosphere at a particular place and time.",
            "Temperature": "The degree of hotness or coldness of the air. Measured in degrees C or F.",
            "Precipitation": "Any form of water (rain, snow, hail, sleet) that falls from clouds to the ground.",
            "Humidity": "The amount of water vapour in the air.",
            "Vegetation": "The plants that grow in a particular region or period.",
            "Biome": "A large naturally occurring community of flora and fauna occupying a major habitat.",
            "Tropical Rainforest": "A dense forest in a tropical area with high rainfall and biodiversity.",
            "Desert": "A barren area of landscape with little precipitation and sparse vegetation.",
            "Tundra": "A cold, treeless region in the far north with permafrost.",
            "Grassland": "An area where the vegetation is dominated by grasses.",
            "Equatorial Climate": "Hot and wet throughout the year, found near the Equator.",
            "Desert Climate": "Very hot and dry, found in subtropical regions.",
            "Mediterranean Climate": "Hot dry summers and mild wet winters, found around the Mediterranean Sea.",
            "Monsoon Climate": "Characterized by seasonal winds and heavy rainfall, found in South and Southeast Asia.",
            "Temperate Climate": "Moderate climate with distinct seasons, found in mid-latitudes.",
            "Polar Climate": "Very cold climate found near the poles.",
            "Adaptation": "The process by which plants and animals become suited to their environment.",
            "Deforestation": "The clearing of forests for agriculture, logging, or development.",
            "Biodiversity": "The variety of life on Earth, including plants, animals, and microorganisms."
        },
        "key_concepts": {
            "climate_factors": "Latitude, altitude, distance from sea, ocean currents, and relief affect climate.",
            "climate_zones": "Tropical (hot), Dry (arid), Temperate (moderate), Continental (cold), Polar (very cold).",
            "koppen_classification": "The Koppen climate classification divides Earth into 5 main climate groups (A-E) based on temperature and precipitation.",
            "tropical_rainforest": "Found near the Equator. Hot and wet year-round. High biodiversity. Example: Amazon, Congo Basin.",
            "desert_vegetation": "Plants are adapted to conserve water (cacti, succulents). Example: Sahara, Thar Desert.",
            "tundra_vegetation": "Low-growing plants, mosses, lichens. Permafrost prevents tree growth. Example: Arctic, Antarctica.",
            "grassland_types": "Tropical (savanna) and Temperate (prairies, steppes). Dominated by grasses with few trees.",
            "monsoon_climate": "Characterized by seasonal reversal of winds. Heavy rainfall in summer, dry in winter. Found in India, Southeast Asia.",
            "climate_change_impact": "Global warming is causing shifts in climate zones, affecting vegetation and wildlife.",
            "vegetation_adaptation": "Plants adapt to their environment: thick bark in deserts, broad leaves in rainforests, needle leaves in coniferous forests."
        },
        "notable_figures": [
            "Vladimir Koppen (1846-1940) - Developed the Koppen climate classification system",
            "Alexander von Humboldt (1769-1859) - Pioneer of biogeography and physical geography",
            "Alfred Wegener (1880-1930) - Proposed continental drift, studied climate zones"
        ],
        "important_events": [
            "1817 - Alexander von Humboldt published climate maps",
            "1924 - Koppen climate classification system published",
            "1988 - IPCC (Intergovernmental Panel on Climate Change) established",
            "2015 - Paris Agreement on climate change"
        ],
        "worked_examples": [
            "What is the difference between weather and climate? Weather is short-term (day-to-day); climate is the long-term average (30+ years).",
            "What are the main factors that affect climate? Latitude, altitude, distance from sea, ocean currents, and relief.",
            "What is a biome? A large naturally occurring community of flora and fauna occupying a major habitat.",
            "Why do desert plants have thick bark and small leaves? To conserve water in arid conditions."
        ],
        "exercises": [
            {"question": "What is the difference between weather and climate?", "answer": "Weather is short-term (day-to-day); climate is long-term average (30+ years)."},
            {"question": "Name the main factors that affect climate.", "answer": "Latitude, altitude, distance from sea, ocean currents, and relief."},
            {"question": "What is a biome? Give two examples.", "answer": "A large community of flora and fauna. Examples: Tropical rainforest, Desert, Tundra."},
            {"question": "What are the characteristics of a tropical rainforest?", "answer": "Hot and wet year-round, high biodiversity, dense vegetation. Example: Amazon, Congo Basin."},
            {"question": "How are desert plants adapted to their environment?", "answer": "Thick bark, small leaves, deep roots to conserve water."},
            {"question": "What is the Koppen climate classification?", "answer": "A system that divides Earth into 5 main climate groups (A-E) based on temperature and precipitation."},
            {"question": "What is a monsoon climate? Where is it found?", "answer": "Characterized by seasonal winds and heavy rainfall. Found in South and Southeast Asia."},
            {"question": "What is deforestation? What are its effects?", "answer": "Clearing of forests. Effects: loss of biodiversity, soil erosion, climate change."},
            {"question": "What is biodiversity? Why is it important?", "answer": "The variety of life on Earth. It supports ecosystems, food chains, medicine, and economic activities."},
            {"question": "How is climate change affecting vegetation?", "answer": "Shifting climate zones, changing growing seasons, threatening species adapted to specific climates."}
        ],
        "key_facts": [
            "The Equator receives the most sunlight and is the hottest region.",
            "The Amazon rainforest is the largest tropical rainforest in the world.",
            "The Sahara is the largest hot desert in the world (9.2 million km2).",
            "Tundra covers about 20% of the Earth's land surface.",
            "The Koppen climate classification is the most widely used system.",
            "Deforestation causes about 10% of global greenhouse gas emissions.",
            "The Amazon rainforest produces about 20% of the world's oxygen.",
            "Climate zones shift about 50-100 km per decade due to global warming."
        ],
        "enriched_topics": [
            {
                "topic": "Tropical Rainforests: Lungs of the Earth",
                "sub_topic": "Biodiversity Hotspots and Their Importance",
                "detailed_content": "Tropical rainforests are the most biodiverse terrestrial ecosystems: (1) They cover only 6% of Earth's land but contain more than 50% of all plant and animal species; (2) The Amazon rainforest is the largest, covering 5.5 million km2; (3) They produce about 20% of the world's oxygen; (4) They regulate global climate by absorbing CO2; (5) They are home to indigenous peoples and provide medicines (25% of modern drugs come from rainforest plants); (6) Deforestation threatens this ecosystem - about 13 million hectares are lost each year. Conservation is critical for global climate regulation and biodiversity.",
                "key_concepts": ["rainforest", "biodiversity", "oxygen", "deforestation", "conservation", "Amazon"],
                "formulas": [],
                "examples": [
                    "Amazon rainforest - largest tropical rainforest, 5.5 million km2",
                    "Congo Basin - second largest rainforest in Africa",
                    "Southeast Asian rainforests - home to orangutans, tigers"
                ],
                "experiment": "Research the effects of deforestation on tropical rainforests. Create a poster showing the importance of rainforests and ways to protect them."
            }
        ]
    },    {
        "id": 6,
        "title": "Industries and Economic Geography",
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
            "Outsourcing": "Contracting work to an external party, often in another country.",
            "Special Economic Zone": "A designated area with economic laws different from the rest of the country to attract investment.",
            "Tertiary Sector": "The service sector of the economy (e.g., banking, education, healthcare).",
            "Secondary Sector": "The manufacturing and construction sector of the economy.",
            "Primary Sector": "The sector that extracts or harvests natural resources (e.g., agriculture, mining).",
            "Industrial Pollution": "Pollution caused by industrial activities (air, water, soil, noise).",
            "Value Addition": "The process of increasing the worth of a product through processing or manufacturing.",
            "Cottage Industry": "A small-scale industry run from homes, often using traditional skills.",
            "Public Sector Industry": "Industries owned and operated by the government."
        },
        "key_concepts": {
            "industrial_factors": "Factors affecting industry location: raw materials, labour, power, market, transport, capital, government policy.",
            "types_of_industries_by_size": "Small-scale (cottage, handicraft), Large-scale (steel, automobile).",
            "types_of_industries_by_raw_material": "Agro-based (textile, sugar), Mineral-based (iron and steel, cement), Marine-based (fish oil), Forest-based (paper).",
            "iron_and_steel": "The backbone of modern industry. Requires iron ore, coal, limestone. Major centres: Jamshedpur, Bhilai, Rourkela.",
            "information_technology": "Fastest growing industry. Includes software, hardware, telecommunications. Major centres: Bangalore, Hyderabad, Pune.",
            "industrial_pollution": "Industries cause air, water, and soil pollution. Need proper waste management and pollution control.",
            "industrial_disasters": "Bhopal Gas Tragedy (1984) - methyl isocyanate gas leak killed thousands.",
            "globalization_effects": "Increased trade, foreign investment, job creation, but also cultural homogenization and inequality.",
            "industrial_regions_india": "Mumbai-Pune, Hooghly (Kolkata), Bangalore-Chennai, Ahmedabad-Baroda, Delhi-Meerut.",
            "make_in_india": "Launched in 2014 to promote manufacturing and investment in India."
        },
        "notable_figures": [
            "James Watt (1736-1819) - Improved the steam engine, sparked the Industrial Revolution",
            "Henry Ford (1863-1947) - Pioneered mass production and assembly line",
            "Jamsetji Tata (1839-1904) - Father of Indian industry, founded TISCO",
            "Dhirubhai Ambani (1932-2002) - Founded Reliance Industries, transformed Indian textiles and petrochemicals"
        ],
        "important_events": [
            "1760s - Industrial Revolution began in Britain",
            "1907 - TISCO (Tata Iron and Steel Company) established at Jamshedpur",
            "1984 - Bhopal Gas Tragedy (worst industrial disaster)",
            "1991 - India's economic liberalization opened industries to foreign investment",
            "2014 - Make in India initiative launched"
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
            {"question": "Name two major industrial regions in India.", "answer": "Mumbai-Pune region, Hooghly region (Kolkata), Bangalore-Chennai region."},
            {"question": "What is a sunrise industry? Give an example.", "answer": "A new, rapidly growing industry. Example: IT, biotechnology."},
            {"question": "What is the Make in India initiative?", "answer": "Launched in 2014 to promote manufacturing and investment in India."}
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
                "examples": [
                    "Sugar mills near sugarcane fields",
                    "Steel plants near iron ore and coal",
                    "IT companies in Bangalore (skilled labour, infrastructure)"
                ],
                "experiment": "Research why the iron and steel industry is located in Jamshedpur, Bhilai, and Rourkela. Identify the raw materials, power, and transport factors."
            }
        ]
    },
    {
        "id": 7,
        "title": "Population and Settlement",
        "definitions": {
            "Population": "The number of people living in a particular area at a given time.",
            "Population Distribution": "The way people are spread across a given area.",
            "Population Density": "The number of people per unit area (usually per square kilometre).",
            "Population Growth": "The change in the number of people living in a particular area over time.",
            "Birth Rate": "The number of live births per 1,000 people in a year.",
            "Death Rate": "The number of deaths per 1,000 people in a year.",
            "Natural Growth Rate": "The difference between birth rate and death rate.",
            "Migration": "The movement of people from one place to another.",
            "Immigration": "Migration into a country or area.",
            "Emigration": "Migration out of a country or area.",
            "Urbanization": "The increase in the proportion of people living in urban areas.",
            "Metropolis": "A very large and important city.",
            "Megalopolis": "A very large, heavily populated city or urban complex.",
            "Rural Settlement": "A community located in the countryside, typically engaged in agriculture.",
            "Urban Settlement": "A community located in a city or town, engaged in non-agricultural activities.",
            "Census": "An official count or survey of a population, typically recording various details.",
            "Demography": "The statistical study of human populations.",
            "Life Expectancy": "The average number of years a person is expected to live.",
            "Literacy Rate": "The percentage of people who can read and write in a given population.",
            "Dependency Ratio": "The ratio of dependents (children and elderly) to the working-age population."
        },
        "key_concepts": {
            "population_factors": "Physical (climate, water, land, soil), Economic (jobs, resources), Social (education, healthcare) factors affect population distribution.",
            "population_growth_rate": "India's population growth rate is about 1.0% per year (2023). World population is about 8 billion (2023).",
            "demographic_transition": "The transition from high birth and death rates to low birth and death rates as a country develops.",
            "urbanization_trends": "About 55% of the world's population lives in urban areas (2023). India is about 35% urban.",
            "population_pyramid": "A graphical representation of the age and sex distribution of a population.",
            "overpopulation": "When the number of people exceeds the carrying capacity of the environment.",
            "underpopulation": "When there are not enough people to fully utilize available resources.",
            "migration_causes": "Push factors (unemployment, poverty, conflict) and Pull factors (jobs, better living conditions, education).",
            "india_population": "India is the most populous country in the world (1.4+ billion, 2023), surpassing China.",
            "population_control": "Methods include family planning, education, women's empowerment, and economic development."
        },
        "notable_figures": [
            "Thomas Malthus (1766-1834) - Proposed the theory that population grows faster than food supply",
            "Amartya Sen (b. 1933) - Nobel laureate, studied famine and population",
            "Ansari, Najma Heptulla - Indian politician and demographer"
        ],
        "important_events": [
            "1798 - Thomas Malthus publishes 'An Essay on the Principle of Population'",
            "1952 - India becomes the first country to launch a national family planning program",
            "2011 - India's last census records 1.21 billion population",
            "2023 - India surpasses China as the world's most populous country"
        ],
        "worked_examples": [
            "What is population density? The number of people per unit area (usually per square kilometre).",
            "What is the difference between immigration and emigration? Immigration is migration into a country; emigration is migration out of a country.",
            "What is urbanization? The increase in the proportion of people living in urban areas.",
            "What is the natural growth rate? The difference between birth rate and death rate."
        ],
        "exercises": [
            {"question": "What is population density? How is it calculated?", "answer": "The number of people per unit area. Calculated by dividing population by area."},
            {"question": "What is the difference between immigration and emigration?", "answer": "Immigration is migration into a country; emigration is migration out of a country."},
            {"question": "What is urbanization? What are its causes?", "answer": "The increase in the proportion of people living in urban areas. Causes: jobs, education, healthcare, better living conditions."},
            {"question": "What is the natural growth rate?", "answer": "The difference between birth rate and death rate."},
            {"question": "What are push and pull factors of migration?", "answer": "Push factors: unemployment, poverty, conflict. Pull factors: jobs, better living conditions, education."},
            {"question": "Which is the most populous country in the world?", "answer": "India (1.4+ billion, 2023), surpassing China."},
            {"question": "What is a population pyramid?", "answer": "A graphical representation of the age and sex distribution of a population."},
            {"question": "What is overpopulation? What are its effects?", "answer": "When the number of people exceeds the carrying capacity of the environment. Effects: resource depletion, pollution, unemployment."},
            {"question": "What is demography?", "answer": "The statistical study of human populations."},
            {"question": "What is the literacy rate? Why is it important?", "answer": "The percentage of people who can read and write. It indicates the educational development of a population."}
        ],
        "key_facts": [
            "The world population reached 8 billion in 2023.",
            "India is the most populous country in the world (1.4+ billion, 2023).",
            "About 55% of the world's population lives in urban areas.",
            "Japan has one of the highest life expectancies in the world (84 years).",
            "Niger has one of the highest population growth rates in the world (3.8% per year).",
            "Monaco has the highest population density in the world (over 26,000 per km2).",
            "India's literacy rate is about 74% (2011 census).",
            "About 65% of India's population is in the working age (15-64 years)."
        ],
        "enriched_topics": [
            {
                "topic": "Population Growth and Its Impact",
                "sub_topic": "Challenges and Opportunities",
                "detailed_content": "Population growth has both positive and negative impacts: (1) Positive - larger workforce, bigger market, economic growth; (2) Negative - resource depletion, environmental degradation, unemployment, pressure on infrastructure. The demographic transition model shows how populations change as countries develop: Stage 1 (high birth and death rates), Stage 2 (death rates fall, population grows), Stage 3 (birth rates fall, growth slows), Stage 4 (low birth and death rates, stable population). India is in Stage 3, with a growing but slowing population. Managing population growth through education, family planning, and economic development is crucial for sustainable development.",
                "key_concepts": ["population growth", "demographic transition", "urbanization", "migration", "carrying capacity", "sustainable development"],
                "formulas": [],
                "examples": [
                    "Stage 1: Pre-industrial societies (high birth and death rates)",
                    "Stage 2: Developing countries (death rates fall, population grows)",
                    "Stage 4: Developed countries (low birth and death rates, stable population)"
                ],
                "experiment": "Research the population growth of your country over the last 50 years. Create a graph showing the trend and identify the factors that influenced it."
            }
        ]
    },
    {
        "id": 8,
        "title": "Study of Continents: Africa and Australia",
        "definitions": {
            "Continent": "A large continuous mass of land. There are seven continents on Earth.",
            "Africa": "The second largest continent, located mostly in the Eastern and Southern Hemispheres.",
            "Australia": "The smallest continent, also a country, located in the Southern and Eastern Hemispheres.",
            "Sahara": "The largest hot desert in the world, in northern Africa.",
            "Sahel": "The semi-arid region south of the Sahara, a transition zone between desert and savanna.",
            "Congo Basin": "The drainage basin of the Congo River, home to the second-largest rainforest in the world.",
            "Nile": "The longest river in the world (6,650 km), flowing through northeastern Africa.",
            "Congo River": "The second longest river in Africa and the deepest river in the world.",
            "Niger River": "The principal river of West Africa.",
            "Zambezi River": "The fourth longest river in Africa, famous for Victoria Falls.",
            "Great Rift Valley": "A continuous series of faults extending from the Middle East to Mozambique.",
            "Kilimanjaro": "The highest mountain in Africa (5,895 m), a dormant volcano in Tanzania.",
            "Atlas Mountains": "A mountain range in northern Africa, extending through Morocco, Algeria, and Tunisia.",
            "Outback": "The vast, remote interior of Australia.",
            "Great Dividing Range": "A mountain range in eastern Australia.",
            "Great Barrier Reef": "The world's largest coral reef system, off the coast of Australia.",
            "Uluru": "A large sandstone rock formation in central Australia, sacred to Indigenous Australians.",
            "Savanna": "A tropical grassland with scattered trees, found in Africa and Australia.",
            "Marsupial": "A mammal that carries and nurses its young in a pouch (e.g., kangaroo, koala).",
            "Monotreme": "An egg-laying mammal (e.g., platypus, echidna)."
        },
        "key_concepts": {
            "africa_location": "Bounded by Mediterranean Sea (N), Red Sea (NE), Indian Ocean (E, SE), Atlantic Ocean (W, SW). Area: 30.37 million km2.",
            "australia_location": "Bounded by Indian Ocean (W, S) and Pacific Ocean (E, N). Area: 8.6 million km2.",
            "africa_relief": "High plateau continent. Major features: Sahara, Great Rift Valley, Kilimanjaro, Atlas Mountains, Congo Basin.",
            "australia_relief": "Low, flat continent. Major features: Great Dividing Range (east), Outback (interior), Great Barrier Reef (northeast).",
            "africa_climate": "Tropical (equator), Desert (Sahara, Kalahari), Mediterranean (north and south coasts), Savanna (central).",
            "australia_climate": "Desert (interior), Tropical (north), Temperate (south and east), Mediterranean (southwest).",
            "africa_vegetation": "Rainforest (Congo), Savanna (large areas), Desert (Sahara), Mediterranean (coasts).",
            "australia_vegetation": "Desert (Outback), Savanna (north), Eucalyptus forests, Tropical rainforest (northeast).",
            "africa_economy": "Agriculture, mining (gold, diamond, copper), oil, tourism. Many developing countries.",
            "australia_economy": "Highly developed. Mining (iron ore, coal, gold), agriculture (wool, wheat), services, tourism."
        },
        "notable_figures": [
            "David Livingstone (1813-1873) - Scottish explorer of Africa",
            "Henry Morton Stanley (1841-1904) - Explored the Congo River",
            "Matthias Schleiden (1804-1881) - Contributed to understanding of Australian flora",
            "Edmund Kennedy (1818-1848) - Australian explorer"
        ],
        "important_events": [
            "1870s - David Livingstone's explorations of Africa",
            "1877 - Henry Morton Stanley circumnavigates the Congo",
            "1770 - Captain James Cook claims the east coast of Australia for Britain",
            "1901 - Commonwealth of Australia is formed",
            "1960 - Year of Africa (17 African nations gain independence)",
            "2019 - Great Barrier Reef experiences mass coral bleaching"
        ],
        "worked_examples": [
            "What are the two continents in the Eastern Hemisphere? Africa and Australia (also Asia, Europe).",
            "What is the longest river in the world? The Nile (6,650 km) in Africa.",
            "What is the Outback? The vast, remote interior of Australia.",
            "What is a marsupial? A mammal that carries and nurses its young in a pouch (e.g., kangaroo, koala)."
        ],
        "exercises": [
            {"question": "What is the largest hot desert in the world? Where is it?", "answer": "The Sahara Desert, in northern Africa."},
            {"question": "What is the longest river in the world? Where is it?", "answer": "The Nile (6,650 km), in northeastern Africa."},
            {"question": "What is the Great Rift Valley? Where is it?", "answer": "A continuous series of faults extending from the Middle East to Mozambique, in eastern Africa."},
            {"question": "What is the highest mountain in Africa?", "answer": "Mount Kilimanjaro (5,895 m), a dormant volcano in Tanzania."},
            {"question": "What is the Outback?", "answer": "The vast, remote interior of Australia."},
            {"question": "What is the Great Barrier Reef? Where is it?", "answer": "The world's largest coral reef system, off the coast of Australia."},
            {"question": "What is a marsupial? Give two examples.", "answer": "A mammal that carries and nurses its young in a pouch. Examples: kangaroo, koala."},
            {"question": "What is a monotreme? Give an example.", "answer": "An egg-laying mammal. Example: platypus, echidna."},
            {"question": "What is the Great Dividing Range? Where is it?", "answer": "A mountain range in eastern Australia."},
            {"question": "What is Uluru? Why is it important?", "answer": "A large sandstone rock formation in central Australia, sacred to Indigenous Australians."}
        ],
        "key_facts": [
            "Africa is the second largest continent (30.37 million km2).",
            "Australia is the smallest continent (8.6 million km2) and the only continent that is also a country.",
            "The Sahara Desert is about the size of the United States (9.2 million km2).",
            "The Nile River flows through 11 countries in Africa.",
            "The Great Barrier Reef is visible from space and is home to 1,500 species of fish.",
            "Australia has the most venomous snakes in the world.",
            "Kangaroos cannot walk backwards (their large tail prevents it).",
            "About 80% of Australia's plants, mammals, and reptiles are found nowhere else in the world."
        ],
        "enriched_topics": [
            {
                "topic": "The Great Barrier Reef",
                "sub_topic": "World's Largest Coral Reef Ecosystem",
                "detailed_content": "The Great Barrier Reef is the world's largest coral reef system: (1) It stretches over 2,300 km along the northeast coast of Australia; (2) It is composed of nearly 3,000 individual reefs and 900 islands; (3) It is home to 1,500 species of fish, 400 types of coral, and countless other marine species; (4) It is visible from space; (5) It is a UNESCO World Heritage Site; (6) It faces threats from climate change (coral bleaching), pollution, and overfishing. Conservation efforts are critical to protect this unique ecosystem, which supports tourism, fishing, and scientific research worth billions of dollars annually.",
                "key_concepts": ["coral reef", "biodiversity", "marine life", "conservation", "climate change", "UNESCO"],
                "formulas": [],
                "examples": [
                    "2,300 km long, 340,000 km2 area",
                    "Home to 1,500 species of fish and 400 types of coral",
                    "Threats: coral bleaching, pollution, overfishing"
                ],
                "experiment": "Research the effects of climate change on the Great Barrier Reef. Create a poster showing the importance of coral reefs and ways to protect them."
            }
        ]
    }
]

# ============================================================
# BUILD JSON
# ============================================================

metadata = {
    "board": "ICSE",
    "class": 8,
    "subject": "Geography",
    "textbook": "ICSE Geography - 8 (Voyage / Ratna Sagar)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(CHAPTERS),
    "description": "Exhaustive chapter-level content with definitions, key concepts, examples, exercises, and enriched topics for ICSE Class 8 Geography RAG system",
    "enriched_topics_added": sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS),
    "enrichment_date": "2026-12-03"
}

merged_json = {"metadata": metadata, "chapters": CHAPTERS}

json_path = OUT / "icse_class8_geography_complete.json"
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

    for nf in ch.get("notable_figures", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Notable Figure",
            "detailed_content": nf, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})

    for ev in ch.get("important_events", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Important Event",
            "detailed_content": ev, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})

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

rag_csv_path = OUT / "icse_class8_geography_rag.csv"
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

enrich_csv_path = OUT / "icse_class8_geography_enriched_rag.csv"
with open(enrich_csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rag_headers)
    writer.writeheader()
    writer.writerows(enrich_rows)
print(f"Created: {enrich_csv_path} ({len(enrich_rows)} rows)")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "="*60)
print(" CLASS 8 GEOGRAPHY DATASET BUILT")
print("="*60)
print(f" Total chapters: {len(CHAPTERS)}")
print(f" Total enriched topics: {metadata['enriched_topics_added']}")
print(f" RAG rows: {len(rag_rows)}")
print(f" Enriched rows: {len(enrich_rows)}")
print("\n Files created in class8/geography/ folder:")
for fn in ["icse_class8_geography_complete.json", "icse_class8_geography_rag.csv", "icse_class8_geography_enriched_rag.csv"]:
    p = OUT / fn
    size = p.stat().st_size
    print(f"   - {fn}  ({size:,} bytes)")
print()
