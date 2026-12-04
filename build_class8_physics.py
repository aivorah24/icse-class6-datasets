#!/usr/bin/env python3
"""Build comprehensive ICSE Class 8 Physics dataset matching existing format."""
import json, csv, os

BASE = "/opt/sandbox/workspace/icse-class6-datasets"
OUT = f"{BASE}/class8/physics"
os.makedirs(OUT, exist_ok=True)

chapters = [
    {
        "id": 1,
        "title": "Physical Quantities and Measurement",
        "definitions": {
            "Physical quantity": "A property of a phenomenon, body, or substance that can be quantified by measurement (e.g., length, mass, time, temperature).",
            "Measurement": "The process of comparing an unknown quantity with a known standard quantity (unit).",
            "Unit": "A standard quantity used for measurement (e.g., metre, kilogram, second).",
            "Fundamental quantities": "Quantities that are independent and cannot be expressed in terms of other quantities (length, mass, time, etc.).",
            "Derived quantities": "Quantities derived from fundamental quantities (area, volume, speed, density, force).",
            "Volume": "The amount of three-dimensional space occupied by a substance. SI unit: m³.",
            "Density": "Mass per unit volume of a substance. Density = Mass/Volume. SI unit: kg/m³.",
            "Relative density": "The ratio of the density of a substance to the density of water. It has no unit."
        },
        "key_concepts": {
            "fundamental_quantities": "Seven fundamental quantities: length (m), mass (kg), time (s), temperature (K), electric current (A), amount of substance (mol), luminous intensity (cd).",
            "derived_quantities": "Quantities derived from fundamental ones: area (m²), volume (m³), speed (m/s), density (kg/m³), force (N).",
            "volume_solid": "Volume of regular solid = length × breadth × height. SI unit m³; CGS unit cm³.",
            "volume_liquid": "Measured using measuring cylinder. 1 litre = 1000 cm³ = 1000 mL.",
            "volume_irregular": "Volume of irregular solid found by water displacement method.",
            "density_formula": "Density (ρ) = Mass (m) / Volume (V). Units: kg/m³ (SI) or g/cm³ (CGS).",
            "density_water": "Density of water = 1000 kg/m³ = 1 g/cm³ at 4°C.",
            "relative_density": "Relative density = Density of substance / Density of water. No unit."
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
            {"topic": "Volume by displacement", "question": "A stone is immersed in 50 mL of water. The level rises to 75 mL. Find the volume of the stone.", "answer": "Volume of stone = 75 - 50 = 25 mL = 25 cm³."},
            {"topic": "Mass from density", "question": "A body has density 2 g/cm³ and volume 10 cm³. Find its mass.", "answer": "Mass = Density × Volume = 2 × 10 = 20 g."}
        ],
        "exercises": [
            {"question": "What is a physical quantity? Give five examples.", "answer": "A physical quantity is a property that can be measured. Examples: length, mass, time, temperature, speed."},
            {"question": "Define the SI unit of volume.", "answer": "The SI unit of volume is cubic metre (m³)."},
            {"question": "How do you find the volume of an irregular solid?", "answer": "By the method of displacement of water using a measuring cylinder."},
            {"question": "What is density? Write its SI unit.", "answer": "Density is mass per unit volume. SI unit: kg/m³."},
            {"question": "A body has density 2 g/cm³ and volume 10 cm³. Find its mass.", "answer": "Mass = Density × Volume = 2 × 10 = 20 g."},
            {"question": "What is relative density? Does it have a unit?", "answer": "Relative density is the ratio of density of a substance to the density of water. It has no unit."},
            {"question": "Why does ice float on water?", "answer": "Ice has a lower density (0.92 g/cm³) than water (1 g/cm³), so it floats."},
            {"question": "Convert 5 g/cm³ to kg/m³.", "answer": "5 g/cm³ = 5 × 1000 = 5000 kg/m³."}
        ],
        "key_facts": [
            "The SI unit of mass is kilogram (kg).",
            "The SI unit of length is metre (m).",
            "The SI unit of time is second (s).",
            "Density of water is maximum at 4°C (1000 kg/m³).",
            "Ice floats on water because its density is less than water.",
            "1 g/cm³ = 1000 kg/m³.",
            "Relative density has no unit.",
            "The volume of an irregular solid is found by water displacement."
        ],
        "enriched_topics": [
            {
                "topic": "Measurement of Volume and Density",
                "sub_topic": "Methods and Applications",
                "detailed_content": "Volume can be measured for regular solids using formulas (V = l × b × h), for liquids using a measuring cylinder, and for irregular solids by water displacement. Density is a characteristic property of a substance and helps identify it. The density of water (1 g/cm³) is used as a reference. Substances with density less than water float; those with higher density sink. Relative density (specific gravity) is used in industries to check purity of materials like gold, milk, etc. A lactometer measures milk purity, and a hydrometer measures the density of liquids.",
                "key_concepts": ["volume measurement", "density", "relative density", "water displacement", "hydrometer"],
                "formulas": [],
                "examples": ["Iron (7.8 g/cm³) sinks in water", "Cork (0.24 g/cm³) floats on water", "Mercury (13.6 g/cm³) is used in barometers"],
                "experiment": "Find the density of a small stone using a measuring cylinder and a balance. Compare with the density of water."
            },
            {
                "topic": "SI System of Units",
                "sub_topic": "Fundamental and Derived Units",
                "detailed_content": "The International System of Units (SI) was adopted in 1960 for uniformity in measurement. It has seven fundamental units: metre (length), kilogram (mass), second (time), kelvin (temperature), ampere (electric current), mole (amount of substance), and candela (luminous intensity). All other units are derived from these. For example, speed (m/s) is derived from length and time; force (N = kg·m/s²) is derived from mass, length, and time. The SI system ensures consistency in scientific communication worldwide.",
                "key_concepts": ["SI units", "fundamental units", "derived units", "uniformity", "measurement"],
                "formulas": [],
                "examples": ["Area = m² (derived from length)", "Speed = m/s (derived from length and time)", "Force = N = kg·m/s²"],
                "experiment": "List 10 physical quantities and identify whether they are fundamental or derived, and write their SI units."
            }
        ]
    },
    {
        "id": 2,
        "title": "Heat",
        "definitions": {
            "Heat": "A form of energy that flows from a hotter body to a colder body. SI unit: joule (J).",
            "Temperature": "The degree of hotness or coldness of a body. SI unit: kelvin (K).",
            "Thermometer": "An instrument used to measure temperature.",
            "Celsius scale": "A temperature scale where 0°C is the freezing point and 100°C is the boiling point of water.",
            "Fahrenheit scale": "A temperature scale where 32°F is the freezing point and 212°F is the boiling point of water.",
            "Kelvin scale": "The SI scale of temperature; 0 K is absolute zero. K = °C + 273.",
            "Conduction": "The transfer of heat through a solid without the movement of its particles.",
            "Convection": "The transfer of heat through the movement of fluids (liquids and gases).",
            "Radiation": "The transfer of heat without any medium, through electromagnetic waves.",
            "Specific heat capacity": "The amount of heat required to raise the temperature of 1 kg of a substance by 1°C."
        },
        "key_concepts": {
            "heat_vs_temperature": "Heat is energy in transit; temperature is the degree of hotness. Heat flows from hot to cold.",
            "conduction": "Occurs in solids; good conductors (metals) transfer heat quickly; poor conductors (wood, plastic) transfer slowly.",
            "convection": "Occurs in fluids; hot fluid rises, cold fluid sinks, creating convection currents.",
            "radiation": "Does not require a medium; heat from the Sun reaches Earth by radiation.",
            "specific_heat": "Water has a high specific heat capacity (4200 J/kg°C), making it a good coolant.",
            "thermal_expansion": "Most substances expand on heating and contract on cooling.",
            "land_sea_breeze": "Land breeze (night) and sea breeze (day) are caused by convection due to different heating of land and water.",
            "absolute_zero": "The lowest possible temperature (0 K = -273°C) where molecular motion stops."
        },
        "notable_figures": [
            "James Prescott Joule (1818-1889) — established the mechanical equivalent of heat",
            "Anders Celsius (1701-1744) — proposed Celsius temperature scale",
            "William Thomson, Lord Kelvin (1824-1907) — absolute temperature scale",
            "Gabriel Fahrenheit (1686-1736) — mercury thermometer and Fahrenheit scale"
        ],
        "important_events": [
            "1714 — Fahrenheit introduced mercury thermometer",
            "1742 — Celsius scale proposed",
            "1848 — Lord Kelvin proposed absolute temperature scale",
            "1840s — Joule established the mechanical equivalent of heat"
        ],
        "worked_examples": [
            {"topic": "Temperature conversion", "question": "Convert 50°C to Fahrenheit and Kelvin.", "answer": "°F = (50 × 9/5) + 32 = 122°F; K = 50 + 273 = 323 K."},
            {"topic": "Heat calculation", "question": "How much heat is required to raise the temperature of 2 kg of water by 10°C? (c = 4200 J/kg°C)", "answer": "Q = mcΔT = 2 × 4200 × 10 = 84000 J = 84 kJ."},
            {"topic": "Conduction example", "question": "Why does a metal spoon get hot when placed in hot soup?", "answer": "Metal is a good conductor of heat; heat transfers from the soup to the spoon by conduction."},
            {"topic": "Convection", "question": "Explain how a sea breeze is formed.", "answer": "During the day, land heats up faster than sea. Hot air over land rises, and cool air from the sea moves in, creating a sea breeze."}
        ],
        "exercises": [
            {"question": "What is the difference between heat and temperature?", "answer": "Heat is a form of energy that flows from hot to cold bodies. Temperature is the degree of hotness of a body."},
            {"question": "Define conduction. Give an example.", "answer": "Conduction is the transfer of heat through a solid without movement of particles. Example: a metal spoon getting hot in hot soup."},
            {"question": "What is convection? Where does it occur?", "answer": "Convection is the transfer of heat through the movement of fluids. It occurs in liquids and gases."},
            {"question": "Why is water used as a coolant in car radiators?", "answer": "Water has a high specific heat capacity, so it can absorb a lot of heat without a large rise in temperature."},
            {"question": "Convert 100°C to Kelvin and Fahrenheit.", "answer": "K = 100 + 273 = 373 K; °F = (100 × 9/5) + 32 = 212°F."},
            {"question": "What is absolute zero? What is its value in °C?", "answer": "Absolute zero is the lowest possible temperature where molecular motion stops. It is 0 K = -273°C."},
            {"question": "Why are cooking utensils made of metal but their handles of plastic?", "answer": "Metal is a good conductor of heat (cooking), while plastic is a poor conductor (safe to hold)."},
            {"question": "How much heat is needed to raise 500 g of water by 20°C? (c = 4200 J/kg°C)", "answer": "Q = 0.5 × 4200 × 20 = 42000 J = 42 kJ."}
        ],
        "key_facts": [
            "The SI unit of heat is joule (J).",
            "The SI unit of temperature is kelvin (K).",
            "Heat always flows from a hotter body to a colder body.",
            "Water has a high specific heat capacity (4200 J/kg°C).",
            "Metals are good conductors of heat; wood and plastic are poor conductors.",
            "Convection occurs only in fluids (liquids and gases).",
            "Radiation does not require a medium.",
            "Absolute zero is 0 K = -273.15°C."
        ],
        "enriched_topics": [
            {
                "topic": "Modes of Heat Transfer",
                "sub_topic": "Conduction, Convection, and Radiation",
                "detailed_content": "Heat can be transferred in three ways. Conduction occurs in solids through the vibration of particles; good conductors (metals) have free electrons that transfer heat quickly. Convection occurs in fluids through the movement of heated particles; hot fluid rises and cold fluid sinks, creating convection currents. Radiation transfers heat through electromagnetic waves and does not require a medium; this is how heat from the Sun reaches Earth. In a vacuum flask, all three modes are minimized: vacuum prevents conduction and convection, and silvered walls reflect radiation.",
                "key_concepts": ["conduction", "convection", "radiation", "vacuum flask", "heat transfer"],
                "formulas": [],
                "examples": ["Conduction: metal spoon in hot soup", "Convection: boiling water, sea breeze", "Radiation: heat from the Sun, fire warmth"],
                "experiment": "Test which material conducts heat best: place rods of metal, wood, and plastic in hot water and feel the other end after 1 minute."
            },
            {
                "topic": "Specific Heat Capacity and Its Applications",
                "sub_topic": "Why Water is a Good Coolant",
                "detailed_content": "Specific heat capacity is the amount of heat required to raise the temperature of 1 kg of a substance by 1°C. Water has a very high specific heat capacity (4200 J/kg°C), meaning it can absorb a lot of heat without a large temperature rise. This makes it ideal as a coolant in car radiators, power plants, and industrial processes. It also explains why coastal areas have moderate climates (water absorbs and releases heat slowly). The formula is Q = mcΔT, where Q is heat, m is mass, c is specific heat capacity, and ΔT is the change in temperature.",
                "key_concepts": ["specific heat capacity", "coolant", "Q = mcΔT", "coastal climate", "water"],
                "formulas": ["Q = mcΔT"],
                "examples": ["Water: 4200 J/kg°C (high)", "Iron: 450 J/kg°C (low)", "Sand: 800 J/kg°C (low)"],
                "experiment": "Heat equal masses of water and oil by the same amount. Observe which rises in temperature faster and explain why."
            }
        ]
    },
    {
        "id": 3,
        "title": "Light Energy",
        "definitions": {
            "Light": "A form of energy that enables us to see objects. It travels in straight lines.",
            "Luminous body": "A body that emits its own light (e.g., Sun, candle, electric bulb).",
            "Non-luminous body": "A body that does not emit its own light but is visible when light falls on it (e.g., Moon, book).",
            "Rectilinear propagation": "Light travels in straight lines in a homogeneous medium.",
            "Reflection": "The bouncing back of light when it falls on a surface.",
            "Refraction": "The bending of light when it passes from one medium to another.",
            "Plane mirror": "A flat mirror that produces a virtual, erect, and laterally inverted image.",
            "Spherical mirror": "A mirror whose reflecting surface is part of a sphere (concave or convex).",
            "Concave mirror": "A spherical mirror with the reflecting surface on the inner side (converging).",
            "Convex mirror": "A spherical mirror with the reflecting surface on the outer side (diverging)."
        },
        "key_concepts": {
            "rectilinear": "Light travels in straight lines; this explains shadows and eclipses.",
            "reflection_laws": "Angle of incidence = angle of reflection; incident ray, reflected ray, and normal lie in the same plane.",
            "plane_mirror_image": "Virtual, erect, same size, laterally inverted, and at the same distance behind the mirror.",
            "concave_mirror": "Converging mirror; can form real and virtual images depending on object position.",
            "convex_mirror": "Diverging mirror; always forms virtual, erect, and diminished images.",
            "refraction": "Light bends towards the normal when entering a denser medium and away when entering a rarer medium.",
            "total_internal_reflection": "When light travels from denser to rarer medium at an angle greater than critical angle, it is totally reflected.",
            "dispersion": "The splitting of white light into its constituent colours (VIBGYOR) by a prism."
        },
        "notable_figures": [
            "Isaac Newton (1643-1727) — demonstrated dispersion of white light using a prism",
            "Willebrord Snell (1580-1626) — discovered the law of refraction (Snell's law)",
            "Christian Huygens (1629-1695) — wave theory of light",
            "Albert Einstein (1879-1955) — photoelectric effect (particle nature of light)"
        ],
        "important_events": [
            "1666 — Newton demonstrated dispersion of white light",
            "1621 — Snell discovered the law of refraction",
            "1690 — Huygens proposed the wave theory of light",
            "1905 — Einstein explained the photoelectric effect"
        ],
        "worked_examples": [
            {"topic": "Laws of reflection", "question": "If the angle of incidence is 30°, what is the angle of reflection?", "answer": "By the law of reflection, angle of reflection = angle of incidence = 30°."},
            {"topic": "Plane mirror image", "question": "An object is placed 10 cm in front of a plane mirror. Where is the image formed?", "answer": "The image is formed 10 cm behind the mirror (same distance as the object)."},
            {"topic": "Refraction", "question": "Why does a pencil appear bent when partially immersed in water?", "answer": "Light bends (refracts) when passing from water to air, making the pencil appear bent."},
            {"topic": "Dispersion", "question": "What happens when white light passes through a prism?", "answer": "White light splits into seven colours (VIBGYOR: Violet, Indigo, Blue, Green, Yellow, Orange, Red)."}
        ],
        "exercises": [
            {"question": "What is the law of reflection?", "answer": "The angle of incidence equals the angle of reflection; the incident ray, reflected ray, and normal lie in the same plane."},
            {"question": "What are the characteristics of an image formed by a plane mirror?", "answer": "Virtual, erect, same size, laterally inverted, and at the same distance behind the mirror."},
            {"question": "Why does a star appear slightly higher than its actual position?", "answer": "Due to atmospheric refraction, light from the star bends as it passes through the atmosphere."},
            {"question": "What is the difference between a concave and a convex mirror?", "answer": "A concave mirror converges light and can form real/virtual images; a convex mirror diverges light and always forms virtual, erect, diminished images."},
            {"question": "What is total internal reflection? Give an application.", "answer": "Total internal reflection occurs when light travels from denser to rarer medium at an angle greater than the critical angle. Application: optical fibres, mirage."},
            {"question": "What is dispersion? Who demonstrated it?", "answer": "Dispersion is the splitting of white light into its constituent colours. Isaac Newton demonstrated it using a prism."},
            {"question": "Why is a convex mirror used as a rear-view mirror in vehicles?", "answer": "A convex mirror gives a wider field of view and always forms an erect, diminished image."},
            {"question": "What is the speed of light in vacuum?", "answer": "The speed of light in vacuum is approximately 3 × 10⁸ m/s."}
        ],
        "key_facts": [
            "Light travels in straight lines (rectilinear propagation).",
            "The speed of light in vacuum is 3 × 10⁸ m/s.",
            "The angle of incidence equals the angle of reflection.",
            "A plane mirror forms a virtual, erect, and laterally inverted image.",
            "A concave mirror is a converging mirror; a convex mirror is a diverging mirror.",
            "White light consists of seven colours (VIBGYOR).",
            "Total internal reflection is used in optical fibres.",
            "Refraction causes a pencil to appear bent in water."
        ],
        "enriched_topics": [
            {
                "topic": "Reflection in Spherical Mirrors",
                "sub_topic": "Concave and Convex Mirrors",
                "detailed_content": "Spherical mirrors are of two types: concave (converging) and convex (diverging). A concave mirror can form real, inverted images (when the object is beyond the focus) or virtual, erect, magnified images (when the object is between the pole and focus). Applications: shaving mirrors, dentist mirrors, torches, headlights. A convex mirror always forms virtual, erect, and diminished images, giving a wider field of view. Applications: rear-view mirrors in vehicles, security mirrors in shops. The mirror formula is 1/f = 1/v + 1/u, and magnification m = -v/u.",
                "key_concepts": ["concave mirror", "convex mirror", "mirror formula", "magnification", "applications"],
                "formulas": ["1/f = 1/v + 1/u", "m = -v/u"],
                "examples": ["Concave: shaving mirror, torch reflector", "Convex: rear-view mirror, security mirror"],
                "experiment": "Use a concave mirror to form a sharp image of a distant object on a screen. Measure the focal length."
            },
            {
                "topic": "Refraction and Total Internal Reflection",
                "sub_topic": "Bending of Light and Its Applications",
                "detailed_content": "Refraction is the bending of light when it passes from one medium to another due to a change in speed. When light enters a denser medium, it bends towards the normal; when it enters a rarer medium, it bends away. Total internal reflection occurs when light travels from a denser to a rarer medium at an angle greater than the critical angle. This principle is used in optical fibres for telecommunications, in prisms of binoculars, and explains natural phenomena like mirages and the brilliance of diamonds. The refractive index (n) = speed of light in vacuum / speed of light in medium.",
                "key_concepts": ["refraction", "total internal reflection", "critical angle", "optical fibres", "refractive index"],
                "formulas": ["n = c/v", "Snell's law: n₁ sin i = n₂ sin r"],
                "examples": ["Optical fibres use total internal reflection", "Diamond sparkles due to total internal reflection", "Mirage is caused by total internal reflection"],
                "experiment": "Observe total internal reflection using a glass block and a laser pointer. Find the critical angle."
            }
        ]
    },
    {
        "id": 4,
        "title": "Sound",
        "definitions": {
            "Sound": "A form of energy that produces the sensation of hearing. It is produced by vibrating bodies.",
            "Vibration": "The to-and-fro or back-and-forth motion of an object.",
            "Frequency": "The number of vibrations per second. SI unit: hertz (Hz).",
            "Amplitude": "The maximum displacement of a vibrating particle from its mean position.",
            "Time period": "The time taken for one complete vibration. T = 1/f.",
            "Wavelength": "The distance between two consecutive compressions or rarefactions. SI unit: metre (m).",
            "Speed of sound": "The distance travelled by sound per unit time. In air at 20°C, it is about 343 m/s.",
            "Echo": "The reflection of sound that is heard after the original sound.",
            "Loudness": "The property of sound that depends on the amplitude of vibration.",
            "Pitch": "The property of sound that depends on the frequency of vibration."
        },
        "key_concepts": {
            "production": "Sound is produced by vibrating bodies. The vibration sets the surrounding air particles into vibration.",
            "medium_required": "Sound requires a medium (solid, liquid, or gas) to travel. It cannot travel through a vacuum.",
            "speed_comparison": "Sound travels fastest in solids, slower in liquids, and slowest in gases.",
            "frequency_pitch": "Higher frequency means higher pitch (shrill sound); lower frequency means lower pitch (deep sound).",
            "amplitude_loudness": "Larger amplitude means louder sound; smaller amplitude means softer sound.",
            "echo_condition": "For an echo to be heard distinctly, the reflecting surface must be at least 17 m away (in air).",
            "ultrasonic": "Sound with frequency above 20,000 Hz (inaudible to humans). Used in medical imaging (ultrasound).",
            "infrasonic": "Sound with frequency below 20 Hz (inaudible to humans). Produced by earthquakes, elephants."
        },
        "notable_figures": [
            "Galileo Galilei (1564-1642) — studied the relationship between frequency and pitch",
            "Ernst Chladni (1756-1827) — 'father of acoustics', studied vibrating plates",
            "Heinrich Hertz (1857-1894) — unit of frequency named after him",
            "Thomas Edison (1847-1931) — invented the phonograph (sound recording)"
        ],
        "important_events": [
            "1665 — Galileo studied the relationship between frequency and pitch",
            "1787 — Chladni demonstrated vibrating plate patterns (Chladni figures)",
            "1831 — Joseph Plateau studied sound visually",
            "1877 — Edison invented the phonograph"
        ],
        "worked_examples": [
            {"topic": "Frequency and time period", "question": "A vibrating body has a frequency of 500 Hz. Find its time period.", "answer": "T = 1/f = 1/500 = 0.002 s = 2 ms."},
            {"topic": "Speed of sound", "question": "A sound wave has a frequency of 256 Hz and a wavelength of 1.3 m. Find its speed.", "answer": "v = f × λ = 256 × 1.3 = 332.8 m/s."},
            {"topic": "Echo", "question": "A person claps near a cliff and hears the echo after 4 s. How far is the cliff? (v = 340 m/s)", "answer": "Distance = (v × t)/2 = (340 × 4)/2 = 680 m."},
            {"topic": "Pitch and loudness", "question": "Which has a higher pitch: a man's voice or a woman's voice? Why?", "answer": "A woman's voice has a higher pitch because it has a higher frequency."}
        ],
        "exercises": [
            {"question": "How is sound produced?", "answer": "Sound is produced by vibrating bodies. The vibration sets the surrounding medium into vibration."},
            {"question": "Can sound travel through a vacuum? Why?", "answer": "No, sound cannot travel through a vacuum because it requires a medium (particles) to propagate."},
            {"question": "What is the difference between loudness and pitch?", "answer": "Loudness depends on amplitude (larger amplitude = louder); pitch depends on frequency (higher frequency = higher pitch)."},
            {"question": "What is an echo? What is the minimum distance for an echo to be heard?", "answer": "An echo is the reflection of sound. The minimum distance is about 17 m (in air at 20°C)."},
            {"question": "In which medium does sound travel fastest: solid, liquid, or gas?", "answer": "Sound travels fastest in solids, slower in liquids, and slowest in gases."},
            {"question": "What is the audible range of human hearing?", "answer": "The audible range of human hearing is 20 Hz to 20,000 Hz."},
            {"question": "What are ultrasonic and infrasonic sounds?", "answer": "Ultrasonic: frequency above 20,000 Hz. Infrasonic: frequency below 20 Hz. Both are inaudible to humans."},
            {"question": "A sound wave has a frequency of 440 Hz and travels at 340 m/s. Find its wavelength.", "answer": "λ = v/f = 340/440 = 0.77 m."}
        ],
        "key_facts": [
            "Sound is produced by vibrating bodies.",
            "Sound requires a medium to travel; it cannot travel through a vacuum.",
            "Sound travels fastest in solids and slowest in gases.",
            "The audible range of human hearing is 20 Hz to 20,000 Hz.",
            "Loudness depends on amplitude; pitch depends on frequency.",
            "The speed of sound in air at 20°C is about 343 m/s.",
            "An echo is the reflection of sound.",
            "Ultrasonic sound is used in medical imaging (ultrasound)."
        ],
        "enriched_topics": [
            {
                "topic": "Reflection of Sound and Echoes",
                "sub_topic": "Echo, Reverberation, and Applications",
                "detailed_content": "When sound hits a hard surface, it is reflected. If the reflected sound reaches the ear after 0.1 s (the persistence of hearing), it is heard as a distinct echo. The minimum distance for an echo is about 17 m (since sound travels 34 m in 0.1 s, and the distance to the surface is half). Reverberation is the multiple reflection of sound that persists even after the source stops. Concert halls are designed to control reverberation. Sound reflecting principles are used in megaphones, sounding boards, and stethoscopes. Bats and dolphins use echolocation (emitting and receiving sound) to navigate and hunt.",
                "key_concepts": ["echo", "reverberation", "persistence of hearing", "echolocation", "applications"],
                "formulas": ["Distance = (v × t)/2", "Minimum distance for echo ≈ 17 m"],
                "examples": ["Echo in a canyon or large hall", "Bats use echolocation to navigate", "Stethoscope uses multiple reflections"],
                "experiment": "Measure the speed of sound by clapping near a large wall and timing the echo. Calculate distance and speed."
            },
            {
                "topic": "Characteristics of Sound Waves",
                "sub_topic": "Frequency, Amplitude, Wavelength, and Speed",
                "detailed_content": "Sound is a longitudinal wave consisting of compressions (high pressure) and rarefactions (low pressure). The key characteristics are: frequency (number of vibrations per second, measured in Hz), amplitude (maximum displacement, determines loudness), wavelength (distance between two consecutive compressions), and speed (v = f × λ). The human ear can detect frequencies from 20 Hz to 20,000 Hz. Sounds above 20,000 Hz (ultrasonic) are used in medical imaging and cleaning; sounds below 20 Hz (infrasonic) are produced by earthquakes and some animals. Noise pollution (unwanted sound) can cause hearing loss, stress, and other health problems.",
                "key_concepts": ["longitudinal wave", "frequency", "amplitude", "wavelength", "noise pollution"],
                "formulas": ["v = f × λ", "T = 1/f"],
                "examples": ["Ultrasound: above 20,000 Hz (medical imaging)", "Infrasound: below 20 Hz (earthquakes)", "Normal speech: 85-255 Hz"],
                "experiment": "Use a tuning fork to demonstrate sound production. Strike it and touch the water surface to see vibrations."
            }
        ]
    },
    {
        "id": 5,
        "title": "Electricity and Magnetism",
        "definitions": {
            "Electricity": "A form of energy resulting from the flow of electric charge (electrons).",
            "Electric current": "The flow of electric charge through a conductor. SI unit: ampere (A).",
            "Conductor": "A material that allows electric current to flow through it easily (e.g., copper, silver).",
            "Insulator": "A material that does not allow electric current to flow through it (e.g., rubber, plastic, wood).",
            "Electric circuit": "A closed path through which electric current flows.",
            "Cell": "A device that converts chemical energy into electrical energy; provides potential difference.",
            "Battery": "A combination of two or more cells connected in series or parallel.",
            "Switch": "A device used to open or close an electric circuit.",
            "Magnet": "A material that attracts iron, nickel, and cobalt. It has two poles (north and south).",
            "Electromagnet": "A magnet produced by passing electric current through a coil of wire wrapped around a soft iron core."
        },
        "key_concepts": {
            "current_flow": "Electric current flows from the positive terminal to the negative terminal (conventional current). Electrons flow in the opposite direction.",
            "conductors_insulators": "Conductors (metals) allow current; insulators (rubber, plastic) do not. Semiconductors (silicon) are in between.",
            "series_circuit": "In a series circuit, components are connected end-to-end; the same current flows through all components.",
            "parallel_circuit": "In a parallel circuit, components are connected across the same two points; the voltage is the same across all components.",
            "magnetic_poles": "Like poles repel; unlike poles attract. The north pole points towards the Earth's geographic north.",
            "electromagnet": "An electromagnet is made by wrapping a coil around a soft iron core and passing current. It is temporary and can be switched on/off.",
            "magnetic_effect": "An electric current produces a magnetic field around it (Oersted's discovery).",
            "applications": "Electromagnets are used in electric bells, cranes, MRI machines, and relays."
        },
        "notable_figures": [
            "Hans Christian Oersted (1777-1851) — discovered the magnetic effect of electric current (1820)",
            "André-Marie Ampère (1775-1836) — founded electrodynamics; unit of current named after him",
            "Michael Faraday (1791-1867) — discovered electromagnetic induction",
            "Charles-Augustin de Coulomb (1736-1806) — studied electric force (Coulomb's law)"
        ],
        "important_events": [
            "1820 — Oersted discovered the magnetic effect of electric current",
            "1820 — Ampère formulated the laws of electrodynamics",
            "1831 — Faraday discovered electromagnetic induction",
            "1785 — Coulomb formulated the law of electric force"
        ],
        "worked_examples": [
            {"topic": "Electric circuit", "question": "What happens if a switch in a series circuit is opened?", "answer": "The circuit is broken, and current stops flowing through all components."},
            {"topic": "Magnetic poles", "question": "What happens when two north poles of magnets are brought close?", "answer": "Like poles repel, so the two north poles will repel each other."},
            {"topic": "Electromagnet", "question": "How can you make an electromagnet stronger?", "answer": "By increasing the number of turns in the coil, increasing the current, or using a soft iron core."},
            {"topic": "Magnetic effect of current", "question": "What happens when a current-carrying wire is placed near a compass?", "answer": "The compass needle deflects, showing that the current produces a magnetic field (Oersted's experiment)."}
        ],
        "exercises": [
            {"question": "What is an electric circuit? Name its main components.", "answer": "An electric circuit is a closed path for current flow. Main components: cell, conductor, switch, and load (bulb, etc.)."},
            {"question": "What is the difference between a conductor and an insulator? Give examples.", "answer": "Conductors allow current (copper, silver); insulators do not (rubber, plastic, wood)."},
            {"question": "What is an electromagnet? How is it made?", "answer": "An electromagnet is a magnet produced by passing current through a coil wrapped around a soft iron core."},
            {"question": "What is Oersted's experiment? What did it show?", "answer": "Oersted's experiment showed that a current-carrying wire deflects a compass needle, proving that current produces a magnetic field."},
            {"question": "How can you make an electromagnet stronger?", "answer": "By increasing the number of turns in the coil, increasing the current, or using a soft iron core."},
            {"question": "What is the difference between a series and a parallel circuit?", "answer": "In series, components are connected end-to-end (same current); in parallel, components are connected across the same points (same voltage)."},
            {"question": "Name two applications of electromagnets.", "answer": "Electric bells, cranes for lifting iron, MRI machines, relays, and loudspeakers."},
            {"question": "What is the SI unit of electric current?", "answer": "The SI unit of electric current is ampere (A)."}
        ],
        "key_facts": [
            "The SI unit of electric current is ampere (A).",
            "Conductors allow current to flow; insulators do not.",
            "Like magnetic poles repel; unlike poles attract.",
            "An electric current produces a magnetic field (Oersted's discovery).",
            "An electromagnet is a temporary magnet that can be switched on/off.",
            "Electromagnets are used in electric bells, cranes, and MRI machines.",
            "In a series circuit, the same current flows through all components.",
            "In a parallel circuit, the voltage is the same across all components."
        ],
        "enriched_topics": [
            {
                "topic": "Magnetic Effect of Electric Current",
                "sub_topic": "Oersted's Discovery and Electromagnets",
                "detailed_content": "In 1820, Hans Christian Oersted discovered that a current-carrying wire deflects a compass needle, proving that electric current produces a magnetic field. This discovery led to the development of electromagnets, which are magnets produced by passing current through a coil. Electromagnets are temporary (only magnetic when current flows) and can be made stronger by increasing the number of turns, increasing the current, or using a soft iron core. They are used in electric bells, cranes for lifting heavy iron objects, MRI machines in hospitals, relays, and loudspeakers. The principle of electromagnetic induction (Faraday's discovery) is the basis for electric generators and transformers.",
                "key_concepts": ["magnetic effect", "Oersted's experiment", "electromagnet", "applications", "electromagnetic induction"],
                "formulas": [],
                "examples": ["Electric bell uses an electromagnet", "Cranes use electromagnets to lift iron", "MRI machines use strong electromagnets"],
                "experiment": "Make a simple electromagnet by wrapping insulated copper wire around an iron nail and connecting it to a battery. Test how many paperclips it can pick up."
            },
            {
                "topic": "Electric Circuits — Series and Parallel",
                "sub_topic": "Connecting Components in a Circuit",
                "detailed_content": "An electric circuit is a closed path through which current flows. Components can be connected in series or parallel. In a series circuit, components are connected end-to-end; the same current flows through all, but if one component fails, the entire circuit breaks. In a parallel circuit, components are connected across the same two points; the voltage is the same across all, and if one component fails, others continue to work. Household wiring uses parallel circuits so that appliances can be used independently. Series circuits are used in decorative lights (old-style) and in devices where the same current is needed through all components.",
                "key_concepts": ["series circuit", "parallel circuit", "household wiring", "current", "voltage"],
                "formulas": ["Series: I is same, V = V₁ + V₂", "Parallel: V is same, I = I₁ + I₂"],
                "examples": ["Household wiring: parallel (appliances work independently)", "Old decorative lights: series (one fails, all go off)"],
                "experiment": "Build a series and a parallel circuit with two bulbs. Observe what happens when one bulb is removed in each case."
            }
        ]
    },
    {
        "id": 6,
        "title": "Force and Pressure",
        "definitions": {
            "Force": "A push or pull that can change the state of motion or shape of an object. SI unit: newton (N).",
            "Contact force": "A force that acts when two objects are in physical contact (e.g., friction, muscular force).",
            "Non-contact force": "A force that acts without physical contact (e.g., gravity, magnetic force, electrostatic force).",
            "Friction": "A force that opposes the relative motion between two surfaces in contact.",
            "Gravity": "The force of attraction between two masses; the Earth's gravity pulls objects towards its centre.",
            "Weight": "The force with which the Earth attracts an object. Weight = mass × gravitational acceleration (W = mg).",
            "Pressure": "The force applied per unit area. Pressure = Force / Area. SI unit: pascal (Pa).",
            "Atmospheric pressure": "The pressure exerted by the weight of the air in the atmosphere.",
            "Thrust": "The force applied perpendicular to a surface.",
            "Buoyancy": "The upward force exerted by a fluid on an object immersed in it."
        },
        "key_concepts": {
            "effects_of_force": "A force can change the speed, direction, or shape of an object.",
            "contact_forces": "Muscular force, friction, and normal force are contact forces.",
            "non_contact_forces": "Gravitational, magnetic, and electrostatic forces are non-contact forces.",
            "friction": "Friction opposes motion; it depends on the nature of surfaces and the normal force. It can be static, sliding, or rolling.",
            "gravity": "Every object attracts every other object. The Earth's gravity gives weight to objects (g = 9.8 m/s²).",
            "pressure_formula": "Pressure = Force / Area. Smaller area means greater pressure for the same force.",
            "atmospheric_pressure": "The atmosphere exerts pressure on all objects. At sea level, it is about 101,325 Pa (1 atm).",
            "buoyancy": "A fluid exerts an upward force (buoyancy) on immersed objects. If buoyancy > weight, the object floats."
        },
        "notable_figures": [
            "Isaac Newton (1643-1727) — formulated the laws of motion and universal gravitation",
            "Galileo Galilei (1564-1642) — studied free fall and inertia",
            "Blaise Pascal (1623-1662) — studied fluid pressure (Pascal's law)",
            "Evangelista Torricelli (1608-1647) — invented the barometer, measured atmospheric pressure"
        ],
        "important_events": [
            "1687 — Newton published the Principia (laws of motion and gravitation)",
            "1643 — Torricelli invented the barometer",
            "1650s — Pascal formulated the law of fluid pressure",
            "1638 — Galileo studied free fall and inertia"
        ],
        "worked_examples": [
            {"topic": "Pressure calculation", "question": "A force of 100 N is applied on an area of 2 m². Find the pressure.", "answer": "Pressure = Force / Area = 100 / 2 = 50 Pa."},
            {"topic": "Weight calculation", "question": "Find the weight of a 10 kg object on Earth (g = 9.8 m/s²).", "answer": "Weight = mg = 10 × 9.8 = 98 N."},
            {"topic": "Friction", "question": "Why is it harder to push a heavy box than a light one?", "answer": "Friction depends on the normal force (weight). A heavier box has more friction, making it harder to push."},
            {"topic": "Atmospheric pressure", "question": "Why does a suction cup stick to a wall?", "answer": "When pressed, air is pushed out, creating a low-pressure area. Atmospheric pressure pushes the cup against the wall."}
        ],
        "exercises": [
            {"question": "What is force? What are its effects?", "answer": "Force is a push or pull. It can change the speed, direction, or shape of an object."},
            {"question": "What is the difference between contact and non-contact forces? Give examples.", "answer": "Contact forces require physical contact (friction, muscular force). Non-contact forces act without contact (gravity, magnetic force)."},
            {"question": "What is friction? What are its types?", "answer": "Friction opposes relative motion. Types: static, sliding, and rolling friction."},
            {"question": "What is pressure? Write its formula and SI unit.", "answer": "Pressure is force per unit area. Formula: P = F/A. SI unit: pascal (Pa)."},
            {"question": "Why do sharp knives cut better than blunt ones?", "answer": "A sharp knife has a smaller area, so for the same force, the pressure is greater, making it cut better."},
            {"question": "What is atmospheric pressure? What is its value at sea level?", "answer": "Atmospheric pressure is the pressure exerted by the air. At sea level, it is about 101,325 Pa (1 atm)."},
            {"question": "What is buoyancy? Why does a ship float?", "answer": "Buoyancy is the upward force exerted by a fluid. A ship floats because the buoyant force equals its weight."},
            {"question": "Find the pressure when a force of 200 N acts on an area of 4 m².", "answer": "P = F/A = 200/4 = 50 Pa."}
        ],
        "key_facts": [
            "The SI unit of force is newton (N).",
            "The SI unit of pressure is pascal (Pa) = N/m².",
            "Force can change the speed, direction, or shape of an object.",
            "Friction opposes motion and depends on the nature of surfaces.",
            "Pressure is inversely proportional to area (P = F/A).",
            "Atmospheric pressure at sea level is about 101,325 Pa.",
            "Buoyancy is the upward force exerted by a fluid.",
            "Weight = mass × gravitational acceleration (W = mg)."
        ],
        "enriched_topics": [
            {
                "topic": "Pressure and Its Applications",
                "sub_topic": "Force, Area, and Real-World Examples",
                "detailed_content": "Pressure is the force applied per unit area (P = F/A). For the same force, a smaller area produces greater pressure. This explains why sharp knives cut better (small area = high pressure), why nails have pointed tips, and why trucks have wide tyres (large area = low pressure to avoid sinking). Atmospheric pressure decreases with altitude. Torricelli's barometer measures it. Pascal's law states that pressure applied to a confined fluid is transmitted equally in all directions; this is the basis of hydraulic systems (car brakes, hydraulic press). Buoyancy explains why objects float or sink: if buoyant force > weight, the object floats.",
                "key_concepts": ["pressure", "P = F/A", "atmospheric pressure", "Pascal's law", "buoyancy"],
                "formulas": ["P = F/A", "W = mg", "1 atm = 101,325 Pa"],
                "examples": ["Sharp knife: small area = high pressure", "Truck tyres: wide = low pressure", "Hydraulic press: Pascal's law"],
                "experiment": "Press a pencil between your fingers — the pointed end hurts more (smaller area = higher pressure). Measure and compare."
            },
            {
                "topic": "Friction — Friend and Foe",
                "sub_topic": "Types, Advantages, and Disadvantages",
                "detailed_content": "Friction is a force that opposes relative motion between surfaces. It is a 'necessary evil' — we need it to walk, write, and stop vehicles, but it also causes wear and energy loss. Types: static (prevents motion), sliding (during motion), and rolling (between rolling objects, least friction). Friction depends on the nature of surfaces and the normal force. It can be reduced by lubrication, polishing, or using ball bearings. It can be increased by using rough surfaces or treads (tyres, shoes). Streamlining reduces air resistance (a form of friction). Understanding friction is crucial in engineering, transportation, and everyday life.",
                "key_concepts": ["friction", "static/sliding/rolling", "lubrication", "wear and tear", "streamlining"],
                "formulas": ["f = μN (friction = coefficient × normal force)"],
                "examples": ["Walking: friction between feet and ground", "Car brakes: friction stops the wheels", "Ball bearings: reduce friction in machines"],
                "experiment": "Pull a block with a spring balance on different surfaces (wood, glass, sandpaper). Compare the force needed to overcome friction."
            }
        ]
    },
    {
        "id": 7,
        "title": "Stars and the Solar System",
        "definitions": {
            "Star": "A huge ball of hot, glowing gases (mainly hydrogen and helium) that produces its own light and heat.",
            "Solar System": "The Sun and all the celestial bodies that orbit around it (planets, moons, asteroids, comets).",
            "Planet": "A celestial body that orbits the Sun, is spherical, and has cleared its orbit of other debris.",
            "Moon (Satellite)": "A natural body that orbits a planet. The Moon is Earth's natural satellite.",
            "Asteroid": "A small rocky body orbiting the Sun, mostly found in the asteroid belt between Mars and Jupiter.",
            "Comet": "A celestial body of ice, dust, and rock that develops a tail when near the Sun.",
            "Meteor": "A small piece of debris that burns up in Earth's atmosphere (shooting star).",
            "Meteorite": "A meteor that survives passage through the atmosphere and lands on Earth's surface.",
            "Galaxy": "A huge system of stars, gas, and dust held together by gravity. The Milky Way is our galaxy.",
            "Constellation": "A group of stars that forms a recognizable pattern in the sky (e.g., Ursa Major, Orion)."
        },
        "key_concepts": {
            "sun": "The Sun is the centre of the Solar System; it provides light and heat. It is about 4.6 billion years old.",
            "planets": "There are 8 planets: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune (in order from the Sun).",
            "inner_outer": "Inner (terrestrial) planets: Mercury, Venus, Earth, Mars (rocky). Outer (Jovian) planets: Jupiter, Saturn, Uranus, Neptune (gaseous).",
            "earth": "Earth is the only known planet with life; it has liquid water, an atmosphere, and suitable temperature.",
            "moon_phases": "The Moon shows phases (new, crescent, quarter, full) due to its position relative to the Earth and Sun.",
            "eclipse": "Solar eclipse (Moon blocks the Sun); Lunar eclipse (Earth's shadow falls on the Moon).",
            "asteroid_belt": "Located between Mars and Jupiter; contains millions of asteroids.",
            "saturn_rings": "Saturn has prominent rings made of ice and rock particles."
        },
        "notable_figures": [
            "Nicolaus Copernicus (1473-1543) — proposed the heliocentric model (Sun-centred)",
            "Galileo Galilei (1564-1642) — used the telescope to observe planets and moons",
            "Johannes Kepler (1571-1630) — formulated the laws of planetary motion",
            "Isaac Newton (1643-1727) — explained planetary motion with the law of gravitation"
        ],
        "important_events": [
            "1543 — Copernicus published the heliocentric model",
            "1609 — Galileo used the telescope to observe the heavens",
            "1619 — Kepler published his third law of planetary motion",
            "1969 — Apollo 11 landed the first humans (Neil Armstrong, Buzz Aldrin) on the Moon"
        ],
        "worked_examples": [
            {"topic": "Planets order", "question": "Name the planets in order from the Sun.", "answer": "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune."},
            {"topic": "Solar eclipse", "question": "When does a solar eclipse occur?", "answer": "A solar eclipse occurs when the Moon comes between the Sun and the Earth, blocking the Sun's light."},
            {"topic": "Moon phases", "question": "Why do we see different phases of the Moon?", "answer": "The Moon's phases are caused by its changing position relative to the Earth and Sun, showing different illuminated parts."},
            {"topic": "Stars vs Planets", "question": "How can you distinguish a star from a planet in the sky?", "answer": "Stars twinkle (due to atmospheric refraction); planets do not twinkle and appear as steady points of light."}
        ],
        "exercises": [
            {"question": "What is the Solar System? Name its main components.", "answer": "The Solar System consists of the Sun and all celestial bodies orbiting it: 8 planets, moons, asteroids, comets, and meteoroids."},
            {"question": "Name the 8 planets in order from the Sun.", "answer": "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune."},
            {"question": "What is the difference between inner and outer planets?", "answer": "Inner (terrestrial) planets are rocky (Mercury, Venus, Earth, Mars); outer (Jovian) planets are gaseous (Jupiter, Saturn, Uranus, Neptune)."},
            {"question": "Why is Earth called the 'blue planet'?", "answer": "Earth is called the blue planet because about 71% of its surface is covered with water."},
            {"question": "What is the difference between a meteor and a meteorite?", "answer": "A meteor burns up in the atmosphere (shooting star); a meteorite survives and lands on Earth's surface."},
            {"question": "When does a lunar eclipse occur?", "answer": "A lunar eclipse occurs when the Earth comes between the Sun and the Moon, casting its shadow on the Moon."},
            {"question": "What is a constellation? Name two.", "answer": "A constellation is a group of stars forming a pattern. Examples: Ursa Major (Great Bear), Orion, Cassiopeia."},
            {"question": "Why do stars appear to twinkle but planets do not?", "answer": "Stars are far away and appear as point sources; their light is refracted by the atmosphere, causing twinkling. Planets are closer and appear as small discs, so they don't twinkle."}
        ],
        "key_facts": [
            "The Sun is the centre of the Solar System.",
            "There are 8 planets in the Solar System.",
            "Earth is the only known planet with life.",
            "The Moon is Earth's only natural satellite.",
            "A solar eclipse occurs when the Moon blocks the Sun.",
            "A lunar eclipse occurs when Earth's shadow falls on the Moon.",
            "The asteroid belt is between Mars and Jupiter.",
            "Saturn has prominent rings made of ice and rock."
        ],
        "enriched_topics": [
            {
                "topic": "The Planets of the Solar System",
                "sub_topic": "Characteristics and Order",
                "detailed_content": "The Solar System has 8 planets orbiting the Sun. The inner (terrestrial) planets — Mercury, Venus, Earth, Mars — are rocky and smaller. The outer (Jovian) planets — Jupiter, Saturn, Uranus, Neptune — are gaseous and much larger. Mercury is the closest and hottest (day) planet; Neptune is the farthest and coldest. Venus is the hottest planet overall (due to greenhouse effect). Earth is the only known planet with life, with liquid water and a protective atmosphere. Jupiter is the largest planet; Saturn has beautiful rings. Pluto was reclassified as a 'dwarf planet' in 2006 by the International Astronomical Union (IAU).",
                "key_concepts": ["planets", "terrestrial", "Jovian", "dwarf planet", "characteristics"],
                "formulas": [],
                "examples": ["Mercury: closest to Sun, no atmosphere", "Venus: hottest planet (greenhouse effect)", "Jupiter: largest planet", "Saturn: prominent rings"],
                "experiment": "Create a model of the Solar System showing the relative positions and sizes of the 8 planets. Research one fact about each."
            },
            {
                "topic": "Eclipses and Moon Phases",
                "sub_topic": "Celestial Alignments and Observations",
                "detailed_content": "Eclipses occur due to the alignment of the Sun, Earth, and Moon. A solar eclipse happens when the Moon comes between the Sun and Earth, blocking the Sun's light (only visible from a small area). A lunar eclipse happens when Earth comes between the Sun and Moon, casting its shadow on the Moon (visible from the entire night side of Earth). The Moon shows phases (new, waxing crescent, first quarter, waxing gibbous, full, waning gibbous, last quarter, waning crescent) due to its position relative to the Earth and Sun. A full moon occurs when the Moon is on the opposite side of Earth from the Sun; a new moon when it is between Earth and the Sun. Understanding these patterns is essential for calendars, navigation, and astronomy.",
                "key_concepts": ["solar eclipse", "lunar eclipse", "moon phases", "alignment", "observation"],
                "formulas": [],
                "examples": ["Solar eclipse: Moon between Sun and Earth", "Lunar eclipse: Earth between Sun and Moon", "Full moon: Moon opposite the Sun"],
                "experiment": "Observe and record the Moon's phase every night for a month. Draw the phases and note the dates of full and new moons."
            }
        ]
    }
]

