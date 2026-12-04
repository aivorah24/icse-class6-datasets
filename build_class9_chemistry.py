#!/usr/bin/env python3
"""
Build ICSE Class 9 Chemistry dataset in the same format as Class 6/7/8.
Generates:
  - class9/chemistry/icse_class9_chemistry_complete.json
  - class9/chemistry/icse_class9_chemistry_rag.csv
  - class9/chemistry/icse_class9_chemistry_enriched_rag.csv

ICSE Class 9 Chemistry (Concise Chemistry - Selina Publishers) Chapters:
1. The Language of Chemistry
2. Chemical Changes and Reactions
3. Water
4. Atomic Structure and Chemical Bonding
5. The Periodic Table
6. Study of the First Element - Hydrogen
7. Study of Gas Laws
8. Atmospheric Pollution
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class9/chemistry")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "The Language of Chemistry",
        "definitions": {
            "Chemical symbol": "A shorthand notation representing an element, usually derived from its English or Latin name (e.g., H for Hydrogen, Na for Sodium from Natrium).",
            "Element": "A pure substance that cannot be broken down into simpler substances by chemical means. Made of only one type of atom.",
            "Atom": "The smallest particle of an element that can take part in a chemical reaction. May or may not exist independently.",
            "Molecule": "The smallest particle of a substance (element or compound) that can exist independently and retain all its properties. Made of two or more atoms bonded together.",
            "Atomicity": "The number of atoms present in one molecule of an element (e.g., O2 has atomicity 2, O3 has atomicity 3).",
            "Valency": "The combining capacity of an element, i.e., the number of hydrogen atoms (or equivalent) with which one atom of the element combines.",
            "Radical (Ion)": "An atom or group of atoms that behaves as a single unit in chemical reactions and carries an electric charge (e.g., SO4^2-, NH4+).",
            "Chemical formula": "A representation of a compound using chemical symbols and subscripts showing the number of atoms of each element (e.g., H2O, CO2).",
            "Chemical equation": "A symbolic representation of a chemical reaction using formulas of reactants and products.",
            "Reactant": "A substance that takes part in and undergoes change during a chemical reaction.",
            "Product": "A new substance formed as a result of a chemical reaction.",
            "Balanced equation": "A chemical equation in which the number of atoms of each element is equal on both sides (reactants and products).",
            "Unbalanced equation": "A chemical equation in which the number of atoms of one or more elements is not equal on both sides.",
            "Molecular mass": "The sum of atomic masses of all atoms in a molecule, expressed in atomic mass units (amu) or daltons (Da).",
            "Formula mass": "The sum of atomic masses of all atoms in a formula unit of an ionic compound.",
            "Avogadro number": "The number of particles (atoms, molecules, ions) in one mole of a substance: 6.022 x 10^23.",
            "Mole": "The amount of substance that contains as many particles as there are atoms in 12 g of carbon-12 (6.022 x 10^23 particles).",
            "Cation": "A positively charged ion formed by loss of electrons (e.g., Na+, Ca2+).",
            "Anion": "A negatively charged ion formed by gain of electrons (e.g., Cl-, O2-).",
            "Oxidation state": "The charge an atom would have if electrons in a bond were assigned to the more electronegative atom."
        },
        "key_concepts": {
            "symbol_rules": "First letter capitalized, second letter lowercase (if present). Some symbols from Latin: Na (Natrium), K (Kalium), Fe (Ferrum), Cu (Cuprum), Ag (Argentum), Au (Aurum), Hg (Hydrargyrum), Pb (Plumbum).",
            "valency_rules": "Valency of H = 1, O = 2, N = 3, C = 4. Metals: Group 1 = 1, Group 2 = 2, Group 13 = 3. Non-metals: Group 15 = 3, Group 16 = 2, Group 17 = 1. Variable valency: Fe (2,3), Cu (1,2), Sn (2,4), Pb (2,4).",
            "writing_formula": "Cross-over method: write symbols with valencies, cross them down to become subscripts. Example: Al (3) + O (2) -> Al2O3. Simplify subscripts if possible (Mg2O2 -> MgO).",
            "radicals_common": "Monovalent: NH4+ (ammonium), OH- (hydroxide), NO3- (nitrate), HCO3- (bicarbonate), Cl- (chloride), Br- (bromide), I- (iodide). Divalent: CO3^2- (carbonate), SO4^2- (sulfate), SO3^2- (sulfite), S^2- (sulfide), O^2- (oxide). Trivalent: PO4^3- (phosphate), N^3- (nitride).",
            "balancing_equation": "Law of conservation of mass: atoms are neither created nor destroyed. Balance by adjusting coefficients (not subscripts). Start with the most complex molecule, balance metals first, then non-metals, then H and O last. Check all atoms are equal on both sides.",
            "molecular_mass_calc": "Add atomic masses of all atoms. Example: H2O = 2(1) + 16 = 18 amu. CO2 = 12 + 2(16) = 44 amu. CaCO3 = 40 + 12 + 3(16) = 100 amu.",
            "mole_concept": "1 mole = 6.022 x 10^23 particles = molar mass in grams. Moles = mass (g) / molar mass (g/mol). Mass = moles x molar mass. At STP, 1 mole of gas = 22.4 L.",
            "types_of_formulas": "Molecular formula (actual number of atoms: H2O2), Empirical formula (simplest ratio: CH for benzene C6H6), Structural formula (shows bonding arrangement).",
            "information_from_equation": "A balanced equation gives: identities of reactants/products, ratio of molecules/moles, ratio of masses, ratio of gas volumes (for gaseous species at same T, P).",
            "limitations_equation": "Does not give: physical states (unless mentioned), concentrations, reaction conditions (T, P, catalyst), speed of reaction, heat change (unless mentioned)."
        },
        "notable_figures": [
            "Antoine Lavoisier (1743-1794) - 'Father of Modern Chemistry', law of conservation of mass, systematic chemical nomenclature",
            "John Dalton (1766-1844) - modern atomic theory, symbols for elements, law of multiple proportions",
            "Jons Jacob Berzelius (1779-1848) - introduced modern chemical symbols (one/two letter system), determined atomic weights",
            "Amedeo Avogadro (1776-1856) - Avogadro's hypothesis, Avogadro's number"
        ],
        "important_events": [
            "1789 - Lavoisier published 'Traité Élémentaire de Chimie', establishing modern chemical nomenclature",
            "1803 - Dalton proposed atomic theory and used symbols for elements",
            "1811 - Berzelius proposed the modern system of chemical symbols (H, O, C, Na, Fe, etc.)",
            "1811 - Avogadro proposed his hypothesis about equal volumes of gases containing equal numbers of molecules"
        ],
        "worked_examples": [
            {"topic": "Symbols", "question": "What is the symbol for Sodium? Why is it Na and not S?", "answer": "The symbol for Sodium is Na, derived from its Latin name 'Natrium'. S is the symbol for Sulfur. Symbols are often from Latin names to avoid confusion."},
            {"topic": "Valency", "question": "What is the valency of Carbon? How does it combine with Oxygen?", "answer": "Carbon has valency 4. Oxygen has valency 2. They combine as C(4) + O(2) -> CO2 (cross-over: C1O2, simplified). One carbon atom combines with two oxygen atoms."},
            {"topic": "Formula", "question": "Write the chemical formula for Aluminium sulfate.", "answer": "Aluminium (Al) has valency 3, Sulfate (SO4) has valency 2. Cross-over: Al2(SO4)3. The formula is Al2(SO4)3."},
            {"topic": "Balancing", "question": "Balance: Fe + H2O -> Fe3O4 + H2", "answer": "3Fe + 4H2O -> Fe3O4 + 4H2. Iron: 3 on both sides. Oxygen: 4 on both sides. Hydrogen: 8 on both sides. Equation is balanced."},
            {"topic": "Molecular Mass", "question": "Calculate the molecular mass of glucose (C6H12O6).", "answer": "C6H12O6 = 6(12) + 12(1) + 6(16) = 72 + 12 + 96 = 180 amu. The molecular mass of glucose is 180 amu."}
        ],
        "exercises": [
            {"question": "What is a chemical symbol? Give the symbols for Iron, Gold, Silver, and Potassium.", "answer": "A chemical symbol is a shorthand notation for an element. Iron = Fe (Ferrum), Gold = Au (Aurum), Silver = Ag (Argentum), Potassium = K (Kalium)."},
            {"question": "Define valency. What is the valency of Oxygen, Nitrogen, and Chlorine?", "answer": "Valency is the combining capacity of an element. Oxygen = 2, Nitrogen = 3, Chlorine = 1."},
            {"question": "Write the formula for: (a) Calcium oxide (b) Magnesium chloride (c) Sodium carbonate.", "answer": "(a) CaO (Ca=2, O=2 -> CaO). (b) MgCl2 (Mg=2, Cl=1 -> MgCl2). (c) Na2CO3 (Na=1, CO3=2 -> Na2CO3)."},
            {"question": "What is a radical? Give two examples of cations and two of anions.", "answer": "A radical is an atom or group of atoms that behaves as a unit with a charge. Cations: NH4+ (ammonium), Na+ (sodium). Anions: OH- (hydroxide), SO4^2- (sulfate)."},
            {"question": "Balance the equation: Al + O2 -> Al2O3", "answer": "4Al + 3O2 -> 2Al2O3. Al: 4 on both sides. O: 6 on both sides. Balanced."},
            {"question": "Calculate the molecular mass of: (a) H2SO4 (b) Ca(OH)2", "answer": "(a) H2SO4 = 2(1) + 32 + 4(16) = 2 + 32 + 64 = 98 amu. (b) Ca(OH)2 = 40 + 2(16+1) = 40 + 34 = 74 amu."},
            {"question": "What is the difference between an atom and a molecule? Give examples.", "answer": "Atom: smallest particle of an element, may not exist independently (e.g., Fe, Na). Molecule: smallest particle of a substance that can exist independently (e.g., O2, H2O, CO2)."},
            {"question": "What information does a balanced chemical equation provide? What are its limitations?", "answer": "Provides: reactants, products, mole ratio, mass ratio, gas volume ratio. Limitations: no physical states, concentrations, conditions, speed, or heat change (unless specified)."},
            {"question": "Define atomicity. What is the atomicity of O2, O3, P4, and S8?", "answer": "Atomicity is the number of atoms in one molecule of an element. O2 = 2, O3 = 3, P4 = 4, S8 = 8."},
            {"question": "What is the mole concept? How many particles are in 1 mole?", "answer": "A mole is the amount of substance containing 6.022 x 10^23 particles (Avogadro's number). 1 mole of any substance = 6.022 x 10^23 particles = molar mass in grams."}
        ],
        "key_facts": [
            "The modern system of chemical symbols was introduced by Jons Jacob Berzelius in 1811.",
            "Some element symbols come from Latin: Na (Natrium), K (Kalium), Fe (Ferrum), Cu (Cuprum), Ag (Argentum), Au (Aurum), Hg (Hydrargyrum), Pb (Plumbum), Sn (Stannum), Sb (Stibium).",
            "Avogadro's number (6.022 x 10^23) is one of the most important constants in chemistry.",
            "The law of conservation of mass states that mass is neither created nor destroyed in a chemical reaction.",
            "Variable valency occurs in transition metals like Iron (Fe2+, Fe3+), Copper (Cu+, Cu2+), and Mercury (Hg2^2+, Hg2+).",
            "One mole of any gas at STP (0°C, 1 atm) occupies 22.4 liters.",
            "The atomic mass unit (amu) is defined as 1/12 the mass of a carbon-12 atom.",
            "Chemical formulas can be molecular (actual atoms) or empirical (simplest ratio).",
            "Balancing equations never changes subscripts - only coefficients are adjusted.",
            "The formula mass of ionic compounds is used instead of molecular mass (they don't form discrete molecules)."
        ],
        "enriched_topics": [
            {
                "topic": "Chemical Symbols and Nomenclature",
                "sub_topic": "The Universal Language of Chemistry",
                "detailed_content": "Chemical symbols provide a universal shorthand for elements, understood by scientists worldwide regardless of language. Most symbols come from the element's English name (H, O, C, N, S), but many derive from Latin or Greek (Na from Natrium, K from Kalium, Fe from Ferrum, Cu from Cuprum, Ag from Argentum, Au from Aurum, Hg from Hydrargyrum, Pb from Plumbum). Jons Jacob Berzelius standardized this system in 1811. The first letter is always capitalized; if there are two letters, the second is lowercase. This avoids confusion (Co = cobalt, CO = carbon monoxide). Systematic nomenclature, established by Lavoisier, allows chemists to name compounds consistently. IUPAC (International Union of Pure and Applied Chemistry) maintains current naming rules. Understanding symbols and nomenclature is fundamental to reading and writing chemical equations.",
                "key_concepts": ["chemical symbol", "nomenclature", "Berzelius", "Lavoisier", "IUPAC", "Latin names", "capitalization"],
                "formulas": [],
                "examples": ["Fe = Iron (from Ferrum), not to be confused with F = Fluorine", "Ag = Silver (from Argentum), Au = Gold (from Aurum)", "Pb = Lead (from Plumbum), giving us 'plumbing'"],
                "experiment": "Create a chart of 20 common elements with their symbols and origins. Identify which symbols come from Latin/Greek and which from English. This reinforces memorization of the periodic table."
            },
            {
                "topic": "Valency and Chemical Formula Writing",
                "sub_topic": "How Atoms Combine",
                "detailed_content": "Valency is the combining capacity of an element - the number of hydrogen atoms (or equivalent) one atom can combine with or displace. It is determined by the number of electrons in the outermost shell (valence electrons). Elements combine to achieve a stable electron configuration (octet). Fixed valency: H=1, O=2, N=3, C=4, Group 1 metals=1, Group 2 metals=2, halogens=1. Variable valency occurs in transition metals (Fe: 2,3; Cu: 1,2) and some p-block elements (Sn: 2,4; Pb: 2,4). To write formulas, use the cross-over method: write symbols with valencies, cross them to become subscripts, and simplify if possible. For radicals (polyatomic ions), treat the group as a single unit with its charge. Example: Al(3) + SO4(2) -> Al2(SO4)3. Understanding valency is essential for predicting compound formation and writing correct chemical formulas.",
                "key_concepts": ["valency", "valence electrons", "octet rule", "cross-over method", "radicals", "variable valency", "ionic charge"],
                "formulas": [],
                "examples": ["Na(1) + Cl(1) -> NaCl", "Ca(2) + O(2) -> CaO (simplified from Ca2O2)", "Fe(3) + O(2) -> Fe2O3 (iron(III) oxide)"],
                "experiment": "Use valency cards (elements with their valencies) to practice writing formulas. Pair elements and use the cross-over method to derive correct formulas, then verify with known compounds."
            },
            {
                "topic": "Balancing Chemical Equations",
                "sub_topic": "Conservation of Mass in Reactions",
                "detailed_content": "A balanced chemical equation obeys the Law of Conservation of Mass - atoms are neither created nor destroyed. The number of atoms of each element must be equal on both sides. Balancing is done by adjusting coefficients (numbers before formulas), never by changing subscripts (which would change the substance). Strategy: (1) Write the unbalanced equation with correct formulas. (2) Count atoms of each element on both sides. (3) Balance the most complex molecule first, then metals, non-metals, and finally H and O. (4) Check all atoms are balanced. (5) Ensure coefficients are in the simplest whole-number ratio. Example: Fe + H2O -> Fe3O4 + H2 becomes 3Fe + 4H2O -> Fe3O4 + 4H2. A balanced equation provides mole ratios, mass ratios, and (for gases) volume ratios, enabling stoichiometric calculations.",
                "key_concepts": ["conservation of mass", "coefficients", "subscripts", "stoichiometry", "mole ratio", "balancing strategy"],
                "formulas": ["Law of Conservation of Mass: mass of reactants = mass of products"],
                "examples": ["2H2 + O2 -> 2H2O (4 H, 2 O on both sides)", "CH4 + 2O2 -> CO2 + 2H2O (balanced combustion)", "N2 + 3H2 -> 2NH3 (Haber process)"],
                "experiment": "Use a physical model (balls and sticks or digital simulation) to demonstrate that atoms are rearranged, not created or destroyed, during a chemical reaction. Balance equations by counting model atoms on each side."
            }
        ]
    },
    {
        "id": 2,
        "title": "Chemical Changes and Reactions",
        "definitions": {
            "Chemical reaction": "A process in which one or more substances (reactants) are converted into new substances (products) with different properties.",
            "Chemical change": "A change in which new substances are formed with different chemical compositions and properties. Usually irreversible.",
            "Physical change": "A change in which no new substance is formed; only physical properties (state, shape, size) change. Usually reversible.",
            "Reactant": "A substance that enters into and is changed during a chemical reaction.",
            "Product": "A new substance formed as a result of a chemical reaction.",
            "Exothermic reaction": "A reaction that releases heat energy to the surroundings (temperature increases).",
            "Endothermic reaction": "A reaction that absorbs heat energy from the surroundings (temperature decreases).",
            "Combination (Synthesis) reaction": "A reaction where two or more substances combine to form a single product (A + B -> AB).",
            "Decomposition reaction": "A reaction where a single compound breaks down into two or more simpler substances (AB -> A + B).",
            "Displacement (Single replacement) reaction": "A reaction where a more reactive element displaces a less reactive element from its compound (A + BC -> AC + B).",
            "Double displacement reaction": "A reaction where two compounds exchange ions to form two new compounds (AB + CD -> AD + CB).",
            "Precipitation reaction": "A double displacement reaction that produces an insoluble solid (precipitate).",
            "Neutralization reaction": "A reaction between an acid and a base to form salt and water.",
            "Oxidation": "Addition of oxygen or removal of hydrogen; loss of electrons.",
            "Reduction": "Removal of oxygen or addition of hydrogen; gain of electrons.",
            "Redox reaction": "A reaction involving both oxidation and reduction occurring simultaneously.",
            "Catalyst": "A substance that speeds up a reaction without being consumed; lowers activation energy.",
            "Reversible reaction": "A reaction that can proceed in both forward and backward directions.",
            "Irreversible reaction": "A reaction that proceeds only in the forward direction.",
            "Photochemical reaction": "A reaction that occurs in the presence of light.",
            "Electrochemical reaction": "A reaction driven by electric current or producing electric current."
        },
        "key_concepts": {
            "signs_of_chemical_change": "Evolution of gas (bubbles), change in color, formation of precipitate, change in temperature (heat released/absorbed), change in state, emission of light or odor.",
            "physical_vs_chemical": "Physical: no new substance, reversible, no energy change (usually), e.g., melting ice, dissolving salt. Chemical: new substance formed, usually irreversible, energy change, e.g., burning wood, rusting iron.",
            "combination_examples": "C + O2 -> CO2 (burning carbon), 2Mg + O2 -> 2MgO (burning magnesium), CaO + H2O -> Ca(OH)2 (slaking lime), N2 + 3H2 -> 2NH3 (Haber process).",
            "decomposition_types": "Thermal (by heat): 2KClO3 -> 2KCl + 3O2. Electrolytic (by electricity): 2H2O -> 2H2 + O2. Photochemical (by light): 2AgBr -> 2Ag + Br2. Example: decomposition of calcium carbonate: CaCO3 -> CaO + CO2.",
            "displacement_reactivity": "A more reactive metal displaces a less reactive one from its salt solution. Reactivity series: K > Na > Ca > Mg > Al > Zn > Fe > Pb > H > Cu > Hg > Ag > Au. Example: Fe + CuSO4 -> FeSO4 + Cu (iron displaces copper).",
            "double_displacement": "Two ionic compounds exchange ions. Often produces a precipitate, gas, or water. Example: AgNO3 + NaCl -> AgCl (precipitate) + NaNO3. Neutralization: HCl + NaOH -> NaCl + H2O.",
            "redox_concept": "Oxidation and reduction always occur together. Oxidizing agent gets reduced; reducing agent gets oxidized. Example: CuO + H2 -> Cu + H2O. CuO is reduced (loses O), H2 is oxidized (gains O).",
            "exothermic_examples": "Combustion (burning), neutralization, respiration, slaking of lime (CaO + H2O), most combination reactions. Surroundings get warmer.",
            "endothermic_examples": "Photosynthesis, decomposition of calcium carbonate, melting ice, dissolving ammonium nitrate in water, electrolysis. Surroundings get cooler.",
            "catalyst_role": "Speeds up reaction by providing an alternative pathway with lower activation energy. Not consumed. Positive catalyst (speeds up), negative catalyst (slows down), autocatalyst (product acts as catalyst). Example: MnO2 catalyzes decomposition of KClO3; enzymes catalyze biological reactions.",
            "reaction_conditions": "Factors affecting rate: temperature (higher T = faster), concentration (higher = faster), surface area (finer = faster), catalyst, nature of reactants, light (for photochemical).",
            "precipitation_examples": "AgNO3 + NaCl -> AgCl (white ppt) + NaNO3. Pb(NO3)2 + 2KI -> PbI2 (yellow ppt) + 2KNO3. BaCl2 + Na2SO4 -> BaSO4 (white ppt) + 2NaCl."
        },
        "notable_figures": [
            "Antoine Lavoisier (1743-1794) - established law of conservation of mass, identified role of oxygen in combustion",
            "Joseph Proust (1754-1826) - law of definite proportions",
            "John Dalton (1766-1844) - atomic theory, law of multiple proportions",
            "Jabir ibn Hayyan (721-815) - 'Father of Chemistry', discovered many chemical processes and substances"
        ],
        "important_events": [
            "1774 - Lavoisier explained combustion and identified oxygen's role, disproving phlogiston theory",
            "1789 - Lavoisier published law of conservation of mass",
            "1799 - Proust formulated the law of definite proportions",
            "1803 - Dalton proposed atomic theory explaining chemical combination"
        ],
        "worked_examples": [
            {"topic": "Types of Reactions", "question": "Identify the type of reaction: 2H2O2 -> 2H2O + O2", "answer": "This is a decomposition reaction (specifically catalytic decomposition). Hydrogen peroxide breaks down into water and oxygen. It is also exothermic."},
            {"topic": "Displacement", "question": "Will copper wire displace silver from silver nitrate solution? Explain.", "answer": "Yes. Copper is more reactive than silver (higher in reactivity series). Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag. Silver deposits on the copper wire; solution turns blue (Cu2+ ions)."},
            {"topic": "Redox", "question": "In the reaction Zn + CuSO4 -> ZnSO4 + Cu, which substance is oxidized and which is reduced?", "answer": "Zn is oxidized (loses 2 electrons: Zn -> Zn2+ + 2e-). Cu2+ is reduced (gains 2 electrons: Cu2+ + 2e- -> Cu). Zn is the reducing agent; Cu2+ is the oxidizing agent."},
            {"topic": "Exothermic", "question": "Is the reaction CaO + H2O -> Ca(OH)2 exothermic or endothermic? How can you tell?", "answer": "It is exothermic. When quicklime (CaO) is added to water, a large amount of heat is released (the mixture becomes very hot, sometimes boiling). This is the slaking of lime."},
            {"topic": "Balancing", "question": "Balance: Fe + H2O -> Fe3O4 + H2", "answer": "3Fe + 4H2O -> Fe3O4 + 4H2. Iron: 3 on both sides. Oxygen: 4 on both sides. Hydrogen: 8 on both sides. Balanced."}
        ],
        "exercises": [
            {"question": "Differentiate between a physical change and a chemical change. Give two examples of each.", "answer": "Physical: no new substance, reversible (melting ice, dissolving sugar). Chemical: new substance formed, usually irreversible (burning wood, rusting iron)."},
            {"question": "What are the signs that a chemical reaction has occurred? List four.", "answer": "Evolution of gas, change in color, formation of precipitate, change in temperature, change in state, emission of light/odor (any four)."},
            {"question": "Classify the following: (a) CaCO3 -> CaO + CO2 (b) N2 + 3H2 -> 2NH3 (c) Fe + CuSO4 -> FeSO4 + Cu", "answer": "(a) Decomposition. (b) Combination (synthesis). (c) Displacement (single replacement)."},
            {"question": "What is a redox reaction? Give one example and identify the oxidizing and reducing agents.", "answer": "A redox reaction involves simultaneous oxidation and reduction. Example: CuO + H2 -> Cu + H2O. CuO is reduced (oxidizing agent), H2 is oxidized (reducing agent)."},
            {"question": "Why is respiration an exothermic reaction? Explain.", "answer": "Respiration breaks down glucose with oxygen to release energy (ATP), CO2, and water. Energy is released as heat, so it is exothermic: C6H12O6 + 6O2 -> 6CO2 + 6H2O + energy."},
            {"question": "What is a catalyst? Give one example of a catalyst and the reaction it speeds up.", "answer": "A catalyst speeds up a reaction without being consumed. Example: Manganese dioxide (MnO2) catalyzes the decomposition of potassium chlorate (2KClO3 -> 2KCl + 3O2)."},
            {"question": "Arrange the following metals in order of decreasing reactivity: Cu, Zn, Fe, Na, Ag.", "answer": "Na > Zn > Fe > Cu > Ag (Sodium is most reactive, Silver is least reactive among these)."},
            {"question": "What is a precipitation reaction? Give one example with equation.", "answer": "A reaction producing an insoluble solid (precipitate). Example: AgNO3 + NaCl -> AgCl (white precipitate) + NaNO3."},
            {"question": "Balance: Al + HCl -> AlCl3 + H2", "answer": "2Al + 6HCl -> 2AlCl3 + 3H2. Al: 2 on both sides. H: 6 on both sides. Cl: 6 on both sides. Balanced."},
            {"question": "What is the difference between a reversible and an irreversible reaction? Give one example of each.", "answer": "Reversible: proceeds in both directions (N2 + 3H2 <-> 2NH3). Irreversible: proceeds only forward (burning of fuel, precipitation of AgCl)."}
        ],
        "key_facts": [
            "The law of conservation of mass applies to all chemical reactions - mass is neither created nor destroyed.",
            "Combustion is always an exothermic oxidation reaction requiring oxygen.",
            "Rusting of iron is a slow oxidation reaction: 4Fe + 3O2 + 6H2O -> 4Fe(OH)3.",
            "Photosynthesis is an endothermic photochemical reaction: 6CO2 + 6H2O + light -> C6H12O6 + 6O2.",
            "The reactivity series predicts whether a displacement reaction will occur.",
            "Enzymes are biological catalysts that speed up reactions in living organisms.",
            "Corrosion (rusting, tarnishing) is an unwanted chemical change that damages metals.",
            "Rancidity (oxidation of fats) can be prevented by adding antioxidants or storing in airtight containers.",
            "Some reactions are both exothermic and irreversible (combustion).",
            "The color change in a reaction often indicates formation of a new substance (e.g., blue Cu2+ solution, yellow PbI2 precipitate)."
        ],
        "enriched_topics": [
            {
                "topic": "Types of Chemical Reactions",
                "sub_topic": "Classifying Chemical Changes",
                "detailed_content": "Chemical reactions are classified based on the pattern of change. Combination (synthesis): two or more substances form one product (A + B -> AB). Examples: burning magnesium (2Mg + O2 -> 2MgO), slaking lime (CaO + H2O -> Ca(OH)2). Decomposition: one compound breaks into simpler substances (AB -> A + B). Types: thermal (heat), electrolytic (electricity), photochemical (light). Example: 2KClO3 -> 2KCl + 3O2 (thermal). Displacement: a more reactive element replaces a less reactive one (A + BC -> AC + B). Governed by the reactivity series. Example: Fe + CuSO4 -> FeSO4 + Cu. Double displacement: ions exchange between two compounds (AB + CD -> AD + CB). Includes precipitation (forms solid) and neutralization (acid + base -> salt + water). Example: AgNO3 + NaCl -> AgCl + NaNO3. Redox: simultaneous oxidation and reduction. Example: CuO + H2 -> Cu + H2O. Combustion: rapid oxidation with heat and light.",
                "key_concepts": ["combination", "decomposition", "displacement", "double displacement", "redox", "combustion", "neutralization", "precipitation"],
                "formulas": [],
                "examples": ["Combination: 2H2 + O2 -> 2H2O", "Decomposition: 2H2O -> 2H2 + O2 (electrolysis)", "Displacement: Zn + 2HCl -> ZnCl2 + H2"],
                "experiment": "Perform displacement reactions: dip iron nail in CuSO4 solution (copper deposits), dip copper wire in AgNO3 solution (silver deposits). Observe color changes and deposits to confirm reactivity order."
            },
            {
                "topic": "Energy Changes in Reactions",
                "sub_topic": "Exothermic and Endothermic Processes",
                "detailed_content": "Every chemical reaction involves energy changes. Exothermic reactions release heat to the surroundings (temperature rises). Examples: combustion (burning fuel), neutralization (acid + base), respiration, slaking of lime (CaO + H2O -> Ca(OH)2 + heat), most combination reactions. Endothermic reactions absorb heat from the surroundings (temperature falls). Examples: photosynthesis, decomposition of calcium carbonate (CaCO3 -> CaO + CO2), melting ice, dissolving ammonium nitrate in water, electrolysis of water. The energy change is due to breaking bonds (requires energy) and forming bonds (releases energy). If energy released in bond formation > energy needed to break bonds, the reaction is exothermic. If energy needed > energy released, it is endothermic. Activation energy is the minimum energy required to start a reaction; catalysts lower this barrier.",
                "key_concepts": ["exothermic", "endothermic", "activation energy", "bond energy", "enthalpy", "catalyst", "heat of reaction"],
                "formulas": ["Delta H < 0 for exothermic, Delta H > 0 for endothermic"],
                "examples": ["Combustion of methane: CH4 + 2O2 -> CO2 + 2H2O + heat (exothermic)", "Photosynthesis: 6CO2 + 6H2O + light -> C6H12O6 + 6O2 (endothermic)", "Slaking of lime releases enough heat to boil water"],
                "experiment": "Measure temperature change: (1) Add CaO to water - temperature rises sharply (exothermic). (2) Dissolve NH4NO3 in water - temperature drops (endothermic). Record initial and final temperatures."
            },
            {
                "topic": "Oxidation-Reduction (Redox) Reactions",
                "sub_topic": "Electron Transfer in Chemical Reactions",
                "detailed_content": "Redox reactions involve simultaneous oxidation and reduction. Oxidation: addition of oxygen, removal of hydrogen, or loss of electrons. Reduction: removal of oxygen, addition of hydrogen, or gain of electrons. The substance oxidized is the reducing agent (donates electrons); the substance reduced is the oxidizing agent (accepts electrons). They always occur together - one cannot happen without the other. Examples: (1) 2Mg + O2 -> 2MgO (Mg oxidized, O2 reduced). (2) CuO + H2 -> Cu + H2O (CuO reduced, H2 oxidized). (3) Zn + CuSO4 -> ZnSO4 + Cu (Zn oxidized to Zn2+, Cu2+ reduced to Cu). Redox reactions are fundamental: combustion, respiration, photosynthesis, corrosion, batteries, and metal extraction all involve redox. In terms of electron transfer (modern definition): oxidation = loss of electrons (OIL - Oxidation Is Loss), reduction = gain of electrons (RIG - Reduction Is Gain).",
                "key_concepts": ["oxidation", "reduction", "redox", "oxidizing agent", "reducing agent", "electron transfer", "OIL RIG"],
                "formulas": [],
                "examples": ["Rusting: 4Fe -> 4Fe3+ + 12e- (oxidation); 3O2 + 12e- -> 6O2- (reduction)", "Battery: Zn -> Zn2+ + 2e- (anode, oxidation); Cu2+ + 2e- -> Cu (cathode, reduction)", "Bleaching: oxidizing agents remove color by oxidation"],
                "experiment": "Demonstrate redox: immerse zinc strip in CuSO4 solution. Zinc dissolves (oxidized), copper deposits (reduced). Solution color fades from blue to colorless as Cu2+ is removed."
            }
        ]
    },
    {
        "id": 3,
        "title": "Water",
        "definitions": {
            "Water": "A chemical compound of hydrogen and oxygen (H2O), essential for all living organisms; a universal solvent.",
            "Solution": "A homogeneous mixture of two or more substances; the component present in smaller amount is the solute, the larger is the solvent.",
            "Solute": "The substance that is dissolved in a solution (present in smaller amount).",
            "Solvent": "The substance in which the solute is dissolved (present in larger amount); water is the universal solvent.",
            "Solubility": "The maximum amount of solute (in grams) that can dissolve in 100 g of solvent at a given temperature to form a saturated solution.",
            "Saturated solution": "A solution that contains the maximum amount of solute that can dissolve at a given temperature; no more solute can dissolve.",
            "Unsaturated solution": "A solution that can dissolve more solute at a given temperature.",
            "Supersaturated solution": "A solution that contains more solute than a saturated solution at a given temperature (unstable).",
            "Concentrated solution": "A solution containing a large amount of solute relative to the solvent.",
            "Dilute solution": "A solution containing a small amount of solute relative to the solvent.",
            "Aqueous solution": "A solution in which water is the solvent.",
            "Crystallization": "The process of obtaining pure solid crystals from a solution by evaporation and cooling.",
            "Water of crystallization": "The fixed number of water molecules present in one formula unit of a salt (e.g., CuSO4.5H2O).",
            "Efflorescence": "The loss of water of crystallization to the atmosphere, causing a crystalline solid to become powdery.",
            "Deliquescence": "The absorption of moisture from the atmosphere by a substance, dissolving in it to form a solution (e.g., NaOH, CaCl2).",
            "Hygroscopic": "Absorbing moisture from the air without dissolving (e.g., concentrated H2SO4, quicklime).",
            "Hard water": "Water that does not lather easily with soap due to dissolved calcium and magnesium salts.",
            "Soft water": "Water that lathers easily with soap (contains little or no dissolved calcium/magnesium salts).",
            "Temporary hardness": "Hardness caused by dissolved calcium/magnesium bicarbonates; removed by boiling.",
            "Permanent hardness": "Hardness caused by dissolved calcium/magnesium chlorides/sulfates; not removed by boiling.",
            "Distillation": "A process of purifying water by boiling and condensing the vapor, removing dissolved solids and impurities.",
            "Potable water": "Water safe for drinking; must be colorless, odorless, free from pathogens and harmful dissolved substances."
        },
        "key_concepts": {
            "water_properties": "Colorless, odorless, tasteless liquid. Boiling point 100°C, freezing point 0°C at 1 atm. Maximum density at 4°C (1 g/cm3). Universal solvent. Amphoteric (acts as acid and base). High specific heat capacity.",
            "water_as_solvent": "Water dissolves more substances than any other liquid due to its polar nature. Ionic compounds dissociate into ions; polar covalent compounds dissolve by hydration. Non-polar substances (oil, grease) do not dissolve in water.",
            "solution_formation": "Solute particles are surrounded by solvent molecules (solvation/hydration in water). The process depends on temperature, stirring, and surface area of solute. Solubility generally increases with temperature for solids, decreases for gases.",
            "solubility_curve": "A graph showing how solubility changes with temperature. Most solids become more soluble as temperature rises (KNO3, sugar). Gases become less soluble as temperature rises (CO2 in warm soda).",
            "crystallization_process": "Heat a solution to dissolve maximum solute, filter to remove impurities, cool slowly to form pure crystals. Used to purify salts (copper sulfate, alum, sugar). Crystals have definite geometric shape and contain water of crystallization.",
            "hardness_causes": "Temporary: Ca(HCO3)2, Mg(HCO3)2 dissolved in water. Permanent: CaCl2, CaSO4, MgCl2, MgSO4. Hard water wastes soap (forms scum), reduces efficiency of boilers (scale formation).",
            "softening_methods": "Temporary hardness: boiling (decomposes bicarbonates), Clark's method (adding lime). Permanent hardness: washing soda (Na2CO3), ion-exchange resins, distillation. Modern: water softeners using zeolite.",
            "water_cycle": "Evaporation (oceans, lakes) -> condensation (clouds) -> precipitation (rain, snow) -> collection (rivers, groundwater). Purifies water naturally. Maintains Earth's water balance.",
            "pollution_of_water": "Causes: industrial waste, sewage, agricultural runoff (fertilizers, pesticides), oil spills, thermal pollution. Effects: waterborne diseases (cholera, typhoid), death of aquatic life, eutrophication (algal blooms).",
            "purification_methods": "Sedimentation (settling of solids), loading (adding alum), filtration (sand, charcoal), chlorination (killing germs), boiling, distillation (purest water). Municipal supply: coagulation -> sedimentation -> filtration -> chlorination.",
            "anomalous_expansion": "Water expands on freezing (ice is less dense than liquid water, so ice floats). Maximum density at 4°C. This protects aquatic life in winter (ice forms on top, water below stays at 4°C).",
            "importance_of_water": "Essential for life: solvent for biochemical reactions, transport of nutrients, temperature regulation, habitat, agriculture, industry, hygiene, energy (hydroelectric). Covers 71% of Earth's surface."
        },
        "notable_figures": [
            "Henry Cavendish (1731-1810) - discovered hydrogen, showed water is composed of hydrogen and oxygen (1781)",
            "Antoine Lavoisier (1743-1794) - named hydrogen and oxygen, confirmed water is a compound not an element",
            "Joseph Priestley (1733-1804) - discovered oxygen, contributed to understanding of water composition",
            "Nikola Tesla (1856-1943) - developed water power (hydroelectric) technologies"
        ],
        "important_events": [
            "1781 - Cavendish synthesized water by burning hydrogen in oxygen",
            "1783 - Lavoisier named hydrogen ('water-former') and oxygen, established water as a compound",
            "1800 - Nicholson and Carlisle decomposed water by electrolysis",
            "1899 - Water's maximum density at 4°C was precisely determined"
        ],
        "worked_examples": [
            {"topic": "Solubility", "question": "What is the difference between a saturated and an unsaturated solution?", "answer": "A saturated solution contains the maximum amount of solute that can dissolve at a given temperature. An unsaturated solution can dissolve more solute at that temperature."},
            {"topic": "Hard Water", "question": "Why does hard water not lather with soap? How can temporary hardness be removed?", "answer": "Hard water contains Ca2+ and Mg2+ ions that react with soap to form insoluble scum (calcium stearate) instead of lather. Temporary hardness is removed by boiling, which decomposes bicarbonates into insoluble carbonates."},
            {"topic": "Water of Crystallization", "question": "What happens when blue copper sulfate crystals are heated? Explain.", "answer": "Blue CuSO4.5H2O loses its water of crystallization on heating, turning into white anhydrous CuSO4 powder. On adding water, it turns blue again. This is a reversible change demonstrating water of crystallization."},
            {"topic": "Anomalous Expansion", "question": "Why does ice float on water? What is the significance of this?", "answer": "Ice is less dense than liquid water (water expands on freezing). This is significant because ice forms on the surface of lakes/rivers in winter, insulating the water below and allowing aquatic life to survive at 4°C."},
            {"topic": "Purification", "question": "How is water purified for municipal supply? Name the steps.", "answer": "Steps: (1) Coagulation (adding alum to clump impurities), (2) Sedimentation (settling), (3) Filtration (sand and charcoal), (4) Chlorination (killing germs). Distillation gives the purest water."}
        ],
        "exercises": [
            {"question": "Define solubility. How does temperature affect the solubility of solids and gases?", "answer": "Solubility is the maximum amount of solute that dissolves in 100 g of solvent at a given temperature. For most solids, solubility increases with temperature. For gases, solubility decreases with temperature."},
            {"question": "What is the difference between hard water and soft water? Give two causes of hardness.", "answer": "Hard water does not lather with soap (contains Ca2+/Mg2+ salts); soft water lathers easily. Causes: temporary (bicarbonates), permanent (chlorides, sulfates of Ca/Mg)."},
            {"question": "How is temporary hardness different from permanent hardness? How is each removed?", "answer": "Temporary: caused by bicarbonates, removed by boiling. Permanent: caused by chlorides/sulfates, removed by washing soda, ion-exchange, or distillation."},
            {"question": "What is water of crystallization? Give two examples of hydrated salts.", "answer": "Fixed number of water molecules in a salt's crystal structure. Examples: CuSO4.5H2O (blue vitriol), Na2CO3.10H2O (washing soda), FeSO4.7H2O (green vitriol)."},
            {"question": "Explain the anomalous expansion of water. Why is it important?", "answer": "Water expands on freezing (ice less dense than water). Maximum density at 4°C. Important because ice floats, insulating water below and protecting aquatic life in winter."},
            {"question": "Describe the process of crystallization. What is its use?", "answer": "Dissolve solute in hot solvent, filter, cool slowly to form pure crystals. Used to purify salts (CuSO4, alum, sugar) and obtain substances in pure crystalline form."},
            {"question": "What are the methods of purifying water for drinking? Which gives the purest water?", "answer": "Sedimentation, filtration, chlorination, boiling, distillation. Distillation gives the purest water (removes all dissolved solids and germs)."},
            {"question": "What is efflorescence? Give one example.", "answer": "Efflorescence is the loss of water of crystallization to the atmosphere, making crystals powdery. Example: washing soda (Na2CO3.10H2O) becomes powdery Na2CO3 on exposure to air."},
            {"question": "Why is water called the universal solvent? Are there substances it cannot dissolve?", "answer": "Water dissolves more substances than any other liquid due to its polar nature. It cannot dissolve non-polar substances like oil, grease, and fats."},
            {"question": "What causes water pollution? Name two waterborne diseases.", "answer": "Causes: industrial waste, sewage, agricultural runoff, oil spills. Waterborne diseases: cholera, typhoid, dysentery, hepatitis A."}
        ],
        "key_facts": [
            "Water covers about 71% of Earth's surface but only 2.5% is freshwater.",
            "Water has the highest specific heat capacity of all common substances (4.18 J/g°C).",
            "Ice is about 9% less dense than liquid water, which is why it floats.",
            "Seawater contains about 3.5% dissolved salts, mostly sodium chloride.",
            "The pH of pure water is 7 (neutral) at 25°C.",
            "Water expands by about 9% in volume when it freezes.",
            "A person can survive about 3 days without water but weeks without food.",
            "Heavy water (D2O) contains deuterium instead of ordinary hydrogen.",
            "Rainwater is naturally slightly acidic (pH ~5.6) due to dissolved CO2.",
            "The largest freshwater lake by volume is Lake Baikal in Russia."
        ],
        "enriched_topics": [
            {
                "topic": "Solutions and Solubility",
                "sub_topic": "Understanding Mixtures at the Molecular Level",
                "detailed_content": "A solution is a homogeneous mixture where solute particles (1-1000 nm) are uniformly distributed in a solvent. Water is the 'universal solvent' because its polar molecules can dissolve ionic compounds (by hydration - surrounding ions) and polar covalent compounds. Solubility depends on temperature, pressure (for gases), and the nature of solute and solvent ('like dissolves like'). Saturated solutions contain maximum dissolved solute; adding more causes precipitation. Supersaturated solutions (unstable) contain more than the saturation amount, achieved by careful cooling. Crystallization purifies solids: dissolve in hot solvent, filter, cool slowly to form pure crystals. Water of crystallization is the fixed water in crystal structure (e.g., CuSO4.5H2O). Hydrated salts can lose water (efflorescence) or absorb it (deliquescence). Solubility curves show how solubility changes with temperature - most solids increase, gases decrease.",
                "key_concepts": ["solution", "solute", "solvent", "solubility", "saturated", "unsaturated", "supersaturated", "crystallization", "hydration"],
                "formulas": ["Solubility = (mass of solute / mass of solvent) x 100 (g per 100 g solvent)"],
                "examples": ["Salt water: NaCl (solute) in H2O (solvent)", "Sugar dissolves in hot water faster than cold (increased solubility)", "CO2 in soda decreases as temperature rises (gas solubility)"],
                "experiment": "Prepare saturated solutions of KNO3 at different temperatures. Cool and observe crystallization. Plot a solubility curve (g/100g water vs temperature) to show increasing solubility with temperature."
            },
            {
                "topic": "Hard and Soft Water",
                "sub_topic": "Water Quality and Treatment",
                "detailed_content": "Hard water contains dissolved calcium and magnesium salts. Temporary hardness is caused by bicarbonates (Ca(HCO3)2, Mg(HCO3)2) and is removed by boiling: Ca(HCO3)2 -> CaCO3 (precipitate) + H2O + CO2. Permanent hardness is caused by chlorides and sulfates (CaCl2, CaSO4, MgCl2, MgSO4) and is not removed by boiling. Methods: (1) Washing soda (Na2CO3) precipitates Ca2+/Mg2+ as carbonates. (2) Ion-exchange resins replace Ca2+/Mg2+ with Na+ or H+. (3) Distillation removes all dissolved solids. (4) Zeolite (sodium aluminosilicate) exchanges Na+ for Ca2+/Mg2+. Hard water wastes soap (forms insoluble scum), reduces boiler efficiency (scale), and affects textile/dyeing industries. Soft water lathers easily with soap. Rainwater and distilled water are soft; river and seawater are hard.",
                "key_concepts": ["hard water", "soft water", "temporary hardness", "permanent hardness", "boiling", "washing soda", "ion-exchange", "scale", "scum"],
                "formulas": ["Ca(HCO3)2 -> CaCO3 + H2O + CO2 (by boiling)", "Ca2+ + Na2CO3 -> CaCO3 + 2Na+ (washing soda method)"],
                "examples": ["Soap forms scum in hard water instead of lather", "Kettles develop scale (CaCO3) from hard water", "Ion-exchange water softeners are used in homes and industries"],
                "experiment": "Test water samples (tap, distilled, seawater) with soap solution. Shake and observe lather formation. Distilled water lathers easily (soft); tap/seawater forms scum (hard). Boil tap water and retest to show temporary hardness removal."
            },
            {
                "topic": "Water Purification and Conservation",
                "sub_topic": "Ensuring Safe Drinking Water",
                "detailed_content": "Water purification removes impurities and pathogens. Natural purification: water cycle (evaporation, condensation, precipitation). Laboratory: distillation (purest water). Municipal supply: (1) Coagulation (alum clumps fine particles), (2) Sedimentation (settling), (3) Filtration (sand, gravel, charcoal removes suspended particles and odors), (4) Chlorination (kills bacteria and viruses). Boiling kills germs but doesn't remove dissolved solids. Water pollution comes from industrial waste, sewage, agricultural runoff (fertilizers, pesticides), oil spills, and thermal pollution. Effects: waterborne diseases (cholera, typhoid), eutrophication (excess nutrients cause algal blooms, depleting oxygen), death of aquatic life. Conservation: fix leaks, reduce usage, recycle water, protect water sources, treat wastewater before discharge. Rainwater harvesting collects and stores rain for later use.",
                "key_concepts": ["purification", "distillation", "chlorination", "filtration", "pollution", "eutrophication", "conservation", "rainwater harvesting", "potable water"],
                "formulas": [],
                "examples": ["Chlorine (Cl2) or bleaching powder kills waterborne pathogens", "Activated charcoal removes odors and organic impurities in filtration", "Eutrophication: excess nitrates/phosphates cause algal blooms in lakes"],
                "experiment": "Set up a simple water filter (gravel, sand, charcoal in a bottle). Pour muddy water through and observe clarification. Test before/after for turbidity. Discuss why additional chlorination is needed to kill germs."
            }
        ]
    },
    {
        "id": 4,
        "title": "Atomic Structure and Chemical Bonding",
        "definitions": {
            "Atom": "The smallest particle of an element that can take part in a chemical reaction. Consists of a nucleus (protons + neutrons) and electrons.",
            "Subatomic particles": "The three fundamental particles of an atom: protons, neutrons, and electrons.",
            "Proton": "A positively charged subatomic particle found in the nucleus. Charge = +1, mass = 1 amu.",
            "Neutron": "A neutral (no charge) subatomic particle found in the nucleus. Mass = 1 amu.",
            "Electron": "A negatively charged subatomic particle orbiting the nucleus. Charge = -1, mass = 1/1837 amu (negligible).",
            "Nucleus": "The dense central core of an atom containing protons and neutrons; contains almost all the atom's mass.",
            "Atomic number (Z)": "The number of protons in the nucleus of an atom. Determines the element's identity.",
            "Mass number (A)": "The total number of protons and neutrons in the nucleus (A = Z + N).",
            "Isotope": "Atoms of the same element with the same atomic number but different mass numbers (different number of neutrons).",
            "Electron configuration": "The distribution of electrons in different energy levels (shells) of an atom.",
            "Valence shell": "The outermost shell of an atom; electrons in this shell are valence electrons.",
            "Valence electron": "An electron in the outermost shell; determines the chemical properties and bonding of an element.",
            "Octet rule": "Atoms tend to gain, lose, or share electrons to achieve a stable configuration of 8 electrons in the valence shell (like noble gases).",
            "Ionic bond (Electrovalent bond)": "A bond formed by the complete transfer of electrons from one atom to another, resulting in oppositely charged ions held together by electrostatic attraction.",
            "Covalent bond": "A bond formed by the mutual sharing of electron pairs between two atoms.",
            "Single bond": "A covalent bond formed by sharing one pair of electrons (e.g., H-H, Cl-Cl).",
            "Double bond": "A covalent bond formed by sharing two pairs of electrons (e.g., O=O, C=O).",
            "Triple bond": "A covalent bond formed by sharing three pairs of electrons (e.g., N≡N).",
            "Cation": "A positively charged ion formed by loss of electrons (e.g., Na+, Ca2+).",
            "Anion": "A negatively charged ion formed by gain of electrons (e.g., Cl-, O2-).",
            "Lone pair": "A pair of valence electrons not involved in bonding.",
            "Coordinate bond (Dative bond)": "A covalent bond where both shared electrons come from one atom (the donor).",
            "Metallic bond": "A bond formed by the attraction between metal cations and a 'sea' of delocalized electrons."
        },
        "key_concepts": {
            "atomic_model": "Modern atomic model: nucleus (protons + neutrons) at center, electrons in shells/orbitals around it. Rutherford discovered the nucleus (1911); Bohr proposed fixed energy levels (1913); quantum mechanical model describes orbitals.",
            "subatomic_properties": "Proton: charge +1.6 x 10^-19 C, mass 1.67 x 10^-27 kg (1 amu), in nucleus. Neutron: no charge, mass ~1 amu, in nucleus. Electron: charge -1.6 x 10^-19 C, mass 9.11 x 10^-31 kg (1/1837 amu), in shells. Atom is electrically neutral (protons = electrons).",
            "atomic_mass_number": "Atomic number (Z) = number of protons = number of electrons (in neutral atom). Mass number (A) = protons + neutrons. Number of neutrons = A - Z. Example: 23Na: Z=11, A=23, protons=11, neutrons=12, electrons=11.",
            "electron_shells": "Shells labeled K, L, M, N... or n=1, 2, 3, 4... Maximum electrons per shell = 2n2. K=2, L=8, M=18, N=32. Outermost shell holds max 8 (octet). Electrons fill lower energy shells first.",
            "electron_configuration_examples": "H (1): 1. He (2): 2. Li (3): 2,1. O (8): 2,6. Na (11): 2,8,1. Cl (17): 2,8,7. Ca (20): 2,8,8,2. Valence electrons determine reactivity and bonding.",
            "isotopes": "Same element, same Z, different A (different neutrons). Chemical properties identical (same electrons); physical properties differ (mass). Examples: 1H, 2H (deuterium), 3H (tritium); 35Cl, 37Cl; 12C, 14C (radioactive). Uses: 14C dating, 131I medical, 60Co cancer treatment.",
            "ionic_bond_formation": "Formed between metals and non-metals. Metal loses electrons (becomes cation), non-metal gains electrons (becomes anion). Electrostatic attraction holds ions. Example: Na + Cl -> Na+ + Cl- -> NaCl. High melting/boiling points, soluble in water, conduct electricity when molten/dissolved.",
            "covalent_bond_formation": "Formed between non-metals. Atoms share electron pairs to achieve octet. Example: H2 (H-H), Cl2 (Cl-Cl), H2O (H-O-H), CH4 (C shares 4 pairs). Can be single, double, or triple. Lower melting/boiling points, often insoluble in water, do not conduct electricity.",
            "octet_rule": "Atoms react to achieve 8 electrons in valence shell (stable noble gas configuration). Metals lose electrons (form cations), non-metals gain (form anions) or share (covalent). Exceptions: H and He (duet, 2 electrons), some elements with expanded octet (PCl5, SF6).",
            "properties_ionic_vs_covalent": "Ionic: high m.p./b.p., hard and brittle, soluble in water, conduct electricity (molten/aqueous), form crystals. Covalent: low m.p./b.p., soft, often insoluble in water (soluble in organic solvents), do not conduct, exist as molecules.",
            "polar_vs_nonpolar": "Polar covalent: unequal sharing (different electronegativity, e.g., H-Cl, H2O). Nonpolar covalent: equal sharing (same atoms, e.g., H2, Cl2, O2). Polar molecules have partial charges (dipoles).",
            "coordinate_bond": "Both shared electrons come from one atom (donor). Example: NH4+ (N donates lone pair to H+), H3O+ (O donates to H+), CO. Once formed, it is identical to a covalent bond.",
            "metallic_bonding": "Metal atoms release valence electrons into a 'sea' of delocalized electrons surrounding positive metal ions. Explains: electrical conductivity, malleability, ductility, luster, high melting points of metals."
        },
        "notable_figures": [
            "J.J. Thomson (1856-1940) - discovered the electron (1897), plum pudding model",
            "Ernest Rutherford (1871-1937) - discovered the nucleus (1911), gold foil experiment",
            "Niels Bohr (1885-1962) - proposed fixed energy levels for electrons (1913), Bohr model",
            "James Chadwick (1891-1974) - discovered the neutron (1932)",
            "Erwin Schrödinger (1887-1961) - quantum mechanical model of the atom (1926)",
            "Dmitri Mendeleev (1834-1907) - periodic table based on atomic mass"
        ],
        "important_events": [
            "1897 - J.J. Thomson discovered the electron using cathode ray tubes",
            "1911 - Rutherford's gold foil experiment revealed the atomic nucleus",
            "1913 - Bohr proposed his model with fixed electron energy levels",
            "1919 - Rutherford discovered the proton",
            "1932 - Chadwick discovered the neutron, completing the picture of atomic structure"
        ],
        "worked_examples": [
            {"topic": "Atomic Structure", "question": "An atom has atomic number 17 and mass number 35. How many protons, neutrons, and electrons does it have?", "answer": "Protons = atomic number = 17. Electrons = 17 (neutral atom). Neutrons = mass number - atomic number = 35 - 17 = 18. This is chlorine (35Cl)."},
            {"topic": "Electron Configuration", "question": "Write the electron configuration of sodium (Z=11) and chlorine (Z=17). How do they form NaCl?", "answer": "Na: 2,8,1 (1 valence electron). Cl: 2,8,7 (7 valence electrons). Na loses 1 electron -> Na+ (2,8). Cl gains 1 electron -> Cl- (2,8,8). Electrostatic attraction forms ionic bond: NaCl."},
            {"topic": "Isotopes", "question": "What are isotopes? Give an example and explain why they have similar chemical properties.", "answer": "Isotopes are atoms of the same element with same protons but different neutrons. Example: 35Cl and 37Cl. They have similar chemical properties because chemical behavior depends on electrons (same number), which is determined by protons (same atomic number)."},
            {"topic": "Covalent Bonding", "question": "How is a covalent bond formed in a chlorine molecule (Cl2)?", "answer": "Each Cl atom has 7 valence electrons and needs 1 more to complete its octet. Two Cl atoms share one pair of electrons, forming a single covalent bond (Cl-Cl). Both atoms achieve a stable octet configuration."},
            {"topic": "Octet Rule", "question": "Why do noble gases not form chemical bonds easily?", "answer": "Noble gases (He, Ne, Ar, etc.) already have a complete octet (8 electrons in valence shell, except He with 2). They are stable and have no tendency to gain, lose, or share electrons, so they are chemically inert."}
        ],
        "exercises": [
            {"question": "Name the three subatomic particles and state their charge and location in the atom.", "answer": "Proton (+1 charge, in nucleus), Neutron (no charge, in nucleus), Electron (-1 charge, in shells/orbitals around nucleus)."},
            {"question": "Define atomic number and mass number. How are they related?", "answer": "Atomic number (Z) = number of protons. Mass number (A) = protons + neutrons. Relationship: A = Z + N (where N = number of neutrons)."},
            {"question": "What are isotopes? Why do isotopes of an element have similar chemical properties?", "answer": "Isotopes have the same atomic number (protons) but different mass numbers (neutrons). Similar chemical properties because chemical behavior depends on electrons, which are the same (determined by protons)."},
            {"question": "Write the electron configuration of: (a) Oxygen (Z=8) (b) Calcium (Z=20). How many valence electrons does each have?", "answer": "(a) O: 2,6 (6 valence electrons). (b) Ca: 2,8,8,2 (2 valence electrons)."},
            {"question": "Differentiate between an ionic bond and a covalent bond. Give one example of each.", "answer": "Ionic: transfer of electrons (metal + non-metal), e.g., NaCl. Covalent: sharing of electrons (non-metal + non-metal), e.g., H2O, Cl2."},
            {"question": "Explain the formation of an ionic bond in magnesium chloride (MgCl2).", "answer": "Mg (2,8,2) loses 2 electrons -> Mg2+ (2,8). Each Cl (2,8,7) gains 1 electron -> Cl- (2,8,8). Two Cl- ions attract one Mg2+ ion electrostatically: MgCl2."},
            {"question": "What is the octet rule? Why is it important in chemical bonding?", "answer": "Atoms tend to gain, lose, or share electrons to achieve 8 electrons in their valence shell (noble gas configuration). It explains why and how atoms bond to become stable."},
            {"question": "List four differences between ionic and covalent compounds.", "answer": "Ionic: high m.p./b.p., soluble in water, conduct electricity (molten/aqueous), hard/brittle. Covalent: low m.p./b.p., often insoluble in water, do not conduct, soft."},
            {"question": "What is a coordinate bond? Give one example.", "answer": "A covalent bond where both shared electrons come from one atom (donor). Example: NH4+ (ammonium ion - N donates lone pair to H+), H3O+ (hydronium ion)."},
            {"question": "Why do metals conduct electricity? Explain in terms of metallic bonding.", "answer": "Metals have a 'sea' of delocalized valence electrons that move freely through the metal lattice. These free electrons carry electric current, making metals good conductors."}
        ],
        "key_facts": [
            "The nucleus contains 99.9% of the atom's mass but only 1/100,000 of its volume.",
            "If an atom were the size of a football stadium, the nucleus would be a marble at the center.",
            "J.J. Thomson discovered the electron in 1897 using cathode ray experiments.",
            "Rutherford's gold foil experiment (1911) showed that atoms have a small, dense, positively charged nucleus.",
            "The neutron was the last of the three subatomic particles to be discovered (Chadwick, 1932).",
            "Hydrogen has three isotopes: protium (1H), deuterium (2H), and tritium (3H, radioactive).",
            "Noble gases have complete octets and are chemically inert (except under extreme conditions).",
            "The maximum number of electrons in a shell is given by 2n2 (K=2, L=8, M=18, N=32).",
            "Ionic compounds form crystal lattices, not discrete molecules.",
            "Water (H2O) is a polar covalent molecule, which explains its unique properties (high boiling point, solvent ability)."
        ],
        "enriched_topics": [
            {
                "topic": "Atomic Structure: From Thomson to Quantum Model",
                "sub_topic": "The Evolution of Atomic Theory",
                "detailed_content": "The understanding of atomic structure evolved through key experiments. J.J. Thomson (1897) discovered the electron using cathode ray tubes, proposing the 'plum pudding' model (electrons embedded in positive charge). Rutherford (1911) fired alpha particles at gold foil; most passed through, but some deflected, revealing a small, dense, positively charged nucleus. His model had electrons orbiting the nucleus like planets. Bohr (1913) improved this by proposing fixed energy levels (shells) where electrons orbit without radiating energy; electrons jump between levels by absorbing/emitting energy. Limitations of Bohr's model led to the quantum mechanical model (Schrödinger, 1926), where electrons exist in probability clouds (orbitals) rather than fixed paths. Chadwick (1932) discovered the neutron, completing the picture: atoms have a nucleus (protons + neutrons) surrounded by electrons in orbitals. Modern atoms are mostly empty space with a dense nucleus.",
                "key_concepts": ["Thomson", "Rutherford", "Bohr", "quantum model", "nucleus", "electron shells", "orbitals", "alpha scattering"],
                "formulas": [],
                "examples": ["Rutherford's gold foil: 1 in 8000 alpha particles bounced back, proving a dense nucleus", "Bohr's model explains hydrogen emission spectrum (discrete lines)", "Quantum model describes s, p, d, f orbitals with different shapes"],
                "experiment": "Simulate Rutherford's gold foil experiment: fire particles at a thin barrier. Most pass through (empty space), some deflect (nucleus). This demonstrates the nuclear model of the atom."
            },
            {
                "topic": "Chemical Bonding: Ionic and Covalent",
                "sub_topic": "How Atoms Combine to Form Compounds",
                "detailed_content": "Atoms bond to achieve stable electron configurations (octet rule). Ionic bonding: transfer of electrons from metal to non-metal, forming cations and anions held by electrostatic attraction. Example: Na (2,8,1) loses 1e- -> Na+; Cl (2,8,7) gains 1e- -> Cl-; Na+ and Cl- attract to form NaCl. Ionic compounds have high melting points, are hard/brittle, soluble in water, and conduct electricity when molten/dissolved. Covalent bonding: sharing of electron pairs between non-metals. Single (1 pair, H-H), double (2 pairs, O=O), triple (3 pairs, N≡N). Covalent compounds have lower melting points, are often soft, may be insoluble in water, and do not conduct electricity. Polar covalent bonds (unequal sharing, e.g., H-Cl) create dipoles; nonpolar (equal sharing, e.g., Cl2) do not. Coordinate bonds form when one atom donates both electrons (NH4+, H3O+). Metallic bonding: delocalized electrons in a 'sea' explain conductivity, malleability, and luster of metals.",
                "key_concepts": ["ionic bond", "covalent bond", "octet rule", "cation", "anion", "electron transfer", "electron sharing", "polar", "nonpolar", "coordinate bond"],
                "formulas": [],
                "examples": ["NaCl: ionic (Na+ Cl-), high m.p. 801°C, conducts when dissolved", "H2O: polar covalent, bent shape, high m.p. for covalent (0°C)", "CH4: nonpolar covalent, tetrahedral, gas at room temperature"],
                "experiment": "Test conductivity: dissolve NaCl in water (conducts - ionic), dissolve sugar in water (does not conduct - covalent). Melt wax (low m.p. - covalent) vs. heat salt (high m.p. - ionic). Compare properties."
            },
            {
                "topic": "Isotopes and Their Applications",
                "sub_topic": "Variations Within an Element",
                "detailed_content": "Isotopes are atoms of the same element with the same number of protons but different numbers of neutrons, giving different mass numbers. They have identical chemical properties (same electron configuration) but different physical properties (mass, density, nuclear stability). Examples: Hydrogen - protium (1H, 0 neutrons), deuterium (2H, 1 neutron), tritium (3H, 2 neutrons, radioactive). Carbon - 12C (6 neutrons, stable), 13C (7 neutrons, stable), 14C (8 neutrons, radioactive). Chlorine - 35Cl (75.77%), 37Cl (24.23%); atomic mass 35.45 is the weighted average. Applications: 14C dating (archaeology, up to 50,000 years), 131I (thyroid diagnosis/treatment), 60Co (cancer radiotherapy), 235U (nuclear fuel), heavy water (D2O) in nuclear reactors. Isotopes are detected using mass spectrometry. Some isotopes are stable; others are radioactive (unstable nuclei emit radiation).",
                "key_concepts": ["isotopes", "mass number", "radioactive isotopes", "stable isotopes", "atomic mass", "mass spectrometry", "radiocarbon dating", "heavy water"],
                "formulas": ["Atomic mass = (mass1 x abundance1 + mass2 x abundance2) / 100"],
                "examples": ["14C dating: measure 14C/12C ratio to determine age of organic material", "35Cl and 37Cl give chlorine atomic mass 35.45", "Heavy water (D2O) moderates neutrons in nuclear reactors"],
                "experiment": "Use a mass spectrometer simulation to separate isotopes by mass. Calculate the average atomic mass of an element from isotope masses and abundances (e.g., chlorine: 35 x 75.77 + 37 x 24.23 = 35.45)."
            }
        ]
    },
    {
        "id": 5,
        "title": "The Periodic Table",
        "definitions": {
            "Periodic table": "A tabular arrangement of elements in order of increasing atomic number, grouping elements with similar properties together.",
            "Period": "A horizontal row in the periodic table. There are 7 periods. Elements in a period have the same number of electron shells.",
            "Group": "A vertical column in the periodic table. There are 18 groups. Elements in a group have the same number of valence electrons and similar chemical properties.",
            "Periodicity": "The recurrence of similar properties at regular intervals when elements are arranged by atomic number.",
            "Metal": "An element that is typically shiny, malleable, ductile, and a good conductor of heat and electricity (left side of periodic table).",
            "Non-metal": "An element that is typically dull, brittle, and a poor conductor (right side of periodic table).",
            "Metalloid": "An element with properties intermediate between metals and non-metals (e.g., Si, Ge, As).",
            "Noble gases": "Group 18 elements (He, Ne, Ar, Kr, Xe, Rn) with complete valence shells; chemically inert.",
            "Alkali metals": "Group 1 elements (Li, Na, K, Rb, Cs, Fr) with 1 valence electron; highly reactive.",
            "Alkaline earth metals": "Group 2 elements (Be, Mg, Ca, Sr, Ba, Ra) with 2 valence electrons; reactive.",
            "Halogens": "Group 17 elements (F, Cl, Br, I, At) with 7 valence electrons; highly reactive non-metals.",
            "Transition metals": "Elements in groups 3-12; have variable valency and form colored compounds.",
            "Atomic radius": "The distance from the nucleus to the outermost electron shell. Measured in picometers (pm) or angstroms (Å).",
            "Ionization energy": "The energy required to remove the most loosely bound electron from a gaseous atom.",
            "Electron affinity": "The energy change when an electron is added to a gaseous atom to form a negative ion.",
            "Electronegativity": "The tendency of an atom to attract a shared pair of electrons in a chemical bond.",
            "Döbereiner's triads": "Groups of three elements with similar properties where the atomic mass of the middle element is approximately the average of the other two.",
            "Newland's law of octaves": "When elements are arranged by atomic mass, every eighth element has properties similar to the first (like musical octaves).",
            "Mendeleev's periodic law": "The properties of elements are a periodic function of their atomic masses.",
            "Modern periodic law": "The properties of elements are a periodic function of their atomic numbers."
        },
        "key_concepts": {
            "modern_periodic_table": "Arranged by increasing atomic number (not mass). 7 periods (rows), 18 groups (columns). Elements in the same group have similar properties (same valence electrons). Metals on left, non-metals on right, metalloids along the staircase (B, Si, Ge, As, Sb, Te).",
            "periodic_trends_atomic_radius": "Down a group: increases (more shells). Across a period (left to right): decreases (greater nuclear charge pulls electrons closer). Largest: Francium (bottom left). Smallest: Helium (top right).",
            "periodic_trends_ionization_energy": "Down a group: decreases (electrons farther from nucleus, easier to remove). Across a period: increases (greater nuclear charge, harder to remove). Noble gases have highest (stable octet).",
            "periodic_trends_electronegativity": "Down a group: decreases. Across a period: increases. Fluorine is the most electronegative (4.0). Noble gases have no electronegativity (no bonding).",
            "group_1_alkali_metals": "1 valence electron, very reactive, soft, low density, react vigorously with water (2Na + 2H2O -> 2NaOH + H2), form +1 ions, stored under oil. Reactivity increases down the group (Li < Na < K < Rb < Cs).",
            "group_17_halogens": "7 valence electrons, very reactive non-metals, exist as diatomic molecules (F2, Cl2, Br2, I2), form -1 ions, react with metals to form salts (NaCl, KBr). Reactivity decreases down the group (F > Cl > Br > I).",
            "group_18_noble_gases": "Complete valence shell (2 for He, 8 for others), chemically inert, monatomic, low boiling points, used in lighting (Ne signs), welding (Ar shield), balloons (He). Xenon and krypton can form compounds under extreme conditions.",
            "mendeleev_contributions": "Mendeleev (1869) arranged 63 known elements by atomic mass, left gaps for undiscovered elements (predicted Ga, Sc, Ge - 'eka-aluminium, eka-boron, eka-silicon'), corrected atomic masses. Limitation: couldn't explain position of isotopes, hydrogen, or lanthanides/actinides.",
            "modern_vs_mendeleev": "Mendeleev: based on atomic mass, had anomalies (isotopes, inverted pairs). Modern (Moseley, 1913): based on atomic number, resolves all anomalies, includes noble gases, separates lanthanides/actinides.",
            "döbereiner_newlands": "Döbereiner (1817): triads (Li, Na, K; Ca, Sr, Ba) - middle atomic mass = average of others. Newland (1865): law of octaves - every 8th element similar. Both limited to known elements, failed for heavier elements. Precursors to modern periodic table.",
            "transition_metals": "Groups 3-12, fill d-orbitals. Variable valency (Fe2+, Fe3+; Cu+, Cu2+), form colored compounds (Cu2+ blue, Fe3+ yellow), good catalysts (Fe in Haber, Ni in hydrogenation), high melting points, malleable, ductile, good conductors.",
            "metalloids_properties": "B, Si, Ge, As, Sb, Te. Intermediate properties: semi-conductors (Si, Ge used in electronics), brittle solids, moderate conductivity increasing with temperature. Form amphoteric oxides."
        },
        "notable_figures": [
            "Johann Döbereiner (1780-1849) - proposed triads (1817), early attempt at classification",
            "John Newlands (1837-1898) - law of octaves (1865), noticed periodicity",
            "Dmitri Mendeleev (1834-1907) - created the periodic table (1869), predicted undiscovered elements",
            "Henry Moseley (1887-1915) - established atomic number as the basis of periodicity (1913)",
            "Lothar Meyer (1830-1895) - independently developed a periodic table around the same time as Mendeleev"
        ],
        "important_events": [
            "1817 - Döbereiner proposed triads, the first attempt at element classification",
            "1865 - Newlands proposed the law of octaves",
            "1869 - Mendeleev published his periodic table, predicting properties of undiscovered elements",
            "1898 - Discovery of noble gases (Ar, He, Ne, Kr, Xe) led to a new group",
            "1913 - Moseley showed that atomic number (not mass) is the correct basis for the periodic table"
        ],
        "worked_examples": [
            {"topic": "Periodic Trends", "question": "Which has a larger atomic radius: Na or K? Explain.", "answer": "K (potassium) has a larger atomic radius than Na (sodium). Both are in Group 1, but K is below Na (period 4 vs period 3). Down a group, atomic radius increases because additional electron shells are added."},
            {"topic": "Group Properties", "question": "Why are alkali metals stored under kerosene oil?", "answer": "Alkali metals (Li, Na, K) are highly reactive - they react vigorously with oxygen and moisture in air, and explosively with water. Storing under kerosene oil prevents contact with air and water, preventing unwanted reactions."},
            {"topic": "Periodic Law", "question": "What is the difference between Mendeleev's periodic law and the modern periodic law?", "answer": "Mendeleev: properties are a periodic function of atomic masses. Modern (Moseley): properties are a periodic function of atomic numbers. The modern law resolves anomalies like isotopes and inverted pairs in Mendeleev's table."},
            {"topic": "Electronegativity", "question": "Which is more electronegative: F or Cl? Explain the trend.", "answer": "F (fluorine) is more electronegative than Cl (chlorine). Both are in Group 17, but F is above Cl. Electronegativity decreases down a group because atomic size increases, so the nucleus has less pull on bonding electrons. F is the most electronegative element (4.0)."},
            {"topic": "Noble Gases", "question": "Why are noble gases chemically inert? Give one use of each of two noble gases.", "answer": "Noble gases have complete valence shells (2 for He, 8 for others), so they have no tendency to gain, lose, or share electrons. Uses: He - filling balloons (lighter than air, non-flammable); Ar - welding shield (inert atmosphere); Ne - advertising signs (glows red-orange)."}
        ],
        "exercises": [
            {"question": "What is the modern periodic law? How does it differ from Mendeleev's periodic law?", "answer": "Modern: properties are a periodic function of atomic numbers. Mendeleev: properties are a periodic function of atomic masses. Modern law resolves anomalies (isotopes, inverted pairs) and is more accurate."},
            {"question": "How many periods and groups are in the modern periodic table? What do elements in the same period/group have in common?", "answer": "7 periods, 18 groups. Same period: same number of electron shells. Same group: same number of valence electrons, similar chemical properties."},
            {"question": "Explain the trend in atomic radius across a period and down a group.", "answer": "Across a period (L->R): decreases (increased nuclear charge pulls electrons closer). Down a group: increases (more electron shells added)."},
            {"question": "Why does reactivity of alkali metals increase down the group, but reactivity of halogens decrease?", "answer": "Alkali metals: reactivity increases down the group because the outer electron is farther from the nucleus (easier to lose). Halogens: reactivity decreases down the group because the nucleus has less pull on incoming electrons (harder to gain)."},
            {"question": "Name the groups to which the following belong: (a) Na (b) Cl (c) Ne (d) Ca.", "answer": "(a) Na - Group 1 (alkali metals). (b) Cl - Group 17 (halogens). (c) Ne - Group 18 (noble gases). (d) Ca - Group 2 (alkaline earth metals)."},
            {"question": "What are metalloids? Give two examples and one use.", "answer": "Metalloids have properties between metals and non-metals. Examples: Silicon (Si), Germanium (Ge). Use: semiconductors in electronics (computer chips, solar cells)."},
            {"question": "What are the properties of transition metals? Give two examples.", "answer": "Variable valency, form colored compounds, good catalysts, high melting points, malleable, ductile, good conductors. Examples: Iron (Fe), Copper (Cu), Zinc (Zn), Silver (Ag)."},
            {"question": "Why is fluorine the most electronegative element?", "answer": "Fluorine is small (period 2) with high nuclear charge and 7 valence electrons (needs 1 more for octet). It has the strongest tendency to attract bonding electrons. Electronegativity decreases down the group and across from left to right."},
            {"question": "What were the contributions of Döbereiner and Newlands to the development of the periodic table?", "answer": "Döbereiner: triads (groups of 3 with middle atomic mass = average of others). Newlands: law of octaves (every 8th element similar). Both were early attempts that recognized periodicity but had limitations."},
            {"question": "Name two noble gases and give one use of each.", "answer": "Helium (He) - filling balloons/airships (light, non-flammable). Argon (Ar) - welding shield (inert). Neon (Ne) - advertising signs (glows). Xenon (Xe) - high-intensity lamps."}
        ],
        "key_facts": [
            "Mendeleev's periodic table (1869) was based on atomic mass; the modern table (1913) is based on atomic number.",
            "Mendeleev left gaps for undiscovered elements and accurately predicted their properties (Ga, Sc, Ge).",
            "Henry Moseley's work (1913) established atomic number as the fundamental property for classification.",
            "There are 118 known elements; 94 occur naturally, the rest are synthetic.",
            "Hydrogen is unique - it can be placed in Group 1 (like alkali metals) or Group 17 (like halogens).",
            "Francium is the most reactive metal; fluorine is the most reactive non-metal.",
            "Noble gases were the last group to be added to the periodic table (late 1890s).",
            "The periodic table is the most important chart in chemistry - it organizes all known elements.",
            "Oganesson (element 118) is the heaviest known element, named after physicist Yuri Oganessian.",
            "Mercury (Hg) and bromine (Br) are the only two elements that are liquid at room temperature."
        ],
        "enriched_topics": [
            {
                "topic": "Development of the Periodic Table",
                "sub_topic": "From Triads to the Modern Table",
                "detailed_content": "The periodic table evolved through several stages. Döbereiner (1817) identified triads - groups of three elements with similar properties where the middle element's atomic mass was the average of the other two (Li, Na, K; Ca, Sr, Ba). Newlands (1865) proposed the law of octaves - arranging elements by atomic mass, every eighth element had similar properties (like musical notes). This worked for light elements but failed for heavier ones. Mendeleev (1869) made the breakthrough: he arranged 63 known elements by atomic mass, grouping by similar properties, and left gaps for undiscovered elements. He predicted properties of 'eka-aluminium' (gallium), 'eka-boron' (scandium), and 'eka-silicon' (germanium) - all later discovered with properties matching his predictions. Limitations: couldn't place isotopes, hydrogen, or explain inverted pairs (Te-I, Co-Ni). Moseley (1913) discovered that X-ray spectra depended on atomic number, not mass. The modern periodic table arranges elements by atomic number, resolving all anomalies. Noble gases (discovered 1890s) were added as Group 18.",
                "key_concepts": ["Döbereiner", "Newlands", "Mendeleev", "Moseley", "triads", "octaves", "atomic number", "periodic law", "predictions"],
                "formulas": [],
                "examples": ["Mendeleev predicted eka-aluminium (gallium): density 5.9, oxide M2O3 - discovered 1875, matched perfectly", "Newlands' octaves worked for Li, Be, B, C, N, O, F, Na, Mg but failed beyond calcium", "Moseley's X-ray experiments showed Z (atomic number) is fundamental, not A (mass)"],
                "experiment": "Create a 'periodic table' of everyday objects (coins, buttons) arranged by properties. Leave gaps for 'undiscovered' items and predict their properties - demonstrating Mendeleev's method of classification and prediction."
            },
            {
                "topic": "Periodic Trends and Properties",
                "sub_topic": "Predicting Element Behavior",
                "detailed_content": "Periodic trends allow prediction of element properties. Atomic radius: decreases across a period (increased nuclear charge pulls electrons closer), increases down a group (more shells). Ionization energy: energy to remove an electron - increases across a period (harder to remove with greater nuclear charge), decreases down a group (electrons farther from nucleus). Electron affinity: energy released when adding an electron - generally increases across a period (more attraction), decreases down a group. Electronegativity: tendency to attract bonding electrons - increases across a period, decreases down a group (F = 4.0, highest). These trends explain reactivity: alkali metals (Group 1) are most reactive metals (low ionization energy, lose electrons easily); halogens (Group 17) are most reactive non-metals (high electronegativity, gain electrons easily); noble gases (Group 18) are inert (complete octet, high ionization energy). Metallic character decreases across a period, increases down a group.",
                "key_concepts": ["atomic radius", "ionization energy", "electron affinity", "electronegativity", "metallic character", "reactivity", "periodic trend", "nuclear charge"],
                "formulas": [],
                "examples": ["Na has lower ionization energy than Mg (easier to lose electron, more reactive metal)", "F has higher electronegativity than Cl (stronger pull on bonding electrons)", "K is more reactive than Na (lower ionization energy, electron easier to lose)"],
                "experiment": "Test reactivity of alkali metals: drop Li, Na, K separately in water. Observe increasing violence (Li fizzes, Na melts and moves, K ignites). This demonstrates increasing reactivity down Group 1."
            },
            {
                "topic": "Groups of Elements: Alkali Metals, Halogens, and Noble Gases",
                "sub_topic": "Understanding Element Families",
                "detailed_content": "Elements in the same group share chemical properties due to the same valence electron configuration. Alkali metals (Group 1: Li, Na, K, Rb, Cs, Fr): 1 valence electron, soft, low density, highly reactive, react with water to form alkaline solutions (2Na + 2H2O -> 2NaOH + H2), form +1 ions, stored under oil. Reactivity increases down the group. Alkaline earth metals (Group 2: Be, Mg, Ca, Sr, Ba, Ra): 2 valence electrons, harder and less reactive than Group 1, form +2 ions, react with water (Ca reacts slowly, Mg with steam). Halogens (Group 17: F, Cl, Br, I, At): 7 valence electrons, diatomic molecules, highly reactive non-metals, form -1 ions (halides), react with metals to form salts (2Na + Cl2 -> 2NaCl). Reactivity decreases down the group (F most reactive). Noble gases (Group 18: He, Ne, Ar, Kr, Xe, Rn): complete valence shell, chemically inert, monatomic, low boiling points, used in lighting, welding, balloons. Xe and Kr can form compounds under extreme conditions (XeF4, XeF6).",
                "key_concepts": ["alkali metals", "alkaline earth metals", "halogens", "noble gases", "valence electrons", "reactivity trend", "ionic compounds", "diatomic"],
                "formulas": ["2Na + 2H2O -> 2NaOH + H2 (alkali metal + water)", "2Na + Cl2 -> 2NaCl (halogen + metal)"],
                "examples": ["NaCl (table salt) formed from reactive Na and Cl2", "He fills balloons (light, non-flammable); Ar shields welding (inert)", "F2 is the most reactive halogen; I2 is the least reactive (solid at room temp)"],
                "experiment": "Demonstrate halogen displacement: add Cl2 water to KBr solution - bromine is displaced (solution turns orange). Cl2 + 2KBr -> 2KCl + Br2. Shows Cl is more reactive than Br (higher in Group 17)."
            }
        ]
    },
    {
        "id": 6,
        "title": "Study of the First Element - Hydrogen",
        "definitions": {
            "Hydrogen": "The first and lightest element in the periodic table (H, atomic number 1). Most abundant element in the universe. Colorless, odorless, tasteless, highly flammable gas.",
            "Dihydrogen (H2)": "The molecular form of hydrogen; a diatomic gas consisting of two hydrogen atoms bonded together.",
            "Nascent hydrogen": "Hydrogen at the moment of its generation (atomic hydrogen); more reactive than molecular hydrogen.",
            "Occurrence": "The natural presence of an element. Hydrogen occurs free in the universe but combined on Earth (in water, organic compounds).",
            "Laboratory preparation": "Preparation of a substance in a laboratory setting, usually from readily available chemicals.",
            "Catalyst": "A substance that increases the rate of a chemical reaction without being consumed.",
            "Oxidation": "Addition of oxygen or removal of hydrogen; loss of electrons.",
            "Reduction": "Removal of oxygen or addition of hydrogen; gain of electrons.",
            "Redox reaction": "A reaction involving simultaneous oxidation and reduction.",
            "Oxidizing agent": "A substance that oxidizes another substance and is itself reduced.",
            "Reducing agent": "A substance that reduces another substance and is itself oxidized.",
            "Water gas": "A mixture of carbon monoxide and hydrogen (CO + H2) used as a fuel and feedstock.",
            "Synthesis gas (Syngas)": "A mixture of CO and H2 used to synthesize methanol and hydrocarbons.",
            "Hydrogenation": "The addition of hydrogen to unsaturated compounds (e.g., oils to fats) in the presence of a catalyst.",
            "Fuel cell": "A device that converts chemical energy from hydrogen and oxygen directly into electricity.",
            "Atomic hydrogen": "Single hydrogen atoms (H), highly reactive, formed by dissociation of H2 at high temperature.",
            "Heavy hydrogen (Deuterium)": "An isotope of hydrogen with one proton and one neutron (2H or D); used in heavy water (D2O).",
            "Metallic hydrogen": "A metallic phase of hydrogen formed under extreme pressure, theorized to exist in Jupiter's core.",
            "Hydride": "A compound of hydrogen with a less electronegative element (e.g., NaH, CaH2).",
            "Hydrogen bond": "A weak attractive force between a hydrogen atom bonded to an electronegative atom and another electronegative atom."
        },
        "key_concepts": {
            "hydrogen_position": "Hydrogen is unique - placed in Group 1 (like alkali metals: 1 valence electron, forms H+ ion) and Group 17 (like halogens: diatomic H2, forms H- hydride, needs 1 electron for duplet). It is not a true metal or non-metal.",
            "occurrence_free_combined": "Free: present in trace amounts in Earth's atmosphere, abundant in the universe (90% of atoms, fuel of stars). Combined: in water (H2O), acids, hydrocarbons (methane, petroleum), organic compounds (carbohydrates, proteins, fats). Most abundant element in the universe.",
            "lab_preparation": "Zinc + dilute H2SO4 -> ZnSO4 + H2. Or Zn + 2HCl -> ZnCl2 + H2. Collection: downward displacement of water (H2 is insoluble in water). Purification: pass through CuSO4 (removes H2S, AsH3), KOH (removes CO2, SO2), and dry over CaCl2 or P2O5.",
            "industrial_preparation": "Bosch process: C + H2O -> CO + H2 (water gas); CO + H2O -> CO2 + H2 (shift reaction). Lane's process: 3Fe + 4H2O -> Fe3O4 + 4H2. Electrolysis of acidified water: 2H2O -> 2H2 + O2. From natural gas: CH4 + H2O -> CO + 3H2 (steam reforming).",
            "physical_properties": "Colorless, odorless, tasteless gas. Lightest element (density 0.0899 g/L, ~1/14.5 of air). Poor conductor of heat and electricity. Insoluble in water. Boiling point -252.9°C, melting point -259.2°C. Diatomic (H2).",
            "chemical_properties": "Burns in air/oxygen with pop sound: 2H2 + O2 -> 2H2O. Reducing agent: reduces metal oxides (CuO + H2 -> Cu + H2O). Combines with non-metals: N2 + 3H2 -> 2NH3 (Haber), Cl2 + H2 -> 2HCl. Reacts with unsaturated compounds (hydrogenation). Forms hydrides with active metals (2Na + H2 -> 2NaH).",
            "reducing_action": "Hydrogen is a good reducing agent. It removes oxygen from metal oxides: CuO + H2 -> Cu + H2O (black CuO turns brown Cu). PbO + H2 -> Pb + H2O. Fe2O3 + 3H2 -> 2Fe + 3H2O. Used in extraction of metals and in hydrogenation of oils.",
            "verification_test": "Burnt hydrogen produces a characteristic 'pop' sound (small explosion with air). Collect gas in a test tube, bring a burning match near the mouth - a pop sound confirms hydrogen. The gas burns with a pale blue flame.",
            "uses_hydrogen": "Fuel (rocket fuel, fuel cells, clean energy - produces only water). Hydrogenation of vegetable oils (margarine, vanaspati). Manufacture of ammonia (Haber process: N2 + 3H2 -> 2NH3). Manufacture of HCl, methanol. Metal extraction (reducing agent). Filling weather balloons (light, non-flammable - though helium preferred now).",
            "hydrogen_as_fuel": "Hydrogen is a clean fuel - combustion produces only water (2H2 + O2 -> 2H2O), no CO2 or pollutants. High energy content (142 MJ/kg, ~3x gasoline). Challenges: storage (low density, needs high pressure/cryogenic), production cost, flammability. Used in fuel cells for cars, rockets (space shuttle main engines).",
            "oxidation_reduction_modern": "Oxidation: loss of electrons (OIL - Oxidation Is Loss). Reduction: gain of electrons (RIG - Reduction Is Gain). Redox: both occur together. Oxidizing agent gets reduced; reducing agent gets oxidized. Example: CuO + H2 -> Cu + H2O. CuO reduced (oxidizing agent), H2 oxidized (reducing agent).",
            "hydrogen_bonding": "Hydrogen bonding is a special weak attraction between H (bonded to F, O, or N) and a lone pair on another F, O, or N. Explains high boiling point of water, DNA double helix, protein structure, and properties of HF, NH3. Stronger than van der Waals forces but weaker than covalent/ionic bonds."
        },
        "notable_figures": [
            "Henry Cavendish (1731-1810) - discovered hydrogen (1766), called it 'inflammable air'",
            "Antoine Lavoisier (1743-1794) - named hydrogen ('water-former'), showed it is an element",
            "Carl von Linde (1842-1934) - developed hydrogen liquefaction techniques",
            "Fritz Haber (1868-1934) - developed the Haber process for ammonia synthesis (Nobel Prize 1918)"
        ],
        "important_events": [
            "1766 - Cavendish identified hydrogen as a distinct substance ('inflammable air')",
            "1783 - Lavoisier named it 'hydrogen' (Greek: hydro = water, gen = producer)",
            "1800 - Nicholson and Carlisle decomposed water by electrolysis, producing hydrogen and oxygen",
            "1909 - Haber demonstrated ammonia synthesis; Bosch scaled it industrially (Haber-Bosch process)",
            "1937 - Hindenburg disaster (hydrogen airship fire) led to switch to helium for airships"
        ],
        "worked_examples": [
            {"topic": "Laboratory Preparation", "question": "How is hydrogen prepared in the laboratory? Write the equation and explain the collection method.", "answer": "Zinc granules react with dilute sulfuric acid: Zn + H2SO4 -> ZnSO4 + H2. Hydrogen is collected by downward displacement of water because it is insoluble in water and lighter than air. The gas is purified by passing through CuSO4 and KOH solutions."},
            {"topic": "Reducing Action", "question": "What happens when hydrogen is passed over heated copper oxide? Write the equation.", "answer": "Hydrogen reduces black copper(II) oxide to brown copper metal: CuO + H2 -> Cu + H2O. Water droplets form on the cooler parts of the tube. This demonstrates hydrogen's reducing action."},
            {"topic": "Verification", "question": "How do you confirm that a gas is hydrogen? Describe the test.", "answer": "Bring a burning match stick near the mouth of a test tube containing the gas. Hydrogen burns with a pale blue flame and produces a characteristic 'pop' sound (small explosion with oxygen in air)."},
            {"topic": "Hydrogenation", "question": "What is hydrogenation? Give one industrial application.", "answer": "Hydrogenation is the addition of hydrogen to unsaturated compounds (double/triple bonds) in the presence of a catalyst (Ni, Pt, Pd). Application: converting vegetable oils (unsaturated) to vanaspati ghee/margarine (saturated fats)."},
            {"topic": "Redox", "question": "In the reaction CuO + H2 -> Cu + H2O, identify the oxidized and reduced substances.", "answer": "H2 is oxidized (gains oxygen to form H2O; loses electrons). CuO is reduced (loses oxygen to form Cu; Cu2+ gains electrons to form Cu). H2 is the reducing agent; CuO is the oxidizing agent."}
        ],
        "exercises": [
            {"question": "Why is hydrogen placed in both Group 1 and Group 17 of the periodic table?", "answer": "Like Group 1: 1 valence electron, forms H+ ion, electropositive. Like Group 17: diatomic (H2), forms H- hydride, needs 1 electron for duplet. It has dual behavior, so its position is unique."},
            {"question": "How is hydrogen prepared in the laboratory? Write the balanced equation.", "answer": "Zn + H2SO4 (dil) -> ZnSO4 + H2. Zinc reacts with dilute sulfuric acid to produce zinc sulfate and hydrogen gas."},
            {"question": "How is hydrogen collected and why?", "answer": "By downward displacement of water, because hydrogen is insoluble in water and lighter than air. It cannot be collected over air because it forms an explosive mixture with oxygen."},
            {"question": "Describe the test for hydrogen gas.", "answer": "Bring a burning match near the gas. Hydrogen burns with a pale blue flame and produces a 'pop' sound due to its rapid combustion with oxygen."},
            {"question": "What is the reducing action of hydrogen? Give one example.", "answer": "Hydrogen removes oxygen from metal oxides. Example: CuO + H2 -> Cu + H2O (black CuO reduced to brown Cu)."},
            {"question": "Name two industrial methods of preparing hydrogen.", "answer": "Bosch process (water gas: C + H2O -> CO + H2; then CO + H2O -> CO2 + H2). Electrolysis of acidified water (2H2O -> 2H2 + O2). Steam reforming of natural gas (CH4 + H2O -> CO + 3H2)."},
            {"question": "What is hydrogenation? Give one use.", "answer": "Addition of hydrogen to unsaturated compounds (oils) in the presence of a catalyst. Use: converting vegetable oils to vanaspati ghee/margarine."},
            {"question": "Why is hydrogen considered a clean fuel? What are its advantages and challenges?", "answer": "Combustion produces only water (no CO2 or pollutants). Advantages: high energy content, renewable. Challenges: storage (low density), production cost, flammability."},
            {"question": "What happens when hydrogen burns in air? Write the equation.", "answer": "2H2 + O2 -> 2H2O. Hydrogen burns with a pale blue flame, producing water and releasing heat. It is highly flammable."},
            {"question": "Name two uses of hydrogen.", "answer": "1. Manufacture of ammonia (Haber process). 2. Hydrogenation of vegetable oils. 3. Rocket fuel. 4. Fuel cells. 5. Metal extraction (reducing agent)."}
        ],
        "key_facts": [
            "Hydrogen is the most abundant element in the universe (~75% by mass, ~90% by number of atoms).",
            "Hydrogen is the lightest element - 14.5 times lighter than air.",
            "Pure hydrogen burns with a pale blue flame; impure hydrogen (mixed with air) explodes with a pop sound.",
            "The Hindenburg disaster (1937) ended the use of hydrogen in airships; helium replaced it.",
            "Liquid hydrogen (boiling point -252.9°C) is used as rocket fuel (Space Shuttle, Saturn V).",
            "Hydrogen has three isotopes: protium (1H), deuterium (2H), tritium (3H, radioactive).",
            "The Haber process (N2 + 3H2 -> 2NH3) produces ammonia for fertilizers, feeding ~50% of the world's population.",
            "Hydrogen fuel cells produce electricity and water - used in cars (Toyota Mirai) and spacecraft.",
            "Atomic hydrogen (H) is 40 times more reactive than molecular hydrogen (H2).",
            "Hydrogen bonding explains water's high boiling point, ice's lower density, and DNA structure."
        ],
        "enriched_topics": [
            {
                "topic": "Hydrogen: Position and Properties",
                "sub_topic": "The Unique First Element",
                "detailed_content": "Hydrogen is the simplest and lightest element (1 proton, 1 electron). Its position in the periodic table is debated: it resembles alkali metals (Group 1) with 1 valence electron, forming H+ ions and electropositive compounds; it also resembles halogens (Group 17) as a diatomic gas (H2), forming H- hydrides and needing 1 electron for a stable duplet. Unlike alkali metals, it is a non-metal gas; unlike halogens, it is electropositive. Physical properties: colorless, odorless, tasteless, lightest gas (1/14.5 density of air), insoluble in water, boiling point -252.9°C. Chemical properties: burns in air (2H2 + O2 -> 2H2O, pop sound), acts as a reducing agent (CuO + H2 -> Cu + H2O), combines with non-metals (N2, Cl2, O2), forms hydrides with active metals. Its uniqueness makes it a bridge between metals and non-metals.",
                "key_concepts": ["hydrogen position", "dual behavior", "diatomic", "reducing agent", "hydride", "duplet", "isotopes"],
                "formulas": ["2H2 + O2 -> 2H2O", "Zn + H2SO4 -> ZnSO4 + H2", "CuO + H2 -> Cu + H2O"],
                "examples": ["H+ ion (like Na+), H- hydride (like Cl-)", "H2 is diatomic like F2, Cl2, Br2, I2", "Hydrogen burns with pop sound - unique test"],
                "experiment": "Prepare hydrogen (Zn + dil H2SO4), collect over water, test with burning match (pop sound). Pass over heated CuO - observe black to brown color change (reducing action)."
            },
            {
                "topic": "Hydrogen as a Clean Energy Source",
                "sub_topic": "The Fuel of the Future",
                "detailed_content": "Hydrogen is emerging as a clean energy carrier. When burned or used in fuel cells, it produces only water: 2H2 + O2 -> 2H2O. It has the highest energy content per unit mass (142 MJ/kg, ~3x gasoline). Fuel cells convert chemical energy directly to electricity with high efficiency (60% vs 30-40% for combustion). Applications: rocket fuel (Space Shuttle, SLS), fuel cell vehicles (Toyota Mirai, Hyundai Nexo), stationary power generation, grid storage. Production methods: green hydrogen (electrolysis using renewable energy - clean), blue hydrogen (from natural gas with carbon capture), gray hydrogen (from natural gas - emits CO2). Challenges: storage (low density requires compression to 700 bar or liquefaction at -253°C), high production cost, infrastructure development, safety (flammable, wide explosive range 4-75% in air). Green hydrogen is the goal for a sustainable hydrogen economy.",
                "key_concepts": ["fuel cell", "green hydrogen", "electrolysis", "energy density", "storage", "infrastructure", "carbon-free"],
                "formulas": ["2H2O -> 2H2 + O2 (electrolysis)", "2H2 + O2 -> 2H2O + electricity (fuel cell)"],
                "examples": ["Space Shuttle used liquid hydrogen as main fuel", "Toyota Mirai fuel cell car emits only water vapor", "Green hydrogen from solar-powered electrolysis is carbon-neutral"],
                "experiment": "Demonstrate a simple fuel cell: electrolyze water to produce H2 and O2, then recombine in a fuel cell to produce electricity (light an LED). Shows energy conversion cycle."
            },
            {
                "topic": "Oxidation-Reduction (Redox) Reactions",
                "sub_topic": "Electron Transfer in Chemistry",
                "detailed_content": "Redox reactions involve simultaneous oxidation and reduction. Classical definitions: oxidation = addition of oxygen or removal of hydrogen; reduction = removal of oxygen or addition of hydrogen. Modern (electronic) definitions: oxidation = loss of electrons (OIL: Oxidation Is Loss); reduction = gain of electrons (RIG: Reduction Is Gain). The substance oxidized is the reducing agent (donates electrons); the substance reduced is the oxidizing agent (accepts electrons). They always occur together. Examples: (1) CuO + H2 -> Cu + H2O (H2 oxidized, CuO reduced). (2) 2Mg + O2 -> 2MgO (Mg oxidized, O2 reduced). (3) Zn + CuSO4 -> ZnSO4 + Cu (Zn oxidized, Cu2+ reduced). Redox is fundamental: combustion, respiration, photosynthesis, corrosion, batteries, metal extraction. Antioxidants prevent oxidation in food and biological systems. Balancing redox equations uses the electron transfer method or oxidation number method.",
                "key_concepts": ["oxidation", "reduction", "redox", "oxidizing agent", "reducing agent", "electron transfer", "OIL RIG", "oxidation number"],
                "formulas": ["OIL RIG: Oxidation Is Loss (of e-), Reduction Is Gain (of e-)", "Zn -> Zn2+ + 2e- (oxidation); Cu2+ + 2e- -> Cu (reduction)"],
                "examples": ["Rusting: Fe -> Fe3+ + 3e- (oxidation); O2 + 4e- -> 2O2- (reduction)", "Battery: Zn anode oxidized, Cu2+ cathode reduced", "Bleaching: oxidizing agents remove color by oxidation"],
                "experiment": "Demonstrate redox: immerse zinc in CuSO4 (Zn oxidized, Cu deposits). Immerse copper in AgNO3 (Cu oxidized, Ag deposits). Observe color changes and metal deposits to identify oxidation/reduction."
            }
        ]
    },
    {
        "id": 7,
        "title": "Study of Gas Laws",
        "definitions": {
            "Gas": "A state of matter with no definite shape or volume; molecules are far apart, move randomly at high speed, and fill their container.",
            "Pressure (P)": "The force exerted by gas molecules per unit area of the container wall. Caused by molecular collisions. SI unit: Pascal (Pa); common: atm, mmHg, torr.",
            "Volume (V)": "The space occupied by a gas. Equal to the volume of its container. SI unit: m3; common: L, mL.",
            "Temperature (T)": "A measure of the average kinetic energy of gas molecules. SI unit: Kelvin (K); common: Celsius (°C).",
            "Kelvin scale": "The absolute temperature scale where 0 K (-273.15°C) is absolute zero (no molecular motion). K = °C + 273.",
            "Absolute zero": "The lowest possible temperature (0 K = -273.15°C) where molecular motion theoretically stops.",
            "Standard Temperature and Pressure (STP/NTP)": "Standard conditions: 0°C (273.15 K) and 1 atm (760 mmHg, 101.325 kPa). Molar volume at STP = 22.4 L.",
            "Atmospheric pressure": "The pressure exerted by the weight of the Earth's atmosphere. At sea level: 1 atm = 760 mmHg = 101.325 kPa = 1013.25 mbar.",
            "Boyle's Law": "At constant temperature, the volume of a fixed mass of gas is inversely proportional to its pressure (V ∝ 1/P).",
            "Charles's Law": "At constant pressure, the volume of a fixed mass of gas is directly proportional to its absolute temperature (V ∝ T).",
            "Gay-Lussac's Law": "At constant volume, the pressure of a fixed mass of gas is directly proportional to its absolute temperature (P ∝ T).",
            "Combined Gas Law": "Combines Boyle's, Charles's, and Gay-Lussac's laws: PV/T = constant.",
            "Ideal gas": "A hypothetical gas that obeys all gas laws perfectly at all temperatures and pressures.",
            "Ideal gas equation": "PV = nRT, where n = number of moles, R = universal gas constant (0.0821 L·atm·K-1·mol-1).",
            "Real gas": "A gas that deviates from ideal behavior at high pressure and low temperature (molecular volume and forces become significant).",
            "Diffusion": "The mixing of gas molecules due to random motion; gases mix spontaneously.",
            "Effusion": "The escape of gas molecules through a tiny hole into a vacuum.",
            "Graham's Law": "The rate of diffusion/effusion of a gas is inversely proportional to the square root of its density (or molar mass).",
            "Avogadro's Law": "Equal volumes of all gases at the same temperature and pressure contain equal numbers of molecules.",
            "Molar volume": "The volume occupied by one mole of a gas at a given T and P. At STP: 22.4 L."
        },
        "key_concepts": {
            "kinetic_theory_gas": "Postulates: (1) Gases consist of tiny molecules in constant random motion. (2) Molecular volume is negligible compared to container volume. (3) No intermolecular forces (ideal). (4) Collisions are perfectly elastic (no energy loss). (5) Average kinetic energy ∝ absolute temperature. Explains: pressure (molecular collisions), diffusion (random motion), compressibility (large intermolecular space).",
            "boyle_law": "V ∝ 1/P (constant T, fixed mass). PV = constant. P1V1 = P2V2. As pressure increases, volume decreases (molecules pushed closer). Graph: P vs V is a hyperbola; P vs 1/V is a straight line. Example: squeezing a balloon increases pressure, decreases volume.",
            "charles_law": "V ∝ T (constant P, fixed mass). V/T = constant. V1/T1 = V2/T2 (T in Kelvin). As temperature increases, volume increases (molecules move faster, push harder). Graph: V vs T is a straight line through origin (at 0 K, V = 0). Example: hot air balloon expands when heated.",
            "gay_lussac_law": "P ∝ T (constant V, fixed mass). P/T = constant. P1/T1 = P2/T2 (T in Kelvin). As temperature increases, pressure increases (molecules hit walls harder/faster). Graph: P vs T is a straight line. Example: pressure in a tire increases on a hot day.",
            "combined_gas_law": "Combines all three: PV/T = constant. P1V1/T1 = P2V2/T2. Used to calculate changes in P, V, T simultaneously. Must use Kelvin for temperature. Example: a gas at 2 atm, 10 L, 300 K -> new V at 1 atm, 400 K.",
            "ideal_gas_equation": "PV = nRT. P = pressure, V = volume, n = moles, R = gas constant (0.0821 L·atm·K-1·mol-1 or 8.314 J·K-1·mol-1), T = Kelvin. Combines Boyle's, Charles's, Avogadro's laws. Used to calculate any one variable if others are known. n = mass/molar mass.",
            "avogadro_law": "V ∝ n (constant T, P). Equal volumes contain equal molecules. 1 mole of any gas at STP = 22.4 L (molar volume). Explains stoichiometry of gaseous reactions (volume ratios = mole ratios). Example: N2 + 3H2 -> 2NH3 (1 vol N2 + 3 vol H2 -> 2 vol NH3).",
            "grahams_law": "Rate ∝ 1/√density ∝ 1/√molar mass. Lighter gases diffuse/effuse faster. r1/r2 = √(M2/M1). Example: H2 (M=2) diffuses 4x faster than O2 (M=32) since √(32/2) = 4. Used in isotope separation (uranium enrichment).",
            "temperature_conversion": "Kelvin = Celsius + 273.15 (approx 273). 0 K = -273.15°C (absolute zero). Celsius = Kelvin - 273. Always use Kelvin in gas law calculations. Examples: 0°C = 273 K, 100°C = 373 K, 27°C = 300 K, -73°C = 200 K.",
            "real_vs_ideal": "Ideal gases obey PV = nRT perfectly (no molecular volume, no forces). Real gases deviate at high P (molecular volume significant) and low T (intermolecular forces significant). At low P and high T, real gases behave ideally. Examples: CO2, NH3 deviate more; He, H2 behave more ideally.",
            "atmospheric_pressure_measurement": "Measured by a barometer (Torricelli, 1643). A glass tube filled with mercury, inverted in a mercury dish. Atmospheric pressure supports a column of mercury. At sea level: 760 mmHg = 1 atm. Units: 1 atm = 760 mmHg = 760 torr = 101.325 kPa = 1.01325 bar.",
            "gas_law_applications": "Breathing (diaphragm changes lung volume -> pressure change -> air flows). Hot air balloons (heated air expands, less dense, rises). Pressure cookers (increased P raises boiling point). Scuba diving (increased P dissolves more N2 in blood; decompression sickness). Weather balloons (expand as they rise, P decreases). Internal combustion engines (compression of gas).",
            "diffusion_effusion": "Diffusion: spontaneous mixing of gases (perfume spreading, ink in water). Effusion: escape through a tiny hole (balloon deflating, gas leak). Both depend on molecular speed (lighter = faster). Graham's law applies to both. Used in: separating isotopes, detecting gas leaks, understanding respiration."
        },
        "notable_figures": [
            "Robert Boyle (1627-1691) - Boyle's law (1662), pressure-volume relationship",
            "Jacques Charles (1746-1823) - Charles's law (1787), volume-temperature relationship",
            "Joseph Louis Gay-Lussac (1778-1850) - pressure-temperature law (1802), law of combining volumes",
            "Amedeo Avogadro (1776-1856) - Avogadro's law (1811), equal volumes contain equal molecules",
            "Thomas Graham (1805-1869) - Graham's law of diffusion/effusion (1833)",
            "Evangelista Torricelli (1608-1647) - invented the barometer (1643), measured atmospheric pressure"
        ],
        "important_events": [
            "1643 - Torricelli invented the barometer, measuring atmospheric pressure",
            "1662 - Boyle published his law relating pressure and volume",
            "1787 - Charles discovered the volume-temperature relationship",
            "1802 - Gay-Lussac published the pressure-temperature law and law of combining volumes",
            "1811 - Avogadro proposed his hypothesis (equal volumes, equal molecules)",
            "1833 - Graham formulated the law of diffusion"
        ],
        "worked_examples": [
            {"topic": "Boyle's Law", "question": "A gas occupies 10 L at 2 atm. What is its volume at 4 atm (constant temperature)?", "answer": "P1V1 = P2V2. 2 × 10 = 4 × V2. V2 = 20/4 = 5 L. When pressure doubles, volume halves (inversely proportional)."},
            {"topic": "Charles's Law", "question": "A gas occupies 6 L at 300 K. What is its volume at 600 K (constant pressure)?", "answer": "V1/T1 = V2/T2. 6/300 = V2/600. V2 = 6 × 600/300 = 12 L. When absolute temperature doubles, volume doubles (directly proportional)."},
            {"topic": "Temperature Conversion", "question": "Convert 27°C and -73°C to Kelvin.", "answer": "K = °C + 273. 27°C = 27 + 273 = 300 K. -73°C = -73 + 273 = 200 K. Always use Kelvin in gas law calculations."},
            {"topic": "Combined Gas Law", "question": "A gas at 2 atm, 10 L, 300 K is changed to 1 atm and 400 K. Find the new volume.", "answer": "P1V1/T1 = P2V2/T2. (2 × 10)/300 = (1 × V2)/400. V2 = (2 × 10 × 400)/(300 × 1) = 8000/300 = 26.67 L."},
            {"topic": "Graham's Law", "question": "Which diffuses faster: hydrogen (M=2) or oxygen (M=32)? By what factor?", "answer": "Rate H2/Rate O2 = √(M O2/M H2) = √(32/2) = √16 = 4. Hydrogen diffuses 4 times faster than oxygen because it is lighter."}
        ],
        "exercises": [
            {"question": "State Boyle's law. Write its mathematical expression and draw the P-V graph.", "answer": "At constant temperature, volume of a fixed mass of gas is inversely proportional to pressure: V ∝ 1/P, or PV = constant, P1V1 = P2V2. P-V graph is a hyperbola; P vs 1/V is a straight line."},
            {"question": "State Charles's law. Why must temperature be in Kelvin?", "answer": "At constant pressure, volume is directly proportional to absolute temperature: V ∝ T, V1/T1 = V2/T2. Temperature must be in Kelvin because 0 K is absolute zero (no volume); Celsius would give negative volumes."},
            {"question": "Convert: (a) 0°C to K (b) 100°C to K (c) 300 K to °C.", "answer": "(a) 0 + 273 = 273 K. (b) 100 + 273 = 373 K. (c) 300 - 273 = 27°C."},
            {"question": "A gas occupies 5 L at 1 atm. What volume at 2.5 atm (constant T)?", "answer": "P1V1 = P2V2. 1 × 5 = 2.5 × V2. V2 = 5/2.5 = 2 L. Volume decreases as pressure increases."},
            {"question": "A gas at 27°C occupies 4 L. What volume at 127°C (constant P)?", "answer": "T1 = 27 + 273 = 300 K, T2 = 127 + 273 = 400 K. V1/T1 = V2/T2. 4/300 = V2/400. V2 = 4 × 400/300 = 5.33 L."},
            {"question": "State the combined gas law. How does it combine Boyle's and Charles's laws?", "answer": "PV/T = constant, or P1V1/T1 = P2V2/T2. It combines Boyle's (P-V at constant T) and Charles's (V-T at constant P) into one equation for simultaneous changes in P, V, T."},
            {"question": "What is STP? What is the molar volume of a gas at STP?", "answer": "STP = Standard Temperature and Pressure: 0°C (273.15 K) and 1 atm (760 mmHg). Molar volume at STP = 22.4 L (volume of 1 mole of any ideal gas)."},
            {"question": "Write the ideal gas equation. What is the value of R?", "answer": "PV = nRT. P = pressure, V = volume, n = moles, R = gas constant, T = Kelvin. R = 0.0821 L·atm·K-1·mol-1 or 8.314 J·K-1·mol-1."},
            {"question": "State Graham's law. Which diffuses faster: NH3 (M=17) or HCl (M=36.5)?", "answer": "Rate ∝ 1/√M. Rate NH3/Rate HCl = √(36.5/17) = √2.15 = 1.47. NH3 diffuses 1.47 times faster than HCl (lighter molecule)."},
            {"question": "Why do real gases deviate from ideal behavior at high pressure and low temperature?", "answer": "At high P, molecular volume becomes significant (not negligible). At low T, intermolecular forces become significant (molecules move slowly, attract each other). Both violate ideal gas assumptions."}
        ],
        "key_facts": [
            "Absolute zero (0 K = -273.15°C) is the theoretical temperature where all molecular motion stops.",
            "At STP, 1 mole of any ideal gas occupies 22.4 liters (molar volume).",
            "Atmospheric pressure at sea level = 1 atm = 760 mmHg = 101.325 kPa.",
            "Boyle's law was the first gas law discovered (1662); Charles's and Gay-Lussac's followed.",
            "Avogadro's hypothesis (1811) was ignored for 50 years before being accepted.",
            "Real gases behave most ideally at low pressure and high temperature.",
            "Helium and hydrogen behave most like ideal gases (weak intermolecular forces).",
            "The kinetic theory of gases explains all gas laws in terms of molecular motion.",
            "Graham's law is used in uranium enrichment (separating 235U from 238U via UF6 diffusion).",
            "Scuba divers must ascend slowly to avoid 'the bends' (nitrogen bubbles forming in blood as pressure decreases)."
        ],
        "enriched_topics": [
            {
                "topic": "The Gas Laws: Boyle, Charles, and Gay-Lussac",
                "sub_topic": "Relationships Between Pressure, Volume, and Temperature",
                "detailed_content": "The gas laws describe how pressure (P), volume (V), and temperature (T) of a fixed mass of gas are related. Boyle's Law (1662): at constant T, V ∝ 1/P (PV = constant). Squeezing a balloon (increasing P) decreases V. Charles's Law (1787): at constant P, V ∝ T (V/T = constant, T in Kelvin). Heating a balloon increases V. Gay-Lussac's Law (1802): at constant V, P ∝ T (P/T = constant). Heating a sealed container increases P. The Combined Gas Law unites all three: P1V1/T1 = P2V2/T2. These laws are explained by the kinetic theory: gas molecules are in constant random motion, colliding with container walls (pressure). Increasing T increases molecular speed (more forceful collisions -> higher P or larger V). Increasing P (reducing V) means molecules hit walls more frequently. All temperatures must be in Kelvin (0 K = -273.15°C, absolute zero).",
                "key_concepts": ["Boyle's law", "Charles's law", "Gay-Lussac's law", "combined gas law", "kinetic theory", "absolute zero", "Kelvin"],
                "formulas": ["Boyle: P1V1 = P2V2", "Charles: V1/T1 = V2/T2", "Gay-Lussac: P1/T1 = P2/T2", "Combined: P1V1/T1 = P2V2/T2"],
                "examples": ["Boyle: syringe - push plunger (P up, V down)", "Charles: hot air balloon - heat air (V up, rises)", "Gay-Lussac: tire pressure - hot day (T up, P up)"],
                "experiment": "Boyle's law: use a syringe, seal the tip, push plunger (resistance increases as V decreases). Charles's law: attach a balloon to a flask, heat the flask (balloon expands). Gay-Lussac: sealed flask with pressure gauge, heat (pressure rises)."
            },
            {
                "topic": "The Ideal Gas Equation and Avogadro's Law",
                "sub_topic": "Unifying the Gas Laws",
                "detailed_content": "The ideal gas equation PV = nRT combines all gas laws. P = pressure, V = volume, n = number of moles, R = universal gas constant (0.0821 L·atm·K-1·mol-1), T = temperature in Kelvin. It derives from: Boyle (V ∝ 1/P), Charles (V ∝ T), Avogadro (V ∝ n). Avogadro's Law (1811): equal volumes of gases at the same T and P contain equal numbers of molecules. This means 1 mole of any gas at STP (0°C, 1 atm) occupies 22.4 L (molar volume). The ideal gas equation allows calculating any variable: n = PV/RT, M = mRT/PV (molar mass from mass). Real gases deviate from ideal behavior at high P (molecular volume matters) and low T (intermolecular forces matter). At low P and high T, all gases behave ideally. The equation is fundamental in stoichiometry (gas volume ratios = mole ratios) and industrial processes (ammonia synthesis, combustion).",
                "key_concepts": ["ideal gas equation", "Avogadro's law", "molar volume", "gas constant R", "STP", "stoichiometry", "real gas deviation"],
                "formulas": ["PV = nRT", "n = PV/RT", "Molar volume at STP = 22.4 L/mol", "M = mRT/PV"],
                "examples": ["1 mol O2 at STP = 22.4 L", "N2 + 3H2 -> 2NH3: 1 L N2 + 3 L H2 -> 2 L NH3 (volume = mole ratio)", "Calculate molar mass: M = mRT/PV"],
                "experiment": "Generate H2 from Zn + H2SO4, collect over water, measure V, T, P. Calculate moles using PV = nRT. Compare with theoretical moles from Zn mass. Verifies ideal gas equation."
            },
            {
                "topic": "Diffusion, Effusion, and Graham's Law",
                "sub_topic": "Movement of Gas Molecules",
                "detailed_content": "Gas molecules are in constant random motion, leading to diffusion (spontaneous mixing) and effusion (escape through a tiny hole). Graham's Law (1833): the rate of diffusion/effusion is inversely proportional to the square root of the gas density or molar mass: Rate ∝ 1/√M, or r1/r2 = √(M2/M1). Lighter gases move faster (higher average speed at the same T). Examples: H2 (M=2) diffuses 4x faster than O2 (M=32) since √(32/2) = 4. NH3 (M=17) diffuses faster than HCl (M=36.5) - demonstrated by the white NH4Cl ring forming closer to the HCl end in a glass tube. Applications: isotope separation (uranium enrichment - 235UF6 vs 238UF6), detecting gas leaks (lighter gases spread faster), understanding respiration (O2 and CO2 diffusion in lungs). The kinetic theory explains this: at the same T, all gases have the same average kinetic energy (½mv2), so lighter molecules have higher velocity (v ∝ 1/√m).",
                "key_concepts": ["diffusion", "effusion", "Graham's law", "molar mass", "molecular speed", "kinetic energy", "isotope separation"],
                "formulas": ["Rate ∝ 1/√M", "r1/r2 = √(M2/M1)", "½m1v12 = ½m2v22 (same KE at same T)"],
                "examples": ["H2 diffuses 4x faster than O2 (√32/2 = 4)", "NH3 and HCl diffusion: white NH4Cl ring forms closer to HCl end", "Uranium enrichment: 235UF6 diffuses slightly faster than 238UF6"],
                "experiment": "Place cotton plugs soaked in NH3 and HCl at opposite ends of a glass tube. A white ring of NH4Cl forms closer to the HCl end, showing NH3 (lighter) diffuses faster. Measure distances to verify Graham's law ratio."
            }
        ]
    },
    {
        "id": 8,
        "title": "Atmospheric Pollution",
        "definitions": {
            "Atmosphere": "The layer of gases surrounding the Earth, held by gravity. Composed of ~78% N2, ~21% O2, ~0.9% Ar, ~0.04% CO2, and trace gases.",
            "Air pollution": "The presence of harmful substances (pollutants) in the air in concentrations that adversely affect living organisms and the environment.",
            "Pollutant": "A substance that causes pollution; can be solid, liquid, or gas (e.g., SO2, NOx, CO, particulate matter).",
            "Particulate matter (PM)": "Tiny solid or liquid particles in the air (dust, smoke, soot, mist). PM10 (<10 μm) and PM2.5 (<2.5 μm) are harmful to health.",
            "Greenhouse gases": "Gases that trap heat in the atmosphere, causing global warming (CO2, CH4, N2O, CFCs, water vapor).",
            "Greenhouse effect": "The natural process where greenhouse gases trap infrared radiation, keeping Earth warm. Enhanced by human activities (global warming).",
            "Global warming": "The long-term increase in Earth's average temperature due to enhanced greenhouse effect (mainly from CO2 emissions).",
            "Acid rain": "Rain with pH < 5.6, caused by dissolution of SO2 and NOx in atmospheric water, forming sulfuric and nitric acids.",
            "Ozone layer": "A region in the stratosphere (15-35 km altitude) containing high concentrations of ozone (O3) that absorbs harmful UV radiation.",
            "Ozone depletion": "The thinning of the ozone layer, mainly caused by CFCs and other ozone-depleting substances (ODS).",
            "CFC (Chlorofluorocarbon)": "Compounds (CFC-11, CFC-12) once used in refrigerants and aerosols; release chlorine in the stratosphere, destroying ozone.",
            "Smog": "A mixture of smoke and fog; photochemical smog (from vehicle emissions + sunlight) contains ozone, NOx, and VOCs.",
            "Carbon monoxide (CO)": "A colorless, odorless, toxic gas from incomplete combustion; binds to hemoglobin, reducing oxygen transport.",
            "Sulfur dioxide (SO2)": "A colorless, pungent gas from burning sulfur-containing fuels; causes acid rain and respiratory problems.",
            "Nitrogen oxides (NOx)": "Gases (NO, NO2) from high-temperature combustion (vehicles, power plants); cause acid rain, smog, and respiratory issues.",
            "Carbon dioxide (CO2)": "A colorless, odorless gas from combustion and respiration; the main greenhouse gas contributing to global warming.",
            "Methane (CH4)": "A potent greenhouse gas from agriculture (livestock, rice paddies), landfills, and fossil fuel extraction.",
            "Indoor air pollution": "Pollution inside buildings from cooking fuels, tobacco smoke, building materials, and household products.",
            "Clean Air Act": "Legislation (e.g., US 1963, India's Air Act 1981) to control air pollution and protect air quality.",
            "Carbon footprint": "The total amount of greenhouse gases (especially CO2) emitted directly or indirectly by an individual, organization, or product."
        },
        "key_concepts": {
            "atmosphere_composition": "Nitrogen (N2) 78%, Oxygen (O2) 21%, Argon (Ar) 0.93%, Carbon dioxide (CO2) 0.04%, trace gases (Ne, He, CH4, Kr, H2, O3). Water vapor varies (0-4%). The atmosphere protects life (UV absorption, temperature regulation, meteor burn-up) and enables weather/climate.",
            "atmosphere_layers": "Troposphere (0-12 km, weather, pollution), Stratosphere (12-50 km, ozone layer), Mesosphere (50-80 km, meteors burn), Thermosphere (80-700 km, auroras, satellites), Exosphere (700+ km, transitions to space). Temperature decreases in troposphere, increases in stratosphere (ozone absorbs UV).",
            "sources_of_pollution": "Natural: volcanoes (SO2, ash), forest fires (smoke, CO), dust storms, pollen, radon. Anthropogenic (human): burning fossil fuels (CO2, SO2, NOx, PM), vehicles (CO, NOx, hydrocarbons), industries (SO2, heavy metals, PM), agriculture (CH4, NH3, pesticides), waste disposal (CH4, leachate), deforestation (reduced CO2 absorption).",
            "effects_of_pollution": "Health: respiratory diseases (asthma, bronchitis), cardiovascular problems, lung cancer, eye irritation, premature death. Environment: acid rain (damages buildings, kills fish, acidifies soil), global warming (climate change, sea level rise, extreme weather), ozone depletion (skin cancer, cataracts, crop damage), eutrophication (nutrient pollution), biodiversity loss.",
            "acid_rain_formation": "SO2 and NOx react with water, oxygen, and other chemicals in the atmosphere to form sulfuric acid (H2SO4) and nitric acid (HNO3). SO2 + H2O -> H2SO3; 2SO2 + O2 -> 2SO3; SO3 + H2O -> H2SO4. 4NO2 + O2 + 2H2O -> 4HNO3. Acid rain (pH < 5.6) damages buildings (limestone/marble), acidifies lakes (kills fish), harms forests, leaches soil nutrients.",
            "greenhouse_effect_global_warming": "Natural greenhouse effect: greenhouse gases (CO2, CH4, H2O, N2O) trap infrared radiation, keeping Earth ~15°C (without it, -18°C). Enhanced greenhouse effect: human activities (burning fossil fuels, deforestation, agriculture) increase greenhouse gas concentrations, trapping more heat -> global warming. Consequences: rising temperatures, melting ice caps, sea level rise, extreme weather (hurricanes, droughts, floods), ocean acidification, ecosystem disruption.",
            "ozone_depletion": "Ozone (O3) in the stratosphere absorbs harmful UV-B and UV-C radiation. CFCs (chlorofluorocarbons) rise to the stratosphere, where UV breaks them down, releasing chlorine atoms. Each Cl atom destroys ~100,000 ozone molecules: Cl + O3 -> ClO + O2; ClO + O -> Cl + O2 (Cl regenerated). Result: ozone hole (especially over Antarctica). Effects: increased skin cancer, cataracts, immune suppression, crop damage, marine ecosystem harm. Montreal Protocol (1987) phased out CFCs; ozone is slowly recovering.",
            "control_measures": "Reduce fossil fuel use (renewable energy: solar, wind, hydro). Cleaner vehicles (CNG, electric, catalytic converters). Industrial controls (scrubbers, electrostatic precipitators, filters). Afforestation (trees absorb CO2). Reduce, reuse, recycle. Public transport, carpooling. Ban on CFCs (Montreal Protocol). Carbon capture and storage (CCS). Stricter emission standards (Euro norms, Bharat Stage). Air quality monitoring (AQI).",
            "indoor_pollution": "Major cause of illness in developing countries (cooking with biomass fuels). Sources: tobacco smoke, cooking fumes (CH4, CO, PM), building materials (asbestos, formaldehyde, radon), household products (aerosols, cleaning agents), mold, dust mites. Effects: respiratory diseases, lung cancer, 'sick building syndrome'. Solutions: ventilation, clean cooking fuels (LPG, electric), radon mitigation, low-VOC products, air purifiers.",
            "carbon_footprint_reduction": "Personal: use public transport, bike, walk; reduce energy use (LED bulbs, efficient appliances); eat less meat; recycle; plant trees; reduce waste. Industrial: energy efficiency, renewable energy, carbon capture. Government: carbon tax, cap-and-trade, subsidies for clean energy, emission standards, international agreements (Paris Agreement 2015).",
            "air_quality_index_aqi": "A scale (0-500) measuring air pollution levels. Categories: Good (0-50), Satisfactory (51-100), Moderate (101-200), Poor (201-300), Very Poor (301-400), Severe (401-500). Measures PM2.5, PM10, SO2, NO2, CO, O3, NH3. Higher AQI = more pollution = greater health risk. Sensitive groups (children, elderly, respiratory patients) should limit outdoor activity at high AQI.",
            "montreal_paris_agreements": "Montreal Protocol (1987): international treaty to phase out ozone-depleting substances (CFCs, halons). Successful - ozone layer recovering. Paris Agreement (2015): global effort to limit warming to well below 2°C (preferably 1.5°C) above pre-industrial levels. Countries submit Nationally Determined Contributions (NDCs) to reduce emissions. Non-binding but voluntary commitments."
        },
        "notable_figures": [
            "Sherwood Rowland (1927-2012) and Mario Molina (1943-2020) - discovered CFCs deplete ozone (Nobel Prize 1995)",
            "Paul Crutzen (1933-2021) - atmospheric chemistry, ozone and nitrogen oxides (Nobel Prize 1995)",
            "Guy Callendar (1898-1964) - first to link CO2 emissions to global warming (1938)",
            "Susan Solomon (b. 1956) - led research on ozone depletion and climate change"
        ],
        "important_events": [
            "1952 - Great Smog of London killed ~4,000 people, leading to the Clean Air Act 1956",
            "1985 - Discovery of the ozone hole over Antarctica",
            "1987 - Montreal Protocol signed to phase out CFCs",
            "1997 - Kyoto Protocol established binding emission reduction targets",
            "2015 - Paris Agreement adopted to limit global warming to 1.5-2°C",
            "2019 - WHO reported 9 out of 10 people breathe polluted air worldwide"
        ],
        "worked_examples": [
            {"topic": "Acid Rain", "question": "How is acid rain formed? What are its effects?", "answer": "SO2 and NOx from burning fossil fuels react with water and oxygen in the atmosphere to form sulfuric acid (H2SO4) and nitric acid (HNO3). Effects: damages buildings (limestone/marble), acidifies lakes (kills fish), harms forests, leaches soil nutrients, irritates skin and eyes."},
            {"topic": "Greenhouse Effect", "question": "What is the greenhouse effect? How is it related to global warming?", "answer": "The greenhouse effect is when greenhouse gases (CO2, CH4, H2O) trap infrared radiation, keeping Earth warm (~15°C). Enhanced by human activities (burning fossil fuels), more gases trap more heat -> global warming. Consequences: rising temperatures, melting ice, sea level rise, extreme weather."},
            {"topic": "Ozone Depletion", "question": "How do CFCs deplete the ozone layer? What are the consequences?", "answer": "CFCs rise to the stratosphere; UV breaks them, releasing chlorine atoms. Each Cl destroys ~100,000 O3 molecules (Cl + O3 -> ClO + O2). Consequences: more UV-B reaches Earth -> skin cancer, cataracts, immune suppression, crop damage, marine ecosystem harm."},
            {"topic": "Carbon Monoxide", "question": "Why is carbon monoxide (CO) dangerous? How is it produced?", "answer": "CO is produced by incomplete combustion (vehicles, heaters, fires). It binds to hemoglobin ~200x more strongly than O2, forming carboxyhemoglobin, reducing oxygen transport. Symptoms: headache, dizziness, unconsciousness, death. Colorless, odorless - hard to detect."},
            {"topic": "Control Measures", "question": "Suggest four measures to control air pollution.", "answer": "1. Use renewable energy (solar, wind) instead of fossil fuels. 2. Install catalytic converters and scrubbers in vehicles and industries. 3. Afforestation (plant trees to absorb CO2). 4. Use public transport, CNG/electric vehicles. 5. Ban CFCs (Montreal Protocol). 6. Stricter emission standards."}
        ],
        "exercises": [
            {"question": "What is air pollution? Name four air pollutants.", "answer": "Air pollution is the presence of harmful substances in the air. Pollutants: SO2, NOx, CO, CO2, PM (particulate matter), O3, CFCs, hydrocarbons."},
            {"question": "How is acid rain formed? Name two effects.", "answer": "SO2 and NOx react with water and oxygen to form H2SO4 and HNO3. Effects: damages buildings (Taj Mahal), acidifies lakes (kills fish), harms forests, leaches soil nutrients."},
            {"question": "What is the greenhouse effect? How does it cause global warming?", "answer": "Greenhouse gases (CO2, CH4, H2O) trap infrared radiation, keeping Earth warm. Human activities increase these gases, trapping more heat -> global warming. Consequences: rising temperatures, melting ice, sea level rise, extreme weather."},
            {"question": "How do CFCs deplete the ozone layer? What is the consequence?", "answer": "CFCs release chlorine in the stratosphere; each Cl atom destroys ~100,000 O3 molecules. Consequence: more UV-B reaches Earth -> skin cancer, cataracts, crop damage, marine ecosystem harm."},
            {"question": "Why is carbon monoxide (CO) poisonous? How is it produced?", "answer": "CO binds to hemoglobin 200x more strongly than O2, reducing oxygen transport. Produced by incomplete combustion (vehicles, heaters). Colorless, odorless - dangerous."},
            {"question": "What is smog? What causes photochemical smog?", "answer": "Smog = smoke + fog. Photochemical smog forms when vehicle/industrial emissions (NOx, hydrocarbons) react with sunlight. Contains ozone, NO2, and VOCs. Causes respiratory problems, damages crops."},
            {"question": "Name four measures to control air pollution.", "answer": "1. Renewable energy (solar, wind). 2. Catalytic converters, scrubbers. 3. Afforestation. 4. Public transport, CNG/electric vehicles. 5. Ban CFCs. 6. Stricter emission standards."},
            {"question": "What is the Montreal Protocol? What did it achieve?", "answer": "Montreal Protocol (1987) is an international treaty to phase out ozone-depleting substances (CFCs, halons). It successfully reduced CFC production; the ozone layer is slowly recovering."},
            {"question": "What is the Paris Agreement? What is its goal?", "answer": "Paris Agreement (2015) is a global climate accord. Goal: limit global warming to well below 2°C (preferably 1.5°C) above pre-industrial levels. Countries submit voluntary emission reduction targets (NDCs)."},
            {"question": "How does indoor air pollution affect health? Suggest two control measures.", "answer": "Causes respiratory diseases, lung cancer (cooking with biomass, tobacco smoke). Control: ventilation, clean cooking fuels (LPG, electric), low-VOC products, air purifiers, radon mitigation."}
        ],
        "key_facts": [
            "The Great Smog of London (1952) killed ~4,000 people in 5 days, leading to the Clean Air Act.",
            "The ozone hole over Antarctica was discovered in 1985; it is slowly recovering due to the Montreal Protocol.",
            "CO2 concentration has increased from 280 ppm (pre-industrial) to ~420 ppm (2024).",
            "9 out of 10 people worldwide breathe polluted air (WHO, 2019).",
            "Air pollution causes ~7 million premature deaths annually (WHO).",
            "The Taj Mahal is being damaged by acid rain and particulate matter (yellowing of marble).",
            "CFCs were phased out globally by 2010 (developed) and 2015 (developing countries).",
            "Methane is ~25x more potent than CO2 as a greenhouse gas (over 100 years).",
            "The Paris Agreement was adopted by 196 countries in 2015.",
            "Trees absorb CO2 and release O2; a mature tree absorbs ~22 kg of CO2 per year."
        ],
        "enriched_topics": [
            {
                "topic": "Acid Rain: Formation and Impact",
                "sub_topic": "The Chemistry of Atmospheric Acidity",
                "detailed_content": "Acid rain is precipitation with pH < 5.6 (natural rain is ~5.6 due to dissolved CO2 forming carbonic acid). It forms when sulfur dioxide (SO2) and nitrogen oxides (NOx) from burning fossil fuels (coal, oil) and vehicle emissions react with water, oxygen, and oxidants in the atmosphere. Reactions: SO2 + H2O -> H2SO3 (sulfurous acid); 2SO2 + O2 -> 2SO3; SO3 + H2O -> H2SO4 (sulfuric acid). 4NO2 + O2 + 2H2O -> 4HNO3 (nitric acid). These strong acids fall as rain, snow, or dry deposition. Effects: (1) Buildings and monuments - dissolves limestone/marble (CaCO3 + H2SO4 -> CaSO4 + H2O + CO2); the Taj Mahal is yellowing. (2) Aquatic ecosystems - acidifies lakes and rivers, killing fish and amphibians. (3) Forests - leaches soil nutrients (Ca, Mg), releases toxic aluminum, damages leaves. (4) Human health - irritates eyes, skin, respiratory system. Control: reduce SO2/NOx emissions (scrubbers, low-sulfur fuel, catalytic converters), use renewable energy.",
                "key_concepts": ["acid rain", "SO2", "NOx", "sulfuric acid", "nitric acid", "pH", "limestone damage", "scrubber"],
                "formulas": ["SO3 + H2O -> H2SO4", "4NO2 + O2 + 2H2O -> 4HNO3", "CaCO3 + H2SO4 -> CaSO4 + H2O + CO2"],
                "examples": ["Taj Mahal yellowing due to acid rain and particulate matter (Marble Cancer)", "Acidified lakes in Scandinavia and North America lost fish populations", "Scrubbers in power plants remove SO2 from flue gases"],
                "experiment": "Place marble chips (CaCO3) in vinegar (acetic acid, simulating acid rain) and observe bubbles (CO2). Compare with distilled water (no reaction). Demonstrates how acid rain dissolves limestone monuments."
            },
            {
                "topic": "Global Warming and Climate Change",
                "sub_topic": "The Enhanced Greenhouse Effect",
                "detailed_content": "The greenhouse effect is natural and essential: greenhouse gases (CO2, CH4, H2O, N2O, O3) trap infrared radiation, keeping Earth ~15°C instead of -18°C. However, human activities (burning fossil fuels, deforestation, agriculture, industry) have increased greenhouse gas concentrations, enhancing the effect and causing global warming. CO2 from combustion (coal, oil, gas) is the main contributor (~76% of emissions). CH4 from agriculture (livestock, rice), landfills, and fossil fuels (~16%). Consequences: rising global temperatures (~1.1°C since pre-industrial), melting ice caps and glaciers, sea level rise (thermal expansion + ice melt), extreme weather (hurricanes, droughts, heatwaves, floods), ocean acidification (CO2 dissolves in seawater), ecosystem disruption (species migration, extinction), agricultural impacts. Mitigation: reduce emissions (renewable energy, energy efficiency, electric vehicles, reforestation), carbon capture and storage (CCS), international agreements (Paris 2015). Adaptation: flood defenses, drought-resistant crops, early warning systems.",
                "key_concepts": ["greenhouse effect", "global warming", "CO2", "methane", "sea level rise", "climate change", "Paris Agreement", "carbon capture"],
                "formulas": ["CO2 + H2O -> H2CO3 (ocean acidification)"],
                "examples": ["CO2 increased from 280 ppm (1750) to 420 ppm (2024)", "Arctic sea ice declining ~13% per decade", "Renewable energy (solar, wind) is the fastest-growing energy source"],
                "experiment": "Set up two sealed jars: one with normal air, one with added CO2 (from baking soda + vinegar). Place under a lamp with thermometers. The CO2 jar heats up more, demonstrating the greenhouse effect."
            },
            {
                "topic": "Ozone Layer Depletion and Protection",
                "sub_topic": "Saving the Earth's UV Shield",
                "detailed_content": "The ozone layer (15-35 km in the stratosphere) contains O3 that absorbs 97-99% of harmful UV-B and UV-C radiation. Without it, life on Earth would be severely damaged. Ozone is formed and destroyed naturally: O2 + UV -> 2O; O + O2 -> O3; O3 + UV -> O2 + O (balanced cycle). Human-made CFCs (chlorofluorocarbons, used in refrigerants, aerosols, solvents) disrupt this balance. CFCs are stable in the troposphere but rise to the stratosphere, where UV breaks them: CCl3F -> CCl2F + Cl. The chlorine atom catalyzes ozone destruction: Cl + O3 -> ClO + O2; ClO + O -> Cl + O2. One Cl atom destroys ~100,000 O3 molecules before being removed. Bromine (from halons) is even more destructive. The result: ozone hole (thinning, especially over Antarctica in spring). Consequences: increased skin cancer (melanoma), cataracts, immune suppression, crop damage (reduced yields), marine ecosystem harm (phytoplankton). The Montreal Protocol (1987) phased out CFCs and other ODS; the ozone layer is slowly recovering (expected to heal by ~2060).",
                "key_concepts": ["ozone layer", "CFCs", "ozone depletion", "UV radiation", "chlorine catalysis", "Montreal Protocol", "ozone hole"],
                "formulas": ["CCl3F -> CCl2F + Cl (UV breakdown)", "Cl + O3 -> ClO + O2", "ClO + O -> Cl + O2 (Cl regenerated)"],
                "examples": ["Ozone hole over Antarctica discovered 1985; largest on record in 2000", "CFC-11 and CFC-12 were the most common ozone-depleting substances", "Montreal Protocol is considered the most successful environmental treaty"],
                "experiment": "Use UV beads (change color in UV light). Place one under a UV lamp directly (changes color) and one behind a UV-blocking filter (mimics ozone layer - no change). Demonstrates ozone's protective role."
            }
        ]
    }
]

# Build the dataset
data = {
    "metadata": {
        "subject": "Chemistry",
        "class": 9,
        "board": "ICSE",
        "textbook": "Concise Chemistry - Selina Publishers",
        "academic_year": "2026-27",
        "data_type": "Enriched RAG Dataset",
        "total_chapters": len(CHAPTERS),
        "description": "Comprehensive ICSE Class 9 Chemistry dataset covering the language of chemistry, chemical reactions, water, atomic structure, periodic table, hydrogen, gas laws, and atmospheric pollution.",
        "enriched_topics_added": sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS),
        "enrichment_date": "2026-12-03"
    },
    "chapters": CHAPTERS
}

# Write JSON
json_path = OUT / "icse_class9_chemistry_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print(f"Written: {json_path} ({json_path.stat().st_size} bytes)")

# Write RAG CSV (granular rows from definitions, key_concepts, examples, exercises, facts)
csv_path = OUT / "icse_class9_chemistry_rag.csv"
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
enr_path = OUT / "icse_class9_chemistry_enriched_rag.csv"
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

print("\n=== Build Complete ===")
print(f"Chapters: {len(CHAPTERS)}")
print(f"Total enriched topics: {enr_count}")
