#!/usr/bin/env python3
"""
Build ICSE Class 8 Biology dataset in the same format as Class 6/7.
Generates:
  - class8/biology/icse_class8_biology_complete.json
  - class8/biology/icse_class8_biology_rag.csv
  - class8/biology/icse_class8_biology_enriched_rag.csv

ICSE Class 8 Biology (Concise Biology - Selina) Chapters:
1. Transportation in Plants
2. Reproduction in Plants
3. Reproduction in Humans
4. Ecosystems
5. Endocrine System and Adolescence
6. The Circulatory System
7. Nervous System
8. Diseases and First Aid
9. Food Production
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets-main/class8/biology")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "Transportation in Plants",
        "definitions": {
            "Transportation": "The process by which plants move water, minerals, and food from one part to another.",
            "Absorption": "The uptake of water and dissolved minerals from the soil by the roots.",
            "Osmosis": "The movement of water molecules from a region of higher water concentration to a region of lower water concentration through a semi-permeable membrane.",
            "Diffusion": "The movement of molecules from a region of higher concentration to a region of lower concentration until equilibrium is reached.",
            "Turgor pressure": "The pressure exerted by the cell contents against the cell wall in a turgid cell due to water uptake.",
            "Plasmolysis": "The shrinkage of the cytoplasm away from the cell wall when a plant cell loses water in a hypertonic solution.",
            "Imbibition": "The absorption of water by solid particles (like dry seeds) causing them to swell.",
            "Ascent of sap": "The upward movement of water and dissolved minerals from roots to leaves through the xylem.",
            "Transpiration": "The loss of water vapour from the aerial parts (mainly leaves) of a plant through stomata.",
            "Translocation": "The transport of food (sugars) from leaves to other parts of the plant through phloem.",
            "Xylem": "Vascular tissue that conducts water and minerals upward from roots to shoots.",
            "Phloem": "Vascular tissue that conducts food (sugars) from leaves to other parts of the plant.",
            "Stomata": "Tiny pores on the leaf surface (mainly lower epidermis) that allow gas exchange and transpiration.",
            "Root pressure": "The positive pressure developed in the roots that pushes water up the xylem.",
            "Guttation": "The exudation of water droplets from the edges of leaves through hydathodes."
        },
        "key_concepts": {
            "water_absorption": "Root hairs absorb water from soil by osmosis. Soil water is dilute (hypotonic) compared to cell sap (hypertonic), so water moves into root hairs.",
            "path_of_water": "Soil → root hair → cortical cells → endodermis → xylem (roots) → xylem (stem) → xylem (leaves) → stomata → atmosphere.",
            "ascent_of_sap_forces": "Three main forces: (1) Root pressure (push), (2) Capillarity (narrow xylem vessels), (3) Transpiration pull (suction due to water loss from leaves).",
            "transpiration_types": "Stomatal (90% of loss, through stomata), Lenticular (through lenticels on stems), Cuticular (through cuticle).",
            "factors_affecting_transpiration": "Increases with: high temperature, low humidity, wind, bright light (stomata open). Decreases with: high humidity, still air, darkness.",
            "phloem_transport": "Food (sucrose) is loaded into phloem sieve tubes from source (leaves) and unloaded at sink (roots, fruits, growing tips). Requires energy (ATP).",
            "turgor_importance": "Turgor pressure keeps herbaceous plants upright, opens stomata, and drives cell enlargement during growth.",
            "wilting": "When water loss (transpiration) exceeds water absorption, turgor pressure drops and leaves wilt.",
            "guttation_vs_transpiration": "Guttation = liquid water droplets (early morning, high humidity). Transpiration = water vapour (daytime, dry air).",
            "experimental_evidence": "Dye experiment: place a plant stem in coloured water; the xylem turns coloured, showing water path."
        },
        "notable_figures": [
            "Stephen Hales (1677-1761) — measured transpiration and root pressure in plants",
            "Otto Renner (1882-1959) — studied water relations and transpiration in plants",
            "Manuel Molisch (1856-1937) — contributed to plant physiology and osmosis studies"
        ],
        "important_events": [
            "1727 — Stephen Hales published 'Vegetable Staticks', first quantitative study of plant water relations",
            "19th century — discovery of stomatal mechanism and transpiration pull theory",
            "1930s — Dixon and Joly proposed cohesion-tension theory for ascent of sap"
        ],
        "worked_examples": [
            {"topic": "Osmosis", "question": "Why do root hairs absorb water from the soil?", "answer": "Root hair cell sap is more concentrated (hypertonic) than the dilute soil water (hypotonic). Water moves into root hairs by osmosis across the semi-permeable cell membrane."},
            {"topic": "Transpiration", "question": "What is the main force responsible for the ascent of sap in tall trees?", "answer": "Transpiration pull (suction force) created by water loss from leaves is the main force. It is explained by the cohesion-tension theory."},
            {"topic": "Phloem", "question": "How is food transported in plants?", "answer": "Food (sucrose) is transported through phloem from source (leaves) to sink (roots, fruits) by translocation, which requires energy (ATP)."},
            {"topic": "Plasmolysis", "question": "What happens to a plant cell placed in a concentrated salt solution?", "answer": "Water leaves the cell by osmosis, the cytoplasm shrinks away from the cell wall — this is plasmolysis."}
        ],
        "exercises": [
            {"question": "Define osmosis and give one example in plants.", "answer": "Osmosis is the movement of water from higher to lower water concentration through a semi-permeable membrane. Example: water entering root hairs from soil."},
            {"question": "Name the three forces involved in the ascent of sap.", "answer": "Root pressure, capillarity, and transpiration pull (cohesion-tension)."},
            {"question": "Differentiate between transpiration and guttation.", "answer": "Transpiration: loss of water as vapour through stomata (daytime). Guttation: loss of liquid water droplets through hydathodes (early morning, high humidity)."},
            {"question": "What is plasmolysis? State one use.", "answer": "Plasmolysis is the shrinkage of cytoplasm from the cell wall in a hypertonic solution. It is used to determine if a cell is living and to study osmosis."},
            {"question": "Why do stomata open during the day and close at night?", "answer": "In light, guard cells become turgid (take in water) and stomata open for photosynthesis. In darkness, guard cells become flaccid and stomata close to conserve water."},
            {"question": "Describe the path of water from soil to atmosphere.", "answer": "Soil → root hair → cortex → endodermis → xylem (root) → xylem (stem) → xylem (leaf) → spongy mesophyll → substomatal cavity → stomata → atmosphere."},
            {"question": "What is translocation? Through which tissue does it occur?", "answer": "Translocation is the transport of food (sugars) from leaves to other parts. It occurs through phloem (sieve tubes)."},
            {"question": "How does root pressure contribute to water movement?", "answer": "Root pressure is a positive pressure in roots that pushes water up the xylem. It is significant in small plants and contributes to guttation."},
            {"question": "What are hydathodes? Where are they found?", "answer": "Hydathodes are special pores at the tips/edges of leaves through which water is exuded during guttation."},
            {"question": "Why is transpiration called a 'necessary evil'?", "answer": "Transpiration causes water loss (evil) but is necessary for: (1) ascent of sap, (2) cooling the plant, (3) mineral transport, (4) maintaining turgor."}
        ],
        "key_facts": [
            "Root hairs are one-celled extensions that greatly increase the surface area for absorption.",
            "Over 90% of water absorbed by roots is lost through transpiration.",
            "A large tree can lose hundreds of litres of water per day through transpiration.",
            "Xylem vessels are dead, hollow tubes that provide a continuous water column.",
            "Phloem sieve tubes are living but lack a nucleus at maturity.",
            "Cohesion (water molecules sticking together) and adhesion (to xylem walls) help in ascent of sap.",
            "Wilting occurs when transpiration exceeds water absorption.",
            "Guttation droplets contain dissolved minerals, not pure water.",
            "Capillarity alone can raise water only a few centimetres — not enough for tall trees.",
            "Transpiration helps cool the plant, preventing overheating in sunlight."
        ],
        "enriched_topics": [
            {
                "topic": "Mechanism of Ascent of Sap",
                "sub_topic": "How Water Reaches the Top of a Tall Tree",
                "detailed_content": "The ascent of sap in tall trees (up to 100+ m) is explained by the Cohesion-Tension Theory (Dixon and Joly, 1894). Transpiration from leaf mesophyll cells creates a negative pressure (tension) in the xylem. Water molecules are cohesive (stick to each other via hydrogen bonds) and adhesive (stick to xylem walls), forming a continuous unbroken column. As water evaporates from leaves, it pulls the entire water column upward like a rope. Root pressure provides a supplementary push, especially in small plants and during night when transpiration is low. Capillarity in narrow xylem vessels also aids upward movement but is insufficient alone for tall trees.",
                "key_concepts": ["cohesion-tension theory", "transpiration pull", "root pressure", "capillarity", "water column", "hydrogen bonding"],
                "formulas": [],
                "examples": ["A 50 m tall tree pulls water to its top leaves via transpiration pull", "Root pressure causes guttation in grasses early in the morning", "Capillarity raises water a few cm in thin glass tubes"],
                "experiment": "Cut a leafy shoot under water, attach to a manometer (pressure gauge). The manometer shows negative pressure (suction) during the day due to transpiration pull."
            },
            {
                "topic": "Osmosis and Water Relations",
                "sub_topic": "Water Movement at the Cellular Level",
                "detailed_content": "Osmosis is the diffusion of water across a semi-permeable membrane from a region of higher water potential (dilute solution) to lower water potential (concentrated solution). In plants, root hair cells have concentrated cell sap, so water enters by osmosis. Turgor pressure develops as the vacuole swells and pushes the cytoplasm against the cell wall. When a cell is placed in a hypertonic solution (e.g., concentrated salt), water leaves and the cell undergoes plasmolysis (cytoplasm shrinks). In a hypotonic solution (pure water), the cell becomes turgid. Turgor is essential for: keeping plants upright, opening stomata, cell enlargement, and movements like the closing of Mimosa leaves.",
                "key_concepts": ["osmosis", "turgor pressure", "plasmolysis", "hypertonic", "hypotonic", "semi-permeable membrane", "water potential"],
                "formulas": [],
                "examples": ["Root hair absorbs water by osmosis from soil", "Plasmolysis occurs when a cell is placed in salt solution", "Turgid guard cells open stomata"],
                "experiment": "Place a strip of fresh spinach leaf in concentrated salt solution — it becomes flaccid (limp). Place in pure water — it becomes turgid (crisp). This demonstrates osmosis and turgor."
            },
            {
                "topic": "Translocation of Food in Phloem",
                "sub_topic": "How Plants Transport Sugars",
                "detailed_content": "Translocation is the movement of organic food (mainly sucrose) from source (mature leaves where photosynthesis occurs) to sink (roots, fruits, seeds, growing tips). It happens through phloem sieve tubes. The Pressure Flow Hypothesis (Münch) explains it: sugars are actively loaded into sieve tubes at the source, lowering water potential. Water enters from xylem by osmosis, creating high turgor pressure. At the sink, sugars are unloaded, water potential rises, water leaves, and turgor pressure drops. This pressure gradient drives bulk flow of sap from source to sink. Unlike xylem (one-way up), phloem transport can be bidirectional depending on source-sink relationships.",
                "key_concepts": ["translocation", "phloem", "source", "sink", "pressure flow hypothesis", "sucrose", "sieve tubes"],
                "formulas": [],
                "examples": ["Source: mature leaf; Sink: developing fruit (sugar flows leaf → fruit)", "In spring, stored food in roots (source) moves to growing buds (sink)", "Ring-barking stops phloem transport; sugars accumulate above the ring"],
                "experiment": "Ring-bark a twig (remove a ring of bark including phloem). After a few weeks, swelling occurs above the ring as sugars accumulate — proving phloem transports food downward."
            }
        ]
    },
    {
        "id": 2,
        "title": "Reproduction in Plants",
        "definitions": {
            "Reproduction": "The biological process by which new individuals (offspring) of the same species are produced.",
            "Asexual reproduction": "Reproduction involving only one parent, producing genetically identical offspring (clones). No fusion of gametes.",
            "Sexual reproduction": "Reproduction involving two parents (or two gametes), producing offspring with genetic variation due to fusion of male and female gametes.",
            "Vegetative propagation": "A form of asexual reproduction in plants where new plants arise from vegetative parts (root, stem, leaf) without seeds.",
            "Gamete": "A reproductive cell (sperm or egg) that fuses with another gamete during fertilisation.",
            "Fertilisation": "The fusion of a male gamete (pollen) with a female gamete (ovum) to form a zygote.",
            "Pollination": "The transfer of pollen grains from the anther (male) to the stigma (female) of a flower.",
            "Zygote": "The diploid cell formed by the fusion of two gametes; it develops into an embryo.",
            "Seed": "A mature ovule containing an embryo, stored food, and a protective seed coat.",
            "Fruit": "A mature ovary that contains seeds.",
            "Stamen": "The male reproductive organ of a flower, consisting of anther and filament.",
            "Pistil (Carpel)": "The female reproductive organ of a flower, consisting of stigma, style, and ovary.",
            "Germination": "The process by which a seed develops into a new plant (seedling).",
            "Budding": "A type of asexual reproduction where a new individual grows as a bud on the parent (e.g., yeast, Hydra).",
            "Fragmentation": "A type of asexual reproduction where the body breaks into pieces, each growing into a new organism (e.g., Spirogyra)."
        },
        "key_concepts": {
            "flower_parts": "A flower has sepals (protect bud), petals (attract pollinators), stamens (male: anther + filament), and pistil (female: stigma + style + ovary).",
            "pollination_types": "Self-pollination (within same flower/plant) and Cross-pollination (between different flowers/plants). Cross-pollination creates variation.",
            "pollination_agents": "Biotic: insects (entomophily), wind (anemophily), water (hydrophily), birds, bats. Abiotic: wind and water.",
            "double_fertilisation": "Unique to angiosperms: one male gamete fuses with egg (zygote), the other fuses with polar nuclei (endosperm — stored food).",
            "seed_parts": "Seed coat (protection), embryo (plumule + radicle), and cotyledons (stored food). Monocots have 1 cotyledon; dicots have 2.",
            "germination_types": "Epigeal (cotyledons raised above ground — e.g., bean) and Hypogeal (cotyledons remain below ground — e.g., pea, maize).",
            "germination_conditions": "Water (softens seed coat, activates enzymes), Oxygen (for respiration), Suitable temperature (enzyme activity).",
            "vegetative_methods": "Natural: runners (grass), rhizomes (ginger), tubers (potato), bulbs (onion), offsets, suckers. Artificial: cutting, layering, grafting, tissue culture.",
            "advantages_sexual": "Genetic variation, better adaptation, evolution, disease resistance.",
            "advantages_asexual": "Fast, no pollinators needed, offspring identical to parent (desirable traits preserved).",
            "unisexual_vs_bisexual": "Bisexual (hermaphrodite) flowers have both stamen and pistil (e.g., hibiscus). Unisexual flowers have only one (e.g., cucumber, papaya).",
            "seed_dispersal": "By wind (dandelion), water (coconut), animals (burrs, fleshy fruits), explosion (pea, balsam)."
        },
        "notable_figures": [
            "Carl Linnaeus (1707-1778) — classified plants and studied flower reproduction",
            "Rudolf Jakob Camerarius (1665-1721) — demonstrated that plants have sexes (male and female)",
            "Joseph Gott Kölreuter (1733-1806) — pioneer of hybridisation and pollination studies"
        ],
        "important_events": [
            "1694 — Camerarius demonstrated sexual reproduction in plants",
            "1760s — Kölreuter performed first controlled plant hybridisation experiments",
            "19th century — Discovery of double fertilisation in angiosperms (N. Nawaschin, 1898)"
        ],
        "worked_examples": [
            {"topic": "Pollination", "question": "What is the difference between self-pollination and cross-pollination?", "answer": "Self-pollination: pollen transfers within the same flower or plant (no variation). Cross-pollination: pollen transfers between different flowers/plants (creates variation, healthier offspring)."},
            {"topic": "Fertilisation", "question": "What happens after pollination in a flowering plant?", "answer": "Pollen germinates on stigma, a pollen tube grows down the style to the ovule. One male gamete fuses with the egg (zygote), the other with polar nuclei (endosperm) — double fertilisation."},
            {"topic": "Vegetative propagation", "question": "How does a potato plant reproduce vegetatively?", "answer": "Potato reproduces through tubers (modified stems). Each 'eye' (bud) on the tuber can grow into a new plant."},
            {"topic": "Germination", "question": "What are the conditions necessary for seed germination?", "answer": "Water (to activate enzymes and soften seed coat), Oxygen (for respiration), and suitable temperature (for enzyme activity)."}
        ],
        "exercises": [
            {"question": "Define asexual reproduction. Give two examples in plants.", "answer": "Asexual reproduction produces offspring from one parent without gamete fusion. Examples: budding in yeast, vegetative propagation in potato (tuber), Spirogyra (fragmentation)."},
            {"question": "What is pollination? Name two agents of pollination.", "answer": "Pollination is the transfer of pollen from anther to stigma. Agents: insects (bees, butterflies), wind, water, birds."},
            {"question": "Describe double fertilisation in angiosperms.", "answer": "One male gamete fuses with the egg to form a zygote (2n). The other male gamete fuses with two polar nuclei to form endosperm (3n). This is unique to flowering plants."},
            {"question": "Differentiate between epigeal and hypogeal germination.", "answer": "Epigeal: cotyledons are pushed above ground (e.g., bean). Hypogeal: cotyledons remain below ground (e.g., pea, maize)."},
            {"question": "Name three natural and three artificial methods of vegetative propagation.", "answer": "Natural: runners, tubers, bulbs. Artificial: cutting, layering, grafting."},
            {"question": "Why is cross-pollination considered better than self-pollination?", "answer": "Cross-pollination introduces genetic variation, leading to healthier, more adaptable offspring and driving evolution."},
            {"question": "What is the function of the pollen tube?", "answer": "The pollen tube grows from the pollen grain on the stigma down through the style to deliver male gametes to the ovule for fertilisation."},
            {"question": "How is a seed different from a fruit?", "answer": "A seed is a mature ovule containing an embryo. A fruit is a mature ovary that encloses and protects the seeds."},
            {"question": "Name three ways seeds are dispersed and give an example for each.", "answer": "Wind (dandelion — parachute-like), water (coconut — fibrous husk), animals (burrs — hooked; mango — fleshy fruit eaten)."},
            {"question": "What is grafting? Name a plant propagated by grafting.", "answer": "Grafting joins a stem (scion) of one plant to the rooted stem (stock) of another. Example: rose, mango, apple."}
        ],
        "key_facts": [
            "Yeast reproduces asexually by budding — a small outgrowth detaches to form a new individual.",
            "Spirogyra reproduces by fragmentation — the filament breaks and each piece grows.",
            "Bryophyllum reproduces through leaf buds — plantlets grow from notches on leaf margins.",
            "The pollen grain contains the male gametes; the ovule contains the female gamete (egg).",
            "After fertilisation, the ovule becomes the seed and the ovary becomes the fruit.",
            "The plumule develops into the shoot (stem + leaves); the radicle develops into the root.",
            "Wind-pollinated flowers are usually small, dull, and produce large amounts of light pollen.",
            "Insect-pollinated flowers are bright, fragrant, and produce nectar to attract pollinators.",
            "Potato 'eyes' are buds; each can grow into a new potato plant.",
            "Tissue culture (micropropagation) can produce thousands of identical plants from a small tissue sample."
        ],
        "enriched_topics": [
            {
                "topic": "Pollination and Its Adaptations",
                "sub_topic": "How Flowers Ensure Successful Pollen Transfer",
                "detailed_content": "Pollination is the transfer of pollen from anther to stigma. Flowers have evolved adaptations based on their pollinating agent. Wind-pollinated (anemophilous) flowers: small, inconspicuous, no scent/nectar, large feathery stigma, abundant light pollen (e.g., grass, maize). Insect-pollinated (entomophilous) flowers: large, colourful, fragrant, nectar guides, sticky pollen (e.g., hibiscus, sunflower). Water-pollinated (hydrophilous) flowers: pollen floats on water (e.g., Vallisneria, seagrass). Cross-pollination promotes genetic diversity, while self-pollination ensures seed set when pollinators are scarce. Some flowers have mechanisms to prevent self-pollination (e.g., dichogamy — anther and stigma mature at different times).",
                "key_concepts": ["pollination", "anemophily", "entomophily", "hydrophily", "self vs cross pollination", "pollen adaptations"],
                "formulas": [],
                "examples": ["Grass flowers: wind-pollinated, no petals", "Hibiscus: insect-pollinated, bright red, nectar", "Vallisneria: water-pollinated, female flower floats to surface"],
                "experiment": "Cover a flowering plant with a fine mesh bag (excludes insects). Compare seed set with an uncovered (open-pollinated) plant to demonstrate the role of insects in pollination."
            },
            {
                "topic": "Sexual Reproduction in Flowering Plants",
                "sub_topic": "From Pollination to Seed Formation",
                "detailed_content": "Sexual reproduction in angiosperms involves pollination, fertilisation, and seed/fruit development. After pollination, the pollen grain germinates on the sticky stigma, growing a pollen tube down the style. The tube carries two male gametes to the ovule. Inside the embryo sac, double fertilisation occurs: (1) Syngamy — one male gamete fuses with the egg cell to form a diploid zygote (2n), which develops into the embryo. (2) Triple fusion — the second male gamete fuses with two polar nuclei to form a triploid primary endosperm nucleus (3n), which becomes the endosperm (stored food). After fertilisation, the ovule develops into the seed (seed coat from integuments, embryo from zygote, endosperm for food), and the ovary develops into the fruit. The flower's petals and stamens wither and fall off.",
                "key_concepts": ["double fertilisation", "zygote", "embryo", "endosperm", "seed development", "fruit formation", "syngamy", "triple fusion"],
                "formulas": [],
                "examples": ["Zygote (2n) → embryo", "Endosperm (3n) → stored food in seed", "Ovule → seed; Ovary → fruit"],
                "experiment": "Dissect a fertilised flower ovary after a few days. Observe the developing seeds inside. Compare with an unfertilised flower where no seeds form."
            },
            {
                "topic": "Vegetative Propagation — Artificial Methods",
                "sub_topic": "Human-Assisted Cloning of Plants",
                "detailed_content": "Artificial vegetative propagation allows farmers and gardeners to multiply desirable plant varieties quickly and produce genetically identical copies (clones). Cutting: a stem/leaf/root piece is planted (e.g., rose stem cutting, sugarcane). Layering: a low branch is bent to the ground, covered with soil; roots form; then it is cut from the parent (e.g., jasmine, strawberry). Grafting: a scion (upper part with buds) is joined to a stock (rooted lower part); the tissues fuse (e.g., mango, apple, rose). Tissue culture (micropropagation): small plant tissue is grown on sterile nutrient medium, producing thousands of clones in a short time (e.g., orchids, banana). Advantages: fast, preserves desirable traits, disease-free plants. Disadvantage: no genetic variation.",
                "key_concepts": ["cutting", "layering", "grafting", "tissue culture", "scion", "stock", "cloning", "micropropagation"],
                "formulas": [],
                "examples": ["Rose: stem cutting", "Jasmine: layering", "Mango: grafting (cleft graft)", "Orchid: tissue culture"],
                "experiment": "Take a stem cutting of a rose or money plant, plant it in moist soil. In 2-3 weeks, roots and new shoots appear, demonstrating vegetative propagation by cutting."
            }
        ]
    }
,
    {
        "id": 3,
        "title": "Reproduction in Humans",
        "definitions": {
            "Reproduction": "The biological process by which organisms produce offspring of the same species to continue the race.",
            "Sexual reproduction": "Reproduction involving the fusion of male and female gametes (sperm and egg) to form a zygote.",
            "Gamete": "A reproductive cell — sperm (male) or ovum/egg (female) — that fuses during fertilisation.",
            "Fertilisation": "The fusion of a male sperm with a female ovum to form a zygote.",
            "Zygote": "The diploid cell formed by the fusion of sperm and egg; the first cell of a new individual.",
            "Embryo": "The early developing stage of the new individual (from zygote to about 8 weeks in humans).",
            "Foetus": "The developing human from about 8 weeks after fertilisation until birth.",
            "Gestation": "The period of development of the foetus in the womb (about 280 days / 9 months in humans).",
            "Implantation": "The embedding of the blastocyst (early embryo) into the uterine wall.",
            "Placenta": "A disc-shaped organ that connects the developing foetus to the uterine wall, allowing exchange of nutrients, gases, and wastes.",
            "Menstruation": "The monthly shedding of the uterine lining (endometrium) along with blood and an unfertilised egg.",
            "Puberty": "The period during which the reproductive organs mature and the individual becomes capable of reproduction.",
            "Sperm": "The male gamete, produced in the testes; small, motile, with a head, midpiece, and tail.",
            "Ovum (Egg)": "The female gamete, produced in the ovaries; large, non-motile, with stored food.",
            "Testes": "The male reproductive glands that produce sperm and the hormone testosterone.",
            "Ovaries": "The female reproductive glands that produce ova (eggs) and hormones (oestrogen, progesterone).",
            "Uterus": "The muscular organ in the female where the embryo develops into a foetus and then a baby.",
            "Semen": "The fluid containing sperm and secretions from accessory glands (seminal vesicles, prostate, Cowper's gland)."
        },
        "key_concepts": {
            "male_reproductive_system": "Testes (sperm + testosterone), epididymis (sperm storage), vas deferens (sperm transport), seminal vesicles + prostate + Cowper's gland (fluid), urethra (exit), penis (copulation).",
            "female_reproductive_system": "Ovaries (eggs + hormones), oviducts/fallopian tubes (site of fertilisation), uterus (development), cervix, vagina (birth canal).",
            "sperm_structure": "Head (nucleus + acrosome with enzymes), midpiece (mitochondria for energy), tail (flagellum for movement).",
            "egg_structure": "Large spherical cell with nucleus, cytoplasm, and protective membranes (zona pellucida, corona radiata).",
            "menstrual_cycle": "~28 days: Day 1-5 menstruation, Day 14 ovulation (egg released), Day 15-28 luteal phase. If no fertilisation, lining sheds.",
            "ovulation": "Release of a mature egg from the ovary, usually around day 14 of the menstrual cycle.",
            "fertilisation_site": "Fertilisation occurs in the oviduct (fallopian tube), usually the ampulla region.",
            "implantation": "About 6-7 days after fertilisation, the blastocyst implants in the uterine wall (endometrium).",
            "placenta_function": "Nutrient and oxygen transfer from mother to foetus; waste (CO2, urea) transfer from foetus to mother; produces hormones (hCG, progesterone).",
            "gestation_period": "About 280 days (40 weeks, 9 months) from fertilisation to birth in humans.",
            "twins": "Identical (monozygotic — one zygote splits) or fraternal (dizygotic — two eggs fertilised by two sperms).",
            "puberty_changes_male": "Growth of facial/body hair, deepening voice, sperm production, muscle growth, shoulder broadening.",
            "puberty_changes_female": "Breast development, widening of hips, menstruation begins, body hair, ovulation.",
            "sex_determination": "Male (XY) determines sex of child. Sperm carrying X → girl (XX); sperm carrying Y → boy (XY)."
        },
        "notable_figures": [
            "Antonie van Leeuwenhoek (1632-1723) — first to observe human sperm under a microscope (1677)",
            "Rudolf Wagner (1805-1864) — described the menstrual cycle and ovulation",
            "Karl Ernst von Baer (1792-1876) — discovered the mammalian ovum (1827)"
        ],
        "important_events": [
            "1677 — Leeuwenhoek first described human spermatozoa",
            "1827 — von Baer discovered the mammalian egg (ovum)",
            "1870s — detailed description of the human menstrual cycle and ovulation"
        ],
        "worked_examples": [
            {"topic": "Fertilisation", "question": "Where does fertilisation occur in the human female?", "answer": "Fertilisation occurs in the oviduct (fallopian tube), typically in the ampulla region, where the sperm meets the egg."},
            {"topic": "Placenta", "question": "What is the function of the placenta?", "answer": "The placenta transfers oxygen and nutrients from mother to foetus, removes waste (CO2, urea) from foetus, and produces hormones (progesterone, hCG) to maintain pregnancy."},
            {"topic": "Puberty", "question": "What are the main changes during puberty in boys?", "answer": "Growth of facial and body hair, deepening of voice (larynx enlarges), sperm production begins, muscle mass increases, shoulders broaden, and height increases rapidly."},
            {"topic": "Sex determination", "question": "How is the sex of a baby determined in humans?", "answer": "The father determines the sex. If an X-bearing sperm fertilises the egg → girl (XX). If a Y-bearing sperm fertilises the egg → boy (XY)."}
        ],
        "exercises": [
            {"question": "Describe the structure of a human sperm.", "answer": "A sperm has a head (contains nucleus and acrosome with enzymes to penetrate the egg), a midpiece (packed with mitochondria for energy), and a long tail (flagellum) for movement."},
            {"question": "What is the menstrual cycle? State its phases.", "answer": "The menstrual cycle is a ~28-day cycle of changes in the female reproductive system. Phases: menstruation (shedding of lining), follicular phase (egg matures), ovulation (egg released ~day 14), luteal phase (lining thickens)."},
            {"question": "Differentiate between embryo and foetus.", "answer": "Embryo: developing stage from zygote to about 8 weeks (organs forming). Foetus: from 8 weeks to birth (growth and maturation of organs)."},
            {"question": "What is implantation? When does it occur?", "answer": "Implantation is the embedding of the blastocyst into the uterine wall. It occurs about 6-7 days after fertilisation."},
            {"question": "Name the hormones produced by the testes and ovaries.", "answer": "Testes: testosterone (male sex hormone). Ovaries: oestrogen and progesterone (female sex hormones)."},
            {"question": "What is the gestation period in humans? How long is it?", "answer": "Gestation is the period of foetal development in the womb. In humans, it is about 280 days (40 weeks, approximately 9 months)."},
            {"question": "How do identical and fraternal twins differ?", "answer": "Identical twins: one zygote splits into two embryos (genetically identical, same sex). Fraternal twins: two separate eggs fertilised by two sperms (genetically different, can be different sex)."},
            {"question": "What changes occur during puberty in girls?", "answer": "Breast development, widening of hips, onset of menstruation (menarche), ovulation begins, growth of pubic/underarm hair, rapid height increase."},
            {"question": "Why is the testes located outside the abdominal cavity in the scrotum?", "answer": "Sperm production requires a temperature 2-3°C lower than body temperature. The scrotum provides this cooler environment."},
            {"question": "What is the role of the oviduct in reproduction?", "answer": "The oviduct (fallopian tube) transports the egg from the ovary to the uterus and is the site where fertilisation normally occurs."}
        ],
        "key_facts": [
            "A human male produces millions of sperm daily from puberty onwards.",
            "A human female is born with all her eggs (about 1-2 million); only ~400 mature during her reproductive life.",
            "Ovulation usually occurs once per menstrual cycle, releasing one egg.",
            "The acrosome of the sperm contains enzymes that help it penetrate the egg's outer layers.",
            "The umbilical cord connects the foetus to the placenta and contains blood vessels.",
            "Amniotic fluid surrounds and protects the foetus, cushioning against shocks.",
            "Menarche (first menstruation) typically occurs between ages 10-14 in girls.",
            "Sperm can survive in the female reproductive tract for up to 5 days.",
            "An egg remains viable for about 24 hours after ovulation.",
            "Testosterone is responsible for male secondary sexual characteristics."
        ],
        "enriched_topics": [
            {
                "topic": "The Menstrual Cycle and Ovulation",
                "sub_topic": "Monthly Changes in the Female Reproductive System",
                "detailed_content": "The menstrual cycle is a ~28-day cycle regulated by hormones (FSH, LH, oestrogen, progesterone). Phase 1 — Menstruation (Day 1-5): the thickened uterine lining sheds if no fertilisation occurred. Phase 2 — Follicular phase (Day 1-13): FSH stimulates a follicle to mature in the ovary; the follicle produces oestrogen, which thickens the uterine lining. Phase 3 — Ovulation (around Day 14): a surge in LH causes the mature follicle to rupture and release the egg. Phase 4 — Luteal phase (Day 15-28): the ruptured follicle becomes the corpus luteum, producing progesterone to maintain the lining. If no fertilisation, the corpus luteum degenerates, progesterone falls, and menstruation begins. The cycle repeats.",
                "key_concepts": ["menstrual cycle", "ovulation", "FSH", "LH", "oestrogen", "progesterone", "corpus luteum", "endometrium"],
                "formulas": [],
                "examples": ["Day 14 ovulation in a 28-day cycle", "FSH stimulates follicle growth", "LH surge triggers ovulation"],
                "experiment": "Track basal body temperature daily. A slight rise (0.3-0.5°C) occurs after ovulation due to progesterone, indicating the fertile window."
            },
            {
                "topic": "Fertilisation and Early Development",
                "sub_topic": "From Sperm-Egg Fusion to Implantation",
                "detailed_content": "Fertilisation occurs in the fallopian tube. When a sperm reaches the egg, enzymes from the acrosome digest the egg's outer layers (corona radiata, zona pellucida). One sperm fuses with the egg membrane; its nucleus enters. The egg immediately forms a fertilisation membrane to prevent other sperms from entering (polyspermy block). The sperm and egg nuclei fuse, forming a diploid zygote (2n = 46 chromosomes). The zygote begins rapid cell division (cleavage) as it travels down the oviduct: 2 cells → 4 → 8 → 16 (morula) → blastocyst (hollow ball with inner cell mass). About 6-7 days after fertilisation, the blastocyst implants in the uterine wall (endometrium). The inner cell mass develops into the embryo; the outer layer forms part of the placenta.",
                "key_concepts": ["fertilisation", "zygote", "cleavage", "morula", "blastocyst", "implantation", "acrosome", "polyspermy"],
                "formulas": [],
                "examples": ["Zygote has 46 chromosomes (23 from each parent)", "Morula: solid ball of 16 cells", "Blastocyst implants ~6-7 days after fertilisation"],
                "experiment": "Observe a model or diagram of early embryonic development: zygote → morula → blastocyst → implantation. Note the formation of the inner cell mass and trophoblast."
            },
            {
                "topic": "Puberty and Adolescent Changes",
                "sub_topic": "Physical and Hormonal Changes During Adolescence",
                "detailed_content": "Puberty is the transition from childhood to reproductive adulthood, typically occurring between ages 10-14 in girls and 12-16 in boys. It is triggered by the pituitary gland releasing FSH and LH, which stimulate the gonads. In boys, the testes produce testosterone, causing: growth of facial, underarm, and pubic hair; deepening of the voice (larynx grows, Adam's apple); increased muscle mass and shoulder width; sperm production begins; growth spurt. In girls, the ovaries produce oestrogen and progesterone, causing: breast development; widening of hips; onset of menstruation (menarche); ovulation begins; growth of pubic/underarm hair; growth spurt (earlier than boys). Both sexes experience acne (increased oil glands), emotional changes, and increased height. Adolescence also involves psychological and social development.",
                "key_concepts": ["puberty", "adolescence", "testosterone", "oestrogen", "menarche", "spermarche", "secondary sexual characteristics", "growth spurt"],
                "formulas": [],
                "examples": ["Boys: voice deepens, facial hair grows", "Girls: breasts develop, menstruation begins", "Both: acne, emotional changes, height increase"],
                "experiment": "Compare growth charts for boys and girls. Note that girls typically have their growth spurt earlier (10-12) than boys (12-14), but boys end up taller on average."
            }
        ]
    },
    {
        "id": 4,
        "title": "Ecosystems",
        "definitions": {
            "Ecosystem": "A community of living organisms (biotic) interacting with their non-living (abiotic) environment as a functional unit.",
            "Biotic factors": "The living components of an ecosystem — plants, animals, microorganisms.",
            "Abiotic factors": "The non-living components of an ecosystem — sunlight, temperature, water, soil, air, minerals.",
            "Habitat": "The natural home or environment where an organism lives (e.g., a pond, a forest).",
            "Niche": "The role and position a species has in its environment — what it eats, where it lives, how it interacts.",
            "Population": "A group of individuals of the same species living in a particular area.",
            "Community": "All the populations of different species living and interacting in an area.",
            "Producer (Autotroph)": "An organism that makes its own food by photosynthesis (e.g., green plants, algae).",
            "Consumer (Heterotroph)": "An organism that feeds on other organisms for energy. Includes herbivores, carnivores, omnivores.",
            "Decomposer": "An organism (bacteria, fungi) that breaks down dead organic matter, recycling nutrients.",
            "Food chain": "A linear sequence showing who eats whom, transferring energy from one organism to the next.",
            "Food web": "A network of interconnected food chains showing multiple feeding relationships.",
            "Trophic level": "The position an organism occupies in a food chain (producer, primary consumer, etc.).",
            "Energy pyramid": "A diagram showing the decreasing amount of energy at each trophic level (10% law).",
            "Biogeochemical cycle": "The cycling of elements (carbon, nitrogen, water) between living and non-living components.",
            "Ecological balance": "A state of dynamic equilibrium within an ecosystem where populations remain relatively stable."
        },
        "key_concepts": {
            "energy_flow": "Energy enters ecosystems as sunlight, is fixed by producers (photosynthesis), and flows through consumers. Only ~10% of energy passes to the next trophic level (10% law — Lindeman).",
            "food_chain_example": "Grass → Grasshopper → Frog → Snake → Eagle (producer → primary → secondary → tertiary → quaternary consumer).",
            "10_percent_law": "Only about 10% of energy is transferred from one trophic level to the next; 90% is lost as heat/metabolic activity.",
            "pyramid_of_numbers": "Shows the number of organisms at each trophic level — usually decreases upward (many plants, few top predators).",
            "carbon_cycle": "CO2 from atmosphere → plants (photosynthesis) → animals (food) → respiration/decay → CO2 back to atmosphere. Burning fossil fuels adds CO2.",
            "nitrogen_cycle": "N2 (atmosphere) → nitrogen fixation (bacteria) → nitrates → plants → animals → decay → denitrification → N2. Key bacteria: Rhizobium, Nitrosomonas, Nitrobacter.",
            "water_cycle": "Evaporation → condensation (clouds) → precipitation (rain) → runoff/infiltration → oceans → evaporation. Transpiration from plants contributes.",
            "types_of_ecosystems": "Natural: forest, grassland, desert, pond, ocean. Artificial: crop field, aquarium, garden.",
            "adaptations": "Organisms have structural, physiological, and behavioural adaptations to survive in their habitat (e.g., camel in desert, fish in water).",
            "population_dynamics": "Population size changes due to birth, death, immigration, emigration. Limited by resources (carrying capacity).",
            "human_impact": "Deforestation, pollution, overhunting, climate change disrupt ecosystems and reduce biodiversity.",
            "biodiversity": "The variety of life in an ecosystem. High biodiversity = more stable ecosystem."
        },
        "notable_figures": [
            "Eugene Odum (1913-2002) — 'father of modern ecology', pioneered ecosystem ecology",
            "Raymond Lindeman (1915-1942) — proposed the 10% law of energy transfer in ecosystems",
            "Alexander von Humboldt (1769-1859) — founded the study of biogeography and ecology"
        ],
        "important_events": [
            "1866 — Ernst Haeckel coined the term 'ecology' (Oekologie)",
            "1942 — Raymond Lindeman published the trophic-dynamic concept (10% law)",
            "1970s — Eugene Odum's 'Fundamentals of Ecology' established ecosystem ecology as a discipline"
        ],
        "worked_examples": [
            {"topic": "Food chain", "question": "Construct a food chain with four trophic levels starting with a plant.", "answer": "Grass (producer) → Rabbit (primary consumer) → Fox (secondary consumer) → Lion (tertiary consumer)."},
            {"topic": "10% law", "question": "If producers have 10,000 J of energy, how much reaches the tertiary consumer?", "answer": "Producer: 10,000 J → Primary: 1,000 J → Secondary: 100 J → Tertiary: 10 J (only 10% passes at each level)."},
            {"topic": "Decomposers", "question": "Why are decomposers important in an ecosystem?", "answer": "Decomposers (bacteria, fungi) break down dead organisms and waste, releasing nutrients back into the soil for plants, thus recycling matter and maintaining ecosystem fertility."},
            {"topic": "Carbon cycle", "question": "How does carbon return to the atmosphere?", "answer": "Carbon returns via: respiration (organisms release CO2), decomposition (decay of dead matter), combustion (burning fossil fuels/wood), and volcanic eruptions."}
        ],
        "exercises": [
            {"question": "Define an ecosystem. Name its two main components.", "answer": "An ecosystem is a functional unit of living organisms interacting with their physical environment. Components: biotic (living) and abiotic (non-living)."},
            {"question": "What is the difference between a food chain and a food web?", "answer": "A food chain is a single linear pathway of energy transfer (A eats B, B eats C). A food web is a network of interconnected food chains showing multiple feeding relationships."},
            {"question": "State the 10% law of energy flow.", "answer": "Only about 10% of the energy at one trophic level is transferred to the next; 90% is lost as heat or used in metabolic processes."},
            {"question": "Name the organisms at each trophic level in the food chain: Algae → Small fish → Big fish → Human.", "answer": "Algae (producer), Small fish (primary consumer), Big fish (secondary consumer), Human (tertiary consumer)."},
            {"question": "What is the role of decomposers in the carbon cycle?", "answer": "Decomposers break down dead organisms and release carbon dioxide back into the atmosphere through respiration, completing the carbon cycle."},
            {"question": "Describe the nitrogen fixation process.", "answer": "Nitrogen fixation is the conversion of atmospheric N2 into usable nitrates. It is done by bacteria like Rhizobium (in legume root nodules) and free-living bacteria (Azotobacter), and by lightning."},
            {"question": "How does deforestation affect an ecosystem?", "answer": "Deforestation reduces habitat, decreases biodiversity, increases CO2 (climate change), causes soil erosion, disrupts water cycle, and can lead to extinction of species."},
            {"question": "What is biodiversity? Why is it important?", "answer": "Biodiversity is the variety of life in an ecosystem. It ensures ecosystem stability, resilience to change, provides resources (food, medicine), and maintains ecological balance."},
            {"question": "Differentiate between autotrophs and heterotrophs.", "answer": "Autotrophs (producers) make their own food by photosynthesis (e.g., plants). Heterotrophs (consumers) depend on other organisms for food (e.g., animals)."},
            {"question": "What are the effects of pollution on an aquatic ecosystem?", "answer": "Pollution (sewage, chemicals, oil) reduces oxygen, kills fish and plants, accumulates toxins (biomagnification), and disrupts the food web."}
        ],
        "key_facts": [
            "Sunlight is the ultimate source of energy for almost all ecosystems.",
            "Producers form the base of every food chain.",
            "Only ~10% of energy transfers between trophic levels; this limits food chains to 4-5 levels.",
            "Decomposers are the 'recyclers' of the ecosystem.",
            "The carbon cycle involves the atmosphere, oceans, living organisms, and fossil fuels.",
            "Nitrogen-fixing bacteria in legume root nodules convert N2 to nitrates.",
            "Forests are called 'the lungs of the Earth' — they absorb CO2 and release O2.",
            "Biomagnification: toxins increase in concentration at higher trophic levels.",
            "A healthy ecosystem has high biodiversity and ecological balance.",
            "Wetlands are called 'the kidneys of the Earth' — they filter water."
        ],
        "enriched_topics": [
            {
                "topic": "Energy Flow and the 10% Law",
                "sub_topic": "How Energy Moves Through an Ecosystem",
                "detailed_content": "Energy flows through an ecosystem in one direction: Sun → Producers → Consumers → Decomposers. Producers (green plants) capture only about 1% of incoming solar energy via photosynthesis. As energy moves up trophic levels, ~90% is lost at each step as heat (respiration, metabolism) and only ~10% is stored as biomass available to the next level (Lindeman's 10% law, 1942). This explains why food chains rarely exceed 4-5 trophic levels — there is insufficient energy to support higher levels. The energy pyramid is always upright: large base (producers), narrowing toward top predators. This is why there are far more plants than herbivores, and more herbivores than carnivores.",
                "key_concepts": ["energy flow", "10% law", "trophic level", "energy pyramid", "producers", "consumers", "biomass", "Lindeman"],
                "formulas": ["Energy at level n+1 = 10% of energy at level n"],
                "examples": ["Grass (10,000 J) → Grasshopper (1,000 J) → Frog (100 J) → Snake (10 J)", "Only 1% of sunlight is captured by producers", "Top predators are few because energy is limited"],
                "experiment": "Build a model energy pyramid using blocks: 100 blocks at producer level, 10 at primary consumer, 1 at secondary. This visualises the 10% loss at each level."
            },
            {
                "topic": "The Nitrogen Cycle",
                "sub_topic": "How Nitrogen Circulates Through Living and Non-living Systems",
                "detailed_content": "Nitrogen is essential for proteins and DNA. Although 78% of the atmosphere is N2, most organisms cannot use it directly. The nitrogen cycle converts N2 into usable forms: (1) Nitrogen fixation — N2 → ammonia/nitrates by bacteria (Rhizobium in legume nodules, Azotobacter, free-living) and by lightning. (2) Nitrification — Ammonia → nitrites (Nitrosomonas) → nitrates (Nitrobacter), which plants absorb. (3) Assimilation — Plants incorporate nitrates into proteins; animals get nitrogen by eating plants. (4) Ammonification — Decomposers break down dead organisms/waste into ammonia. (5) Denitrification — Denitrifying bacteria (Pseudomonas) convert nitrates back to N2, returning it to the atmosphere. This cycle maintains nitrogen balance in nature.",
                "key_concepts": ["nitrogen cycle", "nitrogen fixation", "nitrification", "assimilation", "ammonification", "denitrification", "Rhizobium", "nitrates"],
                "formulas": [],
                "examples": ["Rhizobium in pea root nodules fixes N2", "Lightning converts N2 to nitrates (rain)", "Legume rotation enriches soil nitrogen"],
                "experiment": "Grow pea plants (legume) in one pot and wheat in another. After a few weeks, check root nodules on peas (visible bumps = Rhizobium). Test soil nitrogen — higher in the legume pot."
            },
            {
                "topic": "Food Webs and Ecological Balance",
                "sub_topic": "Interconnected Feeding Relationships in Ecosystems",
                "detailed_content": "In nature, organisms rarely feed on just one species. A food web is a complex network of interconnected food chains showing multiple feeding relationships. For example, a mouse may eat seeds, insects, and fruits; it may be eaten by a snake, owl, or fox. This interconnectedness provides stability: if one species declines, predators can switch to other prey. Food webs demonstrate: (1) Multiple pathways for energy flow, (2) Interdependence of species, (3) Resilience — ecosystems with complex food webs are more stable. Disruption (e.g., removing a top predator) can cause trophic cascades — overpopulation of prey, overgrazing, and ecosystem collapse. Human activities (hunting, pollution, habitat loss) can break food webs and destabilise ecosystems.",
                "key_concepts": ["food web", "food chain", "trophic cascade", "ecological balance", "interdependence", "stability", "biodiversity"],
                "formulas": [],
                "examples": ["Removing wolves → deer overpopulation → overgrazing → habitat destruction", "A hawk eats snakes, mice, and birds — multiple food chains", "Complex food webs = more stable ecosystems"],
                "experiment": "Draw a food web for a pond ecosystem: algae, zooplankton, small fish, big fish, frog, snake, bird, decomposers. Connect all feeding relationships to show the network."
            }
        ]
    }
,
    {
        "id": 5,
        "title": "Endocrine System and Adolescence",
        "definitions": {
            "Endocrine gland": "A ductless gland that secretes hormones directly into the blood (e.g., pituitary, thyroid, adrenal).",
            "Hormone": "A chemical messenger produced by endocrine glands, released into the blood, and carried to target organs to regulate specific activities.",
            "Target organ": "The specific organ or tissue on which a hormone acts.",
            "Pituitary gland": "The 'master gland' at the base of the brain; controls other endocrine glands and growth.",
            "Thyroid gland": "A butterfly-shaped gland in the neck that produces thyroxine, regulating metabolism.",
            "Adrenal gland": "Glands on top of the kidneys that produce adrenaline and cortisol (stress hormones).",
            "Pancreas (Islets of Langerhans)": "Produces insulin (lowers blood sugar) and glucagon (raises blood sugar).",
            "Testes": "Male gonads producing testosterone and sperm.",
            "Ovaries": "Female gonads producing oestrogen, progesterone, and ova.",
            "Pineal gland": "A small gland in the brain that produces melatonin, regulating sleep-wake cycles.",
            "Thymus": "A gland in the chest that produces thymosin, important for immune system development.",
            "Diabetes mellitus": "A disease caused by insufficient insulin, leading to high blood sugar levels.",
            "Goitre": "Enlargement of the thyroid gland, often due to iodine deficiency.",
            "Adrenaline": "The 'fight or flight' hormone released during stress, emergency, or excitement.",
            "Metabolism": "The sum of all chemical reactions in the body; regulated by thyroxine."
        },
        "key_concepts": {
            "endocrine_vs_exocrine": "Endocrine glands are ductless (secrete hormones into blood). Exocrine glands have ducts (e.g., salivary, sweat, pancreatic digestive enzymes).",
            "pituitary_hormones": "Growth hormone (GH — body growth), TSH (stimulates thyroid), ACTH (stimulates adrenal), FSH & LH (reproductive glands), prolactin (milk production), ADH (water reabsorption).",
            "thyroxine_function": "Thyroxine (needs iodine) regulates basal metabolic rate, growth, and development. Deficiency → goitre, hypothyroidism; excess → hyperthyroidism.",
            "insulin_glucagon": "Insulin (from pancreas) lowers blood glucose by converting it to glycogen. Glucagon raises blood glucose by converting glycogen to glucose. They maintain blood sugar balance.",
            "adrenaline_action": "During stress/emergency: increases heart rate, breathing rate, blood flow to muscles, raises blood sugar — prepares body for 'fight or flight'.",
            "sex_hormones": "Testosterone (males): sperm production, male characteristics. Oestrogen & progesterone (females): egg development, menstrual cycle, pregnancy.",
            "growth_hormone_disorders": "Excess in childhood → giant; deficiency in childhood → dwarf. Excess in adult → acromegaly.",
            "adolescence_definition": "The transitional period (10-19 years) between childhood and adulthood, marked by physical, hormonal, and psychological changes.",
            "adolescent_health": "Need balanced diet, personal hygiene, regular exercise, adequate sleep, avoidance of drugs/alcohol, and emotional support.",
            "menstruation_hormonal_control": "FSH → follicle growth → oestrogen. LH surge → ovulation. Progesterone maintains uterine lining. Hormone drop → menstruation.",
            "stress_management": "Techniques: deep breathing, exercise, meditation, adequate sleep, time management, talking to someone, positive thinking.",
            "drug_abuse_awareness": "Alcohol, tobacco, and drugs harm health, impair judgment, and are addictive. Adolescents are especially vulnerable to peer pressure."
        },
        "notable_figures": [
            "Ernst Starling (1866-1927) — coined the term 'hormone' (1905)",
            "Frederick Banting (1891-1941) — co-discovered insulin (1921)",
            "Charles Best (1899-1978) — co-discovered insulin with Banting"
        ],
        "important_events": [
            "1905 — Ernest Starling coined the word 'hormone'",
            "1921 — Banting and Best isolated insulin for diabetes treatment",
            "1930s — identification of adrenal hormones (cortisol, aldosterone)"
        ],
        "worked_examples": [
            {"topic": "Insulin", "question": "What happens if the pancreas does not produce enough insulin?", "answer": "Blood glucose levels rise (hyperglycaemia), leading to diabetes mellitus. Symptoms: excessive thirst, frequent urination, weight loss. Treated with insulin injections."},
            {"topic": "Thyroxine", "question": "Why is iodine important in the diet?", "answer": "Iodine is needed to synthesise thyroxine. Deficiency causes the thyroid to enlarge (goitre) and can lead to hypothyroidism (slow metabolism, fatigue, weight gain)."},
            {"topic": "Adrenaline", "question": "Why is adrenaline called the 'emergency hormone'?", "answer": "Adrenaline is released during stress, fear, or excitement. It prepares the body for 'fight or flight' by increasing heart rate, breathing, and blood sugar for quick energy."},
            {"topic": "Pituitary", "question": "Why is the pituitary gland called the 'master gland'?", "answer": "The pituitary controls the activity of other endocrine glands (thyroid, adrenal, gonads) by secreting stimulating hormones, and also controls growth via growth hormone."}
        ],
        "exercises": [
            {"question": "What is a hormone? Give two examples.", "answer": "A hormone is a chemical messenger secreted by endocrine glands into the blood, acting on target organs. Examples: insulin, thyroxine, adrenaline, growth hormone."},
            {"question": "Name the hormone produced by each of the following: (a) Pituitary (b) Thyroid (c) Adrenal (d) Pancreas.", "answer": "(a) Growth hormone, TSH, ACTH, FSH, LH, ADH, prolactin. (b) Thyroxine. (c) Adrenaline, cortisol. (d) Insulin, glucagon."},
            {"question": "What is the difference between endocrine and exocrine glands?", "answer": "Endocrine glands are ductless and secrete hormones directly into the blood. Exocrine glands have ducts and secrete substances (e.g., enzymes, sweat, saliva) to the outside or into cavities."},
            {"question": "How does insulin regulate blood sugar?", "answer": "Insulin converts excess glucose in the blood into glycogen (stored in liver and muscles), lowering blood sugar. Glucagon does the opposite when blood sugar is low."},
            {"question": "What is goitre? What causes it?", "answer": "Goitre is the enlargement of the thyroid gland. It is caused by iodine deficiency, which prevents thyroxine production, causing the gland to enlarge in an attempt to compensate."},
            {"question": "Describe the 'fight or flight' response.", "answer": "During stress, the adrenal glands release adrenaline, which increases heart rate, breathing rate, blood pressure, and blood sugar, diverting blood to muscles — preparing the body to fight or flee."},
            {"question": "What are the physical changes during adolescence in boys and girls?", "answer": "Boys: facial hair, deepening voice, muscle growth, sperm production. Girls: breast development, widening hips, menstruation, ovulation. Both: growth spurt, acne, emotional changes."},
            {"question": "Why is a balanced diet important during adolescence?", "answer": "Adolescence is a period of rapid growth. A balanced diet (proteins, carbohydrates, fats, vitamins, minerals) provides energy and nutrients for growth, development, and health."},
            {"question": "What is diabetes mellitus? How is it managed?", "answer": "Diabetes is high blood sugar due to insufficient insulin. Managed by: insulin injections, balanced diet (low sugar), regular exercise, and monitoring blood glucose."},
            {"question": "Name two ways to manage stress during adolescence.", "answer": "Regular exercise, deep breathing/meditation, adequate sleep, talking to family/friends, time management, and pursuing hobbies."}
        ],
        "key_facts": [
            "The pituitary gland is about the size of a pea and sits at the base of the brain.",
            "Insulin was discovered in 1921 by Banting and Best, revolutionising diabetes treatment.",
            "Thyroxine requires iodine; without it, the thyroid enlarges (goitre).",
            "Adrenaline acts within seconds and is broken down quickly — hence the 'rush' is short-lived.",
            "The pancreas is both an endocrine (insulin) and exocrine (digestive enzymes) gland.",
            "Growth hormone deficiency in childhood causes dwarfism; excess causes gigantism.",
            "Melatonin from the pineal gland regulates the sleep-wake cycle (circadian rhythm).",
            "Adolescence typically begins around age 10-12 in girls and 12-14 in boys.",
            "The thymus is most active in childhood and shrinks after puberty.",
            "Iodised salt prevents goitre and supports healthy thyroid function."
        ],
        "enriched_topics": [
            {
                "topic": "The Pituitary Gland — Master of Endocrine Control",
                "sub_topic": "How the Pituitary Regulates the Body",
                "detailed_content": "The pituitary gland (hypophysis) is a pea-sized gland at the base of the brain, often called the 'master gland' because it controls other endocrine glands. It has two lobes: anterior and posterior. The anterior pituitary secretes: Growth Hormone (GH — stimulates body growth and protein synthesis), TSH (Thyroid-Stimulating Hormone — controls thyroid), ACTH (Adrenocorticotropic Hormone — controls adrenal cortex), FSH (Follicle-Stimulating Hormone — egg/sperm development), LH (Luteinising Hormone — ovulation/testosterone), and Prolactin (milk production). The posterior pituitary stores and releases: ADH (Antidiuretic Hormone — water reabsorption in kidneys) and Oxytocin (uterine contraction, milk ejection). The pituitary itself is controlled by the hypothalamus, forming the hypothalamic-pituitary axis.",
                "key_concepts": ["pituitary gland", "growth hormone", "TSH", "ACTH", "FSH", "LH", "ADH", "hypothalamus", "master gland"],
                "formulas": [],
                "examples": ["GH deficiency → dwarfism; GH excess → gigantism", "TSH stimulates thyroid to produce thyroxine", "ADH deficiency → diabetes insipidus (excessive urination)"],
                "experiment": "Study a diagram of the endocrine system showing the pituitary's connections to the thyroid, adrenal, and gonads. Note how pituitary hormones stimulate these glands."
            },
            {
                "topic": "Insulin and Blood Sugar Regulation",
                "sub_topic": "Maintaining Glucose Homeostasis",
                "detailed_content": "Blood glucose must be kept within a narrow range (70-110 mg/dL) for proper body function. The pancreas regulates this through two hormones from the Islets of Langerhans: Insulin (beta cells) and Glucagon (alpha cells). After a meal, blood glucose rises; the pancreas releases insulin, which promotes glucose uptake by cells and its conversion to glycogen (in liver and muscles), lowering blood sugar. Between meals, blood glucose falls; the pancreas releases glucagon, which converts glycogen back to glucose, raising blood sugar. This is a negative feedback loop. In diabetes mellitus, the pancreas produces little or no insulin (Type 1) or cells become resistant to insulin (Type 2), causing chronically high blood sugar, leading to complications (kidney damage, blindness, nerve damage).",
                "key_concepts": ["insulin", "glucagon", "blood glucose", "homeostasis", "glycogen", "diabetes", "Islets of Langerhans", "negative feedback"],
                "formulas": [],
                "examples": ["After eating: glucose ↑ → insulin ↑ → glucose stored as glycogen", "Fasting: glucose ↓ → glucagon ↑ → glycogen → glucose", "Type 1 diabetes: no insulin; Type 2: insulin resistance"],
                "experiment": "Measure blood glucose before and 2 hours after a meal (using a glucometer). In a healthy person, it returns to normal; in a diabetic, it remains elevated."
            },
            {
                "topic": "Adolescence and Healthy Living",
                "sub_topic": "Navigating Physical, Emotional, and Social Changes",
                "detailed_content": "Adolescence (ages 10-19) is a critical period of rapid physical, hormonal, emotional, and social change. Puberty is driven by hormones: the pituitary releases FSH and LH, which stimulate the gonads (testes/ovaries) to produce sex hormones (testosterone/oestrogen). Physical changes: growth spurt, development of secondary sexual characteristics, onset of reproduction. Emotional changes: mood swings, identity formation, increased independence. Social changes: peer relationships become important. Healthy adolescence requires: (1) Balanced nutrition — extra protein, iron (especially for girls), calcium, vitamins. (2) Personal hygiene — bathing, oral care, menstrual hygiene. (3) Regular exercise — physical and mental health. (4) Adequate sleep (8-10 hours). (5) Avoiding drugs, alcohol, tobacco. (6) Emotional support and open communication with family. (7) Education about reproductive health and safety.",
                "key_concepts": ["adolescence", "puberty", "sex hormones", "nutrition", "hygiene", "stress management", "drug awareness", "reproductive health"],
                "formulas": [],
                "examples": ["Iron-rich foods prevent anaemia in menstruating girls", "8-10 hours of sleep supports growth (GH released during sleep)", "Peer pressure can lead to substance abuse — learn to say no"],
                "experiment": "Keep a weekly journal tracking mood, sleep, and diet. Observe patterns and identify factors that improve or worsen well-being during adolescence."
            }
        ]
    },
    {
        "id": 6,
        "title": "The Circulatory System",
        "definitions": {
            "Circulatory system": "The organ system that transports blood, nutrients, gases, hormones, and wastes throughout the body.",
            "Heart": "A muscular organ that pumps blood through the blood vessels.",
            "Artery": "A blood vessel that carries blood away from the heart (usually oxygenated, except pulmonary artery).",
            "Vein": "A blood vessel that carries blood towards the heart (usually deoxygenated, except pulmonary vein).",
            "Capillary": "A tiny, thin-walled blood vessel where exchange of materials occurs between blood and tissues.",
            "Blood": "A connective tissue fluid that transports substances; consists of plasma, RBCs, WBCs, and platelets.",
            "Plasma": "The liquid component of blood (about 55%), mostly water, containing dissolved nutrients, hormones, and wastes.",
            "Red blood cell (RBC/Erythrocyte)": "Biconcave cells containing haemoglobin that transport oxygen.",
            "White blood cell (WBC/Leucocyte)": "Cells of the immune system that defend against infections.",
            "Platelet (Thrombocyte)": "Cell fragments that help in blood clotting.",
            "Haemoglobin": "An iron-containing protein in RBCs that binds and transports oxygen.",
            "Systole": "The contraction phase of the heartbeat that pumps blood out of the heart chambers.",
            "Diastole": "The relaxation phase of the heartbeat when chambers fill with blood.",
            "Double circulation": "Blood passes through the heart twice in one complete cycle (pulmonary + systemic).",
            "Pulmonary circulation": "Blood flow between the heart and lungs (for oxygenation).",
            "Systemic circulation": "Blood flow between the heart and the rest of the body."
        },
        "key_concepts": {
            "heart_chambers": "Four chambers: right atrium (receives deoxygenated blood from body), right ventricle (pumps to lungs), left atrium (receives oxygenated blood from lungs), left ventricle (pumps to body — thickest wall).",
            "heart_valves": "Tricuspid (right atrium-ventricle), Bicuspid/Mitral (left atrium-ventricle), Semilunar (pulmonary artery, aorta). Prevent backflow of blood.",
            "blood_flow_path": "Body → vena cava → right atrium → tricuspid valve → right ventricle → pulmonary artery → lungs → pulmonary vein → left atrium → mitral valve → left ventricle → aorta → body.",
            "double_circulation_benefit": "Separates oxygenated and deoxygenated blood, ensuring efficient oxygen delivery to tissues. Required for warm-blooded (endothermic) animals.",
            "rbc_function": "RBCs contain haemoglobin (iron + protein) that binds oxygen in lungs (forming oxyhaemoglobin) and releases it in tissues. Lifespan ~120 days.",
            "wbc_function": "WBCs defend against pathogens: phagocytes (engulf bacteria), lymphocytes (produce antibodies). Number increases during infection.",
            "platelet_clotting": "Platelets aggregate at a wound, release clotting factors, forming a fibrin mesh that traps blood cells — a clot (scab) stops bleeding.",
            "artery_vs_vein": "Arteries: thick walls, no valves, high pressure, carry blood away. Veins: thin walls, have valves, low pressure, carry blood towards heart.",
            "capillary_exchange": "Capillaries have one-cell-thick walls allowing exchange: O2 and nutrients out to tissues; CO2 and wastes into blood.",
            "blood_groups": "ABO system: A, B, AB (universal recipient), O (universal donor). Rh factor: positive or negative. Matching is essential for transfusion.",
            "normal_heart_rate": "About 72 beats per minute in a resting adult. Increases with exercise, stress, fever.",
            "blood_pressure": "Pressure of blood against artery walls. Normal: 120/80 mmHg (systolic/diastolic). High BP (hypertension) is a health risk."
        },
        "notable_figures": [
            "William Harvey (1578-1657) — discovered blood circulation (1628)",
            "Karl Landsteiner (1868-1943) — discovered human blood groups (1900)",
            "Stephen Hales (1677-1761) — first measured blood pressure"
        ],
        "important_events": [
            "1628 — William Harvey published 'De Motu Cordis', describing blood circulation",
            "1900 — Karl Landsteiner discovered ABO blood groups (Nobel Prize 1930)",
            "1661 — Marcello Malpighi discovered capillaries (completing Harvey's theory)"
        ],
        "worked_examples": [
            {"topic": "Heart chambers", "question": "Why is the wall of the left ventricle thicker than the right ventricle?", "answer": "The left ventricle pumps oxygenated blood to the entire body (systemic circulation), requiring high pressure. The right ventricle only pumps to the nearby lungs (pulmonary circulation), needing less pressure."},
            {"topic": "Blood groups", "question": "Why can person with blood group O donate to anyone?", "answer": "Group O red cells have no A or B antigens, so they are not attacked by any recipient's antibodies. Hence O is the 'universal donor'."},
            {"topic": "Double circulation", "question": "What is the advantage of double circulation?", "answer": "Double circulation keeps oxygenated and deoxygenated blood separate, ensuring efficient oxygen delivery to tissues and supporting high metabolic rates (needed for warm-blooded animals)."},
            {"topic": "Blood clotting", "question": "What happens when you get a cut and blood stops bleeding?", "answer": "Platelets aggregate at the wound, release clotting factors, and form a fibrin mesh that traps blood cells, creating a clot (scab) that seals the wound and prevents blood loss."}
        ],
        "exercises": [
            {"question": "Name the four chambers of the human heart.", "answer": "Right atrium, right ventricle, left atrium, left ventricle."},
            {"question": "What is the function of heart valves? Name them.", "answer": "Valves prevent backflow of blood. Tricuspid (right side), Bicuspid/Mitral (left side), Semilunar (at artery exits)."},
            {"question": "Differentiate between arteries and veins.", "answer": "Arteries: carry blood away from heart, thick walls, no valves, high pressure. Veins: carry blood to heart, thin walls, have valves, low pressure."},
            {"question": "What is double circulation? Why is it important?", "answer": "Blood passes through the heart twice (pulmonary + systemic) in one cycle. It keeps oxygenated and deoxygenated blood separate, ensuring efficient oxygen supply."},
            {"question": "Name the components of blood and their functions.", "answer": "Plasma (transports nutrients, hormones, wastes), RBCs (transport O2), WBCs (defence), Platelets (clotting)."},
            {"question": "What is the role of haemoglobin?", "answer": "Haemoglobin (in RBCs) binds oxygen in the lungs to form oxyhaemoglobin and releases it in tissues for respiration. It also carries some CO2."},
            {"question": "What is the normal blood pressure of an adult? What do the two numbers mean?", "answer": "120/80 mmHg. 120 = systolic (pressure during heart contraction). 80 = diastolic (pressure during heart relaxation)."},
            {"question": "Why are people with blood group O called universal donors?", "answer": "Group O RBCs have no A or B antigens, so they can be transfused to any ABO blood group without causing an immune reaction."},
            {"question": "What is the function of capillaries?", "answer": "Capillaries connect arteries and veins. Their thin walls allow exchange of O2, nutrients, CO2, and wastes between blood and tissues."},
            {"question": "What happens during systole and diastole?", "answer": "Systole: heart muscle contracts, pumping blood out. Diastole: heart muscle relaxes, chambers fill with blood. Together they form one heartbeat."}
        ],
        "key_facts": [
            "The heart beats about 100,000 times per day, pumping ~5 litres of blood per minute at rest.",
            "The left ventricle has the thickest wall because it pumps blood to the whole body.",
            "RBCs are produced in the bone marrow and live for about 120 days.",
            "WBCs can change shape to squeeze through capillary walls and reach infected tissues.",
            "Blood group AB is the universal recipient; O is the universal donor (ABO system).",
            "The sinoatrial (SA) node is the heart's natural pacemaker, initiating each heartbeat.",
            "Pulmonary artery carries deoxygenated blood; pulmonary vein carries oxygenated blood (the only arteries/veins that do so).",
            "Platelets live for about 7-10 days and are essential for clotting.",
            "Regular exercise strengthens the heart and lowers resting heart rate.",
            "High blood pressure (hypertension) can lead to heart attack, stroke, and kidney damage."
        ],
        "enriched_topics": [
            {
                "topic": "The Human Heart and Double Circulation",
                "sub_topic": "Structure and Function of the Cardiovascular Pump",
                "detailed_content": "The human heart is a four-chambered muscular organ about the size of a fist, located between the lungs. It has two atria (upper, thin-walled receiving chambers) and two ventricles (lower, thick-walled pumping chambers). The right side handles deoxygenated blood; the left side handles oxygenated blood. A septum prevents mixing. Blood flow: Deoxygenated blood from the body enters the right atrium via the vena cava → passes through the tricuspid valve to the right ventricle → pumped through the pulmonary artery to the lungs (pulmonary circulation). Oxygenated blood returns from the lungs via pulmonary veins to the left atrium → passes through the mitral (bicuspid) valve to the left ventricle → pumped through the aorta to the body (systemic circulation). This is double circulation. Heart valves ensure one-way flow. The heart beats automatically due to the SA node (pacemaker) and is regulated by the autonomic nervous system.",
                "key_concepts": ["heart chambers", "double circulation", "pulmonary", "systemic", "valves", "septum", "SA node", "pacemaker"],
                "formulas": [],
                "examples": ["Right side: body → right atrium → right ventricle → lungs", "Left side: lungs → left atrium → left ventricle → body", "Left ventricle wall is 3x thicker than right (higher pressure)"],
                "experiment": "Listen to your heartbeat with a stethoscope. The 'lub' is atrioventricular valve closure (systole); the 'dub' is semilunar valve closure (diastole)."
            },
            {
                "topic": "Blood — The Transport Fluid",
                "sub_topic": "Components and Functions of Blood",
                "detailed_content": "Blood is a specialised connective tissue consisting of plasma (55%) and formed elements (45%). Plasma is a yellowish liquid (90% water) containing dissolved proteins (albumin, globulins, fibrinogen), nutrients (glucose, amino acids, fats), hormones, salts, and wastes. Formed elements: (1) Red Blood Cells (Erythrocytes) — biconcave, no nucleus, contain haemoglobin (iron + protein); transport O2 and some CO2; lifespan 120 days; produced in bone marrow. (2) White Blood Cells (Leucocytes) — have nuclei; defend against infection via phagocytosis (engulfing pathogens) and antibody production (lymphocytes). (3) Platelets (Thrombocytes) — small cell fragments; essential for blood clotting. Blood functions: transport (O2, CO2, nutrients, wastes, hormones), regulation (body temperature, pH), and protection (WBCs, clotting).",
                "key_concepts": ["plasma", "RBC", "WBC", "platelets", "haemoglobin", "transport", "immunity", "clotting"],
                "formulas": [],
                "examples": ["RBCs carry O2 via haemoglobin (Fe²⁺ binds O2)", "WBCs increase during infection", "Platelets form a clot to stop bleeding"],
                "experiment": "Examine a blood smear under a microscope. Identify RBCs (small, pink, biconcave), WBCs (larger, with nucleus), and platelets (tiny fragments). Note the relative numbers."
            },
            {
                "topic": "Blood Groups and Transfusion",
                "sub_topic": "The ABO and Rh Blood Group Systems",
                "detailed_content": "Blood groups are determined by antigens (proteins/sugars) on the surface of RBCs. The ABO system has four types: A (has A antigen, anti-B antibodies), B (has B antigen, anti-A antibodies), AB (has both A and B antigens, no antibodies — universal recipient), O (no A/B antigens, both anti-A and anti-B antibodies — universal donor). If incompatible blood is transfused, the recipient's antibodies attack the donor's RBCs (agglutination), which can be fatal. The Rh factor is another antigen: Rh+ (has Rh antigen) or Rh- (lacks it). Rh- individuals can develop anti-Rh antibodies if exposed to Rh+ blood. Critical in pregnancy: an Rh- mother with an Rh+ foetus may develop antibodies (erythroblastosis fetalis). Before transfusion, cross-matching is done to ensure compatibility.",
                "key_concepts": ["ABO blood group", "antigen", "antibody", "universal donor", "universal recipient", "Rh factor", "agglutination", "transfusion"],
                "formulas": [],
                "examples": ["O- is universal donor; AB+ is universal recipient", "Type A person has anti-B antibodies (cannot receive B blood)", "Rh incompatibility can harm a foetus"],
                "experiment": "Simulate blood typing: use model blood and anti-A, anti-B, anti-Rh sera. Observe agglutination (clumping) to determine the blood group."
            }
        ]
    }
,
    {
        "id": 7,
        "title": "Nervous System",
        "definitions": {
            "Nervous system": "The coordinating system that controls and integrates body activities through electrical signals (nerve impulses).",
            "Neuron (Nerve cell)": "The structural and functional unit of the nervous system; transmits nerve impulses.",
            "Nerve impulse": "An electrical signal that travels along a neuron.",
            "Dendrite": "Branch-like projections of a neuron that receive impulses and carry them toward the cell body.",
            "Axon": "A long projection of a neuron that carries impulses away from the cell body to other neurons or effectors.",
            "Cell body (Cyton/Soma)": "The part of the neuron containing the nucleus and cytoplasm.",
            "Synapse": "The junction between two neurons where impulses are transmitted chemically (via neurotransmitters).",
            "Nerve": "A bundle of axons (nerve fibres) enclosed in a sheath, carrying impulses to and from the CNS.",
            "Central nervous system (CNS)": "The brain and spinal cord; the main processing centre.",
            "Peripheral nervous system (PNS)": "All nerves outside the CNS (cranial and spinal nerves).",
            "Brain": "The main control centre located in the skull; coordinates voluntary and involuntary activities.",
            "Spinal cord": "A long bundle of nerves extending from the brain down the back; conducts impulses and mediates reflexes.",
            "Reflex action": "A rapid, automatic, involuntary response to a stimulus, mediated by the spinal cord.",
            "Reflex arc": "The pathway of a reflex action: receptor → sensory neuron → spinal cord → motor neuron → effector.",
            "Cerebrum": "The largest part of the brain; responsible for thinking, memory, voluntary actions, and sensation.",
            "Cerebellum": "Part of the brain that maintains balance, posture, and coordinates muscle movements.",
            "Medulla oblongata": "The lower part of the brain that controls involuntary functions (breathing, heart rate, blood pressure).",
            "Autonomic nervous system": "The part of the PNS that controls involuntary activities (heart rate, digestion) — sympathetic and parasympathetic."
        },
        "key_concepts": {
            "neuron_structure": "A neuron has a cell body (cyton) with nucleus, dendrites (receive impulses), and an axon (carries impulses away). Axons may be myelinated (insulated by Schwann cells) for faster conduction.",
            "types_of_neurons": "Sensory (afferent) — carry impulses from receptors to CNS. Motor (efferent) — carry impulses from CNS to effectors (muscles/glands). Interneuron (relay) — connect sensory and motor neurons in CNS.",
            "synaptic_transmission": "At a synapse, the electrical impulse triggers release of neurotransmitters (e.g., acetylcholine, dopamine) into the synaptic cleft, which bind to receptors on the next neuron, continuing the signal.",
            "brain_parts": "Cerebrum (thinking, memory, voluntary movement, 5 senses), Cerebellum (balance, coordination), Medulla oblongata (involuntary: breathing, heartbeat, reflexes like swallowing, coughing).",
            "spinal_cord_function": "Conducts impulses between brain and body; mediates reflex actions (quick responses without brain involvement).",
            "reflex_example": "Touching a hot object → receptor (skin) → sensory neuron → spinal cord → motor neuron → effector (arm muscle) → hand withdraws. This is faster than conscious thought.",
            "voluntary_vs_involuntary": "Voluntary: conscious control (walking, writing) — cerebrum. Involuntary: automatic (heartbeat, digestion) — medulla and autonomic NS.",
            "sympathetic_vs_parasympathetic": "Sympathetic: 'fight or flight' (increases heart rate, dilates pupils). Parasympathetic: 'rest and digest' (slows heart, stimulates digestion). They balance each other.",
            "sense_organ_connection": "Sense organs (eyes, ears, nose, tongue, skin) have receptors that convert stimuli into nerve impulses sent to the brain for interpretation.",
            "nerve_impulse_speed": "Nerve impulses travel at speeds up to 120 m/s in myelinated fibres, much slower in unmyelinated fibres.",
            "brain_protection": "The brain is protected by the skull (bone), meninges (3 membranes), and cerebrospinal fluid (cushions shocks).",
            "disorders": "Common nervous system disorders: Alzheimer's (memory loss), Parkinson's (tremor, rigidity), stroke (blood supply to brain blocked), epilepsy (abnormal electrical activity)."
        },
        "notable_figures": [
            "Santiago Ramón y Cajal (1852-1934) — 'father of modern neuroscience', described neuron structure (Neuron Doctrine)",
            "Charles Sherrington (1857-1952) — coined the term 'synapse' and studied reflexes (Nobel Prize 1932)",
            "Louis Pasteur (1822-1895) — contributed to understanding of nerve diseases (rabies)"
        ],
        "important_events": [
            "1891 — Waldeyer coined the term 'neuron'",
            "1906 — Sherrington received Nobel Prize for work on the nervous system",
            "1950s — Discovery of neurotransmitters (acetylcholine, dopamine, serotonin)"
        ],
        "worked_examples": [
            {"topic": "Neuron", "question": "What is the function of dendrites and axon in a neuron?", "answer": "Dendrites receive nerve impulses from other neurons or receptors and carry them toward the cell body. The axon carries impulses away from the cell body to other neurons, muscles, or glands."},
            {"topic": "Reflex action", "question": "Why is a reflex action faster than a voluntary action?", "answer": "A reflex action is mediated by the spinal cord (reflex arc) without involving the brain, so it is automatic and rapid. Voluntary actions require processing in the brain, which takes longer."},
            {"topic": "Brain", "question": "What are the functions of the cerebellum?", "answer": "The cerebellum maintains balance, posture, and coordinates voluntary muscle movements (e.g., walking, writing, playing an instrument)."},
            {"topic": "Synapse", "question": "How is a nerve impulse transmitted across a synapse?", "answer": "When an impulse reaches the axon terminal, it triggers release of neurotransmitters (e.g., acetylcholine) into the synaptic cleft. These bind to receptors on the next neuron, generating a new impulse."}
        ],
        "exercises": [
            {"question": "Draw and label a neuron. State the function of each part.", "answer": "A neuron has: cell body (cyton, contains nucleus), dendrites (receive impulses), axon (carries impulses away). The axon may be myelinated for faster conduction."},
            {"question": "What is the difference between the CNS and PNS?", "answer": "CNS (Central Nervous System) = brain + spinal cord (processing centre). PNS (Peripheral Nervous System) = all nerves outside CNS (cranial and spinal nerves) connecting CNS to the body."},
            {"question": "Describe a reflex arc with an example.", "answer": "Reflex arc: Receptor (skin) → Sensory neuron → Spinal cord (relay) → Motor neuron → Effector (muscle). Example: withdrawing hand from a hot object."},
            {"question": "Name the three main parts of the brain and their functions.", "answer": "Cerebrum (thinking, memory, voluntary actions, senses), Cerebellum (balance, coordination), Medulla oblongata (involuntary: breathing, heartbeat, reflexes)."},
            {"question": "What is a synapse? How does transmission occur there?", "answer": "A synapse is the junction between two neurons. Transmission is chemical: neurotransmitters are released from the axon terminal, cross the cleft, and bind to receptors on the next neuron."},
            {"question": "Differentiate between sensory and motor neurons.", "answer": "Sensory (afferent) neurons carry impulses from receptors to the CNS. Motor (efferent) neurons carry impulses from the CNS to effectors (muscles/glands)."},
            {"question": "What is the role of the autonomic nervous system?", "answer": "The autonomic NS controls involuntary activities (heart rate, digestion, breathing). It has two divisions: sympathetic (fight or flight) and parasympathetic (rest and digest)."},
            {"question": "How is the brain protected in the body?", "answer": "The brain is protected by the skull (bone), three meninges (membranes), and cerebrospinal fluid (cushions shocks and provides nutrients)."},
            {"question": "What happens if the cerebellum is damaged?", "answer": "Damage to the cerebellum causes loss of balance, uncoordinated movements (ataxia), slurred speech, and difficulty with precise actions."},
            {"question": "Why are reflex actions important?", "answer": "Reflex actions provide rapid, automatic protection from harm (e.g., pulling away from heat, blinking when something approaches the eye) without conscious thought, saving time and preventing injury."}
        ],
        "key_facts": [
            "The human brain contains about 86 billion neurons.",
            "Nerve impulses can travel at speeds up to 120 m/s in myelinated fibres.",
            "The cerebrum makes up about 83% of the brain's mass.",
            "The spinal cord is protected by the vertebrae (backbone).",
            "Neurotransmitters include acetylcholine, dopamine, serotonin, and noradrenaline.",
            "The medulla oblongata controls life-sustaining functions: breathing, heartbeat, blood pressure.",
            "A reflex action does not involve the brain — it is processed in the spinal cord.",
            "The myelin sheath (made by Schwann cells) insulates axons and speeds up impulse conduction.",
            "Alzheimer's disease causes progressive memory loss and cognitive decline.",
            "The autonomic nervous system maintains homeostasis automatically."
        ],
        "enriched_topics": [
            {
                "topic": "The Neuron and Nerve Impulse Transmission",
                "sub_topic": "How Nerve Cells Communicate",
                "detailed_content": "A neuron is the functional unit of the nervous system. It consists of a cell body (cyton) containing the nucleus, dendrites (short branches that receive impulses), and a long axon (carries impulses away). The axon may be wrapped in a myelin sheath (formed by Schwann cells) which insulates it and speeds up conduction via saltatory conduction (jumping between nodes of Ranvier). When a stimulus activates a neuron, ion channels open, creating an electrical impulse (action potential) that travels along the axon. At the synapse (junction with the next neuron), the electrical signal triggers release of neurotransmitters (chemical messengers like acetylcholine) into the synaptic cleft. These bind to receptors on the dendrites of the next neuron, generating a new impulse. This ensures one-way transmission. The speed of conduction depends on axon diameter and myelination.",
                "key_concepts": ["neuron", "dendrite", "axon", "myelin sheath", "action potential", "synapse", "neurotransmitter", "saltatory conduction"],
                "formulas": [],
                "examples": ["Myelinated axon: impulse jumps between nodes (fast)", "Acetylcholine transmits at neuromuscular junction", "Dopamine deficiency → Parkinson's disease"],
                "experiment": "Test reflex speed: have a partner drop a ruler between your fingers; catch it as fast as possible. The distance it falls indicates reaction time (reflex + processing). Repeat to see improvement with practice."
            },
            {
                "topic": "The Brain — Structure and Function",
                "sub_topic": "The Body's Command Centre",
                "detailed_content": "The brain is the highest coordinating centre, protected by the skull, meninges, and cerebrospinal fluid. It has three main parts: (1) Cerebrum — the largest part (83% of mass), divided into two hemispheres. The outer layer (cerebral cortex) is folded (gyri and sulci) to increase surface area. It controls: thinking, reasoning, memory, language, voluntary movements, and interpretation of senses. Different regions: frontal (decision, movement), parietal (touch), temporal (hearing), occipital (vision). (2) Cerebellum — the 'little brain' at the back; maintains balance, posture, and coordinates voluntary muscle movements. (3) Brainstem (midbrain, pons, medulla oblongata) — connects brain to spinal cord; medulla controls involuntary functions (breathing, heartbeat, blood pressure, swallowing, coughing). The hypothalamus (below thalamus) regulates temperature, hunger, thirst, and hormone release.",
                "key_concepts": ["cerebrum", "cerebellum", "medulla", "cerebral cortex", "hemispheres", "hypothalamus", "brainstem", "coordination"],
                "formulas": [],
                "examples": ["Frontal lobe: planning, personality, voluntary movement", "Cerebellum damage: loss of balance, uncoordinated movement", "Medulla: controls breathing and heartbeat automatically"],
                "experiment": "Test balance: stand on one foot with eyes open, then closed. Closing eyes removes visual input, making the cerebellum work harder — most people sway more with eyes closed."
            },
            {
                "topic": "Reflex Actions and the Reflex Arc",
                "sub_topic": "Rapid Involuntary Responses",
                "detailed_content": "A reflex action is a rapid, automatic, involuntary response to a stimulus that does not involve conscious thought (brain). It is mediated by the spinal cord through a reflex arc. The reflex arc has 5 components: (1) Receptor — detects the stimulus (e.g., pain receptors in skin). (2) Sensory (afferent) neuron — carries the impulse to the spinal cord. (3) Relay/interneuron (in spinal cord) — processes the signal. (4) Motor (efferent) neuron — carries the impulse to the effector. (5) Effector (muscle or gland) — produces the response. Example: withdrawing a hand from a hot object. Reflexes are protective (prevent injury) and can be innate (knee-jerk, blinking) or conditioned (learned, e.g., salivating at the sight of food). Some reflexes involve the brain (pupillary reflex) but most spinal reflexes are faster because they bypass the brain.",
                "key_concepts": ["reflex action", "reflex arc", "receptor", "sensory neuron", "motor neuron", "effector", "spinal cord", "involuntary"],
                "formulas": [],
                "examples": ["Knee-jerk reflex: tap below kneecap → leg kicks", "Withdrawal reflex: pull hand from hot stove", "Pupillary reflex: pupil constricts in bright light"],
                "experiment": "Test the knee-jerk reflex: tap the tendon below the kneecap with a rubber hammer. The leg kicks involuntarily — a simple spinal reflex (monosynaptic) that does not involve the brain."
            }
        ]
    },
    {
        "id": 8,
        "title": "Diseases and First Aid",
        "definitions": {
            "Disease": "A disorder of structure or function in an organism that produces specific symptoms, not simply a direct injury.",
            "Pathogen": "An organism (bacterium, virus, fungus, parasite) that causes disease.",
            "Infectious disease": "A disease that can spread from one person to another (e.g., cold, flu, tuberculosis).",
            "Non-infectious disease": "A disease that cannot spread between people (e.g., diabetes, cancer, genetic disorders).",
            "Vector": "An organism (e.g., mosquito, fly) that transmits a pathogen from one host to another.",
            "Immunity": "The body's ability to resist or fight off infections and diseases.",
            "Vaccine": "A preparation of weakened/killed pathogens (or their parts) that stimulates the body to produce immunity.",
            "Antibody": "A protein produced by the immune system in response to an antigen (pathogen).",
            "Antigen": "A foreign substance (usually on a pathogen) that triggers an immune response.",
            "First aid": "The immediate and temporary care given to an injured or sick person before professional medical help arrives.",
            "Antiseptic": "A substance that kills or inhibits microorganisms on living tissue (e.g., iodine, Dettol).",
            "Disinfectant": "A substance that kills microorganisms on inanimate objects (e.g., bleach, phenyl).",
            "Incubation period": "The time between infection by a pathogen and the appearance of symptoms.",
            "Carrier": "A person or organism that harbours a pathogen and spreads it without showing symptoms.",
            "Epidemic": "A widespread outbreak of an infectious disease affecting many people in a region at the same time."
        },
        "key_concepts": {
            "causes_of_disease": "Infectious: pathogens (bacteria, viruses, fungi, parasites). Non-infectious: genetic, nutritional deficiency, lifestyle, environmental, degenerative.",
            "modes_of_transmission": "Direct contact (touch, sexual), airborne (cough, sneeze), water/food (contaminated), vector-borne (mosquito, fly), blood (transfusion, needle).",
            "bacterial_diseases": "Tuberculosis, cholera, typhoid, pneumonia, tetanus, leprosy. Treated with antibiotics.",
            "viral_diseases": "Common cold, influenza, dengue, AIDS, hepatitis, measles, polio. Antibiotics do not work; vaccines prevent many.",
            "vector_borne_diseases": "Malaria (Anopheles mosquito), Dengue (Aedes mosquito), Kala-azar (sandfly), Filariasis (Culex mosquito), Japanese encephalitis.",
            "water_borne_diseases": "Cholera, typhoid, dysentery, hepatitis A. Prevented by clean water, sanitation, boiling water.",
            "immunity_types": "Innate (natural, present at birth) and Acquired (adaptive): active (from infection or vaccine) and passive (from mother's milk or antiserum).",
            "vaccination": "Introduces a weakened/killed pathogen to stimulate antibody production without causing disease. Provides long-term protection (memory cells).",
            "first_aid_principles": "Stay calm, ensure safety, assess the situation, call for help, provide immediate care (stop bleeding, CPR, treat shock) until medical help arrives.",
            "first_aid_cuts": "Clean the wound with water/antiseptic, apply pressure to stop bleeding, cover with a sterile bandage. Seek help for deep/large wounds.",
            "first_aid_burns": "Cool the burn under running water (10-15 min), do not apply ice/cream, cover with a clean dry cloth. Seek help for severe burns.",
            "first_aid_fracture": "Do not move the injured part, immobilise with a splint, apply cold pack, seek medical help immediately.",
            "first_aid_cpr": "For cardiac arrest: check responsiveness, call for help, give chest compressions (100-120/min) and rescue breaths (30:2 ratio) until help arrives.",
            "prevention": "Personal hygiene, clean water, sanitation, vaccination, balanced diet, exercise, avoiding vectors (mosquito nets, eliminating stagnant water).",
            "AIDS": "Caused by HIV (virus). Spreads through blood, sexual contact, mother-to-child. Destroys immune system. No cure; antiretroviral therapy (ART) controls it."
        },
        "notable_figures": [
            "Edward Jenner (1749-1823) — developed the first smallpox vaccine (1796)",
            "Louis Pasteur (1822-1895) — developed vaccines for rabies and anthrax; germ theory of disease",
            "Robert Koch (1843-1910) — identified bacteria causing tuberculosis, cholera, anthrax (Nobel Prize 1905)"
        ],
        "important_events": [
            "1796 — Edward Jenner developed the smallpox vaccine (first vaccine)",
            "1880s — Louis Pasteur and Robert Koch established the germ theory of disease",
            "1980s — Discovery of HIV as the cause of AIDS (1983-84)"
        ],
        "worked_examples": [
            {"topic": "Vaccination", "question": "How does a vaccine protect against a disease?", "answer": "A vaccine contains weakened or killed pathogens (or their parts). It stimulates the immune system to produce antibodies and memory cells without causing the disease. If the person is later exposed to the real pathogen, the memory cells mount a rapid response."},
            {"topic": "Malaria", "question": "How is malaria transmitted and how can it be prevented?", "answer": "Malaria is transmitted by the bite of an infected female Anopheles mosquito. Prevention: mosquito nets, eliminating stagnant water, insecticides, wearing covering clothes, and antimalarial drugs."},
            {"topic": "First aid burns", "question": "What is the correct first aid for a burn?", "answer": "Cool the burn under running cool water for 10-15 minutes. Do not apply ice, butter, or cream. Cover with a clean, dry, non-stick cloth. Seek medical help for severe (blistered/charred) burns."},
            {"topic": "Antibiotics", "question": "Why are antibiotics ineffective against viral diseases like the common cold?", "answer": "Antibiotics target bacterial cell structures (e.g., cell wall) and processes. Viruses lack these structures and reproduce inside host cells, so antibiotics have no effect. Antiviral drugs or vaccines are needed for viral diseases."}
        ],
        "exercises": [
            {"question": "Differentiate between infectious and non-infectious diseases. Give examples.", "answer": "Infectious diseases are caused by pathogens and can spread (e.g., cold, TB, malaria). Non-infectious diseases cannot spread (e.g., diabetes, cancer, genetic disorders)."},
            {"question": "Name the vector and causative organism of malaria.", "answer": "Vector: female Anopheles mosquito. Causative organism: Plasmodium (a protozoan parasite)."},
            {"question": "What is immunity? Distinguish between active and passive immunity.", "answer": "Immunity is the body's ability to resist disease. Active immunity: body produces its own antibodies (from infection or vaccine) — long-lasting. Passive immunity: receives pre-formed antibodies (from mother's milk or antiserum) — temporary."},
            {"question": "What is a vaccine? Name two diseases prevented by vaccination.", "answer": "A vaccine is a preparation of weakened/killed pathogens that stimulates immunity. Examples: polio, measles, tetanus, smallpox, hepatitis B, DPT."},
            {"question": "Describe the first aid for a person who has fainted.", "answer": "Lay the person flat, raise the legs (improve blood flow to brain), loosen tight clothing, ensure fresh air, do not give food/water until conscious. If not recovering, seek medical help."},
            {"question": "How can water-borne diseases be prevented?", "answer": "Drink clean/boiled water, proper sanitation and sewage disposal, wash hands before eating, cover food, chlorination of water supplies."},
            {"question": "What is the difference between an antiseptic and a disinfectant?", "answer": "Antiseptics are applied to living tissue (wounds, skin) to kill microbes (e.g., iodine, Dettol). Disinfectants are used on inanimate objects (floors, instruments) (e.g., bleach, phenyl)."},
            {"question": "Name three mosquito-borne diseases and the mosquito that spreads each.", "answer": "Malaria (Anopheles), Dengue (Aedes), Filariasis (Culex). Japanese encephalitis is also spread by Culex."},
            {"question": "What are the general measures to prevent the spread of infectious diseases?", "answer": "Personal hygiene, clean water, sanitation, vaccination, isolating sick persons, avoiding contact with vectors, balanced diet, and regular exercise."},
            {"question": "Describe the steps of CPR.", "answer": "Check responsiveness, call for help/108, open airway, give 30 chest compressions (100-120/min) followed by 2 rescue breaths. Continue 30:2 until help arrives or person recovers."}
        ],
        "key_facts": [
            "Edward Jenner's smallpox vaccine (1796) was the first successful vaccine.",
            "Antibiotics kill bacteria but are useless against viruses.",
            "Mosquitoes breed in stagnant water; eliminating it prevents malaria and dengue.",
            "The BCG vaccine protects against tuberculosis.",
            "HIV attacks CD4 T-cells, weakening the immune system over time.",
            "Handwashing with soap is one of the most effective ways to prevent disease spread.",
            "A healthy diet rich in vitamins (especially C and D) supports immunity.",
            "Vaccines work by creating immunological memory — faster response on re-exposure.",
            "The incubation period varies by disease (common cold: 1-3 days; rabies: weeks to months).",
            "First aid can save lives before professional medical help arrives."
        ],
        "enriched_topics": [
            {
                "topic": "Immunity and Vaccination",
                "sub_topic": "How the Body Defends Itself",
                "detailed_content": "Immunity is the body's defence against pathogens. The immune system has two lines: innate (non-specific, present at birth — skin, mucus, WBCs, inflammation) and adaptive (specific, develops after exposure). Adaptive immunity has two types: (1) Active immunity — the body produces its own antibodies after infection or vaccination. It is long-lasting due to memory B and T cells. (2) Passive immunity — receiving pre-formed antibodies (from mother's placenta/milk or antiserum/injection). It is immediate but temporary. Vaccination (immunisation) introduces a weakened/killed pathogen or its antigen, stimulating antibody production and memory cells without causing disease. When the real pathogen attacks later, memory cells mount a rapid, strong response. Edward Jenner's smallpox vaccine (1796) was the first. Eradication of smallpox (1980) is a triumph of vaccination.",
                "key_concepts": ["immunity", "innate", "adaptive", "active", "passive", "vaccine", "antibody", "memory cell", "antigen"],
                "formulas": [],
                "examples": ["Active: recovering from chickenpox gives lifelong immunity", "Passive: baby gets antibodies from mother's breast milk", "Vaccine: BCG for TB, OPV for polio"],
                "experiment": "Review the national immunisation schedule. Note which vaccines are given at birth, 6 weeks, 10 weeks, etc., and the diseases they prevent."
            },
            {
                "topic": "Vector-Borne Diseases and Prevention",
                "sub_topic": "Diseases Spread by Insects",
                "detailed_content": "Vectors are organisms that transmit pathogens between hosts. Major vector-borne diseases: (1) Malaria — caused by Plasmodium (protozoan), spread by female Anopheles mosquito. Symptoms: high fever, chills, sweating, anaemia. Prevention: mosquito nets (especially insecticide-treated), eliminating stagnant water, indoor spraying, antimalarial drugs. (2) Dengue — caused by dengue virus, spread by Aedes aegypti mosquito (breeds in clean water, bites during day). Symptoms: high fever, severe headache, joint/muscle pain, rash. No specific cure; manage symptoms. (3) Filariasis (Elephantiasis) — caused by Wuchereria (nematode), spread by Culex mosquito. Causes swelling of limbs/genitals. (4) Kala-azar (Visceral leishmaniasis) — spread by sandfly. Prevention: eliminate breeding sites, use nets, wear covering clothes, use insect repellents, and keep surroundings clean.",
                "key_concepts": ["vector", "malaria", "dengue", "filariasis", "Anopheles", "Aedes", "Culex", "prevention"],
                "formulas": [],
                "examples": ["Anopheles: malaria (breeds in clean stagnant water, bites at night)", "Aedes: dengue (breeds in clean water, bites during day)", "Culex: filariasis (breeds in dirty water)"],
                "experiment": "Inspect your surroundings for mosquito breeding sites (stagnant water in pots, tyres, drains). Eliminate them and note the reduction in mosquito population over a week."
            },
            {
                "topic": "First Aid — Immediate Care for Emergencies",
                "sub_topic": "Life-Saving Techniques Before Medical Help",
                "detailed_content": "First aid is the immediate, temporary care given to an injured or sick person before professional medical help arrives. Principles: (1) Stay calm and ensure safety (scene and self). (2) Assess the situation (check responsiveness, breathing, bleeding). (3) Call for help (108 ambulance). (4) Provide care based on the condition. For bleeding: apply direct pressure with a clean cloth, raise the injured part, use a tourniquet only for severe limb bleeding. For burns: cool under running water (10-15 min), cover with clean cloth, do not apply ice/cream. For fractures: immobilise with a splint, apply cold pack, do not move the person. For choking: Heimlich manoeuvre (abdominal thrusts). For cardiac arrest: CPR (30 compressions : 2 breaths). For fainting: lay flat, raise legs. First aid can prevent worsening and save lives.",
                "key_concepts": ["first aid", "CPR", "bleeding", "burns", "fracture", "choking", "shock", "emergency"],
                "formulas": [],
                "examples": ["Bleeding: direct pressure + elevation", "Burn: cool water, no ice", "Cardiac arrest: CPR 30:2 at 100-120 compressions/min"],
                "experiment": "Practice CPR on a mannequin or cushion: place hands on lower half of chest, push hard and fast (100-120/min, 5-6 cm deep). Count aloud to maintain rhythm."
            }
        ]
    },
    {
        "id": 9,
        "title": "Food Production",
        "definitions": {
            "Agriculture": "The science and art of cultivating soil, growing crops, and raising livestock for food and other products.",
            "Crop": "Plants grown on a large scale for food, fibre, or other uses (e.g., wheat, rice, cotton).",
            "Kharif crop": "Crops sown in the rainy season (June-July) and harvested in autumn (e.g., rice, maize, soybean).",
            "Rabi crop": "Crops sown in winter (October-December) and harvested in spring (e.g., wheat, gram, mustard).",
            "Manure": "Organic matter (decomposed plant/animal waste) used to improve soil fertility.",
            "Fertiliser": "Chemical substances (e.g., urea, NPK) added to soil to supply nutrients for plant growth.",
            "Irrigation": "The artificial application of water to crops at regular intervals.",
            "Ploughing (Tilling)": "The process of loosening and turning the soil to prepare it for sowing.",
            "Sowing": "The process of placing seeds in the soil for germination and growth.",
            "Weeding": "The removal of unwanted plants (weeds) that compete with crops for nutrients, water, and light.",
            "Harvesting": "The process of gathering mature crops from the field.",
            "Threshing": "The separation of grain from the harvested crop (stalks and husk).",
            "Winnowing": "The separation of grain from chaff (light husk) by wind or blowing air.",
            "Storage": "The process of keeping harvested grains safe from moisture, insects, and rodents.",
            "Animal husbandry": "The branch of agriculture concerned with the care, breeding, and management of farm animals.",
            "Organic farming": "Farming without synthetic chemicals, using natural methods (manure, bio-pesticides, crop rotation)."
        },
        "key_concepts": {
            "crop_seasons_india": "Kharif (monsoon, Jun-Oct): rice, maize, cotton, soybean, groundnut. Rabi (winter, Oct-Mar): wheat, gram, pea, mustard, barley. Some crops are Zaid (summer): watermelon, cucumber, moong.",
            "agricultural_practices": "Soil preparation (ploughing) → Sowing → Adding manure/fertilisers → Irrigation → Weeding → Harvesting → Threshing → Winnowing → Storage.",
            "soil_preparation": "Ploughing loosens soil, allows air and water penetration, and brings nutrients to the surface. Levelling prevents soil erosion. Adding manure improves fertility and water retention.",
            "sowing_methods": "Traditional (by hand, broadcast) and modern (seed drill — places seeds at correct depth and spacing). Seed selection: healthy, disease-free, high-yielding varieties.",
            "irrigation_methods": "Traditional: moat (well), chain pump, sakia, dhenkli. Modern: sprinkler (simulates rain, good for uneven land) and drip (drops water at roots, saves water, ideal for orchards).",
            "manure_vs_fertiliser": "Manure: organic, improves soil structure, slow-acting, eco-friendly. Fertiliser: inorganic/chemical, fast-acting, specific nutrients (N, P, K), overuse harms soil and water.",
            "weeds_and_control": "Weeds (e.g., Xanthium, Parthenium) compete with crops. Control: manual (hand pulling, hoeing), mechanical, chemical (herbicides like 2,4-D), and biological (using natural enemies).",
            "harvesting_and_storage": "Harvest when crops mature (grains dry). Threshing separates grain (by machine or animals). Winnowing removes chaff. Storage: dry grains, store in gunny bags/jute, silos, or warehouses; use neem leaves/dried chili to repel insects.",
            "animal_husbandry": "Rearing farm animals (cattle, buffalo, goats, sheep, poultry, fish) for milk, meat, eggs, wool, and labour. Includes feeding, shelter, breeding, and disease control.",
            "green_revolution": "Introduction of high-yielding variety (HYV) seeds, chemical fertilisers, irrigation, and modern machinery (1960s-70s) dramatically increased food production in India.",
            "food_preservation": "Methods: drying, refrigeration, canning, freezing, salting, sugaring, pickling, and adding preservatives to prevent spoilage by microbes.",
            "sustainable_farming": "Organic farming, crop rotation, mixed farming, integrated pest management (IPM), and conservation tillage to maintain soil health and reduce environmental impact."
        },
        "notable_figures": [
            "Norman Borlaug (1914-2009) — 'father of the Green Revolution', developed high-yielding wheat varieties (Nobel Peace Prize 1970)",
            "M. S. Swaminathan (1925-2023) — Indian agronomist, led India's Green Revolution",
            "Jagadish Chandra Bose (1858-1937) — contributed to plant physiology and agriculture"
        ],
        "important_events": [
            "1960s-70s — The Green Revolution in India (M. S. Swaminathan, Norman Borlaug) dramatically increased food grain production",
            "Ancient times — Domestication of plants and animals began agriculture (~10,000 years ago)",
            "1970s — Introduction of drip and sprinkler irrigation systems"
        ],
        "worked_examples": [
            {"topic": "Crop seasons", "question": "What is the difference between Kharif and Rabi crops? Give examples.", "answer": "Kharif crops are sown in the monsoon (June-July) and harvested in autumn (e.g., rice, maize, cotton). Rabi crops are sown in winter (October-December) and harvested in spring (e.g., wheat, gram, mustard)."},
            {"topic": "Irrigation", "question": "Why is drip irrigation considered more efficient than flood irrigation?", "answer": "Drip irrigation delivers water drop-by-drop directly to the plant roots, minimising evaporation and runoff. It saves water (up to 70%), reduces weed growth, and is ideal for orchards and water-scarce areas."},
            {"topic": "Manure vs Fertiliser", "question": "Why is manure preferred over chemical fertilisers for long-term soil health?", "answer": "Manure is organic; it improves soil structure, water-holding capacity, and adds beneficial microorganisms. Chemical fertilisers give quick nutrients but overuse degrades soil, causes pollution, and reduces long-term fertility."},
            {"topic": "Storage", "question": "How should harvested grains be stored to prevent damage?", "answer": "Grains must be dried thoroughly to reduce moisture, then stored in clean, dry gunny bags, silos, or warehouses. Dried neem leaves or chili can be added to repel insects and pests."}
        ],
        "exercises": [
            {"question": "What is agriculture? List the main agricultural practices in order.", "answer": "Agriculture is the cultivation of crops and rearing of animals. Practices: soil preparation → sowing → adding manure/fertilisers → irrigation → weeding → harvesting → threshing → winnowing → storage."},
            {"question": "Differentiate between Kharif and Rabi crops with two examples each.", "answer": "Kharif: sown in monsoon (Jun-Jul), harvested in autumn. Examples: rice, maize. Rabi: sown in winter (Oct-Dec), harvested in spring. Examples: wheat, gram."},
            {"question": "What is the difference between manure and fertiliser?", "answer": "Manure: organic, improves soil structure, slow-acting, eco-friendly. Fertiliser: chemical, fast-acting, specific nutrients (NPK), overuse harms soil and water."},
            {"question": "Describe the sprinkler and drip systems of irrigation.", "answer": "Sprinkler: water is pumped through pipes and sprayed as rain over the field (good for uneven land). Drip: water drops directly onto roots through tubes (saves water, ideal for orchards)."},
            {"question": "What is weeding? How can weeds be controlled?", "answer": "Weeding is removing unwanted plants that compete with crops. Control: manual (hand/hoe), mechanical, chemical (herbicides), and biological (natural enemies)."},
            {"question": "What is the Green Revolution? Who led it in India?", "answer": "The Green Revolution (1960s-70s) introduced high-yielding variety seeds, chemical fertilisers, irrigation, and machinery, dramatically increasing food production. Led in India by M. S. Swaminathan."},
            {"question": "How are grains stored after harvesting?", "answer": "Grains are dried to reduce moisture, then stored in gunny bags, silos, or warehouses. Neem leaves or dried chili are added to repel insects and pests."},
            {"question": "What is animal husbandry? Name the products obtained from farm animals.", "answer": "Animal husbandry is the rearing of farm animals. Products: milk (cattle, buffalo), meat, eggs (poultry), wool (sheep), honey (bees), and labour (bullocks)."},
            {"question": "What is organic farming? State two advantages.", "answer": "Organic farming uses natural methods (manure, bio-pesticides, crop rotation) without synthetic chemicals. Advantages: eco-friendly, improves soil health, produces chemical-free food."},
            {"question": "Why is soil preparation (ploughing) important before sowing?", "answer": "Ploughing loosens the soil, allows air and water to penetrate, brings nutrients to the surface, and helps roots grow deep. It also mixes in manure and kills some pests."}
        ],
        "key_facts": [
            "Agriculture began about 10,000 years ago with the domestication of plants and animals.",
            "Rice is the staple food for more than half the world's population.",
            "The Green Revolution made India self-sufficient in food grains.",
            "Drip irrigation can save up to 70% of water compared to flood irrigation.",
            "Nitrogen (N), Phosphorus (P), and Potassium (K) are the three primary plant nutrients.",
            "Gunny bags allow grains to breathe, preventing moisture buildup and fungal growth.",
            "Crop rotation (e.g., legumes after cereals) restores soil nitrogen and reduces pests.",
            "Poultry farming produces eggs and meat; apiculture (beekeeping) produces honey.",
            "Overuse of chemical fertilisers causes water pollution (eutrophication).",
            "M. S. Swaminathan is called the 'father of the Green Revolution in India'."
        ],
        "enriched_topics": [
            {
                "topic": "The Green Revolution and Modern Agriculture",
                "sub_topic": "Transforming Food Production in India",
                "detailed_content": "The Green Revolution (1960s-1970s) was a period of dramatic increase in agricultural production in India, led by scientist M. S. Swaminathan and based on the work of Norman Borlaug (Nobel Peace Prize 1970). Key components: (1) High-Yielding Variety (HYV) seeds — dwarf wheat and rice varieties that produce more grain per plant. (2) Chemical fertilisers — N, P, K to supply nutrients. (3) Irrigation — tube wells, canals, and modern systems (sprinkler, drip) for reliable water. (4) Mechanisation — tractors, harvesters, threshers. (5) Pesticides and herbicides — to control pests and weeds. Results: India became self-sufficient in food grains, ending dependence on imports. Benefits: food security, higher farmer income. Drawbacks: soil degradation, water depletion, pesticide resistance, environmental pollution. Sustainable alternatives: organic farming, integrated nutrient management, conservation agriculture.",
                "key_concepts": ["Green Revolution", "HYV seeds", "fertilisers", "irrigation", "mechanisation", "food security", "sustainability"],
                "formulas": [],
                "examples": ["HYV wheat (Sonalika, Kalyan Sona) yielded 2-3x more than traditional varieties", "Tube wells provided reliable irrigation in Punjab, Haryana", "Drawback: groundwater depletion in Punjab"],
                "experiment": "Compare crop yield: grow wheat in two pots — one with manure, one with chemical fertiliser. Measure growth over 6 weeks. Discuss trade-offs between speed and soil health."
            },
            {
                "topic": "Irrigation Methods — Traditional and Modern",
                "sub_topic": "Supplying Water to Crops Efficiently",
                "detailed_content": "Irrigation is the artificial supply of water to crops. Traditional methods (still used in rural India): Moat (pulley system from wells), Chain pump (two-bladed chain lifts water), Sakia (water wheel), Dhenkli (lever-based well). These are labour-intensive and less efficient. Modern methods: (1) Sprinkler system — water is pumped through pipes and sprayed as rain through rotating nozzles. Ideal for uneven land, sandy soils, and lawns. Reduces water wastage. (2) Drip irrigation — water drips drop-by-drop directly at the root zone through tubes with emitters. Saves up to 70% water, reduces evaporation and weed growth, ideal for orchards, vineyards, and water-scarce regions. Drip is the most efficient method. Selection depends on crop type, soil, water availability, and cost.",
                "key_concepts": ["irrigation", "sprinkler", "drip", "water conservation", "traditional methods", "efficiency"],
                "formulas": [],
                "examples": ["Sprinkler: good for wheat, lawns, uneven land", "Drip: ideal for orchards, grapes, vegetables in dry areas", "Traditional: moat, dhenkli — still used in villages"],
                "experiment": "Set up a simple drip irrigation model: a bottle with small holes at the bottom, placed near a plant. Compare water usage and plant health with a plant watered by pouring (flood method) over 2 weeks."
            },
            {
                "topic": "Soil Health and Sustainable Farming",
                "sub_topic": "Maintaining Fertility for Future Generations",
                "detailed_content": "Soil health is critical for sustainable food production. Practices that maintain soil fertility: (1) Manure and compost — organic matter improves structure, water retention, and adds nutrients slowly. (2) Crop rotation — growing different crops in sequence (e.g., legumes after cereals) restores nitrogen (legume root nodules fix N2) and breaks pest cycles. (3) Mixed farming — combining crops and livestock (manure from animals enriches soil). (4) Contour ploughing and terracing — prevent soil erosion on slopes. (5) Reduced tillage — minimises soil disturbance, preserves structure. (6) Integrated Pest Management (IPM) — uses biological controls (natural predators), crop rotation, and minimal chemicals. Problems from poor practices: soil erosion, salinisation (from over-irrigation), nutrient depletion, chemical pollution. Organic farming avoids synthetic chemicals, using bio-fertilisers (Rhizobium, blue-green algae) and bio-pesticides (neem).",
                "key_concepts": ["soil health", "manure", "crop rotation", "legumes", "nitrogen fixation", "erosion", "organic farming", "IPM"],
                "formulas": [],
                "examples": ["Legume rotation: pea/bean after wheat restores nitrogen", "Terracing on hills prevents erosion", "Neem cake as bio-fertiliser and pest repellent"],
                "experiment": "Grow a cereal (wheat) in one pot and a legume (gram) in another. After harvest, test soil nitrogen. The legume pot will have higher nitrogen due to Rhizobium fixation in root nodules."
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
        "subject": "Biology",
        "class": 8,
        "board": "ICSE",
        "textbook": "Concise Biology - Selina Publishers",
        "academic_year": "2026-27",
        "total_chapters": len(CHAPTERS),
        "description": "Comprehensive ICSE Class 8 Biology dataset covering plant and human biology, ecosystems, and food production."
    },
    "chapters": CHAPTERS
}

# Write JSON
json_path = OUT / "icse_class8_biology_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print(f"Written: {json_path} ({json_path.stat().st_size} bytes)")

# Write RAG CSV (granular rows from definitions, key_concepts, examples, exercises, facts)
csv_path = OUT / "icse_class8_biology_rag.csv"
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
enr_path = OUT / "icse_class8_biology_enriched_rag.csv"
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

print(f"\nDone! Built ICSE Class 8 Biology dataset with {len(CHAPTERS)} chapters.")
