#!/usr/bin/env python3
"""ISC Class 12 Biology dataset (CISCE ISC syllabus).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Reproduction in Organisms and Sexual Reproduction in Flowering Plants", "Asexual and sexual reproduction; flower structure, microsporogenesis, megasporogenesis, pollination, double fertilisation, seed and fruit development, apomixis and polyembryony.",
      d={"Double fertilisation": "One male gamete fuses with egg (zygote) and the other with polar nuclei (triple fusion → endosperm).", "Apomixis": "Seed formation without fertilisation.", "Polyembryony": "More than one embryo in a seed."},
      k={"pollination": "Self (autogamy, geitonogamy) and cross (xenogamy) by wind, water, insects.", "outbreeding": "Dichogamy, self-incompatibility and unisexuality prevent self-pollination."},
      ex=[("Ploidy of endosperm in angiosperms?", "Triploid (3n)."), ("What is geitonogamy?", "Pollination between flowers of the same plant."), ("Example of a false fruit?", "Apple."), ("What is parthenocarpy?", "Fruit formation without fertilisation (seedless fruits).")],
      et=[("Plant reproduction", "Pollen–pistil interaction", "Compatible pollen grows a tube through the style; incompatible pollen is rejected chemically.", ["self-incompatibility"], [], [])]),
    C("Human Reproduction and Reproductive Health", "Male and female reproductive systems, gametogenesis, menstrual cycle, fertilisation, pregnancy, parturition; contraception, STIs, infertility and ART.",
      k={"menstrual_cycle": "Menstrual, follicular, ovulatory (LH surge ~day 14) and luteal phases.", "contraception": "Barrier, IUDs, oral pills, surgical methods.", "art": "IVF, ZIFT, GIFT, ICSI."},
      ex=[("Hormone causing ovulation?", "LH."), ("Where does fertilisation occur?", "Ampullary region of the fallopian tube."), ("Name a copper-releasing IUD.", "Cu-T."), ("What is amniocentesis?", "Testing amniotic fluid to detect foetal disorders.")],
      et=[("Reproduction", "Placenta", "The placenta exchanges nutrients, gases and wastes and secretes hormones (hCG, hPL, progesterone).", ["placenta"], [], [])]),
    C("Principles of Inheritance and Variation", "Mendel's laws, incomplete dominance, co-dominance, multiple alleles, chromosomal theory, linkage, sex determination, mutations and genetic disorders.",
      k={"mendel": "Laws of dominance, segregation and independent assortment.", "ratios": "Monohybrid 3:1, dihybrid 9:3:3:1, test cross 1:1.", "disorders": "Haemophilia, colour blindness (X-linked), sickle-cell anaemia (autosomal recessive), Down's syndrome (trisomy 21)."},
      ex=[("Phenotypic ratio in F2 of a dihybrid cross?", "9:3:3:1."), ("Example of co-dominance?", "AB blood group."), ("Sex determination in birds?", "ZW (female heterogametic)."), ("Karyotype in Turner's syndrome?", "45, XO.")],
      et=[("Genetics", "Pedigree analysis", "Tracing traits through family trees reveals dominant, recessive and sex-linked inheritance.", ["pedigree"], [], [])]),
    C("Molecular Basis of Inheritance", "DNA structure, replication, transcription, genetic code, translation, lac operon, Human Genome Project, DNA fingerprinting.",
      k={"replication": "Semi-conservative (Meselson–Stahl).", "central_dogma": "DNA → RNA → protein.", "lac_operon": "Inducible operon; lactose inactivates the repressor."},
      ex=[("Who proved DNA replication is semi-conservative?", "Meselson and Stahl."), ("Start codon?", "AUG."), ("What is DNA fingerprinting based on?", "VNTRs (repetitive DNA)."), ("Enzyme for transcription?", "RNA polymerase.")],
      et=[("Molecular genetics", "Genetic code features", "Triplet, degenerate, universal, non-overlapping and commaless.", ["genetic code"], [], [])]),
    C("Evolution", "Origin of life, evidences, Darwinism, mutation theory, Hardy–Weinberg principle, human evolution.",
      k={"evidences": "Fossils, homologous and analogous organs, embryology, molecular evidence.", "hardy_weinberg": "p² + 2pq + q² = 1 in absence of evolutionary forces."},
      ex=[("Example of homologous organs?", "Forelimbs of human and whale."), ("Who proposed mutation theory?", "Hugo de Vries."), ("What is genetic drift?", "Random change in allele frequency in small populations."), ("Industrial melanism shows?", "Natural selection.")],
      et=[("Evolution", "Adaptive radiation", "Darwin's finches diversified to fill different niches from a common ancestor.", ["adaptive radiation"], [], [])]),
    C("Human Health and Disease", "Common diseases, immunity, AIDS, cancer, drugs and alcohol abuse.",
      k={"immunity": "Innate and acquired; active and passive; humoral (B cells, antibodies) and cell-mediated (T cells).", "diseases": "Typhoid, pneumonia, malaria, dengue, ringworm, ascariasis."},
      ex=[("Causative agent of malaria?", "Plasmodium."), ("Cells attacked by HIV?", "Helper T cells."), ("Test for typhoid?", "Widal test."), ("What is an allergy?", "Exaggerated immune response to allergens.")],
      et=[("Health", "Vaccination", "Vaccines train memory cells for faster secondary responses.", ["vaccine"], [], [])]),
    C("Strategies for Enhancement in Food Production and Microbes in Human Welfare", "Plant breeding, tissue culture, single cell protein, animal husbandry; microbes in food, industry, sewage treatment, biogas, biocontrol and biofertilisers.",
      ex=[("What is micropropagation?", "Producing many plants by tissue culture."), ("Microbe in curd?", "Lactobacillus."), ("Biofertiliser example?", "Rhizobium / Azotobacter."), ("Source of penicillin?", "Penicillium notatum.")],
      et=[("Microbes", "Sewage treatment", "Primary treatment removes solids; secondary uses aerobic microbes (flocs) to reduce BOD.", ["activated sludge"], [], [])]),
    C("Biotechnology: Principles, Processes and Applications", "Restriction enzymes, vectors, PCR, gel electrophoresis, recombinant DNA; GM crops, gene therapy, transgenic animals, ethics.",
      k={"tools": "Restriction enzymes (EcoRI), ligase, plasmid vectors, competent hosts.", "applications": "Bt cotton, Golden rice, recombinant insulin, gene therapy for ADA deficiency."},
      ex=[("What is a palindromic sequence?", "Sequence reading the same on both strands in 5′→3′ direction."), ("Enzyme for joining DNA?", "DNA ligase."), ("What does PCR do?", "Amplifies DNA."), ("Bt toxin comes from?", "Bacillus thuringiensis.")],
      et=[("Biotech", "Biopiracy", "Use of bio-resources without compensating the source country; patents like Basmati raised concerns.", ["ethics"], [], [])]),
    C("Ecology: Organisms, Populations, Ecosystem, Biodiversity and Environmental Issues", "Population attributes and growth, interactions, ecosystem structure and energy flow, ecological pyramids, biodiversity and conservation, pollution.",
      k={"growth_models": "Exponential (J-shaped) and logistic (S-shaped) growth.", "interactions": "Mutualism, competition, predation, parasitism, commensalism, amensalism.", "conservation": "In situ (national parks, biosphere reserves) and ex situ (zoos, seed banks)."},
      f={"Logistic growth": "dN/dt = rN(K − N)/K", "10% law": "About 10% of energy passes to the next trophic level"},
      ex=[("Pyramid of energy is always?", "Upright."), ("Example of mutualism?", "Lichens / mycorrhiza."), ("What is a biodiversity hotspot?", "Region with high endemism under threat."), ("Main greenhouse gas?", "CO₂.")],
      et=[("Ecology", "Ecosystem services", "Pollination, climate regulation and water purification are natural services worth enormous value.", ["services"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(12, "biology", "Biology", "ISC Biology Class XII (CISCE syllabus; Trueman / Nootan ISC texts)", CHAPTERS)
