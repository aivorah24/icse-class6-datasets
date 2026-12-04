#!/usr/bin/env python3
"""
Build ICSE Class 10 Chemistry dataset in the same format as Class 6/7/8/9/10-Biology.
Generates:
  - class10/chemistry/icse_class10_chemistry_complete.json
  - class10/chemistry/icse_class10_chemistry_rag.csv
  - class10/chemistry/icse_class10_chemistry_enriched_rag.csv

ICSE Class 10 Chemistry (Concise Chemistry - Selina Publishers) Chapters:
1.  Periodic Properties and Variations of Properties
2.  Chemical Bonding
3.  Acids, Bases and Salts
4.  Analytical Chemistry
5.  Mole Concept and Stoichiometry
6.  Electrochemistry
7.  Metallurgy
8.  Study of Compounds — Hydrogen Chloride
9.  Study of Compounds — Ammonia
10. Study of Compounds — Nitric Acid
11. Study of Compounds — Sulphuric Acid
12. Organic Chemistry
"""
import json, csv, os
from pathlib import Path
from datetime import date

OUT = Path("/opt/sandbox/workspace/pokee_claw_workspace_20261204/icse-class6-datasets/class10/chemistry")
OUT.mkdir(parents=True, exist_ok=True)

TODAY = date.today().isoformat()

