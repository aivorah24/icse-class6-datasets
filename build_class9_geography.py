#!/usr/bin/env python3
"""
Build ICSE Class 9 Geography dataset in the same format as Class 6/7/8.
Generates:
  - class9/geography/icse_class9_geography_complete.json
  - class9/geography/icse_class9_geography_rag.csv
  - class9/geography/icse_class9_geography_enriched_rag.csv
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class9/geography")
OUT.mkdir(parents=True, exist_ok=True)

# ============================================================
# CHAPTER DATA — ICSE Class 9 Geography (Voyage / Ratna Sagar)
# ============================================================

CHAPTERS = [
    {
        "id": 1,
        "title": "Earth as a Planet",
        "definitions": {
            "Planet": "A celestial body that orbits the Sun, is spherical in shape, and has cleared its orbital path of other debris.",
            "Earth": "The third planet from the Sun and the only known planet to support life, with liquid water, an oxygen-rich atmosphere, and suitable temperature.",
            "Solar System": "The Sun and all the celestial bodies (planets, moons, asteroids, comets) that orbit around it.",
            "Galaxy": "A massive system of stars, gas, dust, and dark matter bound together by gravity. The Milky Way is our galaxy.",
            "Universe": "The totality of all space, time, matter, and energy, including all galaxies and everything within them.",
            "Geoid": "The true shape of the Earth — an oblate spheroid that is slightly flattened at the poles and bulging at the equator.",
            "Equator": "An imaginary line circling the Earth at 0° latitude, dividing it into Northern and Southern Hemispheres.",
            "Axis": "An imaginary line passing through the North and South Poles around which the Earth rotates.",
            "Hemisphere": "Half of the Earth, divided by the Equator (Northern/Southern) or the Prime Meridian (Eastern/Western).",
            "Satellite": "A celestial body that orbits a planet. The Moon is Earth's natural satellite.",
            "Astronomy": "The scientific study of celestial objects, space, and the universe as a whole.",
            "Big Bang Theory": "The prevailing cosmological model explaining the origin of the universe from a singularity about 13.8 billion years ago.",
            "Light Year": "The distance light travels in one year, approximately 9.46 trillion km. Used to measure astronomical distances.",
            "Asteroid": "A small rocky body orbiting the Sun, mostly found in the asteroid belt between Mars and Jupiter.",
            "Comet": "A icy celestial body that develops a glowing tail when it approaches the Sun."
        },
        "key_concepts": {
            "earth_position": "Earth is the 3rd planet from the Sun, at an average distance of 150 million km (1 AU).",
            "earth_shape": "Earth is a geoid — slightly flattened at the poles (6,357 km radius) and bulging at the equator (6,378 km radius).",
            "earth_size": "Earth's circumference at the equator is about 40,075 km; surface area is about 510 million sq km.",
            "habitable_planet": "Earth supports life due to: suitable distance from Sun, liquid water, oxygen-rich atmosphere, and moderate temperature.",
            "solar_system_order": "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune (8 planets).",
            "milky_way": "Our galaxy, the Milky Way, is a spiral galaxy containing 100-400 billion stars including the Sun.",
            "age_of_earth": "Earth is approximately 4.54 billion years old.",
            "day_night": "Caused by Earth's rotation on its axis (24 hours).",
            "seasons": "Caused by Earth's revolution around the Sun (365.25 days) and the 23.5° tilt of its axis."
        },
        "notable_figures": [
            "Aristotle (384-322 BC) - First to propose Earth is spherical based on lunar eclipses",
            "Eratosthenes (276-194 BC) - Calculated Earth's circumference with remarkable accuracy",
            "Nicolaus Copernicus (1473-1543) - Proposed the heliocentric model (Sun-centered)",
            "Galileo Galilei (1564-1642) - Supported heliocentrism with telescopic observations",
            "Edwin Hubble (1889-1953) - Discovered the universe is expanding"
        ],
        "important_events": [
            "c. 240 BC - Eratosthenes calculates Earth's circumference",
            "1543 - Copernicus publishes heliocentric theory",
            "1610 - Galileo observes Jupiter's moons, supporting heliocentrism",
            "1957 - Sputnik 1, first artificial satellite, launched by USSR",
            "1969 - Apollo 11 lands first humans on the Moon",
            "2021 - James Webb Space Telescope launched to study the early universe"
        ],
        "worked_examples": [
            "Why is Earth called the Blue Planet? Because about 71% of its surface is covered by water, giving it a blue appearance from space.",
            "What is the difference between a planet and a satellite? A planet orbits the Sun; a satellite orbits a planet.",
            "Why is Earth the only known planet with life? It has liquid water, oxygen-rich atmosphere, suitable temperature, and protective magnetic field.",
            "What is a light year? The distance light travels in one year (about 9.46 trillion km)."
        ],
        "exercises": [
            {"question": "Why is Earth called the Blue Planet?", "answer": "Because about 71% of its surface is covered by water."},
            {"question": "What is the shape of the Earth?", "answer": "A geoid — an oblate spheroid, slightly flattened at the poles and bulging at the equator."},
            {"question": "Name the eight planets in order from the Sun.", "answer": "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune."},
            {"question": "What is the difference between rotation and revolution?", "answer": "Rotation is Earth spinning on its axis (24 hours, causes day/night); revolution is Earth orbiting the Sun (365.25 days, causes seasons)."},
            {"question": "What is a galaxy? Name our galaxy.", "answer": "A massive system of stars, gas, and dust bound by gravity. Our galaxy is the Milky Way."},
            {"question": "How old is the Earth?", "answer": "Approximately 4.54 billion years old."},
            {"question": "What is the Equator?", "answer": "An imaginary line at 0° latitude dividing Earth into Northern and Southern Hemispheres."},
            {"question": "Why does Earth support life?", "answer": "Suitable distance from Sun, liquid water, oxygen-rich atmosphere, moderate temperature, and magnetic field."},
            {"question": "What is a light year?", "answer": "The distance light travels in one year, about 9.46 trillion km."},
            {"question": "What is the difference between a meteor and a meteorite?", "answer": "A meteor burns up in the atmosphere (shooting star); a meteorite survives and reaches the ground."}
        ],
        "key_facts": [
            "Earth is the only planet not named after a Greek or Roman god.",
            "Earth's rotation is gradually slowing by about 17 milliseconds per century.",
            "The Moon is moving away from Earth at about 3.8 cm per year.",
            "Earth's atmosphere extends up to about 10,000 km above the surface.",
            "The Great Red Spot on Jupiter is a storm larger than Earth.",
            "Venus is the hottest planet (462°C) despite Mercury being closer to the Sun.",
            "Earth's magnetic field protects it from harmful solar radiation.",
            "One astronomical unit (1 AU) = average distance from Earth to Sun = 150 million km."
        ],
        "enriched_topics": [
            {
                "topic": "Origin of the Earth and Universe",
                "sub_topic": "How the Universe, Galaxy, and Earth Formed",
                "detailed_content": "The Big Bang Theory states the universe began about 13.8 billion years ago from an extremely hot, dense singularity. It expanded and cooled, forming subatomic particles, atoms, and eventually stars and galaxies. Our Solar System formed about 4.6 billion years ago from a rotating cloud of gas and dust (solar nebula). The Sun formed at the center, and planets formed from the remaining material through accretion. Earth's Moon likely formed when a Mars-sized body collided with early Earth (Giant Impact Hypothesis).",
                "key_concepts": ["Big Bang", "solar nebula", "accretion", "Giant Impact Hypothesis", "Milky Way", "solar system formation"],
                "formulas": [],
                "examples": [
                    "Big Bang - 13.8 billion years ago, origin of the universe",
                    "Solar System formation - 4.6 billion years ago from solar nebula",
                    "Moon formation - Giant Impact Hypothesis, a Mars-sized body collided with Earth"
                ],
                "experiment": "Create a model of the Solar System using balls of different sizes to represent planets. Place the Sun (largest) at the center and arrange planets in correct order with proportional distances."
            }
        ]
    },
    {
        "id": 2,
        "title": "Geographic Grid: Latitudes and Longitudes",
        "definitions": {
            "Latitude": "Angular distance north or south of the Equator, measured in degrees (0° to 90°). Lines of latitude are called parallels.",
            "Longitude": "Angular distance east or west of the Prime Meridian, measured in degrees (0° to 180°). Lines of longitude are called meridians.",
            "Equator": "The imaginary line at 0° latitude, dividing Earth into Northern and Southern Hemispheres. It is the longest parallel.",
            "Prime Meridian": "The line of 0° longitude passing through Greenwich, London. Divides Earth into Eastern and Western Hemispheres.",
            "Parallel": "A circle of latitude parallel to the Equator. Parallels decrease in length from Equator to Poles.",
            "Meridian": "A half-circle line of longitude running from North Pole to South Pole. All meridians are of equal length.",
            "Tropic of Cancer": "The parallel at 23.5° N latitude, marking the northernmost point where the Sun can be directly overhead.",
            "Tropic of Capricorn": "The parallel at 23.5° S latitude, marking the southernmost point where the Sun can be directly overhead.",
            "Arctic Circle": "The parallel at 66.5° N latitude, marking the southernmost point where the Sun does not set on the summer solstice.",
            "Antarctic Circle": "The parallel at 66.5° S latitude, marking the northernmost point where the Sun does not set on the summer solstice.",
            "Grid": "The network of latitudes and longitudes used to locate any point on Earth's surface.",
            "International Date Line": "The line at approximately 180° longitude where the date changes as one crosses it.",
            "GMT": "Greenwich Mean Time, the time at the Prime Meridian (0° longitude), used as the world's time reference.",
            "IST": "Indian Standard Time, based on 82.5° E longitude, 5 hours 30 minutes ahead of GMT.",
            "Coordinates": "The pair of latitude and longitude values that uniquely identify a location on Earth."
        },
        "key_concepts": {
            "latitude_range": "0° at Equator to 90° N (North Pole) and 90° S (South Pole).",
            "longitude_range": "0° at Prime Meridian to 180° E and 180° W (International Date Line).",
            "parallels_shape": "Parallels are complete circles; they are longest at the Equator and shrink to points at the Poles.",
            "meridians_shape": "Meridians are semi-circles; all are equal in length and converge at the Poles.",
            "time_and_longitude": "Earth rotates 360° in 24 hours, so 1° of longitude = 4 minutes of time difference.",
            "standard_meridian_india": "82.5° E passing through Allahabad (Prayagraj) is India's standard meridian.",
            "torrid_zone": "Between Tropic of Cancer and Tropic of Capricorn (23.5° N to 23.5° S) — receives direct sunlight.",
            "temperate_zones": "Between Tropics and Circles (23.5°-66.5° in both hemispheres) — moderate climate.",
            "frigid_zones": "Between Circles and Poles (66.5°-90° in both hemispheres) — very cold, low sunlight.",
            "hemispheres": "Northern (0-90° N), Southern (0-90° S), Eastern (0-180° E), Western (0-180° W)."
        },
        "notable_figures": [
            "Eratosthenes (276-199 BC) - First to calculate Earth's circumference and proposed latitude/longitude system",
            "Claudius Ptolemy (100-170 AD) - Created detailed maps using latitude and longitude",
            "John Harrison (1693-1776) - Invented the marine chronometer for determining longitude at sea",
            "Ferdinand Magellan (1480-1521) - First circumnavigation, proving Earth is round"
        ],
        "important_events": [
            "c. 200 BC - Eratosthenes proposes latitude/longitude system",
            "140 AD - Ptolemy publishes Geographia with coordinate grid",
            "1761 - John Harrison's H4 chronometer solves the longitude problem",
            "1884 - International Meridian Conference establishes Greenwich as Prime Meridian",
            "1947 - India adopts 82.5° E as its Standard Meridian for IST"
        ],
        "worked_examples": [
            "What is the latitude of the Tropic of Cancer? 23.5° N.",
            "If it is 12:00 noon at Greenwich (0°), what time is it at 82.5° E? 12:00 + (82.5 × 4 min) = 12:00 + 5:30 = 5:30 PM.",
            "Which parallel divides Earth into two equal halves? The Equator (0° latitude).",
            "What is the difference between a parallel and a meridian? Parallels run east-west (latitude); meridians run north-south (longitude)."
        ],
        "exercises": [
            {"question": "What is the difference between latitude and longitude?", "answer": "Latitude measures distance north/south of the Equator (0-90°); longitude measures distance east/west of the Prime Meridian (0-180°)."},
            {"question": "Name the five major lines of latitude.", "answer": "Equator (0°), Tropic of Cancer (23.5° N), Tropic of Capricorn (23.5° S), Arctic Circle (66.5° N), Antarctic Circle (66.5° S)."},
            {"question": "What is the Prime Meridian? Where does it pass?", "answer": "The line of 0° longitude. It passes through Greenwich, London."},
            {"question": "How is time related to longitude?", "answer": "Earth rotates 360° in 24 hours, so 1° of longitude = 4 minutes of time difference."},
            {"question": "What is IST? On which meridian is it based?", "answer": "Indian Standard Time, based on 82.5° E longitude, 5 hours 30 minutes ahead of GMT."},
            {"question": "What are the three heat zones of the Earth?", "answer": "Torrid Zone (between Tropics), Temperate Zones (between Tropics and Circles), Frigid Zones (between Circles and Poles)."},
            {"question": "What is the International Date Line?", "answer": "The line at approximately 180° longitude where the date changes as one crosses it."},
            {"question": "Why do meridians converge at the Poles?", "answer": "Because they are semi-circles running from North to South Pole, so they meet at both Poles."},
            {"question": "What is the length of the Equator?", "answer": "Approximately 40,075 km."},
            {"question": "If it is 12:00 noon at Greenwich, what is the time at 180° E?", "answer": "12:00 + (180 × 4 min) = 12:00 + 12:00 = 12:00 midnight (next day)."}
        ],
        "key_facts": [
            "The Equator is the only parallel that is a great circle.",
            "There are 181 parallels (90 N + 90 S + 1 Equator) if measured at 1° intervals.",
            "There are 360 meridians (180 E + 180 W).",
            "Greenwich Mean Time (GMT) is the world's reference time.",
            "India spans about 30° of latitude (8° N to 37° N) and 30° of longitude (68° E to 97° E).",
            "The Tropic of Cancer passes through 8 Indian states.",
            "A degree of latitude is approximately 111 km everywhere on Earth.",
            "The International Date Line zigzags to avoid splitting countries and island groups."
        ],
        "enriched_topics": [
            {
                "topic": "Time Zones and Standard Time",
                "sub_topic": "How the World Divides Time Based on Longitude",
                "detailed_content": "The Earth is divided into 24 time zones, each spanning 15° of longitude (360° ÷ 24 = 15°). Each time zone differs by 1 hour. As you move east, time advances; as you move west, time goes back. Countries with large east-west extent (like USA, Russia, India) adopt a standard meridian for uniform time. India uses 82.5° E (5:30 ahead of GMT). Crossing the International Date Line (180°) from west to east subtracts a day; crossing from east to west adds a day. This prevents date confusion for travelers.",
                "key_concepts": ["time zones", "standard meridian", "International Date Line", "GMT", "IST", "15° per hour"],
                "formulas": ["Time difference = Longitude difference × 4 minutes"],
                "examples": [
                    "India IST = 82.5° E × 4 min = 330 min = 5:30 ahead of GMT",
                    "USA spans 6 time zones (Eastern to Hawaii-Aleutian)",
                    "Crossing Date Line west to east: gain a day; east to west: lose a day"
                ],
                "experiment": "Create a globe with strings representing meridians. Mark 24 time zones (each 15° apart). Show how time changes as you move from one zone to another."
            }
        ]
    },
    {
        "id": 3,
        "title": "Rotation and Revolution",
        "definitions": {
            "Rotation": "The spinning of Earth on its axis from west to east, taking approximately 24 hours (23h 56m 4s).",
            "Revolution": "The movement of Earth around the Sun in an elliptical orbit, taking 365.25 days (one year).",
            "Axis": "An imaginary line passing through the North and South Poles, tilted at 23.5° to the perpendicular of Earth's orbital plane.",
            "Day": "The period of one complete rotation of Earth (24 hours), consisting of daylight and darkness.",
            "Year": "The period of one complete revolution of Earth around the Sun (365.25 days).",
            "Leap Year": "A year with 366 days (February has 29 days) occurring every 4 years to account for the extra 0.25 day.",
            "Solstice": "When the Sun is at its greatest distance from the Equator. Summer solstice (longest day) and Winter solstice (shortest day).",
            "Equinox": "When the Sun is directly above the Equator, and day and night are approximately equal everywhere (20-23 March and 22-23 September).",
            "Orbit": "The elliptical path Earth follows around the Sun.",
            "Perihelion": "The point in Earth's orbit closest to the Sun (around January 3, 147 million km).",
            "Aphelion": "The point in Earth's orbit farthest from the Sun (around July 4, 152 million km).",
            "Axial Tilt": "The 23.5° angle between Earth's axis and the perpendicular to its orbital plane, responsible for seasons.",
            "Coriolis Effect": "The apparent deflection of moving objects (wind, ocean currents) due to Earth's rotation.",
            "Dawn": "The period of partial darkness before sunrise when the Sun is below the horizon but light scatters in the atmosphere.",
            "Dusk": "The period of partial darkness after sunset, also called twilight."
        },
        "key_concepts": {
            "rotation_period": "23 hours 56 minutes 4 seconds (sidereal day); 24 hours (solar day).",
            "rotation_direction": "West to east (counterclockwise when viewed from above the North Pole).",
            "revolution_period": "365.25 days (one tropical year).",
            "revolution_orbit": "Elliptical, with Sun at one focus. Earth's distance from Sun varies between 147 and 152 million km.",
            "seasons_cause": "Caused by the 23.5° axial tilt combined with revolution, not by distance from the Sun.",
            "summer_solstice": "June 21: Northern Hemisphere tilted toward Sun (longest day); Southern Hemisphere has winter.",
            "winter_solstice": "December 22: Southern Hemisphere tilted toward Sun; Northern Hemisphere has winter (shortest day).",
            "equinoxes": "March 21 and September 23: Sun directly over Equator; equal day and night everywhere.",
            "coriolis_effect": "Objects deflect to the right in Northern Hemisphere, to the left in Southern Hemisphere.",
            "day_night_cycle": "Rotation causes the cycle of day and night; the side facing the Sun has day, the opposite has night."
        },
        "notable_figures": [
            "Nicolaus Copernicus (1473-1543) - Heliocentric model explaining Earth's rotation and revolution",
            "Johannes Kepler (1571-1630) - Laws of planetary motion describing elliptical orbits",
            "Galileo Galilei (1564-1642) - Observational evidence for Earth's motion",
            "Jean-Bernard Léon Foucault (1819-1868) - Demonstrated Earth's rotation with the Foucault pendulum"
        ],
        "important_events": [
            "1543 - Copernicus publishes heliocentric theory",
            "1609 - Kepler publishes first two laws of planetary motion",
            "1610 - Galileo observes phases of Venus, supporting heliocentrism",
            "1851 - Foucault demonstrates Earth's rotation with pendulum",
            "1582 - Gregorian calendar introduced, establishing leap year rules"
        ],
        "worked_examples": [
            "Why do we have leap years? Because Earth's revolution takes 365.25 days; the extra 0.25 day accumulates to 1 day every 4 years.",
            "Why is it summer in the Northern Hemisphere in June? Because the Northern Hemisphere is tilted toward the Sun on June 21 (summer solstice).",
            "What causes day and night? Earth's rotation on its axis — the side facing the Sun has day, the opposite side has night.",
            "Why do seasons occur? Due to Earth's 23.5° axial tilt combined with its revolution around the Sun."
        ],
        "exercises": [
            {"question": "What is the difference between rotation and revolution?", "answer": "Rotation is Earth spinning on its axis (24 hours, causes day/night); revolution is Earth orbiting the Sun (365.25 days, causes seasons)."},
            {"question": "What is a leap year? Why do we have them?", "answer": "A year with 366 days (Feb 29). We have them because Earth's revolution takes 365.25 days; the extra 0.25 day accumulates to 1 day every 4 years."},
            {"question": "What is the Summer Solstice? When does it occur?", "answer": "The longest day in the Northern Hemisphere, occurring on June 21 when the Sun is directly over the Tropic of Cancer."},
            {"question": "What is an Equinox? When does it occur?", "answer": "When the Sun is directly over the Equator and day/night are equal. Occurs on March 21 and September 23."},
            {"question": "What causes the seasons on Earth?", "answer": "The 23.5° axial tilt combined with Earth's revolution around the Sun."},
            {"question": "What is the Coriolis Effect?", "answer": "The apparent deflection of moving objects (wind, currents) due to Earth's rotation — right in Northern Hemisphere, left in Southern."},
            {"question": "What is the difference between Perihelion and Aphelion?", "answer": "Perihelion (Jan 3) is when Earth is closest to the Sun (147 million km); Aphelion (July 4) is when farthest (152 million km)."},
            {"question": "Why don't we feel Earth's rotation?", "answer": "Because we and everything around us move at the same constant speed; there's no relative motion to feel."},
            {"question": "Which hemisphere has summer when it is winter in the Northern Hemisphere?", "answer": "The Southern Hemisphere."},
            {"question": "What is the significance of the 23.5° axial tilt?", "answer": "It causes the variation in sunlight received at different latitudes throughout the year, resulting in seasons."}
        ],
        "key_facts": [
            "Earth rotates at about 1,670 km/h at the Equator.",
            "A sidereal day (relative to stars) is 23h 56m 4s; a solar day (relative to Sun) is 24 hours.",
            "The year 2000 was a leap year, but 1900 was not (century rule).",
            "On the Equator, day and night are nearly equal (12 hours each) throughout the year.",
            "The Arctic and Antarctic Circles experience 6 months of continuous daylight and 6 months of darkness.",
            "Earth's axis always points toward Polaris (the North Star).",
            "The term 'equinox' comes from Latin: 'aequus' (equal) + 'nox' (night).",
            "Solstice comes from Latin: 'sol' (Sun) + 'sistere' (to stand still)."
        ],
        "enriched_topics": [
            {
                "topic": "Seasons and Solar Energy Distribution",
                "sub_topic": "How Axial Tilt and Revolution Create Seasons",
                "detailed_content": "Seasons are caused by Earth's 23.5° axial tilt, NOT by its distance from the Sun. As Earth revolves around the Sun, different hemispheres receive varying amounts of sunlight. When the Northern Hemisphere tilts toward the Sun (June), it receives more direct sunlight and longer days = summer. Simultaneously, the Southern Hemisphere tilts away = winter. Six months later, the situation reverses. At the Equinoxes (March, September), the Sun is directly over the Equator, and both hemispheres receive equal sunlight. The angle of sunlight and the length of daylight determine the amount of solar energy received, which drives seasonal temperature changes.",
                "key_concepts": ["axial tilt", "solstice", "equinox", "solar angle", "day length", "seasonal variation"],
                "formulas": [],
                "examples": [
                    "June 21 - Summer Solstice in Northern Hemisphere (Sun over Tropic of Cancer)",
                    "December 22 - Winter Solstice in Northern Hemisphere (Sun over Tropic of Capricorn)",
                    "March 21 & September 23 - Equinoxes (Sun over Equator, equal day/night)"
                ],
                "experiment": "Use a globe tilted at 23.5° and a lamp (Sun). Move the globe around the lamp to demonstrate how different hemispheres receive more or less light during revolution, creating seasons."
            }
        ]
    },
    {
        "id": 4,
        "title": "Earth's Structure",
        "definitions": {
            "Lithosphere": "The rigid outer layer of Earth, consisting of the crust and uppermost mantle (about 100 km thick).",
            "Crust": "The outermost solid layer of Earth, varying from 5 km (oceanic) to 70 km (continental) thick.",
            "Mantle": "The layer between the crust and core, about 2,900 km thick, made of hot, semi-solid silicate rocks.",
            "Core": "The innermost layer of Earth, made primarily of iron and nickel, divided into outer (liquid) and inner (solid) core.",
            "Mohorovičić Discontinuity (Moho)": "The boundary between the crust and the mantle.",
            "Gutenberg Discontinuity": "The boundary between the mantle and the core.",
            "Continental Crust (Sial)": "The thicker, less dense crust forming continents, composed mainly of silica and aluminium.",
            "Oceanic Crust (Sima)": "The thinner, denser crust forming ocean floors, composed mainly of silica and magnesium.",
            "Asthenosphere": "The weak, ductile part of the upper mantle below the lithosphere, on which tectonic plates float.",
            "Inner Core": "The solid, innermost part of Earth's core, made of iron and nickel at extreme pressure.",
            "Outer Core": "The liquid layer of Earth's core, responsible for generating Earth's magnetic field.",
            "Seismic Waves": "Waves of energy generated by earthquakes that travel through Earth's interior (P-waves, S-waves, surface waves).",
            "P-Waves (Primary)": "Compressional waves that travel fastest and can move through solids, liquids, and gases.",
            "S-Waves (Secondary)": "Shear waves that travel slower and only through solids.",
            "Geothermal Gradient": "The rate of temperature increase with depth in Earth's interior (about 25-30°C per km)."
        },
        "key_concepts": {
            "earth_layers": "Three main layers: Crust (outer), Mantle (middle), Core (inner).",
            "crust_types": "Continental crust (Sial, 30-70 km, granite) and Oceanic crust (Sima, 5-10 km, basalt).",
            "mantle_composition": "About 84% of Earth's volume; made of silicate rocks rich in iron and magnesium; temperature 500-4,000°C.",
            "core_composition": "Made of iron and nickel; outer core is liquid (generates magnetic field); inner core is solid due to pressure.",
            "seismic_evidence": "Scientists study Earth's interior using seismic waves from earthquakes; P-waves and S-waves behave differently in different materials.",
            "magnetic_field": "Generated by the motion of molten iron in the outer core (geodynamo effect).",
            "temperature_gradient": "Temperature increases with depth: crust (up to 400°C), mantle (up to 4,000°C), core (up to 6,000°C).",
            "pressure_gradient": "Pressure increases with depth, reaching about 3.6 million atmospheres at the center.",
            "lithosphere_plates": "The lithosphere is broken into tectonic plates that move on the asthenosphere.",
            "earth_radius": "About 6,371 km on average."
        },
        "notable_figures": [
            "Andrija Mohorovičić (1857-1936) - Discovered the crust-mantle boundary (Moho)",
            "Beno Gutenberg (1889-1963) - Discovered the mantle-core boundary",
            "Inge Lehmann (1888-1993) - Discovered the solid inner core (1936)",
            "Arthur Holmes (1890-1965) - Proposed mantle convection as the mechanism for continental drift"
        ],
        "important_events": [
            "1909 - Mohorovičić discovers the crust-mantle boundary",
            "1914 - Gutenberg discovers the mantle-core boundary",
            "1936 - Inge Lehmann discovers the solid inner core",
            "1920s - Arthur Holmes proposes mantle convection theory",
            "1950s - Seismic tomography begins mapping Earth's interior in 3D"
        ],
        "worked_examples": [
            "What are the three main layers of Earth? Crust, Mantle, and Core.",
            "Why can't S-waves travel through the outer core? Because S-waves cannot travel through liquids, and the outer core is liquid.",
            "What is the difference between Sial and Sima? Sial (continental crust) is made of silica and aluminium; Sima (oceanic crust) is made of silica and magnesium.",
            "How do scientists study Earth's interior? By analyzing seismic waves from earthquakes, which travel at different speeds through different materials."
        ],
        "exercises": [
            {"question": "Name the three main layers of the Earth.", "answer": "Crust, Mantle, and Core."},
            {"question": "What is the difference between continental and oceanic crust?", "answer": "Continental crust (Sial) is thicker (30-70 km) and less dense (granite); oceanic crust (Sima) is thinner (5-10 km) and denser (basalt)."},
            {"question": "What is the Moho discontinuity?", "answer": "The boundary between the crust and the mantle, discovered by Andrija Mohorovičić."},
            {"question": "Why is the inner core solid despite high temperature?", "answer": "Because of the extreme pressure at Earth's center, which keeps the iron-nickel alloy in a solid state."},
            {"question": "What are P-waves and S-waves?", "answer": "P-waves (Primary) are compressional waves that travel through solids, liquids, and gases; S-waves (Secondary) are shear waves that only travel through solids."},
            {"question": "How does Earth's magnetic field form?", "answer": "It is generated by the motion of molten iron and nickel in the outer core (geodynamo effect)."},
            {"question": "What is the asthenosphere?", "answer": "The weak, ductile part of the upper mantle below the lithosphere, on which tectonic plates float."},
            {"question": "What is the geothermal gradient?", "answer": "The rate of temperature increase with depth, about 25-30°C per km in the crust."},
            {"question": "What percentage of Earth's volume does the mantle occupy?", "answer": "About 84%."},
            {"question": "What is the average radius of the Earth?", "answer": "About 6,371 km."}
        ],
        "key_facts": [
            "The crust makes up less than 1% of Earth's volume.",
            "The mantle makes up about 84% of Earth's volume.",
            "The core makes up about 15% of Earth's volume.",
            "Earth's core temperature is about 5,000-6,000°C, similar to the Sun's surface.",
            "The deepest human-made hole is the Kola Superdeep Borehole (12.3 km) in Russia.",
            "S-waves cannot travel through liquids, which is how scientists know the outer core is liquid.",
            "The lithosphere includes the crust and the rigid upper part of the mantle.",
            "Earth's magnetic field extends thousands of kilometers into space (magnetosphere)."
        ],
        "enriched_topics": [
            {
                "topic": "Seismic Waves and Earth's Interior",
                "sub_topic": "How Earthquakes Help Us Understand the Inside of the Earth",
                "detailed_content": "Seismic waves are the primary tool for studying Earth's interior. When an earthquake occurs, it generates P-waves (compressional, fastest, travel through all states) and S-waves (shear, slower, only through solids). By measuring how these waves travel through Earth and where they are detected, scientists can infer the composition and state of internal layers. S-waves create a 'shadow zone' on the opposite side of Earth from an earthquake, proving the outer core is liquid. P-waves are refracted at layer boundaries, revealing the structure of the core. This indirect method, called seismic tomography, has mapped Earth's interior in three dimensions.",
                "key_concepts": ["seismic waves", "P-waves", "S-waves", "shadow zone", "seismic tomography", "wave refraction"],
                "formulas": [],
                "examples": [
                    "P-waves travel at 6-13 km/s through Earth's layers",
                    "S-waves travel at 3.5-7 km/s and stop at the liquid outer core",
                    "S-wave shadow zone proves the outer core is liquid"
                ],
                "experiment": "Create a model of Earth's layers using different materials (jelly for mantle, water for outer core, hard ball for inner core). Send waves through each to observe how they behave differently."
            }
        ]
    },
    {
        "id": 5,
        "title": "Landforms of the Earth",
        "definitions": {
            "Landform": "A natural feature of the Earth's surface, such as a mountain, valley, plateau, or plain.",
            "Mountain": "A large natural elevation of the Earth's surface, typically with steep slopes and a peak.",
            "Plateau": "A flat-topped elevated landform, also called a tableland, rising sharply above surrounding areas.",
            "Plain": "A large area of flat or gently rolling land with little elevation change.",
            "Valley": "A low area between hills or mountains, often with a river or stream running through it.",
            "Fold Mountain": "Mountains formed by the folding of rock layers due to compressional forces (e.g., Himalayas, Alps).",
            "Block Mountain": "Mountains formed when large blocks of the Earth's crust are uplifted along faults (e.g., Vosges, Black Forest).",
            "Volcanic Mountain": "A mountain formed by the accumulation of lava and volcanic materials (e.g., Mount Fuji, Mount Kilimanjaro).",
            "Residual Mountain": "Mountains formed by the erosion of surrounding softer rocks, leaving harder rocks standing (e.g., Aravallis).",
            "River Valley": "A V-shaped valley carved by river erosion.",
            "Glacial Valley": "A U-shaped valley carved by glacier movement.",
            "Delta": "A landform at the mouth of a river where sediment is deposited, forming a triangular shape.",
            "Alluvial Plain": "A flat area formed by the deposition of sediment by rivers over time.",
            "Canyon": "A deep, narrow valley with steep sides, often carved by a river (e.g., Grand Canyon).",
            "Plateau Types": "Intermontane (between mountains), Piedmont (at the foot of mountains), Continental (interior of continents)."
        },
        "key_concepts": {
            "endogenic_forces": "Internal forces (volcanism, tectonic movements) that build up landforms.",
            "exogenic_forces": "External forces (weathering, erosion, deposition by wind, water, ice) that wear down landforms.",
            "fold_mountains": "Formed at convergent plate boundaries where compression folds rock layers. Young fold mountains (Himalayas, Alps) and Old fold mountains (Appalachians, Aravallis).",
            "block_mountains": "Formed when tensional forces create faults; blocks are uplifted (horst) or dropped (graben).",
            "volcanic_mountains": "Formed by volcanic activity; cone-shaped from accumulated lava and ash.",
            "river_erosion": "Rivers carve V-shaped valleys, canyons, and waterfalls through downcutting.",
            "glacial_erosion": "Glaciers carve U-shaped valleys, cirques, and arêtes through plucking and abrasion.",
            "deposition": "Rivers deposit sediment to form deltas, alluvial fans, and floodplains.",
            "plateau_uses": "Rich in minerals, suitable for agriculture on flat tops, source of waterfalls and rivers.",
            "plain_uses": "Most fertile agricultural land, densely populated, ideal for settlements and transport."
        },
        "notable_figures": [
            "James Hutton (1726-1797) - Father of modern geology, uniformitarianism",
            "Charles Lyell (1797-1875) - Popularized the principle of uniformitarianism",
            "Alfred Wegener (1880-1930) - Continental drift theory explaining mountain formation",
            "John Wesley Powell (1834-1902) - Explored and mapped the Grand Canyon"
        ],
        "important_events": [
            "1785 - Hutton publishes Theory of the Earth",
            "1830 - Lyell publishes Principles of Geology",
            "1912 - Wegener proposes continental drift",
            "1960s - Plate tectonics theory explains mountain building",
            "1869 - Powell's first expedition through the Grand Canyon"
        ],
        "worked_examples": [
            "What is the difference between a fold mountain and a block mountain? Fold mountains form from compression folding rock layers; block mountains form from faulting and uplift of crustal blocks.",
            "How are V-shaped and U-shaped valleys different? V-shaped valleys are carved by rivers; U-shaped valleys are carved by glaciers.",
            "What is a delta? A triangular landform at a river's mouth where sediment is deposited.",
            "Name the highest mountain range in the world. The Himalayas."
        ],
        "exercises": [
            {"question": "What are the three main types of mountains?", "answer": "Fold mountains, Block mountains, and Volcanic mountains (Residual mountains are a fourth type)."},
            {"question": "How are fold mountains formed?", "answer": "By compressional forces at convergent plate boundaries that fold rock layers."},
            {"question": "What is the difference between a plateau and a plain?", "answer": "A plateau is an elevated flat landform; a plain is a low-lying flat area."},
            {"question": "Name two examples of fold mountains.", "answer": "Himalayas and Alps (young); Appalachians and Aravallis (old)."},
            {"question": "How are block mountains formed?", "answer": "When tensional forces create faults; blocks are uplifted (horst) or dropped (graben)."},
            {"question": "What is the difference between a V-shaped and U-shaped valley?", "answer": "V-shaped valleys are carved by river erosion; U-shaped valleys are carved by glacial erosion."},
            {"question": "What is a delta? Give an example.", "answer": "A triangular landform at a river's mouth where sediment is deposited. Example: Ganges-Brahmaputra Delta."},
            {"question": "What are endogenic and exogenic forces?", "answer": "Endogenic forces are internal (build up landforms); exogenic forces are external (wear down landforms)."},
            {"question": "Why are plains important for human settlement?", "answer": "They are fertile, flat, easy to build on, and have good transport links."},
            {"question": "What are the three types of plateaus?", "answer": "Intermontane (between mountains), Piedmont (at mountain foot), Continental (interior of continents)."}
        ],
        "key_facts": [
            "Mount Everest (8,849 m) is the highest peak in the world, in the Himalayas.",
            "The Deccan Plateau in India is one of the largest plateaus in the world.",
            "The Amazon River has the largest drainage basin in the world.",
            "The Grand Canyon is about 446 km long and up to 1.8 km deep.",
            "The Himalayas are still rising at about 1 cm per year.",
            "The Salar de Uyuni in Bolivia is the world's largest salt flat (plateau).",
            "The Nile River is the longest river in the world (6,650 km).",
            "The Ganges-Brahmaputra Delta is the largest delta in the world."
        ],
        "enriched_topics": [
            {
                "topic": "Plate Tectonics and Mountain Building",
                "sub_topic": "How Plate Movements Create Different Landforms",
                "detailed_content": "Mountain building (orogeny) is primarily driven by plate tectonics. At convergent boundaries, when two continental plates collide, the crust folds and thickens, creating fold mountains (e.g., Himalayas from Indian-Eurasian collision). When oceanic and continental plates collide, the denser oceanic plate subducts, creating volcanic mountains (e.g., Andes). At divergent boundaries, tension creates fault-block mountains (e.g., East African Rift). The type of mountain formed depends on the type of plate boundary and the materials involved. Over millions of years, erosion wears down mountains, creating residual mountains and plains.",
                "key_concepts": ["orogeny", "convergent boundary", "subduction", "folding", "faulting", "plate tectonics"],
                "formulas": [],
                "examples": [
                    "Himalayas - continental-continental collision (fold mountains)",
                    "Andes - oceanic-continental collision (volcanic fold mountains)",
                    "Vosges/Black Forest - tensional faulting (block mountains)"
                ],
                "experiment": "Use layers of colored clay or towels to simulate rock strata. Compress them from both sides to show how folds form. Pull them apart to show faulting and block formation."
            }
        ]
    },
    {
        "id": 6,
        "title": "Rocks",
        "definitions": {
            "Rock": "A naturally occurring solid aggregate of one or more minerals.",
            "Mineral": "A naturally occurring inorganic solid with a definite chemical composition and crystalline structure.",
            "Igneous Rock": "Rock formed from the cooling and solidification of magma or lava.",
            "Sedimentary Rock": "Rock formed by the accumulation, compaction, and cementation of sediments.",
            "Metamorphic Rock": "Rock transformed by heat, pressure, or chemical processes from an existing rock.",
            "Intrusive Igneous Rock": "Igneous rock that cools slowly beneath the Earth's surface (coarse-grained), e.g., Granite.",
            "Extrusive Igneous Rock": "Igneous rock that cools quickly on the surface (fine-grained), e.g., Basalt.",
            "Stratified Rock": "Sedimentary rock arranged in layers or strata.",
            "Fossil": "The preserved remains or traces of ancient organisms found in sedimentary rocks.",
            "Rock Cycle": "The continuous process by which rocks are created, changed, and destroyed.",
            "Weathering": "The breakdown of rocks at or near the Earth's surface by physical, chemical, or biological processes.",
            "Erosion": "The removal and transport of weathered material by wind, water, ice, or gravity.",
            "Compaction": "The process by which sediments are pressed together under their own weight.",
            "Cementation": "The process by which minerals bind sediment grains together to form rock.",
            "Mohs Scale": "A scale measuring mineral hardness from 1 (talc) to 10 (diamond).",
            "Metamorphism": "The process of transformation of rocks by heat and pressure."
        },
        "key_concepts": {
            "igneous_formation": "Igneous rocks form from cooling magma/lava. Intrusive (slow cooling, coarse-grained) vs. Extrusive (fast cooling, fine-grained).",
            "sedimentary_formation": "Form through weathering, erosion, deposition, compaction, and cementation. Often layered and contain fossils.",
            "metamorphic_formation": "Form when existing rocks are changed by heat, pressure, or chemical activity without melting.",
            "rock_cycle": "Igneous → weathering → sediment → sedimentary → heat/pressure → metamorphic → melting → magma → igneous.",
            "fossils_in_sedimentary": "Fossils are found only in sedimentary rocks because igneous and metamorphic processes destroy organic remains.",
            "mineral_hardness": "Mohs scale: Talc(1), Gypsum(2), Calcite(3), Fluorite(4), Apatite(5), Orthoclase(6), Quartz(7), Topaz(8), Corundum(9), Diamond(10).",
            "indian_minerals": "India has iron ore (Odisha, Jharkhand), bauxite (Odisha), coal (Jharkhand, Odisha), mica (Andhra Pradesh), limestone.",
            "igneous_examples": "Granite (intrusive), Basalt (extrusive), Pumice (vesicular), Obsidian (glassy).",
            "sedimentary_examples": "Sandstone, Limestone, Shale, Coal, Conglomerate.",
            "metamorphic_examples": "Marble (from limestone), Slate (from shale), Gneiss (from granite), Quartzite (from sandstone)."
        },
        "notable_figures": [
            "James Hutton (1726-1797) - Father of modern geology, proposed the rock cycle",
            "Charles Lyell (1797-1875) - Principles of Geology, uniformitarianism",
            "Friedrich Mohs (1773-1839) - Developed the Mohs scale of mineral hardness",
            "Niels Stensen/Strabo (1638-1686) - Founded principles of stratigraphy"
        ],
        "important_events": [
            "1785 - Hutton publishes Theory of the Earth, founding modern geology",
            "1830 - Lyell publishes Principles of Geology",
            "1822 - Friedrich Mohs develops the hardness scale",
            "1669 - Steno publishes laws of stratigraphy",
            "1920s - Development of radiometric dating for rock ages"
        ],
        "worked_examples": [
            "What are the three main types of rocks? Igneous, Sedimentary, and Metamorphic.",
            "Why are fossils found only in sedimentary rocks? Because the heat and pressure forming igneous and metamorphic rocks destroy organic remains.",
            "What is the difference between granite and basalt? Granite is intrusive (coarse-grained); basalt is extrusive (fine-grained).",
            "How does limestone become marble? When limestone is subjected to heat and pressure, it metamorphoses into marble."
        ],
        "exercises": [
            {"question": "What are the three main types of rocks?", "answer": "Igneous, Sedimentary, and Metamorphic."},
            {"question": "How are igneous rocks formed?", "answer": "From the cooling and solidification of magma or lava."},
            {"question": "What is the difference between intrusive and extrusive igneous rocks?", "answer": "Intrusive rocks cool slowly beneath the surface (coarse-grained); extrusive rocks cool quickly on the surface (fine-grained)."},
            {"question": "How are sedimentary rocks formed?", "answer": "Through weathering, erosion, deposition, compaction, and cementation of sediments."},
            {"question": "Why are fossils found only in sedimentary rocks?", "answer": "Because the heat and pressure that form igneous and metamorphic rocks destroy organic remains."},
            {"question": "What is the rock cycle?", "answer": "The continuous process by which igneous, sedimentary, and metamorphic rocks are transformed into one another."},
            {"question": "Name two examples of each type of rock.", "answer": "Igneous: Granite, Basalt. Sedimentary: Sandstone, Limestone. Metamorphic: Marble, Slate."},
            {"question": "What is the Mohs scale?", "answer": "A scale measuring mineral hardness from 1 (talc) to 10 (diamond)."},
            {"question": "What is the difference between weathering and erosion?", "answer": "Weathering is the breakdown of rocks in place; erosion is the removal and transport of weathered material."},
            {"question": "Name three fossil fuels and what type of rock they are found in.", "answer": "Coal, Oil, and Natural Gas — found in sedimentary rocks."}
        ],
        "key_facts": [
            "Diamond is the hardest natural substance (Mohs 10); Talc is the softest (Mohs 1).",
            "The Earth's crust contains about 90 different elements, but only 8 make up 98% of it.",
            "Oxygen and silicon are the two most abundant elements in the Earth's crust.",
            "Coal is formed from the remains of ancient plants that lived millions of years ago.",
            "The Deccan Traps in India are made of basalt, formed by volcanic eruptions about 66 million years ago.",
            "India is one of the world's largest producers of mica and iron ore.",
            "Pumice is so light it can float on water due to air bubbles trapped during rapid cooling.",
            "The word 'metamorphic' comes from Greek: 'meta' (change) + 'morphe' (form)."
        ],
        "enriched_topics": [
            {
                "topic": "The Rock Cycle",
                "sub_topic": "How Rocks Are Transformed Over Geological Time",
                "detailed_content": "The rock cycle is a continuous, dynamic process that transforms rocks from one type to another over millions of years. Igneous rocks form from cooling magma/lava. Weathering and erosion break them down into sediments. Sediments are deposited, compacted, and cemented to form sedimentary rocks. Heat and pressure transform existing rocks into metamorphic rocks. If melted completely, any rock becomes magma, which can cool to form igneous rocks again. This cycle has been occurring for billions of years, creating valuable mineral resources and shaping the Earth's surface.",
                "key_concepts": ["igneous", "sedimentary", "metamorphic", "weathering", "erosion", "compaction", "cementation", "melting", "cooling"],
                "formulas": [],
                "examples": [
                    "Granite (igneous) → weathered to sand → Sandstone (sedimentary)",
                    "Limestone (sedimentary) → heat & pressure → Marble (metamorphic)",
                    "Shale (sedimentary) → heat & pressure → Slate (metamorphic)",
                    "Any rock → melted → Magma → cooled → Igneous rock"
                ],
                "experiment": "Collect samples of different rock types. Observe their colour, texture, and hardness. Create a diagram showing how they are related in the rock cycle, with arrows showing the processes (weathering, heat, pressure, melting, cooling)."
            }
        ]
    },
    {
        "id": 7,
        "title": "Volcanoes",
        "definitions": {
            "Volcano": "An opening in the Earth's crust through which lava, ash, gases, and rock fragments erupt.",
            "Magma": "Molten rock beneath the Earth's surface.",
            "Lava": "Molten rock that has erupted onto the Earth's surface.",
            "Vent": "The opening in the Earth's surface through which volcanic materials are ejected.",
            "Crater": "A bowl-shaped depression at the top of a volcano around the vent.",
            "Caldera": "A large, cauldron-like depression formed when a volcano collapses after a massive eruption.",
            "Pyroclastic Material": "Fragmented volcanic material (ash, cinders, bombs) ejected during an eruption.",
            "Viscosity": "The resistance of a fluid to flow; high-viscosity lava is thick and flows slowly.",
            "Active Volcano": "A volcano that has erupted in recent history and is likely to erupt again.",
            "Dormant Volcano": "A volcano that has not erupted in recent history but could erupt again.",
            "Extinct Volcano": "A volcano that is not expected to erupt again.",
            "Shield Volcano": "A broad, gently sloping volcano formed by fluid basaltic lava (e.g., Mauna Loa).",
            "Cinder Cone": "A steep, conical hill formed from pyroclastic fragments (e.g., Paricutin).",
            "Composite Volcano (Stratovolcano)": "A tall, conical volcano built of alternating layers of lava and ash (e.g., Mount Fuji, Mount St. Helens).",
            "Hotspot": "A region where magma rises from deep in the mantle, creating volcanoes (e.g., Hawaii).",
            "Lahar": "A fast-moving mudflow of volcanic ash and water."
        },
        "key_concepts": {
            "volcano_types_by_activity": "Active (erupting regularly), Dormant (sleeping, could erupt), Extinct (no longer expected to erupt).",
            "volcano_types_by_shape": "Shield (broad, fluid lava), Cinder cone (steep, fragments), Composite/Stratovolcano (tall, layered).",
            "eruption_factors": "Viscosity, gas content, and temperature determine eruption style. High viscosity + high gas = explosive.",
            "ring_of_fire": "The Pacific Ring of Fire is a zone of frequent earthquakes and volcanic eruptions around the Pacific Ocean (about 75% of world's active volcanoes).",
            "volcanic_benefits": "Fertile soil, geothermal energy, mineral deposits, new land formation.",
            "volcanic_hazards": "Lava flows, ash fall, pyroclastic flows, lahars, gas emissions, tsunamis.",
            "indian_volcanoes": "Barren Island (Andaman) is India's only active volcano; Narcondam is dormant.",
            "famous_eruptions": "Mount Vesuvius (79 AD, buried Pompeii), Krakatoa (1883), Mount St. Helens (1980), Mount Pinatubo (1991).",
            "intrusive_forms": "Batholith, Laccolith, Sill, Dyke — formed when magma cools beneath the surface.",
            "extrusive_forms": "Crater, Caldera, Volcanic neck, Ash cone — formed on the surface."
        },
        "notable_figures": [
            "Pliny the Younger (61-114 AD) - Described the eruption of Vesuvius that killed Pliny the Elder",
            "Harry Harris (1902) - Studied the eruption of Mount Pelée",
            "T.A. Jaggar (1871-1953) - Founded the Hawaiian Volcano Observatory",
            "Katia and Maurice Krafft (1942-1991, 1946-1991) - Famous volcanic photographers who died in a pyroclastic flow"
        ],
        "important_events": [
            "79 AD - Mount Vesuvius erupts, burying Pompeii and Herculaneum",
            "1815 - Mount Tambora erupts (largest in recorded history), causing 'Year Without a Summer' (1816)",
            "1883 - Krakatoa eruption causes tsunamis and global cooling",
            "1902 - Mount Pelée erupts, destroying Saint-Pierre (30,000 deaths)",
            "1980 - Mount St. Helens erupts (57 deaths, largest landslide in recorded history)",
            "1991 - Mount Pinatubo erupts, causing global cooling for 2 years"
        ],
        "worked_examples": [
            "What is the difference between magma and lava? Magma is molten rock beneath the surface; lava is molten rock on the surface.",
            "What is the Pacific Ring of Fire? A zone around the Pacific Ocean with frequent earthquakes and volcanic eruptions.",
            "Name the three types of volcanoes based on activity. Active, Dormant, and Extinct.",
            "What is a caldera? A large depression formed when a volcano collapses after a massive eruption."
        ],
        "exercises": [
            {"question": "What is a volcano?", "answer": "An opening in the Earth's crust through which lava, ash, gases, and rock fragments erupt."},
            {"question": "What is the difference between magma and lava?", "answer": "Magma is molten rock beneath the Earth's surface; lava is molten rock that has erupted onto the surface."},
            {"question": "Name the three types of volcanoes based on activity.", "answer": "Active, Dormant, and Extinct."},
            {"question": "What is the Pacific Ring of Fire?", "answer": "A zone of frequent earthquakes and volcanic eruptions around the Pacific Ocean, containing about 75% of the world's active volcanoes."},
            {"question": "What is the difference between a crater and a caldera?", "answer": "A crater is a bowl-shaped depression at the volcano's top; a caldera is a large depression formed when the volcano collapses."},
            {"question": "Name the three main types of volcanoes based on shape.", "answer": "Shield volcano, Cinder cone, and Composite (Stratovolcano)."},
            {"question": "What are the benefits of volcanoes?", "answer": "Fertile soil, geothermal energy, mineral deposits, and new land formation."},
            {"question": "What is the only active volcano in India?", "answer": "Barren Island in the Andaman and Nicobar Islands."},
            {"question": "What is a pyroclastic flow?", "answer": "A fast-moving current of hot gas and volcanic matter that flows down the sides of a volcano."},
            {"question": "What is a lahar?", "answer": "A fast-moving mudflow of volcanic ash and water."}
        ],
        "key_facts": [
            "There are about 1,500 potentially active volcanoes worldwide.",
            "The Pacific Ring of Fire contains about 75% of the world's active volcanoes.",
            "Mount Everest was formed by volcanic and tectonic activity.",
            "The 1815 Tambora eruption was the largest in recorded history.",
            "Mauna Loa in Hawaii is the largest active volcano on Earth by volume.",
            "Volcanic ash can reach the stratosphere and affect global climate.",
            "Yellowstone sits on a supervolcano that could have catastrophic eruptions.",
            "Volcanic eruptions can create new islands (e.g., Surtsey, Iceland 1963)."
        ],
        "enriched_topics": [
            {
                "topic": "Volcanic Hazards and Prediction",
                "sub_topic": "Understanding and Monitoring Volcanic Eruptions",
                "detailed_content": "Volcanic eruptions pose significant hazards including lava flows, ash fall, pyroclastic flows (fast-moving hot gas and debris), lahars (volcanic mudflows), and gas emissions. Pyroclastic flows are the most deadly, reaching speeds of 700 km/h and temperatures of 1,000°C. Volcanologists monitor volcanoes using seismographs (earthquake detection), gas sensors, GPS (ground deformation), and satellite thermal imaging. Warning signs include increased seismic activity, ground swelling, gas emissions, and temperature changes. Early warning systems have saved many lives, as seen in the 1991 Pinatubo eruption evacuation. Volcanic eruptions can also affect global climate by injecting ash and sulfur dioxide into the stratosphere.",
                "key_concepts": ["pyroclastic flow", "lahar", "volcanic monitoring", "seismograph", "ground deformation", "early warning"],
                "formulas": [],
                "examples": [
                    "1991 Pinatubo - evacuation saved 5,000+ lives",
                    "2010 Eyjafjallajökull - ash cloud disrupted European air travel",
                    "Pyroclastic flows from Mount Pelée (1902) killed 30,000 in minutes"
                ],
                "experiment": "Create a model volcano using baking soda and vinegar to demonstrate an eruption. Add food coloring to represent lava. Discuss how real volcanoes differ (magma, gas pressure, pyroclastic materials)."
            }
        ]
    },
    {
        "id": 8,
        "title": "Earthquakes",
        "definitions": {
            "Earthquake": "A sudden shaking of the Earth's surface caused by the release of energy in the Earth's crust.",
            "Focus (Hypocentre)": "The point within the Earth where an earthquake originates.",
            "Epicentre": "The point on the Earth's surface directly above the focus.",
            "Seismology": "The scientific study of earthquakes and seismic waves.",
            "Seismograph": "An instrument that records seismic waves.",
            "Seismogram": "The record produced by a seismograph.",
            "Magnitude": "A measure of the energy released by an earthquake (Richter scale, Moment Magnitude Scale).",
            "Intensity": "A measure of the shaking and damage caused by an earthquake (Modified Mercalli Intensity Scale).",
            "Tectonic Earthquake": "An earthquake caused by the movement of tectonic plates.",
            "Volcanic Earthquake": "An earthquake associated with volcanic activity.",
            "Tsunami": "A series of large ocean waves caused by underwater earthquakes, volcanic eruptions, or landslides.",
            "Aftershock": "A smaller earthquake that follows the main shock.",
            "Foreshock": "A smaller earthquake that precedes the main shock.",
            "Seismic Zone": "An area prone to earthquakes, classified by risk level.",
            "Liquefaction": "When saturated soil temporarily loses strength and behaves like a liquid during an earthquake."
        },
        "key_concepts": {
            "cause_of_earthquakes": "Most earthquakes are caused by the sudden release of energy when tectonic plates move or slip along faults.",
            "seismic_waves": "Three types: P-waves (primary, fastest, compressional), S-waves (secondary, shear, only through solids), Surface waves (slowest, most destructive).",
            "richter_scale": "Measures earthquake magnitude on a logarithmic scale (each whole number = 10× amplitude, 32× energy).",
            "moment_magnitude": "The modern scale used by seismologists, more accurate for large earthquakes.",
            "modified_mercalli": "Measures intensity (I to XII) based on observed effects and damage.",
            "tsunami_formation": "Underwater earthquakes displace large volumes of water, creating waves that travel at 800 km/h in deep ocean.",
            "india_seismic_zones": "India is divided into 4 seismic zones: II (low), III (moderate), IV (high), V (very high).",
            "zone_v_india": "Kashmir, Himalayas, Northeast India, Rann of Kutch are in Zone V (highest risk).",
            "earthquake_precautions": "Drop, Cover, and Hold On; secure heavy furniture; have emergency kit; know evacuation routes.",
            "elastic_rebound": "The theory that rocks store strain energy until it exceeds friction, then suddenly slip, releasing energy as seismic waves."
        },
        "notable_figures": [
            "Charles Richter (1900-1985) - Developed the Richter scale (1935)",
            "Gustav Mercalli (1850-1914) - Created the Mercalli intensity scale",
            "Harry Wood and Frank Neumann (1931) - Modified the Mercalli scale (MM scale)",
            "John Milne (1850-1913) - Invented the modern horizontal seismograph"
        ],
        "important_events": [
            "1755 - Lisbon earthquake (estimated magnitude 8.5-9.0)",
            "1906 - San Francisco earthquake (magnitude 7.9)",
            "1960 - Great Chilean Earthquake (magnitude 9.5), strongest ever recorded",
            "2004 - Indian Ocean tsunami (magnitude 9.1), killed 230,000+ people",
            "2005 - Kashmir earthquake (magnitude 7.6), killed 75,000+ people",
            "2015 - Nepal earthquake (magnitude 7.8), killed nearly 9,000 people"
        ],
        "worked_examples": [
            "What is the difference between focus and epicentre? The focus is within the Earth where the earthquake starts; the epicentre is the point on the surface directly above it.",
            "What is the difference between magnitude and intensity? Magnitude measures energy released; intensity measures shaking and damage.",
            "How is a tsunami formed? An underwater earthquake displaces a large volume of water, creating waves.",
            "What are the three types of seismic waves? P-waves (primary), S-waves (secondary), and Surface waves."
        ],
        "exercises": [
            {"question": "What is an earthquake?", "answer": "A sudden shaking of the Earth's surface caused by the release of energy in the Earth's crust."},
            {"question": "What is the difference between focus and epicentre?", "answer": "Focus is the point within the Earth where the earthquake originates; epicentre is the point on the surface directly above it."},
            {"question": "What is the difference between magnitude and intensity?", "answer": "Magnitude measures the energy released; intensity measures the shaking and damage caused."},
            {"question": "Name the three types of seismic waves.", "answer": "P-waves (Primary), S-waves (Secondary), and Surface waves."},
            {"question": "How is a tsunami formed?", "answer": "An underwater earthquake (or volcanic eruption/landslide) displaces a large volume of water, creating large waves."},
            {"question": "What are the seismic zones of India?", "answer": "India is divided into 4 zones: II (low), III (moderate), IV (high), and V (very high risk)."},
            {"question": "What is the Richter scale?", "answer": "A logarithmic scale measuring earthquake magnitude; each whole number increase = 10× amplitude and 32× energy."},
            {"question": "What are aftershocks and foreshocks?", "answer": "Aftershocks are smaller earthquakes following the main shock; foreshocks precede the main shock."},
            {"question": "What is liquefaction?", "answer": "When saturated soil temporarily loses strength and behaves like a liquid during an earthquake."},
            {"question": "Name the strongest earthquake ever recorded.", "answer": "The 1960 Great Chilean Earthquake (magnitude 9.5)."}
        ],
        "key_facts": [
            "The 1960 Chile earthquake (magnitude 9.5) is the strongest ever recorded.",
            "The 2004 Indian Ocean tsunami was caused by a magnitude 9.1 earthquake off Sumatra.",
            "India's most earthquake-prone state is in Zone V (Kashmir, Himalayas, Northeast).",
            "P-waves travel at 6-13 km/s; S-waves at 3.5-7 km/s; Surface waves are slowest but most destructive.",
            "An increase of 1 on the Richter scale means 32 times more energy released.",
            "The San Andreas Fault in California is a transform boundary causing frequent earthquakes.",
            "Earthquakes can occur deep within the Earth (up to 700 km depth).",
            "The Ring of Fire experiences about 90% of the world's earthquakes."
        ],
        "enriched_topics": [
            {
                "topic": "Earthquake Early Warning and Safety",
                "sub_topic": "How Technology Helps Predict and Protect Against Earthquakes",
                "detailed_content": "While earthquakes cannot be predicted precisely, early warning systems can provide seconds to minutes of warning. These systems detect the fast-moving P-waves (which cause less damage) and send alerts before the slower, more destructive S-waves and surface waves arrive. Modern systems use networks of seismographs, GPS, and accelerometers. Japan's system can provide up to 20-30 seconds of warning. Safety measures include: Drop, Cover, and Hold On during shaking; securing heavy furniture; having emergency kits; knowing evacuation routes; and building earthquake-resistant structures. Base isolation and dampers are used in modern construction to reduce earthquake damage.",
                "key_concepts": ["early warning", "P-waves", "S-waves", "seismograph network", "base isolation", "earthquake-resistant design"],
                "formulas": [],
                "examples": [
                    "Japan's Earthquake Early Warning system provides 20-30 seconds warning",
                    "Mexico City's 1985 earthquake led to improved building codes",
                    "Base isolation systems can reduce building movement by 80-90%"
                ],
                "experiment": "Build a simple seismograph using a pen, string, and a box. Attach a pen to a hanging weight and drag paper beneath it. Simulate vibrations to see how seismic waves are recorded."
            }
        ]
    },
    {
        "id": 9,
        "title": "Weathering",
        "definitions": {
            "Weathering": "The breakdown and decomposition of rocks at or near the Earth's surface by physical, chemical, or biological processes.",
            "Physical (Mechanical) Weathering": "The breakdown of rocks into smaller pieces without changing their chemical composition.",
            "Chemical Weathering": "The breakdown of rocks through chemical reactions that change their mineral composition.",
            "Biological Weathering": "The breakdown of rocks by living organisms (plants, animals, humans).",
            "Frost Wedging (Freeze-Thaw)": "Water freezes in rock cracks, expands, and breaks the rock apart.",
            "Thermal Expansion": "Repeated heating and cooling causes rocks to expand and contract, leading to cracking.",
            "Exfoliation": "The peeling of rock layers due to pressure release when overlying rocks are removed.",
            "Oxidation": "A chemical reaction where oxygen combines with minerals (e.g., iron rusting).",
            "Hydrolysis": "A chemical reaction between minerals and water that breaks down the mineral structure.",
            "Carbonation": "The reaction of carbonic acid (CO2 + water) with rocks, especially limestone.",
            "Solution": "The dissolving of soluble rocks (e.g., salt, limestone) by water.",
            "Regolith": "The layer of loose, weathered material covering solid rock.",
            "Soil": "The upper layer of regolith that supports plant growth, containing organic matter (humus).",
            "Humus": "Dark, organic material in soil formed from decomposed plant and animal matter.",
            "Laterite": "A type of soil rich in iron and aluminium, formed in hot, wet tropical areas."
        },
        "key_concepts": {
            "physical_weathering_types": "Frost wedging, thermal expansion, exfoliation, salt crystallization, unloading.",
            "chemical_weathering_types": "Oxidation, hydrolysis, carbonation, solution, hydration.",
            "biological_weathering": "Plant roots grow in cracks, burrowing animals, human activities (mining, farming).",
            "climate_effect": "Physical weathering dominates in cold/dry climates; chemical weathering dominates in hot/wet climates.",
            "frost_wedging": "Water expands 9% when it freezes, exerting pressure that breaks rocks (common in mountains).",
            "oxidation_example": "Iron-bearing minerals react with oxygen to form rust (iron oxide), weakening the rock.",
            "carbonation_limestone": "CO2 dissolves in water to form carbonic acid, which dissolves limestone (creates caves, sinkholes).",
            "soil_formation": "Weathering of parent rock + organic matter (humus) = soil. Takes hundreds to thousands of years.",
            "soil_horizons": "O (organic), A (topsoil), B (subsoil), C (weathered parent material), R (bedrock).",
            "erosion_vs_weathering": "Weathering breaks down rocks in place; erosion transports the broken material."
        },
        "notable_figures": [
            "James Hutton (1726-1797) - Father of modern geology, studied weathering and soil formation",
            "Charles Darwin (1809-1882) - Studied the role of earthworms in soil formation",
            "John Muir (1838-1914) - Naturalist who documented weathering in Yosemite",
            "Vasily Dokuchaev (1846-1903) - Father of soil science, studied soil formation"
        ],
        "important_events": [
            "1785 - Hutton publishes Theory of the Earth, describing weathering processes",
            "1859 - Darwin publishes 'The Formation of Vegetable Mould' on earthworms and soil",
            "1875 - Dokuchaev establishes the scientific study of soil",
            "1920s - Development of soil classification systems",
            "1930s - Dust Bowl in USA highlights importance of soil conservation"
        ],
        "worked_examples": [
            "What is the difference between weathering and erosion? Weathering breaks down rocks in place; erosion transports the material.",
            "How does frost wedging break rocks? Water freezes in cracks, expands by 9%, and exerts pressure that breaks the rock.",
            "What is oxidation in weathering? Oxygen combines with minerals (like iron) to form rust, weakening the rock.",
            "Why is chemical weathering faster in tropical climates? High temperature and moisture accelerate chemical reactions."
        ],
        "exercises": [
            {"question": "What is weathering?", "answer": "The breakdown and decomposition of rocks at or near the Earth's surface by physical, chemical, or biological processes."},
            {"question": "What is the difference between physical and chemical weathering?", "answer": "Physical weathering breaks rocks into smaller pieces without changing composition; chemical weathering changes the mineral composition."},
            {"question": "How does frost wedging work?", "answer": "Water enters rock cracks, freezes, expands by 9%, and exerts pressure that breaks the rock apart."},
            {"question": "What is oxidation in weathering?", "answer": "A chemical reaction where oxygen combines with minerals (e.g., iron) to form rust, weakening the rock."},
            {"question": "How does carbonation affect limestone?", "answer": "CO2 dissolves in water to form carbonic acid, which dissolves limestone, creating caves and sinkholes."},
            {"question": "What is biological weathering? Give examples.", "answer": "Breakdown of rocks by living organisms. Examples: plant roots in cracks, burrowing animals, human mining."},
            {"question": "What is the difference between regolith and soil?", "answer": "Regolith is loose weathered material; soil is regolith with organic matter (humus) that supports plant growth."},
            {"question": "What are the soil horizons?", "answer": "O (organic), A (topsoil), B (subsoil), C (weathered parent material), R (bedrock)."},
            {"question": "Why is chemical weathering faster in hot, wet climates?", "answer": "High temperature and moisture accelerate chemical reactions."},
            {"question": "What is laterite soil?", "answer": "A soil rich in iron and aluminium, formed in hot, wet tropical areas through intense chemical weathering."}
        ],
        "key_facts": [
            "Water expands by 9% when it freezes, making frost wedging very effective.",
            "It can take hundreds to thousands of years to form 1 cm of soil.",
            "The Statue of Liberty's copper has turned green due to oxidation (patina).",
            "Carbonation creates spectacular cave systems like Mammoth Cave (USA) and Meghalaya caves (India).",
            "Darwin estimated earthworms move about 10 tons of soil per acre per year.",
            "The Grand Canyon was formed by a combination of weathering and erosion over millions of years.",
            "Laterite soils are found in the Western Ghats and Northeast India.",
            "Exfoliation creates dome-shaped landforms like Half Dome in Yosemite."
        ],
        "enriched_topics": [
            {
                "topic": "Soil Formation and Conservation",
                "sub_topic": "How Weathering Creates Soil and Why We Must Protect It",
                "detailed_content": "Soil is formed through the weathering of parent rock combined with the accumulation of organic matter (humus) from decomposed plants and animals. The process takes hundreds to thousands of years. Five factors influence soil formation: parent material, climate, organisms, topography, and time (Jenny's equation). Soil has distinct horizons (O, A, B, C, R). Soil is a non-renewable resource on human timescales — losing topsoil to erosion is a major environmental problem. Conservation methods include contour ploughing, terracing, crop rotation, cover crops, and reduced tillage. The 1930s Dust Bowl in the USA showed the devastating effects of poor soil management.",
                "key_concepts": ["soil formation", "humus", "soil horizons", "parent material", "soil conservation", "erosion"],
                "formulas": [],
                "examples": [
                    "Dust Bowl (1930s USA) - poor farming led to massive soil erosion",
                    "Terracing in Himalayas - prevents soil erosion on slopes",
                    "Contour ploughing - ploughing along contour lines to reduce runoff"
                ],
                "experiment": "Collect soil from different locations. Compare colour, texture, and organic content. Place soil in a jar with water, shake, and let settle to see the layers (sand, silt, clay, organic matter)."
            }
        ]
    },
    {
        "id": 10,
        "title": "Denudation",
        "definitions": {
            "Denudation": "The overall process of wearing down and reshaping the Earth's surface by weathering, erosion, and mass wasting.",
            "Erosion": "The removal and transport of weathered material by agents like water, wind, ice, and gravity.",
            "Mass Wasting (Mass Movement)": "The downward movement of rock and soil under the influence of gravity.",
            "Landslide": "A rapid mass movement of rock, debris, or earth down a slope.",
            "Creep": "A slow, gradual movement of soil and regolith down a slope.",
            "Slump": "A mass movement where a block of material moves down a curved surface.",
            "River Erosion": "The wearing away of land by flowing water in rivers.",
            "Wind Erosion (Aeolian)": "The wearing away of land by wind, common in arid regions.",
            "Glacial Erosion": "The wearing away of land by moving glaciers through plucking and abrasion.",
            "Plucking": "When a glacier freezes onto and pulls away rock fragments.",
            "Abrasion": "When rocks embedded in a glacier scrape and grind against the bedrock.",
            "Deposition": "The laying down of eroded material by an agent of erosion.",
            "Alluvial Fan": "A fan-shaped deposit of sediment at the base of a mountain.",
            "Moraine": "Accumulated debris (till) deposited by a glacier.",
            "Dune": "A hill of sand formed by wind deposition.",
            "Meander": "A winding curve or bend in a river course."
        },
        "key_concepts": {
            "denudation_process": "Weathering → Mass wasting → Erosion → Deposition. Together, these processes reduce landforms to sea level over millions of years (base level).",
            "river_stages": "Youthful (V-shaped valley, waterfalls), Mature (meanders, floodplain), Old (delta, estuary).",
            "river_landforms": "V-shaped valley, gorge, canyon, waterfall, meander, oxbow lake, floodplain, delta, estuary.",
            "wind_landforms": "Erosional: mushroom rocks, yardangs. Depositional: sand dunes, loess plains.",
            "glacial_landforms": "Erosional: U-shaped valley, cirque, arête, horn. Depositional: moraine, drumlin, esker.",
            "mass_wasting_types": "Fall (rockfall), Slide (landslide), Slump, Creep, Flow (mudflow).",
            "factors_affecting": "Slope gradient, water content, vegetation, rock type, and earthquake trigger mass wasting.",
            "base_level": "The lowest level to which a river can erode, typically sea level.",
            "graded_river": "A river that has achieved a balance between erosion and deposition.",
            "human_impact": "Deforestation, mining, and construction accelerate denudation and erosion."
        },
        "notable_figures": [
            "James Hutton (1726-1797) - Uniformitarianism: present is the key to the past",
            "William Morris Davis (1850-1934) - Cycle of erosion theory",
            "G.K. Gilbert (1843-1918) - Studied river and coastal processes",
            "Charles Darwin (1809-1882) - Studied coral reefs and erosion"
        ],
        "important_events": [
            "1785 - Hutton establishes uniformitarianism",
            "1875 - Davis proposes the cycle of erosion",
            "1900s - Development of geomorphology as a science",
            "1930s - Dust Bowl highlights human impact on denudation",
            "1970s - Modern understanding of plate tectonics integrates with denudation"
        ],
        "worked_examples": [
            "What is denudation? The overall process of wearing down the Earth's surface by weathering, erosion, and mass wasting.",
            "What is the difference between erosion and deposition? Erosion is the removal and transport of material; deposition is the laying down of that material.",
            "How is a U-shaped valley different from a V-shaped valley? U-shaped valleys are carved by glaciers; V-shaped valleys are carved by rivers.",
            "What is a meander? A winding curve in a river course, formed in the mature stage."
        ],
        "exercises": [
            {"question": "What is denudation?", "answer": "The overall process of wearing down and reshaping the Earth's surface by weathering, erosion, and mass wasting."},
            {"question": "What are the agents of erosion?", "answer": "Water (rivers, waves), wind, ice (glaciers), and gravity."},
            {"question": "What is the difference between a V-shaped and U-shaped valley?", "answer": "V-shaped valleys are carved by river erosion; U-shaped valleys are carved by glacial erosion."},
            {"question": "What is mass wasting? Give examples.", "answer": "The downward movement of rock and soil under gravity. Examples: landslides, creep, slump, rockfall."},
            {"question": "What landforms are created by river erosion?", "answer": "V-shaped valleys, gorges, canyons, waterfalls, meanders, oxbow lakes, floodplains, deltas."},
            {"question": "What landforms are created by wind erosion?", "answer": "Mushroom rocks, yardangs, deflation hollows."},
            {"question": "What is a moraine?", "answer": "Accumulated debris (till) deposited by a glacier."},
            {"question": "What is an oxbow lake?", "answer": "A crescent-shaped lake formed when a meander is cut off from the main river."},
            {"question": "What is the base level of a river?", "answer": "The lowest level to which a river can erode, typically sea level."},
            {"question": "How does human activity affect denudation?", "answer": "Deforestation, mining, and construction accelerate erosion and denudation."}
        ],
        "key_facts": [
            "The Grand Canyon was carved by the Colorado River over 5-6 million years.",
            "The Himalayas are still rising faster than they are being eroded.",
            "Wind can transport sand particles up to 1 meter above the ground.",
            "Glaciers move at speeds from a few cm to several meters per day.",
            "The Mississippi River delta is one of the largest in the world.",
            "The Sahara Desert's sand has been transported to the Amazon rainforest by wind.",
            "Landslides cause billions of dollars in damage and many deaths each year.",
            "The Great Barrier Reef is the largest living structure on Earth, visible from space."
        ],
        "enriched_topics": [
            {
                "topic": "The Cycle of Erosion (Davisian Cycle)",
                "sub_topic": "How Landscapes Evolve Over Time",
                "detailed_content": "William Morris Davis proposed that landscapes evolve through a cycle: Youth (steep gradients, rapid downcutting, V-shaped valleys), Maturity (reduced gradient, lateral erosion, meanders develop), and Old Age (very low gradient, wide floodplains, near base level). Uplift resets the cycle. While modern geomorphology has refined Davis's ideas, the concept that landscapes evolve over time remains fundamental. Denudation works to reduce all landforms toward base level (sea level), but tectonic uplift can counteract this. The balance between uplift and denudation determines the landscape's character.",
                "key_concepts": ["youthful stage", "mature stage", "old age", "base level", "uplift", "graded river"],
                "formulas": [],
                "examples": [
                    "Youthful: Himalayan rivers with V-shaped valleys and waterfalls",
                    "Mature: Ganga plain with meanders and floodplains",
                    "Old: Coastal plains with deltas and estuaries"
                ],
                "experiment": "Create a sand model with a slope. Pour water at the top to simulate a river. Observe how the channel changes from V-shaped (youth) to meandering (mature) as the slope decreases."
            }
        ]
    },
    {
        "id": 11,
        "title": "Hydrosphere",
        "definitions": {
            "Hydrosphere": "All the water on Earth's surface, including oceans, seas, lakes, rivers, glaciers, and groundwater.",
            "Ocean": "A vast body of salt water covering about 71% of Earth's surface.",
            "Sea": "A smaller body of salt water, often partially enclosed by land.",
            "Salinity": "The amount of dissolved salts in water, usually measured in parts per thousand (‰).",
            "Water Cycle (Hydrological Cycle)": "The continuous movement of water on, above, and below the Earth's surface.",
            "Evaporation": "The process by which water changes from liquid to gas (water vapour).",
            "Condensation": "The process by which water vapour changes back into liquid water.",
            "Precipitation": "Any form of water (rain, snow, hail, sleet) that falls from clouds to the ground.",
            "Infiltration": "The process by which water on the ground surface enters the soil.",
            "Runoff": "The flow of water over the Earth's surface toward rivers, lakes, and oceans.",
            "Groundwater": "Water found underground in the cracks and spaces in soil, sand, and rock.",
            "Ocean Currents": "Continuous, directed movements of ocean water, caused by wind, temperature, and salinity differences.",
            "Warm Current": "An ocean current that carries warm water from the equator toward the poles.",
            "Cold Current": "An ocean current that carries cold water from the poles toward the equator.",
            "Tides": "The periodic rise and fall of sea levels caused by the gravitational pull of the Moon and Sun.",
            "Waves": "Rhythmic movements of water on the ocean surface, caused by wind."
        },
        "key_concepts": {
            "ocean_coverage": "Oceans cover about 71% of Earth's surface; only 29% is land.",
            "major_oceans": "Pacific (largest, deepest), Atlantic, Indian, Southern (Antarctic), Arctic (smallest, shallowest).",
            "salinity_average": "Average ocean salinity is about 35‰ (35 grams of salt per 1 kg of seawater).",
            "fresh_water": "Only about 2.5% of Earth's water is fresh; of that, 68.7% is locked in ice caps and glaciers.",
            "water_cycle_stages": "Evaporation → Condensation → Precipitation → Infiltration/Runoff → back to oceans.",
            "ocean_current_causes": "Wind, temperature differences, salinity differences, Earth's rotation (Coriolis effect), and shape of coastlines.",
            "warm_currents": "Gulf Stream, Kuroshio, Brazil Current, Agulhas Current — moderate coastal climates.",
            "cold_currents": "California Current, Peru (Humboldt) Current, Canary Current, Labrador Current — cool coastal climates.",
            "tides_cause": "Gravitational pull of the Moon (main) and Sun. Spring tides (full/new moon, higher) and Neap tides (quarter moon, lower).",
            "ocean_depth": "Average ocean depth is about 3,700 m; Mariana Trench is the deepest (10,994 m)."
        },
        "notable_figures": [
            "Matthew Fontaine Maury (1806-1873) - Father of physical oceanography",
            "Charles Wyville Thomson (1830-1882) - Led the Challenger Expedition (1872-1876)",
            "Jacque Cousteau (1910-1997) - Pioneered underwater exploration and conservation",
            "Svante Arrhenius (1859-1927) - Studied ocean chemistry and salinity"
        ],
        "important_events": [
            "1872-1876 - Challenger Expedition, first major oceanographic research voyage",
            "1960 - Trieste reaches the bottom of Mariana Trench (10,916 m)",
            "1977 - Discovery of hydrothermal vents and deep-sea ecosystems",
            "1990s - TOPEX/Poseidon satellite begins precise ocean height measurement",
            "2012 - James Cameron dives solo to the bottom of Challenger Deep"
        ],
        "worked_examples": [
            "What is the hydrosphere? All the water on Earth's surface, including oceans, seas, lakes, rivers, and groundwater.",
            "What is salinity? The amount of dissolved salts in water, measured in parts per thousand (‰).",
            "How do ocean currents affect climate? Warm currents raise coastal temperatures; cold currents lower them.",
            "What causes tides? The gravitational pull of the Moon (main) and Sun on Earth's oceans."
        ],
        "exercises": [
            {"question": "What is the hydrosphere?", "answer": "All the water on Earth's surface, including oceans, seas, lakes, rivers, glaciers, and groundwater."},
            {"question": "What percentage of Earth's surface is covered by water?", "answer": "About 71%."},
            {"question": "Name the five major oceans in order of size.", "answer": "Pacific, Atlantic, Indian, Southern (Antarctic), Arctic."},
            {"question": "What is salinity? What is the average ocean salinity?", "answer": "The amount of dissolved salts in water. Average ocean salinity is about 35‰."},
            {"question": "Describe the water cycle.", "answer": "Evaporation → Condensation → Precipitation → Infiltration/Runoff → back to oceans (continuous cycle)."},
            {"question": "What causes ocean currents?", "answer": "Wind, temperature and salinity differences, Earth's rotation (Coriolis effect), and coastline shape."},
            {"question": "What is the difference between warm and cold currents?", "answer": "Warm currents carry warm water from the equator toward poles; cold currents carry cold water from poles toward the equator."},
            {"question": "What causes tides? Name the two types.", "answer": "Gravitational pull of the Moon and Sun. Spring tides (higher, full/new moon) and Neap tides (lower, quarter moon)."},
            {"question": "How much of Earth's water is fresh water?", "answer": "About 2.5%; of that, 68.7% is locked in ice caps and glaciers."},
            {"question": "What is the deepest point in the ocean?", "answer": "The Mariana Trench (Challenger Deep) at about 10,994 m."}
        ],
        "key_facts": [
            "The Pacific Ocean is larger than all the land on Earth combined.",
            "The Mariana Trench is deeper than Mount Everest is tall.",
            "The Dead Sea has a salinity of about 340‰ (nearly 10× ocean salinity).",
            "Ocean currents can take 1,000 years to complete a full cycle (global conveyor belt).",
            "The Gulf Stream keeps Northwestern Europe warmer than other regions at the same latitude.",
            "About 97% of Earth's water is in the oceans (salt water).",
            "Tsunamis are not tides — they are caused by underwater earthquakes or volcanic eruptions.",
            "The Challenger Deep is so deep that a mountain (Everest) placed there would still be over 2 km underwater."
        ],
        "enriched_topics": [
            {
                "topic": "Ocean Circulation and Climate",
                "sub_topic": "How Ocean Currents Regulate Earth's Climate",
                "detailed_content": "Ocean currents act as a global conveyor belt, redistributing heat from the equator to the poles. Warm currents (like the Gulf Stream) carry heat from tropical regions, moderating the climate of coastal areas. Cold currents (like the Peru Current) cool tropical coasts. The Thermohaline Circulation (global conveyor belt) is driven by differences in temperature (thermo) and salinity (haline). This circulation takes about 1,000 years to complete a full cycle. Disruptions to this circulation (e.g., from melting ice caps adding fresh water) could have dramatic climate effects. El Niño and La Niña are periodic disruptions of Pacific Ocean currents that affect global weather patterns.",
                "key_concepts": ["thermohaline circulation", "Gulf Stream", "El Niño", "La Niña", "heat redistribution", "global conveyor belt"],
                "formulas": [],
                "examples": [
                    "Gulf Stream - keeps Europe 5-10°C warmer than expected",
                    "El Niño - warm Pacific current causing global weather disruptions",
                    "Peru (Humboldt) Current - creates the Atacama Desert (dry coast)"
                ],
                "experiment": "Fill a clear container with cold water (blue dye) and warm water (red dye). Observe how they mix and circulate. This demonstrates how temperature differences drive ocean currents."
            }
        ]
    },
    {
        "id": 12,
        "title": "Composition and Structure of the Atmosphere",
        "definitions": {
            "Atmosphere": "The layer of gases that surrounds the Earth, held by gravity. It protects life and regulates temperature.",
            "Nitrogen (N2)": "The most abundant gas in the atmosphere (78.08%). Essential for plant growth.",
            "Oxygen (O2)": "The second most abundant gas (20.95%). Essential for respiration and combustion.",
            "Argon (Ar)": "An inert gas present in the atmosphere (0.93%).",
            "Carbon Dioxide (CO2)": "A greenhouse gas (0.04%) that traps heat and is essential for photosynthesis.",
            "Ozone (O3)": "A form of oxygen found in the stratosphere that absorbs harmful UV radiation.",
            "Troposphere": "The lowest layer of the atmosphere (0-12 km) where weather occurs.",
            "Stratosphere": "The second layer (12-50 km) containing the ozone layer.",
            "Mesosphere": "The third layer (50-80 km) where meteors burn up.",
            "Thermosphere": "The fourth layer (80-700 km) with very high temperatures; contains the ionosphere.",
            "Exosphere": "The outermost layer (700-10,000 km) where atmosphere merges with space.",
            "Greenhouse Gases": "Gases (CO2, methane, water vapour, ozone) that trap heat in the atmosphere.",
            "Aerosols": "Tiny solid and liquid particles suspended in the atmosphere (dust, smoke, salt).",
            "Homosphere": "The lower atmosphere (up to 100 km) where gas composition is relatively uniform.",
            "Heterosphere": "The upper atmosphere (above 100 km) where gases are layered by weight."
        },
        "key_concepts": {
            "composition_of_air": "Nitrogen 78.08%, Oxygen 20.95%, Argon 0.93%, CO2 0.04%, trace gases and water vapour.",
            "layers_of_atmosphere": "Five layers: Troposphere, Stratosphere, Mesosphere, Thermosphere, Exosphere (from lowest to highest).",
            "troposphere": "0-12 km. Contains 75% of atmospheric mass. Weather occurs here. Temperature decreases with height (6.5°C/km).",
            "stratosphere": "12-50 km. Contains ozone layer. Temperature increases with height (absorbs UV). Good for aircraft.",
            "mesosphere": "50-80 km. Temperature decreases with height. Meteors burn up here. Coldest layer (-90°C).",
            "thermosphere": "80-700 km. Temperature increases with height (up to 2,000°C). Contains ionosphere (radio communication).",
            "exosphere": "700-10,000 km. Merges with space. Contains satellites and the exobase.",
            "greenhouse_effect": "Greenhouse gases trap heat, keeping Earth warm enough for life (average 15°C instead of -18°C).",
            "ozone_layer": "Located in stratosphere (20-30 km). Absorbs 97-99% of Sun's harmful UV radiation.",
            "atmospheric_pressure": "Decreases with altitude. Sea level pressure is 1013.25 hPa. About 50% of atmosphere is below 5.5 km."
        },
        "notable_figures": [
            "Joseph Priestley (1733-1804) - Discovered oxygen (1774)",
            "Carl Sagan (1934-1996) - Studied planetary atmospheres and greenhouse effect",
            "Vladimir Koppen (1846-1940) - Developed the Koppen climate classification",
            "Sherwood Rowland (1927-2012) - Discovered CFCs deplete the ozone layer (Nobel Prize 1995)"
        ],
        "important_events": [
            "1774 - Joseph Priestley discovered oxygen",
            "1801 - Joseph Gay-Lussac reached 7,000 m in a hot air balloon, studying atmosphere",
            "1913 - Discovery of the ozone layer by Buisson and Fabry",
            "1985 - Discovery of the ozone hole over Antarctica",
            "1987 - Montreal Protocol to phase out ozone-depleting substances",
            "2015 - Paris Agreement on climate change"
        ],
        "worked_examples": [
            "What are the two most abundant gases in the atmosphere? Nitrogen (78%) and Oxygen (21%).",
            "Which layer contains the ozone layer? The Stratosphere (12-50 km).",
            "Why does temperature increase in the stratosphere? Because the ozone layer absorbs UV radiation, heating the air.",
            "What is the greenhouse effect? Gases like CO2 trap heat in the atmosphere, keeping Earth warm."
        ],
        "exercises": [
            {"question": "What is the atmosphere? Name its two most abundant gases.", "answer": "The layer of gases surrounding Earth. Nitrogen (78%) and Oxygen (21%)."},
            {"question": "Name the five layers of the atmosphere in order.", "answer": "Troposphere, Stratosphere, Mesosphere, Thermosphere, Exosphere."},
            {"question": "Which layer is the lowest and where does weather occur?", "answer": "Troposphere (0-12 km). All weather occurs here."},
            {"question": "What is the ozone layer and where is it located?", "answer": "A layer of O3 in the stratosphere (20-30 km) that absorbs harmful UV radiation."},
            {"question": "Why is the stratosphere good for aircraft?", "answer": "It has stable conditions, no weather turbulence, and the ozone layer."},
            {"question": "What is the greenhouse effect? Name some greenhouse gases.", "answer": "Process where gases trap heat. Gases: CO2, methane, water vapour, ozone."},
            {"question": "What is the coldest layer of the atmosphere?", "answer": "The Mesosphere (can reach -90°C)."},
            {"question": "What is the ionosphere and where is it?", "answer": "A region in the thermosphere (80-700 km) that reflects radio waves, useful for communication."},
            {"question": "What is the Montreal Protocol?", "answer": "An international treaty (1987) to phase out ozone-depleting substances like CFCs."},
            {"question": "How does atmospheric pressure change with altitude?", "answer": "It decreases with altitude. About 50% of the atmosphere is below 5.5 km."}
        ],
        "key_facts": [
            "The atmosphere extends up to about 10,000 km above Earth's surface.",
            "Nitrogen makes up 78% and Oxygen 21% of the atmosphere.",
            "The troposphere contains 75% of the atmosphere's mass and all weather phenomena.",
            "The ozone layer absorbs 97-99% of the Sun's harmful UV radiation.",
            "Without the greenhouse effect, Earth's average temperature would be -18°C (frozen).",
            "CO2 concentration has increased from 280 ppm (pre-industrial) to over 420 ppm (2024).",
            "The Kármán line (100 km) is the boundary between Earth's atmosphere and space.",
            "Water vapour varies from 0-4% depending on location and temperature."
        ],
        "enriched_topics": [
            {
                "topic": "Atmospheric Layers and Their Functions",
                "sub_topic": "How Each Layer of the Atmosphere Protects and Sustains Life",
                "detailed_content": "Each layer of the atmosphere serves a unique function. The Troposphere (0-12 km) contains 75% of atmospheric mass and all weather; temperature decreases with height. The Stratosphere (12-50 km) contains the ozone layer that absorbs UV radiation; temperature increases with height. The Mesosphere (50-80 km) burns up meteors, protecting Earth; it is the coldest layer. The Thermosphere (80-700 km) absorbs high-energy solar radiation; temperature rises to 2,000°C (but air is too thin to feel hot); it contains the ionosphere for radio communication and the auroras. The Exosphere (700-10,000 km) merges with space and contains satellites. Together, these layers regulate temperature, block harmful radiation, and enable life on Earth.",
                "key_concepts": ["troposphere", "stratosphere", "mesosphere", "thermosphere", "exosphere", "ozone layer", "ionosphere"],
                "formulas": [],
                "examples": [
                    "Troposphere - weather, aviation (commercial flights)",
                    "Stratosphere - ozone layer, jet aircraft",
                    "Thermosphere - International Space Station orbits here, auroras"
                ],
                "experiment": "Create a layered model of the atmosphere using different colored materials. Label each layer with its altitude range and key features (weather, ozone, meteors, satellites)."
            }
        ]
    },
    {
        "id": 13,
        "title": "Insolation",
        "definitions": {
            "Insolation": "Incoming solar radiation — the amount of solar energy received by the Earth's surface.",
            "Solar Radiation": "Energy emitted by the Sun in the form of electromagnetic waves.",
            "Terrestrial Radiation": "Long-wave radiation emitted by the Earth's surface after absorbing solar energy.",
            "Albedo": "The fraction of solar energy reflected by a surface (snow has high albedo, ocean has low albedo).",
            "Solar Constant": "The amount of solar energy received at the top of the atmosphere (about 1,361 W/m²).",
            "Angle of Incidence": "The angle at which solar rays strike the Earth's surface; affects the intensity of insolation.",
            "Heat Budget": "The balance between incoming solar radiation and outgoing terrestrial radiation.",
            "Radiation Balance": "The equilibrium between energy received from the Sun and energy lost to space.",
            "Scattering": "The deflection of solar radiation by atmospheric particles, changing its direction.",
            "Reflection": "The bouncing back of solar radiation by surfaces (clouds, ice, snow).",
            "Absorption": "The process by which surfaces take in solar radiation and convert it to heat.",
            "Diurnal Range of Temperature": "The difference between the maximum and minimum temperature in a day.",
            "Annual Range of Temperature": "The difference between the mean temperatures of the hottest and coldest months.",
            "Lapse Rate": "The rate at which temperature decreases with altitude (about 6.5°C per km in the troposphere).",
            "Isotherm": "A line on a map connecting points of equal temperature."
        },
        "key_concepts": {
            "insolation_factors": "Angle of incidence, duration of daylight, transparency of the atmosphere, albedo of the surface.",
            "angle_effect": "Direct rays (high angle) concentrate energy over a small area = more heating; slanting rays (low angle) spread energy = less heating.",
            "latitude_effect": "Equator receives direct rays (hot); poles receive slanting rays (cold).",
            "daylight_duration": "Longer days = more insolation. At poles, 6 months of daylight and 6 months of darkness.",
            "atmospheric_absorption": "About 30% of solar radiation is reflected/scattered, 19% absorbed by atmosphere, 51% reaches the surface.",
            "earth_heat_budget": "Of 100 units of incoming solar radiation: 30 reflected, 19 absorbed by atmosphere, 51 absorbed by surface. Surface emits 117 units (69 convection, 48 radiation); atmosphere radiates 96 back to space and 106 back to surface.",
            "terrestrial_radiation": "Earth emits long-wave radiation; greenhouse gases absorb and re-radiate it, warming the atmosphere.",
            "temperature_inversion": "When temperature increases with altitude instead of decreasing (common in winter nights).",
            "continentality": "Interior regions have greater temperature ranges than coastal regions (water heats/cools slowly).",
            "marine_effect": "Oceans moderate coastal temperatures (smaller diurnal and annual ranges)."
        },
        "notable_figures": [
            "Joseph Fourier (1768-1830) - First to describe the greenhouse effect",
            "Svante Arrhenius (1859-1927) - Calculated the effect of CO2 on global temperature (Nobel Prize 1903)",
            "Angström (1857-1910) - Measured solar radiation and atmospheric absorption",
            "Keeling, Charles (1928-2005) - Started continuous CO2 measurements at Mauna Loa (1958)"
        ],
        "important_events": [
            "1824 - Fourier describes the greenhouse effect",
            "1896 - Arrhenius calculates that doubling CO2 would raise temperature by 5-6°C",
            "1958 - Keeling begins continuous CO2 measurements (Keeling Curve)",
            "1979 - First World Climate Conference",
            "2013 - CO2 concentration exceeds 400 ppm for the first time in modern history"
        ],
        "worked_examples": [
            "What is insolation? Incoming solar radiation — the amount of solar energy received by Earth's surface.",
            "Why is it hotter at the equator than at the poles? The equator receives direct rays (concentrated energy); poles receive slanting rays (spread out).",
            "What is albedo? The fraction of solar energy reflected by a surface. Snow has high albedo; ocean has low albedo.",
            "What is the greenhouse effect? Greenhouse gases absorb terrestrial radiation and re-radiate it, warming the atmosphere."
        ],
        "exercises": [
            {"question": "What is insolation?", "answer": "Incoming solar radiation — the amount of solar energy received by the Earth's surface."},
            {"question": "What factors affect the amount of insolation?", "answer": "Angle of incidence, duration of daylight, transparency of the atmosphere, and albedo of the surface."},
            {"question": "Why is it hotter at the equator than at the poles?", "answer": "The equator receives direct rays (concentrated energy over a small area); poles receive slanting rays (spread over a larger area)."},
            {"question": "What is albedo? Which surface has the highest albedo?", "answer": "The fraction of solar energy reflected by a surface. Fresh snow has the highest albedo (up to 90%)."},
            {"question": "What is the Earth's heat budget?", "answer": "The balance between incoming solar radiation and outgoing terrestrial radiation, maintaining Earth's average temperature."},
            {"question": "What is terrestrial radiation?", "answer": "Long-wave radiation emitted by the Earth's surface after absorbing solar energy."},
            {"question": "What is the greenhouse effect? How does it work?", "answer": "Greenhouse gases (CO2, methane, water vapour) absorb terrestrial radiation and re-radiate it, warming the atmosphere."},
            {"question": "What is a temperature inversion?", "answer": "When temperature increases with altitude instead of decreasing (common on clear winter nights)."},
            {"question": "Why do coastal areas have smaller temperature ranges than inland areas?", "answer": "Water heats and cools more slowly than land, moderating coastal temperatures (marine effect)."},
            {"question": "What is the solar constant?", "answer": "The amount of solar energy received at the top of the atmosphere, about 1,361 W/m²."}
        ],
        "key_facts": [
            "The Sun is about 150 million km from Earth.",
            "Only about 51% of incoming solar radiation reaches the Earth's surface.",
            "The solar constant is about 1,361 W/m².",
            "Fresh snow reflects up to 90% of incoming solar radiation (high albedo).",
            "Dark ocean water reflects only about 5-10% of incoming radiation (low albedo).",
            "Without the greenhouse effect, Earth's average temperature would be -18°C.",
            "CO2 has increased from 280 ppm (pre-industrial) to over 420 ppm (2024).",
            "The Keeling Curve shows the continuous rise in atmospheric CO2 since 1958."
        ],
        "enriched_topics": [
            {
                "topic": "Global Warming and the Enhanced Greenhouse Effect",
                "sub_topic": "How Human Activities Are Changing Earth's Heat Budget",
                "detailed_content": "The natural greenhouse effect keeps Earth warm enough for life. However, human activities (burning fossil fuels, deforestation, industry) have increased greenhouse gas concentrations, enhancing the greenhouse effect and causing global warming. CO2 has risen from 280 ppm (pre-industrial) to over 420 ppm (2024). Methane, nitrous oxide, and CFCs also contribute. Consequences include rising global temperatures, melting ice caps, sea-level rise, more extreme weather, and ocean acidification. The Paris Agreement (2015) aims to limit warming to 1.5-2°C above pre-industrial levels. Solutions include renewable energy, reforestation, energy efficiency, and carbon capture.",
                "key_concepts": ["global warming", "enhanced greenhouse effect", "CO2", "fossil fuels", "Paris Agreement", "carbon footprint"],
                "formulas": [],
                "examples": [
                    "CO2 increased from 280 ppm (1750) to 420+ ppm (2024)",
                    "Global average temperature has risen 1.1°C since pre-industrial times",
                    "Arctic ice is melting at 13% per decade"
                ],
                "experiment": "Create two sealed jars: one with normal air, one with added CO2 (from baking soda + vinegar). Place both in sunlight and measure temperature over time. The CO2 jar will heat up more, demonstrating the greenhouse effect."
            }
        ]
    },
    {
        "id": 14,
        "title": "Atmospheric Pressure and Winds",
        "definitions": {
            "Atmospheric Pressure": "The force exerted by the weight of air on the Earth's surface. Measured in millibars (mb) or hectopascals (hPa).",
            "Barometer": "An instrument for measuring atmospheric pressure.",
            "Isobar": "A line on a map connecting points of equal atmospheric pressure.",
            "High Pressure (Anticyclone)": "An area where atmospheric pressure is higher than surrounding areas; associated with clear, dry weather.",
            "Low Pressure (Cyclone)": "An area where atmospheric pressure is lower than surrounding areas; associated with cloudy, wet weather.",
            "Wind": "The horizontal movement of air from high pressure to low pressure areas.",
            "Trade Winds": "Permanent winds blowing from the subtropical high-pressure belts toward the equator (Easterlies).",
            "Westerlies": "Permanent winds blowing from the subtropical high-pressure belts toward the subpolar low-pressure belts (30-60° latitude).",
            "Polar Easterlies": "Cold winds blowing from the polar high-pressure areas toward the subpolar low-pressure belts.",
            "Monsoon": "Seasonal wind system that reverses direction with the seasons, bringing heavy rainfall in summer.",
            "Local Winds": "Winds that blow in a specific area due to local temperature differences (sea breeze, land breeze, valley breeze).",
            "Coriolis Force": "The apparent deflection of moving air (and water) due to Earth's rotation.",
            "Pressure Belt": "Latitudinal zones of high or low atmospheric pressure (Equatorial Low, Subtropical High, Subpolar Low, Polar High).",
            "Jet Stream": "Fast-flowing, narrow air currents in the upper atmosphere (thermosphere/tropopause).",
            "Cyclone": "A large-scale air mass that rotates around a strong low-pressure center.",
            "Anticyclone": "A large-scale air mass that rotates around a strong high-pressure center."
        },
        "key_concepts": {
            "pressure_and_altitude": "Pressure decreases with altitude. Sea level pressure is 1013.25 mb; about 50% of atmosphere is below 5.5 km.",
            "pressure_and_temperature": "Warm air is less dense and rises (low pressure); cold air is denser and sinks (high pressure).",
            "wind_direction": "Air moves from high to low pressure. The greater the pressure difference, the stronger the wind.",
            "coriolis_effect": "Deflects winds to the right in the Northern Hemisphere and to the left in the Southern Hemisphere.",
            "pressure_belts": "Equatorial Low (0-5°), Subtropical High (30-35°), Subpolar Low (60-65°), Polar High (90°).",
            "trade_winds": "Blow from subtropical highs toward equatorial low (NE in NH, SE in SH). Steady and reliable.",
            "westerlies": "Blow from subtropical highs toward subpolar lows (SW in NH, NW in SH). Strong in Southern Hemisphere ('Roaring Forties').",
            "monsoon_mechanism": "Summer: land heats faster than ocean → low pressure over land → moist winds from ocean (rain). Winter: land cools faster → high pressure over land → dry winds from land to ocean.",
            "local_winds": "Sea breeze (day, sea to land), Land breeze (night, land to sea), Valley breeze (day, up valley), Mountain breeze (night, down mountain).",
            "cyclone_types": "Tropical cyclones (warm core, over oceans) and Extratropical cyclones (cold core, over land/sea)."
        },
        "notable_figures": [
            "Evangelista Torricelli (1608-1647) - Invented the barometer (1643)",
            "Edmond Halley (1656-1742) - First to explain trade winds and monsoons",
            "George Hadley (1685-1768) - Described the tropical atmospheric circulation (Hadley Cell)",
            "William Ferrel (1817-1891) - Described the mid-latitude atmospheric circulation (Ferrel Cell)"
        ],
        "important_events": [
            "1643 - Torricelli invents the barometer",
            "1735 - Hadley explains trade winds and tropical circulation",
            "1835 - Coriolis describes the deflection force",
            "1848 - Ferrel describes mid-latitude circulation",
            "1970s - Discovery of the Quasi-Biennial Oscillation in the stratosphere"
        ],
        "worked_examples": [
            "What is atmospheric pressure? The force exerted by the weight of air on the Earth's surface.",
            "Why do winds blow? Air moves from high pressure to low pressure areas.",
            "What is the Coriolis effect? The apparent deflection of moving air due to Earth's rotation (right in NH, left in SH).",
            "What is a monsoon? A seasonal wind system that reverses direction, bringing heavy rainfall in summer."
        ],
        "exercises": [
            {"question": "What is atmospheric pressure? How is it measured?", "answer": "The force exerted by the weight of air on Earth's surface. Measured in millibars (mb) or hectopascals (hPa) using a barometer."},
            {"question": "Why do winds blow?", "answer": "Air moves from high pressure areas to low pressure areas."},
            {"question": "What is the Coriolis effect?", "answer": "The apparent deflection of moving air due to Earth's rotation — to the right in the Northern Hemisphere, to the left in the Southern Hemisphere."},
            {"question": "Name the three main types of permanent winds.", "answer": "Trade Winds, Westerlies, and Polar Easterlies."},
            {"question": "What is a monsoon? How does it form?", "answer": "A seasonal wind system. Summer: low pressure over land draws moist ocean winds (rain). Winter: high pressure over land sends dry winds to ocean."},
            {"question": "What is the difference between a sea breeze and a land breeze?", "answer": "Sea breeze blows from sea to land during the day (land heats faster). Land breeze blows from land to sea at night (land cools faster)."},
            {"question": "What is the difference between a cyclone and an anticyclone?", "answer": "Cyclone: low pressure, winds spiral inward (counterclockwise in NH), brings rain. Anticyclone: high pressure, winds spiral outward (clockwise in NH), brings clear weather."},
            {"question": "What are the pressure belts of the Earth?", "answer": "Equatorial Low (0-5°), Subtropical High (30-35°), Subpolar Low (60-65°), Polar High (90°)."},
            {"question": "Why are the Westerlies called 'Roaring Forties'?", "answer": "In the Southern Hemisphere (40-50° S), there is little land to slow the winds, so they blow very strongly."},
            {"question": "What is a jet stream?", "answer": "Fast-flowing, narrow air currents in the upper atmosphere, reaching speeds of 200-400 km/h."}
        ],
        "key_facts": [
            "Standard sea-level pressure is 1013.25 mb (760 mm of mercury).",
            "The Coriolis effect is zero at the Equator and maximum at the Poles.",
            "Trade winds were named because they were reliable for trade ships.",
            "The 'Doldrums' (Equatorial Low) is a region of calm, light winds near the Equator.",
            "The 'Horse Latitudes' (Subtropical High) is a region of calm winds at 30-35° latitude.",
            "Tropical cyclones are called hurricanes (Atlantic), typhoons (Pacific), and cyclones (Indian Ocean).",
            "The strongest winds on Earth are in jet streams (up to 400 km/h).",
            "Monsoons affect about 40% of the world's population (South and Southeast Asia)."
        ],
        "enriched_topics": [
            {
                "topic": "Global Atmospheric Circulation",
                "sub_topic": "How the Three-Cell Model Explains Wind Patterns",
                "detailed_content": "The Earth's atmosphere circulates in three cells per hemisphere: (1) Hadley Cell (0-30°) - warm air rises at the equator, flows poleward, sinks at 30° (subtropical high); (2) Ferrel Cell (30-60°) - mid-latitude cell driven by the other two; (3) Polar Cell (60-90°) - cold air sinks at the poles, flows equatorward. This circulation creates the pressure belts and wind patterns: Trade Winds (0-30°), Westerlies (30-60°), and Polar Easterlies (60-90°). The Coriolis effect deflects these winds, creating the characteristic global wind patterns. This system distributes heat from the equator to the poles, regulating Earth's climate.",
                "key_concepts": ["Hadley Cell", "Ferrel Cell", "Polar Cell", "pressure belts", "wind patterns", "Coriolis effect"],
                "formulas": [],
                "examples": [
                    "Hadley Cell - creates trade winds and the Intertropical Convergence Zone (ITCZ)",
                    "Ferrel Cell - creates the westerlies and mid-latitude weather",
                    "Polar Cell - creates polar easterlies and cold polar climates"
                ],
                "experiment": "Create a global circulation model using a globe and a heat source (lamp) at the equator. Use smoke or incense to visualize air movement. Observe how warm air rises at the equator and sinks at 30°."
            }
        ]
    },
    {
        "id": 15,
        "title": "Humidity",
        "definitions": {
            "Humidity": "The amount of water vapour present in the air.",
            "Absolute Humidity": "The actual mass of water vapour in a given volume of air (g/m³).",
            "Specific Humidity": "The mass of water vapour per unit mass of air (g/kg).",
            "Relative Humidity": "The ratio of the actual water vapour content to the maximum the air can hold at that temperature, expressed as a percentage.",
            "Dew Point": "The temperature at which air becomes saturated and water vapour condenses into dew.",
            "Saturation": "The state when air holds the maximum amount of water vapour it can at a given temperature.",
            "Condensation": "The process by which water vapour changes into liquid water.",
            "Evaporation": "The process by which liquid water changes into water vapour.",
            "Sublimation": "The direct change of water from solid (ice) to vapour, or vapour to solid, without becoming liquid.",
            "Dew": "Water droplets formed on cool surfaces when air near the surface cools to the dew point.",
            "Frost": "Ice crystals formed when the dew point is below freezing.",
            "Fog": "A cloud at ground level, formed when air near the surface cools to the dew point.",
            "Mist": "Light fog with visibility greater than 1 km.",
            "Cloud": "A visible mass of water droplets or ice crystals suspended in the atmosphere.",
            "Hygrometer": "An instrument for measuring humidity.",
            "Psychrometer": "A type of hygrometer with wet-bulb and dry-bulb thermometers."
        },
        "key_concepts": {
            "temperature_relationship": "Warm air can hold more water vapour than cold air. As temperature increases, the air's capacity to hold moisture increases.",
            "relative_humidity_formula": "RH = (Actual vapour pressure / Saturation vapour pressure) × 100%.",
            "dew_point_meaning": "When air cools to its dew point, it becomes saturated and condensation occurs (dew, fog, clouds).",
            "condensation_conditions": "Air must be saturated (100% RH) and there must be condensation nuclei (dust, salt particles) for droplets to form.",
            "cloud_types": "Cirrus (high, wispy), Cumulus (puffy, fair weather), Stratus (layered, overcast), Cumulonimbus (tall, thunderstorms).",
            "fog_types": "Radiation fog (clear nights), Advection fog (warm air over cold surface), Upslope fog (air rising), Steam fog (cold air over warm water).",
            "measuring_humidity": "Psychrometer (wet-bulb/dry-bulb thermometers), Hygrometer, Satellite remote sensing.",
            "humid_vs_arid": "Humid regions (tropics, coasts) have high RH; arid regions (deserts) have low RH.",
            "human_comfort": "High humidity reduces the body's ability to cool through sweating, making it feel hotter (heat index).",
            "precipitation_formation": "Cloud droplets grow by collision and coalescence (warm clouds) or Bergeron process (cold clouds with ice crystals)."
        },
        "notable_figures": [
            "William Henry (1774-1836) - Formulated Henry's Law relating gas solubility and pressure",
            "Luke Howard (1772-1864) - Classified clouds (Cirrus, Cumulus, Stratus) in 1803",
            "John Dalton (1766-1844) - Studied water vapour and atmospheric pressure",
            "Alexander von Humboldt (1769-1859) - Pioneered the study of atmospheric moisture and climate"
        ],
        "important_events": [
            "1803 - Luke Howard classifies clouds",
            "1802 - Dalton publishes work on water vapour in the atmosphere",
            "1840s - Development of the psychrometer for measuring humidity",
            "1960s - Satellite remote sensing begins measuring atmospheric moisture globally",
            "1980s - Understanding of El Niño's effect on global humidity patterns"
        ],
        "worked_examples": [
            "What is relative humidity? The ratio of actual water vapour to the maximum the air can hold at that temperature, expressed as a percentage.",
            "What is the dew point? The temperature at which air becomes saturated and water vapour condenses into dew.",
            "Why does sweat not cool you effectively on a humid day? Because the air is already near saturation, so sweat evaporates slowly.",
            "What is the difference between fog and mist? Fog reduces visibility to less than 1 km; mist allows visibility greater than 1 km."
        ],
        "exercises": [
            {"question": "What is humidity?", "answer": "The amount of water vapour present in the air."},
            {"question": "What is the difference between absolute and relative humidity?", "answer": "Absolute humidity is the actual mass of water vapour per volume; relative humidity is the percentage of the maximum the air can hold at that temperature."},
            {"question": "What is the dew point?", "answer": "The temperature at which air becomes saturated and water vapour condenses into dew."},
            {"question": "Why can warm air hold more water vapour than cold air?", "answer": "Because the capacity of air to hold water vapour increases with temperature."},
            {"question": "What is condensation? What conditions are needed?", "answer": "The process by which water vapour changes into liquid. Air must be saturated (100% RH) and there must be condensation nuclei (dust, salt)."},
            {"question": "Name the four main types of clouds.", "answer": "Cirrus (high, wispy), Cumulus (puffy), Stratus (layered), Cumulonimbus (tall, thunderstorms)."},
            {"question": "What is the difference between fog and mist?", "answer": "Fog reduces visibility to less than 1 km; mist allows visibility greater than 1 km."},
            {"question": "How is humidity measured?", "answer": "Using a hygrometer or psychrometer (wet-bulb and dry-bulb thermometers)."},
            {"question": "Why is it harder to cool down on a humid day?", "answer": "High humidity reduces the rate of sweat evaporation, which is the body's main cooling mechanism."},
            {"question": "What is frost? How does it form?", "answer": "Ice crystals formed when the dew point is below freezing and water vapour sublimates directly to ice."}
        ],
        "key_facts": [
            "Warm air can hold much more water vapour than cold air (at 30°C, air can hold ~4× more than at 0°C).",
            "Relative humidity of 100% means the air is saturated.",
            "The human body feels most comfortable at 40-60% relative humidity.",
            "Deserts can have very low humidity (below 10%) even when temperatures are high.",
            "Clouds are made of tiny water droplets (20 micrometers) or ice crystals.",
            "Fog is essentially a cloud at ground level.",
            "The Dead Sea region has some of the lowest humidity on Earth.",
            "Condensation nuclei (dust, salt, pollution) are essential for cloud and fog formation."
        ],
        "enriched_topics": [
            {
                "topic": "Cloud Formation and Precipitation",
                "sub_topic": "How Water Vapour Becomes Rain",
                "detailed_content": "Clouds form when warm, moist air rises and cools to its dew point. Water vapour condenses on tiny particles (condensation nuclei) to form cloud droplets. For precipitation to occur, these droplets must grow large enough to fall. In warm clouds (>0°C), droplets grow by collision and coalescence (bigger droplets fall faster, collecting smaller ones). In cold clouds (<0°C), the Bergeron process dominates: ice crystals grow at the expense of supercooled water droplets and fall as snow or melt into rain. Cloud types indicate different weather: Cirrus (fair weather, high altitude), Cumulus (fair weather, but can grow into storm clouds), Stratus (overcast, light rain), Cumulonimbus (thunderstorms, heavy rain, hail).",
                "key_concepts": ["condensation nuclei", "coalescence", "Bergeron process", "cloud types", "precipitation", "supercooled water"],
                "formulas": [],
                "examples": [
                    "Cumulonimbus clouds can produce lightning, hail, and tornadoes",
                    "Orographic precipitation - air forced up mountains cools and rains",
                    "Frontal precipitation - warm and cold air masses meet, warm air rises"
                ],
                "experiment": "Create a cloud in a bottle: Fill a bottle with warm water, add a match (for nuclei), seal, and squeeze/release to change pressure. Watch a cloud form inside the bottle."
            }
        ]
    },
    {
        "id": 16,
        "title": "Pollution",
        "definitions": {
            "Pollution": "The introduction of harmful substances (pollutants) into the environment, causing adverse changes.",
            "Pollutant": "Any substance or form of energy that causes pollution (e.g., chemicals, noise, heat, radiation).",
            "Air Pollution": "The contamination of the atmosphere by harmful gases, particles, and biological molecules.",
            "Water Pollution": "The contamination of water bodies (rivers, lakes, oceans, groundwater) by harmful substances.",
            "Soil Pollution (Land Pollution)": "The contamination of soil by chemicals, waste, and other harmful substances.",
            "Noise Pollution": "Harmful or annoying levels of noise, typically from traffic, industry, and construction.",
            "Thermal Pollution": "The degradation of water quality by any process that changes ambient water temperature.",
            "Radiation Pollution": "The presence of radioactive substances in the environment.",
            "Biodegradable": "Substances that can be broken down by microorganisms (e.g., food waste, paper).",
            "Non-Biodegradable": "Substances that cannot be broken down by microorganisms (e.g., plastic, glass, metals).",
            "PM2.5": "Fine particulate matter with diameter less than 2.5 micrometers; can penetrate deep into lungs.",
            "PM10": "Particulate matter with diameter less than 10 micrometers.",
            "Smog": "A type of air pollution, a mixture of smoke and fog, often containing ground-level ozone.",
            "Acid Rain": "Rain with a pH lower than 5.6, caused by sulfur dioxide and nitrogen oxides reacting with water.",
            "Eutrophication": "Excessive nutrient enrichment in water bodies, causing algal blooms and oxygen depletion.",
            "Bioaccumulation": "The accumulation of substances (e.g., heavy metals, pesticides) in an organism over time."
        },
        "key_concepts": {
            "air_pollutants": "SO2, NOx, CO, CO2, PM2.5, PM10, ozone, CFCs, lead. Sources: vehicles, industry, power plants, burning biomass.",
            "water_pollutants": "Sewage, industrial waste, agricultural runoff (fertilizers, pesticides), oil spills, plastic waste.",
            "soil_pollutants": "Pesticides, herbicides, industrial waste, plastic, heavy metals, sewage sludge.",
            "health_effects_air": "Respiratory diseases (asthma, bronchitis), lung cancer, cardiovascular disease, eye irritation.",
            "health_effects_water": "Cholera, typhoid, dysentery, hepatitis, heavy metal poisoning (lead, mercury).",
            "acid_rain_formation": "SO2 and NOx from burning fossil fuels react with water vapour to form sulfuric and nitric acid.",
            "acid_rain_effects": "Damages forests, acidifies lakes (kills fish), corrodes buildings and monuments, harms soil.",
            "greenhouse_gases": "CO2, methane, N2O, CFCs, water vapour. Trap heat, causing global warming.",
            "ozone_depletion": "CFCs and other ODS (Ozone Depleting Substances) break down ozone in the stratosphere, increasing UV radiation.",
            "plastic_pollution": "Plastics take hundreds of years to decompose; microplastics enter the food chain."
        },
        "notable_figures": [
            "Rachel Carson (1907-1964) - Author of 'Silent Spring', raised awareness about pesticides",
            "Aldo Leopold (1887-1948) - Father of wildlife ecology and conservation",
            "James Lovelock (1919-2022) - Proposed the Gaia Hypothesis",
            "Wangari Maathai (1940-2011) - Founded the Green Belt Movement, Nobel Peace Prize 2004"
        ],
        "important_events": [
            "1952 - Great Smog of London killed 4,000-12,000 people",
            "1962 - Rachel Carson publishes 'Silent Spring'",
            "1969 - Cuyahoga River catches fire (USA), sparking environmental movement",
            "1984 - Bhopal Gas Tragedy (India), worst industrial disaster",
            "1987 - Montreal Protocol to phase out CFCs",
            "1992 - Earth Summit (Rio) - Agenda 21 for sustainable development"
        ],
        "worked_examples": [
            "What is pollution? The introduction of harmful substances into the environment, causing adverse changes.",
            "What is acid rain? Rain with pH lower than 5.6, caused by SO2 and NOx reacting with water vapour.",
            "What is the difference between biodegradable and non-biodegradable waste? Biodegradable waste breaks down naturally; non-biodegradable does not.",
            "What is eutrophication? Excessive nutrient enrichment in water causing algal blooms and oxygen depletion."
        ],
        "exercises": [
            {"question": "What is pollution? Name the main types.", "answer": "The introduction of harmful substances into the environment. Main types: air, water, soil, noise, thermal, radiation."},
            {"question": "What is acid rain? How is it formed?", "answer": "Rain with pH below 5.6. Formed when SO2 and NOx from burning fossil fuels react with water vapour to form sulfuric and nitric acid."},
            {"question": "What is the difference between biodegradable and non-biodegradable waste?", "answer": "Biodegradable waste is broken down by microorganisms (food, paper); non-biodegradable is not (plastic, glass, metals)."},
            {"question": "What are the main sources of air pollution?", "answer": "Vehicles, industries, power plants, burning of fossil fuels and biomass, construction dust."},
            {"question": "What is eutrophication? What causes it?", "answer": "Excessive nutrient enrichment (from fertilizers, sewage) causing algal blooms and oxygen depletion in water bodies."},
            {"question": "What are the health effects of air pollution?", "answer": "Respiratory diseases (asthma, bronchitis), lung cancer, cardiovascular disease, eye irritation."},
            {"question": "What is the Bhopal Gas Tragedy?", "answer": "A 1984 industrial disaster in India where methyl isocyanate gas leaked from a Union Carbide plant, killing thousands."},
            {"question": "What is the Montreal Protocol?", "answer": "An international treaty (1987) to phase out ozone-depleting substances like CFCs."},
            {"question": "What is bioaccumulation?", "answer": "The accumulation of substances (heavy metals, pesticides) in an organism over time, increasing up the food chain."},
            {"question": "What is the Great Smog of London?", "answer": "A severe air pollution event in 1952 that killed 4,000-12,000 people due to smoke and fog."}
        ],
        "key_facts": [
            "The Great Smog of London (1952) killed an estimated 4,000-12,000 people.",
            "The Bhopal Gas Tragedy (1984) is considered the world's worst industrial disaster.",
            "Plastic takes 450-1,000 years to decompose in the environment.",
            "PM2.5 can penetrate deep into the lungs and enter the bloodstream.",
            "Acid rain can lower the pH of lakes to below 5, killing fish and aquatic life.",
            "The Bhopal disaster released about 40 tons of methyl isocyanate gas.",
            "Over 8 million tons of plastic enter the oceans each year.",
            "Air pollution causes about 7 million premature deaths worldwide each year (WHO)."
        ],
        "enriched_topics": [
            {
                "topic": "Air Quality Index (AQI) and Health",
                "sub_topic": "Understanding and Monitoring Air Pollution Levels",
                "detailed_content": "The Air Quality Index (AQI) is a standardized scale (0-500) that communicates how polluted the air is and associated health effects. Categories: Good (0-50), Moderate (51-100), Unhealthy for Sensitive Groups (101-150), Unhealthy (151-200), Very Unhealthy (201-300), Hazardous (301-500). AQI measures PM2.5, PM10, SO2, NO2, CO, and O3. High AQI levels cause respiratory and cardiovascular problems, especially in children, elderly, and those with pre-existing conditions. India's National Air Quality Index uses the same categories. Solutions include reducing vehicle emissions, using clean energy, afforestation, and industrial emission controls.",
                "key_concepts": ["AQI", "PM2.5", "PM10", "health effects", "air quality monitoring", "emission control"],
                "formulas": [],
                "examples": [
                    "AQI 0-50: Good - air quality is satisfactory",
                    "AQI 151-200: Unhealthy - everyone may begin to experience health effects",
                    "Delhi often exceeds AQI 400 during winter (Hazardous)"
                ],
                "experiment": "Use an air quality sensor or app to measure AQI in different locations (near traffic, park, indoors). Compare readings and discuss sources of pollution."
            }
        ]
    },
    {
        "id": 17,
        "title": "Sources of Pollution",
        "definitions": {
            "Natural Sources": "Pollution sources that occur without human intervention (volcanoes, forest fires, dust storms).",
            "Anthropogenic Sources": "Pollution sources caused by human activities (industry, vehicles, agriculture, waste disposal).",
            "Point Source": "A single, identifiable source of pollution (a factory pipe, a sewage outfall).",
            "Non-Point Source": "Diffuse pollution from many sources (agricultural runoff, urban stormwater).",
            "Industrial Effluents": "Wastewater and waste products discharged by industries.",
            "Vehicular Emissions": "Pollutants released by vehicles (CO, NOx, hydrocarbons, PM).",
            "Agricultural Runoff": "Water carrying fertilizers, pesticides, and sediment from farmland into water bodies.",
            "Sewage": "Wastewater from homes and businesses containing organic matter, pathogens, and chemicals.",
            "Solid Waste": "Discarded solid materials (municipal waste, industrial waste, hazardous waste).",
            "Landfill": "A site for disposing of waste by burying it in the ground.",
            "Incineration": "Burning waste to reduce its volume, which can release pollutants into the air.",
            "Mining Waste": "Waste rock and tailings from mining operations, often containing heavy metals.",
            "Oil Spill": "The release of liquid petroleum into the environment, especially marine areas.",
            "Pesticides": "Chemical substances used to kill pests, which can contaminate soil and water.",
            "Fertilizers": "Chemical or organic substances added to soil to promote plant growth; excess causes water pollution.",
            "Thermal Power Plant": "A power station that generates electricity by burning fossil fuels, releasing SO2, NOx, and ash."
        },
        "key_concepts": {
            "natural_vs_anthropogenic": "Natural sources (volcanoes, wildfires) are episodic; anthropogenic sources (industry, vehicles) are continuous and increasing.",
            "point_vs_nonpoint": "Point sources are easier to control (single location); non-point sources are harder (diffuse, many sources).",
            "industrial_pollution": "Industries release air pollutants (SO2, NOx, PM), water pollutants (heavy metals, chemicals), and solid waste.",
            "vehicular_pollution": "Vehicles emit CO, NOx, hydrocarbons, and PM. Two-stroke engines and old vehicles are major contributors.",
            "agricultural_pollution": "Excess fertilizers (nitrogen, phosphorus) and pesticides run off into water bodies, causing eutrophication.",
            "sewage_pollution": "Untreated sewage contaminates water with pathogens (bacteria, viruses) and organic matter, depleting oxygen.",
            "solid_waste_management": "Reduce, Reuse, Recycle (3Rs); segregation at source; composting; sanitary landfills; incineration.",
            "mining_impact": "Mining causes deforestation, soil erosion, water contamination (acid mine drainage), and habitat destruction.",
            "oil_spill_impact": "Oil spills kill marine life, contaminate coastlines, and take years to clean up (e.g., Exxon Valdez 1989).",
            "india_pollution": "India has many of the world's most polluted cities (Delhi, Kanpur, Gwalior) due to vehicles, industry, and crop burning."
        },
        "notable_figures": [
            "Rachel Carson (1907-1964) - Exposed pesticide pollution in 'Silent Spring'",
            "Charles Moore (1958-) - Discovered the Great Pacific Garbage Patch (1997)",
            "Bozoma Saint John - Environmental activist and advocate for clean air",
            "Maneka Gandhi - Indian minister who strengthened environmental regulations"
        ],
        "important_events": [
            "1984 - Bhopal Gas Tragedy (chemical pollution)",
            "1989 - Exxon Valdez oil spill (Alaska, 11 million gallons of oil)",
            "1997 - Discovery of the Great Pacific Garbage Patch",
            "2010 - Deepwater Horizon oil spill (Gulf of Mexico, worst offshore spill)",
            "2013 - Supreme Court of India bans diesel vehicles in Delhi NCR",
            "2018 - India launches National Clean Air Programme (NCAP)"
        ],
        "worked_examples": [
            "What is the difference between point and non-point sources? Point sources are single, identifiable (factory pipe); non-point sources are diffuse (agricultural runoff).",
            "What are the main sources of water pollution? Sewage, industrial effluents, agricultural runoff, oil spills, and plastic waste.",
            "What is agricultural runoff? Water carrying fertilizers, pesticides, and sediment from farmland into water bodies.",
            "What is the Great Pacific Garbage Patch? A large accumulation of plastic debris in the North Pacific Ocean."
        ],
        "exercises": [
            {"question": "What is the difference between natural and anthropogenic sources of pollution?", "answer": "Natural sources (volcanoes, wildfires) occur without human intervention; anthropogenic sources (industry, vehicles) are caused by human activities."},
            {"question": "What is the difference between point and non-point sources?", "answer": "Point sources are single, identifiable (factory pipe); non-point sources are diffuse and come from many sources (agricultural runoff)."},
            {"question": "What are the main sources of air pollution in cities?", "answer": "Vehicular emissions, industrial emissions, construction dust, burning of waste and crop residue."},
            {"question": "What is agricultural runoff? What problems does it cause?", "answer": "Water carrying fertilizers, pesticides, and sediment from farmland. It causes eutrophication and water contamination."},
            {"question": "What is sewage? Why is it a problem?", "answer": "Wastewater from homes and businesses. It contaminates water with pathogens and depletes oxygen, harming aquatic life."},
            {"question": "What are the 3Rs of waste management?", "answer": "Reduce, Reuse, Recycle."},
            {"question": "What is an oil spill? Name a major oil spill.", "answer": "The release of liquid petroleum into the environment. Examples: Exxon Valdez (1989), Deepwater Horizon (2010)."},
            {"question": "What is the Great Pacific Garbage Patch?", "answer": "A large accumulation of plastic debris in the North Pacific Ocean, discovered in 1997."},
            {"question": "What is acid mine drainage?", "answer": "Acidic water formed when sulfide minerals in mining waste react with water and oxygen, contaminating water bodies."},
            {"question": "What is the National Clean Air Programme (NCAP)?", "answer": "An Indian government initiative (2018) to reduce air pollution in 132 cities by 20-30% by 2024."}
        ],
        "key_facts": [
            "The Great Pacific Garbage Patch is twice the size of Texas.",
            "Every year, about 8 million tons of plastic enter the oceans.",
            "The Deepwater Horizon spill (2010) released about 4.9 million barrels of oil.",
            "Crop burning in Punjab and Haryana contributes significantly to Delhi's winter smog.",
            "Vehicles account for about 40% of urban air pollution in Indian cities.",
            "Only about 20% of the world's plastic waste is recycled.",
            "The Exxon Valdez spill killed about 250,000 seabirds and 2,800 sea otters.",
            "India generates about 62 million tons of solid waste per year."
        ],
        "enriched_topics": [
            {
                "topic": "Waste Management and the Circular Economy",
                "sub_topic": "Moving from 'Take-Make-Dispose' to a Sustainable Model",
                "detailed_content": "The traditional linear economy (take-make-dispose) generates massive waste and pollution. The circular economy aims to keep resources in use for as long as possible through Reduce, Reuse, Recycle, and Recover. Waste management hierarchy: Prevention (best) > Minimization > Reuse > Recycling > Recovery (energy) > Disposal (landfill, worst). India's Solid Waste Management Rules (2016) mandate source segregation, composting, and scientific landfill. E-waste is a growing problem (53.6 million tons globally in 2019). Solutions include extended producer responsibility (EPR), product design for recyclability, and consumer awareness. The circular economy can reduce waste, conserve resources, and create jobs.",
                "key_concepts": ["circular economy", "waste hierarchy", "3Rs", "E-waste", "extended producer responsibility", "composting"],
                "formulas": [],
                "examples": [
                    "India's Swachh Bharat Mission - solid waste management",
                    "Germany's Green Dot system - EPR for packaging",
                    "Japan's strict waste segregation - up to 45 categories"
                ],
                "experiment": "Conduct a waste audit: sort household waste into categories (organic, recyclable, hazardous, landfill). Calculate the percentage of each and identify ways to reduce waste."
            }
        ]
    },
    {
        "id": 18,
        "title": "Effects of Pollution",
        "definitions": {
            "Global Warming": "The long-term increase in Earth's average surface temperature due to greenhouse gas emissions.",
            "Climate Change": "Long-term shifts in temperatures and weather patterns, primarily caused by human activities.",
            "Ozone Depletion": "The thinning of the ozone layer, allowing more harmful UV radiation to reach Earth's surface.",
            "Skin Cancer": "Cancer of the skin, caused primarily by exposure to UV radiation (increased by ozone depletion).",
            "Respiratory Diseases": "Diseases of the lungs and airways (asthma, bronchitis, COPD) caused or worsened by air pollution.",
            "Waterborne Diseases": "Diseases transmitted through contaminated water (cholera, typhoid, dysentery, hepatitis A).",
            "Bioaccumulation": "The accumulation of toxins in an organism over time.",
            "Biomagnification": "The increasing concentration of toxins in organisms at higher trophic levels of a food chain.",
            "Ocean Acidification": "The decrease in ocean pH due to absorption of CO2 from the atmosphere.",
            "Eutrophication": "Excessive nutrient enrichment causing algal blooms and oxygen depletion (dead zones).",
            "Deforestation": "The clearing of forests, which reduces carbon absorption and biodiversity.",
            "Loss of Biodiversity": "The decline in the variety of life on Earth due to habitat destruction, pollution, and climate change.",
            "Health Impact": "Adverse effects on human health caused by pollution (respiratory, cardiovascular, cancer).",
            "Environmental Degradation": "The deterioration of the environment through depletion of resources and destruction of ecosystems.",
            "Heat Island Effect": "Urban areas being significantly warmer than surrounding rural areas due to human activities.",
            "Dead Zone": "Hypoxic (low-oxygen) areas in water bodies where most marine life cannot survive."
        },
        "key_concepts": {
            "global_warming_effects": "Rising temperatures, melting ice caps, sea-level rise, extreme weather, shifting climate zones, coral bleaching.",
            "climate_change_impacts": "More frequent droughts, floods, hurricanes; agricultural disruption; water scarcity; migration.",
            "ozone_depletion_effects": "Increased UV radiation → skin cancer, cataracts, weakened immune system, damage to crops and marine life.",
            "air_pollution_health": "PM2.5 penetrates lungs and bloodstream; causes asthma, bronchitis, lung cancer, heart disease. 7 million deaths/year globally.",
            "water_pollution_health": "Contaminated water causes cholera, typhoid, dysentery, hepatitis. Heavy metals cause neurological damage.",
            "biomagnification_example": "DDT/mercury concentrations increase up the food chain: water → plankton → small fish → large fish → birds/humans.",
            "ocean_acidification": "Oceans absorb 30% of CO2, forming carbonic acid. pH has dropped from 8.2 to 8.1 (30% more acidic). Harms coral and shellfish.",
            "eutrophication_process": "Excess nutrients (N, P) → algal bloom → algae die → decomposition consumes oxygen → dead zone (no fish).",
            "biodiversity_loss": "Pollution, habitat destruction, and climate change are driving the 6th mass extinction. 1 million species at risk.",
            "urban_heat_island": "Concrete, asphalt, and buildings absorb heat; lack of vegetation; waste heat from vehicles/AC. Cities 1-3°C warmer than rural areas."
        },
        "notable_figures": [
            "Svante Arrhenius (1859-1927) - First to predict global warming from CO2",
            "Charles David Keeling (1928-2005) - Measured rising CO2 (Keeling Curve)",
            "James Hansen (1941-) - Testified to US Congress on global warming (1988)",
            "Vandana Shiva (1952-) - Environmental activist, advocate for biodiversity and sustainable agriculture"
        ],
        "important_events": [
            "1988 - IPCC (Intergovernmental Panel on Climate Change) established",
            "1997 - Kyoto Protocol to reduce greenhouse gas emissions",
            "2005 - Kyoto Protocol enters into force",
            "2015 - Paris Agreement (limit warming to 1.5-2°C)",
            "2018 - Greta Thunberg begins school strike for climate",
            "2021 - COP26 in Glasgow; 197 countries commit to net-zero"
        ],
        "worked_examples": [
            "What is global warming? The long-term increase in Earth's average surface temperature due to greenhouse gas emissions.",
            "What is biomagnification? The increasing concentration of toxins in organisms at higher trophic levels of a food chain.",
            "How does ozone depletion affect human health? It increases UV radiation, causing skin cancer, cataracts, and weakened immunity.",
            "What is ocean acidification? The decrease in ocean pH due to absorption of CO2, harming coral and shellfish."
        ],
        "exercises": [
            {"question": "What is global warming? What causes it?", "answer": "The long-term increase in Earth's average temperature. Caused by greenhouse gas emissions (CO2, methane) from burning fossil fuels."},
            {"question": "What is the difference between global warming and climate change?", "answer": "Global warming is the rise in temperature; climate change includes all long-term shifts in weather patterns (warming, extreme events, precipitation changes)."},
            {"question": "What is biomagnification? Give an example.", "answer": "The increasing concentration of toxins at higher trophic levels. Example: DDT in water → plankton → fish → birds (eggshell thinning)."},
            {"question": "How does ozone depletion affect human health?", "answer": "Increased UV radiation causes skin cancer, cataracts, and weakened immune system."},
            {"question": "What is ocean acidification? Why is it a problem?", "answer": "Oceans absorb CO2, forming carbonic acid and lowering pH. It harms coral reefs, shellfish, and marine ecosystems."},
            {"question": "What is eutrophication? What causes dead zones?", "answer": "Excess nutrients cause algal blooms; when algae die, decomposition consumes oxygen, creating dead zones where fish cannot survive."},
            {"question": "What are the health effects of air pollution?", "answer": "Asthma, bronchitis, lung cancer, cardiovascular disease. PM2.5 can penetrate deep into lungs and bloodstream."},
            {"question": "What is the urban heat island effect?", "answer": "Urban areas being warmer than surrounding rural areas due to concrete, asphalt, and human activities."},
            {"question": "What is the Paris Agreement?", "answer": "A 2015 international treaty to limit global warming to 1.5-2°C above pre-industrial levels."},
            {"question": "How does pollution cause loss of biodiversity?", "answer": "Pollution destroys habitats, contaminates food and water, and disrupts ecosystems, driving species to extinction."}
        ],
        "key_facts": [
            "Global average temperature has risen 1.1°C since pre-industrial times.",
            "Air pollution causes about 7 million premature deaths worldwide each year (WHO).",
            "Sea level has risen about 20 cm since 1900 and is rising at 3.3 mm/year.",
            "Ocean pH has dropped from 8.2 to 8.1 (30% more acidic) since the Industrial Revolution.",
            "1 million species are at risk of extinction due to human activities (IPBES 2019).",
            "The Arctic is warming 2-3 times faster than the global average.",
            "Coral reefs could disappear by 2050 if warming continues at current rates.",
            "The 1952 London Smog killed 4,000-12,000 people in 5 days."
        ],
        "enriched_topics": [
            {
                "topic": "Climate Change and Its Global Impacts",
                "sub_topic": "How Rising Temperatures Are Reshaping the Planet",
                "detailed_content": "Climate change is the most significant environmental challenge of our time. Rising temperatures (1.1°C since pre-industrial) are causing: melting ice caps and glaciers (sea-level rise 3.3 mm/year), more frequent and intense extreme weather (hurricanes, droughts, floods), shifting climate zones (affecting agriculture), coral bleaching (reef death), and biodiversity loss. The Arctic is warming 2-3× faster than the global average. Consequences include food and water insecurity, climate migration, and economic disruption. The Paris Agreement (2015) aims to limit warming to 1.5-2°C. Solutions: renewable energy, energy efficiency, reforestation, carbon capture, and sustainable agriculture. Individual actions (reducing consumption, using public transport) also matter.",
                "key_concepts": ["climate change", "sea-level rise", "extreme weather", "Paris Agreement", "renewable energy", "carbon neutrality"],
                "formulas": [],
                "examples": [
                    "Arctic sea ice declining 13% per decade",
                    "2023 was the hottest year on record",
                    "Small island nations (Maldives, Tuvalu) face submersion"
                ],
                "experiment": "Create a model showing sea-level rise: place ice cubes on a model of land and ocean. As ice melts, observe how water levels rise. Discuss the impact on coastal cities."
            }
        ]
    },
    {
        "id": 19,
        "title": "Preventive Measures",
        "definitions": {
            "Pollution Control": "Techniques and policies to reduce or eliminate pollution at the source or after it is generated.",
            "Renewable Energy": "Energy from sources that are naturally replenished (solar, wind, hydro, geothermal, biomass).",
            "Non-Renewable Energy": "Energy from sources that cannot be replenished on a human timescale (coal, oil, natural gas, nuclear).",
            "Catalytic Converter": "A device in vehicles that converts harmful gases (CO, NOx, hydrocarbons) into less harmful substances.",
            "Scrubber": "A device that removes pollutants (SO2, particulates) from industrial exhaust gases.",
            "Effluent Treatment Plant (ETP)": "A facility that treats industrial wastewater before discharge.",
            "Sewage Treatment Plant (STP)": "A facility that treats domestic wastewater before discharge or reuse.",
            "Afforestation": "Planting trees in areas that were not previously forested.",
            "Reforestation": "Replanting trees in areas where forests have been cut down.",
            "Sustainable Development": "Development that meets present needs without compromising future generations' ability to meet their needs.",
            "Clean Development Mechanism (CDM)": "A UN mechanism allowing developed countries to invest in emission-reduction projects in developing countries.",
            "Carbon Footprint": "The total amount of greenhouse gases emitted directly or indirectly by an individual, organization, or product.",
            "Green Technology": "Technology that is environment-friendly and conserves natural resources.",
            "Extended Producer Responsibility (EPR)": "A policy approach where producers are responsible for the entire lifecycle of their products, including disposal.",
            "Zero Waste": "A philosophy and design principle aiming to eliminate waste by reusing, recycling, and composting all materials.",
            "Carbon Capture and Storage (CCS)": "Technology that captures CO2 from power plants and stores it underground."
        },
        "key_concepts": {
            "air_pollution_control": "Catalytic converters, scrubbers, electrostatic precipitators, switching to clean fuels, public transport, electric vehicles.",
            "water_pollution_control": "Sewage treatment plants, effluent treatment, regulating industrial discharge, reducing fertilizer use, wetland restoration.",
            "soil_pollution_control": "Reducing pesticide use (organic farming), proper waste disposal, bioremediation, composting, contour ploughing.",
            "waste_management": "Reduce, Reuse, Recycle (3Rs); source segregation; composting; sanitary landfills; waste-to-energy.",
            "renewable_energy": "Solar, wind, hydro, geothermal, biomass. Clean, sustainable, reduces greenhouse gas emissions.",
            "energy_efficiency": "Using less energy to perform the same task (LED bulbs, energy-efficient appliances, insulation).",
            "sustainable_practices": "Organic farming, sustainable forestry, sustainable fishing, circular economy, green building.",
            "international_agreements": "Montreal Protocol (ozone), Kyoto Protocol (GHG), Paris Agreement (climate), Basel Convention (hazardous waste).",
            "india_initiatives": "Swachh Bharat Mission, National Clean Air Programme, Smart Cities Mission, Ganga Action Plan, National Green Tribunal.",
            "individual_actions": "Reduce consumption, use public transport, save energy and water, recycle, plant trees, avoid single-use plastics."
        },
        "notable_figures": [
            "Wangari Maathai (1940-2011) - Founded Green Belt Movement, planted 51 million trees (Nobel Peace Prize 2004)",
            "Chico Mendes (1944-1988) - Brazilian rubber tapper and environmental activist",
            "Sundarlal Bahuguna (1927-2021) - Led the Chipko Movement (hug the trees) in India",
            "Elon Musk (1971-) - Promoting electric vehicles and solar energy through Tesla and SolarCity"
        ],
        "important_events": [
            "1970 - First Earth Day (April 22), launching the modern environmental movement",
            "1973 - Chipko Movement in India (women hugged trees to prevent deforestation)",
            "1987 - Montreal Protocol (ozone protection)",
            "1992 - Rio Earth Summit (Agenda 21, UNFCCC, CBD)",
            "1997 - Kyoto Protocol (greenhouse gas reduction)",
            "2015 - Paris Agreement (limit warming to 1.5-2°C)",
            "2019 - Global Climate Strike (millions protested worldwide)"
        ],
        "worked_examples": [
            "What is the 3R principle? Reduce, Reuse, Recycle — the foundation of waste management.",
            "How does a catalytic converter help? It converts harmful vehicle gases (CO, NOx, hydrocarbons) into less harmful substances (CO2, N2, water).",
            "What is sustainable development? Development that meets present needs without compromising future generations' ability to meet their needs.",
            "What is the difference between afforestation and reforestation? Afforestation is planting trees where there were none; reforestation is replanting in deforested areas."
        ],
        "exercises": [
            {"question": "What is the 3R principle? Explain each.", "answer": "Reduce (use less), Reuse (use items multiple times), Recycle (process waste into new products)."},
            {"question": "How can we control air pollution from vehicles?", "answer": "Catalytic converters, using cleaner fuels (CNG, electric), public transport, carpooling, regular vehicle maintenance."},
            {"question": "What is a scrubber? How does it help?", "answer": "A device that removes pollutants (SO2, particulates) from industrial exhaust gases before they are released into the atmosphere."},
            {"question": "What is the difference between afforestation and reforestation?", "answer": "Afforestation is planting trees in areas that were not previously forested; reforestation is replanting trees in areas where forests have been cut down."},
            {"question": "What is sustainable development?", "answer": "Development that meets present needs without compromising future generations' ability to meet their needs."},
            {"question": "Name three renewable energy sources. What are their advantages?", "answer": "Solar, wind, hydro. Advantages: clean, sustainable, reduce greenhouse gas emissions, inexhaustible."},
            {"question": "What is the Paris Agreement?", "answer": "A 2015 international treaty where 197 countries committed to limit global warming to 1.5-2°C above pre-industrial levels."},
            {"question": "What is the Chipko Movement?", "answer": "A 1973 environmental movement in India where villagers (especially women) hugged trees to prevent deforestation."},
            {"question": "What are some individual actions to reduce pollution?", "answer": "Reduce consumption, use public transport, save energy and water, recycle, plant trees, avoid single-use plastics."},
            {"question": "What is a sewage treatment plant (STP)?", "answer": "A facility that treats domestic wastewater to remove contaminants before discharge or reuse."}
        ],
        "key_facts": [
            "The Chipko Movement (1973) inspired environmental movements worldwide.",
            "Wangari Maathai planted 51 million trees through the Green Belt Movement (Nobel Peace Prize 2004).",
            "Renewable energy now provides about 30% of global electricity.",
            "LED bulbs use 75-80% less energy than incandescent bulbs.",
            "The Montreal Protocol has phased out 99% of ozone-depleting substances.",
            "India's target: 500 GW of non-fossil fuel energy capacity by 2030.",
            "Recycling 1 ton of paper saves 17 trees and 26,000 liters of water.",
            "Electric vehicles produce 50-70% fewer emissions than conventional vehicles over their lifetime."
        ],
        "enriched_topics": [
            {
                "topic": "Sustainable Development Goals (SDGs) and Environmental Action",
                "sub_topic": "How Global Goals Guide Pollution Prevention",
                "detailed_content": "The United Nations' 17 Sustainable Development Goals (SDGs, 2015-2030) provide a framework for addressing pollution and environmental challenges. Key goals: SDG 6 (Clean Water and Sanitation), SDG 7 (Affordable and Clean Energy), SDG 11 (Sustainable Cities), SDG 12 (Responsible Consumption and Production), SDG 13 (Climate Action), SDG 14 (Life Below Water), SDG 15 (Life on Land). Achieving these requires government policies, corporate responsibility, and individual action. India has committed to several SDGs and launched initiatives like Swachh Bharat, National Clean Air Programme, and the International Solar Alliance. The circular economy, renewable energy transition, and sustainable agriculture are key strategies. Individual actions (reducing waste, conserving energy, sustainable consumption) collectively make a significant impact.",
                "key_concepts": ["SDGs", "sustainable development", "circular economy", "renewable energy", "climate action", "individual responsibility"],
                "formulas": [],
                "examples": [
                    "SDG 13 - Climate Action: limit warming to 1.5°C",
                    "India's International Solar Alliance - promoting solar energy",
                    "EU Green Deal - carbon neutrality by 2050"
                ],
                "experiment": "Create a personal action plan: identify 5 ways to reduce your carbon footprint (e.g., use public transport, reduce meat consumption, save energy, recycle, plant trees). Track progress over a month."
            }
        ]
    },
    {
        "id": 20,
        "title": "Natural Regions of the World",
        "definitions": {
            "Natural Region": "A large area of the Earth with similar climate, vegetation, and soil characteristics.",
            "Tropical Rainforest": "A dense, warm, wet forest near the Equator with high biodiversity (Amazon, Congo, Southeast Asia).",
            "Tropical Grassland (Savanna)": "Grasslands with scattered trees, found in tropical regions with distinct wet and dry seasons (Africa, India, Australia).",
            "Desert": "A dry region with less than 250 mm of annual rainfall; can be hot (Sahara) or cold (Gobi).",
            "Temperate Grassland": "Grasslands in mid-latitude regions with hot summers and cold winters (Prairies, Velds, Steppes).",
            "Mediterranean Region": "Regions with hot, dry summers and mild, wet winters (Mediterranean coast, California, Chile, South Africa, Australia).",
            "Temperate Forest": "Forests in mid-latitude regions with four distinct seasons (deciduous and coniferous).",
            "Taiga (Boreal Forest)": "Coniferous forests in subarctic regions (Canada, Russia, Scandinavia).",
            "Tundra": "A cold, treeless region in the Arctic and high mountains with permafrost.",
            "Polar Region": "The Arctic (North) and Antarctic (South) regions, covered in ice and snow, with extreme cold.",
            "Equatorial Region": "The region near the Equator (10° N to 10° S) with hot, wet climate and dense rainforests.",
            "Permafrost": "Permanently frozen ground found in tundra and polar regions.",
            "Biodiversity Hotspot": "A region with high species diversity that is threatened by human activities.",
            "Biome": "A large ecological area with distinct climate, flora, and fauna (similar to natural region).",
            "Flora": "The plant life of a particular region.",
            "Fauna": "The animal life of a particular region."
        },
        "key_concepts": {
            "classification_basis": "Natural regions are classified based on climate (temperature, rainfall), vegetation, and soil.",
            "equatorial_region": "Hot (25-27°C) and wet (2000+ mm rainfall) year-round. Dense rainforests (Amazon, Congo). High biodiversity. Soil: laterite (nutrient-poor).",
            "tropical_savanna": "Warm with distinct wet (summer) and dry (winter) seasons. Grasslands with scattered trees. Animals: lions, elephants, giraffes.",
            "desert_region": "Hot deserts (Sahara, Thar) have extreme day/night temperature variation. Cold deserts (Gobi, Antarctica) are frozen. Sparse vegetation (cacti, shrubs).",
            "mediterranean_region": "Hot, dry summers and mild, wet winters. Vegetation: olive trees, grapes, citrus. Known as 'breadbasket' and 'fruit basket' of the world.",
            "temperate_grassland": "Hot summers, cold winters, moderate rainfall. Known as 'granaries of the world' (Prairies, Velds, Steppes). Wheat and corn production.",
            "taiga": "Cold, long winters; short, cool summers. Coniferous forests (pine, spruce, fir). Largest land biome. Animals: bears, wolves, moose.",
            "tundra": "Extremely cold, permafrost, short growing season. Vegetation: mosses, lichens, small shrubs. Animals: polar bears, reindeer, arctic fox.",
            "monsoon_region": "Seasonal rainfall (summer monsoon). Found in South and Southeast Asia. Dense forests and agriculture (rice).",
            "climate_change_impact": "Rising temperatures are shifting natural regions; deserts expanding, ice melting, species migrating."
        },
        "notable_figures": [
            "Alexander von Humboldt (1769-1859) - Pioneer of biogeography and vegetation zones",
            "Alfred Russel Wallace (1823-1913) - Co-discoverer of natural selection, studied biogeography",
            "Wladimir Köppen (1846-1940) - Developed the Köppen climate classification system",
            "E.O. Wilson (1929-2021) - 'Father of biodiversity', studied tropical ecosystems"
        ],
        "important_events": [
            "1805 - Humboldt publishes his botanical geography work",
            "1876 - Köppen develops the climate classification system",
            "1910 - Wallace publishes 'The Geographic Distribution of Animals'",
            "1988 - E.O. Wilson coins the term 'biodiversity'",
            "2019 - IPBES reports 1 million species at risk of extinction"
        ],
        "worked_examples": [
            "What is a natural region? A large area with similar climate, vegetation, and soil characteristics.",
            "What is the difference between a hot desert and a cold desert? Hot deserts (Sahara) have extreme heat; cold deserts (Gobi, Antarctica) are frozen.",
            "Why are temperate grasslands called 'granaries of the world'? Because they produce large amounts of wheat and corn (Prairies, Velds, Steppes).",
            "What is permafrost? Permanently frozen ground found in tundra and polar regions."
        ],
        "exercises": [
            {"question": "What is a natural region? On what basis are they classified?", "answer": "A large area with similar climate, vegetation, and soil. Classified based on climate (temperature, rainfall), vegetation, and soil."},
            {"question": "Describe the equatorial region. Name two examples.", "answer": "Hot (25-27°C) and wet (2000+ mm rainfall) year-round with dense rainforests. Examples: Amazon Basin, Congo Basin."},
            {"question": "What is the difference between a savanna and a temperate grassland?", "answer": "Savanna is tropical (warm, wet/dry seasons, scattered trees); temperate grassland is mid-latitude (hot summers, cold winters, no trees)."},
            {"question": "Why is the Mediterranean region called the 'fruit basket' of the world?", "answer": "Because it produces olives, grapes, citrus fruits, and other Mediterranean crops due to its hot, dry summers and mild, wet winters."},
            {"question": "What are the characteristics of the tundra region?", "answer": "Extremely cold, permafrost, short growing season. Vegetation: mosses, lichens, small shrubs. Animals: polar bears, reindeer, arctic fox."},
            {"question": "What is the taiga (boreal forest)? Where is it found?", "answer": "Coniferous forests in subarctic regions. Found in Canada, Russia, and Scandinavia. The largest land biome."},
            {"question": "Name the temperate grasslands of the world.", "answer": "Prairies (North America), Velds (South Africa), Steppes (Central Asia), Pampas (South America), Downs (Australia)."},
            {"question": "What is permafrost? Where is it found?", "answer": "Permanently frozen ground. Found in tundra and polar regions (Arctic, Antarctica, high mountains)."},
            {"question": "How is climate change affecting natural regions?", "answer": "Rising temperatures are shifting regions; deserts expanding, ice melting, species migrating, and ecosystems disrupted."},
            {"question": "What is a biodiversity hotspot? Give an example.", "answer": "A region with high species diversity that is threatened. Examples: Amazon Rainforest, Coral Triangle, Western Ghats (India)."}
        ],
        "key_facts": [
            "The Amazon Rainforest produces about 20% of the world's oxygen.",
            "The Sahara Desert is the largest hot desert (9.2 million sq km).",
            "The taiga is the largest land biome (17 million sq km).",
            "The tundra covers about 20% of Earth's land surface.",
            "The Mediterranean region produces 90% of the world's olives.",
            "The Great Barrier Reef (Australia) is the largest coral reef system, visible from space.",
            "The Western Ghats (India) is a UNESCO World Heritage Site and biodiversity hotspot.",
            "Polar regions reflect about 60-90% of incoming solar radiation (high albedo), cooling the Earth."
        ],
        "enriched_topics": [
            {
                "topic": "Biomes and Biodiversity",
                "sub_topic": "How Different Natural Regions Support Unique Ecosystems",
                "detailed_content": "Biomes (natural regions) are large ecological areas with distinct climate, flora, and fauna. Each biome supports unique ecosystems adapted to its conditions. Tropical rainforests (equatorial) have the highest biodiversity (50% of world's species in 6% of land). Deserts have specialized adaptations (water storage, nocturnal behavior). Tundra has low biodiversity but unique species (polar bears, Arctic fox). Temperate grasslands are the 'breadbaskets' of the world. Climate change is shifting biome boundaries: deserts expanding, forests migrating poleward, coral reefs bleaching. Biodiversity hotspots (like the Amazon, Western Ghats, Coral Triangle) are critical for conservation. Protecting biomes is essential for maintaining ecosystem services (clean air, water, food, climate regulation).",
                "key_concepts": ["biome", "biodiversity", "ecosystem", "adaptation", "conservation", "climate change"],
                "formulas": [],
                "examples": [
                    "Amazon Rainforest - 400 billion trees, 2.5 million insect species",
                    "Coral Triangle - 75% of world's coral species",
                    "Western Ghats - 5,000+ plant species, 150+ endemic"
                ],
                "experiment": "Create a biome diorama: choose a natural region (rainforest, desert, tundra, grassland) and build a 3D model showing the climate, plants, and animals. Present to the class."
            }
        ]
    }
]

# ============================================================
# BUILD COMPLETE JSON
# ============================================================

total_enriched = sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS)

metadata = {
    "board": "ICSE",
    "class": 9,
    "subject": "Geography",
    "textbook": "ICSE Geography - 9 (Voyage / Ratna Sagar)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(CHAPTERS),
    "description": "Exhaustive chapter-level content with definitions, key concepts, examples, exercises, and enriched topics for ICSE Class 9 Geography RAG system",
    "enriched_topics_added": total_enriched,
    "enrichment_date": "2026-12-04"
}

complete_data = {
    "metadata": metadata,
    "chapters": CHAPTERS
}

json_path = OUT / "icse_class9_geography_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(complete_data, f, indent=2, ensure_ascii=False)
print(f"Created: {json_path} ({len(CHAPTERS)} chapters, {total_enriched} enriched topics)")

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
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Definition",
            "detailed_content": f"{term}: {defn}", "key_concepts": "", "formulas": "",
            "examples": "", "experiment": ""})

    for key, val in ch.get("key_concepts", {}).items():
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Key Concept",
            "detailed_content": val, "key_concepts": key, "formulas": "",
            "examples": "", "experiment": ""})

    for fact in ch.get("key_facts", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Key Fact",
            "detailed_content": fact, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})

    for wf in ch.get("worked_examples", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Worked Example",
            "detailed_content": wf, "key_concepts": "", "formulas": "",
            "examples": wf, "experiment": ""})

    for ex in ch.get("exercises", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Exercise",
            "detailed_content": f"Q: {ex['question']} A: {ex['answer']}", "key_concepts": "", "formulas": "",
            "examples": ex.get("answer", ""), "experiment": ""})

rag_csv_path = OUT / "icse_class9_geography_rag.csv"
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

enrich_csv_path = OUT / "icse_class9_geography_enriched_rag.csv"
with open(enrich_csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rag_headers)
    writer.writeheader()
    writer.writerows(enrich_rows)
print(f"Created: {enrich_csv_path} ({len(enrich_rows)} rows)")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "="*60)
print(" CLASS 9 GEOGRAPHY DATASET BUILT")
print("="*60)
print(f" Total chapters: {len(CHAPTERS)}")
print(f" Total enriched topics: {metadata['enriched_topics_added']}")
print(f" RAG rows: {len(rag_rows)}")
print(f" Enriched rows: {len(enrich_rows)}")
print("\n Files created in class9/geography/ folder:")
for fn in ["icse_class9_geography_complete.json", "icse_class9_geography_rag.csv", "icse_class9_geography_enriched_rag.csv"]:
    p = OUT / fn
    size = p.stat().st_size
    print(f"   - {fn}  ({size:,} bytes)")
