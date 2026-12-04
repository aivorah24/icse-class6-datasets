#!/usr/bin/env python3
"""
Build ICSE Class 7 Computer Applications dataset.
Output: class7/computer_applications/ with JSON + CSV files.
Format matches Class 6 Computer Applications structure.
Based on ICSE Class 7 Computer Applications syllabus (Voyage / Selina).
"""

import json
import csv
import os

CHAPTERS = [
    {
        "id": 1,
        "title": "Computer Hardware Components",
        "definitions": {
            "Computer Hardware": "The physical, tangible parts of a computer system that can be seen and touched, e.g., monitor, keyboard, CPU, mouse.",
            "Motherboard": "The main circuit board of a computer that connects all components (CPU, RAM, storage, expansion cards) and allows them to communicate.",
            "CPU (Central Processing Unit)": "The brain of the computer that performs all calculations and executes instructions; consists of ALU, CU, and registers.",
            "ALU (Arithmetic Logic Unit)": "The part of the CPU that performs arithmetic (add, subtract) and logical (AND, OR, NOT) operations.",
            "CU (Control Unit)": "The part of the CPU that directs the operation of the processor, decoding instructions and controlling data flow.",
            "RAM (Random Access Memory)": "Volatile memory that stores data and programs currently in use; loses its content when power is turned off.",
            "ROM (Read Only Memory)": "Non-volatile memory that stores permanent instructions (like BIOS); content cannot be easily modified.",
            "Hard Disk Drive (HDD)": "A non-volatile storage device that uses magnetic platters to store data permanently.",
            "Solid State Drive (SSD)": "A non-volatile storage device that uses flash memory; faster and more durable than HDD.",
            "Expansion Card": "A circuit board that can be inserted into an expansion slot to add functionality (e.g., graphics card, sound card).",
            "Graphics Card (GPU)": "An expansion card that processes and renders images, video, and animations to the display.",
            "Sound Card": "An expansion card that processes audio input and output for the computer.",
            "Network Interface Card (NIC)": "A card that allows a computer to connect to a network (wired or wireless).",
            "Ribbon Cable": "A flat, multi-wire cable used to connect devices like hard drives and CD-ROMs to the motherboard.",
            "Power Supply Unit (PSU)": "A component that converts AC power from the outlet to DC power for the computer's internal components.",
            "Input Device": "A hardware device used to send data to a computer (e.g., keyboard, mouse, scanner, microphone).",
            "Output Device": "A hardware device that receives data from a computer and presents it (e.g., monitor, printer, speakers).",
            "Storage Device": "A device used to store data permanently (e.g., hard disk, SSD, USB drive, optical disc)."
        },
        "key_concepts": {
            "internal_vs_external": "Internal components are built into the computer (motherboard, CPU, RAM); external components are connected via ports (monitor, keyboard, printer).",
            "motherboard_role": "The motherboard is the main circuit board that connects and allows communication between all computer components.",
            "cpu_components": "CPU consists of ALU (arithmetic/logic), CU (control), and registers (temporary storage).",
            "ram_vs_rom": "RAM is volatile (loses data on power off) and read/write; ROM is non-volatile and read-only.",
            "hdd_vs_ssd": "HDD uses magnetic platters (slower, cheaper, larger); SSD uses flash memory (faster, more durable, expensive).",
            "expansion_slots": "Expansion slots on the motherboard allow adding cards (graphics, sound, network) to enhance functionality.",
            "input_output_devices": "Input devices send data to the computer; output devices present data from the computer.",
            "storage_hierarchy": "Storage from fastest to slowest: Registers → Cache → RAM → SSD → HDD → Optical/Backup."
        },
        "notable_figures": [
            "John von Neumann (1903-1957) - Developed the stored-program computer architecture used in modern computers",
            "Gordon Moore (1929-2023) - Co-founder of Intel, formulated Moore's Law (transistor count doubles every 2 years)",
            "Douglas Engelbart (1925-2013) - Invented the computer mouse",
            "Seymour Cray (1915-1996) - Father of supercomputing, designed the first commercial supercomputer"
        ],
        "important_events": [
            "1945 - John von Neumann describes the stored-program computer architecture",
            "1958 - Jack Kilby invents the integrated circuit",
            "1971 - Intel 4004, the first microprocessor, released",
            "1981 - IBM PC launched with Intel 8088 processor",
            "1984 - Apple Macintosh popularizes the GUI and mouse",
            "2000s - SSDs begin replacing HDDs in high-end computers"
        ],
        "worked_examples": [
            "Name the component that acts as the brain of the computer. Answer: CPU (Central Processing Unit).",
            "What is the difference between RAM and ROM? RAM is volatile and read/write; ROM is non-volatile and read-only.",
            "Name two input devices and two output devices. Answer: Input: keyboard, mouse. Output: monitor, printer.",
            "What is the role of the motherboard? It connects all components and allows them to communicate."
        ],
        "exercises": [
            {
                "question": "What is computer hardware? Give three examples.",
                "answer": "Physical parts of a computer; e.g., monitor, keyboard, CPU, mouse."
            },
            {
                "question": "What is the function of the CPU?",
                "answer": "It performs all calculations and executes instructions; it is the brain of the computer."
            },
            {
                "question": "What is the difference between RAM and ROM?",
                "answer": "RAM is volatile (loses data on power off) and read/write; ROM is non-volatile and read-only."
            },
            {
                "question": "Name the three main components of the CPU.",
                "answer": "ALU (Arithmetic Logic Unit), CU (Control Unit), and registers."
            },
            {
                "question": "What is the difference between HDD and SSD?",
                "answer": "HDD uses magnetic platters (slower, cheaper); SSD uses flash memory (faster, more durable)."
            },
            {
                "question": "What is a motherboard? What is its role?",
                "answer": "The main circuit board; it connects all components and allows them to communicate."
            },
            {
                "question": "Name two input devices and two output devices.",
                "answer": "Input: keyboard, mouse. Output: monitor, printer."
            },
            {
                "question": "What is an expansion card? Give two examples.",
                "answer": "A circuit board inserted into an expansion slot to add functionality; e.g., graphics card, sound card, NIC."
            },
            {
                "question": "What is the function of the Power Supply Unit (PSU)?",
                "answer": "It converts AC power from the outlet to DC power for the computer's internal components."
            },
            {
                "question": "What is a ribbon cable used for?",
                "answer": "To connect devices like hard drives and CD-ROMs to the motherboard."
            }
        ],
        "key_facts": [
            "The CPU is often called the 'brain' of the computer.",
            "RAM stands for Random Access Memory; it is volatile.",
            "ROM stands for Read Only Memory; it is non-volatile.",
            "Moore's Law states that transistor count on a chip doubles approximately every 2 years.",
            "The first microprocessor, Intel 4004, was released in 1971.",
            "SSDs are faster than HDDs because they have no moving parts.",
            "The motherboard contains the CPU socket, RAM slots, and expansion slots.",
            "A graphics card (GPU) is essential for gaming and video editing."
        ],
        "enriched_topics": [
            {
                "topic": "Inside the Computer Case",
                "sub_topic": "Understanding Internal Hardware Components",
                "detailed_content": "A computer case houses all internal components. The motherboard is the main circuit board connecting everything. The CPU (brain) sits in a socket on the motherboard and performs calculations. RAM sticks plug into memory slots for temporary data storage. The storage drive (HDD/SSD) holds data permanently. The PSU provides power to all components. Expansion cards (graphics, sound, network) plug into expansion slots to add functionality. Ribbon cables connect storage devices to the motherboard. Understanding these components helps in assembling, upgrading, and troubleshooting computers.",
                "key_concepts": [
                    "motherboard",
                    "CPU",
                    "RAM",
                    "storage",
                    "expansion cards",
                    "PSU"
                ],
                "formulas": [],
                "examples": [
                    "CPU socket: where the processor is installed",
                    "RAM slots: where memory sticks are inserted",
                    "Expansion slots: for graphics, sound, and network cards"
                ],
                "experiment": "Open an old computer case (with supervision) and identify the motherboard, CPU, RAM, storage drive, PSU, and expansion cards. Draw and label a diagram of the internal layout."
            }
        ]
    },
    {
        "id": 2,
        "title": "Number System: Introduction",
        "definitions": {
            "Number System": "A way of representing numbers using a set of digits or symbols; computers use different number systems for data representation.",
            "Binary Number System": "A base-2 number system using only two digits: 0 and 1; the language of computers.",
            "Decimal Number System": "A base-10 number system using digits 0-9; the number system humans use daily.",
            "Octal Number System": "A base-8 number system using digits 0-7; used as a shorthand for binary.",
            "Hexadecimal Number System": "A base-16 number system using digits 0-9 and letters A-F; used in computing for compact binary representation.",
            "Base (Radix)": "The number of unique digits used in a number system (e.g., binary = 2, decimal = 10, octal = 8, hexadecimal = 16).",
            "Bit (Binary Digit)": "The smallest unit of data in a computer; a single 0 or 1.",
            "Byte": "A group of 8 bits; the basic unit of data storage in computers.",
            "Nibble": "A group of 4 bits; half a byte.",
            "Most Significant Bit (MSB)": "The leftmost bit in a binary number, having the highest value.",
            "Least Significant Bit (LSB)": "The rightmost bit in a binary number, having the lowest value.",
            "Binary to Decimal Conversion": "Multiplying each binary digit by its place value (power of 2) and summing the results.",
            "Decimal to Binary Conversion": "Repeatedly dividing the decimal number by 2 and collecting remainders.",
            "ASCII (American Standard Code for Information Interchange)": "A character encoding standard that assigns a unique number (0-127) to each character."
        },
        "key_concepts": {
            "four_number_systems": "Binary (base 2), Decimal (base 10), Octal (base 8), and Hexadecimal (base 16).",
            "binary_digits": "Binary uses only 0 and 1; these represent off and on states in electronic circuits.",
            "bit_byte_nibble": "1 bit = 1 binary digit; 1 nibble = 4 bits; 1 byte = 8 bits.",
            "binary_to_decimal": "Multiply each bit by its place value (2^n) and sum; e.g., 1011 = 1×8 + 0×4 + 1×2 + 1×1 = 11.",
            "decimal_to_binary": "Repeatedly divide by 2 and collect remainders in reverse order; e.g., 11 = 1011.",
            "hexadecimal_digits": "Hex uses 0-9 and A-F (A=10, B=11, C=12, D=13, E=14, F=15).",
            "binary_hex_relationship": "Every 4 binary digits = 1 hexadecimal digit; e.g., 1111 = F, 1010 = A.",
            "data_sizes": "1 Byte = 8 bits, 1 KB = 1024 Bytes, 1 MB = 1024 KB, 1 GB = 1024 MB, 1 TB = 1024 GB."
        },
        "notable_figures": [
            "Gottfried Wilhelm Leibniz (1646-1716) - Developed the modern binary number system",
            "George Boole (1815-1864) - Developed Boolean algebra, the basis of digital logic",
            "Claude Shannon (1916-2001) - Father of information theory, applied Boolean algebra to circuits",
            "Frances Allen (1932-2020) - Pioneer in compiler optimization and computing"
        ],
        "important_events": [
            "1703 - Leibniz publishes his work on the binary number system",
            "1854 - George Boole publishes 'The Laws of Thought', founding Boolean algebra",
            "1937 - Claude Shannon's master's thesis applies Boolean algebra to digital circuits",
            "1963 - ASCII character encoding standard developed"
        ],
        "worked_examples": [
            "Convert binary 1011 to decimal. Answer: 1×8 + 0×4 + 1×2 + 1×1 = 11.",
            "Convert decimal 13 to binary. Answer: 13 ÷ 2 = 6 R1, 6 ÷ 2 = 3 R0, 3 ÷ 2 = 1 R1, 1 ÷ 2 = 0 R1 → 1101.",
            "How many bits are in 2 bytes? Answer: 2 × 8 = 16 bits.",
            "Convert binary 1111 to hexadecimal. Answer: 1111 = F."
        ],
        "exercises": [
            {
                "question": "What is a number system? Name the four types used in computing.",
                "answer": "A way of representing numbers; Binary (base 2), Decimal (base 10), Octal (base 8), Hexadecimal (base 16)."
            },
            {
                "question": "What is the base of the binary number system? Name its digits.",
                "answer": "Base 2; digits are 0 and 1."
            },
            {
                "question": "Convert binary 1010 to decimal.",
                "answer": "1×8 + 0×4 + 1×2 + 0×1 = 10."
            },
            {
                "question": "Convert decimal 15 to binary.",
                "answer": "15 ÷ 2 = 7 R1, 7 ÷ 2 = 3 R1, 3 ÷ 2 = 1 R1, 1 ÷ 2 = 0 R1 → 1111."
            },
            {
                "question": "How many bits are in 1 byte? How many in 3 bytes?",
                "answer": "1 byte = 8 bits; 3 bytes = 24 bits."
            },
            {
                "question": "What is a nibble? How many bits does it contain?",
                "answer": "A group of 4 bits; half a byte."
            },
            {
                "question": "What is the hexadecimal equivalent of binary 1111?",
                "answer": "F (15 in decimal)."
            },
            {
                "question": "What does ASCII stand for? What is its purpose?",
                "answer": "American Standard Code for Information Interchange; assigns unique numbers to characters."
            },
            {
                "question": "What is the difference between MSB and LSB?",
                "answer": "MSB is the leftmost bit (highest value); LSB is the rightmost bit (lowest value)."
            },
            {
                "question": "Convert decimal 8 to binary.",
                "answer": "8 ÷ 2 = 4 R0, 4 ÷ 2 = 2 R0, 2 ÷ 2 = 1 R0, 1 ÷ 2 = 0 R1 → 1000."
            }
        ],
        "key_facts": [
            "Binary is the language of computers; all data is stored as 0s and 1s.",
            "A bit is the smallest unit of data; a byte is 8 bits.",
            "Gottfried Leibniz developed the modern binary number system in 1703.",
            "George Boole's Boolean algebra is the foundation of digital logic.",
            "Hexadecimal is used because it is a compact way to represent binary.",
            "1 KB = 1024 bytes (not 1000) because computers use base 2.",
            "ASCII uses 7 bits to represent 128 characters (letters, numbers, symbols).",
            "The MSB has the highest place value; the LSB has the lowest."
        ],
        "enriched_topics": [
            {
                "topic": "Number System Conversions",
                "sub_topic": "Converting Between Binary, Decimal, Octal, and Hexadecimal",
                "detailed_content": "Number systems are essential in computing. To convert binary to decimal: multiply each bit by its place value (2^n) and sum. To convert decimal to binary: repeatedly divide by 2 and collect remainders in reverse. Binary to hex: group bits in 4s and convert each group. Hex to binary: convert each hex digit to 4 bits. Octal works similarly with groups of 3 bits. Understanding these conversions is crucial for programming, networking, and understanding how computers store and process data. Practice with various numbers to master the skill.",
                "key_concepts": [
                    "binary to decimal",
                    "decimal to binary",
                    "binary to hex",
                    "hex to binary",
                    "place value",
                    "data sizes"
                ],
                "formulas": [
                    "Binary to Decimal: sum of (bit × 2^position)",
                    "Decimal to Binary: repeated division by 2",
                    "1 Byte = 8 bits, 1 KB = 1024 B, 1 MB = 1024 KB"
                ],
                "examples": [
                    "1011 (binary) = 11 (decimal) = B (hex)",
                    "1101 (binary) = 13 (decimal) = D (hex)",
                    "15 (decimal) = 1111 (binary) = F (hex)"
                ],
                "experiment": "Create a conversion chart showing decimal numbers 0-15 with their binary, octal, and hexadecimal equivalents. Use it to practice conversions."
            }
        ]
    },
    {
        "id": 3,
        "title": "Computer Virus and Security",
        "definitions": {
            "Computer Virus": "A malicious program that replicates itself by modifying other programs or files and spreading to other computers.",
            "Malware (Malicious Software)": "Any software intentionally designed to cause damage to a computer, server, or network.",
            "Worm": "A type of malware that replicates itself and spreads across networks without human intervention.",
            "Trojan Horse": "Malware disguised as legitimate software; it does not self-replicate but creates backdoors for attackers.",
            "Spyware": "Malware that secretly monitors and collects information about a user's activities.",
            "Ransomware": "Malware that encrypts a victim's files and demands payment (ransom) for decryption.",
            "Adware": "Software that displays unwanted advertisements, often bundled with free programs.",
            "Boot Sector Virus": "A virus that infects the boot sector of a disk or the Master Boot Record (MBR) of a hard drive.",
            "Firewall": "A security system that monitors and controls incoming and outgoing network traffic based on rules.",
            "Antivirus Software": "A program that detects, prevents, and removes malware from a computer.",
            "Encryption": "The process of converting data into a code to prevent unauthorized access.",
            "Phishing": "A cyber attack that uses fraudulent emails or websites to trick users into revealing sensitive information.",
            "Backdoor": "A hidden method of bypassing normal authentication to access a system.",
            "Zero-day Exploit": "An attack that targets a previously unknown vulnerability before a patch is available."
        },
        "key_concepts": {
            "virus_types": "File infector, boot sector, macro, polymorphic, metamorphic, and ransomware viruses.",
            "virus_symptoms": "Slow performance, unexpected pop-ups, file corruption, program crashes, unusual network activity.",
            "virus_transmission": "Via email attachments, infected downloads, removable drives, network shares, and malicious websites.",
            "prevention_measures": "Use antivirus, keep software updated, avoid suspicious links/attachments, use firewall, backup data regularly.",
            "malware_vs_virus": "Malware is the umbrella term; a virus is a type of malware that self-replicates by modifying files.",
            "firewall_role": "A firewall blocks unauthorized access while permitting legitimate communication.",
            "antivirus_function": "Scans files for known virus signatures, quarantines threats, and removes malware.",
            "cyber_security_best_practices": "Strong passwords, two-factor authentication, regular updates, cautious browsing, data backup."
        },
        "notable_figures": [
            "Fred Cohen (1966-) - Coined the term 'computer virus' in 1983",
            "John von Neumann (1903-1957) - Theoretical foundation for self-replicating automata",
            "Kevin Mitnick (1963-2023) - Famous hacker turned security consultant",
            "Bruce Schneier (1963-) - Cryptographer and security expert, author of 'Applied Cryptography'"
        ],
        "important_events": [
            "1971 - Creeper, the first computer worm, appeared on ARPANET",
            "1983 - Fred Cohen coined the term 'computer virus'",
            "1986 - Brain, the first PC virus, created for MS-DOS",
            "2000 - ILOVEYOU worm infected millions of computers worldwide",
            "2017 - WannaCry ransomware attack affected 200,000+ computers in 150 countries",
            "2021 - SolarWinds supply chain attack compromised thousands of organizations"
        ],
        "worked_examples": [
            "What is the difference between a virus and a worm? A virus needs a host file to spread; a worm spreads independently across networks.",
            "Name two symptoms of a virus infection. Answer: Slow performance, unexpected pop-ups, file corruption.",
            "What is ransomware? Answer: Malware that encrypts files and demands payment for decryption.",
            "How can you prevent virus infection? Answer: Use antivirus, avoid suspicious links, keep software updated, backup data."
        ],
        "exercises": [
            {
                "question": "What is a computer virus? How does it spread?",
                "answer": "A malicious program that replicates by modifying files; spreads via email, downloads, removable drives, and networks."
            },
            {
                "question": "What is the difference between a virus and a worm?",
                "answer": "A virus needs a host file; a worm spreads independently across networks."
            },
            {
                "question": "What is a Trojan horse? How is it different from a virus?",
                "answer": "Malware disguised as legitimate software; it does not self-replicate but creates backdoors."
            },
            {
                "question": "Name three symptoms of a virus infection.",
                "answer": "Slow performance, unexpected pop-ups, file corruption, program crashes, unusual network activity."
            },
            {
                "question": "What is ransomware? Give one example.",
                "answer": "Malware that encrypts files and demands payment; e.g., WannaCry (2017)."
            },
            {
                "question": "What is a firewall? What is its purpose?",
                "answer": "A security system that monitors and controls network traffic based on rules."
            },
            {
                "question": "What is phishing? How can you avoid it?",
                "answer": "Fraudulent emails/websites tricking users into revealing sensitive info; avoid by verifying senders and not clicking suspicious links."
            },
            {
                "question": "Name two prevention measures against viruses.",
                "answer": "Use antivirus software, keep software updated, avoid suspicious links, use firewall, backup data."
            },
            {
                "question": "What is a boot sector virus?",
                "answer": "A virus that infects the boot sector of a disk or the Master Boot Record (MBR) of a hard drive."
            },
            {
                "question": "Who coined the term 'computer virus' and when?",
                "answer": "Fred Cohen in 1983."
            }
        ],
        "key_facts": [
            "The Creeper (1971) was the first computer worm, displayed 'I'm the creeper, catch me if you can!'",
            "The Brain virus (1986) was the first PC virus, created for MS-DOS.",
            "ILOVEYOU (2000) caused an estimated $10 billion in damage worldwide.",
            "WannaCry (2017) exploited a Windows vulnerability and affected 150+ countries.",
            "Antivirus software uses signature-based and heuristic detection methods.",
            "A firewall can be hardware-based, software-based, or both.",
            "Two-factor authentication adds an extra layer of security beyond passwords.",
            "Regular data backups are the best defense against ransomware."
        ],
        "enriched_topics": [
            {
                "topic": "Cyber Security and Virus Protection",
                "sub_topic": "Protecting Your Computer from Malware",
                "detailed_content": "Computer viruses and malware pose serious threats. Types include: viruses (self-replicating via files), worms (spread via networks), Trojans (disguised as legitimate software), spyware (monitors activities), ransomware (encrypts files for ransom), and adware (displays ads). Symptoms: slow performance, pop-ups, file corruption, crashes. Transmission: email attachments, downloads, removable drives, networks. Protection: install antivirus, keep software updated, use firewall, avoid suspicious links, enable two-factor authentication, backup data regularly. Best practices: strong unique passwords, cautious browsing, regular scans, and educating users about phishing. Cyber security is essential in the digital age.",
                "key_concepts": [
                    "virus types",
                    "malware",
                    "prevention",
                    "firewall",
                    "antivirus",
                    "cyber security"
                ],
                "formulas": [],
                "examples": [
                    "WannaCry (2017) - ransomware attack on 150+ countries",
                    "ILOVEYOU (2000) - worm that caused $10 billion damage",
                    "Brain (1986) - first PC virus for MS-DOS"
                ],
                "experiment": "Install free antivirus software on a computer. Run a full system scan and report the results. Research and list 5 tips for staying safe online."
            }
        ]
    },
    {
        "id": 4,
        "title": "Ethics and Safety Measures in Computing",
        "definitions": {
            "Computer Ethics": "The moral principles and standards that guide the use of computers and the internet.",
            "Cyberbullying": "The use of electronic communication to harass, threaten, or embarrass a person.",
            "Plagiarism": "The act of using someone else's work, ideas, or words without proper attribution.",
            "Copyright": "A legal right that gives the creator of an original work exclusive rights to its use and distribution.",
            "Intellectual Property (IP)": "Creations of the mind, such as inventions, literary works, designs, and symbols, protected by law.",
            "Privacy": "The right of an individual to control their personal information and how it is collected and used.",
            "Data Protection": "The practice of securing digital data from unauthorized access, corruption, or loss.",
            "Cyber Crime": "Criminal activities carried out using computers or the internet (e.g., hacking, fraud, identity theft).",
            "Identity Theft": "The fraudulent acquisition and use of another person's personal information for financial gain.",
            "Digital Footprint": "The trail of data you leave behind when using the internet (websites visited, posts, searches).",
            "Safe Browsing": "Practices that protect you from online threats while using the internet.",
            "Acceptable Use Policy (AUP)": "A set of rules that define how a computer system or network may be used.",
            "Two-Factor Authentication (2FA)": "A security process requiring two forms of identification to access an account.",
            "Phishing": "A cyber attack using fraudulent emails or websites to steal sensitive information."
        },
        "key_concepts": {
            "computer_ethics_principles": "Do not use computers to harm others, interfere with computer work, snoop, steal, or copy others' work.",
            "cyberbullying_prevention": "Do not bully online, save evidence, block bullies, report to trusted adults, and never share personal information.",
            "plagiarism_avoidance": "Always cite sources, use quotes for direct text, paraphrase properly, and use plagiarism checkers.",
            "copyright_laws": "Copyright protects original works; using copyrighted material without permission is illegal (piracy).",
            "privacy_protection": "Protect personal information, use strong passwords, adjust privacy settings, and be cautious about sharing online.",
            "safe_password_practices": "Use long, complex passwords (12+ characters), avoid personal info, use different passwords, and enable 2FA.",
            "cyber_crime_types": "Hacking, phishing, identity theft, online fraud, cyberbullying, distribution of malware.",
            "digital_citizenship": "Responsible, ethical, and safe use of technology; respecting others online and following rules."
        },
        "notable_figures": [
            "Tim Berners-Lee (1955-) - Invented the World Wide Web, advocates for internet privacy and openness",
            "Bruce Schneier (1963-) - Cryptographer and security expert, author of 'Secrets and Lies'",
            "Parisa Tabriz (1980-) - 'Security Princess' at Google, advocate for web security",
            "Mikko Hyppönen (1969-) - Finnish computer security expert, researcher of cyber crime"
        ],
        "important_events": [
            "1986 - Computer Fraud and Abuse Act (CFAA) passed in the USA",
            "2000 - UN Convention on Transnational Organized Crime includes cyber crime provisions",
            "2013 - Edward Snowden revelations about mass surveillance",
            "2018 - GDPR (General Data Protection Regulation) enforced in the European Union"
        ],
        "worked_examples": [
            "What is cyberbullying? Give one example. Answer: Harassment using electronic devices; e.g., sending threatening messages.",
            "What is plagiarism? How can you avoid it? Answer: Using someone's work without credit; avoid by citing sources.",
            "What is a digital footprint? Answer: The trail of data you leave online (websites, posts, searches).",
            "Name two safety measures for online shopping. Answer: Use secure websites (https), don't share card details on suspicious sites."
        ],
        "exercises": [
            {
                "question": "What are computer ethics? Give three principles.",
                "answer": "Moral principles for computer use; e.g., do not harm others, do not steal, do not plagiarize."
            },
            {
                "question": "What is cyberbullying? How can you prevent it?",
                "answer": "Harassment using electronic devices; prevent by not bullying, saving evidence, blocking, and reporting."
            },
            {
                "question": "What is plagiarism? How can you avoid it?",
                "answer": "Using someone's work without credit; avoid by citing sources, quoting, and paraphrasing."
            },
            {
                "question": "What is copyright? Why is it important?",
                "answer": "Legal right protecting original works; important to protect creators' rights and prevent piracy."
            },
            {
                "question": "What is a digital footprint? Why should you care?",
                "answer": "The trail of data you leave online; it can affect your reputation and privacy."
            },
            {
                "question": "Name three safety measures for creating strong passwords.",
                "answer": "Use 12+ characters, mix letters/numbers/symbols, avoid personal info, use different passwords, enable 2FA."
            },
            {
                "question": "What is identity theft? How can you prevent it?",
                "answer": "Fraudulent use of personal information; prevent by protecting personal data, using strong passwords, and monitoring accounts."
            },
            {
                "question": "What is two-factor authentication (2FA)?",
                "answer": "A security process requiring two forms of identification to access an account."
            },
            {
                "question": "What is the Information Technology (IT) Act?",
                "answer": "Indian law (2000, amended 2008) that deals with cyber crime and electronic commerce."
            },
            {
                "question": "What is safe browsing? Give two tips.",
                "answer": "Practices that protect from online threats; e.g., use https, don't click suspicious links, keep software updated."
            }
        ],
        "key_facts": [
            "The IT Act 2000 is India's primary law dealing with cyber crime and e-commerce.",
            "GDPR (2018) is the EU's strict data protection regulation with heavy fines for violations.",
            "Cyberbullying can lead to serious emotional harm and is illegal in many countries.",
            "A strong password should be at least 12 characters with letters, numbers, and symbols.",
            "Two-factor authentication adds an extra layer of security beyond passwords.",
            "Plagiarism is both an ethical violation and can have legal consequences (copyright infringement).",
            "Your digital footprint is permanent; think before you post online.",
            "Phishing emails often create a sense of urgency to trick you into acting quickly."
        ],
        "enriched_topics": [
            {
                "topic": "Digital Citizenship and Online Safety",
                "sub_topic": "Being Responsible and Safe in the Digital World",
                "detailed_content": "Digital citizenship means using technology responsibly, ethically, and safely. Key principles: (1) Respect - treat others with dignity online, do not cyberbully; (2) Privacy - protect your personal information, adjust privacy settings; (3) Security - use strong passwords, enable 2FA, keep software updated; (4) Integrity - do not plagiarize, respect copyright, do not spread misinformation; (5) Safety - be cautious with strangers, recognize phishing, report suspicious activity. Laws like the IT Act (India) and GDPR (EU) protect users. Best practices: think before posting, verify information, use secure connections, and report cyber crime. Being a good digital citizen creates a safer online environment for everyone.",
                "key_concepts": [
                    "computer ethics",
                    "cyberbullying",
                    "privacy",
                    "copyright",
                    "digital citizenship",
                    "online safety"
                ],
                "formulas": [],
                "examples": [
                    "IT Act 2000 - India's cyber crime law",
                    "GDPR 2018 - EU data protection regulation",
                    "Strong password: 12+ chars, mixed letters/numbers/symbols"
                ],
                "experiment": "Create a 'Digital Safety Checklist' with 10 rules for safe and ethical computer use. Share it with your classmates and discuss each rule."
            }
        ]
    },
    {
        "id": 5,
        "title": "Spreadsheet: Introduction and Basics",
        "definitions": {
            "Spreadsheet": "A computer application for organising, analysing, and storing data in tabular form (rows and columns).",
            "Worksheet": "A single page in a spreadsheet file, consisting of rows and columns.",
            "Workbook": "A file that contains one or more worksheets.",
            "Cell": "The intersection of a row and a column in a spreadsheet; the basic unit for entering data.",
            "Cell Address (Reference)": "The unique name of a cell, given by its column letter and row number (e.g., A1, B5).",
            "Row": "A horizontal line of cells in a spreadsheet, identified by a number (1, 2, 3, ...).",
            "Column": "A vertical line of cells in a spreadsheet, identified by a letter (A, B, C, ...).",
            "Range": "A group of contiguous cells, referred to by the first and last cell addresses (e.g., A1:C10).",
            "Data Type": "The kind of data in a cell: text (labels), numbers (values), or formulas.",
            "Formula": "An expression that calculates a value, starting with an equals sign (=), e.g., =A1+B1.",
            "Function": "A predefined formula that performs a specific calculation, e.g., SUM, AVERAGE, MAX.",
            "Cell Pointer (Active Cell)": "The currently selected cell, indicated by a highlighted border.",
            "AutoSum": "A feature that automatically inserts the SUM function for a selected range.",
            "Chart (Graph)": "A visual representation of spreadsheet data (e.g., bar chart, pie chart, line graph)."
        },
        "key_concepts": {
            "spreadsheet_software": "Common spreadsheet programs: Microsoft Excel, Google Sheets, LibreOffice Calc, Apache OpenOffice Calc.",
            "cell_addressing": "Cells are addressed by column letter + row number (e.g., C5 = column C, row 5).",
            "data_types_in_cells": "Text (left-aligned by default), Numbers (right-aligned by default), Formulas (start with =).",
            "formula_syntax": "Formulas start with =, use cell references and operators (+, -, *, /), e.g., =A1+B1*C2.",
            "common_functions": "SUM (add), AVERAGE (mean), MAX (largest), MIN (smallest), COUNT (count numbers), IF (conditional).",
            "relative_vs_absolute": "Relative references (A1) change when copied; absolute references ($A$1) stay fixed when copied.",
            "chart_types": "Bar chart (comparison), Pie chart (parts of whole), Line graph (trends over time), Column chart (comparison).",
            "spreadsheet_advantages": "Automatic calculations, data organisation, visual representation, what-if analysis, easy editing."
        },
        "notable_figures": [
            "Dan Bricklin (1951-) - Co-creator of VisiCalc, the first spreadsheet program (1979)",
            "Bob Frankston (1949-) - Co-creator of VisiCalc",
            "Mitch Kapor (1950-) - Creator of Lotus 1-2-3, a popular early spreadsheet",
            "Charles Simonyi (1948-) - Created Multiplan and Excel for Microsoft"
        ],
        "important_events": [
            "1979 - VisiCalc, the first spreadsheet, released for Apple II by Dan Bricklin and Bob Frankston",
            "1983 - Lotus 1-2-3 released, becoming the killer app for IBM PC",
            "1985 - Microsoft Excel first released for Macintosh",
            "1987 - Excel 2.0 for Windows helped establish spreadsheets on PCs",
            "2006 - Google Sheets launched as a free web-based spreadsheet"
        ],
        "worked_examples": [
            "What is the cell address for column B, row 10? Answer: B10.",
            "Write a formula to add the values in cells A1 and A2. Answer: =A1+A2.",
            "Write a function to find the sum of cells A1 to A10. Answer: =SUM(A1:A10).",
            "What is the difference between a formula and a function? A formula is user-written (=A1+B1); a function is predefined (=SUM(A1:A10))."
        ],
        "exercises": [
            {
                "question": "What is a spreadsheet? Name two spreadsheet software.",
                "answer": "An application for organising data in rows and columns; e.g., MS Excel, Google Sheets, LibreOffice Calc."
            },
            {
                "question": "What is a cell? How is it addressed?",
                "answer": "The intersection of a row and column; addressed by column letter + row number (e.g., A1, B5)."
            },
            {
                "question": "What is a range? Give an example.",
                "answer": "A group of contiguous cells; e.g., A1:C10 (from A1 to C10)."
            },
            {
                "question": "What is a formula? How does it start?",
                "answer": "An expression that calculates a value; starts with an equals sign (=), e.g., =A1+B1."
            },
            {
                "question": "Write a formula to find the average of cells A1 to A5.",
                "answer": "=AVERAGE(A1:A5)."
            },
            {
                "question": "What is the difference between a formula and a function?",
                "answer": "A formula is user-written (=A1+B1); a function is a predefined formula (=SUM(A1:A10))."
            },
            {
                "question": "Name four common spreadsheet functions.",
                "answer": "SUM, AVERAGE, MAX, MIN, COUNT, IF."
            },
            {
                "question": "What is the difference between relative and absolute cell references?",
                "answer": "Relative (A1) changes when copied; absolute ($A$1) stays fixed when copied."
            },
            {
                "question": "What is a chart? Name two types of charts.",
                "answer": "A visual representation of data; e.g., bar chart, pie chart, line graph."
            },
            {
                "question": "Write a function to find the largest value in cells B1 to B20.",
                "answer": "=MAX(B1:B20)."
            }
        ],
        "key_facts": [
            "VisiCalc (1979) was the first spreadsheet program, created for the Apple II.",
            "Lotus 1-2-3 (1983) was the killer app that drove IBM PC sales.",
            "Microsoft Excel is the most widely used spreadsheet software in the world.",
            "A cell address is the combination of column letter and row number (e.g., C5).",
            "Formulas always start with an equals sign (=).",
            "The SUM function adds a range of numbers; =SUM(A1:A10) adds A1 through A10.",
            "Charts help visualise data trends and comparisons.",
            "Google Sheets allows real-time collaboration on spreadsheets online."
        ],
        "enriched_topics": [
            {
                "topic": "Mastering Spreadsheet Functions",
                "sub_topic": "Using Formulas and Functions Effectively",
                "detailed_content": "Spreadsheets are powerful tools for data analysis. Key concepts: (1) Cell addressing - cells are named by column letter + row number (A1, B5); (2) Data types - text, numbers, formulas; (3) Formulas - start with =, use operators and cell references (=A1+B1); (4) Functions - predefined formulas (SUM, AVERAGE, MAX, MIN, COUNT, IF); (5) Relative vs absolute references - relative (A1) changes when copied, absolute ($A$1) stays fixed; (6) Charts - visual representation (bar, pie, line). Common functions: SUM (add), AVERAGE (mean), MAX/MIN (largest/smallest), COUNT (count numbers), IF (conditional). Practice creating spreadsheets with formulas, functions, and charts to analyse real data like grades, expenses, or inventory.",
                "key_concepts": [
                    "cell addressing",
                    "formulas",
                    "functions",
                    "relative vs absolute",
                    "charts",
                    "data types"
                ],
                "formulas": [
                    "SUM: =SUM(A1:A10)",
                    "AVERAGE: =AVERAGE(A1:A10)",
                    "MAX: =MAX(A1:A10)",
                    "MIN: =MIN(A1:A10)",
                    "COUNT: =COUNT(A1:A10)"
                ],
                "examples": [
                    "Add two cells: =A1+B1",
                    "Sum a range: =SUM(A1:A10)",
                    "Average: =AVERAGE(B1:B20)"
                ],
                "experiment": "Create a spreadsheet to track your weekly expenses. Use SUM to calculate total expenses and AVERAGE to find the daily average. Create a pie chart to show the distribution of expenses by category."
            }
        ]
    },
    {
        "id": 6,
        "title": "Database and DBMS: Introduction",
        "definitions": {
            "Database": "An organised collection of structured data, stored electronically and accessible by a DBMS.",
            "DBMS (Database Management System)": "Software that creates, manages, and provides access to databases (e.g., MySQL, Oracle, MS Access).",
            "Table": "A collection of related data in a database, organised in rows (records) and columns (fields).",
            "Record (Row/Tuple)": "A single entry in a table, containing all the data for one item (e.g., one student's details).",
            "Field (Column/Attribute)": "A single piece of data within a record (e.g., student's name, age, grade).",
            "Primary Key": "A field (or combination of fields) that uniquely identifies each record in a table.",
            "Secondary Key": "A field used for searching or sorting but not unique (e.g., city, date of birth).",
            "Query": "A request for data or an action to be performed on a database (e.g., find all students in Class 7).",
            "SQL (Structured Query Language)": "A standard language for managing and manipulating relational databases.",
            "Relational Database": "A database that stores data in tables with relationships between them (e.g., MySQL, PostgreSQL).",
            "Data Redundancy": "The duplication of data in a database, which can lead to inconsistency.",
            "Data Integrity": "The accuracy, consistency, and reliability of data in a database.",
            "Data Dictionary": "A description of the structure of a database (field names, types, sizes, constraints).",
            "Form": "A user-friendly interface for entering and viewing data in a database."
        },
        "key_concepts": {
            "database_benefits": "Reduced redundancy, improved data integrity, easy sharing, security, efficient querying, centralised management.",
            "dbms_functions": "Data definition (create tables), data manipulation (insert, update, delete), data querying (search), security, backup.",
            "table_structure": "Tables have rows (records) and columns (fields); each record is a unique entry.",
            "primary_key_role": "A primary key uniquely identifies each record; it cannot be null or duplicate (e.g., Student ID).",
            "relational_model": "Data is stored in tables with relationships (one-to-one, one-to-many, many-to-many).",
            "sql_basics": "SQL commands: SELECT (query), INSERT (add), UPDATE (modify), DELETE (remove), CREATE (make table).",
            "data_types": "Fields have data types: Text, Number, Date/Time, Boolean (Yes/No), Currency.",
            "database_vs_spreadsheet": "Databases handle large data, multiple users, complex queries; spreadsheets are for smaller datasets."
        },
        "notable_figures": [
            "Edgar F. Codd (1923-2003) - Invented the relational database model (1970)",
            "Charles Bachman (1924-2017) - Pioneer of database technology, Turing Award winner",
            "James Gray (1944-2007) - Pioneer of database transaction processing, Turing Award winner",
            "Michael Stonebraker (1943-) - Pioneer of relational database systems, Turing Award winner"
        ],
        "important_events": [
            "1970 - Edgar F. Codd publishes 'A Relational Model of Data', founding relational databases",
            "1974 - SQL developed at IBM by Donald Chamberlin and Raymond Boyce",
            "1979 - Oracle becomes the first commercially available relational DBMS",
            "1986 - SQL becomes an ANSI standard",
            "1995 - MySQL released as an open-source relational database"
        ],
        "worked_examples": [
            "What is a primary key? Give an example. Answer: A field that uniquely identifies each record; e.g., Student ID, Employee Number.",
            "What is the difference between a record and a field? A record is a row (all data for one item); a field is a column (one piece of data).",
            "Name two DBMS software. Answer: MySQL, Oracle, MS Access, PostgreSQL.",
            "What is SQL? Answer: Structured Query Language, used to manage and manipulate relational databases."
        ],
        "exercises": [
            {
                "question": "What is a database? Give two examples of DBMS.",
                "answer": "An organised collection of data; e.g., MySQL, Oracle, MS Access, PostgreSQL."
            },
            {
                "question": "What is a table in a database? What does it contain?",
                "answer": "A collection of related data in rows (records) and columns (fields)."
            },
            {
                "question": "What is the difference between a record and a field?",
                "answer": "A record is a row (all data for one item); a field is a column (one piece of data)."
            },
            {
                "question": "What is a primary key? Give an example.",
                "answer": "A field that uniquely identifies each record; e.g., Student ID, Employee Number."
            },
            {
                "question": "What is SQL? What is it used for?",
                "answer": "Structured Query Language; used to manage and manipulate relational databases."
            },
            {
                "question": "What is a query? Give an example.",
                "answer": "A request for data; e.g., 'Find all students in Class 7'."
            },
            {
                "question": "What are the benefits of using a DBMS?",
                "answer": "Reduced redundancy, data integrity, easy sharing, security, efficient querying, centralised management."
            },
            {
                "question": "What is data redundancy? Why is it a problem?",
                "answer": "Duplication of data; leads to inconsistency, wasted storage, and update anomalies."
            },
            {
                "question": "What is the difference between a database and a spreadsheet?",
                "answer": "Databases handle large data, multiple users, complex queries; spreadsheets are for smaller datasets."
            },
            {
                "question": "Name three SQL commands and their purposes.",
                "answer": "SELECT (query), INSERT (add), UPDATE (modify), DELETE (remove), CREATE (make table)."
            }
        ],
        "key_facts": [
            "Edgar F. Codd invented the relational database model in 1970.",
            "SQL was developed at IBM in 1974 by Donald Chamberlin and Raymond Boyce.",
            "Oracle (1979) was the first commercially available relational DBMS.",
            "A primary key cannot be null or duplicate; it uniquely identifies each record.",
            "MySQL is the most popular open-source relational database.",
            "Data integrity ensures accuracy and consistency of data in a database.",
            "Databases support multiple users accessing data simultaneously.",
            "SQL is the standard language for relational database management."
        ],
        "enriched_topics": [
            {
                "topic": "Relational Databases and SQL",
                "sub_topic": "Understanding Database Structure and Queries",
                "detailed_content": "Databases organise data for efficient storage and retrieval. A relational database stores data in tables with rows (records) and columns (fields). Key concepts: (1) Primary key - uniquely identifies each record (e.g., Student ID); (2) Relationships - tables are linked (one-to-one, one-to-many, many-to-many); (3) SQL - standard language for queries (SELECT, INSERT, UPDATE, DELETE); (4) Data integrity - accuracy and consistency; (5) DBMS - software that manages databases (MySQL, Oracle, MS Access). Benefits: reduced redundancy, data integrity, easy sharing, security, efficient querying. Databases are used in schools (student records), banks (accounts), hospitals (patients), and e-commerce (orders). Practice creating simple databases with tables, primary keys, and basic queries.",
                "key_concepts": [
                    "database",
                    "DBMS",
                    "table",
                    "primary key",
                    "SQL",
                    "relational model"
                ],
                "formulas": [
                    "SELECT: SELECT * FROM table_name",
                    "INSERT: INSERT INTO table_name VALUES (...)",
                    "UPDATE: UPDATE table_name SET field = value",
                    "DELETE: DELETE FROM table_name WHERE condition"
                ],
                "examples": [
                    "SELECT * FROM Students WHERE Class = '7A'",
                    "INSERT INTO Students (Name, Age, Class) VALUES ('Rahul', 12, '7A')",
                    "UPDATE Students SET Grade = 'A' WHERE Name = 'Rahul'"
                ],
                "experiment": "Create a simple database for a school library. Make a 'Books' table with fields: Book ID (primary key), Title, Author, Genre, Available (Yes/No). Add 5 records and write a query to find all available books."
            }
        ]
    },
    {
        "id": 7,
        "title": "HTML: Advanced Features",
        "definitions": {
            "HTML (Hypertext Markup Language)": "The standard markup language for creating web pages, using tags to structure content.",
            "Tag": "A keyword in HTML enclosed in angle brackets (e.g., <p>, <h1>, <a>) that defines an element.",
            "Element": "A complete HTML construct consisting of an opening tag, content, and a closing tag (e.g., <p>Text</p>).",
            "Attribute": "Additional information about an HTML element, specified in the opening tag (e.g., src, href, class).",
            "Hypertext": "Text that contains links to other texts or resources, the foundation of the World Wide Web.",
            "Hyperlink (Link)": "A reference to a web resource, created using the <a> (anchor) tag with the href attribute.",
            "Anchor Tag": "The <a> tag used to create hyperlinks; e.g., <a href='https://example.com'>Click here</a>.",
            "Image Tag": "The <img> tag used to embed images; e.g., <img src='photo.jpg' alt='Description'>.",
            "Alt Attribute": "Alternative text for an image, displayed if the image cannot be loaded (for accessibility).",
            "Ordered List": "A numbered list created with <ol> and <li> tags.",
            "Unordered List": "A bulleted list created with <ul> and <li> tags.",
            "Table": "A grid of rows and columns created with <table>, <tr>, <td>, and <th> tags.",
            "Heading Tags": "Tags for headings: <h1> (largest) to <h6> (smallest).",
            "Paragraph Tag": "The <p> tag used to define a paragraph of text."
        },
        "key_concepts": {
            "html_structure": "Basic structure: <!DOCTYPE html>, <html>, <head> (metadata), <body> (visible content).",
            "heading_tags": "Six levels of headings: <h1> (most important) to <h6> (least important).",
            "paragraph_tag": "The <p> tag defines a paragraph; text between <p> and </p> is displayed as a block.",
            "hyperlink_creation": "Use <a href='URL'>link text</a> to create a hyperlink; href specifies the destination.",
            "image_embedding": "Use <img src='image.jpg' alt='description'>; img is a self-closing tag (no closing tag).",
            "list_types": "Ordered (<ol>) for numbered lists, Unordered (<ul>) for bulleted lists; both use <li> for items.",
            "table_structure": "Tables use <table> (container), <tr> (row), <td> (data cell), <th> (header cell).",
            "html_attributes": "Attributes provide extra info: href (link), src (image), alt (alt text), class (CSS class), id (unique identifier)."
        },
        "notable_figures": [
            "Tim Berners-Lee (1955-) - Invented HTML and the World Wide Web in 1989-1991",
            "Robert Cailliau (1952-) - Co-developer of the World Wide Web with Tim Berners-Lee",
            "Dan Connolly (1960-) - Co-author of the HTML specification",
            "Marc Andreessen (1971-) - Created Mosaic, the first popular web browser"
        ],
        "important_events": [
            "1989 - Tim Berners-Lee proposes the World Wide Web at CERN",
            "1991 - HTML first described publicly by Tim Berners-Lee",
            "1993 - Mosaic, the first graphical web browser, released",
            "1995 - HTML 2.0 published as the first official HTML standard",
            "1997 - HTML 4.0 published, adding CSS support",
            "2014 - HTML5 published, adding multimedia and semantic elements"
        ],
        "worked_examples": [
            "Write HTML to create a hyperlink to 'https://google.com' with text 'Visit Google'. Answer: <a href='https://google.com'>Visit Google</a>.",
            "Write HTML to insert an image 'photo.jpg' with alt text 'My Photo'. Answer: <img src='photo.jpg' alt='My Photo'>.",
            "Write HTML for an unordered list of three fruits. Answer: <ul><li>Apple</li><li>Banana</li><li>Orange</li></ul>.",
            "What is the difference between <h1> and <h6>? <h1> is the largest/most important heading; <h6> is the smallest/least important."
        ],
        "exercises": [
            {
                "question": "What does HTML stand for? Who invented it?",
                "answer": "Hypertext Markup Language; invented by Tim Berners-Lee in 1989-1991."
            },
            {
                "question": "What is a tag in HTML? Give two examples.",
                "answer": "A keyword in angle brackets; e.g., <p>, <h1>, <a>, <img>."
            },
            {
                "question": "Write HTML to create a heading 'Welcome' (largest size).",
                "answer": "<h1>Welcome</h1>."
            },
            {
                "question": "Write HTML to create a hyperlink to 'https://example.com' with text 'Click here'.",
                "answer": "<a href='https://example.com'>Click here</a>."
            },
            {
                "question": "Write HTML to insert an image 'logo.png' with alt text 'Company Logo'.",
                "answer": "<img src='logo.png' alt='Company Logo'>."
            },
            {
                "question": "What is the difference between an ordered and unordered list?",
                "answer": "Ordered (<ol>) is numbered; unordered (<ul>) is bulleted."
            },
            {
                "question": "Write HTML for an ordered list of three colours.",
                "answer": "<ol><li>Red</li><li>Green</li><li>Blue</li></ol>."
            },
            {
                "question": "What are the tags used to create a table? Name four.",
                "answer": "<table> (container), <tr> (row), <td> (data cell), <th> (header cell)."
            },
            {
                "question": "What is the purpose of the alt attribute in an image tag?",
                "answer": "It provides alternative text for accessibility and is shown if the image cannot be loaded."
            },
            {
                "question": "What is the basic structure of an HTML document?",
                "answer": "<!DOCTYPE html>, <html>, <head> (metadata), <body> (visible content)."
            }
        ],
        "key_facts": [
            "Tim Berners-Lee invented HTML and the World Wide Web at CERN in 1989-1991.",
            "HTML uses tags enclosed in angle brackets (e.g., <p>, <h1>, <a>).",
            "There are 6 heading tags: <h1> (largest) to <h6> (smallest).",
            "The <a> (anchor) tag creates hyperlinks with the href attribute.",
            "The <img> tag is self-closing (no closing tag needed).",
            "The alt attribute in images is important for accessibility.",
            "HTML5 (2014) added multimedia, semantic elements, and better structure.",
            "Mosaic (1993) was the first popular graphical web browser."
        ],
        "enriched_topics": [
            {
                "topic": "Building Web Pages with HTML",
                "sub_topic": "Advanced HTML Tags and Structure",
                "detailed_content": "HTML is the foundation of web pages. Advanced features include: (1) Hyperlinks - <a href='URL'>text</a> connects pages; (2) Images - <img src='file' alt='text'> embeds pictures; (3) Lists - <ol> (numbered) and <ul> (bulleted) with <li> items; (4) Tables - <table>, <tr>, <td>, <th> create grids; (5) Headings - <h1> to <h6> for different heading sizes; (6) Attributes - provide extra info (href, src, alt, class, id). HTML5 added semantic elements (<header>, <nav>, <main>, <footer>) for better structure. Best practices: use semantic tags, add alt text to images, validate HTML, and ensure accessibility. Practice by creating web pages with links, images, lists, and tables.",
                "key_concepts": [
                    "hyperlinks",
                    "images",
                    "lists",
                    "tables",
                    "headings",
                    "HTML5"
                ],
                "formulas": [
                    "Link: <a href='URL'>text</a>",
                    "Image: <img src='file' alt='text'>",
                    "List: <ul><li>item</li></ul> or <ol><li>item</li></ol>",
                    "Table: <table><tr><td>cell</td></tr></table>"
                ],
                "examples": [
                    "Link: <a href='https://google.com'>Visit Google</a>",
                    "Image: <img src='photo.jpg' alt='My Photo'>",
                    "Table: <table><tr><th>Name</th></tr><tr><td>Rahul</td></tr></table>"
                ],
                "experiment": "Create a personal web page with HTML. Include a heading, a paragraph about yourself, a hyperlink to your favourite website, an image, and an ordered list of your hobbies. Open it in a browser to see the result."
            }
        ]
    },
    {
        "id": 8,
        "title": "Internet and Web Technologies",
        "definitions": {
            "Internet": "A global network of interconnected computers that communicate using standard protocols (TCP/IP).",
            "Web (World Wide Web)": "A system of interlinked hypertext documents accessed via the internet using browsers.",
            "Browser": "Software used to access and view web pages (e.g., Chrome, Firefox, Safari, Edge).",
            "URL (Uniform Resource Locator)": "The address of a web resource on the internet (e.g., https://www.google.com).",
            "HTTP (Hypertext Transfer Protocol)": "The protocol used for transmitting web pages over the internet.",
            "HTTPS (HTTP Secure)": "A secure version of HTTP that encrypts data between the browser and server.",
            "IP Address (Internet Protocol Address)": "A unique numerical label assigned to each device on a network (e.g., 192.168.1.1).",
            "Domain Name": "A human-readable address for a website (e.g., google.com) that maps to an IP address.",
            "DNS (Domain Name System)": "The system that translates domain names into IP addresses.",
            "Search Engine": "A website that helps find information on the internet (e.g., Google, Bing, Yahoo).",
            "ISP (Internet Service Provider)": "A company that provides internet access (e.g., Airtel, Jio, Comcast).",
            "Wi-Fi (Wireless Fidelity)": "A technology that allows devices to connect to the internet wirelessly.",
            "Cloud Computing": "Delivery of computing services (storage, processing) over the internet.",
            "Download/Upload": "Download = transferring data from the internet to your device; Upload = transferring from your device to the internet."
        },
        "key_concepts": {
            "internet_vs_web": "The internet is the global network; the Web is a service on the internet (websites accessed via browsers).",
            "how_browsers_work": "Browsers send HTTP requests to servers, which respond with web pages (HTML, CSS, JavaScript).",
            "url_structure": "URL = protocol (https) + domain (www.google.com) + path (/search) + query (?q=term).",
            "http_vs_https": "HTTP is unencrypted; HTTPS encrypts data for security (used for banking, shopping).",
            "ip_vs_domain": "IP addresses are numerical (192.168.1.1); domain names are human-readable (google.com). DNS translates between them.",
            "search_engine_function": "Search engines crawl, index, and rank web pages; users search by entering keywords.",
            "internet_services": "Web browsing, email, file transfer (FTP), instant messaging, video streaming, cloud storage.",
            "online_safety": "Use strong passwords, enable 2FA, avoid suspicious links, use HTTPS, keep software updated, be cautious with personal info."
        },
        "notable_figures": [
            "Vint Cerf (1943-) - Co-designer of TCP/IP, 'Father of the Internet'",
            "Bob Kahn (1938-) - Co-designer of TCP/IP protocol suite",
            "Tim Berners-Lee (1955-) - Invented the World Wide Web (1989-1991)",
            "Marc Andreessen (1971-) - Created Mosaic, the first popular web browser"
        ],
        "important_events": [
            "1969 - ARPANET, the precursor to the internet, established",
            "1983 - TCP/IP protocol adopted, marking the birth of the modern internet",
            "1989 - Tim Berners-Lee proposes the World Wide Web at CERN",
            "1991 - World Wide Web made publicly available",
            "1993 - Mosaic, the first graphical web browser, released",
            "1998 - Google search engine founded by Larry Page and Sergey Brin"
        ],
        "worked_examples": [
            "What is the difference between the internet and the Web? Answer: The internet is the global network; the Web is a service (websites) on the internet.",
            "What does URL stand for? Give an example. Answer: Uniform Resource Locator; e.g., https://www.google.com.",
            "What is the difference between HTTP and HTTPS? Answer: HTTP is unencrypted; HTTPS encrypts data for security.",
            "What is DNS? What is its purpose? Answer: Domain Name System; translates domain names (google.com) to IP addresses."
        ],
        "exercises": [
            {
                "question": "What is the internet? How is it different from the Web?",
                "answer": "The internet is a global network of computers; the Web is a service (websites) on the internet."
            },
            {
                "question": "What is a browser? Name three browsers.",
                "answer": "Software to access web pages; e.g., Chrome, Firefox, Safari, Edge."
            },
            {
                "question": "What does URL stand for? Give an example.",
                "answer": "Uniform Resource Locator; e.g., https://www.google.com."
            },
            {
                "question": "What is the difference between HTTP and HTTPS?",
                "answer": "HTTP is unencrypted; HTTPS encrypts data for security (used for banking, shopping)."
            },
            {
                "question": "What is an IP address? What is a domain name?",
                "answer": "IP address = unique numerical label (192.168.1.1); domain name = human-readable address (google.com)."
            },
            {
                "question": "What is DNS? What is its purpose?",
                "answer": "Domain Name System; translates domain names to IP addresses."
            },
            {
                "question": "What is a search engine? Name two.",
                "answer": "A website that helps find information; e.g., Google, Bing, Yahoo."
            },
            {
                "question": "What is an ISP? Give two examples.",
                "answer": "Internet Service Provider; e.g., Airtel, Jio, Comcast."
            },
            {
                "question": "What is the difference between download and upload?",
                "answer": "Download = data from internet to your device; Upload = data from your device to the internet."
            },
            {
                "question": "Name three online safety measures.",
                "answer": "Use strong passwords, enable 2FA, avoid suspicious links, use HTTPS, keep software updated."
            }
        ],
        "key_facts": [
            "ARPANET (1969) was the precursor to the modern internet.",
            "TCP/IP (1983) is the fundamental protocol of the internet.",
            "Tim Berners-Lee invented the World Wide Web in 1989-1991.",
            "Google was founded in 1998 by Larry Page and Sergey Brin.",
            "HTTPS encrypts data using SSL/TLS for secure communication.",
            "DNS translates human-readable domain names to numerical IP addresses.",
            "The internet connects billions of devices worldwide.",
            "Cloud computing allows accessing data and services over the internet."
        ],
        "enriched_topics": [
            {
                "topic": "How the Internet Works",
                "sub_topic": "Understanding Networks, Protocols, and the Web",
                "detailed_content": "The internet is a global network of interconnected computers. Key concepts: (1) Internet vs Web - the internet is the network; the Web is a service (websites) on it; (2) Browsers - software to access web pages (Chrome, Firefox, Safari); (3) URL - address of a web resource (https://www.google.com); (4) HTTP/HTTPS - protocols for transmitting web pages (HTTPS is secure); (5) IP address - unique numerical label (192.168.1.1); (6) Domain name - human-readable address (google.com); (7) DNS - translates domain names to IP addresses; (8) Search engines - help find information (Google, Bing). The internet uses TCP/IP protocol. Data travels as packets through routers and cables. Best practices: use strong passwords, enable 2FA, avoid suspicious links, use HTTPS, and keep software updated. Understanding these concepts helps you use the internet safely and effectively.",
                "key_concepts": [
                    "internet vs web",
                    "browser",
                    "URL",
                    "HTTP/HTTPS",
                    "IP address",
                    "DNS"
                ],
                "formulas": [],
                "examples": [
                    "URL: https://www.google.com/search?q=computer",
                    "IP address: 192.168.1.1",
                    "Domain: google.com maps to IP 142.250.80.46"
                ],
                "experiment": "Open a command prompt and type 'nslookup google.com' to see the IP address of google.com. Then type 'ping google.com' to see the response time. Research how DNS works and draw a diagram showing the process."
            }
        ]
    }
]


