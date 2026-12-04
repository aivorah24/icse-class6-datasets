#!/usr/bin/env python3
"""
Build ICSE Class 10 Biology dataset in the same format as Class 6/7/8/9.
Generates:
  - class10/biology/icse_class10_biology_complete.json
  - class10/biology/icse_class10_biology_rag.csv
  - class10/biology/icse_class10_biology_enriched_rag.csv

ICSE Class 10 Biology (Concise Biology - Selina Publishers) Chapters:
1.  Cell — The Structural and Functional Unit of Life
2.  Structure of Chromosomes, Cell Cycle and Cell Division
3.  Genetics — Some Basic Fundamentals
4.  Absorption by Roots — The Process Involved
5.  Transpiration
6.  Photosynthesis
7.  Chemical Coordination in Plants
8.  The Circulatory System
9.  The Excretory System
10. The Nervous System
11. Sense Organs
12. The Endocrine System
13. The Reproductive System
14. Human Evolution
15. Population — The Increasing Numbers and Rising Problems
16. Pollution — A Rising Environmental Problem
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/pokee_claw_workspace_20261204/icse-class6-datasets/class10/biology")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "Cell — The Structural and Functional Unit of Life",
        "definitions": {
            "Cell": "The smallest structural and functional unit of all living organisms, capable of independent life. Coined by Robert Hooke (1665).",
            "Cell theory": "The principle that (1) all living organisms are composed of one or more cells, (2) the cell is the basic unit of life, (3) all cells arise from pre-existing cells (Omnis cellula e cellula).",
            "Prokaryotic cell": "A cell lacking a true nucleus and membrane-bound organelles (e.g., bacteria, blue-green algae/cyanobacteria).",
            "Eukaryotic cell": "A cell with a true nucleus enclosed by a nuclear membrane and membrane-bound organelles (e.g., plant and animal cells).",
            "Plasma membrane (cell membrane)": "A thin, flexible, semi-permeable phospholipid bilayer that surrounds the cell, regulating the movement of substances in and out.",
            "Cell wall": "A rigid, non-living outer layer found in plant cells, made mainly of cellulose, providing shape, rigidity, and protection.",
            "Cytoplasm": "The jelly-like substance between the plasma membrane and nucleus, containing organelles and cell inclusions; site of many metabolic reactions.",
            "Nucleus": "The control center of the cell, bounded by a double nuclear membrane, containing chromatin/DNA that regulates all cellular activities.",
            "Nucleolus": "A dense, spherical structure inside the nucleus; the site of ribosome (rRNA) synthesis.",
            "Chromatin": "The thread-like material in the nucleus made of DNA and proteins (histones); condenses to form chromosomes during cell division.",
            "Organelle": "A specialized subunit within a cell that has a specific function (e.g., mitochondria, ribosomes, Golgi body).",
            "Mitochondria": "Double-membrane organelles that produce ATP through aerobic respiration; the 'powerhouse of the cell'.",
            "Ribosome": "Small, non-membranous organelles that synthesize proteins; found free in cytoplasm or on rough ER.",
            "Endoplasmic Reticulum (ER)": "A network of membrane-bound tubules and sacs; Rough ER (with ribosomes) synthesizes proteins; Smooth ER synthesizes lipids and detoxifies.",
            "Golgi body (apparatus/complex)": "A stack of membrane-bound cisternae that modifies, packages, and secretes cellular products; forms lysosomes and cell wall in plants.",
            "Lysosome": "A membrane-bound sac containing hydrolytic (digestive) enzymes; the 'suicidal bag' of the cell; digests waste, old organelles, and foreign material.",
            "Plastid": "A membrane-bound organelle found in plant cells; includes chloroplasts (photosynthesis), chromoplasts (pigments), and leucoplasts (storage).",
            "Chloroplast": "A green plastid containing chlorophyll; the site of photosynthesis; has its own DNA and ribosomes.",
            "Vacuole": "A membrane-bound sac (tonoplast in plants) that stores water, nutrients, and waste; large central vacuole in plant cells maintains turgor pressure.",
            "Centrosome": "An organelle near the nucleus (in animal cells) containing two centrioles; organizes the spindle fibers during cell division.",
            "Tonoplast": "The selectively permeable membrane surrounding the vacuole in plant cells.",
            "Diffusion": "The passive movement of molecules from a region of higher concentration to a region of lower concentration until equilibrium.",
            "Osmosis": "The diffusion of water molecules across a semi-permeable membrane from a region of lower solute concentration to higher solute concentration.",
            "Turgor pressure": "The pressure exerted by the cell contents against the cell wall due to water entering the vacuole; keeps plant cells rigid.",
            "Plasmolysis": "The shrinkage of the cytoplasm away from the cell wall in a plant cell placed in a hypertonic solution (water leaves the cell).",
            "Deplasmolysis": "The reversal of plasmolysis when a plasmolysed cell is placed in pure water (water re-enters the cell).",
            "Hypertonic solution": "A solution with a higher solute concentration than the cell sap; causes water to leave the cell.",
            "Hypotonic solution": "A solution with a lower solute concentration than the cell sap; causes water to enter the cell.",
            "Isotonic solution": "A solution with the same solute concentration as the cell sap; no net movement of water."
        },
        "key_concepts": {
            "cell_size": "Cells are microscopic; most are 5–100 μm. The ostrich egg is the largest cell; a mycoplasma is the smallest (~0.1 μm).",
            "plant_vs_animal_cell": "Plant cells have a cell wall, plastids (chloroplasts), and a large central vacuole; animal cells have centrosomes/centrioles and lack a cell wall and plastids.",
            "function_of_cell_membrane": "The plasma membrane is selectively (differentially) permeable, controlling entry/exit of materials, providing protection, and enabling cell communication.",
            "function_of_nucleus": "The nucleus controls all metabolic activities, stores genetic information (DNA), and directs protein synthesis and cell division.",
            "function_of_mitochondria": "Mitochondria carry out aerobic respiration (Krebs cycle and ETS) to produce ATP (energy currency of the cell).",
            "function_of_ribosomes": "Ribosomes are the site of protein synthesis (translation of mRNA into polypeptides).",
            "function_of_golgi": "The Golgi apparatus modifies, packages, and ships proteins and lipids; forms secretory vesicles, lysosomes, and (in plants) cell wall materials.",
            "function_of_lysosomes": "Lysosomes digest worn-out organelles (autophagy), food particles (heterophagy), and foreign material; release enzymes during cell death (autolysis).",
            "function_of_er": "Rough ER synthesizes and transports proteins; Smooth ER synthesizes lipids, steroids, and detoxifies drugs and poisons.",
            "function_of_chloroplast": "Chloroplasts capture light energy and convert it to chemical energy (glucose) through photosynthesis.",
            "types_of_plastids": "Chloroplasts (green, photosynthesis), chromoplasts (colored, attract pollinators), leucoplasts (colorless, store starch/oil/protein).",
            "diffusion_vs_osmosis": "Diffusion is movement of any molecules down a concentration gradient; osmosis is specifically the movement of water across a semi-permeable membrane.",
            "turgid_vs_flaccid": "A turgid cell is swollen with water (hypotonic environment); a flaccid cell is limp (isotonic); a plasmolysed cell has shrunk cytoplasm (hypertonic).",
            "importance_of_turgor": "Turgor pressure keeps non-woody plants upright, drives cell enlargement, and controls stomatal opening.",
            "unicellular_vs_multicellular": "Unicellular organisms (e.g., Amoeba, Paramecium) perform all life functions in one cell; multicellular organisms have cell division of labor among specialized cells.",
            "cell_division_importance": "Cell division enables growth, repair, replacement of dead cells, and reproduction in organisms."
        },
        "notable_figures": [
            "Robert Hooke (1635–1703) — observed cork cells under a microscope and coined the term 'cell' (1665, in 'Micrographia')",
            "Antonie van Leeuwenhoek (1632–1723) — first to observe living cells (bacteria, protozoa) with improved microscopes",
            "Matthias Schleiden (1804–1881) — proposed that all plants are made of cells (1838)",
            "Theodor Schwann (1810–1882) — proposed that all animals are made of cells (1839)",
            "Rudolf Virchow (1821–1902) — added 'all cells arise from pre-existing cells' (1855), completing the cell theory",
            "Robert Brown (1773–1858) — discovered the cell nucleus (1831)"
        ],
        "important_events": [
            "1665 — Robert Hooke published 'Micrographia', describing and naming 'cells' in cork",
            "1674 — Leeuwenhoek first observed living cells (bacteria, protozoa, sperm cells)",
            "1838 — Schleiden proposed that all plants are composed of cells",
            "1839 — Schwann extended the cell concept to animals",
            "1855 — Virchow stated 'Omnis cellula e cellula' (all cells from pre-existing cells)",
            "1931 — Ernst Ruska and Max Knoll built the first transmission electron microscope (TEM), revealing ultra-structure of cells"
        ],
        "worked_examples": [
            {"topic": "Cell Theory", "question": "Who proposed the cell theory and what are its main tenets?", "answer": "Schleiden and Schwann proposed the cell theory (1838–39). Its main tenets: (1) all living organisms are made of cells, (2) the cell is the basic unit of life. Virchow later added: (3) all cells arise from pre-existing cells."},
            {"topic": "Osmosis", "question": "A plant cell is placed in a concentrated sugar solution. What happens and why?", "answer": "The cell undergoes plasmolysis. Water moves out of the cell (from hypotonic cell sap to hypertonic sugar solution) by osmosis, causing the cytoplasm to shrink away from the cell wall."},
            {"topic": "Organelle Function", "question": "Why are mitochondria called the 'powerhouse of the cell'?", "answer": "Mitochondria carry out aerobic respiration, producing ATP (adenosine triphosphate), the energy currency used for all cellular activities."},
            {"topic": "Plant vs Animal Cell", "question": "Name three structures found in a plant cell but not in an animal cell.", "answer": "Cell wall (cellulose), plastids (chloroplasts), and a large central vacuole bounded by tonoplast."},
            {"topic": "Turgor", "question": "Why do wilted plants become turgid again when watered?", "answer": "Water enters the root and leaf cells by osmosis (soil is hypotonic to cell sap), increasing turgor pressure and making cells rigid again."}
        ],
        "exercises": [
            {"question": "State the three main points of the cell theory.", "answer": "1. All living organisms are composed of one or more cells. 2. The cell is the basic structural and functional unit of life. 3. All cells arise from pre-existing cells."},
            {"question": "Differentiate between a plant cell and an animal cell (any three differences).", "answer": "Plant cell: has cell wall, plastids, large central vacuole. Animal cell: no cell wall, no plastids, small/temporary vacuoles, has centrosomes/centrioles."},
            {"question": "Define osmosis. How does it differ from diffusion?", "answer": "Osmosis is the movement of water molecules across a semi-permeable membrane from lower to higher solute concentration. Diffusion is the movement of any molecules down a concentration gradient and does not require a semi-permeable membrane."},
            {"question": "What is plasmolysis? Give one example.", "answer": "Plasmolysis is the shrinkage of cytoplasm from the cell wall when a plant cell loses water in a hypertonic solution. Example: A leaf cell placed in concentrated salt solution."},
            {"question": "Name the organelle known as the 'suicidal bag' of the cell. Why?", "answer": "Lysosome. It contains digestive enzymes that can digest the cell's own components during autolysis (cell self-destruction)."},
            {"question": "What is the function of the nucleus?", "answer": "The nucleus controls all cellular metabolic activities, stores genetic information (DNA), and regulates protein synthesis and cell division."},
            {"question": "Why are chloroplasts important to plants?", "answer": "Chloroplasts contain chlorophyll and are the site of photosynthesis, converting light energy into chemical energy (glucose) for the plant."},
            {"question": "Explain the term 'selectively permeable membrane'.", "answer": "A selectively (differentially) permeable membrane allows only certain substances to pass through while blocking others, based on size, charge, or solubility."},
            {"question": "What happens to a red blood cell placed in pure water? Explain.", "answer": "Water enters the RBC by osmosis (water is hypotonic to the cytoplasm), causing it to swell and possibly burst (haemolysis) as animal cells lack a cell wall."},
            {"question": "Name the cell organelle that synthesizes proteins. Where is it found?", "answer": "Ribosome. It is found free in the cytoplasm or attached to the rough endoplasmic reticulum."}
        ],
        "key_facts": [
            "The word 'cell' comes from the Latin 'cella' meaning 'a little room'.",
            "Robert Hooke observed dead cork cells; Leeuwenhoek observed living cells.",
            "The human body has about 37.2 trillion cells of ~200 different types.",
            "Nerve cells (neurons) can be over 1 metre long; egg cells (yolk) are visible to the naked eye.",
            "Mitochondria and chloroplasts have their own DNA and ribosomes (endosymbiotic theory).",
            "The largest organelle in a plant cell is the central vacuole (up to 90% of cell volume).",
            "Lysosomes were discovered by Christian de Duve (1955).",
            "The plasma membrane is composed of a phospholipid bilayer with embedded proteins (fluid mosaic model, 1972)."
        ],
        "enriched_topics": [
            {
                "topic": "The Fluid Mosaic Model of the Plasma Membrane",
                "sub_topic": "Structure and Function of the Cell Membrane",
                "detailed_content": "The plasma membrane is described by the fluid mosaic model (Singer & Nicolson, 1972). It consists of a phospholipid bilayer in which proteins are embedded like a mosaic. The phospholipids have hydrophilic (water-loving) heads facing outward and hydrophobic (water-fearing) tails facing inward. The membrane is 'fluid' because lipids and proteins can move laterally. Integral proteins span the membrane (transport channels, carriers), while peripheral proteins lie on the surface (enzymes, receptors). Cholesterol (in animal cells) adds stability. This structure allows selective permeability: small non-polar molecules (O2, CO2) diffuse freely; water passes via aquaporins; ions and large molecules require transport proteins. The membrane also enables cell recognition (glycoproteins) and communication (receptors).",
                "key_concepts": ["phospholipid bilayer", "fluid mosaic model", "integral proteins", "peripheral proteins", "selective permeability", "aquaporins", "cholesterol"],
                "formulas": [],
                "examples": ["O2 and CO2 diffuse directly across the membrane", "Glucose enters cells via carrier proteins (GLUT transporters)", "Sodium-potassium pump actively transports ions"],
                "experiment": "Place fresh spinach leaves in hot water vs cold water. Hot water damages the membrane, releasing chlorophyll (green color) into the water, demonstrating membrane permeability."
            },
            {
                "topic": "Osmosis and Tonicity in Detail",
                "sub_topic": "Water Movement and Cell Behavior",
                "detailed_content": "Osmosis is driven by the difference in water potential (Ψ) across a semi-permeable membrane. Water moves from high water potential (hypotonic, more water, less solute) to low water potential (hypertonic, less water, more solute). In a plant cell: (1) Hypotonic environment → water enters → cell becomes turgid (turgor pressure builds, cell wall prevents bursting); (2) Isotonic → no net movement → flaccid cell; (3) Hypertonic → water leaves → plasmolysis (cytoplasm shrinks, plasma membrane pulls away from wall). In animal cells (no cell wall): hypotonic → swelling and lysis (haemolysis in RBCs); hypertonic → crenation (shriveling). Osmosis is vital for water absorption by roots, maintenance of cell shape, stomatal movement, and food preservation (salt/sugar creates hypertonic environment killing microbes).",
                "key_concepts": ["water potential", "turgid", "flaccid", "plasmolysis", "haemolysis", "crenation", "hypertonic", "hypotonic", "isotonic"],
                "formulas": ["Water potential (Ψ) = Solute potential (Ψs) + Pressure potential (Ψp)"],
                "examples": ["Salted pickles don't spoil (hypertonic environment kills bacteria)", "RBCs in 0.9% NaCl (isotonic) remain normal; in distilled water they burst", "Grapes swell in water (osmosis into the cell)"],
                "experiment": "Peel a grape and place it in salt water; observe shrinkage (plasmolysis). Place a plasmolysed onion peel in distilled water; observe deplasmolysis under a microscope."
            },
            {
                "topic": "Endomembrane System and Protein Trafficking",
                "sub_topic": "How Cells Synthesize, Process, and Ship Molecules",
                "detailed_content": "The endomembrane system includes the nuclear envelope, endoplasmic reticulum (ER), Golgi apparatus, lysosomes, vesicles, and plasma membrane. Proteins destined for secretion or membranes are synthesized on ribosomes of the rough ER. They enter the ER lumen for folding and modification (e.g., glycosylation). Transport vesicles carry them to the Golgi apparatus (cis face → medial → trans face), where they are further modified, sorted, and packaged. From the trans-Golgi, vesicles bud off to become: (1) secretory vesicles (release contents by exocytosis), (2) lysosomes (contain digestive enzymes), or (3) membrane vesicles (add to the plasma membrane). Smooth ER synthesizes lipids and steroids and detoxifies. This coordinated system ensures proteins reach their correct destination — a process essential for cell function, immunity (antibody secretion), and digestion (enzyme release).",
                "key_concepts": ["rough ER", "smooth ER", "Golgi apparatus", "vesicle", "exocytosis", "lysosome", "protein trafficking", "glycosylation"],
                "formulas": [],
                "examples": ["Pancreatic cells secrete insulin via this pathway", "White blood cells secrete antibodies", "Lysosomal enzymes are tagged with mannose-6-phosphate in the Golgi"],
                "experiment": "Use radioactive amino acids (e.g., ³H-leucine) in a cell culture and track the path of protein synthesis: ribosome → ER → Golgi → secretory vesicle → outside the cell (pulse-chase experiment)."
            }
        ]
    },
    {
        "id": 2,
        "title": "Structure of Chromosomes, Cell Cycle and Cell Division",
        "definitions": {
            "Chromosome": "A thread-like, highly coiled structure made of DNA and proteins (histones) found in the nucleus; carries genes and hereditary information.",
            "Chromatin": "The uncoiled, thread-like form of DNA and proteins in the nucleus during interphase; condenses into chromosomes during cell division.",
            "Gene": "A specific segment of DNA on a chromosome that codes for a particular protein or trait; the basic unit of heredity.",
            "DNA (Deoxyribonucleic Acid)": "The double-helix molecule that stores genetic information; made of nucleotides (sugar, phosphate, nitrogenous base).",
            "Nucleotide": "The building block of DNA/RNA, consisting of a pentose sugar, a phosphate group, and a nitrogenous base.",
            "Histone": "A positively charged protein around which DNA wraps to form nucleosomes; helps package DNA into chromosomes.",
            "Nucleosome": "A structural unit of chromatin consisting of DNA wound around a core of eight histone proteins.",
            "Chromatid": "One of the two identical copies of a replicated chromosome, joined at the centromere; also called a sister chromatid.",
            "Centromere": "The constricted region of a chromosome where the two sister chromatids are joined and where spindle fibers attach.",
            "Kinetochore": "A protein structure on the centromere where spindle fibers attach during cell division.",
            "Telomere": "Repetitive DNA sequences at the ends of chromosomes that protect them from degradation and fusion.",
            "Autosome": "A non-sex chromosome; in humans, chromosomes 1–22 (22 pairs).",
            "Allosome (Sex chromosome)": "Chromosomes that determine sex; in humans, X and Y (females XX, males XY).",
            "Homologous chromosomes": "A pair of chromosomes (one from each parent) with the same genes at the same loci, similar size, and shape.",
            "Diploid (2n)": "A cell containing two sets of chromosomes (one from each parent); e.g., human somatic cells (46 chromosomes).",
            "Haploid (n)": "A cell containing one set of chromosomes; e.g., human gametes (23 chromosomes).",
            "Cell cycle": "The sequence of events from the formation of a cell to its division, consisting of Interphase and M phase (Mitosis/Meiosis).",
            "Interphase": "The phase between two cell divisions, consisting of G1, S, and G2 phases; the cell grows and replicates DNA.",
            "G1 phase (Gap 1)": "The first growth phase; the cell increases in size, synthesizes RNA and proteins, and prepares for DNA replication.",
            "S phase (Synthesis)": "The phase when DNA replication occurs; each chromosome now consists of two sister chromatids.",
            "G2 phase (Gap 2)": "The second growth phase; the cell synthesizes proteins (e.g., tubulin) needed for division and checks DNA.",
            "M phase (Mitotic phase)": "The phase of cell division, including mitosis (nuclear division) and cytokinesis (cytoplasmic division).",
            "Mitosis": "Equational cell division producing two genetically identical daughter cells with the same chromosome number as the parent; occurs in somatic cells.",
            "Meiosis": "Reductional cell division producing four genetically different haploid gametes from one diploid cell; occurs in reproductive organs.",
            "Cytokinesis": "The division of the cytoplasm following nuclear division, forming two separate daughter cells.",
            "Prophase": "First stage of mitosis; chromatin condenses into chromosomes, nuclear envelope breaks down, spindle forms.",
            "Metaphase": "Second stage of mitosis; chromosomes align at the cell's equator (metaphase plate); spindle fibers attach to kinetochores.",
            "Anaphase": "Third stage of mitosis; sister chromatids separate and move to opposite poles.",
            "Telophase": "Final stage of mitosis; chromosomes decondense, nuclear envelopes reform, nucleoli reappear.",
            "Spindle fibers": "Microtubule structures that separate chromosomes during cell division; form the mitotic spindle.",
            "Crossing over": "The exchange of genetic material between non-sister chromatids of homologous chromosomes during meiosis I; increases genetic variation.",
            "Gamete": "A haploid sex cell (sperm or ovum) that fuses during fertilization to form a diploid zygote.",
            "Zygote": "The diploid cell formed by the fusion of two gametes (fertilization); develops into a new organism."
        },
        "key_concepts": {
            "chromosome_structure": "A chromosome consists of two sister chromatids (after replication) joined at the centromere. Each chromatid is a single DNA molecule wrapped around histones (beads-on-a-string → nucleosomes → solenoid → condensed chromosome).",
            "dna_double_helix": "DNA is a double helix (Watson & Crick, 1953) with two antiparallel strands held by hydrogen bonds between complementary bases: Adenine (A) pairs with Thymine (T) via 2 H-bonds; Guanine (G) pairs with Cytosine (C) via 3 H-bonds.",
            "chromosome_number": "Humans: 46 chromosomes (23 pairs: 22 autosome pairs + 1 sex chromosome pair). Females: 44+XX; Males: 44+XY. Gametes: 23 chromosomes (haploid).",
            "purpose_of_mitosis": "Mitosis ensures growth (increase in cell number), tissue repair, replacement of dead cells, and asexual reproduction, maintaining the same chromosome number (2n → 2n).",
            "purpose_of_meiosis": "Meiosis produces haploid gametes (2n → n) for sexual reproduction and introduces genetic variation through crossing over and independent assortment.",
            "interphase_is_active": "Interphase is NOT a resting phase; it is a period of intense metabolic activity, growth, and DNA replication (G1 → S → G2).",
            "dna_replication_is_semiconservative": "During replication, each new DNA molecule has one original (parent) strand and one newly synthesized strand (Meselson & Stahl, 1958).",
            "mitosis_stages": "PMAT: Prophase (condense, nucleus breaks), Metaphase (align at equator), Anaphase (chromatids separate), Telophase (nucleus reforms). Cytokinesis follows.",
            "meiosis_reduces_chromosomes": "Meiosis I is reductional (homologs separate, 2n → n); Meiosis II is equational (sister chromatids separate, like mitosis). Result: 4 haploid cells.",
            "crossing_over_variation": "Crossing over (prophase I of meiosis) and independent assortment (metaphase I) create new gene combinations, ensuring offspring are genetically unique.",
            "plant_vs_animal_mitosis": "Animal cells have centrioles that form the spindle; plant cells lack centrioles (aster-less spindle). Cytokinesis: animal cells form a cleavage furrow; plant cells form a cell plate.",
            "uncontrolled_division_cancer": "Uncontrolled, unregulated cell division leads to cancer (tumors). Normally, cell division is controlled by checkpoints and regulatory genes."
        },
        "notable_figures": [
            "Walther Flemming (1843–1905) — discovered and named 'mitosis' and 'chromatin' (1882); pioneered cytogenetics",
            "James Watson & Francis Crick (1953) — proposed the double-helix structure of DNA",
            "Rosalind Franklin (1920–1958) & Maurice Wilkins — X-ray diffraction images (Photo 51) crucial to discovering DNA structure",
            "Matthias Schleiden & Theodor Schwann — cell theory (1838–39)",
            "Meselson & Stahl (1958) — demonstrated semi-conservative DNA replication",
            "Theodor Boveri (1862–1915) — chromosome theory of inheritance"
        ],
        "important_events": [
            "1882 — Walther Flemming described mitosis and coined 'chromatin'",
            "1902 — Sutton and Boveri proposed the chromosome theory of inheritance",
            "1953 — Watson and Crick published the double-helix model of DNA",
            "1958 — Meselson and Stahl proved semi-conservative DNA replication",
            "1956 — Joe Hin Tjio and Albert Levan established the correct human chromosome number as 46"
        ],
        "worked_examples": [
            {"topic": "Chromosome Count", "question": "If a skin cell of a human has 46 chromosomes, how many chromosomes will be in a sperm cell? Explain.", "answer": "A sperm cell (gamete) will have 23 chromosomes. Gametes are produced by meiosis, which halves the chromosome number (2n → n) so that fertilization restores the diploid number (23 + 23 = 46)."},
            {"topic": "Mitosis Stage", "question": "In which stage of mitosis do chromosomes align at the equator? What is this arrangement called?", "answer": "Metaphase. The chromosomes align at the cell's equator, forming the 'metaphase plate'. Spindle fibers from opposite poles attach to the kinetochores of each chromosome."},
            {"topic": "DNA Base Pairing", "question": "If a DNA strand has the sequence A-T-G-C-C-A, what is the complementary strand?", "answer": "The complementary strand is T-A-C-G-G-T, following Chargaff's rule (A pairs with T, G pairs with C)."},
            {"topic": "Mitosis vs Meiosis", "question": "State two differences between mitosis and meiosis.", "answer": "1. Mitosis produces 2 diploid (2n) identical daughter cells; meiosis produces 4 haploid (n) genetically different cells. 2. Mitosis occurs in somatic cells; meiosis occurs in reproductive cells to form gametes."},
            {"topic": "Crossing Over", "question": "What is crossing over and why is it significant?", "answer": "Crossing over is the exchange of genetic material between non-sister chromatids of homologous chromosomes during prophase I of meiosis. It creates new combinations of alleles, increasing genetic variation in offspring."}
        ],
        "exercises": [
            {"question": "Define: (a) chromosome (b) gene (c) chromatid.", "answer": "(a) A chromosome is a DNA-protein structure in the nucleus carrying hereditary information. (b) A gene is a DNA segment coding for a specific trait. (c) A chromatid is one of the two identical copies of a replicated chromosome."},
            {"question": "What is the difference between haploid and diploid cells? Give an example of each.", "answer": "Diploid (2n) cells have two sets of chromosomes (e.g., human somatic cells, 46). Haploid (n) cells have one set (e.g., human gametes, 23)."},
            {"question": "List the four stages of mitosis in order.", "answer": "Prophase → Metaphase → Anaphase → Telophase (followed by cytokinesis)."},
            {"question": "Why is interphase called the 'preparatory phase' of the cell cycle?", "answer": "During interphase (G1, S, G2), the cell grows, synthesizes proteins and RNA, and replicates its DNA, preparing all materials needed for division."},
            {"question": "What happens during the S phase of the cell cycle?", "answer": "During the S (Synthesis) phase, DNA replication occurs; each chromosome is duplicated to form two sister chromatids joined at the centromere."},
            {"question": "Distinguish between mitosis and meiosis (any three points).", "answer": "Mitosis: 2 daughter cells, diploid, identical, in somatic cells, no crossing over. Meiosis: 4 daughter cells, haploid, genetically different, in germ cells, crossing over occurs."},
            {"question": "Explain the significance of meiosis.", "answer": "Meiosis (1) produces haploid gametes for sexual reproduction, (2) maintains the constant chromosome number across generations, and (3) introduces genetic variation through crossing over and independent assortment."},
            {"question": "What is a nucleosome? Describe its structure.", "answer": "A nucleosome is the basic unit of chromatin: a segment of DNA (~146 base pairs) wrapped around a core of eight histone proteins (two each of H2A, H2B, H3, H4)."},
            {"question": "Name the two types of chromosomes in humans. What is the sex chromosome combination in males and females?", "answer": "Autosomes (22 pairs) and allosomes/sex chromosomes (1 pair). Males: XY; Females: XX."},
            {"question": "What would happen if mitosis occurred without cytokinesis?", "answer": "A single cell with two nuclei (a binucleate cell) would form. This occurs naturally in some cells (e.g., liver cells) but generally, failure of cytokinesis leads to abnormal cells."}
        ],
        "key_facts": [
            "Human somatic cells have 46 chromosomes (23 pairs); gametes have 23.",
            "DNA was first isolated by Friedrich Miescher (1869); its structure was solved in 1953.",
            "Chargaff's rules: %A = %T and %G = %C in double-stranded DNA.",
            "The human genome has ~3 billion base pairs and ~20,000–25,000 genes.",
            "Telomeres shorten with each cell division; when too short, the cell stops dividing (Hayflick limit).",
            "Cancer results from uncontrolled cell division due to mutations in regulatory genes (oncogenes, tumor suppressors).",
            "Mitosis in plants occurs in the apical meristems (root and shoot tips) for growth.",
            "The cell cycle is regulated by cyclins and cyclin-dependent kinases (CDKs)."
        ],
        "enriched_topics": [
            {
                "topic": "The Cell Cycle and Its Regulation",
                "sub_topic": "Checkpoints and Control of Cell Division",
                "detailed_content": "The cell cycle is tightly regulated by internal and external signals to ensure accurate division. Key checkpoints: (1) G1 checkpoint (Restriction point) — checks cell size, nutrients, growth factors, and DNA damage; if conditions are unfavorable, the cell may enter G0 (quiescent state). (2) G2 checkpoint — verifies DNA replication is complete and checks for DNA damage before mitosis. (3) M checkpoint (Spindle checkpoint) — ensures all chromosomes are properly attached to spindle fibers before anaphase. Regulatory proteins include cyclins (whose levels rise and fall) and cyclin-dependent kinases (CDKs) that phosphorylate target proteins to drive the cycle. External signals include growth factors and contact inhibition (cells stop dividing when they touch). Failure of these controls leads to uncontrolled division and cancer.",
                "key_concepts": ["G1 checkpoint", "G2 checkpoint", "M checkpoint", "cyclin", "CDK", "G0 phase", "contact inhibition", "cancer"],
                "formulas": [],
                "examples": ["Most adult cells are in G0 (e.g., neurons, muscle cells)", "Growth factors stimulate cells to re-enter the cycle from G0", "Cancer cells ignore checkpoints and divide uncontrollably"],
                "experiment": "Observe onion root tip squashes under a microscope to count cells in each phase; the majority will be in interphase, demonstrating that interphase is the longest part of the cell cycle."
            },
            {
                "topic": "DNA Replication — Semi-Conservative Mechanism",
                "sub_topic": "How Genetic Information Is Copied",
                "detailed_content": "DNA replication occurs in the S phase and is semi-conservative: each new DNA molecule contains one original (parental) strand and one newly synthesized strand. Steps: (1) Helicase unwinds and unzips the double helix by breaking H-bonds between bases, forming a replication fork. (2) Single-strand binding proteins stabilize the strands. (3) DNA polymerase adds complementary nucleotides to each template strand in the 5'→3' direction (A with T, G with C). (4) The leading strand is synthesized continuously; the lagging strand is made in short Okazaki fragments joined by DNA ligase. (5) Primase lays down RNA primers to start synthesis. Proofreading by DNA polymerase ensures high fidelity. This precise copying ensures genetic continuity from cell to cell and generation to generation.",
                "key_concepts": ["helicase", "DNA polymerase", "replication fork", "leading strand", "lagging strand", "Okazaki fragments", "ligase", "semi-conservative"],
                "formulas": [],
                "examples": ["Leading strand: continuous synthesis toward the fork", "Lagging strand: discontinuous Okazaki fragments", "DNA polymerase proofreads and corrects ~1 error in 10⁹ bases"],
                "experiment": "Meselson-Stahl experiment (1958): grew E. coli in ¹⁵N (heavy) medium, then switched to ¹⁴N (light). After one generation, DNA was intermediate density (hybrid), proving semi-conservative replication."
            },
            {
                "topic": "Meiosis and Genetic Diversity",
                "sub_topic": "Sources of Variation in Sexual Reproduction",
                "sub_topic_dup": "",
                "detailed_content": "Meiosis generates genetic diversity through two key mechanisms: (1) Crossing over (recombination) — during prophase I, homologous chromosomes pair (synapsis) and exchange segments at chiasmata, creating new allele combinations on each chromosome. (2) Independent assortment — during metaphase I, homologous pairs line up randomly at the equator; each pair orients independently, so the combination of maternal and paternal chromosomes in gametes is random. In humans (23 pairs), independent assortment alone can produce 2²³ (≈8.4 million) different gamete types. Fertilization (random fusion of sperm and egg) further multiplies variation (8.4M × 8.4M ≈ 70 trillion possible zygotes). This diversity is the raw material for evolution and adaptation, ensuring populations can survive environmental changes.",
                "key_concepts": ["crossing over", "chiasma", "synapsis", "independent assortment", "genetic recombination", "variation", "bivalent/tetrad"],
                "formulas": ["Possible gamete combinations = 2ⁿ (n = haploid number); for humans 2²³ ≈ 8.4 million"],
                "examples": ["Siblings (except identical twins) are genetically different", "Crossing over can separate linked genes", "Down syndrome results from nondisjunction (meiotic error)"],
                "experiment": "Observe meiosis in lily anther slides; identify cells in prophase I (with visible chiasmata) and metaphase I (paired homologs at equator) to see crossing over and independent assortment."
            }
        ]
    },
    {
        "id": 3,
        "title": "Genetics — Some Basic Fundamentals",
        "definitions": {
            "Genetics": "The branch of biology that deals with the study of heredity and variation in organisms.",
            "Heredity": "The transmission of characters (traits) from parents to offspring through genes.",
            "Variation": "The differences in traits among individuals of the same species or between parents and offspring.",
            "Gene": "A unit of heredity; a segment of DNA that codes for a specific protein or trait.",
            "Allele (Allelomorph)": "One of two or more alternative forms of a gene occupying the same locus on homologous chromosomes (e.g., T for tall, t for dwarf).",
            "Locus": "The specific position of a gene on a chromosome.",
            "Genotype": "The genetic makeup of an organism with respect to a trait (e.g., TT, Tt, tt).",
            "Phenotype": "The observable physical or physiological characteristic of an organism (e.g., tall, dwarf).",
            "Homozygous": "Having two identical alleles for a trait (e.g., TT or tt); produces only one type of gamete.",
            "Heterozygous": "Having two different alleles for a trait (e.g., Tt); produces two types of gametes.",
            "Dominant allele": "An allele that expresses its trait even in the presence of a recessive allele (denoted by a capital letter, e.g., T).",
            "Recessive allele": "An allele that expresses its trait only when homozygous (denoted by a small letter, e.g., t).",
            "Monohybrid cross": "A cross between two parents differing in one pair of contrasting characters.",
            "Dihybrid cross": "A cross between two parents differing in two pairs of contrasting characters.",
            "Punnett square": "A grid used to predict the genotypic and phenotypic ratios of offspring from a genetic cross.",
            "Law of Dominance": "Mendel's first law: in a heterozygote, the dominant allele masks the expression of the recessive allele.",
            "Law of Segregation (Purity of Gametes)": "Mendel's second law: the two alleles of a gene separate (segregate) during gamete formation so that each gamete carries only one allele.",
            "Law of Independent Assortment": "Mendel's third law: alleles of different genes assort independently of one another during gamete formation (applies to genes on different chromosomes).",
            "Test cross": "A cross between an individual with a dominant phenotype (unknown genotype) and a homozygous recessive individual to determine the unknown genotype.",
            "Back cross": "A cross between an F1 hybrid and either of the two parents.",
            "Codominance": "A pattern of inheritance where both alleles in a heterozygote are fully expressed (e.g., AB blood group).",
            "Incomplete dominance": "A pattern where the heterozygote shows an intermediate phenotype between the two homozygotes (e.g., pink flowers from red × white).",
            "Sex-linked inheritance": "Inheritance of genes located on the sex chromosomes (usually X chromosome), e.g., colour blindness, haemophilia.",
            "Mutation": "A sudden, heritable change in the DNA sequence that can create new alleles and variation.",
            "Chromosomal aberration": "A change in the structure or number of chromosomes (e.g., deletion, duplication, Down syndrome).",
            "Karyotype": "A organized profile of an individual's chromosomes, arranged by size and shape, used to detect chromosomal abnormalities.",
            "Pedigree analysis": "A diagram showing the inheritance of a trait across generations in a family.",
            "Down syndrome": "A genetic disorder caused by trisomy of chromosome 21 (47 chromosomes instead of 46), causing intellectual disability and characteristic features.",
            "Genetic engineering": "The direct manipulation of an organism's genes using biotechnology (e.g., inserting a gene for insulin production into bacteria)."
        },
        "key_concepts": {
            "mendel_experiments": "Gregor Mendel (1822–1884), the 'Father of Genetics', conducted hybridization experiments on garden pea (Pisum sativum) plants from 1856–1863, studying seven pairs of contrasting traits.",
            "pea_traits": "Mendel's seven traits: (1) plant height (tall/dwarf), (2) flower color (purple/white), (3) seed shape (round/wrinkled), (4) seed color (yellow/green), (5) pod shape (inflated/constricted), (6) pod color (green/yellow), (7) flower position (axial/terminal).",
            "monohybrid_ratio": "A monohybrid cross (e.g., Tt × Tt) gives a phenotypic ratio of 3:1 (dominant:recessive) and a genotypic ratio of 1:2:1 (homozygous dominant : heterozygous : homozygous recessive) in F2.",
            "dihybrid_ratio": "A dihybrid cross (e.g., RrYy × RrYy) gives a phenotypic ratio of 9:3:3:1 in F2, demonstrating independent assortment.",
            "dominance": "In a heterozygote (Tt), the dominant allele (T) is expressed in the phenotype, while the recessive allele (t) is masked but still present and can be passed to offspring.",
            "segregation": "During gamete formation, the two alleles of a gene separate so each gamete gets only one. This is why a Tt plant produces T and t gametes in equal proportion.",
            "independent_assortment": "Genes on different chromosomes assort independently during meiosis, so the inheritance of one trait does not affect another (unless they are linked).",
            "test_cross_application": "A test cross reveals whether a dominant-phenotype individual is homozygous (TT → all dominant offspring) or heterozygous (Tt → 1:1 dominant:recessive).",
            "codominance_abo": "In ABO blood groups, Iᴬ and Iᴮ are codominant (both expressed in type AB), and both are dominant over i (type O).",
            "incomplete_dominance_example": "In snapdragons (Antirrhinum), red (RR) × white (WW) gives pink (RW) F1; F2 gives 1 red : 2 pink : 1 white — a 1:2:1 ratio matching genotype.",
            "sex_determination": "In humans, females are XX (homogametic, produce only X eggs) and males are XY (heterogametic, produce X or Y sperm). The father's sperm determines the sex of the child.",
            "sex_linked_disorders": "Colour blindness and haemophilia are X-linked recessive disorders; they affect males more often because males have only one X chromosome (XY).",
            "mutation_source": "Mutations are the ultimate source of new alleles and genetic variation; they can be caused by radiation, chemicals, or replication errors.",
            "genetic_disorders": "Examples: colour blindness, haemophilia (X-linked); sickle-cell anaemia, albinism, phenylketonuria (autosomal recessive); Down syndrome (chromosomal)."
        },
        "notable_figures": [
            "Gregor Mendel (1822–1884) — 'Father of Genetics'; discovered the laws of inheritance through pea plant experiments (published 1866)",
            "Thomas Hunt Morgan (1866–1945) — used Drosophila (fruit fly) to establish the chromosomal theory of inheritance and sex-linked inheritance",
            "Wilhelm Johannsen (1857–1927) — coined the terms 'gene', 'genotype', and 'phenotype' (1909)",
            "Archibald Garrod (1857–1936) — proposed 'inborn errors of metabolism', linking genes to enzymes",
            "Beadle & Tatum (1941) — 'one gene, one enzyme' hypothesis using Neurospora",
            "Rosalind Franklin, Watson & Crick — DNA structure (1953), foundation of molecular genetics"
        ],
        "important_events": [
            "1865–66 — Mendel presented and published his laws of inheritance",
            "1900 — Hugo de Vries, Carl Correns, and Erich von Tschermak independently rediscovered Mendel's work",
            "1905 — William Bateson coined the term 'genetics' and 'allele'",
            "1910 — Thomas Hunt Morgan discovered sex-linked inheritance in Drosophila (white-eye mutation)",
            "1953 — Watson and Crick determined the structure of DNA, explaining the molecular basis of inheritance"
        ],
        "worked_examples": [
            {"topic": "Monohybrid Cross", "question": "A homozygous tall pea plant (TT) is crossed with a homozygous dwarf plant (tt). What will be the phenotype of the F1 and the ratio in F2?", "answer": "F1: All tall (Tt). Selfing F1 (Tt × Tt) gives F2: phenotypic ratio 3 tall : 1 dwarf; genotypic ratio 1 TT : 2 Tt : 1 tt."},
            {"topic": "Test Cross", "question": "How would you determine whether a tall pea plant is TT or Tt?", "answer": "Perform a test cross: cross the tall plant with a homozygous dwarf (tt). If all offspring are tall, the plant is TT. If the offspring are 1 tall : 1 dwarf, the plant is Tt."},
            {"topic": "Dihybrid Cross", "question": "In a dihybrid cross (RrYy × RrYy), what is the phenotypic ratio in F2?", "answer": "The F2 phenotypic ratio is 9:3:3:1 — 9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green, demonstrating independent assortment."},
            {"topic": "Sex-Linked Inheritance", "question": "A colour-blind man marries a woman with normal vision (homozygous). What will be the vision of their children?", "answer": "Father: XᶜY (colour-blind); Mother: XX (normal). All daughters are carriers (XᶜX, normal vision); all sons are normal (XY). The trait may appear in grandsons."},
            {"topic": "Incomplete Dominance", "question": "In snapdragons, red (RR) is crossed with white (WW). The F1 is pink. What is this pattern called and what is the F2 ratio?", "answer": "This is incomplete dominance. F1: all pink (RW). F2 (RW × RW): 1 red (RR) : 2 pink (RW) : 1 white (WW) — both phenotypic and genotypic ratios are 1:2:1."}
        ],
        "exercises": [
            {"question": "Define: (a) genotype (b) phenotype (c) allele.", "answer": "(a) Genotype is the genetic makeup of an organism for a trait (e.g., Tt). (b) Phenotype is the observable expression of a trait (e.g., tall). (c) An allele is an alternative form of a gene."},
            {"question": "State Mendel's Law of Segregation.", "answer": "The two alleles of a gene separate (segregate) during gamete formation so that each gamete carries only one allele for each trait (also called the Law of Purity of Gametes)."},
            {"question": "What is a monohybrid cross? Give the phenotypic and genotypic ratios of the F2 generation.", "answer": "A monohybrid cross involves one pair of contrasting traits. F2 phenotypic ratio: 3:1 (dominant:recessive). Genotypic ratio: 1:2:1 (homozygous dominant : heterozygous : homozygous recessive)."},
            {"question": "Explain the term 'test cross'. How is it useful?", "answer": "A test cross is mating an individual with a dominant phenotype (unknown genotype) with a homozygous recessive individual. It determines whether the dominant individual is homozygous or heterozygous based on offspring ratios."},
            {"question": "Why do males show sex-linked disorders more often than females?", "answer": "Males have one X and one Y chromosome (XY). A recessive allele on the X chromosome (e.g., for colour blindness) will be expressed in males because there is no corresponding allele on Y to mask it. Females (XX) need two copies to express the disorder."},
            {"question": "Differentiate between homozygous and heterozygous conditions.", "answer": "Homozygous: two identical alleles (TT or tt); produces one type of gamete. Heterozygous: two different alleles (Tt); produces two types of gametes and shows the dominant trait."},
            {"question": "What is the phenotypic ratio of a dihybrid cross? Name the law it demonstrates.", "answer": "9:3:3:1. It demonstrates Mendel's Law of Independent Assortment."},
            {"question": "A man with blood group A (heterozygous) marries a woman with blood group B (heterozygous). What blood groups can their children have?", "answer": "Father: Iᴬi; Mother: Iᴮi. Children can be: A (Iᴬi), B (Iᴮi), AB (IᴬIᴮ), or O (ii) — all four blood groups are possible."},
            {"question": "What is a mutation? State one cause.", "answer": "A mutation is a sudden, heritable change in the DNA sequence. Causes: X-rays, UV radiation, chemicals (mutagens), or errors during DNA replication."},
            {"question": "What is Down syndrome? What causes it?", "answer": "Down syndrome is a genetic disorder characterized by intellectual disability and distinct physical features. It is caused by trisomy 21 — an extra copy of chromosome 21 (47 chromosomes instead of 46), usually due to nondisjunction during meiosis."}
        ],
        "key_facts": [
            "Mendel worked on garden pea (Pisum sativum) for 7 years (1856–1863).",
            "Mendel studied 7 pairs of contrasting traits in pea plants.",
            "Mendel's work was ignored until 1900 when it was rediscovered by de Vries, Correns, and von Tschermak.",
            "Thomas Hunt Morgan won the Nobel Prize (1933) for his work on Drosophila genetics.",
            "The human genome project (completed 2003) mapped all ~20,000–25,000 human genes.",
            "Colour blindness affects ~8% of males and ~0.5% of females worldwide.",
            "Sickle-cell anaemia is caused by a single base mutation in the haemoglobin gene.",
            "CRISPR-Cas9 is a modern gene-editing tool that allows precise DNA modification."
        ],
        "enriched_topics": [
            {
                "topic": "Mendel's Experimental Design and Why Peas?",
                "sub_topic": "The Foundation of Modern Genetics",
                "detailed_content": "Mendel's success was due to his meticulous experimental design. He chose the garden pea (Pisum sativum) because: (1) it has several clearly contrasting traits (e.g., tall/dwarf, round/wrinkled), (2) it is self-pollinating but can be cross-pollinated manually, (3) it has a short life cycle and produces many offspring, (4) it is easy to cultivate. Mendel studied one trait at a time (monohybrid), then two (dihybrid), keeping careful records and applying mathematical (statistical) analysis — a novel approach in biology. He performed thousands of crosses over 7 years, tracking ~28,000 plants. His quantitative approach revealed consistent ratios (3:1, 9:3:3:1), leading to the laws of inheritance. This work laid the foundation for modern genetics, though it went unrecognized until 1900.",
                "key_concepts": ["Pisum sativum", "contrasting traits", "self-pollination", "cross-pollination", "quantitative analysis", "true-breeding", "P, F1, F2 generations"],
                "formulas": [],
                "examples": ["Mendel removed stamens (emasculation) to prevent self-pollination before cross-pollinating", "He tracked traits over multiple generations to confirm ratios", "True-breeding (homozygous) parents ensured predictable results"],
                "experiment": "Perform a simple monohybrid cross simulation using coins (heads = dominant T, tails = recessive t). Flip two coins 100 times to model Tt × Tt; tally offspring to observe the ~3:1 phenotypic ratio."
            },
            {
                "topic": "Beyond Mendel — Non-Mendelian Inheritance",
                "sub_topic": "Exceptions and Extensions to Mendel's Laws",
                "detailed_content": "Not all inheritance follows Mendel's simple dominant-recessive pattern. Key exceptions: (1) Incomplete dominance — the heterozygote shows an intermediate phenotype (e.g., pink snapdragons from red × white); ratio 1:2:1. (2) Codominance — both alleles are fully expressed (e.g., AB blood group; roan cattle with both red and white hairs). (3) Multiple alleles — a gene with more than two alleles in a population (e.g., ABO blood groups: Iᴬ, Iᴮ, i). (4) Polygenic inheritance — a trait controlled by multiple genes (e.g., human skin color, height), producing a continuous range. (5) Pleiotropy — one gene affects multiple traits (e.g., the gene for sickle-cell anaemia affects red cell shape, oxygen transport, and organ function). (6) Linkage — genes on the same chromosome tend to be inherited together (violates independent assortment). These patterns show that inheritance is more complex than Mendel's original model.",
                "key_concepts": ["incomplete dominance", "codominance", "multiple alleles", "polygenic inheritance", "pleiotropy", "linkage", "ABO blood group"],
                "formulas": [],
                "examples": ["ABO blood group: Iᴬ and Iᴮ are codominant; both dominant over i", "Human skin color is polygenic (controlled by 3+ genes)", "Sickle-cell gene is pleiotropic (affects multiple systems)"],
                "experiment": "Cross red (RR) and white (WW) four-o'clock flowers; observe pink (RW) F1 offspring demonstrating incomplete dominance. Self-pollinate F1 to get 1 red : 2 pink : 1 white."
            },
            {
                "topic": "Sex Determination and Sex-Linked Traits",
                "sub_topic": "How Sex Is Decided and Why Some Disorders Prefer Males",
                "detailed_content": "In humans, sex is determined by the X and Y chromosomes. Females are homogametic (XX) — all eggs carry an X. Males are heterogametic (XY) — sperm carry either X or Y. Fertilization by an X-sperm gives a female (XX); by a Y-sperm, a male (XY). Thus, the father determines the child's sex. Some genes are located only on the X chromosome (X-linked); the Y chromosome carries few genes (mostly for male sex determination). X-linked recessive disorders (e.g., colour blindness, haemophilia) are more common in males because they have only one X — a single recessive allele is expressed. Females need two copies (one on each X) to be affected; with one copy, they are carriers. Y-linked traits (e.g., hypertrichosis — hairy ears) pass only from father to son. Understanding sex-linked inheritance is crucial for genetic counseling and predicting disorder risk in families.",
                "key_concepts": ["homogametic", "heterogametic", "X-linked", "Y-linked", "carrier", "colour blindness", "haemophilia", "nondisjunction"],
                "formulas": [],
                "examples": ["A carrier mother (XᶜX) and normal father (XY): 50% sons colour-blind, 50% daughters carriers", "Haemophilia affected the royal families of Europe (Queen Victoria was a carrier)", "Turner syndrome (XO) and Klinefelter syndrome (XXY) result from sex chromosome nondisjunction"],
                "experiment": "Draw a pedigree chart for colour blindness in a family; identify carriers (shaded half-circle) and affected individuals (fully shaded) to trace X-linked inheritance across generations."
            }
        ]
    },
    {
        "id": 4,
        "title": "Absorption by Roots — The Process Involved",
        "definitions": {
            "Absorption": "The process by which roots take in water and dissolved minerals from the soil.",
            "Imbibition": "The absorption of water by solid, hydrophilic colloids (imbibants) without forming a solution, causing swelling (e.g., dry seeds, wood).",
            "Diffusion": "The passive movement of molecules from a region of higher concentration to lower concentration until equilibrium is reached.",
            "Osmosis": "The diffusion of water across a semi-permeable membrane from a region of lower solute concentration to higher solute concentration.",
            "Root hair": "A thin, tubular extension of a root epidermal (piliferous) cell that increases surface area for water and mineral absorption.",
            "Semi-permeable membrane": "A membrane that allows water molecules to pass but restricts dissolved solutes (e.g., the cell membrane and tonoplast).",
            "Turgor pressure (TP)": "The hydrostatic pressure exerted by the cell contents against the cell wall due to water entry.",
            "Osmotic pressure (OP)": "The pressure required to prevent the inward flow of water across a semi-permeable membrane; a measure of solute concentration.",
            "Wall pressure (WP)": "The pressure exerted by the cell wall on the cell contents, opposing turgor pressure.",
            "Suction pressure (SP) / Diffusion Pressure Deficit (DPD)": "The net force drawing water into a cell; DPD = OP − TP. Water moves from low DPD to high DPD.",
            "Girdling (ringing) experiment": "An experiment where a ring of bark (phloem) is removed from a stem to demonstrate that water travels through the xylem, not phloem.",
            "Active transport": "The movement of minerals against a concentration gradient using energy (ATP); requires carrier proteins.",
            "Passive transport": "The movement of substances down a concentration gradient without energy input (e.g., diffusion, osmosis).",
            "Endodermis": "The innermost layer of the cortex with a Casparian strip; controls the passage of water and minerals into the stele.",
            "Casparian strip": "A band of suberin (waxy material) in the endodermal cell walls that blocks the apoplastic pathway, forcing water through the symplast.",
            "Apoplast pathway": "The movement of water through cell walls and intercellular spaces (outside the plasma membrane).",
            "Symplast pathway": "The movement of water through the cytoplasm of cells connected by plasmodesmata (inside the plasma membrane).",
            "Xylem": "Vascular tissue that conducts water and minerals upward from roots to shoots; also provides mechanical support.",
            "Transpiration pull": "The tension (negative pressure) created by transpiration that pulls water up the xylem as a continuous column.",
            "Root pressure": "A positive pressure generated in the roots that pushes water upward; can cause guttation."
        },
        "key_concepts": {
            "root_hair_structure": "Root hairs are unicellular extensions of epidermal cells, located in the zone of maturation. They greatly increase the surface area for absorption and are in direct contact with the soil water film.",
            "water_absorption_pathway": "Water enters root hairs by osmosis → moves through cortex (apoplast/symplast) → endodermis (regulated by Casparian strip) → pericycle → xylem → up the stem.",
            "soil_water_types": "Gravitational water (drains away), capillary water (held in soil pores, available to plants), hygroscopic water (tightly bound to soil particles, unavailable). Plants absorb capillary water.",
            "osmosis_in_root_hairs": "Root hair cell sap has a higher solute concentration than soil water (hypertonic), so water enters by osmosis, making the cell turgid.",
            "mineral_absorption": "Minerals are absorbed as ions (K⁺, NO₃⁻, Ca²⁺, etc.) mainly by active transport against the concentration gradient, requiring energy from respiration.",
            "dpd_concept": "Diffusion Pressure Deficit (DPD) = Osmotic Pressure (OP) − Turgor Pressure (TP). Water always moves from a cell/region of lower DPD to higher DPD.",
            "turgid_cell_dpd": "In a fully turgid cell, TP = OP, so DPD = 0; no more water enters. In a flaccid cell, TP = 0, so DPD = OP (maximum water uptake).",
            "root_pressure_guttation": "Root pressure builds when water absorption exceeds transpiration (e.g., at night); it can push water up and cause guttation (water droplets from hydathodes at leaf margins).",
            "transpiration_pull_theory": "The cohesion-tension theory: water molecules cohere (stick together via H-bonds) and adhere to xylem walls; transpiration from leaves creates tension that pulls the continuous water column upward.",
            "girdling_evidence": "In a girdled plant, water still rises (xylem intact) but sugars accumulate above the ring (phloem removed), proving water travels in xylem and food in phloem.",
            "factors_affecting_absorption": "Temperature (higher → faster), soil water availability, soil aeration (oxygen needed for respiration/active transport), and soil solute concentration (too high → plasmolysis).",
            "hydroponics": "Growing plants in nutrient solutions without soil; demonstrates that soil is not essential, only the dissolved minerals and water are."
        },
        "notable_figures": [
            "Stephen Hales (1677–1761) — 'Father of Plant Physiology'; measured transpiration and root pressure",
            "Nikolaus Pringsheim (1823–1894) — studied osmosis and semipermeable membranes",
            "Manfred Molisch (1856–1937) — demonstrated guttation and root pressure",
            "Friedrich Wilhelm Nobbe — early work on seed imbibition"
        ],
        "important_events": [
            "1727 — Stephen Hales published 'Vegetable Staticks', measuring plant water relations",
            "19th century — Development of the osmometer to study osmosis quantitatively",
            "1939 — Hoagland and Arnon developed the standard nutrient solution for hydroponics"
        ],
        "worked_examples": [
            {"topic": "Osmosis", "question": "Why do root hair cells absorb water from the soil?", "answer": "The cell sap of root hairs has a higher concentration of solutes than the soil water. Water moves into the root hair by osmosis (from hypotonic soil to hypertonic cell sap) across the semi-permeable membrane."},
            {"topic": "DPD", "question": "Cell A has OP 10 atm and TP 4 atm. Cell B has OP 8 atm and TP 3 atm. In which direction will water flow?", "answer": "DPD of A = 10 − 4 = 6 atm. DPD of B = 8 − 3 = 5 atm. Water flows from lower DPD (B) to higher DPD (A), i.e., from B to A."},
            {"topic": "Root Hair Function", "question": "What would happen if a plant's root hairs were removed?", "answer": "Water and mineral absorption would drastically decrease because root hairs provide the large surface area needed for efficient osmosis and active transport. The plant would wilt and may die."},
            {"topic": "Mineral Absorption", "question": "Why is oxygen important for mineral absorption in roots?", "answer": "Minerals are absorbed by active transport, which requires energy (ATP) from aerobic respiration. Oxygen is essential for respiration; without it, ATP production falls and mineral uptake is reduced."},
            {"topic": "Guttation", "question": "Under what conditions does guttation occur and what causes it?", "answer": "Guttation occurs when root pressure is high and transpiration is low (early morning or night). Water is pushed up by root pressure and exudes as droplets from hydathodes at leaf margins."}
        ],
        "exercises": [
            {"question": "Define: (a) imbibition (b) osmosis (c) turgor pressure.", "answer": "(a) Imbibition is the absorption of water by hydrophilic colloids causing swelling. (b) Osmosis is the movement of water across a semi-permeable membrane from low to high solute concentration. (c) Turgor pressure is the pressure of cell contents against the cell wall due to water entry."},
            {"question": "Describe the pathway of water from soil to xylem.", "answer": "Soil water → root hair (osmosis) → cortical cells (apoplast/symplast) → endodermis (Casparian strip regulates) → pericycle → xylem vessels."},
            {"question": "What is the difference between active and passive transport?", "answer": "Passive transport (diffusion, osmosis) moves substances down a concentration gradient without energy. Active transport moves substances against the gradient using ATP energy."},
            {"question": "Explain the term 'Diffusion Pressure Deficit' (DPD).", "answer": "DPD is the net force that draws water into a cell. DPD = OP − TP. Water moves from low DPD to high DPD. A flaccid cell has DPD = OP (max); a turgid cell has DPD = 0."},
            {"question": "What is the role of the Casparian strip in water absorption?", "answer": "The Casparian strip (suberin band in endodermis) blocks the apoplastic pathway, forcing water and solutes to pass through the selectively permeable plasma membrane, regulating entry into the stele."},
            {"question": "Distinguish between root pressure and transpiration pull.", "answer": "Root pressure is a positive pressure generated in roots (pushes water up); occurs at night/low transpiration. Transpiration pull is a negative pressure (tension) from water loss at leaves (pulls water up); dominant during the day."},
            {"question": "Why do wilted lettuce leaves become crisp when placed in water?", "answer": "Water enters the leaf cells by osmosis, increasing turgor pressure and making the cells rigid (turgid), restoring crispness."},
            {"question": "What is guttation? How does it differ from dew?", "answer": "Guttation is the exudation of water droplets from hydathodes at leaf margins due to root pressure (internal). Dew is condensation of atmospheric water vapor on leaf surfaces (external)."},
            {"question": "Name two factors that affect the rate of water absorption.", "answer": "Temperature (higher increases absorption) and soil water availability; also soil aeration and solute concentration."},
            {"question": "What is hydroponics? State one advantage.", "answer": "Hydroponics is growing plants in nutrient solutions without soil. Advantage: precise control of nutrients, higher yields, no soil-borne diseases, water conservation."}
        ],
        "key_facts": [
            "A single rye plant can have ~14 billion root hairs with a total surface area of ~400 m².",
            "Capillary water is the main source of water for plants; gravitational and hygroscopic water are largely unavailable.",
            "The Casparian strip is made of suberin, a waxy, water-impermeable substance.",
            "Root pressure can push water up to ~20 metres; transpiration pull can raise water over 100 m in tall trees.",
            "Guttation droplets contain dissolved minerals (unlike pure dew).",
            "Imbibition generates great force — a wet wooden peg can split a stone; a germinating seed can crack pavement.",
            "Aquatic plants absorb dissolved oxygen and minerals directly through their entire surface.",
            "Excess fertilizer can cause 'fertilizer burn' — soil becomes hypertonic, water leaves root cells (plasmolysis)."
        ],
        "enriched_topics": [
            {
                "topic": "The Cohesion-Tension Theory of Water Transport",
                "sub_topic": "How Water Rises to the Top of Tall Trees",
                "detailed_content": "The cohesion-tension (transpiration pull) theory, proposed by Dixon and Joly (1894), explains how water rises to great heights in plants. Transpiration from leaf mesophyll cells creates a negative pressure (tension) in the xylem. Water molecules have strong cohesive forces (hydrogen bonds between them) and adhesive forces (attraction to xylem walls), forming a continuous, unbroken column. As water evaporates from the leaf surface, the tension is transmitted down the column to the roots, pulling water upward. This 'pull' can generate tensions of -2 to -3 MPa, sufficient to raise water over 100 m. The theory relies on: (1) continuous water columns in xylem, (2) strong cohesion of water, (3) adhesion to xylem walls, (4) intact, narrow xylem vessels (to prevent cavitation/air bubbles). This passive mechanism requires no metabolic energy from the plant.",
                "key_concepts": ["cohesion", "adhesion", "tension", "transpiration pull", "xylem", "Dixon and Joly", "cavitation", "water column"],
                "formulas": ["Tension can reach -2 to -3 MPa (megapascals)"],
                "examples": ["A redwood tree (100+ m) transports water to its top via transpiration pull", "Cavitation (air bubble) breaks the water column and blocks a vessel", "Glycerol or surfactants reduce cohesion and disrupt the water column"],
                "experiment": "Cut a leafy shoot underwater and place it in a tube of colored water; as transpiration occurs, the colored water rises. Measure the rate of rise under different conditions (wind, humidity, light) to see transpiration's effect."
            },
            {
                "topic": "Apoplast vs Symplast Pathways",
                "sub_topic": "Two Routes for Water Through the Cortex",
                "detailed_content": "Water moves from root hairs to xylem via two parallel pathways. (1) Apoplast pathway: water moves through the porous cell walls and intercellular spaces without crossing any membrane. This is the faster route and dominates in the cortex. (2) Symplast pathway: water moves through the cytoplasm of cells, passing from cell to cell via plasmodesmata (cytoplasmic bridges). This route crosses membranes (osmosis) and is slower. At the endodermis, the Casparian strip (suberin) blocks the apoplastic route, forcing all water and solutes to cross the plasma membrane (enter the symplast). This checkpoint allows the plant to selectively control which minerals enter the xylem. Once in the stele, water re-enters the apoplast (xylem vessels). This dual pathway ensures both efficient bulk flow and selective regulation.",
                "key_concepts": ["apoplast", "symplast", "plasmodesmata", "Casparian strip", "endodermis", "selective uptake", "cell wall"],
                "formulas": [],
                "examples": ["~90% of water moves via apoplast in the cortex", "The endodermis acts as a 'security checkpoint' for minerals", "Plasmodesmata connect the cytoplasm of adjacent cells"],
                "experiment": "Use a dye (e.g., eosin) in water and observe its path through a root cross-section under a microscope; the dye will show the apoplastic route through cell walls and be blocked at the endodermis."
            },
            {
                "topic": "Mineral Nutrition and Active Uptake",
                "sub_topic": "How Roots Absorb Essential Ions",
                "detailed_content": "Plants need ~17 essential mineral elements. Major (macronutrients): N, P, K, Ca, Mg, S. Micronutrients: Fe, Mn, Zn, Cu, B, Mo, Cl, Ni. Minerals are present in soil as ions (NO₃⁻, K⁺, Ca²⁺, PO₄³⁻, etc.). Since ion concentrations are usually higher inside root cells than in soil, minerals are absorbed against the concentration gradient by active transport. This requires: (1) carrier proteins/pumps in the plasma membrane, (2) energy (ATP) from respiration. Examples: the proton pump (H⁺-ATPase) creates an electrochemical gradient that drives ion uptake (co-transport). Deficiency symptoms: N deficiency → yellowing (chlorosis) of old leaves; K deficiency → brown leaf edges; Fe deficiency → interveinal chlorosis of young leaves. Hydroponics allows precise study of mineral functions by growing plants in solutions lacking specific ions.",
                "key_concepts": ["macronutrients", "micronutrients", "active transport", "proton pump", "co-transport", "ion channels", "deficiency symptoms"],
                "formulas": [],
                "examples": ["Nitrogen deficiency causes chlorosis (yellowing) of older leaves", "Potassium regulates stomatal opening and enzyme activation", "Iron is needed for chlorophyll synthesis (interveinal chlorosis when deficient)"],
                "experiment": "Grow two sets of plants: one in complete nutrient solution, one in solution lacking nitrogen. After 2–3 weeks, compare — the nitrogen-deficient plant shows yellowing, demonstrating the element's role."
            }
        ]
    },
    {
        "id": 5,
        "title": "Transpiration",
        "definitions": {
            "Transpiration": "The loss of water vapor from the aerial parts of a plant (mainly leaves) through stomata, lenticels, and the cuticle.",
            "Stomata (singular: stoma)": "Tiny pores on the leaf surface (mainly lower epidermis) bounded by two guard cells; regulate gas exchange and transpiration.",
            "Guard cells": "A pair of bean-shaped (in dicots) or dumbbell-shaped (in grasses) cells that control the opening and closing of stomata.",
            "Cuticle": "A waxy, waterproof layer covering the epidermis of leaves and stems; reduces water loss.",
            "Lenticels": "Small, porous structures in the bark of woody stems and roots that allow gas exchange and some transpiration.",
            "Stomatal transpiration": "Water loss through stomata; accounts for 80–90% of total transpiration.",
            "Cuticular transpiration": "Water loss directly through the cuticle; accounts for 5–10% of total transpiration.",
            "Lenticular transpiration": "Water loss through lenticels in woody stems; accounts for 1–3% of total transpiration.",
            "Transpiration pull": "The upward tension created by transpiration that draws water up the xylem.",
            "Guttation": "The exudation of liquid water from hydathodes (water pores) at leaf margins, caused by root pressure (not transpiration).",
            "Hydathode": "A specialized pore at the tip or margin of a leaf through which guttation water is released.",
            "Stomatal index": "The percentage of stomata relative to the total number of epidermal cells.",
            "Desiccation": "Excessive drying or water loss that can damage plant tissues.",
            "Xerophyte": "A plant adapted to dry environments (e.g., cactus, neem) with features to reduce transpiration.",
            "Hydrophyte": "A plant adapted to aquatic/wet environments (e.g., water lily) with thin cuticles and open stomata.",
            "Mesophyte": "A plant adapted to moderate conditions (e.g., most garden plants).",
            "Potometer": "An instrument used to measure the rate of water uptake (approximate rate of transpiration) by a shoot.",
            "Cobalt chloride paper": "A test paper that turns from blue to pink in the presence of water; used to demonstrate transpiration.",
            "Antitranspirant": "A substance (e.g., abscisic acid, phenylmercuric acetate) that reduces transpiration by closing stomata or forming a film.",
            "Wilting": "The loss of turgor in plant cells causing leaves/stems to droop, due to water loss exceeding uptake."
        },
        "key_concepts": {
            "stomatal_mechanism": "Stomata open when guard cells become turgid (water enters by osmosis due to K⁺ influx and sugar production in light) and close when flaccid (K⁺ leaves, water follows). Open in light, closed in dark (generally).",
            "rate_of_transpiration": "Controlled by: (1) environmental — light (opens stomata), temperature (higher → faster evaporation), humidity (lower → faster), wind (removes vapor → faster), (2) plant — number/size of stomata, cuticle thickness, leaf area.",
            "stomata_gas_exchange": "Stomata serve a dual purpose: they allow CO₂ entry for photosynthesis and O₂ release, but also cause water loss. This is a necessary trade-off for plants.",
            "day_night_pattern": "Most dicot stomata open during the day (for photosynthesis) and close at night. Some plants (CAM plants like cactus, pineapple) open stomata at night to conserve water.",
            "transpiration_cooling": "Transpiration cools the leaf surface (evaporative cooling), preventing overheating in sunlight — similar to sweating in humans.",
            "transpiration_cohesion": "Transpiration creates the pull that lifts water and dissolved minerals from roots to leaves (cohesion-tension theory), essential for tall plants.",
            "potometer_principle": "A potometer measures water uptake by a cut shoot; since ~99% of absorbed water is transpired, it approximates the transpiration rate. The movement of an air bubble in a capillary tube indicates the rate.",
            "xerophyte_adaptations": "Thick cuticle, sunken stomata, reduced leaf surface (spines in cactus), CAM photosynthesis, water-storing tissues, hairy/reflective surfaces.",
            "guttation_vs_transpiration": "Guttation releases liquid water (from root pressure, at night/high humidity); transpiration releases water vapor (from transpiration pull, during the day). Guttation droplets contain dissolved minerals.",
            "wilting_turgor": "When transpiration exceeds water absorption, cells lose turgor and the plant wilts. Temporary wilting recovers at night; permanent wilting damages the plant.",
            "abscisic_acid": "A plant hormone (ABA) that triggers stomatal closure during water stress, acting as an antitranspirant to conserve water.",
            "economic_importance": "Transpiration is both useful (water/mineral transport, cooling) and potentially harmful (water stress, reduced yield in drought). Farmers use mulching and antitranspirants to reduce water loss."
        },
        "notable_figures": [
            "Stephen Hales (1677–1761) — first to measure transpiration and describe its role",
            "Otto Renner (1883–1961) — studied stomatal behavior and transpiration",
            "F.F. Blackman (1866–1947) — studied factors limiting photosynthesis and transpiration",
            "Manfred Molisch (1856–1937) — demonstrated guttation"
        ],
        "important_events": [
            "1727 — Stephen Hales measured transpiration in 'Vegetable Staticks'",
            "19th century — Development of the potometer to quantify transpiration rate",
            "1910s — Discovery of the role of guard cell turgor in stomatal movement",
            "1940s — Identification of abscisic acid (ABA) as a stress hormone causing stomatal closure"
        ],
        "worked_examples": [
            {"topic": "Stomatal Movement", "question": "Why do stomata open in light and close in dark?", "answer": "In light, guard cells perform photosynthesis, producing sugars and taking up K⁺ ions. This lowers water potential, water enters by osmosis, guard cells become turgid, and the stoma opens. In dark, K⁺ leaves, water follows, guard cells become flaccid, and the stoma closes."},
            {"topic": "Transpiration Rate", "question": "Why does transpiration increase on a hot, windy, dry day?", "answer": "High temperature increases evaporation; wind removes the humid air layer around the leaf (maintaining a steep vapor gradient); low humidity increases the concentration difference. All three factors increase the rate of water vapor loss."},
            {"topic": "Potometer", "question": "What does a potometer measure and how does it work?", "answer": "A potometer measures the rate of water uptake by a shoot, which approximates transpiration rate. An air bubble in a capillary tube moves as the shoot takes up water; the distance moved per unit time indicates the rate."},
            {"topic": "Xerophyte Adaptation", "question": "Name two adaptations of cactus that reduce transpiration.", "answer": "1. Leaves modified into spines (reduces surface area). 2. Thick waxy cuticle and sunken stomata (reduces water loss). Stomata also open at night (CAM pathway)."},
            {"topic": "Guttation", "question": "When and why does guttation occur?", "answer": "Guttation occurs at night or early morning when root pressure is high and transpiration is low. Water is pushed up by root pressure and exudes as liquid droplets from hydathodes at leaf margins."}
        ],
        "exercises": [
            {"question": "Define transpiration. What are its three types?", "answer": "Transpiration is the loss of water vapor from aerial parts of plants. Types: stomatal (80–90%), cuticular (5–10%), and lenticular (1–3%)."},
            {"question": "Describe the mechanism of stomatal opening and closing.", "answer": "Stomata open when guard cells become turgid (K⁺ and sugar accumulate, water enters by osmosis). They close when guard cells become flaccid (K⁺ and water leave). Light promotes opening; dark promotes closing."},
            {"question": "List four environmental factors that affect transpiration.", "answer": "Light (intensity), temperature, humidity, and wind speed. Higher light, temperature, and wind increase transpiration; higher humidity decreases it."},
            {"question": "What is the difference between transpiration and guttation?", "answer": "Transpiration: loss of water vapor through stomata, driven by transpiration pull, occurs during the day. Guttation: exudation of liquid water through hydathodes, driven by root pressure, occurs at night/early morning."},
            {"question": "How is transpiration useful to plants? Give two points.", "answer": "1. Creates transpiration pull that lifts water and minerals from roots. 2. Cools the leaf surface (evaporative cooling), preventing overheating."},
            {"question": "What is a potometer used for? State its principle.", "answer": "A potometer measures the rate of water uptake by a shoot. Principle: since ~99% of absorbed water is transpired, water uptake rate ≈ transpiration rate."},
            {"question": "Name two adaptations of xerophytes to reduce transpiration.", "answer": "Thick waxy cuticle and sunken stomata; also reduced leaf surface (spines), CAM photosynthesis, water-storing tissues, and hairy/reflective surfaces."},
            {"question": "Why is transpiration considered a 'necessary evil'?", "answer": "Transpiration causes water loss (harmful in drought), but it is necessary for water/mineral transport, cooling, and maintaining cell turgor. Stomata must open for CO₂ (photosynthesis), inevitably causing water loss."},
            {"question": "What is the role of abscisic acid (ABA) in transpiration?", "answer": "ABA is a stress hormone that triggers stomatal closure during water shortage, reducing transpiration and conserving water (acts as an antitranspirant)."},
            {"question": "Describe an experiment to show that transpiration occurs more from the lower surface of a leaf.", "answer": "Attach cobalt chloride paper (blue) to both surfaces of a healthy leaf, cover with glass slides. After 30 min, the paper on the lower surface turns pink faster (more stomata there), showing higher transpiration from the lower surface."}
        ],
        "key_facts": [
            "A large oak tree can transpire up to 150,000 litres of water per year.",
            "Stomata are more numerous on the lower epidermis of dicot leaves; in grasses (monocots), they are equal on both surfaces.",
            "Guard cells are the only epidermal cells that contain chloroplasts.",
            "CAM plants (cactus, pineapple, agave) open stomata at night to minimize water loss.",
            "Transpiration can lower leaf temperature by 10–15°C below air temperature.",
            "Cobalt chloride paper is blue when dry and pink when moist.",
            "Mulching (covering soil with straw/plastic) reduces evaporation and conserves soil water.",
            "Guttation is common in herbaceous plants like grass, strawberry, and tomato."
        ],
        "enriched_topics": [
            {
                "topic": "Stomatal Physiology — The K⁺ Ion Pump Theory",
                "sub_topic": "Molecular Mechanism of Stomatal Movement",
                "detailed_content": "The opening and closing of stomata is driven by changes in guard cell turgor, regulated by potassium (K⁺) ion fluxes. In light: (1) Blue light receptors trigger H⁺-ATPase pumps to eject protons, creating an electrochemical gradient. (2) K⁺ channels open, and K⁺ ions flow into guard cells. (3) Chloride (Cl⁻) and malate (organic anion) also accumulate to balance charge. (4) Increased solute concentration lowers water potential, water enters by osmosis, and guard cells become turgid. (5) The uneven thickening of guard cell walls (thick inner, thin outer) causes them to bow apart, opening the stoma. In dark or water stress: K⁺ and anions leave, water follows, turgor drops, and the stoma closes. Abscisic acid (ABA) triggers this closure during drought by promoting ion efflux. This mechanism balances CO₂ uptake for photosynthesis with water conservation.",
                "key_concepts": ["K⁺ pump", "H⁺-ATPase", "guard cell turgor", "malate", "blue light", "ABA", "stomatal aperture"],
                "formulas": [],
                "examples": ["In light, K⁺ concentration in guard cells can rise from 50 to 500 mM", "ABA signaling causes Ca²⁺ influx, which triggers K⁺ efflux and closure", "Mutant plants lacking K⁺ channels have impaired stomatal responses"],
                "experiment": "Peel the lower epidermis of a leaf, mount in (a) distilled water and (b) concentrated sugar solution. Observe under a microscope: in water, stomata open (turgid); in sugar solution, they close (plasmolysed guard cells)."
            },
            {
                "topic": "The Water Budget of a Plant",
                "sub_topic": "Balancing Absorption and Loss",
                "detailed_content": "A plant's water status depends on the balance between water absorption (by roots) and water loss (transpiration). During the day, transpiration often exceeds absorption, causing a 'water deficit' and temporary wilting (cells lose turgor). At night, transpiration stops but absorption continues, restoring turgor (turgor recovery). If water loss persistently exceeds uptake (prolonged drought), wilting becomes permanent, causing metabolic damage and death. Plants regulate this through: (1) stomatal control (closing to reduce loss), (2) root growth (deeper roots access more water), (3) osmotic adjustment (accumulating solutes to retain water), (4) leaf shedding (reducing surface area). Understanding the water budget is crucial for irrigation management, drought-resistant crop breeding, and predicting plant responses to climate change.",
                "key_concepts": ["water deficit", "temporary wilting", "permanent wilting", "osmotic adjustment", "water use efficiency", "irrigation"],
                "formulas": ["Water balance = Absorption − Transpiration"],
                "examples": ["Temporary wilting recovers at night; permanent wilting does not", "Crops with high water-use efficiency (WUE) produce more biomass per unit water", "Drought-stressed plants accumulate proline and other osmolytes"],
                "experiment": "Water two identical plants; withhold water from one. Measure leaf water potential daily with a pressure chamber. The stressed plant shows declining water potential and wilting; rewatering restores it (temporary wilting) or not (permanent wilting)."
            },
            {
                "topic": "Transpiration and the Global Water Cycle",
                "sub_topic": "Plants' Role in Earth's Hydrology",
                "detailed_content": "Transpiration is a major component of the global water (hydrological) cycle. Plants absorb ~10% of soil water; the rest percolates to groundwater or runs off. Through transpiration, plants return vast amounts of water to the atmosphere — estimated at ~10% of atmospheric moisture. Forests, especially tropical rainforests, release enormous quantities of water vapor, contributing to cloud formation and rainfall (a process called 'biotic pumping'). Deforestation reduces transpiration, leading to drier local climates, reduced rainfall, and increased flooding. This highlights the ecological importance of forests in regulating climate and water resources. Transpiration also cools the Earth's surface and influences regional weather patterns. Conservation of forests is thus critical not just for biodiversity but for maintaining the water cycle and climate stability.",
                "key_concepts": ["hydrological cycle", "biotic pumping", "evapotranspiration", "deforestation", "climate regulation", "watershed"],
                "formulas": ["Evapotranspiration = Evaporation + Transpiration"],
                "examples": ["The Amazon rainforest generates 'flying rivers' — atmospheric moisture that rains over South America", "Deforestation in the Amazon has reduced regional rainfall", "A single large tree can transpire hundreds of litres per day"],
                "experiment": "Compare humidity levels under a forest canopy vs an open field using a hygrometer. The forest area shows higher humidity due to transpiration, demonstrating plants' contribution to atmospheric moisture."
            }
        ]
    },
    {
        "id": 6,
        "title": "Photosynthesis",
        "definitions": {
            "Photosynthesis": "The process by which green plants synthesize food (glucose) from carbon dioxide and water in the presence of sunlight, using chlorophyll, and releasing oxygen as a by-product.",
            "Chlorophyll": "The green pigment in chloroplasts that absorbs light energy for photosynthesis; primarily chlorophyll a and b.",
            "Chloroplast": "A double-membrane plastid containing chlorophyll; the site of photosynthesis in plant cells.",
            "Thylakoid": "A membrane-bound, disc-like structure in chloroplasts containing chlorophyll; stacked into grana; site of light reactions.",
            "Granum (plural: grana)": "A stack of thylakoids in a chloroplast.",
            "Stroma": "The fluid-filled space surrounding the grana in a chloroplast; site of the dark (Calvin) reactions.",
            "Light reaction (light-dependent phase)": "The first stage of photosynthesis; occurs in thylakoids; captures light energy, splits water (photolysis), and produces ATP and NADPH; releases O₂.",
            "Dark reaction (light-independent/Calvin cycle)": "The second stage; occurs in stroma; uses ATP and NADPH to fix CO₂ into glucose; does not directly need light.",
            "Photolysis": "The splitting of water molecules into H⁺, electrons, and oxygen using light energy during the light reaction.",
            "ATP (Adenosine Triphosphate)": "The energy currency of the cell; produced during the light reaction and used in the dark reaction.",
            "NADPH": "An electron carrier produced in the light reaction; provides reducing power (H) for the Calvin cycle.",
            "Carbon fixation": "The incorporation of inorganic CO₂ into organic molecules (glucose) during the Calvin cycle.",
            "Calvin cycle": "The series of light-independent reactions that convert CO₂ into glucose using ATP and NADPH; named after Melvin Calvin.",
            "Stomata": "Pores on leaves that allow CO₂ to enter and O₂ to exit; also the site of water loss (transpiration).",
            "Compensation point": "The light intensity at which the rate of photosynthesis equals the rate of respiration (no net gas exchange).",
            "Limiting factor": "A factor (light, CO₂, temperature) that, when in short supply, limits the rate of photosynthesis.",
            "Photorespiration": "A process where rubisco fixes O₂ instead of CO₂, reducing photosynthetic efficiency (common in C3 plants under hot, dry conditions).",
            "C3 plant": "A plant that fixes CO₂ into a 3-carbon compound (3-PGA) first (e.g., wheat, rice, soybean).",
            "C4 plant": "A plant that fixes CO₂ into a 4-carbon compound (oxaloacetate) first, efficient in hot/dry conditions (e.g., maize, sugarcane).",
            "CAM plant": "A plant that opens stomata at night to fix CO₂ (e.g., cactus, pineapple), conserving water."
        },
        "key_concepts": {
            "photosynthesis_equation": "6CO₂ + 12H₂O + light energy → C₆H₁₂O₆ (glucose) + 6O₂ + 6H₂O. Occurs in chloroplasts; requires chlorophyll, light, CO₂, and water.",
            "two_stages": "Photosynthesis has two stages: (1) Light reaction (in thylakoids) — captures light, splits water, makes ATP + NADPH, releases O₂. (2) Dark/Calvin cycle (in stroma) — uses ATP + NADPH to fix CO₂ into glucose.",
            "light_absorption": "Chlorophyll absorbs red and blue light most efficiently and reflects green (why leaves appear green). Accessory pigments (carotenoids, xanthophylls) absorb other wavelengths and pass energy to chlorophyll.",
            "photolysis_of_water": "In the light reaction, water is split: 2H₂O → 4H⁺ + 4e⁻ + O₂. The oxygen is released as a by-product; H⁺ and electrons are used to make NADPH and ATP.",
            "atp_nadph_role": "ATP provides energy; NADPH provides reducing power (hydrogen/electrons) for the Calvin cycle to convert CO₂ into glucose. Both are produced in the light reaction.",
            "calvin_cycle_steps": "1. Carbon fixation: CO₂ combines with RuBP (5C) via rubisco to form 3-PGA (3C). 2. Reduction: 3-PGA is reduced to G3P using ATP and NADPH. 3. Regeneration: some G3P regenerates RuBP; some exits to form glucose.",
            "factors_affecting": "Rate depends on: light intensity (up to saturation), CO₂ concentration (up to saturation), temperature (optimum ~25–35°C; enzymes denature at high temp), water availability, and chlorophyll content.",
            "limiting_factors": "When one factor is scarce, it limits the rate regardless of others (Blackman's law of limiting factors). E.g., even with plenty of light and CO₂, low temperature limits photosynthesis.",
            "c3_vs_c4": "C3 plants (most plants) fix CO₂ into 3-PGA; suffer photorespiration in heat. C4 plants (maize, sugarcane) fix CO₂ into a 4C compound first, minimizing photorespiration; more efficient in hot/dry climates.",
            "cam_pathway": "CAM plants open stomata at night, fix CO₂ into organic acids (stored in vacuole), and use it for photosynthesis during the day (stomata closed) — an adaptation to arid environments.",
            "oxygen_source": "The O₂ released in photosynthesis comes from water (photolysis), not CO₂ — proven by experiments with heavy oxygen (¹⁸O) isotopes (Ruben & Kamen, 1941).",
            "importance": "Photosynthesis is the foundation of almost all life: it produces food (organic matter), oxygen for respiration, and removes CO₂ (mitigating greenhouse effect). Fossil fuels are stored ancient photosynthetic energy."
        },
        "notable_figures": [
            "Jan Baptist van Helmont (1580–1644) — willow tree experiment; concluded plants gain mass from water",
            "Joseph Priestley (1733–1804) — discovered that plants 'purify' air (release O₂) (1771)",
            "Jan Ingenhousz (1730–1799) — showed that light and green parts are needed for air purification (1779)",
            "Julius von Sachs (1832–1897) — demonstrated that glucose is produced in chloroplasts and stored as starch",
            "Melvin Calvin (1911–1997) — mapped the carbon fixation pathway (Calvin cycle) using ¹⁴C; Nobel Prize 1961",
            "Cornelius van Niel (1897–1985) — proposed that O₂ comes from water, not CO₂ (confirmed later)"
        ],
        "important_events": [
            "1771 — Priestley discovered plants restore 'injured' air (release oxygen)",
            "1779 — Ingenhousz showed light is essential for photosynthesis",
            "1864 — Sachs demonstrated starch formation in chloroplasts during light",
            "1941 — Ruben and Kamen used ¹⁸O isotopes to prove O₂ comes from water",
            "1950s — Calvin elucidated the carbon fixation cycle (Calvin cycle) using radioactive ¹⁴C"
        ],
        "worked_examples": [
            {"topic": "Photosynthesis Equation", "question": "Write the balanced equation for photosynthesis and name the reactants and products.", "answer": "6CO₂ + 12H₂O + light → C₆H₁₂O₆ + 6O₂ + 6H₂O. Reactants: carbon dioxide and water (in light). Products: glucose and oxygen."},
            {"topic": "Light Reaction", "question": "What are the products of the light reaction and where does it occur?", "answer": "The light reaction occurs in the thylakoid membranes. Products: ATP, NADPH, and O₂ (from photolysis of water)."},
            {"topic": "Source of Oxygen", "question": "From which reactant is the oxygen released in photosynthesis derived?", "answer": "Oxygen comes from water (H₂O), not carbon dioxide. This was proven using heavy oxygen (¹⁸O) isotope experiments."},
            {"topic": "Limiting Factor", "question": "Why does the rate of photosynthesis not increase beyond a certain light intensity?", "answer": "Beyond a saturation point, another factor (e.g., CO₂ concentration or temperature) becomes limiting. The enzymes of the Calvin cycle work at maximum capacity, so more light cannot increase the rate."},
            {"topic": "C4 Adaptation", "question": "Why are C4 plants more efficient than C3 plants in hot, dry climates?", "answer": "C4 plants fix CO₂ into a 4-carbon compound first, concentrating CO₂ around rubisco and minimizing photorespiration. This allows efficient photosynthesis even when stomata are partially closed (to conserve water) in hot, dry conditions."}
        ],
        "exercises": [
            {"question": "Define photosynthesis and write its overall equation.", "answer": "Photosynthesis is the synthesis of glucose from CO₂ and H₂O in chloroplasts using light energy, releasing O₂. Equation: 6CO₂ + 12H₂O + light → C₆H₁₂O₆ + 6O₂ + 6H₂O."},
            {"question": "What are the two stages of photosynthesis? Where does each occur?", "answer": "1. Light reaction — in thylakoid membranes (produces ATP, NADPH, O₂). 2. Dark/Calvin cycle — in stroma (uses ATP, NADPH to fix CO₂ into glucose)."},
            {"question": "What is photolysis? Why is it important?", "answer": "Photolysis is the splitting of water by light energy: 2H₂O → 4H⁺ + 4e⁻ + O₂. It provides electrons and H⁺ for NADPH/ATP production and releases the O₂ we breathe."},
            {"question": "Name the pigment that absorbs light for photosynthesis. What colors does it absorb?", "answer": "Chlorophyll. It absorbs red and blue light most efficiently and reflects green (leaves appear green)."},
            {"question": "State three factors that affect the rate of photosynthesis.", "answer": "Light intensity, CO₂ concentration, and temperature. (Also water availability and chlorophyll content.)"},
            {"question": "What is the Calvin cycle? What does it produce?", "answer": "The Calvin cycle is the light-independent stage in the stroma that fixes CO₂ into glucose using ATP and NADPH. It produces G3P, which is used to make glucose and other carbohydrates."},
            {"question": "How did Priestley and Ingenhousz contribute to understanding photosynthesis?", "answer": "Priestley (1771) showed plants restore air 'injured' by a candle (release O₂). Ingenhousz (1779) demonstrated that this occurs only in light and in green parts of the plant."},
            {"question": "What is the compensation point?", "answer": "The light intensity at which the rate of photosynthesis equals the rate of respiration, so there is no net exchange of O₂ or CO₂."},
            {"question": "Why are C4 plants like sugarcane more productive in tropical regions?", "answer": "C4 plants minimize photorespiration by concentrating CO₂ around rubisco, allowing efficient photosynthesis at high temperatures and under partial stomatal closure (water conservation)."},
            {"question": "Describe an experiment to show that sunlight is necessary for photosynthesis.", "answer": "Destarch a plant by keeping it in dark for 24 h. Cover part of a leaf with black paper, expose to sunlight for 4–6 h. Test both parts for starch (iodine). The uncovered part turns blue-black (starch present); the covered part stays brown (no starch), proving light is needed."}
        ],
        "key_facts": [
            "Photosynthesis produces ~100–120 billion tonnes of carbon (as organic matter) per year globally.",
            "Only ~1–2% of incident sunlight is used in photosynthesis; the rest is reflected or lost as heat.",
            "Chlorophyll a is the primary pigment; chlorophyll b and carotenoids are accessory pigments.",
            "The oxygen in Earth's atmosphere was produced by billions of years of photosynthesis (cyanobacteria, then plants).",
            "Rubisco is the most abundant enzyme on Earth.",
            "Fossil fuels (coal, oil, gas) are stored photosynthetic energy from ancient plants.",
            "Algae and cyanobacteria perform ~50% of global photosynthesis (in oceans).",
            "The Calvin cycle fixes ~3 billion tonnes of CO₂ annually."
        ],
        "enriched_topics": [
            {
                "topic": "The Light Reactions — Photosystems and Electron Transport",
                "sub_topic": "Converting Light Energy to Chemical Energy",
                "detailed_content": "The light reactions occur in the thylakoid membrane and involve two photosystems (PSII and PSI) connected by an electron transport chain (ETC). (1) PSII (P680) absorbs light, exciting electrons that are passed to the ETC. To replace them, water is split (photolysis): 2H₂O → 4H⁺ + 4e⁻ + O₂. (2) As electrons move down the ETC, energy is used to pump H⁺ into the thylakoid lumen, creating a proton gradient. (3) H⁺ flows back through ATP synthase, producing ATP (chemiosmosis). (4) PSI (P700) re-excites electrons, which reduce NADP⁺ to NADPH. The ATP and NADPH then power the Calvin cycle. This 'Z-scheme' (named for the zig-zag energy diagram) efficiently converts light energy into the chemical energy of ATP and NADPH, with O₂ as a by-product.",
                "key_concepts": ["photosystem II", "photosystem I", "P680", "P700", "electron transport chain", "chemiosmosis", "ATP synthase", "Z-scheme"],
                "formulas": ["2H₂O → 4H⁺ + 4e⁻ + O₂ (photolysis)", "ADP + Pᵢ → ATP (via ATP synthase)"],
                "examples": ["DCPIP (blue) turns colorless when reduced by electrons from PSII — used to demonstrate electron transport", "Herbicides like DCMU block electron flow at PSII, killing plants", "Cyclic photophosphorylation (PSI only) makes ATP without NADPH or O₂"],
                "experiment": "Extract chloroplasts from spinach, add the dye DCPIP, and expose to light. The blue DCPIP turns colorless as it accepts electrons from the light reactions, demonstrating electron transport and photophosphorylation."
            },
            {
                "topic": "The Calvin Cycle — Carbon Fixation in Detail",
                "sub_topic": "How CO₂ Becomes Glucose",
                "detailed_content": "The Calvin cycle (C3 pathway) occurs in the stroma and has three phases: (1) Carbon fixation: CO₂ combines with ribulose-1,5-bisphosphate (RuBP, 5C) catalyzed by the enzyme rubisco, forming an unstable 6C compound that splits into two molecules of 3-phosphoglycerate (3-PGA, 3C). (2) Reduction: 3-PGA is phosphorylated by ATP and reduced by NADPH to form glyceraldehyde-3-phosphate (G3P, 3C). (3) Regeneration: For every 3 CO₂ fixed, 6 G3P are made; 5 G3P (15C) regenerate 3 RuBP (15C) using ATP, and 1 G3P (3C) exits as net product. It takes 3 turns (3 CO₂) to make 1 G3P; 6 turns (6 CO₂) to make 1 glucose (6C). Rubisco is inefficient and can also bind O₂ (photorespiration), wasting energy — a problem C4 and CAM plants have evolved to overcome.",
                "key_concepts": ["rubisco", "RuBP", "3-PGA", "G3P", "carbon fixation", "regeneration", "photorespiration", "turns of the cycle"],
                "formulas": ["6 CO₂ + 18 ATP + 12 NADPH → 1 glucose + 18 ADP + 12 NADP⁺"],
                "examples": ["3 turns of the cycle fix 3 CO₂ and produce 1 G3P (net)", "Rubisco is ~20% of leaf protein — the most abundant enzyme on Earth", "Photorespiration can reduce C3 photosynthesis by 25–50% in hot conditions"],
                "experiment": "Expose algae (Chlorella) to ¹⁴CO₂ for varying times, then kill and analyze radioactive compounds. Short exposure shows 3-PGA first (Calvin's experiment), tracing the carbon path."
            },
            {
                "topic": "C4 and CAM Pathways — Adaptations to Hot, Dry Climates",
                "sub_topic": "Overcoming Photorespiration",
                "detailed_content": "In hot, dry conditions, C3 plants close stomata to conserve water, but this lowers CO₂ and raises O₂ in leaves, causing rubisco to fix O₂ (photorespiration), wasting energy. C4 plants (maize, sugarcane, sorghum) solve this: mesophyll cells fix CO₂ into a 4C compound (oxaloacetate → malate) using PEP carboxylase (which has no affinity for O₂). Malate moves to bundle-sheath cells, releases CO₂, which is then fixed by rubisco in a concentrated environment — minimizing photorespiration. This 'CO₂ pump' costs extra ATP but is efficient in heat/light. CAM plants (cactus, pineapple, agave) open stomata at night, fix CO₂ into organic acids (stored in vacuoles), and close stomata by day, using the stored CO₂ for the Calvin cycle — drastically reducing water loss. Both adaptations allow photosynthesis in arid/tropical environments where C3 plants struggle.",
                "key_concepts": ["C4 pathway", "CAM pathway", "PEP carboxylase", "bundle-sheath cells", "photorespiration", "Kranz anatomy", "CO₂ concentrating"],
                "formulas": ["PEP + CO₂ → Oxaloacetate (OAA) via PEP carboxylase"],
                "examples": ["Maize and sugarcane (C4) are major crops in tropical regions", "Cactus and pineapple (CAM) thrive in deserts", "C4 plants can be 50% more water-efficient than C3 plants"],
                "experiment": "Compare water-use efficiency of a C3 plant (wheat) and a C4 plant (maize) under drought. The C4 plant maintains higher photosynthesis with less water loss, demonstrating its adaptation."
            }
        ]
    },
    {
        "id": 7,
        "title": "Chemical Coordination in Plants",
        "definitions": {
            "Plant hormone (phytohormone)": "A chemical substance produced in one part of a plant and transported to another, where it regulates growth, development, and responses at very low concentrations.",
            "Auxin": "A plant hormone (e.g., IAA — indole-3-acetic acid) that promotes cell elongation, apical dominance, root initiation, and phototropism.",
            "Gibberellin": "A plant hormone that promotes stem elongation (bolting), seed germination, flowering, and fruit growth.",
            "Cytokinin": "A plant hormone that promotes cell division (cytokinesis), delays senescence, and breaks dormancy; produced in roots.",
            "Abscisic acid (ABA)": "A plant hormone that inhibits growth, promotes dormancy, and closes stomata during water stress (stress hormone).",
            "Ethylene (ethene)": "A gaseous plant hormone that promotes fruit ripening, leaf abscission, and senescence; inhibits stem elongation in some plants.",
            "Phototropism": "The growth movement of a plant part in response to light (shoots positive, roots negative).",
            "Geotropism (gravitropism)": "The growth movement of a plant part in response to gravity (roots positive, shoots negative).",
            "Hydrotropism": "The growth of roots toward water (moisture).",
            "Thigmotropism": "The coiling growth of tendrils in response to touch (e.g., climbing plants).",
            "Nastic movement": "A non-directional movement in response to a stimulus (e.g., touch-me-not leaf folding, sunflower tracking).",
            "Tropic movement (tropism)": "A directional growth movement in response to a external stimulus (light, gravity, water, touch).",
            "Apical dominance": "The suppression of lateral (axillary) bud growth by auxin produced in the apical (terminal) bud.",
            "Senescence": "The process of aging and deterioration leading to death of a plant part (e.g., leaf fall).",
            "Abscission": "The shedding of plant parts (leaves, flowers, fruits) at a specialized abscission zone.",
            "Bolting": "Rapid internode elongation and flowering, often induced by gibberellins or long days.",
            "Parthenocarpy": "The development of fruit without fertilization (seedless fruit), induced by auxins/gibberellins.",
            "Photoperiodism": "The response of plants to the relative length of day and night for flowering (short-day, long-day, day-neutral).",
            "Vernalization": "The induction of flowering by exposure to a period of low temperature.",
            "Diffusion Pressure Deficit (DPD)": "See Chapter 4; the force drawing water into cells (relevant to turgor-driven movements)."
        },
        "key_concepts": {
            "five_main_hormones": "The five major plant hormones: Auxins, Gibberellins, Cytokinins, Abscisic acid, and Ethylene (mnemonic: AGACE). Each has multiple, sometimes opposing, effects.",
            "auxin_functions": "Promotes cell elongation (phototropism, geotropism), apical dominance, root formation (used in rooting powder), prevents fruit drop, and induces parthenocarpy. Synthesized in shoot tips.",
            "gibberellin_functions": "Breaks seed/bud dormancy, promotes stem elongation (bolting), induces flowering in long-day plants, increases fruit size (grapes), and mobilizes stored food during germination.",
            "cytokinin_functions": "Promotes cell division, delays leaf senescence (kept cut flowers fresh), breaks dormancy, promotes lateral bud growth (opposes apical dominance), and is used in tissue culture.",
            "aba_stress_hormone": "ABA is the 'stress hormone': closes stomata during drought, induces seed dormancy, and inhibits growth. Antagonistic to gibberellins and cytokinins.",
            "ethylene_ripening": "Ethylene is a gas that triggers fruit ripening (converts starch to sugar, softens, changes color), leaf/flower abscission, and senescence. Used commercially to ripen fruits.",
            "phototropism_mechanism": "When light comes from one side, auxin accumulates on the shaded side of the shoot, causing cells there to elongate more, bending the shoot toward the light (positive phototropism).",
            "geotropism_mechanism": "In roots, auxin accumulates on the lower side (due to gravity), inhibiting elongation there, so the root bends downward (positive geotropism). In shoots, auxin on the lower side promotes elongation, bending the shoot upward (negative geotropism).",
            "apical_dominance_pruning": "The apical bud produces auxin that suppresses lateral buds. Removing the apical bud (pruning/topping) releases lateral buds, making the plant bushier (used in tea, hedges).",
            "tropism_vs_nastic": "Tropisms are directional (growth toward/away from stimulus); nastic movements are non-directional (response magnitude depends on stimulus intensity, not direction, e.g., Mimosa folding).",
            "photoperiodism_types": "Short-day plants (flower when night > critical length, e.g., chrysanthemum, rice); long-day plants (flower when night < critical length, e.g., spinach, barley); day-neutral (flower regardless, e.g., tomato).",
            "practical_applications": "Hormones are used in agriculture: auxins as herbicides (2,4-D), rooting powders; gibberellins to increase grape size and beer production; cytokinins in tissue culture; ethylene to ripen fruits; ABA to reduce water loss."
        },
        "notable_figures": [
            "Charles Darwin & Francis Darwin (1880) — discovered phototropism and the role of the shoot tip",
            "Frits Went (1926) — isolated auxin (IAA) from oat coleoptiles; coined the term 'auxin'",
            "Kenichi Sumikura & Eiichi Kurosawa (1926) — discovered gibberellins from the 'foolish seedling' fungus (Gibberella fujikuroi) in rice",
            "Folke Skoog & Carlos Miller (1950s) — discovered cytokinins (kinetin) in autoclaved herring sperm DNA",
            "Philip Wareing (1930s–40s) — elucidated photoperiodism and vernalization",
            "Cornelius van Niel — early work on plant growth substances"
        ],
        "important_events": [
            "1880 — Darwins published 'The Power of Movement in Plants', describing phototropism",
            "1926 — Went isolated auxin; Kurosawa discovered gibberellins",
            "1930s — Kinetin (cytokinin) activity discovered; photoperiodism defined by Garner and Allard",
            "1934 — CO₂ identified as a natural plant hormone (ethylene)",
            "1960s — ABA isolated and named as the 'dormin'/'abscisin'"
        ],
        "worked_examples": [
            {"topic": "Phototropism", "question": "Why does a potted plant bend toward a window?", "answer": "Light from the window causes auxin to accumulate on the shaded side of the shoot. Cells on the shaded side elongate more, bending the shoot toward the light (positive phototropism)."},
            {"topic": "Apical Dominance", "question": "Why does a tea plant become bushy after pruning the top?", "answer": "The apical (top) bud produces auxin that suppresses lateral buds (apical dominance). Pruning removes the apical bud, reducing auxin, so lateral buds grow, making the plant bushy and increasing leaf yield."},
            {"topic": "Gibberellin", "question": "How do gibberellins help in producing seedless grapes?", "answer": "Gibberellins induce parthenocarpy (fruit development without fertilization) and promote fruit enlargement. Treating grape flowers with gibberellins produces larger, seedless bunches."},
            {"topic": "Ethylene", "question": "Why do fruits ripen faster when kept with a banana?", "answer": "Ripening fruits (like bananas) release ethylene gas, which accelerates ripening in nearby fruits by triggering starch-to-sugar conversion, softening, and color change."},
            {"topic": "ABA", "question": "How does abscisic acid help a plant survive drought?", "answer": "During water stress, ABA levels rise, triggering stomatal closure to reduce water loss by transpiration. ABA also induces dormancy in seeds and buds to survive unfavorable conditions."}
        ],
        "exercises": [
            {"question": "Name the five major plant hormones.", "answer": "Auxins, Gibberellins, Cytokinins, Abscisic acid (ABA), and Ethylene."},
            {"question": "What is phototropism? How does auxin cause it?", "answer": "Phototropism is growth toward (or away from) light. In shoots, auxin accumulates on the shaded side, causing more elongation there, bending the shoot toward the light."},
            {"question": "Define apical dominance. How is it used in agriculture?", "answer": "Apical dominance is the suppression of lateral bud growth by auxin from the apical bud. Removing the apical bud (pruning) releases lateral buds, making plants bushier (tea, hedges, cotton)."},
            {"question": "What is the role of gibberellins in seed germination?", "answer": "Gibberellins break seed dormancy and stimulate the production of enzymes (e.g., amylase) that mobilize stored food (starch) in the endosperm, enabling the embryo to grow."},
            {"question": "Why is abscisic acid called the 'stress hormone'?", "answer": "ABA closes stomata during drought to conserve water, induces seed/bud dormancy, and inhibits growth — all helping the plant survive stress (drought, cold)."},
            {"question": "How does ethylene affect fruits and leaves?", "answer": "Ethylene promotes fruit ripening (sugar conversion, softening, color change), leaf/flower abscission, and senescence. It is a gaseous hormone."},
            {"question": "Differentiate between tropic and nastic movements. Give one example of each.", "answer": "Tropic: directional growth response (e.g., shoot bending toward light). Nastic: non-directional response (e.g., Mimosa leaf folding on touch)."},
            {"question": "What is photoperiodism? Name a short-day and a long-day plant.", "answer": "Photoperiodism is the response to day/night length for flowering. Short-day: chrysanthemum, rice. Long-day: spinach, barley. (Day-neutral: tomato)."},
            {"question": "State two practical uses of plant hormones in agriculture.", "answer": "1. Auxins (2,4-D) as selective herbicides to kill weeds. 2. Gibberellins to increase grape size and produce seedless fruits. (Also: cytokinins in tissue culture; ethylene for fruit ripening.)"},
            {"question": "What is vernalization? Give an example.", "answer": "Vernalization is the induction of flowering by exposure to low temperature. Example: winter wheat requires cold treatment to flower; biennials like beetroot need a cold period."}
        ],
        "key_facts": [
            "The term 'auxin' comes from the Greek 'auxein' (to grow).",
            "Darwin's experiment (1880) showed the shoot tip senses light, but the bending occurs below the tip.",
            "Gibberellins were discovered from a Japanese rice disease ('bakanae' — foolish seedling) caused by the fungus Gibberella fujikuroi.",
            "Kinetin (first cytokinin) was found in autoclaved herring sperm DNA by Skoog and Miller.",
            "Ethylene is the only gaseous plant hormone.",
            "2,4-D (synthetic auxin) was used as a herbicide and defoliant (Agent Orange) during the Vietnam War.",
            "Cytokinins are named for 'cytokinesis' (cell division).",
            "ABA was independently discovered as 'dormin' (induces dormancy) and 'abscisin' (promotes abscission)."
        ],
        "enriched_topics": [
            {
                "topic": "Mechanism of Auxin-Induced Cell Elongation",
                "sub_topic": "The Acid Growth Hypothesis",
                "detailed_content": "Auxin promotes cell elongation via the 'acid growth hypothesis'. Auxin activates proton (H⁺) pumps in the plasma membrane, pumping H⁺ into the cell wall space. This acidifies the wall (lowers pH), activating enzymes (expansins) that loosen the cellulose microfibrils. With the wall relaxed, turgor pressure pushes the wall outward, and the cell elongates. Auxin also stimulates synthesis of new cell wall materials for sustained growth. This explains phototropism and geotropism: uneven auxin distribution causes uneven wall loosening and differential growth. The response is rapid (minutes) and requires both wall acidification and protein synthesis. Synthetic auxins (2,4-D, NAA) mimic this effect and are used as rooting hormones and herbicides (at high doses, they cause uncontrolled growth and death in weeds).",
                "key_concepts": ["acid growth", "proton pump", "expansins", "cell wall loosening", "turgor", "differential growth", "H⁺-ATPase"],
                "formulas": [],
                "examples": ["Coleoptile curvature assay measures auxin activity", "Expansins break hydrogen bonds between cellulose and hemicellulose", "High 2,4-D causes ethylene overproduction, killing broadleaf weeds"],
                "experiment": "Cut oat coleoptile tips, place on agar blocks to collect auxin. Put blocks asymmetrically on decapitated coleoptiles; the side with auxin grows faster, causing bending — demonstrating auxin's role in phototropism."
            },
            {
                "topic": "Hormonal Control of Seed Dormancy and Germination",
                "sub_topic": "The ABA–Gibberellin Antagonism",
                "detailed_content": "Seed dormancy and germination are controlled by the balance between abscisic acid (ABA, promotes dormancy) and gibberellins (GA, promotes germination). In a mature seed, ABA levels are high, keeping the embryo dormant and resistant to desiccation. Upon favorable conditions (water, warmth, light), GA synthesis increases. GA triggers the aleurone layer (in cereals) to produce hydrolytic enzymes (α-amylase, proteases) that break down stored starch and proteins in the endosperm into sugars and amino acids, feeding the growing embryo. ABA levels fall as the seed imbibes water. This antagonism ensures seeds germinate only when conditions are suitable. Some seeds require specific triggers: cold (vernalization), light (phytochrome), or fire (some Australian plants). Breaking dormancy commercially: GA treatment breaks dormancy in barley for brewing; cold stratification for fruit seeds.",
                "key_concepts": ["dormancy", "germination", "ABA", "gibberellin", "aleurone layer", "α-amylase", "endosperm", "stratification"],
                "formulas": [],
                "examples": ["Barley seeds treated with GA produce α-amylase for malt in brewing", "Some seeds need cold stratification (winter) before germinating in spring", "Light-requiring seeds (lettuce) germinate better under red light (phytochrome)"],
                "experiment": "Soak barley grains, split them, and place halves on starch agar: one with embryo (produces α-amylase, clears starch), one without (no clearing). Add GA to the embryo-less half → clearing occurs, showing GA induces enzyme production."
            },
            {
                "topic": "Plant Movements — Turgor and Growth",
                "sub_topic": "How Plants Respond to Their Environment",
                "detailed_content": "Plants show two main types of movements. (1) Growth movements (tropisms): irreversible, due to differential growth driven by hormones. Examples: phototropism (light), geotropism (gravity), hydrotropism (water), thigmotropism (touch — tendrils). These are slow (hours–days) and directional. (2) Turgor movements (nastic): reversible, due to rapid changes in turgor pressure in specialized cells. Examples: Mimosa pudica (touch-me-not) folds leaves when touched — motor cells at the pulvinus lose K⁺ and water, collapsing. The Venus flytrap snaps shut on trigger-hair stimulation. Sunflowers track the sun (solar tracking). These are fast (seconds–minutes) and non-directional. Both types help plants optimize light capture, avoid herbivores, and respond to environmental changes. Turgor movements use ion fluxes (K⁺, Cl⁻) and water movement, while growth movements use hormone redistribution.",
                "key_concepts": ["tropism", "nastic movement", "turgor", "pulvinus", "phototropism", "thigmotropism", "Mimosa", "Venus flytrap"],
                "formulas": [],
                "examples": ["Mimosa folds in ~1 second via K⁺ efflux from pulvinus cells", "Venus flytrap closes in ~100 ms when trigger hairs are touched twice", "Tendrils coil around supports via thigmotropism"],
                "experiment": "Touch a Mimosa leaf and time how long it takes to fold and recover. Place a potted plant on its side; after 24 h, observe the shoot bending up (negative geotropism) and root down (positive geotropism)."
            }
        ]
    },
    {
        "id": 8,
        "title": "The Circulatory System",
        "definitions": {
            "Circulatory system": "The organ system that transports blood, nutrients, gases, hormones, and wastes throughout the body; consists of the heart, blood vessels, and blood.",
            "Heart": "A muscular, four-chambered organ that pumps blood throughout the body; located in the thoracic cavity between the lungs.",
            "Blood": "A fluid connective tissue that transports substances; consists of plasma and formed elements (RBCs, WBCs, platelets).",
            "Plasma": "The pale yellow liquid component of blood (~55%); ~90% water, containing proteins, nutrients, hormones, and wastes.",
            "Red blood cell (RBC / erythrocyte)": "A biconcave, anucleate cell containing haemoglobin; transports oxygen and some carbon dioxide.",
            "White blood cell (WBC / leukocyte)": "A nucleated blood cell that defends against pathogens; includes granulocytes (neutrophils, eosinophils, basophils) and agranulocytes (lymphocytes, monocytes).",
            "Platelet (thrombocyte)": "A small, anucleate cell fragment involved in blood clotting.",
            "Haemoglobin": "An iron-containing red pigment in RBCs that binds oxygen to form oxyhaemoglobin for transport.",
            "Artery": "A blood vessel that carries blood away from the heart (usually oxygenated, except pulmonary artery); thick, elastic walls, high pressure, no valves.",
            "Vein": "A blood vessel that carries blood toward the heart (usually deoxygenated, except pulmonary vein); thin walls, low pressure, has valves to prevent backflow.",
            "Capillary": "A microscopic, one-cell-thick blood vessel where exchange of materials between blood and tissues occurs.",
            "Aorta": "The largest artery; carries oxygenated blood from the left ventricle to the body.",
            "Vena cava": "The largest vein; superior and inferior vena cavae carry deoxygenated blood from the body to the right atrium.",
            "Pulmonary artery": "Carries deoxygenated blood from the right ventricle to the lungs.",
            "Pulmonary vein": "Carries oxygenated blood from the lungs to the left atrium.",
            "Atrium (auricle)": "The upper, thin-walled receiving chamber of the heart (right and left).",
            "Ventricle": "The lower, thick-walled pumping chamber of the heart (left ventricle is thickest).",
            "Systole": "The contraction phase of the cardiac cycle (ventricular systole pumps blood out).",
            "Diastole": "The relaxation phase of the cardiac cycle (ventricular diastole fills the heart).",
            "Cardiac cycle": "One complete heartbeat — atrial systole, ventricular systole, and joint diastole.",
            "Heartbeat": "The rhythmic contraction and relaxation of the heart; normal adult rate ~72 beats/minute.",
            "Pulse": "The rhythmic expansion of an artery with each heartbeat; felt at the wrist (radial artery).",
            "Double circulation": "Blood passes through the heart twice per complete circuit: pulmonary (heart→lungs→heart) and systemic (heart→body→heart).",
            "Pulmonary circulation": "Circulation between the heart and lungs (oxygenation of blood).",
            "Systemic circulation": "Circulation between the heart and the rest of the body (delivery of oxygen/nutrients).",
            "Coronary arteries": "Arteries that supply oxygenated blood to the heart muscle itself.",
            "Blood pressure": "The pressure exerted by blood against vessel walls; systolic (during contraction) / diastolic (during relaxation); normal ~120/80 mmHg.",
            "Hypertension": "Persistently high blood pressure (>140/90 mmHg), a risk factor for heart disease and stroke.",
            "Blood group": "A classification of blood based on antigens on RBCs; main systems: ABO (A, B, AB, O) and Rh (positive/negative).",
            "Donor / Recipient": "A donor gives blood; a recipient receives it. O-negative is the universal donor; AB-positive is the universal recipient."
        },
        "key_concepts": {
            "heart_chambers": "The human heart has 4 chambers: 2 atria (receive blood) and 2 ventricles (pump blood). The septum prevents mixing of oxygenated (left) and deoxygenated (right) blood.",
            "heart_valves": "Valves ensure one-way blood flow: tricuspid (right atrium→ventricle), bicuspid/mitral (left atrium→ventricle), pulmonary semilunar (right ventricle→artery), aortic semilunar (left ventricle→aorta).",
            "double_circulation_benefit": "Double circulation keeps oxygenated and deoxygenated blood separate, ensuring efficient oxygen delivery to tissues — essential for warm-blooded (endothermic) animals with high metabolic rates.",
            "blood_composition": "Blood = plasma (55%, liquid) + formed elements (45%): RBCs (99% of cells, O₂ transport), WBCs (immunity), platelets (clotting).",
            "rbc_function": "RBCs contain haemoglobin (Fe²⁺), which binds O₂ reversibly to form oxyhaemoglobin in lungs and releases it in tissues. Biconcave shape maximizes surface area; no nucleus leaves room for more haemoglobin.",
            "wbc_defense": "WBCs defend against infection: neutrophils phagocytose bacteria; lymphocytes produce antibodies (B cells) and kill infected cells (T cells); monocytes → macrophages; eosinophils fight parasites/allergy; basophils release histamine.",
            "clotting": "Platelets and clotting factors form a fibrin mesh at a wound, trapping blood cells to form a clot (thrombus), preventing blood loss and entry of pathogens. Requires Ca²⁺ and vitamin K.",
            "artery_vs_vein": "Arteries: thick, elastic, no valves, high pressure, carry blood away. Veins: thin, less elastic, have valves, low pressure, carry blood toward heart. Capillaries: one cell thick for exchange.",
            "cardiac_cycle_sequence": "1. Atrial systole: atria contract, push blood into ventricles. 2. Ventricular systole: ventricles contract, close AV valves (lub), open semilunar valves, pump blood to arteries. 3. Joint diastole: all chambers relax, semilunar valves close (dub), heart fills.",
            "lub_dub": "The 'lub' (S1) is the closing of AV (tricuspid/mitral) valves at the start of ventricular systole. The 'dub' (S2) is the closing of semilunar (aortic/pulmonary) valves at the start of diastole.",
            "blood_pressure_regulation": "Blood pressure is regulated by heart rate, stroke volume, blood volume, and vessel diameter. The medulla oblongata, hormones (adrenaline, ADH, aldosterone), and kidney function maintain it.",
            "abo_blood_groups": "Type A: A antigen, anti-B antibodies. Type B: B antigen, anti-A antibodies. Type AB: both antigens, no antibodies (universal recipient). Type O: no antigens, both antibodies (universal donor).",
            "rh_factor": "Rh factor is an antigen (D) on RBCs; Rh+ has it, Rh− lacks it. Rh incompatibility (Rh− mother, Rh+ baby) can cause erythroblastosis fetalis in subsequent pregnancies.",
            "lifestyle_heart_health": "Heart disease risk factors: hypertension, high cholesterol, smoking, obesity, diabetes, sedentary lifestyle, stress. Prevention: balanced diet, exercise, no smoking, regular check-ups."
        },
        "notable_figures": [
            "William Harvey (1578–1657) — described blood circulation (1628); 'Father of Physiology'",
            "Carl Ludwig (1816–1895) — invented the kymograph to record blood pressure",
            "Willem Einthoven (1860–1927) — invented the electrocardiograph (ECG); Nobel Prize 1924",
            "Karl Landsteiner (1868–1943) — discovered ABO blood groups (1900); Nobel Prize 1930",
            "Stephen Hales (1677–1761) — first measured blood pressure (in a horse)",
            "James Blundell (1791–1853) — performed the first successful human blood transfusion (1818)"
        ],
        "important_events": [
            "1628 — William Harvey published 'De Motu Cordis', describing blood circulation",
            "1661 — Marcello Malpighi discovered capillaries (completing Harvey's theory)",
            "1900 — Landsteiner discovered ABO blood groups",
            "1903 — Einthoven invented the string galvanometer (ECG)",
            "1954 — John Gibbon developed the heart-lung machine for open-heart surgery"
        ],
        "worked_examples": [
            {"topic": "Heart Chambers", "question": "Why is the wall of the left ventricle thicker than the right ventricle?", "answer": "The left ventricle pumps oxygenated blood to the entire body (systemic circulation, high resistance), requiring more force. The right ventricle only pumps to the lungs (pulmonary circulation, short distance, low resistance), so its wall is thinner."},
            {"topic": "Double Circulation", "question": "What is double circulation and why is it important?", "answer": "Double circulation means blood passes through the heart twice per circuit: right side → lungs → left side (pulmonary) and left side → body → right side (systemic). It keeps oxygenated and deoxygenated blood separate, ensuring efficient O₂ delivery for high metabolic rates."},
            {"topic": "Blood Groups", "question": "Why can a person with blood group O donate to anyone?", "answer": "Type O RBCs have no A or B antigens, so they are not attacked by the recipient's antibodies regardless of the recipient's blood group. Thus O is the 'universal donor' (for RBCs)."},
            {"topic": "Heart Sounds", "question": "What causes the 'lub-dub' heart sounds?", "answer": "'Lub' (S1) is caused by the closing of the atrioventricular (tricuspid and mitral) valves at the start of ventricular systole. 'Dub' (S2) is the closing of the semilunar (aortic and pulmonary) valves at the start of diastole."},
            {"topic": "Artery vs Vein", "question": "Why do veins have valves but arteries do not?", "answer": "Veins carry blood at low pressure, often against gravity; valves prevent backflow. Arteries carry blood at high pressure from the heart's pumping, so backflow is not a problem and valves are unnecessary."}
        ],
        "exercises": [
            {"question": "Name the four chambers of the human heart.", "answer": "Right atrium, right ventricle, left atrium, left ventricle."},
            {"question": "What is the function of haemoglobin?", "answer": "Haemoglobin is an iron-containing pigment in RBCs that binds oxygen in the lungs (forming oxyhaemoglobin) and releases it in tissues for respiration."},
            {"question": "Differentiate between an artery and a vein (any three points).", "answer": "Artery: carries blood away from heart, thick elastic walls, no valves, high pressure. Vein: carries blood toward heart, thin walls, has valves, low pressure."},
            {"question": "What is double circulation? Why is it advantageous?", "answer": "Blood passes through the heart twice per circuit (pulmonary + systemic). It keeps oxygenated and deoxygenated blood separate, ensuring efficient oxygen supply for high metabolic activity (endothermy)."},
            {"question": "Name the valves between the atria and ventricles.", "answer": "Tricuspid valve (right side) and bicuspid (mitral) valve (left side)."},
            {"question": "What is the normal blood pressure of an adult? What do the two numbers mean?", "answer": "~120/80 mmHg. 120 is systolic (pressure during ventricular contraction); 80 is diastolic (pressure during relaxation)."},
            {"question": "Why are people with blood group O called 'universal donors'?", "answer": "Their RBCs lack A and B antigens, so they can be transfused into any ABO blood group without triggering an immune reaction."},
            {"question": "What is the role of platelets in the blood?", "answer": "Platelets help in blood clotting (coagulation) at wounds by forming a plug and releasing clotting factors to prevent blood loss."},
            {"question": "Describe the path of blood through the heart.", "answer": "Body → vena cava → right atrium → tricuspid valve → right ventricle → pulmonary artery → lungs → pulmonary vein → left atrium → mitral valve → left ventricle → aorta → body."},
            {"question": "List two ways to maintain a healthy heart.", "answer": "Regular exercise and a balanced diet (low in saturated fat and salt); also avoid smoking, manage stress, and control blood pressure/cholesterol."}
        ],
        "key_facts": [
            "The human heart beats ~100,000 times per day, pumping ~7,500 litres of blood.",
            "The heart is about the size of a clenched fist and weighs ~300 g.",
            "Capillaries are so narrow that RBCs pass through single file.",
            "William Harvey proved circulation by calculating that the heart pumps more blood per hour than the body's total blood volume.",
            "The left ventricle wall is ~3× thicker than the right ventricle wall.",
            "An ECG records the electrical activity of the heart; abnormalities indicate disease.",
            "Coronary heart disease (blockage of coronary arteries) is the leading cause of death worldwide.",
            "A heart transplant was first performed by Christiaan Barnard in 1967."
        ],
        "enriched_topics": [
            {
                "topic": "The Cardiac Conduction System",
                "sub_topic": "How the Heart Beats Automatically",
                "detailed_content": "The heart beats rhythmically and automatically due to its intrinsic conduction system. The SA node (sinoatrial node, 'pacemaker') in the right atrium generates electrical impulses (~72/min), causing atrial contraction. The impulse spreads across both atria (P wave on ECG), then reaches the AV node (atrioventricular node), which delays it briefly (allowing atria to empty). The impulse travels down the Bundle of His, divides into right and left bundle branches, and spreads through Purkinje fibers, causing ventricular contraction (QRS complex on ECG). This coordinated sequence ensures efficient pumping. The autonomic nervous system modulates the rate: sympathetic (adrenaline) increases it; parasympathetic (vagus nerve) decreases it. This system allows the heart to respond to exercise, stress, and rest without conscious control.",
                "key_concepts": ["SA node", "AV node", "Bundle of His", "Purkinje fibers", "pacemaker", "ECG", "P wave", "QRS complex"],
                "formulas": [],
                "examples": ["SA node damage requires an artificial pacemaker", "Adrenaline during exercise increases heart rate and force", "A resting athlete has a lower heart rate (bradycardia) due to efficiency"],
                "experiment": "Record your own ECG (with a simple ECG sensor or smartwatch); identify the P wave (atrial depolarization), QRS (ventricular depolarization), and T wave (ventricular repolarization). Compare at rest vs after exercise."
            },
            {
                "topic": "Blood Clotting — The Coagulation Cascade",
                "sub_topic": "How the Body Stops Bleeding",
                "detailed_content": "Blood clotting (coagulation) is a complex cascade that converts soluble fibrinogen into insoluble fibrin threads. Steps: (1) Vascular spasm — the damaged vessel constricts. (2) Platelet plug — platelets adhere to the wound, activate, and aggregate. (3) Coagulation cascade — clotting factors (I–XIII) are activated in a chain reaction (intrinsic and extrinsic pathways), converging on factor X. (4) Thrombin formation — prothrombin is converted to thrombin (requires Ca²⁺ and vitamin K). (5) Fibrin clot — thrombin converts fibrinogen to fibrin, which forms a mesh trapping RBCs and platelets. (6) Clot retraction and healing. Anticoagulants (heparin, warfarin) prevent clotting; deficiencies cause haemophilia (genetic) or bleeding (vitamin K deficiency). Understanding this is crucial for treating thrombosis (excessive clotting) and bleeding disorders.",
                "key_concepts": ["platelet plug", "clotting factors", "thrombin", "fibrin", "fibrinogen", "Ca²⁺", "vitamin K", "haemophilia"],
                "formulas": ["Prothrombin → Thrombin → Fibrinogen → Fibrin"],
                "examples": ["Haemophilia A is a deficiency of factor VIII (X-linked)", "Warfarin (blood thinner) inhibits vitamin K-dependent clotting factors", "Deep vein thrombosis (DVT) is a dangerous clot in leg veins"],
                "experiment": "Draw blood into two tubes: one plain, one with anticoagulant (citrate). The plain tube clots (red clot + yellow serum); the citrate tube remains liquid (prevents Ca²⁺-dependent clotting)."
            },
            {
                "topic": "Cardiovascular Diseases and Prevention",
                "sub_topic": "Modern Health Challenges",
                "detailed_content": "Cardiovascular diseases (CVDs) are the leading cause of death globally. Major types: (1) Coronary heart disease — atherosclerosis (plaque buildup) narrows coronary arteries, reducing blood flow to the heart; can cause angina (chest pain) or myocardial infarction (heart attack). (2) Hypertension — persistently high BP damages vessels and strains the heart. (3) Stroke — blockage or rupture of brain arteries. (4) Atherosclerosis — cholesterol plaques harden and narrow arteries. Risk factors: high LDL cholesterol, hypertension, smoking, diabetes, obesity, physical inactivity, stress, poor diet. Prevention: healthy diet (low salt/saturated fat, high fiber), regular exercise, no smoking, weight control, stress management, and regular screening. Treatments: lifestyle changes, medications (statins, beta-blockers, aspirin), angioplasty (stent), or bypass surgery. Public health measures (smoking bans, trans-fat restrictions) have reduced CVD rates in many countries.",
                "key_concepts": ["atherosclerosis", "angina", "heart attack", "stroke", "cholesterol", "LDL/HDL", "angioplasty", "bypass surgery"],
                "formulas": [],
                "examples": ["A heart attack occurs when a coronary artery is blocked, killing heart muscle", "Stents keep narrowed arteries open; bypass grafts reroute blood around blockages", "HDL ('good' cholesterol) removes plaque; LDL ('bad') deposits it"],
                "experiment": "Measure resting heart rate and blood pressure; after 3 minutes of exercise, re-measure. Observe the increase (normal response). A very high resting BP (>140/90) indicates hypertension needing medical attention."
            }
        ]
    },
    {
        "id": 9,
        "title": "The Excretory System",
        "definitions": {
            "Excretion": "The removal of nitrogenous metabolic wastes (urea, uric acid, ammonia), excess water, salts, and toxins from the body.",
            "Egestion": "The elimination of undigested food (faeces) from the digestive tract; NOT excretion (faeces are not metabolic wastes).",
            "Excretory organ": "An organ that removes metabolic wastes; kidneys, lungs, skin, and liver are the main ones in humans.",
            "Kidney": "A pair of bean-shaped organs that filter blood, remove wastes, and produce urine; located retroperitoneally in the abdomen.",
            "Nephron": "The structural and functional unit of the kidney; ~1 million per kidney; filters blood and forms urine.",
            "Renal artery": "Carries oxygenated, waste-laden blood from the aorta to the kidney.",
            "Renal vein": "Carries filtered, deoxygenated blood from the kidney to the vena cava.",
            "Ureter": "A tube that carries urine from the kidney to the urinary bladder.",
            "Urinary bladder": "A muscular sac that stores urine until excretion (micturition).",
            "Urethra": "The tube that carries urine from the bladder to the outside of the body.",
            "Glomerulus": "A tuft of capillaries in the Bowman's capsule where blood filtration occurs.",
            "Bowman's capsule": "A cup-shaped structure surrounding the glomerulus; collects the filtrate.",
            "Renal cortex": "The outer, darker region of the kidney containing glomeruli and convoluted tubules.",
            "Renal medulla": "The inner, lighter region containing renal pyramids and loops of Henle.",
            "Renal pelvis": "A funnel-shaped cavity that collects urine and leads to the ureter.",
            "Renal pyramids": "Conical structures in the medulla containing loops of Henle and collecting ducts.",
            "Proximal convoluted tubule (PCT)": "The first coiled part of the nephron; reabsorbs most nutrients, water, and ions.",
            "Loop of Henle": "A U-shaped tube that creates a concentration gradient in the medulla for water reabsorption.",
            "Distal convoluted tubule (DCT)": "The second coiled part; fine-tunes ion and water balance under hormonal control.",
            "Collecting duct": "Carries urine from several nephrons to the renal pelvis; reabsorbs water under ADH control.",
            "Ultrafiltration": "The high-pressure filtration of blood in the glomerulus; water, ions, glucose, and urea pass into Bowman's capsule; cells and proteins are retained.",
            "Reabsorption": "The selective return of useful substances (glucose, amino acids, water, ions) from the filtrate back into the blood.",
            "Tubular secretion": "The active transfer of wastes (H⁺, K⁺, drugs, toxins) from blood into the tubule for excretion.",
            "Urea": "A nitrogenous waste formed in the liver from ammonia (from protein breakdown); less toxic than ammonia; excreted in urine.",
            "Uric acid": "A nitrogenous waste from nucleic acid breakdown; excreted in urine (and faeces in birds/reptiles).",
            "Ammonia": "A highly toxic nitrogenous waste; excreted directly by aquatic animals (ammonotelic).",
            "Antidiuretic hormone (ADH / vasopressin)": "A hormone from the pituitary that increases water reabsorption in the collecting duct, concentrating urine.",
            "Micturition": "The release (voiding) of urine from the bladder, controlled by voluntary and involuntary muscles.",
            "Dialysis": "Artificial filtration of blood using a machine (artificial kidney) when kidneys fail.",
            "Renal failure": "Loss of kidney function; can be acute or chronic; treated by dialysis or transplant.",
            "Kidney stone (renal calculus)": "A hard deposit of minerals (calcium, oxalate) in the kidney; can block urine flow and cause pain."
        },
        "key_concepts": {
            "kidney_functions": "The kidneys (1) excrete nitrogenous wastes (urea), (2) regulate water balance (osmoregulation), (3) maintain ion balance (Na⁺, K⁺, Cl⁻), (4) regulate blood pH, (5) regulate blood pressure (renin), (6) produce erythropoietin (stimulates RBC production) and activate vitamin D.",
            "nephron_structure": "A nephron = Bowman's capsule + glomerulus + PCT + Loop of Henle + DCT + collecting duct. Blood is filtered in the glomerulus; the filtrate is modified along the tubule to form urine.",
            "urine_formation_steps": "1. Ultrafiltration (glomerulus): blood filtered under pressure. 2. Reabsorption (PCT, Loop, DCT, collecting duct): useful substances returned to blood. 3. Secretion (DCT, collecting duct): additional wastes added. Result: urine.",
            "ultrafiltration_mechanism": "Blood enters the glomerulus via the wide afferent arteriole and leaves via the narrow efferent arteriole, creating high pressure. Water, ions, glucose, amino acids, and urea pass through the capillary and Bowman's capsule walls (filtration membrane); RBCs and proteins are too large and stay in blood.",
            "reabsorption_pct": "The PCT reabsorbs ~100% of glucose and amino acids, ~80% of water, and most ions (Na⁺, Cl⁻, K⁺, HCO₃⁻) by active and passive transport. This is selective and energy-dependent.",
            "loop_of_henle_concentration": "The Loop of Henle creates a salt gradient in the medulla (descending limb permeable to water; ascending limb actively pumps out Na⁺/Cl⁻, impermeable to water). This allows the collecting duct to reabsorb water and produce concentrated urine.",
            "adh_regulation": "ADH (from posterior pituitary) increases the permeability of the collecting duct to water. When dehydrated, more ADH → more water reabsorbed → small volume of concentrated urine. When overhydrated, less ADH → less reabsorption → large volume of dilute urine (diuresis).",
            "skin_excretion": "Sweat glands excrete water, salts (NaCl), and small amounts of urea and lactic acid. Sweating also cools the body (thermoregulation).",
            "lung_excretion": "The lungs excrete CO₂ (a waste of respiration) and water vapor during expiration.",
            "liver_role": "The liver converts toxic ammonia (from amino acid deamination) into urea (ornithin/urea cycle); also breaks down old RBCs (haemoglobin → bilirubin, excreted in bile), detoxifies drugs and alcohol.",
            "nitrogenous_waste_types": "Ammonotelic (ammonia — aquatic animals, toxic but needs lots of water); Ureotelic (urea — mammals, less toxic, moderate water); Uricotelic (uric acid — birds, reptiles, insects, least toxic, conserves water).",
            "dialysis_transplant": "When kidneys fail, dialysis (hemodialysis or peritoneal) filters blood artificially. A kidney transplant from a donor is the definitive treatment. Matching blood and tissue types prevents rejection.",
            "urine_composition": "Urine is ~95% water, 2.5% urea, and 2.5% other solutes (NaCl, KCl, creatinine, uric acid, pigments like urochrome giving yellow color). Normal pH ~6.0 (slightly acidic).",
            "health_tips": "Drink plenty of water, limit salt and protein excess, avoid holding urine, manage diabetes and hypertension, and avoid nephrotoxic drugs to protect kidney health."
        },
        "notable_figures": [
            "Carl Ludwig (1816–1895) — proposed the filtration-reabsorption theory of urine formation",
            "Frederick Gowland Hopkins (1861–1947) — studied metabolic wastes and vitamins",
            "Harvey Williams Cushing (1869–1939) — described the role of the pituitary in kidney function (ADH)",
            "Willem Kolff (1911–2009) — invented the first successful dialysis machine (1943)",
            "Joseph Murray (1919–2012) — performed the first successful kidney transplant (1954); Nobel Prize 1990"
        ],
        "important_events": [
            "1842 — Justus von Liebig and others established the urea cycle concept",
            "1914 — Arthur Guyton described kidney function quantitatively",
            "1943 — Willem Kolff performed the first successful hemodialysis",
            "1954 — Joseph Murray performed the first successful kidney transplant (between identical twins)",
            "1960s — Development of artificial kidneys and immunosuppressants for transplant"
        ],
        "worked_examples": [
            {"topic": "Urine Formation", "question": "Name the three main processes of urine formation and where each occurs.", "answer": "1. Ultrafiltration — in the glomerulus/Bowman's capsule. 2. Reabsorption — mainly in the PCT, Loop of Henle, DCT, and collecting duct. 3. Tubular secretion — in the DCT and collecting duct."},
            {"topic": "ADH", "question": "What happens to urine when the body is dehydrated?", "answer": "The pituitary releases more ADH, making the collecting ducts more permeable to water. More water is reabsorbed, producing a small volume of concentrated (dark) urine to conserve water."},
            {"topic": "Glucose in Urine", "question": "Why is glucose normally absent from urine?", "answer": "Glucose is completely reabsorbed in the proximal convoluted tubule (PCT) by active transport. It appears in urine (glycosuria) only when blood glucose is very high (e.g., diabetes), exceeding the reabsorption capacity."},
            {"topic": "Liver and Excretion", "question": "What is the role of the liver in excretion?", "answer": "The liver converts toxic ammonia (from protein breakdown) into urea (less toxic), which is excreted by the kidneys. It also breaks down old RBCs (bilirubin in bile) and detoxifies drugs, alcohol, and other harmful substances."},
            {"topic": "Ammonia vs Urea", "question": "Why do aquatic animals excrete ammonia while mammals excrete urea?", "answer": "Aquatic animals have abundant water to dilute highly toxic ammonia, so they excrete it directly (ammonotelic). Mammals conserve water by converting ammonia to less toxic urea, which can be stored and excreted with less water (ureotelic)."}
        ],
        "exercises": [
            {"question": "Define excretion. How does it differ from egestion?", "answer": "Excretion is the removal of nitrogenous metabolic wastes (urea, CO₂, salts) from the body. Egestion is the removal of undigested food (faeces), which are not metabolic wastes."},
            {"question": "Name the functional unit of the kidney. How many are in each kidney?", "answer": "The nephron. Each kidney contains about 1 million nephrons."},
            {"question": "List the three processes involved in urine formation.", "answer": "Ultrafiltration, reabsorption, and tubular secretion."},
            {"question": "What is the role of ADH in the kidney?", "answer": "ADH (antidiuretic hormone) increases water reabsorption in the collecting ducts, producing concentrated urine and conserving water during dehydration."},
            {"question": "Why is the urine of a person who has drunk lots of water dilute and copious?", "answer": "Excess water lowers blood solute concentration, reducing ADH release. The collecting ducts become less permeable to water, so less is reabsorbed, producing a large volume of dilute urine (diuresis)."},
            {"question": "Name two excretory products of the skin and two of the lungs.", "answer": "Skin: water, salts (NaCl), urea (in sweat). Lungs: carbon dioxide (CO₂) and water vapor."},
            {"question": "What is the function of the liver in excretion?", "answer": "The liver converts toxic ammonia into urea, breaks down old RBCs (producing bilirubin), and detoxifies drugs, alcohol, and poisons."},
            {"question": "What is dialysis? When is it needed?", "answer": "Dialysis is the artificial filtration of blood using a machine to remove wastes and excess water when the kidneys fail (renal failure). It is a substitute for kidney function until a transplant is possible."},
            {"question": "Why are the kidneys described as 'osmoregulatory' organs?", "answer": "The kidneys regulate the water and salt balance (osmolarity) of the blood by adjusting water reabsorption (via ADH) and ion excretion, maintaining internal stability."},
            {"question": "Give two ways to keep the kidneys healthy.", "answer": "Drink plenty of water and limit salt intake; also control blood pressure and diabetes, avoid holding urine, and avoid excessive use of painkillers (nephrotoxic drugs)."}
        ],
        "key_facts": [
            "Each kidney is ~11 cm long, ~6 cm wide, and weighs ~150 g.",
            "The kidneys filter ~180 litres of blood plasma per day but produce only ~1.5 litres of urine (99% reabsorbed).",
            "The biconcave shape of the kidney protects internal structures and fits against the back wall.",
            "Urine's yellow color comes from urochrome, a breakdown product of bilirubin.",
            "The human body produces ~25 grams of urea per day.",
            "Kidney stones affect ~10% of people; most pass naturally with increased fluid intake.",
            "A person can live a normal life with one kidney (donors do so regularly).",
            "The first successful kidney transplant (1954) was between identical twins, avoiding rejection."
        ],
        "enriched_topics": [
            {
                "topic": "Countercurrent Mechanism in the Loop of Henle",
                "sub_topic": "How the Kidney Concentrates Urine",
                "detailed_content": "The Loop of Henle and vasa recta form a countercurrent multiplier/exchanger system that creates a hyperosmotic medulla, enabling water conservation. The descending limb is permeable to water but not salts; as filtrate descends, water leaves (into the salty medulla), concentrating the filtrate. The ascending limb is impermeable to water but actively pumps out Na⁺ and Cl⁻ into the medulla, diluting the filtrate and increasing medullary osmolarity. This 'countercurrent' flow (opposite directions) multiplies the gradient, reaching ~1200 mOsm/L in the inner medulla. The vasa recta (blood capillaries) run parallel and act as countercurrent exchangers, preserving the gradient while supplying blood. When ADH is present, the collecting duct passes through this salty medulla, water leaves by osmosis, and concentrated urine is formed. This mechanism allows mammals to produce urine up to 4× more concentrated than blood plasma, crucial for survival in arid environments.",
                "key_concepts": ["countercurrent multiplier", "descending limb", "ascending limb", "medullary gradient", "vasa recta", "osmolarity", "Na⁺/Cl⁻ pump"],
                "formulas": ["Medullary osmolarity can reach ~1200 mOsm/L (vs ~300 in cortex)"],
                "examples": ["Desert animals (kangaroo rat) have very long Loops of Henle, producing extremely concentrated urine", "Without ADH, urine is dilute (~100 mOsm/L); with ADH, up to ~1200 mOsm/L", "Diuretics (e.g., furosemide) block the Na⁺/Cl⁻ pump, reducing concentration and increasing urine output"],
                "experiment": "Measure urine specific gravity with a urinometer before and after drinking 1 L of water. After drinking, specific gravity drops (dilute urine); after dehydration (exercise), it rises (concentrated urine), demonstrating the countercurrent mechanism's调节."
            },
            {
                "topic": "The Urea Cycle (Ornithine Cycle)",
                "sub_topic": "How the Liver Detoxifies Ammonia",
                "detailed_content": "Protein metabolism produces ammonia (NH₃), which is highly toxic (disrupts pH, damages the brain). The liver converts it into urea via the urea (ornithine) cycle in hepatocytes. Steps: (1) Ammonia + CO₂ + ATP → carbamoyl phosphate (in mitochondria). (2) Carbamoyl phosphate + ornithine → citrulline. (3) Citrulline + aspartate → argininosuccinate (uses ATP). (4) Argininosuccinate → arginine + fumarate. (5) Arginine → urea + ornithine (ornithine is recycled). Urea is released into the blood, filtered by the kidneys, and excreted. This cycle consumes energy but safely converts toxic ammonia into a water-soluble, less toxic waste. Disorders of the urea cycle (genetic enzyme deficiencies) cause hyperammonemia, leading to neurological damage. The cycle also links protein and carbohydrate metabolism (fumarate enters the Krebs cycle).",
                "key_concepts": ["ammonia", "urea cycle", "ornithine", "citrulline", "arginine", "carbamoyl phosphate", "hepatocyte"],
                "formulas": ["2NH₃ + CO₂ + 3ATP → Urea + H₂O + 3ADP + 2Pᵢ"],
                "examples": ["Urea cycle defects cause high blood ammonia and brain damage in infants", "Fish excrete ammonia directly; mammals use the urea cycle; birds use the uric acid pathway", "The liver's unique enzymes (carbamoyl phosphate synthetase I) make it the only organ that can run the full urea cycle"],
                "experiment": "Feed a high-protein diet to a lab animal; measure blood urea nitrogen (BUN) before and after. BUN rises, showing increased urea production from protein catabolism. (Demonstrates the cycle's role in nitrogen disposal.)"
            },
            {
                "topic": "Kidney Failure and Replacement Therapies",
                "sub_topic": "Dialysis and Transplantation",
                "detailed_content": "Chronic kidney disease (CKD) progresses to end-stage renal disease (ESRD), where kidneys can no longer filter wastes. Two replacement therapies: (1) Hemodialysis — blood is pumped out of the body through a dialyzer (artificial kidney) with a semi-permeable membrane; wastes and excess water diffuse into dialysate fluid; cleaned blood returns. Done 3×/week, 3–4 h each. (2) Peritoneal dialysis — dialysate is infused into the abdominal cavity; the peritoneum acts as the membrane; wastes diffuse out; fluid is drained. Done daily at home. (3) Kidney transplant — a healthy kidney from a living or deceased donor is implanted; requires immunosuppressant drugs to prevent rejection. Transplant offers better quality of life than dialysis. Living donors (often relatives) can donate one kidney safely. Matching HLA (tissue) type and blood group reduces rejection risk. Advances in immunosuppression (cyclosporine, tacrolimus) have improved transplant success (>90% 1-year survival).",
                "key_concepts": ["hemodialysis", "peritoneal dialysis", "dialyzer", "transplant", "immunosuppressant", "rejection", "ESRD"],
                "formulas": [],
                "examples": ["A dialysis patient must follow a restricted diet (low K⁺, P, fluid)", "Cyclosporine (1980s) revolutionized transplant success by suppressing T-cell rejection", "Deceased donors can save up to 8 lives (2 kidneys, 2 lungs, liver, etc.)"],
                "experiment": "Model dialysis with a dialysis bag (semi-permeable membrane) filled with starch + glucose solution, immersed in water. Glucose (small) diffuses out (test with Benedict's); starch (large) stays in — demonstrating selective diffusion in dialysis."
            }
        ]
    },
    {
        "id": 10,
        "title": "The Nervous System",
        "definitions": {
            "Nervous system": "The coordinating system that detects stimuli, processes information, and controls responses; consists of the brain, spinal cord, and nerves.",
            "Neuron (nerve cell)": "The structural and functional unit of the nervous system; transmits electrical impulses.",
            "Nerve": "A bundle of nerve fibers (axons) enclosed in a sheath; carries impulses to and from the CNS.",
            "CNS (Central Nervous System)": "The brain and spinal cord; the center of integration and control.",
            "PNS (Peripheral Nervous System)": "All nerves outside the CNS (cranial and spinal nerves); connects the CNS to the body.",
            "Dendrite (dendron)": "A short, branched extension of a neuron that receives impulses and conducts them toward the cell body.",
            "Axon": "A long, single fiber that carries impulses away from the cell body to other neurons, muscles, or glands.",
            "Cell body (perikaryon/soma)": "The part of the neuron containing the nucleus and cytoplasm; integrates signals.",
            "Myelin sheath": "A fatty insulating layer around axons (formed by Schwann cells in PNS, oligodendrocytes in CNS) that speeds up impulse conduction.",
            "Node of Ranvier": "Gaps in the myelin sheath along the axon where the impulse 'jumps' (saltatory conduction).",
            "Synapse": "The junction between two neurons (or a neuron and an effector) where impulses are transmitted chemically via neurotransmitters.",
            "Neurotransmitter": "A chemical messenger (e.g., acetylcholine, noradrenaline, dopamine) that crosses the synapse to transmit the impulse.",
            "Sensory (afferent) neuron": "A neuron that carries impulses from receptors to the CNS.",
            "Motor (efferent) neuron": "A neuron that carries impulses from the CNS to effectors (muscles, glands).",
            "Relay (inter) neuron": "A neuron within the CNS that connects sensory and motor neurons.",
            "Reflex action": "An automatic, rapid, involuntary response to a stimulus, mediated by the spinal cord without brain involvement.",
            "Reflex arc": "The neural pathway of a reflex: receptor → sensory neuron → spinal cord (relay) → motor neuron → effector.",
            "Effector": "A muscle or gland that responds to a motor impulse (contracts or secretes).",
            "Receptor": "A specialized cell or organ that detects a stimulus (e.g., eye, ear, skin, nose, tongue).",
            "Stimulus": "A change in the environment that elicits a response (e.g., light, sound, heat, pressure).",
            "Response": "The reaction of an organism to a stimulus.",
            "Cerebrum": "The largest part of the brain; responsible for thinking, memory, voluntary actions, and sensory processing.",
            "Cerebellum": "The part of the brain that coordinates movement, balance, and posture.",
            "Medulla oblongata": "The lower part of the brainstem; controls involuntary actions (heartbeat, breathing, swallowing, reflexes).",
            "Spinal cord": "A long, cylindrical extension of the brain within the vertebral column; conducts impulses and mediates reflexes.",
            "Cranial nerves": "12 pairs of nerves arising from the brain.",
            "Spinal nerves": "31 pairs of nerves arising from the spinal cord.",
            "Autonomic nervous system (ANS)": "The part of the PNS that controls involuntary functions; divided into sympathetic ('fight or flight') and parasympathetic ('rest and digest').",
            "Sympathetic nervous system": "Prepares the body for stress/emergency (increases heart rate, dilates pupils, inhibits digestion).",
            "Parasympathetic nervous system": "Promotes relaxation and restoration (decreases heart rate, constricts pupils, stimulates digestion).",
            "Cortex": "The outer layer of the cerebrum (grey matter) containing neuron cell bodies; responsible for higher functions."
        },
        "key_concepts": {
            "neuron_structure": "A neuron has a cell body (with nucleus), dendrites (receive signals), and an axon (sends signals). Axons may be myelinated (fast conduction) or unmyelinated. Nerves are bundles of axons wrapped in connective tissue.",
            "impulse_transmission": "An impulse (action potential) is an electrical signal that travels along the axon. At the synapse, it triggers release of neurotransmitters, which cross the gap and bind to receptors on the next neuron, continuing the impulse. Transmission is one-way (dendrite → cell body → axon → synapse).",
            "synaptic_transmission": "When an impulse reaches the axon terminal, synaptic vesicles release neurotransmitters (e.g., acetylcholine) into the synaptic cleft. These bind to receptors on the postsynaptic membrane, generating a new impulse. Enzymes (e.g., acetylcholinesterase) break down the neurotransmitter to stop the signal.",
            "reflex_arc_pathway": "Reflex arc: Receptor (skin) → Sensory neuron → Spinal cord (synapse with relay neuron) → Motor neuron → Effector (muscle). This bypasses the brain for speed (e.g., pulling hand from a hot object before feeling pain).",
            "voluntary_vs_involuntary": "Voluntary actions (walking, writing) are controlled by the cerebrum (conscious). Involuntary actions (heartbeat, digestion) are controlled by the medulla and ANS (unconscious). Reflexes are involuntary but involve the spinal cord.",
            "brain_regions": "Cerebrum: thinking, memory, voluntary movement, senses. Cerebellum: balance, coordination. Medulla: vital involuntary functions (breathing, heart rate, blood pressure). Hypothalamus: homeostasis (temperature, hunger, thirst).",
            "meninges_csf": "The brain and spinal cord are protected by three membranes (meninges: dura mater, arachnoid, pia mater) and cushioned by cerebrospinal fluid (CSF), which nourishes and protects against shock.",
            "autonomic_balance": "The sympathetic and parasympathetic systems often have opposite effects, maintaining balance. Example: sympathetic increases heart rate during exercise; parasympathetic slows it during rest. Both operate unconsciously.",
            "sensory_pathways": "Sensory information (sight, sound, touch) travels via sensory neurons to the CNS, where it is processed in specific areas (visual cortex, auditory cortex, etc.), leading to perception and response.",
            "nerve_vs_neuron": "A neuron is a single cell; a nerve is a bundle of many neuron axons (like wires in a cable) wrapped in connective tissue, carrying multiple signals simultaneously.",
            "drugs_and_nervous_system": "Drugs affect the nervous system: stimulants (caffeine, amphetamines) increase activity; depressants (alcohol, opioids) decrease it; hallucinogens alter perception. Addiction involves dopamine reward pathways.",
            "health_tips": "Protect the brain (helmets), get enough sleep (memory consolidation), exercise (blood flow), eat well (omega-3 for neurons), and manage stress to maintain nervous system health."
        },
        "notable_figures": [
            "Santiago Ramón y Cajal (1852–1934) — 'Father of Modern Neuroscience'; established the neuron doctrine; Nobel Prize 1906",
            "Camillo Golgi (1843–1926) — developed the silver stain to visualize neurons; Nobel Prize 1906",
            "Charles Sherrington (1857–1952) — coined 'synapse'; studied reflexes; Nobel Prize 1932",
            "Louis Pasteur — early work on rabies (nervous system disease)",
            "Paul Broca (1824–1880) — identified the speech center in the cerebrum",
            "Hermann von Helmholtz (1821–1894) — measured the speed of nerve impulse conduction"
        ],
        "important_events": [
            "1891 — Wilhelm Waldeyer coined the term 'neuron'",
            "1906 — Cajal and Golgi shared the Nobel Prize for neuron structure",
            "1921 — Otto Loewi discovered chemical neurotransmission (acetylcholine)",
            "1930s — Sherrington described the synapse and reflex integration",
            "1950s — Development of EEG and later fMRI to study brain activity"
        ],
        "worked_examples": [
            {"topic": "Reflex Arc", "question": "Describe the reflex arc when you touch a hot object.", "answer": "Receptor (heat in skin) → Sensory neuron → Spinal cord (synapse with relay neuron) → Motor neuron → Effector (arm muscle contracts, hand withdraws). This happens before the brain registers pain, protecting you from injury."},
            {"topic": "Neuron vs Nerve", "question": "What is the difference between a neuron and a nerve?", "answer": "A neuron is a single nerve cell (cell body, dendrites, axon) that transmits one signal. A nerve is a bundle of many neuron axons wrapped in connective tissue, carrying multiple signals at once."},
            {"topic": "Brain Function", "question": "Which part of the brain controls (a) balance (b) thinking (c) heartbeat?", "answer": "(a) Cerebellum (balance and coordination). (b) Cerebrum (thinking, memory, voluntary actions). (c) Medulla oblongata (heartbeat, breathing, involuntary functions)."},
            {"topic": "Synapse", "question": "How is an impulse transmitted across a synapse?", "answer": "When the impulse reaches the axon terminal, it triggers synaptic vesicles to release neurotransmitters (e.g., acetylcholine) into the synaptic cleft. These bind to receptors on the next neuron, generating a new impulse. The signal is one-way and chemical."},
            {"topic": "Autonomic NS", "question": "How does the sympathetic nervous system prepare the body for 'fight or flight'?", "answer": "It increases heart rate and force, dilates pupils and bronchi, diverts blood to muscles, and inhibits digestion — all preparing the body to respond to stress or danger quickly."}
        ],
        "exercises": [
            {"question": "Define: (a) neuron (b) synapse (c) reflex action.", "answer": "(a) A neuron is the structural/functional unit of the nervous system that transmits impulses. (b) A synapse is the junction between two neurons where impulses pass chemically. (c) A reflex action is a rapid, involuntary response to a stimulus via the spinal cord."},
            {"question": "Name the three parts of a neuron.", "answer": "Cell body (soma), dendrites, and axon."},
            {"question": "What is the difference between the CNS and PNS?", "answer": "CNS = brain + spinal cord (integration center). PNS = all nerves outside the CNS (cranial and spinal nerves) that connect the CNS to the body."},
            {"question": "Draw and label a reflex arc. State its components.", "answer": "Receptor → Sensory (afferent) neuron → Spinal cord (relay neuron) → Motor (efferent) neuron → Effector (muscle/gland)."},
            {"question": "What is the function of the cerebellum?", "answer": "The cerebellum coordinates voluntary movements, maintains balance, posture, and muscle tone."},
            {"question": "How does a nerve impulse cross a synapse?", "answer": "The impulse triggers release of neurotransmitters from synaptic vesicles into the cleft; these bind to receptors on the next neuron, continuing the impulse. It is a one-way chemical transmission."},
            {"question": "Differentiate between voluntary and involuntary actions. Give one example of each.", "answer": "Voluntary: conscious control by the cerebrum (e.g., writing). Involuntary: unconscious control by the medulla/ANS (e.g., heartbeat)."},
            {"question": "Name the two divisions of the autonomic nervous system and their general effects.", "answer": "Sympathetic ('fight or flight'): increases heart rate, dilates pupils. Parasympathetic ('rest and digest'): decreases heart rate, stimulates digestion."},
            {"question": "Why are reflex actions important?", "answer": "Reflexes are rapid, automatic responses that protect the body from harm (e.g., withdrawing from heat, blinking at a foreign object) before the brain consciously processes the stimulus."},
            {"question": "List two ways to protect the nervous system.", "answer": "Wear a helmet to protect the brain from injury; get adequate sleep for memory consolidation and neural repair. (Also: balanced diet, avoid drugs/alcohol abuse, manage stress.)"}
        ],
        "key_facts": [
            "The human brain has ~86 billion neurons and ~100 trillion synapses.",
            "Nerve impulses travel at speeds up to 120 m/s (in myelinated fibers).",
            "The brain uses ~20% of the body's oxygen and energy despite being only 2% of body weight.",
            "The cerebrum's surface is folded (gyri and sulci) to increase surface area.",
            "There are 12 pairs of cranial nerves and 31 pairs of spinal nerves.",
            "The synapse was named by Charles Sherrington in 1897.",
            "Multiple sclerosis is a disease where the myelin sheath is destroyed, slowing impulses.",
            "Alzheimer's disease involves loss of neurons and memory; Parkinson's involves dopamine deficiency."
        ],
        "enriched_topics": [
            {
                "topic": "The Action Potential — How Nerves Fire",
                "sub_topic": "Electrical Signaling in Neurons",
                "detailed_content": "An action potential (nerve impulse) is a rapid, temporary change in the electrical charge across a neuron's membrane. Resting potential: the inside is ~-70 mV relative to the outside (more Na⁺ outside, more K⁺ inside, maintained by the Na⁺/K⁺ pump). When stimulated past a threshold, voltage-gated Na⁺ channels open, Na⁺ rushes in (depolarization, inside becomes positive, ~+40 mV). Then Na⁺ channels close and K⁺ channels open, K⁺ rushes out (repolarization). A brief hyperpolarization follows, then the Na⁺/K⁺ pump restores the resting state. This wave of depolarization/repolarization travels down the axon. In myelinated axons, the impulse 'jumps' between Nodes of Ranvier (saltatory conduction), which is much faster and more energy-efficient. The all-or-none law: a neuron either fires fully or not at all. This mechanism underlies all nervous system communication, from reflexes to thought.",
                "key_concepts": ["resting potential", "depolarization", "repolarization", "Na⁺/K⁺ pump", "action potential", "saltatory conduction", "threshold", "all-or-none"],
                "formulas": ["Resting potential ≈ -70 mV; peak action potential ≈ +40 mV"],
                "examples": ["Local anesthetic (lidocaine) blocks Na⁺ channels, preventing impulses (numbness)", "Tetrodotoxin (pufferfish poison) blocks Na⁺ channels, causing paralysis", "Myelin increases conduction speed from ~1 m/s to ~120 m/s"],
                "experiment": "Use a simple galvanometer or oscilloscope to record the electrical activity of a nerve (e.g., frog sciatic nerve) in a lab; observe the action potential waveform (depolarization spike and repolarization). (Demonstrates electrical signaling.)"
            },
            {
                "topic": "The Brain — Structure and Higher Functions",
                "sub_topic": "Cognition, Memory, and Emotion",
                "detailed_content": "The human brain is the seat of consciousness, thought, and emotion. The cerebrum (85% of brain mass) has two hemispheres connected by the corpus callosum. Its outer cortex (grey matter) is organized into lobes: frontal (reasoning, planning, voluntary movement, speech - Broca's area), parietal (touch, temperature), temporal (hearing, memory, language - Wernicke's area), occipital (vision). The limbic system (amygdala, hippocampus, hypothalamus) governs emotions, memory formation, and motivation. The cerebellum ('little brain') fine-tunes movement and balance. The brainstem (midbrain, pons, medulla) controls vital functions. Neuroplasticity — the brain's ability to reorganize by forming new synapses — underlies learning and recovery from injury. Memory involves encoding (hippocampus), storage (cortex), and retrieval. Sleep consolidates memories. Damage to specific areas causes deficits (e.g., Broca's aphasia = can't produce speech; hippocampal damage = amnesia).",
                "key_concepts": ["cerebral lobes", "corpus callosum", "limbic system", "hippocampus", "amygdala", "neuroplasticity", "memory", "Broca's area", "Wernicke's area"],
                "formulas": [],
                "examples": ["Phineas Gage (1848) — a rod through his frontal lobe changed his personality, revealing its role in decision-making", "H.M. (1953) — removal of hippocampus caused anterograde amnesia, proving its role in memory", "Learning a skill (e.g., juggling) increases grey matter in relevant brain areas"],
                "experiment": "Test reaction time: have a partner drop a ruler between your fingers; catch it and measure the distance. Faster catches = faster nerve conduction and processing. Practice improves reaction time (neuroplasticity)."
            },
            {
                "topic": "Disorders of the Nervous System",
                "sub_topic": "Common Conditions and Their Impact",
                "detailed_content": "Nervous system disorders affect millions. Neurodegenerative: Alzheimer's (memory loss, plaques/tangles, ~10% over 65), Parkinson's (tremor, stiffness, dopamine loss, Lewy bodies), ALS (motor neuron death). Autoimmune: Multiple sclerosis (myelin destruction, vision/movement problems). Vascular: Stroke (blockage/bleed in brain; 'time is brain' — rapid treatment critical), aneurysm. Infections: Meningitis (meninges inflammation), encephalitis, rabies. Functional: Epilepsy (abnormal electrical discharges, seizures), migraines, depression/anxiety (neurotransmitter imbalances). Trauma: Concussion, spinal cord injury (paralysis). Diagnosis: MRI, CT, EEG, lumbar puncture. Treatment: medications (dopamine for Parkinson's, antiepileptics), therapy, surgery, rehabilitation. Research into stem cells, gene therapy, and neuroprosthetics offers hope. Prevention: control BP, exercise, mental stimulation, avoid head injury.",
                "key_concepts": ["Alzheimer's", "Parkinson's", "stroke", "epilepsy", "MS", "neurotransmitter", "neuroplasticity", "rehabilitation"],
                "formulas": [],
                "examples": ["Stroke FAST: Face drooping, Arm weakness, Speech difficulty, Time to call emergency", "Deep brain stimulation helps Parkinson's tremor", "EEG detects seizure activity in epilepsy"],
                "experiment": "Simulate a stroke's effect: tie one hand behind your back and try to button a shirt or write — experience the loss of coordination/motor control, illustrating why stroke rehabilitation is essential."
            }
        ]
    },
    {
        "id": 11,
        "title": "Sense Organs",
        "definitions": {
            "Sense organ": "A specialized organ containing receptors that detect specific stimuli (light, sound, chemicals, pressure, temperature) and send signals to the brain.",
            "Receptor": "A specialized cell or structure that responds to a specific stimulus and converts it into a nerve impulse.",
            "Eye": "The sense organ of sight; detects light and forms images on the retina.",
            "Ear": "The sense organ of hearing and balance; detects sound waves and maintains equilibrium.",
            "Nose": "The sense organ of smell; contains olfactory receptors for airborne chemicals.",
            "Tongue": "The sense organ of taste; contains taste buds for dissolved chemicals.",
            "Skin": "The sense organ of touch; contains receptors for pressure, temperature, pain, and touch.",
            "Cornea": "The transparent, curved front layer of the eye that refracts (bends) light.",
            "Iris": "The colored, muscular ring of the eye that controls the size of the pupil.",
            "Pupil": "The opening in the center of the iris that lets light into the eye; dilates in dim light, constricts in bright light.",
            "Lens": "A transparent, biconvex structure behind the iris that focuses light onto the retina by changing shape (accommodation).",
            "Retina": "The light-sensitive inner layer of the eye containing rods and cones; forms the image.",
            "Rods": "Photoreceptor cells sensitive to dim light and motion (black-and-white vision); ~120 million per eye.",
            "Cones": "Photoreceptor cells sensitive to bright light and color (red, green, blue); ~6 million per eye, concentrated in the fovea.",
            "Fovea (yellow spot)": "A small pit in the retina with only cones; the point of sharpest vision.",
            "Blind spot": "The point on the retina where the optic nerve exits; has no receptors, so no image is formed there.",
            "Optic nerve": "Cranial nerve II; carries visual impulses from the retina to the brain.",
            "Aqueous humor": "A clear fluid in the anterior chamber of the eye that maintains shape and nourishes the lens/cornea.",
            "Vitreous humor": "A gel-like substance filling the posterior chamber, maintaining the eye's shape.",
            "Accommodation": "The ability of the lens to change thickness to focus on near or far objects.",
            "Ear ossicles": "Three tiny bones in the middle ear (malleus/hammer, incus/anvil, stapes/stirrup) that transmit and amplify sound vibrations.",
            "Eardrum (tympanic membrane)": "A thin membrane that vibrates in response to sound waves; separates outer and middle ear.",
            "Cochlea": "A spiral, fluid-filled structure in the inner ear that converts sound vibrations into nerve impulses.",
            "Semicircular canals": "Three fluid-filled loops in the inner ear that detect rotational movement and help maintain dynamic balance.",
            "Vestibule": "The part of the inner ear involved in static balance (head position relative to gravity).",
            "Auditory nerve": "Cranial nerve VIII; carries sound and balance impulses from the inner ear to the brain.",
            "Taste bud": "A cluster of taste receptor cells, mainly on the tongue's papillae; detects sweet, sour, salty, bitter, and umami.",
            "Papillae": "Small bumps on the tongue's surface that contain taste buds.",
            "Olfactory epithelium": "The tissue in the upper nasal cavity containing smell receptors.",
            "Myopia (near-sightedness)": "A defect where distant objects appear blurry (image forms in front of the retina); corrected with a concave lens.",
            "Hyperopia (far-sightedness)": "A defect where near objects appear blurry (image forms behind the retina); corrected with a convex lens.",
            "Cataract": "Clouding of the eye lens, causing blurred vision; common in old age; treated by surgery.",
            "Color blindness": "The inability to distinguish certain colors (usually red-green), caused by defective cones; often genetic (X-linked)."
        },
        "key_concepts": {
            "eye_structure": "The eye has three layers: outer (sclera + cornea), middle (choroid + iris), inner (retina). Light passes through cornea → pupil → lens → vitreous humor → retina, where an inverted image forms.",
            "image_formation": "The lens focuses light onto the retina, forming a real, inverted, diminished image. The brain interprets it as upright. The ciliary muscles change the lens shape for accommodation (near/far).",
            "rods_vs_cones": "Rods: sensitive to dim light, no color, high sensitivity, peripheral vision. Cones: need bright light, detect color (3 types: red, green, blue), high acuity, concentrated in fovea. Night blindness = vitamin A deficiency (rods need rhodopsin).",
            "accommodation": "For near objects, ciliary muscles contract, suspensory ligaments relax, lens becomes thick/convex (more refraction). For far objects, ciliary muscles relax, ligaments tighten, lens becomes thin (less refraction).",
            "pupil_reflex": "The iris adjusts pupil size automatically: bright light → pupil constricts (less light enters); dim light → pupil dilates (more light enters). This protects the retina and optimizes vision.",
            "ear_三部分": "Outer ear (pinna + ear canal) collects sound. Middle ear (eardrum + ossicles) transmits and amplifies vibrations. Inner ear (cochlea + semicircular canals) converts to impulses and maintains balance.",
            "hearing_process": "Sound waves → pinna → ear canal → eardrum vibrates → ossicles amplify → oval window → cochlear fluid waves → hair cells in organ of Corti → auditory nerve → brain (perceived as sound).",
            "balance": "Static balance (head position) is maintained by the vestibule (otoliths detect gravity). Dynamic balance (rotation) is maintained by the semicircular canals (fluid movement bends hair cells). The cerebellum integrates this with vision.",
            "taste_basics": "Five basic tastes: sweet (sugars), sour (acids), salty (salts), bitter (alkaloids/toxins), umami (glutamate/proteins). Taste buds are on papillae; taste requires substances dissolved in saliva. Smell enhances flavor.",
            "smell_basics": "Olfactory receptors in the nasal epithelium detect airborne molecules. Signals go via the olfactory nerve to the brain. Smell is closely linked to memory and appetite; loss of smell (anosmia) reduces taste perception.",
            "skin_receptors": "Skin has mechanoreceptors (pressure, touch — Meissner's, Pacinian), thermoreceptors (hot/cold), and nociceptors (pain). Distribution varies: fingertips, lips are most sensitive; back is less so.",
            "eye_defects": "Myopia (near-sighted): eyeball too long or lens too curved; distant blur; concave lens. Hyperopia (far-sighted): eyeball too short; near blur; convex lens. Presbyopia: age-related loss of accommodation. Astigmatism: uneven cornea curvature.",
            "eye_care": "Read in good light, maintain distance (30–40 cm), take breaks (20-20-20 rule), wear sunglasses (UV protection), eat vitamin A-rich foods, and get regular eye check-ups."
        },
        "notable_figures": [
            "Ibn al-Haytham (Alhazen, 965–1040) — 'Father of Optics'; explained vision and the camera obscura",
            "Johannes Kepler (1571–1630) — described image formation in the eye (inverted image on retina)",
            "Hermann von Helmholtz (1821–1894) — theory of accommodation and color vision",
            "Ewald Hering (1834–1918) — opponent-process theory of color vision",
            "Georg von Békésy (1899–1972) — discovered how the cochlea processes sound; Nobel Prize 1961",
            "David Hubel & Torsten Wiesel (1981) — mapped visual processing in the brain; Nobel Prize"
        ],
        "important_events": [
            "1021 — Ibn al-Haytham published 'Book of Optics', explaining vision correctly",
            "1604 — Kepler described the eye as a camera with an inverted retinal image",
            "1850s — Helmholtz measured nerve impulse speed and studied accommodation",
            "1961 — von Békésy won the Nobel Prize for cochlear mechanics",
            "1960s — First successful corneal and later artificial cochlea implants"
        ],
        "worked_examples": [
            {"topic": "Accommodation", "question": "What happens to the lens when you shift your gaze from a distant mountain to a nearby book?", "answer": "The ciliary muscles contract, suspensory ligaments relax, and the lens becomes thicker and more convex (increased refractive power) to focus the near object's diverging rays onto the retina."},
            {"topic": "Rods and Cones", "question": "Why can you see shapes in dim light but not colors?", "answer": "In dim light, only rods (sensitive to low light, no color) are active. Cones (color vision) need bright light. So you see in black-and-white at night; color vision returns as light increases."},
            {"topic": "Hearing", "question": "Describe the path of a sound wave from the outer ear to the brain.", "answer": "Sound → pinna → ear canal → eardrum (vibrates) → ossicles (malleus, incus, stapes; amplify) → oval window → cochlear fluid → hair cells (organ of Corti) → auditory nerve → brain (sound perceived)."},
            {"topic": "Myopia", "question": "A person cannot see distant objects clearly. What is the defect and how is it corrected?", "answer": "This is myopia (near-sightedness), caused by an elongated eyeball or overly curved lens, so the image forms in front of the retina. It is corrected with a concave (diverging) lens."},
            {"topic": "Balance", "question": "Why do you feel dizzy after spinning around?", "answer": "Spinning causes the fluid in the semicircular canals to keep moving due to inertia even after you stop. This bends the hair cells, sending false 'rotating' signals to the brain, causing dizziness and loss of balance."}
        ],
        "exercises": [
            {"question": "Name the three layers of the eyeball.", "answer": "Outer (sclera/cornea), middle (choroid/iris), and inner (retina)."},
            {"question": "What is the function of the iris and the pupil?", "answer": "The iris is the colored part that controls pupil size. The pupil is the opening that lets light in; it dilates in dim light and constricts in bright light."},
            {"question": "Differentiate between rods and cones.", "answer": "Rods: sensitive to dim light, no color, many in periphery. Cones: need bright light, detect color (red/green/blue), concentrated in the fovea for sharp vision."},
            {"question": "What is accommodation? How does the eye focus on a near object?", "answer": "Accommodation is the lens's ability to change thickness. For near objects, ciliary muscles contract, ligaments relax, and the lens becomes thick/convex to increase refraction."},
            {"question": "Name the three ear ossicles and their function.", "answer": "Malleus (hammer), incus (anvil), stapes (stirrup). They transmit and amplify vibrations from the eardrum to the oval window of the cochlea."},
            {"question": "How does the cochlea convert sound into nerve impulses?", "answer": "Vibrations from the stapes create waves in the cochlear fluid, which bend hair cells in the organ of Corti. This generates nerve impulses carried by the auditory nerve to the brain."},
            {"question": "What is the role of the semicircular canals?", "answer": "The semicircular canals detect rotational movement (dynamic balance) by sensing fluid movement that bends hair cells, helping maintain equilibrium."},
            {"question": "Name the five basic tastes and where taste buds are located.", "answer": "Sweet, sour, salty, bitter, umami. Taste buds are located on the papillae of the tongue (and some in the mouth/throat)."},
            {"question": "What is myopia? How is it corrected?", "answer": "Myopia (near-sightedness) is the inability to see distant objects clearly (image forms in front of the retina). It is corrected with a concave (diverging) lens."},
            {"question": "Give two ways to take care of your eyes.", "answer": "Read in adequate light at a distance of 30–40 cm; take regular breaks (20-20-20 rule); wear sunglasses for UV protection; eat vitamin A-rich foods; get regular check-ups."}
        ],
        "key_facts": [
            "The human eye can distinguish ~10 million colors.",
            "Rods contain rhodopsin (visual purple), which needs vitamin A; deficiency causes night blindness.",
            "The blind spot has no receptors; the brain 'fills in' the missing information.",
            "The eardrum vibrates at frequencies from 20 Hz to 20,000 Hz (human hearing range).",
            "The cochlea is ~35 mm long and spirals 2.5 times.",
            "Taste and smell together create 'flavor'; loss of smell greatly reduces taste perception.",
            "The cornea has no blood vessels; it gets oxygen directly from the air.",
            "Color blindness affects ~8% of males and ~0.5% of females (X-linked recessive)."
        ],
        "enriched_topics": [
            {
                "topic": "Vision — From Light to Perception",
                "sub_topic": "How the Eye and Brain Create Sight",
                "detailed_content": "Vision begins when light enters the eye and is focused by the cornea and lens onto the retina. Photoreceptors (rods and cones) contain light-sensitive pigments: rods have rhodopsin; cones have photopsins (red, green, blue). When light hits a pigment, it changes shape (bleaching), triggering a signal cascade that hyperpolarizes the cell and reduces neurotransmitter release. This signal passes to bipolar cells, then ganglion cells, whose axons form the optic nerve. The optic nerves partially cross at the optic chiasm, so each brain hemisphere receives input from both eyes (binocular vision → depth perception). Signals reach the lateral geniculate nucleus (thalamus) and then the visual cortex (occipital lobe), where they are processed into shapes, colors, motion, and objects. The brain flips the inverted retinal image to upright. Color vision follows the trichromatic theory (3 cone types) and opponent-process theory (red-green, blue-yellow, black-white channels). Defects: color blindness (missing cone type), cataract (cloudy lens), glaucoma (high intraocular pressure damages optic nerve).",
                "key_concepts": ["rhodopsin", "phototransduction", "bipolar cell", "ganglion cell", "optic chiasm", "visual cortex", "trichromatic", "binocular vision"],
                "formulas": [],
                "examples": ["Cone cells: S (blue, ~420 nm), M (green, ~530 nm), L (red, ~560 nm)", "The fovea has only cones → sharpest, color vision", "Glaucoma: increased aqueous humor pressure damages the optic nerve; can cause blindness"],
                "experiment": "Find your blind spot: draw a '+' and a '•' 15 cm apart on paper. Close your left eye, focus on '+', move the paper closer/farther until '•' disappears (it falls on the blind spot). Demonstrates the optic disc has no receptors."
            },
            {
                "topic": "Hearing and Balance — The Inner Ear",
                "sub_topic": "Mechanotransduction and Equilibrium",
                "detailed_content": "The ear is divided into outer, middle, and inner parts. The outer ear (pinna + canal) funnels sound to the eardrum. The middle ear's ossicles (malleus, incus, stapes) amplify vibrations ~22× and transmit them to the oval window. The inner ear's cochlea is a fluid-filled, spiral organ. Stapes vibrations create pressure waves in the cochlear fluid, causing the basilar membrane to vibrate at specific locations (high frequencies near the base, low near the apex — tonotopy). Hair cells on the organ of Corti bend, opening ion channels and generating nerve impulses (mechanotransduction). The auditory nerve carries these to the brainstem and auditory cortex. Balance: the vestibule (utricle + saccule) contains otoliths (calcium crystals) that shift with gravity/linear acceleration, bending hair cells (static balance). The semicircular canals detect rotational acceleration (dynamic balance). The cerebellum and brain integrate vestibular, visual, and proprioceptive input for equilibrium. Damage causes hearing loss (conductive = outer/middle; sensorineural = inner/nerve) or vertigo (e.g., Menière's disease, benign paroxysmal positional vertigo).",
                "key_concepts": ["ossicles", "oval window", "basilar membrane", "organ of Corti", "hair cells", "tonotopy", "otoliths", "vertigo"],
                "formulas": ["Ossicles amplify force ~22× (lever action + area difference)"],
                "examples": ["Cochlear implants bypass damaged hair cells, directly stimulating the auditory nerve", "Loud noise (>85 dB) damages hair cells, causing permanent sensorineural hearing loss", "BPPV: displaced otoliths in semicircular canals cause brief vertigo with head movement"],
                "experiment": "Test hearing range: use a tuning fork (256–4096 Hz) or online tone generator. Strike the fork, place near the ear; note the highest frequency you can hear. Cover one ear to test each side. (Demonstrates frequency detection and tonotopy.)"
            },
            {
                "topic": "Chemical Senses — Taste and Smell",
                "sub_topic": "How We Perceive Flavor and Odor",
                "detailed_content": "Taste (gustation) and smell (olfaction) are chemical senses that detect dissolved/airborne molecules. Taste buds (on tongue papillae, soft palate, throat) contain receptor cells for 5 tastes: sweet (G-protein coupled, sugars), umami (glutamate), bitter (toxins, G-protein), sour (H⁺ ions, acids), salty (Na⁺ ions, ion channels). Signals travel via cranial nerves VII, IX, X to the gustatory cortex. Smell: ~400 types of olfactory receptors in the nasal epithelium bind airborne odorants; each receptor type responds to specific molecules. Signals go via the olfactory nerve to the olfactory bulb, then to the limbic system (memory, emotion) and cortex. Smell is unique in bypassing the thalamus, directly linking to emotion/memory (why smells trigger memories). Flavor = taste + smell + texture + temperature; 80–90% of 'taste' is actually smell (hence food is bland when you have a cold). Disorders: ageusia (loss of taste), anosmia (loss of smell), phantosmia (smelling odors that aren't there). These senses decline with age and can be affected by infections (e.g., COVID-19 causes temporary anosmia).",
                "key_concepts": ["taste bud", "gustation", "olfaction", "G-protein", "odorant", "limbic system", "flavor", "anosmia"],
                "formulas": [],
                "examples": ["Holding your nose while eating makes food taste bland (loss of retronasal smell)", "Pregnant women often have heightened smell (protects from spoiled food)", "Smell memories are more vivid because olfactory pathways connect to the hippocampus and amygdala"],
                "experiment": "Taste test: have a partner hold their nose and sample small pieces of apple, potato, and onion (similar texture). Without smell, they taste similar; with nose released, differences emerge — demonstrating smell's role in flavor."
            }
        ]
    },
    {
        "id": 12,
        "title": "The Endocrine System",
        "definitions": {
            "Endocrine system": "The system of glands that secrete hormones directly into the blood to regulate growth, metabolism, reproduction, and homeostasis.",
            "Hormone": "A chemical messenger secreted by endocrine glands into the blood; acts on specific target organs at very low concentrations.",
            "Endocrine gland": "A ductless gland that secretes hormones directly into the bloodstream (e.g., pituitary, thyroid, adrenal).",
            "Exocrine gland": "A gland that secretes substances through ducts (e.g., sweat, salivary, digestive glands).",
            "Target organ": "The specific organ or tissue on which a hormone acts (has receptors for that hormone).",
            "Pituitary gland": "A pea-sized gland at the base of the brain; the 'master gland' that controls other endocrine glands.",
            "Hypothalamus": "A brain region that links the nervous and endocrine systems; controls the pituitary gland.",
            "Thyroid gland": "A butterfly-shaped gland in the neck that produces thyroxine (regulates metabolism).",
            "Parathyroid glands": "Four small glands on the thyroid that produce parathormone (regulates blood calcium).",
            "Adrenal glands": "A pair of glands on top of the kidneys; produce adrenaline, cortisol, and aldosterone.",
            "Adrenaline (epinephrine)": "A hormone released in stress ('fight or flight'); increases heart rate, blood pressure, and energy supply.",
            "Insulin": "A hormone from the pancreatic islets that lowers blood glucose by promoting cellular uptake.",
            "Glucagon": "A hormone from the pancreas that raises blood glucose by stimulating glycogen breakdown.",
            "Pancreas (islets of Langerhans)": "A mixed gland; endocrine part (islets) secretes insulin and glucagon; exocrine part secretes digestive enzymes.",
            "Thymus": "A gland in the chest that produces thymosin, important for immune system development (T-cells).",
            "Pineal gland": "A small gland in the brain that secretes melatonin, regulating sleep-wake cycles (circadian rhythm).",
            "Ovaries": "Female gonads that produce estrogen and progesterone (reproductive development, menstrual cycle).",
            "Testes": "Male gonads that produce testosterone (sperm production, male secondary sexual characteristics).",
            "Thyroxine (T4)": "A thyroid hormone containing iodine; regulates basal metabolic rate, growth, and development.",
            "Parathormone (PTH)": "A parathyroid hormone that raises blood calcium by releasing it from bones and increasing absorption.",
            "Cortisol": "An adrenal cortex hormone that raises blood glucose, reduces inflammation, and helps respond to stress.",
            "Aldosterone": "An adrenal hormone that regulates sodium and potassium balance and blood pressure.",
            "Melatonin": "A pineal hormone that regulates the sleep-wake cycle; levels rise at night.",
            "Estrogen": "A female sex hormone (from ovaries) that develops female characteristics and regulates the menstrual cycle.",
            "Progesterone": "A female sex hormone that prepares and maintains the uterus for pregnancy.",
            "Testosterone": "A male sex hormone (from testes) that develops male characteristics and stimulates sperm production.",
            "Diabetes mellitus": "A disease of insulin deficiency or resistance, causing high blood glucose; types: Type 1 (autoimmune) and Type 2 (lifestyle/genetic).",
            "Goiter": "Enlargement of the thyroid gland, often due to iodine deficiency (causes low thyroxine).",
            "Dwarfism": "Stunted growth due to insufficient growth hormone (GH) in childhood.",
            "Gigantism": "Excessive growth due to too much GH in childhood; acromegaly if in adulthood.",
            "Negative feedback": "A regulatory mechanism where a hormone's effect inhibits its own further secretion, maintaining homeostasis."
        },
        "key_concepts": {
            "hormone_vs_nerve": "Nervous control is fast, short-lived, and electrical/chemical (neurotransmitters). Endocrine control is slower, longer-lasting, and chemical (hormones in blood). Both coordinate body functions.",
            "pituitary_master_gland": "The pituitary (hypophysis) has two lobes: anterior (GH, TSH, ACTH, FSH, LH, prolactin) and posterior (ADH, oxytocin). It is controlled by the hypothalamus. TSH → thyroid; ACTH → adrenal; FSH/LH → gonads.",
            "growth_hormone": "GH (somatotropin) from the anterior pituitary stimulates growth of bones and muscles. Deficiency in childhood → dwarfism; excess → gigantism (childhood) or acromegaly (adults).",
            "thyroid_metabolism": "Thyroxine (T4, needs iodine) regulates basal metabolic rate, growth, and development. Deficiency → hypothyroidism (slow metabolism, weight gain, goiter; cretinism in children). Excess → hyperthyroidism (weight loss, rapid heart rate, exophthalmic goiter/Graves' disease).",
            "blood_sugar_regulation": "Insulin (from β-cells) lowers blood glucose by promoting uptake into cells and glycogen storage. Glucagon (from α-cells) raises it by breaking down glycogen. This negative feedback maintains ~70–110 mg/dL. Diabetes = insulin deficiency/resistance → hyperglycemia.",
            "adrenaline_emergency": "Adrenaline (from adrenal medulla) is the 'emergency hormone': increases heart rate, blood pressure, breathing, and glucose release; diverts blood to muscles and brain. Prepares the body for 'fight or flight' in stress/danger.",
            "calcium_regulation": "Parathormone (PTH, from parathyroid) raises blood calcium (bone resorption, kidney reabsorption, gut absorption). Calcitonin (from thyroid) lowers it. Together they maintain calcium for bones, nerves, and muscles.",
            "sex_hormones": "Testosterone (testes) drives male development (sperm, muscles, voice, facial hair). Estrogen/progesterone (ovaries) drive female development (breasts, menstrual cycle, pregnancy). Controlled by FSH and LH from the pituitary.",
            "negative_feedback": "Most hormones are regulated by negative feedback: high hormone level inhibits further secretion. Example: high thyroxine inhibits TSH release; high blood glucose triggers insulin, which lowers glucose, reducing insulin secretion. This maintains stable internal conditions (homeostasis).",
            "diabetes_types": "Type 1: autoimmune destruction of β-cells, no insulin (children/young adults); needs insulin injections. Type 2: insulin resistance (obesity, age, genetics); managed by diet, exercise, oral drugs, sometimes insulin. Complications: nerve damage, kidney failure, blindness, cardiovascular disease.",
            "iodine_importance": "Iodine is essential for thyroxine synthesis. Deficiency → low thyroxine → pituitary releases more TSH → thyroid enlarges (goiter). Adding iodine to salt (iodized salt) prevents this public health problem.",
            "stress_response": "Short-term stress: adrenaline (immediate). Long-term stress: cortisol (sustained glucose, immune suppression). Chronic stress can lead to hypertension, weakened immunity, and metabolic disorders."
        },
        "notable_figures": [
            "Charles-Édouard Brown-Séquard (1817–1894) — pioneer of endocrinology; studied gland extracts",
            "Joseph von Mering & Oskar Minkowski (1889) — discovered diabetes by removing the pancreas in dogs",
            "Frederick Banting & Charles Best (1921) — isolated insulin; Nobel Prize 1923",
            "Harold Edgren & others — characterized pituitary hormones",
            "Roger Guillemin & Andrew Schally (1977) — identified hypothalamic hormones; Nobel Prize",
            "Philip Hench (1896–1965) — discovered cortisol's anti-inflammatory effect; Nobel Prize 1950"
        ],
        "important_events": [
            "1849 — Berthold demonstrated testicular hormones by castration/transplantation in roosters",
            "1889 — Mering and Minkowski linked the pancreas to diabetes",
            "1921 — Banting and Best isolated insulin, transforming diabetes treatment",
            "1930s — Cortisol and other adrenal hormones were isolated",
            "1950s–60s — Hypothalamic releasing hormones were identified (Guillemin, Schally)"
        ],
        "worked_examples": [
            {"topic": "Insulin and Glucagon", "question": "How do insulin and glucagon maintain blood sugar levels?", "answer": "When blood glucose rises (after a meal), the pancreas releases insulin, which promotes glucose uptake by cells and storage as glycogen, lowering blood sugar. When blood glucose falls (fasting), glucagon is released, breaking down glycogen to glucose, raising blood sugar. This negative feedback keeps glucose stable."},
            {"topic": "Adrenaline", "question": "Why does your heart beat faster when you are frightened?", "answer": "Fear/stress triggers the adrenal medulla to release adrenaline. It increases heart rate and force, dilates airways, and releases glucose — preparing the body for 'fight or flight' to deal with the emergency."},
            {"topic": "Thyroxine and Iodine", "question": "Why is iodized salt recommended?", "answer": "Iodine is needed to make thyroxine. Deficiency causes low thyroxine, so the pituitary releases more TSH, enlarging the thyroid (goiter). Iodized salt provides dietary iodine, preventing goiter and hypothyroidism."},
            {"topic": "Pituitary Control", "question": "Why is the pituitary called the 'master gland'?", "answer": "The pituitary secretes hormones (TSH, ACTH, FSH, LH, GH) that control other endocrine glands (thyroid, adrenal, gonads) and growth. It is itself regulated by the hypothalamus, forming a control hierarchy."},
            {"topic": "Diabetes", "question": "What is diabetes mellitus and what causes it?", "answer": "Diabetes is chronic high blood glucose due to insulin deficiency (Type 1, autoimmune) or insulin resistance (Type 2, lifestyle/genetic). Symptoms: excessive thirst, urination, hunger. Managed by diet, exercise, and insulin/oral drugs."}
        ],
        "exercises": [
            {"question": "What is a hormone? How does it differ from a nerve impulse?", "answer": "A hormone is a chemical messenger secreted by endocrine glands into the blood, acting slowly over a long period. A nerve impulse is an electrical/chemical signal that acts rapidly and briefly."},
            {"question": "Name the 'master gland' and explain why it is called so.", "answer": "The pituitary gland. It is called the master gland because it secretes hormones (TSH, ACTH, FSH, LH, GH) that control other endocrine glands and growth."},
            {"question": "What is the function of insulin? What happens if it is deficient?", "answer": "Insulin lowers blood glucose by promoting cellular uptake and glycogen storage. Deficiency causes diabetes mellitus (high blood sugar, excessive urination, thirst)."},
            {"question": "Describe the 'fight or flight' response. Which hormone is involved?", "answer": "In stress/danger, adrenaline (from the adrenal medulla) increases heart rate, blood pressure, breathing, and glucose release, diverting blood to muscles and brain. This prepares the body to fight or flee."},
            {"question": "What is the role of thyroxine? What mineral is needed to make it?", "answer": "Thyroxine regulates basal metabolic rate, growth, and development. Iodine is needed for its synthesis; deficiency causes goiter and hypothyroidism."},
            {"question": "Name the hormones produced by the pancreas and their functions.", "answer": "Insulin (lowers blood glucose) and glucagon (raises blood glucose). They maintain blood sugar balance."},
            {"question": "What is negative feedback? Give an example.", "answer": "Negative feedback is when a hormone's effect inhibits its own secretion, maintaining homeostasis. Example: high blood glucose → insulin → glucose falls → insulin secretion decreases."},
            {"question": "Differentiate between Type 1 and Type 2 diabetes.", "answer": "Type 1: autoimmune destruction of β-cells, no insulin, usually in youth, needs insulin injections. Type 2: insulin resistance, associated with obesity/age, managed by diet, exercise, and oral drugs."},
            {"question": "What is a goiter? What causes it?", "answer": "A goiter is enlargement of the thyroid gland, usually caused by iodine deficiency. Low thyroxine leads to increased TSH, which stimulates thyroid growth."},
            {"question": "List two ways to maintain a healthy endocrine system.", "answer": "Eat a balanced diet with adequate iodine; exercise regularly and manage stress. (Also: maintain healthy weight, avoid smoking, get regular check-ups for blood sugar/thyroid.)"}
        ],
        "key_facts": [
            "The pituitary gland is about the size of a pea (~0.5 g).",
            "Insulin was first isolated in 1921 by Banting and Best, saving millions of diabetics' lives.",
            "The thyroid is the largest pure endocrine gland (~20–30 g).",
            "Adrenaline can act within seconds; its effects last minutes.",
            "The pancreas is a mixed gland (endocrine + exocrine).",
            "Iodine deficiency is the world's most preventable cause of intellectual disability (cretinism).",
            "Melatonin production decreases with age, contributing to sleep problems in the elderly.",
            "The endocrine and nervous systems work together (neuroendocrine system) to maintain homeostasis."
        ],
        "enriched_topics": [
            {
                "topic": "The Hypothalamic-Pituitary Axis",
                "sub_topic": "The Body's Endocrine Control Center",
                "detailed_content": "The hypothalamus (in the brain) is the link between the nervous and endocrine systems. It produces releasing and inhibiting hormones (e.g., TRH, CRH, GnRH, somatostatin) that travel via a portal blood system to the anterior pituitary, stimulating or inhibiting its hormone release. The anterior pituitary then secretes tropic hormones (TSH, ACTH, FSH, LH, GH, prolactin) that act on target glands (thyroid, adrenal, gonads). The posterior pituitary stores and releases ADH and oxytocin, made in the hypothalamus. This hierarchical control (hypothalamus → pituitary → target gland) amplifies signals and integrates multiple inputs. Each level is regulated by negative feedback: high thyroxine inhibits TRH and TSH; high cortisol inhibits CRH and ACTH. This axis coordinates growth, metabolism, stress response, and reproduction. Disruption (e.g., pituitary tumor) can cause hormonal imbalances affecting the whole body.",
                "key_concepts": ["hypothalamus", "releasing hormone", "portal system", "tropic hormone", "TSH", "ACTH", "negative feedback", "hierarchy"],
                "formulas": [],
                "examples": ["TRH → TSH → thyroxine (thyroid axis)", "CRH → ACTH → cortisol (stress axis)", "A pituitary tumor secreting excess GH causes acromegaly in adults"],
                "experiment": "Measure salivary cortisol at different times of day (morning high, evening low) to observe the circadian rhythm of the HPA (hypothalamic-pituitary-adrenal) axis. Stress increases cortisol; relaxation decreases it."
            },
            {
                "topic": "Blood Glucose Homeostasis and Diabetes",
                "sub_topic": "Managing the Body's Fuel",
                "detailed_content": "Blood glucose must stay within a narrow range (70–110 mg/dL fasting) for proper brain and cell function. After a meal, glucose rises; β-cells in the pancreatic islets secrete insulin, which binds to cell receptors, triggering glucose uptake (via GLUT4 transporters) and storage as glycogen (liver, muscle) and fat. This lowers blood glucose. During fasting/exercise, glucose falls; α-cells secrete glucagon, which stimulates glycogenolysis (glycogen → glucose) and gluconeogenesis (new glucose) in the liver, raising blood glucose. Adrenaline and cortisol also raise glucose in stress. In diabetes, this system fails: Type 1 (autoimmune β-cell destruction, no insulin) or Type 2 (insulin resistance + relative deficiency). Chronic hyperglycemia damages blood vessels (micro- and macrovascular), causing neuropathy, nephropathy, retinopathy, and heart disease. Management: Type 1 needs insulin; Type 2 needs lifestyle changes, oral hypoglycemics (e.g., metformin), sometimes insulin. Monitoring (HbA1c, glucose meters) and diet control are essential. Newer treatments: GLP-1 agonists, SGLT2 inhibitors, continuous glucose monitors, and insulin pumps.",
                "key_concepts": ["insulin", "glucagon", "glycogen", "GLUT4", "hyperglycemia", "HbA1c", "complications", "metformin"],
                "formulas": ["Normal fasting glucose: 70–110 mg/dL; diabetes: ≥126 mg/dL fasting"],
                "examples": ["HbA1c reflects average blood glucose over 2–3 months (target <7% for diabetics)", "Metformin reduces liver glucose production and improves insulin sensitivity", "Diabetic retinopathy: high glucose damages retinal blood vessels, causing blindness"],
                "experiment": "Test urine for glucose with Benedict's solution (blue → green/yellow/red with reducing sugar). A diabetic's urine may contain glucose (glycosuria) when blood sugar exceeds the renal threshold (~180 mg/dL)."
            },
            {
                "topic": "Stress and the Endocrine Response",
                "sub_topic": "From Acute Alert to Chronic Harm",
                "detailed_content": "Stress triggers a two-phase endocrine response. Acute (immediate): the sympathetic nervous system stimulates the adrenal medulla to release adrenaline and noradrenaline. Effects within seconds: increased heart rate, blood pressure, breathing, glucose release, dilated pupils, diverted blood to muscles — the 'fight or flight' response. Chronic (sustained): the hypothalamic-pituitary-adrenal (HPA) axis activates. The hypothalamus releases CRH → pituitary releases ACTH → adrenal cortex releases cortisol. Cortisol raises blood glucose (for energy), suppresses non-essential functions (digestion, immunity, reproduction), and helps the body cope. Short-term, this is adaptive. Long-term (chronic stress), high cortisol causes harm: hypertension, weakened immunity, weight gain (abdominal fat), insulin resistance, anxiety/depression, memory impairment (hippocampus damage), and digestive problems. Management: exercise, meditation, adequate sleep, social support, and time management reduce cortisol. Understanding this axis explains why chronic stress contributes to many modern diseases (cardiovascular, metabolic, mental health).",
                "key_concepts": ["adrenaline", "cortisol", "HPA axis", "fight or flight", "chronic stress", "immunosuppression", "allostatic load"],
                "formulas": [],
                "examples": ["Chronic stress elevates cortisol, increasing abdominal fat and diabetes risk", "Meditation and exercise lower cortisol and improve health", "Burnout is a state of chronic physical and emotional exhaustion from prolonged stress"],
                "experiment": "Measure heart rate and blood pressure before and after a stressor (e.g., mental arithmetic under time pressure). Both rise (adrenaline response). After relaxation (deep breathing), they return to baseline — demonstrating the acute stress response and recovery."
            }
        ]
    },
    {
        "id": 13,
        "title": "The Reproductive System",
        "definitions": {
            "Reproduction": "The biological process by which organisms produce offspring of the same species, ensuring continuity of life.",
            "Sexual reproduction": "Reproduction involving the fusion of male and female gametes (fertilization), producing genetically diverse offspring.",
            "Asexual reproduction": "Reproduction without gamete fusion (e.g., budding, fission); produces genetically identical offspring.",
            "Gamete": "A haploid sex cell (sperm or ovum) that fuses during fertilization.",
            "Sperm (spermatozoon)": "The male gamete; small, motile, with a head (nucleus + acrosome), midpiece (mitochondria), and tail (flagellum).",
            "Ovum (egg/ova)": "The female gamete; large, non-motile, containing nutrients (yolk) for the developing embryo.",
            "Testis (testes)": "The male gonad that produces sperm and testosterone; located in the scrotum.",
            "Ovary (ovaries)": "The female gonad that produces ova and sex hormones (estrogen, progesterone).",
            "Seminiferous tubules": "Coiled tubes in the testes where sperm are produced (spermatogenesis).",
            "Scrotum": "The external sac that holds the testes, maintaining a temperature ~2–3°C below body temperature for sperm production.",
            "Vas deferens (sperm duct)": "A tube that carries sperm from the epididymis to the urethra.",
            "Epididymis": "A coiled tube where sperm mature and are stored.",
            "Prostate gland": "A male accessory gland that secretes an alkaline fluid nourishing and protecting sperm.",
            "Seminal vesicle": "A gland that secretes a sugary fluid providing energy for sperm.",
            "Bulbourethral gland (Cowper's gland)": "A gland that secretes a lubricating fluid into the urethra.",
            "Seminal fluid (semen)": "The mixture of sperm and glandular fluids; provides medium, nutrients, and protection for sperm.",
            "Urethra (male)": "A tube that carries both urine and semen out of the body (not simultaneously).",
            "Oviduct (Fallopian tube/uterine tube)": "A tube that carries the ovum from the ovary to the uterus; site of fertilization.",
            "Fimbriae": "Finger-like projections at the end of the oviduct that sweep the ovum into the tube.",
            "Uterus (womb)": "A muscular organ where the embryo implants and develops; has a thick, vascular lining (endometrium).",
            "Cervix": "The narrow lower part of the uterus that opens into the vagina.",
            "Vagina": "A muscular canal that receives the penis during intercourse and serves as the birth canal.",
            "Menstrual cycle": "A ~28-day cycle of hormonal changes preparing the uterus for pregnancy; includes menstruation, proliferation, and secretion phases.",
            "Menstruation": "The shedding of the uterine lining (endometrium) with blood, if fertilization does not occur (~3–5 days).",
            "Ovulation": "The release of a mature ovum from the ovary, typically on day 14 of the menstrual cycle.",
            "Fertilization (fecundation)": "The fusion of a sperm and an ovum to form a diploid zygote; usually occurs in the oviduct.",
            "Zygote": "The diploid cell formed by fertilization; the first cell of a new individual.",
            "Implantation": "The embedding of the blastocyst into the uterine endometrium (~6–7 days after fertilization).",
            "Embryo": "The developing organism from implantation to ~8 weeks; after 8 weeks, it is called a fetus.",
            "Fetus": "The developing human from 8 weeks to birth; organs are formed and grow.",
            "Placenta": "A disc-shaped organ connecting the mother and fetus; exchanges nutrients, gases, and wastes; produces hormones (hCG, progesterone, estrogen).",
            "Umbilical cord": "A cord containing blood vessels that connects the fetus to the placenta.",
            "Gestation period": "The period of pregnancy (~280 days/40 weeks in humans) from conception to birth.",
            "Parturition": "The process of giving birth (delivery).",
            "Lactation": "The production and secretion of milk by the mammary glands after birth; milk (colostrum first) provides nutrition and antibodies.",
            "Spermatogenesis": "The production of sperm in the testes (continuous from puberty).",
            "Oogenesis": "The production of ova in the ovaries (begins before birth, completes one per cycle after puberty).",
            "Contraception": "Methods to prevent pregnancy (e.g., condoms, pills, IUD, sterilization).",
            "STD (Sexually Transmitted Disease)": "Infections spread through sexual contact (e.g., HIV/AIDS, gonorrhea, syphilis, herpes).",
            "AIDS": "Acquired Immunodeficiency Syndrome, caused by HIV; destroys the immune system, transmitted via sex, blood, and mother-to-child."
        },
        "key_concepts": {
            "male_reproductive_tract": "Testes (sperm + testosterone) → epididymis (maturation/storage) → vas deferens → joins urethra. Accessory glands (seminal vesicles, prostate, Cowper's) add fluid → semen. Urethra carries semen/urine out. Scrotum keeps testes cool for sperm production.",
            "female_reproductive_tract": "Ovaries (ova + hormones) → oviducts (fertilization site) → uterus (implantation/development) → cervix → vagina (birth canal, intercourse). Fimbriae capture the ovum after ovulation.",
            "sperm_structure": "A sperm has a head (nucleus with DNA + acrosome with enzymes to penetrate the ovum), a midpiece (packed with mitochondria for energy), and a long tail (flagellum) for motility. ~200–300 million sperm are released per ejaculation; only one fertilizes the egg.",
            "ovum_structure": "The ovum is large, spherical, non-motile, surrounded by protective layers (zona pellucida, corona radiata). It contains nutrients (yolk) and cytoplasm for the early embryo. Released once per cycle (~400 in a lifetime).",
            "menstrual_cycle_phases": "Day 1–5: Menstruation (lining sheds). Day 6–13: Proliferative/follicular phase (FSH → follicle grows, estrogen thickens lining). Day 14: Ovulation (LH surge releases ovum). Day 15–28: Secretory/luteal phase (corpus luteum → progesterone maintains lining for implantation). If no pregnancy, corpus luteum degenerates, lining sheds.",
            "hormonal_control": "GnRH (hypothalamus) → FSH & LH (pituitary). FSH stimulates follicle growth (estrogen); LH triggers ovulation and corpus luteum (progesterone). Estrogen and progesterone provide negative feedback. hCG (from placenta) maintains pregnancy.",
            "fertilization_process": "Sperm penetrate the ovum's layers (acrosome enzymes), one sperm fuses with the ovum membrane → nuclei fuse → diploid zygote (46 chromosomes). The zygote divides (cleavage) into a blastocyst, which implants in the uterus. Sex is determined by the sperm (X → girl, Y → boy).",
            "pregnancy_development": "Zygote → morula → blastocyst (implants ~day 6–7) → embryo (weeks 3–8, organs form) → fetus (week 9–birth, growth). Placenta forms, providing nutrients, O₂, and waste removal; produces hormones. Amniotic sac cushions the fetus. Gestation ~40 weeks.",
            "placenta_functions": "The placenta exchanges O₂, nutrients, and wastes between mother and fetus (without mixing blood). It produces hCG (early pregnancy test), progesterone, and estrogen to maintain pregnancy. It also provides some immune protection (but not all; some pathogens/drugs cross).",
            "birth_lactation": "Parturition: hormonal signals (oxytocin, prostaglandins) trigger uterine contractions and cervical dilation, expelling the baby, then the placenta. Lactation: prolactin stimulates milk production; oxytocin triggers milk ejection (let-down). Colostrum (first milk) is rich in antibodies (IgA), protecting the newborn.",
            "contraception_methods": "Barrier (condoms, diaphragm — also protect against STDs), hormonal (pills, patches — prevent ovulation), IUD (copper/hormonal — prevent implantation), natural (rhythm, lactational), and surgical (vasectomy, tubectomy — sterilization). Choice depends on effectiveness, reversibility, and STD protection.",
            "stds_prevention": "STDs include HIV/AIDS, gonorrhea, syphilis, chlamydia, herpes, HPV. Prevention: abstinence, monogamy, condoms, screening, vaccination (HPV, hepatitis B). HIV destroys CD4 T-cells, leading to AIDS; transmitted via unprotected sex, shared needles, blood transfusion, mother-to-child. Antiretroviral therapy (ART) controls but does not cure HIV.",
            "reproductive_health": "Good reproductive health requires education, access to healthcare, family planning, and prevention of STDs. Teenage pregnancy, unsafe abortion, and female genital mutilation are global health concerns. Reproductive rights and education empower individuals to make informed choices."
        },
        "notable_figures": [
            "Anton van Leeuwenhoek (1632–1723) — first to observe human sperm (1677)",
            "Karl Ernst von Baer (1792–1876) — discovered the mammalian ovum (1827)",
            "Ernst Haeckel (1834–1919) — studied embryonic development",
            "Robert Edwards (1925–2013) — developed IVF; Nobel Prize 2010 (first 'test-tube baby', Louise Brown, 1978)",
            "Gregor Mendel (1822–1884) — laws of inheritance (heredity in reproduction)",
            "James Watson & Francis Crick — DNA structure (genetic basis of reproduction)"
        ],
        "important_events": [
            "1677 — Leeuwenhoek first observed human sperm",
            "1827 — von Baer discovered the mammalian egg",
            "1953 — Watson and Crick described DNA, explaining genetic inheritance",
            "1978 — First IVF baby (Louise Brown) born in the UK",
            "1983 — HIV identified as the cause of AIDS"
        ],
        "worked_examples": [
            {"topic": "Fertilization Site", "question": "Where does fertilization occur in the human female?", "answer": "Fertilization occurs in the oviduct (Fallopian tube), usually in the ampulla region, within 24 hours of ovulation. The zygote then travels to the uterus for implantation."},
            {"topic": "Menstrual Cycle", "question": "What happens on day 14 of the menstrual cycle?", "answer": "Ovulation occurs — a surge in LH causes the mature follicle to rupture and release the ovum. The ovum is swept into the oviduct by fimbriae, where it can be fertilized."},
            {"topic": "Placenta", "question": "What is the function of the placenta during pregnancy?", "answer": "The placenta exchanges oxygen, nutrients, and wastes between mother and fetus (without mixing blood), produces hormones (hCG, progesterone, estrogen) to maintain pregnancy, and provides some immune protection."},
            {"topic": "Sex Determination", "question": "How is the sex of a baby determined?", "answer": "The mother's egg always carries an X chromosome. The father's sperm carries either X or Y. An X-sperm + egg → XX (girl); a Y-sperm + egg → XY (boy). Thus, the father's sperm determines the sex."},
            {"topic": "Contraception", "question": "Name two barrier methods of contraception and one advantage.", "answer": "Condoms and diaphragm. Advantage: they prevent pregnancy AND protect against sexually transmitted diseases (STDs), unlike hormonal methods."}
        ],
        "exercises": [
            {"question": "Name the male and female gonads and their functions.", "answer": "Male: testes (produce sperm and testosterone). Female: ovaries (produce ova and estrogen/progesterone)."},
            {"question": "What is the difference between spermatogenesis and oogenesis?", "answer": "Spermatogenesis: continuous production of millions of small, motile sperm from puberty. Oogenesis: production of one large, non-motile ovum per cycle, starting before birth and completing after puberty."},
            {"question": "Describe the path of sperm from production to ejaculation.", "answer": "Testes (seminiferous tubules) → epididymis (maturation) → vas deferens → joins urethra (mixing with glandular fluids) → urethra → outside."},
            {"question": "What is ovulation? When does it occur?", "answer": "Ovulation is the release of a mature ovum from the ovary. It occurs around day 14 of a 28-day menstrual cycle, triggered by an LH surge."},
            {"question": "Where does fertilization take place? What is the result?", "answer": "Fertilization occurs in the oviduct (Fallopian tube). A sperm fuses with an ovum to form a diploid zygote (46 chromosomes), the first cell of a new individual."},
            {"question": "What is implantation? When does it occur?", "answer": "Implantation is the embedding of the blastocyst into the uterine endometrium. It occurs about 6–7 days after fertilization."},
            {"question": "Name the hormones that maintain the menstrual cycle.", "answer": "GnRH (hypothalamus), FSH and LH (pituitary), estrogen and progesterone (ovary/corpus luteum). hCG maintains pregnancy."},
            {"question": "What is the gestation period in humans? What happens during this time?", "answer": "~280 days (40 weeks). The zygote develops into an embryo (organs form) and then a fetus (growth); the placenta provides nutrients and oxygen; birth (parturition) occurs at the end."},
            {"question": "Why is colostrum important for a newborn?", "answer": "Colostrum (first milk) is rich in antibodies (IgA) and nutrients, providing passive immunity and protection against infections in the first days of life."},
            {"question": "List two methods of contraception and one STD.", "answer": "Contraception: condoms, oral pills, IUD, vasectomy/tubectomy. STD: HIV/AIDS, gonorrhea, syphilis, herpes. (Condoms protect against both pregnancy and STDs.)"}
        ],
        "key_facts": [
            "A male produces ~100–300 million sperm per ejaculation; a female releases one ovum per cycle (~400 in a lifetime).",
            "Sperm can survive in the female tract for up to 5 days; an ovum is viable for ~24 hours.",
            "The human gestation period is ~40 weeks (280 days) from the last menstrual period.",
            "The placenta is the largest temporary organ formed during pregnancy.",
            "Identical (monozygotic) twins come from one zygote; fraternal (dizygotic) twins from two ova.",
            "The first 'test-tube baby' (IVF), Louise Brown, was born in 1978.",
            "HIV attacks CD4 T-lymphocytes, progressively destroying the immune system.",
            "Breastfeeding for the first 6 months is recommended by the WHO for optimal infant health."
        ],
        "enriched_topics": [
            {
                "topic": "The Menstrual Cycle — Hormonal Regulation",
                "sub_topic": "A Monthly Preparation for Pregnancy",
                "detailed_content": "The menstrual cycle (~28 days) is regulated by a complex interplay of hormones. Hypothalamus releases GnRH in pulses → anterior pituitary secretes FSH and LH. Follicular phase (Day 1–13): FSH stimulates several follicles to grow; the dominant follicle produces estrogen, which thickens the endometrium (proliferative phase) and exerts negative feedback on FSH (only one follicle matures). Mid-cycle (Day 14): A surge in LH (triggered by high estrogen positive feedback) causes ovulation. Luteal phase (Day 15–28): The ruptured follicle becomes the corpus luteum, secreting progesterone (and estrogen) to maintain a secretory endometrium rich in glands and blood vessels, ready for implantation. If fertilization occurs, the embryo produces hCG, which rescues the corpus luteum (continued progesterone). If not, the corpus luteum degenerates (~Day 26), progesterone falls, the endometrium sheds (menstruation, Day 1), and a new cycle begins. This cycle is modulated by stress, nutrition, and health; disruptions cause irregular periods or infertility.",
                "key_concepts": ["GnRH", "FSH", "LH", "estrogen", "progesterone", "follicle", "corpus luteum", "hCG", "endometrium"],
                "formulas": [],
                "examples": ["The LH surge can be detected in urine (ovulation predictor kits)", "Combined oral contraceptives suppress ovulation by negative feedback on FSH/LH", "Low progesterone can cause miscarriage (inability to maintain the endometrium)"],
                "experiment": "Track basal body temperature (BBT) daily: it dips slightly before ovulation and rises ~0.3–0.5°C after (due to progesterone). Charting BBT over a cycle reveals the ovulation day and luteal phase length."
            },
            {
                "topic": "Embryonic Development — From Zygote to Baby",
                "sub_topic": "The Miracle of Human Development",
                "detailed_content": "After fertilization, the zygote undergoes rapid mitotic divisions (cleavage) as it travels down the oviduct: 2-cell → 4-cell → 8-cell → morula (solid ball, ~16 cells, Day 3) → blastocyst (hollow ball with inner cell mass + trophoblast, Day 5). The blastocyst implants in the endometrium (Day 6–7); the trophoblast forms the placenta, the inner cell mass forms the embryo. Gastrulation (Week 3) forms three germ layers: ectoderm (skin, nervous system), mesoderm (muscles, bones, blood, kidneys), endoderm (gut, lungs, liver). Organogenesis (Weeks 4–8) forms all major organs (heart beats by Week 4). By Week 8, it is called a fetus; Weeks 9–38 are growth and maturation. The amniotic sac (fluid-filled) cushions; the yolk sac (early blood cells) regresses; the allantois contributes to the umbilical cord. Teratogens (alcohol, drugs, radiation, infections like rubella) can cause birth defects, especially in the first trimester (organ formation). Fetal monitoring (ultrasound, amniocentesis) detects abnormalities. Development is guided by genes (Hox genes pattern the body) and environmental signals.",
                "key_concepts": ["cleavage", "blastocyst", "implantation", "germ layers", "gastrulation", "organogenesis", "teratogen", "amniotic sac"],
                "formulas": [],
                "examples": ["The heart begins beating at ~22 days (Week 4)", "Folic acid before/during early pregnancy prevents neural tube defects (spina bifida)", "Alcohol in pregnancy can cause Fetal Alcohol Syndrome (growth, facial, brain defects)"],
                "experiment": "Observe chick embryo development at 24, 48, 72 h (fertilized eggs incubated). Compare to human stages: similar early features (pharyngeal arches, tail) reflect common vertebrate ancestry (recapitulation)."
            },
            {
                "topic": "Reproductive Health and Family Planning",
                "sub_topic": "Modern Challenges and Choices",
                "detailed_content": "Reproductive health encompasses physical, emotional, and social well-being in reproduction. Key issues: unintended pregnancies, unsafe abortions (a leading cause of maternal death), maternal mortality, infertility, and STDs including HIV. Family planning (contraception) empowers individuals to decide if, when, and how many children to have, improving maternal/child health and economic stability. Methods: natural (rhythm, withdrawal — low efficacy), barrier (condoms, diaphragm — also STD protection), hormonal (pills, injectables, implants, patches — high efficacy), IUD (copper or hormonal — long-acting, reversible), and permanent (vasectomy, tubectomy). Emergency contraception (morning-after pill) works within 72–120 h. Assisted reproductive technologies (ART) like IVF, ICSI, and surrogacy help infertile couples. Global challenges: 214 million women want to avoid pregnancy but lack contraception; ~800 women die daily from preventable pregnancy causes (WHO). Education, access to services, and gender equality are crucial. Newer developments: male contraceptives (under research), long-acting reversible contraceptives (LARCs), and pre-exposure prophylaxis (PrEP) for HIV prevention.",
                "key_concepts": ["family planning", "contraception", "IUD", "IVF", "maternal health", "STD prevention", "reproductive rights", "LARCs"],
                "formulas": [],
                "examples": ["IUDs can prevent pregnancy for 3–10 years (depending on type)", "Condoms are the only method that also protects against STDs", "Maternal mortality is highest in low-income countries with limited healthcare access"],
                "experiment": "Compare contraceptive efficacy: calculate the 'typical use' failure rates (condoms ~13%, pills ~7%, IUD <1%, sterilization <1%). Discuss why efficacy varies (user dependence) and the importance of counseling for informed choice."
            }
        ]
    },
    {
        "id": 14,
        "title": "Human Evolution",
        "definitions": {
            "Evolution": "The gradual change in the characteristics of living organisms over successive generations, leading to the diversity of life.",
            "Human evolution": "The evolutionary process that led to the emergence of modern humans (Homo sapiens) from earlier primate ancestors.",
            "Primate": "An order of mammals including lemurs, monkeys, apes, and humans; characterized by large brains, forward-facing eyes, and grasping hands.",
            "Hominid (hominin)": "A member of the human lineage after the split from the chimpanzee lineage; includes extinct human species and modern humans.",
            "Common ancestor": "An ancestral species from which two or more descendant species evolved; humans and chimpanzees share a common ancestor (~6–7 million years ago).",
            "Fossil": "The preserved remains or traces of ancient organisms, found in sedimentary rock; evidence of past life and evolution.",
            "Australopithecus": "An early hominin genus (~4–2 million years ago) that walked upright but had a small brain (e.g., 'Lucy', A. afarensis).",
            "Homo habilis": "An early human species (~2.4–1.4 million years ago) that made simple stone tools ('handy man'); brain ~600–700 cc.",
            "Homo erectus": "A human species (~1.9 million–110,000 years ago) that walked fully upright, used fire, and migrated out of Africa; brain ~900 cc.",
            "Homo neanderthalensis (Neanderthal)": "A close relative of modern humans (~400,000–40,000 years ago) in Europe/Asia; robust, large brain (~1400 cc), buried dead, used tools.",
            "Homo sapiens": "Modern humans (~300,000 years ago to present); large brain (~1350 cc), chin, high forehead, complex language and culture.",
            "Homo sapiens sapiens": "The subspecies of modern humans (anatomically and behaviorally modern, ~200,000 years ago).",
            "Natural selection": "The process by which organisms with favorable variations survive and reproduce more, passing those traits to offspring (Darwin's mechanism of evolution).",
            "Adaptation": "A heritable trait that improves an organism's survival and reproduction in its environment.",
            "Speciation": "The formation of new and distinct species through evolution, often due to geographic or reproductive isolation.",
            "Vestigial structures": "Body parts that have lost their original function through evolution (e.g., appendix, wisdom teeth, tailbone in humans).",
            "Homologous organs": "Organs with similar structure/origin but different functions (e.g., human arm, whale flipper, bat wing), indicating common ancestry.",
            "Analogous organs": "Organs with different structure/origin but similar function (e.g., bird wing, insect wing), due to convergent evolution.",
            "Molecular clock": "A technique using DNA/protein mutation rates to estimate the time since two species diverged.",
            "Out of Africa theory": "The hypothesis that modern humans evolved in Africa and migrated to populate the rest of the world, replacing other hominins.",
            "Multiregional hypothesis": "The alternative hypothesis that modern humans evolved simultaneously in different regions from local Homo erectus populations.",
            "Bipedalism": "Walking on two legs; a key adaptation in human evolution, freeing the hands for tool use.",
            "Encephalization": "The increase in brain size relative to body size over human evolution.",
            "Stone Age": "The prehistoric period when stone tools were used (Paleolithic, Mesolithic, Neolithic); coincides with human evolution.",
            "Paleoanthropology": "The study of ancient humans through fossils and artifacts.",
            "DNA evidence": "Genetic data (mitochondrial DNA, Y-chromosome, nuclear DNA) used to trace human ancestry and migration.",
            "Mitochondrial Eve": "The most recent common maternal ancestor of all living humans, living in Africa ~150,000–200,000 years ago (based on mtDNA).",
            "Y-chromosomal Adam": "The most recent common paternal ancestor of all living men (based on Y-chromosome DNA).",
            "Archaic humans": "Human species between Homo erectus and modern humans (e.g., Neanderthals, Denisovans).",
            "Denisovans": "An archaic human group known from DNA and a few fossils in Asia; interbred with modern humans and Neanderthals."
        },
        "key_concepts": {
            "evolution_evidence": "Evidence for evolution: fossils (transitional forms), comparative anatomy (homologous organs), embryology (similar early stages), molecular biology (DNA/protein similarities), and biogeography (distribution of species).",
            "human_chimp_split": "Humans and chimpanzees share ~98.8% DNA similarity, indicating a common ancestor ~6–7 million years ago. Since then, the two lineages diverged.",
            "hominin_timeline": "Key stages: Sahelanthropus (~7 Ma) → Ardipithecus (~4.4 Ma) → Australopithecus (~4–2 Ma, bipedal, small brain) → Homo habilis (~2.4 Ma, tools) → Homo erectus (~1.9 Ma, fire, migration) → archaic humans (Neanderthals, Denisovans) → Homo sapiens (~300,000 years ago).",
            "bipedalism_first": "Bipedalism (upright walking) evolved before large brains. Australopithecus ('Lucy') walked upright 3.2 Ma but had a chimp-sized brain. Freed hands enabled tool use and carrying.",
            "brain_enlargement": "Brain size increased over time: Australopithecus ~450 cc, H. habilis ~650 cc, H. erectus ~900 cc, Neanderthals ~1400 cc, modern humans ~1350 cc. Larger brains enabled complex tools, language, and culture.",
            "tool_evolution": "Tool use progressed: Oldowan (simple flakes, H. habilis) → Acheulean (hand axes, H. erectus) → Mousterian (Neanderthals) → blade tools and art (H. sapiens). Tools reflect cognitive advancement.",
            "fire_control": "Homo erectus controlled fire (~1 Ma) for cooking (more energy, smaller gut), warmth, protection, and social gathering — a major leap in human evolution.",
            "out_of_africa": "Modern humans (H. sapiens) evolved in Africa ~300,000 years ago, migrated out ~60,000–70,000 years ago, spreading to Asia, Europe, Australia, and the Americas, replacing or interbreeding with Neanderthals and Denisovans.",
            "neanderthal_interbreeding": "Modern non-African humans carry ~1–4% Neanderthal DNA, and some Asian/Oceanian populations carry Denisovan DNA, showing interbreeding occurred when H. sapiens met these archaic humans.",
            "natural_selection_human": "Human traits evolved by natural selection: bipedalism (energy-efficient walking), large brains (problem-solving), loss of body hair (thermoregulation for running/hunting), light skin (vitamin D in low-UV regions), lactose tolerance (dairy farming).",
            "vestigial_organs": "Humans retain vestigial structures from ancestors: appendix (digestion of cellulose in herbivores), tailbone (coccyx, from a tail), wisdom teeth (larger jaws), arrector pili muscles (goosebumps, from fur), palmar grasp reflex in infants.",
            "molecular_evidence": "DNA comparisons confirm evolutionary relationships: humans share ~98.8% DNA with chimps, ~94% with monkeys, ~85% with mice, ~60% with bananas. Mitochondrial DNA traces maternal lines; Y-chromosome traces paternal lines.",
            "modern_human_traits": "H. sapiens uniquely have: a chin, high rounded forehead, reduced brow ridges, complex spoken language (FOXP2 gene), symbolic art, advanced tools, and cumulative culture.",
            "ongoing_evolution": "Human evolution continues: recent adaptations include lactose tolerance (last 10,000 years), high-altitude adaptation (Tibetans, Andeans), disease resistance (sickle cell, malaria), and possibly reduced aggression. However, technology and medicine alter selection pressures."
        },
        "notable_figures": [
            "Charles Darwin (1809–1882) — proposed natural selection; 'The Descent of Man' (1871) applied it to humans",
            "Alfred Russel Wallace (1823–1913) — co-discoverer of natural selection",
            "Raymond Dart (1893–1988) — discovered Australopithecus africanus ('Taung Child', 1924)",
            "Mary & Louis Leakey (1900s) — found many hominin fossils in East Africa (Olduvai Gorge)",
            "Donald Johanson (1943–) — discovered 'Lucy' (Australopithecus afarensis) in 1974",
            "Jane Goodall (1934–) — studied chimpanzees, revealing human-chimp similarities"
        ],
        "important_events": [
            "1859 — Darwin published 'On the Origin of Species' (natural selection)",
            "1871 — Darwin published 'The Descent of Man', linking humans to apes",
            "1924 — Dart discovered the Taung Child (Australopithecus)",
            "1974 — Johanson found 'Lucy' (3.2 Ma), a key bipedal ancestor",
            "2010 — Neanderthal genome sequenced, revealing interbreeding with modern humans"
        ],
        "worked_examples": [
            {"topic": "Common Ancestry", "question": "What evidence shows that humans and chimpanzees are closely related?", "answer": "Humans and chimps share ~98.8% DNA, similar bone structure, similar embryos, and similar behaviors. Fossils and molecular clocks indicate a common ancestor ~6–7 million years ago."},
            {"topic": "Bipedalism", "question": "Why is bipedalism considered a key adaptation in human evolution?", "answer": "Walking on two legs freed the hands for tool use, carrying food, and throwing. It is also more energy-efficient for long-distance walking/running. Fossils like 'Lucy' (3.2 Ma) show bipedalism evolved before large brains."},
            {"topic": "Brain Size", "question": "How did brain size change during human evolution?", "answer": "Brain size increased progressively: Australopithecus ~450 cc → H. habilis ~650 cc → H. erectus ~900 cc → Neanderthals ~1400 cc → modern humans ~1350 cc. Larger brains enabled tools, language, and culture."},
            {"topic": "Out of Africa", "question": "What does the 'Out of Africa' theory state?", "answer": "Modern humans (H. sapiens) evolved in Africa ~300,000 years ago, then migrated out ~60,000–70,000 years ago, spreading across the world and replacing (or interbreeding with) other hominins like Neanderthals."},
            {"topic": "Vestigial Organs", "question": "Name two vestigial organs in humans and what they indicate.", "answer": "The appendix (remnant of a larger cecum for digesting cellulose) and the tailbone (coccyx, remnant of a tail). They indicate that humans evolved from ancestors with these functional structures."}
        ],
        "exercises": [
            {"question": "Define evolution. What is natural selection?", "answer": "Evolution is the gradual change in organisms over generations. Natural selection is the process where organisms with favorable traits survive and reproduce more, passing those traits on (Darwin's mechanism)."},
            {"question": "Name the common ancestor of humans and chimpanzees. When did they diverge?", "answer": "Humans and chimps share a common ancestor (not a modern ape) that lived ~6–7 million years ago. The two lineages then diverged."},
            {"question": "List the main stages in human evolution in order.", "answer": "Australopithecus → Homo habilis → Homo erectus → archaic humans (Neanderthals/Denisovans) → Homo sapiens (modern humans)."},
            {"question": "What is the significance of 'Lucy'?", "answer": "'Lucy' (Australopithecus afarensis, 3.2 Ma) is a nearly complete skeleton showing that early hominins walked upright (bipedal) but had a small brain, proving bipedalism evolved before brain enlargement."},
            {"question": "How did brain size change from Australopithecus to modern humans?", "answer": "It increased from ~450 cc (Australopithecus) to ~650 cc (H. habilis), ~900 cc (H. erectus), ~1400 cc (Neanderthals), and ~1350 cc (modern humans), enabling complex tools, language, and culture."},
            {"question": "What is the 'Out of Africa' theory? What evidence supports it?", "answer": "It states that modern humans evolved in Africa and migrated worldwide. Evidence: oldest H. sapiens fossils are in Africa; all humans share mitochondrial 'Eve' and Y-chromosomal 'Adam' from Africa; genetic diversity is highest in African populations."},
            {"question": "Name two vestigial organs in humans. What do they indicate?", "answer": "Appendix and tailbone (coccyx). They are remnants of structures that were functional in ancestors, indicating evolutionary history."},
            {"question": "How do fossils provide evidence for evolution?", "answer": "Fossils show transitional forms (e.g., Archaeopteryx between dinosaurs and birds; hominin fossils between apes and humans), revealing gradual changes over time and the sequence of evolutionary developments."},
            {"question": "What is the DNA evidence for human-chimp relationship?", "answer": "Humans and chimpanzees share ~98.8% of their DNA, indicating a very recent common ancestor. Molecular clocks estimate the split at ~6–7 million years ago."},
            {"question": "Give two examples of recent human evolution.", "answer": "Lactose tolerance (ability to digest milk in adulthood, evolved with dairy farming ~10,000 years ago) and high-altitude adaptation in Tibetans (efficient oxygen use at low oxygen levels)."}
        ],
        "key_facts": [
            "Humans share ~98.8% of their DNA with chimpanzees, our closest living relatives.",
            "The oldest known Homo sapiens fossils are ~300,000 years old (Jebel Irhoud, Morocco).",
            "'Lucy' (Australopithecus afarensis) lived 3.2 million years ago and was ~1.1 m tall.",
            "Neanderthals had larger brains than modern humans (~1400 cc vs ~1350 cc) but went extinct ~40,000 years ago.",
            "Modern non-Africans carry 1–4% Neanderthal DNA from ancient interbreeding.",
            "The 'Mitochondrial Eve' lived ~150,000–200,000 years ago in Africa.",
            "Humans are the only surviving species of the genus Homo; others (Neanderthals, Denisovans) went extinct.",
            "The FOXP2 gene is linked to language ability and differs between humans and chimps."
        ],
        "enriched_topics": [
            {
                "topic": "The Fossil Record of Human Evolution",
                "sub_topic": "Tracing Our Ancestors Through Time",
                "detailed_content": "The hominin fossil record, though incomplete, reveals a clear trend: from ape-like ancestors to modern humans. Key fossils: Sahelanthropus tchadensis (~7 Ma, possible biped, Chad), Ardipithecus ramidus ('Ardi', 4.4 Ma, facultative biped, Ethiopia), Australopithecus afarensis ('Lucy', 3.2 Ma, habitual biped, Ethiopia), A. africanus ('Taung Child', 2.5 Ma, South Africa), Homo habilis ('handy man', 2.4 Ma, Olduvai Gorge, simple tools), H. erectus ('Java Man', 'Peking Man', 1.9 Ma, first to leave Africa, fire), H. heidelbergensis (common ancestor of Neanderthals and H. sapiens, 600,000 ya), Neanderthals (Europe/Asia, 400,000–40,000 ya, buried dead, tools), Denisovans (Asia, known from DNA), and H. sapiens (300,000 ya, Morocco). Trends: increasing brain size, reduced face/jaw, bipedal adaptations (foramen magnum position, S-shaped spine, bowl-shaped pelvis), and more sophisticated tools. New discoveries (e.g., Homo naledi, 2013, South Africa) continue to refine the tree, showing it is bushy, not linear.",
                "key_concepts": ["fossil", "hominin", "Australopithecus", "Homo erectus", "Neanderthal", "transitional form", "paleoanthropology"],
                "formulas": [],
                "examples": ["'Lucy's' knee and pelvis show bipedalism; her small brain (400 cc) shows brains enlarged later", "Homo floresiensis ('Hobbit', 100,000 ya, Indonesia) was a small-statured human species", "The foramen magnum (skull opening for spinal cord) is forward in bipeds, backward in quadrupeds"],
                "experiment": "Compare casts/models of hominin skulls (Australopithecus, H. erectus, Neanderthal, H. sapiens): measure cranial capacity, observe brow ridges, chin, and foramen magnum position. The trend shows increasing brain size and reduced prognathism (face projection)."
            },
            {
                "topic": "Genetics and Human Origins",
                "sub_topic": "DNA as an Evolutionary Clock",
                "detailed_content": "Molecular biology has revolutionized our understanding of human evolution. By comparing DNA sequences, scientists estimate divergence times (molecular clock) and trace migrations. Mitochondrial DNA (mtDNA, inherited maternally) reveals 'Mitochondrial Eve' (~150,000–200,000 ya, Africa). The Y-chromosome (paternally inherited) reveals 'Y-chromosomal Adam' (~200,000–300,000 ya, Africa). Nuclear DNA shows humans and chimps diverged ~6–7 Ma. Sequencing the Neanderthal genome (2010, Svante Pääbo, Nobel 2022) revealed that non-African humans carry 1–4% Neanderthal DNA, and some Asians/Oceanians carry up to 6% Denisovan DNA — proof of interbreeding. Specific genes under selection: FOXP2 (language), LCT (lactose tolerance), EPAS1 (high-altitude in Tibetans, from Denisovans), SLC24A5 (skin pigmentation). Ancient DNA from fossils (paleogenomics) allows direct comparison of extinct and modern humans. This genetic evidence complements fossils and archaeology, painting a detailed picture of our origins, migrations, and adaptations.",
                "key_concepts": ["mtDNA", "Y-chromosome", "molecular clock", "paleogenomics", "interbreeding", "FOXP2", "selection", "Svante Pääbo"],
                "formulas": [],
                "examples": ["Svante Pääbo won the 2022 Nobel Prize for sequencing the Neanderthal genome", "The EPAS1 gene helping Tibetans breathe at altitude came from Denisovans", "All living humans trace maternal ancestry to one African woman ~150,000–200,000 years ago"],
                "experiment": "Use a DNA similarity chart: compare human, chimp, gorilla, orangutan, monkey protein sequences (e.g., cytochrome c). Count differences: human-chimp (0–1), human-gorilla (~2), human-orangutan (~5), human-monkey (~10). Fewer differences = closer relationship, confirming evolutionary trees."
            },
            {
                "topic": "Why Did Other Human Species Go Extinct?",
                "sub_topic": "The Fate of Neanderthals and Denisovans",
                "detailed_content": "Modern humans (H. sapiens) are the only surviving human species, but we shared Earth with Neanderthals, Denisovans, and others for tens of thousands of years. Neanderthals (Europe/Asia, 400,000–40,000 ya) were robust, cold-adapted, had large brains, used tools, buried their dead, and cared for the injured. Why did they disappear as H. sapiens arrived (~45,000 ya)? Theories: (1) Competition — H. sapiens had more advanced tools, language, and social networks, outcompeting Neanderthals for resources. (2) Climate change — rapid glaciation stressed Neanderthal populations. (3) Assimilation — interbreeding absorbed Neanderthals into the larger H. sapiens population (evidenced by 1–4% Neanderthal DNA in non-Africans). (4) Disease — H. sapiens may have brought pathogens. Likely a combination. Denisovans (Asia) similarly interbred with H. sapiens and possibly went extinct. Homo floresiensis ('Hobbit') survived until ~50,000 ya. The extinction of other hominins raises questions about human uniqueness, resilience, and the fragility of species. It also shows that 'survival of the fittest' is not just physical strength but adaptability, cooperation, and innovation.",
                "key_concepts": ["Neanderthal", "extinction", "competition", "assimilation", "interbreeding", "climate change", "Homo sapiens"],
                "formulas": [],
                "examples": ["Neanderthals had stronger bones and were adapted to cold, but H. sapiens had better clothing and weapons", "Some Neanderthal DNA variants affect modern human immunity, skin, and disease risk", "The last Neanderthals survived in isolated refugia (e.g., Gibraltar) until ~40,000 ya"],
                "experiment": "Analyze the timeline: plot the existence of H. sapiens, Neanderthals, and Denisovans on a graph. Note the overlap (~45,000–40,000 ya) when they coexisted and interbred. Discuss which factors (competition, climate, disease) best explain Neanderthal extinction based on archaeological evidence."
            }
        ]
    },
    {
        "id": 15,
        "title": "Population — The Increasing Numbers and Rising Problems",
        "definitions": {
            "Population": "A group of individuals of the same species living in a particular area at a particular time.",
            "Human population": "The total number of people living in a specific area (city, country, or the world).",
            "Population size": "The total number of individuals in a population.",
            "Population density": "The number of individuals per unit area or volume (e.g., persons/km²).",
            "Birth rate (natality)": "The number of live births per 1,000 people per year.",
            "Death rate (mortality)": "The number of deaths per 1,000 people per year.",
            "Natural increase": "The difference between birth rate and death rate; if births > deaths, the population grows.",
            "Fertility rate": "The average number of children born to a woman during her reproductive years.",
            "Replacement-level fertility": "The fertility rate (~2.1 children per woman) needed to keep a population stable.",
            "Infant mortality rate (IMR)": "The number of deaths of infants under 1 year per 1,000 live births.",
            "Maternal mortality rate (MMR)": "The number of maternal deaths per 100,000 live births.",
            "Life expectancy": "The average number of years a person is expected to live.",
            "Demography": "The statistical study of human populations (size, density, distribution, vital rates).",
            "Census": "An official count and survey of a population, typically recording details (age, sex, occupation).",
            "Population explosion": "A rapid, dramatic increase in population size, especially in the 20th century.",
            "J-shaped growth curve": "Exponential population growth (rapid increase without limits), typical of population explosions.",
            "S-shaped (logistic) growth curve": "Population growth that slows as it approaches the environment's carrying capacity.",
            "Carrying capacity": "The maximum population size an environment can sustain indefinitely with available resources.",
            "Zero population growth (ZPG)": "A condition where birth rate equals death rate, so the population size remains stable.",
            "Age structure (population pyramid)": "A graphical representation of the distribution of a population by age and sex.",
            "Migration": "The movement of people into (immigration) or out of (emigration) a population.",
            "Urbanization": "The increasing proportion of people living in urban areas (cities).",
            "Overpopulation": "A situation where the number of people exceeds the environment's carrying capacity.",
            "Family planning": "The practice of controlling the number and spacing of children through contraception and education.",
            "Natalist policy": "A government policy to encourage higher birth rates (e.g., child benefits, parental leave).",
            "Antinatalist policy": "A government policy to reduce birth rates (e.g., China's former one-child policy).",
            "Demographic transition": "The shift from high birth/death rates to low birth/death rates as a country develops.",
            "Dependency ratio": "The ratio of dependents (children + elderly) to the working-age population.",
            "Population pyramid types": "Expansive (wide base, young, growing), stationary (uniform, stable), constrictive (narrow base, aging, shrinking).",
            "Malthusian theory": "Thomas Malthus's idea that population grows geometrically while food grows arithmetically, leading to scarcity and crisis.",
            "Sustainable development": "Development that meets present needs without compromising future generations' ability to meet theirs."
        },
        "key_concepts": {
            "population_growth_factors": "Population changes due to: births (natality), deaths (mortality), immigration (in-migration), emigration (out-migration). Growth = (Births + Immigration) − (Deaths + Emigration).",
            "world_population_history": "Human population was ~1 billion in 1804, 2 billion in 1927, 3 billion in 1960, 6 billion in 1999, and ~8 billion in 2022. Growth accelerated due to lower death rates (medicine, sanitation, food) while birth rates remained high.",
            "population_explosion_causes": "Rapid growth due to: improved healthcare (lower infant mortality, longer life), better sanitation, increased food production (Green Revolution), and high fertility in developing countries.",
            "demographic_transition_stages": "Stage 1 (pre-industrial): high birth + high death → stable. Stage 2 (transitional): high birth + falling death → rapid growth. Stage 3 (industrial): falling birth + low death → slowing growth. Stage 4 (post-industrial): low birth + low death → stable/declining. Some countries reach Stage 5 (decline).",
            "age_structure_pyramid": "A population pyramid shows age/sex distribution. Wide base = many young (high fertility, growing, e.g., Nigeria). Uniform = stable (e.g., USA). Narrow base = low fertility, aging (e.g., Japan, declining). Predicts future growth and dependency.",
            "overpopulation_problems": "Too many people strain resources: food shortages, water scarcity, unemployment, overcrowding, slums, pollution, deforestation, loss of biodiversity, and increased waste. Exceeds carrying capacity.",
            "india_population": "India is the world's most populous country (~1.43 billion, 2023), surpassing China. Growth is slowing (fertility ~2.0), but the large base means continued growth for decades. Challenges: poverty, education, healthcare, jobs, infrastructure.",
            "family_planning_benefits": "Family planning (contraception, education, spacing) reduces maternal/infant mortality, improves child health, empowers women, and slows population growth. India's National Family Planning Program (1952) was the world's first.",
            "china_one_child": "China's one-child policy (1979–2015) reduced births by ~400 million but caused gender imbalance, aging population, and labor shortages. Now relaxed to two/three children. Shows the trade-offs of strict population control.",
            "urbanization_effects": "Rural-to-urban migration for jobs/education leads to rapid city growth, slums, traffic, pollution, and strain on services. By 2050, ~68% of the world will live in cities (UN). Megacities (>10 million) are increasing.",
            "dependency_burden": "A high youth dependency (many children) or old-age dependency (many elderly) strains the working population. India has a 'demographic dividend' (large working-age population) if educated/employed; Japan faces a 'demographic burden' (aging).",
            "sustainable_solutions": "Achieve ZPG through education (especially girls), family planning, poverty reduction, women's empowerment, and economic development. Promote sustainable consumption, renewable energy, and efficient resource use. Balance population with carrying capacity.",
            "malthus_vs_boserup": "Malthus predicted population would outstrip food, causing famine/war. Boserup argued human innovation (technology) increases food supply. The Green Revolution supported Boserup, but concerns about long-term sustainability and inequality remain.",
            "health_indicators": "IMR, MMR, and life expectancy indicate population health. India's IMR fell from ~150 (1950) to ~28 (2021); life expectancy rose from ~32 to ~70. Still higher than developed countries, showing room for improvement."
        },
        "notable_figures": [
            "Thomas Malthus (1766–1834) — 'An Essay on the Principle of Population' (1798); population grows geometrically, food arithmetically",
            "Paul Ehrlich (1932–) — 'The Population Bomb' (1968); warned of mass starvation from overpopulation",
            "Ester Boserup (1910–1999) — argued population pressure drives agricultural innovation",
            "Frank Notestein (1902–1983) — developed the demographic transition theory",
            "Amartya Sen (1933–) — Nobel economist; studied famine, development, and population",
            "Norman Borlaug (1914–2009) — 'Father of the Green Revolution'; increased food production, Nobel Peace Prize 1970"
        ],
        "important_events": [
            "1798 — Malthus published his population theory",
            "1804 — World population reached 1 billion",
            "1952 — India launched the world's first national family planning program",
            "1979 — China implemented the one-child policy",
            "2022 — World population reached 8 billion (UN milestone)"
        ],
        "worked_examples": [
            {"topic": "Population Growth", "question": "A country has a birth rate of 25 and a death rate of 10 per 1,000. What is its rate of natural increase?", "answer": "Rate of natural increase = Birth rate − Death rate = 25 − 10 = 15 per 1,000, or 1.5% per year. The population is growing."},
            {"topic": "Population Pyramid", "question": "What does a population pyramid with a very wide base indicate?", "answer": "A wide base means a high proportion of young people (0–14 years), indicating high birth rates and rapid population growth (an 'expansive' pyramid, typical of developing countries like Nigeria)."},
            {"topic": "Demographic Transition", "question": "In which stage of demographic transition is population growth fastest?", "answer": "Stage 2 (transitional): death rates fall rapidly (due to better medicine, food, sanitation) while birth rates remain high, causing rapid population growth."},
            {"topic": "Carrying Capacity", "question": "What happens when a population exceeds the carrying capacity of its environment?", "answer": "Resources (food, water, space) become scarce, leading to increased competition, starvation, disease, and a rise in death rate. The population may crash or stabilize at a lower level (overshoot and collapse)."},
            {"topic": "Family Planning", "question": "How does family planning help control population growth?", "answer": "Family planning allows couples to decide the number and spacing of children through contraception and education. This lowers the fertility rate, reduces maternal/infant mortality, and slows population growth."}
        ],
        "exercises": [
            {"question": "Define: (a) population density (b) birth rate (c) carrying capacity.", "answer": "(a) Number of individuals per unit area. (b) Number of live births per 1,000 people per year. (c) The maximum population an environment can sustain with available resources."},
            {"question": "What are the four factors that change population size?", "answer": "Births (natality), deaths (mortality), immigration (in-migration), and emigration (out-migration)."},
            {"question": "Why did the world population grow rapidly in the 20th century?", "answer": "Death rates fell due to better healthcare, sanitation, and food production (Green Revolution), while birth rates remained high, causing rapid natural increase (population explosion)."},
            {"question": "Describe the four stages of demographic transition.", "answer": "Stage 1: high birth + high death (stable). Stage 2: high birth + falling death (rapid growth). Stage 3: falling birth + low death (slowing growth). Stage 4: low birth + low death (stable/declining)."},
            {"question": "What is a population pyramid? What does a wide base indicate?", "answer": "A graph showing age/sex distribution. A wide base indicates many young people, high birth rates, and rapid population growth (expansive pyramid)."},
            {"question": "Name two problems caused by overpopulation.", "answer": "Food and water scarcity, unemployment, overcrowding, slums, pollution, deforestation, and loss of biodiversity (any two)."},
            {"question": "How does family planning help control population?", "answer": "It allows couples to plan the number and spacing of children via contraception and education, lowering fertility and slowing growth while improving maternal/child health."},
            {"question": "What was China's one-child policy? What were its effects?", "answer": "A policy (1979–2015) limiting most couples to one child. It reduced births by ~400 million but caused gender imbalance, an aging population, and labor shortages. Now relaxed."},
            {"question": "What is the 'demographic dividend'?", "answer": "Economic growth potential when a large proportion of the population is of working age (15–64). India has this advantage if the workforce is educated and employed."},
            {"question": "Suggest two measures to achieve zero population growth.", "answer": "1. Provide education (especially for girls) and access to family planning/contraception. 2. Improve economic development, women's empowerment, and reduce infant mortality (which lowers desired family size)."}
        ],
        "key_facts": [
            "The world population reached 1 billion in 1804 and 8 billion in 2022 (~218 years for 7 billion more).",
            "India became the world's most populous country in 2023 (~1.43 billion), surpassing China.",
            "The current global population growth rate is ~0.9% per year (slowing from ~2% in the 1960s).",
            "Replacement-level fertility is ~2.1 children per woman; below this, populations eventually decline.",
            "By 2050, the world population is projected to reach ~9.7 billion (UN).",
            "Africa has the fastest-growing populations; Japan and some European countries are shrinking.",
            "Over 55% of the world now lives in urban areas; this will reach ~68% by 2050.",
            "Malthus predicted catastrophe in 1798; the Green Revolution delayed it, but sustainability remains a concern."
        ],
        "enriched_topics": [
            {
                "topic": "The Demographic Transition Model",
                "sub_topic": "How Populations Change with Development",
                "detailed_content": "The demographic transition model (DTM) describes how populations evolve as societies industrialize. Stage 1 (Pre-industrial): high birth rates (need children for labor, no contraception) and high death rates (disease, famine, war) → population stable/low. Stage 2 (Transitional): death rates drop sharply (better medicine, sanitation, food) while birth rates stay high → rapid population growth (many developing countries in the mid-20th century). Stage 3 (Industrial): birth rates decline (urbanization, women working, contraception, lower child mortality) → growth slows. Stage 4 (Post-industrial): low birth and death rates → population stable (many developed countries). Stage 5 (Decline, proposed): birth rate falls below death rate → population shrinks (e.g., Japan, Italy, Germany). The DTM explains why population growth peaked globally in the 1960s (~2.2%/year) and is now slowing (~0.9%). It also shows that development (education, healthcare, women's status) naturally lowers fertility — a key insight for population policy.",
                "key_concepts": ["DTM", "birth rate", "death rate", "industrialization", "fertility decline", "Stage 5", "development"],
                "formulas": [],
                "examples": ["Nigeria is in Stage 2 (rapid growth); USA in Stage 4 (stable); Japan in Stage 5 (decline)", "As female literacy rises, fertility falls (e.g., Kerala, India: ~1.7 fertility, 94% female literacy)", "The demographic dividend occurs in Stage 3 when the working-age population peaks"],
                "experiment": "Plot birth and death rates over time for a country (e.g., India, 1950–2020) on a graph. Observe the gap between them widening (Stage 2 growth) then narrowing (Stage 3 slowdown), illustrating the demographic transition."
            },
            {
                "topic": "Overpopulation and Environmental Impact",
                "sub_topic": "The IPAT Equation and Planetary Boundaries",
                "detailed_content": "Human population growth drives environmental degradation. The IPAT equation: Impact = Population × Affluence (consumption per person) × Technology (impact per unit consumption). More people + higher consumption + polluting technology = greater environmental impact. Overpopulation strains resources: freshwater (2 billion people lack safe water), food (800 million hungry despite enough production — distribution problem), land (deforestation for agriculture), and energy (fossil fuel depletion, climate change). The ecological footprint measures how much land/water a population needs; humanity's footprint exceeds Earth's biocapacity by ~70% (we use 1.7 Earths). Population growth accelerates climate change (more emissions), biodiversity loss (habitat destruction), and pollution. However, consumption patterns matter: a person in a developed country consumes far more than one in a developing country. Solutions: sustainable population (family planning, education), sustainable consumption (less waste, renewable energy), and green technology. The debate: is the problem too many people (Malthus) or too much consumption/inequality (Marxist/ecological)? Both matter.",
                "key_concepts": ["IPAT", "ecological footprint", "biocapacity", "overconsumption", "sustainability", "climate change", "biodiversity loss"],
                "formulas": ["Impact = Population × Affluence × Technology (IPAT)"],
                "examples": ["Humanity uses 1.7 Earths' worth of resources annually (overshoot)", "Qatar and the USA have the largest per-capita ecological footprints", "India's footprint is large in total (population) but small per capita"],
                "experiment": "Calculate your personal ecological footprint (online calculator). Compare with the global average (~2.8 gha) and Earth's biocapacity (~1.6 gha per person). Discuss how lifestyle changes (diet, transport, energy) reduce your footprint."
            },
            {
                "topic": "Population Policy and Ethics",
                "sub_topic": "Controlling Growth Without Coercion",
                "detailed_content": "Governments use population policies to manage growth. Antinatalist (reduce births): China's one-child policy (coercive, effective but harmful — gender imbalance, forced abortions); Thailand's voluntary program (community-based, successful, reduced fertility from 6 to 2); India's family planning (mixed record, past coercive sterilizations during the 1975 Emergency). Natalist (increase births): France, Sweden (child benefits, parental leave) to counter aging; Japan, South Korea (expensive incentives, limited success). The ethical debate: Should governments limit reproduction? Coercive policies violate human rights (China's abuses). Voluntary, rights-based approaches (education, contraception, women's empowerment) are more ethical and effective. Evidence: when women are educated and have access to contraception, fertility falls naturally (e.g., Iran, Bangladesh). The best policy: invest in health, education (especially girls), poverty reduction, and gender equality — this lowers fertility while improving well-being. Demographic engineering must respect reproductive rights and avoid discrimination.",
                "key_concepts": ["population policy", "antinatalist", "natalist", "coercion", "reproductive rights", "women's empowerment", "Thailand program"],
                "formulas": [],
                "examples": ["Thailand's voluntary program (1970s–90s) cut fertility from 6 to 2 without coercion", "China's one-child policy led to ~400 million fewer births but also gender imbalance and aging", "Iran reduced fertility from 6.5 (1980s) to 2 (2000s) through voluntary family planning"],
                "experiment": "Compare fertility rates vs female education levels across countries (scatter plot). Observe the strong negative correlation: higher female literacy → lower fertility. Discuss why education empowers women to choose smaller families."
            }
        ]
    },
    {
        "id": 16,
        "title": "Pollution — A Rising Environmental Problem",
        "definitions": {
            "Pollution": "The introduction of harmful substances (pollutants) or energy into the environment, causing adverse effects on living organisms and ecosystems.",
            "Pollutant": "Any substance or energy that causes pollution (e.g., smoke, sewage, noise, plastic).",
            "Air pollution": "Contamination of the air by harmful substances (gases, particulates) from natural and human sources.",
            "Water pollution": "Contamination of water bodies (rivers, lakes, oceans, groundwater) by pollutants.",
            "Soil (land) pollution": "Degradation of land by chemicals, waste, and other pollutants.",
            "Noise pollution": "Harmful or annoying levels of noise that affect health and well-being.",
            "Thermal pollution": "Degradation of water quality by temperature change (e.g., hot water from power plants).",
            "Radiation pollution": "Release of radioactive substances or ionizing radiation into the environment.",
            "Particulate matter (PM2.5, PM10)": "Tiny solid/liquid particles in the air; PM2.5 (<2.5 μm) penetrates deep into lungs.",
            "Greenhouse gases (GHG)": "Gases (CO₂, CH₄, N₂O, CFCs, water vapor) that trap heat, causing global warming.",
            "Global warming": "The long-term increase in Earth's average temperature due to enhanced greenhouse effect.",
            "Climate change": "Long-term shifts in temperature and weather patterns, largely due to human activities.",
            "Acid rain": "Rain with pH < 5.6, caused by SO₂ and NOₓ reacting with water to form sulfuric and nitric acids.",
            "Ozone layer": "A layer in the stratosphere (15–35 km) containing ozone (O₃) that absorbs harmful UV radiation.",
            "Ozone depletion": "The thinning of the ozone layer, mainly due to CFCs, increasing UV exposure.",
            "Greenhouse effect": "The natural warming of Earth by GHG trapping outgoing infrared radiation; enhanced by human emissions.",
            "Eutrophication": "Excessive nutrient (nitrogen, phosphorus) enrichment of water, causing algal blooms and oxygen depletion.",
            "Biomagnification": "The increasing concentration of a toxin (e.g., DDT, mercury) in organisms at higher trophic levels.",
            "Bioaccumulation": "The buildup of a substance in an organism over time.",
            "Non-biodegradable": "Substances that cannot be broken down by microorganisms (e.g., plastic, DDT, heavy metals).",
            "Biodegradable": "Substances that can be decomposed by microorganisms (e.g., food waste, paper).",
            "Smog": "A mixture of smoke and fog; photochemical smog (from vehicle/industrial emissions + sunlight) contains ozone and irritants.",
            "Sewage": "Wastewater from homes and businesses, containing organic matter, pathogens, and nutrients.",
            "Effluent": "Liquid waste discharged from industrial or agricultural sources.",
            "BOD (Biochemical Oxygen Demand)": "The amount of oxygen needed by microorganisms to decompose organic matter in water; high BOD = high pollution.",
            "Deforestation": "The clearing of forests, contributing to soil erosion, loss of biodiversity, and climate change.",
            "Solid waste": "Garbage, rubbish, and other discarded solid materials (municipal, industrial, hazardous).",
            "Hazardous waste": "Waste that is dangerous or potentially harmful to health or the environment (e.g., chemicals, medical waste, e-waste).",
            "Recycling": "Processing used materials into new products to reduce waste and conserve resources.",
            "Sustainable development": "Meeting present needs without compromising future generations' ability to meet theirs.",
            "Carbon footprint": "The total GHG emissions caused by an individual, event, or product.",
            "Renewable energy": "Energy from sources that replenish naturally (solar, wind, hydro, geothermal); low pollution.",
            "Clean Development Mechanism (CDM)": "A UN program allowing developed countries to invest in emission-reduction projects in developing countries."
        },
        "key_concepts": {
            "air_pollutants": "Major air pollutants: CO (carbon monoxide, from incomplete combustion, poisonous), SO₂ (sulfur dioxide, from coal/oil, acid rain), NOₓ (nitrogen oxides, from vehicles, smog/acid rain), PM (particulates, respiratory disease), VOCs (volatile organic compounds, smog), and GHG (CO₂, CH₄, global warming).",
            "air_pollution_sources": "Natural: volcanoes, dust storms, forest fires, pollen. Human: burning fossil fuels (power plants, vehicles), industry, agriculture (pesticides, ammonia), deforestation, and waste burning. Urban areas have high traffic/industrial pollution.",
            "health_effects_air": "Air pollution causes respiratory diseases (asthma, bronchitis), cardiovascular disease, lung cancer, and premature death. PM2.5 penetrates deep into lungs and bloodstream. Long-term exposure reduces life expectancy. Children, elderly, and asthmatics are most vulnerable.",
            "water_pollution_sources": "Industrial effluents (heavy metals, chemicals), sewage (organic matter, pathogens), agricultural runoff (fertilizers, pesticides), oil spills, and plastic waste. Contaminates drinking water, harms aquatic life, and spreads disease (cholera, typhoid).",
            "eutrophication_process": "Excess nutrients (N, P from fertilizers, sewage) enter water → algal bloom (rapid algae growth) → algae die → bacteria decompose them, consuming oxygen → hypoxia (low O₂) → fish and aquatic organisms die (dead zones). Example: Gulf of Mexico dead zone from Mississippi River runoff.",
            "greenhouse_effect_climate": "Natural greenhouse effect keeps Earth warm (~15°C average). Enhanced by human GHG emissions (CO₂ from fossil fuels, CH₄ from livestock/landfills, N₂O from fertilizers, CFCs). More GHG → more heat trapped → global warming → climate change (extreme weather, sea-level rise, melting ice, biodiversity loss).",
            "acid_rain_effects": "SO₂ and NOₓ from burning fossil fuels react with water/oxygen to form sulfuric and nitric acids. Acid rain (pH < 5.6) damages forests, acidifies lakes (killing fish), corrodes buildings/monuments (Taj Mahal), and harms soil. Controlled by scrubbers and low-sulfur fuels.",
            "ozone_depletion": "CFCs (chlorofluorocarbons, from refrigerants, aerosols) rise to the stratosphere, where UV breaks them, releasing chlorine that destroys ozone (O₃ → O₂). The ozone hole (Antarctica) increases UV-B, causing skin cancer, cataracts, and harming crops/plankton. Montreal Protocol (1987) phased out CFCs; the layer is recovering.",
            "biomagnification_example": "Persistent toxins (DDT, mercury, PCBs) are not broken down and accumulate in fatty tissues. Concentration increases up the food chain: water (low) → plankton → small fish → big fish → birds/humans (highest). DDT caused eggshell thinning in eagles (near extinction); Minamata disease (mercury) in Japan.",
            "soil_pollution": "Caused by pesticides, fertilizers, industrial waste, mining, and plastic. Reduces soil fertility, contaminates crops (heavy metals like cadmium, lead), and harms soil organisms. Remediation: bioremediation, phytoremediation, reducing chemical use, proper waste disposal.",
            "noise_pollution_effects": "Chronic noise (>85 dB) causes hearing loss, stress, hypertension, sleep disturbance, and reduced productivity. Sources: traffic, industry, construction, loudspeakers, aircraft. Protection: noise barriers, quiet zones, ear protection, regulations.",
            "waste_management": "The 3 R's: Reduce (consume less), Reuse (use again), Recycle (process into new products). Also: compost (organic waste), landfill (buried waste), incineration (burning, reduces volume but pollutes), and proper hazardous/e-waste disposal. India's Swachh Bharat Mission (2014) promotes cleanliness.",
            "pollution_control": "Air: scrubbers, catalytic converters, CNG/electric vehicles, renewable energy, afforestation. Water: sewage treatment plants (STP), effluent treatment (ETP), regulating discharge. Soil: reduce pesticides, proper waste disposal, remediation. Policy: emission standards, carbon tax, international agreements (Paris Agreement, Montreal Protocol).",
            "india_pollution": "India faces severe air pollution (Delhi's AQI often 'hazardous' in winter), water pollution (Ganga, Yamuna), and plastic waste. Causes: vehicles, industry, crop burning, construction dust, coal power. Initiatives: National Clean Air Programme (NCAP), Swachh Bharat, Ganga Action Plan, plastic ban, promote EVs and solar energy.",
            "individual_action": "Everyone can reduce pollution: use public transport/cycle, save energy (LED, appliances), reduce plastic (carry bags, bottles), recycle, compost, plant trees, conserve water, and raise awareness. Small actions collectively make a big difference.",
            "sustainable_solutions": "Shift to renewable energy (solar, wind), circular economy (reduce waste), sustainable agriculture (organic, less chemical), green cities (public transport, green spaces), and responsible consumption. International cooperation (Paris Agreement) is essential to limit warming to 1.5–2°C."
        },
        "notable_figures": [
            "Rachel Carson (1907–1964) — 'Silent Spring' (1962); raised awareness of pesticide pollution (DDT)",
            "Aldo Leopold (1887–1948) — 'A Sand County Almanac'; environmental ethics and conservation",
            "Gro Harlem Brundtland (1939–) — chaired the commission that defined 'sustainable development' (1987)",
            "Wangari Maathai (1940–2011) — founded the Green Belt Movement (tree planting); Nobel Peace Prize 2004",
            "James Lovelock (1919–2022) — Gaia hypothesis; Earth as a self-regulating system",
            "Vandana Shiva (1952–) — environmental activist; opposed GMOs and chemical agriculture"
        ],
        "important_events": [
            "1952 — Great Smog of London killed ~4,000–12,000 people (air pollution)",
            "1962 — Rachel Carson's 'Silent Spring' exposed DDT dangers",
            "1984 — Bhopal Gas Tragedy (methyl isocyanate leak); ~3,000+ immediate deaths, India's worst industrial disaster",
            "1987 — Montreal Protocol phased out CFCs to protect the ozone layer",
            "2015 — Paris Agreement committed nations to limit global warming to 1.5–2°C"
        ],
        "worked_examples": [
            {"topic": "Greenhouse Effect", "question": "How do greenhouse gases cause global warming?", "answer": "Greenhouse gases (CO₂, CH₄, etc.) trap outgoing infrared (heat) radiation from Earth, preventing it from escaping to space. Increased emissions enhance this effect, raising Earth's average temperature (global warming) and causing climate change."},
            {"topic": "Acid Rain", "question": "What causes acid rain and what are its effects?", "answer": "Acid rain is caused by SO₂ and NOₓ (from burning fossil fuels) reacting with water to form sulfuric and nitric acids. Effects: damages forests, acidifies lakes (killing fish), corrodes buildings/monuments (e.g., Taj Mahal), and harms soil."},
            {"topic": "Biomagnification", "question": "Why is DDT more concentrated in top predators than in water?", "answer": "DDT is non-biodegradable and accumulates in fatty tissues. It increases at each trophic level (biomagnification): water → plankton → fish → birds/humans. Top predators (eagles, humans) get the highest dose, causing harm (eggshell thinning, cancer)."},
            {"topic": "Eutrophication", "question": "How do fertilizers cause fish deaths in a lake?", "answer": "Fertilizer runoff (N, P) enters the lake → algal bloom (excessive algae) → algae die → bacteria decompose them, using up dissolved oxygen → hypoxia (low O₂) → fish and aquatic organisms die (dead zone)."},
            {"topic": "Ozone Depletion", "question": "How do CFCs harm the ozone layer?", "answer": "CFCs rise to the stratosphere, where UV breaks them, releasing chlorine atoms. Each chlorine atom destroys thousands of ozone (O₃) molecules, thinning the ozone layer. This increases UV-B radiation, causing skin cancer, cataracts, and crop damage. The Montreal Protocol phased out CFCs."}
        ],
        "exercises": [
            {"question": "Define pollution. Name four types of pollution.", "answer": "Pollution is the introduction of harmful substances/energy into the environment. Types: air, water, soil, noise (also thermal, radiation, light)."},
            {"question": "Name two greenhouse gases and their sources.", "answer": "CO₂ (carbon dioxide) — burning fossil fuels, deforestation. CH₄ (methane) — livestock, landfills, rice paddies. (Also: N₂O, CFCs, water vapor.)"},
            {"question": "What is acid rain? What causes it?", "answer": "Acid rain is rain with pH < 5.6, caused by SO₂ and NOₓ (from burning coal/oil, vehicles) reacting with water to form sulfuric and nitric acids."},
            {"question": "Explain biomagnification with an example.", "answer": "Biomagnification is the increasing concentration of a toxin at higher trophic levels. Example: DDT in water → plankton → fish → birds/humans; top predators accumulate the highest, harmful doses."},
            {"question": "How does eutrophication kill fish in a lake?", "answer": "Excess nutrients (fertilizers) cause algal blooms; algae die and decompose, consuming oxygen → hypoxia → fish suffocate (dead zone)."},
            {"question": "What is the ozone layer? How is it being depleted?", "answer": "The ozone layer (stratosphere) absorbs harmful UV radiation. CFCs (from refrigerants, aerosols) release chlorine that destroys ozone, thinning the layer (ozone hole). The Montreal Protocol is phasing out CFCs."},
            {"question": "Name two effects of air pollution on human health.", "answer": "Respiratory diseases (asthma, bronchitis) and cardiovascular disease; also lung cancer, reduced life expectancy. PM2.5 is especially harmful."},
            {"question": "What are the 3 R's of waste management?", "answer": "Reduce (consume less), Reuse (use again), Recycle (process into new products). Also compost, landfill, and incineration."},
            {"question": "How does the greenhouse effect differ from global warming?", "answer": "The greenhouse effect is the natural trapping of heat by GHG, keeping Earth warm. Global warming is the enhanced effect due to human GHG emissions, causing rising temperatures and climate change."},
            {"question": "Suggest two ways an individual can reduce pollution.", "answer": "Use public transport/cycle instead of private vehicles; reduce plastic use (carry cloth bags, reusable bottles); save energy (LED bulbs, switch off appliances); plant trees; recycle waste."}
        ],
        "key_facts": [
            "The 1952 Great Smog of London killed ~12,000 people in a few days.",
            "The Bhopal Gas Tragedy (1984) released methyl isocyanate, killing ~3,000+ immediately and affecting ~500,000.",
            "PM2.5 (particles <2.5 μm) can penetrate deep into the lungs and bloodstream.",
            "The ozone layer absorbs 97–99% of the Sun's harmful UV radiation.",
            "The Montreal Protocol (1987) is considered the most successful environmental treaty; the ozone layer is recovering.",
            "Plastic takes 450–1000 years to decompose; ~8 million tonnes enter the oceans annually.",
            "The Paris Agreement (2015) aims to limit global warming to 1.5–2°C above pre-industrial levels.",
            "India's National Clean Air Programme (NCAP) targets a 20–30% reduction in PM concentrations by 2024."
        ],
        "enriched_topics": [
            {
                "topic": "Climate Change — Science, Impacts, and Solutions",
                "sub_topic": "The Defining Environmental Challenge",
                "detailed_content": "Climate change is the long-term shift in global weather patterns due to rising temperatures from enhanced greenhouse effect. Greenhouse gases (CO₂ from fossil fuels/deforestation, CH₄ from agriculture/landfills, N₂O from fertilizers, CFCs) trap infrared radiation. CO₂ concentration has risen from 280 ppm (pre-industrial) to ~420 ppm (2023), the highest in 800,000 years. Global temperature has risen ~1.1°C since 1880. Impacts: more frequent/intense heatwaves, droughts, floods, and storms; melting glaciers and ice caps → sea-level rise (threatening coastal cities); ocean acidification (CO₂ dissolves, harming coral/Shellfish); biodiversity loss (species can't adapt); crop failures and food insecurity; spread of diseases (malaria, dengue) to new areas. The Paris Agreement (2015) aims to limit warming to 1.5–2°C. Solutions: mitigate (reduce emissions: renewable energy, energy efficiency, electric vehicles, reforestation, carbon capture) and adapt (sea walls, drought-resistant crops, early warning systems). Individual actions (reduce, reuse, recycle, conserve energy) and systemic change (carbon pricing, green policies) are both needed. Climate justice: developed countries (historical emitters) must help developing ones.",
                "key_concepts": ["greenhouse effect", "CO₂ ppm", "sea-level rise", "ocean acidification", "Paris Agreement", "mitigation", "adaptation", "carbon capture"],
                "formulas": ["CO₂ has risen from 280 ppm (1750) to ~420 ppm (2023)"],
                "examples": ["The Maldives and Bangladesh face submersion from sea-level rise", "Coral bleaching (Great Barrier Reef) from warming oceans", "Renewable energy (solar, wind) is now cheaper than coal in many regions"],
                "experiment": "Build a simple greenhouse model: two jars, one sealed with plastic wrap (GHG), one open; place in sunlight. The sealed jar heats more, demonstrating how GHG trap heat. Measure temperatures over 30 minutes."
            },
            {
                "topic": "Water Pollution and Treatment",
                "sub_topic": "Protecting Our Most Vital Resource",
                "detailed_content": "Water pollution contaminates freshwater (rivers, lakes, groundwater) and oceans, threatening health and ecosystems. Sources: point (specific outlets — factory pipes, sewage outfalls) and non-point (diffuse — agricultural runoff, urban stormwater). Pollutants: organic (sewage, decaying matter → high BOD, oxygen depletion), inorganic (heavy metals — lead, mercury, cadmium; acids; salts), nutrients (N, P → eutrophication), pathogens (bacteria, viruses → cholera, typhoid, dysentery), and persistent organics (pesticides, plastics, pharmaceuticals). Treatment: primary (physical — screening, sedimentation), secondary (biological — bacteria decompose organic matter), tertiary (chemical/advanced — remove nutrients, disinfect with chlorine/UV). India's Ganga Action Plan (1985) and Namami Gange (2014) aim to clean the Ganga. Groundwater contamination (arsenic in Bengal, fluoride in Rajasthan) is a silent crisis. Solutions: sewage treatment plants, regulating industrial discharge, reducing agricultural chemicals, protecting wetlands (natural filters), and conserving water. Access to clean water is a human right; ~2 billion people lack safe drinking water (UN).",
                "key_concepts": ["BOD", "eutrophication", "pathogens", "heavy metals", "sewage treatment", "groundwater", "Namami Gange"],
                "formulas": ["High BOD (>5 mg/L) indicates organic pollution; clean water <1 mg/L"],
                "examples": ["Minamata disease (Japan, 1950s) — mercury from factory poisoned fish, causing neurological damage", "Arsenic contamination in West Bengal groundwater affects millions", "Constructed wetlands can naturally treat wastewater (phytoremediation)"],
                "experiment": "Test water quality: collect samples from tap, river, and pond. Measure pH, turbidity (clarity), and dissolved oxygen (DO). Add a few drops of methylene blue to sealed samples; the one that stays blue longest has more oxygen (less pollution). Compare BOD indirectly."
            },
            {
                "topic": "Plastic Pollution and the Circular Economy",
                "sub_topic": "Tackling the White Pollution Crisis",
                "detailed_content": "Plastic pollution is one of the most visible environmental crises. Plastics are durable, cheap, and versatile, but non-biodegradable — they persist for centuries. ~400 million tonnes are produced annually; ~50% is single-use (packaging, bags, bottles). Only ~9% is recycled; the rest goes to landfills, incineration (releasing toxic fumes), or the environment. Plastic enters oceans (8 million tonnes/year), harming marine life (ingestion, entanglement) and breaking into microplastics (<5 mm) that enter the food chain and human bodies. Terrestrial plastic clogs drains (flooding), contaminates soil, and releases additives (phthalates, BPA) that disrupt hormones. Solutions: (1) Reduce single-use plastics (bags, straws, cutlery). (2) Reuse and recycle (mechanical, chemical). (3) Biodegradable alternatives (PLA, PHA — but need industrial composting). (4) Extended Producer Responsibility (EPR) — makers manage end-of-life. (5) Circular economy — design products for reuse/recycling, minimizing waste. India banned single-use plastics (2022); the UN is negotiating a global plastic treaty. Individual action: carry reusable bags/bottles, refuse unnecessary plastic, recycle properly.",
                "key_concepts": ["single-use plastic", "microplastics", "recycling", "circular economy", "EPR", "biodegradable", "ocean plastic"],
                "formulas": [],
                "examples": ["The Great Pacific Garbage Patch is twice the size of France", "Microplastics have been found in human blood, lungs, and placenta", "India's single-use plastic ban (2022) targets 21 items (bags, cutlery, straws)"],
                "experiment": "Bury different materials (plastic bag, paper, banana peel, aluminum) in soil in separate containers. Dig them up after 1, 3, 6 months. Observe: paper and peel decompose; plastic and aluminum remain — demonstrating non-biodegradability and the need for reduction/recycling."
            }
        ]
    }
]

# ============================================================
# METADATA
# ============================================================
METADATA = {
    "board": "ICSE",
    "class": 10,
    "subject": "Biology",
    "textbook": "Concise Biology - Selina Publishers",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(CHAPTERS),
    "description": "Exhaustive chapter-level content with definitions, key concepts, formulas, worked examples, exercises, and Q&A for ICSE Class 10 Biology RAG system",
    "enriched_topics_added": sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS),
    "enrichment_date": "2026-12-04"
}

# ============================================================
# BUILD JSON
# ============================================================
def build_json():
    data = {"metadata": METADATA, "chapters": CHAPTERS}
    json_path = OUT / "icse_class10_biology_complete.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return json_path

# ============================================================
# BUILD RAG CSV (granular rows)
# ============================================================
def build_rag_csv():
    headers = ["chapter", "topic", "sub_topic", "detailed_content",
               "key_concepts", "formulas", "examples", "experiment"]
    rows = []
    for ch in CHAPTERS:
        cid = ch["id"]
        title = ch["title"]
        # Definitions
        for term, defn in ch.get("definitions", {}).items():
            rows.append({
                "chapter": cid, "topic": title, "sub_topic": f"Definition: {term}",
                "detailed_content": defn, "key_concepts": term,
                "formulas": "", "examples": "", "experiment": ""
            })
        # Key concepts
        for kc_name, kc_val in ch.get("key_concepts", {}).items():
            rows.append({
                "chapter": cid, "topic": title, "sub_topic": f"Concept: {kc_name.replace('_', ' ').title()}",
                "detailed_content": kc_val, "key_concepts": kc_name,
                "formulas": "", "examples": "", "experiment": ""
            })
        # Notable figures
        for fig in ch.get("notable_figures", []):
            rows.append({
                "chapter": cid, "topic": title, "sub_topic": "Notable Figure",
                "detailed_content": fig, "key_concepts": "",
                "formulas": "", "examples": "", "experiment": ""
            })
        # Important events
        for evt in ch.get("important_events", []):
            rows.append({
                "chapter": cid, "topic": title, "sub_topic": "Important Event",
                "detailed_content": evt, "key_concepts": "",
                "formulas": "", "examples": "", "experiment": ""
            })
        # Worked examples
        for we in ch.get("worked_examples", []):
            content = f"Q: {we['question']} A: {we['answer']}"
            rows.append({
                "chapter": cid, "topic": title, "sub_topic": f"Worked Example: {we['topic']}",
                "detailed_content": content, "key_concepts": we["topic"],
                "formulas": "", "examples": "", "experiment": ""
            })
        # Exercises
        for ex in ch.get("exercises", []):
            content = f"Q: {ex['question']} A: {ex['answer']}"
            rows.append({
                "chapter": cid, "topic": title, "sub_topic": "Exercise",
                "detailed_content": content, "key_concepts": "",
                "formulas": "", "examples": "", "experiment": ""
            })
        # Key facts
        for fact in ch.get("key_facts", []):
            rows.append({
                "chapter": cid, "topic": title, "sub_topic": "Key Fact",
                "detailed_content": fact, "key_concepts": "",
                "formulas": "", "examples": "", "experiment": ""
            })
    csv_path = OUT / "icse_class10_biology_rag.csv"
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    return csv_path, len(rows)

# ============================================================
# BUILD ENRICHED RAG CSV (deep conceptual rows)
# ============================================================
def build_enriched_csv():
    headers = ["chapter", "topic", "sub_topic", "detailed_content",
               "key_concepts", "formulas", "examples", "experiment"]
    rows = []
    for ch in CHAPTERS:
        cid = ch["id"]
        title = ch["title"]
        for et in ch.get("enriched_topics", []):
            formulas = "; ".join(et.get("formulas", []))
            examples = "; ".join(et.get("examples", []))
            concepts = ", ".join(et.get("key_concepts", []))
            rows.append({
                "chapter": cid, "topic": title,
                "sub_topic": et.get("sub_topic", et.get("topic", "")),
                "detailed_content": et.get("detailed_content", ""),
                "key_concepts": concepts,
                "formulas": formulas,
                "examples": examples,
                "experiment": et.get("experiment", "")
            })
    csv_path = OUT / "icse_class10_biology_enriched_rag.csv"
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    return csv_path, len(rows)

# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("="*60)
    print(" BUILDING ICSE CLASS 10 BIOLOGY DATASET")
    print("="*60)

    # JSON
    json_path = build_json()
    print(f"Created: {json_path}")

    # RAG CSV
    rag_path, rag_count = build_rag_csv()
    print(f"Created: {rag_path} ({rag_count:,} rows)")

    # Enriched CSV
    enrich_path, enrich_count = build_enriched_csv()
    print(f"Created: {enrich_path} ({enrich_count:,} rows)")

    # Summary
    print("\n" + "="*60)
    print(" BUILD COMPLETE - Class 10 Biology")
    print("="*60)
    print(f" Chapters:        {METADATA['total_chapters']}")
    print(f" Enriched topics: {METADATA['enriched_topics_added']}")
    print(f" RAG rows:        {rag_count:,}")
    print(f" Enriched rows:   {enrich_count:,}")
    print("\n Files in class10/biology/:")
    for p in [json_path, rag_path, enrich_path]:
        print(f"   • {p.name}  ({p.stat().st_size:,} bytes)")
    print()
