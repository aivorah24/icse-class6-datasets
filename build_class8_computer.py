#!/usr/bin/env python3
"""
Build ICSE Class 8 Computer Applications dataset in the same format as Class 6/7/8 Biology & Chemistry.
Generates:
  - class8/computer_applications/icse_class8_computer_applications_complete.json
  - class8/computer_applications/icse_class8_computer_applications_rag.csv
  - class8/computer_applications/icse_class8_computer_applications_enriched_rag.csv

ICSE Class 8 Computer Applications Chapters:
1. Operating System and Graphical User Interface
2. Spreadsheets - Functions and Charts
3. Flowcharts and Algorithms
4. Computer Networks
5. Program Coding (Programming)
6. Application Development
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets-main/class8/computer_applications")
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    {
        "id": 1,
        "title": "Operating System and Graphical User Interface",
        "definitions": {
            "Operating System (OS)": "System software that manages computer hardware and software resources and provides common services for computer programs. It acts as an interface between the user and the computer hardware.",
            "System Software": "Software designed to run the computer's hardware and application programs (e.g., operating systems, device drivers, utilities).",
            "Application Software": "Programs designed to perform specific tasks for the user (e.g., word processors, browsers, games).",
            "Graphical User Interface (GUI)": "A visual way of interacting with a computer using icons, windows, menus, and pointers (mouse) instead of text commands.",
            "Command Line Interface (CLI)": "A text-based interface where the user types commands to interact with the computer (e.g., DOS prompt, Terminal).",
            "Booting": "The process of starting or restarting a computer, during which the OS is loaded into memory.",
            "Cold Boot": "Starting a computer from a completely powered-off state.",
            "Warm Boot": "Restarting a computer that is already on (using Restart option or Ctrl+Alt+Del).",
            "Kernel": "The core part of the operating system that manages the computer's resources (CPU, memory, devices).",
            "Shell": "The interface between the user and the kernel; it accepts and interprets user commands.",
            "Device Driver": "A program that allows the OS to communicate with a specific hardware device (e.g., printer driver, graphics driver).",
            "File System": "The method by which an OS organises and stores files on a storage device (e.g., NTFS, FAT32, ext4).",
            "Multitasking": "The ability of an OS to run multiple programs (tasks) simultaneously by sharing CPU time.",
            "Multi-user": "An OS feature that allows multiple users to use the computer system at the same time with separate accounts.",
            "Desktop": "The main screen area of a GUI showing icons, taskbar, and open windows.",
            "Icon": "A small picture on the screen that represents a file, folder, program, or command.",
            "Taskbar": "The bar (usually at the bottom of the screen) showing the Start button, open programs, and system tray.",
            "Menu": "A list of options or commands displayed when clicked (e.g., Start menu, context menu).",
            "Pointer/Cursor": "The on-screen indicator (arrow) controlled by the mouse, showing where actions will take place.",
            "Memory Management": "The OS function that allocates and tracks RAM usage for running programs."
        },
        "key_concepts": {
            "os_functions": "The OS performs: (1) Process management (runs programs), (2) Memory management (allocates RAM), (3) File management (organises files), (4) Device management (controls hardware via drivers), (5) Security (user accounts, permissions), (6) User interface (GUI/CLI).",
            "os_types": "Single-user single-task (MS-DOS), single-user multi-task (Windows, macOS), multi-user (Linux, Unix). By interface: GUI (Windows, macOS), CLI (DOS, Terminal).",
            "popular_oss": "Windows (Microsoft), macOS (Apple), Linux (open-source, many distributions: Ubuntu, Fedora), Android (mobile, Linux-based), iOS (Apple mobile), Chrome OS (Google).",
            "booting_process": "Cold boot: power on → BIOS/UEFI checks hardware (POST) → bootloader loads OS from disk → OS loads into RAM → desktop appears. Warm boot: restart without powering off.",
            "gui_components": "Desktop (background), Icons (shortcuts), Windows (application areas), Taskbar (task switching), Start Menu (program launcher), Mouse pointers, Menus, Dialog boxes.",
            "gui_vs_cli": "GUI: visual, easy to learn, uses mouse, slower, more resources. CLI: text-based, faster for experts, keyboard-only, fewer resources, powerful scripting.",
            "file_management": "The OS organises data in a hierarchical structure: Drive → Folder (Directory) → Subfolder → File. Operations: create, rename, copy, move, delete, search. Files have names and extensions (e.g., report.docx — .docx is the extension).",
            "memory_management": "The OS allocates RAM to programs when they run and frees it when they close. It uses virtual memory (part of hard disk as extended RAM) when physical RAM is full. Prevents programs from interfering with each other.",
            "process_scheduling": "The OS decides which program gets CPU time and for how long. In multitasking, the CPU switches rapidly between programs (time-sharing), giving the illusion of simultaneous execution.",
            "device_management": "The OS communicates with hardware through device drivers. When a device is connected, the OS detects it (plug and play) and loads the appropriate driver. The OS handles input/output operations.",
            "user_accounts": "Multi-user OS allows separate accounts with usernames, passwords, and permissions. Each user has their own files, settings, and desktop. Admin accounts have full control; standard accounts have limited access.",
            "virtual_memory": "When RAM is full, the OS uses a portion of the hard disk (swap file/page file) as temporary RAM. This allows more programs to run but is slower than physical RAM.",
            "os_loading": "The OS is stored on the hard disk (or SSD). During boot, it is copied into RAM because the CPU can only execute instructions from RAM. The OS stays in RAM until the computer is shut down."
        },
        "notable_figures": [
            "Grace Hopper (1906-1992) — pioneer of computer programming, developed the first compiler, popularised the term 'debugging'",
            "Tim Berners-Lee (1955-) — invented the World Wide Web (1989), enabling GUI-based internet browsing",
            "Bill Gates (1955-) — co-founded Microsoft, developed MS-DOS and Windows operating systems"
        ],
        "important_events": [
            "1964 — IBM developed the first operating system (OS/360) for mainframes",
            "1975 — Microsoft founded; developed MS-DOS (1981) for IBM PCs",
            "1984 — Apple released the Macintosh, popularising the GUI",
            "1985 — Microsoft released Windows 1.0, bringing GUI to PCs"
        ],
        "worked_examples": [
            {"topic": "OS functions", "question": "What are the main functions of an operating system?", "answer": "The main functions are: process management (running programs), memory management (allocating RAM), file management (organising files), device management (controlling hardware), security (user accounts), and providing a user interface (GUI/CLI)."},
            {"topic": "Booting", "question": "What is the difference between cold boot and warm boot?", "answer": "Cold boot: starting the computer from a completely powered-off state (pressing the power button). Warm boot: restarting a computer that is already on (using the Restart option or Ctrl+Alt+Del)."},
            {"topic": "GUI", "question": "What is a GUI? Name four components of a GUI.", "answer": "GUI (Graphical User Interface) is a visual way to interact with a computer using icons, windows, and menus instead of text commands. Components: desktop, icons, windows, taskbar, mouse pointer, menus."},
            {"topic": "File management", "question": "What is a file extension? Give two examples.", "answer": "A file extension is the suffix after the dot in a filename that indicates the file type. Examples: .docx (Word document), .jpg (image), .mp3 (audio), .pdf (document)."}
        ],
        "exercises": [
            {"question": "Define an operating system. State its four main functions.", "answer": "An OS is system software that manages computer hardware and software resources. Functions: process management, memory management, file management, device management (also security and user interface)."},
            {"question": "Differentiate between GUI and CLI.", "answer": "GUI: visual interface using icons, windows, mouse; easy to learn, slower, more resources. CLI: text-based, keyboard commands; fast for experts, fewer resources, powerful scripting."},
            {"question": "What is booting? Differentiate between cold boot and warm boot.", "answer": "Booting is the process of starting a computer and loading the OS. Cold boot: from powered-off state. Warm boot: restarting a computer that is already on."},
            {"question": "Name four popular operating systems and their developers.", "answer": "Windows (Microsoft), macOS (Apple), Linux (open-source community), Android (Google), iOS (Apple), Chrome OS (Google)."},
            {"question": "What is the role of a device driver?", "answer": "A device driver is a program that allows the OS to communicate with a specific hardware device (e.g., printer, graphics card). It translates OS commands into device-specific instructions."},
            {"question": "Explain the file system hierarchy with an example.", "answer": "The OS organises data hierarchically: Drive (C:) → Folder (Documents) → Subfolder (Reports) → File (essay.docx). This structure helps organise and locate files."},
            {"question": "What is multitasking? Give an example.", "answer": "Multitasking is the ability to run multiple programs simultaneously by sharing CPU time. Example: listening to music while typing a document and browsing the web."},
            {"question": "What is virtual memory? Why is it used?", "answer": "Virtual memory is a portion of the hard disk used as extended RAM when physical RAM is full. It allows more programs to run but is slower than physical RAM."},
            {"question": "What happens during the booting process? List the steps.", "answer": "Power on → BIOS/UEFI performs POST (hardware check) → bootloader loads OS from disk → OS loads into RAM → desktop appears and system is ready."},
            {"question": "What is the difference between system software and application software? Give one example of each.", "answer": "System software runs the computer (e.g., Windows, Linux). Application software performs user tasks (e.g., MS Word, Chrome browser)."}
        ],
        "key_facts": [
            "The operating system is the most important system software — without it, a computer cannot function.",
            "The kernel is the core of the OS; the shell is the interface between the user and the kernel.",
            "MS-DOS was a command-line OS; Windows introduced the GUI to personal computers.",
            "Linux is open-source and free; it powers most servers, Android phones, and supercomputers.",
            "The BIOS (Basic Input/Output System) performs the POST (Power-On Self-Test) during booting.",
            "A file extension tells the OS which program should open the file (e.g., .docx → Word).",
            "Multitasking gives the illusion of running many programs at once by rapidly switching between them.",
            "Plug and Play (PnP) allows the OS to automatically detect and configure new hardware devices.",
            "The taskbar shows open programs and allows quick switching between them.",
            "Android is the most widely used OS in the world (by number of devices) — it is Linux-based."
        ],
        "enriched_topics": [
            {
                "topic": "The Booting Process — How a Computer Starts",
                "sub_topic": "From Power-On to Desktop",
                "detailed_content": "Booting is the process of starting a computer and loading the operating system into memory. Steps: (1) Power On: the user presses the power button, supplying electricity. (2) POST (Power-On Self-Test): the BIOS/UEFI (stored on a chip on the motherboard) checks that all hardware (CPU, RAM, keyboard, display, disk) is working correctly. If a problem is found, it beeps or displays an error. (3) Bootstrap Loader: the BIOS searches for a bootable device (hard disk, SSD, USB, CD) and finds the bootloader (a small program). (4) OS Loading: the bootloader loads the OS kernel from the disk into RAM. The OS then initialises hardware drivers, loads system services, and configures the user interface. (5) Login: the OS displays the login screen (if user accounts are set up). (6) Desktop: after authentication, the desktop appears and the system is ready for use. A cold boot starts from a powered-off state; a warm boot (restart) reloads the OS without cutting power. Fast Boot (in modern systems) skips some checks to speed up startup.",
                "key_concepts": ["booting", "BIOS", "POST", "bootstrap loader", "kernel", "OS loading", "cold boot", "warm boot"],
                "formulas": [],
                "examples": ["Cold boot: press power button from off state", "Warm boot: Restart from Start menu", "POST beeps indicate hardware problems"],
                "experiment": "Observe the boot process: power on a computer and watch the screen. Note the POST messages (memory count, hardware detection), then the OS logo, then the login screen. Compare cold boot (from off) and warm boot (Restart) times."
            },
            {
                "topic": "Graphical User Interface (GUI) Components",
                "sub_topic": "Visual Elements of Modern Operating Systems",
                "detailed_content": "A GUI (Graphical User Interface) allows users to interact with the computer using visual elements instead of typing commands. Key components: (1) Desktop — the main background screen showing icons and the taskbar. (2) Icons — small pictures representing files, folders, programs, or drives (e.g., Recycle Bin, My Computer). Double-clicking opens them. (3) Windows — rectangular areas on the screen where applications run. Each window has a title bar, minimise/maximise/close buttons, and a menu bar. (4) Taskbar — the bar (usually at the bottom) with the Start button, quick launch icons, open program buttons, and system tray (clock, volume, network). (5) Start Menu — the main menu (in Windows) that lists all programs, settings, and power options. (6) Mouse Pointer — the on-screen arrow controlled by the mouse; it changes shape depending on context (e.g., I-beam for text, hand for links). (7) Menus — lists of commands (dropdown menus, context menus from right-click). (8) Dialog Boxes — small windows that prompt for input or display information. GUIs make computers accessible to non-technical users. Popular GUIs: Windows, macOS, GNOME/KDE (Linux), Android, iOS.",
                "key_concepts": ["GUI", "desktop", "icons", "windows", "taskbar", "start menu", "mouse pointer", "dialog box"],
                "formulas": [],
                "examples": ["Desktop icons: My Computer, Recycle Bin, shortcuts", "Window buttons: minimise (—), maximise (□), close (×)", "Right-click opens a context menu"],
                "experiment": "Explore the GUI: identify the desktop, taskbar, Start menu, and icons. Open a program (e.g., Notepad) and observe the window components (title bar, menu bar, buttons). Right-click on the desktop to see the context menu. Practice minimising, maximising, and closing windows."
            },
            {
                "topic": "Operating System Functions — Process and Memory Management",
                "sub_topic": "How the OS Manages Computer Resources",
                "detailed_content": "The OS manages the computer's resources efficiently. PROCESS MANAGEMENT: The OS loads programs into memory, schedules them on the CPU, and handles their execution. In multitasking, the CPU switches between programs rapidly (time-sharing), giving the illusion of simultaneous execution. The OS tracks each program's state (running, waiting, stopped) and allocates CPU time fairly. MEMORY MANAGEMENT: The OS allocates RAM to programs when they start and frees it when they close. It keeps track of which memory locations are in use. When RAM is full, it uses virtual memory (a swap file on the hard disk) as extended RAM — slower but allows more programs to run. The OS prevents programs from accessing each other's memory (memory protection). FILE MANAGEMENT: The OS organises data in a hierarchical file system (drives, folders, files), handles create/rename/copy/move/delete operations, and tracks file locations on disk. DEVICE MANAGEMENT: The OS communicates with hardware through device drivers, handles input/output operations, and supports plug-and-play for new devices. SECURITY: The OS manages user accounts, passwords, and permissions to protect data.",
                "key_concepts": ["process management", "memory management", "multitasking", "virtual memory", "file management", "device management", "scheduling", "security"],
                "formulas": [],
                "examples": ["Multitasking: browser + music + document running together", "Virtual memory: hard disk used as extra RAM when full", "File operations: create, copy, move, delete, rename"],
                "experiment": "Open Task Manager (Ctrl+Shift+Esc in Windows) to see running processes, CPU usage, and memory usage. Open several programs and observe how the OS manages them. Check the 'Performance' tab to see RAM and disk usage in real time."
            }
        ]
    },
    {
        "id": 2,
        "title": "Spreadsheets - Functions and Charts",
        "definitions": {
            "Spreadsheet": "A computer application (e.g., Microsoft Excel, LibreOffice Calc) that organises data in a grid of rows and columns for calculation and analysis.",
            "Workbook": "A spreadsheet file that contains one or more worksheets (sheets).",
            "Worksheet (Sheet)": "A single page in a workbook, consisting of a grid of cells arranged in rows and columns.",
            "Cell": "The intersection of a row and a column in a worksheet; the basic unit for entering data (e.g., A1, B3).",
            "Cell Address (Reference)": "The unique name of a cell based on its column letter and row number (e.g., C5 is column C, row 5).",
            "Row": "A horizontal line of cells, numbered 1, 2, 3, ... (up to 1,048,576 in Excel).",
            "Column": "A vertical line of cells, labelled A, B, C, ... Z, AA, AB, ... (up to 16,384 in Excel).",
            "Range": "A group of contiguous cells, referred to by the first and last cell addresses (e.g., A1:A10, B2:D5).",
            "Data": "Information entered into cells — can be text (labels), numbers (values), or formulas.",
            "Formula": "An expression entered in a cell that performs calculations using values from other cells. Always starts with an equals sign (=).",
            "Function": "A pre-defined formula in a spreadsheet that performs a specific calculation (e.g., SUM, AVERAGE, MAX).",
            "Cell Reference": "A reference to a cell's address within a formula (e.g., =A1+B1 uses the values in A1 and B1).",
            "Relative Reference": "A cell reference that changes when a formula is copied to another cell (e.g., A1 becomes A2 when copied down).",
            "Absolute Reference": "A cell reference that stays fixed when a formula is copied, using dollar signs (e.g., $A$1 always refers to A1).",
            "Chart (Graph)": "A visual representation of spreadsheet data (e.g., column chart, pie chart, line graph).",
            "Label": "Text entered in a cell (e.g., names, headings) — not used in calculations.",
            "Value": "A number entered in a cell — used in calculations.",
            "AutoSum": "A feature that automatically inserts the SUM function for a selected range.",
            "Sort": "Arranging data in a specific order (ascending or descending).",
            "Filter": "Displaying only the rows that meet certain criteria, hiding the rest."
        },
        "key_concepts": {
            "spreadsheet_components": "A spreadsheet has a workbook (file) containing worksheets. Each worksheet is a grid: columns (letters A, B, C...) × rows (numbers 1, 2, 3...). Cells are identified by column letter + row number (A1, B5, C10). The active cell is highlighted with a border.",
            "data_types": "Three types: (1) Text/Labels — alphabetic characters (e.g., 'Name', 'Total'); left-aligned by default, not used in math. (2) Numbers/Values — numeric data (e.g., 100, 3.14); right-aligned, used in calculations. (3) Formulas — expressions starting with = (e.g., =A1+B1).",
            "formula_syntax": "All formulas start with =. Examples: =A1+B1 (add), =A1*B1 (multiply), =A1/B1 (divide), =A1-B1 (subtract), =A1^2 (power), =SQRT(A1) (square root). Operators: +, -, *, /, ^, %. Cell references allow calculations on cell values.",
            "built_in_functions": "Common functions: SUM(range) — adds values; AVERAGE(range) — mean; MAX(range) — largest; MIN(range) — smallest; COUNT(range) — counts numbers; IF(condition, value1, value2) — conditional; ROUND(number, digits) — rounding. Example: =SUM(A1:A10) adds cells A1 through A10.",
            "relative_vs_absolute": "Relative reference (A1) changes when the formula is copied (A1 → A2 when copied down). Absolute reference ($A$1) stays fixed. Mixed: $A1 (column fixed, row changes) or A$1 (row fixed, column changes). Use F4 to toggle absolute reference.",
            "common_functions_examples": "SUM: =SUM(A1:A10). AVERAGE: =AVERAGE(B2:B20). MAX: =MAX(C1:C50). MIN: =MIN(C1:C50). COUNT: =COUNT(A1:A100). IF: =IF(A1>=50,\"Pass\",\"Fail\"). CONCATENATE: =A1&\" \"&B1. Example: =SUM(A1:A5)*0.1 calculates 10% of the total.",
            "chart_types": "Column/Bar chart (compare values), Pie chart (show parts of a whole as percentages), Line graph (show trends over time), Scatter plot (show correlation), Area chart (trends with magnitude). Charts update automatically when data changes.",
            "creating_a_chart": "Steps: (1) Select the data range (including labels). (2) Go to Insert → Chart. (3) Choose chart type (Column, Pie, Line, etc.). (4) Customise: add title, axis labels, legend, data labels. (5) Place the chart on the sheet or a new sheet. The chart links to the data — changing data updates the chart.",
            "sorting_data": "Arranging data in order. Ascending: A→Z, smallest→largest. Descending: Z→A, largest→smallest. Steps: select data → Data → Sort → choose column and order. Useful for ranking, finding highest/lowest.",
            "filtering_data": "Displaying only rows that match criteria. Steps: select data → Data → Filter → click dropdown arrows on headers → choose criteria. Example: show only students with marks > 75. AutoFilter hides non-matching rows.",
            "cell_reference_benefits": "Using cell references (instead of typing numbers) makes formulas dynamic — when the referenced cell changes, the result updates automatically. This is the power of spreadsheets for what-if analysis.",
            "error_messages": "Common errors: #DIV/0! (division by zero), #VALUE! (wrong data type), #REF! (invalid cell reference), #NAME? (typo in function name), #N/A (value not available), ###### (column too narrow). Fix by correcting the formula or data."
        },
        "notable_figures": [
            "Dan Bricklin (1951-) — co-created VisiCalc (1979), the first spreadsheet program, revolutionising business computing",
            "Bob Frankston (1949-) — co-created VisiCalc with Bricklin",
            "Charles Simonyi (1948-) — led development of Microsoft Excel and Multiplan; pioneer of spreadsheet software"
        ],
        "important_events": [
            "1979 — VisiCalc released for Apple II, the first spreadsheet (created by Bricklin and Frankston)",
            "1985 — Lotus 1-2-3 became the dominant spreadsheet for IBM PCs",
            "1987 — Microsoft Excel 2.0 released for Windows, becoming the market leader"
        ],
        "worked_examples": [
            {"topic": "Formula", "question": "Write a formula to add the values in cells A1, A2, and A3.", "answer": "Either =A1+A2+A3 or =SUM(A1:A3). Both give the same result. The SUM function is more efficient for large ranges."},
            {"topic": "Function", "question": "How do you find the average of marks in cells B2 to B30?", "answer": "Use =AVERAGE(B2:B30). This calculates the mean of all numeric values in the range B2 through B30."},
            {"topic": "Chart", "question": "What type of chart would you use to show the percentage share of expenses in a budget?", "answer": "A pie chart is best for showing parts of a whole (percentages). Each slice represents a category's share of the total."},
            {"topic": "Cell reference", "question": "If cell C1 contains =A1+B1 and you copy it to C2, what will C2 contain?", "answer": "C2 will contain =A2+B2 (relative references shift down by one row). If you want it to stay =A1+B1, use absolute references: =$A$1+$B$1."}
        ],
        "exercises": [
            {"question": "What is a spreadsheet? Name two spreadsheet applications.", "answer": "A spreadsheet organises data in rows and columns for calculation and analysis. Examples: Microsoft Excel, LibreOffice Calc, Google Sheets, Apple Numbers."},
            {"question": "Define cell, row, column, and range. Give an example of a cell address.", "answer": "Cell: intersection of a row and column (e.g., B5). Row: horizontal line (numbered). Column: vertical line (lettered). Range: group of cells (e.g., A1:A10). Cell address: column letter + row number (C7)."},
            {"question": "What is a formula? How is it different from a function?", "answer": "A formula is an expression (starting with =) that performs calculations (e.g., =A1+B1). A function is a pre-defined formula (e.g., =SUM(A1:A10)). Functions are built-in; formulas are user-written."},
            {"question": "Write formulas for: (a) Add A1 and B1 (b) Multiply C2 by 5 (c) Find the largest value in D1:D20.", "answer": "(a) =A1+B1 (b) =C2*5 (c) =MAX(D1:D20)."},
            {"question": "What is the difference between relative and absolute cell references? Give an example.", "answer": "Relative (A1) changes when copied (A1→A2). Absolute ($A$1) stays fixed. Example: =A1*B1 (relative) vs =$A$1*B1 (A1 fixed, B1 changes)."},
            {"question": "Name five built-in functions and describe what each does.", "answer": "SUM (adds values), AVERAGE (mean), MAX (largest), MIN (smallest), COUNT (counts numbers), IF (conditional), ROUND (rounding)."},
            {"question": "How do you create a chart from spreadsheet data? List the steps.", "answer": "Select data → Insert → Chart → choose type (column, pie, line) → customise (title, labels, legend) → place on sheet. The chart updates when data changes."},
            {"question": "What is the difference between sorting and filtering?", "answer": "Sorting arranges all data in order (ascending/descending). Filtering displays only rows matching criteria, hiding the rest. Both help analyse data."},
            {"question": "What does the error #DIV/0! mean? How do you fix it?", "answer": "#DIV/0! means division by zero. Fix: ensure the denominator cell is not zero or blank. Use =IF(B1=0,0,A1/B1) to handle it."},
            {"question": "Write a formula to calculate 15% discount on a price in cell A1.", "answer": "=A1*0.15 (gives the discount amount) or =A1-A1*0.15 or =A1*0.85 (gives the discounted price)."}
        ],
        "key_facts": [
            "Microsoft Excel is the most widely used spreadsheet application in the world.",
            "A cell address is always column letter first, then row number (e.g., C10, not 10C).",
            "All formulas in a spreadsheet must start with an equals sign (=).",
            "The SUM function is the most commonly used function in spreadsheets.",
            "Charts in spreadsheets update automatically when the underlying data changes.",
            "A pie chart is best for showing percentages of a whole; a line graph for trends over time.",
            "The F4 key toggles between relative, absolute, and mixed cell references.",
            "Excel supports up to 1,048,576 rows and 16,384 columns (XFD) per worksheet.",
            "Google Sheets allows real-time collaborative editing by multiple users online.",
            "Conditional formatting highlights cells that meet specific criteria (e.g., marks below 40 in red)."
        ],
        "enriched_topics": [
            {
                "topic": "Formulas and Functions in Spreadsheets",
                "sub_topic": "Performing Calculations Automatically",
                "detailed_content": "Spreadsheets are powerful because they perform calculations automatically using formulas and functions. A FORMULA is an expression the user writes, starting with =. It can use cell references, numbers, and operators: =A1+B1 (add), =A1*B1 (multiply), =A1/B1 (divide), =A1^2 (power), =SQRT(A1) (square root). The result updates automatically when referenced cells change. A FUNCTION is a pre-defined formula for common tasks. Key functions: SUM(range) adds all values (e.g., =SUM(A1:A100)). AVERAGE(range) calculates the mean. MAX(range) and MIN(range) find the largest and smallest. COUNT(range) counts numeric cells. IF(condition, value_if_true, value_if_false) makes decisions (e.g., =IF(A1>=50,\"Pass\",\"Fail\")). ROUND(number, digits) rounds a number. CONCATENATE or & joins text. Cell references make formulas dynamic: using =A1 instead of =100 means the result changes when A1 changes. Relative references (A1) shift when copied; absolute references ($A$1) stay fixed — essential for consistent calculations (e.g., applying a tax rate in one cell to many prices).",
                "key_concepts": ["formula", "function", "cell reference", "relative", "absolute", "SUM", "AVERAGE", "IF"],
                "formulas": ["=A1+B1", "=SUM(A1:A10)", "=AVERAGE(B2:B20)", "=IF(A1>=50,\"Pass\",\"Fail\")", "=$A$1*B1"],
                "examples": ["=SUM(A1:A10) adds 10 cells", "=A1*0.15 calculates 15% of A1", "=IF(C1>100,\"High\",\"Low\")"],
                "experiment": "Create a simple grade sheet: columns for Name, Marks1, Marks2, Total, Average, Grade. Use =SUM for Total, =AVERAGE for Average, and =IF for Grade (>=50 = Pass, else Fail). Change a mark and observe all results update automatically."
            },
            {
                "topic": "Charts and Data Visualisation",
                "sub_topic": "Representing Data Graphically",
                "detailed_content": "Charts (graphs) provide visual representations of spreadsheet data, making patterns and comparisons easier to understand. Common chart types: (1) COLUMN/BAR CHART — compares values across categories (e.g., sales by month). Vertical columns or horizontal bars. (2) PIE CHART — shows parts of a whole as percentages (e.g., budget breakdown). Each slice represents a category's proportion. Best for 2-7 categories. (3) LINE GRAPH — shows trends over time (e.g., temperature changes, stock prices). Points connected by lines. (4) SCATTER PLOT — shows the relationship/correlation between two variables (e.g., height vs weight). (5) AREA CHART — like a line graph but the area below is filled, showing magnitude of trends. Creating a chart: select data (including labels) → Insert → Chart → choose type → customise title, axes, legend, data labels. Charts are linked to data — when the source data changes, the chart updates automatically. Good charts have clear titles, labelled axes, and appropriate scales. Choosing the right chart type is key: pie for percentages, column for comparisons, line for trends.",
                "key_concepts": ["chart", "column chart", "pie chart", "line graph", "scatter plot", "data visualisation", "legend", "axis"],
                "formulas": [],
                "examples": ["Column chart: monthly sales comparison", "Pie chart: expense breakdown (rent, food, transport)", "Line graph: temperature over a week"],
                "experiment": "Enter data: Months (Jan, Feb, Mar) and Sales (1000, 1500, 1200). Create a column chart and a pie chart. Observe how each represents the data differently. Change a sales value and watch both charts update automatically."
            },
            {
                "topic": "Cell References and What-If Analysis",
                "sub_topic": "Dynamic Calculations with Relative and Absolute References",
                "detailed_content": "Cell references are the foundation of spreadsheet power. A RELATIVE reference (e.g., A1) changes when a formula is copied to another cell. If =A1+B1 is in C1 and copied to C2, it becomes =A2+B2 (both references shift down one row). This is useful for applying the same calculation to many rows (e.g., calculating totals for each student). An ABSOLUTE reference (e.g., $A$1) stays fixed when copied — the dollar signs lock the column and row. Use absolute references for constants (e.g., a tax rate in one cell applied to many prices: =A1*$B$1, where B1 holds the rate). MIXED references lock only one part: $A1 (column fixed, row changes) or A$1 (row fixed, column changes). Press F4 to cycle through reference types. WHAT-IF ANALYSIS: because formulas use cell references, changing a value automatically updates all dependent results. This allows exploring scenarios: 'What if sales increase by 10%? What if the price drops?' Spreadsheets support tools like Goal Seek (find input for a desired output) and Scenario Manager (compare multiple scenarios). This dynamic capability makes spreadsheets invaluable for business, science, and finance.",
                "key_concepts": ["relative reference", "absolute reference", "mixed reference", "F4 key", "what-if analysis", "dynamic calculation", "constants"],
                "formulas": ["Relative: =A1+B1", "Absolute: =$A$1+B1", "Mixed: =$A1 or A$1", "=A1*$B$1 (price × fixed rate)"],
                "examples": ["Copy =A1*10 down a column → A2*10, A3*10 (relative)", "Apply tax: =A1*$C$1 where C1 = 0.18 (absolute)", "What-if: change price, see total revenue update"],
                "experiment": "Create a table: Price (A1), Quantity (B1), Total (C1 = A1*B1). Copy C1 down for 10 rows. Change the price in A1 (absolute $A$1) and observe all totals update. Use F4 to convert A1 to $A$1 and see the difference."
            }
        ]
    }
,
    {
        "id": 3,
        "title": "Flowcharts and Algorithms",
        "definitions": {
            "Algorithm": "A step-by-step procedure or set of rules for solving a specific problem or completing a task. It has a definite beginning and end, and each step is unambiguous.",
            "Flowchart": "A graphical representation of an algorithm using standard symbols (shapes) connected by arrows to show the flow of logic.",
            "Flowchart Symbol": "A standard shape used in a flowchart to represent a specific type of step (e.g., oval for start/stop, rectangle for process, diamond for decision).",
            "Start/Stop Symbol (Terminator)": "An oval or rounded rectangle that marks the beginning (Start) or end (Stop/End) of a flowchart.",
            "Input/Output Symbol (Parallelogram)": "A parallelogram used to represent input (reading data) or output (printing/displaying results).",
            "Process Symbol (Rectangle)": "A rectangle used to represent a process, calculation, or assignment (e.g., Add two numbers, set a variable).",
            "Decision Symbol (Diamond)": "A diamond used to represent a decision or condition (e.g., Is x > 0?). It has one entry point and two or more exit points (Yes/No).",
            "Flow Line (Arrow)": "An arrow that shows the direction of the flow of logic from one symbol to the next.",
            "Connector": "A small circle used to connect flow lines that would otherwise cross or to continue a flowchart on another page (labelled with a letter/number).",
            "Pseudocode": "A text-based, informal description of an algorithm using a mix of natural language and programming-like structures (not tied to a specific language).",
            "Sequence": "Executing steps one after another in order (the default flow in a flowchart).",
            "Selection (Branching)": "Choosing between two or more paths based on a condition (represented by a diamond decision symbol).",
            "Iteration (Looping)": "Repeating a set of steps until a condition is met (e.g., for loop, while loop).",
            "Variable": "A named storage location in memory that holds a value which can change during program execution.",
            "Constant": "A value that does not change during program execution (e.g., π = 3.14159).",
            "Assignment": "Giving a value to a variable (e.g., SET total = 0, or total ← 0).",
            "Condition": "A logical expression that evaluates to True or False (e.g., age >= 18, score > 50).",
            "Debugging": "The process of finding and fixing errors (bugs) in an algorithm or program.",
            "Trace": "Following the steps of an algorithm step-by-step to verify its correctness (often using a trace table)."
        },
        "key_concepts": {
            "algorithm_properties": "An algorithm must be: (1) Unambiguous (each step clear), (2) Finite (ends after a finite number of steps), (3) Input (0 or more inputs), (4) Output (1 or more outputs), (5) Effective (each step doable in finite time). Example: algorithm to add two numbers.",
            "flowchart_benefits": "Flowcharts make logic easy to understand, communicate, and document. They help in debugging, planning before coding, and identifying errors. Standard symbols ensure everyone understands the same way. Useful for complex logic and team collaboration.",
            "flowchart_symbols": "Terminator (oval): Start/Stop. Input/Output (parallelogram): Read/Print. Process (rectangle): calculation/assignment. Decision (diamond): Yes/No condition. Flow line (arrow): direction. Connector (circle): join lines/pages. Predefined process (rectangle with double lines): subroutine/function call.",
            "flowchart_rules": "Draw top to bottom, left to right. Use arrows to show flow direction. Decision has one entry, two+ exits (labelled Yes/No or True/False). Avoid crossing flow lines (use connectors). Every flowchart has one Start and one Stop. Keep symbols standard and sizes consistent.",
            "three_control_structures": "All algorithms use: (1) SEQUENCE — steps in order (default). (2) SELECTION — decision/branching (if-then-else, diamond). (3) ITERATION — looping (repeat while condition, for loop). These three structures can represent any algorithm (Böhm-Jacopini theorem).",
            "sequence_example": "Start → Read A, B → Add = A + B → Print Add → Stop. Steps execute one after another in order.",
            "selection_example": "Start → Read age → Is age >= 18? → Yes: Print 'Eligible to vote' / No: Print 'Not eligible' → Stop. The diamond makes a decision; flow branches based on the answer.",
            "iteration_example": "Start → Set i = 1 → Is i <= 10? → Yes: Print i, i = i + 1, go back to decision / No: Stop. This loops 10 times (prints 1 to 10). The loop continues while the condition is true.",
            "variable_concept": "A variable is a named box in memory that stores a value. The value can change (vary) during execution. Example: SET score = 0, then score = score + 5 (score becomes 5). Variables have a name, type (integer, real, string), and value.",
            "assignment_operation": "Assignment gives a value to a variable: SET x = 10, or x ← 10. The value on the right is stored in the variable on the left. x = x + 1 increases x by 1 (read as 'x becomes x plus 1', not a mathematical equation).",
            "trace_table": "A table used to trace (follow) an algorithm step-by-step, recording the value of each variable at each step. Helps verify correctness and find errors. Columns: step number, variables, output. Example: trace a loop that sums numbers 1 to 5.",
            "pseudocode_benefits": "Pseudocode is easier to write than a flowchart for complex logic, language-independent, and closer to actual code. It uses indentation and keywords (IF, THEN, ELSE, WHILE, FOR, END). Good for planning before coding.",
            "common_errors": "Missing Start/Stop, arrows without direction, decision with only one exit, crossing flow lines, infinite loops (condition never false), ambiguous steps, wrong order of steps. Debugging involves tracing with sample data to find the error.",
            "algorithm_examples": "Add two numbers: Read A, B → Sum = A + B → Print Sum. Find largest of 3: Read A, B, C → If A>B and A>C then Print A, else if B>C then Print B, else Print C. Sum 1 to N: Set S=0, I=1 → While I<=N: S=S+I, I=I+1 → Print S."
        },
        "notable_figures": [
            "John von Neumann (1903-1957) — contributed to algorithm theory and computer architecture (von Neumann architecture)",
            "Grace Hopper (1906-1992) — pioneer of programming languages and algorithms; developed the first compiler",
            "Niklaus Wirth (1934-2024) — created the Pascal programming language and the algorithm textbook 'Algorithms + Data Structures = Programs'"
        ],
        "important_events": [
            "1940s-50s — Flowcharts were developed by Herman Goldstine and John von Neumann for programming ENIAC",
            "1966 — Böhm and Jacopini proved any algorithm can be written using only sequence, selection, and iteration",
            "1970s — Flowcharts became a standard tool in software engineering and education"
        ],
        "worked_examples": [
            {"topic": "Algorithm", "question": "Write an algorithm to find the sum of two numbers.", "answer": "Step 1: Start. Step 2: Read two numbers A and B. Step 3: Calculate Sum = A + B. Step 4: Print Sum. Step 5: Stop."},
            {"topic": "Flowchart symbol", "question": "Which flowchart symbol is used for a decision? Describe its shape and exits.", "answer": "The diamond (rhombus) is used for a decision. It has one entry point and two (or more) exit points, usually labelled 'Yes' and 'No' (or 'True' and 'False')."},
            {"topic": "Loop", "question": "Draw a flowchart to print numbers 1 to 5.", "answer": "Start → Set I = 1 → Decision: Is I <= 5? → Yes: Print I, Set I = I + 1, go back to decision. No: Stop. (This loops 5 times printing 1, 2, 3, 4, 5)."},
            {"topic": "Selection", "question": "Write an algorithm to check if a number is even or odd.", "answer": "Step 1: Start. Step 2: Read number N. Step 3: Calculate R = N MOD 2 (remainder). Step 4: If R = 0 then Print 'Even' else Print 'Odd'. Step 5: Stop."}
        ],
        "exercises": [
            {"question": "Define an algorithm. State four properties of a good algorithm.", "answer": "An algorithm is a step-by-step procedure to solve a problem. Properties: unambiguous, finite, has input, has output, effective (each step doable)."},
            {"question": "What is a flowchart? List four advantages of using a flowchart.", "answer": "A flowchart is a graphical representation of an algorithm using standard symbols. Advantages: easy to understand, good for communication/documentation, helps in debugging, plans logic before coding."},
            {"question": "Name the flowchart symbols for: (a) Start/Stop (b) Input/Output (c) Process (d) Decision.", "answer": "(a) Oval/Terminator (b) Parallelogram (c) Rectangle (d) Diamond."},
            {"question": "Write an algorithm to find the area of a rectangle.", "answer": "Step 1: Start. Step 2: Read length L and breadth B. Step 3: Calculate Area = L × B. Step 4: Print Area. Step 5: Stop."},
            {"question": "Draw a flowchart to find the largest of two numbers A and B.", "answer": "Start → Read A, B → Decision: A > B? → Yes: Print 'A is largest' / No: Print 'B is largest' → Stop."},
            {"question": "What are the three basic control structures in an algorithm? Explain each.", "answer": "Sequence: steps in order. Selection: decision/branching (if-then-else). Iteration: looping (repeat while condition true)."},
            {"question": "Write an algorithm to print the numbers 1 to 10.", "answer": "Step 1: Start. Step 2: Set I = 1. Step 3: Print I. Step 4: Set I = I + 1. Step 5: If I <= 10 go to Step 3. Step 6: Stop."},
            {"question": "What is the difference between a variable and a constant? Give an example of each.", "answer": "Variable: value can change (e.g., score = 0, then score = 10). Constant: value fixed (e.g., π = 3.14159, never changes)."},
            {"question": "What is a trace table? Why is it useful?", "answer": "A trace table records variable values at each step of an algorithm. It is useful to verify correctness, find errors (debugging), and understand how the algorithm works."},
            {"question": "Write an algorithm to check if a number is positive, negative, or zero.", "answer": "Step 1: Start. Step 2: Read N. Step 3: If N > 0 Print 'Positive'. Step 4: Else If N < 0 Print 'Negative'. Step 5: Else Print 'Zero'. Step 6: Stop."}
        ],
        "key_facts": [
            "An algorithm must be finite — it cannot run forever (unless it is an interactive program).",
            "The diamond symbol always has one entry and at least two exits (Yes/No).",
            "Flowcharts are drawn from top to bottom and left to right.",
            "The three control structures (sequence, selection, iteration) can represent any algorithm.",
            "Pseudocode is language-independent and easier to write than a flowchart for complex logic.",
            "A variable's value can change during execution; a constant's value cannot.",
            "The MOD operator gives the remainder of a division (e.g., 7 MOD 2 = 1).",
            "Debugging is the process of finding and fixing errors (bugs) in an algorithm or program.",
            "Connectors (circles) are used when flow lines would cross or to continue on another page.",
            "Grace Hopper popularised the term 'debugging' after removing an actual moth from a computer."
        ],
        "enriched_topics": [
            {
                "topic": "Flowchart Symbols and Rules",
                "sub_topic": "Standardised Visual Language for Algorithms",
                "detailed_content": "A flowchart uses standard symbols (defined by ANSI/ISO) to represent an algorithm visually. Each symbol has a specific meaning: TERMINATOR (oval/rounded rectangle) — marks Start and Stop; there is one Start and one Stop (or End) per flowchart. INPUT/OUTPUT (parallelogram) — represents reading data (Input) or displaying results (Output/Print). PROCESS (rectangle) — represents a calculation, assignment, or operation (e.g., SET total = A + B). DECISION (diamond) — represents a condition that evaluates to True/False (or Yes/No); it has one entry and two (or more) exits, each labelled with the condition outcome. FLOW LINE (arrow) — shows the direction of logic flow; always draw with arrows. CONNECTOR (small circle) — joins flow lines that would cross, or continues the flow on another page (labelled A, B, 1, 2...). PREDEFINED PROCESS (rectangle with double vertical lines) — represents a subroutine or function call. Rules: draw top-to-bottom, left-to-right; label decision exits; avoid crossing lines (use connectors); keep symbols proportional; every path must lead to the Stop. Standard symbols ensure anyone can read the flowchart regardless of language.",
                "key_concepts": ["flowchart symbols", "terminator", "parallelogram", "rectangle", "diamond", "connector", "flow line", "ANSI/ISO"],
                "formulas": [],
                "examples": ["Oval: Start / Stop", "Parallelogram: Read A, Print Result", "Diamond: Is x > 0? (Yes/No)", "Rectangle: Sum = A + B"],
                "experiment": "Draw flowcharts for: (1) Add two numbers, (2) Check if a number is even, (3) Print 1 to 10. Use correct symbols: oval for start/stop, parallelogram for input/output, rectangle for process, diamond for decision, arrows for flow. Verify each has one start, one stop, and labelled decision exits."
            },
            {
                "topic": "Control Structures — Sequence, Selection, Iteration",
                "sub_topic": "The Building Blocks of All Algorithms",
                "detailed_content": "Every algorithm, no matter how complex, is built from three basic control structures (proven by Böhm and Jacopini, 1966): (1) SEQUENCE — steps are executed one after another in order. This is the default flow. Example: Read A, Read B, Sum = A + B, Print Sum. No decisions or loops. (2) SELECTION (Branching) — the flow branches based on a condition. Represented by a diamond (decision). Types: Simple IF (if condition then action), IF-ELSE (if condition then action1 else action2), Nested IF (if within if), CASE (multiple choices). Example: If marks >= 50 then Print 'Pass' else Print 'Fail'. (3) ITERATION (Looping) — a set of steps repeats while a condition is true. Types: WHILE loop (check condition, then repeat — may not run if condition false initially), FOR loop (repeat a fixed number of times), DO-WHILE (repeat, then check — runs at least once). Example: FOR i = 1 TO 10: Print i. These three structures can express any computable algorithm. Using them keeps algorithms clear, structured, and easy to debug. Avoid 'spaghetti' logic (unstructured jumps).",
                "key_concepts": ["sequence", "selection", "iteration", "if-else", "while loop", "for loop", "nested", "structured programming"],
                "formulas": [],
                "examples": ["Sequence: Read → Calculate → Print", "Selection: IF age >= 18 THEN 'Adult' ELSE 'Minor'", "Iteration: WHILE i <= 10: Print i, i = i + 1"],
                "experiment": "Write algorithms using each structure: (1) Sequence: calculate area of a circle. (2) Selection: check pass/fail. (3) Iteration: print numbers 1-10. Draw flowcharts for each. Observe how sequence is linear, selection branches, and iteration loops back."
            },
            {
                "topic": "Tracing Algorithms with Trace Tables",
                "sub_topic": "Verifying Correctness Step-by-Step",
                "detailed_content": "Tracing is the process of following an algorithm step-by-step to verify it works correctly. A TRACE TABLE records the value of each variable and the output at each step. This helps find errors (bugs) and understand the algorithm's behaviour. Steps: (1) List all variables as columns, plus an 'Output' column. (2) Go through each step of the algorithm, updating variable values in the table. (3) Record any output. (4) Check the final result against the expected output. Example: Algorithm to sum 1 to 5: Set S=0, I=1; WHILE I<=5: S=S+I, I=I+1; Print S. Trace table: Step | S | I | Output. Start: S=0, I=1. Loop 1: S=1, I=2. Loop 2: S=3, I=3. Loop 3: S=6, I=4. Loop 4: S=10, I=5. Loop 5: S=15, I=6. Condition I<=5 false → Print 15. Correct! Tracing is essential for debugging loops and conditional logic. Test with different inputs to ensure the algorithm works in all cases (boundary values: 0, 1, negative, large numbers).",
                "key_concepts": ["tracing", "trace table", "debugging", "variable tracking", "verification", "boundary values", "loop tracing"],
                "formulas": [],
                "examples": ["Trace a sum loop: track S and I at each iteration", "Test with input 0, 1, 100 to check boundaries", "Find off-by-one errors by tracing carefully"],
                "experiment": "Trace this algorithm: Set A=1, B=1; FOR i=1 TO 5: C=A+B, A=B, B=C; Print B. (This generates Fibonacci numbers.) Build a trace table with columns i, A, B, C. Verify the output is the 5th Fibonacci number (8). Try tracing a buggy algorithm (e.g., loop condition I<10 instead of I<=10) to see the off-by-one error."
            }
        ]
    },
    {
        "id": 4,
        "title": "Computer Networks",
        "definitions": {
            "Computer Network": "A group of two or more computers connected together to share resources (data, printers, internet) and communicate.",
            "Node (Host)": "Any device connected to a network (computer, printer, smartphone, server, router).",
            "Server": "A powerful computer that provides resources, services, or data to other computers (clients) on the network.",
            "Client": "A computer that requests and uses resources or services from a server.",
            "Local Area Network (LAN)": "A network covering a small area (a room, building, or campus). Fast, low cost, privately owned.",
            "Wide Area Network (WAN)": "A network covering a large geographical area (a country, continent, or the world). Uses telecom links; the Internet is the largest WAN.",
            "Metropolitan Area Network (MAN)": "A network covering a city or metropolitan area (larger than LAN, smaller than WAN).",
            "Internet": "A global network of networks connecting millions of computers worldwide. Uses TCP/IP protocol.",
            "Intranet": "A private network within an organisation, using internet technologies but accessible only to authorised members.",
            "Protocol": "A set of rules that govern data communication between devices on a network (e.g., TCP/IP, HTTP, FTP).",
            "IP Address": "A unique numerical label assigned to each device on a network (e.g., 192.168.1.1 in IPv4). Identifies the device.",
            "MAC Address": "A unique hardware address assigned to a network interface card (NIC) by the manufacturer (e.g., 00:1A:2B:3C:4D:5E).",
            "Router": "A device that forwards data packets between different networks (e.g., connects a LAN to the internet).",
            "Switch": "A device that connects multiple devices within a LAN and forwards data only to the intended recipient.",
            "Hub": "A simple device that connects multiple devices in a LAN and broadcasts data to all ports (less efficient than a switch).",
            "Modem": "A device that modulates/demodulates signals to connect a network to the internet (e.g., via phone line, cable, fibre).",
            "Network Interface Card (NIC)": "A hardware card (or built-in) that allows a computer to connect to a network (has a MAC address).",
            "Bandwidth": "The maximum amount of data that can be transmitted over a network in a given time (measured in bits per second, bps).",
            "Toplogy": "The physical or logical layout of a network (how devices are connected): bus, star, ring, mesh, tree.",
            "Wi-Fi": "A wireless networking technology that uses radio waves to connect devices to a network without cables."
        },
        "key_concepts": {
            "network_purpose": "Networks allow: (1) Resource sharing (printers, files, storage), (2) Communication (email, messaging, video calls), (3) Internet access (shared connection), (4) Centralised data management (servers), (5) Cost reduction (share hardware/software), (6) Collaboration (shared documents, databases).",
            "lan_wan_man": "LAN: small area (home, office, school), high speed (100 Mbps - 10 Gbps), low cost, private. WAN: large area (country, world), slower, higher cost, uses ISPs and telecom. MAN: city-wide (e.g., city cable network, airport). Internet = global WAN connecting all networks.",
            "network_topologies": "BUS: all devices on one central cable (backbone); cheap, but if backbone fails, whole network fails. STAR: all devices connect to a central hub/switch; easy to manage, if one cable fails only that device is affected, but hub failure kills network. RING: devices in a circle; data travels one way, a break stops the network. MESH: every device connects to every other; most reliable (multiple paths), expensive. TREE: hierarchical (star of stars). WiFi is a wireless star topology.",
            "hardware_devices": "NIC (Network Interface Card): connects a computer to the network (has MAC address). Hub: broadcasts data to all ports (dumb). Switch: sends data only to the intended device (intelligent, faster). Router: connects different networks, routes data between them (e.g., LAN to internet), assigns IP addresses (DHCP). Modem: converts digital signals to analog (and vice versa) for transmission over phone/cable/fibre lines. Repeater: amplifies signals to extend range. Access Point: allows wireless devices to connect to a wired network (Wi-Fi).",
            "wired_vs_wireless": "Wired (Ethernet): uses cables (twisted pair, coaxial, fibre optic). Fast, secure, reliable, but less flexible. Wireless (Wi-Fi, Bluetooth, cellular): uses radio waves. Flexible, mobile, no cables, but slower, less secure, affected by interference. Ethernet is standard for LANs; Wi-Fi for mobility.",
            "ip_address": "An IP address uniquely identifies a device on a network. IPv4: 32-bit, written as four numbers 0-255 separated by dots (e.g., 192.168.1.10). Limited to ~4.3 billion addresses (running out). IPv6: 128-bit, hexadecimal (e.g., 2001:0db8:85a3::8a2e:0370:7334), virtually unlimited. Private IPs (192.168.x.x, 10.x.x.x) used in LANs; public IPs for internet.",
            "mac_address": "A MAC (Media Access Control) address is a 48-bit hardware address burned into the NIC by the manufacturer (e.g., 00:1A:2B:3C:4D:5E, six pairs of hex digits). It is unique worldwide and used for communication within a LAN. Unlike IP (which can change), MAC is fixed (though can be spoofed).",
            "protocols": "A protocol is a set of rules for communication. TCP/IP (Transmission Control Protocol/Internet Protocol) — the foundation of the internet; TCP ensures reliable delivery, IP handles addressing/routing. HTTP/HTTPS — web pages. FTP — file transfer. SMTP — email sending. POP3/IMAP — email receiving. DNS — translates domain names (google.com) to IP addresses. DHCP — automatically assigns IP addresses.",
            "internet_vs_intranet": "Internet: global, public, open to everyone, uses TCP/IP. Intranet: private network within an organisation, uses internet technologies (web browsers, HTTP) but restricted to authorised users (employees). Extranet: extends intranet to selected external users (partners, customers).",
            "bandwidth_speed": "Bandwidth is the data capacity of a network link (bps, Kbps, Mbps, Gbps). Higher bandwidth = faster data transfer. Internet speeds: dial-up (56 Kbps, obsolete), broadband (10-100 Mbps), fibre (100 Mbps - 1 Gbps+). Latency (delay) also affects performance. Download vs upload speed (asymmetric in many connections).",
            "network_security": "Protecting networks from unauthorised access and attacks. Measures: firewalls (block unauthorised traffic), encryption (scramble data), strong passwords, antivirus, VPN (Virtual Private Network — secure tunnel over internet), WPA2/WPA3 (Wi-Fi security), regular updates. Threats: viruses, hacking, phishing, malware, DDoS attacks.",
            "web_basics": "The World Wide Web (WWW) is a service on the internet. A website is a collection of web pages. A web browser (Chrome, Firefox, Edge) displays web pages. A URL (Uniform Resource Locator) is a web address (e.g., https://www.example.com). HTTP/HTTPS transfers web pages. Search engines (Google, Bing) help find websites."
        },
        "notable_figures": [
            "Vint Cerf (1943-) and Bob Kahn (1938-) — co-inventors of TCP/IP, the foundation of the internet (called 'Fathers of the Internet')",
            "Tim Berners-Lee (1955-) — invented the World Wide Web (1989) at CERN, creating HTTP, HTML, and the first browser",
            "Leonard Kleinrock (1934-) — pioneer of packet switching theory, foundational to the ARPANET (precursor to the internet)"
        ],
        "important_events": [
            "1969 — ARPANET (precursor to the internet) connected four universities in the US",
            "1983 — TCP/IP adopted as the standard protocol for ARPANET (birth of the modern internet)",
            "1989 — Tim Berners-Lee invented the World Wide Web at CERN",
            "1990s — The internet became publicly available and commercially viable (Web 1.0)"
        ],
        "worked_examples": [
            {"topic": "Network types", "question": "Differentiate between a LAN and a WAN. Give one example of each.", "answer": "LAN (Local Area Network): covers a small area (building, campus), high speed, low cost, private. Example: office network, school lab. WAN (Wide Area Network): covers a large area (country, world), slower, higher cost. Example: the Internet, a bank's network across cities."},
            {"topic": "Topology", "question": "Which network topology connects all devices to a central device? What happens if the central device fails?", "answer": "Star topology connects all devices to a central hub or switch. If one device's cable fails, only that device is affected. But if the central hub/switch fails, the entire network goes down."},
            {"topic": "IP address", "question": "What is an IP address? Differentiate between IPv4 and IPv6.", "answer": "An IP address uniquely identifies a device on a network. IPv4: 32-bit, four decimal numbers (192.168.1.1), ~4.3 billion addresses (running out). IPv6: 128-bit, hexadecimal, virtually unlimited addresses."},
            {"topic": "Router vs Switch", "question": "What is the difference between a router and a switch?", "answer": "A switch connects devices within a LAN and forwards data only to the intended device. A router connects different networks (e.g., a LAN to the internet) and routes data between them, assigning IP addresses (DHCP)."}
        ],
        "exercises": [
            {"question": "What is a computer network? State four benefits of networking.", "answer": "A network is a group of connected computers that share resources and communicate. Benefits: resource sharing (printers, files), communication (email), shared internet, centralised data, cost reduction, collaboration."},
            {"question": "Differentiate between LAN, MAN, and WAN.", "answer": "LAN: small area (building), high speed, low cost. MAN: city-wide. WAN: large area (country, world), slower, higher cost. Internet is the largest WAN."},
            {"question": "Name four network topologies. Which is the most reliable? Why?", "answer": "Bus, Star, Ring, Mesh. Mesh is most reliable because every device connects to every other, providing multiple paths (if one fails, data takes another route)."},
            {"question": "What is the difference between a hub and a switch?", "answer": "A hub broadcasts data to all ports (dumb, causes collisions). A switch sends data only to the intended device (intelligent, faster, fewer collisions)."},
            {"question": "What is a router? What is its main function?", "answer": "A router connects different networks (e.g., a LAN to the internet) and routes data packets between them. It assigns IP addresses (DHCP) and provides security (firewall)."},
            {"question": "Differentiate between an IP address and a MAC address.", "answer": "IP address: logical, can change, used for routing across networks (e.g., 192.168.1.1). MAC address: physical/hardware, fixed by manufacturer, used for communication within a LAN (e.g., 00:1A:2B:3C:4D:5E)."},
            {"question": "What is a protocol? Name two internet protocols and their uses.", "answer": "A protocol is a set of rules for data communication. HTTP/HTTPS (web pages), TCP/IP (reliable data delivery, internet foundation), FTP (file transfer), SMTP (email), DNS (domain to IP translation)."},
            {"question": "What is the Internet? How is it different from an Intranet?", "answer": "The Internet is a global network of networks, public and open. An Intranet is a private network within an organisation, using internet technologies but restricted to authorised users."},
            {"question": "What is bandwidth? How is it measured?", "answer": "Bandwidth is the maximum data transfer rate of a network link. Measured in bits per second (bps), Kbps, Mbps, or Gbps. Higher bandwidth = faster transfer."},
            {"question": "List four measures to secure a computer network.", "answer": "Firewall, encryption, strong passwords, antivirus, VPN, WPA2/WPA3 (Wi-Fi security), regular software updates, user authentication."}
        ],
        "key_facts": [
            "The Internet is the largest WAN, connecting millions of networks worldwide.",
            "ARPANET (1969) was the precursor to the modern internet.",
            "TCP/IP is the fundamental protocol suite of the internet.",
            "A MAC address is unique worldwide and fixed by the manufacturer.",
            "IPv4 addresses are running out; IPv6 was created to provide virtually unlimited addresses.",
            "The World Wide Web (WWW) is a service on the internet, not the internet itself.",
            "Wi-Fi uses radio waves (2.4 GHz or 5 GHz) to connect devices wirelessly.",
            "A switch is more efficient than a hub because it sends data only to the intended recipient.",
            "DNS translates human-readable domain names (google.com) into IP addresses.",
            "Fibre optic cables transmit data as light, offering the highest speeds and longest distances."
        ],
        "enriched_topics": [
            {
                "topic": "Network Topologies — Layouts of Connection",
                "sub_topic": "How Devices Are Arranged in a Network",
                "detailed_content": "Network topology is the physical or logical layout of how devices are connected. Each has advantages and disadvantages. (1) BUS TOPOLOGY: all devices connect to a single central cable (backbone). Data sent by any device travels along the backbone; each device checks if the data is for it. Advantages: simple, cheap, easy to set up. Disadvantages: if the backbone cable breaks, the whole network fails; performance degrades with many devices (collisions). (2) STAR TOPOLOGY: all devices connect to a central hub or switch. Advantages: easy to install and manage, one cable failure affects only one device, easy to troubleshoot. Disadvantages: if the central hub/switch fails, the whole network fails; needs more cable. Most common in homes/offices. (3) RING TOPOLOGY: devices connected in a closed loop; data travels in one direction (token passing). Advantages: orderly, no collisions. Disadvantages: one break stops the whole network; adding/removing devices disrupts the network. (4) MESH TOPOLOGY: every device connects to every other (full mesh) or several others (partial mesh). Advantages: most reliable (multiple paths, fault-tolerant), high security. Disadvantages: expensive (lots of cables/ports), complex. Used in critical networks. (5) TREE TOPOLOGY: hierarchical (star of stars), used in large networks. WiFi typically uses a wireless star topology (all devices connect to an access point).",
                "key_concepts": ["topology", "bus", "star", "ring", "mesh", "tree", "backbone", "hub", "reliability"],
                "formulas": [],
                "examples": ["Bus: single cable backbone, cheap but fragile", "Star: all devices to a switch (most common)", "Mesh: every device to every other (most reliable)", "Ring: devices in a circle, token passing"],
                "experiment": "Draw all five topologies (bus, star, ring, mesh, tree) on paper. Label the devices and connections. Discuss which would be best for a home (star), a critical data centre (mesh), and a small office (star or bus). Simulate a cable failure in each and observe the impact."
            },
            {
                "topic": "Internet Protocols and the TCP/IP Model",
                "sub_topic": "The Rules That Make the Internet Work",
                "detailed_content": "Protocols are the rules that govern how devices communicate on a network. The TCP/IP model is the foundation of the internet, with four layers: (1) Application Layer — protocols used by applications: HTTP/HTTPS (web), FTP (file transfer), SMTP (email send), POP3/IMAP (email receive), DNS (domain names to IP). (2) Transport Layer — TCP (Transmission Control Protocol) ensures reliable, ordered delivery (checks for errors, retransmits lost packets); UDP (User Datagram Protocol) is faster but unreliable (used for streaming, gaming). (3) Internet Layer — IP (Internet Protocol) handles addressing and routing (each packet has source and destination IP). IPv4 (32-bit) and IPv6 (128-bit). (4) Network Access Layer — handles physical transmission (Ethernet, Wi-Fi). When you visit a website: your browser (HTTP) sends a request → TCP breaks it into packets → IP addresses and routes them → they travel across networks (routers) → the server's IP receives them → TCP reassembles → HTTP returns the web page. DNS translates google.com to an IP. DHCP assigns your device an IP automatically. Firewalls filter traffic for security. This layered model ensures interoperability — any device using TCP/IP can communicate with any other.",
                "key_concepts": ["TCP/IP", "HTTP", "FTP", "SMTP", "DNS", "DHCP", "IP addressing", "routing", "layers"],
                "formulas": [],
                "examples": ["HTTP: load a web page", "SMTP: send an email", "DNS: google.com → 142.250.x.x", "TCP: reliable delivery with error checking"],
                "experiment": "Open a command prompt and type 'ping google.com' — it resolves the domain to an IP and tests connectivity. Type 'ipconfig' (Windows) or 'ifconfig' (Linux/Mac) to see your device's IP and MAC address. Use 'tracert google.com' to see the routers your data passes through."
            },
            {
                "topic": "Network Security and the World Wide Web",
                "sub_topic": "Protecting Data and Browsing the Internet",
                "detailed_content": "NETWORK SECURITY: As networks grow, security becomes critical. Threats: viruses/malware (harmful software), hacking (unauthorised access), phishing (tricking users into revealing passwords), DDoS (overwhelming a server with traffic), man-in-the-middle (intercepting data). Protection measures: (1) Firewall — monitors and blocks unauthorised traffic (hardware or software). (2) Encryption — scrambles data so only authorised parties can read it (HTTPS, VPN). (3) Strong passwords — long, complex, unique; use two-factor authentication (2FA). (4) Antivirus/anti-malware — detects and removes threats. (5) VPN (Virtual Private Network) — creates a secure tunnel over the internet for private browsing. (6) Wi-Fi security — WPA2/WPA3 encryption, change default router passwords. (7) Regular updates — patch software vulnerabilities. THE WORLD WIDE WEB: Invented by Tim Berners-Lee (1989). The Web is a service on the internet using HTTP/HTTPS. A website is a collection of web pages identified by a URL (e.g., https://www.example.com). A web browser (Chrome, Firefox, Edge, Safari) renders web pages. Search engines (Google, Bing) index and help find websites. The Web evolved: Web 1.0 (static pages), Web 2.0 (interactive, social media), Web 3.0 (semantic, AI-driven). Online safety: don't share personal info, verify websites (https, padlock), be cautious of links/attachments, use reputable sources.",
                "key_concepts": ["firewall", "encryption", "VPN", "phishing", "malware", "WPA2", "WWW", "URL", "browser", "search engine"],
                "formulas": [],
                "examples": ["HTTPS (padlock) = encrypted, secure connection", "VPN = secure tunnel for private browsing", "WPA3 = latest Wi-Fi security", "URL: https://www.example.com/path/page"],
                "experiment": "Visit a website and check for 'https://' and a padlock icon (secure). Compare with 'http://' (not secure). Use a search engine to find information. Discuss phishing: identify suspicious emails (urgent requests, unknown senders, weird links). Set a strong password (mix of letters, numbers, symbols) and enable 2FA on an account."
            }
        ]
    }
,
    {
        "id": 5,
        "title": "Program Coding (Programming)",
        "definitions": {
            "Programming": "The process of designing and writing instructions (code) that a computer follows to perform a specific task or solve a problem.",
            "Program": "A set of instructions written in a programming language that tells the computer what to do.",
            "Programming Language": "A formal language with a defined syntax and semantics used to write programs (e.g., Python, Java, C++, JavaScript).",
            "Source Code": "The program written by a programmer in a high-level language, before it is translated into machine code.",
            "Machine Code": "The low-level binary instructions (0s and 1s) that the computer's CPU executes directly.",
            "Compiler": "A program that translates the entire source code of a high-level language into machine code at once (e.g., C, C++). Produces an executable file.",
            "Interpreter": "A program that translates and executes source code line-by-line, one statement at a time (e.g., Python, BASIC). No separate executable.",
            "Assembler": "A program that translates assembly language (low-level) into machine code.",
            "High-Level Language": "A programming language close to human language, easy to read and write, machine-independent (e.g., Python, Java, C++). Requires translation (compiler/interpreter).",
            "Low-Level Language": "A programming language close to machine code, harder to read, machine-dependent (e.g., machine language, assembly language).",
            "Syntax": "The set of rules that defines the correct structure of statements in a programming language (grammar).",
            "Syntax Error": "An error caused by violating the rules of the programming language (e.g., missing colon, wrong spelling). Caught before execution.",
            "Logical Error (Bug)": "An error in the program's logic that produces incorrect results, even though the program runs (e.g., wrong formula). Hard to detect.",
            "Runtime Error": "An error that occurs during program execution (e.g., division by zero, accessing invalid memory). Crashes the program.",
            "Variable": "A named memory location that stores a value that can change during program execution.",
            "Data Type": "The classification of data that determines what values it can hold and what operations can be performed (e.g., integer, float, string, boolean).",
            "Integer": "A data type for whole numbers (e.g., 5, -10, 0).",
            "Float (Real)": "A data type for numbers with decimal points (e.g., 3.14, -2.5).",
            "String": "A data type for text (sequence of characters), enclosed in quotes (e.g., \"Hello\", \"Class 8\").",
            "Boolean": "A data type with two values: True or False.",
            "Input/Output (I/O)": "Reading data into a program (input) and displaying results (output).",
            "Control Structure": "A programming construct that controls the flow of execution: sequence, selection (if-else), iteration (loops).",
            "Function (Method)": "A reusable block of code that performs a specific task and can be called multiple times.",
            "Algorithm": "A step-by-step procedure to solve a problem (see Flowcharts chapter).",
            "Debugging": "The process of finding and fixing errors (bugs) in a program."
        },
        "key_concepts": {
            "programming_basics": "Programming is writing instructions for a computer. A program is a sequence of instructions. The computer follows them step-by-step. Programs solve problems, process data, control devices, and create applications. Programming languages provide a way to write these instructions in a form both humans and computers can work with.",
            "language_levels": "Low-level: machine language (binary 0s/1s, directly executed, machine-specific, hard to write) and assembly (mnemonics like ADD, SUB, needs assembler). High-level: close to human language (Python, Java, C++), easy to read/write, machine-independent, needs compiler or interpreter to translate to machine code. High-level is preferred for most programming.",
            "compiler_vs_interpreter": "Compiler: translates the ENTIRE program into machine code before execution (e.g., C, C++, Java bytecode). Produces a fast executable file. Errors shown all at once. Interpreter: translates and executes ONE LINE at a time (e.g., Python, BASIC, JavaScript). Easier to debug (stops at error line), but slower. No separate executable. Java uses both (compiler to bytecode, interpreter/JIT to machine code).",
            "programming_steps": "1. Problem analysis (understand what to solve). 2. Algorithm design (step-by-step solution). 3. Flowchart (visual logic). 4. Coding (write in a programming language). 5. Testing (run with sample data). 6. Debugging (find and fix errors). 7. Documentation (write instructions/comments). 8. Maintenance (update and improve).",
            "data_types": "Every variable has a data type. Common types: INTEGER (whole numbers: 5, -10, 0), FLOAT/REAL (decimals: 3.14, -2.5), STRING (text: \"Hello\", \"Class 8\"), BOOLEAN (True/False), CHARACTER (single char: 'A'). The type determines valid operations (e.g., you can add integers, concatenate strings).",
            "variables_and_constants": "A VARIABLE is a named memory location whose value can change (e.g., age = 13, then age = 14). Rules for naming: start with a letter/underscore, no spaces, no keywords, case-sensitive. A CONSTANT is a fixed value that cannot change (e.g., PI = 3.14159). Use constants for values used repeatedly.",
            "operators": "Arithmetic: + (add), - (subtract), * (multiply), / (divide), % (modulus/remainder), ^ or ** (power). Comparison: == (equal), != (not equal), > (greater), < (less), >= (≥), <= (≤). Logical: AND (both true), OR (either true), NOT (reverse). Assignment: = (assign value). Example: total = price * quantity.",
            "control_structures": "Three types: (1) SEQUENCE — statements execute in order, one after another. (2) SELECTION — make decisions: IF (if condition then do), IF-ELSE (if condition then do A else do B), NESTED IF (if inside if), CASE/SWITCH (multiple choices). (3) ITERATION (loops) — repeat: FOR loop (fixed count), WHILE loop (while condition true), DO-WHILE (repeat then check). Example: FOR i = 1 TO 10: print i.",
            "input_output": "Programs need input (from user, file, sensor) and produce output (to screen, file, printer). Input examples: read a number, get a name. Output examples: print a result, display a message. In Python: input() for input, print() for output. Example: name = input(\"Enter name: \"); print(\"Hello\", name).",
            "functions_procedures": "A FUNCTION is a reusable block of code that performs a task and may return a value. Benefits: modularity (break program into parts), reusability (call multiple times), easier debugging, readability. Example: function add(a, b) returns a + b. Call: result = add(3, 5). A PROCEDURE is similar but does not return a value. Functions reduce code duplication.",
            "errors_types": "Three types: (1) SYNTAX ERROR — violates language rules (e.g., missing colon, typo). Caught by compiler/interpreter before running. Easy to fix. (2) LOGICAL ERROR — program runs but gives wrong results (e.g., + instead of -). Hard to detect; requires testing and tracing. (3) RUNTIME ERROR — occurs during execution (e.g., divide by zero, file not found). Crashes the program. Good programming minimises all three.",
            "python_intro": "Python is a popular high-level, interpreted language. Easy to learn, readable (uses indentation), versatile (web, data, AI, science). Example: print(\"Hello, World!\") — displays text. name = input(\"Enter name: \") — reads input. x = 5; y = 10; print(x + y) — arithmetic. Python uses indentation (spaces) to define code blocks (no braces).",
            "pseudocode_benefits": "Pseudocode is a plain-language description of an algorithm before coding. It uses simple English and programming-like structures (IF, WHILE, FOR). Benefits: plan logic without worrying about syntax, language-independent, easy to convert to any programming language, good for communication.",
            "testing_debugging": "Testing: run the program with various inputs to check it works correctly (normal, boundary, invalid cases). Debugging: find and fix errors. Techniques: trace tables (follow variables), print statements (check values), use a debugger tool. Always test with edge cases (0, negative, very large numbers).",
            "applications_of_programming": "Programming powers: websites (HTML, CSS, JavaScript), mobile apps (Swift, Kotlin), games (C#, C++), data science (Python, R), artificial intelligence (Python), automation (scripts), embedded systems (C), databases (SQL). Almost every digital technology involves programming."
        },
        "notable_figures": [
            "Ada Lovelace (1815-1852) — wrote the first algorithm for Charles Babbage's Analytical Engine; considered the first computer programmer",
            "Grace Hopper (1906-1992) — developed the first compiler (A-0), popularised COBOL, coined 'debugging'",
            "Guido van Rossum (1956-) — created the Python programming language (1991), 'Benevolent Dictator For Life' of Python"
        ],
        "important_events": [
            "1843 — Ada Lovelace wrote the first algorithm (for Babbage's engine)",
            "1950s — Grace Hopper developed the first compiler (A-0) and popularised COBOL",
            "1991 — Guido van Rossum released Python, now one of the world's most popular languages"
        ],
        "worked_examples": [
            {"topic": "Compiler vs Interpreter", "question": "What is the difference between a compiler and an interpreter? Give one example of each.", "answer": "A compiler translates the entire program into machine code before execution (e.g., C, C++), producing a fast executable. An interpreter translates and executes line-by-line (e.g., Python, BASIC), easier to debug but slower."},
            {"topic": "Data types", "question": "Identify the data type of each: (a) 42 (b) 3.14 (c) \"Hello\" (d) True.", "answer": "(a) Integer (b) Float/Real (c) String (d) Boolean."},
            {"topic": "Control structure", "question": "Write pseudocode to check if a number is positive or negative.", "answer": "READ number. IF number > 0 THEN PRINT \"Positive\". ELSE IF number < 0 THEN PRINT \"Negative\". ELSE PRINT \"Zero\". END IF."},
            {"topic": "Error types", "question": "What type of error is: (a) Missing a colon at the end of an IF statement (b) Using + instead of - in a calculation?", "answer": "(a) Syntax error (violates language rules). (b) Logical error (program runs but gives wrong result)."}
        ],
        "exercises": [
            {"question": "What is programming? Why do we need programming languages?", "answer": "Programming is writing instructions for a computer to perform a task. Programming languages provide a way to write these instructions in a form both humans and computers can understand (translated to machine code)."},
            {"question": "Differentiate between a compiler and an interpreter.", "answer": "Compiler: translates entire program at once, produces executable, faster (C, C++). Interpreter: translates line-by-line, no executable, easier to debug, slower (Python, BASIC)."},
            {"question": "What are the three control structures in programming? Explain each.", "answer": "Sequence: statements in order. Selection: decision-making (if-else). Iteration: looping (for, while)."},
            {"question": "Name four data types and give an example of each.", "answer": "Integer (5, -10), Float (3.14, 2.5), String (\"Hello\", \"Class 8\"), Boolean (True, False)."},
            {"question": "What is the difference between a variable and a constant? Give an example.", "answer": "Variable: value can change (age = 13, then 14). Constant: value fixed (PI = 3.14159)."},
            {"question": "Differentiate between syntax, logical, and runtime errors.", "answer": "Syntax: violates language rules (caught before running). Logical: wrong results but runs (hard to find). Runtime: occurs during execution (crashes, e.g., divide by zero)."},
            {"question": "Write pseudocode to find the largest of two numbers.", "answer": "READ A, B. IF A > B THEN PRINT \"A is largest\". ELSE PRINT \"B is largest\". END IF."},
            {"question": "What is a function? State two advantages of using functions.", "answer": "A function is a reusable block of code that performs a task. Advantages: modularity (break into parts), reusability (call multiple times), easier debugging, readability."},
            {"question": "List the steps involved in writing a program.", "answer": "1. Problem analysis, 2. Algorithm design, 3. Flowchart, 4. Coding, 5. Testing, 6. Debugging, 7. Documentation, 8. Maintenance."},
            {"question": "Write a Python statement to: (a) Print 'Hello World' (b) Read a number from the user.", "answer": "(a) print('Hello World') (b) num = int(input('Enter a number: '))."}
        ],
        "key_facts": [
            "Ada Lovelace is considered the world's first computer programmer (1843).",
            "Machine language (0s and 1s) is the only language a CPU understands directly.",
            "High-level languages are easier to write and are machine-independent.",
            "Python is an interpreted, high-level language known for its simplicity and readability.",
            "A syntax error is caught before execution; a logical error produces wrong results.",
            "Indentation (spaces) defines code blocks in Python (no curly braces).",
            "Grace Hopper developed the first compiler and popularised the term 'debugging'.",
            "Testing with boundary values (0, negative, large numbers) helps find hidden bugs.",
            "Python is widely used in data science, AI, web development, and automation.",
            "Good documentation makes a program easier to understand and maintain."
        ],
        "enriched_topics": [
            {
                "topic": "From Algorithm to Program — The Coding Process",
                "sub_topic": "Turning Logic into Executable Code",
                "detailed_content": "Writing a program follows a structured process. (1) PROBLEM ANALYSIS: Understand what the program must do — inputs, outputs, and processing. (2) ALGORITHM DESIGN: Create a step-by-step solution (in plain language or pseudocode). (3) FLOWCHART: Draw the logic visually using standard symbols. (4) CODING: Translate the algorithm/flowchart into a programming language (source code). Follow the language's syntax rules. (5) COMPILATION/INTERPRETATION: The compiler translates the entire source code to machine code (producing an executable); the interpreter translates line-by-line during execution. (6) TESTING: Run the program with sample data (normal, boundary, invalid cases) to verify correctness. (7) DEBUGGING: Find and fix errors (syntax, logical, runtime). Use trace tables, print statements, or debugger tools. (8) DOCUMENTATION: Add comments in the code and write user manuals. (9) MAINTENANCE: Update and improve the program over time. This systematic approach ensures the program is correct, efficient, and maintainable. Example: to calculate the area of a circle: algorithm (read r, area = πr², print area) → code (Python: r = float(input('r: ')); area = 3.14159 * r**2; print(area)).",
                "key_concepts": ["coding process", "algorithm", "flowchart", "source code", "compilation", "testing", "debugging", "documentation"],
                "formulas": ["Area of circle: area = π × r²"],
                "examples": ["Algorithm → Flowchart → Code → Test → Debug → Document", "Python: r = float(input('r: ')); area = 3.14159 * r**2", "Test with r=1, r=0, r=-1 (boundary cases)"],
                "experiment": "Write a program to calculate the average of three numbers. Follow the steps: (1) Algorithm: read A, B, C; average = (A+B+C)/3; print average. (2) Code in Python: a = float(input('A: ')); b = float(input('B: ')); c = float(input('C: ')); avg = (a+b+c)/3; print('Average:', avg). (3) Test with different inputs (5,10,15 → 10; 0,0,0 → 0). (4) Add comments and document."
            },
            {
                "topic": "Data Types, Variables, and Operators",
                "sub_topic": "The Building Blocks of Programs",
                "detailed_content": "Every program works with DATA. DATA TYPES classify data and determine valid operations. Common types: INTEGER (whole numbers: 5, -10, 0 — used for counting, indexing), FLOAT/REAL (decimals: 3.14, -2.5 — used for measurements, money), STRING (text: \"Hello\", \"Class 8\" — sequence of characters in quotes, used for names, messages), BOOLEAN (True/False — used for conditions, flags), CHARACTER (single char: 'A' — less common now). VARIABLES are named memory locations that store values. Naming rules: start with a letter/underscore, no spaces, no reserved keywords, case-sensitive (age ≠ Age). Assign values with = (age = 13). CONSTANTS are fixed values (PI = 3.14159). OPERATORS perform actions: ARITHMETIC (+, -, *, /, % remainder, ** power), COMPARISON (==, !=, >, <, >=, <= — produce True/False), LOGICAL (AND, OR, NOT — combine conditions), ASSIGNMENT (=, +=, -=). Example: price = 100; discount = 0.1; final = price * (1 - discount). Type matters: you can add integers (5+3=8) but '5'+'3'='53' (string concatenation). Understanding types prevents errors.",
                "key_concepts": ["data types", "integer", "float", "string", "boolean", "variable", "constant", "operators", "arithmetic", "comparison", "logical"],
                "formulas": ["final = price * (1 - discount)", "remainder: 7 % 3 = 1", "power: 2 ** 3 = 8"],
                "examples": ["Integer: age = 13", "Float: price = 99.99", "String: name = 'Alice'", "Boolean: is_pass = True"],
                "experiment": "Write a Python program that declares variables of each type: num = 10 (int), pi = 3.14 (float), name = 'Class 8' (str), flag = True (bool). Print each. Try operations: num + 5, 'Hello' + ' World', 10 > 5. Observe how different types behave. Try '5' + 3 (error — type mismatch) to see why types matter."
            },
            {
                "topic": "Control Structures — Directing Program Flow",
                "sub_topic": "Selection and Iteration in Programming",
                "detailed_content": "Control structures determine the order in which statements execute. (1) SEQUENCE: statements run one after another in order (the default). Example: read input, calculate, print result. (2) SELECTION (Decision-making): chooses a path based on a condition. IF: if condition is True, do a block. IF-ELSE: if True do A, else do B. NESTED IF: if inside if (multiple conditions). CASE/SWITCH: choose among many options. Example (Python): if age >= 18: print('Adult') else: print('Minor'). The condition uses comparison operators (>, <, ==) and logical operators (and, or, not). (3) ITERATION (Loops): repeats a block. FOR loop: repeat a fixed number of times (for i in range(1, 11): print(i) — prints 1 to 10). WHILE loop: repeat while a condition is True (while count < 5: print(count); count += 1). DO-WHILE: execute then check (runs at least once). Loops must have a way to end (otherwise infinite loop). Example: sum numbers 1-100: total = 0; for i in range(1, 101): total += i; print(total). Control structures make programs dynamic and powerful — they can make decisions and repeat tasks automatically.",
                "key_concepts": ["sequence", "selection", "iteration", "if-else", "nested if", "for loop", "while loop", "condition", "infinite loop"],
                "formulas": ["for i in range(1, 11):  # 1 to 10", "while count < 5:  # repeat while true", "total += i  # total = total + i"],
                "examples": ["if score >= 50: print('Pass') else: print('Fail')", "for i in range(1, 6): print(i)  # 1-5", "while n > 0: print(n); n -= 1"],
                "experiment": "Write programs using each structure: (1) Sequence: calculate area of a rectangle. (2) Selection: check if a number is even or odd (if n % 2 == 0). (3) Iteration: print numbers 1-10 (for loop) and sum 1-100 (while loop). Test each with different inputs. Create an infinite loop (while True) intentionally and observe — then fix by adding a break condition."
            }
        ]
    },
    {
        "id": 6,
        "title": "Application Development",
        "definitions": {
            "Application (App)": "A software program designed to perform a specific task or group of tasks for the user (e.g., word processor, calculator, game, social media app).",
            "Application Software": "Programs that help users perform specific activities (as opposed to system software which runs the computer).",
            "Software Development Life Cycle (SDLC)": "A structured process for developing software: planning, analysis, design, implementation (coding), testing, deployment, and maintenance.",
            "Requirement Analysis": "The process of identifying what the application must do — gathering and understanding user needs and specifications.",
            "User Interface (UI)": "The part of an application that the user interacts with (screens, buttons, menus, forms).",
            "User Experience (UX)": "The overall experience a user has when using an application (ease of use, satisfaction, efficiency).",
            "Front-end": "The part of an application that users see and interact with (interface, design).",
            "Back-end": "The part of an application that runs behind the scenes (server, database, logic) — users don't see it directly.",
            "Database": "An organised collection of data that an application stores and retrieves (e.g., student records, product inventory).",
            "Desktop Application": "An app that runs on a personal computer (e.g., MS Word, Photoshop).",
            "Mobile Application (App)": "An app designed to run on mobile devices (smartphones, tablets) — iOS (iPhone) or Android.",
            "Web Application (Web App)": "An app that runs in a web browser and is accessed over the internet (e.g., Gmail, Google Docs, online shopping).",
            "GUI (Graphical User Interface)": "A visual interface with windows, icons, and buttons (see Operating System chapter).",
            "Event-Driven Programming": "A programming model where the flow is determined by events (user actions like clicks, key presses) rather than a fixed sequence.",
            "Widget (Control)": "A visual element in a GUI that the user can interact with (button, text box, checkbox, menu).",
            "Debugging": "Finding and fixing errors in the application (see Programming chapter).",
            "Deployment": "The process of releasing and installing the finished application for users to use.",
            "Version Control": "A system that tracks changes to code over time and allows multiple developers to collaborate (e.g., Git, GitHub).",
            "Open Source": "Software whose source code is publicly available for anyone to view, use, and modify (e.g., Linux, Firefox).",
            "Proprietary Software": "Software owned by a company; source code is private and users pay a licence (e.g., MS Windows, Adobe Photoshop)."
        },
        "key_concepts": {
            "app_types": "Three main types: (1) DESKTOP apps run on PCs (MS Word, Photoshop, VLC). Installed locally, use computer resources. (2) MOBILE apps run on smartphones/tablets (WhatsApp, Instagram, games). Distributed via app stores (Google Play, Apple App Store). Native (built for one OS: iOS/Android) or cross-platform. (3) WEB apps run in a browser (Gmail, Google Docs, Netflix). Accessed via URL, no installation, work on any device with a browser. Each has pros/cons: desktop (fast, offline), mobile (portable, touch), web (accessible, updateable).",
            "sdlc_phases": "The Software Development Life Cycle (SDLC) is a structured process: (1) PLANNING — define the project, scope, resources, timeline. (2) REQUIREMENT ANALYSIS — gather what the app must do (user needs, specifications). (3) DESIGN — plan the architecture, UI/UX, database, algorithms (flowcharts, wireframes). (4) IMPLEMENTATION (CODING) — write the program in a programming language. (5) TESTING — find and fix errors (unit, integration, user acceptance testing). (6) DEPLOYMENT — release and install the app for users. (7) MAINTENANCE — update, fix bugs, add features over time. Following SDLC ensures quality, reduces risks, and keeps the project on track.",
            "requirement_gathering": "Before coding, understand what the app must do. Techniques: interviews with users, questionnaires, observing current processes, studying similar apps. Output: a requirements document listing features, inputs, outputs, and constraints. Clear requirements prevent building the wrong thing. Example: a school grade app needs to input marks, calculate averages, display grades, store student data.",
            "ui_ux_design": "UI (User Interface) is what the user sees and clicks — screens, buttons, menus, colours, layout. Good UI is clear, consistent, and easy to navigate. UX (User Experience) is how the user feels — is it easy, fast, enjoyable? Good UX reduces frustration. Design principles: simplicity (don't clutter), consistency (same buttons work the same way), feedback (confirm actions), accessibility (usable by everyone). Wireframes (sketches) and prototypes (interactive models) help design before coding. Tools: Figma, Adobe XD, Sketch.",
            "frontend_backend": "A typical application has two parts. FRONT-END (client side): what the user sees and interacts with — built with HTML (structure), CSS (styling), JavaScript (interactivity) for web apps; Swift/Kotlin for mobile; Python/Tkinter for desktop. BACK-END (server side): the logic, database, and processing that happen behind the scenes — built with Python, Java, PHP, Node.js, etc. The front-end sends requests (e.g., 'login'), the back-end processes them (check password) and sends responses. Example: in an online shop, front-end shows products; back-end handles cart, payment, inventory.",
            "database_role": "A database stores and organises data that an application uses (e.g., user accounts, products, orders). Types: relational (tables with rows/columns, e.g., MySQL, PostgreSQL, SQLite) and non-relational (NoSQL, e.g., MongoDB). The app sends queries to the database (e.g., 'find user with email X') and receives results. Databases ensure data is stored efficiently, securely, and can be retrieved quickly. Example: a school app stores student names, marks, and grades in a database; the app queries it to display reports.",
            "event_driven": "In event-driven programming, the app waits for events (user actions) and responds. Events: clicking a button, typing in a text box, selecting a menu, pressing a key, a timer firing. The programmer writes 'event handlers' (functions) that run when an event occurs. Example: when the user clicks 'Submit', the handler validates the form and saves the data. This model is used in GUIs, web apps, and mobile apps. The app is reactive — it responds to user input rather than running a fixed sequence.",
            "widgets_controls": "GUI applications use widgets (controls) — visual elements the user interacts with. Common widgets: Button (click to trigger an action), Text Box (enter text), Label (display text), CheckBox (on/off selection), RadioButton (choose one of several), ComboBox/Dropdown (select from a list), Slider (choose a value by dragging), Menu (list of options), ListBox (select from multiple items). Each widget has properties (text, colour, size) and events (click, change). Example: a login form has two text boxes (username, password) and a button (Login).",
            "testing_types": "Testing ensures the app works correctly. Types: (1) UNIT TESTING — test individual components/functions in isolation. (2) INTEGRATION TESTING — test how components work together. (3) SYSTEM TESTING — test the complete app. (4) USER ACCEPTANCE TESTING (UAT) — real users test to confirm it meets their needs. (5) PERFORMANCE TESTING — check speed and resource use. (6) SECURITY TESTING — find vulnerabilities. Testing with normal, boundary, and invalid inputs finds bugs. Automated testing tools run tests repeatedly. Good testing reduces errors in production.",
            "version_control": "Version control tracks changes to code over time and enables collaboration. Git is the most popular system. It records every change (who, when, what), allows reverting to previous versions, and lets multiple developers work on the same project without conflicts. GitHub, GitLab, and Bitbucket are online platforms for hosting Git repositories. Benefits: backup, history, collaboration, branching (work on features separately), easy rollback. Essential for professional software development.",
            "open_vs_proprietary": "OPEN-SOURCE software: source code is public; anyone can view, use, modify, and distribute it (often free). Examples: Linux, Firefox, VLC, Python, LibreOffice. Benefits: transparency, community development, free, customisable. PROPRIETARY (closed-source) software: owned by a company; source code is private; users pay a licence and cannot modify. Examples: MS Windows, Adobe Photoshop, MS Office. Benefits: professional support, polished, secure (code hidden). Both models coexist; many apps mix (open-source core, proprietary features).",
            "app_development_tools": "Tools used in development: IDE (Integrated Development Environment) — combines editor, compiler, debugger (e.g., VS Code, PyCharm, Eclipse). Text editors (Notepad++, Sublime). Version control (Git, GitHub). Design tools (Figma, Adobe XD). Testing tools (Selenium, JUnit). Database tools (MySQL Workbench). Build tools (make, Maven). Cloud platforms (AWS, Google Cloud) for deployment. Choosing the right tools improves productivity and code quality.",
            "publishing_apps": "To publish a mobile app: develop, test, create app store listing (description, screenshots), submit to Google Play (Android) or Apple App Store (iOS) for review, pay a fee (if required), and release. Web apps: host on a server (or cloud), buy a domain name, deploy code. Desktop apps: distribute via website or app store, provide an installer. Marketing and user feedback help improve the app after release."
        },
        "notable_figures": [
            "Linus Torvalds (1969-) — created the Linux kernel (1991) and Git (2005), driving open-source development",
            "Marc Andreessen (1971-) — co-created the Mosaic web browser (1993), popularising the web and web applications",
            "Guido van Rossum (1956-) — created Python (1991), widely used in application and web development"
        ],
        "important_events": [
            "1991 — Linus Torvalds released the Linux kernel, launching open-source software development",
            "1993 — Mosaic browser released, making the web accessible and enabling web applications",
            "2005 — Linus Torvalds created Git for version control; 2008 — first iPhone App Store launched",
            "2008 — Apple App Store and Android Market (Google Play) revolutionised mobile app distribution"
        ],
        "worked_examples": [
            {"topic": "App types", "question": "Differentiate between a desktop application, a mobile app, and a web app. Give one example of each.", "answer": "Desktop app: runs on a PC, installed locally (e.g., MS Word, Photoshop). Mobile app: runs on a smartphone/tablet (e.g., WhatsApp, Instagram). Web app: runs in a browser, accessed over the internet (e.g., Gmail, Google Docs)."},
            {"topic": "SDLC", "question": "List the phases of the Software Development Life Cycle (SDLC).", "answer": "1. Planning, 2. Requirement Analysis, 3. Design, 4. Implementation (Coding), 5. Testing, 6. Deployment, 7. Maintenance."},
            {"topic": "Front-end vs Back-end", "question": "What is the difference between the front-end and back-end of an application?", "answer": "Front-end: the part users see and interact with (interface, built with HTML/CSS/JavaScript). Back-end: the part that runs behind the scenes (server, database, logic — built with Python/Java/PHP). The front-end sends requests; the back-end processes them."},
            {"topic": "Event-driven", "question": "What is event-driven programming? Give an example of an event.", "answer": "Event-driven programming is a model where the app responds to user actions (events) rather than running a fixed sequence. Example events: clicking a button, typing in a text box, selecting a menu item. When the user clicks 'Submit', an event handler validates and saves the data."}
        ],
        "exercises": [
            {"question": "What is an application? Name three types of applications with an example of each.", "answer": "An application is software that performs specific tasks for the user. Types: Desktop (MS Word), Mobile (WhatsApp), Web (Gmail)."},
            {"question": "List the seven phases of the Software Development Life Cycle (SDLC).", "answer": "Planning, Requirement Analysis, Design, Implementation (Coding), Testing, Deployment, Maintenance."},
            {"question": "What is the difference between front-end and back-end development?", "answer": "Front-end: user-facing part (interface, HTML/CSS/JavaScript). Back-end: server-side logic and database (Python/Java/PHP). Front-end sends requests; back-end processes them."},
            {"question": "What is a database? Why is it important in application development?", "answer": "A database is an organised collection of data. It is important because applications need to store, retrieve, and manage data (e.g., user accounts, products, orders) efficiently and securely."},
            {"question": "What is event-driven programming? Name three types of events.", "answer": "A programming model where the app responds to user actions (events). Events: button click, text input, menu selection, key press, timer."},
            {"question": "Differentiate between open-source and proprietary software. Give one example of each.", "answer": "Open-source: source code is public, free to use/modify (e.g., Linux, Firefox). Proprietary: owned by a company, private code, paid licence (e.g., MS Windows, Adobe Photoshop)."},
            {"question": "What is version control? Why is Git important?", "answer": "Version control tracks code changes over time and enables collaboration. Git is important because it records history, allows reverting, enables multiple developers to work together, and supports branching."},
            {"question": "What is the role of the UI/UX in application development?", "answer": "UI (User Interface) is what users see and interact with (screens, buttons). UX (User Experience) is how users feel using the app. Good UI/UX makes the app easy, efficient, and enjoyable to use."},
            {"question": "Name four types of testing in application development.", "answer": "Unit testing, Integration testing, System testing, User Acceptance Testing (UAT), Performance testing, Security testing."},
            {"question": "What tools are used in application development? Name an IDE and a version control system.", "answer": "Tools: IDE (VS Code, PyCharm), text editors, version control (Git), design tools (Figma), testing tools. IDE: Visual Studio Code. Version control: Git/GitHub."}
        ],
        "key_facts": [
            "The Software Development Life Cycle (SDLC) ensures software is built systematically and with quality.",
            "Web apps run in a browser; mobile apps run on smartphones; desktop apps run on PCs.",
            "The front-end is what users see; the back-end handles logic and data behind the scenes.",
            "Git is the most popular version control system; GitHub is the leading hosting platform.",
            "Linux (open-source) powers most servers, Android phones, and supercomputers.",
            "Event-driven programming is the basis of GUIs, web apps, and mobile apps.",
            "A database stores and organises the data an application uses.",
            "The first App Store (Apple) launched in 2008, revolutionising mobile app distribution.",
            "Good UI/UX design is critical for user satisfaction and app success.",
            "Testing (unit, integration, system, UAT) ensures the app works correctly before release."
        ],
        "enriched_topics": [
            {
                "topic": "The Software Development Life Cycle (SDLC)",
                "sub_topic": "A Structured Approach to Building Applications",
                "detailed_content": "The SDLC is a systematic process for developing high-quality software. It has seven phases: (1) PLANNING — define the project goal, scope, budget, timeline, and resources. Identify feasibility (technical, economic, operational). (2) REQUIREMENT ANALYSIS — gather and document what the application must do. Techniques: interviews, questionnaires, observation, studying existing systems. Output: a Software Requirements Specification (SRS) document. (3) DESIGN — plan the solution architecture. Create UI/UX wireframes, database schema, algorithms (flowcharts/pseudocode), and technical specifications. Decide on programming languages, frameworks, and tools. (4) IMPLEMENTATION (CODING) — programmers write the actual code following the design. Use coding standards, comments, and version control. (5) TESTING — find and fix defects. Types: unit (individual components), integration (components together), system (whole app), user acceptance (real users). Test with normal, boundary, and invalid data. (6) DEPLOYMENT — release the app to users. Install on servers (web), publish to app stores (mobile), or distribute installers (desktop). (7) MAINTENANCE — fix bugs, update features, improve performance, adapt to new platforms. This phase lasts the longest. Following SDLC reduces risks, ensures quality, and keeps projects on time and budget. Agile and Waterfall are two SDLC methodologies.",
                "key_concepts": ["SDLC", "planning", "requirement analysis", "design", "implementation", "testing", "deployment", "maintenance", "SRS"],
                "formulas": [],
                "examples": ["Planning: define scope and budget", "Design: create wireframes and database schema", "Testing: unit, integration, system, UAT", "Maintenance: fix bugs, add features"],
                "experiment": "Plan a simple app (e.g., a to-do list). Go through SDLC phases: (1) Planning: goal = help users track tasks. (2) Requirements: add task, mark done, delete, list tasks. (3) Design: sketch the UI (text box + button + list), decide to use Python. (4) Implementation: write the code. (5) Testing: try adding, completing, deleting tasks. (6) Deployment: run it on your computer. (7) Maintenance: add a feature (e.g., due dates). Document each phase."
            },
            {
                "topic": "Front-End and Back-End Development",
                "sub_topic": "How Modern Applications Are Built",
                "detailed_content": "Most applications have two parts that work together. FRONT-END (Client Side): the user interface — everything the user sees and interacts with. For web apps: HTML (structure/content), CSS (styling/layout, colours, fonts), JavaScript (interactivity, dynamic behaviour). For mobile: Swift (iOS), Kotlin/Java (Android). For desktop: Python with Tkinter/PyQt, C# with .NET. The front-end runs on the user's device (browser or app). BACK-END (Server Side): the logic, database, and processing that happen behind the scenes — invisible to the user. Built with Python (Django, Flask), Java (Spring), PHP, Node.js, Ruby (Rails). The back-end handles: user authentication (login), business logic (calculations, rules), database operations (store/retrieve data), and API endpoints (how the front-end communicates with the server). DATABASE: stores data (MySQL, PostgreSQL, MongoDB). The front-end sends requests (e.g., 'log in with this username/password'), the back-end verifies against the database and sends a response (success/fail). Example: Instagram — front-end shows the feed and lets you post; back-end stores photos, manages accounts, processes likes. API (Application Programming Interface) connects front-end and back-end. Understanding both sides is key to full-stack development.",
                "key_concepts": ["front-end", "back-end", "HTML", "CSS", "JavaScript", "server", "database", "API", "full-stack", "authentication"],
                "formulas": [],
                "examples": ["Front-end: HTML/CSS/JavaScript (web), Swift (iOS)", "Back-end: Python/Django, Node.js, PHP", "Database: MySQL, PostgreSQL, MongoDB", "API: front-end sends request → back-end responds"],
                "experiment": "Explore a web app (e.g., a login page). Use browser Developer Tools (F12): the 'Elements' tab shows the front-end (HTML/CSS); the 'Network' tab shows requests sent to the back-end when you log in. Observe how the front-end sends data and the back-end responds. Build a simple two-part app: front-end (HTML form) + back-end (Python script that checks a password) to see the interaction."
            },
            {
                "topic": "Application Testing and Version Control",
                "sub_topic": "Ensuring Quality and Collaborating Effectively",
                "detailed_content": "TESTING is critical to ensure an application works correctly and is free of bugs. Types: (1) UNIT TESTING — test individual functions/components in isolation (e.g., does the 'add' function return the correct sum?). (2) INTEGRATION TESTING — test how components work together (e.g., does the login form correctly communicate with the database?). (3) SYSTEM TESTING — test the complete application as a whole. (4) USER ACCEPTANCE TESTING (UAT) — real users test to confirm the app meets their needs. (5) PERFORMANCE TESTING — check speed, memory, and load handling. (6) SECURITY TESTING — find vulnerabilities (e.g., SQL injection, weak passwords). Test with NORMAL data (expected inputs), BOUNDARY data (edges: 0, max value), and INVALID data (wrong types, empty) to find hidden bugs. Automated testing tools run tests repeatedly. VERSION CONTROL tracks code changes and enables collaboration. Git is the standard system: it records every change (who, when, what), allows reverting to previous versions, and lets multiple developers work simultaneously without overwriting each other. Branches let developers work on features separately, then merge. GitHub, GitLab, and Bitbucket host Git repositories online. Benefits: backup, history, collaboration, easy rollback, code review. Professional developers use version control for every project. Combining testing and version control produces reliable, maintainable software.",
                "key_concepts": ["testing", "unit testing", "integration", "UAT", "performance", "security", "Git", "version control", "branching", "GitHub"],
                "formulas": [],
                "examples": ["Unit test: check add(2,3) returns 5", "Boundary test: input 0, max value, negative", "Git: commit changes, create branches, merge", "GitHub: host code, collaborate, review"],
                "experiment": "Write a small program (e.g., a calculator). Test it: normal (2+3=5), boundary (0+0=0), invalid (divide by zero). Use Git: install Git, create a repository, commit your code, make a change, commit again. Create a branch, add a feature, merge it back. Observe the history (git log). This demonstrates testing and version control in practice."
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
        "subject": "Computer Applications",
        "class": 8,
        "board": "ICSE",
        "textbook": "Trackpad / Concise Computer Applications",
        "academic_year": "2026-27",
        "total_chapters": len(CHAPTERS),
        "description": "Comprehensive ICSE Class 8 Computer Applications dataset covering OS, spreadsheets, flowcharts, networks, programming, and app development."
    },
    "chapters": CHAPTERS
}

# Write JSON
json_path = OUT / "icse_class8_computer_applications_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print(f"Written: {json_path} ({json_path.stat().st_size} bytes)")

# Write RAG CSV (granular rows from definitions, key_concepts, examples, exercises, facts)
csv_path = OUT / "icse_class8_computer_applications_rag.csv"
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
enr_path = OUT / "icse_class8_computer_applications_enriched_rag.csv"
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

print(f"\nDone! Built ICSE Class 8 Computer Applications dataset with {len(CHAPTERS)} chapters.")