CHAPTERS = [
    {
        "id": 1,
        "title": "Periodic Properties and Variations of Properties",
        "definitions": {
            "Periodic table": "A tabular arrangement of elements in order of increasing atomic number, grouping elements with similar properties in the same vertical column (group).",
            "Periodicity": "The recurrence of similar physical and chemical properties of elements at regular intervals when elements are arranged in order of increasing atomic number.",
            "Group (family)": "A vertical column in the periodic table; elements in the same group have the same number of valence electrons and similar chemical properties (18 groups in the modern table).",
            "Period": "A horizontal row in the periodic table; there are 7 periods. Elements in a period have the same number of electron shells.",
            "Atomic size (atomic radius)": "The distance from the nucleus to the outermost electron shell of an atom, usually measured in picometres (pm) or angstroms (Å).",
            "Metallic character": "The tendency of an element to lose electrons and form positive ions (cations); metals are electropositive.",
            "Non-metallic character": "The tendency of an element to gain electrons and form negative ions (anions); non-metals are electronegative.",
            "Ionization energy (ionization potential)": "The energy required to remove the most loosely bound electron from a neutral gaseous atom to form a cation.",
            "Electron affinity": "The energy released when an electron is added to a neutral gaseous atom to form an anion.",
            "Electronegativity": "The tendency of an atom in a molecule to attract the shared pair of electrons toward itself (measured on the Pauling scale).",
            "Valence electrons": "The electrons present in the outermost (valence) shell of an atom; they determine the chemical properties and valency.",
            "Noble gases": "Elements of Group 18 (He, Ne, Ar, Kr, Xe, Rn) with a complete octet (duplet for He); they are chemically inert due to stable electronic configuration.",
            "Alkali metals": "Elements of Group 1 (Li, Na, K, Rb, Cs, Fr); highly reactive metals with one valence electron.",
            "Alkaline earth metals": "Elements of Group 2 (Be, Mg, Ca, Sr, Ba, Ra); reactive metals with two valence electrons.",
            "Halogens": "Elements of Group 17 (F, Cl, Br, I, At); highly reactive non-metals with seven valence electrons.",
            "Transition elements": "Elements of Groups 3–12 (d-block); have partially filled d-orbitals, show variable oxidation states, and form coloured compounds.",
            "Metalloids": "Elements with properties intermediate between metals and non-metals (e.g., B, Si, Ge, As, Sb, Te); lie along the staircase line.",
            "Dobereiner's triads": "Groups of three elements with similar properties where the atomic mass of the middle element is approximately the average of the other two.",
            "Newlands' law of octaves": "When elements are arranged by increasing atomic mass, every eighth element has properties similar to the first (valid only up to calcium).",
            "Mendeleev's periodic law": "The properties of elements are a periodic function of their atomic masses.",
            "Modern periodic law": "The properties of elements are a periodic function of their atomic numbers (proposed by Henry Moseley, 1913).",
            "Anomaly of Mendeleev's table": "Some elements were placed against increasing atomic mass order (e.g., Co/Ni, Te/I) to keep them in correct groups; resolved by using atomic number."
        },
        "key_concepts": {
            "modern_table_basis": "The modern periodic table is based on atomic number (not atomic mass). Elements are arranged in 7 periods and 18 groups.",
            "group_trend_valence": "All elements in a group have the same number of valence electrons, hence similar chemical properties and the same valency.",
            "period_trend_shells": "All elements in a period have the same number of electron shells; valence electrons increase from 1 to 8 across a period.",
            "atomic_size_trend_group": "Atomic size increases down a group as new electron shells are added, increasing the distance from the nucleus.",
            "atomic_size_trend_period": "Atomic size decreases across a period (left to right) because nuclear charge increases while shells remain the same, pulling electrons closer.",
            "metallic_trend": "Metallic character decreases across a period (elements hold electrons more tightly) and increases down a group (outer electrons are farther, easier to lose).",
            "nonmetallic_trend": "Non-metallic character increases across a period and decreases down a group.",
            "ionization_energy_trend": "Ionization energy increases across a period (smaller size, higher nuclear charge) and decreases down a group (larger size, shielding).",
            "electronegativity_trend": "Electronegativity increases across a period and decreases down a group. Fluorine (4.0) is the most electronegative element.",
            "electron_affinity_trend": "Electron affinity generally becomes more negative (more energy released) across a period and less negative down a group. Halogens have the highest electron affinity.",
            "noble_gas_stability": "Noble gases have a stable octet (He: duplet), so they have very high ionization energy, near-zero electron affinity, and are chemically inert.",
            "shielding_effect": "Inner-shell electrons repel outer-shell electrons, reducing the effective nuclear charge felt by valence electrons; increases down a group.",
            "variable_valency": "Transition elements show variable valency because both ns and (n-1)d electrons can participate in bonding (e.g., Fe²⁺/Fe³⁺, Cu⁺/Cu²⁺)."
        },
        "notable_figures": [
            "Johann Wolfgang Döbereiner (1780–1849) — proposed triads (1817)",
            "John Newlands (1837–1898) — law of octaves (1865)",
            "Dmitri Mendeleev (1834–1907) — Mendeleev's periodic table (1869); predicted properties of undiscovered elements (Ga, Sc, Ge)",
            "Lothar Meyer (1830–1895) — independently developed a periodic table based on atomic volume",
            "Henry Moseley (1887–1915) — established atomic number as the basis of the periodic table (1913) via X-ray spectroscopy",
            "Glenn T. Seaborg (1912–1999) — rearranged the table to include the actinide series; discovered plutonium and other transuranium elements"
        ],
        "important_events": [
            "1817 — Döbereiner introduced triads",
            "1865 — Newlands proposed the law of octaves",
            "1869 — Mendeleev published his periodic table, leaving gaps for undiscovered elements",
            "1871 — Mendeleev predicted properties of eka-aluminium (Ga), eka-boron (Sc), eka-silicon (Ge)",
            "1913 — Moseley's X-ray experiments established atomic number as the fundamental property",
            "1940s — Seaborg reorganized the table to include actinides and discovered transuranium elements"
        ],
        "worked_examples": [
            {"topic": "Group Trend", "question": "Why do elements in the same group have similar chemical properties?", "answer": "Elements in the same group have the same number of valence electrons, which determine chemical behaviour. For example, all Group 1 elements (Li, Na, K) have 1 valence electron and form +1 ions, reacting vigorously with water."},
            {"topic": "Atomic Size", "question": "Arrange Na, Mg, Al, Si in order of increasing atomic size. Explain.", "answer": "Si < Al < Mg < Na. All are in Period 3. Across a period, atomic size decreases because nuclear charge increases while the number of shells stays the same, pulling electrons closer."},
            {"topic": "Metallic Character", "question": "Which is more metallic: Na or Mg? Why?", "answer": "Na is more metallic than Mg. Both are in Period 3, but Na is to the left. Metallic character decreases across a period as nuclear charge increases, making it harder to lose electrons."},
            {"topic": "Electronegativity", "question": "Arrange F, Cl, Br, I in order of decreasing electronegativity.", "answer": "F > Cl > Br > I. All are Group 17 (halogens). Electronegativity decreases down a group as atomic size increases and the nucleus attracts bonding electrons less strongly."},
            {"topic": "Noble Gases", "question": "Why are noble gases chemically inert?", "answer": "Noble gases have a stable octet (full valence shell: ns²np⁶, except He which has 1s²). This stable configuration gives them very high ionization energy and no tendency to gain, lose, or share electrons."}
        ],
        "exercises": [
            {"question": "State the Modern Periodic Law.", "answer": "The properties of elements are a periodic function of their atomic numbers."},
            {"question": "How many periods and groups are in the modern periodic table?", "answer": "7 periods and 18 groups."},
            {"question": "Why does atomic size increase down a group?", "answer": "Down a group, each successive element has an additional electron shell, increasing the distance between the nucleus and the outermost electrons, so atomic size increases."},
            {"question": "Arrange Li, Na, K in order of increasing reactivity. Explain.", "answer": "Li < Na < K. All are Group 1 alkali metals. Reactivity increases down the group as atomic size increases and the single valence electron is lost more easily (lower ionization energy)."},
            {"question": "Which element has the highest electronegativity? What is its value?", "answer": "Fluorine (F), with an electronegativity of 4.0 on the Pauling scale."},
            {"question": "What is the valency of elements in Group 17? Why?", "answer": "Valency is 1. Group 17 elements (halogens) have 7 valence electrons and need 1 more electron to complete their octet, so they gain 1 electron to form -1 ions."},
            {"question": "Why are transition elements called 'transition' elements?", "answer": "They lie between the highly reactive s-block metals and the less reactive p-block elements, showing intermediate properties. They also have partially filled d-orbitals."},
            {"question": "State two anomalies of Mendeleev's periodic table.", "answer": "1. Some elements were placed against increasing atomic mass order (e.g., Co before Ni). 2. Isotopes could not be given separate places. Both were resolved by using atomic number."},
            {"question": "Identify the type of element: atomic number 12. Give its group and period.", "answer": "Atomic number 12 is magnesium (Mg), electronic configuration 2,8,2. It is in Group 2 (2 valence electrons) and Period 3 (3 shells). It is an alkaline earth metal."},
            {"question": "Explain why ionization energy decreases down a group.", "answer": "Down a group, atomic size increases and the shielding effect of inner shells increases. The outermost electron is farther from the nucleus and less strongly attracted, so less energy is needed to remove it."}
        ],
        "key_facts": [
            "Mendeleev left gaps for undiscovered elements and correctly predicted gallium (eka-aluminium), scandium (eka-boron), and germanium (eka-silicon).",
            "Moseley's work (1913) showed that X-ray frequency is related to atomic number, not atomic mass.",
            "Francium (Fr) is the most metallic element; fluorine (F) is the most non-metallic/electronegative.",
            "Helium has only 2 valence electrons (1s²) but is placed in Group 18 because it has a stable, filled shell.",
            "The lanthanides and actinides (inner transition elements) are placed separately at the bottom of the table.",
            "Hydrogen is placed in Group 1 but shows properties of both alkali metals and halogens; its position is still debated.",
            "There are 118 confirmed elements; the first 94 occur naturally, the rest are synthetic.",
            "Elements in Group 18 were once called 'inert gases' but xenon and krypton compounds (e.g., XeF₂, XeF₄) have been synthesized (Neil Bartlett, 1962)."
        ],
        "enriched_topics": [
            {
                "topic": "Effective Nuclear Charge and Periodic Trends",
                "sub_topic": "The Underlying Cause of Periodicity",
                "detailed_content": "Periodic trends are governed by the effective nuclear charge (Z_eff), the net positive charge experienced by valence electrons. Z_eff = Z (atomic number) − S (shielding constant). Across a period, Z increases while shielding (S) stays nearly constant (electrons added to the same shell), so Z_eff increases. This pulls electrons closer (smaller atomic size), increases ionization energy and electronegativity. Down a group, new shells are added; although Z increases, the shielding from inner shells increases proportionally, so Z_eff changes little, but the greater distance and shielding make outer electrons easier to remove (lower ionization energy, larger size). This concept unifies all periodic trends and explains exceptions (e.g., the slightly lower ionization energy of Group 13 vs Group 2 due to s→p subshell energy difference).",
                "key_concepts": ["effective nuclear charge", "Z_eff", "shielding effect", "penetration", "subshell energy", "Coulombic attraction"],
                "formulas": ["Z_eff = Z − S (Slater's rules estimate S)"],
                "examples": ["Across Period 2: Li (Z_eff ~1.3) to Ne (Z_eff ~5.8), size decreases from 152 pm to 71 pm", "Group 13 (B) has lower ionization energy than Group 2 (Be) because the 2p electron is easier to remove than a 2s electron", "Noble gases have the highest Z_eff in their period, explaining their inertness"],
                "experiment": "Plot atomic radius vs atomic number for Period 3 elements (Na to Ar) and observe the steady decrease, correlating with increasing nuclear charge."
            },
            {
                "topic": "Mendeleev's Predictions and Their Validation",
                "sub_topic": "The Triumph of the Periodic Law",
                "detailed_content": "Mendeleev's greatest achievement was predicting the existence and properties of elements he called eka-aluminium, eka-boron, and eka-silicon (eka = 'one beyond' in Sanskrit). He predicted their atomic masses, densities, melting points, and oxide/chloride formulas. When gallium (1875), scandium (1879), and germanium (1886) were discovered, their properties matched Mendeleev's predictions remarkably closely. For example, Mendeleev predicted eka-aluminium would have atomic mass ~68, density 5.9 g/cm³, and form an oxide Ea₂O₃. Gallium was found with atomic mass 69.7, density 5.904 g/cm³, and oxide Ga₂O₃. This validation established the periodic law as a powerful predictive tool in chemistry and demonstrated that elemental properties are fundamentally periodic.",
                "key_concepts": ["eka-aluminium", "eka-boron", "eka-silicon", "predictive power", "gallium", "scandium", "germanium"],
                "formulas": ["Predicted oxide: Ea₂O₃; Predicted chloride: EaCl₃"],
                "examples": ["Eka-aluminium → Gallium (Ga): predicted density 5.9, found 5.904 g/cm³", "Eka-silicon → Germanium (Ge): predicted atomic mass 72, found 72.6", "Mendeleev corrected the atomic masses of Be, In, and U based on his table"],
                "experiment": "Compare the predicted properties from Mendeleev's table with the actual discovered values for Ga, Sc, and Ge to appreciate the accuracy of his predictions."
            },
            {
                "topic": "Anomalies and Exceptions in Periodic Trends",
                "sub_topic": "When the Rules Don't Apply",
                "detailed_content": "Several exceptions refine our understanding of periodic trends. (1) Ionization energy: Be > B and N > O in Period 2. Be (2s²) has a fully filled s-subshell (stable), so removing an electron requires more energy than B (2s²2p¹). N (2s²2p³) has a half-filled p-subshell (stable), so O (2s²2p⁴) loses an electron more easily. (2) Electron affinity: F has lower (less negative) electron affinity than Cl because F's small size causes electron-electron repulsion in the compact 2p subshell. (3) Noble gas compounds: Xe forms XeF₂, XeF₄, XeO₃ despite being 'inert' — the larger Xe has lower ionization energy, allowing bonding with highly electronegative F and O. These exceptions highlight the roles of subshell structure, electron repulsion, and atomic size beyond simple Z_eff arguments.",
                "key_concepts": ["half-filled stability", "fully-filled stability", "electron-electron repulsion", "subshell energy", "anomaly", "exception"],
                "formulas": ["Be (2s²) > B (2s²2p¹) in ionization energy", "N (2s²2p³) > O (2s²2p⁴) in ionization energy", "Cl (−349 kJ/mol) > F (−328 kJ/mol) in electron affinity"],
                "examples": ["Be has higher IE than B due to stable 2s² configuration", "N has higher IE than O due to stable half-filled 2p³", "F has lower electron affinity than Cl due to small size and repulsion"],
                "experiment": "Plot first ionization energy across Period 2 and observe the dips at B and O, explaining them via subshell stability and electron repulsion."
            }
        ]
    },
    {
        "id": 2,
        "title": "Chemical Bonding",
        "definitions": {
            "Chemical bond": "A strong attractive force that holds atoms or ions together in a molecule or crystal, resulting in a more stable, lower-energy arrangement.",
            "Ionic bond (electrovalent bond)": "A bond formed by the complete transfer of one or more electrons from a metal atom to a non-metal atom, resulting in oppositely charged ions held together by electrostatic attraction.",
            "Covalent bond": "A bond formed by the mutual sharing of one or more pairs of electrons between two non-metal atoms.",
            "Coordinate (dative) bond": "A covalent bond in which both shared electrons come from the same atom (the donor), which donates a lone pair to an acceptor atom.",
            "Lone pair": "A pair of valence electrons that is not shared in bonding and remains on one atom (e.g., the lone pair on N in NH₃).",
            "Shared pair (bonding pair)": "A pair of electrons shared between two atoms in a covalent bond.",
            "Octet rule": "Atoms tend to gain, lose, or share electrons to achieve a stable configuration of 8 electrons in their valence shell (like noble gases).",
            "Duplet rule": "Atoms (like H, He, Li) tend to achieve 2 electrons in their valence shell for stability.",
            "Electrovalency": "The number of electrons an atom loses, gains, or shares to form an ionic bond (e.g., Na⁺ has electrovalency +1, Cl⁻ has −1).",
            "Covalency": "The number of electron pairs an atom shares to form covalent bonds (e.g., C in CH₄ has covalency 4).",
            "Polar covalent bond": "A covalent bond between atoms of different electronegativities, where the shared electrons are displaced toward the more electronegative atom (e.g., H–Cl).",
            "Non-polar covalent bond": "A covalent bond between identical atoms with equal sharing of electrons (e.g., H–H, Cl–Cl).",
            "Electrolyte": "A substance that conducts electricity in molten or aqueous state due to the presence of free ions (e.g., NaCl solution).",
            "Non-electrolyte": "A substance that does not conduct electricity in any state because it has no free ions (e.g., sugar, urea).",
            "Strong electrolyte": "A substance that ionizes completely in solution (e.g., strong acids, strong bases, most salts).",
            "Weak electrolyte": "A substance that ionizes only partially in solution (e.g., acetic acid, ammonia).",
            "Redox reaction": "A reaction involving simultaneous oxidation (loss of electrons) and reduction (gain of electrons).",
            "Oxidation": "Loss of electrons (or increase in oxidation state); the substance losing electrons is the reducing agent.",
            "Reduction": "Gain of electrons (or decrease in oxidation state); the substance gaining electrons is the oxidizing agent.",
            "Oxidation state (number)": "The hypothetical charge an atom would have if all bonds were 100% ionic.",
            "VSEPR theory": "Valence Shell Electron Pair Repulsion theory; predicts molecular shapes based on the repulsion between electron pairs around the central atom.",
            "Hydrogen bond": "A weak electrostatic attraction between a hydrogen atom bonded to a highly electronegative atom (F, O, N) and a lone pair on another electronegative atom."
        },
        "key_concepts": {
            "ionic_formation": "Ionic bonds form between metals (low IE, electropositive) and non-metals (high EA, electronegative). The metal loses electrons to form a cation; the non-metal gains them to form an anion. Example: Na + Cl → Na⁺ + Cl⁻ → NaCl.",
            "covalent_formation": "Covalent bonds form between non-metals with similar electronegativities. Atoms share electrons to complete their octets. Example: H + H → H:H (H₂); Cl + Cl → Cl:Cl (Cl₂).",
            "coordinate_formation": "A coordinate bond forms when one atom has a lone pair and another has an empty orbital. Example: NH₃ + H⁺ → NH₄⁺ (N donates lone pair to H⁺); H₂O + H⁺ → H₃O⁺.",
            "octet_achievers": "Atoms achieve octet by losing (metals: Na→Na⁺), gaining (non-metals: Cl→Cl⁻), or sharing (covalent: C in CH₄) electrons. Exceptions: H/He (duplet), and molecules with incomplete (BF₃) or expanded (PCl₅, SF₆) octets.",
            "ionic_properties": "Ionic compounds: high melting/boiling points, hard and brittle, soluble in water (polar solvents), conduct electricity in molten/aqueous state (free ions), non-conductive as solids.",
            "covalent_properties": "Covalent compounds: low melting/boiling points, soft, soluble in organic (non-polar) solvents, non-conductive (no free ions), exist as gases/liquids/soft solids.",
            "polarity": "In polar covalent bonds, unequal sharing creates partial charges (δ⁺ and δ⁻), making the molecule polar (e.g., HCl, H₂O). Non-polar molecules have symmetric charge distribution (e.g., CO₂, CH₄).",
            "redox_electron_transfer": "In ionic bond formation, oxidation and reduction occur together. Na is oxidized (loses e⁻), Cl is reduced (gains e⁻). The oxidizing agent (Cl) gains electrons; the reducing agent (Na) loses them.",
            "vsepr_shapes": "Molecular shapes: 2 bond pairs → linear (CO₂); 3 bond pairs → trigonal planar (BF₃); 4 bond pairs → tetrahedral (CH₄); 2 bond + 1 lone → bent (H₂O); 3 bond + 1 lone → trigonal pyramidal (NH₃).",
            "hydrogen_bonding": "Hydrogen bonding occurs in H₂O, NH₃, HF where H is bonded to F, O, or N. It explains high boiling points, ice's lower density, and the structure of DNA/proteins. It is stronger than van der Waals forces but weaker than covalent/ionic bonds.",
            "electronegativity_difference": "Bond type depends on electronegativity difference (ΔEN): ΔEN > 1.7 → ionic; 0.4 < ΔEN < 1.7 → polar covalent; ΔEN < 0.4 → non-polar covalent.",
            "lattice_energy": "The energy released when gaseous ions combine to form one mole of an ionic crystal. Higher lattice energy → higher melting point and greater stability (depends on ion charge and size)."
        },
        "notable_figures": [
            "Gilbert N. Lewis (1875–1946) — proposed the Lewis dot structure and the covalent bond (1916); 'Lewis acids/bases'",
            "Walter Kossel (1888–1956) — independently proposed the ionic bond theory (1916)",
            "Irving Langmuir (1881–1957) — extended Lewis's ideas; coined 'covalent bond' (1919)",
            "Linus Pauling (1901–1994) — developed valence bond theory, electronegativity scale, and the nature of the chemical bond (Nobel Prize 1954)",
            "Ronald Gillespie & Ronald Nyholm (1950s) — developed VSEPR theory to predict molecular shapes",
            "Robert Mulliken (1896–1986) — molecular orbital theory; electronegativity scale (Nobel Prize 1966)"
        ],
        "important_events": [
            "1916 — Lewis and Kossel independently proposed theories of chemical bonding (covalent and ionic)",
            "1919 — Langmuir coined the term 'covalent bond' and expanded Lewis's octet rule",
            "1931 — Pauling published 'The Nature of the Chemical Bond', foundational text",
            "1940 — Gillespie and Nyholm developed VSEPR theory",
            "1952 — Bartlett synthesized the first noble gas compound (XePtF₆), challenging the octet rule's limits"
        ],
        "worked_examples": [
            {"topic": "Ionic Bond", "question": "Explain the formation of NaCl by electron transfer.", "answer": "Sodium (2,8,1) loses 1 electron to form Na⁺ (2,8), achieving a stable octet. Chlorine (2,8,7) gains 1 electron to form Cl⁻ (2,8,8). The oppositely charged ions attract electrostatically to form NaCl. Na is oxidized (reducing agent); Cl is reduced (oxidizing agent)."},
            {"topic": "Covalent Bond", "question": "Show the formation of a chlorine molecule (Cl₂) by sharing.", "answer": "Each Cl atom (2,8,7) has 7 valence electrons and needs 1 more. Two Cl atoms share one pair of electrons, each achieving an octet: Cl:Cl or Cl–Cl. This is a single non-polar covalent bond."},
            {"topic": "Coordinate Bond", "question": "Explain the formation of the ammonium ion (NH₄⁺).", "answer": "NH₃ has a lone pair on nitrogen. When it reacts with H⁺ (which has an empty orbital), N donates its lone pair to H⁺, forming a coordinate bond: NH₃ + H⁺ → NH₄⁺. All four N–H bonds in NH₄⁺ are identical."},
            {"topic": "Polarity", "question": "Why is HCl a polar molecule?", "answer": "Cl (EN 3.0) is more electronegative than H (EN 2.1). The shared electron pair is displaced toward Cl, giving Cl a partial negative charge (δ⁻) and H a partial positive charge (δ⁺), making HCl polar."},
            {"topic": "Molecular Shape", "question": "Predict the shape of a water molecule (H₂O).", "answer": "O in H₂O has 2 bond pairs and 2 lone pairs (4 electron pairs total). According to VSEPR, this gives a bent (V-shaped) geometry with a bond angle of ~104.5° (less than 109.5° due to lone pair repulsion)."}
        ],
        "exercises": [
            {"question": "Define an ionic bond. Give one example.", "answer": "An ionic bond is formed by the complete transfer of electrons from a metal to a non-metal, creating oppositely charged ions held by electrostatic attraction. Example: NaCl (sodium chloride)."},
            {"question": "What is a covalent bond? Show the formation of H₂.", "answer": "A covalent bond is formed by mutual sharing of electron pairs between non-metal atoms. In H₂, two H atoms (1s¹) share one pair: H:H, each achieving a duplet."},
            {"question": "Explain a coordinate bond with an example.", "answer": "A coordinate bond is a covalent bond where both shared electrons come from one atom (the donor). Example: In NH₄⁺, N donates its lone pair to H⁺. In H₃O⁺, O donates a lone pair to H⁺."},
            {"question": "State the octet rule. Give two exceptions.", "answer": "The octet rule states that atoms tend to gain, lose, or share electrons to achieve 8 valence electrons. Exceptions: (1) Incomplete octet — BF₃ (B has 6 electrons); (2) Expanded octet — PCl₅ (P has 10 electrons), SF₆ (S has 12)."},
            {"question": "Why do ionic compounds conduct electricity in molten state but not in solid state?", "answer": "In solid state, ions are fixed in a lattice and cannot move. In molten (or aqueous) state, ions are free to move and carry electric charge."},
            {"question": "Differentiate between polar and non-polar covalent bonds.", "answer": "Polar covalent: unequal sharing of electrons due to electronegativity difference (e.g., H–Cl). Non-polar covalent: equal sharing between identical atoms (e.g., Cl–Cl)."},
            {"question": "What is a redox reaction? Identify oxidation and reduction in 2Mg + O₂ → 2MgO.", "answer": "A redox reaction involves simultaneous oxidation (loss of e⁻) and reduction (gain of e⁻). Mg is oxidized (Mg → Mg²⁺ + 2e⁻); O₂ is reduced (O₂ + 4e⁻ → 2O²⁻). Mg is the reducing agent; O₂ is the oxidizing agent."},
            {"question": "Predict the shape of methane (CH₄) and ammonia (NH₃).", "answer": "CH₄: 4 bond pairs, 0 lone pairs → tetrahedral (109.5°). NH₃: 3 bond pairs, 1 lone pair → trigonal pyramidal (107°)."},
            {"question": "Why does water have a higher boiling point than H₂S?", "answer": "Water molecules form strong intermolecular hydrogen bonds (H bonded to O), requiring more energy to break. H₂S has weaker van der Waals forces (S is less electronegative, no significant H-bonding), so it boils at a lower temperature."},
            {"question": "Classify as electrolyte or non-electrolyte: NaCl, sugar, acetic acid, glucose.", "answer": "Electrolytes: NaCl (strong), acetic acid (weak). Non-electrolytes: sugar, glucose (no ions in solution)."}
        ],
        "key_facts": [
            "Lewis dot structures use dots to represent valence electrons around an element's symbol.",
            "The ionic bond is non-directional; covalent bonds are directional (have specific orientations).",
            "Diamond (C) has a giant covalent network, giving it extreme hardness and high melting point.",
            "Graphite (C) has layered covalent structure with delocalized electrons, making it a conductor and lubricant.",
            "The bond length is the distance between the nuclei of two bonded atoms; bond energy is the energy needed to break the bond.",
            "Multiple bonds: double (O=O, C=O) and triple (N≡N, C≡C) are shorter and stronger than single bonds.",
            "Hydrogen bonding is responsible for the double-helix structure of DNA (base pairing).",
            "Pauling's electronegativity scale is the most widely used; fluorine = 4.0, francium ≈ 0.7."
        ],
        "enriched_topics": [
            {
                "topic": "Lewis Dot Structures and Formal Charge",
                "sub_topic": "Drawing and Evaluating Molecular Structures",
                "detailed_content": "Lewis structures show valence electrons as dots and bonds as lines. To draw one: (1) Count total valence electrons. (2) Arrange atoms (least electronegative central, except H). (3) Form single bonds, then complete octets. (4) Use double/triple bonds if needed. Formal charge (FC) helps choose the best structure: FC = (valence e⁻) − (non-bonding e⁻) − ½(bonding e⁻). The most stable structure has formal charges closest to zero, with negative FC on the more electronegative atom. Example: In CO₂, O=C=O, all FC = 0 (best). In the carbonate ion (CO₃²⁻), resonance structures exist with delocalized electrons. Formal charge and resonance explain why some structures are preferred and how molecules like ozone (O₃) and benzene (C₆H₆) have intermediate bond characteristics.",
                "key_concepts": ["Lewis structure", "formal charge", "resonance", "delocalization", "octet", "valence electrons"],
                "formulas": ["Formal charge = V − N − B/2 (V = valence e⁻, N = non-bonding e⁻, B = bonding e⁻)"],
                "examples": ["CO₂: O=C=O, all formal charges = 0", "CO₃²⁻: three resonance structures with delocalized π electrons", "O₃: resonance between O=O–O and O–O=O"],
                "experiment": "Draw Lewis structures for CO₂, SO₂, and NO₃⁻, calculate formal charges, and identify the most stable structure and any resonance forms."
            },
            {
                "topic": "VSEPR Theory and Molecular Geometry",
                "sub_topic": "Predicting 3D Shapes of Molecules",
                "detailed_content": "VSEPR (Valence Shell Electron Pair Repulsion) theory states that electron pairs (bonding and lone) around a central atom repel each other and arrange to minimize repulsion. Lone pairs repel more strongly than bonding pairs (lone–lone > lone–bond > bond–bond), distorting ideal angles. Steric number (SN) = number of bond pairs + lone pairs. SN=2 → linear (180°); SN=3 → trigonal planar (120°); SN=4 → tetrahedral (109.5°); SN=5 → trigonal bipyramidal (90°, 120°); SN=6 → octahedral (90°). Molecular shape depends on how many are lone pairs: CH₄ (SN=4, 0 LP) = tetrahedral; NH₃ (SN=4, 1 LP) = trigonal pyramidal (107°); H₂O (SN=4, 2 LP) = bent (104.5°). Understanding shape explains polarity, reactivity, and biological function (e.g., enzyme-substrate fit).",
                "key_concepts": ["VSEPR", "steric number", "lone pair repulsion", "molecular geometry", "bond angle", "electron domain"],
                "formulas": ["SN = (number of atoms bonded) + (number of lone pairs)"],
                "examples": ["BeCl₂ (SN=2) → linear", "BF₃ (SN=3, 0 LP) → trigonal planar", "SF₄ (SN=5, 1 LP) → see-saw shape"],
                "experiment": "Use a molecular model kit to build CH₄, NH₃, and H₂O; measure bond angles and observe how lone pairs compress the angles from the ideal tetrahedral value."
            },
            {
                "topic": "Intermolecular Forces and Physical Properties",
                "sub_topic": "Why Substances Have Different Boiling Points",
                "detailed_content": "Intermolecular forces (IMFs) determine physical properties like boiling point, melting point, and solubility. Three main types (weakest to strongest): (1) London dispersion forces — present in all molecules; arise from temporary dipoles; stronger in larger molecules (e.g., I₂ is solid, Br₂ liquid, Cl₂/F₂ gases). (2) Dipole-dipole forces — between polar molecules (e.g., HCl). (3) Hydrogen bonding — a special strong dipole-dipole interaction when H is bonded to F, O, or N (e.g., H₂O, NH₃, HF). Hydrogen bonding explains water's anomalously high boiling point (100°C vs H₂S at −60°C), ice's lower density, and the high surface tension of water. 'Like dissolves like': polar solutes dissolve in polar solvents (ionic in water); non-polar in non-polar (oil in benzene).",
                "key_concepts": ["London dispersion", "dipole-dipole", "hydrogen bonding", "intermolecular force", "boiling point", "solubility"],
                "formulas": [],
                "examples": ["H₂O (100°C) >> H₂S (−60°C) due to H-bonding", "Ethanol (C₂H₅OH) is miscible with water (H-bonding); hexane is not", "Proteins and DNA structure stabilized by H-bonds"],
                "experiment": "Compare boiling points of water, ethanol, and hexane; explain the trend using intermolecular forces (H-bonding > dipole-dipole > dispersion)."
            }
        ]
    },
    {
        "id": 3,
        "title": "Acids, Bases and Salts",
        "definitions": {
            "Acid": "A substance that releases hydrogen ions (H⁺) or hydronium ions (H₃O⁺) as the only positive ions when dissolved in water (Arrhenius definition).",
            "Base": "A substance that releases hydroxide ions (OH⁻) as the only negative ions when dissolved in water (Arrhenius definition).",
            "Alkali": "A soluble base; a base that dissolves in water to give OH⁻ ions (e.g., NaOH, KOH).",
            "Hydronium ion (H₃O⁺)": "The ion formed when an H⁺ ion combines with a water molecule; the actual form of 'acidic hydrogen' in solution.",
            "Monoprotic acid": "An acid that ionizes to give one H⁺ (H₃O⁺) per molecule (e.g., HCl, HNO₃).",
            "Diprotic acid": "An acid that gives two H⁺ per molecule (e.g., H₂SO₄, H₂CO₃).",
            "Triprotic acid": "An acid that gives three H⁺ per molecule (e.g., H₃PO₄).",
            "Basicity of an acid": "The number of ionizable H⁺ ions per molecule of the acid.",
            "Acidity of a base": "The number of OH⁻ ions per molecule of the base (e.g., NaOH = 1, Ca(OH)₂ = 2).",
            "Strong acid": "An acid that ionizes completely in water (e.g., HCl, H₂SO₄, HNO₃).",
            "Weak acid": "An acid that ionizes partially in water (e.g., CH₃COOH, H₂CO₃, citric acid).",
            "Strong base": "A base that dissociates completely in water (e.g., NaOH, KOH).",
            "Weak base": "A base that dissociates partially in water (e.g., NH₄OH, Ca(OH)₂).",
            "pH scale": "A scale from 0–14 measuring the acidity or alkalinity of a solution; pH = −log[H⁺]. pH < 7 acidic, = 7 neutral, > 7 alkaline.",
            "Neutralization": "The reaction between an acid and a base to form a salt and water only.",
            "Salt": "A compound formed by the replacement of one or more H⁺ of an acid by a metal or ammonium ion.",
            "Normal salt": "A salt formed by complete replacement of all ionizable H⁺ of an acid (e.g., NaCl, Na₂SO₄).",
            "Acid salt": "A salt formed by partial replacement of H⁺ of a polybasic acid (e.g., NaHCO₃, NaHSO₄).",
            "Basic salt": "A salt containing OH⁻ groups along with a metal and acid radical (e.g., Pb(OH)Cl, basic copper carbonate).",
            "Double salt": "A salt that dissociates into two or more different cations or anions in solution (e.g., Mohr's salt (NH₄)₂Fe(SO₄)₂·6H₂O, potash alum).",
            "Complex salt": "A salt that contains a complex ion which does not dissociate further (e.g., K₄[Fe(CN)₆], [Cu(NH₃)₄]SO₄).",
            "Indicator": "A substance that changes colour in acidic, basic, or neutral solutions (e.g., litmus, methyl orange, phenolphthalein).",
            "Universal indicator": "A mixture of indicators that gives different colours at different pH values, used to estimate pH.",
            "Buffer solution": "A solution that resists changes in pH on the addition of small amounts of acid or base (e.g., blood, acetic acid + sodium acetate).",
            "Deliquescence": "The absorption of moisture from air by a substance until it dissolves in the absorbed water (e.g., NaOH, CaCl₂).",
            "Efflorescence": "The loss of water of crystallization to the atmosphere, causing a crystalline salt to become powdery (e.g., Na₂CO₃·10H₂O → Na₂CO₃).",
            "Hygroscopy": "The absorption of moisture from air without dissolving (e.g., concentrated H₂SO₄, silica gel)."
        },
        "key_concepts": {
            "arrhenius_theory": "Arrhenius acids produce H⁺(H₃O⁺) in water; bases produce OH⁻. Limitation: only applies to aqueous solutions and doesn't explain NH₃ (a base without OH⁻).",
            "bronsted_lowry_theory": "Acid = proton (H⁺) donor; Base = proton acceptor. Explains NH₃ as a base (accepts H⁺ to form NH₄⁺). Introduces conjugate acid-base pairs.",
            "hydronium_formation": "H⁺ cannot exist alone; it combines with H₂O: H⁺ + H₂O → H₃O⁺. Acids are always represented as producing H₃O⁺ in water.",
            "ph_calculation": "pH = −log[H₃O⁺]. Pure water: [H₃O⁺] = 10⁻⁷, pH = 7. Acid: pH < 7; Base: pH > 7. pOH = −log[OH⁻]; pH + pOH = 14.",
            "strength_vs_concentration": "Strength refers to degree of ionization (strong/weak); concentration refers to amount per volume (dilute/concentrated). A dilute strong acid can have higher pH than a concentrated weak acid.",
            "neutralization_reaction": "Acid + Base → Salt + Water. Example: HCl + NaOH → NaCl + H₂O. It is exothermic. At equivalence point, pH depends on the salt (neutral for strong acid + strong base).",
            "salt_preparation": "Methods: (1) Direct combination (Fe + S → FeS), (2) Acid + metal (Zn + H₂SO₄ → ZnSO₄ + H₂), (3) Acid + base (neutralization), (4) Acid + carbonate (CaCO₃ + 2HCl → CaCl₂ + CO₂ + H₂O), (5) Precipitation (double decomposition).",
            "indicators": "Litmus: red in acid, blue in base. Methyl orange: red in acid, yellow in base. Phenolphthalein: colourless in acid, pink in base. Universal indicator gives a full pH colour range.",
            "ph_importance": "Blood pH 7.35–7.45 (buffered); stomach pH 1.5–3.5 (HCl for digestion); soil pH affects plant growth; acid rain pH < 5.6 damages ecosystems.",
            "common_acids": "HCl (hydrochloric), H₂SO₄ (sulphuric), HNO₃ (nitric) — mineral/strong acids. CH₃COOH (acetic), citric, tartaric, lactic — organic/weak acids found in food.",
            "common_bases": "NaOH (caustic soda), KOH (caustic potash), NH₄OH (ammonia solution), Ca(OH)₂ (slaked lime), Mg(OH)₂ (milk of magnesia).",
            "water_of_crystallization": "Some salts crystallize with a fixed number of water molecules (e.g., CuSO₄·5H₂O blue vitriol, Na₂CO₃·10H₂O washing soda). Heating removes it, changing colour/structure."
        },
        "notable_figures": [
            "Svante Arrhenius (1859–1927) — proposed the acid-base theory (1884); Nobel Prize 1903",
            "Johannes Brønsted (1879–1947) & Thomas Lowry (1874–1936) — independently proposed the proton theory of acids and bases (1923)",
            "Søren Sørensen (1868–1939) — introduced the pH scale (1909) while working at Carlsberg Laboratory",
            "Gilbert N. Lewis (1875–1946) — Lewis acid-base theory (electron pair acceptor/donor, 1923)",
            "Justus von Liebig (1803–1873) — defined acids as compounds containing replaceable hydrogen"
        ],
        "important_events": [
            "1884 — Arrhenius proposed his theory of acids and bases",
            "1909 — Sørensen introduced the pH concept",
            "1923 — Brønsted and Lowry proposed the proton-donor/acceptor theory",
            "1923 — Lewis proposed the electron-pair theory of acids and bases",
            "1930s — Development of the pH meter for accurate pH measurement"
        ],
        "worked_examples": [
            {"topic": "pH Calculation", "question": "What is the pH of a solution with [H⁺] = 10⁻³ M? Is it acidic or basic?", "answer": "pH = −log(10⁻³) = 3. Since pH < 7, the solution is acidic."},
            {"topic": "Neutralization", "question": "Write the balanced equation for the reaction between sulphuric acid and sodium hydroxide.", "answer": "H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O. This is a neutralization reaction producing sodium sulphate (a normal salt) and water."},
            {"topic": "Acid Salt", "question": "How is NaHCO₃ formed? Why is it an acid salt?", "answer": "NaHCO₃ (sodium hydrogen carbonate) is formed by partial neutralization of H₂CO₃: H₂CO₃ + NaOH → NaHCO₃ + H₂O. It is an acid salt because one H⁺ of the diprotic acid H₂CO₃ is still replaceable."},
            {"topic": "Strong vs Weak Acid", "question": "Why is HCl a strong acid but CH₃COOH a weak acid?", "answer": "HCl ionizes completely in water (HCl → H⁺ + Cl⁻), so it is strong. CH₃COOH ionizes only partially (CH₃COOH ⇌ CH₃COO⁻ + H⁺), so it is weak. Strength depends on the degree of ionization, not concentration."},
            {"topic": "Indicator", "question": "What colour does phenolphthalein show in NaOH solution and in HCl solution?", "answer": "Phenolphthalein is pink in NaOH (basic) and colourless in HCl (acidic). It is a useful indicator for strong acid–strong base titrations."}
        ],
        "exercises": [
            {"question": "Define an acid and a base according to Arrhenius.", "answer": "An acid is a substance that yields H⁺ (H₃O⁺) ions as the only positive ions in water. A base is a substance that yields OH⁻ ions as the only negative ions in water."},
            {"question": "What is the pH of pure water? What does it signify?", "answer": "Pure water has pH 7 at 25°C, meaning [H⁺] = [OH⁻] = 10⁻⁷ M. It is neutral — neither acidic nor basic."},
            {"question": "Differentiate between a strong acid and a concentrated acid.", "answer": "A strong acid ionizes completely in water (e.g., HCl). Concentration refers to the amount of acid per unit volume (dilute vs concentrated). A strong acid can be dilute, and a weak acid can be concentrated."},
            {"question": "Write the equation for the formation of hydronium ion.", "answer": "H⁺ + H₂O → H₃O⁺. (Or HCl + H₂O → H₃O⁺ + Cl⁻.)"},
            {"question": "Name an acid salt and a normal salt. How are they different?", "answer": "Acid salt: NaHCO₃ (sodium hydrogen carbonate) — formed by partial replacement of H⁺. Normal salt: NaCl (sodium chloride) — formed by complete replacement of H⁺."},
            {"question": "What happens when blue litmus is dipped in an acid? What about red litmus in a base?", "answer": "Blue litmus turns red in an acid. Red litmus turns blue in a base."},
            {"question": "Explain why NH₃ is a base even though it has no OH group.", "answer": "According to the Brønsted-Lowry theory, a base is a proton acceptor. NH₃ accepts H⁺ from water: NH₃ + H₂O ⇌ NH₄⁺ + OH⁻, producing OH⁻ ions, making the solution basic."},
            {"question": "How would you prepare copper sulphate crystals from copper oxide?", "answer": "React copper(II) oxide with dilute sulphuric acid: CuO + H₂SO₄ → CuSO₄ + H₂O. Filter off excess CuO, evaporate the filtrate, and crystallize to obtain blue CuSO₄·5H₂O crystals."},
            {"question": "What is a buffer solution? Give one example.", "answer": "A buffer solution resists pH change on adding small amounts of acid or base. Example: blood (bicarbonate buffer), or a mixture of acetic acid and sodium acetate."},
            {"question": "What is efflorescence? Give an example.", "answer": "Efflorescence is the loss of water of crystallization to the air, turning a crystalline salt into a powder. Example: Washing soda (Na₂CO₃·10H₂O) effloresces to form Na₂CO₃."}
        ],
        "key_facts": [
            "The word 'acid' comes from Latin 'acidus' meaning 'sour' (e.g., vinegar, lemon).",
            "Stomach acid is dilute HCl (pH ~1.5–3.5), essential for digestion and killing bacteria.",
            "Antacids (e.g., Mg(OH)₂, NaHCO₃) neutralize excess stomach acid to relieve acidity.",
            "Acid rain (pH < 5.6) is caused by SO₂ and NOₓ dissolving in rainwater, damaging buildings and aquatic life.",
            "Vinegar contains ~5% acetic acid (CH₃COOH); lemon juice contains citric acid.",
            "Sodium hydroxide (NaOH) is deliquescent; it absorbs moisture and CO₂ from air.",
            "Glauber's salt (Na₂SO₄·10H₂O) and Epsom salt (MgSO₄·7H₂O) are common hydrated salts.",
            "The pH of blood is tightly maintained at 7.35–7.45; deviation causes acidosis or alkalosis."
        ],
        "enriched_topics": [
            {
                "topic": "The Brønsted-Lowry and Lewis Theories",
                "sub_topic": "Beyond Arrhenius — Modern Acid-Base Concepts",
                "detailed_content": "The Arrhenius theory is limited to aqueous solutions. The Brønsted-Lowry theory (1923) broadens the definition: an acid is a proton (H⁺) donor, and a base is a proton acceptor. This explains why NH₃ is a base (it accepts H⁺: NH₃ + H₂O ⇌ NH₄⁺ + OH⁻) and introduces conjugate acid-base pairs (e.g., HCl/Cl⁻, NH₄⁺/NH₃). Water is amphoteric — it can act as both acid (donating H⁺ to NH₃) and base (accepting H⁺ from HCl). The Lewis theory (1923) is even broader: a Lewis acid accepts an electron pair (e.g., BF₃, AlCl₃), and a Lewis base donates an electron pair (e.g., NH₃, H₂O). This explains reactions with no proton transfer, such as BF₃ + NH₃ → F₃B←NH₃. These theories unify acid-base chemistry across different contexts.",
                "key_concepts": ["Brønsted-Lowry acid", "Brønsted-Lowry base", "conjugate pair", "amphoteric", "Lewis acid", "Lewis base", "proton transfer", "electron pair"],
                "formulas": ["Ka × Kb = Kw = 10⁻¹⁴ (for a conjugate pair at 25°C)"],
                "examples": ["H₂O is amphoteric: acts as acid with NH₃, as base with HCl", "BF₃ (Lewis acid) + NH₃ (Lewis base) → F₃B–NH₃", "HCO₃⁻ is amphoteric: can donate H⁺ (→ CO₃²⁻) or accept H⁺ (→ H₂CO₃)"],
                "experiment": "Test water's amphoteric nature: add HCl to water (water acts as base, forming H₃O⁺) and add NH₃ to water (water acts as acid, forming OH⁻); measure pH changes."
            },
            {
                "topic": "The pH Scale and Buffer Systems",
                "sub_topic": "Maintaining Stable pH in Biological and Chemical Systems",
                "detailed_content": "The pH scale (pH = −log[H⁺]) quantifies acidity. Each unit change represents a 10-fold change in [H⁺]. Buffers resist pH change and are vital in biology. A buffer consists of a weak acid and its conjugate base (or weak base and conjugate acid). The Henderson-Hasselbalch equation: pH = pKa + log([A⁻]/[HA]). Blood is buffered by the H₂CO₃/HCO₃⁻ system: excess H⁺ is neutralized by HCO₃⁻ (→ H₂CO₃ → CO₂ + H₂O, exhaled); excess OH⁻ is neutralized by H₂CO₃. The lungs and kidneys regulate this balance. Other buffers: phosphate buffer (intracellular), protein buffers (haemoglobin). Buffer capacity is the amount of acid/base a buffer can neutralize before pH changes significantly. Understanding buffers is crucial for medicine (IV fluids), agriculture (soil pH), and industry (fermentation).",
                "key_concepts": ["buffer", "Henderson-Hasselbalch", "pKa", "buffer capacity", "bicarbonate buffer", "blood pH", "homeostasis"],
                "formulas": ["pH = pKa + log([A⁻]/[HA])", "pH + pOH = 14", "Ka × Kb = 10⁻¹⁴"],
                "examples": ["Blood buffer: H₂CO₃ ⇌ H⁺ + HCO₃⁻ maintains pH 7.35–7.45", "Acetate buffer: CH₃COOH + CH₃COONa resists pH change around pH 4.75", "Antacids act as buffers to neutralize stomach acid"],
                "experiment": "Prepare an acetate buffer (acetic acid + sodium acetate). Add small amounts of HCl and NaOH; measure pH before and after. Compare with adding the same to pure water (pH changes drastically)."
            },
            {
                "topic": "Salt Hydrolysis and pH of Salt Solutions",
                "sub_topic": "Why Some Salt Solutions Are Not Neutral",
                "detailed_content": "Not all salt solutions are neutral (pH 7). When a salt dissolves, its ions may react with water (hydrolysis). (1) Salt of strong acid + strong base (e.g., NaCl): neither ion hydrolyzes; solution is neutral (pH 7). (2) Salt of strong acid + weak base (e.g., NH₄Cl): the cation (NH₄⁺) hydrolyzes: NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺, making the solution acidic (pH < 7). (3) Salt of weak acid + strong base (e.g., CH₃COONa): the anion (CH₃COO⁻) hydrolyzes: CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻, making the solution basic (pH > 7). (4) Salt of weak acid + weak base (e.g., CH₃COONH₄): pH depends on relative Ka and Kb. Understanding hydrolysis explains why washing soda (Na₂CO₃) is alkaline and why ammonium fertilizers acidify soil.",
                "key_concepts": ["salt hydrolysis", "cation hydrolysis", "anion hydrolysis", "acidic salt solution", "basic salt solution", "neutral salt"],
                "formulas": ["For NH₄⁺: Kh = Kw/Kb", "For CH₃COO⁻: Kh = Kw/Ka"],
                "examples": ["NaCl (strong acid + strong base) → neutral solution", "NH₄Cl (strong acid + weak base) → acidic solution", "CH₃COONa (weak acid + strong base) → basic solution"],
                "experiment": "Dissolve NaCl, NH₄Cl, and CH₃COONa in water; test each with pH paper. Observe: NaCl (pH 7), NH₄Cl (pH < 7), CH₃COONa (pH > 7), demonstrating salt hydrolysis."
            }
        ]
    },
    {
        "id": 4,
        "title": "Analytical Chemistry",
        "definitions": {
            "Analytical chemistry": "The branch of chemistry concerned with the identification (qualitative) and determination (quantitative) of the composition of substances.",
            "Qualitative analysis": "Analysis to identify the ions (cation and anion) present in a substance.",
            "Cation": "A positively charged ion (e.g., Na⁺, Ca²⁺, Fe³⁺, NH₄⁺).",
            "Anion": "A negatively charged ion (e.g., Cl⁻, SO₄²⁻, NO₃⁻, CO₃²⁻).",
            "Reagent": "A substance used in a chemical reaction to detect, measure, or transform another substance.",
            "Precipitate": "An insoluble solid that forms when two solutions are mixed.",
            "Amphoteric hydroxide": "A hydroxide that dissolves in both acids and alkalis (e.g., Al(OH)₃, Zn(OH)₂, Pb(OH)₂).",
            "Selective precipitation": "Using a specific reagent to precipitate one ion in the presence of others.",
            "Sodium hydroxide test": "Adding NaOH to a salt solution to identify cations by the colour and solubility of the precipitate formed.",
            "Ammonium hydroxide test": "Adding NH₄OH to a salt solution to identify cations by the precipitate's colour and solubility in excess reagent.",
            "Flame test": "A test where a metal ion imparts a characteristic colour to a non-luminous flame (e.g., Na⁺ → golden yellow, Cu²⁺ → blue-green).",
            "Confirmatory test": "A specific test that definitively identifies an ion.",
            "Wet analysis": "Qualitative analysis carried out in solution.",
            "Dry analysis": "Qualitative analysis involving heating, flame tests, and bead tests without dissolving the sample.",
            "Lime water test": "A test for CO₂; CO₂ turns lime water (Ca(OH)₂) milky due to CaCO₃ formation.",
            "Brown ring test": "A confirmatory test for nitrate (NO₃⁻); a brown ring of [Fe(NO)]SO₄ forms at the junction of two layers.",
            "Chlorine test": "Moist starch-iodide paper turns blue-black in the presence of chlorine.",
            "Sulphate test": "Adding BaCl₂ to a solution acidified with HCl; a white precipitate of BaSO₄ (insoluble in acids) confirms SO₄²⁻.",
            "Chloride test": "Adding AgNO₃ to a solution acidified with HNO₃; a white precipitate of AgCl (soluble in NH₄OH) confirms Cl⁻."
        },
        "key_concepts": {
            "naoh_cation_id": "NaOH identifies cations by precipitate colour and solubility in excess: Cu²⁺ (blue ppt, insoluble), Fe²⁺ (dirty green, insoluble), Fe³⁺ (reddish-brown, insoluble), Zn²⁺ (white, soluble in excess), Al³⁺ (white, soluble in excess), Pb²⁺ (white, soluble in excess), Ca²⁺ (white, insoluble), Mg²⁺ (white, insoluble).",
            "nh4oh_cation_id": "NH₄OH identifies cations: Cu²⁺ (pale blue ppt, soluble in excess → deep blue), Zn²⁺ (white ppt, soluble in excess), Al³⁺ (white ppt, insoluble in excess), Pb²⁺ (white ppt, insoluble in excess), Fe²⁺/Fe³⁺ (insoluble ppts).",
            "amphoteric_hydroxides": "Al(OH)₃, Zn(OH)₂, Pb(OH)₂ are amphoteric — they dissolve in both acids (forming salts) and alkalis (forming aluminates, zincates, plumbites). This distinguishes them from basic hydroxides like Ca(OH)₂, Mg(OH)₂.",
            "flame_test_colors": "Na⁺ → golden yellow; K⁺ → lilac (violet); Ca²⁺ → brick red; Ba²⁺ → apple green; Cu²⁺ → blue-green (apple green with HCl). Flame tests give quick cation identification.",
            "anion_deduction": "Anions are identified by their reactions with acids and specific reagents: CO₃²⁻ (effervescence with acid, CO₂ turns lime water milky), SO₄²⁻ (white BaSO₄ ppt with BaCl₂/HCl), Cl⁻ (white AgCl with AgNO₃/HNO₃), NO₃⁻ (brown ring test).",
            "precipitate_colors": "Common precipitates: Cu(OH)₂ (blue), Fe(OH)₂ (dirty green), Fe(OH)₃ (reddish-brown), Zn(OH)₂/Al(OH)₃/Pb(OH)₂ (white), CaCO₃ (white), BaSO₄ (white), AgCl (white), AgBr (pale yellow), AgI (yellow).",
            "solubility_rules": "All nitrates are soluble. All sodium, potassium, and ammonium salts are soluble. Most chlorides are soluble (except AgCl, PbCl₂). Most sulphates are soluble (except BaSO₄, PbSO₄, CaSO₄). Most carbonates are insoluble (except Na₂CO₃, K₂CO₃, (NH₄)₂CO₃).",
            "cation_colours_in_solution": "Cu²⁺ (blue), Fe²⁺ (pale green), Fe³⁺ (yellow/brown), Mn²⁺ (pale pink), Co²⁺ (pink), Ni²⁺ (green), Cr³⁺ (green/violet). Coloured solutions indicate transition metal cations.",
            "ammonium_test": "NH₄⁺ is confirmed by warming with NaOH; ammonia gas (NH₃) is released, which turns moist red litmus blue and gives white fumes with HCl."
        },
        "notable_figures": [
            "Robert Bunsen (1811–1899) — developed the Bunsen burner and flame test analysis with Kirchhoff",
            "Gustav Kirchhoff (1824–1887) — co-developed spectroscopy and flame analysis",
            "Antoine Lavoisier (1743–1794) — father of modern chemistry; established quantitative analysis principles",
            "Carl Friedrich Mohr (1806–1879) — pioneer of volumetric (titration) analysis"
        ],
        "important_events": [
            "1860 — Bunsen and Kirchhoff developed flame spectroscopy for element identification",
            "19th century — Systematic qualitative analysis schemes (systematic scheme of cation/anion analysis) were standardized",
            "1850s — Development of modern titration methods by Mohr and others"
        ],
        "worked_examples": [
            {"topic": "Cation Identification", "question": "A salt solution gives a reddish-brown precipitate with NaOH, insoluble in excess. Identify the cation.", "answer": "The cation is Fe³⁺ (iron(III)). Fe³⁺ + 3OH⁻ → Fe(OH)₃ (reddish-brown ppt), which is insoluble in excess NaOH."},
            {"topic": "Amphoteric Hydroxide", "question": "A white precipitate forms with NaOH and dissolves in excess. Name two possible cations.", "answer": "Zn²⁺ or Al³⁺ or Pb²⁺. Their hydroxides (Zn(OH)₂, Al(OH)₃, Pb(OH)₂) are amphoteric — white ppts soluble in excess NaOH forming zincate, aluminate, plumbite."},
            {"topic": "Anion Identification", "question": "A salt reacts with dil. HCl to give a gas that turns lime water milky. Identify the anion.", "answer": "The anion is carbonate (CO₃²⁻). CO₃²⁻ + 2H⁺ → CO₂ + H₂O. CO₂ turns lime water (Ca(OH)₂) milky due to CaCO₃ formation."},
            {"topic": "Flame Test", "question": "A salt gives a golden-yellow flame. Identify the cation.", "answer": "The cation is Na⁺ (sodium). Sodium gives a characteristic golden-yellow flame."},
            {"topic": "Brown Ring Test", "question": "What is the brown ring test used for and what is the brown compound formed?", "answer": "The brown ring test confirms nitrate (NO₃⁻). Concentrated H₂SO₄ is added down the side of a test tube containing the nitrate solution and fresh FeSO₄. A brown ring of [Fe(NO)]SO₄ (nitrosoferrous sulphate) forms at the junction."}
        ],
        "exercises": [
            {"question": "What is qualitative analysis?", "answer": "Qualitative analysis is the identification of the components (cations and anions) present in a substance or mixture, without determining their quantities."},
            {"question": "Name the reagent used to identify Cu²⁺ ions. What is observed?", "answer": "NaOH or NH₄OH. With NaOH: blue precipitate of Cu(OH)₂, insoluble in excess. With NH₄OH: pale blue ppt soluble in excess to give a deep blue solution (tetraamminecopper(II) complex)."},
            {"question": "How will you distinguish between Zn²⁺ and Ca²⁺ using NaOH?", "answer": "Add NaOH: both give white precipitates. Zn(OH)₂ dissolves in excess NaOH (amphoteric); Ca(OH)₂ is insoluble in excess. This distinguishes them."},
            {"question": "Describe the test for sulphate ion (SO₄²⁻).", "answer": "Add BaCl₂ solution to the test solution acidified with dil. HCl. A white precipitate of BaSO₄, insoluble in acids, confirms SO₄²⁻."},
            {"question": "What is observed when NH₄Cl is heated with NaOH?", "answer": "Ammonia gas (NH₃) is released, which has a pungent smell, turns moist red litmus blue, and gives white fumes of NH₄Cl with a glass rod dipped in HCl."},
            {"question": "Name three amphoteric hydroxides.", "answer": "Zn(OH)₂ (zinc hydroxide), Al(OH)₃ (aluminium hydroxide), Pb(OH)₂ (lead hydroxide). They dissolve in both acids and alkalis."},
            {"question": "How do you test for chloride ion?", "answer": "Add AgNO₃ solution to the test solution acidified with dil. HNO₃. A white precipitate of AgCl, soluble in ammonium hydroxide, confirms Cl⁻."},
            {"question": "What is the flame test colour of potassium? How is it viewed to confirm?", "answer": "Potassium gives a lilac (violet) flame. It is viewed through blue cobalt glass to filter out the yellow sodium impurity, making the lilac colour distinct."},
            {"question": "Distinguish between Fe²⁺ and Fe³⁺ using NaOH.", "answer": "Fe²⁺ gives a dirty green precipitate of Fe(OH)₂ (insoluble in excess). Fe³⁺ gives a reddish-brown precipitate of Fe(OH)₃ (insoluble in excess)."},
            {"question": "What is the brown ring test? Write the formula of the brown complex.", "answer": "It is a confirmatory test for nitrate. Fresh FeSO₄ and conc. H₂SO₄ are added to the nitrate solution; a brown ring of [Fe(NO)]SO₄ (nitrosoferrous sulphate) forms at the junction."}
        ],
        "key_facts": [
            "Qualitative analysis is divided into preliminary tests, cation analysis, and anion analysis.",
            "The systematic scheme uses group reagents to precipitate cations in groups I–V.",
            "Group I cations (Pb²⁺) are precipitated as chlorides with dil. HCl.",
            "Group II cations (Cu²⁺, Pb²⁺) are precipitated as sulphides with H₂S in acidic medium.",
            "Group III cations (Fe³⁺, Al³⁺) are precipitated as hydroxides with NH₄OH in presence of NH₄Cl.",
            "Group IV cations (Zn²⁺, Mn²⁺, Ni²⁺) are precipitated as sulphides with H₂S in alkaline medium.",
            "Group V cations (Ca²⁺, Ba²⁺, Sr²⁺) are precipitated as carbonates with (NH₄)₂CO₃.",
            "Group VI cation (Mg²⁺) is identified by the magnesium ammonium phosphate test."
        ],
        "enriched_topics": [
            {
                "topic": "The Systematic Scheme of Cation Analysis",
                "sub_topic": "Group Separation of Cations",
                "detailed_content": "The systematic qualitative analysis separates cations into six groups based on their solubility products (Ksp) and the reagents used. Group I: precipitated as chlorides using dil. HCl (Pb²⁺). Group II: precipitated as sulphides using H₂S gas in presence of dil. HCl (Cu²⁺, Pb²⁺, Hg²⁺, As³⁺, Sb³⁺, Sn²⁺) — low Ksp sulphides. Group III: precipitated as hydroxides using NH₄OH in presence of NH₄Cl (Fe³⁺, Al³⁺, Cr³⁺) — NH₄Cl suppresses OH⁻ ionization (common ion effect), so only less soluble hydroxides precipitate. Group IV: precipitated as sulphides using H₂S in alkaline medium (Zn²⁺, Mn²⁺, Ni²⁺, Co²⁺) — higher Ksp sulphides. Group V: precipitated as carbonates using (NH₄)₂CO₃ in presence of NH₄Cl and NH₄OH (Ca²⁺, Ba²⁺, Sr²⁺). Group VI: remaining cations (Mg²⁺, Na⁺, K⁺, NH₄⁺) identified by specific tests. This sequential separation ensures each cation is isolated and identified without interference.",
                "key_concepts": ["systematic scheme", "group reagent", "solubility product", "Ksp", "common ion effect", "precipitation", "group I–VI"],
                "formulas": ["Ksp = [cation]ⁿ × [anion]ᵐ (ion product at saturation)"],
                "examples": ["PbCl₂ precipitates in Group I but redissolves on heating (soluble in hot water)", "CuS (black) and PbS (black) precipitate in Group II", "Fe(OH)₃ (reddish-brown) precipitates in Group III"],
                "experiment": "Perform systematic analysis of an unknown salt: (1) Preliminary tests (colour, flame, solubility), (2) Add dil. HCl — white ppt indicates Group I (Pb²⁺), (3) Pass H₂S in acid — black/brown/yellow ppt indicates Group II, (4) Add NH₄Cl + NH₄OH — reddish-brown/white gelatinous ppt indicates Group III, and so on."
            },
            {
                "topic": "Common Ion Effect in Qualitative Analysis",
                "sub_topic": "Controlling Precipitation with Electrolytes",
                "detailed_content": "The common ion effect is crucial in controlling which cations precipitate. In Group III, NH₄Cl is added before NH₄OH. NH₄Cl is a strong electrolyte that fully ionizes to give NH₄⁺ and Cl⁻. This suppresses the ionization of the weak base NH₄OH (NH₄OH ⇌ NH₄⁺ + OH⁻) due to the common NH₄⁺ ion, reducing the OH⁻ concentration. With low [OH⁻], only the hydroxides with very low Ksp (Fe(OH)₃, Al(OH)₃, Cr(OH)₃) precipitate, while more soluble hydroxides (Mg(OH)₂, Ca(OH)₂) remain in solution. Similarly, in Group IV, H₂S in alkaline medium (with NH₄OH) provides sufficient S²⁻ to precipitate higher Ksp sulphides (ZnS, MnS, NiS). Without the common ion effect control, all hydroxides/sulphides would precipitate together, making separation impossible. This principle allows precise, selective precipitation.",
                "key_concepts": ["common ion effect", "NH₄Cl", "suppression of ionization", "OH⁻ concentration", "selective precipitation", "weak electrolyte"],
                "formulas": ["NH₄OH ⇌ NH₄⁺ + OH⁻ (suppressed by added NH₄⁺ from NH₄Cl)"],
                "examples": ["Adding NH₄Cl prevents Mg(OH)₂ from precipitating in Group III", "In Group V, NH₄Cl prevents MgCO₃ precipitation while Ca/Ba/Sr carbonates precipitate", "HCl suppresses S²⁻ from H₂S, so only low Ksp sulphides (Group II) precipitate"],
                "experiment": "Add NH₄OH to MgCl₂ solution — white Mg(OH)₂ ppt forms. Now add NH₄Cl first, then NH₄OH — no ppt forms (common ion effect suppresses OH⁻). This demonstrates why NH₄Cl is added in Group III/V analysis."
            },
            {
                "topic": "Complex Ion Formation in Analysis",
                "sub_topic": "Solubility of Precipitates in Excess Reagent",
                "detailed_content": "Some precipitates dissolve in excess reagent due to complex ion formation. For example: (1) Cu(OH)₂ (blue ppt) dissolves in excess NH₄OH to form the deep blue tetraamminecopper(II) complex: [Cu(NH₃)₄]²⁺. (2) AgCl (white ppt) dissolves in NH₄OH to form the soluble diamminesilver(I) complex: [Ag(NH₃)₂]⁺. (3) Amphoteric hydroxides (Zn(OH)₂, Al(OH)₃, Pb(OH)₂) dissolve in excess NaOH to form complex anions: [Zn(OH)₄]²⁺ (zincate), [Al(OH)₄]⁻ (aluminate), [Pb(OH)₄]²⁻ (plumbite). This behaviour is used to distinguish cations: Zn²⁺ (white ppt soluble in excess NaOH) vs Ca²⁺ (white ppt insoluble in excess NaOH); Cu²⁺ (blue ppt soluble in excess NH₄OH giving deep blue) vs Fe³⁺ (reddish-brown ppt insoluble in excess). Complex formation increases solubility by removing free metal ions from solution, shifting the equilibrium.",
                "key_concepts": ["complex ion", "coordination compound", "ligand", "ammonia complex", "hydroxo complex", "solubility increase"],
                "formulas": ["Cu²⁺ + 4NH₃ → [Cu(NH₃)₄]²⁺ (deep blue)", "AgCl + 2NH₄OH → [Ag(NH₃)₂]⁺ + Cl⁻ + 2H₂O", "Zn(OH)₂ + 2OH⁻ → [Zn(OH)₄]²⁻"],
                "examples": ["Deep blue [Cu(NH₃)₄]²⁺ confirms Cu²⁺", "Silver mirror test uses [Ag(NH₃)₂]⁺ (Tollens' reagent)", "Zincate [Zn(OH)₄]²⁻ distinguishes Zn²⁺ from Ca²⁺/Mg²⁺"],
                "experiment": "Add NH₄OH dropwise to CuSO₄ solution — pale blue Cu(OH)₂ ppt forms. Add excess NH₄OH — ppt dissolves to deep blue [Cu(NH₃)₄]²⁺. This confirms Cu²⁺ and demonstrates complex ion formation."
            }
        ]
    },
    {
        "id": 5,
        "title": "Mole Concept and Stoichiometry",
        "definitions": {
            "Mole": "The SI unit of amount of substance. One mole contains exactly 6.022 × 10²³ elementary entities (atoms, molecules, ions, etc.). This number is Avogadro's constant (Nₐ).",
            "Avogadro's number (Nₐ)": "6.022 × 10²³ — the number of particles in one mole of any substance.",
            "Molar mass": "The mass of one mole of a substance, expressed in g/mol. Numerically equal to the relative molecular/atomic mass.",
            "Molar volume": "The volume occupied by one mole of any gas at STP (0°C, 1 atm) = 22.4 litres (22.4 dm³).",
            "STP (Standard Temperature and Pressure)": "0°C (273.15 K) and 1 atm (101.325 kPa). At STP, 1 mole of any gas occupies 22.4 L.",
            "Relative atomic mass (Aᵣ)": "The average mass of an atom of an element compared to 1/12 of the mass of a carbon-12 atom.",
            "Relative molecular mass (Mᵣ)": "The sum of the relative atomic masses of all atoms in a molecule.",
            "Empirical formula": "The simplest whole-number ratio of atoms of each element in a compound.",
            "Molecular formula": "The actual number of atoms of each element in a molecule; a whole-number multiple of the empirical formula.",
            "Stoichiometry": "The calculation of reactants and products in a chemical reaction based on the balanced equation.",
            "Limiting reagent": "The reactant that is completely consumed first in a reaction, limiting the amount of product formed.",
            "Percentage yield": "The ratio of actual yield to theoretical yield, expressed as a percentage.",
            "Avogadro's law": "Equal volumes of all gases, at the same temperature and pressure, contain equal numbers of molecules.",
            "Gay-Lussac's law": "Gases combine in simple whole-number ratios by volume (when measured at the same T and P).",
            "Ideal gas": "A gas that obeys the ideal gas equation PV = nRT under all conditions.",
            "Standard molar volume": "22.4 L — the volume occupied by 1 mole of any ideal gas at STP."
        },
        "key_concepts": {
            "mole_relationships": "1 mole = 6.022 × 10²³ particles = molar mass in grams = 22.4 L (for gases at STP). These relationships link mass, number of particles, and volume.",
            "calculating_moles": "Moles = mass (g) / molar mass (g/mol). For gases: moles = volume (L at STP) / 22.4. For particles: moles = number of particles / 6.022 × 10²³.",
            "empirical_vs_molecular": "Empirical formula gives the simplest ratio; molecular formula = (empirical formula)ₙ, where n = molecular mass / empirical formula mass.",
            "stoichiometry_steps": "1. Write balanced equation. 2. Convert given quantities to moles. 3. Use mole ratio from equation. 4. Convert moles back to required quantity (mass/volume/particles).",
            "limiting_reagent": "The reactant that produces the least product is the limiting reagent. It determines the theoretical yield. The other reactant is in excess.",
            "percentage_yield": "Percentage yield = (actual yield / theoretical yield) × 100. Actual yield is usually less than theoretical due to side reactions, incomplete reactions, or losses.",
            "avogadro_law_application": "Avogadro's law explains Gay-Lussac's law of combining volumes. It allows volume-volume stoichiometry for gaseous reactions without converting to moles.",
            "gas_density": "Density of a gas at STP = molar mass / 22.4 L/mol. Heavier gases are denser. This relates molecular mass to measurable density.",
            "percentage_composition": "Percentage by mass of an element = (mass of element in 1 mole / molar mass of compound) × 100. Used to find empirical formula.",
            "water_of_crystallisation": "Some salts contain fixed numbers of water molecules in their crystal lattice (e.g., CuSO₄·5H₂O). These are called water of crystallisation and affect molar mass calculations."
        },
        "notable_figures": [
            "Amedeo Avogadro (1776–1856) — proposed Avogadro's law (1811); the mole is named after him",
            "Stanislao Cannizzaro (1826–1910) — clarified atomic and molecular masses using Avogadro's hypothesis",
            "Jean Baptiste Perrin (1870–1942) — determined Avogadro's number experimentally; coined the term (1909)",
            "Joseph Louis Gay-Lussac (1778–1850) — law of combining volumes (1808)"
        ],
        "important_events": [
            "1811 — Avogadro proposed that equal volumes of gases contain equal numbers of molecules",
            "1858 — Cannizzaro revived Avogadro's hypothesis at the Karlsruhe Congress, standardising atomic masses",
            "1909 — Perrin coined the term 'Avogadro's number' and measured it",
            "1971 — The mole was adopted as the SI base unit for amount of substance"
        ],
        "worked_examples": [
            {"topic": "Mole Calculation", "question": "Calculate the number of moles in 88 g of CO₂. (C=12, O=16)", "answer": "Molar mass of CO₂ = 12 + 2(16) = 44 g/mol. Moles = 88 / 44 = 2 moles."},
            {"topic": "Gas Volume at STP", "question": "What volume will 3.011 × 10²³ molecules of O₂ occupy at STP?", "answer": "Moles = 3.011 × 10²³ / 6.022 × 10²³ = 0.5 mol. Volume = 0.5 × 22.4 = 11.2 L at STP."},
            {"topic": "Empirical Formula", "question": "A compound contains 40% C, 6.7% H, 53.3% O. Find its empirical formula.", "answer": "Moles: C = 40/12 = 3.33, H = 6.7/1 = 6.7, O = 53.3/16 = 3.33. Ratio = 1:2:1. Empirical formula = CH₂O."},
            {"topic": "Stoichiometry", "question": "How much CO₂ is produced when 10 g of CaCO₃ decomposes? (Ca=40, C=12, O=16)", "answer": "CaCO₃ → CaO + CO₂. Molar mass CaCO₃ = 100, CO₂ = 44. 100 g CaCO₃ gives 44 g CO₂. So 10 g gives 4.4 g CO₂."},
            {"topic": "Limiting Reagent", "question": "2 mol H₂ reacts with 1 mol O₂ to form water. Which is limiting? (2H₂ + O₂ → 2H₂O)", "answer": "Ratio needed: 2 H₂ : 1 O₂. We have 2 mol H₂ and 1 mol O₂ — exactly stoichiometric. Neither is in excess; both are fully consumed."}
        ],
        "exercises": [
            {"question": "Define a mole. What is Avogadro's number?", "answer": "A mole is the amount of substance containing 6.022 × 10²³ particles (atoms, molecules, ions). Avogadro's number = 6.022 × 10²³."},
            {"question": "Calculate the molar mass of H₂SO₄. (H=1, S=32, O=16)", "answer": "Molar mass = 2(1) + 32 + 4(16) = 2 + 32 + 64 = 98 g/mol."},
            {"question": "What volume will 2 moles of N₂ occupy at STP?", "answer": "Volume = 2 × 22.4 = 44.8 L at STP."},
            {"question": "Differentiate between empirical and molecular formula. Give an example.", "answer": "Empirical formula is the simplest ratio (e.g., CH₂O for glucose). Molecular formula is the actual number of atoms (C₆H₁₂O₆ for glucose). Molecular = (empirical)ₙ."},
            {"question": "What is a limiting reagent? Why is it important?", "answer": "The limiting reagent is the reactant completely consumed first, limiting product formation. It determines the theoretical yield of the reaction."},
            {"question": "Calculate the percentage of oxygen in NaOH. (Na=23, O=16, H=1)", "answer": "Molar mass NaOH = 23 + 16 + 1 = 40. % O = (16/40) × 100 = 40%."},
            {"question": "State Avogadro's law. How does it explain Gay-Lussac's law?", "answer": "Avogadro's law: equal volumes of gases at same T and P contain equal numbers of molecules. Since molecules combine in whole-number ratios, volumes also combine in whole-number ratios (Gay-Lussac's law)."},
            {"question": "What is the mass of 11.2 L of CO₂ at STP?", "answer": "Moles = 11.2 / 22.4 = 0.5 mol. Mass = 0.5 × 44 = 22 g."},
            {"question": "Define percentage yield. Why is it usually less than 100%?", "answer": "Percentage yield = (actual yield / theoretical yield) × 100. It is less than 100% due to incomplete reactions, side reactions, and losses during purification."},
            {"question": "A compound has empirical formula CH₂O and molecular mass 180. Find its molecular formula.", "answer": "Empirical formula mass = 12 + 2 + 16 = 30. n = 180 / 30 = 6. Molecular formula = (CH₂O)₆ = C₆H₁₂O₆ (glucose)."}
        ],
        "key_facts": [
            "Avogadro's number (6.022 × 10²³) is one of the largest numbers used in chemistry.",
            "1 mole of any gas at STP occupies 22.4 L (molar volume).",
            "The mole concept links the microscopic (atoms) to the macroscopic (grams, litres).",
            "Avogadro's hypothesis was ignored for 50 years before Cannizzaro revived it.",
            "The number 6.022 × 10²³ is so large that a mole of grains of sand would cover the Earth several metres deep.",
            "STP was redefined by IUPAC in 1982 to 0°C and 1 bar (100 kPa), giving molar volume 22.7 L, but 22.4 L (1 atm) is still widely used in schools.",
            "The empirical formula of acetic acid (CH₃COOH) is CH₂O, same as glucose, but molecular formulas differ."
        ],
        "enriched_topics": [
            {
                "topic": "Avogadro's Law and the Molar Volume of Gases",
                "sub_topic": "Why All Gases Occupy 22.4 L at STP",
                "detailed_content": "Avogadro's law states that equal volumes of all gases at the same temperature and pressure contain equal numbers of molecules. This is because gas molecules are far apart, and the volume depends on the number of molecules and their kinetic energy (temperature), not on the size or mass of individual molecules. At STP (0°C, 1 atm), the average distance between gas molecules is much larger than the molecular size, so 1 mole (6.022 × 10²³ molecules) of any gas occupies the same volume: 22.4 L. This molar volume is a direct consequence of the ideal gas law (PV = nRT). Real gases deviate slightly at high pressure or low temperature, but for most school calculations, 22.4 L is accurate. This principle allows simple volume-volume stoichiometry: e.g., 2 volumes H₂ + 1 volume O₂ → 2 volumes H₂O (steam).",
                "key_concepts": ["Avogadro's law", "molar volume", "ideal gas", "STP", "volume stoichiometry", "kinetic theory"],
                "formulas": ["V = n × 22.4 L (at STP)", "PV = nRT (ideal gas equation)"],
                "examples": ["1 g of H₂ (0.5 mol) occupies 11.2 L at STP", "32 g of O₂ (1 mol) occupies 22.4 L at STP", "44 g of CO₂ (1 mol) occupies 22.4 L at STP"],
                "experiment": "React a known mass of magnesium with excess HCl: Mg + 2HCl → MgCl₂ + H₂. Collect the H₂ gas over water, measure its volume at room conditions, correct to STP, and compare with the theoretical volume calculated from moles of Mg. The values should match closely."
            },
            {
                "topic": "From Empirical to Molecular Formula",
                "sub_topic": "Determining the True Formula of a Compound",
                "detailed_content": "The empirical formula gives the simplest whole-number ratio of atoms, while the molecular formula gives the actual number. To find the molecular formula: (1) Determine the empirical formula from percentage composition. (2) Calculate the empirical formula mass. (3) Divide the given molecular mass by the empirical formula mass to get n. (4) Multiply the empirical formula subscripts by n. For example, a compound with 92.3% C and 7.7% H has empirical formula CH (mass 13). If molecular mass is 78, n = 78/13 = 6, so molecular formula = C₆H₆ (benzene). Different compounds can share the same empirical formula but have different molecular formulas (e.g., CH₂O for formaldehyde, acetic acid, and glucose). This method is fundamental in analytical chemistry for identifying unknown compounds.",
                "key_concepts": ["empirical formula", "molecular formula", "empirical mass", "n factor", "percentage composition", "molecular mass"],
                "formulas": ["n = molecular mass / empirical formula mass", "molecular formula = (empirical formula) × n"],
                "examples": ["Formaldehyde: empirical CH₂O, molecular CH₂O (n=1)", "Acetic acid: empirical CH₂O, molecular C₂H₄O₂ (n=2)", "Glucose: empirical CH₂O, molecular C₆H₁₂O₆ (n=6)"],
                "experiment": "Burn a known mass of an organic compound in excess oxygen. Collect and weigh the CO₂ and H₂O produced. Calculate the masses of C and H, find the oxygen by difference, determine mole ratios, and derive the empirical formula. Combine with molecular mass (from vapour density) to get the molecular formula."
            },
            {
                "topic": "Limiting Reagent and Theoretical Yield",
                "sub_topic": "Predicting the Maximum Product Formed",
                "detailed_content": "In any reaction, the limiting reagent is the reactant that runs out first, determining the maximum amount of product (theoretical yield). To identify it: (1) Convert all reactant quantities to moles. (2) Divide by their stoichiometric coefficients. (3) The smallest value corresponds to the limiting reagent. The other reactant(s) are in excess. For example, in N₂ + 3H₂ → 2NH₃, if we have 1 mol N₂ and 2 mol H₂: N₂ gives 1/1 = 1, H₂ gives 2/3 = 0.67. H₂ is limiting. Theoretical yield of NH₃ = 0.67 × 2 = 1.33 mol. The actual yield is often less due to incomplete reaction, side reactions, or purification losses. Percentage yield = (actual / theoretical) × 100. Understanding limiting reagents is crucial in industry to maximise efficiency and minimise waste.",
                "key_concepts": ["limiting reagent", "excess reagent", "theoretical yield", "actual yield", "percentage yield", "stoichiometric coefficient"],
                "formulas": ["Percentage yield = (actual yield / theoretical yield) × 100", "moles available / coefficient → smallest is limiting"],
                "examples": ["In combustion, oxygen is often in excess; fuel is limiting", "In Haber process, the limiting reagent determines NH₃ output", "A reaction with 80% yield produces 80 g from a theoretical 100 g"],
                "experiment": "React known masses of sodium carbonate and HCl. Measure CO₂ produced. Calculate theoretical CO₂ from each reactant; the smaller value is the theoretical yield (limiting reagent). Compare with actual CO₂ collected to find percentage yield."
            }
        ]
    },
    {
        "id": 6,
        "title": "Electrochemistry",
        "definitions": {
            "Electrochemistry": "The branch of chemistry that deals with the relationship between electrical energy and chemical changes.",
            "Electrolyte": "A substance that conducts electricity in molten or aqueous state by ionisation and undergoes chemical decomposition (e.g., NaCl, HCl, CuSO₄).",
            "Non-electrolyte": "A substance that does not conduct electricity in molten or aqueous state and does not ionise (e.g., sugar, ethanol, urea).",
            "Strong electrolyte": "An electrolyte that is almost completely ionised in solution (e.g., strong acids, strong bases, most salts).",
            "Weak electrolyte": "An electrolyte that is only partially ionised in solution (e.g., acetic acid, NH₄OH, carbonic acid).",
            "Electrolysis": "The decomposition of an electrolyte by passing an electric current through it (in molten or aqueous state).",
            "Electrode": "A conductor (usually metal or graphite) through which current enters or leaves the electrolyte.",
            "Anode": "The electrode connected to the positive terminal of the battery; oxidation occurs here (anions are discharged).",
            "Cathode": "The electrode connected to the negative terminal of the battery; reduction occurs here (cations are discharged).",
            "Oxidation": "Loss of electrons (OIL — Oxidation Is Loss). Occurs at the anode.",
            "Reduction": "Gain of electrons (RIG — Reduction Is Gain). Occurs at the cathode.",
            "Oxidising agent": "A substance that accepts electrons (gets reduced) and causes oxidation of another substance.",
            "Reducing agent": "A substance that donates electrons (gets oxidised) and causes reduction of another substance.",
            "Selective discharge": "The preferential discharge of one ion over another at an electrode, based on position in the electrochemical series, concentration, and electrode nature.",
            "Electrochemical series": "The arrangement of elements in order of their standard electrode potentials (reactivity).",
            "Electroplating": "The process of depositing a thin layer of one metal on another using electrolysis.",
            "Electrorefining": "The purification of a metal by electrolysis, where impure metal is the anode and pure metal is the cathode.",
            "Faraday's laws": "Laws relating the amount of substance deposited/liberated during electrolysis to the quantity of electricity passed.",
            "Redox reaction": "A reaction involving simultaneous oxidation and reduction (electron transfer).",
            "Galvanic cell": "A cell that converts chemical energy into electrical energy (e.g., battery, Daniel cell)."
        },
        "key_concepts": {
            "electrolysis_principle": "During electrolysis, cations move to the cathode (negative) and gain electrons (reduction); anions move to the anode (positive) and lose electrons (oxidation). The electrolyte conducts via ion movement, while the external circuit conducts via electrons.",
            "anode_cathode_memory": "ANODE = ANION goes here (oxidation). CATHODE = CATION goes here (reduction). Anode is positive in electrolytic cells; cathode is negative.",
            "selective_discharge_factors": "Three factors determine which ion is discharged: (1) position in electrochemical series (lower = easier to discharge), (2) concentration of ions (higher concentration favours discharge), (3) nature of electrode (inert vs reactive).",
            "electrolysis_of_fused_vs_aqueous": "In fused (molten) electrolytes, only the electrolyte's ions are present. In aqueous solutions, H⁺ and OH⁻ from water also compete for discharge, complicating the products.",
            "electroplating_requirements": "The object to be plated is the cathode; the plating metal is the anode; the electrolyte is a salt solution of the plating metal. This ensures metal dissolves from anode and deposits on cathode.",
            "electrorefining_copper": "Impure copper anode dissolves (Cu → Cu²⁺ + 2e⁻); pure copper deposits on cathode (Cu²⁺ + 2e⁻ → Cu). Impurities (Ag, Au, Pt) fall as anode mud; Fe, Zn dissolve but don't deposit.",
            "redox_in_electrolysis": "Electrolysis is always a redox process: oxidation at anode, reduction at cathode. The overall reaction is non-spontaneous and requires electrical energy input.",
            "reactivity_and_discharge": "In the electrochemical series, metals higher up (K, Na, Ca, Mg, Al) are harder to discharge (prefer H⁺ in aqueous solution). Metals below hydrogen (Cu, Ag, Au) are easily discharged.",
            "faraday_first_law": "The mass of substance deposited/liberated is directly proportional to the quantity of electricity (Q = I × t) passed: m = ZIt, where Z is the electrochemical equivalent.",
            "conductivity_types": "Electrolytic conduction is due to ion movement (no matter transfer in external circuit); metallic conduction is due to electron flow (no chemical change in the metal)."
        },
        "notable_figures": [
            "Humphry Davy (1778–1829) — discovered Na, K, Ca, Mg, Ba by electrolysis of molten compounds",
            "Michael Faraday (1791–1867) — formulated the laws of electrolysis; coined terms 'electrode', 'anode', 'cathode', 'ion', 'electrolyte'",
            "Walther Nernst (1864–1941) — developed the theory of electrode potentials (Nernst equation)",
            "John Daniell (1790–1845) — invented the Daniell cell (Zn-Cu galvanic cell)"
        ],
        "important_events": [
            "1800 — Volta invented the electric battery (voltaic pile), enabling electrolysis",
            "1807–08 — Davy isolated sodium, potassium, calcium, magnesium by electrolysis",
            "1834 — Faraday published his two laws of electrolysis",
            "1836 — Daniell invented the Daniell cell, a practical galvanic cell"
        ],
        "worked_examples": [
            {"topic": "Electrolysis of Molten NaCl", "question": "What are the products at the anode and cathode during electrolysis of fused NaCl? Write the equations.", "answer": "Cathode (reduction): Na⁺ + e⁻ → Na (sodium metal). Anode (oxidation): 2Cl⁻ → Cl₂ + 2e⁻ (chlorine gas). Overall: 2NaCl → 2Na + Cl₂."},
            {"topic": "Selective Discharge", "question": "In the electrolysis of aqueous NaCl, why is H₂ produced at the cathode instead of Na?", "answer": "In aqueous NaCl, both Na⁺ and H⁺ (from water) are present. H⁺ is lower in the electrochemical series (easier to discharge) than Na⁺, so H⁺ is reduced to H₂ at the cathode: 2H⁺ + 2e⁻ → H₂. Na⁺ remains in solution."},
            {"topic": "Electroplating", "question": "How would you silver-plate a copper spoon? Describe the setup.", "answer": "Cathode: copper spoon (to be plated). Anode: silver metal. Electrolyte: sodium silver cyanide (Na[Ag(CN)₂]) solution. On passing current, Ag dissolves from anode (Ag → Ag⁺ + e⁻) and deposits on the spoon (Ag⁺ + e⁻ → Ag)."},
            {"topic": "Redox Identification", "question": "In the reaction Zn + Cu²⁺ → Zn²⁺ + Cu, identify the oxidised and reduced species.", "answer": "Zn loses 2 electrons (Zn → Zn²⁺ + 2e⁻) — oxidised, is the reducing agent. Cu²⁺ gains 2 electrons (Cu²⁺ + 2e⁻ → Cu) — reduced, is the oxidising agent."},
            {"topic": "Electrorefining", "question": "Describe the electrorefining of copper. What happens to impurities?", "answer": "Impure Cu is the anode; pure Cu is the cathode; CuSO₄/H₂SO₄ is the electrolyte. Anode: Cu → Cu²⁺ + 2e⁻ (dissolves). Cathode: Cu²⁺ + 2e⁻ → Cu (deposits pure). Reactive impurities (Fe, Zn) dissolve but don't deposit. Noble impurities (Ag, Au, Pt) settle as anode mud/sludge."}
        ],
        "exercises": [
            {"question": "Define electrolysis. What type of energy change occurs?", "answer": "Electrolysis is the decomposition of an electrolyte by electric current. Electrical energy is converted into chemical energy (non-spontaneous reaction)."},
            {"question": "Distinguish between anode and cathode in an electrolytic cell.", "answer": "Anode: connected to positive terminal; oxidation occurs; anions are discharged. Cathode: connected to negative terminal; reduction occurs; cations are discharged."},
            {"question": "Why does solid NaCl not conduct electricity but molten NaCl does?", "answer": "In solid NaCl, ions are fixed in the lattice and cannot move. In molten NaCl, ions are free to move and carry current."},
            {"question": "What is selective discharge? Name three factors affecting it.", "answer": "Selective discharge is the preferential discharge of one ion over another at an electrode. Factors: (1) position in electrochemical series, (2) concentration of ions, (3) nature of electrode."},
            {"question": "Write the equations for the electrolysis of acidified water.", "answer": "Cathode: 2H⁺ + 2e⁻ → H₂. Anode: 4OH⁻ → O₂ + 2H₂O + 4e⁻ (or 2H₂O → O₂ + 4H⁺ + 4e⁻). Overall: 2H₂O → 2H₂ + O₂."},
            {"question": "What is electroplating? State two purposes.", "answer": "Electroplating is depositing a thin layer of one metal on another by electrolysis. Purposes: (1) protection against corrosion, (2) decoration/appearance, (3) improving surface hardness."},
            {"question": "Identify the oxidising and reducing agents in: 2Mg + O₂ → 2MgO.", "answer": "Mg is oxidised (loses electrons) — reducing agent. O₂ is reduced (gains electrons) — oxidising agent."},
            {"question": "Why is the anode called the oxidation electrode?", "answer": "Oxidation (loss of electrons) always occurs at the anode during electrolysis. Anions lose electrons there."},
            {"question": "Describe the electrorefining of copper with a labelled diagram description.", "answer": "Impure copper block = anode (+), pure copper sheet = cathode (−), acidified CuSO₄ = electrolyte. Cu dissolves from anode, deposits on cathode. Impurities: reactive ones dissolve; noble ones (Ag, Au) settle as anode mud."},
            {"question": "State Faraday's first law of electrolysis.", "answer": "The mass of substance deposited or liberated at an electrode is directly proportional to the quantity of electricity (charge) passed through the electrolyte: m ∝ Q, or m = ZIt."}
        ],
        "key_facts": [
            "Michael Faraday coined the terms 'electrode', 'anode', 'cathode', 'ion', 'electrolyte' (suggested by William Whewell).",
            "Davy isolated 7 elements (Na, K, Ca, Sr, Ba, Mg, B) by electrolysis.",
            "In aqueous NaCl electrolysis (brine), the products are H₂ (cathode), Cl₂ (anode), and NaOH (in solution) — the chlor-alkali process.",
            "Gold and silver plating use complex cyanide electrolytes for smooth, even deposits.",
            "The anode mud from copper refining contains valuable metals (Ag, Au, Pt) — a major source of these metals.",
            "Aluminium is extracted by electrolysis of molten alumina (Hall-Héroult process) because it is too reactive to reduce chemically.",
            "Faraday's constant (F) = 96,485 C/mol — the charge of 1 mole of electrons."
        ],
        "enriched_topics": [
            {
                "topic": "The Electrochemical Series and Selective Discharge",
                "sub_topic": "Predicting Products of Electrolysis",
                "detailed_content": "The electrochemical (reactivity) series arranges elements by their standard electrode potentials. In electrolysis, the ion lower in the series (less reactive, more positive E°) is discharged preferentially. At the cathode: cations compete with H⁺ (from water). Metals above H (K, Na, Ca, Mg, Al, Zn, Fe) are harder to reduce than H⁺, so H₂ is produced in aqueous solution. Metals below H (Cu, Ag, Au) are discharged as metal. At the anode: anions compete with OH⁻ (from water). If the anion is a halide (Cl⁻, Br⁻, I⁻) at high concentration, the halogen is discharged. Otherwise, OH⁻ is discharged to give O₂. Concentration matters: concentrated NaCl gives Cl₂ at the anode, but dilute NaCl gives O₂. The nature of the electrode also matters: reactive anodes (Cu, Ag) dissolve instead of anions discharging.",
                "key_concepts": ["electrochemical series", "standard electrode potential", "selective discharge", "H⁺ competition", "OH⁻ competition", "concentration effect", "reactive anode"],
                "formulas": ["E° more positive → easier reduction (cathode)", "E° more negative → easier oxidation (anode)"],
                "examples": ["Conc. NaCl: Cl₂ at anode; dil. NaCl: O₂ at anode", "CuSO₄ with Cu anode: anode dissolves (Cu → Cu²⁺), not O₂", "Aqueous Na₂SO₄: H₂ at cathode, O₂ at anode (water electrolysis)"],
                "experiment": "Electrolyse concentrated NaCl solution using graphite electrodes. Test the anode gas with moist starch-iodide paper (turns blue-black → Cl₂). Test the cathode gas with a burning splint (pop → H₂). The solution becomes alkaline (NaOH) — confirm with phenolphthalein (pink)."
            },
            {
                "topic": "Electroplating — Principles and Applications",
                "sub_topic": "Coating Metals for Protection and Decoration",
                "detailed_content": "Electroplating deposits a thin, adherent metal layer on a object using electrolysis. The object to be plated is the cathode; the plating metal is the anode; the electrolyte is a solution containing ions of the plating metal. As current passes, metal dissolves from the anode and deposits on the cathode at equal rates, maintaining electrolyte concentration. Common platings: chromium (shiny, hard, corrosion-resistant — bumpers, taps), nickel (under-chrome plating), tin (food cans — non-toxic), zinc (galvanising — sacrificial protection), gold/silver (jewellery, electronics). For smooth, even deposits: use low current density, complex cyanide electrolytes (slow, controlled release of metal ions), and clean the object thoroughly. Electroplating combines corrosion protection, aesthetic appeal, and improved surface properties (hardness, conductivity).",
                "key_concepts": ["cathode = object", "anode = plating metal", "electrolyte = salt of plating metal", "current density", "cyanide complex", "adhesion", "corrosion protection"],
                "formulas": ["Anode: M → Mⁿ⁺ + ne⁻ (dissolution)", "Cathode: Mⁿ⁺ + ne⁻ → M (deposition)"],
                "examples": ["Chromium plating on steel bumpers for shine and durability", "Tin plating on iron cans for food storage (non-toxic)", "Gold plating on connectors for corrosion-free conductivity"],
                "experiment": "Copper-plate a iron nail: anode = copper strip, cathode = cleaned iron nail, electrolyte = CuSO₄ solution. Pass current for 10–15 min. A reddish-brown copper layer deposits on the nail. Weigh before and after to measure the deposited mass."
            },
            {
                "topic": "Redox Reactions and Oxidation States",
                "sub_topic": "Tracking Electron Transfer in Chemical Reactions",
                "detailed_content": "A redox (reduction-oxidation) reaction involves simultaneous oxidation (loss of electrons, increase in oxidation state) and reduction (gain of electrons, decrease in oxidation state). Oxidation states are hypothetical charges assigned to atoms following rules: elements = 0, monatomic ions = charge, O = −2 (except peroxides −1), H = +1 (except metal hydrides −1), sum = charge of species. To balance redox reactions, use the ion-electron (half-reaction) method: (1) Write oxidation and reduction half-reactions. (2) Balance atoms and charges in each. (3) Multiply to equalise electrons. (4) Add and cancel electrons. Example: MnO₄⁻ + Fe²⁺ in acid — MnO₄⁻ is reduced (Mn⁷⁺ → Mn²⁺), Fe²⁺ is oxidised (Fe²⁺ → Fe³⁺). Redox reactions are fundamental to combustion, respiration, corrosion, batteries, and electrolysis.",
                "key_concepts": ["oxidation state", "half-reaction", "ion-electron method", "oxidising agent", "reducing agent", "electron transfer", "balancing redox"],
                "formulas": ["Oxidation: loss of e⁻, increase in oxidation number", "Reduction: gain of e⁻, decrease in oxidation number"],
                "examples": ["Combustion: C + O₂ → CO₂ (C oxidised, O reduced)", "Rusting: 4Fe + 3O₂ → 2Fe₂O₃ (Fe oxidised)", "Displacement: Zn + Cu²⁺ → Zn²⁺ + Cu (Zn oxidised, Cu²⁺ reduced)"],
                "experiment": "Add iron nail to CuSO₄ solution. The blue colour fades and a reddish-brown copper coating forms on the nail: Fe + Cu²⁺ → Fe²⁺ + Cu. Iron is oxidised (reducing agent), Cu²⁺ is reduced (oxidising agent). This demonstrates a spontaneous redox reaction."
            }
        ]
    },
    {
        "id": 7,
        "title": "Metallurgy",
        "definitions": {
            "Metallurgy": "The process of extracting and purifying metals from their ores.",
            "Mineral": "A naturally occurring chemical compound of a metal, often with other elements, found in the Earth's crust.",
            "Ore": "A mineral from which a metal can be extracted economically and conveniently.",
            "Gangue (matrix)": "The worthless rocky impurities (sand, clay, stone) associated with an ore.",
            "Flux": "A substance added during smelting to remove gangue by forming slag (e.g., limestone, silica).",
            "Slag": "A fusible mass formed when flux reacts with gangue; easily removed (e.g., CaSiO₃).",
            "Roasting": "Heating an ore strongly in excess air (below melting point) to convert sulphide ores to oxides and remove volatile impurities.",
            "Calcination": "Heating a concentrated ore in limited or no air (below melting point) to remove volatile substances (CO₂, H₂O) and convert carbonates/hydrated oxides to oxides.",
            "Smelting (reduction)": "Heating the roasted/calcined ore with a reducing agent (coke/CO) above its melting point to extract the metal.",
            "Refining": "The process of purifying the crude (impure) metal obtained after smelting.",
            "Amphoteric oxide": "An oxide that reacts with both acids and bases to form salts (e.g., Al₂O₃, ZnO, PbO).",
            "Basic oxide": "An oxide that reacts with acids to form salts (e.g., Na₂O, CaO, MgO, FeO).",
            "Acidic oxide": "An oxide that reacts with bases to form salts (e.g., CO₂, SO₂, P₂O₅).",
            "Alloy": "A homogeneous mixture of two or more metals, or a metal and a non-metal, with metallic properties.",
            "Amalgam": "An alloy of mercury with another metal (e.g., dental amalgam = Hg + Ag/Sn).",
            "Anode mud": "The insoluble impurities (Ag, Au, Pt) that settle below the anode during electrorefining.",
            "Galvanisation": "Coating iron/steel with a thin layer of zinc to prevent rusting.",
            "Corrosion": "The gradual destruction of metals by reaction with the environment (oxygen, moisture, acids).",
            "Rusting": "The corrosion of iron, forming hydrated iron(III) oxide (Fe₂O₃·xH₂O), a reddish-brown flaky substance.",
            "Activity series": "The arrangement of metals in order of decreasing reactivity."
        },
        "key_concepts": {
            "extraction_steps": "Three main steps: (1) Concentration of ore (removal of gangue), (2) Extraction of metal (reduction of oxide), (3) Refining (purification of crude metal).",
            "concentration_methods": "Methods: (1) Gravity separation (washing with water — heavy ore settles), (2) Froth flotation (for sulphide ores — oil wets ore, air bubbles carry it up), (3) Magnetic separation (for magnetic ores like Fe₃O₄), (4) Leaching (dissolving ore in a reagent).",
            "roasting_vs_calcination": "Roasting: in excess air, for sulphide ores (2ZnS + 3O₂ → 2ZnO + 2SO₂). Calcination: in limited/no air, for carbonates/hydrated ores (CaCO₃ → CaO + CO₂; Al₂O₃·2H₂O → Al₂O₃ + 2H₂O).",
            "reducing_agents": "Common reducing agents: coke (C), carbon monoxide (CO), hydrogen (H₂), aluminium (Al, thermite), and electrolysis (for very reactive metals like Na, Al). Choice depends on metal reactivity.",
            "reactivity_and_extraction": "Highly reactive metals (K, Na, Ca, Mg, Al) — extracted by electrolysis of molten compounds. Medium reactive (Zn, Fe, Pb, Cu) — extracted by reduction with C/CO. Low reactive (Hg, Ag, Au) — found native or by simple heating.",
            "thermite_reaction": "A highly exothermic displacement reaction: 2Al + Fe₂O₃ → Al₂O₃ + 2Fe + heat. Used for welding railway tracks and in incendiary devices. Aluminium is a strong reducing agent.",
            "alloy_properties": "Alloys are harder, stronger, more corrosion-resistant, and have lower melting points than pure metals. Examples: brass (Cu+Zn), bronze (Cu+Sn), stainless steel (Fe+Cr+Ni+C), duralumin (Al+Cu+Mg+Mn).",
            "rusting_conditions": "Rusting requires both oxygen (air) and water (moisture). Dry air or water free of air does not cause rusting. Salt accelerates rusting (electrolyte). Rust is porous and flaky, allowing further corrosion.",
            "prevention_of_rusting": "Methods: painting, greasing, galvanisation (Zn coating — sacrificial), tin plating, chrome plating, alloying (stainless steel), cathodic protection (sacrificial anode like Mg/Zn).",
            "electrorefining": "The impure metal is the anode; pure metal is the cathode; a salt solution of the metal is the electrolyte. Metal dissolves from anode and deposits on cathode. Used for Cu, Ag, Zn, Ni.",
            "aluminium_extraction": "Aluminium is extracted by electrolysis of molten alumina (Al₂O₃) dissolved in cryolite (Na₃AlF₆) — the Hall-Héroult process. Cryolite lowers the melting point (2050°C → 950°C) and increases conductivity. Graphite anodes are consumed (form CO₂).",
            "amphoteric_behaviour": "Al₂O₃ and ZnO react with both acids (forming salts) and bases (forming aluminates/zincates). This is why aluminium vessels react with both acidic and alkaline foods."
        },
        "notable_figures": [
            "Charles Martin Hall (1863–1899) — independently discovered the electrolytic process for aluminium (1886)",
            "Paul Héroult (1863–1914) — French chemist who discovered the same aluminium process independently",
            "Hans Christian Ørsted (1777–1851) — first to isolate aluminium (1825) by chemical reduction",
            "Robert Bunsen (1811–1899) — developed electrolytic methods for metal extraction"
        ],
        "important_events": [
            "1825 — Ørsted first isolated aluminium (very expensive, more than gold)",
            "1886 — Hall and Héroult independently developed the electrolytic process, making aluminium cheap and abundant",
            "1808 — Davy isolated sodium and potassium by electrolysis",
            "Ancient times — Iron Age began ~1200 BCE with smelting of iron ore"
        ],
        "worked_examples": [
            {"topic": "Roasting", "question": "Write the equation for roasting of zinc blende (ZnS).", "answer": "2ZnS + 3O₂ → 2ZnO + 2SO₂. Zinc sulphide is converted to zinc oxide, and sulphur dioxide gas is released."},
            {"topic": "Calcination", "question": "What happens when limestone (CaCO₃) is calcined? Write the equation.", "answer": "CaCO₃ → CaO + CO₂. Limestone decomposes to quicklime (CaO) and carbon dioxide. This is calcination (heating in limited air)."},
            {"topic": "Thermite Reaction", "question": "Write the thermite reaction and state one use.", "answer": "2Al + Fe₂O₃ → Al₂O₃ + 2Fe + heat. The reaction is highly exothermic, producing molten iron. Used for welding railway tracks and cracked machine parts."},
            {"topic": "Aluminium Extraction", "question": "Why is cryolite added during the electrolysis of alumina?", "answer": "Cryolite (Na₃AlF₆) lowers the melting point of alumina from 2050°C to ~950°C and increases its electrical conductivity, making the electrolysis more economical."},
            {"topic": "Rusting", "question": "Why does rusting not occur in dry air or in boiled water?", "answer": "Rusting requires both oxygen and water. Dry air lacks moisture; boiled water (cooled without air) lacks dissolved oxygen. Without both, iron does not rust."}
        ],
        "exercises": [
            {"question": "Define ore and gangue. How is gangue removed?", "answer": "Ore is a mineral from which metal is extracted economically. Gangue is the rocky impurity. Gangue is removed by concentration methods: gravity separation, froth flotation, magnetic separation, or leaching."},
            {"question": "Distinguish between roasting and calcination.", "answer": "Roasting: in excess air, for sulphide ores, produces oxide + SO₂. Calcination: in limited/no air, for carbonates/hydrated ores, produces oxide + CO₂/H₂O."},
            {"question": "What is the role of flux in smelting? Give an example.", "answer": "Flux combines with gangue to form fusible slag, which is removed. Example: Limestone (CaCO₃ → CaO) is a basic flux that removes acidic gangue (SiO₂) as slag (CaSiO₃)."},
            {"question": "Why is aluminium extracted by electrolysis and not by reduction with carbon?", "answer": "Aluminium is more reactive than carbon, so carbon cannot reduce Al₂O₃. Aluminium is extracted by electrolysis of molten alumina (Hall-Héroult process)."},
            {"question": "What is an alloy? Give two examples with compositions.", "answer": "An alloy is a homogeneous mixture of metals (or metal + non-metal). Examples: Brass = Cu (60-80%) + Zn (20-40%); Stainless steel = Fe + Cr (17.25%) + Ni (8%) + C."},
            {"question": "Describe the conditions necessary for rusting of iron.", "answer": "Both oxygen (air) and water (moisture) are essential. Salt or acid accelerates rusting. Rusting is an electrochemical process forming hydrated Fe₂O₃."},
            {"question": "Name two methods to prevent rusting. Which is best for iron structures?", "answer": "Painting, greasing, galvanisation, tin plating, alloying. Galvanisation (zinc coating) is best for iron structures — zinc acts as a sacrificial protector."},
            {"question": "What is the thermite reaction? State one application.", "answer": "2Al + Fe₂O₃ → Al₂O₃ + 2Fe + heat. Highly exothermic displacement reaction. Used for welding railway tracks and cracked iron parts."},
            {"question": "Explain why Al₂O₃ is called an amphoteric oxide. Write equations.", "answer": "Al₂O₃ reacts with both acids and bases. With acid: Al₂O₃ + 6HCl → 2AlCl₃ + 3H₂O. With base: Al₂O₃ + 2NaOH → 2NaAlO₂ + H₂O (sodium aluminate)."},
            {"question": "Describe the electrorefining of copper with a diagram description.", "answer": "Impure Cu = anode (+), pure Cu = cathode (−), acidified CuSO₄ = electrolyte. Anode: Cu → Cu²⁺ + 2e⁻. Cathode: Cu²⁺ + 2e⁻ → Cu. Impurities: reactive dissolve; noble (Ag, Au) settle as anode mud."}
        ],
        "key_facts": [
            "Aluminium is the most abundant metal in the Earth's crust (~8% by mass) but was once more valuable than gold.",
            "The Hall-Héroult process consumes huge amounts of electricity (~15 kWh per kg of Al).",
            "Bauxite (Al₂O₃·2H₂O) is the principal ore of aluminium; it is purified by the Bayer process.",
            "Cryolite is rare in nature; synthetic cryolite is now used in aluminium extraction.",
            "Stainless steel contains at least 10.5% chromium, which forms a protective oxide layer.",
            "Galvanised iron has a zinc coating that protects even if scratched (sacrificial protection).",
            "Gold and platinum are found in native (free) state due to their low reactivity.",
            "Duralumin (Al-Cu-Mg-Mn) is used in aircraft due to its light weight and strength."
        ],
        "enriched_topics": [
            {
                "topic": "The Hall-Héroult Process for Aluminium",
                "sub_topic": "Electrolytic Extraction of a Reactive Metal",
                "detailed_content": "Aluminium is extracted by electrolysis of purified alumina (Al₂O₃) dissolved in molten cryolite (Na₃AlF₆) with some fluorspar (CaF₂). The cell is a steel tank lined with graphite (cathode). Graphite rods hang from the top (anodes). Alumina dissolves in cryolite and ionises: Al₂O₃ → 2Al³⁺ + 3O²⁻. At cathode: Al³⁺ + 3e⁻ → Al (molten aluminium sinks to the bottom and is tapped off). At anode: 2O²⁻ → O₂ + 4e⁻; the oxygen reacts with the graphite anode: C + O₂ → CO₂, so the anodes are gradually consumed and must be replaced. Cryolite serves three purposes: (1) lowers melting point from 2050°C to 950°C, (2) increases conductivity, (3) acts as a solvent for alumina. The process requires large amounts of electrical energy (~15 kWh/kg Al), so aluminium smelters are located near cheap hydroelectric power. This process revolutionised aluminium from a precious metal to a common engineering material.",
                "key_concepts": ["Hall-Héroult process", "cryolite", "graphite cathode/anode", "molten electrolyte", "Al³⁺ reduction", "O²⁻ oxidation", "anode consumption"],
                "formulas": ["Cathode: Al³⁺ + 3e⁻ → Al", "Anode: 2O²⁻ → O₂ + 4e⁻; C + O₂ → CO₂", "Overall: 2Al₂O₃ + 3C → 4Al + 3CO₂"],
                "examples": ["Molten Al collects at the bottom and is tapped periodically", "Anodes burn away and need replacement every few weeks", "~4 kg of alumina and 1 kg of carbon are needed for 1 kg of Al"],
                "experiment": "Demonstrate electrolysis of molten lead(II) bromide (PbBr₂) as a model: Pb²⁺ + 2e⁻ → Pb (cathode, silvery deposit); 2Br⁻ → Br₂ + 2e⁻ (anode, reddish-brown vapour). This illustrates metal extraction by electrolysis of a molten ionic compound."
            },
            {
                "topic": "Corrosion and Its Prevention",
                "sub_topic": "Protecting Metals from Environmental Attack",
                "detailed_content": "Corrosion is the gradual destruction of metals by chemical reaction with the environment (O₂, H₂O, acids). Rusting of iron is the most common form: 4Fe + 3O₂ + xH₂O → 2Fe₂O₃·xH₂O (hydrated iron(III) oxide). Rust is porous and flaky, exposing fresh metal to further attack. Silver tarnishes (forms Ag₂S), copper forms green patina (basic copper carbonate). Prevention methods: (1) Barrier methods — painting, greasing, plastic coating, enamel (block air/moisture). (2) Galvanisation — coating iron with zinc; zinc oxidises preferentially (sacrificial protection) even if the coating is scratched. (3) Tin plating — used for food cans (tin is non-toxic); but if scratched, iron rusts faster (tin is less reactive). (4) Chrome plating — decorative and protective. (5) Alloying — stainless steel (Cr forms protective Cr₂O₃ layer). (6) Cathodic/sacrificial protection — attaching a more reactive metal (Mg, Zn) to the structure; it corrodes instead of iron (used for ship hulls, pipelines). Understanding corrosion is vital for infrastructure longevity and economic savings (corrosion costs ~3-4% of GDP globally).",
                "key_concepts": ["corrosion", "rusting", "sacrificial protection", "galvanisation", "barrier method", "patina", "tarnishing"],
                "formulas": ["Rusting: 4Fe + 3O₂ + xH₂O → 2Fe₂O₃·xH₂O", "Tarnishing: 2Ag + H₂S → Ag₂S + H₂", "Galvanic protection: Zn → Zn²⁺ + 2e⁻ (sacrifices itself)"],
                "examples": ["Galvanised buckets and nails resist rust even when scratched", "The Statue of Liberty's copper surface has a green patina (protective)", "Ship hulls have zinc blocks that are replaced periodically"],
                "experiment": "Set up three test tubes: (1) Iron nail in dry air (anhydrous CaCl₂), (2) Iron nail in boiled water (no air, oil layer), (3) Iron nail in tap water (air + water). After a week, only tube 3 shows rusting, proving both air and water are needed. Add salt to a fourth tube to show accelerated rusting."
            },
            {
                "topic": "Froth Flotation — Concentration of Sulphide Ores",
                "sub_topic": "Separating Ore from Gangue Using Surface Chemistry",
                "detailed_content": "Froth flotation is the most important method for concentrating sulphide ores (e.g., ZnS, PbS, CuFeS₂). It exploits the difference in wetting properties: ore particles are wetted by oil (hydrophobic), while gangue particles are wetted by water (hydrophilic). The powdered ore is mixed with water, a collector (pine oil, fatty acids), and a froth stabiliser (cresol, aniline) in a flotation cell. Compressed air is blown through, creating a froth. The oil-coated ore particles attach to air bubbles and rise as froth, which is skimmed off. The wetted gangue particles sink to the bottom. Depressants (e.g., NaCN) can selectively prevent one sulphide from floating, allowing separation of mixed ores (e.g., ZnS and PbS). This method achieves high recovery and is used for low-grade ores. It is an application of surface chemistry and is essential for modern metal production.",
                "key_concepts": ["froth flotation", "collector", "froth stabiliser", "hydrophobic", "hydrophilic", "depressant", "sulphide ore"],
                "formulas": ["Collector: pine oil wets ore (hydrophobic)", "Depressant: NaCN prevents ZnS from floating, allowing PbS separation"],
                "examples": ["Concentration of zinc blende (ZnS), galena (PbS), copper pyrites (CuFeS₂)", "NaCN depresses ZnS so only PbS floats in a ZnS+PbS mixture", "Froth is skimmed, dried, and roasted to get the metal oxide"],
                "experiment": "Mix powdered sulphide ore with sand (gangue) in water. Add a few drops of pine oil and stir vigorously while blowing air. The ore particles (hydrophobic) rise in the froth; sand (hydrophilic) sinks. Skim the froth to collect concentrated ore."
            }
        ]
    },
    {
        "id": 8,
        "title": "Study of Compounds — Hydrogen Chloride",
        "definitions": {
            "Hydrogen chloride (HCl)": "A colourless, pungent-smelling acidic gas, highly soluble in water. Formed by combining H₂ and Cl₂ or by reacting NaCl with conc. H₂SO₄.",
            "Muriatic acid": "An old name for hydrochloric acid (impure HCl solution).",
            "Fuming hydrochloric acid": "Concentrated HCl that releases HCl gas fumes in moist air.",
            "Chlor-alkali process": "The electrolysis of brine (concentrated NaCl solution) producing Cl₂ (anode), H₂ (cathode), and NaOH (solution).",
            "Hydrochloric acid": "An aqueous solution of hydrogen chloride; a strong, monoprotic acid.",
            "Aqua regia": "A mixture of 3 parts conc. HCl and 1 part conc. HNO₃; dissolves gold and platinum.",
            "Chloride": "A salt or compound containing the Cl⁻ ion.",
            "Fountain experiment": "A demonstration of the high solubility of HCl in water, creating a fountain effect."
        },
        "key_concepts": {
            "preparation_lab": "HCl gas is prepared by heating NaCl with conc. H₂SO₄ below 200°C: NaCl + H₂SO₄ → NaHSO₄ + HCl. Dried through conc. H₂SO₄; collected by upward displacement of air (denser than air).",
            "solubility": "HCl is extremely soluble in water (~450 volumes per volume of water at 20°C), demonstrated by the fountain experiment.",
            "ionisation": "HCl is a strong acid — ionises completely: HCl + H₂O → H₃O⁺ + Cl⁻. Strong electrolyte and powerful proton donor.",
            "chemical_properties": "HCl reacts with active metals (→ salt + H₂), bases (→ salt + water), carbonates (→ salt + CO₂ + H₂O), sulphites (→ salt + SO₂ + H₂O), metal oxides (→ salt + water), and AgNO₃ (→ white AgCl ppt).",
            "aqua_regia": "Aqua regia (3 HCl : 1 HNO₃) dissolves noble metals. HNO₃ oxidises HCl to nascent chlorine, which attacks Au/Pt: Au + 3Cl₂ + HCl → HAuCl₄.",
            "uses": "Manufacturing chlorides, dyes, drugs; cleaning metals (pickling); removing rust; stomach acid for digestion; laboratory reagent.",
            "identification": "HCl gas: pungent, turns blue litmus red, white fumes with NH₃. Cl⁻ ion: AgNO₃/HNO₃ → white AgCl ppt, soluble in NH₄OH.",
            "dry_vs_aqueous": "Dry HCl is not acidic (no H₃O⁺); shows acidity only in aqueous solution when ionised. Does not affect dry litmus but turns moist litmus red."
        },
        "notable_figures": [
            "Jabir ibn Hayyan (Geber, ~721–815) — first prepared HCl by heating salt with vitriol",
            "Carl Wilhelm Scheele (1742–1786) — discovered chlorine (1774) while studying HCl",
            "Humphry Davy (1778–1829) — proved HCl contains only H and Cl (1810)"
        ],
        "important_events": [
            "8th century — Jabir ibn Hayyan prepared 'spirit of salt' (HCl)",
            "1774 — Scheele discovered chlorine from HCl",
            "1810 — Davy established HCl as a compound of hydrogen and chlorine"
        ],
        "worked_examples": [
            {"topic": "Preparation", "question": "Write the equation for lab preparation of HCl. Why conc. H₂SO₄?", "answer": "NaCl + H₂SO₄ (conc.) → NaHSO₄ + HCl (below 200°C). Conc. H₂SO₄ is non-volatile and displaces volatile HCl."},
            {"topic": "Solubility", "question": "Describe the fountain experiment for HCl.", "answer": "A dry flask of HCl with a jet tube in litmus water. On opening, water rushes in as a red fountain — proves high solubility and acidic nature."},
            {"topic": "Reaction with Carbonate", "question": "What happens when HCl is added to Na₂CO₃?", "answer": "Brisk effervescence of CO₂: Na₂CO₃ + 2HCl → 2NaCl + H₂O + CO₂. CO₂ turns lime water milky."},
            {"topic": "Test for Chloride", "question": "How do you test for Cl⁻ ion?", "answer": "Add AgNO₃ acidified with dil. HNO₃. White ppt of AgCl forms, soluble in NH₄OH: Ag⁺ + Cl⁻ → AgCl."},
            {"topic": "Aqua Regia", "question": "What is aqua regia and how does it dissolve gold?", "answer": "3 parts conc. HCl + 1 part conc. HNO₃. HNO₃ oxidises HCl to nascent Cl₂, which reacts: Au + 3Cl₂ + HCl → HAuCl₄ (soluble)."}
        ],
        "exercises": [
            {"question": "How is HCl gas prepared in the lab?", "answer": "By heating NaCl with conc. H₂SO₄ below 200°C: NaCl + H₂SO₄ → NaHSO₄ + HCl. Dried through conc. H₂SO₄, collected by upward displacement of air."},
            {"question": "Why is HCl collected by upward displacement of air?", "answer": "HCl is ~1.26 times denser than air, so it settles at the bottom and displaces air upward."},
            {"question": "What does the fountain experiment prove?", "answer": "HCl is highly soluble in water and forms an acidic solution (water turns red with litmus)."},
            {"question": "Write equations for HCl with (a) NaOH (b) Na₂CO₃ (c) Zn.", "answer": "(a) HCl + NaOH → NaCl + H₂O. (b) 2HCl + Na₂CO₃ → 2NaCl + H₂O + CO₂. (c) Zn + 2HCl → ZnCl₂ + H₂."},
            {"question": "How will you convert HCl to Cl₂? Name the reagent.", "answer": "Oxidise with MnO₂: MnO₂ + 4HCl → MnCl₂ + Cl₂ + 2H₂O."},
            {"question": "What is aqua regia? Give composition and one use.", "answer": "3 parts conc. HCl + 1 part conc. HNO₃. Dissolves gold and platinum; used for cleaning noble metals."},
            {"question": "Why is conc. H₂SO₄ used to dry HCl but not NH₃?", "answer": "H₂SO₄ is acidic, doesn't react with acidic HCl. But it reacts with basic NH₃ (2NH₃ + H₂SO₄ → (NH₄)₂SO₄), so cannot dry NH₃."},
            {"question": "What is observed when HCl gas meets ammonia gas?", "answer": "Dense white fumes of NH₄Cl: HCl + NH₃ → NH₄Cl."},
            {"question": "State two uses of hydrochloric acid.", "answer": "1. Manufacturing chlorides, dyes, drugs. 2. Cleaning metals (pickling), removing rust."},
            {"question": "Why does dry HCl not turn litmus red but moist HCl does?", "answer": "Dry HCl has no H₃O⁺ ions. In moisture, it ionises to H₃O⁺ + Cl⁻, showing acidity."}
        ],
        "key_facts": [
            "HCl gas is 1.26 times denser than air.",
            "1 volume of water dissolves ~450 volumes of HCl at 20°C.",
            "Concentrated HCl is ~36–38% HCl by mass.",
            "HCl is a strong acid — 100% ionised in dilute solution.",
            "Scheele discovered chlorine in 1774; Davy named it in 1810.",
            "Aqua regia is 'royal water' — it dissolves gold and platinum.",
            "HCl is produced industrially as a by-product of chlorination (e.g., PVC production).",
            "Dilute HCl in the stomach (gastric juice) aids digestion."
        ],
        "enriched_topics": [
            {
                "topic": "The Fountain Experiment — Demonstrating Solubility",
                "sub_topic": "Why HCl and NH₃ Create a Fountain",
                "detailed_content": "The fountain experiment demonstrates the extremely high solubility of HCl (or NH₃) in water. A dry round-bottomed flask is filled with the gas and fitted with a long jet tube dipping into a beaker of water (with litmus/indicator). A dropper with a little water is attached. When a few drops of water are squeezed into the flask, the gas dissolves rapidly, creating a partial vacuum (low pressure) inside. Atmospheric pressure then forces water up the jet tube and into the flask as a fountain. For HCl, the water turns red (acidic); for NH₃, it turns blue (alkaline). The experiment proves: (1) the gas is highly soluble, (2) the resulting solution is acidic (HCl) or basic (NH₃). The rapid dissolution is due to the polar nature of HCl and its strong ionisation in water, which continuously removes dissolved molecules and drives more gas to dissolve.",
                "key_concepts": ["high solubility", "partial vacuum", "atmospheric pressure", "fountain", "ionisation", "polar gas"],
                "formulas": ["HCl(g) → HCl(aq) → H₃O⁺ + Cl⁻ (rapid dissolution)"],
                "examples": ["HCl fountain: water turns red (acidic)", "NH₃ fountain: water turns blue (alkaline)", "SO₂ and HBr also give fountain effects (highly soluble)"],
                "experiment": "Fill a dry flask with HCl gas (downward delivery). Fit with a two-holed stopper: one with a dropper (water), one with a jet tube dipping into a beaker of water + blue litmus. Squeeze the dropper; water fountains up and turns red. Repeat with NH₃ and red litmus (turns blue)."
            },
            {
                "topic": "Aqua Regia — The Royal Water",
                "sub_topic": "Dissolving the Noblest of Metals",
                "detailed_content": "Aqua regia ('royal water' in Latin) is a freshly prepared mixture of 3 parts concentrated hydrochloric acid and 1 part concentrated nitric acid. Neither acid alone can dissolve gold or platinum, but together they can. The mechanism: HNO₃ acts as an oxidising agent, oxidising HCl to nascent (newly born) chlorine: HNO₃ + 3HCl → NOCl + 2H₂O + 2[Cl]. The nascent chlorine is a powerful oxidiser that attacks gold: Au + 3Cl₂ → AuCl₃, and the AuCl₃ reacts with excess HCl to form soluble chloroauric acid: AuCl₃ + HCl → HAuCl₄ (chloroauric acid). Similarly, platinum dissolves to form H₂PtCl₆. Aqua regia is used to clean glassware (removes organic and metallic residues), dissolve noble metals for analysis, and in gold refining. It must be prepared fresh (decomposes within hours, releasing Cl₂ and NOCl fumes). It is highly corrosive and releases toxic gases — use in a fume hood.",
                "key_concepts": ["aqua regia", "nascent chlorine", "oxidation", "chloroauric acid", "noble metals", "freshly prepared"],
                "formulas": ["HNO₃ + 3HCl → NOCl + 2H₂O + 2[Cl]", "Au + 3Cl₂ + HCl → HAuCl₄", "3Pt + 16HCl + 4HNO₃ → 3H₂PtCl₆ + 4NO + 8H₂O"],
                "examples": ["Gold jewellery is dissolved in aqua regia for refining", "Aqua regia cleans 'piranha-like' residues from glassware", "The mixture fumes yellow-green (Cl₂) and must be used fresh"],
                "experiment": "Place a small gold leaf in conc. HCl — no reaction. In conc. HNO₃ — no reaction. In freshly mixed aqua regia (3:1 HCl:HNO₃) — the gold leaf dissolves, forming a yellow solution of HAuCl₄. This demonstrates the unique dissolving power of aqua regia."
            },
            {
                "topic": "Hydrogen Chloride — Industrial Production and Uses",
                "sub_topic": "From By-Product to Essential Chemical",
                "detailed_content": "Hydrogen chloride is produced industrially by several methods. (1) By-product method: In the manufacture of organochlorine compounds (e.g., PVC from vinyl chloride, chlorofluorocarbons), HCl is a major by-product: C₂H₄ + 2Cl₂ → C₂H₃Cl + HCl + other products. This 'by-product HCl' is now the main source. (2) Direct synthesis: H₂ + Cl₂ → 2HCl (burning hydrogen in chlorine), used for high-purity HCl. (3) Salt + sulphuric acid (older method, still used in labs). The HCl gas is absorbed in water to form hydrochloric acid (30-37% concentration). Uses: steel pickling (removing rust/oxide before galvanising/plating — largest use), oil well acidising (dissolving rock to increase oil flow), food industry (whey, gelatin, corn syrup production), regeneration of ion-exchange resins (water treatment), and chemical synthesis (chlorides, dyes, pharmaceuticals). Global production exceeds 20 million tonnes/year. HCl is also naturally present in gastric juice (0.5% in humans), aiding digestion by activating pepsin and killing bacteria.",
                "key_concepts": ["by-product HCl", "direct synthesis", "steel pickling", "oil well acidising", "gastric juice", "ion-exchange regeneration"],
                "formulas": ["H₂ + Cl₂ → 2HCl (direct synthesis)", "C₂H₄ + 2Cl₂ → C₂H₃Cl + HCl (by-product)"],
                "examples": ["~60% of HCl is used in steel pickling", "HCl regenerates ion-exchange resins in water softeners", "Gastric juice contains ~0.5% HCl (pH ~1.5-2)"],
                "experiment": "Demonstrate HCl production: heat NaCl + conc. H₂SO₄, pass the gas through conc. H₂SO₄ (drying), then bubble into water to make hydrochloric acid. Test the acid with litmus (red), Na₂CO₃ (CO₂ effervescence), and AgNO₃ (white AgCl ppt)."
            }
        ]
    },
    {
        "id": 9,
        "title": "Study of Compounds — Ammonia",
        "definitions": {
            "Ammonia (NH₃)": "A colourless, pungent-smelling alkaline gas, highly soluble in water. Composed of nitrogen and hydrogen (N:H = 1:3 by volume).",
            "Liquor ammonia": "A saturated aqueous solution of ammonia.",
            "Ammonium hydroxide": "Aqueous ammonia (NH₃ + H₂O ⇌ NH₄OH); a weak base.",
            "Ammonium salt": "A salt containing the NH₄⁺ ion (e.g., NH₄Cl, (NH₄)₂SO₄, NH₄NO₃).",
            "Haber process": "The industrial process for synthesising ammonia from N₂ and H₂ under high pressure and temperature with an iron catalyst.",
            "Ostwald process": "The industrial process for oxidising ammonia to nitric acid.",
            "Catalytic oxidation": "Oxidation of ammonia with oxygen in the presence of a catalyst (Pt/Rh) to form NO.",
            "Liquefied ammonia": "Ammonia gas compressed to a liquid (used as a refrigerant).",
            "Fertiliser": "A substance added to soil to supply essential nutrients (N, P, K); ammonia and its salts are major nitrogen fertilisers."
        },
        "key_concepts": {
            "preparation_lab": "NH₃ is prepared by heating a ammonium salt with a base: 2NH₄Cl + Ca(OH)₂ → CaCl₂ + 2H₂O + 2NH₃. Dried with quicklime (CaO); collected by downward displacement of air (lighter than air).",
            "preparation_industrial_haber": "Haber process: N₂ + 3H₂ ⇌ 2NH₃ (ΔH = −92 kJ/mol). Conditions: 450–500°C, 200 atm, iron catalyst with Mo promoter. High pressure favours product (fewer moles); moderate temperature balances rate and yield.",
            "solubility": "NH₃ is extremely soluble in water (~700 volumes per volume at 20°C), demonstrated by the fountain experiment. Forms NH₄OH (weakly alkaline).",
            "ionisation": "NH₃ + H₂O ⇌ NH₄⁺ + OH⁻. It is a weak base — partially ionises, giving a small concentration of OH⁻ (turns red litmus blue, phenolphthalein pink).",
            "chemical_properties": "NH₃ reacts with: (1) acids → ammonium salts (NH₃ + HCl → NH₄Cl), (2) metal ions → precipitates then soluble complexes (Cu²⁺ → deep blue [Cu(NH₃)₄]²⁺), (3) metal oxides (reduces CuO to Cu), (4) Cl₂ (excess NH₃ → N₂ + NH₄Cl; excess Cl₂ → NCl₃), (5) CO₂ + H₂O → (NH₄)₂CO₃.",
            "reducing_property": "NH₃ is a good reducing agent. It reduces CuO to Cu (2NH₃ + 3CuO → 3Cu + N₂ + 3H₂O) and Cl₂ to HCl. In the presence of O₂ with catalyst, it oxidises to NO (Ostwald process).",
            "identification": "NH₃ gas: pungent smell, turns red litmus blue, gives white fumes with HCl (NH₄Cl). NH₄⁺ ion: warming with NaOH releases NH₃ (turns red litmus blue).",
            "uses": "Fertilisers (urea, ammonium nitrate, ammonium sulphate), nitric acid (Ostwald process), refrigerant (liquefied NH₃), cleaning agent, synthesis of nylon, explosives, dyes, pharmaceuticals.",
            "fountain_experiment": "NH₃'s high solubility creates a fountain (water turns blue with litmus). Proves high solubility and alkaline nature.",
            " Haber_conditions_reasoning": "High pressure (200 atm) shifts equilibrium to NH₃ (4 mol gas → 2 mol). Moderate temp (450°C) is a compromise: low temp gives high yield but slow rate; high temp gives fast rate but low yield. Catalyst (Fe) speeds up both forward and reverse reactions equally."
        },
        "notable_figures": [
            "Joseph Black (1728–1799) — first identified ammonia as a distinct gas ('fixed air' was CO₂; he called it 'alkaline air')",
            "Carl Wilhelm Scheele (1742–1786) — determined ammonia's composition",
            "Humphry Davy (1778–1829) — confirmed ammonia as N and H",
            "Fritz Haber (1868–1934) — developed the ammonia synthesis process (Nobel Prize 1918)",
            "Carl Bosch (1874–1940) — scaled up the Haber process industrially (Nobel Prize 1931)",
            "Wilhelm Ostwald (1853–1932) — developed the ammonia oxidation process for nitric acid (Nobel Prize 1909)"
        ],
        "important_events": [
            "1774 — Joseph Black identified ammonia as a distinct gas",
            "1909 — Fritz Haber demonstrated ammonia synthesis at laboratory scale",
            "1913 — BASF (Bosch) scaled the Haber process to industrial production",
            "1908 — Wilhelm Ostwald patented the ammonia oxidation process for HNO₃"
        ],
        "worked_examples": [
            {"topic": "Preparation", "question": "Write the equation for lab preparation of NH₃. Why is CaO used for drying?", "answer": "2NH₄Cl + Ca(OH)₂ → CaCl₂ + 2H₂O + 2NH₃. CaO (quicklime) is used because it is a basic drying agent that doesn't react with basic NH₃ (unlike conc. H₂SO₄ or CaCl₂ which form addition compounds)."},
            {"topic": "Haber Process", "question": "State the conditions for the Haber process and explain why.", "answer": "N₂ + 3H₂ ⇌ 2NH₃. Conditions: 450–500°C, 200 atm, Fe catalyst. High pressure favours NH₃ (fewer moles). Moderate temp balances yield (favoured by low temp) and rate (favoured by high temp). Catalyst increases rate."},
            {"topic": "Solubility", "question": "Describe the fountain experiment for ammonia.", "answer": "A dry flask of NH₃ with a jet tube in water + red litmus. Squeezing water in dissolves NH₃, creating vacuum; water fountains up and turns blue (alkaline). Proves high solubility and basic nature."},
            {"topic": "Reducing Property", "question": "What happens when NH₃ passes over heated CuO? Write the equation.", "answer": "NH₃ reduces CuO to Cu: 2NH₃ + 3CuO → 3Cu + N₂ + 3H₂O. Black CuO turns reddish-brown Cu; nitrogen gas and water vapour are released."},
            {"topic": "Catalytic Oxidation", "question": "Write the equation for the catalytic oxidation of ammonia. What is its use?", "answer": "4NH₃ + 5O₂ → 4NO + 6H₂O (Pt/Rh catalyst, 800°C). This is the first step of the Ostwald process for manufacturing nitric acid."}
        ],
        "exercises": [
            {"question": "How is ammonia prepared in the lab? Write the equation.", "answer": "By heating an ammonium salt with a base: 2NH₄Cl + Ca(OH)₂ → CaCl₂ + 2H₂O + 2NH₃. Dried with CaO, collected by downward displacement of air."},
            {"question": "Why is ammonia collected by downward displacement of air?", "answer": "Ammonia is lighter than air (vapour density 8.5 vs air 14.4), so it rises and displaces air downward."},
            {"question": "State the conditions of the Haber process. Why is high pressure used?", "answer": "450–500°C, 200 atm, Fe catalyst. High pressure (200 atm) shifts equilibrium to NH₃ because 4 moles of gas (N₂ + 3H₂) form 2 moles (2NH₃), so pressure favours the side with fewer moles."},
            {"question": "What is observed in the fountain experiment for NH₃? What does it prove?", "answer": "Water fountains into the flask and turns blue (with red litmus). Proves NH₃ is highly soluble and forms an alkaline solution."},
            {"question": "Write the equation for catalytic oxidation of ammonia. Name the catalyst.", "answer": "4NH₃ + 5O₂ → 4NO + 6H₂O. Catalyst: platinum-rhodium (Pt/Rh) gauze at ~800°C."},
            {"question": "How does ammonia act as a reducing agent? Give one example.", "answer": "NH₃ reduces metal oxides: 2NH₃ + 3CuO → 3Cu + N₂ + 3H₂O. CuO (black) is reduced to Cu (reddish-brown)."},
            {"question": "How do you test for ammonium ion (NH₄⁺) in a salt?", "answer": "Warm the salt with NaOH solution. Ammonia gas is released (pungent smell, turns red litmus blue, gives white fumes with HCl)."},
            {"question": "What happens when NH₃ reacts with (a) HCl (b) CuSO₄ solution?", "answer": "(a) NH₃ + HCl → NH₄Cl (white fumes). (b) First pale blue ppt of Cu(OH)₂, which dissolves in excess NH₃ to form deep blue [Cu(NH₃)₄]²⁺ (tetraamminecopper(II) complex)."},
            {"question": "State three uses of ammonia.", "answer": "1. Manufacturing fertilisers (urea, ammonium nitrate, ammonium sulphate). 2. Production of nitric acid (Ostwald process). 3. Refrigerant (liquefied ammonia). (Also: cleaning agent, nylon synthesis.)"},
            {"question": "Why is conc. H₂SO₄ not used to dry ammonia?", "answer": "Conc. H₂SO₄ is acidic and reacts with basic NH₃ to form ammonium sulphate: 2NH₃ + H₂SO₄ → (NH₄)₂SO₄. Basic CaO is used instead."}
        ],
        "key_facts": [
            "Ammonia is lighter than air (vapour density 8.5).",
            "1 volume of water dissolves ~700 volumes of NH₃ at 20°C (highest of common gases).",
            "The Haber process feeds ~50% of the world's food supply (via fertilisers).",
            "Fritz Haber won the 1918 Nobel Prize; his wife Clara Immerwahr (also a chemist) opposed his chemical weapons work.",
            "Liquefied ammonia is used as a refrigerant in large industrial plants (better than CFCs, but toxic).",
            "Ammonia has a characteristic pungent smell — detectable at ~5 ppm.",
            "The Ostwald process converts NH₃ → NO → NO₂ → HNO₃ (nitric acid).",
            "Urea (NH₂)₂CO is the most concentrated solid nitrogen fertiliser (46% N)."
        ],
        "enriched_topics": [
            {
                "topic": "The Haber Process — Feeding the World",
                "sub_topic": "Synthesising Ammonia from Air",
                "detailed_content": "The Haber-Bosch process synthesises ammonia from atmospheric nitrogen and hydrogen (from natural gas/steam reforming): N₂ + 3H₂ ⇌ 2NH₃ (exothermic, ΔH = −92 kJ/mol). Nitrogen is inert (strong N≡N triple bond, 946 kJ/mol), so harsh conditions are needed: 450–500°C, 150–200 atm, and an iron catalyst (with K₂O, Al₂O₃, CaO promoters, and Mo). Le Chatelier's principle guides the conditions: (1) High pressure (200 atm) shifts equilibrium to NH₃ (4 mol gas → 2 mol). (2) Low temperature favours yield (exothermic), but a moderate 450°C is used to achieve a reasonable rate. (3) The catalyst speeds up both forward and reverse reactions, reaching equilibrium faster without changing yield. Unreacted N₂ and H₂ are recycled (~98% overall conversion). This process, developed by Haber (1909) and scaled by Bosch (1913), produces ~150 million tonnes of ammonia annually, mostly for fertilisers. It is estimated to support ~50% of the global food population — without it, Earth could feed only ~4 billion people. It is one of the most impactful chemical processes in history.",
                "key_concepts": ["Haber process", "equilibrium", "Le Chatelier", "iron catalyst", "recycling", "nitrogen fixation", "fertiliser"],
                "formulas": ["N₂ + 3H₂ ⇌ 2NH₃ (ΔH = −92 kJ/mol)", "Rate ∝ [N₂][H₂]³ (kinetics)"],
                "examples": ["~150 million tonnes of NH₃ produced globally per year", "Unreacted N₂/H₂ are recycled for ~98% conversion", "The process consumes ~1-2% of global energy"],
                "experiment": "Demonstrate nitrogen fixation concept: pass a mixture of N₂ and H₂ over a heated iron catalyst (small-scale simulation is dangerous; instead, show the equilibrium concept using a sealed tube with NO₂/N₂O₄ and changing temperature/pressure to illustrate Le Chatelier's principle)."
            },
            {
                "topic": "The Ostwald Process — Making Nitric Acid",
                "sub_topic": "Oxidising Ammonia to HNO₃",
                "detailed_content": "The Ostwald process converts ammonia to nitric acid in three steps. Step 1: Catalytic oxidation of ammonia — 4NH₃ + 5O₂ → 4NO + 6H₂O (Pt/Rh catalyst, 800°C, 95% yield). The NO is cooled. Step 2: Oxidation of NO — 2NO + O₂ → 2NO₂ (brown gas). Step 3: Absorption in water — 3NO₂ + H₂O → 2HNO₃ + NO (the NO is recycled). The resulting nitric acid is ~60% concentration; further concentration (with H₂SO₄ or Mg(NO₃)₂) gives ~98% fuming HNO₃. The process is highly efficient and is the primary industrial source of nitric acid. Nitric acid is used to make fertilisers (ammonium nitrate), explosives (TNT, nitroglycerin, RDX), dyes, plastics (nylon), and as a laboratory reagent and oxidiser. The Ostwald process replaced the older Chile saltpetre (NaNO₃) method, making nitric acid independent of natural deposits.",
                "key_concepts": ["Ostwald process", "catalytic oxidation", "NO", "NO₂", "nitric acid", "Pt/Rh catalyst", "recycling NO"],
                "formulas": ["4NH₃ + 5O₂ → 4NO + 6H₂O", "2NO + O₂ → 2NO₂", "3NO₂ + H₂O → 2HNO₃ + NO"],
                "examples": ["Ammonium nitrate (NH₄NO₃) is a major fertiliser and explosive", "TNT (trinitrotoluene) is made using HNO₃", "The process achieves ~95% yield in step 1"],
                "experiment": "Demonstrate catalytic oxidation: pass NH₃ and air over a heated platinum wire gauze. The gauze glows red-hot (exothermic reaction), and brown NO₂ fumes form. This shows the first step of the Ostwald process (industrial version uses Pt/Rh gauze at 800°C)."
            },
            {
                "topic": "Ammonia as a Lewis Base and Complex Former",
                "sub_topic": "Coordination Chemistry of Ammonia",
                "detailed_content": "Ammonia is a Lewis base — it has a lone pair of electrons on nitrogen that it can donate to electron-deficient species (Lewis acids, especially metal cations). This makes NH₃ an excellent ligand in coordination compounds. When added to metal salt solutions, NH₃ first precipitates the metal hydroxide (by providing OH⁻ via NH₃ + H₂O ⇌ NH₄⁺ + OH⁻), then dissolves it in excess to form soluble ammine complexes. Examples: Cu²⁺ + 2OH⁻ → Cu(OH)₂ (pale blue ppt); Cu(OH)₂ + 4NH₃ → [Cu(NH₃)₄]²⁺ + 2OH⁻ (deep blue solution, tetraamminecopper(II)). Similarly, Zn²⁺, Ni²⁺, Co²⁺, Ag⁺ form ammine complexes. This behaviour is used in qualitative analysis to distinguish cations (e.g., Cu²⁺ vs Fe³⁺: Cu²⁺ gives deep blue soluble complex; Fe³⁺ gives reddish-brown insoluble ppt). The stability of ammine complexes varies: [Ag(NH₃)₂]⁺ (used in Tollens' reagent for silver mirror test), [Zn(NH₃)₄]²⁺, [Co(NH₃)₆]³⁺. Ammonia's ability to form complexes is fundamental to coordination chemistry, analytical chemistry, and industrial processes (e.g., silver recovery, copper purification).",
                "key_concepts": ["Lewis base", "lone pair", "ligand", "ammine complex", "coordination compound", "Tollens' reagent", "qualitative analysis"],
                "formulas": ["NH₃ → :NH₃ (lone pair on N)", "Cu²⁺ + 4NH₃ → [Cu(NH₃)₄]²⁺ (deep blue)", "Ag⁺ + 2NH₃ → [Ag(NH₃)₂]⁺ (Tollens' reagent)"],
                "examples": ["Deep blue [Cu(NH₃)₄]²⁺ confirms Cu²⁺", "Tollens' reagent [Ag(NH₃)₂]⁺ gives silver mirror with aldehydes", "Zn(OH)₂ dissolves in excess NH₃ (distinguishes from Ca²⁺/Mg²⁺)"],
                "experiment": "Add NH₄OH dropwise to CuSO₄ solution — pale blue Cu(OH)₂ ppt. Add excess — ppt dissolves to deep blue [Cu(NH₃)₄]²⁺. Repeat with ZnSO₄ (white ppt, soluble in excess) vs CaSO₄ (white ppt, insoluble in excess) to distinguish cations."
            }
        ]
    },
    {
        "id": 10,
        "title": "Study of Compounds — Nitric Acid",
        "definitions": {
            "Nitric acid (HNO₃)": "A strong, corrosive, oxidising acid. Pure HNO₃ is a colourless liquid; concentrated HNO₃ is ~68% and fumes in moist air.",
            "Aqua fortis": "An old name for nitric acid ('strong water') because it dissolves many metals.",
            "Fuming nitric acid": "Concentrated HNO₃ (>86%) that releases NO₂ fumes, appearing yellow/brown.",
            "Ostwald process": "The industrial method for manufacturing nitric acid by catalytic oxidation of ammonia.",
            "Passivity": "The state of a metal (Fe, Al, Cr) becoming unreactive due to a protective oxide layer formed by conc. HNO₃.",
            "Nitration": "The substitution of an H atom in an organic compound by a nitro (–NO₂) group using HNO₃.",
            "Nitrate": "A salt or compound containing the NO₃⁻ ion.",
            "Brown ring test": "A confirmatory test for nitrate ion (NO₃⁻), forming a brown ring of [Fe(NO)]SO₄.",
            "Dehydrating agent": "A substance that removes water (H₂O) from other substances; conc. H₂SO₄ is one.",
            "Volatile acid": "An acid that evaporates easily (e.g., HCl, HNO₃); opposite of non-volatile (H₂SO₄, H₃PO₄)."
        },
        "key_concepts": {
            "preparation_lab": "HNO₃ is prepared in the lab by heating KNO₃/NaNO₃ with conc. H₂SO₄ in a glass retort below 200°C: KNO₃ + H₂SO₄ → KHSO₄ + HNO₃. The vapour is condensed. Glass apparatus is used because HNO₃ corrodes rubber/cork.",
            "preparation_industrial": "Ostwald process: (1) 4NH₃ + 5O₂ → 4NO + 6H₂O (Pt/Rh, 800°C), (2) 2NO + O₂ → 2NO₂, (3) 3NO₂ + H₂O → 2HNO₃ + NO. Gives ~60% acid, concentrated to 68% or 98% (fuming).",
            "acidic_properties": "HNO₃ is a strong acid — ionises completely: HNO₃ → H⁺ + NO₃⁻. Reacts with bases (→ nitrate + water), carbonates (→ nitrate + CO₂ + H₂O), and basic oxides (→ nitrate + water).",
            "oxidising_property": "HNO₃ is a powerful oxidising agent (both dilute and conc.). It oxidises non-metals (C → CO₂, S → H₂SO₄, P → H₃PO₄), metals (but NOT H₂, because H⁺ is reduced to H₂O, not H₂), and compounds. Conc. HNO₃ is a stronger oxidiser than dilute.",
            "no_h2_evolution": "HNO₃ does not release H₂ with metals (unlike HCl, dil. H₂SO₄) because it is an oxidising acid. The H⁺ is reduced to H₂O, and the NO₃⁻ is reduced to NO (dilute) or NO₂ (conc.).",
            "reaction_with_metals": "Dilute HNO₃ + Cu → Cu(NO₃)₂ + 2NO + H₂O (colourless NO, turns brown in air). Conc. HNO₃ + Cu → Cu(NO₃)₂ + 2NO₂ + H₂O (brown NO₂ fumes). Very dilute HNO₃ + Mg/Mn → NH₄NO₃ (ammonium nitrate).",
            "passivity": "Conc. HNO₃ renders Fe, Al, Cr 'passive' (unreactive) by forming a thin, protective oxide layer on the surface. The metal can then be stored in these acids. Removing the layer (e.g., by scratching) restores reactivity.",
            "action_on_organic": "HNO₃ nitrates organic compounds: benzene → nitrobenzene (with conc. H₂SO₄ catalyst); toluene → TNT (trinitrotoluene). It also yellows protein (xanthoproteic reaction — skin turns yellow on contact).",
            "brown_ring_test": "Confirmatory test for NO₃⁻: add fresh FeSO₄ to the nitrate solution, then carefully pour conc. H₂SO₄ down the side. A brown ring of [Fe(NO)]SO₄ (nitrosoferrous sulphate) forms at the junction.",
            "storage": "HNO₃ is stored in glass bottles (not rubber/cork — it corrodes them). Concentrated HNO₃ turns yellow on standing due to decomposition: 4HNO₃ → 4NO₂ + 2H₂O + O₂ (NO₂ dissolves, giving yellow colour).",
            "uses": "Manufacturing fertilisers (ammonium nitrate), explosives (TNT, nitroglycerin, RDX), dyes, drugs, nylon; etching metals; laboratory reagent; aqua regia component."
        },
        "notable_figures": [
            "Jabir ibn Hayyan (Geber, ~721–815) — first prepared nitric acid ('aqua fortis') by heating saltpetre with vitriol",
            "Wilhelm Ostwald (1853–1932) — developed the catalytic oxidation process for HNO₃ (Nobel Prize 1909)",
            "Carl Bosch (1874–1940) — industrialised the Ostwald and Haber processes",
            "Fritz Haber (1868–1934) — ammonia synthesis, enabling nitric acid production from air"
        ],
        "important_events": [
            "8th century — Jabir ibn Hayyan prepared 'aqua fortis' (nitric acid)",
            "1648 — Johann Rudolph Glauber improved the preparation using KNO₃ + H₂SO₄",
            "1908 — Ostwald patented the catalytic oxidation process",
            "1913 — Bosch scaled the process industrially, enabling mass HNO₃ production"
        ],
        "worked_examples": [
            {"topic": "Lab Preparation", "question": "Write the equation for lab preparation of HNO₃. Why is glass apparatus used?", "answer": "KNO₃ + H₂SO₄ (conc.) → KHSO₄ + HNO₃ (below 200°C). Glass is used because HNO₃ vapour corrodes rubber and cork stoppers/tubing."},
            {"topic": "Oxidising Property", "question": "What happens when copper is treated with (a) dilute (b) concentrated HNO₃? Write equations.", "answer": "(a) 3Cu + 8HNO₃ (dil) → 3Cu(NO₃)₂ + 2NO + 4H₂O (colourless NO, turns brown in air). (b) Cu + 4HNO₃ (conc.) → Cu(NO₃)₂ + 2NO₂ + 2H₂O (brown NO₂ fumes)."},
            {"topic": "Brown Ring Test", "question": "Describe the brown ring test for nitrate ion.", "answer": "Add fresh FeSO₄ solution to the nitrate solution. Carefully pour conc. H₂SO₄ down the side. A brown ring of [Fe(NO)]SO₄ forms at the junction, confirming NO₃⁻."},
            {"topic": "Passivity", "question": "Why can iron be stored in concentrated HNO₃?", "answer": "Conc. HNO₃ renders iron 'passive' by forming a thin, protective oxide layer (Fe₃O₄) on the surface, preventing further reaction. The metal becomes unreactive."},
            {"topic": "Action on Carbon", "question": "What happens when conc. HNO₃ is heated with carbon? Write the equation.", "answer": "C + 4HNO₃ (conc.) → CO₂ + 4NO₂ + 2H₂O. HNO₃ oxidises carbon to CO₂, itself reduced to NO₂ (brown fumes)."}
        ],
        "exercises": [
            {"question": "How is nitric acid prepared in the lab? Write the equation.", "answer": "By heating KNO₃/NaNO₃ with conc. H₂SO₄ below 200°C: KNO₃ + H₂SO₄ → KHSO₄ + HNO₃. The vapour is condensed in a receiver. Glass apparatus is used."},
            {"question": "Why is HNO₃ never stored in rubber or cork stoppers?", "answer": "HNO₃ is a strong oxidising agent that corrodes/attacks rubber and cork. It is stored in glass bottles with glass stoppers."},
            {"question": "Why does concentrated HNO₃ turn yellow on standing?", "answer": "It decomposes on exposure to light/heat: 4HNO₃ → 4NO₂ + 2H₂O + O₂. The dissolved NO₂ (brown gas) gives the yellow colour."},
            {"question": "Write the equation for the reaction of Cu with (a) dilute (b) conc. HNO₃.", "answer": "(a) 3Cu + 8HNO₃ (dil) → 3Cu(NO₃)₂ + 2NO + 4H₂O. (b) Cu + 4HNO₃ (conc.) → Cu(NO₃)₂ + 2NO₂ + 2H₂O."},
            {"question": "Why doesn't HNO₃ release H₂ with metals?", "answer": "HNO₃ is an oxidising acid. Instead of H⁺ being reduced to H₂, the NO₃⁻ is reduced (to NO, NO₂, or NH₄⁺), and any H₂ formed is oxidised to H₂O."},
            {"question": "Describe the brown ring test for nitrate.", "answer": "Add fresh FeSO₄ to the nitrate solution, then carefully add conc. H₂SO₄ down the side. A brown ring of [Fe(NO)]SO₄ forms at the junction, confirming NO₃⁻."},
            {"question": "What is passivity? Which metals show it with conc. HNO₃?", "answer": "Passivity is the unreactive state of a metal due to a protective oxide layer. Fe, Al, and Cr become passive in conc. HNO₃."},
            {"question": "Write the equation for the action of conc. HNO₃ on (a) carbon (b) sulphur.", "answer": "(a) C + 4HNO₃ → CO₂ + 4NO₂ + 2H₂O. (b) S + 6HNO₃ → H₂SO₄ + 6NO₂ + 2H₂O."},
            {"question": "State three uses of nitric acid.", "answer": "1. Manufacturing fertilisers (ammonium nitrate). 2. Making explosives (TNT, nitroglycerin). 3. Producing dyes, drugs, and nylon. (Also: etching metals, aqua regia, laboratory reagent.)"},
            {"question": "What is the Ostwald process? Name the catalyst.", "answer": "The industrial process for making HNO₃ by catalytic oxidation of NH₃: 4NH₃ + 5O₂ → 4NO + 6H₂O (Pt/Rh catalyst, 800°C), then 2NO + O₂ → 2NO₂, 3NO₂ + H₂O → 2HNO₃ + NO."}
        ],
        "key_facts": [
            "Pure HNO₃ is a colourless liquid; concentrated is ~68%; fuming is >86%.",
            "HNO₃ turns skin yellow (xanthoproteic reaction) due to nitration of proteins.",
            "The name 'aqua fortis' means 'strong water' in Latin.",
            "Conc. HNO₃ is a stronger oxidising agent than dilute HNO₃.",
            "TNT (trinitrotoluene) is made by nitrating toluene with HNO₃/H₂SO₄.",
            "Ammonium nitrate (NH₄NO₃) is a major fertiliser and also an explosive.",
            "The Ostwald process produces ~98% of the world's nitric acid.",
            "HNO₃ decomposes in light — stored in dark amber bottles."
        ],
        "enriched_topics": [
            {
                "topic": "The Oxidising Power of Nitric Acid",
                "sub_topic": "Why HNO₃ Never Gives Hydrogen with Metals",
                "detailed_content": "Nitric acid is unique among common acids: it never liberates hydrogen gas when reacting with metals (except very active metals like Mg, Mn with very dilute HNO₃, which give trace H₂). This is because HNO₃ is a powerful oxidising agent. The nitrate ion (NO₃⁻) is reduced preferentially over H⁺. The reduction product depends on concentration and metal activity: conc. HNO₃ → NO₂ (brown); dilute HNO₃ → NO (colourless, turns brown in air); very dilute HNO₃ + active metal (Mg, Mn) → N₂O or NH₄⁺ (ammonium). Mechanism: any H₂ initially formed is immediately oxidised by HNO₃ to H₂O. The oxidising power arises from the N in +5 oxidation state, which readily accepts electrons. This makes HNO₃ useful for dissolving noble metals (in aqua regia), nitrating organics, and as an oxidiser in explosives and rocket propellants. The reaction with copper illustrates the difference: dilute gives NO, conc. gives NO₂ — both demonstrate HNO₃'s oxidising nature rather than simple acid behaviour.",
                "key_concepts": ["oxidising acid", "NO₃⁻ reduction", "NO₂", "NO", "NH₄⁺", "no H₂ evolution", "oxidation state +5"],
                "formulas": ["Conc: NO₃⁻ + 2H⁺ + e⁻ → NO₂ + H₂O", "Dil: NO₃⁻ + 4H⁺ + 3e⁻ → NO + 2H₂O", "Very dil: NO₃⁻ + 10H⁺ + 8e⁻ → NH₄⁺ + 3H₂O"],
                "examples": ["Cu + 4HNO₃ (conc) → Cu(NO₃)₂ + 2NO₂ + 2H₂O (brown fumes)", "3Cu + 8HNO₃ (dil) → 3Cu(NO₃)₂ + 2NO + 4H₂O (colourless NO)", "Very dil HNO₃ + Mg → Mg(NO₃)₂ + NH₄NO₃ + H₂O"],
                "experiment": "Add conc. HNO₃ to copper turnings in a fume hood — vigorous reaction, brown NO₂ fumes, blue Cu(NO₃)₂ solution. Repeat with dilute HNO₃ — slower, colourless NO gas (turns brown on contact with air). No H₂ is evolved in either case, demonstrating HNO₃'s oxidising nature."
            },
            {
                "topic": "Nitration of Organic Compounds",
                "sub_topic": "Introducing the Nitro Group",
                "detailed_content": "Nitration is an electrophilic substitution reaction where a hydrogen atom in an organic compound is replaced by a nitro (–NO₂) group, using a mixture of concentrated HNO₃ and H₂SO₄ (nitrating mixture). H₂SO₄ acts as a catalyst and dehydrating agent, generating the nitronium ion (NO₂⁺), the electrophile: HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻. The NO₂⁺ attacks the aromatic ring. Examples: (1) Benzene + HNO₃/H₂SO₄ (50°C) → nitrobenzene (C₆H₅NO₂), an oily liquid used to make aniline. (2) Toluene + 3HNO₃/H₂SO₄ → TNT (2,4,6-trinitrotoluene), a powerful explosive. (3) Glycerol + HNO₃/H₂SO₄ → nitroglycerin (an explosive and heart medication). (4) Cellulose + HNO₃ → nitrocellulose (guncotton, used in smokeless powder and film). Nitration increases the energy content of molecules (explosives) and introduces reactive groups for further synthesis (dyes, drugs). The reaction is exothermic and must be temperature-controlled to prevent runaway decomposition.",
                "key_concepts": ["nitration", "nitronium ion", "NO₂⁺", "electrophilic substitution", "nitrating mixture", "explosives", "aromatic"],
                "formulas": ["HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻", "C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O (nitrobenzene)", "C₇H₈ + 3HNO₃ → C₇H₅N₃O₆ + 3H₂O (TNT)"],
                "examples": ["Nitrobenzene (oil of mirbane) — precursor to aniline for dyes", "TNT — stable explosive used in military and mining", "Nitroglycerin — explosive and vasodilator (angina medication)"],
                "experiment": "Demonstrate xanthoproteic reaction: add conc. HNO₃ to egg white (protein) or skin — a yellow colour forms (nitration of aromatic amino acids tyrosine/tryptophan). Adding NH₃ turns it orange. This shows HNO₃'s nitrating action on organic matter."
            },
            {
                "topic": "The Ostwald Process — From Ammonia to Nitric Acid",
                "sub_topic": "Industrial Manufacture of HNO₃",
                "detailed_content": "The Ostwald process (1902, Wilhelm Ostwald) is the dominant industrial method for producing nitric acid, replacing the older Chile saltpetre (NaNO₃) method. It has three stages. Stage 1: Catalytic oxidation of ammonia — a mixture of NH₃ and air (1:8 ratio) passes over a platinum-rhodium (Pt/Rh) catalyst gauze at 800–900°C and 1–10 atm: 4NH₃ + 5O₂ → 4NO + 6H₂O (ΔH = −905 kJ, highly exothermic, 95-98% yield). The heat maintains the reaction temperature. Stage 2: Oxidation of NO — the NO is cooled and mixed with more air: 2NO + O₂ → 2NO₂ (brown gas, exothermic). Stage 3: Absorption — NO₂ is absorbed in water in an absorption tower: 3NO₂ + H₂O → 2HNO₃ + NO. The NO produced is recycled back to Stage 2. The resulting acid is ~50-60% HNO₃. It is concentrated to 68% (azeotrope) by distillation with H₂SO₄ or Mg(NO₃)₂, or to 98% (fuming) for special uses. The process is efficient, continuous, and produces ~98% of the world's HNO₃, essential for fertilisers (ammonium nitrate) and explosives.",
                "key_concepts": ["Ostwald process", "catalytic oxidation", "Pt/Rh catalyst", "NO", "NO₂", "absorption tower", "recycling"],
                "formulas": ["4NH₃ + 5O₂ → 4NO + 6H₂O (800°C, Pt/Rh)", "2NO + O₂ → 2NO₂", "3NO₂ + H₂O → 2HNO₃ + NO (NO recycled)"],
                "examples": ["~98% of global HNO₃ is made by the Ostwald process", "The Pt/Rh gauze catalyst lasts ~6-12 months before replacement", "The process produces ~60% acid, concentrated to 68% or 98%"],
                "experiment": "Demonstrate the first step: pass NH₃ and air over a heated Pt wire. The wire glows red-hot (exothermic), and brown NO₂ fumes form when the NO contacts air. This models the industrial catalytic oxidation (Pt/Rh gauze at 800°C)."
            }
        ]
    },
    {
        "id": 11,
        "title": "Study of Compounds — Sulphuric Acid",
        "definitions": {
            "Sulphuric acid (H₂SO₄)": "A colourless, oily, dense, strong dibasic acid. Concentrated H₂SO₄ is ~98%, highly corrosive, and a powerful dehydrating and oxidising agent.",
            "Oil of vitriol": "An old name for concentrated sulphuric acid.",
            "Dibasic acid": "An acid that yields two H⁺ ions per molecule (H₂SO₄ → 2H⁺ + SO₄²⁻).",
            "Contact process": "The industrial method for manufacturing sulphuric acid by catalytic oxidation of SO₂ to SO₃.",
            "Dehydrating agent": "A substance that removes water (as H₂O) from other substances; conc. H₂SO₄ is a strong one.",
            "Non-volatile acid": "An acid with a high boiling point (H₂SO₄ b.p. 337°C); used to prepare volatile acids from their salts.",
            "Passivity": "The unreactive state of a metal (Fe, Al) due to a protective oxide layer formed by conc. H₂SO₄.",
            "Charring": "The blackening of organic matter (sugar, wood, cloth) by conc. H₂SO₄ due to dehydration (removal of H and O as water, leaving carbon).",
            "V₂O₅": "Vanadium(V) oxide, the catalyst used in the Contact process.",
            "Oleum (fuming H₂SO₄)": "A solution of SO₃ in concentrated H₂SO₄ (H₂S₂O₇); an intermediate in the Contact process."
        },
        "key_concepts": {
            "preparation_industrial_contact": "Contact process: (1) S + O₂ → SO₂ (or roast sulphide ores: 4FeS₂ + 11O₂ → 2Fe₂O₃ + 8SO₂), (2) 2SO₂ + O₂ ⇌ 2SO₃ (V₂O₅ catalyst, 450°C, 1-2 atm), (3) SO₃ + H₂SO₄ → H₂S₂O₇ (oleum), (4) H₂S₂O₇ + H₂O → 2H₂SO₄. SO₃ is NOT absorbed directly in water (too exothermic, forms mist).",
            "acidic_properties": "H₂SO₄ is a strong dibasic acid — ionises in two steps: H₂SO₄ → H⁺ + HSO₄⁻; HSO₄⁻ ⇌ H⁺ + SO₄²⁻. Reacts with bases (→ sulphate/bisulphate + water), carbonates (→ sulphate + CO₂ + H₂O), and active metals (dilute → sulphate + H₂).",
            "dilute_vs_conc": "Dilute H₂SO₄ shows typical acid properties (releases H₂ with active metals: Zn + H₂SO₄ → ZnSO₄ + H₂). Concentrated H₂SO₄ acts as an oxidising and dehydrating agent (does NOT release H₂ with metals; produces SO₂).",
            "dehydrating_property": "Conc. H₂SO₄ has a strong affinity for water. It removes H and O from organic compounds in the ratio 2:1 (as H₂O), leaving carbon (charring). Examples: sugar (C₁₂H₂₂O₁₁ → 12C + 11H₂O), wood, cloth, skin. It also dehydrates hydrates (CuSO₄·5H₂O → CuSO₄ + 5H₂O, blue to white).",
            "oxidising_property": "Conc. H₂SO₄ is a strong oxidising agent when hot. It oxidises non-metals (C → CO₂, S → SO₂) and metals (Cu → CuSO₄ + SO₂ + H₂O). The S in +6 state is reduced to SO₂ (+4). Dilute H₂SO₄ does not show this oxidising property.",
            "non_volatile_acid": "H₂SO₄ (b.p. 337°C) is non-volatile, so it displaces volatile acids (HCl, HNO₃) from their salts: NaCl + H₂SO₄ → NaHSO₄ + HCl; NaNO₃ + H₂SO₄ → NaHSO₄ + HNO₃. This is how HCl and HNO₃ are prepared in the lab.",
            "dibasic_nature": "Being dibasic, H₂SO₄ forms two types of salts: normal sulphates (Na₂SO₄) and acid sulphates/bisulphates (NaHSO₄), depending on the amount of base. H₂SO₄ + NaOH → NaHSO₄ + H₂O (1:1); H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O (1:2).",
            "passivity": "Cold, conc. H₂SO₄ renders Fe and Al passive (unreactive) by forming a protective oxide layer. Iron vessels can store conc. H₂SO₄.",
            "safety": "Always add acid to water (never water to acid) when diluting — the process is highly exothermic and can cause splattering/bursting. Conc. H₂SO₄ causes severe burns (dehydration of skin).",
            "uses": "Largest industrial chemical ('king of chemicals'). Used in: fertilisers (superphosphate, ammonium sulphate), petroleum refining, metal processing (pickling), batteries (lead-acid), dyes, drugs, explosives, detergents, synthetic fibres (rayon), and as a dehydrating/drying agent."
        },
        "notable_figures": [
            "Jabir ibn Hayyan (Geber, ~721–815) — first prepared sulphuric acid ('oil of vitriol') by distilling vitriol (copper sulphate)",
            "Johann Rudolph Glauber (1604–1670) — produced H₂SO₄ by burning sulphur with saltpetre",
            "John Roebuck (1718–1794) — developed the lead chamber process (first industrial method)",
            "Peregrine Phillips (1827) — invented the Contact process (catalytic oxidation of SO₂)",
            "Felix Hoffmann / BASF — industrialised the Contact process with V₂O₅ catalyst"
        ],
        "important_events": [
            "8th century — Jabir ibn Hayyan prepared 'oil of vitriol' (H₂SO₄)",
            "1746 — John Roebuck developed the lead chamber process (first large-scale production)",
            "1831 — Peregrine Phillips patented the Contact process",
            "1900s — V₂O₅ replaced Pt as the catalyst (cheaper, less poisoning)"
        ],
        "worked_examples": [
            {"topic": "Contact Process", "question": "Write the key equation for the catalytic step in the Contact process. Name the catalyst and conditions.", "answer": "2SO₂ + O₂ ⇌ 2SO₃. Catalyst: V₂O₅ (vanadium pentoxide). Conditions: 450°C, 1-2 atm. The reaction is exothermic and reversible; moderate temperature balances yield and rate."},
            {"topic": "Dehydrating Property", "question": "What is observed when conc. H₂SO₄ is added to sugar? Explain.", "answer": "Sugar (white crystals) turns into a black, porous column of carbon (charring). Conc. H₂SO₄ dehydrates sugar: C₁₂H₂₂O₁₁ → 12C + 11H₂O. The acid removes H and O as water, leaving carbon."},
            {"topic": "Oxidising Property", "question": "What happens when copper is heated with conc. H₂SO₄? Write the equation.", "answer": "Cu + 2H₂SO₄ (conc.) → CuSO₄ + SO₂ + 2H₂O. Conc. H₂SO₄ oxidises Cu to Cu²⁺ (blue solution), itself reduced to SO₂ (pungent gas). Dilute H₂SO₄ does not react with Cu."},
            {"topic": "Non-volatile Acid", "question": "How is HCl prepared using H₂SO₄? Why is H₂SO₄ used?", "answer": "NaCl + H₂SO₄ (conc.) → NaHSO₄ + HCl. H₂SO₄ is used because it is non-volatile (high b.p.) and displaces the volatile HCl from its salt."},
            {"topic": "Dibasic Nature", "question": "How does H₂SO₄ form two types of salts? Give examples.", "answer": "Being dibasic (2 H⁺), H₂SO₄ forms: (1) acid sulphates (bisulphates) with 1 equivalent of base: H₂SO₄ + NaOH → NaHSO₄ + H₂O. (2) normal sulphates with 2 equivalents: H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O."}
        ],
        "exercises": [
            {"question": "Describe the Contact process for manufacturing H₂SO₄. Write the key equations.", "answer": "1. S + O₂ → SO₂. 2. 2SO₂ + O₂ ⇌ 2SO₃ (V₂O₅, 450°C, 1-2 atm). 3. SO₃ + H₂SO₄ → H₂S₂O₇ (oleum). 4. H₂S₂O₇ + H₂O → 2H₂SO₄. SO₃ is absorbed in H₂SO₄ (not water) to avoid mist."},
            {"question": "Why is SO₃ not absorbed directly in water in the Contact process?", "answer": "SO₃ + H₂O → H₂SO₄ is highly exothermic and produces a fine mist of H₂SO₄ that is hard to condense. Instead, SO₃ is absorbed in conc. H₂SO₄ to form oleum (H₂S₂O₇), which is then diluted with water."},
            {"question": "What is observed when conc. H₂SO₄ is added to sugar (C₁₂H₂₂O₁₁)? Explain.", "answer": "Sugar turns into a black, porous column of carbon (charring). Conc. H₂SO₄ dehydrates sugar: C₁₂H₂₂O₁₁ → 12C + 11H₂O. The acid removes water, leaving carbon."},
            {"question": "Write the equation for the action of (a) dilute (b) conc. H₂SO₄ on copper.", "answer": "(a) No reaction (Cu is below H in reactivity series). (b) Cu + 2H₂SO₄ (conc.) → CuSO₄ + SO₂ + 2H₂O (conc. H₂SO₄ acts as oxidising agent)."},
            {"question": "How does H₂SO₄ act as a non-volatile acid? Give an example.", "answer": "H₂SO₄ (b.p. 337°C) displaces volatile acids from their salts: NaCl + H₂SO₄ → NaHSO₄ + HCl; NaNO₃ + H₂SO₄ → NaHSO₄ + HNO₃. Used to prepare HCl and HNO₃ in the lab."},
            {"question": "Explain the dibasic nature of H₂SO₄ with equations.", "answer": "H₂SO₄ has 2 replaceable H⁺. With 1 eq base: H₂SO₄ + NaOH → NaHSO₄ + H₂O (acid sulphate). With 2 eq base: H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O (normal sulphate)."},
            {"question": "Why must acid be added to water, not water to acid, when diluting H₂SO₄?", "answer": "Dilution of H₂SO₄ is highly exothermic. Adding water to acid causes localised boiling and splattering (dangerous). Adding acid to water allows heat to dissipate safely."},
            {"question": "What is oleum? How is it formed and used?", "answer": "Oleum (fuming H₂SO₄, H₂S₂O₇) is SO₃ dissolved in conc. H₂SO₄. Formed: SO₃ + H₂SO₄ → H₂S₂O₇. It is an intermediate in the Contact process; diluted with water to make H₂SO₄."},
            {"question": "State three uses of sulphuric acid.", "answer": "1. Manufacturing fertilisers (superphosphate, ammonium sulphate). 2. Petroleum refining and metal processing (pickling). 3. Lead-acid batteries, dyes, drugs, explosives, detergents. (Known as 'king of chemicals'.) "},
            {"question": "How does conc. H₂SO₄ turn blue vitriol (CuSO₄·5H₂O) white?", "answer": "Conc. H₂SO₄ dehydrates blue vitriol, removing the water of crystallisation: CuSO₄·5H₂O (blue) → CuSO₄ (white) + 5H₂O. This demonstrates its dehydrating property."}
        ],
        "key_facts": [
            "H₂SO₄ is called the 'king of chemicals' — it has the largest industrial production of any chemical.",
            "Concentrated H₂SO₄ is ~98% and has a density of 1.84 g/cm³ (denser than water).",
            "The boiling point of H₂SO₄ is 337°C (non-volatile).",
            "H₂SO₄ is dibasic — forms sulphates and bisulphates.",
            "The Contact process uses V₂O₅ catalyst (Pt was used earlier but is expensive and easily poisoned).",
            "Conc. H₂SO₄ causes severe burns by dehydrating skin (charring).",
            "Lead-acid car batteries contain ~30-50% H₂SO₄.",
            "Global production of H₂SO₄ exceeds 200 million tonnes per year."
        ],
        "enriched_topics": [
            {
                "topic": "The Contact Process — Industrial Manufacture of H₂SO₄",
                "sub_topic": "The World's Most Important Chemical Process",
                "detailed_content": "The Contact process is the modern industrial method for producing sulphuric acid, replacing the older lead chamber process. It has four main stages. Stage 1: Production of SO₂ — by burning sulphur (S + O₂ → SO₂) or roasting sulphide ores (4FeS₂ + 11O₂ → 2Fe₂O₃ + 8SO₂). The SO₂ is purified (dust, arsenic compounds removed — they poison the catalyst). Stage 2: Catalytic oxidation — 2SO₂ + O₂ ⇌ 2SO₃ (ΔH = −197 kJ/mol). Conditions: V₂O₅ catalyst (with K₂O/CaO promoters), 400–450°C, 1–2 atm. This is a reversible, exothermic reaction. Low temperature favours yield (Le Chatelier), but 450°C is a compromise for a reasonable rate. V₂O₅ is preferred over Pt (cheaper, less susceptible to poisoning). Stage 3: Absorption — SO₃ is absorbed in conc. H₂SO₄ (not water) to form oleum: SO₃ + H₂SO₄ → H₂S₂O₇. This avoids the mist problem (SO₃ + H₂O is too exothermic, forming an acid mist). Stage 4: Dilution — oleum is diluted with water: H₂S₂O₇ + H₂O → 2H₂SO₄, giving ~98% acid. The process achieves ~99.5% conversion and is highly efficient. H₂SO₄ production is a key indicator of a nation's industrial strength.",
                "key_concepts": ["Contact process", "V₂O₅ catalyst", "SO₂", "SO₃", "oleum", "reversible reaction", "Le Chatelier", "acid mist"],
                "formulas": ["2SO₂ + O₂ ⇌ 2SO₃ (V₂O₅, 450°C)", "SO₃ + H₂SO₄ → H₂S₂O₇ (oleum)", "H₂S₂O₇ + H₂O → 2H₂SO₄"],
                "examples": ["~99.5% conversion efficiency in modern plants", "V₂O₅ catalyst lasts years but must be protected from arsenic poisoning", "Double Contact Double Absorption (DCDA) achieves 99.8% conversion"],
                "experiment": "Demonstrate the catalytic oxidation concept: pass a mixture of SO₂ and O₂ over heated V₂O₅ (small-scale is hazardous; instead, show the reversible nature using NO₂/N₂O₄ equilibrium and temperature changes to illustrate Le Chatelier's principle in the SO₂→SO₃ step)."
            },
            {
                "topic": "Dehydrating vs Drying Agent",
                "sub_topic": "How Conc. H₂SO₄ Removes Water",
                "detailed_content": "Conc. H₂SO₄ has two related but distinct water-removing properties. (1) As a drying (desiccating) agent: it absorbs free water (moisture) from gases and liquids without chemical change to the substance. It dries acidic and neutral gases (H₂, O₂, CO₂, SO₂, HCl, Cl₂) but NOT basic gases (NH₃ — reacts to form (NH₄)₂SO₄) or reducing gases (H₂S, HBr, HI — oxidised). (2) As a dehydrating agent: it removes water chemically from compounds by extracting H and O atoms in the 2:1 ratio (as H₂O). This causes charring of organic matter: sugar (C₁₂H₂₂O₁₁ → 12C + 11H₂O), wood, cloth, paper, skin. It also dehydrates hydrates (CuSO₄·5H₂O → CuSO₄ + 5H₂O, blue to white) and converts formic acid to CO (HCOOH → CO + H₂O) and oxalic acid to CO + CO₂ + H₂O. The dehydrating power arises from H₂SO₄'s strong affinity for water and its ability to form stable hydrates (H₂SO₄·H₂O, H₂SO₄·2H₂O, etc.). This property makes it invaluable in the lab for drying gases and in industry for dehydration reactions.",
                "key_concepts": ["drying agent", "dehydrating agent", "charring", "hydrate", "affinity for water", "desiccant", "chemical dehydration"],
                "formulas": ["C₁₂H₂₂O₁₁ → 12C + 11H₂O (sugar charring)", "CuSO₄·5H₂O → CuSO₄ + 5H₂O (blue to white)", "HCOOH → CO + H₂O (formic acid dehydration)"],
                "examples": ["Dries H₂, O₂, CO₂, HCl (acidic/neutral gases)", "Does NOT dry NH₃ (reacts) or H₂S (oxidised)", "Turns sugar into a black carbon 'snake'"],
                "experiment": "Pour conc. H₂SO₄ onto sugar in a beaker. A black, porous column of carbon rises (charring). Repeat with blue vitriol (CuSO₄·5H₂O) — it turns white (dehydration). These demonstrate the dehydrating property. To show drying: pass moist HCl gas through conc. H₂SO₄ — the outgoing gas is dry (does not fume in moist air)."
            },
            {
                "topic": "Sulphuric Acid — The King of Chemicals",
                "sub_topic": "Why H₂SO₄ is the Most Important Industrial Chemical",
                "detailed_content": "Sulphuric acid is called the 'king of chemicals' because of its enormous range of applications and its role as an indicator of industrial development. Global production exceeds 200 million tonnes per year — more than any other chemical. Major uses: (1) Fertilisers (~60% of production) — superphosphate (Ca(H₂PO₄)₂), ammonium sulphate ((NH₄)₂SO₄), and phosphate processing. (2) Chemical manufacturing — dyes, drugs, detergents, synthetic fibres (rayon, nylon), plastics. (3) Petroleum refining — alkylation, purification. (4) Metal processing — pickling (removing oxide scale from steel before galvanising/plating), copper and uranium extraction. (5) Batteries — lead-acid car batteries use ~30-50% H₂SO₄. (6) Explosives — nitration (TNT, nitroglycerin). (7) Water treatment and wastewater processing. (8) As a dehydrating/drying agent in laboratories and industry. The demand for H₂SO₄ is driven by agriculture (fertilisers feed the world) and industry. Its production via the Contact process is a marvel of chemical engineering, achieving ~99.5% efficiency. No other chemical touches so many aspects of modern life.",
                "key_concepts": ["king of chemicals", "fertilisers", "petroleum refining", "metal pickling", "batteries", "explosives", "industrial indicator"],
                "formulas": ["Ca₃(PO₄)₂ + 2H₂SO₄ → Ca(H₂PO₄)₂ + 2CaSO₄ (superphosphate)", "2NH₃ + H₂SO₄ → (NH₄)₂SO₄ (ammonium sulphate)"],
                "examples": ["~60% of H₂SO₄ goes into fertiliser production", "A typical car battery contains ~1 kg of H₂SO₄", "Steel pickling consumes large amounts before galvanising"],
                "experiment": "Demonstrate H₂SO₄'s versatility: (1) Add to sugar — charring (dehydrating). (2) Add to Cu — no reaction with dilute, but conc. + heat gives SO₂ (oxidising). (3) Add to NaCl — HCl fumes (non-volatile acid). (4) Neutralise with NaOH — heat released (acid-base). These show its multiple chemical roles."
            }
        ]
    },
    {
        "id": 12,
        "title": "Organic Chemistry",
        "definitions": {
            "Organic chemistry": "The branch of chemistry that deals with hydrocarbons and their derivatives (compounds of carbon, except CO, CO₂, carbonates, and bicarbonates).",
            "Catenation": "The unique ability of carbon atoms to link with each other to form long chains, branched chains, and rings.",
            "Hydrocarbon": "An organic compound containing only carbon and hydrogen (e.g., methane, ethene, ethyne, benzene).",
            "Saturated hydrocarbon (alkane)": "A hydrocarbon with only single C–C bonds; general formula CₙH₂ₙ₊₂ (e.g., methane, ethane).",
            "Unsaturated hydrocarbon": "A hydrocarbon with one or more C=C (alkene) or C≡C (alkyne) bonds (e.g., ethene, ethyne).",
            "Alkane": "Saturated hydrocarbons (CₙH₂ₙ₊₂); also called paraffins. Examples: methane (CH₄), ethane (C₂H₆).",
            "Alkene": "Unsaturated hydrocarbons with one C=C double bond (CₙH₂ₙ); also called olefins. Examples: ethene (C₂H₄), propene (C₃H₆).",
            "Alkyne": "Unsaturated hydrocarbons with one C≡C triple bond (CₙH₂ₙ₋₂). Examples: ethyne (C₂H₂), propyne (C₃H₄).",
            "Functional group": "An atom or group of atoms that determines the chemical properties of an organic compound (e.g., –OH alcohol, –COOH carboxylic acid).",
            "Homologous series": "A family of organic compounds with the same functional group, similar chemical properties, and a general formula; consecutive members differ by –CH₂– (e.g., alkanes: CH₄, C₂H₆, C₃H₈).",
            "Isomerism": "The phenomenon where compounds have the same molecular formula but different structural formulas (different arrangements of atoms).",
            "IUPAC nomenclature": "The systematic method of naming organic compounds established by the International Union of Pure and Applied Chemistry.",
            "Substitution reaction": "A reaction where an atom (usually H) in a molecule is replaced by another atom/group (characteristic of alkanes).",
            "Addition reaction": "A reaction where atoms add across a double or triple bond (characteristic of alkenes and alkynes).",
            "Combustion": "Burning in oxygen; organic compounds burn to form CO₂ and H₂O (complete) or CO/C (incomplete).",
            "Fermentation": "The breakdown of glucose into ethanol and CO₂ by yeast enzymes (zymase) in the absence of air.",
            "Denatured alcohol": "Ethanol made unfit for drinking by adding poisonous/bad-tasting substances (CuSO₄, pyridine, methanol).",
            "Ester": "A sweet-smelling compound formed by the reaction of a carboxylic acid with an alcohol (esterification).",
            "Soap": "Sodium or potassium salts of long-chain fatty acids (e.g., sodium stearate, C₁₇H₃₅COONa).",
            "Vinegar": "A dilute (5-8%) aqueous solution of acetic acid (ethanoic acid, CH₃COOH)."
        },
        "key_concepts": {
            "why_organic": "Carbon forms 4 covalent bonds (tetravalency) and shows catenation (self-linking), enabling millions of organic compounds. Carbon bonds strongly with H, O, N, S, halogens. This diversity is unique to carbon.",
            "alkanes": "General formula CₙH₂ₙ₊₂. Saturated, single bonds only. First four: methane (CH₄), ethane (C₂H₆), propane (C₃H₈), butane (C₄H₁₀). Relatively unreactive (paraffins); undergo substitution (with halogens in sunlight) and combustion.",
            "alkenes": "General formula CₙH₂ₙ. One C=C double bond. First: ethene (C₂H₄), propene (C₃H₆). Unsaturated; more reactive than alkanes. Undergo addition reactions (with H₂, halogens, HX, H₂O). Decolourise bromine water (test for unsaturation).",
            "alkynes": "General formula CₙH₂ₙ₋₂. One C≡C triple bond. First: ethyne (C₂H₂, acetylene), propyne (C₃H₄). Highly unsaturated; undergo addition reactions. Ethyne burns with a sooty flame; used in welding (oxy-acetylene flame ~3000°C).",
            "homologous_series": "Members have: (1) same functional group, (2) same general formula, (3) similar chemical properties, (4) gradation in physical properties (m.p., b.p. increase with molecular mass), (5) consecutive members differ by –CH₂– (14 u). Examples: alkanes, alkenes, alcohols, carboxylic acids.",
            "isomerism": "Compounds with the same molecular formula but different structural arrangements. Examples: C₄H₁₀ has 2 isomers (n-butane, isobutane); C₅H₁₂ has 3 isomers; C₂H₆O has 2 (ethanol CH₃CH₂OH, dimethyl ether CH₃OCH₃). Isomers have different physical and chemical properties.",
            "substitution_vs_addition": "Alkanes (saturated) undergo substitution: CH₄ + Cl₂ → CH₃Cl + HCl (in sunlight). Alkenes/alkynes (unsaturated) undergo addition: C₂H₄ + Br₂ → C₂H₄Br₂ (bromine water decolourised). This distinguishes saturated from unsaturated hydrocarbons.",
            "functional_groups": "Key groups: –OH (alcohol, -ol), –CHO (aldehyde, -al), –CO– (ketone, -one), –COOH (carboxylic acid, -oic acid), –NH₂ (amine, -amine), –X (halo, fluoro/chloro/bromo/iodo). The functional group determines reactivity.",
            "ethanol": "C₂H₅OH. Prepared by fermentation of sugars (C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂) or hydration of ethene. Colourless liquid, b.p. 78°C, miscible with water. Used as solvent, fuel, in beverages, and to make ethanoic acid. Denatured for industrial use.",
            "ethanoic_acid": "CH₃COOH (acetic acid). Prepared by oxidation of ethanol (with alkaline KMnO₄ or acidified K₂Cr₂O₇). Colourless liquid, b.p. 118°C, sour taste, pungent smell. Glacial acetic acid is pure (freezes at 17°C). Vinegar is 5-8% solution. Reacts with bases (→ acetate + water), carbonates (→ acetate + CO₂ + H₂O), and alcohols (→ ester + water).",
            "esterification": "Ethanoic acid + ethanol (conc. H₂SO₄ catalyst) → ethyl ethanoate (ester) + water: CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O. Esters have sweet, fruity smells; used in perfumes and flavourings. The reaction is reversible (hydrolysis is the reverse).",
            "soap_and_detergents": "Soap = sodium/potassium salts of fatty acids (e.g., sodium stearate C₁₇H₃₅COONa). Made by saponification (boiling fat/oil with NaOH). Cleans by forming micelles: the hydrophobic tail attaches to grease, the hydrophilic head faces water; agitation removes grease. Soap fails in hard water (forms scum with Ca²⁺/Mg²⁺). Detergents (sodium alkyl sulphates) work in hard water and are better cleaners.",
            "combustion": "Organic compounds burn in oxygen: complete combustion → CO₂ + H₂O + heat (clean blue flame for saturated); incomplete → CO or C (sooty flame for unsaturated/aromatic). Methane: CH₄ + 2O₂ → CO₂ + 2H₂O. Ethene: C₂H₄ + 3O₂ → 2CO₂ + 2H₂O. Used as fuels (natural gas, LPG, petrol).",
            "addition_of_hydrogen": "Hydrogenation: adding H₂ to unsaturated hydrocarbons (alkene/alkyne → alkane) using Ni/Pt/Pd catalyst. Example: C₂H₄ + H₂ → C₂H₆ (ethene → ethane). Used to convert vegetable oils (unsaturated) to vanaspati ghee (saturated fat).",
            "oxidation_of_ethanol": "Ethanol is oxidised to ethanoic acid by oxidising agents (alkaline KMnO₄, acidified K₂Cr₂O₇): C₂H₅OH + 2[O] → CH₃COOH + H₂O. This is how vinegar is made industrially (acetobacter bacteria also do this slowly)."
        },
        "notable_figures": [
            "Friedrich Wöhler (1800–1882) — synthesised urea (an organic compound) from ammonium cyanate (1828), disproving 'vital force' theory",
            "Archibald Couper (1831–1892) and August Kekulé (1829–1896) — proposed the tetravalency of carbon and catenation (1858)",
            "August Kekulé (1829–1896) — proposed the ring structure of benzene (1865, dream of a snake biting its tail)",
            "Emil Fischer (1852–1919) — pioneer of organic chemistry; worked on sugars and purines (Nobel Prize 1902)",
            "Adolf von Baeyer (1835–1917) — worked on organic dyes and indigo (Nobel Prize 1905)"
        ],
        "important_events": [
            "1828 — Wöhler synthesised urea from inorganic ammonium cyanate, founding modern organic chemistry",
            "1858 — Couper and Kekulé established carbon's tetravalency and catenation",
            "1865 — Kekulé proposed the ring structure of benzene",
            "1856 — William Perkin synthesised the first aniline dye (mauveine), launching the synthetic dye industry"
        ],
        "worked_examples": [
            {"topic": "IUPAC Naming", "question": "Give the IUPAC name of C₃H₈ and C₂H₄.", "answer": "C₃H₈ is propane (alkane, 3 carbons). C₂H₄ is ethene (alkene, 2 carbons, double bond)."},
            {"topic": "Homologous Series", "question": "What is a homologous series? Give two characteristics.", "answer": "A family of compounds with the same functional group and general formula, differing by –CH₂–. Characteristics: (1) similar chemical properties, (2) gradation in physical properties (b.p. increases with mass)."},
            {"topic": "Isomerism", "question": "Draw two isomers of C₄H₁₀ and name them.", "answer": "n-Butane: CH₃–CH₂–CH₂–CH₃ (straight chain). Isobutane (2-methylpropane): CH₃–CH(CH₃)–CH₃ (branched). Both have formula C₄H₁₀ but different structures."},
            {"topic": "Substitution vs Addition", "question": "How do you distinguish between an alkane and an alkene chemically?", "answer": "Add bromine water (orange-brown). Alkene (unsaturated) decolourises it: C₂H₄ + Br₂ → C₂H₄Br₂ (colourless). Alkane (saturated) does not decolourise bromine water (unless in sunlight, where substitution occurs slowly)."},
            {"topic": "Esterification", "question": "Write the equation for esterification. What is observed?", "answer": "CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (conc. H₂SO₄ catalyst). A sweet, fruity smell of ethyl ethanoate (ester) is observed. The reaction is reversible."}
        ],
        "exercises": [
            {"question": "What is organic chemistry? Why are there so many organic compounds?", "answer": "Organic chemistry studies hydrocarbons and their derivatives. The large number is due to carbon's tetravalency (4 bonds) and catenation (self-linking into chains, branches, rings)."},
            {"question": "Define catenation. Why is it unique to carbon?", "answer": "Catenation is the ability of carbon atoms to link with each other to form long chains, branches, and rings. It is unique to carbon because C–C bonds are very strong and stable, and carbon is tetravalent."},
            {"question": "Give the general formulas of alkanes, alkenes, and alkynes. Name the first member of each.", "answer": "Alkane: CₙH₂ₙ₊₂ (methane CH₄). Alkene: CₙH₂ₙ (ethene C₂H₄). Alkyne: CₙH₂ₙ₋₂ (ethyne C₂H₂)."},
            {"question": "What is a homologous series? State two characteristics.", "answer": "A family of compounds with the same functional group, general formula, and similar chemical properties, differing by –CH₂–. Characteristics: similar chemical properties; gradation in physical properties."},
            {"question": "What is isomerism? Draw an isomer of n-butane.", "answer": "Isomerism: same molecular formula, different structural formula. Isomer of n-butane (CH₃CH₂CH₂CH₃) is isobutane/2-methylpropane (CH₃CH(CH₃)CH₃)."},
            {"question": "How do you distinguish between ethane and ethene? Write the equation.", "answer": "Add bromine water. Ethene (unsaturated) decolourises it: C₂H₄ + Br₂ → C₂H₄Br₂ (colourless). Ethane (saturated) does not decolourise bromine water."},
            {"question": "What is a substitution reaction? Give an example with an alkane.", "answer": "A reaction where an atom (H) is replaced by another atom/group. Example: CH₄ + Cl₂ → CH₃Cl + HCl (in sunlight, methane → chloromethane)."},
            {"question": "Write the equation for the fermentation of glucose. Name the enzyme.", "answer": "C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂ (zymase enzyme in yeast, absence of air). Glucose → ethanol + carbon dioxide."},
            {"question": "What is esterification? Write the equation and state one use of esters.", "answer": "Esterification: acid + alcohol → ester + water (conc. H₂SO₄ catalyst). CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O. Esters are used in perfumes and flavourings (sweet fruity smell)."},
            {"question": "How is soap made? Why does soap fail in hard water?", "answer": "Soap is made by saponification: boiling fat/oil with NaOH (→ glycerol + sodium salts of fatty acids). Soap fails in hard water because Ca²⁺/Mg²⁺ ions form insoluble scum (calcium stearate) instead of lather."}
        ],
        "key_facts": [
            "Carbon forms ~10 million known organic compounds — more than all other elements combined.",
            "Friedrich Wöhler's synthesis of urea (1828) disproved the 'vital force' theory (that organic compounds could only come from living organisms).",
            "Methane is the main component of natural gas (~80-95%).",
            "Ethyne (acetylene) burns with a temperature of ~3000°C in oxygen — used in welding.",
            "Glacial acetic acid is pure ethanoic acid (freezes at 17°C, forming 'glaciers' of ice-like crystals).",
            "Denatured alcohol is ethanol made undrinkable by adding methanol (poisonous) and pyridine (bad taste).",
            "Vinegar is 5-8% acetic acid; glacial acetic acid is 99-100%.",
            "Saponification literally means 'soap-making' (Latin: sapo = soap)."
        ],
        "enriched_topics": [
            {
                "topic": "Carbon — The Element of Life",
                "sub_topic": "Why Carbon Forms So Many Compounds",
                "detailed_content": "Carbon is the backbone of organic chemistry and life itself. Two properties make carbon unique: (1) Tetravalency — carbon has 4 valence electrons and forms 4 strong covalent bonds with other atoms (C, H, O, N, S, halogens). This allows vast structural diversity. (2) Catenation — carbon atoms link to each other strongly (C–C bond energy 347 kJ/mol) to form long chains, branched chains, and rings (cyclic compounds). No other element catenates as extensively (silicon does, but Si–Si bonds are weaker). Carbon also forms stable multiple bonds (C=C, C≡C, C=O, C≡N). Combined with isomerism (same formula, different structure), these properties give rise to millions of organic compounds. Carbon's small size allows effective orbital overlap, forming strong, stable bonds. This is why life is carbon-based: proteins, DNA, carbohydrates, and lipids are all carbon compounds. The study of carbon compounds (organic chemistry) is central to biochemistry, medicine, materials, and energy.",
                "key_concepts": ["tetravalency", "catenation", "covalent bonding", "isomerism", "multiple bonds", "organic compounds", "life chemistry"],
                "formulas": ["C–C bond energy = 347 kJ/mol (strong, stable)", "General alkane: CₙH₂ₙ₊₂"],
                "examples": ["Diamond and graphite are allotropes of carbon (inorganic but show catenation)", "DNA, proteins, and sugars are all carbon-based", "Plastics, fuels, and medicines are organic compounds"],
                "experiment": "Demonstrate catenation concept: build molecular models of methane (CH₄), ethane (C₂H₆), propane (C₃H₈), and butane (C₄H₁₀) using ball-and-stick models. Show how carbon atoms link in chains. Draw structural isomers of butane (n-butane and isobutane) to illustrate isomerism."
            },
            {
                "topic": "Alkenes and Addition Reactions",
                "sub_topic": "The Reactivity of the C=C Double Bond",
                "detailed_content": "Alkenes (CₙH₂ₙ) contain a carbon-carbon double bond (C=C), consisting of one strong sigma (σ) bond and one weaker pi (π) bond. The π bond is more reactive and breaks easily, allowing addition reactions. In an addition reaction, atoms add across the double bond, converting it to a single bond. Key addition reactions: (1) Hydrogenation: C₂H₄ + H₂ → C₂H₆ (Ni/Pt/Pd catalyst) — converts alkenes to alkanes; used to make vanaspati ghee from vegetable oils. (2) Halogenation: C₂H₄ + Br₂ → C₂H₄Br₂ (1,2-dibromoethane) — decolourises bromine water (test for unsaturation). (3) Hydrohalogenation: C₂H₄ + HBr → C₂H₅Br (bromoethane). (4) Hydration: C₂H₄ + H₂O → C₂H₅OH (ethanol, with H₃PO₄ catalyst) — industrial method for ethanol. Alkenes also undergo polymerisation (many ethene → polyethene/plastic). The reactivity of the π bond makes alkenes far more reactive than alkanes, and the bromine water test is a simple way to distinguish saturated (alkanes) from unsaturated (alkenes/alkynes) hydrocarbons.",
                "key_concepts": ["C=C double bond", "sigma and pi bonds", "addition reaction", "hydrogenation", "halogenation", "hydration", "polymerisation", "unsaturation test"],
                "formulas": ["C₂H₄ + Br₂ → C₂H₄Br₂ (decolourises bromine water)", "C₂H₄ + H₂ → C₂H₆ (Ni catalyst)", "n C₂H₄ → (–CH₂–CH₂–)ₙ (polyethene)"],
                "examples": ["Bromine water test: alkene decolourises, alkane does not", "Hydrogenation of vegetable oil → vanaspati ghee (saturated fat)", "Polymerisation of ethene → polythene (plastic bags)"],
                "experiment": "Bubble ethene gas (or add a few drops of liquid alkene like cyclohexene) into bromine water (orange-brown). The colour disappears rapidly (addition: C=C + Br₂ → dibromo compound). Repeat with an alkane (hexane) — no decolourisation. This distinguishes saturated from unsaturated hydrocarbons."
            },
            {
                "topic": "Ethanol and Ethanoic Acid — From Fermentation to Vinegar",
                "sub_topic": "The Chemistry of Alcohols and Carboxylic Acids",
                "detailed_content": "Ethanol (C₂H₅OH) and ethanoic acid (CH₃COOH) are two of the most important organic compounds. Ethanol is prepared by fermentation: yeast enzymes (zymase) break down glucose (from sugarcane, grapes, grains) into ethanol and CO₂: C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂ (anaerobic). The mixture is distilled to concentrate ethanol. Ethanol is a colourless liquid (b.p. 78°C), miscible with water, used as a solvent, fuel (gasohol), in beverages, and as a feedstock for ethanoic acid. Ethanoic acid (acetic acid) is made by oxidising ethanol with alkaline KMnO₄ or acidified K₂Cr₂O₇: C₂H₅OH + 2[O] → CH₃COOH + H₂O. It is a weak acid (partially ionises), with a sour taste and pungent smell. Pure ethanoic acid (glacial, freezes at 17°C) is used in the lab; vinegar is a 5-8% solution. Ethanoic acid reacts with bases (→ acetate + water), carbonates (→ acetate + CO₂ + H₂O, effervescence), and alcohols (→ ester + water, esterification). Esterification: CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (conc. H₂SO₄ catalyst) — produces ethyl ethanoate, a sweet-smelling ester used in perfumes and flavourings. This acid-alcohol-ester cycle is fundamental to organic synthesis and biochemistry (fats are esters of glycerol and fatty acids).",
                "key_concepts": ["fermentation", "oxidation of alcohol", "carboxylic acid", "esterification", "glacial acetic acid", "vinegar", "reversible reaction"],
                "formulas": ["C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂ (fermentation)", "C₂H₅OH + 2[O] → CH₃COOH + H₂O (oxidation)", "CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (esterification)"],
                "examples": ["Wine and beer are made by fermenting grapes/grains", "Vinegar is 5-8% acetic acid (from oxidised wine)", "Ethyl ethanoate smells like pear drops/glue"],
                "experiment": "Fermentation: add yeast to sugar solution in a flask with a delivery tube into lime water. Bubbles of CO₂ evolve (lime water turns milky), and ethanol forms (smell). Oxidation: add acidified K₂Cr₂O₇ (orange) to ethanol and warm — colour changes to green (Cr³⁺), and ethanoic acid forms (sour smell). Esterification: mix ethanoic acid + ethanol + conc. H₂SO₄, warm gently — sweet fruity smell of ethyl ethanoate."
            }
        ]
    }
]