def build_rag_rows(chapters):
    """Convert chapters to RAG CSV rows."""
    rows = []
    for ch in chapters:
        # Definitions
        for term, definition in ch['definitions'].items():
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Definition: {term}',
                'detailed_content': definition,
                'key_concepts': term,
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Key Concepts
        for concept, content in ch['key_concepts'].items():
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Key Concept: {concept.replace("_", " ").title()}',
                'detailed_content': content,
                'key_concepts': concept,
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Worked Examples
        for i, example in enumerate(ch['worked_examples'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Worked Example {i}',
                'detailed_content': example,
                'key_concepts': '',
                'formulas': '',
                'examples': example,
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Exercises
        for i, ex in enumerate(ch['exercises'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Exercise {i}',
                'detailed_content': f"Q: {ex['question']}\nA: {ex['answer']}",
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': ''
            })
        # Key Facts
        for i, fact in enumerate(ch['key_facts'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Key Fact {i}',
                'detailed_content': fact,
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': '',
                'key_facts': fact
            })
        # Notable Figures
        for i, figure in enumerate(ch['notable_figures'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Notable Figure {i}',
                'detailed_content': figure,
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': figure,
                'important_events': '',
                'key_facts': ''
            })
        # Important Events
        for i, event in enumerate(ch['important_events'], 1):
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f'Important Event {i}',
                'detailed_content': event,
                'key_concepts': '',
                'formulas': '',
                'examples': '',
                'experiment': '',
                'notable_figures': '',
                'important_events': event,
                'key_facts': ''
            })
    return rows


