#!/usr/bin/env python3
"""Build comprehensive ICSE Class 9 Physics dataset matching existing format.
Textbook: Concise Physics - 9 (Selina Publishers)
10 chapters covering Mechanics, Heat, Light, Sound, Electricity, Magnetism."""
import json, csv, os

BASE = "/opt/sandbox/workspace/icse-class6-datasets"
OUT = f"{BASE}/class9/physics"
os.makedirs(OUT, exist_ok=True)

chapters = [
    {
        "id": 1,
        "title": "Measurements and Experimentation",
        "definitions": {
            "Measurement": "The process of comparing an unknown physical quantity with a known standard quantity (unit).",
            "Physical quantity": "A property of a phenomenon, body, or substance that can be quantified by measurement (e.g., length, mass, time).",
            "Unit": "A standard quantity used for measurement (e.g., metre, kilogram, second).",
            "SI Unit": "The International System of Units, adopted in 1960 for uniformity in measurement worldwide.",
            "Fundamental quantities": "Quantities that are independent and cannot be expressed in terms of other quantities (length, mass, time, etc.).",
            "Derived quantities": "Quantities derived from fundamental quantities (area, volume, speed, density, force).",
            "Least count": "The smallest measurement that can be accurately taken with an instrument.",
            "Vernier callipers": "An instrument used to measure small lengths with a least count of 0.01 cm.",
            "Screw gauge": "An instrument used to measure very small thicknesses/diameters with a least count of 0.001 cm.",
            "Simple pendulum": "A heavy point mass (bob) suspended by a long, inextensible, weightless string from a rigid support."
        },
        "key_concepts": {
            "fundamental_quantities": "Seven fundamental quantities: length (m), mass (kg), time (s), temperature (K), electric current (A), amount of substance (mol), luminous intensity (cd).",
            "derived_quantities": "Quantities derived from fundamental ones: area (m²), volume (m³), speed (m/s), density (kg/m³), force (N).",
            "least_count_vc": "Least count of Vernier callipers = 1 MSD − 1 VSD = 0.1 cm − 0.09 cm = 0.01 cm.",
            "least_count_sg": "Least count of screw gauge = Pitch / Number of divisions on circular scale.",
            "zero_error": "When the zero of the vernier/circular scale does not coincide with the reference line when jaws are closed.",
            "period_pendulum": "The time taken by a pendulum for one complete oscillation. T = 2π√(L/g).",
            "length_measurement": "Length measured with metre scale, Vernier callipers, or screw gauge depending on required precision."
        },
        "notable_figures": [
            "Gabriel Daniel Fahrenheit (1686-1736) — developed mercury thermometer and Fahrenheit scale",
            "Anders Celsius (1701-1744) — proposed Celsius temperature scale",
            "Isaac Newton (1643-1727) — laws of motion and universal gravitation",
            "Christiaan Huygens (1629-1695) — improved pendulum clock"
        ],
        "important_events": [
            "1960 — SI system of units officially adopted at the General Conference on Weights and Measures",
            "Galileo discovered the isochronism of the pendulum (1583)",
            "Christiaan Huygens built the first pendulum clock (1656)"
        ],
        "worked_examples": [
            "Find the least count of a Vernier calliper where 10 VSD = 9 MSD (1 MSD = 1 mm): LC = 1 − 0.9 = 0.1 mm = 0.01 cm.",
            "A screw gauge has a pitch of 0.5 mm and 50 divisions on the circular scale. Find LC: 0.5/50 = 0.01 mm = 0.001 cm.",
            "The length of a simple pendulum is 1 m. Find its period (g = 9.8 m/s²): T = 2π√(1/9.8) ≈ 2.0 s.",
            "A Vernier calliper has a zero error of +0.03 cm. The measured length is 3.45 cm. Find the correct length: 3.45 − 0.03 = 3.42 cm.",
            "If the period of a pendulum is 2 s, find the time for 20 oscillations: 2 × 20 = 40 s.",
            "The main scale reading is 2.3 cm and the 5th vernier division coincides. LC = 0.01 cm. Total reading = 2.3 + 5×0.01 = 2.35 cm."
        ],
        "exercises": [
            {"question": "What is the SI unit of length?", "answer": "Metre (m)."},
            {"question": "Define least count of an instrument.", "answer": "The smallest measurement that can be accurately taken with the instrument."},
            {"question": "What is the least count of a standard Vernier calliper?", "answer": "0.01 cm or 0.1 mm."},
            {"question": "Define the period of a simple pendulum.", "answer": "The time taken for one complete oscillation."},
            {"question": "What is the SI unit of time?", "answer": "Second (s)."},
            {"question": "How do you find the least count of a screw gauge?", "answer": "LC = Pitch / Number of divisions on circular scale."},
            {"question": "What is zero error?", "answer": "When the zero of the scale does not coincide with the reference line when the instrument is closed."},
            {"question": "State the formula for the period of a simple pendulum.", "answer": "T = 2π√(L/g)."}
        ],
        "key_facts": [
            "The SI unit of length is metre (m).",
            "The SI unit of mass is kilogram (kg).",
            "The SI unit of time is second (s).",
            "The period of a simple pendulum depends on its length and g, not on the mass of the bob.",
            "The period of a simple pendulum is independent of the amplitude (for small oscillations).",
            "Vernier callipers can measure up to 0.01 cm precision.",
            "Screw gauge can measure up to 0.001 cm precision.",
            "1 nanosecond = 10⁻⁹ s; 1 microsecond = 10⁻⁶ s."
        ],
        "enriched_topics": [
            {
                "topic": "Vernier Callipers and Screw Gauge",
                "sub_topic": "Precision Measurement Instruments",
                "detailed_content": "Vernier callipers consist of a main scale and a sliding vernier scale. The least count is the difference between one main scale division and one vernier scale division. They are used to measure internal diameter, external diameter, and depth. A screw gauge (micrometer) works on the principle of a screw; the linear motion of the screw is proportional to the rotation. The least count is pitch divided by the number of circular scale divisions. Screw gauges are used to measure the diameter of wires and thickness of sheets. Both instruments require zero error correction for accurate measurements.",
                "key_concepts": ["vernier callipers", "screw gauge", "least count", "zero error", "precision", "pitch"],
                "formulas": ["LC (Vernier) = 1 MSD − 1 VSD", "LC (Screw) = Pitch / No. of divisions", "Total reading = Main scale + (Vernier × LC)"],
                "examples": ["Vernier: Main scale 2.3 cm, 5th division coincides → 2.35 cm", "Screw gauge: Pitch 0.5 mm, 50 divisions → LC = 0.01 mm"],
                "experiment": "Measure the diameter of a small ball using Vernier callipers and a screw gauge. Compare the readings and identify which is more precise."
            }
        ]
    },
    {
        "id": 2,
        "title": "Motion in One Dimension",
        "definitions": {
            "Motion": "A body is in motion if it changes its position with respect to its surroundings over time.",
            "Rest": "A body is at rest if it does not change its position with respect to its surroundings.",
            "Distance": "The total path length covered by a body. It is a scalar quantity. SI unit: metre (m).",
            "Displacement": "The shortest distance between the initial and final positions in a specific direction. It is a vector quantity.",
            "Speed": "The distance covered per unit time. Speed = Distance/Time. SI unit: m/s. It is a scalar.",
            "Velocity": "The displacement per unit time in a specific direction. Velocity = Displacement/Time. SI unit: m/s. It is a vector.",
            "Acceleration": "The rate of change of velocity. Acceleration = (Final velocity − Initial velocity)/Time. SI unit: m/s².",
            "Uniform motion": "Motion in which a body covers equal distances in equal intervals of time.",
            "Non-uniform motion": "Motion in which a body covers unequal distances in equal intervals of time.",
            "Free fall": "The motion of a body under the influence of gravity alone (acceleration = g ≈ 9.8 m/s²)."
        },
        "key_concepts": {
            "scalar_vector": "Scalar quantities have magnitude only (distance, speed, mass). Vector quantities have magnitude and direction (displacement, velocity, acceleration).",
            "uniform_velocity": "When a body covers equal displacements in equal intervals of time.",
            "uniform_acceleration": "When the velocity changes by equal amounts in equal intervals of time.",
            "equations_of_motion": "v = u + at; s = ut + ½at²; v² = u² + 2as (for uniform acceleration).",
            "distance_displacement": "Distance is always positive; displacement can be zero (if body returns to start).",
            "speed_velocity": "Speed can never be zero for a moving body; velocity can be zero (e.g., at the highest point of vertical motion).",
            "gravity": "Acceleration due to gravity g = 9.8 m/s² (downward). For free fall, u = 0."
        },
        "formulas": {
            "speed": "Speed = Distance / Time",
            "velocity": "Velocity = Displacement / Time",
            "acceleration": "a = (v − u) / t",
            "first_eqn": "v = u + at",
            "second_eqn": "s = ut + ½at²",
            "third_eqn": "v² = u² + 2as",
            "average_speed": "Average speed = Total distance / Total time",
            "free_fall": "v = gt, h = ½gt², v² = 2gh (for u = 0)"
        },
        "worked_examples": [
            "A car travels 100 m in 20 s. Find its speed: Speed = 100/20 = 5 m/s.",
            "A body starts from rest and accelerates at 2 m/s² for 5 s. Find final velocity: v = 0 + 2×5 = 10 m/s.",
            "A train accelerates from 10 m/s to 30 m/s in 10 s. Find acceleration: a = (30−10)/10 = 2 m/s².",
            "A body falls freely from a height. Find the velocity after 3 s (g = 9.8): v = 0 + 9.8×3 = 29.4 m/s.",
            "A car moving at 20 m/s stops in 5 s. Find the retardation: a = (0−20)/5 = −4 m/s² (retardation = 4 m/s²).",
            "A body covers 100 m in 10 s with uniform acceleration from rest. Find acceleration: 100 = 0 + ½×a×100, a = 2 m/s²."
        ],
        "exercises": [
            {"question": "Define motion and rest.", "answer": "Motion: change in position with time. Rest: no change in position with time."},
            {"question": "What is the difference between distance and displacement?", "answer": "Distance is total path length (scalar); displacement is shortest distance in a direction (vector)."},
            {"question": "Define speed and velocity.", "answer": "Speed = distance/time (scalar); velocity = displacement/time (vector)."},
            {"question": "What is acceleration? Give its SI unit.", "answer": "Rate of change of velocity. SI unit: m/s²."},
            {"question": "Write the three equations of motion.", "answer": "v = u + at; s = ut + ½at²; v² = u² + 2as."},
            {"question": "A car travels 300 m in 15 s. Find its speed.", "answer": "20 m/s"},
            {"question": "A body starts from rest with acceleration 3 m/s². Find velocity after 4 s.", "answer": "12 m/s"},
            {"question": "What is free fall? What is the value of g?", "answer": "Motion under gravity alone. g = 9.8 m/s²."}
        ],
        "key_facts": [
            "Distance is always positive; displacement can be zero or negative.",
            "Speed is a scalar; velocity is a vector.",
            "For uniform motion, acceleration is zero.",
            "The slope of a distance-time graph gives speed.",
            "The slope of a velocity-time graph gives acceleration.",
            "The area under a velocity-time graph gives displacement.",
            "For free fall, initial velocity u = 0 and acceleration = g.",
            "g varies with location (9.78 m/s² at equator, 9.83 m/s² at poles)."
        ],
        "enriched_topics": [
            {
                "topic": "Graphical Representation of Motion",
                "sub_topic": "Distance-Time and Velocity-Time Graphs",
                "detailed_content": "Motion can be represented graphically. A distance-time graph shows how distance changes with time. For uniform motion, it is a straight line; for non-uniform motion, it is a curve. The slope of the distance-time graph gives speed. A velocity-time graph shows how velocity changes with time. For uniform velocity, it is a horizontal line; for uniform acceleration, it is a straight line with a slope. The slope of the velocity-time graph gives acceleration, and the area under it gives displacement. These graphs are powerful tools for visualizing and analyzing motion.",
                "key_concepts": ["distance-time graph", "velocity-time graph", "slope", "area under graph", "uniform motion", "acceleration"],
                "formulas": ["Slope of d-t graph = speed", "Slope of v-t graph = acceleration", "Area under v-t graph = displacement"],
                "examples": ["Straight line d-t graph → uniform speed", "Horizontal v-t graph → uniform velocity (a = 0)"],
                "experiment": "Roll a ball down an inclined plane. Record its position at regular time intervals. Plot a distance-time graph and determine the speed."
            }
        ]
    },
    {
        "id": 3,
        "title": "Laws of Motion",
        "definitions": {
            "Force": "A push or pull that can change or tend to change the state of rest or motion of a body. SI unit: newton (N).",
            "Inertia": "The property of a body to resist any change in its state of rest or motion. It depends on mass.",
            "Momentum": "The product of mass and velocity of a body. Momentum = mass × velocity. SI unit: kg·m/s.",
            "Newton's First Law": "A body continues in its state of rest or uniform motion unless acted upon by an external unbalanced force.",
            "Newton's Second Law": "The rate of change of momentum is directly proportional to the applied force and takes place in the direction of the force. F = ma.",
            "Newton's Third Law": "For every action, there is an equal and opposite reaction.",
            "Balanced forces": "Forces that produce no change in the state of rest or motion of a body (net force = 0).",
            "Unbalanced forces": "Forces that produce a change in the state of rest or motion of a body (net force ≠ 0).",
            "Impulse": "The product of force and time. Impulse = F × t = change in momentum.",
            "Weight": "The force with which a body is attracted towards the centre of the Earth. W = mg."
        },
        "key_concepts": {
            "inertia_mass": "Inertia is directly proportional to mass. Heavier bodies have more inertia.",
            "first_law": "Also called the law of inertia. Explains why passengers fall forward when a bus stops suddenly.",
            "second_law": "F = ma. Force equals mass times acceleration. Defines the magnitude of force.",
            "third_law": "Action and reaction act on different bodies. They are equal in magnitude and opposite in direction.",
            "conservation_momentum": "In the absence of external forces, the total momentum of a system remains constant.",
            "impulse_momentum": "Impulse = change in momentum. Used in collisions and impacts.",
            "weight_mass": "Mass is constant everywhere; weight varies with g (W = mg)."
        },
        "formulas": {
            "momentum": "p = mv",
            "force": "F = ma",
            "second_law": "F = Δp/Δt = m(v−u)/t",
            "impulse": "Impulse = F × t = Δp",
            "weight": "W = mg",
            "conservation": "m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂",
            "newton_unit": "1 N = 1 kg·m/s²"
        },
        "worked_examples": [
            "A body of mass 5 kg is acted upon by a force of 10 N. Find acceleration: a = F/m = 10/5 = 2 m/s².",
            "A ball of mass 0.5 kg moving at 10 m/s is caught in 0.1 s. Find the force: F = m(v−u)/t = 0.5(0−10)/0.1 = −50 N.",
            "A rocket of mass 1000 kg expels gas at 2000 m/s. If gas is expelled at 10 kg/s, find thrust: F = 10 × 2000 = 20000 N.",
            "A body of mass 2 kg has momentum 10 kg·m/s. Find its velocity: v = p/m = 10/2 = 5 m/s.",
            "Two bodies of mass 2 kg and 3 kg moving at 4 m/s and 2 m/s collide and stick. Find final velocity: (2×4 + 3×2)/(2+3) = 14/5 = 2.8 m/s.",
            "Find the weight of a 10 kg body on Earth (g = 9.8): W = 10 × 9.8 = 98 N."
        ],
        "exercises": [
            {"question": "Define force. Give its SI unit.", "answer": "A push or pull that changes the state of rest or motion. SI unit: newton (N)."},
            {"question": "State Newton's first law of motion.", "answer": "A body continues in its state of rest or uniform motion unless acted upon by an external unbalanced force."},
            {"question": "What is inertia? On what factor does it depend?", "answer": "The tendency to resist change in motion. It depends on mass."},
            {"question": "Define momentum. Give its SI unit.", "answer": "Product of mass and velocity. SI unit: kg·m/s."},
            {"question": "State the law of conservation of momentum.", "answer": "In the absence of external forces, total momentum of a system remains constant."},
            {"question": "A force of 20 N acts on a 4 kg body. Find acceleration.", "answer": "5 m/s²"},
            {"question": "Why does a passenger fall forward when a bus stops suddenly?", "answer": "Due to inertia of motion, the upper body continues to move forward."},
            {"question": "State Newton's third law with an example.", "answer": "For every action, there is an equal and opposite reaction. Example: recoil of a gun."}
        ],
        "key_facts": [
            "1 newton = 1 kg·m/s².",
            "Inertia depends only on mass, not on velocity.",
            "Action and reaction forces act on different bodies.",
            "Momentum is conserved in collisions and explosions.",
            "Weight = mg; mass is constant, weight varies with g.",
            "Impulse is the change in momentum.",
            "Newton's first law defines force qualitatively; second law defines it quantitatively.",
            "A larger mass requires a larger force to produce the same acceleration."
        ],
        "enriched_topics": [
            {
                "topic": "Conservation of Momentum and Its Applications",
                "sub_topic": "Collisions, Explosions, and Rocket Propulsion",
                "detailed_content": "The law of conservation of momentum states that in an isolated system (no external forces), the total momentum before an event equals the total momentum after. This principle explains rocket propulsion (expelling gas backward propels the rocket forward), recoil of a gun (the gun moves backward when a bullet is fired forward), and collisions between objects. In elastic collisions, both momentum and kinetic energy are conserved; in inelastic collisions, only momentum is conserved. This law is fundamental to understanding particle physics, vehicle safety design, and space travel.",
                "key_concepts": ["conservation of momentum", "collisions", "explosions", "rocket propulsion", "recoil", "elastic/inelastic"],
                "formulas": ["m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂", "Rocket thrust = rate of mass ejection × velocity of gas"],
                "examples": ["Gun recoil: M×V = m×v", "Rocket: expels gas backward, moves forward"],
                "experiment": "Place two toy cars on a smooth surface. Push them together with a compressed spring between them and release. Observe them move apart with momenta that are equal and opposite."
            }
        ]
    },
    {
        "id": 4,
        "title": "Pressure in Fluids and Atmospheric Pressure",
        "definitions": {
            "Pressure": "The force acting per unit area. Pressure = Force/Area. SI unit: pascal (Pa) = N/m².",
            "Fluid": "A substance that can flow (liquids and gases).",
            "Thrust": "The force acting perpendicular to a surface. SI unit: newton (N).",
            "Atmospheric pressure": "The pressure exerted by the column of air in the Earth's atmosphere. At sea level ≈ 1.013 × 10⁵ Pa.",
            "Barometer": "An instrument used to measure atmospheric pressure.",
            "Manometer": "An instrument used to measure the pressure of a gas.",
            "Pascal's Law": "Pressure applied to an enclosed fluid is transmitted equally in all directions.",
            "Hydrostatic pressure": "The pressure exerted by a liquid at rest at a given depth.",
            "1 atmosphere": "1 atm = 76 cm of Hg = 1.013 × 10⁵ Pa = 101.3 kPa."
        },
        "key_concepts": {
            "pressure_formula": "P = F/A. For the same force, smaller area gives greater pressure.",
            "liquid_pressure": "Pressure in a liquid increases with depth: P = hρg.",
            "atmospheric_pressure": "Decreases with altitude. At sea level ≈ 101.3 kPa.",
            "pascals_law": "Pressure in an enclosed fluid is transmitted equally in all directions. Basis of hydraulic systems.",
            "hydraulic_press": "Uses Pascal's law to multiply force. F₂/F₁ = A₂/A₁.",
            "barometer_reading": "Standard atmospheric pressure supports 76 cm of mercury.",
            "liquid_density": "Pressure depends on the density of the liquid (P = hρg)."
        },
        "formulas": {
            "pressure": "P = F / A",
            "liquid_pressure": "P = hρg",
            "atmospheric": "1 atm = 1.013 × 10⁵ Pa = 76 cm Hg",
            "hydraulic": "F₁/A₁ = F₂/A₂",
            "thrust": "Thrust = Force perpendicular to surface"
        },
        "worked_examples": [
            "A force of 50 N acts on an area of 5 m². Find pressure: P = 50/5 = 10 Pa.",
            "Find the pressure at a depth of 10 m in water (ρ = 1000 kg/m³, g = 9.8): P = 10 × 1000 × 9.8 = 98000 Pa = 98 kPa.",
            "A hydraulic press has pistons of area 5 cm² and 100 cm². If 10 N is applied to the small piston, find the force on the large piston: F₂ = 10 × (100/5) = 200 N.",
            "Convert 76 cm Hg to pascals: 0.76 × 13600 × 9.8 ≈ 101300 Pa.",
            "A thumbtack has a tip area of 0.1 mm². If 5 N force is applied, find pressure: P = 5/(0.1×10⁻⁶) = 5 × 10⁷ Pa.",
            "Find the thrust on a surface of 2 m² if pressure is 500 Pa: Thrust = 500 × 2 = 1000 N."
        ],
        "exercises": [
            {"question": "Define pressure. Give its SI unit.", "answer": "Force per unit area. SI unit: pascal (Pa) = N/m²."},
            {"question": "What is atmospheric pressure at sea level?", "answer": "≈ 1.013 × 10⁵ Pa or 76 cm of Hg."},
            {"question": "State Pascal's law.", "answer": "Pressure applied to an enclosed fluid is transmitted equally in all directions."},
            {"question": "How does liquid pressure vary with depth?", "answer": "It increases with depth: P = hρg."},
            {"question": "What is a barometer used for?", "answer": "To measure atmospheric pressure."},
            {"question": "A force of 100 N acts on 10 m². Find pressure.", "answer": "10 Pa"},
            {"question": "Why do camels walk easily on sand?", "answer": "Large feet distribute weight over a larger area, reducing pressure."},
            {"question": "What is the principle of a hydraulic press?", "answer": "Pascal's law — pressure is transmitted equally, multiplying force."}
        ],
        "key_facts": [
            "1 pascal = 1 N/m².",
            "Pressure in a liquid depends on depth, density, and g (P = hρg).",
            "Atmospheric pressure decreases with altitude.",
            "Pascal's law is the basis of hydraulic brakes, presses, and lifts.",
            "A sharp knife cuts better because it has a smaller area, producing more pressure.",
            "The SI unit of thrust is newton (N).",
            "Torricelli invented the barometer (1643).",
            "Atmospheric pressure at sea level can support a column of 76 cm of mercury or 10.3 m of water."
        ],
        "enriched_topics": [
            {
                "topic": "Hydraulic Systems and Pascal's Law",
                "sub_topic": "Applications in Engineering",
                "detailed_content": "Pascal's law states that pressure applied to an enclosed fluid is transmitted undiminished in all directions. This principle is used in hydraulic systems to multiply force. A small force applied to a small piston creates pressure that acts on a larger piston, producing a much larger force. This is used in hydraulic brakes (cars), hydraulic presses (stamping metal), hydraulic lifts (elevators), and dentists' chairs. The force multiplication ratio equals the ratio of the areas of the pistons. Hydraulic systems are efficient, reliable, and can generate enormous forces from small inputs.",
                "key_concepts": ["hydraulic press", "hydraulic brake", "force multiplication", "Pascal's law", "pistons", "engineering"],
                "formulas": ["F₂/F₁ = A₂/A₁", "P₁ = P₂ → F₁/A₁ = F₂/A₂"],
                "examples": ["Small piston 10 cm², large piston 1000 cm² → 100× force multiplication", "Car brakes: foot pressure multiplied to stop wheels"],
                "experiment": "Fill two syringes of different sizes with water and connect them with a tube. Push the small syringe and observe the large syringe move with greater force."
            }
        ]
    },
    {
        "id": 5,
        "title": "Upthrust in Fluids, Archimedes' Principle and Floatation",
        "definitions": {
            "Upthrust": "The upward force exerted by a fluid on a body immersed in it. SI unit: newton (N).",
            "Buoyancy": "The property of a fluid to exert an upward force (upthrust) on an immersed body.",
            "Archimedes' Principle": "When a body is immersed in a fluid, it experiences an upthrust equal to the weight of the fluid displaced.",
            "Law of Floatation": "A floating body displaces a weight of fluid equal to its own weight.",
            "Apparent weight": "The weight of a body in a fluid = actual weight − upthrust.",
            "Relative density": "The ratio of the density of a substance to the density of water. RD = ρ_substance / ρ_water.",
            "Center of buoyancy": "The point through which the upthrust acts (centre of gravity of displaced fluid).",
            "Floating": "A body floats if its density is less than or equal to the density of the fluid."
        },
        "key_concepts": {
            "archimedes_principle": "Upthrust = Weight of displaced fluid = V × ρ_fluid × g.",
            "floatation_condition": "A body floats if its weight = upthrust (weight of displaced fluid).",
            "sink_condition": "A body sinks if its weight > upthrust (density > fluid density).",
            "apparent_loss_weight": "Apparent loss in weight = upthrust = weight of displaced fluid.",
            "relative_density_float": "If RD < 1, the body floats; if RD > 1, it sinks.",
            "ships_float": "Ships are hollow, so their average density is less than water, allowing them to float.",
            "submarine": "Controls buoyancy by filling/emptying ballast tanks with water."
        },
        "formulas": {
            "upthrust": "U = V × ρ_fluid × g",
            "apparent_weight": "W_apparent = W_actual − U",
            "archimedes": "U = weight of displaced fluid",
            "floatation": "Weight of body = Weight of displaced fluid",
            "relative_density": "RD = ρ_substance / ρ_water = Weight in air / (Weight in air − Weight in water)"
        },
        "worked_examples": [
            "A body displaces 0.02 m³ of water. Find the upthrust (ρ = 1000, g = 9.8): U = 0.02 × 1000 × 9.8 = 196 N.",
            "A body weighs 50 N in air and 40 N in water. Find the upthrust: U = 50 − 40 = 10 N.",
            "A block of wood (density 600 kg/m³) floats in water. What fraction is submerged? Fraction = 600/1000 = 0.6 (60%).",
            "A body of volume 100 cm³ is fully immersed in water. Find the upthrust: U = 100 × 1 × 9.8 = 980 dynes ≈ 0.98 N.",
            "A ship of mass 10000 kg floats in seawater (ρ = 1025). Find the volume of water displaced: V = 10000/1025 ≈ 9.76 m³.",
            "A body has RD 2.5. Will it float or sink in water? It sinks (RD > 1)."
        ],
        "exercises": [
            {"question": "Define upthrust. Give its SI unit.", "answer": "The upward force exerted by a fluid on an immersed body. SI unit: newton (N)."},
            {"question": "State Archimedes' principle.", "answer": "When a body is immersed in a fluid, it experiences an upthrust equal to the weight of the fluid displaced."},
            {"question": "State the law of floatation.", "answer": "A floating body displaces a weight of fluid equal to its own weight."},
            {"question": "Why does a body appear lighter in water?", "answer": "Due to upthrust, which reduces the apparent weight."},
            {"question": "What is relative density? Does it have a unit?", "answer": "Ratio of density of substance to density of water. No unit."},
            {"question": "A body weighs 30 N in air and 24 N in water. Find upthrust.", "answer": "6 N"},
            {"question": "Why do ships made of steel float?", "answer": "They are hollow, so their average density is less than water."},
            {"question": "A body of RD 0.8 floats in water. What fraction is submerged?", "answer": "0.8 or 80%"}
        ],
        "key_facts": [
            "Upthrust depends on the volume of the immersed part, density of fluid, and g.",
            "A body floats if its density ≤ fluid density.",
            "The apparent loss in weight equals the upthrust.",
            "Archimedes discovered the principle while taking a bath (Eureka!).",
            "Submarines control depth by adjusting buoyancy with ballast tanks.",
            "Ice floats on water because its density (0.92 g/cm³) is less than water.",
            "The law of floatation is a special case of Archimedes' principle.",
            "Hot air balloons rise because hot air is less dense than cold air."
        ],
        "enriched_topics": [
            {
                "topic": "Applications of Archimedes' Principle",
                "sub_topic": "Floatation in Everyday Life and Technology",
                "detailed_content": "Archimedes' principle has numerous practical applications. Ships and boats float because their hollow shape displaces enough water to equal their weight. Submarines control their depth by filling or emptying ballast tanks. Hot air balloons rise because the heated air inside is less dense than the surrounding air. Hydrometers measure the relative density of liquids based on how deeply they sink. Fish use swim bladders to control their buoyancy. The principle is also used in designing life jackets, floating docks, and offshore platforms. Understanding floatation is essential in naval architecture, marine engineering, and meteorology (weather balloons).",
                "key_concepts": ["ships", "submarines", "balloons", "hydrometer", "buoyancy control", "naval architecture"],
                "formulas": ["Fraction submerged = ρ_body / ρ_fluid", "Upthrust = weight of displaced fluid"],
                "examples": ["Iceberg: 90% submerged (ρ_ice/ρ_water = 0.92)", "Hydrometer: sinks deeper in less dense liquids"],
                "experiment": "Place an egg in fresh water (it sinks). Add salt gradually until the egg floats. Explain using density and upthrust."
            }
        ]
    },
    {
        "id": 6,
        "title": "Heat and Energy",
        "definitions": {
            "Heat": "A form of energy that flows from a hotter body to a colder body. SI unit: joule (J).",
            "Temperature": "The degree of hotness or coldness of a body. SI unit: kelvin (K).",
            "Thermal expansion": "The increase in size of a substance when heated.",
            "Specific heat capacity": "The amount of heat required to raise the temperature of 1 kg of a substance by 1°C. SI unit: J/(kg·°C).",
            "Calorimeter": "An instrument used to measure the amount of heat transferred.",
            "Latent heat": "The heat absorbed or released during a change of state without a change in temperature.",
            "Fusion": "The change of state from solid to liquid (melting).",
            "Vaporisation": "The change of state from liquid to gas (boiling/evaporation).",
            "Conduction": "The transfer of heat through a solid without the movement of particles.",
            "Convection": "The transfer of heat by the actual movement of fluid particles.",
            "Radiation": "The transfer of heat through electromagnetic waves (no medium required)."
        },
        "key_concepts": {
            "heat_temperature": "Heat is energy in transit; temperature is a measure of average kinetic energy.",
            "specific_heat": "Q = mcΔT. Water has high specific heat (4200 J/kg·°C), making it a good coolant.",
            "thermal_expansion": "Solids expand least, gases expand most. Expansion is used in bimetallic strips, railway gaps.",
            "latent_heat_fusion": "Latent heat of fusion of ice = 336000 J/kg.",
            "latent_heat_vaporisation": "Latent heat of vaporisation of water = 2260000 J/kg.",
            "conduction": "Best in metals (free electrons). Poor in wood, plastic, air (insulators).",
            "convection": "Occurs in fluids (liquids and gases). Causes sea breezes, land breezes.",
            "radiation": "Does not require a medium. Sun's heat reaches Earth by radiation."
        },
        "formulas": {
            "heat_capacity": "Q = mcΔT",
            "latent_heat": "Q = mL",
            "specific_heat_water": "c_water = 4200 J/(kg·°C)",
            "latent_fusion_ice": "L_f = 336000 J/kg",
            "latent_vaporisation": "L_v = 2260000 J/kg",
            "temperature_conversion": "K = °C + 273",
            "expansion_linear": "ΔL = L₀αΔT"
        },
        "worked_examples": [
            "Find the heat required to raise 2 kg of water by 10°C: Q = 2 × 4200 × 10 = 84000 J = 84 kJ.",
            "How much heat is needed to melt 500 g of ice at 0°C? Q = 0.5 × 336000 = 168000 J = 168 kJ.",
            "Convert 100°C to Kelvin: K = 100 + 273 = 373 K.",
            "A 1 kg metal block (c = 500 J/kg·°C) is heated from 20°C to 120°C. Q = 1 × 500 × 100 = 50000 J.",
            "Find the heat to convert 2 kg of water at 100°C to steam: Q = 2 × 2260000 = 4520000 J = 4.52 MJ.",
            "A copper rod (α = 1.7×10⁻⁵/°C) of length 2 m is heated by 50°C. ΔL = 2 × 1.7×10⁻⁵ × 50 = 0.0017 m = 1.7 mm."
        ],
        "exercises": [
            {"question": "Define heat. Give its SI unit.", "answer": "A form of energy that flows from hot to cold. SI unit: joule (J)."},
            {"question": "What is the difference between heat and temperature?", "answer": "Heat is energy in transit; temperature is the degree of hotness."},
            {"question": "Define specific heat capacity. Give the value for water.", "answer": "Heat to raise 1 kg by 1°C. Water: 4200 J/(kg·°C)."},
            {"question": "What is latent heat? Name its two types.", "answer": "Heat during change of state without temperature change. Types: fusion and vaporisation."},
            {"question": "Name the three modes of heat transfer.", "answer": "Conduction, convection, and radiation."},
            {"question": "How much heat is needed to raise 1 kg of water by 1°C?", "answer": "4200 J"},
            {"question": "Why is water used as a coolant in engines?", "answer": "It has a high specific heat capacity, absorbing much heat with small temperature rise."},
            {"question": "Convert 27°C to Kelvin.", "answer": "300 K"}
        ],
        "key_facts": [
            "The SI unit of heat is joule (J). 1 calorie = 4.2 J.",
            "Water has the highest specific heat capacity among common substances.",
            "During a change of state, temperature remains constant.",
            "Metals are good conductors; wood, plastic, and air are insulators.",
            "Convection occurs only in fluids (liquids and gases).",
            "Radiation does not require a medium; it can travel through vacuum.",
            "Thermal expansion is used in bimetallic strips for thermostats.",
            "Absolute zero (0 K = −273.15°C) is the lowest possible temperature."
        ],
        "enriched_topics": [
            {
                "topic": "Specific Heat Capacity and Climate",
                "sub_topic": "Why Coastal Areas Have Moderate Climates",
                "detailed_content": "Water's high specific heat capacity (4200 J/kg·°C) means it absorbs and releases large amounts of heat with minimal temperature change. This moderates the climate of coastal areas: during the day, the sea absorbs heat and keeps the land cool; at night, it releases heat, keeping the land warm. This is why coastal cities have milder temperatures than inland cities. Water is also used as a coolant in car engines and power plants because it can absorb large amounts of heat. The high specific heat of water also explains why sand gets hot quickly at the beach while water stays cool. Understanding specific heat is crucial in climate science, engineering, and everyday life.",
                "key_concepts": ["specific heat", "climate moderation", "coastal areas", "coolant", "thermal inertia", "sea breeze"],
                "formulas": ["Q = mcΔT", "c_water = 4200 J/(kg·°C)"],
                "examples": ["Coastal cities: moderate climate", "Car radiators: water absorbs engine heat"],
                "experiment": "Heat equal masses of water and sand for the same time. Measure temperature rise. Sand heats up faster (lower specific heat)."
            }
        ]
    },
    {
        "id": 7,
        "title": "Reflection of Light",
        "definitions": {
            "Reflection": "The bouncing back of light when it strikes a surface.",
            "Incident ray": "The ray of light that falls on a reflecting surface.",
            "Reflected ray": "The ray of light that bounces back from the reflecting surface.",
            "Normal": "A line drawn perpendicular to the reflecting surface at the point of incidence.",
            "Angle of incidence": "The angle between the incident ray and the normal.",
            "Angle of reflection": "The angle between the reflected ray and the normal.",
            "Plane mirror": "A flat, smooth reflecting surface.",
            "Concave mirror": "A spherical mirror with the reflecting surface on the inner side (converging).",
            "Convex mirror": "A spherical mirror with the reflecting surface on the outer side (diverging).",
            "Focus": "The point where parallel rays converge (concave) or appear to diverge from (convex).",
            "Focal length": "The distance between the pole and the focus. f = R/2."
        },
        "key_concepts": {
            "laws_reflection": "1. Angle of incidence = Angle of reflection (i = r). 2. Incident ray, reflected ray, and normal lie in the same plane.",
            "plane_mirror_image": "Virtual, erect, same size, laterally inverted, and at the same distance behind the mirror as the object is in front.",
            "concave_mirror": "Converging mirror. Can form real and virtual images depending on object position.",
            "convex_mirror": "Diverging mirror. Always forms virtual, erect, and diminished images. Used in rear-view mirrors.",
            "mirror_formula": "1/f = 1/v + 1/u (using sign convention).",
            "magnification": "m = -v/u = h'/h.",
            "radius_focus": "Focal length = Radius of curvature / 2 (f = R/2)."
        },
        "formulas": {
            "law_reflection": "i = r",
            "mirror_formula": "1/f = 1/v + 1/u",
            "magnification": "m = -v/u = h'/h",
            "focal_length": "f = R/2",
            "sign_convention": "Distances measured in direction of light are positive; opposite are negative."
        },
        "worked_examples": [
            "A ray of light strikes a plane mirror at 30° to the normal. Find the angle of reflection: r = i = 30°.",
            "An object is placed 20 cm in front of a concave mirror of focal length 10 cm. Find image position: 1/10 = 1/v + 1/(-20) → 1/v = 1/10 + 1/20 = 3/20 → v = 6.67 cm.",
            "Find the magnification if v = -30 cm and u = -15 cm: m = -(-30)/(-15) = -2 (real, inverted, magnified).",
            "The radius of curvature of a concave mirror is 30 cm. Find its focal length: f = 30/2 = 15 cm.",
            "An object 5 cm tall is placed 15 cm from a concave mirror (f = 10 cm). Find image height: 1/10 = 1/v + 1/(-15) → v = 30 cm. m = -30/(-15) = 2. h' = 2 × 5 = 10 cm.",
            "Why is a convex mirror used as a rear-view mirror? It gives a wider field of view and always forms erect, diminished images."
        ],
        "exercises": [
            {"question": "State the laws of reflection.", "answer": "1. i = r. 2. Incident ray, reflected ray, and normal are in the same plane."},
            {"question": "What type of image is formed by a plane mirror?", "answer": "Virtual, erect, same size, laterally inverted."},
            {"question": "Differentiate between concave and convex mirrors.", "answer": "Concave: converging, reflecting surface inner. Convex: diverging, reflecting surface outer."},
            {"question": "Write the mirror formula.", "answer": "1/f = 1/v + 1/u"},
            {"question": "What is the relationship between focal length and radius of curvature?", "answer": "f = R/2"},
            {"question": "Why is a convex mirror used as a rear-view mirror in vehicles?", "answer": "It gives a wider field of view and erect, diminished images."},
            {"question": "An object is at the focus of a concave mirror. Where is the image formed?", "answer": "At infinity."},
            {"question": "A ray falls normally on a mirror. What is the angle of incidence?", "answer": "0°"}
        ],
        "key_facts": [
            "The angle of incidence equals the angle of reflection.",
            "A plane mirror always forms a virtual, erect, same-size image.",
            "Concave mirrors are converging; convex mirrors are diverging.",
            "The focal length of a spherical mirror is half its radius of curvature.",
            "Convex mirrors are used in rear-view mirrors for a wider field of view.",
            "Concave mirrors are used in torches, headlights, and shaving mirrors.",
            "Lateral inversion: left appears right and vice versa in a plane mirror.",
            "Multiple reflections between two parallel mirrors produce infinite images."
        ],
        "enriched_topics": [
            {
                "topic": "Spherical Mirrors and Image Formation",
                "sub_topic": "Ray Diagrams and Applications",
                "detailed_content": "Spherical mirrors (concave and convex) form images based on the position of the object. For a concave mirror: when the object is beyond C, the image is real, inverted, and diminished; at C, real, inverted, same size; between C and F, real, inverted, magnified; at F, at infinity; between F and P, virtual, erect, magnified (used in shaving mirrors). Convex mirrors always form virtual, erect, diminished images regardless of object position. Ray diagrams use three principal rays: parallel to axis (passes through focus), through focus (parallel after reflection), and through centre (reflects back on itself). These principles are used in telescopes, microscopes, headlights, and security mirrors.",
                "key_concepts": ["ray diagrams", "principal focus", "centre of curvature", "real/virtual image", "applications", "telescope"],
                "formulas": ["1/f = 1/v + 1/u", "m = -v/u", "f = R/2"],
                "examples": ["Concave: object at C → image at C, same size", "Convex: always virtual, erect, diminished"],
                "experiment": "Use a concave mirror to focus sunlight on a piece of paper. The bright spot is the focus. Measure the distance from the mirror to the spot — it is the focal length."
            }
        ]
    },
    {
        "id": 8,
        "title": "Propagation of Sound Waves",
        "definitions": {
            "Sound": "A form of energy that produces the sensation of hearing. It is produced by vibrating bodies.",
            "Vibration": "The to-and-fro motion of a body about its mean position.",
            "Longitudinal wave": "A wave in which particles vibrate parallel to the direction of wave propagation (sound is longitudinal).",
            "Wavelength": "The distance between two consecutive compressions or rarefactions. SI unit: metre (m).",
            "Frequency": "The number of vibrations per second. SI unit: hertz (Hz).",
            "Amplitude": "The maximum displacement of particles from their mean position.",
            "Time period": "The time taken for one complete vibration. T = 1/f.",
            "Speed of sound": "The distance travelled by sound per unit time. In air at 20°C ≈ 343 m/s.",
            "Echo": "The reflection of sound heard after the original sound.",
            "Compression": "A region of high pressure in a longitudinal wave.",
            "Rarefaction": "A region of low pressure in a longitudinal wave."
        },
        "key_concepts": {
            "sound_needs_medium": "Sound requires a material medium (solid, liquid, or gas) to propagate. It cannot travel through vacuum.",
            "speed_sounds": "Fastest in solids, slower in liquids, slowest in gases. v_solid > v_liquid > v_gas.",
            "frequency_range": "Audible range: 20 Hz to 20000 Hz. Infrasound: < 20 Hz. Ultrasound: > 20000 Hz.",
            "loudness": "Depends on amplitude. Larger amplitude = louder sound.",
            "pitch": "Depends on frequency. Higher frequency = higher pitch.",
            "echo_condition": "For a distinct echo, the reflecting surface must be at least 17 m away (time gap ≥ 0.1 s).",
            "reflection_sound": "Sound reflects like light. Used in megaphones, soundboards, and stethoscopes."
        },
        "formulas": {
            "wave_equation": "v = f × λ",
            "time_period": "T = 1/f",
            "frequency": "f = 1/T",
            "echo_distance": "d = v × t / 2",
            "speed_air": "v ≈ 343 m/s at 20°C",
            "speed_increase": "Speed increases with temperature: v = 331 + 0.6T (T in °C)"
        },
        "worked_examples": [
            "A sound wave has frequency 500 Hz and wavelength 0.7 m. Find its speed: v = 500 × 0.7 = 350 m/s.",
            "A tuning fork has frequency 256 Hz. Find its time period: T = 1/256 ≈ 0.0039 s.",
            "A person claps near a cliff and hears the echo after 2 s. Find the distance (v = 340 m/s): d = 340 × 2 / 2 = 340 m.",
            "A sound wave travels at 340 m/s with wavelength 2 m. Find its frequency: f = 340/2 = 170 Hz.",
            "The frequency of a wave is 1000 Hz. How many vibrations in 1 minute? 1000 × 60 = 60000.",
            "Why can't sound travel in vacuum? Because it requires a material medium for propagation."
        ],
        "exercises": [
            {"question": "How is sound produced?", "answer": "By vibrating bodies."},
            {"question": "Can sound travel through vacuum? Why?", "answer": "No. Sound requires a material medium to propagate."},
            {"question": "What is the audible frequency range of humans?", "answer": "20 Hz to 20000 Hz."},
            {"question": "Differentiate between loudness and pitch.", "answer": "Loudness depends on amplitude; pitch depends on frequency."},
            {"question": "What is an echo? What is the minimum distance for a distinct echo?", "answer": "Reflection of sound. Minimum 17 m."},
            {"question": "A sound has frequency 440 Hz. Find its time period.", "answer": "T = 1/440 ≈ 0.0023 s"},
            {"question": "In which medium does sound travel fastest: solid, liquid, or gas?", "answer": "Solid"},
            {"question": "Write the relationship between v, f, and λ.", "answer": "v = f × λ"}
        ],
        "key_facts": [
            "Sound is a longitudinal wave.",
            "Sound cannot travel through vacuum.",
            "Speed of sound in air at 20°C ≈ 343 m/s.",
            "Sound travels fastest in solids and slowest in gases.",
            "The audible range for humans is 20 Hz to 20000 Hz.",
            "Ultrasound (> 20000 Hz) is used in medical imaging (SONAR, ultrasonography).",
            "Loudness is measured in decibels (dB).",
            "The speed of sound increases with temperature."
        ],
        "enriched_topics": [
            {
                "topic": "Applications of Ultrasound and SONAR",
                "sub_topic": "Sound Technology in Medicine and Oceanography",
                "detailed_content": "Ultrasound (frequency > 20000 Hz) has many applications. In medicine, ultrasonography uses high-frequency sound waves to create images of internal organs, monitor foetal development, and break kidney stones (lithotripsy). SONAR (Sound Navigation and Ranging) uses ultrasound to detect underwater objects, measure ocean depth, and locate shipwrecks. Bats and dolphins use echolocation (natural SONAR) to navigate and hunt. The principle is: emit a sound pulse, measure the time for the echo to return, and calculate distance (d = v×t/2). Ultrasound is non-invasive, safe, and does not use ionising radiation, making it ideal for medical diagnostics.",
                "key_concepts": ["ultrasound", "SONAR", "echolocation", "medical imaging", "lithotripsy", "depth measurement"],
                "formulas": ["d = v × t / 2", "v = f × λ"],
                "examples": ["SONAR: ship sends pulse, measures echo time to find depth", "Ultrasonography: images of heart, liver, foetus"],
                "experiment": "Clap near a large wall and measure the time for the echo. Calculate the distance using d = v×t/2 (v = 343 m/s). Compare with the actual distance."
            }
        ]
    },
    {
        "id": 9,
        "title": "Current Electricity",
        "definitions": {
            "Electric current": "The rate of flow of electric charge. I = Q/t. SI unit: ampere (A).",
            "Electric charge": "A fundamental property of matter. SI unit: coulomb (C).",
            "Potential difference (Voltage)": "The work done to move a unit charge between two points. V = W/Q. SI unit: volt (V).",
            "Resistance": "The opposition to the flow of current in a conductor. R = V/I. SI unit: ohm (Ω).",
            "Ohm's Law": "At constant temperature, the current through a conductor is directly proportional to the potential difference across it. V = IR.",
            "Conductor": "A material that allows electric current to flow easily (e.g., copper, silver).",
            "Insulator": "A material that does not allow electric current to flow (e.g., rubber, glass).",
            "Electric circuit": "A closed path through which electric current flows.",
            "EMF (Electromotive Force)": "The energy supplied by a source per unit charge. SI unit: volt (V).",
            "Series circuit": "A circuit where components are connected end-to-end (same current through all).",
            "Parallel circuit": "A circuit where components are connected across the same two points (same voltage across all)."
        },
        "key_concepts": {
            "ohms_law": "V = IR. Current is directly proportional to voltage and inversely proportional to resistance.",
            "resistance_factors": "R depends on length (R ∝ L), area (R ∝ 1/A), material (resistivity ρ), and temperature.",
            "resistivity": "R = ρL/A. Resistivity is a characteristic property of the material.",
            "series_combination": "R_total = R₁ + R₂ + R₃ + ... Current is the same; voltage divides.",
            "parallel_combination": "1/R_total = 1/R₁ + 1/R₂ + 1/R₃ + ... Voltage is the same; current divides.",
            "electrical_power": "P = VI = I²R = V²/R. SI unit: watt (W).",
            "electrical_energy": "E = Pt = VIt. SI unit: joule (J). 1 kWh = 3.6 × 10⁶ J."
        },
        "formulas": {
            "current": "I = Q/t",
            "ohms_law": "V = IR",
            "resistance": "R = V/I",
            "resistivity": "R = ρL/A",
            "series": "R_s = R₁ + R₂ + R₃",
            "parallel": "1/R_p = 1/R₁ + 1/R₂ + 1/R₃",
            "power": "P = VI = I²R = V²/R",
            "energy": "E = Pt = VIt"
        },
        "worked_examples": [
            "A current of 2 A flows for 10 s. Find the charge: Q = I × t = 2 × 10 = 20 C.",
            "A resistor of 10 Ω has 5 A current. Find the voltage: V = IR = 5 × 10 = 50 V.",
            "Three resistors 2 Ω, 3 Ω, 5 Ω are in series. Find total resistance: R = 2 + 3 + 5 = 10 Ω.",
            "Two resistors 4 Ω and 4 Ω are in parallel. Find total resistance: 1/R = 1/4 + 1/4 = 1/2, R = 2 Ω.",
            "A bulb rated 100 W, 220 V. Find the current: I = P/V = 100/220 ≈ 0.45 A.",
            "An electric heater draws 5 A at 220 V for 2 hours. Find the energy: E = VIt = 220 × 5 × 2 = 2200 Wh = 2.2 kWh."
        ],
        "exercises": [
            {"question": "Define electric current. Give its SI unit.", "answer": "Rate of flow of charge. SI unit: ampere (A)."},
            {"question": "State Ohm's law.", "answer": "V = IR. Current is directly proportional to voltage at constant temperature."},
            {"question": "What is the difference between a conductor and an insulator?", "answer": "Conductors allow current to flow; insulators do not."},
            {"question": "How do you combine resistors in series? Give the formula.", "answer": "R_s = R₁ + R₂ + R₃. Same current through all."},
            {"question": "How do you combine resistors in parallel? Give the formula.", "answer": "1/R_p = 1/R₁ + 1/R₂ + 1/R₃. Same voltage across all."},
            {"question": "A 12 V battery is connected to a 4 Ω resistor. Find the current.", "answer": "3 A"},
            {"question": "What is the unit of electrical energy used in homes?", "answer": "Kilowatt-hour (kWh). 1 kWh = 3.6 × 10⁶ J."},
            {"question": "Define electrical power. Give its SI unit.", "answer": "Rate of doing electrical work. P = VI. SI unit: watt (W)."}
        ],
        "key_facts": [
            "1 ampere = 1 coulomb/second.",
            "1 volt = 1 joule/coulomb.",
            "1 ohm = 1 volt/ampere.",
            "Ohm's law holds at constant temperature.",
            "In series, current is the same; in parallel, voltage is the same.",
            "Copper and silver are good conductors; rubber and glass are insulators.",
            "The filament of a bulb is made of tungsten (high melting point).",
            "Fuses protect circuits by melting when current exceeds a safe limit."
        ],
        "enriched_topics": [
            {
                "topic": "Electrical Safety and Domestic Circuits",
                "sub_topic": "Practical Applications of Current Electricity",
                "detailed_content": "Domestic electrical circuits use parallel connections so that each appliance gets the full voltage and can be switched on/off independently. The main components are: main fuse (protects against overcurrent), energy meter (measures kWh consumed), and the distribution board. Three wires are used: live (red/brown, carries current), neutral (black/blue, returns current), and earth (green/yellow, safety). Fuses and circuit breakers protect against short circuits and overloading. Earthing prevents electric shock by providing a low-resistance path to the ground. Understanding these principles is essential for safe use of electrical appliances and preventing fires. Energy consumption is billed in kWh (1 unit = 1 kWh).",
                "key_concepts": ["domestic circuit", "fuse", "earthing", "live/neutral/earth", "energy meter", "safety"],
                "formulas": ["Energy (kWh) = Power (kW) × Time (h)", "1 unit = 1 kWh = 3.6 × 10⁶ J"],
                "examples": ["100 W bulb for 10 h = 1 kWh = 1 unit", "Fuse: melts at rated current to protect circuit"],
                "experiment": "Build a simple circuit with a battery, switch, and bulb. Add a second bulb in series and observe brightness decrease. Add in parallel and observe both glow normally."
            }
        ]
    },
    {
        "id": 10,
        "title": "Magnetism",
        "definitions": {
            "Magnet": "A material that attracts magnetic substances like iron, cobalt, and nickel.",
            "Magnetic field": "The region around a magnet where its force can be felt.",
            "Magnetic field lines": "Lines that represent the direction and strength of a magnetic field.",
            "Magnetic poles": "The regions of a magnet where the magnetic force is strongest (North and South).",
            "Like poles": "Repel each other (N-N or S-S).",
            "Unlike poles": "Attract each other (N-S).",
            "Electromagnet": "A magnet produced by passing electric current through a coil of wire wound around a soft iron core.",
            "Magnetic induction": "The process by which a magnetic material becomes a magnet when placed near a magnet.",
            "Retentivity": "The ability of a material to retain magnetism after the magnetising field is removed.",
            "Geomagnetism": "The Earth behaves as a giant magnet with magnetic poles near the geographic poles."
        },
        "key_concepts": {
            "magnetic_properties": "Magnets attract iron, cobalt, and nickel. Like poles repel; unlike poles attract.",
            "field_lines": "Field lines emerge from the North pole and enter the South pole. They never cross.",
            "electromagnet": "Strength depends on current, number of turns, and core material. Can be switched on/off.",
            "permanent_magnet": "Made of steel or alnico; retains magnetism permanently.",
            "soft_iron": "Used for electromagnet cores because it loses magnetism when current stops (low retentivity).",
            "earth_magnetism": "The Earth's magnetic north is near the geographic south, and vice versa.",
            "applications": "Electromagnets are used in cranes, relays, electric bells, motors, and MRI machines."
        },
        "formulas": {
            "magnetic_force": "Like poles repel; unlike poles attract",
            "electromagnet_strength": "Strength ∝ (Number of turns × Current)",
            "field_direction": "Field lines: N → S (outside), S → N (inside)",
            "compass": "A magnetic needle that aligns with the Earth's magnetic field"
        },
        "worked_examples": [
            "Why does a compass needle point north? The needle is a small magnet that aligns with the Earth's magnetic field.",
            "How can you make an electromagnet stronger? Increase the current, increase the number of turns, or use a soft iron core.",
            "Two magnets are brought close. N pole of one faces N pole of the other. What happens? They repel.",
            "Why is soft iron used for electromagnet cores? It has high permeability and low retentivity (loses magnetism when current stops).",
            "A current-carrying coil behaves like a magnet. One face acts as N pole, the other as S pole (right-hand rule).",
            "Name three uses of electromagnets: electric bells, cranes, relays, motors, MRI machines."
        ],
        "exercises": [
            {"question": "What is a magnet? Name three magnetic materials.", "answer": "A material that attracts iron, cobalt, nickel."},
            {"question": "State the laws of magnetic attraction and repulsion.", "answer": "Like poles repel; unlike poles attract."},
            {"question": "What are magnetic field lines? Do they ever cross?", "answer": "Lines representing the magnetic field. They never cross."},
            {"question": "What is an electromagnet? How is it different from a permanent magnet?", "answer": "A magnet produced by electric current. It can be switched on/off; permanent magnets retain magnetism."},
            {"question": "How can you make an electromagnet stronger?", "answer": "Increase current, increase turns, or use a soft iron core."},
            {"question": "Why does a compass needle point north?", "answer": "It aligns with the Earth's magnetic field."},
            {"question": "Name three uses of electromagnets.", "answer": "Cranes, electric bells, motors, MRI machines, relays."},
            {"question": "What is magnetic induction?", "answer": "The process by which a magnetic material becomes a magnet near a magnet."}
        ],
        "key_facts": [
            "Every magnet has two poles: North and South.",
            "Like poles repel; unlike poles attract.",
            "Magnetic field lines never cross.",
            "The Earth behaves as a giant magnet.",
            "Electromagnets can be switched on and off.",
            "Soft iron is used for electromagnet cores (low retentivity).",
            "Steel is used for permanent magnets (high retentivity).",
            "Oersted discovered that electric current produces a magnetic field (1820)."
        ],
        "enriched_topics": [
            {
                "topic": "Electromagnetism and Its Applications",
                "sub_topic": "From Electric Bells to MRI Machines",
                "detailed_content": "Electromagnetism is the relationship between electricity and magnetism. Oersted discovered in 1820 that a current-carrying wire produces a magnetic field. This led to the invention of the electromagnet, which is a coil of wire (solenoid) wound around a soft iron core. When current flows, the core becomes magnetised; when current stops, it loses magnetism. Electromagnets are used in countless devices: electric bells, relays, cranes (to lift scrap metal), loudspeakers, electric motors, generators, and MRI (Magnetic Resonance Imaging) machines in hospitals. The strength of an electromagnet can be controlled by varying the current, making it versatile. Electromagnetism is the foundation of modern technology, from power generation to data storage (hard drives).",
                "key_concepts": ["electromagnet", "solenoid", "Oersted", "electric motor", "generator", "MRI", "applications"],
                "formulas": ["Strength ∝ N × I (turns × current)", "Field inside solenoid: B = μ₀nI"],
                "examples": ["Scrap yard crane: electromagnet lifts iron", "MRI: strong electromagnet images the body"],
                "experiment": "Wrap insulated copper wire around an iron nail. Connect to a battery. Test if it picks up paper clips. Disconnect and test again. Observe that it only works when current flows."
            }
        ]
    }
]