# Build complete JSON
data = {
    "metadata": {
        "board": "ICSE",
        "class": 10,
        "subject": "Chemistry",
        "textbook": "Concise Chemistry - Selina Publishers",
        "academic_year": "2026-27",
        "data_type": "complete",
        "total_chapters": len(CHAPTERS),
        "description": "ICSE Class 10 Chemistry complete dataset with definitions, key concepts, notable figures, important events, worked examples, exercises, key facts, and enriched topics for all chapters.",
        "enriched_topics_added": sum(len(c.get("enriched_topics", [])) for c in CHAPTERS),
        "enrichment_date": "2026-12-04"
    },
    "chapters": CHAPTERS
}

# Write complete JSON
with open(OUT / "icse_class10_chemistry_complete.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Write RAG CSV (granular rows)
rag_rows = []
for ch in CHAPTERS:
    for term, definition in ch.get("definitions", {}).items():
        rag_rows.append({
            "chapter": ch["title"],
            "topic": term,
            "sub_topic": "Definition",
            "detailed_content": definition,
            "key_concepts": "",
            "formulas": "",
            "examples": "",
            "experiment": ""
        })
    for key, val in ch.get("key_concepts", {}).items():
        rag_rows.append({
            "chapter": ch["title"],
            "topic": key.replace("_", " ").title(),
            "sub_topic": "Key Concept",
            "detailed_content": val,
            "key_concepts": "",
            "formulas": "",
            "examples": "",
            "experiment": ""
        })
    for ex in ch.get("worked_examples", []):
        rag_rows.append({
            "chapter": ch["title"],
            "topic": ex.get("topic", ""),
            "sub_topic": "Worked Example",
            "detailed_content": f"Q: {ex.get('question', '')}\nA: {ex.get('answer', '')}",
            "key_concepts": "",
            "formulas": "",
            "examples": "",
            "experiment": ""
        })
    for ex in ch.get("exercises", []):
        rag_rows.append({
            "chapter": ch["title"],
            "topic": "Exercise",
            "sub_topic": "Practice Question",
            "detailed_content": f"Q: {ex.get('question', '')}\nA: {ex.get('answer', '')}",
            "key_concepts": "",
            "formulas": "",
            "examples": "",
            "experiment": ""
        })
    for fact in ch.get("key_facts", []):
        rag_rows.append({
            "chapter": ch["title"],
            "topic": "Key Fact",
            "sub_topic": "Fact",
            "detailed_content": fact,
            "key_concepts": "",
            "formulas": "",
            "examples": "",
            "experiment": ""
        })

with open(OUT / "icse_class10_chemistry_rag.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(rag_rows)

# Write enriched RAG CSV
enriched_rows = []
for ch in CHAPTERS:
    for et in ch.get("enriched_topics", []):
        enriched_rows.append({
            "chapter": ch["title"],
            "topic": et.get("topic", ""),
            "sub_topic": et.get("sub_topic", ""),
            "detailed_content": et.get("detailed_content", ""),
            "key_concepts": "; ".join(et.get("key_concepts", [])),
            "formulas": "; ".join(et.get("formulas", [])),
            "examples": "; ".join(et.get("examples", [])),
            "experiment": et.get("experiment", "")
        })

with open(OUT / "icse_class10_chemistry_enriched_rag.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

print(f"Generated {len(CHAPTERS)} chapters")
print(f"Complete JSON: {OUT / 'icse_class10_chemistry_complete.json'}")
print(f"RAG CSV rows: {len(rag_rows)}")
print(f"Enriched RAG CSV rows: {len(enriched_rows)}")