metadata = {
    "board": "ICSE",
    "class": 8,
    "subject": "Physics",
    "textbook": "Concise Physics - 8 (Selina Publishers)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(chapters),
    "description": "Exhaustive chapter-level content with definitions, key concepts, notable figures, important events, worked examples, exercises, and enriched topics for ICSE Class 8 Physics RAG system",
    "enriched_topics_added": len(chapters) * 2,
    "enrichment_date": "2026-12-03"
}

dataset = {"metadata": metadata, "chapters": chapters}

complete_path = f"{OUT}/icse_class8_physics_complete.json"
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
            "type": "worked_example", "term": ex.get("topic", ""), "content": f"{ex.get('question', '')} → {ex.get('answer', '')}",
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

rag_path = f"{OUT}/icse_class8_physics_rag.csv"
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

enriched_path = f"{OUT}/icse_class8_physics_enriched_rag.csv"
with open(enriched_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

print(f"✓ Complete JSON: {complete_path} ({os.path.getsize(complete_path)} bytes)")
print(f"✓ RAG CSV: {rag_path} ({os.path.getsize(rag_path)} bytes, {len(rag_rows)} rows)")
print(f"✓ Enriched CSV: {enriched_path} ({os.path.getsize(enriched_path)} bytes, {len(enriched_rows)} rows)")
print(f"✓ Total chapters: {len(chapters)}")
