#!/usr/bin/env python3
"""
Build ICSE Class 9 Biology dataset in the same format as Class 6/7/8.
Generates:
  - class9/biology/icse_class9_biology_complete.json
  - class9/biology/icse_class9_biology_rag.csv
  - class9/biology/icse_class9_biology_enriched_rag.csv

ICSE Class 9 Biology (Concise Biology - Selina Publishers) Chapters:
1. Biology - An Introduction
2. Basic Biology (Cell and Tissues)
3. Flowering Plants
4. Plant Physiology
5. Diversity in Living Organisms
6. Human Anatomy and Physiology
7. Health and Hygiene
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class9/biology")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "Biology - An Introduction",
        "definitions": {
            "Biology": "The branch of science that deals with the study of living organisms, their structure, function, growth, evolution, and distribution.",
            "Zoology": "The branch of biology that studies animals.",
            "Botany": "The branch of biology that studies plants.",
            "Microbiology": "The study of microorganisms (bacteria, viruses, fungi, protozoa) that are too small to be seen with the naked eye.",
            "Genetics": "The branch of biology dealing with heredity and variation in organisms.",
            "Ecology": "The study of the relationships between organisms and their environment.",
            "Anatomy": "The study of the internal structure of organisms.",
            "Physiology": "The study of the functions and processes of living organisms.",
            "Morphology": "The study of the external form and structure of organisms.",
            "Taxonomy": "The science of classification of organisms based on similarities and differences.",
            "Heredity": "The transmission of characters (traits) from parents to offspring.",
            "Variation": "The differences in traits among individuals of the same species.",
            "Cell": "The smallest structural and functional unit of all living organisms.",
            "Organism": "A living individual capable of carrying out life processes independently.",
            "Applied Biology": "The practical application of biological knowledge to solve real-world problems (medicine, agriculture, industry).",
            "Biotechnology": "The use of living organisms or biological processes to develop products and technologies for human benefit."
        },
        "key_concepts": {
            "branches_of_biology": "Major branches: Botany (plants), Zoology (animals), Microbiology (microbes), Genetics (heredity), Ecology (environment), Anatomy (structure), Physiology (function).",
            "scope_of_biology": "Biology covers all living things from microscopic bacteria to giant whales and redwood trees, across all ecosystems on Earth.",
            "importance_of_biology": "Biology helps in: medicine and healthcare, agriculture and food production, environmental conservation, biotechnology, understanding ourselves and other life forms.",
            "characteristics_of_living_beings": "Living things show: nutrition, respiration, excretion, growth, reproduction, response to stimuli, movement, and metabolism.",
            "difference_living_nonliving": "Living organisms grow, reproduce, respire, respond to stimuli, and have metabolism. Non-living things do not.",
            "levels_of_organization": "Cell -> Tissue -> Organ -> Organ system -> Organism. This hierarchy applies to complex multicellular organisms.",
            "biology_and_society": "Biology contributes to solving global challenges: disease control, food security, climate change, biodiversity conservation, and sustainable development.",
            "history_of_biology": "Aristotle (384-322 BC) - 'Father of Biology'; Carl Linnaeus (1707-1778) - Father of Taxonomy; Gregor Mendel (1822-1884) - Father of Genetics; Charles Darwin (1809-1882) - Theory of Evolution."
        },
        "notable_figures": [
            "Aristotle (384-322 BC) - 'Father of Biology', classified animals based on habitat and structure",
            "Carl Linnaeus (1707-1778) - 'Father of Taxonomy', developed binomial nomenclature system",
            "Gregor Mendel (1822-1884) - 'Father of Genetics', discovered laws of inheritance through pea plant experiments",
            "Charles Darwin (1809-1882) - proposed the Theory of Evolution by Natural Selection",
            "Robert Hooke (1635-1703) - discovered and named the 'cell' in cork (1665)",
            "Antonie van Leeuwenhoek (1632-1723) - 'Father of Microbiology', first to observe living cells and microorganisms",
            "Louis Pasteur (1822-1895) - germ theory of disease, pasteurization, vaccines",
            "Alexander Fleming (1881-1955) - discovered penicillin (first antibiotic) in 1928"
        ],
        "important_events": [
            "1665 - Robert Hooke published 'Micrographia', describing cells in cork",
            "1674 - Leeuwenhoek first observed living cells (bacteria, protozoa) using his microscope",
            "1735 - Linnaeus published 'Systema Naturae', founding modern taxonomy",
            "1859 - Darwin published 'On the Origin of Species', introducing natural selection",
            "1866 - Mendel presented his laws of inheritance to the Natural History Society of Brno",
            "1928 - Fleming discovered penicillin, revolutionizing medicine",
            "1953 - Watson and Crick discovered the double-helix structure of DNA"
        ],
        "worked_examples": [
            {"topic": "Branches of Biology", "question": "Which branch of biology would you study to understand how genes are passed from parents to children?", "answer": "Genetics - it deals with heredity and the transmission of traits from parents to offspring."},
            {"topic": "Characteristics of Life", "question": "A stone does not grow, but a crystal does. Is a crystal a living organism? Give a reason.", "answer": "No. A crystal grows by accumulation of material on its surface (external growth), but it does not show other life processes like respiration, reproduction, or metabolism. Growth alone is not sufficient to define life."},
            {"topic": "Levels of Organization", "question": "Arrange the following in the correct order of organization: organ, cell, organ system, tissue.", "answer": "Cell -> Tissue -> Organ -> Organ system. Cells form tissues, tissues form organs, and organs work together in organ systems."},
            {"topic": "Applied Biology", "question": "How has biology helped in improving agriculture?", "answer": "Biology has contributed through: development of high-yielding crop varieties (hybrids, GMOs), biological pest control, understanding soil nutrients, plant breeding, and disease-resistant crops."}
        ],
        "exercises": [
            {"question": "Define Biology and name its two main branches.", "answer": "Biology is the study of living organisms. Its two main branches are Botany (plants) and Zoology (animals)."},
            {"question": "List any four characteristics of living beings.", "answer": "Nutrition, respiration, excretion, growth, reproduction, response to stimuli, movement, and metabolism (any four)."},
            {"question": "What is the difference between anatomy and physiology?", "answer": "Anatomy studies the internal structure of organisms; physiology studies the functions and processes of living organisms."},
            {"question": "Who is known as the 'Father of Taxonomy'? What did he contribute?", "answer": "Carl Linnaeus. He developed the binomial nomenclature system for naming organisms and classified them based on shared characteristics."},
            {"question": "What is biotechnology? Give one example of its application.", "answer": "Biotechnology uses living organisms or biological processes to develop products. Example: using bacteria to produce insulin for diabetes treatment."},
            {"question": "Differentiate between heredity and variation.", "answer": "Heredity is the transmission of traits from parents to offspring. Variation refers to the differences in traits among individuals of the same species."},
            {"question": "Why is biology important in daily life? Give three reasons.", "answer": "Biology helps in: (1) understanding health and disease, (2) improving food production through agriculture, (3) conserving the environment and biodiversity."},
            {"question": "What is the smallest unit of life? Justify your answer.", "answer": "The cell. It is the smallest structure that can carry out all life processes independently and is the basic structural and functional unit of all organisms."},
            {"question": "Name the scientist who discovered penicillin and the year.", "answer": "Alexander Fleming discovered penicillin in 1928."},
            {"question": "What is ecology? Why is it important?", "answer": "Ecology is the study of relationships between organisms and their environment. It is important for understanding ecosystems, conservation, and maintaining ecological balance."}
        ],
        "key_facts": [
            "The word 'Biology' comes from Greek: 'bios' (life) + 'logos' (study).",
            "Aristotle wrote 'Historia Animalium', one of the first comprehensive works on biology.",
            "There are estimated to be 8.7 million species on Earth, of which about 1.2 million have been described.",
            "The human body contains approximately 37.2 trillion cells.",
            "The largest known cell is the ostrich egg; the smallest is a mycoplasma bacterium.",
            "Biology intersects with many fields: biochemistry, biophysics, bioinformatics, and biomedical engineering.",
            "The term 'cell' was coined by Robert Hooke because the cork compartments resembled monk's cells (rooms).",
            "Modern biology is driven by discoveries in molecular biology, genomics, and biotechnology."
        ],
        "enriched_topics": [
            {
                "topic": "The Scope and Diversity of Biology",
                "sub_topic": "Understanding the Breadth of Life Sciences",
                "detailed_content": "Biology encompasses the study of all living organisms, from microscopic bacteria to the largest whales. It is divided into numerous specialized branches based on the type of organism (Botany, Zoology, Microbiology), the level of organization (Cell biology, Anatomy, Physiology), or the approach (Genetics, Ecology, Evolution). Each branch contributes to our understanding of life. For example, molecular biology studies life at the molecular level (DNA, proteins), while ecology examines interactions at the ecosystem level. Biology is not isolated; it connects with chemistry (biochemistry), physics (biophysics), and mathematics (biostatistics, bioinformatics). This interdisciplinary nature makes biology central to solving global challenges like disease, hunger, and environmental degradation.",
                "key_concepts": ["branches of biology", "specialization", "interdisciplinary", "molecular biology", "ecology", "evolution"],
                "formulas": [],
                "examples": ["Medical biology applies knowledge to diagnose and treat diseases", "Agricultural biology improves crop yields and pest resistance", "Conservation biology protects endangered species and habitats"],
                "experiment": "Observe pond water under a microscope to see diverse microorganisms (amoeba, paramecium, algae) - demonstrating the diversity of life at the microscopic level."
            },
            {
                "topic": "Characteristics of Living Organisms",
                "sub_topic": "What Distinguishes Living from Non-Living",
                "detailed_content": "Living organisms share a set of defining characteristics: (1) Nutrition - obtaining and using food for energy and growth; (2) Respiration - releasing energy from food; (3) Excretion - removing metabolic waste; (4) Growth - permanent increase in size and complexity; (5) Reproduction - producing offspring; (6) Response to stimuli - reacting to changes in the environment; (7) Movement - change in position of the whole organism or parts; (8) Metabolism - the sum of all chemical reactions in the body. Non-living things may show one or two of these (e.g., a crystal 'grows', a car 'moves'), but only living organisms display ALL of them together. Metabolism is considered the most fundamental characteristic - even single-celled organisms carry out thousands of metabolic reactions every second.",
                "key_concepts": ["nutrition", "respiration", "excretion", "growth", "reproduction", "stimuli", "metabolism", "life processes"],
                "formulas": [],
                "examples": ["A plant bends toward light (response to stimuli)", "Humans exhale CO2 (excretion and respiration)", "Bacteria divide to form two cells (reproduction)"],
                "experiment": "Place a potted plant near a window. After a few days, observe that the shoot bends toward the light (phototropism) - demonstrating response to stimuli."
            },
            {
                "topic": "History and Development of Biology",
                "sub_topic": "Key Milestones in Biological Discovery",
                "detailed_content": "Biology has evolved over millennia. Ancient civilizations (Egypt, India, China) had practical knowledge of plants and animals. Aristotle (384-322 BC) systematically classified organisms and is called the 'Father of Biology'. During the Renaissance, the invention of the microscope (1665) by Robert Hooke and Antonie van Leeuwenhoek opened the world of cells and microorganisms. Carl Linnaeus (1735) established the system of binomial nomenclature still used today. In the 19th century, Darwin's theory of evolution (1859) and Mendel's laws of inheritance (1866) provided frameworks for understanding diversity and heredity. The 20th century saw the discovery of DNA structure (1953), the development of antibiotics, and the rise of molecular biology and biotechnology. Today, genomics, CRISPR gene editing, and synthetic biology are pushing the frontiers of life sciences.",
                "key_concepts": ["Aristotle", "Linnaeus", "Darwin", "Mendel", "DNA", "evolution", "genetics", "biotechnology"],
                "formulas": [],
                "examples": ["Linnaeus's binomial nomenclature: Homo sapiens (genus + species)", "Darwin's finches on the Galapagos Islands demonstrated natural selection", "CRISPR-Cas9 allows precise gene editing in modern biotechnology"],
                "experiment": "Study the fossil record or model of evolutionary tree to understand how species have changed over millions of years."
            }
        ]
    },
    {
        "id": 2,
        "title": "Basic Biology (Cell and Tissues)",
        "definitions": {
            "Cell": "The smallest structural and functional unit of all living organisms, capable of independent life.",
            "Protoplasm": "The living, jelly-like substance within a cell, consisting of cytoplasm and nucleoplasm. It is the physical basis of life.",
            "Cell theory": "The principle that all living organisms are composed of cells, the cell is the basic unit of life, and all cells arise from pre-existing cells.",
            "Prokaryotic cell": "A cell without a true nucleus or membrane-bound organelles (e.g., bacteria, blue-green algae).",
            "Eukaryotic cell": "A cell with a true nucleus enclosed by a nuclear membrane and membrane-bound organelles (e.g., plant and animal cells).",
            "Plasma membrane": "The thin, flexible, semi-permeable membrane that surrounds the cell, controlling the entry and exit of substances.",
            "Cell wall": "The rigid, non-living outer layer found in plant cells, made of cellulose, providing shape and protection.",
            "Cytoplasm": "The jelly-like substance between the plasma membrane and nucleus, containing organelles and cell inclusions.",
            "Nucleus": "The control center of the cell, containing genetic material (DNA) and regulating cell activities.",
            "Chromosomes": "Thread-like structures in the nucleus made of DNA and proteins, carrying genetic information (genes).",
            "Gene": "A segment of DNA that codes for a specific protein or trait; the basic unit of heredity.",
            "Mitochondria": "Double-membrane organelles that produce energy (ATP) through cellular respiration; the 'powerhouse of the cell'.",
            "Ribosomes": "Small organelles that synthesize proteins; found free in cytoplasm or attached to rough ER.",
            "Endoplasmic Reticulum (ER)": "A network of membrane-bound tubes and sacs; Rough ER (with ribosomes) synthesizes proteins, Smooth ER synthesizes lipids.",
            "Golgi apparatus": "Stacks of membrane-bound sacs that modify, package, and secrete cellular products; the 'delivery system' of the cell.",
            "Lysosome": "Membrane-bound vesicles containing digestive enzymes; the 'suicidal bag' that breaks down waste and foreign material.",
            "Plastids": "Double-membrane organelles found only in plant cells; include chloroplasts (photosynthesis), chromoplasts (pigments), and leucoplasts (storage).",
            "Chloroplast": "A plastid containing chlorophyll, where photosynthesis occurs in plant cells.",
            "Vacuole": "A membrane-bound sac for storage of water, nutrients, and waste; large in plant cells, small in animal cells.",
            "Centrosome": "An organelle near the nucleus in animal cells that organizes microtubules and aids in cell division.",
            "Tissue": "A group of similar cells working together to perform a specific function.",
            "Meristematic tissue": "Plant tissue with actively dividing cells, responsible for growth (found at tips of roots and shoots).",
            "Permanent tissue": "Plant tissue with cells that have lost the power of division and are specialized for specific functions.",
            "Epithelial tissue": "Animal tissue that covers body surfaces and lines internal organs (protection, absorption, secretion).",
            "Connective tissue": "Animal tissue that connects and supports other tissues (blood, bone, cartilage, fat).",
            "Muscular tissue": "Animal tissue specialized for contraction and movement.",
            "Nervous tissue": "Animal tissue that transmits nerve impulses; found in the brain, spinal cord, and nerves."
        },
        "key_concepts": {
            "cell_theory_points": "Three tenets: (1) All living organisms are made of one or more cells, (2) The cell is the basic unit of structure and function, (3) All cells arise from pre-existing cells (Omnis cellula e cellula - Rudolf Virchow, 1855).",
            "prokaryotic_vs_eukaryotic": "Prokaryotes: no true nucleus (nucleoid region), no membrane-bound organelles, smaller (1-10 um), e.g., bacteria. Eukaryotes: true nucleus, membrane-bound organelles, larger (10-100 um), e.g., plants, animals, fungi.",
            "plant_vs_animal_cell": "Plant cells have: cell wall, chloroplasts, large central vacuole, rectangular shape. Animal cells have: no cell wall, no chloroplasts, small/numerous vacuoles, centrosomes, rounded shape.",
            "plasma_membrane_structure": "Fluid mosaic model: phospholipid bilayer with embedded proteins. Semi-permeable - allows selective passage of substances. Functions: protection, transport, cell recognition, communication.",
            "nucleus_function": "Controls all cell activities, stores DNA, directs protein synthesis, contains nucleolus (produces ribosomes). Nuclear pores allow transport between nucleus and cytoplasm.",
            "mitochondria_function": "Site of aerobic respiration; converts glucose into ATP (energy currency). Has its own DNA and ribosomes. More numerous in active cells (muscle, liver).",
            "organelle_functions": "Ribosomes -> protein synthesis; ER -> transport and synthesis; Golgi -> packaging and secretion; Lysosomes -> digestion and waste removal; Plastids -> photosynthesis and storage.",
            "plant_tissues_types": "Meristematic (dividing) -> Apical (tips), Lateral (girth), Intercalary (nodes). Permanent: Simple (parenchyma, collenchyma, sclerenchyma), Complex (xylem, phloem).",
            "animal_tissues_types": "Epithelial (covering), Connective (support: blood, bone, cartilage, areolar, adipose), Muscular (skeletal, smooth, cardiac), Nervous (impulse transmission).",
            "cell_size_range": "Smallest: Mycoplasma (0.1-0.3 um). Largest: Ostrich egg (15 cm). Human cells: 10-100 um. Neurons can be over 1 meter long.",
            "diffusion_osmosis": "Diffusion: movement of molecules from high to low concentration. Osmosis: diffusion of water across a semi-permeable membrane from dilute to concentrated solution."
        },
        "notable_figures": [
            "Robert Hooke (1635-1703) - discovered and named the cell (1665)",
            "Antonie van Leeuwenhoek (1632-1723) - first to observe living cells and microorganisms",
            "Matthias Schleiden (1804-1881) - proposed that all plants are made of cells (1838)",
            "Theodor Schwann (1810-1882) - proposed that all animals are made of cells (1839)",
            "Rudolf Virchow (1821-1902) - 'All cells come from pre-existing cells' (1855)",
            "Camillo Golgi (1843-1926) - discovered the Golgi apparatus (1898)",
            "James Watson & Francis Crick (1953) - discovered DNA double-helix structure"
        ],
        "important_events": [
            "1665 - Robert Hooke observed cork cells and coined the term 'cell'",
            "1674 - Leeuwenhoek observed living cells (bacteria, protozoa) under his microscope",
            "1838 - Schleiden proposed that all plants are composed of cells",
            "1839 - Schwann extended cell theory to animals",
            "1855 - Virchow stated 'Omnis cellula e cellula' (all cells from cells)",
            "1898 - Camillo Golgi discovered the Golgi apparatus",
            "1931 - Ernst Ruska and Max Knoll built the first electron microscope, revealing ultrastructure of cells"
        ],
        "worked_examples": [
            {"topic": "Cell Theory", "question": "Who proposed that all cells arise from pre-existing cells?", "answer": "Rudolf Virchow (1855). His statement 'Omnis cellula e cellula' completed the cell theory."},
            {"topic": "Plant vs Animal Cell", "question": "Name three structures found in plant cells but not in animal cells.", "answer": "Cell wall, chloroplasts, and a large central vacuole are found in plant cells but absent in animal cells."},
            {"topic": "Organelles", "question": "Why are mitochondria called the 'powerhouse of the cell'?", "answer": "Mitochondria produce ATP (adenosine triphosphate) through aerobic respiration, providing energy for all cellular activities."},
            {"topic": "Tissues", "question": "Which plant tissue is responsible for increasing the girth (width) of a stem?", "answer": "Lateral meristem (cambium) is responsible for secondary growth, increasing the girth of stems and roots."},
            {"topic": "Membrane Transport", "question": "What happens to a red blood cell placed in a concentrated salt solution?", "answer": "Water leaves the cell by osmosis (exosmosis), causing the cell to shrink (crenation)."}
        ],
        "exercises": [
            {"question": "State the three components of the cell theory.", "answer": "1. All living organisms are composed of one or more cells. 2. The cell is the basic unit of structure and function in living organisms. 3. All cells arise from pre-existing cells."},
            {"question": "Differentiate between prokaryotic and eukaryotic cells.", "answer": "Prokaryotic: no true nucleus (nucleoid), no membrane-bound organelles, smaller size, e.g., bacteria. Eukaryotic: true nucleus with nuclear membrane, membrane-bound organelles, larger size, e.g., plant and animal cells."},
            {"question": "Name the organelle known as the 'suicidal bag' of the cell. Why?", "answer": "Lysosome. It contains digestive enzymes that can break down the cell's own components if the cell is damaged or old (autolysis)."},
            {"question": "What is the function of the plasma membrane?", "answer": "It controls the entry and exit of substances (semi-permeable), protects the cell, maintains cell shape, and enables cell recognition and communication."},
            {"question": "List the types of meristematic tissue and their locations.", "answer": "Apical meristem (tips of roots and shoots - length growth), Lateral meristem (sides of stems and roots - girth growth), Intercalary meristem (base of leaves/internodes - regrowth after cutting)."},
            {"question": "Name the four types of animal tissues and give one function of each.", "answer": "Epithelial (protection/absorption), Connective (support/transport - blood, bone), Muscular (contraction/movement), Nervous (impulse transmission)."},
            {"question": "Why do plant cells need a cell wall but animal cells do not?", "answer": "Plant cells need a rigid cell wall for structural support, protection, and to withstand turgor pressure. Animal cells rely on the extracellular matrix and skeletal system for support."},
            {"question": "What is the difference between diffusion and osmosis?", "answer": "Diffusion is the movement of any molecules from high to low concentration. Osmosis is specifically the movement of water molecules across a semi-permeable membrane from dilute to concentrated solution."},
            {"question": "Describe the structure and function of the nucleus.", "answer": "The nucleus is bounded by a double nuclear membrane with pores. It contains chromatin (DNA + proteins) and a nucleolus. It controls cell activities, stores genetic information, and directs protein synthesis."},
            {"question": "What are the three types of muscular tissue? Where is each found?", "answer": "Skeletal (voluntary, attached to bones), Smooth (involuntary, in walls of organs like stomach, intestines, blood vessels), Cardiac (involuntary, only in the heart)."}
        ],
        "key_facts": [
            "The human body has about 200 different types of cells.",
            "A typical eukaryotic cell is 10-100 um in diameter.",
            "Red blood cells lack a nucleus in mammals (to carry more hemoglobin).",
            "Nerve cells (neurons) can be over 1 meter long but are very thin.",
            "Chloroplasts contain their own DNA and can replicate independently.",
            "The nucleus contains about 2 meters of DNA packed into a space ~6 um wide.",
            "Ostrich egg yolk is the largest single cell visible to the naked eye.",
            "Mycoplasma (0.1 um) is the smallest known cell.",
            "Plant parenchyma cells can regain the ability to divide (dedifferentiation).",
            "Cardiac muscle cells are branched and connected by intercalated discs."
        ],
        "enriched_topics": [
            {
                "topic": "The Cell: Structure and Function",
                "sub_topic": "Understanding the Basic Unit of Life",
                "detailed_content": "The cell is the fundamental unit of all living organisms. It was first observed by Robert Hooke in 1665 in thin slices of cork. The cell theory, developed by Schleiden, Schwann, and Virchow, states that all organisms are made of cells, the cell is the basic unit of life, and all cells come from pre-existing cells. Cells are of two types: prokaryotic (no true nucleus, e.g., bacteria) and eukaryotic (true nucleus, e.g., plants, animals). A eukaryotic cell consists of the plasma membrane (controls transport), cytoplasm (site of metabolic reactions), and nucleus (control center with DNA). Organelles perform specialized functions: mitochondria (energy), ribosomes (proteins), ER (transport/synthesis), Golgi (packaging), lysosomes (digestion), and in plants, chloroplasts (photosynthesis) and a cell wall (support). The fluid mosaic model describes the plasma membrane as a phospholipid bilayer with embedded proteins, allowing selective permeability.",
                "key_concepts": ["cell theory", "prokaryotic", "eukaryotic", "organelles", "plasma membrane", "nucleus", "mitochondria", "chloroplast"],
                "formulas": [],
                "examples": ["Muscle cells have many mitochondria for energy", "Palisade cells in leaves have many chloroplasts for photosynthesis", "Red blood cells lack nuclei to carry more oxygen"],
                "experiment": "Prepare a wet mount of onion epidermis and observe under a microscope. Stain with iodine to see the cell wall, cytoplasm, and nucleus clearly."
            },
            {
                "topic": "Plant and Animal Tissues",
                "sub_topic": "How Cells Work Together in Multicellular Organisms",
                "detailed_content": "In multicellular organisms, cells are organized into tissues - groups of similar cells performing a common function. Plant tissues are of two main types: meristematic (actively dividing, responsible for growth) and permanent (specialized, non-dividing). Meristems are located at apices (apical - length), sides (lateral - girth), and nodes (intercalary - regrowth). Permanent tissues include simple (parenchyma - storage/photosynthesis, collenchyma - flexibility, sclerenchyma - strength) and complex (xylem - water conduction, phloem - food conduction). Animal tissues are of four types: epithelial (covering and lining - protection, absorption, secretion), connective (support and transport - blood, bone, cartilage, adipose, areolar), muscular (contraction and movement - skeletal, smooth, cardiac), and nervous (impulse transmission - neurons and glial cells). Each tissue type is adapted to its specific role in the organism.",
                "key_concepts": ["meristematic tissue", "permanent tissue", "xylem", "phloem", "epithelial", "connective", "muscular", "nervous"],
                "formulas": [],
                "examples": ["Xylem vessels are dead, hollow tubes for water transport", "Blood is a connective tissue with liquid matrix (plasma)", "Skeletal muscle is voluntary; smooth muscle is involuntary"],
                "experiment": "Prepare slides of onion root tip (meristematic tissue) and observe dividing cells; compare with a slide of blood smear (connective tissue) to see different cell types."
            },
            {
                "topic": "Membrane Transport: Diffusion and Osmosis",
                "sub_topic": "How Substances Move In and Out of Cells",
                "detailed_content": "Cells exchange materials with their environment through the plasma membrane. Diffusion is the passive movement of molecules from a region of higher concentration to lower concentration (e.g., oxygen entering cells, CO2 leaving). Osmosis is the diffusion of water across a semi-permeable membrane from a dilute (hypotonic) solution to a concentrated (hypertonic) solution. In a hypotonic solution, animal cells swell and may burst (lysis); plant cells become turgid (cell wall prevents bursting). In a hypertonic solution, animal cells shrink (crenation); plant cells undergo plasmolysis (cytoplasm shrinks from cell wall). In an isotonic solution, there is no net water movement. These processes are vital for: nutrient uptake, waste removal, water balance, and maintaining cell turgor in plants. Active transport (requiring energy/ATP) moves substances against the concentration gradient, e.g., sodium-potassium pump in nerve cells.",
                "key_concepts": ["diffusion", "osmosis", "semi-permeable membrane", "hypertonic", "hypotonic", "isotonic", "turgor", "plasmolysis", "active transport"],
                "formulas": [],
                "examples": ["Root hairs absorb water by osmosis from soil", "Salting food preserves it by creating a hypertonic environment that kills bacteria", "Active transport moves glucose into intestinal cells against the gradient"],
                "experiment": "Place potato strips in distilled water (become turgid) and in concentrated salt solution (become flaccid) to demonstrate osmosis."
            }
        ]
    },
    {
        "id": 3,
        "title": "Flowering Plants",
        "definitions": {
            "Flower": "The reproductive structure of angiosperms (flowering plants), containing male and/or female reproductive organs.",
            "Bisexual flower": "A flower containing both male (stamens) and female (pistil) reproductive organs.",
            "Unisexual flower": "A flower containing only male OR only female reproductive organs.",
            "Complete flower": "A flower with all four whorls: calyx (sepals), corolla (petals), androecium (stamens), and gynoecium (pistil).",
            "Incomplete flower": "A flower missing one or more of the four whorls.",
            "Calyx": "The outermost whorl of a flower, made of sepals; protects the flower in bud stage.",
            "Corolla": "The second whorl, made of petals; attracts pollinators with color and scent.",
            "Androecium": "The male whorl of a flower, consisting of stamens (anther + filament).",
            "Gynoecium": "The female whorl of a flower, consisting of one or more carpels (pistils).",
            "Stamen": "The male reproductive organ of a flower, consisting of an anther (produces pollen) and a filament (stalk).",
            "Pistil (Carpel)": "The female reproductive organ, consisting of stigma (receives pollen), style (stalk), and ovary (contains ovules).",
            "Pollen grain": "A small structure produced in the anther, containing the male gametes (sperm cells).",
            "Ovule": "The structure inside the ovary that contains the female gamete (egg cell); develops into a seed after fertilization.",
            "Pollination": "The transfer of pollen grains from the anther to the stigma of a flower.",
            "Self-pollination": "Pollination within the same flower or between flowers on the same plant.",
            "Cross-pollination": "Pollination between flowers on different plants of the same species.",
            "Fertilization": "The fusion of a male gamete (from pollen) with a female gamete (egg) to form a zygote.",
            "Double fertilization": "A unique process in angiosperms where one sperm fuses with the egg (forming zygote) and another fuses with two polar nuclei (forming endosperm).",
            "Fruit": "A mature ovary that contains seeds; protects and aids in seed dispersal.",
            "Seed": "A mature ovule containing an embryo, stored food, and a seed coat; the unit of propagation.",
            "Inflorescence": "The arrangement of flowers on a plant (e.g., raceme, cyme, head, spike).",
            "Placentation": "The arrangement of ovules within the ovary (e.g., marginal, axile, parietal, free-central).",
            "Pollinators": "Agents that transfer pollen, including insects (bees, butterflies), wind, water, and animals (birds, bats).",
            "Stigma": "The sticky tip of the pistil that receives and traps pollen grains.",
            "Style": "The stalk connecting the stigma to the ovary; pollen tube grows through it to reach the ovule."
        },
        "key_concepts": {
            "flower_whorls": "Four whorls from outside to inside: Calyx (sepals - protection), Corolla (petals - attract pollinators), Androecium (stamens - male), Gynoecium (pistil - female).",
            "self_vs_cross_pollination": "Self-pollination: within same flower/plant; advantages - no pollinators needed, preserves traits; disadvantages - less variation. Cross-pollination: between different plants; advantages - genetic variation, healthier offspring; disadvantages - depends on pollinators, wasteful.",
            "pollination_agents": "Entomophily (insects - bright petals, nectar, scent), Anemophily (wind - light pollen, no scent, large stigma), Hydrophily (water - pollen floats), Ornithophily (birds - red flowers, copious nectar), Chiropterophily (bats - night-blooming, strong scent).",
            "pollen_pistil_interaction": "Pollen lands on stigma -> germinates -> pollen tube grows through style -> enters ovary -> reaches ovule -> releases two sperm cells into embryo sac.",
            "double_fertilization": "Unique to angiosperms: (1) Syngamy - one sperm + egg -> zygote (2n); (2) Triple fusion - one sperm + two polar nuclei -> primary endosperm nucleus (3n) -> endosperm (food for embryo).",
            "post_fertilization_changes": "After fertilization: ovule -> seed, ovary -> fruit, zygote -> embryo, endosperm -> food storage, sepals/petals/stamens wither and fall off.",
            "seed_structure": "Dicot seed (e.g., bean): two cotyledons (food storage), plumule (future shoot), radicle (future root), seed coat. Monocot seed (e.g., maize): one cotyledon (scutellum), endosperm (food), plumule, radicle, seed coat + fruit wall.",
            "placentation_types": "Marginal (pea - ovules along ventral suture), Axile (tomato - ovules on central axis), Parietal (mustard - ovules on ovary wall), Free-central (Dianthus - ovules on central column), Basal (sunflower - ovule at base).",
            "inflorescence_types": "Raceme (flowers on pedicels along an elongated axis - mustard), Cyme (branching with terminal flower - begonia), Spike (sessile flowers on axis - wheat), Head/Capitulum (dense cluster - sunflower), Umbel (flowers from a common point - onion).",
            "adaptation_features": "Wind-pollinated flowers: small, no petals, light dry pollen, large feathery stigma. Insect-pollinated: large, colorful, scented, nectar, sticky pollen."
        },
        "notable_figures": [
            "Christian Konrad Sprengel (1750-1816) - discovered the role of insects in pollination",
            "Karl Ernst von Baer (1792-1876) - discovered the mammalian ovum and described fertilization",
            "Hans Winkler (1877-1945) - coined the term 'genomics' and studied plant genetics",
            "Gregor Mendel (1822-1884) - studied inheritance using pea plant flowers"
        ],
        "important_events": [
            "1793 - Sprengel published 'Das entdeckte Geheimnis der Natur', describing insect pollination",
            "1876 - Mendel's work on hybridization of pea plants was rediscovered (by de Vries, Correns, von Tschermak)",
            "1898 - Double fertilization was discovered by S.G. Nawaschin and L. Guignard in angiosperms"
        ],
        "worked_examples": [
            {"topic": "Flower Structure", "question": "What is the difference between a complete and an incomplete flower? Give an example of each.", "answer": "A complete flower has all four whorls (calyx, corolla, androecium, gynoecium) - e.g., mustard. An incomplete flower is missing one or more whorls - e.g., cucumber (unisexual, missing either stamens or pistil)."},
            {"topic": "Pollination", "question": "Name two adaptations of wind-pollinated flowers.", "answer": "1. Small, inconspicuous petals (no need to attract insects). 2. Large, feathery stigma to trap airborne pollen; light, dry pollen grains produced in large quantities."},
            {"topic": "Fertilization", "question": "What is double fertilization? Why is it unique to angiosperms?", "answer": "Double fertilization involves two fusion events: (1) one sperm + egg -> zygote, (2) one sperm + two polar nuclei -> endosperm. It is unique to angiosperms and ensures the endosperm (food) develops only after fertilization."},
            {"topic": "Post-Fertilization", "question": "What happens to the ovary and ovule after fertilization?", "answer": "The ovary develops into the fruit, and the ovule develops into the seed. The zygote inside the ovule becomes the embryo, and the endosperm provides food."}
        ],
        "exercises": [
            {"question": "Name the four whorls of a flower from outside to inside.", "answer": "Calyx (sepals), Corolla (petals), Androecium (stamens), Gynoecium (pistil/carpels)."},
            {"question": "Differentiate between self-pollination and cross-pollination.", "answer": "Self-pollination: pollen transfers within the same flower or plant; less variation. Cross-pollination: pollen transfers between different plants; more genetic variation and healthier offspring."},
            {"question": "What is the function of the stigma in a flower?", "answer": "The stigma is the receptive surface that catches and traps pollen grains. It is often sticky or feathery to ensure pollen adheres."},
            {"question": "Describe the process of fertilization in a flowering plant.", "answer": "Pollen lands on stigma -> germinates -> pollen tube grows through style -> enters ovary -> reaches ovule -> two sperm released: one fuses with egg (zygote), one fuses with polar nuclei (endosperm)."},
            {"question": "What is double fertilization? Name the two products formed.", "answer": "Double fertilization: (1) Syngamy - sperm + egg -> zygote (2n); (2) Triple fusion - sperm + two polar nuclei -> primary endosperm nucleus (3n). Products: embryo and endosperm."},
            {"question": "Name two agents of cross-pollination and give one adaptation for each.", "answer": "Insects: bright petals, nectar, scent. Wind: light dry pollen, large feathery stigma, no scent."},
            {"question": "What is the difference between a dicot and a monocot seed?", "answer": "Dicot: two cotyledons, food stored in cotyledons, no endosperm (usually). Monocot: one cotyledon (scutellum), food stored in endosperm."},
            {"question": "What happens to the different parts of a flower after fertilization?", "answer": "Ovule -> seed, Ovary -> fruit, Zygote -> embryo, Endosperm -> food for embryo, Sepals, petals, stamens -> wither and fall off."},
            {"question": "Define placentation. Name two types with examples.", "answer": "Placentation is the arrangement of ovules in the ovary. Types: Marginal (pea), Axile (tomato), Parietal (mustard), Free-central (Dianthus), Basal (sunflower)."},
            {"question": "Why is cross-pollination considered superior to self-pollination?", "answer": "Cross-pollination produces genetic variation, leading to healthier, more adaptable offspring and new varieties. Self-pollination leads to less variation and may cause inbreeding depression."}
        ],
        "key_facts": [
            "The largest flower in the world is Rafflesia arnoldii (up to 1 m diameter, 10 kg).",
            "The smallest flower is Wolffia (duckweed), less than 1 mm.",
            "Some flowers bloom only once in their lifetime (monocarpic) - e.g., bamboo, Agave.",
            "The Corpse Flower (Amorphophallus) smells like rotting flesh to attract carrion flies.",
            "Honeybees can see ultraviolet light, which helps them find nectar guides on flowers.",
            "Some orchids mimic female insects to attract male pollinators (sexual deception).",
            "The ovary wall becomes the fruit wall (pericarp) after fertilization.",
            "In grasses (wheat, rice, maize), the fruit wall is fused with the seed coat (caryopsis).",
            "Pollination by bats is called chiropterophily; by birds, ornithophily.",
            "The pollen tube can grow up to several centimeters to reach the ovule."
        ],
        "enriched_topics": [
            {
                "topic": "Pollination: Mechanisms and Adaptations",
                "sub_topic": "How Plants Achieve Fertilization",
                "detailed_content": "Pollination is the transfer of pollen from anther to stigma. It can be self (within same flower/plant) or cross (between different plants). Cross-pollination is favored by nature because it promotes genetic diversity. Different agents have evolved: insects (entomophily) are attracted by bright colors, nectar, and scent; wind (anemophily) carries light, dry pollen to feathery stigmas; water (hydrophily) transports pollen in aquatic plants; birds (ornithophily) and bats (chiropterophily) visit flowers with copious nectar. Flowers show remarkable adaptations: wind-pollinated flowers are small and inconspicuous with exposed anthers; insect-pollinated flowers have nectar guides (UV patterns), landing platforms, and specific shapes matching their pollinators. Some plants ensure cross-pollination through self-incompatibility (rejecting own pollen), dichogamy (stamens and pistil mature at different times), or heterostyly (different style lengths).",
                "key_concepts": ["self-pollination", "cross-pollination", "entomophily", "anemophily", "hydrophily", "ornithophily", "self-incompatibility", "dichogamy"],
                "formulas": [],
                "examples": ["Bee-pollinated flowers are often blue or yellow with UV nectar guides", "Grass flowers are wind-pollinated with exposed anthers and feathery stigmas", "Water lily pollen floats on water to reach other flowers"],
                "experiment": "Bag a flower before it opens to prevent cross-pollination. Compare seed set with an unbagged flower to demonstrate the need for pollination."
            },
            {
                "topic": "Double Fertilization in Angiosperms",
                "sub_topic": "A Unique Reproductive Strategy",
                "detailed_content": "Double fertilization is a hallmark of angiosperms (flowering plants). When a pollen grain lands on the stigma, it germinates and grows a pollen tube down through the style into the ovary. The tube enters the ovule through the micropyle and releases two sperm cells into the embryo sac. One sperm fuses with the egg cell (syngamy) to form a diploid zygote (2n), which develops into the embryo. The other sperm fuses with two polar nuclei (triple fusion) to form a triploid primary endosperm nucleus (3n), which develops into the endosperm - a nutrient-rich tissue that nourishes the developing embryo. This dual fusion ensures that endosperm develops only after fertilization, preventing waste of resources. The zygote undergoes cell division to form the embryo with plumule (shoot) and radicle (root). The ovule becomes the seed, and the ovary becomes the fruit.",
                "key_concepts": ["double fertilization", "syngamy", "triple fusion", "zygote", "endosperm", "embryo", "pollen tube", "embryo sac"],
                "formulas": [],
                "examples": ["In beans, the endosperm is absorbed by cotyledons (non-endospermic seed)", "In maize, endosperm persists and is the main food storage (endospermic seed)", "The triploid endosperm (3n) results from fusion of one sperm (n) + two polar nuclei (n + n)"],
                "experiment": "Dissect a developing fruit (e.g., pea pod) at different stages to observe the transition from ovule to seed and ovary to fruit."
            },
            {
                "topic": "Seed and Fruit Development",
                "sub_topic": "From Fertilization to Dispersal",
                "detailed_content": "After double fertilization, the flower undergoes dramatic changes. The zygote divides to form an embryo with a plumule (future shoot), radicle (future root), and one or two cotyledons. The ovule integuments become the seed coat (testa), protecting the embryo. The endosperm accumulates starch, proteins, and oils to nourish the embryo. In some seeds (dicots like bean), the endosperm is absorbed by cotyledons, which become fleshy. In others (monocots like maize), the endosperm persists. The ovary wall thickens and becomes the fruit (pericarp), which may be fleshy (berry, drupe) or dry (capsule, pod). Fruits aid in seed dispersal by wind (samaras, plumes), water (coconut), animals (fleshy fruits eaten, seeds passed), or mechanical means (explosive pods). Seed dormancy allows seeds to survive unfavorable conditions and germinate when conditions are suitable (water, oxygen, appropriate temperature).",
                "key_concepts": ["seed development", "embryo", "cotyledon", "seed coat", "fruit", "pericarp", "seed dispersal", "dormancy", "germination"],
                "formulas": [],
                "examples": ["Coconut fruit disperses by water (buoyant husk)", "Maple seeds have winged samaras for wind dispersal", "Burdock fruits have hooks that attach to animal fur (epizoochory)"],
                "experiment": "Soak bean and maize seeds, then dissect to compare dicot (two cotyledons, no endosperm) and monocot (one cotyledon, endosperm present) seed structure."
            }
        ]
    },
    {
        "id": 4,
        "title": "Plant Physiology",
        "definitions": {
            "Photosynthesis": "The process by which green plants synthesize food (glucose) from carbon dioxide and water using sunlight energy, releasing oxygen as a byproduct.",
            "Respiration": "The process by which living cells break down glucose to release energy (ATP), consuming oxygen and producing carbon dioxide and water.",
            "Germination": "The process by which a seed develops into a new plant (seedling) under suitable conditions.",
            "Hypogeal germination": "Germination where the cotyledons remain below the soil (e.g., maize, pea).",
            "Epigeal germination": "Germination where the cotyledons are pushed above the soil (e.g., bean, castor).",
            "Glycolysis": "The first stage of respiration; breakdown of glucose into pyruvic acid in the cytoplasm, producing 2 ATP.",
            "Krebs cycle": "The second stage of aerobic respiration occurring in the mitochondrial matrix, producing CO2, NADH, FADH2, and ATP.",
            "Aerobic respiration": "Respiration using oxygen, producing CO2, water, and 36-38 ATP per glucose molecule.",
            "Anaerobic respiration": "Respiration without oxygen, producing less energy (2 ATP) and byproducts like lactic acid or ethanol.",
            "Fermentation": "Anaerobic breakdown of glucose producing ethanol and CO2 (in yeast) or lactic acid (in muscles).",
            "Stomata": "Tiny pores on leaf surfaces that allow gas exchange (CO2 in, O2 out) and transpiration.",
            "Chlorophyll": "The green pigment in chloroplasts that absorbs light energy for photosynthesis.",
            "Chloroplast": "The organelle where photosynthesis occurs, containing chlorophyll and thylakoid membranes.",
            "Transpiration": "The loss of water vapor from plant aerial parts, mainly through stomata.",
            "Translocation": "The transport of food (sugars) from leaves to other parts through phloem.",
            "Photolysis": "The splitting of water molecules using light energy during the light reactions of photosynthesis.",
            "Calvin cycle": "The light-independent reactions of photosynthesis where CO2 is fixed into glucose in the stroma of chloroplasts.",
            "Seed coat (Testa)": "The hard outer protective covering of a seed.",
            "Cotyledon": "The seed leaf that stores food for the germinating embryo.",
            "Plumule": "The part of the embryo that develops into the shoot (stem and leaves).",
            "Radicle": "The part of the embryo that develops into the primary root.",
            "Imbibition": "The absorption of water by dry seeds, causing them to swell and initiate germination."
        },
        "key_concepts": {
            "photosynthesis_equation": "6CO2 + 6H2O + light energy -> C6H12O6 (glucose) + 6O2. Occurs in chloroplasts; light reactions (thylakoids) produce ATP and NADPH; dark reactions (Calvin cycle, stroma) fix CO2 into glucose.",
            "photosynthesis_factors": "Rate depends on: light intensity, CO2 concentration, temperature, water availability, and chlorophyll content. Beyond optimal levels, rate plateaus.",
            "light_vs_dark_reactions": "Light reactions: require light, occur in thylakoids, split water (photolysis), produce ATP, NADPH, and O2. Dark reactions (Calvin cycle): do not require light directly, occur in stroma, use ATP and NADPH to fix CO2 into glucose.",
            "respiration_stages": "Three stages: (1) Glycolysis (cytoplasm, glucose -> 2 pyruvate, 2 ATP), (2) Krebs cycle (mitochondrial matrix, produces CO2, NADH, FADH2), (3) Electron transport chain (inner mitochondrial membrane, produces 34 ATP, H2O).",
            "aerobic_vs_anaerobic": "Aerobic: uses O2, complete breakdown of glucose, 36-38 ATP, produces CO2 and H2O. Anaerobic: no O2, incomplete breakdown, 2 ATP, produces lactic acid (animals) or ethanol + CO2 (yeast/plants).",
            "germination_conditions": "Water (imbibition, activates enzymes), Oxygen (for respiration), Suitable temperature (enzyme activity), Sometimes light or darkness depending on species.",
            "seed_types": "Dicot seeds (bean): two cotyledons, food in cotyledons, no endosperm. Monocot seeds (maize): one cotyledon (scutellum), food in endosperm, aleurone layer.",
            "transpiration_importance": "Creates transpiration pull for water ascent, cools the plant, transports minerals, maintains turgor. Called a 'necessary evil' because it causes water loss but is essential.",
            "translocation_mechanism": "Pressure flow hypothesis (Munch): sugars loaded into phloem at source (leaves), water enters by osmosis, high turgor pushes sap to sink (roots, fruits) where sugars are unloaded.",
            "stomatal_regulation": "Guard cells control stomatal opening: in light, K+ enters guard cells, water follows, cells become turgid, stomata open. In dark/water stress, K+ leaves, cells flaccid, stomata close.",
            "respiration_in_plants": "Plants respire in all living cells (roots, stems, leaves) continuously. Roots respire using air in soil spaces; leaves exchange gases through stomata; stems through lenticels."
        },
        "notable_figures": [
            "Jan Ingenhousz (1730-1799) - discovered that plants release oxygen in light (photosynthesis)",
            "Joseph Priestley (1733-1804) - showed that plants restore air 'injured' by burning or breathing",
            "Melvin Calvin (1911-1997) - elucidated the Calvin cycle (CO2 fixation pathway), Nobel Prize 1961",
            "Jan Baptist van Helmont (1580-1644) - early experiment showing plants gain mass from water, not soil",
            "Theodor de Saussure (1767-1845) - demonstrated that water and CO2 are both needed for plant growth"
        ],
        "important_events": [
            "1779 - Ingenhousz demonstrated that light is essential for photosynthesis and oxygen release",
            "1804 - de Saussure showed that the increase in plant mass equals water + CO2 absorbed",
            "1930s - Cornelis van Niel proposed that O2 comes from water, not CO2",
            "1940s-50s - Melvin Calvin used radioactive C14 to trace the carbon pathway (Calvin cycle)",
            "1954 - Daniel Arnon discovered photophosphorylation (ATP synthesis in light)"
        ],
        "worked_examples": [
            {"topic": "Photosynthesis", "question": "Write the balanced equation for photosynthesis and name the raw materials and products.", "answer": "6CO2 + 6H2O + light energy -> C6H12O6 + 6O2. Raw materials: carbon dioxide and water. Products: glucose and oxygen. Light and chlorophyll are essential conditions."},
            {"topic": "Respiration", "question": "How many ATP molecules are produced in aerobic respiration of one glucose molecule?", "answer": "Aerobic respiration produces 36-38 ATP per glucose: 2 from glycolysis, 2 from Krebs cycle, and 32-34 from the electron transport chain."},
            {"topic": "Germination", "question": "What are the three essential conditions for seed germination? Explain each.", "answer": "1. Water - softens seed coat, activates enzymes, initiates imbibition. 2. Oxygen - needed for aerobic respiration to provide energy. 3. Suitable temperature - ensures optimal enzyme activity for metabolic reactions."},
            {"topic": "Transpiration", "question": "Why is transpiration called a 'necessary evil'?", "answer": "It is a 'necessary evil' because although it causes water loss (evil), it is essential for: (1) creating transpiration pull for water ascent, (2) cooling the plant, (3) mineral transport, (4) maintaining turgor pressure."},
            {"topic": "Anaerobic Respiration", "question": "What is the difference between alcoholic fermentation and lactic acid fermentation?", "answer": "Alcoholic fermentation (yeast, plants): glucose -> ethanol + CO2 + 2 ATP. Lactic acid fermentation (animal muscles, some bacteria): glucose -> lactic acid + 2 ATP. Both are anaerobic and produce only 2 ATP."}
        ],
        "exercises": [
            {"question": "Write the balanced chemical equation for photosynthesis.", "answer": "6CO2 + 6H2O + light energy -> C6H12O6 + 6O2 (in the presence of chlorophyll)."},
            {"question": "What is the role of chlorophyll in photosynthesis?", "answer": "Chlorophyll absorbs light energy (mainly red and blue wavelengths) and converts it into chemical energy, driving the light reactions of photosynthesis."},
            {"question": "Differentiate between aerobic and anaerobic respiration.", "answer": "Aerobic: uses oxygen, complete breakdown, 36-38 ATP, produces CO2 and H2O. Anaerobic: no oxygen, incomplete breakdown, 2 ATP, produces lactic acid or ethanol + CO2."},
            {"question": "Name the three stages of aerobic respiration and where each occurs.", "answer": "1. Glycolysis - cytoplasm. 2. Krebs cycle - mitochondrial matrix. 3. Electron transport chain - inner mitochondrial membrane."},
            {"question": "What is the difference between epigeal and hypogeal germination? Give an example of each.", "answer": "Epigeal: cotyledons are pushed above soil (e.g., bean, castor). Hypogeal: cotyledons remain below soil (e.g., maize, pea, groundnut)."},
            {"question": "Describe an experiment to show that CO2 is essential for photosynthesis.", "answer": "Destarch a plant, cover part of a leaf with a bottle containing KOH (absorbs CO2), expose to light. Test both parts for starch. The part without CO2 (inside bottle) shows no starch; the exposed part shows starch."},
            {"question": "What factors affect the rate of photosynthesis?", "answer": "Light intensity, CO2 concentration, temperature, water availability, and chlorophyll content. Beyond optimal levels, the rate plateaus."},
            {"question": "How do plants exchange gases during respiration?", "answer": "Leaves through stomata, stems through lenticels, and roots through root hairs using air spaces in the soil. Gas exchange occurs by diffusion."},
            {"question": "What is translocation? Through which tissue does it occur?", "answer": "Translocation is the transport of food (sugars) from leaves (source) to other parts (sinks). It occurs through phloem (sieve tubes) by the pressure flow mechanism."},
            {"question": "Why do germinating seeds release heat?", "answer": "Germinating seeds respire actively to produce energy for growth. Respiration is exothermic, releasing heat as a byproduct of glucose breakdown."}
        ],
        "key_facts": [
            "Photosynthesis produces about 100-150 billion tonnes of carbon fixed annually on Earth.",
            "Chlorophyll absorbs red and blue light; it reflects green light (why leaves appear green).",
            "Only about 1-2% of incident sunlight is used in photosynthesis by plants.",
            "A single glucose molecule yields 36-38 ATP in aerobic respiration but only 2 ATP in anaerobic respiration.",
            "Yeast performs alcoholic fermentation, used in baking (CO2 makes dough rise) and brewing (ethanol).",
            "During vigorous exercise, human muscles switch to lactic acid fermentation when oxygen is limited.",
            "The oxygen released in photosynthesis comes from water (photolysis), not from CO2.",
            "CAM plants (cactus, pineapple) open stomata at night to conserve water in arid conditions.",
            "Seeds can remain viable for years; the oldest germinated seed was a 2000-year-old date palm.",
            "Transpiration can account for 90% of water absorbed by roots being lost to the atmosphere."
        ],
        "enriched_topics": [
            {
                "topic": "Photosynthesis: The Light and Dark Reactions",
                "sub_topic": "How Plants Convert Light into Chemical Energy",
                "detailed_content": "Photosynthesis occurs in two stages. Light reactions take place in the thylakoid membranes of chloroplasts. Light energy excites chlorophyll electrons, which pass through an electron transport chain. Water is split (photolysis) to replace electrons, releasing O2 and H+ ions. The energy from electron flow produces ATP (photophosphorylation) and NADPH. The dark reactions (Calvin cycle) occur in the stroma and do not directly need light. Using ATP and NADPH from the light reactions, CO2 is fixed into organic molecules. RuBisCO (the most abundant enzyme on Earth) catalyzes CO2 fixation to RuBP, forming 3-PGA, which is reduced to G3P. Some G3P exits to form glucose; the rest regenerates RuBP. This cycle must turn 6 times to produce one glucose molecule.",
                "key_concepts": ["light reactions", "dark reactions", "Calvin cycle", "photolysis", "RuBisCO", "ATP", "NADPH", "photophosphorylation"],
                "formulas": ["6CO2 + 6H2O + light -> C6H12O6 + 6O2"],
                "examples": ["In bright light, the rate of photosynthesis increases until it plateaus", "C4 plants (maize, sugarcane) have a special mechanism to concentrate CO2", "CAM plants open stomata at night to minimize water loss"],
                "experiment": "Place a destarched plant in sunlight with a leaf partially covered by black paper. After 6 hours, test for starch. The covered part remains colorless (no starch); the exposed part turns blue-black (starch present), proving light is essential."
            },
            {
                "topic": "Respiration in Plants: Energy Release",
                "sub_topic": "How Plants Break Down Food for Energy",
                "detailed_content": "Respiration is the process of releasing energy from glucose. It occurs in all living plant cells continuously (day and night). Aerobic respiration has three stages: (1) Glycolysis in the cytoplasm: glucose (6C) splits into 2 pyruvate (3C), producing 2 ATP and 2 NADH. (2) Krebs cycle in the mitochondrial matrix: pyruvate is fully oxidized, releasing CO2 and producing NADH, FADH2, and 2 ATP. (3) Electron transport chain on the inner mitochondrial membrane: NADH and FADH2 donate electrons, which pass through protein complexes, pumping H+ to create a gradient. ATP synthase uses this gradient to produce ~34 ATP. Oxygen is the final electron acceptor, forming water. Anaerobic respiration (fermentation) occurs when oxygen is scarce: in yeast, glucose -> ethanol + CO2 + 2 ATP; in muscle cells, glucose -> lactic acid + 2 ATP.",
                "key_concepts": ["glycolysis", "Krebs cycle", "electron transport chain", "aerobic", "anaerobic", "fermentation", "ATP", "oxidation"],
                "formulas": ["C6H12O6 + 6O2 -> 6CO2 + 6H2O + 36-38 ATP (aerobic)", "C6H12O6 -> 2C2H5OH + 2CO2 + 2 ATP (alcoholic fermentation)"],
                "examples": ["Germinating seeds respire vigorously, releasing heat", "Waterlogged soil causes root rot due to lack of oxygen for respiration", "Yeast fermentation produces bread (CO2) and alcohol (ethanol)"],
                "experiment": "Place germinating seeds in a thermos flask with a thermometer. After 24 hours, the temperature rises, showing that respiration releases heat energy."
            },
            {
                "topic": "Seed Germination and Early Growth",
                "sub_topic": "From Dormant Seed to Seedling",
                "detailed_content": "Germination is the resumption of growth by an embryo within a seed. It requires water, oxygen, and suitable temperature. Water triggers imbibition: the seed swells, the seed coat softens and ruptures. Water activates enzymes (amylase, protease, lipase) that break down stored food (starch, proteins, oils) in cotyledons or endosperm into soluble forms (glucose, amino acids, fatty acids). These are transported to the embryo. The radicle emerges first, anchoring the seed and absorbing water. Then the plumule grows upward. In epigeal germination (bean), the hypocotyl elongates and pushes cotyledons above ground. In hypogeal germination (maize), the epicotyl elongates while cotyledons stay underground. The seedling becomes self-sustaining once true leaves develop and photosynthesis begins. Dormancy allows seeds to survive unfavorable conditions; it is broken by cold stratification, fire, scarification, or hormonal changes (gibberellins).",
                "key_concepts": ["imbibition", "dormancy", "radicle", "plumule", "epigeal", "hypogeal", "enzyme activation", "gibberellins"],
                "formulas": [],
                "examples": ["Bean seeds show epigeal germination (cotyledons above ground)", "Maize shows hypogeal germination (cotyledons below ground)", "Fire breaks dormancy in some desert plant seeds"],
                "experiment": "Set up three petri dishes with moist cotton: (1) at room temperature, (2) in a refrigerator, (3) with boiled (dead) seeds. Only dish 1 shows germination, proving the need for suitable temperature and living embryos."
            }
        ]
    },
    {
        "id": 5,
        "title": "Diversity in Living Organisms",
        "definitions": {
            "Classification": "The process of grouping organisms based on similarities and differences in their structure, function, and evolutionary relationships.",
            "Taxonomy": "The branch of biology concerned with the identification, naming, and classification of organisms.",
            "Systematics": "The study of the diversification of living forms and the evolutionary relationships among them.",
            "Binomial nomenclature": "The two-part naming system for organisms (genus + species), introduced by Carl Linnaeus.",
            "Kingdom": "The highest taxonomic rank, grouping organisms into broad categories (Monera, Protista, Fungi, Plantae, Animalia).",
            "Phylum": "A major division within a kingdom, grouping organisms with similar body plans.",
            "Class": "A taxonomic rank below phylum, grouping related orders.",
            "Order": "A taxonomic rank below class, grouping related families.",
            "Family": "A taxonomic rank below order, grouping related genera.",
            "Genus": "A taxonomic rank below family, grouping closely related species.",
            "Species": "The basic unit of classification; a group of organisms that can interbreed and produce fertile offspring.",
            "Prokaryote": "An organism whose cells lack a true nucleus and membrane-bound organelles (Kingdom Monera).",
            "Eukaryote": "An organism whose cells have a true nucleus and membrane-bound organelles (Protista, Fungi, Plantae, Animalia).",
            "Autotroph": "An organism that makes its own food (e.g., plants through photosynthesis).",
            "Heterotroph": "An organism that obtains food from other organisms (e.g., animals, fungi).",
            "Bacteria": "Single-celled prokaryotic organisms (Kingdom Monera); may be beneficial or harmful.",
            "Blue-green algae (Cyanobacteria)": "Photosynthetic bacteria that can fix atmospheric nitrogen.",
            "Protozoa": "Single-celled eukaryotic organisms (Kingdom Protista); mostly free-living, some parasitic.",
            "Fungi": "Eukaryotic organisms (Kingdom Fungi) that absorb nutrients from organic matter; include yeasts, molds, mushrooms.",
            "Thallophyta": "Simple plants with undifferentiated body (thallus); includes algae and fungi.",
            "Bryophyta": "Non-vascular plants (mosses, liverworts); require water for reproduction.",
            "Pteridophyta": "Vascular plants that reproduce by spores (ferns, horsetails).",
            "Gymnosperms": "Seed plants with naked seeds (not enclosed in fruit); e.g., pine, cycas.",
            "Angiosperms": "Flowering plants with seeds enclosed in fruits; divided into monocots and dicots.",
            "Invertebrate": "An animal without a backbone (95% of all animal species).",
            "Vertebrate": "An animal with a backbone (subphylum Vertebrata); includes fish, amphibians, reptiles, birds, mammals.",
            "Chordate": "An animal with a notochord, dorsal nerve cord, and pharyngeal slits at some stage.",
            "Nematoda": "Roundworms; cylindrical, unsegmented body, pseudocoelomate.",
            "Arthropoda": "Invertebrates with jointed legs, exoskeleton, and segmented body (insects, spiders, crustaceans).",
            "Mollusca": "Soft-bodied animals, often with a shell (snails, clams, octopus).",
            "Echinodermata": "Spiny-skinned marine animals with radial symmetry (starfish, sea urchins).",
            "Porifera": "Sponges; simplest animals with pores, no true tissues."
        },
        "key_concepts": {
            "five_kingdom_system": "R.H. Whittaker (1969) proposed five kingdoms based on cell structure, body organization, nutrition, reproduction, and phylogeny: Monera (prokaryotes), Protista (unicellular eukaryotes), Fungi (absorptive heterotrophs), Plantae (autotrophs), Animalia (ingestive heterotrophs).",
            "monera_characteristics": "Prokaryotic, unicellular, cell wall (peptidoglycan), no membrane-bound organelles. Includes bacteria (cocci, bacilli, spirilla, vibrio) and cyanobacteria. Reproduce by binary fission. Some are autotrophic (photosynthetic/chemosynthetic), most heterotrophic.",
            "protista_characteristics": "Unicellular eukaryotes. Include protozoa (animal-like: amoeba, paramecium, plasmodium), algae (plant-like: euglena, diatoms), and slime molds (fungus-like). Mostly aquatic. Reproduce asexually (binary fission) or sexually.",
            "fungi_characteristics": "Eukaryotic, mostly multicellular (yeast is unicellular), cell wall of chitin, heterotrophic (saprophytic/parasitic/symbiotic). Body is mycelium (network of hyphae). Reproduce by spores. Include molds, yeasts, mushrooms.",
            "plantae_divisions": "Thallophyta (algae - no roots/stems/leaves), Bryophyta (mosses - no vascular tissue), Pteridophyta (ferns - vascular, spore-bearing), Gymnosperms (naked seeds - pine, cycas), Angiosperms (flowering - seeds in fruit, monocots/dicots).",
            "animal_phyla_progression": "Porifera (pores, no tissues) -> Cnidaria (tissues, stinging cells) -> Platyhelminthes (flat, bilateral) -> Nematoda (round, pseudocoelom) -> Annelida (segmented, coelom) -> Arthropoda (jointed legs, exoskeleton) -> Mollusca (soft body, shell) -> Echinodermata (spiny, radial) -> Chordata (notochord, dorsal nerve cord).",
            "chordate_classes": "Pisces (fish - gills, fins, cold-blooded), Amphibia (frogs - dual life, moist skin), Reptilia (snakes - scales, cold-blooded), Aves (birds - feathers, warm-blooded, flight), Mammalia (mammals - hair, mammary glands, warm-blooded).",
            "bacteria_shapes": "Cocci (spherical), Bacilli (rod-shaped), Spirilla (spiral), Vibrio (comma-shaped). Arrangement: diplo-, strepto- (chains), staphylo- (clusters).",
            "economic_importance_bacteria": "Beneficial: nitrogen fixation (Rhizobium), decomposition, yogurt/cheese production (Lactobacillus), antibiotic production (Streptomyces), bioremediation. Harmful: cause diseases (tuberculosis, cholera, typhoid), food spoilage.",
            "economic_importance_fungi": "Beneficial: baker's yeast (bread, alcohol), Penicillium (antibiotics), mushrooms (food), decomposition, mycorrhiza (plant symbiosis). Harmful: cause diseases (ringworm, athlete's foot), food spoilage, produce toxins (aflatoxins).",
            "nomenclature_rules": "Genus name capitalized, species name lowercase; both italicized (or underlined when handwritten). Example: Homo sapiens, Escherichia coli. Universal acceptance, avoids confusion from common names."
        },
        "notable_figures": [
            "Aristotle (384-322 BC) - first classified organisms into plants and animals",
            "Carl Linnaeus (1707-1778) - 'Father of Taxonomy', developed binomial nomenclature and hierarchical classification",
            "R.H. Whittaker (1920-1980) - proposed the five-kingdom classification (1969)",
            "Carolus Linnaeus - published 'Systema Naturae' (1735) and 'Species Plantarum' (1753)",
            "Christian Gottfried Ehrenberg (1795-1876) - studied microorganisms and coined 'Bacteria'",
            "Louis Pasteur (1822-1895) - disproved spontaneous generation, established germ theory"
        ],
        "important_events": [
            "1735 - Linnaeus published 'Systema Naturae', establishing modern taxonomy",
            "1866 - Ernst Haeckel proposed a third kingdom, Protista, for microorganisms",
            "1938 - J. Copeland proposed a four-kingdom system (Monera, Protista, Plantae, Animalia)",
            "1969 - R.H. Whittaker proposed the five-kingdom classification (Monera, Protista, Fungi, Plantae, Animalia)",
            "1977 - Carl Woese discovered Archaea, leading to the three-domain system (Bacteria, Archaea, Eukarya)"
        ],
        "worked_examples": [
            {"topic": "Five Kingdoms", "question": "To which kingdom do bacteria belong? What are their key characteristics?", "answer": "Bacteria belong to Kingdom Monera. Key characteristics: prokaryotic (no true nucleus), unicellular, cell wall made of peptidoglycan, no membrane-bound organelles, reproduce by binary fission."},
            {"topic": "Plant Classification", "question": "What is the difference between gymnosperms and angiosperms? Give an example of each.", "answer": "Gymnosperms have naked seeds (not enclosed in fruit) - e.g., pine, cycas. Angiosperms have seeds enclosed in fruits (flowering plants) - e.g., mango, rose. Angiosperms are further divided into monocots and dicots."},
            {"topic": "Animal Phyla", "question": "Name the phylum to which a spider belongs. What are its defining features?", "answer": "Spider belongs to Phylum Arthropoda. Defining features: jointed legs, segmented body, hard exoskeleton (chitin), bilateral symmetry, open circulatory system."},
            {"topic": "Binomial Nomenclature", "question": "Write the correct scientific name of humans. What rules of nomenclature does it follow?", "answer": "Homo sapiens. Rules: genus name (Homo) is capitalized, species name (sapiens) is lowercase, both are italicized (or underlined when handwritten)."},
            {"topic": "Economic Importance", "question": "How are bacteria useful in agriculture? Give two examples.", "answer": "1. Nitrogen fixation: Rhizobium in legume root nodules converts atmospheric N2 into usable forms. 2. Decomposition: bacteria break down organic matter, recycling nutrients back to the soil."}
        ],
        "exercises": [
            {"question": "What are the five kingdoms of classification? Who proposed this system?", "answer": "Monera, Protista, Fungi, Plantae, Animalia. Proposed by R.H. Whittaker in 1969."},
            {"question": "Differentiate between prokaryotic and eukaryotic cells. Give one example of each.", "answer": "Prokaryotic: no true nucleus, no membrane-bound organelles (e.g., bacteria). Eukaryotic: true nucleus with nuclear membrane, membrane-bound organelles (e.g., plant and animal cells)."},
            {"question": "Name the five divisions of Kingdom Plantae. What is the main difference between them?", "answer": "Thallophyta (no differentiation), Bryophyta (no vascular tissue), Pteridophyta (vascular, spore-bearing), Gymnosperms (naked seeds), Angiosperms (seeds in fruit/flowers). The main difference is body differentiation and reproductive method."},
            {"question": "What are the main characteristics of Phylum Arthropoda? Name two examples.", "answer": "Jointed legs, segmented body, hard chitinous exoskeleton, bilateral symmetry, open circulatory system. Examples: spider, butterfly, crab, cockroach."},
            {"question": "Write two rules of binomial nomenclature.", "answer": "1. The genus name is capitalized and the species name is lowercase. 2. Both names are italicized (or underlined when handwritten). Example: Homo sapiens."},
            {"question": "How are fungi different from plants? Give three differences.", "answer": "1. Fungi are heterotrophic (plants are autotrophic). 2. Fungal cell wall is chitin (plant cell wall is cellulose). 3. Fungi store food as glycogen (plants store starch)."},
            {"question": "Name the three classes of vertebrates that are cold-blooded. Give one example of each.", "answer": "Pisces (fish - e.g., Rohu), Amphibia (frogs - e.g., Frog), Reptilia (reptiles - e.g., Snake). Birds (Aves) and Mammals (Mammalia) are warm-blooded."},
            {"question": "What is the economic importance of bacteria in medicine? Give two examples.", "answer": "1. Antibiotic production: Streptomyces produces streptomycin; Penicillium (fungus) produces penicillin. 2. Insulin production: E. coli is genetically engineered to produce human insulin for diabetes."},
            {"question": "Describe the characteristics of Kingdom Monera.", "answer": "Prokaryotic, unicellular, cell wall (peptidoglycan), no membrane-bound organelles, reproduce by binary fission. May be autotrophic (photosynthetic/chemosynthetic) or heterotrophic. Includes bacteria and cyanobacteria."},
            {"question": "What is the difference between monocots and dicots? Give two examples of each.", "answer": "Monocots: one cotyledon, parallel venation, fibrous roots, flower parts in threes (e.g., maize, grass). Dicots: two cotyledons, reticulate venation, tap roots, flower parts in fives (e.g., bean, rose)."}
        ],
        "key_facts": [
            "There are estimated to be 8.7 million eukaryotic species on Earth; only about 1.2 million have been described.",
            "Bacteria are the most abundant organisms on Earth; a handful of soil contains billions of bacteria.",
            "Cyanobacteria (blue-green algae) were responsible for the Great Oxygenation Event 2.4 billion years ago.",
            "The human body contains about 38 trillion bacteria, outnumbering human cells.",
            "Fungi are more closely related to animals than to plants (both are opisthokonts).",
            "Arthropoda is the largest phylum in the animal kingdom, with over 1 million described species.",
            "The tallest plant is a coast redwood (Sequoia sempervirens) at over 115 m.",
            "The largest single-celled organism is Caulerpa (a green alga) that can grow up to 3 m.",
            "Some bacteria can survive in extreme conditions (thermophiles at 100+ C, halophiles in saturated salt).",
            "Yeast (Saccharomyces cerevisiae) was the first eukaryotic organism to have its genome fully sequenced (1996)."
        ],
        "enriched_topics": [
            {
                "topic": "Five Kingdom Classification",
                "sub_topic": "Organizing the Diversity of Life",
                "detailed_content": "R.H. Whittaker's five-kingdom system (1969) classifies organisms based on cell structure (prokaryotic vs eukaryotic), body organization (unicellular vs multicellular), nutrition (autotrophic vs heterotrophic), reproduction, and evolutionary relationships. Kingdom Monera includes all prokaryotes (bacteria, cyanobacteria). Kingdom Protista includes unicellular eukaryotes (amoeba, paramecium, euglena, diatoms). Kingdom Fungi includes absorptive heterotrophs (yeasts, molds, mushrooms) with chitin cell walls. Kingdom Plantae includes autotrophic multicellular organisms (algae to flowering plants). Kingdom Animalia includes ingestive heterotrophs (sponges to mammals). This system reflects increasing complexity from Monera to Animalia. Later, Carl Woese's three-domain system (Bacteria, Archaea, Eukarya) refined classification based on ribosomal RNA sequences, showing Archaea are distinct from Bacteria.",
                "key_concepts": ["five kingdoms", "Monera", "Protista", "Fungi", "Plantae", "Animalia", "Whittaker", "three-domain system", "Woese"],
                "formulas": [],
                "examples": ["Bacteria (Monera) - E. coli, Streptococcus", "Amoeba (Protista) - unicellular, moves by pseudopodia", "Mushroom (Fungi) - multicellular, absorbs nutrients"],
                "experiment": "Prepare wet mounts of pond water and observe under a microscope to identify different protists (amoeba, paramecium, euglena) - demonstrating diversity within Kingdom Protista."
            },
            {
                "topic": "Economic Importance of Bacteria and Fungi",
                "sub_topic": "Beneficial and Harmful Roles",
                "detailed_content": "Bacteria and fungi play crucial roles in human life. Beneficial bacteria: (1) Nitrogen fixation - Rhizobium in legume root nodules converts atmospheric N2 to ammonia, enriching soil. (2) Food production - Lactobacillus makes yogurt, cheese, and curd; Acetobacter produces vinegar. (3) Medicine - Streptomyces produces antibiotics (streptomycin, tetracycline); E. coli is engineered to produce insulin. (4) Decomposition - saprophytic bacteria recycle nutrients. (5) Bioremediation - clean up oil spills and pollutants. Harmful bacteria cause diseases: tuberculosis (Mycobacterium), cholera (Vibrio), typhoid (Salmonella), food poisoning. Beneficial fungi: (1) Baker's and brewer's yeast (Saccharomyces) for bread and alcohol. (2) Penicillium produces penicillin (first antibiotic). (3) Mushrooms are nutritious food. (4) Decomposition and nutrient cycling. (5) Mycorrhiza helps plants absorb minerals. Harmful fungi cause diseases: ringworm, athlete's foot, crop diseases (rusts, smuts), and produce toxins (aflatoxins in moldy peanuts).",
                "key_concepts": ["nitrogen fixation", "antibiotics", "fermentation", "decomposition", "bioremediation", "pathogenic bacteria", "mycorrhiza", "aflatoxins"],
                "formulas": [],
                "examples": ["Rhizobium in pea root nodules fixes nitrogen for the plant", "Penicillium notatum produces penicillin, killing bacteria", "Lactobacillus converts milk sugar (lactose) into lactic acid, curdling milk"],
                "experiment": "Inoculate bread slices with different conditions (dry, moist, refrigerated, room temperature) and observe mold growth over a week to study fungal growth requirements."
            },
            {
                "topic": "Classification of Animals: Invertebrates to Vertebrates",
                "sub_topic": "The Animal Kingdom's Major Groups",
                "detailed_content": "Animals are classified into invertebrates (no backbone, 95% of species) and vertebrates (with backbone). Invertebrate phyla show increasing complexity: Porifera (sponges - pores, no tissues), Cnidaria (jellyfish, corals - stinging cells, radial symmetry), Platyhelminthes (flatworms - bilateral, acoelomate), Nematoda (roundworms - pseudocoelomate), Annelida (earthworms - segmented, coelomate), Arthropoda (insects, spiders - jointed legs, exoskeleton, largest phylum), Mollusca (snails, octopus - soft body, muscular foot, often a shell), Echinodermata (starfish - spiny skin, radial symmetry, water vascular system). Chordates have a notochord, dorsal hollow nerve cord, and pharyngeal slits at some stage. Vertebrata (subphylum) includes five classes: Pisces (fish - gills, fins, cold-blooded), Amphibia (frogs - dual life, moist permeable skin), Reptilia (snakes - scales, amniotic eggs, cold-blooded), Aves (birds - feathers, wings, warm-blooded, flight adaptations), Mammalia (mammals - hair, mammary glands, warm-blooded, most have live young).",
                "key_concepts": ["invertebrate", "vertebrate", "Porifera", "Arthropoda", "Chordata", "notochord", "cold-blooded", "warm-blooded", "phylum"],
                "formulas": [],
                "examples": ["Sponge (Porifera) - simplest animal, no true tissues", "Butterfly (Arthropoda) - most diverse group, jointed legs", "Human (Mammalia) - warm-blooded, mammary glands, live birth"],
                "experiment": "Collect and observe different local invertebrates (earthworm, snail, insect, spider) and classify them into their respective phyla based on body structure and features."
            }
        ]
    },
    {
        "id": 6,
        "title": "Human Anatomy and Physiology",
        "definitions": {
            "Nutrition": "The process by which organisms obtain and use food for growth, energy, and maintenance.",
            "Nutrients": "Substances in food that provide energy, materials for growth, and regulation of body processes (carbohydrates, fats, proteins, vitamins, minerals, water).",
            "Balanced diet": "A diet that contains all essential nutrients in proper proportions to maintain health.",
            "Carbohydrates": "Organic compounds (sugars, starch, cellulose) that are the main source of energy; composed of C, H, O.",
            "Fats (Lipids)": "Energy-dense nutrients (9 kcal/g) that store energy, insulate, and form cell membranes.",
            "Proteins": "Molecules made of amino acids; essential for growth, repair, enzymes, and hormones.",
            "Vitamins": "Organic compounds required in small amounts for normal metabolism; deficiency causes diseases.",
            "Minerals": "Inorganic elements (calcium, iron, iodine, etc.) needed for body structure and function.",
            "Digestion": "The breakdown of complex food molecules into simpler, absorbable forms.",
            "Absorption": "The uptake of digested nutrients from the intestine into the blood.",
            "Assimilation": "The use of absorbed nutrients by body cells for energy, growth, and repair.",
            "Peristalsis": "Rhythmic wave-like contractions of the gut wall that push food forward.",
            "Enzyme": "A biological catalyst (protein) that speeds up chemical reactions in the body.",
            "Skeleton": "The framework of bones that supports the body, protects organs, and enables movement.",
            "Axial skeleton": "The central skeleton: skull, vertebral column, ribcage (80 bones).",
            "Appendicular skeleton": "The limbs and girdles: pectoral and pelvic girdles, arms, legs (126 bones).",
            "Joint": "The point where two or more bones meet; allows movement and provides support.",
            "Immovable joint": "A joint with no movement (e.g., skull sutures).",
            "Slightly movable joint": "A joint with limited movement (e.g., vertebrae, ribs).",
            "Freely movable joint (Synovial)": "A joint with wide range of movement (e.g., shoulder, hip, knee).",
            "Hinge joint": "A synovial joint that moves in one plane (elbow, knee).",
            "Ball and socket joint": "A synovial joint allowing movement in all directions (shoulder, hip).",
            "Skin": "The largest organ of the body; protects, regulates temperature, and senses the environment.",
            "Epidermis": "The outer layer of skin, made of epithelial cells.",
            "Dermis": "The inner layer of skin containing blood vessels, nerves, glands, and hair follicles.",
            "Respiration": "The process of exchanging gases (O2 in, CO2 out) and releasing energy from food.",
            "Breathing": "The mechanical process of inhalation and exhalation.",
            "Tissue respiration": "The exchange of gases between blood and body cells.",
            "Diaphragm": "A dome-shaped muscle below the lungs that drives breathing.",
            "Alveoli": "Tiny air sacs in the lungs where gas exchange occurs.",
            "Hemoglobin": "The red pigment in red blood cells that carries oxygen.",
            "Vitamin deficiency diseases": "Scurvy (vitamin C), rickets (vitamin D), night blindness (vitamin A), beriberi (vitamin B1), pellagra (niacin)."
        },
        "key_concepts": {
            "classes_of_food": "Six classes: Carbohydrates (energy), Fats (energy storage, insulation), Proteins (growth, repair), Vitamins (regulation), Minerals (structure, function), Water (solvent, transport, temperature regulation).",
            "balanced_diet_components": "A balanced diet includes: cereals/grains (carbs), pulses/meat/eggs (proteins), milk (protein, calcium), fruits/vegetables (vitamins, minerals, fiber), oils/butter (fats), and adequate water (6-8 glasses/day).",
            "digestive_system_organs": "Alimentary canal: mouth -> pharynx -> esophagus -> stomach -> small intestine (duodenum, jejunum, ileum) -> large intestine -> rectum -> anus. Accessory glands: salivary glands, liver, pancreas.",
            "digestive_enzymes": "Amylase (ptyalin) - starch -> maltose (mouth, pancreas). Pepsin - proteins -> peptones (stomach, acidic). Trypsin - proteins -> peptides (pancreas, alkaline). Lipase - fats -> fatty acids + glycerol (pancreas, small intestine). Maltase, lactase, sucrase - disaccharides -> monosaccharides (small intestine).",
            "small_intestine_absorption": "The small intestine is the main site of digestion and absorption. Villi and microvilli increase surface area. Glucose, amino acids absorbed into blood capillaries; fatty acids and glycerol into lacteals (lymph).",
            "skeleton_functions": "Support (body shape), protection (skull-brain, ribcage-heart/lungs, vertebrae-spinal cord), movement (levers for muscles), blood cell production (bone marrow), mineral storage (calcium, phosphorus).",
            "joint_types": "Immovable (skull sutures, teeth in sockets). Slightly movable (vertebrae with intervertebral discs, pubic symphysis). Freely movable/synovial: hinge (elbow, knee), ball and socket (shoulder, hip), pivot (neck/atlanto-axial), gliding (carpals, tarsals), saddle (thumb).",
            "skin_structure": "Three layers: Epidermis (outer, protective, keratinized), Dermis (middle, blood vessels, nerves, sweat/sebaceous glands, hair follicles), Hypodermis (inner, fat storage, insulation). Skin derivatives: hair, nails, sweat glands, sebaceous (oil) glands, mammary glands.",
            "thermoregulation": "Skin regulates body temperature: vasodilation (blood vessels widen, heat loss) in heat; vasoconstriction (vessels narrow, heat conserved) in cold. Sweating cools by evaporation. Hair stands up (goosebumps) to trap air in cold.",
            "respiratory_organ_pathway": "Nostrils -> nasal cavity (filters, warms, moistens air) -> pharynx -> larynx (voice box) -> trachea (windpipe, C-shaped cartilage rings) -> bronchi -> bronchioles -> alveoli (gas exchange).",
            "breathing_mechanism": "Inhalation: diaphragm contracts (flattens), intercostal muscles contract (ribs move up/out), thoracic volume increases, pressure decreases, air rushes in. Exhalation: diaphragm relaxes (domes up), intercostal muscles relax (ribs move down/in), volume decreases, pressure increases, air pushed out.",
            "gas_exchange": "In alveoli: O2 diffuses from air (high concentration) into blood (low concentration); CO2 diffuses from blood (high) into alveoli (low). Hemoglobin in RBCs carries O2 as oxyhemoglobin. CO2 is carried mainly as bicarbonate ions in plasma.",
            "respiratory_volumes": "Tidal volume (500 mL, normal breath), Inspiratory reserve volume (3000 mL), Expiratory reserve volume (1100 mL), Residual volume (1200 mL). Vital capacity = TV + IRV + ERV (~4800 mL). Total lung capacity ~5800 mL.",
            "vitamin_deficiency": "Vitamin A - night blindness, xerophthalmia. B1 (thiamine) - beriberi. B3 (niacin) - pellagra. C - scurvy (bleeding gums). D - rickets (soft bones). E - infertility. K - poor blood clotting. Iron - anemia. Iodine - goiter."
        },
        "notable_figures": [
            "Andreas Vesalius (1514-1564) - 'Father of Modern Anatomy', published 'De Humani Corporis Fabrica' (1543)",
            "William Harvey (1578-1657) - described blood circulation (1628)",
            "Marcello Malpighi (1628-1694) - discovered capillaries, father of microscopical anatomy",
            "Hermann von Helmholtz (1821-1894) - measured nerve impulse speed, studied vision and hearing",
            "Jan Baptist van Helmont (1580-1644) - early studies on respiration and gas exchange"
        ],
        "important_events": [
            "1543 - Vesalius published 'De Humani Corporis Fabrica', revolutionizing anatomy",
            "1628 - William Harvey described the circulation of blood",
            "1661 - Malpighi discovered capillaries, completing the picture of blood circulation",
            "1774 - Joseph Priestley discovered oxygen ('dephlogisticated air')",
            "1790s - Lavoisier explained respiration as slow combustion using oxygen"
        ],
        "worked_examples": [
            {"topic": "Digestion", "question": "Where does protein digestion begin? Name the enzyme and the condition required.", "answer": "Protein digestion begins in the stomach. The enzyme is pepsin, which works in an acidic medium (HCl from gastric glands activates pepsinogen to pepsin)."},
            {"topic": "Skeleton", "question": "What is the difference between a hinge joint and a ball and socket joint? Give an example of each.", "answer": "Hinge joint: moves in one plane only (like a door), e.g., elbow, knee. Ball and socket joint: allows movement in all directions, e.g., shoulder, hip."},
            {"topic": "Breathing", "question": "Explain the mechanism of inhalation.", "answer": "During inhalation: (1) Diaphragm contracts and flattens, (2) External intercostal muscles contract, lifting ribs up and out, (3) Thoracic cavity volume increases, (4) Intrapulmonary pressure decreases below atmospheric, (5) Air rushes into the lungs."},
            {"topic": "Nutrition", "question": "What is a balanced diet? Why is it important?", "answer": "A balanced diet contains all essential nutrients (carbs, fats, proteins, vitamins, minerals, water) in proper proportions. It is important for growth, energy, disease prevention, and maintaining good health."},
            {"topic": "Gas Exchange", "question": "How is oxygen transported in the blood?", "answer": "Oxygen is transported mainly by hemoglobin in red blood cells, forming oxyhemoglobin (HbO2). A small amount (3%) is dissolved in plasma. Hemoglobin has a high affinity for oxygen in the lungs (high O2) and releases it in tissues (low O2)."}
        ],
        "exercises": [
            {"question": "Name the six classes of food and give one function of each.", "answer": "Carbohydrates (energy), Fats (energy storage, insulation), Proteins (growth, repair), Vitamins (regulation of metabolism), Minerals (body structure, function), Water (solvent, transport, temperature regulation)."},
            {"question": "What is the difference between digestion and absorption?", "answer": "Digestion is the breakdown of complex food into simple, soluble forms. Absorption is the uptake of these digested nutrients from the intestine into the blood/lymph."},
            {"question": "Name the three types of joints and give one example of each.", "answer": "Immovable (skull sutures), Slightly movable (vertebrae), Freely movable/synovial (shoulder - ball and socket, elbow - hinge)."},
            {"question": "Describe the structure of the skin and name its derivatives.", "answer": "Three layers: Epidermis (outer, protective), Dermis (blood vessels, nerves, glands), Hypodermis (fat). Derivatives: hair, nails, sweat glands, sebaceous glands, mammary glands."},
            {"question": "Explain the mechanism of breathing (inhalation and exhalation).", "answer": "Inhalation: diaphragm contracts (flattens), intercostal muscles contract (ribs up/out), volume increases, pressure drops, air enters. Exhalation: diaphragm relaxes (domes), intercostal muscles relax (ribs down/in), volume decreases, pressure rises, air exits."},
            {"question": "What is the role of hemoglobin in respiration?", "answer": "Hemoglobin is the red pigment in RBCs that binds with oxygen to form oxyhemoglobin, transporting O2 from lungs to tissues. It also carries some CO2 back to the lungs."},
            {"question": "Name the deficiency diseases caused by lack of vitamins A, C, D, and iron.", "answer": "Vitamin A - night blindness; Vitamin C - scurvy; Vitamin D - rickets; Iron - anemia."},
            {"question": "What are the functions of the skeleton? Name the two main divisions.", "answer": "Functions: support, protection, movement, blood cell production, mineral storage. Divisions: Axial skeleton (skull, vertebral column, ribcage) and Appendicular skeleton (limbs and girdles)."},
            {"question": "Where does the digestion of starch begin? Name the enzyme involved.", "answer": "Starch digestion begins in the mouth. The enzyme is salivary amylase (ptyalin), which breaks starch into maltose."},
            {"question": "How does the skin help in temperature regulation?", "answer": "In heat: vasodilation (more blood near surface, heat loss) and sweating (evaporation cools). In cold: vasoconstriction (less blood near surface, heat conserved) and hair standing up (traps insulating air)."}
        ],
        "key_facts": [
            "The human body has 206 bones in adults (babies are born with ~270, some fuse).",
            "The largest bone is the femur (thigh bone); the smallest is the stapes (in the ear).",
            "The skin is the largest organ, weighing about 4-5 kg and covering ~2 m2.",
            "The average adult lung capacity is about 6 liters; tidal volume is 500 mL per breath.",
            "Red blood cells live for about 120 days and are produced in bone marrow.",
            "The small intestine is about 6-7 meters long; the large intestine is about 1.5 meters.",
            "The liver is the largest internal organ and performs over 500 functions.",
            "The human body contains about 37.2 trillion cells.",
            "We breathe about 12-20 times per minute at rest (~20,000 breaths/day).",
            "The heart beats about 100,000 times per day, pumping ~7,500 liters of blood."
        ],
        "enriched_topics": [
            {
                "topic": "The Human Digestive System",
                "sub_topic": "From Food to Energy",
                "detailed_content": "Digestion converts complex food into simple, absorbable molecules. In the mouth, teeth mechanically break down food while salivary amylase (ptyalin) begins starch digestion. The esophagus moves food to the stomach by peristalsis. In the stomach, gastric juice (HCl + pepsin + mucus) digests proteins in an acidic medium; HCl also kills bacteria. The partially digested food (chyme) enters the small intestine. The liver produces bile (emulsifies fats), and the pancreas secretes pancreatic juice (amylase, trypsin, lipase) and hormones (insulin, glucagon). Intestinal juice (succus entericus) contains enzymes (maltase, lactase, sucrase, peptidases). The small intestine (6-7 m) is the main site of digestion and absorption; villi and microvilli increase surface area ~600x. Glucose and amino acids enter blood capillaries; fatty acids and glycerol enter lacteals (lymph). The large intestine absorbs water and forms feces. Assimilation is the use of absorbed nutrients by cells for energy, growth, and repair.",
                "key_concepts": ["digestion", "enzymes", "amylase", "pepsin", "lipase", "villi", "absorption", "assimilation", "peristalsis", "bile"],
                "formulas": [],
                "examples": ["Salivary amylase breaks starch into maltose in the mouth", "Bile emulsifies fats into small droplets for lipase action", "Villi absorb glucose and amino acids into the blood"],
                "experiment": "Take two test tubes with starch solution. Add saliva to one, boiled saliva to the other. After 10 minutes, add iodine. The tube with active saliva shows no blue color (starch digested); the boiled saliva tube turns blue (enzyme denatured)."
            },
            {
                "topic": "The Skeletal System: Support and Movement",
                "sub_topic": "The Body's Framework",
                "detailed_content": "The skeleton provides support, protection, movement, blood cell production, and mineral storage. The axial skeleton (80 bones) includes the skull (protects brain), vertebral column (33 vertebrae, protects spinal cord, supports body), and ribcage (12 pairs of ribs, protects heart and lungs). The appendicular skeleton (126 bones) includes the pectoral girdle (clavicle, scapula - attaches arms), pelvic girdle (hip bones - attaches legs), and limb bones. Joints connect bones: immovable (skull sutures), slightly movable (vertebrae, ribs), and freely movable/synovial (shoulder, hip, elbow, knee). Synovial joints have a fluid-filled cavity, cartilage (reduces friction), ligaments (bone to bone), and tendons (muscle to bone). Muscles work in pairs (antagonistic): biceps flex the arm, triceps extend it. Bone marrow produces red blood cells (RBCs), white blood cells (WBCs), and platelets. Bones store calcium and phosphorus, released as needed.",
                "key_concepts": ["axial skeleton", "appendicular skeleton", "joint", "synovial", "ligament", "tendon", "antagonistic muscles", "bone marrow", "hematopoiesis"],
                "formulas": [],
                "examples": ["The skull protects the brain (immovable joints)", "The shoulder is a ball and socket joint (greatest range of motion)", "Red bone marrow in long bones produces blood cells"],
                "experiment": "Feel your own joints (elbow, knee, shoulder) and demonstrate their range of motion. Compare the hinge movement of the elbow with the multi-axial movement of the shoulder."
            },
            {
                "topic": "The Respiratory System: Gas Exchange",
                "sub_topic": "Breathing and Cellular Respiration",
                "detailed_content": "Respiration involves breathing (ventilation) and gas exchange. Air enters through nostrils (filtered, warmed, moistened) -> pharynx -> larynx (voice box, epiglottis prevents food entry) -> trachea (C-shaped cartilage rings keep it open) -> bronchi -> bronchioles -> alveoli. The lungs contain ~300 million alveoli, providing a surface area of ~70 m2 for gas exchange. Breathing is driven by the diaphragm and intercostal muscles. Inhalation: diaphragm contracts (flattens), ribs move up/out, volume increases, pressure drops, air enters. Exhalation: muscles relax, volume decreases, pressure rises, air exits. In alveoli, O2 diffuses into blood (bound to hemoglobin as oxyhemoglobin) and CO2 diffuses out. Hemoglobin has high affinity for O2 in lungs (high pO2) and releases it in tissues (low pO2). CO2 is carried mainly as bicarbonate (HCO3-) in plasma. Tissue respiration is the exchange of gases between blood and cells, where O2 is used for aerobic respiration and CO2 is produced as waste.",
                "key_concepts": ["alveoli", "diaphragm", "hemoglobin", "oxyhemoglobin", "gas exchange", "diffusion", "tidal volume", "vital capacity", "bicarbonate"],
                "formulas": ["C6H12O6 + 6O2 -> 6CO2 + 6H2O + energy (cellular respiration)"],
                "examples": ["Alveoli provide ~70 m2 surface area for gas exchange", "Hemoglobin carries 97% of oxygen in the blood", "During exercise, breathing rate increases to meet O2 demand"],
                "experiment": "Breathe into limewater (calcium hydroxide). It turns milky, showing that exhaled air contains CO2. Compare with inhaled air (no change) to demonstrate CO2 production during respiration."
            }
        ]
    },
    {
        "id": 7,
        "title": "Health and Hygiene",
        "definitions": {
            "Health": "A state of complete physical, mental, and social well-being, not merely the absence of disease (WHO definition).",
            "Hygiene": "Practices and conditions that help maintain health and prevent the spread of diseases.",
            "Personal hygiene": "Individual practices like bathing, handwashing, dental care, and clean clothing to maintain health.",
            "Public hygiene": "Community-level practices like clean water supply, sanitation, waste disposal, and vector control.",
            "Disease": "A condition that impairs normal body function, caused by pathogens, genetics, environment, or lifestyle.",
            "Pathogen": "A disease-causing organism (bacteria, virus, fungus, protozoa, helminth).",
            "Infectious disease": "A disease caused by pathogens that can spread from person to person (communicable).",
            "Non-communicable disease": "A disease that cannot spread between people (e.g., diabetes, cancer, heart disease).",
            "Communicable disease": "A disease that can spread from an infected person to a healthy person.",
            "Vector": "An organism (e.g., mosquito, fly) that transmits a pathogen from one host to another.",
            "Vaccine": "A preparation of weakened/killed pathogens or their products that stimulates immunity.",
            "Vaccination": "The administration of a vaccine to protect against a specific disease.",
            "Immunity": "The body's ability to resist or fight off infections and diseases.",
            "Antibody": "A protein produced by the immune system in response to an antigen; neutralizes pathogens.",
            "Antigen": "A foreign substance (usually a protein) that triggers an immune response.",
            "Antibiotic": "A substance (from microorganisms or synthetic) that kills or inhibits bacteria (e.g., penicillin).",
            "Epidemic": "A disease affecting many people in a community/region at the same time.",
            "Pandemic": "An epidemic spread over a large area (multiple countries/continents).",
            "Endemic": "A disease constantly present in a particular region (e.g., malaria in tropics).",
            "Sporadic": "A disease occurring occasionally and irregularly.",
            "Incubation period": "The time between infection and the appearance of symptoms.",
            "Carrier": "A person who harbors a pathogen without showing symptoms but can transmit it.",
            "Prophylaxis": "Measures taken to prevent disease (vaccination, sanitation, healthy lifestyle).",
            "Malnutrition": "Poor nutrition due to inadequate or unbalanced diet; includes undernutrition and overnutrition.",
            "First aid": "Immediate temporary care given to an injured or suddenly ill person before professional help arrives."
        },
        "key_concepts": {
            "causes_of_disease": "Four main causes: (1) Infectious agents (bacteria, viruses, fungi, protozoa, helminths), (2) Genetic disorders (sickle cell, hemophilia), (3) Environmental factors (pollution, radiation, toxins), (4) Lifestyle (poor diet, smoking, alcohol, stress, lack of exercise).",
            "modes_of_transmission": "Direct: person-to-person (touch, kiss, sexual contact), droplet (cough, sneeze). Indirect: contaminated food/water (cholera, typhoid), vectors (mosquito-malaria, fly-typhoid), air (tuberculosis), soil (tetanus), blood (HIV, hepatitis B), mother to child (HIV, rubella).",
            "bacterial_diseases": "Cholera (Vibrio cholerae - contaminated water, watery diarrhea), Typhoid (Salmonella typhi - contaminated food/water, high fever), Tuberculosis (Mycobacterium tuberculosis - airborne, lungs), Pneumonia (Streptococcus pneumoniae - lungs), Tetanus (Clostridium tetani - soil/wounds, muscle spasms), Plague (Yersinia pestis - flea vector).",
            "viral_diseases": "Common cold (rhinovirus - droplets), Influenza (flu virus - droplets), AIDS (HIV - blood, sexual contact, mother to child), Hepatitis B (hepatitis virus - blood, sexual contact), Dengue (dengue virus - Aedes mosquito), Rabies (rabies virus - animal bite), Measles (measles virus - droplets), Polio (poliovirus - fecal-oral).",
            "protozoan_diseases": "Malaria (Plasmodium - Anopheles mosquito, fever, chills), Amoebiasis (Entamoeba histolytica - contaminated food/water, dysentery), Kala-azar (Leishmania - sandfly, fever, weight loss), Sleeping sickness (Trypanosoma - tsetse fly).",
            "prevention_malaria": "Prevent mosquito breeding (remove stagnant water), use nets (especially insecticide-treated), repellents, wear covering clothes, indoor spraying, anti-malarial drugs (prophylaxis for travelers), early diagnosis and treatment.",
            "prevention_dengue": "Eliminate Aedes breeding sites (flower pots, tires, containers), use mosquito nets/repellents, wear long sleeves, community clean-up drives, early detection and management (no specific antiviral; supportive care).",
            "hiv_transmission_prevention": "Transmission: unprotected sex, contaminated blood/needles, mother to child, organ transplant. Prevention: safe sex (condoms), sterile needles, screening of blood, antiretroviral therapy (ART) for mothers, education and awareness. HIV does NOT spread by casual contact, hugging, sharing food, or mosquito bites.",
            "vaccination_programs": "India's Universal Immunization Programme (UIP): BCG (tuberculosis), OPV/IPV (polio), DPT (diphtheria, pertussis, tetanus), Hepatitis B, Measles/MMR, Rotavirus, Pneumococcal, HPV (cervical cancer). Mission Indradhanush aims for full immunization of children.",
            "personal_hygiene_practices": "Daily bathing, handwashing (before eating, after toilet), brushing teeth twice daily, clean nails and hair, clean clothing, balanced diet, adequate sleep, regular exercise, covering mouth when coughing/sneezing.",
            "public_hygiene_practices": "Clean drinking water (chlorination, filtration), proper sewage and garbage disposal, mosquito/fly control, food safety (proper storage, cooking), sanitation (toilets), vaccination drives, health education, quarantine during outbreaks.",
            "immunity_types": "Innate (natural) immunity: present from birth, non-specific (skin, mucus, stomach acid, phagocytes). Acquired (adaptive) immunity: develops after exposure; Active (from infection or vaccine - long-lasting), Passive (from mother's milk or antiserum - temporary).",
            "antibiotics_vs_vaccines": "Antibiotics treat bacterial infections (kill or inhibit bacteria); useless against viruses. Vaccines prevent diseases by stimulating immunity before infection; effective against both bacteria and viruses. Antibiotic resistance is a growing threat from overuse.",
            "first_aid_principles": "Assess safety, call for help, check responsiveness and breathing, control bleeding (pressure), treat shock (lie down, elevate legs), CPR for cardiac arrest, clean and cover wounds, immobilize fractures, cool burns with running water, do not remove embedded objects."
        },
        "notable_figures": [
            "Edward Jenner (1749-1823) - developed the first smallpox vaccine (1796), 'Father of Immunology'",
            "Louis Pasteur (1822-1895) - germ theory, rabies and anthrax vaccines, pasteurization",
            "Robert Koch (1843-1910) - identified bacteria causing TB, cholera, anthrax; Koch's postulates",
            "Alexander Fleming (1881-1955) - discovered penicillin (1928), first antibiotic",
            "Jonas Salk (1914-1995) - developed the first safe polio vaccine (1955)",
            "Robert Gallo & Luc Montagnier (1980s) - isolated HIV as the cause of AIDS",
            "Margaret Chan & Tedros (WHO) - global health leadership, pandemic response"
        ],
        "important_events": [
            "1796 - Edward Jenner administered the first smallpox vaccine (cowpox material)",
            "1880s - Louis Pasteur developed rabies and anthrax vaccines",
            "1882 - Robert Koch discovered the tuberculosis bacterium",
            "1928 - Alexander Fleming discovered penicillin",
            "1955 - Jonas Salk's polio vaccine was declared safe and effective",
            "1967 - WHO launched the intensified smallpox eradication program",
            "1980 - WHO declared smallpox eradicated worldwide (first disease to be eradicated)",
            "1983-84 - HIV was identified as the cause of AIDS",
            "1988 - WHO launched the Global Polio Eradication Initiative"
        ],
        "worked_examples": [
            {"topic": "Disease Classification", "question": "Differentiate between communicable and non-communicable diseases. Give two examples of each.", "answer": "Communicable: caused by pathogens, can spread between people - e.g., tuberculosis, malaria, AIDS. Non-communicable: not caused by pathogens, cannot spread - e.g., diabetes, cancer, heart disease, hypertension."},
            {"topic": "Malaria", "question": "What is the causative agent of malaria? How is it transmitted? Name one preventive measure.", "answer": "Causative agent: Plasmodium (protozoan). Transmitted by the bite of infected female Anopheles mosquito. Prevention: use of insecticide-treated mosquito nets, eliminating stagnant water, repellents, and covering body."},
            {"topic": "Vaccination", "question": "How does a vaccine protect the body from disease? Name two diseases prevented by vaccination.", "answer": "A vaccine contains weakened/killed pathogens or their antigens. It stimulates the immune system to produce antibodies and memory cells without causing disease. On future exposure, the body mounts a rapid immune response. Examples: BCG (tuberculosis), OPV (polio), DPT (diphtheria, pertussis, tetanus)."},
            {"topic": "HIV/AIDS", "question": "How does HIV spread? List three ways it does NOT spread.", "answer": "Spreads through: unprotected sexual contact, contaminated blood/needles, mother to child (during birth/breastfeeding), organ transplant. Does NOT spread through: hugging/shaking hands, sharing food/utensils, mosquito bites, coughing/sneezing, swimming pools."},
            {"topic": "Antibiotics", "question": "Why should antibiotics not be used for the common cold? What is antibiotic resistance?", "answer": "The common cold is caused by a virus; antibiotics only work against bacteria and are useless against viruses. Antibiotic resistance occurs when bacteria evolve to survive antibiotic exposure, often due to overuse/misuse, making infections harder to treat."}
        ],
        "exercises": [
            {"question": "Define health according to WHO. What are the three components of health?", "answer": "WHO defines health as 'a state of complete physical, mental, and social well-being, not merely the absence of disease.' The three components are physical, mental, and social well-being."},
            {"question": "Differentiate between infectious and non-infectious diseases. Give one example of each.", "answer": "Infectious: caused by pathogens, can spread (e.g., tuberculosis, malaria). Non-infectious: not caused by pathogens, cannot spread (e.g., diabetes, cancer, heart disease)."},
            {"question": "Name the vector and causative organism of malaria. How can it be prevented?", "answer": "Vector: female Anopheles mosquito. Causative organism: Plasmodium (protozoan). Prevention: mosquito nets, eliminating stagnant water, repellents, covering body, anti-malarial drugs."},
            {"question": "What is a vaccine? How does vaccination help in disease prevention?", "answer": "A vaccine is a preparation of weakened/killed pathogens or their antigens. It stimulates the immune system to produce antibodies and memory cells, providing immunity without causing the disease. On future exposure, the body responds rapidly to neutralize the pathogen."},
            {"question": "List four modes of transmission of communicable diseases.", "answer": "1. Direct contact (touch, sexual contact). 2. Droplet (cough, sneeze). 3. Contaminated food and water. 4. Vector-borne (mosquito, fly). Also: air, soil, blood, mother to child."},
            {"question": "How does HIV spread? Name three ways it does NOT spread.", "answer": "Spreads through: unprotected sex, contaminated blood/needles, mother to child. Does NOT spread through: hugging, sharing food, mosquito bites, coughing/sneezing, swimming."},
            {"question": "What is the difference between an antibiotic and a vaccine? When is each used?", "answer": "Antibiotic: kills/inhibits bacteria; used to treat bacterial infections (e.g., penicillin for strep throat). Vaccine: stimulates immunity; used to prevent diseases before infection (e.g., BCG for tuberculosis). Antibiotics don't work on viruses."},
            {"question": "Name two personal and two public hygiene practices that prevent disease.", "answer": "Personal: daily bathing, handwashing, brushing teeth, clean clothing. Public: clean water supply, proper sewage disposal, garbage management, vector control, vaccination drives."},
            {"question": "What is antibiotic resistance? Why is it a concern?", "answer": "Antibiotic resistance is when bacteria evolve to survive antibiotic exposure, making drugs ineffective. It is a concern because overuse/misuse of antibiotics accelerates resistance, leading to 'superbugs' that are difficult or impossible to treat."},
            {"question": "What are the basic principles of first aid? Give three steps for treating a bleeding wound.", "answer": "Principles: ensure safety, assess the situation, call for help, provide immediate care. For bleeding: (1) Apply direct pressure with a clean cloth, (2) Elevate the injured part above heart level, (3) Bandage firmly and seek medical help if bleeding doesn't stop."}
        ],
        "key_facts": [
            "Smallpox is the only human disease to be completely eradicated (declared by WHO in 1980).",
            "Polio is close to eradication; only Afghanistan and Pakistan have endemic wild poliovirus.",
            "Malaria causes over 600,000 deaths annually, mostly children under 5 in Africa.",
            "HIV does not survive long outside the human body and cannot be transmitted by casual contact.",
            "Handwashing with soap can reduce diarrheal diseases by up to 40% and respiratory infections by 20%.",
            "The WHO's EPI (Expanded Programme on Immunization) was launched in 1974.",
            "Antibiotic resistance is one of the top 10 global public health threats (WHO).",
            "Dengue affects an estimated 100-400 million people annually worldwide.",
            "Tuberculosis remains one of the top infectious killers globally (over 1.5 million deaths/year).",
            "The first successful heart transplant was performed by Christiaan Barnard in 1967."
        ],
        "enriched_topics": [
            {
                "topic": "Disease Causation and Transmission",
                "sub_topic": "Understanding How Diseases Spread",
                "detailed_content": "Diseases are caused by various factors: infectious agents (pathogens), genetic disorders, environmental factors, and lifestyle choices. Pathogens include bacteria (cholera, TB, typhoid), viruses (cold, flu, AIDS, dengue), fungi (ringworm, athlete's foot), protozoa (malaria, amoebiasis), and helminths (worms). Diseases spread through direct contact (touch, sexual), droplets (cough, sneeze), contaminated food/water (cholera, typhoid, hepatitis A), vectors (mosquitoes - malaria, dengue; flies - typhoid; sandfly - Kala-azar), air (tuberculosis), soil (tetanus), blood (HIV, hepatitis B), and mother to child (HIV, rubella). Understanding transmission routes is key to prevention: clean water and sanitation prevent waterborne diseases; vector control prevents mosquito-borne diseases; safe sex and sterile needles prevent blood-borne diseases; vaccination prevents many infectious diseases. The incubation period (time from infection to symptoms) varies: common cold (1-3 days), malaria (7-30 days), tuberculosis (weeks to years), AIDS (years).",
                "key_concepts": ["pathogen", "bacteria", "virus", "protozoa", "vector", "transmission", "incubation period", "carrier", "communicable"],
                "formulas": [],
                "examples": ["Cholera spreads through contaminated water (Vibrio cholerae)", "Malaria is transmitted by Anopheles mosquito (Plasmodium)", "Tuberculosis spreads through airborne droplets (Mycobacterium tuberculosis)"],
                "experiment": "Observe mold growth on bread under different conditions (dry vs moist, warm vs cold) to understand how environmental factors affect pathogen growth and disease spread."
            },
            {
                "topic": "Immunity and Vaccination",
                "sub_topic": "The Body's Defense System",
                "detailed_content": "Immunity is the body's ability to resist infections. Innate (natural) immunity is present from birth and non-specific: physical barriers (skin, mucus), chemical barriers (stomach acid, lysozyme in tears), and cellular defenses (phagocytes, natural killer cells). Acquired (adaptive) immunity develops after exposure and is specific: B-cells produce antibodies (humoral immunity), T-cells destroy infected cells (cell-mediated immunity). Acquired immunity can be active (from infection or vaccine - long-lasting, with memory) or passive (from mother's milk or antiserum - temporary). Vaccination exploits active immunity: a vaccine contains weakened/killed pathogens or their antigens, stimulating antibody and memory cell production without causing disease. On re-exposure, memory cells mount a rapid, strong response. Edward Jenner's smallpox vaccine (1796, using cowpox) was the first. Louis Pasteur developed rabies and anthrax vaccines. India's Universal Immunization Programme (UIP) provides BCG, polio (OPV/IPV), DPT, Hepatitis B, Measles/MMR, Rotavirus, Pneumococcal, and HPV vaccines. Smallpox was eradicated in 1980; polio is nearly eradicated. Herd immunity occurs when a large proportion of a population is vaccinated, protecting even the unvaccinated.",
                "key_concepts": ["innate immunity", "acquired immunity", "active", "passive", "antibody", "antigen", "memory cells", "vaccine", "herd immunity", "immunization"],
                "formulas": [],
                "examples": ["BCG vaccine provides protection against tuberculosis", "Mother's colostrum provides passive immunity to newborns", "Herd immunity protects the community when 90%+ are vaccinated (measles)"],
                "experiment": "Study the Indian immunization schedule and identify which diseases are prevented at each age. Discuss how vaccination has reduced childhood mortality globally."
            },
            {
                "topic": "Prevention of Major Diseases: Malaria, Dengue, and AIDS",
                "sub_topic": "Public Health Strategies",
                "detailed_content": "Malaria: caused by Plasmodium (protozoan), transmitted by female Anopheles mosquito. Symptoms: high fever, chills, sweating, headache, anemia. Prevention: eliminate stagnant water (breeding sites), insecticide-treated mosquito nets, repellents, covering body, indoor residual spraying, anti-malarial prophylaxis for travelers, early diagnosis (blood smear/RDT) and treatment (ACT - artemisinin-based combination therapy). Dengue: caused by dengue virus, transmitted by Aedes aegypti (day-biting mosquito). Symptoms: high fever, severe headache, pain behind eyes, joint/muscle pain, rash, bleeding. No specific antiviral; treatment is supportive (fluids, paracetamol - avoid aspirin/NSAIDs). Prevention: eliminate Aedes breeding sites (flower pots, tires, containers), use nets/repellents, wear long sleeves, community clean-up. AIDS: caused by HIV (retrovirus), transmitted through unprotected sex, contaminated blood/needles, mother to child. HIV attacks CD4 T-cells, weakening the immune system. No cure, but Antiretroviral Therapy (ART) controls the virus and allows normal life. Prevention: safe sex (condoms), sterile needles, blood screening, ART for HIV+ mothers, education. HIV does NOT spread by casual contact, hugging, sharing food, or mosquito bites.",
                "key_concepts": ["malaria", "dengue", "AIDS", "Plasmodium", "HIV", "vector control", "ART", "prevention", "symptoms", "transmission"],
                "formulas": [],
                "examples": ["Anopheles mosquito breeds in clean stagnant water; Aedes breeds in small containers", "ACT (artemisinin combination therapy) is the standard treatment for malaria", "ART reduces HIV viral load to undetectable levels, preventing transmission (U=U)"],
                "experiment": "Conduct a community survey to identify mosquito breeding sites near homes and schools. Propose and implement a clean-up drive to reduce dengue and malaria risk."
            }
        ]
    }
]

# Build the dataset
data = {
    "metadata": {
        "subject": "Biology",
        "class": 9,
        "board": "ICSE",
        "textbook": "Concise Biology - Selina Publishers",
        "academic_year": "2026-27",
        "data_type": "Enriched RAG Dataset",
        "total_chapters": len(CHAPTERS),
        "description": "Comprehensive ICSE Class 9 Biology dataset covering cell biology, tissues, flowering plants, plant physiology, diversity, human anatomy, and health.",
        "enriched_topics_added": sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS),
        "enrichment_date": "2026-12-03"
    },
    "chapters": CHAPTERS
}

# Write JSON
json_path = OUT / "icse_class9_biology_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print(f"Written: {json_path} ({json_path.stat().st_size} bytes)")

# Write RAG CSV (granular rows from definitions, key_concepts, examples, exercises, facts)
csv_path = OUT / "icse_class9_biology_rag.csv"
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
enr_path = OUT / "icse_class9_biology_enriched_rag.csv"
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