# Build dataset
dataset = {
    "metadata": {
        "board": "ICSE",
        "class": 9,
        "subject": "Physics",
        "textbook": "Concise Physics - 9 (Selina Publishers)",
        "academic_year": "2026-27",
        "total_chapters": len(chapters),
        "enriched_topics_added": len(chapters)
    },
    "chapters": chapters
}

complete_path = f"{OUT}/icse_class9_physics_complete.json"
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
    for fname, fexpr in ch.get("formulas", {}).items():
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "formula", "term": fname, "content": fexpr,
            "key_concepts": "", "enriched_topic": ""
        })
    for fig in ch.get("notable_figures", []):
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "notable_figure", "term": "", "content": fig,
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

rag_path = f"{OUT}/icse_class9_physics_rag.csv"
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

enriched_path = f"{OUT}/icse_class9_physics_enriched_rag.csv"
with open(enriched_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

print(f"✓ Complete JSON: {complete_path} ({os.path.getsize(complete_path)} bytes)")
print(f"✓ RAG CSV: {rag_path} ({os.path.getsize(rag_path)} bytes, {len(rag_rows)} rows)")
print(f"✓ Enriched CSV: {enriched_path} ({os.path.getsize(enriched_path)} bytes, {len(enriched_rows)} rows)")
print(f"✓ Total chapters: {len(chapters)}")