def build_enriched_rows(chapters):
    """Convert enriched topics to enriched RAG CSV rows."""
    rows = []
    for ch in chapters:
        for topic in ch['enriched_topics']:
            rows.append({
                'chapter': ch['id'],
                'topic': ch['title'],
                'sub_topic': f"{topic['topic']}: {topic['sub_topic']}",
                'detailed_content': topic['detailed_content'],
                'key_concepts': '; '.join(topic['key_concepts']),
                'formulas': '; '.join(topic['formulas']) if topic['formulas'] else '',
                'examples': '; '.join(topic['examples']) if topic['examples'] else '',
                'experiment': topic['experiment']
            })
    return rows


def main():
    output_dir = 'class7/computer_applications'
    os.makedirs(output_dir, exist_ok=True)

    # Build complete JSON
    complete = {
        'metadata': {
            'board': 'ICSE',
            'class': 7,
            'subject': 'Computer Applications',
            'textbook': 'ICSE Computer Applications - 7 (Voyage / Selina)',
            'academic_year': '2026-27',
            'data_type': 'complete_chapter_content',
            'total_chapters': len(CHAPTERS),
            'description': 'Exhaustive chapter-level content with definitions, key concepts, examples, exercises, and enriched topics for ICSE Class 7 Computer Applications RAG system',
            'enriched_topics_added': sum(len(ch['enriched_topics']) for ch in CHAPTERS),
            'enrichment_date': '2026-12-03'
        },
        'chapters': CHAPTERS
    }

    json_path = os.path.join(output_dir, 'icse_class7_computer_applications_complete.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(complete, f, indent=2, ensure_ascii=False)
    print(f'Created: {json_path} ({os.path.getsize(json_path) // 1024} KB)')

    # Build and write RAG CSV
    rag_rows = build_rag_rows(CHAPTERS)
    rag_csv_path = os.path.join(output_dir, 'icse_class7_computer_applications_rag.csv')
    fieldnames = ['chapter', 'topic', 'sub_topic', 'detailed_content', 'key_concepts',
                  'formulas', 'examples', 'experiment', 'notable_figures',
                  'important_events', 'key_facts']
    with open(rag_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rag_rows)
    print(f'Created: {rag_csv_path} ({len(rag_rows)} rows)')

    # Build and write enriched RAG CSV
    enriched_rows = build_enriched_rows(CHAPTERS)
    enriched_csv_path = os.path.join(output_dir, 'icse_class7_computer_applications_enriched_rag.csv')
    enriched_fieldnames = ['chapter', 'topic', 'sub_topic', 'detailed_content',
                           'key_concepts', 'formulas', 'examples', 'experiment']
    with open(enriched_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=enriched_fieldnames)
        writer.writeheader()
        writer.writerows(enriched_rows)
    print(f'Created: {enriched_csv_path} ({len(enriched_rows)} rows)')

    # Summary
    print()
    print('=== CLASS 7 COMPUTER APPLICATIONS DATASET SUMMARY (PART 1) ===')
    for ch in CHAPTERS:
        defs = len(ch['definitions'])
        enrich = len(ch['enriched_topics'])
        print(f"  {ch['id']}. {ch['title'][:55]:58s} ({defs} defs, {enrich} enriched)")
    print(f"\nTotal so far: {len(CHAPTERS)} chapters, {len(rag_rows)} RAG rows, {len(enriched_rows)} enriched rows")


if __name__ == '__main__':
    main()
