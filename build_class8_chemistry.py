#!/usr/bin/env python3
"""
Build ICSE Class 8 Chemistry dataset in the same format as Class 6/7 Biology.
Generates:
  - class8/chemistry/icse_class8_chemistry_complete.json
  - class8/chemistry/icse_class8_chemistry_rag.csv
  - class8/chemistry/icse_class8_chemistry_enriched_rag.csv

ICSE Class 8 Chemistry (Concise Chemistry - Selina) Chapters:
1. Matter
2. Physical and Chemical Changes
3. Elements, Compounds and Mixtures
4. Atomic Structure
5. The Language of Chemistry
6. Chemical Reactions
7. Hydrogen
8. Water
9. Carbon and its Compounds
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets-main/class8/chemistry")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "Matter",
        "definitions": {
            "Matter": "Anything that has mass, occupies space (volume), and can be perceived by our senses. It is made up of tiny particles called molecules.",
            "Mass": "The quantity of matter contained in a body. It is measured in kilograms (kg) or grams (g) and remains constant regardless of location.",
            "Volume": "The amount of space occupied by a substance. Measured in cubic metres (m³), litres (L), or millilitres (mL).",
            "Molecule": "The smallest particle of a substance (element or compound) that can exist independently and retain all the properties of that substance.",
            "Atom": "The smallest particle of an element that can take part in a chemical reaction. May or may not exist independently.",
            "Intermolecular space": "The space between the molecules of a substance. It is maximum in gases, less in liquids, and minimum in solids.",
            "Intermolecular force of attraction": "The force of attraction between molecules of a substance. It is strongest in solids, weaker in liquids, and weakest in gases.",
            "Kinetic energy": "The energy possessed by molecules due to their constant random motion. It increases with temperature.",
            "States of matter": "The three fundamental forms of matter: solid, liquid, and gas, distinguished by arrangement and movement of molecules.",
            "Solid": "A state of matter with definite shape and volume. Molecules are tightly packed with strong intermolecular forces.",
            "Liquid": "A state of matter with definite volume but no definite shape (takes the shape of its container). Molecules are less tightly packed.",
            "Gas": "A state of matter with no definite shape or volume. Molecules are far apart with weak intermolecular forces and move freely.",
            "Vapour": "The gaseous state of a substance that is normally a liquid or solid at room temperature (e.g., water vapour).",
            "Change of state": "The transformation of matter from one state to another (melting, freezing, evaporation, condensation, sublimation) by change in temperature or pressure.",
            "Melting point": "The temperature at which a solid changes into a liquid at atmospheric pressure."
        },
        "key_concepts": {
            "kinetic_theory": "Matter is made of tiny particles (molecules/atoms) that are in constant motion. They have intermolecular space and forces of attraction between them.",
            "solid_properties": "Definite shape and volume, high density, incompressible, molecules vibrate about fixed positions, strong intermolecular forces, minimum intermolecular space.",
            "liquid_properties": "Definite volume but no definite shape, moderate density, nearly incompressible, molecules slide past each other, moderate intermolecular forces.",
            "gas_properties": "No definite shape or volume, low density, highly compressible, molecules move randomly at high speed, weak intermolecular forces, maximum intermolecular space.",
            "intermolecular_space_order": "Gas > Liquid > Solid. This explains compressibility: gases are easily compressed, solids are not.",
            "intermolecular_force_order": "Solid > Liquid > Gas. This explains rigidity: solids are rigid, gases flow freely.",
            "change_of_state_process": "Heating adds kinetic energy → molecules move faster → overcome intermolecular forces → change of state. Cooling removes energy → reverse process.",
            "melting_fusion": "Solid → Liquid at melting point. Temperature remains constant during melting (latent heat of fusion absorbed).",
            "evaporation_boiling": "Evaporation: liquid → vapour at surface, at any temperature. Boiling: liquid → vapour throughout, at boiling point (100°C for water).",
            "condensation": "Gas/Vapour → Liquid on cooling. Example: water vapour condensing on a cold glass.",
            "sublimation": "Solid → Gas directly without passing through liquid state (e.g., camphor, ammonium chloride, dry ice, iodine).",
            "diffusion": "The mixing of molecules of two substances due to their random motion. Faster in gases, slower in liquids, negligible in solids."
        },
        "notable_figures": [
            "John Dalton (1766-1844) — proposed modern atomic theory (1803), explained matter as made of atoms",
            "Robert Brown (1773-1858) — discovered Brownian motion (1827), evidence for kinetic theory of matter",
            "Joseph Priestley (1733-1804) — studied gases and their properties, contributed to understanding of matter"
        ],
        "important_events": [
            "1803 — John Dalton proposed atomic theory explaining the nature of matter",
            "1827 — Robert Brown observed Brownian motion, providing evidence for molecular motion",
            "Ancient Greek philosophers (Democritus, 400 BC) — first proposed the idea of 'atomos' (indivisible particles)"
        ],
        "worked_examples": [
            {"topic": "States of matter", "question": "Why can gases be compressed but solids cannot?", "answer": "Gases have large intermolecular spaces, so molecules can be pushed closer together (compressed). Solids have minimum intermolecular space, so they cannot be compressed."},
            {"topic": "Diffusion", "question": "Why does the smell of perfume spread quickly in a room?", "answer": "Perfume molecules are in constant random motion (kinetic energy) and diffuse through the air. Gases have high kinetic energy and large intermolecular space, so diffusion is fast."},
            {"topic": "Change of state", "question": "What happens to the temperature of ice while it melts?", "answer": "The temperature remains constant at 0°C during melting. The heat energy absorbed is used to overcome intermolecular forces (latent heat of fusion), not to raise temperature."},
            {"topic": "Sublimation", "question": "Name two substances that sublime and explain the process.", "answer": "Camphor and ammonium chloride sublime. On heating, they change directly from solid to gas without becoming liquid. On cooling, the vapour changes back to solid."}
        ],
        "exercises": [
            {"question": "Define matter. State its three characteristics.", "answer": "Matter is anything that has mass, occupies space (volume), and can be perceived by our senses. Characteristics: has mass, occupies volume, made of tiny particles."},
            {"question": "Differentiate between an atom and a molecule.", "answer": "Atom: smallest particle of an element, may or may not exist independently. Molecule: smallest particle of a substance that can exist independently and retain its properties."},
            {"question": "State the three states of matter and give one example of each.", "answer": "Solid (ice, iron), Liquid (water, oil), Gas (oxygen, carbon dioxide)."},
            {"question": "Explain why solids have a definite shape but liquids do not.", "answer": "In solids, molecules are tightly packed with strong intermolecular forces, vibrating about fixed positions — giving definite shape. In liquids, molecules can slide past each other, so liquids take the shape of their container."},
            {"question": "What is intermolecular space? Arrange the three states in order of increasing intermolecular space.", "answer": "Intermolecular space is the space between molecules. Order: Solid < Liquid < Gas."},
            {"question": "Define melting point and boiling point.", "answer": "Melting point: temperature at which a solid becomes a liquid. Boiling point: temperature at which a liquid becomes a gas throughout (100°C for water at 1 atm)."},
            {"question": "What is diffusion? Why is it faster in gases than in liquids?", "answer": "Diffusion is the mixing of molecules due to random motion. It is faster in gases because gas molecules have higher kinetic energy and larger intermolecular spaces."},
            {"question": "Name the process by which a solid changes directly into a gas. Give two examples.", "answer": "Sublimation. Examples: camphor, ammonium chloride, dry ice (solid CO2), iodine."},
            {"question": "Why do liquids flow but solids do not?", "answer": "Liquid molecules have weaker intermolecular forces and can slide past one another, allowing flow. Solid molecules are held in fixed positions by strong forces, so they cannot flow."},
            {"question": "What happens when a gas is cooled? Explain in terms of molecular motion.", "answer": "On cooling, gas molecules lose kinetic energy, move slower, and come closer. Intermolecular forces become significant, causing the gas to condense into a liquid (and possibly freeze into a solid)."}
        ],
        "key_facts": [
            "All matter is made up of tiny particles called atoms and molecules.",
            "Molecules are in constant random motion — this is the basis of the kinetic theory of matter.",
            "Gases are the most compressible state of matter due to large intermolecular spaces.",
            "Solids are the most rigid due to strong intermolecular forces and fixed molecular positions.",
            "During a change of state, temperature remains constant until the change is complete.",
            "Latent heat is the hidden heat absorbed or released during a change of state without temperature change.",
            "Brownian motion is the zig-zag movement of particles suspended in a fluid, proving molecular motion.",
            "Dry ice (solid CO2) sublimes at -78.5°C and is used as a refrigerant.",
            "Water is the only substance found naturally in all three states on Earth.",
            "The density of a substance generally decreases from solid to liquid to gas (water is an exception — ice is less dense than liquid water)."
        ],
        "enriched_topics": [
            {
                "topic": "Kinetic Theory of Matter",
                "sub_topic": "Understanding Matter at the Molecular Level",
                "detailed_content": "The kinetic theory of matter explains the behaviour of solids, liquids, and gases based on the motion of their molecules. Key postulates: (1) All matter is made of tiny particles (molecules/atoms). (2) These particles are in constant random motion and possess kinetic energy. (3) There is intermolecular space between the particles — maximum in gases, minimum in solids. (4) There are intermolecular forces of attraction between particles — strongest in solids, weakest in gases. (5) Kinetic energy increases with temperature. This theory explains: why gases fill their container (molecules move freely), why solids are rigid (molecules vibrate in fixed positions), why diffusion occurs (random molecular motion), and why pressure is exerted by gases (molecules collide with container walls).",
                "key_concepts": ["kinetic theory", "molecular motion", "intermolecular space", "intermolecular force", "kinetic energy", "temperature", "pressure"],
                "formulas": ["Kinetic energy ∝ Temperature (in Kelvin)"],
                "examples": ["Gas molecules collide with walls → exert pressure", "Heating increases molecular speed → temperature rises", "Cooling reduces motion → gas condenses to liquid"],
                "experiment": "Add a drop of potassium permanganate (KMnO4) solution to a beaker of still water. Observe the colour spreading slowly (diffusion) as molecules move randomly. Repeat with hot water — diffusion is faster due to higher kinetic energy."
            },
            {
                "topic": "Change of State and Latent Heat",
                "sub_topic": "Energy Transfers During Phase Transitions",
                "detailed_content": "When matter changes from one state to another, energy (heat) is absorbed or released without a change in temperature. This energy is called latent heat. Melting (fusion): Solid → Liquid. Heat is absorbed to overcome intermolecular forces; temperature stays constant at the melting point. Latent heat of fusion of ice = 334 J/g. Boiling (vaporisation): Liquid → Gas. Heat is absorbed to separate molecules completely; temperature stays constant at the boiling point. Latent heat of vaporisation of water = 2260 J/g. Condensation: Gas → Liquid. Heat is released. Freezing: Liquid → Solid. Heat is released. Sublimation: Solid → Gas directly (e.g., dry ice, camphor). The reverse is deposition (Gas → Solid). During these transitions, the potential energy of molecules changes while kinetic energy (and temperature) remains constant.",
                "key_concepts": ["change of state", "latent heat", "fusion", "vaporisation", "melting point", "boiling point", "condensation", "sublimation"],
                "formulas": ["Q = m × L (heat = mass × latent heat)", "Latent heat of fusion of ice = 334 J/g", "Latent heat of vaporisation of water = 2260 J/g"],
                "examples": ["Ice at 0°C absorbs heat to melt → water at 0°C (no temp change)", "Steam at 100°C releases more heat than water at 100°C (latent heat)", "Sweating cools the body (evaporation absorbs heat)"],
                "experiment": "Heat ice in a beaker and record temperature every 30 seconds. Plot a temperature-time graph. Observe a flat plateau at 0°C (melting) and at 100°C (boiling) where temperature stays constant despite heating."
            },
            {
                "topic": "Diffusion and Its Applications",
                "sub_topic": "How Molecules Mix and Move",
                "detailed_content": "Diffusion is the spontaneous mixing of molecules of two substances due to their random motion, moving from a region of higher concentration to lower concentration. It occurs in all states but at different rates: fastest in gases (large space, high kinetic energy), slower in liquids, and negligible in solids. Factors affecting diffusion: (1) Temperature — higher temperature increases kinetic energy and diffusion rate. (2) Molecular mass — lighter molecules diffuse faster (Graham's law). (3) Intermolecular space — more space allows faster diffusion. Applications: smell of food/perfume spreading, oxygen and carbon dioxide exchange in lungs, dissolving sugar in water, ink spreading in water. Diffusion is crucial for biological processes (respiration, nutrient absorption) and industrial processes (gas separation).",
                "key_concepts": ["diffusion", "concentration gradient", "kinetic energy", "Graham's law", "molecular mass", "temperature effect"],
                "formulas": ["Rate of diffusion ∝ 1/√(molecular mass) (Graham's law)"],
                "examples": ["Ammonia (lighter) diffuses faster than HCl (heavier)", "Perfume smell spreads across a room", "Tea colour spreads in hot water faster than cold"],
                "experiment": "Place a crystal of copper sulphate in two beakers — one with hot water, one with cold. Observe that diffusion (colour spreading) is faster in hot water due to higher molecular kinetic energy."
            }
        ]
    },
    {
        "id": 2,
        "title": "Physical and Chemical Changes",
        "definitions": {
            "Physical change": "A change in which no new substance is formed. Only physical properties (shape, size, state, colour) change. The chemical composition remains the same. Usually reversible.",
            "Chemical change": "A change in which one or more new substances with different properties are formed. The chemical composition changes. Usually irreversible.",
            "Reversible change": "A change that can be undone, returning the substance to its original form (e.g., melting of ice, stretching a rubber band).",
            "Irreversible change": "A change that cannot be easily undone (e.g., burning of wood, cooking of food, rusting of iron).",
            "Melting": "The change of a solid into a liquid on heating (e.g., ice → water).",
            "Freezing": "The change of a liquid into a solid on cooling (e.g., water → ice).",
            "Evaporation": "The change of a liquid into vapour at the surface, at any temperature below boiling point.",
            "Condensation": "The change of a gas/vapour into a liquid on cooling (e.g., water vapour → water).",
            "Combustion": "A chemical change in which a substance burns in oxygen, releasing heat and light (e.g., burning of coal, candle).",
            "Rusting": "A slow chemical change where iron reacts with oxygen and moisture to form hydrated iron oxide (rust).",
            "Precipitation": "A chemical change where two solutions react to form an insoluble solid (precipitate).",
            "Exothermic change": "A change that releases heat energy to the surroundings (e.g., combustion, respiration).",
            "Endothermic change": "A change that absorbs heat energy from the surroundings (e.g., melting, photosynthesis).",
            "Oxidation": "A chemical change involving the addition of oxygen or removal of hydrogen (e.g., rusting, burning).",
            "Decomposition": "A chemical change where a compound breaks down into simpler substances (e.g., heating limestone)."
        },
        "key_concepts": {
            "physical_vs_chemical": "Physical: no new substance, reversible, no energy change (or small). Chemical: new substance formed, usually irreversible, energy change (heat/light/gas).",
            "signs_of_chemical_change": "Evolution of gas (bubbles), change in colour, formation of precipitate, change in temperature (heat released/absorbed), emission of light, production of odour.",
            "examples_physical": "Melting of ice, boiling of water, dissolving sugar in water, breaking glass, stretching rubber, magnetising iron, sublimation of camphor.",
            "examples_chemical": "Burning of wood, rusting of iron, cooking food, digestion, photosynthesis, respiration, curdling of milk, ripening of fruit, explosion of firecracker.",
            "reversible_vs_irreversible": "Reversible: melting/freezing, evaporation/condensation, stretching. Irreversible: burning, cooking, rusting, fermentation, baking a cake.",
            "melting_freezing_cycle": "Ice ⇌ Water. Melting (heat absorbed), Freezing (heat released). Both physical changes — composition (H2O) unchanged.",
            "rusting_conditions": "Iron + Oxygen + Water → Hydrated iron(III) oxide (rust). Requires both air (oxygen) and moisture. Faster in salt water. Prevented by painting, galvanising, oiling.",
            "combustion_requirements": "Fuel, oxygen (air), and heat (ignition temperature). Removing any one stops combustion. Products: CO2, H2O, heat, light.",
            "exothermic_endothermic": "Exothermic: releases heat (combustion, respiration, neutralisation). Endothermic: absorbs heat (melting, evaporation, photosynthesis, decomposition of limestone).",
            "slow_vs_fast_changes": "Slow: rusting, ripening, germination. Fast: burning, explosion, precipitation. Both can be chemical.",
            "periodic_vs_nonperiodic": "Periodic: repeats at regular intervals (day-night, seasons). Non-periodic: does not repeat regularly (earthquake, volcanic eruption).",
            "desirable_undesirable": "Desirable: cooking, germination, manure formation. Undesirable: rusting, food spoilage, pollution, earthquakes."
        },
        "notable_figures": [
            "Antoine Lavoisier (1743-1794) — 'father of modern chemistry', established law of conservation of mass in chemical reactions",
            "Joseph Black (1728-1799) — discovered 'fixed air' (CO2), studied latent heat and chemical changes",
            "Henry Cavendish (1731-1810) — discovered hydrogen, studied combustion and chemical reactions"
        ],
        "important_events": [
            "1774 — Lavoisier demonstrated the law of conservation of mass in chemical reactions",
            "1770s — Lavoisier explained combustion (disproved phlogiston theory)",
            "1799 — Proust established the law of definite proportions in chemical compounds"
        ],
        "worked_examples": [
            {"topic": "Physical vs Chemical", "question": "Is dissolving salt in water a physical or chemical change? Justify.", "answer": "Physical change. No new substance is formed — salt can be recovered by evaporation. The chemical composition of salt (NaCl) and water (H2O) remains unchanged."},
            {"topic": "Chemical change signs", "question": "How do you know that burning a candle is a chemical change?", "answer": "Burning produces new substances (CO2, water vapour, ash), releases heat and light, and is irreversible. These are signs of a chemical change."},
            {"topic": "Rusting", "question": "What conditions are necessary for iron to rust? How can rusting be prevented?", "answer": "Rusting needs both oxygen (air) and moisture. Prevention: painting, oiling, greasing, galvanising (coating with zinc), or using stainless steel (alloy)."},
            {"topic": "Exothermic", "question": "Is photosynthesis an exothermic or endothermic change? Explain.", "answer": "Endothermic. Plants absorb light energy (from the sun) to convert CO2 and water into glucose and oxygen. Energy is absorbed, not released."}
        ],
        "exercises": [
            {"question": "Define physical change. Give three examples.", "answer": "A physical change alters physical properties without forming a new substance. Examples: melting of ice, dissolving sugar, breaking glass."},
            {"question": "Define chemical change. Give three examples.", "answer": "A chemical change forms new substances with different properties. Examples: burning of wood, rusting of iron, cooking food."},
            {"question": "List four signs that indicate a chemical change has occurred.", "answer": "Evolution of gas (bubbles), change in colour, formation of precipitate, release/absorption of heat or light."},
            {"question": "Differentiate between reversible and irreversible changes with examples.", "answer": "Reversible: can be undone (melting ice, stretching rubber). Irreversible: cannot be easily undone (burning wood, cooking an egg)."},
            {"question": "Is the curdling of milk a physical or chemical change? Why?", "answer": "Chemical change. A new substance (curd) with different properties is formed. It is irreversible — curd cannot be turned back into milk."},
            {"question": "What is rusting? Write the conditions required and one method to prevent it.", "answer": "Rusting is the slow oxidation of iron in the presence of air and moisture to form hydrated iron oxide. Conditions: oxygen + water. Prevention: painting, galvanising, or oiling."},
            {"question": "Classify the following as physical or chemical: (a) Burning paper (b) Melting wax (c) Digestion of food (d) Evaporation of water.", "answer": "(a) Chemical (b) Physical (c) Chemical (d) Physical."},
            {"question": "What is an exothermic change? Give two examples.", "answer": "A change that releases heat energy. Examples: combustion (burning), respiration, neutralisation reaction."},
            {"question": "Why is photosynthesis considered an endothermic change?", "answer": "Photosynthesis absorbs light energy from the sun to convert CO2 and water into glucose. Energy is taken in, so it is endothermic."},
            {"question": "Explain why burning of a candle involves both physical and chemical changes.", "answer": "Physical: solid wax melts to liquid wax (change of state, reversible). Chemical: wax vapour burns in oxygen to form CO2 and water (new substances, irreversible)."}
        ],
        "key_facts": [
            "In a physical change, the chemical composition of the substance remains the same.",
            "In a chemical change, new substances with different chemical properties are formed.",
            "Rusting of iron is a slow, irreversible chemical change that weakens the metal.",
            "Combustion requires three things: fuel, oxygen, and heat (the 'fire triangle').",
            "Photosynthesis is the only natural process that converts light energy into chemical energy.",
            "Respiration is an exothermic chemical change that releases energy for life activities.",
            "Galvanising (coating iron with zinc) prevents rusting by forming a protective layer.",
            "Burning of magnesium ribbon produces a bright white light and white ash (MgO) — a chemical change.",
            "Digestion of food is a series of chemical changes that break down complex molecules into simpler ones.",
            "The law of conservation of mass states that mass is neither created nor destroyed in a chemical reaction."
        ],
        "enriched_topics": [
            {
                "topic": "Rusting of Iron — A Slow Chemical Change",
                "sub_topic": "Corrosion and Its Prevention",
                "detailed_content": "Rusting is the slow oxidation of iron in the presence of oxygen and moisture. The chemical equation: 4Fe + 3O2 + xH2O → 2Fe2O3·xH2O (hydrated iron(III) oxide, rust). Rust is reddish-brown, flaky, and porous, so it does not protect the underlying iron — rusting continues until the iron is completely destroyed. Conditions: both air (oxygen) and water are essential. Rusting is faster in salt water (electrolyte accelerates the reaction) and in acidic conditions. Prevention methods: (1) Painting/oiling/greasing — forms a barrier against air and moisture. (2) Galvanising — coating iron with a layer of zinc (zinc reacts with oxygen first, protecting iron). (3) Alloying — making stainless steel (iron + chromium + nickel) which resists rust. (4) Sacrificial protection — attaching a more reactive metal (magnesium, zinc) that corrodes instead of iron. Rusting causes huge economic losses (bridges, ships, cars).",
                "key_concepts": ["rusting", "corrosion", "oxidation", "galvanising", "alloy", "sacrificial protection", "iron oxide"],
                "formulas": ["4Fe + 3O2 + xH2O → 2Fe2O3·xH2O (rust)"],
                "examples": ["Rusted nails become weak and flaky", "Galvanised iron (GI) pipes resist rust", "Stainless steel cutlery does not rust"],
                "experiment": "Place iron nails in three test tubes: (1) dry air (with CaCl2), (2) boiled water covered with oil (no air), (3) ordinary water (air + water). Only nail 3 rusts, proving both air and moisture are needed for rusting."
            },
            {
                "topic": "Combustion and the Fire Triangle",
                "sub_topic": "Understanding Burning and Fire Safety",
                "detailed_content": "Combustion is a rapid chemical reaction between a fuel and oxygen, producing heat and light. The 'fire triangle' shows three essential components: (1) Fuel (wood, coal, gas, petrol), (2) Oxygen (from air), (3) Heat (to reach ignition temperature). Removing any one extinguishes the fire. Types: (1) Rapid combustion (burning of gas, candle). (2) Spontaneous combustion (white phosphorus catches fire at room temperature). (3) Explosion (rapid combustion with gas evolution and pressure — firecrackers). Products of complete combustion: CO2 + H2O + heat + light. Incomplete combustion (limited oxygen) produces CO (carbon monoxide, poisonous) and soot (carbon). Fire extinguishers work by removing one component: water (removes heat), CO2 (excludes oxygen), foam (excludes oxygen). Understanding combustion is vital for fire safety, energy production, and environmental protection (CO2 from burning fossil fuels causes global warming).",
                "key_concepts": ["combustion", "fire triangle", "fuel", "ignition temperature", "complete vs incomplete combustion", "explosion", "fire extinguisher"],
                "formulas": ["Fuel + O2 → CO2 + H2O + heat + light (complete combustion)", "Fuel + limited O2 → CO + C (soot) + heat (incomplete)"],
                "examples": ["Burning of LPG in a stove (clean, complete combustion)", "Coal burning produces CO2 and soot", "CO2 fire extinguisher smothers fire by excluding oxygen"],
                "experiment": "Light two candles. Cover one with a glass jar. The covered candle goes out after a few seconds (oxygen used up). This demonstrates that oxygen is essential for combustion."
            },
            {
                "topic": "Exothermic and Endothermic Changes",
                "sub_topic": "Energy Flow in Physical and Chemical Changes",
                "detailed_content": "Every change involves energy transfer. Exothermic changes release energy (usually as heat) to the surroundings — the surroundings get warmer. Examples: combustion (burning), respiration, neutralisation (acid + base), setting of cement, condensation, freezing. Endothermic changes absorb energy from the surroundings — the surroundings get cooler. Examples: melting, evaporation, boiling, photosynthesis, decomposition of limestone (CaCO3 → CaO + CO2), dissolving ammonium nitrate in water. In chemical reactions, exothermic reactions have products with lower energy than reactants (energy released). Endothermic reactions have products with higher energy (energy absorbed). This concept is crucial for understanding energy in food (respiration releases energy), industrial processes (furnaces need heat), and climate (evaporation cools, condensation warms).",
                "key_concepts": ["exothermic", "endothermic", "energy release", "energy absorption", "heat transfer", "enthalpy"],
                "formulas": ["Exothermic: Reactants → Products + Heat", "Endothermic: Reactants + Heat → Products"],
                "examples": ["Hand warmers: exothermic oxidation of iron", "Cold packs: endothermic dissolution of ammonium nitrate", "Photosynthesis: endothermic (needs sunlight)"],
                "experiment": "Dissolve common salt (NaCl) and ammonium nitrate (NH4NO3) separately in water. Feel the test tubes. NaCl solution stays ~same temp (slight change), NH4NO3 solution feels cold (endothermic). Burning magnesium feels hot (exothermic)."
            }
        ]
    }
,
    {
        "id": 3,
        "title": "Elements, Compounds and Mixtures",
        "definitions": {
            "Element": "A pure substance that cannot be broken down into simpler substances by chemical means. It consists of only one kind of atom (e.g., iron, oxygen, gold).",
            "Compound": "A pure substance made of two or more elements chemically combined in a fixed ratio. It can be broken down into simpler substances by chemical means (e.g., water, salt).",
            "Mixture": "A substance made of two or more elements or compounds physically mixed together in any ratio. The components retain their individual properties and can be separated by physical means.",
            "Atom": "The smallest particle of an element that can take part in a chemical reaction (e.g., one atom of iron, Fe).",
            "Molecule": "The smallest particle of a substance (element or compound) that can exist independently (e.g., O2, H2O).",
            "Metal": "An element that is typically shiny, malleable, ductile, and a good conductor of heat and electricity (e.g., iron, copper, gold).",
            "Non-metal": "An element that is usually dull, brittle (if solid), and a poor conductor of heat and electricity (e.g., sulphur, carbon, oxygen).",
            "Metalloid": "An element with properties intermediate between metals and non-metals (e.g., silicon, boron, arsenic).",
            "Noble gas": "An element in Group 18 of the periodic table that is chemically inert (unreactive) (e.g., helium, neon, argon).",
            "Homogeneous mixture": "A mixture with uniform composition throughout; the components are not distinguishable (e.g., salt solution, air).",
            "Heterogeneous mixture": "A mixture with non-uniform composition; the components are visible and distinguishable (e.g., sand in water, oil and water).",
            "Solution": "A homogeneous mixture of two or more substances. It has a solute (dissolved substance) and a solvent (dissolving medium).",
            "Solute": "The substance that is dissolved in a solution (usually present in smaller amount).",
            "Solvent": "The substance in which the solute is dissolved (usually present in larger amount; water is the universal solvent).",
            "Symbol": "The abbreviated representation of an element using one or two letters (e.g., H for hydrogen, Fe for iron).",
            "Formula": "The representation of a compound showing the types and numbers of atoms (e.g., H2O, NaCl)."
        },
        "key_concepts": {
            "classification_of_matter": "Matter → Pure substances (elements, compounds) and Mixtures. Elements are simplest; compounds are chemically combined; mixtures are physically combined.",
            "element_characteristics": "Pure, made of one kind of atom, cannot be broken down chemically, have fixed properties, represented by symbols. ~118 known elements (92 natural).",
            "compound_characteristics": "Pure, made of two or more elements in fixed ratio, properties different from constituent elements, can be broken down chemically, represented by formula.",
            "mixture_characteristics": "Impure, components in any ratio, retain individual properties, separable by physical means, no fixed melting/boiling point.",
            "element_vs_compound": "Element: one kind of atom, simplest, cannot decompose. Compound: two or more elements chemically combined, fixed ratio, can decompose. Example: O2 (element) vs H2O (compound).",
            "compound_vs_mixture": "Compound: fixed ratio, chemical bonds, new properties, chemical separation. Mixture: any ratio, no bonds, original properties, physical separation. Example: H2O (compound) vs salt water (mixture).",
            "metal_properties": "Shiny (lustrous), malleable (can be hammered), ductile (can be drawn into wires), good conductors of heat/electricity, high melting points, solid at room temp (except mercury).",
            "nonmetal_properties": "Dull, brittle (if solid), poor conductors (insulators), low melting points, exist in all three states (e.g., O2 gas, Br2 liquid, C solid).",
            "metalloid_properties": "Show properties of both metals and non-metals. Used in semiconductors (silicon, germanium). Brittle solids.",
            "homogeneous_examples": "Salt solution, sugar solution, air, brass, vinegar, alcohol in water. Components not visible.",
            "heterogeneous_examples": "Sand in water, oil and water, chalk in water, cereal in milk, smoke. Components visible.",
            "separation_techniques": "Filtration (insoluble solid from liquid), evaporation (soluble solid from liquid), distillation (liquid from solution), chromatography (separate pigments), magnetic separation (magnetic from non-magnetic), decantation (immiscible liquids).",
            "symbols_origin": "From English (H, O, N) or Latin names (Fe = Ferrum, Cu = Cuprum, Au = Aurum, Ag = Argentum, Na = Natrium, K = Kalium).",
            "diatomic_molecules": "Some elements exist as molecules of two atoms: H2, N2, O2, F2, Cl2, Br2, I2 (remember: 'Have No Fear Of Ice Cold Beer')."
        },
        "notable_figures": [
            "Antoine Lavoisier (1743-1794) — classified elements into metals and non-metals, established modern chemical nomenclature",
            "Jöns Jacob Berzelius (1779-1848) — introduced the modern system of chemical symbols (one/two letters)",
            "Dmitri Mendeleev (1834-1907) — created the periodic table, classified elements by properties"
        ],
        "important_events": [
            "1789 — Lavoisier published 'Traité Élémentaire de Chimie' listing 33 elements",
            "1813 — Berzelius introduced the modern symbol system for elements",
            "1869 — Mendeleev published the periodic table, classifying known elements"
        ],
        "worked_examples": [
            {"topic": "Element vs Compound", "question": "Why is water a compound and not an element?", "answer": "Water (H2O) is made of two elements (hydrogen and oxygen) chemically combined in a fixed ratio (2:1). It can be decomposed into hydrogen and oxygen by electrolysis. Hence it is a compound, not an element."},
            {"topic": "Compound vs Mixture", "question": "How does a compound differ from a mixture? Give one example of each.", "answer": "Compound: elements chemically combined in fixed ratio, new properties, chemical separation (e.g., water H2O). Mixture: components physically mixed in any ratio, original properties, physical separation (e.g., salt water)."},
            {"topic": "Symbols", "question": "What is the symbol for iron? Why is it Fe and not I?", "answer": "The symbol for iron is Fe, from its Latin name 'Ferrum'. Symbols often come from Latin or Greek names (Cu from Cuprum, Au from Aurum)."},
            {"topic": "Separation", "question": "How would you separate salt from a salt-water solution?", "answer": "By evaporation. Heat the solution; water evaporates leaving salt behind. For pure water recovery, use distillation."}
        ],
        "exercises": [
            {"question": "Define element, compound, and mixture. Give two examples of each.", "answer": "Element: pure substance of one kind of atom (iron, oxygen). Compound: two or more elements chemically combined (water, salt). Mixture: two or more substances physically mixed (salt water, air)."},
            {"question": "Differentiate between a compound and a mixture.", "answer": "Compound: fixed ratio, chemical bonds, new properties, chemical separation. Mixture: any ratio, no bonds, original properties, physical separation."},
            {"question": "Classify the following as element, compound, or mixture: (a) Gold (b) Water (c) Air (d) Carbon dioxide (e) Soil.", "answer": "(a) Element (b) Compound (c) Mixture (d) Compound (e) Mixture."},
            {"question": "List four properties that distinguish metals from non-metals.", "answer": "Metals: shiny, malleable, ductile, good conductors. Non-metals: dull, brittle, poor conductors, low melting points."},
            {"question": "What is a metalloid? Name two metalloids and one use.", "answer": "Metalloids have properties between metals and non-metals. Examples: silicon (used in semiconductors/chips), boron (used in glass)."},
            {"question": "Differentiate between homogeneous and heterogeneous mixtures with examples.", "answer": "Homogeneous: uniform composition, components not visible (salt solution, air). Heterogeneous: non-uniform, components visible (sand in water, oil and water)."},
            {"question": "Write the symbols for: sodium, potassium, iron, copper, gold, silver, mercury.", "answer": "Na, K, Fe, Cu, Au, Ag, Hg (from Latin names: Natrium, Kalium, Ferrum, Cuprum, Aurum, Argentum, Hydrargyrum)."},
            {"question": "How would you separate (a) iron filings from sulphur (b) sand from water?", "answer": "(a) Magnetic separation — iron is magnetic, sulphur is not. (b) Filtration — sand is retained on filter paper, water passes through."},
            {"question": "Why is air considered a mixture and not a compound?", "answer": "Air is a mixture because: components (N2, O2, CO2, etc.) are in variable ratio, retain individual properties, separable by physical means (fractional distillation), no chemical bonding."},
            {"question": "What is the difference between an atom and a molecule? Give examples.", "answer": "Atom: smallest particle of an element (may not exist independently), e.g., Fe, Cu. Molecule: smallest particle that can exist independently, e.g., O2, H2O, N2."}
        ],
        "key_facts": [
            "There are 118 known elements, of which 92 occur naturally.",
            "Metals make up about 75% of all elements; the rest are non-metals and metalloids.",
            "Mercury is the only metal that is liquid at room temperature.",
            "Bromine is the only non-metal that is liquid at room temperature.",
            "Carbon can form more compounds than any other element (organic chemistry).",
            "Noble gases (He, Ne, Ar, Kr, Xe, Rn) are chemically inert due to stable electron configuration.",
            "The symbol of an element comes from its English or Latin name.",
            "Water is called the 'universal solvent' because it dissolves more substances than any other liquid.",
            "Air is a homogeneous mixture of about 78% nitrogen, 21% oxygen, and 1% other gases.",
            "Diamond and graphite are both made of carbon (allotropes) but have very different properties."
        ],
        "enriched_topics": [
            {
                "topic": "Elements — Metals, Non-metals, and Metalloids",
                "sub_topic": "Classification of the Building Blocks of Matter",
                "detailed_content": "Elements are classified into three groups based on their properties. Metals (e.g., iron, copper, aluminium): shiny luster, malleable (can be hammered into sheets), ductile (can be drawn into wires), excellent conductors of heat and electricity, high melting and boiling points, solid at room temperature (except mercury). Non-metals (e.g., sulphur, oxygen, carbon): dull appearance, brittle (if solid), poor conductors (insulators), low melting points, exist in all three states (O2 gas, Br2 liquid, C solid). Metalloids (e.g., silicon, boron, arsenic, germanium): show properties of both metals and non-metals, are semiconductors (conduct electricity under certain conditions), used in electronics (silicon chips). The periodic table organises elements by atomic number and properties. Noble gases (Group 18) are inert due to full outer electron shells.",
                "key_concepts": ["metals", "non-metals", "metalloids", "malleable", "ductile", "conductivity", "periodic table", "noble gases"],
                "formulas": [],
                "examples": ["Copper wire: ductile metal used in electrical wiring", "Sulphur: brittle non-metal, poor conductor", "Silicon: metalloid used in computer chips"],
                "experiment": "Test conductivity: connect a battery, bulb, and wires in a circuit. Insert different materials (iron nail, copper wire, sulphur, carbon rod) between the wires. Metals light the bulb (conductors); non-metals do not."
            },
            {
                "topic": "Compounds vs Mixtures — A Detailed Comparison",
                "sub_topic": "Understanding Pure Substances and Their Combinations",
                "detailed_content": "Compounds and mixtures are fundamentally different. A compound is a pure substance formed when two or more elements chemically combine in a fixed ratio by mass. Properties: definite composition (e.g., water is always H2O, 2:1 by atoms), properties entirely different from constituents (e.g., H2 is flammable, O2 supports combustion, but H2O extinguishes fire), formed by chemical reaction (energy change), separable only by chemical means (electrolysis). A mixture is a combination of two or more substances physically mixed in any ratio. Properties: variable composition (salt water can have any amount of salt), components retain individual properties (salt water tastes salty, water is wet), formed by physical mixing (no energy change), separable by physical means (evaporation, filtration). Example: Iron + Sulphur → (mix) iron sulphide mixture (magnetic, yellow-black) vs (heat) iron sulphide compound (non-magnetic, grey, new properties).",
                "key_concepts": ["compound", "mixture", "fixed ratio", "variable ratio", "chemical combination", "physical combination", "separation"],
                "formulas": ["Water: H2O (always 2 H : 1 O)", "Salt: NaCl (always 1 Na : 1 Cl)"],
                "examples": ["H2O (compound): extinguishes fire vs H2 (flammable) + O2 (supports combustion)", "Salt water (mixture): salt and water keep their properties", "Air (mixture): N2, O2, CO2 retain individual properties"],
                "experiment": "Mix iron filings and sulphur powder (mixture — magnetic, yellow-black). Heat strongly → iron sulphide (compound — grey, non-magnetic, new substance). Test with a magnet: mixture attracts iron; compound does not."
            },
            {
                "topic": "Separation of Mixtures — Techniques and Principles",
                "sub_topic": "Isolating Components Based on Physical Properties",
                "detailed_content": "Mixtures can be separated by exploiting differences in physical properties of their components. Filtration: separates an insoluble solid from a liquid (e.g., sand from water) using filter paper. Evaporation: recovers a soluble solid from a solution (e.g., salt from salt water) by heating. Distillation: separates a liquid from a solution or two liquids with different boiling points (e.g., water from salt water, or ethanol from water). Fractional distillation: separates miscible liquids with close boiling points (e.g., liquid air into N2, O2). Chromatography: separates dissolved substances (pigments, dyes) based on different rates of movement through a medium (e.g., separating ink colours). Magnetic separation: separates magnetic materials (iron) from non-magnetic (sulphur, sand). Decantation: separates immiscible liquids (oil and water) or a liquid from a heavy insoluble solid. Sublimation: separates a subliming solid (camphor, ammonium chloride) from a non-subliming one. Centrifugation: separates fine insoluble particles (cream from milk, blood components).",
                "key_concepts": ["filtration", "evaporation", "distillation", "chromatography", "magnetic separation", "decantation", "sublimation", "centrifugation"],
                "formulas": [],
                "examples": ["Filtration: sand from water", "Distillation: pure water from salt water", "Chromatography: separate colours in ink", "Magnetic separation: iron from sulphur"],
                "experiment": "Separate a mixture of sand, salt, and iron filings: (1) Use a magnet to remove iron. (2) Add water to dissolve salt; filter to remove sand. (3) Evaporate the filtrate to recover salt. This demonstrates multiple separation techniques."
            }
        ]
    },
    {
        "id": 4,
        "title": "Atomic Structure",
        "definitions": {
            "Atom": "The smallest particle of an element that can take part in a chemical reaction. It consists of a nucleus (protons + neutrons) surrounded by electrons.",
            "Subatomic particles": "The three fundamental particles that make up an atom: protons, neutrons, and electrons.",
            "Proton": "A positively charged subatomic particle found in the nucleus. Charge = +1, mass ≈ 1 amu (atomic mass unit).",
            "Neutron": "A neutral (no charge) subatomic particle found in the nucleus. Mass ≈ 1 amu, slightly more than a proton.",
            "Electron": "A negatively charged subatomic particle that orbits the nucleus. Charge = -1, mass ≈ 1/1836 of a proton (negligible).",
            "Nucleus": "The dense central core of an atom containing protons and neutrons. It holds most of the atom's mass.",
            "Atomic number (Z)": "The number of protons in the nucleus of an atom. It defines the element. Z = number of protons = number of electrons (in a neutral atom).",
            "Mass number (A)": "The total number of protons and neutrons in the nucleus. A = protons + neutrons.",
            "Atomic mass (atomic weight)": "The average mass of atoms of an element, measured in atomic mass units (amu). Approximately equal to the mass number.",
            "Electronic configuration": "The arrangement of electrons in the shells (energy levels) around the nucleus (e.g., 2, 8, 1 for sodium).",
            "Shells (Energy levels) (K, L, M, N...)": "The fixed orbits around the nucleus where electrons revolve. K=1st (max 2), L=2nd (max 8), M=3rd (max 18), N=4th (max 32).",
            "Valence electrons": "The electrons in the outermost shell of an atom. They determine the chemical properties and valency of the element.",
            "Valency": "The combining capacity of an atom — the number of electrons an atom loses, gains, or shares to achieve a stable configuration (octet).",
            "Isotope": "Atoms of the same element with the same atomic number but different mass numbers (different number of neutrons).",
            "Cation": "A positively charged ion formed when an atom loses one or more electrons (e.g., Na⁺).",
            "Anion": "A negatively charged ion formed when an atom gains one or more electrons (e.g., Cl⁻)."
        },
        "key_concepts": {
            "atomic_model": "An atom has a small, dense, positively charged nucleus (protons + neutrons) at the centre, with electrons revolving in shells/orbits around it. Most of the atom is empty space.",
            "proton_properties": "Positive charge (+1), mass ≈ 1 amu (1.672 × 10⁻²⁷ kg), located in nucleus, determines atomic number and element identity.",
            "neutron_properties": "No charge (neutral), mass ≈ 1 amu (1.675 × 10⁻²⁷ kg), located in nucleus, contributes to mass, determines isotope.",
            "electron_properties": "Negative charge (-1), mass ≈ 1/1836 amu (9.109 × 10⁻³¹ kg, negligible), orbits nucleus in shells, determines chemical behaviour.",
            "atomic_number_meaning": "Z = number of protons. Each element has a unique atomic number. In a neutral atom, Z = number of protons = number of electrons.",
            "mass_number_meaning": "A = protons + neutrons. Number of neutrons = A - Z. Isotopes have same Z but different A.",
            "shell_capacity": "K shell (n=1): max 2 electrons. L shell (n=2): max 8. M shell (n=3): max 18. N shell (n=4): max 32. Formula: 2n².",
            "electronic_configuration_examples": "H (Z=1): 1. He (Z=2): 2. Li (Z=3): 2,1. C (Z=6): 2,4. O (Z=8): 2,6. Na (Z=11): 2,8,1. Cl (Z=17): 2,8,7. Ca (Z=20): 2,8,8,2.",
            "valency_rules": "For metals: valency = number of valence electrons (lose electrons). For non-metals: valency = 8 - valence electrons (gain electrons). Stable octet (8 in outer shell, or 2 for H, He) is the goal.",
            "valency_examples": "Na (2,8,1): valency 1 (loses 1). Mg (2,8,2): valency 2. O (2,6): valency 2 (gains 2). Cl (2,8,7): valency 1 (gains 1). C (2,4): valency 4.",
            "isotopes_explained": "Same element, same protons, different neutrons. Example: Hydrogen has 3 isotopes — Protium (¹H, 0 neutrons), Deuterium (²H, 1 neutron), Tritium (³H, 2 neutrons, radioactive). Chemical properties are same; physical properties differ.",
            "ions_formation": "Atoms gain/lose electrons to achieve stable octet. Lose e⁻ → cation (+), e.g., Na → Na⁺ + e⁻. Gain e⁻ → anion (-), e.g., Cl + e⁻ → Cl⁻. Ions are more stable than neutral atoms.",
            "discovery_timeline": "Electron (J.J. Thomson, 1897, cathode rays), Proton (Goldstein, 1886; Rutherford, 1919), Neutron (James Chadwick, 1932).",
            "rutherford_model": "Rutherford's gold foil experiment (1911) showed: atom is mostly empty space, nucleus is small and dense and positive, electrons orbit the nucleus. Led to the nuclear model of the atom."
        },
        "notable_figures": [
            "J.J. Thomson (1856-1940) — discovered the electron (1897) using cathode ray tubes; proposed 'plum pudding' model",
            "Ernest Rutherford (1871-1937) — discovered the nucleus (1911) via gold foil experiment; 'father of nuclear physics'",
            "James Chadwick (1891-1974) — discovered the neutron (1932), completing the picture of atomic structure (Nobel Prize 1935)"
        ],
        "important_events": [
            "1897 — J.J. Thomson discovered the electron",
            "1911 — Rutherford's gold foil experiment revealed the atomic nucleus",
            "1932 — James Chadwick discovered the neutron"
        ],
        "worked_examples": [
            {"topic": "Atomic number and mass number", "question": "An atom has 11 protons and 12 neutrons. What is its atomic number and mass number? Name the element.", "answer": "Atomic number (Z) = number of protons = 11. Mass number (A) = protons + neutrons = 11 + 12 = 23. Element with Z=11 is Sodium (Na)."},
            {"topic": "Electronic configuration", "question": "Write the electronic configuration of an atom with atomic number 17. How many valence electrons does it have?", "answer": "Z=17 (Chlorine). Configuration: K=2, L=8, M=7 → 2, 8, 7. Valence electrons = 7 (in the M shell)."},
            {"topic": "Valency", "question": "An atom has electronic configuration 2, 8, 2. What is its valency? Will it form a cation or anion?", "answer": "Configuration 2,8,2 (Magnesium). Valence electrons = 2. It will lose 2 electrons to achieve stability → valency = 2, forms a cation (Mg²⁺)."},
            {"topic": "Isotopes", "question": "What are isotopes? Give an example.", "answer": "Isotopes are atoms of the same element with the same atomic number but different mass numbers (different neutrons). Example: Hydrogen isotopes — Protium (¹H), Deuterium (²H), Tritium (³H)."}
        ],
        "exercises": [
            {"question": "Name the three subatomic particles and state their charge and location in an atom.", "answer": "Proton (+1 charge, in nucleus), Neutron (no charge, in nucleus), Electron (-1 charge, orbits nucleus in shells)."},
            {"question": "Define atomic number and mass number. How are they related?", "answer": "Atomic number (Z) = number of protons. Mass number (A) = protons + neutrons. Number of neutrons = A - Z."},
            {"question": "Write the electronic configuration of: (a) Oxygen (Z=8) (b) Sodium (Z=11) (c) Calcium (Z=20).", "answer": "(a) 2, 6 (b) 2, 8, 1 (c) 2, 8, 8, 2."},
            {"question": "What are valence electrons? Why are they important?", "answer": "Valence electrons are the electrons in the outermost shell. They determine the chemical properties and valency (combining capacity) of an element."},
            {"question": "Define valency. What is the valency of an element with configuration 2, 8, 7?", "answer": "Valency is the combining capacity of an atom. For 2,8,7 (Chlorine), valence electrons = 7, so valency = 8 - 7 = 1 (gains 1 electron)."},
            {"question": "What are isotopes? Give one example and state one use.", "answer": "Isotopes are atoms of the same element with same protons but different neutrons. Example: Carbon-12 and Carbon-14. Use: Carbon-14 for dating ancient objects."},
            {"question": "How does a cation differ from an anion? Give one example of each.", "answer": "Cation: positively charged ion (atom loses electrons), e.g., Na⁺. Anion: negatively charged ion (atom gains electrons), e.g., Cl⁻."},
            {"question": "An element has mass number 27 and atomic number 13. How many protons, neutrons, and electrons does it have?", "answer": "Protons = Z = 13. Neutrons = A - Z = 27 - 13 = 14. Electrons = 13 (neutral atom). Element is Aluminium (Al)."},
            {"question": "Describe Rutherford's gold foil experiment and its conclusion.", "answer": "Alpha particles were fired at thin gold foil. Most passed through (atom is mostly empty space), some deflected (positive nucleus), very few bounced back (nucleus is small and dense). Conclusion: atom has a small, dense, positive nucleus with electrons orbiting it."},
            {"question": "What is the maximum number of electrons that can be held in the K, L, and M shells?", "answer": "K shell: 2 (2×1²), L shell: 8 (2×2²), M shell: 18 (2×3²). Formula: 2n² where n is the shell number."}
        ],
        "key_facts": [
            "The nucleus contains over 99.9% of an atom's mass but is 100,000 times smaller than the atom.",
            "If an atom were the size of a football stadium, the nucleus would be a marble at the centre.",
            "An atom is electrically neutral because the number of protons equals the number of electrons.",
            "Hydrogen is the only element with no neutron in its most common isotope (Protium).",
            "The electron was the first subatomic particle to be discovered (Thomson, 1897).",
            "Isotopes have the same chemical properties but different physical properties (e.g., mass, radioactivity).",
            "Carbon-14 is a radioactive isotope used in archaeological dating (up to ~50,000 years).",
            "The valence shell can hold a maximum of 8 electrons (octet rule) for stability, except the K shell (2).",
            "Noble gases have a stable octet (or duplet for He) and are chemically inert.",
            "James Chadwick discovered the neutron in 1932, for which he received the Nobel Prize in 1935."
        ],
        "enriched_topics": [
            {
                "topic": "The Nuclear Model of the Atom",
                "sub_topic": "Rutherford's Discovery and Atomic Structure",
                "detailed_content": "Ernest Rutherford's gold foil experiment (1911) revolutionised our understanding of the atom. He fired positively charged alpha particles at a very thin sheet of gold foil. Observations: (1) Most alpha particles passed straight through — the atom is mostly empty space. (2) Some were deflected at small angles — there is a positive charge inside. (3) A very few (1 in 20,000) bounced back — the positive charge and mass are concentrated in a tiny, dense region called the nucleus. Conclusions: The atom has a small, dense, positively charged nucleus at the centre containing protons (and later, neutrons). Electrons orbit the nucleus at a distance, like planets around the sun. The nucleus is 10,000-100,000 times smaller than the atom. This nuclear model replaced Thomson's 'plum pudding' model. Limitations: it could not explain why electrons don't spiral into the nucleus (solved later by Bohr's model with fixed energy levels).",
                "key_concepts": ["nucleus", "Rutherford experiment", "alpha particles", "gold foil", "empty space", "nuclear model", "proton"],
                "formulas": [],
                "examples": ["Most alpha particles passed through → atom is mostly empty", "Few deflected → positive nucleus exists", "Nucleus is tiny but contains most of the mass"],
                "experiment": "Simulate Rutherford's experiment: roll marbles under a board with a hidden obstacle; observe deflection patterns. Most pass straight (empty space), some deflect (nucleus). This models how alpha particles revealed the nucleus."
            },
            {
                "topic": "Electronic Configuration and the Octet Rule",
                "sub_topic": "How Electrons Are Arranged and Why Atoms React",
                "detailed_content": "Electrons revolve around the nucleus in fixed shells (energy levels) named K, L, M, N... (or n=1, 2, 3, 4...). The maximum number of electrons in a shell is given by 2n²: K (n=1) = 2, L (n=2) = 8, M (n=3) = 18, N (n=4) = 32. Electrons fill inner shells first (Aufbau principle). The outermost shell is the valence shell, and its electrons (valence electrons) determine chemical behaviour. The Octet Rule: atoms tend to gain, lose, or share electrons to achieve 8 electrons in their valence shell (stable noble gas configuration), or 2 for the K shell (duplet, for H, He). Metals (1-3 valence e⁻) lose electrons to form cations. Non-metals (5-7 valence e⁻) gain electrons to form anions. This explains why sodium (2,8,1) reacts with chlorine (2,8,7) — Na loses 1 e⁻, Cl gains 1 e⁻, both achieve octet, forming NaCl. Noble gases (2,8 / 2,8,8 / 2,8,18,8) already have octets and are unreactive.",
                "key_concepts": ["electronic configuration", "shells", "2n² rule", "valence electrons", "octet rule", "duplet", "stability"],
                "formulas": ["Max electrons in shell = 2n²", "K=2, L=8, M=18, N=32"],
                "examples": ["Na (2,8,1) → loses 1 e⁻ → Na⁺ (2,8) stable", "Cl (2,8,7) → gains 1 e⁻ → Cl⁻ (2,8,8) stable", "Ne (2,8) already stable — unreactive"],
                "experiment": "Draw Bohr models for the first 20 elements. Fill shells: K=2, then L=8, then M. Observe that elements with full outer shells (He, Ne, Ar) are stable, while others (Na, Cl) are reactive."
            },
            {
                "topic": "Isotopes and Their Applications",
                "sub_topic": "Atoms of the Same Element with Different Masses",
                "detailed_content": "Isotopes are atoms of the same element with the same number of protons (atomic number) but different numbers of neutrons (different mass numbers). They have identical chemical properties (same electron configuration) but different physical properties (mass, density, radioactivity). Examples: (1) Hydrogen: Protium (¹H, 0 neutrons, 99.98%), Deuterium (²H, 1 neutron, heavy water), Tritium (³H, 2 neutrons, radioactive). (2) Carbon: C-12 (6 neutrons, stable), C-13 (7 neutrons, stable), C-14 (8 neutrons, radioactive). (3) Chlorine: Cl-35 (75%), Cl-37 (25%) — average atomic mass = 35.5. Applications: (1) C-14 dating — determine age of ancient organic materials. (2) I-131 — treat thyroid cancer. (3) Co-60 — cancer radiotherapy, sterilise equipment. (4) U-235 — nuclear fuel. (5) Heavy water (D2O) — nuclear reactor moderator. Isotopes occur naturally or are produced artificially in reactors/accelerators.",
                "key_concepts": ["isotopes", "same atomic number", "different mass number", "radioactive", "C-14 dating", "heavy water", "applications"],
                "formulas": ["Average atomic mass = Σ(isotope mass × abundance)"],
                "examples": ["Hydrogen: Protium, Deuterium, Tritium", "Carbon-14: dating ancient fossils", "Iodine-131: thyroid treatment", "Uranium-235: nuclear fuel"],
                "experiment": "Calculate the average atomic mass of chlorine: (35 × 0.75) + (37 × 0.25) = 26.25 + 9.25 = 35.5 amu. This matches the periodic table value, showing how isotopic abundance determines atomic weight."
            }
        ]
    }
,
    {
        "id": 5,
        "title": "The Language of Chemistry",
        "definitions": {
            "Chemical symbol": "A shorthand notation representing an element, using one or two letters (e.g., H, O, Fe, Na).",
            "Chemical formula": "A representation of a compound showing the kinds and numbers of atoms in one molecule (e.g., H2O, CO2, NaCl).",
            "Chemical equation": "A symbolic representation of a chemical reaction using formulas of reactants and products (e.g., 2H2 + O2 → 2H2O).",
            "Reactant": "A substance that takes part in and undergoes change during a chemical reaction. Written on the left side of the equation.",
            "Product": "A new substance formed as a result of a chemical reaction. Written on the right side of the equation.",
            "Valency": "The combining capacity of an element — the number of hydrogen atoms (or equivalent) with which one atom of the element combines.",
            "Variable valency": "The ability of some elements (especially transition metals) to show more than one valency (e.g., iron: 2 or 3; copper: 1 or 2).",
            "Radical (Ion)": "A group of atoms that behaves as a single unit with a charge during a chemical reaction (e.g., SO4²⁻, NH4⁺, NO3⁻).",
            "Cation": "A positively charged ion (e.g., Na⁺, Ca²⁺, Al³⁺).",
            "Anion": "A negatively charged ion (e.g., Cl⁻, O²⁻, SO4²⁻).",
            "Balanced equation": "A chemical equation in which the number of atoms of each element is equal on both sides (reactants and products), following the law of conservation of mass.",
            "Coefficient": "A number placed before a formula in a chemical equation to balance it (e.g., the '2' in 2H2O).",
            "State symbols": "Notations indicating the physical state: (s) solid, (l) liquid, (g) gas, (aq) aqueous solution.",
            "Molecular formula": "The formula showing the actual number of atoms of each element in a molecule (e.g., glucose C6H12O6).",
            "Empirical formula": "The simplest whole-number ratio of atoms in a compound (e.g., CH2O for glucose)."
        },
        "key_concepts": {
            "symbol_conventions": "First letter capital, second small (H, He, C, Ca). From English or Latin names (Fe=Ferrum, Cu=Cuprum, Au=Aurum, Ag=Argentum, Na=Natrium, K=Kalium, W=Wolfram, Hg=Hydrargyrum, Pb=Plumbum, Sn=Stannum).",
            "formula_rules": "Write symbols of elements, use valency to balance charges, criss-cross method for ionic compounds. Subscripts show number of atoms. No subscript means 1.",
            "criss_cross_method": "Write symbols with valencies. Cross the valencies to become subscripts. Simplify if possible. Example: Al(3+) and O(2-) → Al2O3.",
            "valency_chart_first20": "H=1, He=0, Li=1, Be=2, B=3, C=4, N=3, O=2, F=1, Ne=0, Na=1, Mg=2, Al=3, Si=4, P=3, S=2, Cl=1, Ar=0, K=1, Ca=2.",
            "common_radicals": "Positive: NH4⁺ (ammonium). Negative: OH⁻ (hydroxide), NO3⁻ (nitrate), NO2⁻ (nitrite), HCO3⁻ (bicarbonate), SO4²⁻ (sulphate), SO3²⁻ (sulphite), CO3²⁻ (carbonate), Cl⁻ (chloride), Br⁻ (bromide), I⁻ (iodide), O²⁻ (oxide), S²⁻ (sulphide), PO4³⁻ (phosphate).",
            "variable_valency_metals": "Iron (Fe): ferrous Fe²⁺ (valency 2), ferric Fe³⁺ (valency 3). Copper (Cu): cuprous Cu⁺ (1), cupric Cu²⁺ (2). Mercury (Hg): mercurous Hg2²⁺ (1), mercuric Hg²⁺ (2). Lead (Pb): plumbous Pb²⁺ (2), plumbic Pb⁴⁺ (4). Tin (Sn): stannous Sn²⁺ (2), stannic Sn⁴⁺ (4).",
            "writing_formula_steps": "1. Write symbols of cation and anion. 2. Write their valencies. 3. Criss-cross valencies to subscripts. 4. Use brackets for polyatomic ions with subscript >1. 5. Simplify subscripts if common factor.",
            "chemical_equation_parts": "Reactants (left) + Reactants → Products (right). Arrow (→) means 'yields' or 'produces'. '+' means 'reacts with' or 'and'. State symbols (s, l, g, aq) show physical states. ↑ for gas evolved, ↓ for precipitate.",
            "balancing_principle": "Based on law of conservation of mass — atoms are neither created nor destroyed. Number of each type of atom must be equal on both sides. Balance by adjusting coefficients, NOT subscripts.",
            "balancing_steps": "1. Write unbalanced equation. 2. Count atoms of each element on both sides. 3. Balance the element appearing in fewest compounds first. 4. Use coefficients to balance. 5. Check all elements are balanced. 6. Simplify coefficients if possible.",
            "balanced_examples": "2H2 + O2 → 2H2O. 4Fe + 3O2 → 2Fe2O3. 2Mg + O2 → 2MgO. N2 + 3H2 → 2NH3. CH4 + 2O2 → CO2 + 2H2O.",
            "information_from_equation": "A balanced equation gives: identities of reactants and products, ratio of molecules/atoms, ratio of masses (using molar masses), physical states (with symbols), conditions (heat, catalyst) written above/below arrow."
        },
        "notable_figures": [
            "Antoine Lavoisier (1743-1794) — established the law of conservation of mass, basis for balancing equations",
            "Jöns Jacob Berzelius (1779-1848) — developed the modern system of chemical symbols and formulas",
            "John Dalton (1766-1844) — atomic theory explained how atoms combine in fixed ratios (law of multiple proportions)"
        ],
        "important_events": [
            "1789 — Lavoisier established the law of conservation of mass",
            "1803 — Dalton proposed atomic theory explaining chemical combination",
            "1813 — Berzelius introduced the modern symbol system still used today"
        ],
        "worked_examples": [
            {"topic": "Writing formula", "question": "Write the chemical formula of aluminium sulphate.", "answer": "Aluminium (Al³⁺) and sulphate (SO4²⁻). Criss-cross: Al2(SO4)3. Formula: Al2(SO4)3."},
            {"topic": "Balancing equation", "question": "Balance: Fe + H2O → Fe3O4 + H2", "answer": "3Fe + 4H2O → Fe3O4 + 4H2. (Fe: 3=3, H: 8=8, O: 4=4)."},
            {"topic": "Valency", "question": "An element X has valency 3. Write the formula of its oxide.", "answer": "X has valency 3, oxygen has valency 2. Criss-cross: X2O3."},
            {"topic": "Radicals", "question": "What is the formula and charge of the ammonium radical?", "answer": "Ammonium is NH4⁺ — a positively charged radical (cation) with a +1 charge."}
        ],
        "exercises": [
            {"question": "What is a chemical symbol? Why is the symbol of sodium Na and not S?", "answer": "A chemical symbol is a shorthand for an element. Sodium's symbol is Na from its Latin name 'Natrium'. S is the symbol for sulphur."},
            {"question": "Define valency. What is the valency of oxygen and nitrogen?", "answer": "Valency is the combining capacity of an element. Oxygen has valency 2, nitrogen has valency 3."},
            {"question": "Write the formulas of: (a) Sodium chloride (b) Calcium oxide (c) Magnesium hydroxide (d) Aluminium carbonate.", "answer": "(a) NaCl (b) CaO (c) Mg(OH)2 (d) Al2(CO3)3."},
            {"question": "What is a chemical equation? Why must it be balanced?", "answer": "A chemical equation represents a reaction using symbols/formulas. It must be balanced to satisfy the law of conservation of mass — atoms are neither created nor destroyed."},
            {"question": "Balance: C3H8 + O2 → CO2 + H2O", "answer": "C3H8 + 5O2 → 3CO2 + 4H2O. (C: 3=3, H: 8=8, O: 10=10)."},
            {"question": "Name the radicals: (a) SO4²⁻ (b) NO3⁻ (c) NH4⁺ (d) CO3²⁻.", "answer": "(a) Sulphate (b) Nitrate (c) Ammonium (d) Carbonate."},
            {"question": "What is variable valency? Give two examples.", "answer": "Variable valency is when an element shows more than one valency. Examples: Iron (Fe²⁺ ferrous, Fe³⁺ ferric), Copper (Cu⁺ cuprous, Cu²⁺ cupric)."},
            {"question": "Write the symbols for: gold, silver, mercury, lead, iron, copper, potassium, sodium.", "answer": "Au, Ag, Hg, Pb, Fe, Cu, K, Na (all from Latin names)."},
            {"question": "What information does a balanced chemical equation provide?", "answer": "Identities of reactants and products, ratio of molecules, ratio of masses, physical states (with symbols), and reaction conditions."},
            {"question": "Balance: Al + HCl → AlCl3 + H2", "answer": "2Al + 6HCl → 2AlCl3 + 3H2. (Al: 2=2, H: 6=6, Cl: 6=6)."}
        ],
        "key_facts": [
            "Chemical symbols come from English or Latin names of elements.",
            "The valency of a noble gas is zero (they are stable and unreactive).",
            "The criss-cross method is the easiest way to write ionic compound formulas.",
            "A balanced equation never changes subscripts — only coefficients are adjusted.",
            "The law of conservation of mass is the basis for balancing chemical equations.",
            "Transition metals (Fe, Cu, Hg, Pb, Sn) commonly show variable valency.",
            "Ammonium (NH4⁺) is the only common positively charged (cation) radical.",
            "State symbols: (s) solid, (l) liquid, (g) gas, (aq) aqueous solution.",
            "↑ indicates a gas evolved; ↓ indicates a precipitate formed.",
            "Berzelius is credited with introducing the modern system of chemical symbols."
        ],
        "enriched_topics": [
            {
                "topic": "Writing Chemical Formulas — The Criss-Cross Method",
                "sub_topic": "Systematically Deriving Compound Formulas from Valencies",
                "detailed_content": "The criss-cross method is a systematic way to write chemical formulas of ionic compounds. Steps: (1) Write the symbols of the cation (positive ion) and anion (negative ion). (2) Write their valencies as superscripts. (3) Cross the valencies down to become subscripts of the opposite ion. (4) If a polyatomic ion has a subscript >1, enclose it in brackets. (5) Simplify subscripts to the lowest whole-number ratio if they have a common factor. Examples: Na⁺¹ Cl⁻¹ → NaCl. Mg⁺² O⁻² → Mg2O2 → MgO (simplified). Al⁺³ O⁻² → Al2O3. Ca⁺² (OH)⁻¹ → Ca(OH)2. Al⁺³ (SO4)⁻² → Al2(SO4)3. NH4⁺¹ NO3⁻¹ → NH4NO3. For covalent compounds, use the same valency logic (e.g., C⁴⁺ O⁻² → CO2). Practice with the first 20 elements and common radicals to master formula writing.",
                "key_concepts": ["criss-cross method", "valency", "cation", "anion", "ionic formula", "polyatomic ion", "brackets"],
                "formulas": ["Na⁺ + Cl⁻ → NaCl", "Mg²⁺ + O²⁻ → MgO", "Al³⁺ + O²⁻ → Al2O3", "Ca²⁺ + (OH)⁻ → Ca(OH)2"],
                "examples": ["Sodium chloride: NaCl", "Aluminium oxide: Al2O3", "Calcium hydroxide: Ca(OH)2", "Ammonium sulphate: (NH4)2SO4"],
                "experiment": "Write formulas for 20 compounds using the criss-cross method. Check against known formulas. Practice with variable valency metals: Fe²⁺ + O²⁻ → FeO (ferrous oxide); Fe³⁺ + O²⁻ → Fe2O3 (ferric oxide)."
            },
            {
                "topic": "Balancing Chemical Equations",
                "sub_topic": "Applying the Law of Conservation of Mass",
                "detailed_content": "A chemical equation must be balanced so that the number of atoms of each element is equal on both sides — this reflects the law of conservation of mass (Lavoisier, 1789): matter is neither created nor destroyed in a chemical reaction. Steps: (1) Write the unbalanced (skeleton) equation with correct formulas. (2) Count atoms of each element on both sides. (3) Balance the element that appears in the fewest compounds first (often metals, then non-metals, then H, then O). (4) Adjust coefficients (never change subscripts!). (5) Re-count all atoms. (6) Simplify coefficients to lowest whole numbers. Example: Fe + H2O → Fe3O4 + H2. Balance Fe: 3Fe. Balance O: 4H2O. Balance H: 4H2. Result: 3Fe + 4H2O → Fe3O4 + 4H2. Check: Fe 3=3, H 8=8, O 4=4. ✓ Practice with combustion (hydrocarbons), synthesis, and decomposition reactions.",
                "key_concepts": ["balancing", "conservation of mass", "coefficient", "skeleton equation", "atoms", "reactants", "products"],
                "formulas": ["2H2 + O2 → 2H2O", "N2 + 3H2 → 2NH3", "CH4 + 2O2 → CO2 + 2H2O", "2KClO3 → 2KCl + 3O2"],
                "examples": ["Hydrogen combustion: 2H2 + O2 → 2H2O", "Haber process: N2 + 3H2 → 2NH3", "Respiration: C6H12O6 + 6O2 → 6CO2 + 6H2O"],
                "experiment": "Balance 10 equations of increasing difficulty. Start with simple (Mg + O2 → MgO) and progress to complex (C2H6 + O2 → CO2 + H2O). Verify by counting atoms on both sides."
            },
            {
                "topic": "Chemical Symbols and Their Origins",
                "sub_topic": "The History and Logic Behind Element Symbols",
                "detailed_content": "Chemical symbols are one- or two-letter abbreviations for elements, introduced by Jöns Jacob Berzelius in 1813. Most symbols come from the element's English name (H = Hydrogen, O = Oxygen, C = Carbon, N = Nitrogen, S = Sulphur). However, many come from Latin (or Greek) names due to historical usage: Fe = Ferrum (iron), Cu = Cuprum (copper), Au = Aurum (gold), Ag = Argentum (silver), Na = Natrium (sodium), K = Kalium (potassium), Hg = Hydrargyrum (mercury), Pb = Plumbum (lead), Sn = Stannum (tin), W = Wolfram (tungsten), Sb = Stibium (antimony). The first letter is always capital; the second (if any) is small. Symbols are universal — scientists worldwide use them regardless of language. Some elements are named after scientists (Cm = Curium, Es = Einsteinium), places (Ge = Germanium, Am = Americium), or mythological figures (Ti = Titanium, Se = Selenium). Understanding symbols is the foundation of reading chemical formulas and equations.",
                "key_concepts": ["chemical symbol", "Berzelius", "Latin names", "universal notation", "element identity"],
                "formulas": [],
                "examples": ["Fe (iron) from Ferrum", "Au (gold) from Aurum", "Na (sodium) from Natrium", "W (tungsten) from Wolfram"],
                "experiment": "Create a chart of 30 elements with their symbols and the origin of each symbol (English or Latin). Memorise the common Latin-derived symbols as they appear frequently in formulas."
            }
        ]
    },
    {
        "id": 6,
        "title": "Chemical Reactions",
        "definitions": {
            "Chemical reaction": "A process in which one or more substances (reactants) are converted into new substances (products) with different properties. Bonds are broken and formed.",
            "Reactant": "A substance that enters into and is changed by a chemical reaction.",
            "Product": "A new substance formed as a result of a chemical reaction.",
            "Combination (Synthesis) reaction": "A reaction in which two or more substances combine to form a single product (A + B → AB).",
            "Decomposition reaction": "A reaction in which a single compound breaks down into two or more simpler substances (AB → A + B).",
            "Displacement (Single replacement) reaction": "A reaction in which a more reactive element displaces a less reactive element from its compound (A + BC → AC + B).",
            "Double displacement (Double decomposition) reaction": "A reaction in which two compounds exchange ions to form two new compounds (AB + CD → AD + CB).",
            "Neutralisation reaction": "A double displacement reaction between an acid and a base to form salt and water (HCl + NaOH → NaCl + H2O).",
            "Precipitation reaction": "A double displacement reaction that produces an insoluble solid (precipitate).",
            "Redox reaction": "A reaction involving simultaneous oxidation (loss of electrons/addition of oxygen) and reduction (gain of electrons/removal of oxygen).",
            "Oxidation": "Addition of oxygen or removal of hydrogen; loss of electrons. The substance is oxidised.",
            "Reduction": "Removal of oxygen or addition of hydrogen; gain of electrons. The substance is reduced.",
            "Exothermic reaction": "A reaction that releases heat energy to the surroundings (e.g., combustion, respiration).",
            "Endothermic reaction": "A reaction that absorbs heat energy from the surroundings (e.g., photosynthesis, decomposition of limestone).",
            "Catalyst": "A substance that speeds up a reaction without being consumed. It lowers the activation energy.",
            "Reversible reaction": "A reaction that can proceed in both forward and backward directions (A + B ⇌ C + D)."
        },
        "key_concepts": {
            "signs_of_reaction": "Change in colour, evolution of gas (bubbles), formation of precipitate, change in temperature (heat released/absorbed), change in state, emission of light, change in odour.",
            "combination_examples": "2Mg + O2 → 2MgO (magnesium burns). C + O2 → CO2 (carbon burns). 2H2 + O2 → 2H2O (hydrogen burns). CaO + H2O → Ca(OH)2 (quick lime + water). N2 + 3H2 → 2NH3 (Haber process).",
            "decomposition_types": "Thermal (by heat): 2KClO3 → 2KCl + 3O2. Electrolytic (by electricity): 2H2O → 2H2 + O2. Photochemical (by light): 2AgBr → 2Ag + Br2 (photography).",
            "displacement_reactivity": "A more reactive metal displaces a less reactive one from its salt solution. Reactivity series: K > Na > Ca > Mg > Al > Zn > Fe > Pb > H > Cu > Hg > Ag > Au. Example: Fe + CuSO4 → FeSO4 + Cu (iron displaces copper).",
            "double_displacement": "Two ionic compounds exchange ions. AB + CD → AD + CB. Requires formation of a precipitate, gas, or water to proceed. Example: AgNO3 + NaCl → AgCl↓ + NaNO3 (white precipitate).",
            "neutralisation": "Acid + Base → Salt + Water. HCl + NaOH → NaCl + H2O. H2SO4 + 2KOH → K2SO4 + 2H2O. Always exothermic. Used in antacids, soil treatment.",
            "precipitation": "Two soluble salts react to form an insoluble salt (precipitate). Example: Pb(NO3)2 + 2KI → PbI2↓ (yellow) + 2KNO3. AgNO3 + NaCl → AgCl↓ (white) + NaNO3.",
            "redox_concept": "Oxidation and reduction always occur together. Oxidation: loss of e⁻, gain of O, loss of H. Reduction: gain of e⁻, loss of O, gain of H. Mnemonic: OIL RIG (Oxidation Is Loss, Reduction Is Gain of electrons). Example: CuO + H2 → Cu + H2O (CuO reduced, H2 oxidised).",
            "oxidising_reducing_agent": "Oxidising agent: causes oxidation in another substance, itself gets reduced (gains e⁻). Reducing agent: causes reduction, itself gets oxidised (loses e⁻). In CuO + H2 → Cu + H2O: CuO is oxidising agent, H2 is reducing agent.",
            "exothermic_endothermic": "Exothermic: heat released (combustion, neutralisation, respiration, setting of cement). Endothermic: heat absorbed (photosynthesis, decomposition, melting, evaporation, dissolving NH4NO3).",
            "catalyst_examples": "MnO2 speeds up decomposition of KClO3. Iron (Fe) catalyst in Haber process (N2 + 3H2 → 2NH3). Enzymes are biological catalysts (amylase, pepsin). Catalytic converter in cars reduces pollution.",
            "reversible_irreversible": "Reversible: can go both ways (A + B ⇌ C + D), e.g., Haber process, dissociation of NH4Cl. Irreversible: proceeds only forward, e.g., combustion, precipitation, rusting. Most reactions are irreversible."
        },
        "notable_figures": [
            "Antoine Lavoisier (1743-1794) — established conservation of mass, explained combustion and oxidation",
            "Svante Arrhenius (1859-1927) — defined acids and bases (Arrhenius theory), explained neutralisation",
            "Carl Bosch (1874-1940) — developed industrial ammonia synthesis (Haber-Bosch process), Nobel Prize 1931"
        ],
        "important_events": [
            "1774 — Lavoisier explained combustion and oxidation, disproving the phlogiston theory",
            "1884 — Arrhenius proposed his theory of acids and bases",
            "1909 — Haber demonstrated ammonia synthesis; Bosch scaled it industrially (Haber-Bosch process)"
        ],
        "worked_examples": [
            {"topic": "Types of reaction", "question": "Identify the type: 2KClO3 → 2KCl + 3O2", "answer": "Decomposition reaction (a single compound breaks down into two simpler substances, here by heating)."},
            {"topic": "Displacement", "question": "Will zinc displace copper from copper sulphate solution? Why?", "answer": "Yes. Zinc is more reactive than copper (higher in the reactivity series). Zn + CuSO4 → ZnSO4 + Cu. The blue colour of CuSO4 fades as copper is deposited."},
            {"topic": "Redox", "question": "In the reaction CuO + H2 → Cu + H2O, which substance is oxidised and which is reduced?", "answer": "H2 is oxidised (gains oxygen to form H2O). CuO is reduced (loses oxygen to form Cu). CuO is the oxidising agent; H2 is the reducing agent."},
            {"topic": "Neutralisation", "question": "Write the equation for the reaction between hydrochloric acid and sodium hydroxide.", "answer": "HCl + NaOH → NaCl + H2O. This is a neutralisation (double displacement) reaction producing salt (NaCl) and water."}
        ],
        "exercises": [
            {"question": "Define a chemical reaction. List four observations that indicate a reaction has occurred.", "answer": "A chemical reaction converts reactants into products with new properties. Observations: colour change, gas evolution, precipitate formation, temperature change (heat released/absorbed), light emission."},
            {"question": "What is a combination reaction? Give two examples.", "answer": "Two or more substances combine to form one product (A + B → AB). Examples: 2Mg + O2 → 2MgO; C + O2 → CO2."},
            {"question": "What is a decomposition reaction? Name its three types with one example each.", "answer": "A compound breaks down into simpler substances (AB → A + B). Types: Thermal (2KClO3 → 2KCl + 3O2), Electrolytic (2H2O → 2H2 + O2), Photochemical (2AgBr → 2Ag + Br2)."},
            {"question": "What is the reactivity series? Arrange: Fe, Cu, Zn, Mg, Ag in decreasing order of reactivity.", "answer": "Reactivity series ranks metals by their reactivity. Order: Mg > Zn > Fe > Cu > Ag."},
            {"question": "Explain displacement reaction with an example. Why does it occur?", "answer": "A more reactive element displaces a less reactive one from its compound. Example: Fe + CuSO4 → FeSO4 + Cu. It occurs because iron is more reactive than copper."},
            {"question": "What is a neutralisation reaction? Write one example.", "answer": "Acid + Base → Salt + Water. Example: HCl + NaOH → NaCl + H2O. It is a double displacement reaction and is exothermic."},
            {"question": "Define oxidation and reduction. What is a redox reaction?", "answer": "Oxidation: gain of oxygen/loss of hydrogen/loss of electrons. Reduction: loss of oxygen/gain of hydrogen/gain of electrons. A redox reaction has both occurring simultaneously."},
            {"question": "In Zn + CuSO4 → ZnSO4 + Cu, which is oxidised and which is reduced?", "answer": "Zn is oxidised (loses 2 electrons: Zn → Zn²⁺ + 2e⁻). Cu²⁺ is reduced (gains 2 electrons: Cu²⁺ + 2e⁻ → Cu)."},
            {"question": "What is a catalyst? Give one example of its use.", "answer": "A catalyst speeds up a reaction without being consumed. Example: MnO2 catalyses the decomposition of KClO3; iron catalyses ammonia synthesis (Haber process)."},
            {"question": "Differentiate between exothermic and endothermic reactions with examples.", "answer": "Exothermic: releases heat (combustion, neutralisation, respiration). Endothermic: absorbs heat (photosynthesis, decomposition of limestone, melting of ice)."}
        ],
        "key_facts": [
            "In every chemical reaction, atoms are rearranged but not created or destroyed (conservation of mass).",
            "The reactivity series determines which metals can displace others from their compounds.",
            "Oxidation and reduction always occur together — never alone (redox).",
            "A catalyst speeds up a reaction by lowering the activation energy without being consumed.",
            "Neutralisation reactions are always exothermic (release heat).",
            "Photosynthesis is the most important endothermic reaction on Earth (converts solar energy to chemical energy).",
            "Rusting, combustion, and respiration are all oxidation reactions.",
            "Precipitation reactions produce an insoluble solid (precipitate) that settles out of solution.",
            "The Haber-Bosch process (N2 + 3H2 → 2NH3) feeds billions by producing fertiliser ammonia.",
            "Enzymes are biological catalysts that speed up reactions in living organisms."
        ],
        "enriched_topics": [
            {
                "topic": "The Reactivity Series and Displacement Reactions",
                "sub_topic": "Predicting Which Metals Displace Others",
                "detailed_content": "The reactivity series is a list of metals arranged in order of decreasing reactivity. It predicts whether a displacement reaction will occur: a more reactive metal displaces a less reactive metal from its salt solution. Series (most to least reactive): Potassium (K) > Sodium (Na) > Calcium (Ca) > Magnesium (Mg) > Aluminium (Al) > Zinc (Zn) > Iron (Fe) > Lead (Pb) > Hydrogen (H) > Copper (Cu) > Mercury (Hg) > Silver (Ag) > Gold (Au). Metals above hydrogen react with dilute acids to release H2; those below do not. Examples: Zn + CuSO4 → ZnSO4 + Cu (zinc displaces copper — blue solution fades). Fe + CuSO4 → FeSO4 + Cu (iron displaces copper — green solution). Cu + AgNO3 → Cu(NO3)2 + 2Ag (copper displaces silver — silver crystals form). Cu + ZnSO4 → No reaction (copper is less reactive than zinc). Applications: extraction of metals, corrosion protection (sacrificial anodes), predicting reaction feasibility.",
                "key_concepts": ["reactivity series", "displacement", "metal reactivity", "salt solution", "hydrogen", "prediction"],
                "formulas": ["K > Na > Ca > Mg > Al > Zn > Fe > Pb > H > Cu > Hg > Ag > Au", "Zn + CuSO4 → ZnSO4 + Cu"],
                "examples": ["Zn displaces Cu from CuSO4 (blue → colourless/green)", "Fe displaces Cu from CuSO4 (blue → green)", "Cu cannot displace Zn from ZnSO4 (no reaction)"],
                "experiment": "Place an iron nail in copper sulphate solution. After 30 minutes, the nail is coated with reddish-brown copper, and the blue solution turns green (FeSO4). This proves iron is more reactive than copper."
            },
            {
                "topic": "Oxidation-Reduction (Redox) Reactions",
                "sub_topic": "Electron Transfer in Chemical Reactions",
                "detailed_content": "Redox reactions involve the simultaneous transfer of electrons between substances. Oxidation: loss of electrons (or gain of oxygen, loss of hydrogen). Reduction: gain of electrons (or loss of oxygen, gain of hydrogen). They always occur together — when one substance is oxidised, another is reduced. Mnemonic: OIL RIG (Oxidation Is Loss, Reduction Is Gain of electrons) or LEO the lion says GER (Lose Electrons = Oxidation, Gain Electrons = Reduction). Oxidising agent: the substance that causes oxidation (itself gets reduced, gains electrons). Reducing agent: causes reduction (itself gets oxidised, loses electrons). Examples: (1) 2Mg + O2 → 2MgO (Mg oxidised, O2 reduced). (2) CuO + H2 → Cu + H2O (CuO reduced to Cu, H2 oxidised to H2O). (3) Zn + Cu²⁺ → Zn²⁺ + Cu (Zn loses 2e⁻, Cu²⁺ gains 2e⁻). Redox reactions are fundamental: combustion, respiration, photosynthesis, rusting, batteries, electroplating, and metabolism all involve redox.",
                "key_concepts": ["redox", "oxidation", "reduction", "electron transfer", "oxidising agent", "reducing agent", "OIL RIG"],
                "formulas": ["Oxidation: X → X⁺ + e⁻ (loss of e⁻)", "Reduction: Y⁺ + e⁻ → Y (gain of e⁻)", "Zn + CuO → ZnO + Cu (redox)"],
                "examples": ["Rusting: Fe is oxidised (4Fe + 3O2 → 2Fe2O3)", "Respiration: glucose is oxidised, O2 is reduced", "Battery: chemical redox produces electricity"],
                "experiment": "Pass hydrogen gas over heated copper(II) oxide. Black CuO turns reddish-brown (Cu) as it is reduced; water droplets form (H2 oxidised). CuO + H2 → Cu + H2O. Demonstrates simultaneous oxidation and reduction."
            },
            {
                "topic": "Types of Chemical Reactions — A Complete Guide",
                "sub_topic": "Classifying Reactions by Their Patterns",
                "detailed_content": "Chemical reactions are classified into five main types based on the pattern of reactants and products. (1) Combination (Synthesis): A + B → AB. Two or more substances form one product. Examples: 2Mg + O2 → 2MgO, C + O2 → CO2, CaO + H2O → Ca(OH)2. (2) Decomposition: AB → A + B. One compound breaks into simpler substances. Types: thermal (heat), electrolytic (electricity), photochemical (light). Examples: 2KClO3 → 2KCl + 3O2, 2H2O → 2H2 + O2. (3) Displacement: A + BC → AC + B. A more reactive element displaces a less reactive one. Example: Fe + CuSO4 → FeSO4 + Cu. (4) Double Displacement: AB + CD → AD + CB. Ions exchange. Includes neutralisation (acid+base→salt+water) and precipitation (forms insoluble solid). Example: AgNO3 + NaCl → AgCl↓ + NaNO3. (5) Redox: simultaneous oxidation and reduction. Example: CuO + H2 → Cu + H2O. Many reactions fit multiple categories (e.g., combustion is both combination and redox).",
                "key_concepts": ["combination", "decomposition", "displacement", "double displacement", "redox", "neutralisation", "precipitation"],
                "formulas": ["Combination: A + B → AB", "Decomposition: AB → A + B", "Displacement: A + BC → AC + B", "Double: AB + CD → AD + CB"],
                "examples": ["Combination: 2H2 + O2 → 2H2O", "Decomposition: 2KClO3 → 2KCl + 3O2", "Displacement: Zn + CuSO4 → ZnSO4 + Cu", "Double: HCl + NaOH → NaCl + H2O"],
                "experiment": "Perform one example of each type: (1) Burn Mg ribbon (combination). (2) Heat KClO3 with MnO2 (decomposition). (3) Dip iron nail in CuSO4 (displacement). (4) Mix AgNO3 + NaCl (double displacement/precipitation). Observe and classify each."
            }
        ]
    }
,
    {
        "id": 7,
        "title": "Hydrogen",
        "definitions": {
            "Hydrogen": "The lightest and most abundant element in the universe. A colourless, odourless, tasteless, highly flammable gas (H2). Atomic number 1.",
            "Electrolysis": "The decomposition of a substance (usually an electrolyte solution) by passing an electric current through it.",
            "Electrolyte": "A substance that conducts electricity when dissolved in water (or molten) due to the movement of ions (e.g., dilute H2SO4, NaOH).",
            "Electrode": "A conductor through which electric current enters or leaves an electrolyte. Anode (positive), Cathode (negative).",
            "Bosch Process": "An industrial method for producing hydrogen by reacting steam with hot coke (carbon) at high temperature.",
            "Oxidation": "Addition of oxygen or removal of hydrogen; loss of electrons. (See Chapter 6.)",
            "Reduction": "Removal of oxygen or addition of hydrogen; gain of electrons. (See Chapter 6.)",
            "Redox reaction": "A reaction involving simultaneous oxidation and reduction.",
            "Amphoteric": "A substance that can act as both an acid and a base (e.g., water, aluminium oxide).",
            "Synthesis gas (Syngas)": "A mixture of carbon monoxide (CO) and hydrogen (H2) used as a fuel and feedstock.",
            "Water gas": "A mixture of CO and H2 produced by passing steam over red-hot coke.",
            "Universal solvent": "Water's ability to dissolve many substances (see Chapter 8).",
            "Knocky sound test": "A test for hydrogen — a burning splint near hydrogen produces a characteristic 'pop' or 'knocky' sound.",
            "Deuterium": "A heavy isotope of hydrogen (²H or D) with one proton and one neutron. Found in 'heavy water' (D2O).",
            "Hydride": "A binary compound of hydrogen with a less electronegative element (e.g., NaH, CaH2)."
        },
        "key_concepts": {
            "occurrence": "Hydrogen is the most abundant element in the universe (stars, sun). On Earth, it occurs combined in water (H2O), organic compounds (hydrocarbons, carbohydrates), and acids. Free hydrogen is rare in the atmosphere (<1 ppm).",
            "lab_preparation": "Zinc + dilute sulphuric acid: Zn + H2SO4 → ZnSO4 + H2↑. Collected by downward displacement of water (hydrogen is insoluble in water and lighter than air). Granulated zinc + dilute H2SO4 or HCl.",
            "industrial_preparation_bosch": "Steam over red-hot coke (1000°C): C + H2O → CO + H2 (water gas/syngas). Then CO + H2O → CO2 + H2 (with catalyst, CO removed). Hydrogen purified by dissolving CO2 in water under pressure.",
            "electrolysis_water": "Acidified water (add few drops H2SO4) electrolysed: 2H2O → 2H2↑ + O2↑. H2 at cathode (2× volume), O2 at anode (1× volume). Ratio 2:1 by volume.",
            "physical_properties": "Colourless, odourless, tasteless gas. Lightest gas (density 0.0899 g/L, ~14.5× lighter than air). Slightly soluble in water. Boiling point -252.9°C, melting point -259.2°C. Neutral to litmus.",
            "chemical_properties": "Highly combustible (burns with pale blue flame: 2H2 + O2 → 2H2O). Reducing agent (removes oxygen from metal oxides: CuO + H2 → Cu + H2O). Combines with non-metals (N2 → NH3, Cl2 → 2HCl, O2 → H2O). Forms hydrides with active metals (2Na + H2 → 2NaH).",
            "burning_test": "Hydrogen burns with a pale blue flame. The 'pop' test: a burning splint held at the mouth of a test tube of hydrogen produces a characteristic squeaky 'pop' sound (small explosion with air). Confirms hydrogen.",
            "reducing_action": "Hydrogen reduces metal oxides to metals: CuO + H2 → Cu + H2O (black to reddish-brown), PbO + H2 → Pb + H2O, Fe2O3 + 3H2 → 2Fe + 3H2O. Used in metallurgy.",
            "uses": "Fuel (rocket fuel, fuel cells, welding torches — oxy-hydrogen flame ~2800°C), manufacture of ammonia (Haber process: N2 + 3H2 → 2NH3), manufacture of HCl, hydrogenation of vegetable oils (vanaspati ghee), reducing agent in metallurgy, filling weather balloons (lighter than air).",
            "hydrogenation": "Adding hydrogen to unsaturated vegetable oils (with Ni catalyst, 150-200°C) to make saturated fats (vanaspati ghee/margarine). Converts liquid oil to solid fat.",
            "atomic_vs_molecular": "Hydrogen exists as diatomic molecules (H2) in nature. Atomic hydrogen (H) is highly reactive and short-lived, formed at high temperatures or electric discharge.",
            "heavy_water": "D2O (deuterium oxide) — 'heavy water' used as a moderator in nuclear reactors. Deuterium (²H) has 1 proton + 1 neutron. Heavy water is ~10% denser than ordinary water."
        },
        "notable_figures": [
            "Henry Cavendish (1731-1810) — discovered hydrogen as a distinct gas (1766), called it 'inflammable air'",
            "Antoine Lavoisier (1743-1794) — named hydrogen ('water-former') after showing it produces water on burning",
            "Carl Bosch (1874-1940) — developed the industrial Bosch process and Haber-Bosch ammonia synthesis (Nobel Prize 1931)"
        ],
        "important_events": [
            "1766 — Cavendish identified hydrogen as a distinct element",
            "1783 — Lavoisier named it 'hydrogen' (Greek: hydro = water, genes = forming)",
            "1898 — Deuterium (heavy hydrogen) discovered by Harold Urey (1931)"
        ],
        "worked_examples": [
            {"topic": "Lab preparation", "question": "Write the equation for the laboratory preparation of hydrogen. How is it collected?", "answer": "Zn + H2SO4 (dil) → ZnSO4 + H2↑. Collected by downward displacement of water (hydrogen is insoluble in water and lighter than air)."},
            {"topic": "Burning test", "question": "How do you test for hydrogen gas? What is observed?", "answer": "Bring a burning splint near the mouth of a test tube containing hydrogen. A characteristic 'pop' or 'knocky' sound is heard (small explosion as H2 burns in air)."},
            {"topic": "Reducing action", "question": "What happens when hydrogen is passed over heated copper(II) oxide? Write the equation.", "answer": "Black CuO is reduced to reddish-brown copper metal; water forms. CuO + H2 → Cu + H2O. Hydrogen acts as a reducing agent."},
            {"topic": "Electrolysis", "question": "In the electrolysis of acidified water, what is formed at the cathode and anode? What is the volume ratio?", "answer": "Hydrogen at the cathode, oxygen at the anode. Volume ratio H2:O2 = 2:1 (twice as much hydrogen as oxygen)."}
        ],
        "exercises": [
            {"question": "Describe the laboratory method of preparing hydrogen. Write the equation.", "answer": "Granulated zinc reacts with dilute sulphuric acid: Zn + H2SO4 → ZnSO4 + H2↑. Gas is collected by downward displacement of water."},
            {"question": "How is hydrogen collected and why?", "answer": "By downward displacement of water because hydrogen is insoluble in water and lighter than air (cannot be collected by upward delivery of air)."},
            {"question": "Write the equation for the Bosch process.", "answer": "C + H2O (steam) → CO + H2 (at 1000°C over red-hot coke). CO + H2O → CO2 + H2 (with catalyst)."},
            {"question": "What happens when hydrogen burns in air? Write the equation.", "answer": "Hydrogen burns with a pale blue flame, forming water: 2H2 + O2 → 2H2O. It is highly combustible."},
            {"question": "How does hydrogen act as a reducing agent? Give one example.", "answer": "Hydrogen removes oxygen from metal oxides. Example: CuO + H2 → Cu + H2O (black CuO reduced to reddish-brown Cu)."},
            {"question": "Describe the 'pop' test for hydrogen.", "answer": "A burning splint held at the mouth of a hydrogen-filled test tube produces a characteristic squeaky 'pop' sound due to the rapid combustion of hydrogen with air."},
            {"question": "What is electrolysis of water? What is the product ratio?", "answer": "Passing electric current through acidified water decomposes it: 2H2O → 2H2 + O2. Hydrogen and oxygen are produced in a 2:1 volume ratio."},
            {"question": "Name three uses of hydrogen.", "answer": "Fuel (rockets, fuel cells), manufacture of ammonia (Haber process), hydrogenation of vegetable oils (vanaspati ghee), filling balloons."},
            {"question": "What is hydrogenation? Give one application.", "answer": "Adding hydrogen to unsaturated vegetable oils (with Ni catalyst) to convert them into saturated solid fats. Application: making vanaspati ghee/margarine from vegetable oil."},
            {"question": "What is heavy water? State one use.", "answer": "Heavy water is D2O (deuterium oxide). It is used as a moderator in nuclear reactors to slow down neutrons."}
        ],
        "key_facts": [
            "Hydrogen is the lightest gas — about 14.5 times lighter than air.",
            "Hydrogen is the most abundant element in the universe (makes up ~75% of elemental mass).",
            "Pure hydrogen burns with a pale blue, almost invisible flame.",
            "The 'pop' sound confirms hydrogen — it is a small explosion with air.",
            "Hydrogen was named by Lavoisier from Greek 'hydro' (water) + 'genes' (forming).",
            "Hydrogen is used as rocket fuel because it releases huge energy on combustion.",
            "The oxy-hydrogen flame reaches ~2800°C, used for welding and cutting metals.",
            "Deuterium (heavy hydrogen) has a neutron; tritium is radioactive.",
            "Hydrogen fuel cells produce electricity with water as the only by-product (clean energy).",
            "Hydrogen is stored under high pressure in cylinders for industrial use."
        ],
        "enriched_topics": [
            {
                "topic": "Laboratory and Industrial Preparation of Hydrogen",
                "sub_topic": "Methods of Producing Hydrogen Gas",
                "detailed_content": "Laboratory method: Granulated zinc reacts with dilute sulphuric acid (or HCl) in a Woulfe's bottle: Zn + H2SO4 (dil) → ZnSO4 + H2↑. The gas is purified by passing through (1) Pb(NO3)2 solution (removes H2S, AsH3), (2) NaOH solution (removes CO2, SO2, acid fumes), (3) anhydrous CaCl2 (drying agent). Collected by downward displacement of water (H2 is insoluble and lighter than air). Copper cannot be used (it is below H in reactivity series, does not react with dilute acids). Industrial methods: (1) Bosch process — steam over red-hot coke (C + H2O → CO + H2), then water-gas shift (CO + H2O → CO2 + H2). (2) Electrolysis of acidified water (2H2O → 2H2 + O2) — pure but expensive. (3) From natural gas (CH4 + H2O → CO + 3H2, steam reforming).",
                "key_concepts": ["lab preparation", "Bosch process", "electrolysis", "downward displacement", "purification", "drying agent"],
                "formulas": ["Zn + H2SO4 → ZnSO4 + H2↑", "C + H2O → CO + H2", "2H2O → 2H2 + O2"],
                "examples": ["Zn + dil H2SO4 → H2 (lab)", "Steam over coke → water gas (industrial)", "Electrolysis of acidified water → pure H2"],
                "experiment": "Set up a Woulfe's bottle with zinc and dilute H2SO4. Collect H2 over water. Test with a burning splint — 'pop' sound confirms hydrogen. Purify by passing through NaOH and CaCl2."
            },
            {
                "topic": "Hydrogen as a Fuel and Reducing Agent",
                "sub_topic": "Energy and Metallurgical Applications",
                "detailed_content": "Hydrogen is an excellent fuel because it releases large amounts of energy on combustion (142 kJ/g, ~3× more than petrol) and produces only water (no pollution, no CO2). Uses: (1) Rocket fuel (liquid H2 with liquid O2 — Space Shuttle main engines). (2) Fuel cells — electrochemical cells that convert H2 + O2 → H2O directly into electricity (used in spacecraft, cars). (3) Oxy-hydrogen flame (~2800°C) for welding and cutting metals. (4) Hydrogen torch. As a reducing agent, hydrogen removes oxygen from metal oxides at high temperatures: CuO + H2 → Cu + H2O, Fe2O3 + 3H2 → 2Fe + 3H2O, PbO + H2 → Pb + H2O. This is used in metallurgy to extract pure metals. Hydrogenation of oils: unsaturated vegetable oils + H2 (Ni catalyst, 150-200°C) → saturated fats (vanaspati ghee). Challenges: hydrogen is difficult to store (needs high pressure or liquefaction at -253°C) and is highly flammable (explosive with air 4-75% range).",
                "key_concepts": ["fuel", "combustion", "fuel cell", "reducing agent", "metallurgy", "hydrogenation", "clean energy"],
                "formulas": ["2H2 + O2 → 2H2O + energy", "CuO + H2 → Cu + H2O", "Oil + H2 → Vanaspati (Ni catalyst)"],
                "examples": ["Rocket fuel: liquid H2 + liquid O2", "Fuel cell: H2 + O2 → electricity + H2O", "Hydrogenation: vegetable oil → vanaspati ghee"],
                "experiment": "Pass H2 over heated CuO in a hard glass tube. Observe black CuO turn reddish-brown (Cu) and water droplets form. Demonstrates hydrogen as a reducing agent."
            },
            {
                "topic": "Isotopes of Hydrogen and Heavy Water",
                "sub_topic": "Three Forms of the Simplest Element",
                "detailed_content": "Hydrogen has three isotopes: (1) Protium (¹H or H) — 1 proton, 0 neutrons. Most abundant (99.985%). Mass = 1 amu. (2) Deuterium (²H or D) — 1 proton, 1 neutron. Mass = 2 amu. Occurs in 'heavy water' (D2O, ~0.015% of natural water). Stable. (3) Tritium (³H or T) — 1 proton, 2 neutrons. Mass = 3 amu. Radioactive (beta emitter, half-life 12.3 years). Trace amounts in atmosphere. Chemical properties are identical (same electron configuration); physical properties differ (mass, density, boiling point). Heavy water (D2O) is ~10.6% denser than H2O, boiling point 101.4°C. Uses of heavy water: moderator in nuclear reactors (slows neutrons without absorbing them), tracer in chemistry/biology (study reaction mechanisms). Tritium uses: self-luminous exit signs, watches, nuclear weapons, tracer studies. Deuterium used in NMR spectroscopy (deuterated solvents).",
                "key_concepts": ["isotopes", "protium", "deuterium", "tritium", "heavy water", "radioactive", "moderator"],
                "formulas": ["¹H (0 n), ²H/D (1 n), ³H/T (2 n)", "D2O = heavy water"],
                "examples": ["Protium: ordinary hydrogen", "Deuterium: heavy water D2O (nuclear moderator)", "Tritium: radioactive, used in exit signs"],
                "experiment": "Compare densities: ice made from heavy water (D2O) sinks in ordinary water (H2O) because D2O is denser. This demonstrates the mass difference between isotopes."
            }
        ]
    },
    {
        "id": 8,
        "title": "Water",
        "definitions": {
            "Water": "A colourless, odourless, tasteless liquid compound of hydrogen and oxygen (H2O). Essential for all life. Universal solvent.",
            "Potable water": "Water that is safe for drinking — clean, free from harmful microbes and dissolved impurities.",
            "Universal solvent": "Water's ability to dissolve a wide range of substances (solids, liquids, gases) due to its polar nature.",
            "Solvent": "The substance (usually liquid) in which a solute is dissolved (water is the most common solvent).",
            "Solute": "The substance that is dissolved in a solvent to form a solution.",
            "Solution": "A homogeneous mixture of a solute dissolved in a solvent.",
            "Solubility": "The maximum amount of a solute that can dissolve in a given amount of solvent at a specific temperature (usually g/100g water).",
            "Saturated solution": "A solution that cannot dissolve any more solute at a given temperature.",
            "Unsaturated solution": "A solution that can still dissolve more solute at a given temperature.",
            "Crystallisation": "The process of obtaining pure crystals of a solid from its saturated solution by cooling or evaporation.",
            "Water of crystallisation": "The fixed number of water molecules present in one formula unit of a crystalline salt (e.g., CuSO4·5H2O has 5 water molecules).",
            "Hydrated salt": "A salt containing water of crystallisation (e.g., blue vitriol CuSO4·5H2O, washing soda Na2CO3·10H2O).",
            "Anhydrous salt": "A salt without water of crystallisation (e.g., white CuSO4 after heating blue vitriol).",
            "Efflorescence": "The loss of water of crystallisation to the atmosphere, causing a hydrated salt to become powdery (e.g., washing soda crystals).",
            "Deliquescence": "Absorption of moisture from air to such an extent that a substance dissolves in it and forms a solution (e.g., NaOH, CaCl2).",
            "Hygroscopic": "Absorbing moisture from air without dissolving (e.g., concentrated H2SO4, quicklime CaO). Used as drying agents."
        },
        "key_concepts": {
            "occurrence": "Water covers ~71% of Earth's surface (oceans, seas, rivers, lakes, glaciers, groundwater, atmospheric vapour). Most abundant compound on Earth. Seawater is ~3.5% dissolved salts (mainly NaCl).",
            "composition": "Water is H2O — 2 hydrogen atoms + 1 oxygen atom per molecule. By mass: H:O = 1:8 (11.2% H, 88.8% O). By volume (from electrolysis): H2:O2 = 2:1. Fixed composition (law of definite proportions).",
            "preparation_synthesis": "2H2 + O2 → 2H2O (burning hydrogen in oxygen). Confirms composition. Also: H2 + CuO → Cu + H2O (hydrogen reduces copper oxide, water formed).",
            "physical_properties": "Colourless, odourless, tasteless liquid. Boiling point 100°C, melting point 0°C (at 1 atm). Maximum density at 4°C (1 g/cm³). Specific heat capacity high (4.18 J/g°C). Neutral (pH 7). Good solvent.",
            "anomalous_expansion": "Water expands on freezing (unlike most substances). Density increases from 0°C to 4°C, then decreases. Ice (0.92 g/cm³) is less dense than water → ice floats. This protects aquatic life in winter (ice forms on top, water below stays at 4°C).",
            "universal_solvent": "Water dissolves more substances than any other liquid due to its polar molecules (partial + and - charges). Dissolves ionic compounds (salt), polar covalent (sugar), and some gases (O2, CO2). Does not dissolve non-polar substances (oil, grease).",
            "solubility_factors": "Temperature: solubility of solids usually increases with temperature (KNO3); gases decrease with temperature (warm soda goes flat). Pressure: gas solubility increases with pressure (Henry's law — carbonated drinks). Nature of solute/solvent (like dissolves like).",
            "saturated_unsaturated": "Unsaturated: more solute can dissolve. Saturated: maximum solute dissolved at that temperature (equilibrium). Supersaturated: more than saturated (unstable, formed by careful cooling). Crystallisation occurs when a hot saturated solution cools.",
            "water_of_crystallisation": "Many salts crystallise with fixed water molecules: CuSO4·5H2O (blue vitriol, 5 water), Na2CO3·10H2O (washing soda, 10 water), FeSO4·7H2O (green vitriol, 7 water), CaSO4·2H2O (gypsum, 2 water). Heating removes water → anhydrous salt (white CuSO4). Reversible: add water → blue again.",
            "efflorescent_deliquescent": "Efflorescent: lose water to air (washing soda Na2CO3·10H2O → powder). Deliquescent: absorb water from air and dissolve (NaOH, CaCl2, MgCl2). Hygroscopic: absorb water but don't dissolve (conc. H2SO4, CaO, silica gel). Used as drying agents.",
            "potable_water_purification": "Steps: (1) Sedimentation (heavy particles settle). (2) Loading/Coagulation (alum added, fine particles clump). (3) Filtration (through sand/gravel). (4) Chlorination/Disinfection (Cl2, bleaching powder, ozone, UV — kills microbes). (5) Storage in clean tanks. Fluoridation prevents tooth decay; over-fluoride causes mottling.",
            "hard_soft_water": "Soft water: lathers easily with soap (rain water, distilled). Hard water: does not lather (contains Ca²⁺, Mg²⁺ salts). Temporary hardness: Ca(HCO3)2, Mg(HCO3)2 — removed by boiling. Permanent hardness: CaSO4, MgSO4, CaCl2 — removed by washing soda (Na2CO3) or ion-exchange.",
            "dissolved_gases": "Oxygen and CO2 dissolve in water, essential for aquatic life (fish breathe dissolved O2). CO2 makes water slightly acidic (carbonic acid). Cold water holds more dissolved gas than warm.",
            "pollution": "Water pollution from sewage, industrial waste, pesticides, fertilisers, oil spills, thermal pollution. Causes: waterborne diseases (cholera, typhoid), eutrophication (algae bloom), death of aquatic life. Prevention: treat sewage, regulate industrial discharge, reduce pesticides."
        },
        "notable_figures": [
            "Henry Cavendish (1731-1810) — showed water is a compound (H2 + O2 → H2O), not an element",
            "Antoine Lavoisier (1743-1794) — named water and confirmed its composition",
            "Joseph Priestley (1733-1804) — discovered that burning hydrogen in air produces water"
        ],
        "important_events": [
            "1781 — Cavendish synthesised water by burning hydrogen in oxygen",
            "1783 — Lavoisier recognised water as a compound and named it",
            "1800 — Nicholson and Carlisle electrolysed water, confirming H:O = 2:1 by volume"
        ],
        "worked_examples": [
            {"topic": "Composition", "question": "What is the ratio of hydrogen to oxygen in water by mass and by volume?", "answer": "By mass: H:O = 1:8 (11.2% H, 88.8% O). By volume (from electrolysis): H2:O2 = 2:1."},
            {"topic": "Water of crystallisation", "question": "What happens when blue copper sulphate crystals are heated? Write the equation.", "answer": "Blue CuSO4·5H2O loses water of crystallisation and turns into white anhydrous CuSO4. CuSO4·5H2O → CuSO4 + 5H2O. Adding water reverses it (white → blue)."},
            {"topic": "Hard water", "question": "Why does hard water not lather with soap? How is temporary hardness removed?", "answer": "Hard water contains Ca²⁺/Mg²⁺ ions that react with soap to form insoluble scum (calcium stearate) instead of lather. Temporary hardness (bicarbonates) is removed by boiling: Ca(HCO3)2 → CaCO3↓ + H2O + CO2."},
            {"topic": "Anomalous expansion", "question": "Why does ice float on water? Why is this important for aquatic life?", "answer": "Ice is less dense (0.92 g/cm³) than water (1 g/cm³) because water expands on freezing. Ice floats, insulating the water below, which stays at 4°C — allowing fish and aquatic organisms to survive winter."}
        ],
        "exercises": [
            {"question": "Describe an experiment to show that water is a compound of hydrogen and oxygen.", "answer": "Electrolyse acidified water: 2H2O → 2H2 + O2. Hydrogen collects at the cathode (2 volumes), oxygen at the anode (1 volume). Ratio 2:1 by volume confirms H2O composition."},
            {"question": "What is the anomalous expansion of water? State its significance.", "answer": "Water expands on freezing (density decreases from 4°C to 0°C). Ice floats on water. Significance: ice forms on top of lakes, insulating water below (stays at 4°C), protecting aquatic life in winter."},
            {"question": "Why is water called the universal solvent?", "answer": "Water dissolves more substances (ionic, polar covalent, some gases) than any other liquid due to its polar molecules. It forms solutions with a wide range of solutes."},
            {"question": "What is water of crystallisation? Give two examples of hydrated salts.", "answer": "The fixed number of water molecules in a crystalline salt. Examples: CuSO4·5H2O (blue vitriol, 5 water), Na2CO3·10H2O (washing soda, 10 water), FeSO4·7H2O (green vitriol, 7 water)."},
            {"question": "Differentiate between efflorescence, deliquescence, and hygroscopy.", "answer": "Efflorescence: loses water to air (washing soda → powder). Deliquescence: absorbs water and dissolves (NaOH, CaCl2). Hygroscopic: absorbs water but doesn't dissolve (conc. H2SO4, CaO)."},
            {"question": "What is the difference between temporary and permanent hardness of water? How is each removed?", "answer": "Temporary: Ca/Mg bicarbonates, removed by boiling (Ca(HCO3)2 → CaCO3↓ + CO2 + H2O). Permanent: Ca/Mg sulphates/chlorides, removed by washing soda (Na2CO3) or ion-exchange resins."},
            {"question": "Describe the steps involved in purifying town water supply.", "answer": "Sedimentation (heavy particles settle), Loading with alum (fine particles clump), Filtration (sand/gravel beds), Chlorination (kills microbes), Storage in clean tanks. Optional: fluoridation, aeration."},
            {"question": "Why does a soda water bottle fizz when opened?", "answer": "CO2 is dissolved under high pressure. When opened, pressure drops, gas solubility decreases, and CO2 escapes as bubbles (fizz). Demonstrates that gas solubility decreases with decreasing pressure."},
            {"question": "What causes water pollution? State two effects.", "answer": "Causes: sewage, industrial waste, pesticides, fertilisers, oil spills. Effects: waterborne diseases (cholera, typhoid), eutrophication (algae bloom depletes O2), death of aquatic life."},
            {"question": "How would you test for the presence of water?", "answer": "Add the liquid to white anhydrous copper sulphate. If it turns blue, water is present (CuSO4 + 5H2O → CuSO4·5H2O). Or use cobalt chloride paper (blue → pink)."}
        ],
        "key_facts": [
            "Water covers about 71% of Earth's surface but only ~2.5% is fresh water.",
            "Water has the highest specific heat capacity of common substances — it moderates climate.",
            "Water is most dense at 4°C (1 g/cm³), not at its freezing point.",
            "Ice is less dense than water — that is why icebergs float.",
            "Seawater contains about 35 g of dissolved salts per litre (mainly NaCl).",
            "The human body is about 60-70% water by mass.",
            "Hard water wastes soap and forms scale (fur) in boilers and pipes.",
            "Chlorination kills disease-causing microbes in drinking water.",
            "Supersaturated solutions are unstable — adding a seed crystal causes rapid crystallisation.",
            "Anhydrous CuSO4 (white) is used as a test for water (turns blue)."
        ],
        "enriched_topics": [
            {
                "topic": "The Anomalous Expansion of Water",
                "sub_topic": "Why Water Behaves Unusually on Freezing",
                "detailed_content": "Most substances contract (become denser) when they solidify. Water is unusual: it expands on freezing. As water cools from room temperature, it contracts and becomes denser until 4°C (maximum density = 1 g/cm³). Below 4°C, it begins to expand again. At 0°C, it freezes into ice, which is ~9% less dense (0.92 g/cm³) than liquid water. This is due to the open, hexagonal crystal structure of ice (hydrogen bonding holds molecules farther apart). Consequences: (1) Ice floats on water — lakes freeze from the top down. (2) The water below ice stays at 4°C (densest), allowing fish and aquatic life to survive winter. (3) Water pipes burst when frozen (expansion). (4) Weathering of rocks (water seeps into cracks, freezes, expands, breaks rocks). This anomaly is crucial for life on Earth — without it, lakes would freeze from the bottom up, killing aquatic ecosystems.",
                "key_concepts": ["anomalous expansion", "density", "4°C maximum", "ice floats", "hydrogen bonding", "aquatic life", "crystal structure"],
                "formulas": ["Density at 4°C = 1.000 g/cm³ (max)", "Density of ice at 0°C = 0.92 g/cm³"],
                "examples": ["Ice floats on water (density 0.92 < 1.0)", "Lakes freeze top-down, fish survive below", "Water pipes burst in winter (expansion)"],
                "experiment": "Fill a glass bottle completely with water, seal it, and place in a freezer. Next day, the bottle cracks/bulges — water expanded on freezing. This demonstrates the anomalous expansion."
            },
            {
                "topic": "Hard and Soft Water — Causes and Treatment",
                "sub_topic": "Understanding Water Hardness and Its Removal",
                "detailed_content": "Soft water lathers easily with soap (rain water, distilled water, river water). Hard water does not lather — it forms a white insoluble scum (calcium/magnesium stearate) and wastes soap. Hardness is caused by dissolved Ca²⁺ and Mg²⁺ salts. Two types: (1) Temporary hardness — caused by calcium/magnesium bicarbonates [Ca(HCO3)2, Mg(HCO3)2]. Removed by boiling: Ca(HCO3)2 → CaCO3↓ (scale) + H2O + CO2. Also removed by adding washing soda (Na2CO3) or lime (Clark's process). (2) Permanent hardness — caused by calcium/magnesium sulphates/chlorides [CaSO4, MgSO4, CaCl2]. Not removed by boiling. Removed by: washing soda (Na2CO3 → CaCO3↓), ion-exchange resins (zeolite/permutit — Na⁺ exchanges for Ca²⁺/Mg²⁺), or distillation. Benefits of hard water: provides essential Ca/Mg ions, better taste, reduces lead/copper leaching from pipes. Drawbacks: wastes soap, forms scale in boilers (reduces efficiency, dangerous), bad for laundry, skin/hair dryness. Modern water softeners use ion-exchange.",
                "key_concepts": ["hard water", "soft water", "temporary hardness", "permanent hardness", "boiling", "washing soda", "ion-exchange", "scum"],
                "formulas": ["Ca(HCO3)2 → CaCO3↓ + H2O + CO2 (boiling)", "CaSO4 + Na2CO3 → CaCO3↓ + Na2SO4 (washing soda)", "2NaR + Ca²⁺ → CaR2 + 2Na⁺ (ion-exchange)"],
                "examples": ["Temporary: Ca(HCO3)2 in limestone areas", "Permanent: CaSO4 from gypsum", "Scale in kettles from hard water"],
                "experiment": "Test two water samples (tap = hard, distilled = soft) with soap solution. Shake both. Soft water lathers easily; hard water forms scum and little lather. Boil the hard water, retest — lather improves (temporary hardness removed)."
            },
            {
                "topic": "Water Purification for Drinking",
                "sub_topic": "From River to Tap — Making Water Safe",
                "detailed_content": "Town water supply undergoes several purification steps to make it potable (safe to drink). (1) Sedimentation: water is allowed to stand in large tanks; heavy insoluble particles (sand, mud) settle by gravity. (2) Loading/Coagulation: alum (KAl(SO4)2) is added; it forms a gelatinous precipitate that traps fine suspended particles, which settle faster. (3) Filtration: water passes through beds of sand, gravel, and fine sand, removing remaining suspended particles and some microbes. (4) Disinfection/Chlorination: chlorine (Cl2), bleaching powder [Ca(OCl)2], ozone (O3), or UV light kills disease-causing bacteria and viruses. Chlorine is most common (residual protection in pipes). (5) Storage: purified water is stored in clean covered tanks/towers for distribution. Additional treatments: fluoridation (add fluoride to prevent tooth decay; excess causes mottling), aeration (remove bad odours/gases), pH adjustment. Household purification: boiling (kills microbes), filtration (carbon filters), chlorination tablets, UV purifiers. Goal: water must be clear, odourless, free from pathogens, and safe chemical levels.",
                "key_concepts": ["sedimentation", "loading", "filtration", "chlorination", "disinfection", "potable water", "fluoridation", "alum"],
                "formulas": ["Alum = KAl(SO4)2·12H2O (coagulant)", "Bleaching powder = Ca(OCl)2 (disinfectant)"],
                "examples": ["Sedimentation: mud settles", "Alum loading: fine particles clump and settle", "Chlorination: kills bacteria, virus"],
                "experiment": "Add alum to muddy water, stir, and let stand. Observe flocs forming and settling (loading/coagulation). Compare clarity before and after. This demonstrates the coagulation step in water purification."
            }
        ]
    },
    {
        "id": 9,
        "title": "Carbon and its Compounds",
        "definitions": {
            "Carbon": "A non-metal element (atomic number 6, group 14) that forms more compounds than all other elements combined. Basis of organic chemistry and life.",
            "Allotropy": "The existence of an element in two or more different physical forms (allotropes) with different properties but the same chemical properties (e.g., carbon: diamond, graphite).",
            "Allotropes": "Different physical forms of the same element (e.g., diamond and graphite are allotropes of carbon).",
            "Diamond": "An allotrope of carbon where each carbon atom is bonded to four others in a rigid 3D tetrahedral structure. Hardest natural substance, transparent, non-conductor.",
            "Graphite": "An allotrope of carbon where carbon atoms are arranged in hexagonal layers. Soft, slippery, grey-black, good conductor of electricity.",
            "Fullerene": "A molecular allotrope of carbon (e.g., C60, 'buckyball') with carbon atoms arranged in a hollow sphere/tube. Discovered 1985.",
            "Amorphous carbon": "Carbon without a definite crystalline structure (e.g., coal, coke, charcoal, lampblack, gas carbon).",
            "Carbon dioxide (CO2)": "A colourless, odourless gas, slightly soluble in water. Product of combustion and respiration. Used in fire extinguishers, carbonated drinks, photosynthesis.",
            "Carbon monoxide (CO)": "A colourless, odourless, highly poisonous gas. Formed by incomplete combustion. Strong reducing agent.",
            "Greenhouse gas": "A gas (CO2, CH4, H2O vapour) that traps heat in the atmosphere, contributing to global warming.",
            "Photosynthesis": "The process by which green plants use CO2, water, and sunlight to make glucose and oxygen (6CO2 + 6H2O → C6H12O6 + 6O2).",
            "Combustion": "Burning of a substance in oxygen, producing heat, light, and (for carbon) CO2 or CO.",
            "Reduction (by carbon)": "Carbon removes oxygen from metal oxides at high temperatures (used in metallurgy): ZnO + C → Zn + CO.",
            "Adsorption": "The adhesion of atoms/molecules (gas or solute) to a surface. Charcoal has high adsorptive capacity.",
            "Vanaspati ghee": "Solid fat made by hydrogenation of vegetable oils (see Chapter 7)."
        },
        "key_concepts": {
            "occurrence": "Carbon occurs free (diamond, graphite) and combined (CO2 in air, carbonates, fossil fuels — coal, petroleum, natural gas, all organic compounds — proteins, carbohydrates, fats, DNA). 4th most abundant element in the universe. Basis of life (organic chemistry).",
            "allotropy_carbon": "Carbon has crystalline (diamond, graphite, fullerenes) and amorphous (coal, coke, charcoal, lampblack) allotropes. All burn to CO2, react the same chemically, but differ physically due to atomic arrangement.",
            "diamond_structure": "Each C atom bonded to 4 others in a rigid 3D tetrahedral network. Very hard (hardest natural substance), high melting point, transparent, does not conduct electricity (no free electrons), high refractive index (sparkles). Uses: cutting, drilling, jewellery.",
            "graphite_structure": "C atoms in hexagonal layers; each C bonded to 3 others. Layers held by weak forces, can slide (soft, slippery, lubricant). Free electrons between layers → conducts electricity. Opaque, grey-black, density lower than diamond. Uses: pencils, electrodes, lubricants, nuclear reactor moderator.",
            "diamond_vs_graphite": "Diamond: hard, transparent, non-conductor, dense (3.5 g/cm³), tetrahedral. Graphite: soft, opaque, conductor, less dense (2.3 g/cm³), layered. Same element, different properties due to bonding/structure.",
            "fullerenes": "C60 (buckminsterfullerene, 'buckyball') — 60 carbon atoms in a hollow sphere (like a football). Also nanotubes (cylindrical). Discovered 1985 (Kroto, Curl, Smalley — Nobel 1996). Uses: nanotechnology, medicine, electronics, superconductors.",
            "amorphous_carbon_types": "Coal (fossil fuel, from plants), Coke (pure carbon from coal, fuel, metallurgy), Charcoal (from wood, fuel, adsorbent), Lampblack/soot (from burning oils, ink, tyres), Gas carbon (from gas lamps, electrodes). All are mostly carbon with impurities.",
            "coal_and_uses": "Coal is a fossil fuel (formed from ancient plants over millions of years). Types: peat, lignite, bituminous, anthracite (increasing carbon content). Uses: fuel (power plants, homes), coke (metallurgy), coal gas, coal tar (chemicals, dyes, drugs), town gas.",
            "carbon_dioxide_prep": "Lab: CaCO3 (marble) + dil HCl → CaCl2 + H2O + CO2↑. Collected by upward displacement of air (denser than air). Industrial: heating limestone (CaCO3 → CaO + CO2), as by-product of fermentation and combustion.",
            "co2_properties": "Colourless, odourless, slightly acidic (turns blue litmus red), heavier than air (1.5×), soluble in water (forms carbonic acid H2CO3), does not burn or support combustion (used in fire extinguishers), toxic in high concentrations (asphyxiant).",
            "co2_tests": "Lime water test: CO2 turns clear lime water [Ca(OH)2] milky [CaCO3↓]. Excess CO2 → milkiness disappears [Ca(HCO3)2, soluble]. 2NaOH + CO2 → Na2CO3 + H2O (absorbed by alkali).",
            "co2_uses": "Fire extinguishers (denser than air, excludes O2), carbonated drinks (dissolved under pressure), refrigerant (dry ice, solid CO2), photosynthesis (plants), urea manufacture, soda ash (Na2CO3), supercritical CO2 (decaffeination).",
            "carbon_monoxide": "Formed by incomplete combustion (limited O2): 2C + O2 → 2CO. Colourless, odourless, highly poisonous (binds to haemoglobin 200× more strongly than O2, causing asphyxiation). Strong reducing agent: Fe2O3 + 3CO → 2Fe + 3CO2 (blast furnace). Fuel (burns with blue flame: 2CO + O2 → 2CO2).",
            "greenhouse_effect": "CO2, CH4, H2O vapour trap heat radiated from Earth, keeping it warm (natural greenhouse effect makes Earth habitable). Excess CO2 (from burning fossil fuels, deforestation) enhances the effect → global warming, climate change, rising sea levels, extreme weather.",
            "carbon_cycle": "CO2 in air → photosynthesis → glucose (plants) → animals eat plants → respiration/decay/combustion → CO2 back to air. Oceans absorb/release CO2. Fossil fuels store ancient carbon; burning releases it. Balanced cycle maintains ~0.04% CO2 in air.",
            "reducing_agent_carbon": "Carbon (coke) reduces metal oxides in metallurgy: ZnO + C → Zn + CO, Fe2O3 + 3C → 2Fe + 3CO, 2ZnO + C → 2Zn + CO2. Used to extract metals (Fe, Zn, Cu, Pb) from their ores."
        },
        "notable_figures": [
            "Antoine Lavoisier (1743-1794) — recognised carbon (diamond, graphite) as forms of the same element",
            "Humphry Davy (1778-1829) — confirmed diamond is pure carbon by burning it",
            "Harold Kroto, Robert Curl, Richard Smalley (1985) — discovered fullerenes (C60), Nobel Prize 1996"
        ],
        "important_events": [
            "1772 — Lavoisier showed diamond is pure carbon (burns to CO2)",
            "1797 — Smithson Tennant confirmed diamond and graphite are the same element",
            "1985 — Discovery of C60 fullerene (buckminsterfullerene) at Rice University"
        ],
        "worked_examples": [
            {"topic": "Allotropy", "question": "Diamond and graphite are both made of carbon but have very different properties. Why?", "answer": "They are allotropes — same element, different atomic arrangement. Diamond: each C bonded to 4 others in rigid 3D (hard, non-conductor). Graphite: C in hexagonal layers with free electrons (soft, conductor). Different structure → different properties."},
            {"topic": "CO2 test", "question": "How do you test for carbon dioxide gas? What is observed?", "answer": "Pass the gas through lime water [Ca(OH)2]. It turns milky due to formation of white CaCO3 precipitate. Excess CO2 dissolves the milkiness (forms soluble Ca(HCO3)2)."},
            {"topic": "CO2 preparation", "question": "Write the equation for laboratory preparation of CO2. How is it collected?", "answer": "CaCO3 (marble chips) + 2HCl → CaCl2 + H2O + CO2↑. Collected by upward displacement of air (CO2 is denser than air)."},
            {"topic": "CO toxicity", "question": "Why is carbon monoxide poisonous?", "answer": "CO binds to haemoglobin in blood ~200× more strongly than oxygen, forming carboxyhaemoglobin. This prevents oxygen transport, causing tissue asphyxiation and death even at low concentrations."}
        ],
        "exercises": [
            {"question": "What is allotropy? Name the crystalline and amorphous allotropes of carbon.", "answer": "Allotropy is the existence of an element in different physical forms with same chemical properties. Crystalline: diamond, graphite, fullerenes. Amorphous: coal, coke, charcoal, lampblack."},
            {"question": "Compare the structure and properties of diamond and graphite.", "answer": "Diamond: 3D tetrahedral network, hardest, transparent, non-conductor, dense. Graphite: hexagonal layers, soft/slippery, opaque, conductor, less dense. Different bonding causes different properties."},
            {"question": "Why is graphite used as a lubricant and in electrodes?", "answer": "Graphite: layers slide over each other (soft, slippery → lubricant). Free electrons between layers conduct electricity (→ electrodes in batteries, electrolysis)."},
            {"question": "Describe the laboratory preparation of CO2. Write the equation.", "answer": "Marble chips (CaCO3) + dilute HCl → CaCl2 + H2O + CO2↑. Collected by upward displacement of air (denser than air)."},
            {"question": "How is CO2 tested? What happens with excess CO2?", "answer": "Lime water test: CO2 turns lime water [Ca(OH)2] milky (CaCO3↓). Excess CO2: milkiness disappears (forms soluble Ca(HCO3)2)."},
            {"question": "State four uses of carbon dioxide.", "answer": "Fire extinguishers, carbonated drinks, refrigerant (dry ice), photosynthesis (plants), urea/soda ash manufacture."},
            {"question": "Why is carbon monoxide dangerous? Write one use.", "answer": "CO is poisonous — binds to haemoglobin, preventing O2 transport (asphyxiation). Use: reducing agent in metallurgy (Fe2O3 + 3CO → 2Fe + 3CO2), fuel (water gas)."},
            {"question": "Explain the greenhouse effect. How does CO2 contribute to global warming?", "answer": "CO2 traps heat radiated from Earth (greenhouse effect). Excess CO2 from burning fossil fuels enhances the effect → global warming, climate change, rising sea levels."},
            {"question": "Describe the carbon cycle in nature.", "answer": "CO2 in air → photosynthesis → glucose (plants) → animals → respiration/decay/combustion → CO2 back to air. Oceans and fossil fuels are reservoirs. Maintains ~0.04% CO2 in atmosphere."},
            {"question": "How does carbon act as a reducing agent in metallurgy? Give one example.", "answer": "Coke (carbon) reduces metal oxides at high temperature: ZnO + C → Zn + CO; Fe2O3 + 3C → 2Fe + 3CO. Used to extract metals like iron, zinc, lead from ores."}
        ],
        "key_facts": [
            "Carbon forms more compounds (~10 million) than all other elements combined — the basis of organic chemistry.",
            "Diamond is the hardest natural substance; graphite is one of the softest.",
            "Graphite is the only non-metal that conducts electricity.",
            "CO2 makes up ~0.04% of the atmosphere by volume.",
            "Dry ice (solid CO2) sublimes at -78.5°C and is used as a refrigerant.",
            "Coal is called 'black gold' due to its economic importance as a fuel.",
            "Carbon monoxide is called the 'silent killer' — colourless, odourless, deadly.",
            "The C60 fullerene molecule is shaped like a football (20 hexagons + 12 pentagons).",
            "Photosynthesis removes CO2 from the air; respiration and combustion add it.",
            "Activated charcoal is used in gas masks and water filters for its high adsorptive capacity."
        ],
        "enriched_topics": [
            {
                "topic": "Allotropes of Carbon — Diamond, Graphite, and Fullerenes",
                "sub_topic": "Same Element, Different Structures, Different Properties",
                "detailed_content": "Allotropy is the ability of an element to exist in multiple physical forms. Carbon has several allotropes with dramatically different properties due to atomic arrangement. DIAMOND: Each carbon atom is covalently bonded to four others in a rigid 3D tetrahedral network. This makes diamond the hardest known natural substance (10 on Mohs scale), with a very high melting point (~3550°C). It is transparent, has a high refractive index (sparkles when cut), and does not conduct electricity (all electrons are bonded, none free). Uses: cutting/drilling tools, abrasives, jewellery. GRAPHITE: Carbon atoms form hexagonal layers; each atom bonded to three others. The fourth electron is delocalised (free), allowing electrical conduction. Layers are held by weak van der Waals forces and slide easily (soft, slippery, good lubricant). Opaque, grey-black, less dense than diamond. Uses: pencils (mixed with clay), electrodes, lubricants, nuclear reactor moderator. FULLERENES: C60 (buckminsterfullerene) — 60 carbon atoms in a hollow sphere (like a football). Discovered 1985. Also carbon nanotubes (cylindrical, extremely strong). Uses: nanotechnology, drug delivery, superconductors, electronics. Allotropes burn to CO2 and have identical chemical properties; only physical properties differ.",
                "key_concepts": ["allotropy", "diamond", "graphite", "fullerene", "crystal structure", "bonding", "properties", "uses"],
                "formulas": ["C60 (buckminsterfullerene)", "Diamond: 4 bonds/atom (3D)", "Graphite: 3 bonds/atom (layers)"],
                "examples": ["Diamond: cutting tools, jewellery", "Graphite: pencils, electrodes, lubricant", "C60: nanotechnology, medicine"],
                "experiment": "Compare diamond and graphite: scratch glass with both (diamond cuts, graphite doesn't). Test conductivity: connect graphite (pencil lead) in a circuit — bulb lights (conductor); diamond — bulb doesn't light (insulator). Demonstrates different properties from same element."
            },
            {
                "topic": "Carbon Dioxide — Preparation, Properties, and Uses",
                "sub_topic": "The Gas of Life and Fire",
                "detailed_content": "Carbon dioxide (CO2) is a colourless, odourless gas, ~1.5× denser than air, slightly soluble in water (forms weak carbonic acid, H2CO3). Laboratory preparation: marble chips (CaCO3) + dilute HCl → CaCl2 + H2O + CO2↑. (Sulphuric acid is not used — it forms insoluble CaSO4 coating that stops the reaction.) Collected by upward displacement of air. Chemical properties: (1) Does not burn or support combustion (used in fire extinguishers). (2) Acidic oxide: turns blue litmus red, reacts with bases (2NaOH + CO2 → Na2CO3 + H2O). (3) With lime water: Ca(OH)2 + CO2 → CaCO3↓ (milky) + H2O; excess CO2 → Ca(HCO3)2 (soluble, milkiness disappears). (4) Photosynthesis: 6CO2 + 6H2O → C6H12O6 + 6O2 (with chlorophyll and sunlight). Uses: fire extinguishers (excludes O2), carbonated drinks (dissolved under pressure → fizz), refrigerant (dry ice, -78.5°C), photosynthesis (plants), urea manufacture, soda ash (Solvay process), supercritical CO2 (decaffeinating coffee). Environmental role: greenhouse gas (traps heat); excess from fossil fuels → global warming.",
                "key_concepts": ["CO2", "preparation", "lime water test", "acidic oxide", "photosynthesis", "fire extinguisher", "greenhouse gas", "dry ice"],
                "formulas": ["CaCO3 + 2HCl → CaCl2 + H2O + CO2↑", "Ca(OH)2 + CO2 → CaCO3↓ + H2O", "6CO2 + 6H2O → C6H12O6 + 6O2"],
                "examples": ["Lime water turns milky (CO2 test)", "CO2 in fire extinguishers (heavier than air)", "Dry ice for refrigeration"],
                "experiment": "Generate CO2 (marble + HCl), pass through lime water → turns milky. Continue passing → milkiness disappears (excess CO2 forms soluble bicarbonate). Demonstrate CO2 extinguishes a candle (pour CO2 over burning candle — it goes out)."
            },
            {
                "topic": "The Carbon Cycle and Global Warming",
                "sub_topic": "Carbon's Journey Through Nature and Human Impact",
                "detailed_content": "The carbon cycle is the continuous movement of carbon between the atmosphere, living organisms, oceans, and Earth's crust. Processes: (1) Photosynthesis: plants absorb CO2 from air, convert to glucose (removes CO2). (2) Respiration: plants and animals release CO2 (adds CO2). (3) Decomposition: decay of dead organisms releases CO2. (4) Combustion: burning fossil fuels, wood releases CO2. (5) Ocean exchange: oceans absorb and release CO2 (dissolved CO2, carbonates). (6) Sedimentation: dead organisms form fossil fuels (coal, oil, gas) over millions of years. In a balanced cycle, CO2 levels stay ~0.04%. Human impact: burning fossil fuels (coal, oil, gas) and deforestation release excess CO2, enhancing the greenhouse effect. Greenhouse gases (CO2, CH4, H2O vapour, N2O) trap heat radiated from Earth, keeping it warm (natural effect makes Earth habitable at ~15°C instead of -18°C). Enhanced greenhouse effect → global warming → rising temperatures, melting ice caps, rising sea levels, extreme weather, ocean acidification. Mitigation: reduce fossil fuel use, renewable energy, reforestation, carbon capture, energy efficiency.",
                "key_concepts": ["carbon cycle", "photosynthesis", "respiration", "combustion", "greenhouse effect", "global warming", "fossil fuels", "mitigation"],
                "formulas": ["6CO2 + 6H2O → C6H12O6 + 6O2 (photosynthesis)", "C6H12O6 + 6O2 → 6CO2 + 6H2O (respiration)", "C + O2 → CO2 (combustion)"],
                "examples": ["Plants remove CO2 (photosynthesis)", "Burning coal adds CO2 (combustion)", "Excess CO2 → global warming"],
                "experiment": "Model the carbon cycle: use cards for reservoirs (atmosphere, plants, animals, oceans, fossil fuels) and arrows for processes (photosynthesis, respiration, combustion, decay). Add 'burning fossil fuels' arrows to show how humans increase atmospheric CO2."
            }
        ]
    }
]

# ============================================================
# BUILD OUTPUT FILES
# ============================================================

# Validate sequential IDs
ids = [c["id"] for c in CHAPTERS]
assert ids == list(range(1, len(CHAPTERS) + 1)), f"Chapter IDs not sequential: {ids}"

# Build the complete JSON structure
data = {
    "metadata": {
        "subject": "Chemistry",
        "class": 8,
        "board": "ICSE",
        "textbook": "Concise Chemistry - Selina Publishers",
        "academic_year": "2026-27",
        "total_chapters": len(CHAPTERS),
        "description": "Comprehensive ICSE Class 8 Chemistry dataset covering matter, atomic structure, chemical reactions, hydrogen, water, and carbon compounds."
    },
    "chapters": CHAPTERS
}

# Write JSON
json_path = OUT / "icse_class8_chemistry_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print(f"Written: {json_path} ({json_path.stat().st_size} bytes)")

# Write RAG CSV (granular rows from definitions, key_concepts, examples, exercises, facts)
csv_path = OUT / "icse_class8_chemistry_rag.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    for ch in CHAPTERS:
        cid, ctitle = ch["id"], ch["title"]
        for term, defn in ch["definitions"].items():
            w.writerow([cid, ctitle, f"Definition: {term}", defn, "", "", "", ""])
        for kc_key, kc_val in ch["key_concepts"].items():
            w.writerow([cid, ctitle, f"Key Concept: {kc_key.replace('_',' ').title()}", kc_val, "", "", "", ""])
        for we in ch["worked_examples"]:
            w.writerow([cid, ctitle, f"Worked Example: {we['topic']}", f"Q: {we['question']}\nA: {we['answer']}", "", "", "", ""])
        for ex in ch["exercises"]:
            w.writerow([cid, ctitle, "Exercise", f"Q: {ex['question']}\nA: {ex['answer']}", "", "", "", ""])
        for fact in ch["key_facts"]:
            w.writerow([cid, ctitle, "Key Fact", fact, "", "", "", ""])
        for nf in ch["notable_figures"]:
            w.writerow([cid, ctitle, "Notable Figure", nf, "", "", "", ""])
        for ev in ch["important_events"]:
            w.writerow([cid, ctitle, "Important Event", ev, "", "", "", ""])
print(f"Written: {csv_path} ({csv_path.stat().st_size} bytes)")

# Write enriched RAG CSV (deep conceptual rows)
enr_path = OUT / "icse_class8_chemistry_enriched_rag.csv"
enr_count = 0
with open(enr_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    for ch in CHAPTERS:
        cid, ctitle = ch["id"], ch["title"]
        for et in ch["enriched_topics"]:
            kc = "; ".join(et["key_concepts"])
            fx = "; ".join(et["formulas"]) if et["formulas"] else ""
            ex = "; ".join(et["examples"])
            exp = et["experiment"]
            w.writerow([cid, ctitle, et["topic"], et["detailed_content"], kc, fx, ex, exp])
            enr_count += 1
print(f"Written: {enr_path} ({enr_path.stat().st_size} bytes, {enr_count} rows)")

print(f"\nDone! Built ICSE Class 8 Chemistry dataset with {len(CHAPTERS)} chapters.")
