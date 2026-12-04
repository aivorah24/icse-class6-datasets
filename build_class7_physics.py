#!/usr/bin/env python3
"""
Build ICSE Class 7 Physics dataset in the same format as Class 6.
Generates:
  - class7/physics/icse_class7_physics_complete.json
  - class7/physics/icse_class7_physics_rag.csv
  - class7/physics/icse_class7_physics_enriched_rag.csv
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class7/physics")
OUT.mkdir(parents=True, exist_ok=True)

# ============================================================
# CHAPTER DATA — ICSE Class 7 Physics (Concise Physics - Selina)
# ============================================================

CHAPTERS = [
    {
        "id": 1,
        "title": "Physical Quantities and Measurement",
        "definitions": {
            "Physical quantity": "A property of a phenomenon, body, or substance that can be quantified by measurement (e.g., length, mass, time, temperature).",
            "Measurement": "The process of comparing an unknown quantity with a known standard quantity (unit).",
            "Unit": "A standard quantity used for measurement (e.g., metre, kilogram, second).",
            "Volume": "The amount of three-dimensional space occupied by a substance or enclosed by a surface. SI unit: m³.",
            "Area": "The extent of a two-dimensional surface. SI unit: m².",
            "Density": "Mass per unit volume of a substance. Density = Mass/Volume. SI unit: kg/m³.",
            "Speed": "Distance travelled per unit time. Speed = Distance/Time. SI unit: m/s.",
            "SI unit": "International System of Units — the modern standard system of measurement."
        },
        "key_concepts": {
            "fundamental_quantities": "Seven fundamental quantities: length (m), mass (kg), time (s), temperature (K), electric current (A), amount of substance (mol), luminous intensity (cd).",
            "derived_quantities": "Quantities derived from fundamental ones: area (m²), volume (m³), speed (m/s), density (kg/m³), force (N).",
            "volume_solid": "Volume of regular solid = length × breadth × height. SI unit m³; CGS unit cm³.",
            "volume_liquid": "Measured using measuring cylinder. 1 litre = 1000 cm³ = 1000 mL.",
            "density_formula": "Density (ρ) = Mass (m) / Volume (V). Units: kg/m³ (SI) or g/cm³ (CGS).",
            "density_water": "Density of water = 1000 kg/m³ = 1 g/cm³ at 4°C.",
            "speed_calculation": "Speed = Distance / Time. Average speed = Total distance / Total time.",
            "area_regular": "Area of rectangle = l × b; Area of square = side²; Area of triangle = ½ × base × height."
        },
        "notable_figures": [
            "Gabriel Daniel Fahrenheit (1686-1736) — developed mercury thermometer and Fahrenheit scale",
            "Anders Celsius (1701-1744) — proposed Celsius temperature scale",
            "Lord Kelvin (1824-1907) — absolute temperature scale (Kelvin)"
        ],
        "important_events": [
            "1960 — SI system of units officially adopted at the General Conference on Weights and Measures",
            "Fahrenheit introduced mercury thermometer (1714)",
            "Celsius scale proposed (1742)"
        ],
        "worked_examples": [
            {"topic": "Volume of a solid", "question": "A wooden block has length 10 cm, breadth 5 cm, and height 2 cm. Find its volume.", "answer": "Volume = l × b × h = 10 × 5 × 2 = 100 cm³."},
            {"topic": "Density calculation", "question": "A body has mass 200 g and volume 50 cm³. Find its density.", "answer": "Density = Mass/Volume = 200/50 = 4 g/cm³."},
            {"topic": "Speed calculation", "question": "A car travels 300 m in 20 s. Find its speed.", "answer": "Speed = Distance/Time = 300/20 = 15 m/s."},
            {"topic": "Volume by displacement", "question": "A stone is immersed in 50 mL of water. The level rises to 75 mL. Find the volume of the stone.", "answer": "Volume of stone = 75 - 50 = 25 mL = 25 cm³."}
        ],
        "exercises": [
            {"question": "What is a physical quantity? Give five examples.", "answer": "A physical quantity is a property that can be measured. Examples: length, mass, time, temperature, speed."},
            {"question": "Define the SI unit of volume.", "answer": "The SI unit of volume is cubic metre (m³)."},
            {"question": "How do you find the volume of an irregular solid?", "answer": "By the method of displacement of water using a measuring cylinder."},
            {"question": "What is density? Write its SI unit.", "answer": "Density is mass per unit volume. SI unit: kg/m³."},
            {"question": "A body has density 2 g/cm³ and volume 10 cm³. Find its mass.", "answer": "Mass = Density × Volume = 2 × 10 = 20 g."},
            {"question": "Define speed. Write its formula and SI unit.", "answer": "Speed is distance travelled per unit time. Formula: Speed = Distance/Time. SI unit: m/s."},
            {"question": "Convert 72 km/h to m/s.", "answer": "72 km/h = 72 × (5/18) = 20 m/s."},
            {"question": "What is the relationship between density of water in SI and CGS units?", "answer": "Density of water = 1000 kg/m³ = 1 g/cm³."}
        ],
        "key_facts": [
            "SI unit of length is metre (m), mass is kilogram (kg), time is second (s).",
            "1 m³ = 1,000,000 cm³ = 1000 litres.",
            "Density of a substance determines whether it floats or sinks in water.",
            "Objects with density less than water float; objects with density greater than water sink.",
            "Speed of light in vacuum = 3 × 10⁸ m/s.",
            "The volume of an irregular solid is found by water displacement method.",
            "1 litre = 1000 mL = 1000 cm³."
        ],
        "enriched_topics": [
            {
                "topic": "Measurement of Volume",
                "sub_topic": "Methods for Regular and Irregular Solids",
                "detailed_content": "The volume of a regular solid (cube, cuboid) is calculated using the formula length × breadth × height. For irregular solids (stone, key), the volume is found by the water displacement method: immerse the solid in a measuring cylinder containing water and note the rise in water level. The rise equals the volume of the solid. For liquids, volume is measured directly using a measuring cylinder, beaker, or pipette.",
                "key_concepts": ["volume", "displacement method", "measuring cylinder", "regular solid", "irregular solid"],
                "formulas": ["V = l × b × h (regular solid)", "V = rise in water level (irregular solid)"],
                "examples": ["Volume of cube with side 3 cm = 27 cm³", "Stone raises water level from 50 mL to 75 mL → volume = 25 cm³"],
                "experiment": "Take a measuring cylinder with 50 mL water. Immerse a stone tied with thread. Note new level (e.g., 75 mL). Volume of stone = 75 - 50 = 25 mL."
            },
            {
                "topic": "Density and Floatation",
                "sub_topic": "Why Objects Float or Sink",
                "detailed_content": "Density determines whether an object floats or sinks in a fluid. If the density of an object is less than the density of the fluid, it floats. If greater, it sinks. Ice floats on water because ice (0.92 g/cm³) is less dense than water (1 g/cm³). Ships made of steel float because their overall density (including air spaces) is less than water. This principle is Archimedes' principle.",
                "key_concepts": ["density", "floatation", "Archimedes' principle", "relative density"],
                "formulas": ["Density = Mass/Volume", "Relative density = Density of substance / Density of water"],
                "examples": ["Ice (0.92 g/cm³) floats on water", "Iron (7.8 g/cm³) sinks in water", "Wood (0.6 g/cm³) floats on water"],
                "experiment": "Place a wooden block and an iron nail in water. Wood floats, iron sinks. Measure their densities to confirm."
            }
        ]
    },
    {
        "id": 2,
        "title": "Motion (Force and Pressure)",
        "definitions": {
            "Motion": "A body is in motion when it changes its position with respect to time and its surroundings.",
            "Rest": "A body is at rest when it does not change its position with respect to time and its surroundings.",
            "Force": "A push or pull acting on a body that can change its state of motion or shape. SI unit: Newton (N).",
            "Pressure": "Force acting per unit area. Pressure = Force/Area. SI unit: Pascal (Pa) = N/m².",
            "Speed": "Distance travelled per unit time. Uniform speed = constant speed.",
            "Velocity": "Speed in a given direction. Velocity = Displacement/Time.",
            "Acceleration": "Rate of change of velocity. Acceleration = (Final velocity - Initial velocity)/Time.",
            "Uniform motion": "Motion in which a body covers equal distances in equal intervals of time.",
            "Non-uniform motion": "Motion in which a body covers unequal distances in equal intervals of time.",
            "Weight": "The force with which Earth attracts a body towards its centre. Weight = mass × gravity (W = mg).",
            "Friction": "The force that opposes the relative motion between two surfaces in contact."
        },
        "key_concepts": {
            "types_of_motion": "Types: (1) Translatory motion (linear, random), (2) Rotatory motion (spinning), (3) Oscillatory motion (to and fro), (4) Periodic motion (repeats at intervals).",
            "uniform_motion": "In uniform motion, speed is constant. Distance-time graph is a straight line.",
            "non_uniform_motion": "In non-uniform motion, speed changes. Distance-time graph is a curve.",
            "force_effects": "Force can: (1) Move a stationary body, (2) Stop a moving body, (3) Change speed, (4) Change direction, (5) Change shape.",
            "contact_forces": "Forces requiring contact: friction, muscular force, normal force.",
            "non_contact_forces": "Forces acting without contact: gravity, magnetic force, electrostatic force.",
            "pressure_formula": "Pressure = Force / Area. Smaller area → greater pressure (e.g., sharp knife).",
            "atmospheric_pressure": "The pressure exerted by the atmosphere on all objects. At sea level ≈ 101,325 Pa.",
            "gravitational_force": "The force of attraction between any two masses. Earth's gravity g = 9.8 m/s².",
            "weight_mass_difference": "Mass is amount of matter (constant); weight is gravitational force (varies with gravity). Mass in kg, weight in N."
        },
        "notable_figures": [
            "Isaac Newton (1643-1727) — Laws of motion, universal gravitation",
            "Galileo Galilei (1564-1642) — studied motion and falling bodies",
            "Blaise Pascal (1623-1662) — atmospheric pressure, Pascal's law"
        ],
        "important_events": [
            "Newton's three laws of motion published in Principia (1687)",
            "Galileo's experiments on inclined planes (1590s)",
            "Torricelli invented the barometer (1643)"
        ],
        "worked_examples": [
            {"topic": "Speed calculation", "question": "A train travels 240 km in 4 hours. Find its speed.", "answer": "Speed = Distance/Time = 240/4 = 60 km/h."},
            {"topic": "Force and acceleration", "question": "A force of 10 N acts on a body of mass 2 kg. Find the acceleration.", "answer": "F = ma → a = F/m = 10/2 = 5 m/s²."},
            {"topic": "Pressure calculation", "question": "A force of 50 N acts on an area of 5 m². Find the pressure.", "answer": "Pressure = Force/Area = 50/5 = 10 Pa."},
            {"topic": "Weight calculation", "question": "Find the weight of a 10 kg mass on Earth (g = 9.8 m/s²).", "answer": "Weight = mg = 10 × 9.8 = 98 N."},
            {"topic": "Average speed", "question": "A car travels 100 km at 50 km/h and another 100 km at 100 km/h. Find average speed.", "answer": "Total distance = 200 km. Time = 100/50 + 100/100 = 2 + 1 = 3 h. Average speed = 200/3 = 66.67 km/h."}
        ],
        "exercises": [
            {"question": "Define motion. When is a body said to be in motion?", "answer": "A body is in motion when it changes its position with respect to its surroundings and time."},
            {"question": "What are the different types of motion? Give examples.", "answer": "Translatory (car on road), Rotatory (ceiling fan), Oscillatory (pendulum), Periodic (Earth around Sun)."},
            {"question": "What is force? State its effects.", "answer": "Force is a push or pull. Effects: move stationary body, stop moving body, change speed, change direction, change shape."},
            {"question": "Differentiate between mass and weight.", "answer": "Mass is amount of matter (kg, constant). Weight is gravitational force (N, varies with gravity)."},
            {"question": "What is pressure? How can pressure be increased?", "answer": "Pressure = Force/Area. Pressure increases by increasing force or decreasing area."},
            {"question": "Define uniform and non-uniform motion.", "answer": "Uniform: equal distances in equal time. Non-uniform: unequal distances in equal time."},
            {"question": "What is friction? Name its types.", "answer": "Friction opposes motion. Types: static, sliding, rolling, fluid friction."},
            {"question": "A body moves 100 m in 20 s. Find its speed.", "answer": "Speed = 100/20 = 5 m/s."}
        ],
        "key_facts": [
            "SI unit of force is Newton (N). 1 N = 1 kg·m/s².",
            "SI unit of pressure is Pascal (Pa). 1 Pa = 1 N/m².",
            "Acceleration due to gravity on Earth g = 9.8 m/s².",
            "Atmospheric pressure at sea level ≈ 101,325 Pa.",
            "Friction always opposes motion.",
            "A sharp knife cuts better because smaller area → greater pressure.",
            "Broad straps on bags reduce pressure on shoulders.",
            "Weight on Moon is 1/6 of weight on Earth."
        ],
        "enriched_topics": [
            {
                "topic": "Types of Motion",
                "sub_topic": "Translatory, Rotatory, Oscillatory, Periodic",
                "detailed_content": "Motion is classified into four main types: (1) Translatory motion — the whole body moves from one point to another (linear: car on straight road; random: gas molecules). (2) Rotatory motion — body spins about an axis (ceiling fan, Earth on its axis). (3) Oscillatory motion — to-and-fro motion about a mean position (pendulum, swing). (4) Periodic motion — motion that repeats at regular intervals (Earth around Sun, heartbeat).",
                "key_concepts": ["translatory", "rotatory", "oscillatory", "periodic", "linear", "random"],
                "formulas": [],
                "examples": ["Linear: car on straight road", "Rotatory: spinning top", "Oscillatory: pendulum clock", "Periodic: Earth's revolution"],
                "experiment": "Observe a pendulum: it shows oscillatory and periodic motion. Observe a ceiling fan: it shows rotatory motion."
            },
            {
                "topic": "Force and Its Effects",
                "sub_topic": "Contact and Non-Contact Forces",
                "detailed_content": "Force can change the state of motion or shape of a body. Contact forces require physical contact: muscular force (lifting), friction (sliding), normal force (table supporting book). Non-contact forces act without contact: gravitational force (falling apple), magnetic force (magnet attracting iron), electrostatic force (charged comb attracting paper). Newton's laws describe how force affects motion.",
                "key_concepts": ["contact force", "non-contact force", "gravitational", "magnetic", "electrostatic", "friction"],
                "formulas": ["F = ma (Newton's 2nd law)", "W = mg (weight)"],
                "examples": ["Muscular: pushing a cart", "Gravitational: apple falling", "Magnetic: compass needle", "Friction: stopping a ball"],
                "experiment": "Bring a magnet near iron nails — they move without contact (magnetic force). Push a book on a table — it stops due to friction."
            },
            {
                "topic": "Pressure and Area",
                "sub_topic": "Relationship and Applications",
                "detailed_content": "Pressure is inversely proportional to area for a given force. Smaller area → greater pressure. This explains why sharp knives cut better (small edge area), why nails have pointed ends, why tank treads are broad (reduce pressure on ground), and why school bags have broad straps (reduce pressure on shoulders). Atmospheric pressure acts in all directions and decreases with altitude.",
                "key_concepts": ["pressure", "area", "inversely proportional", "atmospheric pressure", "applications"],
                "formulas": ["P = F/A", "1 atm = 101,325 Pa"],
                "examples": ["Sharp knife cuts better", "Nail has pointed end", "Tank has broad treads", "Broad bag straps"],
                "experiment": "Press a pencil on paper with its flat end vs pointed end. The pointed end makes a deeper mark (same force, smaller area → more pressure)."
            }
        ]
    },
    {
        "id": 3,
        "title": "Energy",
        "definitions": {
            "Energy": "The capacity to do work. SI unit: Joule (J). Energy exists in many forms.",
            "Work": "Work is done when a force moves a body. Work = Force × Displacement. SI unit: Joule (J).",
            "Kinetic Energy": "Energy possessed by a body due to its motion. KE = ½mv².",
            "Potential Energy": "Energy possessed by a body due to its position or configuration. PE = mgh.",
            "Mechanical Energy": "Sum of kinetic and potential energy. ME = KE + PE.",
            "Heat Energy": "Energy that flows due to temperature difference. Measured in Joule or calorie.",
            "Light Energy": "Energy carried by light waves. Enables us to see objects.",
            "Sound Energy": "Energy produced by vibrating objects and carried by sound waves.",
            "Electrical Energy": "Energy due to flow of electric charge. Used in appliances.",
            "Chemical Energy": "Energy stored in chemical bonds. Released in reactions (food, fuel, batteries).",
            "Nuclear Energy": "Energy stored in the nucleus of an atom. Released in fission and fusion."
        },
        "key_concepts": {
            "forms_of_energy": "Main forms: mechanical (KE + PE), heat, light, sound, electrical, chemical, nuclear, solar.",
            "conservation_of_energy": "Energy cannot be created or destroyed, only transformed from one form to another. Total energy always remains constant.",
            "ke_formula": "Kinetic Energy = ½ × mass × velocity² = ½mv². Depends on mass and speed.",
            "pe_formula": "Potential Energy = mass × gravity × height = mgh. Depends on mass, gravity, and height.",
            "energy_transformation": "Energy changes from one form to another: chemical → heat (burning), electrical → light (bulb), kinetic → electrical (generator).",
            "renewable_energy": "Energy from sources that replenish: solar, wind, hydro, biomass, geothermal.",
            "non_renewable_energy": "Energy from sources that deplete: coal, petroleum, natural gas, nuclear fuel.",
            "solar_energy": "Energy from the Sun. Renewable, clean, abundant. Used in solar panels, solar heaters.",
            "efficiency": "Efficiency = (Useful energy output / Total energy input) × 100%. No machine is 100% efficient."
        },
        "notable_figures": [
            "James Prescott Joule (1818-1889) — established mechanical equivalent of heat",
            "Albert Einstein (1879-1955) — mass-energy equivalence E = mc²",
            "Isaac Newton (1643-1727) — laws of motion and energy principles"
        ],
        "important_events": [
            "Joule's experiments on mechanical equivalent of heat (1840s)",
            "Einstein's mass-energy equivalence E = mc² (1905)",
            "Law of conservation of energy formulated (19th century)"
        ],
        "worked_examples": [
            {"topic": "Kinetic Energy", "question": "A body of mass 2 kg moves with velocity 5 m/s. Find its kinetic energy.", "answer": "KE = ½mv² = ½ × 2 × 5² = 25 J."},
            {"topic": "Potential Energy", "question": "A 5 kg object is raised to a height of 10 m. Find its potential energy (g = 9.8 m/s²).", "answer": "PE = mgh = 5 × 9.8 × 10 = 490 J."},
            {"topic": "Work calculation", "question": "A force of 20 N moves a body 5 m in the direction of force. Find work done.", "answer": "Work = Force × Displacement = 20 × 5 = 100 J."},
            {"topic": "Energy transformation", "question": "Name the energy transformations in a torch (flashlight).", "answer": "Chemical energy (battery) → Electrical energy → Light energy + Heat energy."}
        ],
        "exercises": [
            {"question": "Define energy. What is its SI unit?", "answer": "Energy is the capacity to do work. SI unit: Joule (J)."},
            {"question": "State the law of conservation of energy.", "answer": "Energy cannot be created or destroyed, only transformed from one form to another. Total energy remains constant."},
            {"question": "Differentiate between kinetic and potential energy.", "answer": "KE is energy of motion (½mv²). PE is energy of position (mgh)."},
            {"question": "Name five forms of energy with examples.", "answer": "Heat (fire), Light (Sun), Sound (drum), Electrical (current), Chemical (food, fuel)."},
            {"question": "What is work? Write its formula and unit.", "answer": "Work = Force × Displacement. Unit: Joule (J)."},
            {"question": "Calculate KE of a 10 kg body moving at 3 m/s.", "answer": "KE = ½ × 10 × 3² = 45 J."},
            {"question": "Name renewable and non-renewable energy sources.", "answer": "Renewable: solar, wind, hydro. Non-renewable: coal, petroleum, natural gas."},
            {"question": "What energy transformation occurs in a hydroelectric power plant?", "answer": "Potential energy (water) → Kinetic energy → Electrical energy."}
        ],
        "key_facts": [
            "SI unit of energy and work is Joule (J). 1 J = 1 N·m.",
            "Energy cannot be created or destroyed — only transformed (Law of Conservation of Energy).",
            "The Sun is the ultimate source of energy for Earth.",
            "Fossil fuels (coal, oil, gas) are non-renewable energy sources.",
            "Solar energy is clean and renewable.",
            "E = mc² shows mass can be converted to energy (nuclear reactions).",
            "No machine is 100% efficient — some energy is always lost as heat.",
            "1 calorie = 4.184 Joules."
        ],
        "enriched_topics": [
            {
                "topic": "Law of Conservation of Energy",
                "sub_topic": "Energy Transformation Examples",
                "detailed_content": "The law of conservation of energy states that energy can neither be created nor destroyed; it can only be transformed from one form to another. The total energy of an isolated system remains constant. Examples: In a falling ball, PE converts to KE. In a torch, chemical energy → electrical → light + heat. In a power plant, chemical/PE → KE → electrical. In photosynthesis, light energy → chemical energy in plants.",
                "key_concepts": ["conservation", "transformation", "total energy constant", "isolated system"],
                "formulas": ["Total energy = KE + PE = constant", "E = mc²"],
                "examples": ["Falling ball: PE → KE", "Torch: chemical → electrical → light", "Generator: KE → electrical", "Photosynthesis: light → chemical"],
                "experiment": "Drop a ball from a height. At the top, it has maximum PE. As it falls, PE decreases and KE increases. Total energy remains constant (ignoring air resistance)."
            },
            {
                "topic": "Renewable vs Non-Renewable Energy",
                "sub_topic": "Sources and Sustainability",
                "detailed_content": "Renewable energy sources are naturally replenished: solar (Sun), wind (air movement), hydro (flowing water), biomass (organic matter), geothermal (Earth's heat). Non-renewable sources are finite: coal, petroleum, natural gas (fossil fuels), nuclear fuel (uranium). Renewable energy is cleaner and sustainable but may be intermittent. Non-renewable energy is reliable but causes pollution and will eventually run out. Transition to renewable energy is essential for sustainability.",
                "key_concepts": ["renewable", "non-renewable", "solar", "wind", "fossil fuels", "sustainability"],
                "formulas": [],
                "examples": ["Renewable: solar panels, wind turbines, hydroelectric dams", "Non-renewable: coal power plants, oil refineries, natural gas"],
                "experiment": "Use a solar cell to light a bulb — demonstrates renewable solar energy conversion to electrical energy."
            }
        ]
    },
    {
        "id": 4,
        "title": "Heat",
        "definitions": {
            "Heat": "A form of energy that flows from a hotter body to a colder body. SI unit: Joule (J).",
            "Temperature": "The degree of hotness or coldness of a body. SI unit: Kelvin (K).",
            "Thermometer": "An instrument used to measure temperature.",
            "Celsius scale": "Temperature scale with 0°C (freezing) and 100°C (boiling) of water. 100 divisions.",
            "Fahrenheit scale": "Temperature scale with 32°F (freezing) and 212°F (boiling) of water. 180 divisions.",
            "Kelvin scale": "Absolute temperature scale. 0 K = -273.15°C (absolute zero). SI unit of temperature.",
            "Conduction": "Transfer of heat through a substance without movement of the substance itself (solids).",
            "Convection": "Transfer of heat by the actual movement of the heated substance (liquids and gases).",
            "Radiation": "Transfer of heat without any medium, through electromagnetic waves (e.g., Sun's heat).",
            "Specific heat capacity": "Heat required to raise the temperature of 1 kg of a substance by 1°C. Unit: J/(kg·°C).",
            "Thermal expansion": "Increase in size of a substance on heating."
        },
        "key_concepts": {
            "heat_vs_temperature": "Heat is energy (Joule); temperature is degree of hotness (Kelvin). Heat flows from hot to cold.",
            "temperature_scales": "Celsius: 0°C to 100°C. Fahrenheit: 32°F to 212°F. Kelvin: 273 K to 373 K. K = °C + 273.",
            "celsius_fahrenheit": "°F = (9/5 × °C) + 32. °C = 5/9 × (°F - 32).",
            "conduction_mechanism": "In conduction, heat transfers through molecular vibrations. Good conductors: metals (copper, aluminium). Bad conductors: wood, plastic, air.",
            "convection_mechanism": "In convection, heated fluid rises (less dense) and cooler fluid sinks (more dense), creating convection currents. Example: boiling water, sea breeze.",
            "radiation_mechanism": "Radiation needs no medium. All objects emit thermal radiation. Dark, rough surfaces absorb more; light, shiny surfaces reflect more.",
            "thermal_expansion_solids": "Solids expand on heating and contract on cooling. Used in bimetallic strips, railway gaps.",
            "thermal_expansion_liquids": "Liquids expand more than solids on heating. Mercury and alcohol used in thermometers.",
            "thermal_expansion_gases": "Gases expand most on heating. Hot air balloons rise due to expansion of air.",
            "specific_heat_water": "Water has high specific heat (4200 J/kg·°C) — absorbs/releases large heat with small temperature change.",
            "thermos_flask": "Double-walled flask with vacuum between walls. Reduces conduction, convection, and radiation to keep liquids hot or cold."
        },
        "notable_figures": [
            "Gabriel Fahrenheit (1686-1736) — mercury thermometer, Fahrenheit scale",
            "Anders Celsius (1701-1744) — Celsius temperature scale",
            "Lord Kelvin (1824-1907) — absolute temperature scale",
            "James Joule (1818-1889) — mechanical equivalent of heat"
        ],
        "important_events": [
            "Fahrenheit introduced mercury thermometer (1714)",
            "Celsius scale proposed (1742)",
            "Kelvin absolute scale established (1848)",
            "Joule's experiments on heat and work (1840s)"
        ],
        "worked_examples": [
            {"topic": "Temperature conversion", "question": "Convert 50°C to Fahrenheit.", "answer": "°F = (9/5 × 50) + 32 = 90 + 32 = 122°F."},
            {"topic": "Kelvin conversion", "question": "Convert 27°C to Kelvin.", "answer": "K = 27 + 273 = 300 K."},
            {"topic": "Heat calculation", "question": "How much heat is needed to raise 2 kg of water by 10°C? (c = 4200 J/kg·°C)", "answer": "Q = mcΔT = 2 × 4200 × 10 = 84,000 J = 84 kJ."},
            {"topic": "Thermal expansion", "question": "Why are gaps left between railway tracks?", "answer": "Gaps allow for thermal expansion of rails in summer, preventing buckling."}
        ],
        "exercises": [
            {"question": "Define heat. What is its SI unit?", "answer": "Heat is a form of energy that flows from hot to cold body. SI unit: Joule (J)."},
            {"question": "Differentiate between heat and temperature.", "answer": "Heat is energy (J). Temperature is degree of hotness (K). Heat flows from hot to cold."},
            {"question": "Name the three modes of heat transfer.", "answer": "Conduction (solids), Convection (liquids/gases), Radiation (no medium)."},
            {"question": "Why do we feel cool under a tree?", "answer": "Evaporation of sweat and shade reduce heat absorption — cooling effect."},
            {"question": "Convert 100°C to Fahrenheit and Kelvin.", "answer": "°F = (9/5 × 100) + 32 = 212°F. K = 100 + 273 = 373 K."},
            {"question": "Why are thermos flasks made with vacuum between walls?", "answer": "Vacuum prevents conduction and convection, keeping contents hot or cold."},
            {"question": "Why do metals feel colder than wood in winter?", "answer": "Metals are good conductors — they draw heat from hand faster than wood."},
            {"question": "What is specific heat capacity? Why is water used as coolant?", "answer": "Heat to raise 1 kg by 1°C. Water has high specific heat — absorbs much heat without large temperature rise."}
        ],
        "key_facts": [
            "SI unit of heat is Joule (J). 1 calorie = 4.184 J.",
            "SI unit of temperature is Kelvin (K). K = °C + 273.",
            "Heat always flows from a hotter body to a colder body.",
            "Metals are good conductors of heat; wood, plastic, air are bad conductors (insulators).",
            "Convection occurs only in liquids and gases.",
            "Radiation needs no medium — Sun's heat reaches Earth by radiation.",
            "Water has the highest specific heat capacity among common substances (4200 J/kg·°C).",
            "Dark, rough surfaces absorb more heat; light, shiny surfaces reflect more heat.",
            "Gases expand most, solids expand least on heating.",
            "Absolute zero = 0 K = -273.15°C — lowest possible temperature."
        ],
        "enriched_topics": [
            {
                "topic": "Modes of Heat Transfer",
                "sub_topic": "Conduction, Convection, and Radiation Compared",
                "detailed_content": "Heat transfers by three modes: (1) Conduction — through molecular vibrations in solids without bulk movement. Good conductors: metals. Bad conductors: wood, plastic, air. (2) Convection — by actual movement of heated fluid. Heated fluid rises (less dense), cooler fluid sinks. Examples: boiling water, sea breeze, land breeze. (3) Radiation — through electromagnetic waves, no medium needed. All objects emit radiation. Dark surfaces absorb more; shiny surfaces reflect more. Sun's heat reaches Earth by radiation.",
                "key_concepts": ["conduction", "convection", "radiation", "conductors", "insulators", "convection current"],
                "formulas": ["Q = mcΔT (heat absorbed/released)"],
                "examples": ["Conduction: metal spoon in hot tea", "Convection: boiling water, sea breeze", "Radiation: Sun's heat, fireplace warmth"],
                "experiment": "Heat a metal rod at one end — the other end becomes hot (conduction). Heat water in a beaker with potassium permanganate — see convection currents. Feel heat from a candle without touching (radiation)."
            },
            {
                "topic": "Thermal Expansion",
                "sub_topic": "Expansion in Solids, Liquids, and Gases",
                "detailed_content": "Most substances expand on heating and contract on cooling. Solids expand least, gases expand most. Applications: gaps between railway tracks (prevent buckling), expansion joints in bridges, bimetallic strips in thermostats, mercury/alcohol in thermometers. Water shows anomalous expansion — it contracts from 0°C to 4°C and expands above 4°C. This is why ice floats and lakes freeze from top.",
                "key_concepts": ["thermal expansion", "contraction", "anomalous expansion of water", "bimetallic strip"],
                "formulas": [],
                "examples": ["Railway track gaps", "Bridge expansion joints", "Bimetallic strip in thermostat", "Ice floating on water"],
                "experiment": "Heat a metal ball — it won't pass through a ring that it passed through when cold. Cool it — it passes again. Shows thermal expansion and contraction."
            }
        ]
    },
    {
        "id": 5,
        "title": "Light Energy",
        "definitions": {
            "Light": "A form of energy that enables us to see objects. It travels in straight lines. SI unit of luminous intensity: candela (cd).",
            "Luminous body": "A body that emits its own light (Sun, candle, electric bulb).",
            "Non-luminous body": "A body that does not emit its own light; visible only when light falls on it (Moon, book).",
            "Opaque body": "A body that does not allow light to pass through (wood, metal).",
            "Transparent body": "A body that allows light to pass through clearly (glass, water, air).",
            "Translucent body": "A body that allows partial light to pass through (frosted glass, oiled paper).",
            "Reflection": "The bouncing back of light when it falls on a surface.",
            "Incident ray": "The ray of light falling on a reflecting surface.",
            "Reflected ray": "The ray of light that bounces back from the surface.",
            "Normal": "A line perpendicular to the reflecting surface at the point of incidence.",
            "Angle of incidence": "The angle between the incident ray and the normal.",
            "Angle of reflection": "The angle between the reflected ray and the normal.",
            "Plane mirror": "A flat, smooth reflecting surface that produces a virtual, erect, and same-size image.",
            "Real image": "An image that can be obtained on a screen (formed by actual intersection of rays).",
            "Virtual image": "An image that cannot be obtained on a screen (formed by apparent intersection of rays).",
            "Primary colours": "Red, Green, Blue (RGB) — colours that cannot be made by mixing other colours.",
            "Secondary colours": "Cyan, Magenta, Yellow — made by mixing primary colours."
        },
        "key_concepts": {
            "rectilinear_propagation": "Light travels in straight lines in a homogeneous medium. Proven by shadow formation, pinhole camera.",
            "laws_of_reflection": "1. Angle of incidence = Angle of reflection (∠i = ∠r). 2. Incident ray, reflected ray, and normal lie in the same plane.",
            "plane_mirror_image": "Image in a plane mirror: virtual, erect, same size, laterally inverted, same distance behind mirror as object in front.",
            "lateral_inversion": "Left-right reversal in a plane mirror image (e.g., 'AMBULANCE' written reversed on ambulances).",
            "speed_of_light": "Speed of light in vacuum = 3 × 10⁸ m/s. Fastest speed in the universe.",
            "colour_addition": "Mixing of light colours: Red + Green = Yellow, Green + Blue = Cyan, Blue + Red = Magenta, Red + Green + Blue = White.",
            "colour_of_objects": "An object appears the colour it reflects and absorbs all other colours. A red object reflects red and absorbs others.",
            "white_light": "White light is a mixture of seven colours (VIBGYOR: Violet, Indigo, Blue, Green, Yellow, Orange, Red). Split by a prism.",
            "shadow_formation": "Shadows form when an opaque object blocks light. Umbra = complete shadow, Penumbra = partial shadow.",
            "pinhole_camera": "Forms an inverted real image due to rectilinear propagation of light."
        },
        "notable_figures": [
            "Isaac Newton (1643-1727) — white light is a mixture of colours, prism experiments",
            "Willebrord Snell (1580-1626) — law of refraction (Snell's law)",
            "Christian Huygens (1629-1695) — wave theory of light"
        ],
        "important_events": [
            "Newton's prism experiment showing white light is composed of seven colours (1666)",
            "Speed of light first measured by Rømer (1676)",
            "Wave theory of light proposed by Huygens (1678)"
        ],
        "worked_examples": [
            {"topic": "Laws of reflection", "question": "If the angle of incidence is 35°, what is the angle of reflection?", "answer": "By law of reflection, angle of reflection = angle of incidence = 35°."},
            {"topic": "Plane mirror image", "question": "An object is placed 10 cm in front of a plane mirror. Where is the image formed?", "answer": "Image is formed 10 cm behind the mirror (same distance as object is in front). Virtual, erect, same size."},
            {"topic": "Colour mixing", "question": "What colour is obtained by mixing red and green light?", "answer": "Red + Green = Yellow (additive colour mixing)."},
            {"topic": "Speed of light", "question": "How long does light take to reach Earth from the Sun? (Distance = 1.5 × 10¹¹ m, speed = 3 × 10⁸ m/s)", "answer": "Time = Distance/Speed = (1.5 × 10¹¹) / (3 × 10⁸) = 500 s ≈ 8.3 minutes."}
        ],
        "exercises": [
            {"question": "State the laws of reflection.", "answer": "1. ∠i = ∠r. 2. Incident ray, reflected ray, and normal are in the same plane."},
            {"question": "What are the characteristics of an image formed by a plane mirror?", "answer": "Virtual, erect, same size, laterally inverted, same distance behind mirror as object in front."},
            {"question": "What is lateral inversion? Give an example.", "answer": "Left-right reversal in a mirror image. Example: 'AMBULANCE' written reversed so it reads correctly in a rear-view mirror."},
            {"question": "Name the primary and secondary colours of light.", "answer": "Primary: Red, Green, Blue. Secondary: Cyan, Magenta, Yellow."},
            {"question": "What is the speed of light in vacuum?", "answer": "3 × 10⁸ m/s."},
            {"question": "Differentiate between real and virtual image.", "answer": "Real image: can be obtained on a screen, formed by actual rays. Virtual image: cannot be on a screen, formed by apparent rays."},
            {"question": "Why does a red apple appear red in white light?", "answer": "The apple reflects red light and absorbs all other colours."},
            {"question": "What is a spectrum? How is it formed?", "answer": "A spectrum is the band of seven colours (VIBGYOR) formed when white light is split by a prism."}
        ],
        "key_facts": [
            "Light travels in straight lines (rectilinear propagation).",
            "Speed of light in vacuum = 3 × 10⁸ m/s — the fastest speed.",
            "Angle of incidence always equals angle of reflection.",
            "Image in a plane mirror is virtual, erect, same size, and laterally inverted.",
            "White light is a mixture of seven colours: VIBGYOR (Violet, Indigo, Blue, Green, Yellow, Orange, Red).",
            "Primary colours of light: Red, Green, Blue (RGB).",
            "Red + Green + Blue light = White light.",
            "A red object appears black in blue light (no red to reflect).",
            "Shadows have two parts: umbra (complete) and penumbra (partial).",
            "Moon is a non-luminous body — it reflects sunlight."
        ],
        "enriched_topics": [
            {
                "topic": "Laws of Reflection",
                "sub_topic": "Regular and Diffuse Reflection",
                "detailed_content": "The two laws of reflection: (1) The angle of incidence equals the angle of reflection (∠i = ∠r). (2) The incident ray, the reflected ray, and the normal at the point of incidence all lie in the same plane. Regular reflection occurs on smooth surfaces (mirror) — parallel rays reflect parallel. Diffuse reflection occurs on rough surfaces (paper, wall) — parallel rays reflect in different directions, making the surface visible from all angles. Both follow the laws of reflection at each point.",
                "key_concepts": ["reflection", "regular reflection", "diffuse reflection", "angle of incidence", "angle of reflection"],
                "formulas": ["∠i = ∠r"],
                "examples": ["Regular: mirror, still water", "Diffuse: paper, wall, cloth"],
                "experiment": "Shine a laser on a mirror — you see a clear reflected spot (regular). Shine on paper — light scatters (diffuse). Both follow ∠i = ∠r at each point."
            },
            {
                "topic": "Dispersion of Light",
                "sub_topic": "White Light and the Spectrum",
                "detailed_content": "White light is a mixture of seven colours: Violet, Indigo, Blue, Green, Yellow, Orange, Red (VIBGYOR). When white light passes through a glass prism, it splits into these colours because each colour bends by a different amount (violet bends most, red bends least). This splitting is called dispersion. A rainbow is formed by dispersion of sunlight by water droplets in the atmosphere. Newton showed that the colours can be recombined to form white light using a second inverted prism.",
                "key_concepts": ["dispersion", "spectrum", "VIBGYOR", "prism", "rainbow"],
                "formulas": [],
                "examples": ["Prism splitting white light into VIBGYOR", "Rainbow after rain", "CD surface showing colours"],
                "experiment": "Pass sunlight through a glass prism onto a white screen — a band of seven colours (spectrum) appears. This is dispersion."
            }
        ]
    },
    {
        "id": 6,
        "title": "Sound",
        "definitions": {
            "Sound": "A form of energy that produces the sensation of hearing. It is produced by vibrating objects.",
            "Vibration": "Rapid to-and-fro motion of an object. Sound is produced by vibrations.",
            "Medium": "The substance (solid, liquid, or gas) through which sound travels. Sound needs a medium.",
            "Longitudinal wave": "A wave in which particles vibrate parallel to the direction of wave propagation (sound is longitudinal).",
            "Amplitude": "The maximum displacement of a particle from its mean position. Determines loudness.",
            "Frequency": "The number of vibrations per second. Unit: Hertz (Hz). Determines pitch.",
            "Pitch": "The shrillness of a sound. Higher frequency = higher pitch.",
            "Loudness": "The intensity of sound. Depends on amplitude. Larger amplitude = louder sound.",
            "Time period": "The time taken for one complete vibration. T = 1/frequency.",
            "Echo": "The repetition of sound due to reflection from a distant surface.",
            "Ultrasonic sound": "Sound with frequency above 20,000 Hz (inaudible to humans).",
            "Infrasonic sound": "Sound with frequency below 20 Hz (inaudible to humans).",
            "Noise": "Unpleasant, irregular sound. Music: pleasant, regular sound."
        },
        "key_concepts": {
            "production_of_sound": "Sound is produced by vibrating objects. Examples: stretched membrane (drum), stretched string (guitar), air column (flute).",
            "sound_needs_medium": "Sound needs a medium (solid, liquid, gas) to travel. It cannot travel through vacuum. Speed: solid > liquid > gas.",
            "speed_of_sound": "Speed in air ≈ 340 m/s (at 20°C). In water ≈ 1500 m/s. In steel ≈ 5000 m/s. Faster in solids, slower in gases.",
            "human_audible_range": "Humans can hear sounds from 20 Hz to 20,000 Hz. Below 20 Hz = infrasonic; above 20,000 Hz = ultrasonic.",
            "amplitude_loudness": "Loudness depends on amplitude. Larger amplitude = louder sound. Loudness measured in decibels (dB).",
            "frequency_pitch": "Pitch depends on frequency. Higher frequency = higher (shrill) pitch. Lower frequency = lower (deep) pitch.",
            "echo_condition": "Echo is heard if the reflecting surface is at least 17 m away (sound travels 34 m there and back in 0.1 s).",
            "reflection_of_sound": "Sound reflects off hard, smooth surfaces (echo). Soft, porous surfaces absorb sound.",
            "noise_pollution": "Excessive unwanted sound causes noise pollution — affects health (hearing loss, stress, sleep disturbance).",
            "musical_instruments": "String instruments (vibrating strings), wind instruments (vibrating air column), percussion (vibrating membrane)."
        },
        "notable_figures": [
            "Galileo Galilei (1564-1642) — studied frequency and pitch",
            "Ernst Chladni (1756-1827) — 'father of acoustics', studied vibration patterns",
            "Heinrich Hertz (1857-1894) — unit of frequency named after him"
        ],
        "important_events": [
            "Galileo's study of frequency and musical intervals (1600s)",
            "Robert Boyle's vacuum bell jar experiment showing sound needs a medium (1660s)",
            "Unit Hertz (Hz) named after Heinrich Hertz (1930)"
        ],
        "worked_examples": [
            {"topic": "Frequency and time period", "question": "A body vibrates 50 times in 1 second. Find its frequency and time period.", "answer": "Frequency = 50 Hz. Time period T = 1/f = 1/50 = 0.02 s."},
            {"topic": "Speed of sound", "question": "A thunder is heard 5 s after lightning is seen. How far is the cloud? (Speed of sound = 340 m/s)", "answer": "Distance = Speed × Time = 340 × 5 = 1700 m = 1.7 km."},
            {"topic": "Echo", "question": "A person claps near a cliff and hears the echo after 2 s. How far is the cliff? (Speed = 340 m/s)", "answer": "Distance = (Speed × Time)/2 = (340 × 2)/2 = 340 m."},
            {"topic": "Audible range", "question": "Can humans hear a sound of frequency 25,000 Hz? Name such sounds.", "answer": "No, 25,000 Hz is above 20,000 Hz (ultrasonic). Humans cannot hear ultrasonic sounds."}
        ],
        "exercises": [
            {"question": "How is sound produced? Give examples.", "answer": "Sound is produced by vibrating objects. Examples: drum (membrane), guitar (string), flute (air column)."},
            {"question": "Does sound need a medium to travel? Explain.", "answer": "Yes, sound needs a medium (solid, liquid, gas). It cannot travel through vacuum."},
            {"question": "What is the difference between loudness and pitch?", "answer": "Loudness depends on amplitude. Pitch depends on frequency."},
            {"question": "What is the audible range of human ears?", "answer": "20 Hz to 20,000 Hz. Below 20 Hz = infrasonic; above 20,000 Hz = ultrasonic."},
            {"question": "What is an echo? What is the minimum distance for an echo?", "answer": "Echo is reflected sound. Minimum distance = 17 m (0.1 s delay)."},
            {"question": "In which medium does sound travel fastest: solid, liquid, or gas?", "answer": "Sound travels fastest in solids, then liquids, and slowest in gases."},
            {"question": "What is noise pollution? Name its harmful effects.", "answer": "Excessive unwanted sound. Effects: hearing loss, stress, sleep disturbance, high blood pressure."},
            {"question": "A sound has frequency 250 Hz. Find its time period.", "answer": "T = 1/f = 1/250 = 0.004 s."}
        ],
        "key_facts": [
            "Sound is produced by vibrating objects.",
            "Sound needs a medium to travel — cannot travel through vacuum.",
            "Speed of sound: solid (5000 m/s) > liquid (1500 m/s) > gas (340 m/s).",
            "Human audible range: 20 Hz to 20,000 Hz.",
            "Loudness depends on amplitude; pitch depends on frequency.",
            "Echo is heard if reflecting surface is at least 17 m away.",
            "Ultrasonic sounds (>20,000 Hz) are used by bats, dolphins, and in medical imaging (ultrasound).",
            "Infrasonic sounds (<20 Hz) are produced by earthquakes, whales.",
            "Sound travels about 4 times faster in water than in air.",
            "Lightning is seen before thunder is heard because light travels much faster than sound."
        ],
        "enriched_topics": [
            {
                "topic": "Propagation of Sound",
                "sub_topic": "Why Sound Needs a Medium",
                "detailed_content": "Sound is a mechanical wave that requires a material medium (solid, liquid, or gas) to propagate. It travels as longitudinal waves — particles of the medium vibrate parallel to the direction of wave travel, creating compressions (high pressure) and rarefactions (low pressure). Sound cannot travel through vacuum because there are no particles to vibrate. This was demonstrated by Robert Boyle's vacuum bell jar experiment: as air is pumped out, the sound of a ringing bell inside becomes fainter and eventually inaudible. Speed of sound depends on the medium: fastest in solids (particles closely packed), slower in liquids, and slowest in gases.",
                "key_concepts": ["longitudinal wave", "compression", "rarefaction", "medium", "vacuum", "speed in different media"],
                "formulas": ["v = f × λ (speed = frequency × wavelength)", "v_solid > v_liquid > v_gas"],
                "examples": ["Sound in steel ≈ 5000 m/s", "Sound in water ≈ 1500 m/s", "Sound in air ≈ 340 m/s"],
                "experiment": "Place a ringing bell in a bell jar. Pump out air — the sound becomes fainter. Let air in — sound becomes loud again. Proves sound needs a medium."
            },
            {
                "topic": "Characteristics of Sound",
                "sub_topic": "Loudness, Pitch, and Quality",
                "detailed_content": "Sound has three main characteristics: (1) Loudness — depends on amplitude of vibration. Larger amplitude = louder sound. Measured in decibels (dB). Normal conversation ≈ 60 dB; heavy traffic ≈ 80 dB; pain threshold ≈ 120 dB. (2) Pitch — depends on frequency. Higher frequency = higher (shrill) pitch; lower frequency = lower (deep) pitch. A woman's voice is higher pitched than a man's. (3) Quality (Timbre) — distinguishes sounds of same loudness and pitch from different sources (e.g., piano vs violin playing the same note).",
                "key_concepts": ["loudness", "amplitude", "pitch", "frequency", "quality", "timbre", "decibel"],
                "formulas": ["Loudness ∝ Amplitude²", "Pitch ∝ Frequency"],
                "examples": ["Loud drum = large amplitude", "Whistle = high pitch (high frequency)", "Piano vs violin = different quality"],
                "experiment": "Pluck a guitar string gently (soft sound, small amplitude) then hard (loud sound, large amplitude). Tighten the string — pitch increases (higher frequency)."
            }
        ]
    },
    {
        "id": 7,
        "title": "Electricity and Magnetism",
        "definitions": {
            "Electric current": "The flow of electric charge (electrons) through a conductor. SI unit: Ampere (A).",
            "Electric circuit": "A closed path through which electric current flows.",
            "Cell": "A source of electric energy that converts chemical energy to electrical energy. Has positive (+) and negative (-) terminals.",
            "Battery": "Two or more cells connected together (in series or parallel).",
            "Conductor": "A material that allows electric current to flow easily (metals, salt water).",
            "Insulator": "A material that does not allow electric current to flow (rubber, plastic, wood, glass).",
            "Switch": "A device to open (break) or close (complete) an electric circuit.",
            "Filament": "A thin wire in a bulb that glows when current passes through it (made of tungsten).",
            "Magnet": "A material that attracts iron, nickel, and cobalt. Has two poles: North (N) and South (S).",
            "Magnetic poles": "The two ends of a magnet where magnetic force is strongest. Like poles repel; unlike poles attract.",
            "Electromagnet": "A magnet produced by passing electric current through a coil of wire wrapped around a soft iron core.",
            "Magnetic field": "The region around a magnet where magnetic force is experienced.",
            "Resistor": "A component that opposes the flow of electric current, controlling current in a circuit."
        },
        "key_concepts": {
            "electric_circuit": "A circuit needs: source (cell/battery), conducting path (wires), load (bulb, motor), and a switch. Current flows from + to - terminal (conventional current).",
            "series_circuit": "Components connected end-to-end. Same current flows through all. If one breaks, all stop. Total resistance adds up.",
            "parallel_circuit": "Components connected across common points. Current divides. If one breaks, others continue. Voltage same across all.",
            "conductors_insulators": "Conductors: metals (copper, aluminium, silver), salt water. Insulators: rubber, plastic, wood, glass, dry air.",
            "magnet_properties": "Magnets attract iron, nickel, cobalt. Like poles repel (N-N, S-S); unlike poles attract (N-S). Poles always exist in pairs.",
            "magnetic_field_lines": "Field lines emerge from North pole and enter South pole outside the magnet. They never cross. Denser lines = stronger field.",
            "electromagnetism": "When current flows through a wire, it produces a magnetic field around it (Oersted's discovery). Wrapping wire in a coil (solenoid) strengthens the field. Adding soft iron core makes an electromagnet.",
            "electromagnet_applications": "Electric bell, cranes (lifting iron), MRI machines, relays, speakers, motors.",
            "safety_with_electricity": "Never touch switches with wet hands. Use insulated wires. Don't overload sockets. Use fuses/MCBs for protection.",
            "ohm_law": "Current through a conductor is directly proportional to voltage across it (V = IR), at constant temperature."
        },
        "notable_figures": [
            "Hans Christian Oersted (1777-1851) — discovered magnetic effect of electric current (1820)",
            "André-Marie Ampère (1775-1836) — laws of electromagnetism, unit Ampere named after him",
            "Michael Faraday (1791-1867) — electromagnetic induction, electric motor principles",
            "Georg Ohm (1789-1854) — Ohm's law, unit Ohm named after him"
        ],
        "important_events": [
            "Oersted discovered magnetic effect of current (1820)",
            "Faraday discovered electromagnetic induction (1831)",
            "First practical electric bulb by Edison (1879)",
            "Unit Ampere named after Ampère (1881)"
        ],
        "worked_examples": [
            {"topic": "Circuit connection", "question": "What happens if one bulb fuses in a series circuit? In a parallel circuit?", "answer": "In series: all bulbs go off (circuit broken). In parallel: other bulbs stay on (independent paths)."},
            {"topic": "Magnetic poles", "question": "What happens when two North poles of magnets are brought close?", "answer": "Like poles repel — the two North poles push away from each other."},
            {"topic": "Electromagnet", "question": "How can you make an electromagnet stronger?", "answer": "Increase the number of turns in the coil, increase the current, or use a soft iron core."},
            {"topic": "Ohm's law", "question": "A potential difference of 12 V is applied across a resistor of 4 Ω. Find the current.", "answer": "I = V/R = 12/4 = 3 A."}
        ],
        "exercises": [
            {"question": "What is an electric circuit? Name its main components.", "answer": "A closed path for current flow. Components: cell, wires, switch, load (bulb)."},
            {"question": "Differentiate between conductors and insulators. Give examples.", "answer": "Conductors allow current (copper, aluminium). Insulators don't (rubber, plastic, wood)."},
            {"question": "What is the difference between series and parallel circuits?", "answer": "Series: same current, one path, one break stops all. Parallel: current divides, multiple paths, one break doesn't affect others."},
            {"question": "State the laws of magnetism.", "answer": "Like poles repel, unlike poles attract. Magnets attract iron, nickel, cobalt. Poles exist in pairs."},
            {"question": "What is an electromagnet? How is it made?", "answer": "A magnet produced by electric current. Made by wrapping insulated wire around a soft iron core and passing current."},
            {"question": "Name four uses of electromagnets.", "answer": "Electric bell, cranes (lifting iron), MRI machines, electric motors, relays."},
            {"question": "What safety precautions should be taken with electricity?", "answer": "Don't touch with wet hands, use insulated wires, don't overload sockets, use fuses/MCBs."},
            {"question": "What is Ohm's law? Write its formula.", "answer": "Current is proportional to voltage. V = IR (Voltage = Current × Resistance)."}
        ],
        "key_facts": [
            "SI unit of electric current is Ampere (A).",
            "Current flows from positive to negative terminal (conventional current).",
            "Metals are good conductors; rubber, plastic, wood are insulators.",
            "In a series circuit, if one component fails, all stop working.",
            "In a parallel circuit, components work independently.",
            "Like magnetic poles repel; unlike poles attract.",
            "A magnet always has two poles (North and South) — they cannot be separated.",
            "An electric current produces a magnetic field around the wire (Oersted's discovery).",
            "Electromagnets can be made stronger by increasing current or number of coil turns.",
            "Soft iron is used for electromagnet cores because it loses magnetism when current stops.",
            "The filament of an electric bulb is made of tungsten (high melting point).",
            "Fuses protect circuits by melting and breaking the circuit when current is too high."
        ],
        "enriched_topics": [
            {
                "topic": "Magnetic Effect of Electric Current",
                "sub_topic": "Oersted's Discovery and Electromagnets",
                "detailed_content": "Hans Christian Oersted discovered in 1820 that an electric current flowing through a wire produces a magnetic field around it — a compass needle placed near the wire deflects. This established the link between electricity and magnetism. When a wire is wound into a coil (solenoid) and current passes through, the magnetic field becomes stronger and resembles that of a bar magnet. Adding a soft iron core inside the coil greatly strengthens the field, creating an electromagnet. Electromagnets are temporary — they lose magnetism when current stops. Strength can be increased by: more coil turns, higher current, or soft iron core.",
                "key_concepts": ["electromagnetism", "Oersted", "solenoid", "electromagnet", "magnetic field", "soft iron core"],
                "formulas": ["Field strength ∝ Number of turns × Current"],
                "examples": ["Compass needle deflects near current-carrying wire", "Electromagnet in electric bell", "Cranes lifting iron scrap"],
                "experiment": "Wrap insulated copper wire around an iron nail. Connect ends to a battery. The nail attracts paper clips (electromagnet). Disconnect — paper clips fall (magnetism lost)."
            },
            {
                "topic": "Electric Circuits: Series and Parallel",
                "sub_topic": "Comparison and Applications",
                "detailed_content": "In a series circuit, components are connected end-to-end in a single path. The same current flows through all components. Total resistance = sum of individual resistances. If one component fails (e.g., bulb fuses), the circuit breaks and all stop working. Used in decorative fairy lights (older types). In a parallel circuit, components are connected across common points, providing multiple paths. Current divides among branches. Each component gets full voltage. If one fails, others continue working. Total resistance is less than the smallest individual resistance. Used in household wiring — each appliance works independently.",
                "key_concepts": ["series circuit", "parallel circuit", "current", "voltage", "resistance", "household wiring"],
                "formulas": ["Series: R_total = R₁ + R₂ + ...", "Parallel: 1/R_total = 1/R₁ + 1/R₂ + ...", "V = IR"],
                "examples": ["Series: old fairy lights, battery cells in series", "Parallel: household wiring, car headlights"],
                "experiment": "Connect two bulbs in series — both glow dimly. If one fuses, both go off. Connect in parallel — both glow brightly and independently."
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
    "subject": "Physics",
    "textbook": "Concise Physics - 7 (Selina Publishers)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(CHAPTERS),
    "description": "Exhaustive chapter-level content with definitions, key concepts, formulas, experiments, examples, and Q&A for ICSE Class 7 Physics RAG system",
    "enriched_topics_added": sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS),
    "enrichment_date": "2026-12-03"
}

merged_json = {"metadata": metadata, "chapters": CHAPTERS}

json_path = OUT / "icse_class7_physics_complete.json"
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
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": f"Example: {ex.get('topic', '')}",
            "detailed_content": f"Q: {ex['question']} A: {ex['answer']}", "key_concepts": ex.get("topic", ""),
            "formulas": "", "examples": ex.get("answer", ""), "experiment": ""})

    for ex in ch.get("exercises", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Exercise",
            "detailed_content": f"Q: {ex['question']} A: {ex['answer']}", "key_concepts": "", "formulas": "",
            "examples": ex.get("answer", ""), "experiment": ""})

    for fact in ch.get("key_facts", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Key Fact",
            "detailed_content": fact, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})

rag_csv_path = OUT / "icse_class7_physics_rag.csv"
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

enrich_csv_path = OUT / "icse_class7_physics_enriched_rag.csv"
with open(enrich_csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rag_headers)
    writer.writeheader()
    writer.writerows(enrich_rows)
print(f"Created: {enrich_csv_path} ({len(enrich_rows)} rows)")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "="*60)
print(" CLASS 7 PHYSICS DATASET BUILT")
print("="*60)
print(f" Total chapters: {len(CHAPTERS)}")
print(f" Total enriched topics: {metadata['enriched_topics_added']}")
print(f" RAG rows: {len(rag_rows)}")
print(f" Enriched rows: {len(enrich_rows)}")
print("\n Files created in class7/physics/ folder:")
for fn in ["icse_class7_physics_complete.json", "icse_class7_physics_rag.csv", "icse_class7_physics_enriched_rag.csv"]:
    p = OUT / fn
    size = p.stat().st_size
    print(f"   • {fn}  ({size:,} bytes)")
print()
