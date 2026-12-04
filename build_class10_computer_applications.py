#!/usr/bin/env python3
"""
Build ICSE Class 10 Computer Applications dataset in the same format as Class 6/7/8/9/10.
Generates:
  - class10/computer_applications/icse_class10_computer_applications_complete.json
  - class10/computer_applications/icse_class10_computer_applications_rag.csv
  - class10/computer_applications/icse_class10_computer_applications_enriched_rag.csv

ICSE Class 10 Computer Applications (Concise Computer Applications - Selina Publishers) Chapters:
1.  Object-Oriented Programming (OOP) Concepts
2.  Classes and Objects
3.  Methods
4.  Constructors
5.  Inheritance
6.  Polymorphism
7.  Data Abstraction and Encapsulation
8.  Static and Final Keywords
9.  Exception Handling
10. File I/O Handling
11. Arrays (1D and 2D)
12. Binary Search and Linear Search
"""
import json, csv, os
from pathlib import Path
from datetime import date

OUT = Path("/opt/sandbox/workspace/pokee_claw_workspace_20261204/icse-class6-datasets/class10/computer_applications")
OUT.mkdir(parents=True, exist_ok=True)

TODAY = date.today().isoformat()

CHAPTERS = [
    {
        "id": 1,
        "title": "Object-Oriented Programming (OOP) Concepts",
        "definitions": {
            "Object-Oriented Programming (OOP)": "A programming paradigm that organises software design around data (objects) and the methods that operate on them, rather than functions and logic. Based on the concepts of classes and objects.",
            "Class": "A blueprint or template that defines the properties (attributes/fields) and behaviours (methods) common to a group of objects. It is a logical entity and does not occupy memory until an object is created.",
            "Object": "A real-world entity that has state (attributes) and behaviour (methods). It is an instance of a class and occupies memory. Example: a car, a student, a book.",
            "Attribute (Field/Property)": "A variable that holds the state/data of an object (e.g., a Car object has attributes like colour, model, speed).",
            "Method (Behaviour)": "A function defined inside a class that describes what an object can do (e.g., a Car object has methods like start(), stop(), accelerate()).",
            "Encapsulation": "The bundling of data (attributes) and methods (behaviours) that operate on the data into a single unit (class), and restricting direct access to some components (data hiding).",
            "Abstraction": "The process of hiding implementation details and showing only the essential features of an object to the user (e.g., driving a car without knowing how the engine works).",
            "Inheritance": "The mechanism by which a new class (child/subclass) acquires the properties and behaviours of an existing class (parent/superclass), promoting code reusability.",
            "Polymorphism": "The ability of a message/function/method to behave in more than one form. 'Poly' = many, 'morph' = forms. Examples: method overloading and method overriding.",
            "Message Passing": "The process by which objects communicate with each other by calling each other's methods (sending messages).",
            "Instance variable": "A variable declared inside a class but outside any method; each object has its own copy.",
            "Constructor": "A special method that is automatically called when an object is created; used to initialise the object's state. Has the same name as the class.",
            "this keyword": "A reference variable in Java that refers to the current object; used to access instance variables and methods of the current object.",
            "Superclass (Parent class)": "The class being inherited from; also called the base class.",
            "Subclass (Child class)": "The class that inherits from another class; also called the derived class."
        },
        "key_concepts": {
            "oop_vs_procedural": "Procedural programming focuses on functions and procedures (top-down), while OOP focuses on data and objects (bottom-up). OOP provides better data security (encapsulation), code reusability (inheritance), and flexibility (polymorphism).",
            "class_is_template": "A class is a logical blueprint; it does not take memory. Objects are physical instances that occupy memory. Example: 'Student' is a class; 'Rahul, Class 10' is an object.",
            "object_has_state_and_behaviour": "Every object has state (data/attributes) and behaviour (methods). A Dog object has state (colour, breed, age) and behaviour (bark, eat, sleep).",
            "four_pillars_of_oop": "The four main features of OOP: (1) Encapsulation (data hiding), (2) Abstraction (hiding complexity), (3) Inheritance (code reusability), (4) Polymorphism (many forms).",
            "encapsulation_data_hiding": "Encapsulation wraps data and methods into a class and restricts access to internal data (using private access modifier). This protects data from accidental modification and external interference.",
            "abstraction_implementation_hiding": "Abstraction shows only essential features and hides background details. Example: using a mobile phone (you know how to call, not how the circuit works). Achieved in Java using abstract classes and interfaces.",
            "inheritance_reusability": "Inheritance allows a subclass to reuse code from the superclass, reducing redundancy. The subclass can add new features or override existing ones. Example: a 'Vehicle' class can be extended to 'Car', 'Bike', 'Truck'.",
            "polymorphism_types": "Two types: (1) Compile-time (static) polymorphism — method overloading (same name, different parameters). (2) Runtime (dynamic) polymorphism — method overriding (same name, same parameters in parent and child).",
            "message_passing": "Objects interact by calling each other's methods. Example: car1.start() sends a 'start' message to the car1 object, which executes the start() method.",
            "instance_vs_local_variables": "Instance variables are declared in a class (outside methods) and belong to each object. Local variables are declared inside a method and exist only during method execution.",
            "constructors_initialise": "A constructor initialises an object when it is created. It has the same name as the class, no return type (not even void), and is called automatically using 'new'.",
            "this_refers_current_object": "The 'this' keyword refers to the current object. It is used to distinguish instance variables from parameters with the same name (e.g., this.name = name)."
        },
        "notable_figures": [
            "Alan Kay (b. 1940) — coined the term 'Object-Oriented Programming' (1960s); developed Smalltalk, the first OOP language",
            "Bjarne Stroustrup (b. 1950) — created C++ (1983), the first widely-used OOP language with classes",
            "James Gosling (b. 1955) — lead designer of Java (1995) at Sun Microsystems; 'Father of Java'",
            "Simula (Ole-Johan Dahl & Kristen Nygaard, 1960s) — the first language to introduce classes and objects"
        ],
        "important_events": [
            "1960s — Simula language introduced classes and objects (Dahl & Nygaard)",
            "1967 — Alan Kay coined the term 'Object-Oriented Programming'",
            "1983 — Bjarne Stroustrup released C++, bringing OOP to mainstream",
            "1995 — James Gosling and team released Java at Sun Microsystems"
        ],
        "worked_examples": [
            {"topic": "Class and Object", "question": "Define a class and an object. How are they related?", "answer": "A class is a blueprint/template that defines attributes and methods. An object is an instance of a class. Example: 'Car' is a class; 'myCar' (a red Toyota) is an object created from the Car class."},
            {"topic": "OOP Features", "question": "Name the four main features of OOP and briefly explain each.", "answer": "1. Encapsulation — bundling data and methods, hiding internal details. 2. Abstraction — showing only essential features. 3. Inheritance — acquiring properties of a parent class. 4. Polymorphism — ability to take many forms."},
            {"topic": "Object Creation", "question": "How do you create an object in Java? Write an example.", "answer": "Using the 'new' keyword: ClassName objName = new ClassName(); Example: Student s = new Student(); This allocates memory and calls the constructor."},
            {"topic": "this Keyword", "question": "What is the use of the 'this' keyword? Give an example.", "answer": "'this' refers to the current object. It distinguishes instance variables from parameters: void setName(String name) { this.name = name; }"},
            {"topic": "Message Passing", "question": "What is message passing? Give an example.", "answer": "Message passing is when one object calls another object's method. Example: car1.start() — the object car1 receives the 'start' message and executes its start() method."}
        ],
        "exercises": [
            {"question": "What is Object-Oriented Programming? List its advantages.", "answer": "OOP is a programming paradigm based on objects containing data and methods. Advantages: code reusability (inheritance), data security (encapsulation), flexibility (polymorphism), easier maintenance and debugging."},
            {"question": "Differentiate between a class and an object.", "answer": "Class: logical blueprint, no memory allocation, defined once. Object: physical instance, occupies memory, can create many from one class."},
            {"question": "Explain encapsulation with an example.", "answer": "Encapsulation bundles data and methods in a class and hides data using private access. Example: a BankAccount class with private balance and public deposit()/withdraw() methods to control access."},
            {"question": "What is abstraction? How is it different from encapsulation?", "answer": "Abstraction hides implementation details and shows only features (what an object does). Encapsulation hides data (how it's stored). Abstraction = design level; Encapsulation = implementation level."},
            {"question": "Define inheritance. What is its main benefit?", "answer": "Inheritance is when a subclass acquires properties and methods of a superclass. Main benefit: code reusability — common code is written once in the parent and reused in children."},
            {"question": "What is polymorphism? Name its two types.", "answer": "Polymorphism means 'many forms' — a method behaving differently in different situations. Types: (1) Compile-time (method overloading), (2) Runtime (method overriding)."},
            {"question": "What is a constructor? State its two main characteristics.", "answer": "A constructor initialises an object. Characteristics: (1) Same name as the class, (2) No return type (not even void). It is called automatically when an object is created."},
            {"question": "What does the 'this' keyword refer to? When is it used?", "answer": "'this' refers to the current object. It is used to access instance variables/methods of the current object, especially when parameter names shadow instance variable names."},
            {"question": "Differentiate between instance variables and local variables.", "answer": "Instance variables: declared in a class (outside methods), one copy per object, default values assigned. Local variables: declared inside a method, exist only during method execution, must be initialised before use."},
            {"question": "Write the syntax to create an object in Java and explain each part.", "answer": "ClassName objectName = new ClassName(); Left: ClassName (type), objectName (reference). Right: 'new' (allocates memory), ClassName() (calls constructor). Example: Student s = new Student();"}
        ],
        "key_facts": [
            "The term 'Object-Oriented Programming' was coined by Alan Kay in the 1960s.",
            "Simula (1960s) was the first programming language to introduce classes and objects.",
            "Java was released in 1995 by James Gosling at Sun Microsystems.",
            "Every Java program is written inside a class — Java is a purely object-oriented language.",
            "Objects communicate through message passing (calling each other's methods).",
            "A class is a logical entity (no memory); an object is a physical entity (occupies memory).",
            "The four pillars of OOP are Encapsulation, Abstraction, Inheritance, and Polymorphism.",
            "Smalltalk, developed by Alan Kay's team, was the first truly object-oriented language."
        ],
        "enriched_topics": [
            {
                "topic": "The Evolution of Programming Paradigms",
                "sub_topic": "From Procedural to Object-Oriented Programming",
                "detailed_content": "Programming paradigms have evolved to manage increasing software complexity. Early programming used machine language and assembly (low-level, hardware-specific). Then came procedural programming (Fortran, C, Pascal) — top-down design focusing on functions and procedures, with data separate from functions. As programs grew larger, procedural programming faced challenges: data was vulnerable (any function could modify it), code duplication was high, and maintenance was difficult. Object-Oriented Programming (OOP) emerged in the 1960s (Simula) to address these issues by organising code around objects that combine data and behaviour. OOP provides data hiding (encapsulation), code reusability (inheritance), and flexibility (polymorphism). Languages like C++ (1983) added OOP to C, and Java (1995) made OOP the standard. Modern software — operating systems, apps, games — is built using OOP principles. Understanding this evolution helps appreciate why OOP is the dominant paradigm today.",
                "key_concepts": ["procedural programming", "top-down design", "data hiding", "code reusability", "software complexity", "paradigm shift"],
                "formulas": [],
                "examples": ["C is procedural; C++ is procedural + OOP; Java is purely OOP", "Large software (Windows, Android) uses OOP for maintainability", "Procedural code becomes hard to manage beyond ~1000 lines"],
                "experiment": "Write the same program (e.g., manage student records) in procedural style (separate functions and data) and OOP style (Student class with methods). Compare the two: the OOP version is more organised, reusable, and easier to extend."
            },
            {
                "topic": "Encapsulation vs Abstraction — A Deeper Look",
                "sub_topic": "Two Complementary OOP Principles",
                "detailed_content": "Encapsulation and abstraction are often confused but serve different purposes. Encapsulation is about implementation — it bundles data and methods into a class and restricts access to internal data (using private/protected access modifiers). It protects data from accidental modification and external interference. Example: a BankAccount class keeps 'balance' private and exposes deposit()/withdraw() methods. Abstraction is about design — it hides complexity and shows only essential features. It focuses on 'what' an object does, not 'how'. Example: a TV remote has buttons (features) but you don't need to know the internal circuitry. In Java, encapsulation is achieved using access modifiers (private, public, protected), while abstraction is achieved using abstract classes and interfaces. Together, they provide robust, secure, and maintainable code: encapsulation protects the data, abstraction simplifies the interface. A real-world analogy: a car — encapsulation is the engine covered by a hood (hiding internal parts); abstraction is the steering wheel and pedals (you use them without knowing how they work internally).",
                "key_concepts": ["encapsulation", "abstraction", "access modifiers", "private", "public", "abstract class", "interface", "data hiding"],
                "formulas": [],
                "examples": ["Encapsulation: private int balance; public void deposit() — data hidden, method exposed", "Abstraction: abstract class Shape { abstract void draw(); } — implementation hidden", "A mobile phone: you use call/send SMS (abstraction) without knowing the chip design (encapsulation)"],
                "experiment": "Create a class 'ATM' with a private 'pin' and 'balance'. Provide public methods checkBalance() and withdraw(). Show that the user can only interact through methods (encapsulation) and doesn't see how the balance is calculated (abstraction). Try to access 'pin' directly from outside — it fails (data is hidden)."
            },
            {
                "topic": "Objects and Message Passing in Real Systems",
                "sub_topic": "How Objects Interact in Object-Oriented Design",
                "detailed_content": "In OOP, objects are independent entities that interact by sending messages (calling each other's methods). This mimics real-world interactions: a customer (object) places an order (sends a message) to a restaurant (object), which prepares the food (executes a method). Message passing is the foundation of object interaction. When object A calls object B's method, A is the sender and B is the receiver. The method may return a result to A. This loose coupling allows objects to be developed, tested, and modified independently. Good OOP design minimises direct data access between objects — they communicate only through methods (message passing), which maintains encapsulation. Example: in an online shopping system, a 'Cart' object calls 'Product' objects' getPrice() method to calculate the total. The Cart doesn't access the Product's price field directly — it sends a message (method call). This design is flexible: the Product can change how it calculates price without affecting the Cart. Message passing also enables polymorphism — the same message (method call) can produce different results depending on the object receiving it.",
                "key_concepts": ["message passing", "object interaction", "loose coupling", "sender", "receiver", "method call", "encapsulation", "polymorphism"],
                "formulas": [],
                "examples": ["Customer.order(restaurant) — customer sends 'order' message to restaurant", "cart.addProduct(product) — cart calls product's methods", "Same message 'draw()' produces different results for Circle, Square, Triangle (polymorphism)"],
                "experiment": "Design a simple banking system: a 'Customer' object and a 'BankAccount' object. The Customer sends messages (method calls) like deposit(), withdraw(), checkBalance() to the BankAccount. The Customer never accesses the balance directly — all interaction is through message passing. This demonstrates encapsulation and object communication."
            }
        ]
    },
    {
        "id": 2,
        "title": "Classes and Objects",
        "definitions": {
            "Class": "A user-defined blueprint or template from which objects are created. It defines the attributes (data members) and methods (member functions) that the objects will have.",
            "Object": "A real-world entity that is an instance of a class. It has state (attributes), behaviour (methods), and identity (unique reference).",
            "Data member (Field/Attribute)": "A variable declared inside a class that holds the data (state) of an object. Also called instance variable.",
            "Member function (Method)": "A function defined inside a class that describes the behaviour of an object.",
            "Object reference": "A variable that holds the memory address (location) of an object. Used to access the object's members.",
            "new keyword": "A Java keyword used to create (instantiate) an object. It allocates memory for the object and returns a reference to it.",
            "Default constructor": "A no-argument constructor automatically provided by Java if no constructor is defined in the class.",
            "Parameterised constructor": "A constructor that takes one or more arguments to initialise the object with specific values.",
            "Instance": "Another term for an object — a specific occurrence of a class.",
            "Dot operator (.)": "The operator used to access the members (variables and methods) of an object through its reference. Example: obj.method(), obj.variable.",
            "Garbage collector": "A Java feature that automatically frees memory occupied by objects that are no longer referenced.",
            "null reference": "A reference that does not point to any object. Attempting to access members through a null reference causes a NullPointerException.",
            "Access modifier": "Keywords (public, private, protected, default) that control the visibility of class members.",
            "Default value": "The initial value automatically assigned to instance variables if not explicitly initialised (0 for int, 0.0 for double, false for boolean, null for objects).",
            "Class body": "The content between the opening and closing braces of a class, containing data members and methods."
        },
        "key_concepts": {
            "class_definition_syntax": "A class is defined using the 'class' keyword: [access_modifier] class ClassName { // data members and methods }. Example: public class Student { int rollNo; String name; }",
            "object_instantiation": "An object is created using 'new': ClassName obj = new ClassName(); The 'new' keyword allocates memory and returns a reference. Example: Student s = new Student();",
            "two_part_object_creation": "Object creation has two parts: (1) Declaration: Student s; (creates a reference variable). (2) Instantiation: s = new Student(); (creates the object and assigns its address to s). Can be combined: Student s = new Student();",
            "accessing_members": "Object members are accessed using the dot operator: obj.variableName and obj.methodName(). Example: s.rollNo = 1; s.display();",
            "default_constructor": "If no constructor is defined, Java provides a default no-arg constructor that initialises instance variables to default values. Once a constructor is defined, the default one is NOT provided.",
            "parameterised_constructor": "A constructor with parameters allows initialising an object with specific values at creation: Student(int r, String n) { rollNo = r; name = n; }. Created as: Student s = new Student(1, \"Rahul\");",
            "instance_variables_per_object": "Each object has its own copy of instance variables. Changing one object's variable does not affect another's. Example: s1.rollNo = 1; s2.rollNo = 2; — they are independent.",
            "memory_allocation": "When 'new' is used, memory is allocated on the heap. The reference variable (on the stack) stores the address. When the object is no longer referenced, the garbage collector reclaims the memory.",
            "null_pointer_exception": "If a reference is null (no object) and you try to access its members, Java throws a NullPointerException. Always ensure a reference points to a valid object before use.",
            "access_modifiers": "public — accessible everywhere; private — accessible only within the class; protected — accessible within the class and subclasses; default (no modifier) — accessible within the same package. Private data members are accessed through public methods (getters/setters).",
            "default_values": "Instance variables get default values if not initialised: int→0, double→0.0, char→\\0, boolean→false, object references→null. Local variables must be explicitly initialised before use.",
            "class_is_logical_object_is_physical": "A class is a logical blueprint (no memory); an object is a physical instance (occupies memory). One class can create many objects, each with its own state."
        },
        "notable_figures": [
            "James Gosling (b. 1955) — created Java (1995) at Sun Microsystems; designed its class-based OOP model",
            "Bjarne Stroustrup (b. 1950) — created C++ (1983), introducing classes to C",
            "Ole-Johan Dahl & Kristen Nygaard (1960s) — designed Simula, the first language with classes and objects",
            "Guido van Rossum (b. 1956) — created Python (1991), a multi-paradigm language with strong OOP support"
        ],
        "important_events": [
            "1960s — Simula introduced the concept of classes and objects",
            "1983 — C++ (with classes) released by Bjarne Stroustrup",
            "1991 — Java project 'Oak' started at Sun Microsystems (led by James Gosling)",
            "1995 — Java 1.0 officially released to the public"
        ],
        "worked_examples": [
            {"topic": "Class Definition", "question": "Define a class 'Book' with attributes title, author, and price.", "answer": "class Book { String title; String author; double price; } This defines a blueprint for Book objects with three attributes."},
            {"topic": "Object Creation", "question": "Create two Book objects and assign values to them.", "answer": "Book b1 = new Book(); b1.title = \"Java\"; b1.author = \"Gosling\"; b1.price = 500.0; Book b2 = new Book(); b2.title = \"Python\"; b2.author = \"Rossum\"; b2.price = 450.0;"},
            {"topic": "Parameterised Constructor", "question": "Write a parameterised constructor for the Book class and create an object.", "answer": "class Book { String title; double price; Book(String t, double p) { title = t; price = p; } } Book b = new Book(\"Java\", 500.0);"},
            {"topic": "Accessing Members", "question": "How do you access the title of object b1? Write the statement.", "answer": "Using the dot operator: b1.title. To assign: b1.title = \"Java\"; To read: System.out.println(b1.title);"},
            {"topic": "Default Values", "question": "What are the default values of instance variables in a class?", "answer": "int→0, double→0.0, char→\\0, boolean→false, String/object references→null. These are assigned automatically if not explicitly initialised."}
        ],
        "exercises": [
            {"question": "What is a class? Write the syntax to define a class in Java.", "answer": "A class is a blueprint for objects. Syntax: [modifier] class ClassName { // data members and methods }. Example: public class Student { int rollNo; String name; }"},
            {"question": "What is an object? How do you create an object in Java?", "answer": "An object is an instance of a class with state and behaviour. Created using 'new': ClassName obj = new ClassName(); Example: Student s = new Student();"},
            {"question": "Differentiate between a class and an object.", "answer": "Class: logical template, no memory, defined once. Object: physical instance, occupies memory, can create many. Class is the blueprint; object is the building made from it."},
            {"question": "What is the 'new' keyword? What does it do?", "answer": "'new' is used to create (instantiate) an object. It allocates memory on the heap, calls the constructor, and returns a reference to the object. Example: Student s = new Student();"},
            {"question": "What is the dot operator? Give an example.", "answer": "The dot (.) operator accesses an object's members (variables and methods). Example: s.rollNo = 1; s.display(); where s is the object reference."},
            {"question": "What happens if no constructor is defined in a class?", "answer": "Java provides a default no-argument constructor that initialises instance variables to their default values (0, 0.0, null, false)."},
            {"question": "What is a parameterised constructor? Write an example.", "answer": "A constructor that takes arguments to initialise an object. Example: Student(int r, String n) { rollNo = r; name = n; }. Created as: Student s = new Student(1, \"Rahul\");"},
            {"question": "What is a NullPointerException? When does it occur?", "answer": "A NullPointerException occurs when you try to access members of an object through a null reference (a reference that doesn't point to any object). Example: Student s = null; s.display(); // throws exception"},
            {"question": "What are access modifiers? Name the types in Java.", "answer": "Access modifiers control the visibility of class members. Types: public (everywhere), private (only in class), protected (class + subclasses), default (same package)."},
            {"question": "Why does each object have its own copy of instance variables? Illustrate.", "answer": "Each object occupies separate memory, so instance variables are independent. Example: Student s1 = new Student(); s1.rollNo = 1; Student s2 = new Student(); s2.rollNo = 2; — changing s1.rollNo doesn't affect s2.rollNo."}
        ],
        "key_facts": [
            "The 'new' keyword allocates memory on the heap and returns a reference to the object.",
            "If no constructor is defined, Java provides a default no-arg constructor.",
            "Once a constructor is defined, the default constructor is NOT automatically provided.",
            "Instance variables get default values (0, 0.0, null, false); local variables must be initialised.",
            "The garbage collector automatically reclaims memory of unreferenced objects.",
            "A NullPointerException occurs when accessing members through a null reference.",
            "Java is a purely object-oriented language — every program must be inside a class.",
            "The dot operator (.) is used to access object members: obj.member."
        ],
        "enriched_topics": [
            {
                "topic": "Memory Management in Java — Stack vs Heap",
                "sub_topic": "How Objects Are Stored in Memory",
                "detailed_content": "Java manages memory using two areas: the stack and the heap. The stack stores local variables and method calls (LIFO — last in, first out). Each method call creates a stack frame that is removed when the method returns. The heap stores objects and their instance variables (dynamically allocated). When you write 'Student s = new Student();', the reference variable 's' is stored on the stack (it holds an address), while the actual Student object is created on the heap. The reference 's' points to (holds the address of) the heap object. When 's' goes out of scope, the stack frame is removed, but the heap object remains until the garbage collector detects it is unreferenced and reclaims its memory. This separation allows efficient memory use: stack memory is fast and automatic; heap memory is flexible and managed. Understanding this helps explain concepts like reference vs object, garbage collection, and why modifying an object through one reference affects all references to it (they point to the same heap object).",
                "key_concepts": ["stack memory", "heap memory", "reference variable", "object", "garbage collection", "scope", "LIFO"],
                "formulas": [],
                "examples": ["Student s = new Student() — 's' on stack, object on heap", "Two references to the same object: Student s1 = new Student(); Student s2 = s1; — both point to the same heap object", "When s goes out of scope, the stack frame is popped; the heap object is garbage-collected if no other reference exists"],
                "experiment": "Write a program: Student s1 = new Student(); s1.rollNo = 1; Student s2 = s1; s2.rollNo = 2; System.out.println(s1.rollNo); — output is 2, proving s1 and s2 reference the same object. Then set s1 = null; — s2 still works, showing independent references."
            },
            {
                "topic": "Constructors — Deep Dive",
                "sub_topic": "Object Initialisation and Overloading",
                "detailed_content": "A constructor is a special method called automatically when an object is created. It initialises the object's state. Key features: (1) Same name as the class, (2) No return type (not even void), (3) Called using 'new'. Types: (1) Default constructor — no arguments, provided by Java if none is defined. (2) Parameterised constructor — takes arguments to set initial values. (3) Copy constructor — takes an object of the same class to copy its values (Java doesn't have a built-in copy constructor; you write one). Constructor overloading: a class can have multiple constructors with different parameter lists (like method overloading). Example: Book() { price = 0; }, Book(String t) { title = t; price = 0; }, Book(String t, double p) { title = t; price = p; }. The 'this()' keyword calls another constructor in the same class (must be the first statement). Constructors ensure objects are created in a valid state and reduce the need for separate initialisation code.",
                "key_concepts": ["constructor", "default constructor", "parameterised constructor", "copy constructor", "constructor overloading", "this()", "initialisation"],
                "formulas": [],
                "examples": ["Book() — default constructor", "Book(String t, double p) — parameterised constructor", "this(0) — calls another constructor with argument 0 (must be first statement)"],
                "experiment": "Create a class with three overloaded constructors (no-arg, one-arg, two-arg). Create objects using each: Book b1 = new Book(); Book b2 = new Book(\"Java\"); Book b3 = new Book(\"Java\", 500); Print their values to show each constructor initialises differently. Add 'this()' to demonstrate constructor chaining."
            },
            {
                "topic": "Access Modifiers and Data Hiding",
                "sub_topic": "Controlling Visibility of Class Members",
                "detailed_content": "Access modifiers control where class members (variables and methods) can be accessed. Java has four: (1) private — accessible only within the same class (strongest restriction; used for data hiding). (2) default (no modifier) — accessible within the same package. (3) protected — accessible within the same package and by subclasses (even in different packages). (4) public — accessible from anywhere (weakest restriction). Best practice: make instance variables private and provide public getter/setter methods to access them. This implements encapsulation — the class controls how data is read/modified (e.g., validation in a setter). Example: private int age; public int getAge() { return age; } public void setAge(int a) { if(a>0) age = a; }. This protects data from invalid values and external interference. Access modifiers are fundamental to secure, maintainable OOP design — they enforce the principle of least privilege (expose only what's necessary).",
                "key_concepts": ["access modifier", "private", "public", "protected", "default", "encapsulation", "getter", "setter", "data hiding"],
                "formulas": [],
                "examples": ["private int balance; — only accessible in the class", "public int getBalance() { return balance; } — controlled access", "protected void display() — accessible in package and subclasses"],
                "experiment": "Create a class 'BankAccount' with private 'balance' and public deposit()/withdraw() methods. Try to access balance directly from another class (fails — private). Use deposit()/withdraw() to modify it (works). Add validation in withdraw() (e.g., reject negative amounts) to show data protection."
            }
        ]
    },
    {
        "id": 3,
        "title": "Methods",
        "definitions": {
            "Method": "A block of code that performs a specific task and is defined inside a class. It describes the behaviour of an object. Also called a member function or procedure.",
            "Method signature": "The combination of the method name and the parameter list (types and order). It identifies a method uniquely (used for overloading).",
            "Return type": "The data type of the value a method returns. 'void' means the method returns nothing.",
            "Parameter (Formal parameter)": "A variable listed in the method definition that receives a value when the method is called.",
            "Argument (Actual parameter)": "The actual value passed to a method when it is called.",
            "Return statement": "A statement that sends a value back to the caller and terminates the method. Syntax: return value; (or just 'return;' for void methods).",
            "Method call": "The statement that invokes (executes) a method. Syntax: objectName.methodName(arguments); or methodName(arguments) within the same class.",
            "Void method": "A method that does not return a value (return type is 'void'). It performs an action but returns nothing.",
            "Value-returning method": "A method that returns a value to the caller (return type is a data type like int, double, String).",
            "Method overloading": "Defining multiple methods with the same name but different parameter lists (number, type, or order of parameters) in the same class.",
            "Call by value": "A method parameter passing mechanism where a copy of the argument's value is passed. Changes to the parameter inside the method do not affect the original argument.",
            "Call by reference": "Passing a reference (memory address) of an object to a method. Changes to the object's state inside the method affect the original object. (Java is always call by value, but for objects, the value is the reference.)",
            "Recursion": "A method that calls itself to solve a problem. It must have a base case (termination condition) to avoid infinite recursion.",
            "Base case": "The condition in a recursive method that stops the recursion (prevents infinite loops).",
            "Static method": "A method that belongs to the class rather than an object. It can be called without creating an object: ClassName.methodName(). Cannot access non-static (instance) members directly."
        },
        "key_concepts": {
            "method_definition_syntax": "A method is defined as: [modifier] return_type methodName(parameter_list) { // method body }. Example: public int add(int a, int b) { return a + b; }",
            "method_call_syntax": "A method is called using: methodName(arguments); within the same class, or objectName.methodName(arguments); from another class. Example: int sum = add(3, 5);",
            "void_vs_returning": "Void methods perform an action and return nothing (return type 'void'). Value-returning methods return a value (return type is the data type). Example: void display() { } vs int add(int a, int b) { return a+b; }",
            "parameters_and_arguments": "Parameters are variables in the method definition (formal). Arguments are the actual values passed when calling (actual). Example: int add(int a, int b) — a, b are parameters; add(3, 5) — 3, 5 are arguments.",
            "return_statement": "The 'return' statement sends a value back to the caller and ends the method. For value-returning methods, the returned value must match the return type. For void methods, 'return;' (optional) just exits the method.",
            "call_by_value": "Java always passes arguments by value. For primitives, a copy of the value is passed (changes inside don't affect the original). For objects, a copy of the reference is passed (the method can modify the object's state, but cannot change which object the original reference points to).",
            "method_overloading": "Multiple methods with the same name but different parameter lists (number, type, or order). The compiler selects the correct method based on the arguments. Example: add(int a, int b) and add(int a, int b, int c). Return type alone cannot distinguish overloaded methods.",
            "recursion": "A method that calls itself. Must have a base case to terminate. Example: factorial(n) = n * factorial(n-1), with base case factorial(0) = 1. Each recursive call adds a stack frame; too many calls cause StackOverflowError.",
            "static_methods": "Static methods belong to the class, not an object. Called as ClassName.methodName(). They cannot access non-static (instance) variables/methods directly (no 'this'). Example: Math.max(a, b), System.out.println(). The main() method is static.",
            "scope_of_variables": "Variables declared inside a method (local) are accessible only within that method. Parameters are local variables. Instance variables are accessible in all methods of the class.",
            "modularity": "Methods break a program into smaller, reusable, testable units. This improves readability, maintainability, and code reuse (write once, call many times).",
            "method_signature": "The method name + parameter list (not return type) forms the signature. It uniquely identifies a method for overloading. Overloaded methods must have different signatures."
        },
        "notable_figures": [
            "Grace Hopper (1906–1992) — pioneer of programming; developed the first compiler; promoted modular programming",
            "Edsger Dijkstra (1930–2002) — advocated structured programming and modularity",
            "James Gosling (b. 1955) — designed Java's method and OOP model",
            "Niklaus Wirth (1934–2024) — created Pascal and Modula, influential in structured/modular programming"
        ],
        "important_events": [
            "1950s–60s — Development of subroutines/functions in early programming languages",
            "1968 — Dijkstra published 'Go To Statement Considered Harmful', promoting structured programming",
            "1995 — Java introduced methods with strong typing and OOP integration",
            "1970s — Modula and Pascal popularised modular programming concepts"
        ],
        "worked_examples": [
            {"topic": "Method Definition", "question": "Write a method to add two integers and return the sum.", "answer": "public int add(int a, int b) { return a + b; } Return type is int, parameters are a and b, returns the sum."},
            {"topic": "Method Call", "question": "How do you call the add method and store the result? Write an example.", "answer": "int result = add(3, 5); This calls add with arguments 3 and 5, and stores the returned value (8) in result."},
            {"topic": "Void Method", "question": "Write a void method to display a greeting.", "answer": "public void greet() { System.out.println(\"Hello, Welcome!\"); } It performs an action (prints) and returns nothing (void)."},
            {"topic": "Method Overloading", "question": "Write two overloaded methods named 'area' — one for a circle, one for a rectangle.", "answer": "double area(double r) { return 3.14 * r * r; } // circle double area(double l, double b) { return l * b; } // rectangle — same name, different parameters."},
            {"topic": "Recursion", "question": "Write a recursive method to calculate the factorial of a number.", "answer": "int factorial(int n) { if (n == 0) return 1; // base case return n * factorial(n - 1); } factorial(5) = 5 * 4 * 3 * 2 * 1 = 120."}
        ],
        "exercises": [
            {"question": "What is a method? What are its advantages?", "answer": "A method is a block of code that performs a specific task. Advantages: modularity (breaks code into units), reusability (call many times), readability, easier debugging and testing."},
            {"question": "Write the syntax of a method and explain each part.", "answer": "[modifier] return_type methodName(param1, param2, ...) { // body }. Modifier (public/private), return_type (int/void), methodName (identifier), parameters (inputs), body (code to execute)."},
            {"question": "Differentiate between a void method and a value-returning method.", "answer": "Void method: return type 'void', performs an action, returns nothing. Value-returning method: return type is a data type (int, double, etc.), returns a value using 'return value;'."},
            {"question": "What is the difference between a parameter and an argument?", "answer": "Parameter: variable in the method definition (formal). Argument: actual value passed when calling (actual). Example: int add(int a, int b) — a, b are parameters; add(3, 5) — 3, 5 are arguments."},
            {"question": "What is method overloading? Give an example.", "answer": "Method overloading is defining multiple methods with the same name but different parameter lists. Example: add(int a, int b) and add(int a, int b, int c). The compiler chooses based on arguments."},
            {"question": "What is call by value? Does Java support call by reference?", "answer": "Call by value passes a copy of the argument. Java is always call by value. For objects, the value passed is the reference (so the method can modify the object's state, but not reassign the original reference)."},
            {"question": "What is recursion? What is a base case? Why is it needed?", "answer": "Recursion is a method calling itself. A base case is the condition that stops recursion. It is needed to prevent infinite recursion (which causes StackOverflowError)."},
            {"question": "What is a static method? How is it called? Can it access instance variables?", "answer": "A static method belongs to the class, not an object. Called as ClassName.methodName(). It cannot access non-static (instance) variables directly (no 'this' available)."},
            {"question": "Write a recursive method to calculate the sum of first n natural numbers.", "answer": "int sum(int n) { if (n == 1) return 1; return n + sum(n - 1); } sum(5) = 5 + 4 + 3 + 2 + 1 = 15."},
            {"question": "What happens if a value-returning method does not have a return statement? (Conceptual)", "answer": "The code will not compile — Java requires all paths in a value-returning method to end with a return statement that returns a value of the correct type."}
        ],
        "key_facts": [
            "A method signature is the method name + parameter list (not return type).",
            "Java is always call by value — even for objects, a copy of the reference is passed.",
            "The main() method is static, so it can be called without creating an object.",
            "Recursion must have a base case; otherwise, it causes a StackOverflowError.",
            "Overloaded methods must differ in parameter list (number, type, or order) — not just return type.",
            "Static methods cannot access non-static (instance) members directly.",
            "Local variables must be initialised before use; instance variables get default values.",
            "The 'return' statement terminates the method and (for value-returning methods) sends a value back."
        ],
        "enriched_topics": [
            {
                "topic": "Method Overloading — Compile-Time Polymorphism",
                "sub_topic": "Same Name, Different Parameters",
                "detailed_content": "Method overloading allows multiple methods with the same name but different parameter lists (number, type, or order of parameters) in the same class. The compiler selects the appropriate method at compile time based on the arguments passed — hence 'compile-time polymorphism'. Rules: (1) Parameter list must differ (number, type, or order). (2) Return type alone cannot distinguish methods (overloading by return type is not allowed). (3) Access modifiers and exceptions can differ. Example: print(int i), print(double d), print(String s), print(int a, int b). When print(5) is called, the compiler matches it to print(int i). When print(5.0) is called, it matches print(double d). Overloading improves code readability (same name for related operations) and flexibility. It is used extensively in Java — e.g., System.out.println() is overloaded for int, double, String, boolean, etc. Constructor overloading is a special case (same name as class, different parameters). Overloading is resolved at compile time (static binding), unlike overriding which is resolved at runtime (dynamic binding).",
                "key_concepts": ["method overloading", "compile-time polymorphism", "parameter list", "signature", "static binding", "return type", "constructor overloading"],
                "formulas": [],
                "examples": ["print(int i), print(double d), print(String s) — same name, different params", "System.out.println() is overloaded for many types", "add(2, 3) vs add(2.5, 3.5) — compiler chooses based on argument types"],
                "experiment": "Create a class with overloaded 'calculate' methods: calculate(int a, int b) returns sum, calculate(int a, int b, int c) returns sum of three, calculate(double a, double b) returns product. Call each with different arguments and observe the correct method is executed. Try to overload only by return type — it fails to compile."
            },
            {
                "topic": "Recursion — Thinking Recursively",
                "sub_topic": "Solving Problems by Breaking Them Down",
                "detailed_content": "Recursion is a technique where a method calls itself to solve a problem by breaking it into smaller sub-problems of the same type. Every recursive method needs: (1) A base case — the condition that stops recursion (prevents infinite loops). (2) A recursive case — where the method calls itself with a smaller/simpler input, moving toward the base case. Example: factorial(n) = n × factorial(n-1), with base case factorial(0) = 1. Execution: factorial(3) → 3 × factorial(2) → 3 × 2 × factorial(1) → 3 × 2 × 1 × factorial(0) → 3 × 2 × 1 × 1 = 6. Each call adds a stack frame; when the base case is reached, frames are popped and values returned. Recursion is elegant for problems with self-similar structure: factorial, Fibonacci, factorial, tree traversal, factorial, factorial. Advantages: cleaner, more readable code for recursive problems. Disadvantages: overhead (stack frames), risk of StackOverflowError for deep recursion, may be less efficient than iteration. Some problems (e.g., factorial, Fibonacci) can be solved both ways — recursion is often more intuitive, iteration more efficient. Tail recursion (where the recursive call is the last operation) can be optimised by some compilers, but Java does not optimise tail recursion.",
                "key_concepts": ["recursion", "base case", "recursive case", "stack frame", "StackOverflowError", "tail recursion", "iteration vs recursion"],
                "formulas": ["factorial(n) = n × factorial(n-1); factorial(0) = 1", "Fibonacci(n) = Fibonacci(n-1) + Fibonacci(n-2); F(0)=0, F(1)=1"],
                "examples": ["factorial(5) = 5 × 4 × 3 × 2 × 1 = 120", "Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...", "Tower of Hanoi, tree traversal, and factorial are classic recursive problems"],
                "experiment": "Write recursive methods for factorial and Fibonacci. Add a counter to print the depth of recursion. Call factorial(5) and observe the call stack (5→4→3→2→1→0). Then call with a large number (e.g., 100000) to trigger StackOverflowError, demonstrating the limit of recursion."
            },
            {
                "topic": "Call by Value vs Call by Reference in Java",
                "sub_topic": "How Arguments Are Passed to Methods",
                "detailed_content": "Java uses call by value exclusively — a copy of the argument's value is passed to the method. For primitive types (int, double, boolean, etc.), a copy of the actual value is passed. Changes to the parameter inside the method do NOT affect the original variable. Example: void modify(int x) { x = 100; } — calling modify(a) does not change 'a'. For objects, the 'value' being passed is a copy of the reference (memory address). So the method receives a copy of the reference, which still points to the same object. Changes to the object's state (instance variables) inside the method DO affect the original object (because both references point to the same object). However, reassigning the parameter to a new object does NOT affect the original reference. Example: void modify(Student s) { s.name = \"New\"; } — changes the original object. But s = new Student(); — does not affect the original reference. This is often misunderstood as 'call by reference' for objects, but it is still call by value (the value being passed is the reference). Understanding this prevents bugs: primitives are safe (unchanged), objects can be modified (shared state).",
                "key_concepts": ["call by value", "call by reference", "primitive", "object reference", "shared state", "reassignment", "copy of reference"],
                "formulas": [],
                "examples": ["int a = 5; modify(a); — 'a' remains 5 (primitive, copy passed)", "Student s = new Student(); modify(s); s.name changes (object, shared reference)", "s = new Student(); inside modify() — original 's' in caller is unchanged (reference copy)"],
                "experiment": "Write two methods: modifyPrimitive(int x) { x = 100; } and modifyObject(Student s) { s.name = \"New\"; }. In main: int a = 5; modifyPrimitive(a); print a (still 5). Student s = new Student(\"Old\"); modifyObject(s); print s.name (\"New\"). This demonstrates call by value for primitives vs objects."
            }
        ]
    },
    {
        "id": 4,
        "title": "Constructors",
        "definitions": {
            "Constructor": "A special block of code that is automatically called when an object is created. It initialises the object's state (instance variables). Has the same name as the class and no return type.",
            "Default constructor": "A no-argument constructor automatically provided by Java if no constructor is defined in the class. It initialises instance variables to default values.",
            "Parameterised constructor": "A constructor that takes one or more arguments to initialise the object with specific values at creation time.",
            "Copy constructor": "A constructor that takes an object of the same class as an argument and initialises the new object with the values of the passed object. (Java does not provide a built-in copy constructor; you must write one.)",
            "Constructor overloading": "Defining multiple constructors in a class with different parameter lists (number, type, or order of parameters).",
            "this() keyword": "A keyword used to call another constructor of the same class from within a constructor. It must be the first statement in the constructor.",
            "Object initialisation": "The process of setting initial values to an object's instance variables when it is created (done by the constructor).",
            "Implicit constructor": "The default no-arg constructor that Java provides automatically if no constructor is defined.",
            "Explicit constructor": "A constructor that the programmer defines in the class.",
            "Constructor chaining": "Calling one constructor from another within the same class (using this()) or from a subclass to a superclass (using super()).",
            "Private constructor": "A constructor declared as private; it can only be called within the class. Used to prevent external instantiation (e.g., in singleton pattern or utility classes).",
            "Singleton class": "A class that allows only one instance to be created. Achieved using a private constructor and a static method to return the single instance.",
            "Instance initialisation block": "A block of code (not a method) inside a class that runs every time an object is created, before the constructor body. Used for common initialisation.",
            "No return type": "A constructor does not have a return type (not even void). If a return type is added, it becomes a regular method, not a constructor.",
            "Automatic invocation": "A constructor is called automatically when an object is created using 'new'; it is not called explicitly like a method."
        },
        "key_concepts": {
            "constructor_purpose": "A constructor initialises an object's state when it is created. It sets initial values to instance variables, ensuring the object is in a valid state from the start. Without a constructor, objects would have default (often meaningless) values.",
            "constructor_characteristics": "Two main characteristics: (1) Same name as the class. (2) No return type (not even void). If a return type is added, it becomes a method, not a constructor. It is called automatically when 'new' is used.",
            "default_constructor_provided": "If no constructor is defined, Java provides a default no-arg constructor that initialises instance variables to default values (0, 0.0, null, false). Once any constructor is defined, the default is NOT provided — you must define a no-arg constructor if needed.",
            "parameterised_constructor": "A constructor with parameters allows initialising an object with specific values: Student(int r, String n) { rollNo = r; name = n; }. Created as: Student s = new Student(1, \"Rahul\"); This is more convenient than creating an object and setting values separately.",
            "constructor_overloading": "A class can have multiple constructors with different parameter lists (like method overloading). Example: Book() { price = 0; }, Book(String t) { title = t; price = 0; }, Book(String t, double p) { title = t; price = p; }. The appropriate constructor is called based on the arguments.",
            "this_keyword_in_constructor": "The 'this()' keyword calls another constructor in the same class. It must be the first statement. Example: Student() { this(0, \"Unknown\"); } calls Student(int r, String n). This avoids code duplication (constructor chaining).",
            "copy_constructor": "A copy constructor creates a new object as a copy of an existing one: Student(Student s) { rollNo = s.rollNo; name = s.name; }. Java does not provide one automatically; you write it. Used to create duplicate objects. Note: assignment (s2 = s1) copies the reference, not the object; a copy constructor creates a new independent object.",
            "private_constructor": "A private constructor can only be called within the class. It prevents external code from creating objects. Used in the Singleton pattern (only one instance) and utility classes (e.g., Math, which has only static methods and should not be instantiated).",
            "singleton_pattern": "A design pattern that ensures a class has only one instance and provides a global point of access. Achieved by: (1) private constructor, (2) a private static instance variable, (3) a public static method (getInstance()) that returns the instance (creating it if null). Example: Math, Runtime.",
            "constructor_vs_method": "Constructor: same name as class, no return type, called automatically, initialises object. Method: any name, has a return type (or void), called explicitly, performs an action. A constructor is a special kind of method.",
            "constructor_chaining": "Calling one constructor from another. Within the same class: this() (first statement). From subclass to superclass: super() (first statement). This ensures proper initialisation up the inheritance chain.",
            "automatic_invocation": "A constructor is called automatically when an object is created with 'new'. It is not called like a method (you don't write obj.constructor()). The 'new' keyword triggers the constructor."
        },
        "notable_figures": [
            "James Gosling (b. 1955) — designed Java's constructor and OOP model",
            "Bjarne Stroustrup (b. 1950) — introduced constructors in C++",
            "Gang of Four (Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides) — popularised the Singleton pattern in their 1994 book 'Design Patterns'",
            "Alan Kay (b. 1940) — pioneered object creation and initialisation concepts in Smalltalk"
        ],
        "important_events": [
            "1960s — Simula introduced constructors and object initialisation",
            "1983 — C++ formalised constructors (default, parameterised, copy)",
            "1994 — Gang of Four published 'Design Patterns', including the Singleton pattern",
            "1995 — Java adopted constructors with 'this()' and 'super()' for chaining"
        ],
        "worked_examples": [
            {"topic": "Default Constructor", "question": "What is a default constructor? When is it provided?", "answer": "A default constructor is a no-arg constructor that Java provides automatically if no constructor is defined. It initialises instance variables to default values. Once a constructor is defined, the default is NOT provided."},
            {"topic": "Parameterised Constructor", "question": "Write a parameterised constructor for a Student class and create an object.", "answer": "class Student { int rollNo; String name; Student(int r, String n) { rollNo = r; name = n; } } Student s = new Student(1, \"Rahul\"); — rollNo = 1, name = \"Rahul\"."},
            {"topic": "Constructor Overloading", "question": "Write two overloaded constructors for a Book class.", "answer": "Book() { price = 0; } Book(String t, double p) { title = t; price = p; } Book b1 = new Book(); Book b2 = new Book(\"Java\", 500.0); — different constructors called based on arguments."},
            {"topic": "this() Keyword", "question": "What is the use of 'this()' in a constructor? Write an example.", "answer": "'this()' calls another constructor in the same class (constructor chaining). Must be the first statement. Example: Student() { this(0, \"Unknown\"); } calls Student(int r, String n)."},
            {"topic": "Copy Constructor", "question": "Write a copy constructor for a Student class and use it.", "answer": "Student(Student s) { rollNo = s.rollNo; name = s.name; } Student s1 = new Student(1, \"Rahul\"); Student s2 = new Student(s1); — s2 is a copy of s1 (independent object)."}
        ],
        "exercises": [
            {"question": "What is a constructor? State its two main characteristics.", "answer": "A constructor initialises an object when it is created. Characteristics: (1) Same name as the class, (2) No return type (not even void). It is called automatically using 'new'."},
            {"question": "Differentiate between a default constructor and a parameterised constructor.", "answer": "Default constructor: no arguments, provided by Java if none is defined, initialises to default values. Parameterised constructor: takes arguments, defined by the programmer, initialises with specific values."},
            {"question": "What happens if you define a parameterised constructor? Is the default constructor still provided?", "answer": "No. Once any constructor is defined, Java does NOT provide the default no-arg constructor. If you need a no-arg constructor, you must define it explicitly."},
            {"question": "What is constructor overloading? Give an example.", "answer": "Defining multiple constructors with different parameter lists. Example: Book() { }, Book(String t) { }, Book(String t, double p) { } — called based on the arguments passed."},
            {"question": "What is the 'this()' keyword? Where must it be placed?", "answer": "'this()' calls another constructor in the same class (constructor chaining). It must be the first statement in the constructor. Example: Student() { this(0, \"Unknown\"); }"},
            {"question": "What is a copy constructor? Why is it needed in Java?", "answer": "A copy constructor creates a new object as a copy of an existing one: Student(Student s) { ... }. Java does not provide one automatically, so you write it. Needed to create independent duplicate objects (assignment copies the reference, not the object)."},
            {"question": "What is a private constructor? When is it used?", "answer": "A private constructor can only be called within the class. It prevents external instantiation. Used in the Singleton pattern (one instance) and utility classes (e.g., Math, which has only static methods)."},
            {"question": "Explain the Singleton pattern with an example.", "answer": "Singleton ensures only one instance exists. Implementation: private constructor, private static instance, public static getInstance() method that returns the instance (creating it if null). Example: Runtime.getRuntime() returns the single Runtime object."},
            {"question": "Differentiate between a constructor and a method.", "answer": "Constructor: same name as class, no return type, called automatically, initialises object. Method: any name, has return type (or void), called explicitly, performs an action."},
            {"question": "What is constructor chaining? How is it achieved?", "answer": "Constructor chaining is calling one constructor from another. Within the same class: this() (first statement). From subclass to superclass: super() (first statement). Ensures proper initialisation up the inheritance chain."}
        ],
        "key_facts": [
            "A constructor has the same name as the class and no return type (not even void).",
            "If no constructor is defined, Java provides a default no-arg constructor.",
            "Once a constructor is defined, the default constructor is NOT automatically provided.",
            "The 'this()' keyword calls another constructor in the same class (must be the first statement).",
            "Java does not provide a built-in copy constructor; you must write one.",
            "A private constructor prevents external instantiation (used in Singleton and utility classes).",
            "Constructors are called automatically when an object is created with 'new'.",
            "Constructor overloading allows multiple constructors with different parameter lists."
        ],
        "enriched_topics": [
            {
                "topic": "The Singleton Pattern — One Instance Only",
                "sub_topic": "Controlling Object Creation",
                "detailed_content": "The Singleton pattern ensures a class has only one instance and provides a global point of access to it. This is useful when exactly one object is needed to coordinate actions (e.g., a configuration manager, a database connection pool, a logging system). Implementation in Java: (1) Make the constructor private (prevents external instantiation). (2) Create a private static instance variable (holds the single object). (3) Provide a public static method (getInstance()) that returns the instance, creating it if it doesn't exist. Example: class Singleton { private static Singleton instance; private Singleton() { } public static Singleton getInstance() { if (instance == null) instance = new Singleton(); return instance; } } Usage: Singleton s = Singleton.getInstance(); The first call creates the instance; subsequent calls return the same object. Variants: eager initialisation (create at class load), lazy initialisation (create on first access, as above), and thread-safe double-checked locking (for multithreaded environments). Real-world examples: java.lang.Runtime, java.awt.Desktop. Advantages: controlled access, reduced memory (one instance), global access. Disadvantages: can be overused, makes testing harder (hard to mock), hides dependencies. The Singleton is one of the most famous design patterns (Gang of Four, 1994).",
                "key_concepts": ["Singleton pattern", "private constructor", "static instance", "getInstance()", "lazy initialisation", "eager initialisation", "design pattern"],
                "formulas": [],
                "examples": ["java.lang.Runtime — only one Runtime object per JVM", "Configuration manager — one object holds app settings", "Database connection pool — one manager controls all connections"],
                "experiment": "Implement a Singleton class with a private constructor and getInstance() method. Create two references: Singleton s1 = Singleton.getInstance(); Singleton s2 = Singleton.getInstance(); Print s1 == s2 (true, same object). Try to create a new object with 'new Singleton()' — it fails (private constructor). This proves only one instance exists."
            },
            {
                "topic": "Constructor Chaining — this() and super()",
                "sub_topic": "Coordinating Initialisation Across Classes",
                "detailed_content": "Constructor chaining is the process of calling one constructor from another to ensure proper initialisation. There are two types: (1) Within the same class — using 'this()'. A constructor can call another constructor in the same class to reuse initialisation code. 'this()' must be the first statement. Example: Student() { this(0, \"Unknown\"); } calls Student(int r, String n). (2) From subclass to superclass — using 'super()'. A subclass constructor can call the superclass constructor to initialise inherited fields. 'super()' must be the first statement. Example: class Dog extends Animal { Dog() { super(); // calls Animal() } }. If neither 'this()' nor 'super()' is called explicitly, Java inserts a call to the superclass's no-arg constructor (super()) automatically. If the superclass has no no-arg constructor, you must call super(args) explicitly. Chaining ensures that when a subclass object is created, the superclass is initialised first (top-down). This is critical for inheritance — the subclass depends on the superclass's state. Rules: 'this()' and 'super()' cannot be in the same constructor (both must be first). Constructor chaining creates a chain from the most derived class up to Object (the root class).",
                "key_concepts": ["constructor chaining", "this()", "super()", "subclass", "superclass", "initialisation order", "inheritance"],
                "formulas": [],
                "examples": ["Student() { this(0, \"Unknown\"); } — calls another constructor in the same class", "Dog() { super(); } — calls the Animal() constructor", "If no this()/super() is called, Java inserts super() automatically"],
                "experiment": "Create a superclass 'Animal' with a constructor that prints 'Animal created' and a subclass 'Dog' with a constructor that prints 'Dog created'. Create a Dog object: Dog d = new Dog(); Observe the output: 'Animal created' then 'Dog created' — proving the superclass is initialised first. Add this() and super() calls to demonstrate explicit chaining."
            },
            {
                "topic": "Object Initialisation Order in Java",
                "sub_topic": "Static Blocks, Instance Blocks, and Constructors",
                "detailed_content": "In Java, objects are initialised in a specific order when an object is created. The order is: (1) Static variables and static blocks — executed once when the class is first loaded (in order of appearance). (2) Instance variables and instance initialisation blocks — executed each time an object is created (in order of appearance), before the constructor body. (3) Constructor — executes after instance blocks. For inheritance: static blocks of superclass run first (class loading), then static blocks of subclass; for each object, superclass instance blocks and constructor run first, then subclass instance blocks and constructor. Example: class A { static { print 'A static'; } { print 'A instance'; } A() { print 'A constructor'; } } class B extends A { static { print 'B static'; } { print 'B instance'; } B() { print 'B constructor'; } } Output for 'new B()': 'A static' (once), 'B static' (once), 'A instance', 'A constructor', 'B instance', 'B constructor'. Understanding this order is critical for debugging initialisation issues and for designing classes with complex setup logic. Static initialisation happens once per class; instance initialisation happens per object.",
                "key_concepts": ["static block", "instance block", "constructor", "initialisation order", "class loading", "inheritance order"],
                "formulas": [],
                "examples": ["Static blocks run once at class load; instance blocks run per object", "Superclass initialises before subclass (both static and instance)", "Instance blocks run before constructor body"],
                "experiment": "Create classes A and B (B extends A) with static blocks, instance blocks, and constructors that print messages. Run 'new B()' and observe the output order. Repeat to confirm static blocks run only once. This demonstrates the complete initialisation sequence."
            }
        ]
    },
    {
        "id": 5,
        "title": "Inheritance",
        "definitions": {
            "Inheritance": "The mechanism by which one class (subclass/derived class) acquires the properties (fields and methods) of another class (superclass/base class). Promotes code reusability.",
            "Superclass (base class/parent class)": "The class whose properties and methods are inherited. Also called the parent or base class.",
            "Subclass (derived class/child class)": "The class that inherits from the superclass. Also called the child or derived class.",
            "extends keyword": "The Java keyword used to inherit from a class. Syntax: class Subclass extends Superclass { ... }.",
            "is-a relationship": "The relationship between a subclass and superclass; the subclass 'is a' type of the superclass (e.g., Dog is an Animal).",
            "has-a relationship": "Composition relationship where a class contains an instance of another class as a field (e.g., Car has an Engine).",
            "method overriding": "When a subclass provides a specific implementation of a method already defined in its superclass. The method must have the same name, return type, and parameters.",
            "super keyword": "A reference variable used to refer to the immediate superclass. Used to call superclass constructor (super()) and methods (super.method()).",
            "final class": "A class that cannot be inherited (e.g., String). No subclass can extend a final class.",
            "multilevel inheritance": "Inheritance chain where a class inherits from a subclass (A → B → C).",
            "hierarchical inheritance": "Multiple subclasses inherit from a single superclass (A → B, A → C).",
            "single inheritance": "A subclass inherits from only one superclass (Java supports only single class inheritance).",
            "diamond problem": "The ambiguity that arises in multiple inheritance when two parent classes have a method with the same signature. Java avoids this by not supporting multiple class inheritance.",
            "Object class": "The root of the class hierarchy in Java. Every class inherits from Object. It provides methods like toString(), equals(), hashCode(), clone(), getClass().",
            "runtime polymorphism": "Polymorphism resolved at runtime through method overriding (dynamic method dispatch).",
            "abstraction via inheritance": "Using inheritance to create a general superclass and specific subclasses, hiding implementation details."
        },
        "key_concepts": {
            "inheritance_benefits": "Code reusability (write once, use in many classes), method overriding (specialisation), hierarchical organisation, easier maintenance, and runtime polymorphism.",
            "extends_syntax": "class Child extends Parent { ... }. The Child class automatically has all non-private fields and methods of Parent. Private members are inherited but not directly accessible.",
            "method_overriding_rules": "Same method name, same parameters, same or wider return type (covariant), same or wider access level, cannot override final/static/private methods. Use @Override annotation.",
            "super_usage": "super() calls superclass constructor (must be first statement); super.method() calls superclass method. Used to access hidden members and call parent constructor.",
            "constructor_in_inheritance": "Subclass constructor implicitly calls superclass no-arg constructor (super()) if not specified. If superclass has no no-arg constructor, must call super(args) explicitly. Superclass constructor always runs before subclass constructor.",
            "types_of_inheritance": "Single (A→B), multilevel (A→B→C), hierarchical (A→B, A→C). Java does NOT support multiple inheritance (A→B, A→C, B and C both extend A, D extends B and C) for classes — avoids diamond problem. Interfaces support multiple inheritance of type.",
            "object_class_methods": "toString() — returns string representation; equals(Object) — compares objects; hashCode() — returns hash code; clone() — creates copy; getClass() — returns Class object; finalize() — called before garbage collection (deprecated).",
            "overriding_vs_overloading": "Overriding: same method in parent and child (runtime polymorphism). Overloading: multiple methods with same name, different params in same class (compile-time).",
            "final_keyword": "final class — cannot be extended; final method — cannot be overridden; final variable — constant (value cannot change).",
            "is_a_vs_has_a": "Use inheritance (is-a) when there is a true 'is a type of' relationship (Dog is an Animal). Use composition (has-a) when one class contains another (Car has an Engine). Prefer composition for flexibility."
        },
        "notable_figures": [
            "Alan Kay (b. 1940) — coined the term 'Object-Oriented Programming'; Smalltalk pioneer",
            "Kristen Nygaard & Ole-Johan Dahl (1960s) — developed Simula, the first OOP language with classes and inheritance",
            "James Gosling (b. 1955) — created Java (1995) at Sun Microsystems",
            "Bjarne Stroustrup (b. 1950) — created C++ (1983), which influenced Java's OOP model"
        ],
        "important_events": [
            "1967 — Simula 67 introduced classes, objects, and inheritance",
            "1983 — C++ added OOP features to C",
            "1991 — James Gosling began developing Java (originally 'Oak')",
            "1995 — Java was officially released to the public",
            "2004 — Java 5 introduced generics and annotations"
        ],
        "worked_examples": [
            {"topic": "Basic Inheritance", "question": "Create a class Animal with a method eat() and a class Dog that extends Animal. Override eat() in Dog. Write the code.", "answer": "class Animal { void eat() { System.out.println('Eating...'); } } class Dog extends Animal { void eat() { System.out.println('Dog eating bones...'); } } class Test { public static void main(String[] a) { Dog d = new Dog(); d.eat(); } } Output: 'Dog eating bones...' (overridden method)."},
            {"topic": "super Keyword", "question": "How do you call a superclass method from a subclass? Give an example.", "answer": "Use super.methodName(). Example: class Parent { void show() { System.out.println('Parent'); } } class Child extends Parent { void show() { super.show(); System.out.println('Child'); } } Output of Child.show(): 'Parent' then 'Child'."},
            {"topic": "Constructor Chaining", "question": "What is the output? class A { A() { System.out.println('A'); } } class B extends A { B() { System.out.println('B'); } } class Test { public static void main(String[] a) { B b = new B(); } }", "answer": "Output: 'A' then 'B'. When B is instantiated, the implicit super() call invokes A's constructor first, then B's constructor body runs."},
            {"topic": "Method Overriding", "question": "Can a subclass override a private method of the superclass? Why or why not?", "answer": "No. Private methods are not accessible in the subclass, so they cannot be overridden. If a subclass defines a method with the same name, it is a new method (method hiding), not overriding."},
            {"topic": "Object Class", "question": "What does the toString() method of the Object class do? Why is it often overridden?", "answer": "toString() returns a string representation of the object. The default returns 'classname@hashcode' (e.g., Dog@15db9742). It is overridden to return meaningful information (e.g., 'Dog{name=Spot}'), which is useful for printing and debugging."}
        ],
        "exercises": [
            {"question": "Define inheritance. What are its advantages?", "answer": "Inheritance is the mechanism where a subclass acquires properties of a superclass. Advantages: code reusability, method overriding, hierarchical classification, easier maintenance, runtime polymorphism."},
            {"question": "What is the difference between superclass and subclass?", "answer": "Superclass (parent/base) is the class being inherited from. Subclass (child/derived) is the class that inherits. Subclass has all non-private members of superclass plus its own."},
            {"question": "Write the syntax for inheritance in Java.", "answer": "class Subclass extends Superclass { // subclass members }"},
            {"question": "What is method overriding? State the rules.", "answer": "Method overriding is when a subclass provides a specific implementation of a superclass method. Rules: same name, same parameters, same/wider return type, same/wider access, not final/static/private. Use @Override."},
            {"question": "What is the use of the super keyword? Give two uses.", "answer": "super is used to: (1) call superclass constructor: super(); (2) call superclass method: super.method(). Also to access superclass fields hidden by subclass."},
            {"question": "Why does Java not support multiple inheritance for classes?", "answer": "To avoid the diamond problem — ambiguity when two parent classes have methods with the same signature. Java supports multiple inheritance through interfaces instead."},
            {"question": "What is the Object class? Name three of its methods.", "answer": "Object is the root of Java's class hierarchy; every class inherits from it. Methods: toString(), equals(), hashCode(), clone(), getClass(), finalize()."},
            {"question": "Differentiate between method overloading and method overriding.", "answer": "Overloading: same method name, different parameters, same class (compile-time). Overriding: same method in parent and child class (runtime polymorphism)."},
            {"question": "What is a final class? Can it be inherited?", "answer": "A final class cannot be inherited (no subclass can extend it). Example: String, Integer. Used for security and immutability."},
            {"question": "What is the output? class X { X() { System.out.print('X'); } } class Y extends X { Y() { super(); System.out.print('Y'); } } new Y();", "answer": "Output: 'XY'. Superclass constructor runs first (implicit super() or explicit), then subclass constructor."}
        ],
        "key_facts": [
            "Java supports single class inheritance but multiple interface inheritance.",
            "Every Java class implicitly extends Object if no other superclass is specified.",
            "The superclass constructor always executes before the subclass constructor.",
            "Private members are inherited but not directly accessible in the subclass.",
            "Kristen Nygaard and Ole-Johan Dahl created Simula, the first language with inheritance (1967).",
            "The diamond problem is the main reason Java avoids multiple class inheritance.",
            "Method overriding enables runtime polymorphism (dynamic method dispatch).",
            "The @Override annotation helps the compiler check that a method is correctly overriding a superclass method."
        ],
        "enriched_topics": [
            {
                "topic": "Runtime Polymorphism and Dynamic Method Dispatch",
                "sub_topic": "How Overriding Enables Polymorphism",
                "detailed_content": "Runtime polymorphism (dynamic method dispatch) is the mechanism where a call to an overridden method is resolved at runtime, not compile time. When a superclass reference points to a subclass object, calling an overridden method executes the subclass's version. Example: Animal a = new Dog(); a.eat(); — even though 'a' is of type Animal, the Dog's eat() runs because the actual object is Dog. The JVM determines which method to call based on the object's actual type at runtime. This is the foundation of polymorphism: 'one interface, multiple implementations'. Benefits: flexibility (code works with any subclass), extensibility (add new subclasses without changing existing code), and loose coupling. Rules: the method must be overridden (not overloaded), the object must be of the subclass type, and the reference can be of the superclass type. This is used extensively in frameworks and design patterns (e.g., collections, strategy pattern).",
                "key_concepts": ["runtime polymorphism", "dynamic method dispatch", "superclass reference", "subclass object", "overriding", "extensibility", "loose coupling"],
                "formulas": [],
                "examples": ["Animal a = new Dog(); a.eat() → Dog's eat()", "List l = new ArrayList(); l.add(x) → ArrayList's add()", "Adding a new subclass Cat doesn't require changing code that uses Animal"],
                "experiment": "Create Animal, Dog, Cat classes with overridden eat(). In main: Animal[] animals = {new Dog(), new Cat()}; for each, call eat(). Observe each prints its own version. This demonstrates runtime polymorphism — the same call (eat()) behaves differently based on the actual object."
            },
            {
                "topic": "The Object Class — Root of All Classes",
                "sub_topic": "Universal Methods Available to Every Java Object",
                "detailed_content": "The Object class (java.lang.Object) is the ultimate superclass of all Java classes. Every class extends Object, either directly or indirectly. Key methods: (1) toString() — returns a string representation; default is 'classname@hexHashCode'. Overriding gives readable output. (2) equals(Object obj) — compares two objects for equality; default compares references (==). Overriding (e.g., in String, Integer) compares content. (3) hashCode() — returns an integer hash code; must be consistent with equals (if a.equals(b), then a.hashCode()==b.hashCode()). (4) clone() — creates a field-by-field copy; requires implementing Cloneable interface. (5) getClass() — returns the Class object representing the runtime class. (6) finalize() — called by GC before reclaiming memory (deprecated in Java 9+). (7) wait(), notify(), notifyAll() — for thread synchronization. Understanding Object is essential because generic code (collections, algorithms) works with Object references. Contracts: equals/hashCode must be consistent; toString should be informative; clone should create an independent copy.",
                "key_concepts": ["Object class", "toString", "equals", "hashCode", "clone", "getClass", "contract", "reference equality vs content equality"],
                "formulas": ["if a.equals(b) → a.hashCode() == b.hashCode() (must hold)"],
                "examples": ["String overrides equals() to compare content, not references", "Integer overrides hashCode() to return the int value", "Custom classes should override toString() for debugging"],
                "experiment": "Create a class without overriding equals/hashCode/toString. Create two objects with same field values. Print them (shows classname@hash), check == (false, different references), check equals() (false, default reference comparison). Then override all three and repeat — observe meaningful output and true equality."
            },
            {
                "topic": "Composition vs Inheritance — Design Choice",
                "sub_topic": "When to Use 'Has-A' vs 'Is-A'",
                "detailed_content": "Choosing between inheritance (is-a) and composition (has-a) is a key OOP design decision. Inheritance should be used only when there is a genuine 'is a' relationship (a Dog IS AN Animal). It creates a tight coupling — the subclass depends on the superclass implementation. Composition (has-a) means a class contains an instance of another class as a field (a Car HAS AN Engine). Composition is more flexible: the contained object can be changed at runtime, and it avoids the fragility of deep inheritance hierarchies. 'Favor composition over inheritance' is a common design principle because: (1) composition is more flexible (can change behavior by swapping objects), (2) it avoids the problems of deep inheritance trees, (3) it hides implementation details better, (4) it's easier to test. Example: Instead of making Car extend Engine (wrong — a Car is not an Engine), make Car have an Engine field. Use inheritance for true taxonomies (Shape → Circle, Square); use composition for collaboration (House has Rooms, Door, Window). Modern design prefers shallow hierarchies and composition for most relationships.",
                "key_concepts": ["composition", "inheritance", "is-a", "has-a", "coupling", "flexibility", "design principle"],
                "formulas": [],
                "examples": ["Dog extends Animal (is-a) — correct", "Car has Engine (has-a) — correct; Car extends Engine — wrong", "House has Room, Door, Window (composition)"],
                "experiment": "Design two versions of a 'Vehicle' system: (1) using deep inheritance (Vehicle → MotorVehicle → Car → SportsCar), (2) using composition (Vehicle has Engine, Wheel objects). Compare flexibility: in (2), you can swap engines at runtime; in (1), you must create new subclasses. Discuss which is more maintainable."
            }
        ]
    },
    {
        "id": 6,
        "title": "Polymorphism",
        "definitions": {
            "Polymorphism": "The ability of an object to take many forms. In Java, a single method call can behave differently based on the object. Literally 'poly' (many) + 'morph' (forms).",
            "Compile-time polymorphism (static binding)": "Polymorphism resolved at compile time, achieved through method overloading and operator overloading (not in Java).",
            "Runtime polymorphism (dynamic binding)": "Polymorphism resolved at runtime, achieved through method overriding and inheritance.",
            "Method overloading": "Multiple methods in the same class with the same name but different parameters (type, number, or order).",
            "Method overriding": "A subclass provides a specific implementation of a method defined in its superclass.",
            "Static binding (early binding)": "The method call is bound to the method definition at compile time (for private, static, final, and overloaded methods).",
            "Dynamic binding (late binding)": "The method call is bound at runtime based on the actual object (for overridden instance methods).",
            "Signature": "The combination of method name and parameter list (types, number, order). Return type is NOT part of the signature.",
            "Coercion": "Implicit type conversion (e.g., int to double) that allows method overloading to resolve calls.",
            "Dynamic method dispatch": "The mechanism by which a call to an overridden method is resolved at runtime based on the object's actual type."
        },
        "key_concepts": {
            "polymorphism_types": "Two types: compile-time (overloading) and runtime (overriding). Compile-time is faster (resolved at compile); runtime is more flexible (resolved at runtime).",
            "overloading_rules": "Same method name, different parameter list (number, type, or order). Return type can differ but is not enough alone. Example: add(int, int), add(double, double), add(int, double, int).",
            "overriding_rules": "Same method name, same parameters, same or covariant return type, same or wider access, not final/static/private. Occurs between superclass and subclass.",
            "static_vs_dynamic_binding": "Static binding: private, static, final, and overloaded methods (compile time). Dynamic binding: overridden instance methods (runtime). Dynamic binding enables polymorphism.",
            "overloading_examples": "Math operations: add(int,int), add(int,int,int), add(double,double). Constructor overloading: multiple constructors with different params. Print operations: print(int), print(String), print(double).",
            "overriding_examples": "Shape.draw() → Circle.draw(), Square.draw() (each draws differently). Animal.speak() → Dog.speak() ('Woof'), Cat.speak() ('Meow').",
            "benefits": "Code readability (same name for similar operations), flexibility (one interface, multiple implementations), extensibility (add new methods/classes without breaking existing code), cleaner code.",
            "ambiguity_in_overloading": "If two overloaded methods can accept the same argument (e.g., add(int) and add(long) called with add(5)), Java chooses the most specific match. If ambiguous, compile error.",
            "covariant_return_type": "Since Java 5, an overriding method can return a subtype of the original return type. Example: superclass returns Animal, subclass returns Dog (Dog is-a Animal).",
            "polymorphism_in_collections": "Collections store Object references; you can add any object. Iterating and calling overridden methods gives polymorphic behavior (e.g., List<Shape> with Circle, Square — each draw() behaves differently)."
        },
        "notable_figures": [
            "Kristen Nygaard & Ole-Johan Dahl — developed Simula with polymorphism concepts",
            "Barbara Liskov (b. 1939) — Liskov Substitution Principle (subtypes must be substitutable for base types)",
            "James Gosling — designed Java's polymorphism model",
            "Alan Kay — coined 'polymorphism' in the OOP context"
        ],
        "important_events": [
            "1967 — Simula introduced polymorphism with classes and inheritance",
            "1980s — Smalltalk popularised runtime polymorphism",
            "1995 — Java implemented both compile-time and runtime polymorphism",
            "2004 — Java 5 added covariant return types"
        ],
        "worked_examples": [
            {"topic": "Method Overloading", "question": "Create a class Calculator with overloaded add() methods for 2 int, 3 int, and 2 double. Write the code.", "answer": "class Calculator { int add(int a, int b) { return a+b; } int add(int a, int b, int c) { return a+b+c; } double add(double a, double b) { return a+b; } } In main: Calculator c = new Calculator(); c.add(2,3); c.add(2,3,4); c.add(2.5,3.5); Each calls the appropriate method based on arguments."},
            {"topic": "Method Overriding", "question": "Create Shape (with draw()) and Circle (extends Shape, overrides draw()). Show runtime polymorphism.", "answer": "class Shape { void draw() { System.out.println('Drawing shape'); } } class Circle extends Shape { void draw() { System.out.println('Drawing circle'); } } Shape s = new Circle(); s.draw(); // Output: 'Drawing circle' (runtime polymorphism)."},
            {"topic": "Static vs Dynamic Binding", "question": "What is the output? class A { static void show() { System.out.println('A'); } } class B extends A { static void show() { System.out.println('B'); } } A a = new B(); a.show();", "answer": "Output: 'A'. Static methods are bound at compile time based on the reference type (A), not the object type (B). This is method hiding, not overriding."},
            {"topic": "Covariant Return", "question": "Can an overriding method return a subclass of the original return type? Give an example.", "answer": "Yes (since Java 5). Example: class Animal { Animal get() { return this; } } class Dog extends Animal { Dog get() { return this; } } — Dog.get() returns Dog (subtype of Animal), which is valid."},
            {"topic": "Polymorphism in Collections", "question": "How does polymorphism work with ArrayList<Animal> containing Dog and Cat objects?", "answer": "ArrayList<Animal> list = new ArrayList<>(); list.add(new Dog()); list.add(new Cat()); for (Animal a : list) a.speak(); — each object's speak() is called based on actual type (Dog: 'Woof', Cat: 'Meow'). This is runtime polymorphism."}
        ],
        "exercises": [
            {"question": "What is polymorphism? Name its two types.", "answer": "Polymorphism is the ability of an object to take many forms. Types: compile-time (method overloading) and runtime (method overriding)."},
            {"question": "Define method overloading. What makes methods overloaded?", "answer": "Method overloading is having multiple methods with the same name but different parameter lists (number, type, or order) in the same class."},
            {"question": "Define method overriding. How does it differ from overloading?", "answer": "Overriding is when a subclass redefines a superclass method (same name, params, return type). Overloading is same name, different params in the same class. Overriding is runtime; overloading is compile-time."},
            {"question": "What is the difference between static and dynamic binding?", "answer": "Static binding: method call resolved at compile time (private, static, final, overloaded). Dynamic binding: resolved at runtime (overridden instance methods)."},
            {"question": "Can methods be overloaded based on return type only? Why?", "answer": "No. Return type is not part of the method signature. Overloading requires different parameter lists. Same name + same params + different return type causes a compile error."},
            {"question": "What is dynamic method dispatch? How does it enable polymorphism?", "answer": "Dynamic method dispatch resolves overridden method calls at runtime based on the actual object type. It enables polymorphism: a superclass reference to a subclass object calls the subclass's method."},
            {"question": "What is method hiding? How is it different from overriding?", "answer": "Method hiding is when a subclass defines a static method with the same signature as the superclass. It is resolved at compile time (based on reference type), unlike overriding (runtime, based on object type)."},
            {"question": "Can a private method be overridden? Explain.", "answer": "No. Private methods are not accessible in the subclass, so they cannot be overridden. A same-named method in the subclass is a new method, not an override."},
            {"question": "Write a program to demonstrate method overloading with area() for circle and rectangle.", "answer": "class Shape { double area(double r) { return 3.14*r*r; } double area(double l, double b) { return l*b; } } Shape s = new Shape(); System.out.println(s.area(5)); System.out.println(s.area(4, 6)); Output: 78.5 and 24.0."},
            {"question": "What is a covariant return type? When was it introduced in Java?", "answer": "A covariant return type allows an overriding method to return a subtype of the original return type. Introduced in Java 5 (1.5)."}
        ],
        "key_facts": [
            "Polymorphism means 'many forms' (Greek: poly = many, morph = form).",
            "Method overloading is compile-time polymorphism; method overriding is runtime polymorphism.",
            "The method signature is name + parameter list (not return type).",
            "Static methods are bound at compile time (method hiding); instance methods at runtime (overriding).",
            "Barbara Liskov's Substitution Principle: subclass objects must be substitutable for superclass objects.",
            "Java does not support operator overloading (except + for string concatenation and numeric addition).",
            "Covariant return types were added in Java 5 to allow more specific return types in overrides.",
            "Polymorphism is a core pillar of OOP (along with encapsulation, inheritance, abstraction)."
        ],
        "enriched_topics": [
            {
                "topic": "Compile-Time vs Runtime Polymorphism",
                "sub_topic": "When Binding Happens and Why It Matters",
                "detailed_content": "Compile-time polymorphism (static binding/early binding) resolves method calls at compile time. This happens with method overloading — the compiler picks the method based on the argument types at compile time. It is faster (no runtime lookup) but less flexible. Runtime polymorphism (dynamic binding/late binding) resolves method calls at runtime. This happens with method overriding — the JVM picks the method based on the actual object type at runtime. It is more flexible (code works with any subclass) but slightly slower (runtime lookup via vtable). The JVM uses a virtual method table (vtable) for dynamic binding: each class has a vtable listing its methods; when an overridden method is called, the JVM looks up the actual object's vtable to find the correct method. Understanding the difference helps in designing efficient, flexible code. Use overloading for convenience (same operation, different inputs); use overriding for polymorphism (same interface, different behavior).",
                "key_concepts": ["static binding", "dynamic binding", "compile-time", "runtime", "vtable", "overloading", "overriding"],
                "formulas": [],
                "examples": ["Overloading: add(int), add(double) — compiler picks at compile time", "Overriding: Animal.speak() → Dog.speak() — JVM picks at runtime", "Static methods use static binding; instance methods use dynamic binding"],
                "experiment": "Create overloaded and overridden methods. For overloading, observe the compiler resolves the call (different methods for different args). For overriding, create a superclass reference to a subclass object and call the overridden method — observe the subclass method runs (runtime resolution). Compare performance (overloading slightly faster)."
            },
            {
                "topic": "Method Overloading — Rules and Best Practices",
                "sub_topic": "Designing Clear, Unambiguous Overloaded Methods",
                "key_concepts": ["parameter list", "signature", "ambiguity", "type coercion", "best practices", "readability"],
                "detailed_content": "Method overloading allows multiple methods with the same name but different parameter lists in the same class. Rules: (1) Different number of parameters: add(int), add(int, int). (2) Different types: add(int), add(double). (3) Different order: display(int, String), display(String, int). Return type alone does NOT differentiate methods. Ambiguity: if two methods can accept the same argument (e.g., add(int) and add(long) with add(5)), Java picks the most specific (int). If truly ambiguous (e.g., add(int, double) and add(double, int) with add(5, 5.0) — wait, 5 is int, 5.0 is double, so first matches), compile error only if no clear match. Best practices: (1) Keep overloaded methods logically related (same operation). (2) Avoid confusing overloads (e.g., process(int) and process(long) can be ambiguous). (3) Use meaningful names if the operations differ significantly. (4) Constructors are commonly overloaded for flexible object creation. Overloading improves readability (same name for related operations) but excessive overloading can confuse users.",
                "formulas": [],
                "examples": ["add(int, int) and add(int, int, int) — clear by count", "print(int) and print(String) — clear by type", "Ambiguous: process(int) and process(long) called with process(5) — picks int (most specific)"],
                "experiment": "Create a class with overloaded methods: area(int), area(double), area(int, int), area(int, double). Call each with different arguments and observe which method is selected. Try an ambiguous call (e.g., area(5) when both area(int) and area(long) exist) to see Java's resolution. Discuss best practices for clear overloading."
            },
            {
                "topic": "The Virtual Method Table (vtable) — How Runtime Polymorphism Works",
                "sub_topic": "Under the Hood of Dynamic Method Dispatch",
                "detailed_content": "Runtime polymorphism is implemented using a virtual method table (vtable). Each class with overridden methods has a vtable — an array of pointers to its methods. When a class extends another, it inherits the parent's vtable and replaces entries for overridden methods. At runtime, when an overridden method is called through a superclass reference, the JVM: (1) looks at the actual object's class, (2) finds its vtable, (3) locates the method in the vtable, (4) invokes it. Example: class Animal { void speak() {...} } class Dog extends Animal { void speak() {...} } Animal's vtable: [speak → Animal.speak]. Dog's vtable: [speak → Dog.speak]. When Animal a = new Dog(); a.speak(); the JVM sees the object is Dog, looks up Dog's vtable, and calls Dog.speak(). This is why the subclass method runs even though the reference is Animal. The vtable is built at class load time. Dynamic binding has a small overhead (vtable lookup) but enables powerful polymorphism. Static methods, private methods, and final methods are NOT in the vtable (they use static binding).",
                "key_concepts": ["vtable", "virtual method table", "dynamic dispatch", "runtime resolution", "method pointer", "class loading"],
                "formulas": [],
                "examples": ["Animal vtable: speak → Animal.speak; Dog vtable: speak → Dog.speak", "Animal a = new Dog(); a.speak() → Dog's vtable → Dog.speak()", "Static/private/final methods are not in the vtable"],
                "experiment": "Create Animal, Dog, Cat with overridden speak(). Use Animal[] array with Dog and Cat objects. Call speak() on each. Explain that the JVM uses each object's vtable to find the correct method. Add a static method to Animal and show it is NOT overridden (static binding). This demonstrates vtable-based dynamic dispatch."
            }
        ]
    },
    {
        "id": 7,
        "title": "Data Abstraction and Encapsulation",
        "definitions": {
            "Abstraction": "The process of hiding complex implementation details and showing only the essential features of an object. Users interact with what an object does, not how it does it.",
            "Encapsulation": "The bundling of data (fields) and methods (functions) that operate on the data into a single unit (class), and restricting direct access to some components (data hiding).",
            "Data hiding": "Restricting access to internal data of a class using access modifiers (private). Only accessible through public methods (getters/setters).",
            "Access modifier": "Keywords that control the visibility of classes, methods, and fields: private, default (package), protected, public.",
            "Getter (accessor)": "A public method that returns the value of a private field (e.g., getName()).",
            "Setter (mutator)": "A public method that sets the value of a private field (e.g., setName(String n)).",
            "POJO (Plain Old Java Object)": "A simple Java class with private fields, public getters/setters, and a no-arg constructor. Follows encapsulation.",
            "Interface": "A reference type with abstract methods (and constants). Achieves pure abstraction. A class implements an interface.",
            "Abstract class": "A class that cannot be instantiated and may contain abstract methods (no body). Used for partial abstraction.",
            "abstract keyword": "Used to declare abstract classes and abstract methods (methods without a body).",
            "information hiding": "The principle of hiding internal details to protect data integrity and reduce complexity.",
            "coupling": "The degree of interdependence between classes. Encapsulation reduces coupling (loose coupling is desirable).",
            "cohesion": "The degree to which elements of a class belong together. High cohesion is desirable (a class should do one thing well).",
            "JavaBean": "A reusable, serialisable Java component following conventions: private fields, public getters/setters, no-arg constructor, serialisable."
        },
        "key_concepts": {
            "abstraction_vs_encapsulation": "Abstraction hides complexity (what); encapsulation hides data (how). Abstraction is a design concept; encapsulation is an implementation mechanism. Abstraction is achieved via abstract classes/interfaces; encapsulation via access modifiers.",
            "encapsulation_benefits": "Data protection (fields are private, accessed via methods), flexibility (can change internal implementation without affecting users), maintainability, reusability, and controlled access (validation in setters).",
            "access_modifiers": "private (only within class), default/package (within package), protected (package + subclasses), public (everywhere). Use private for fields, public for methods (getters/setters).",
            "getter_setter_pattern": "Private fields with public getters/setters. Getter: public type getName() { return name; }. Setter: public void setName(type n) { if(valid) name = n; }. Setters allow validation; getters allow read-only access (omit setter).",
            "abstract_class": "Declared with 'abstract'. Can have abstract (no body) and concrete (with body) methods. Cannot be instantiated (new AbstractClass() is illegal). Subclass must implement all abstract methods (or be abstract). Used for partial abstraction and shared code.",
            "interface": "All methods are abstract (implicitly public abstract) and fields are constants (public static final). A class can implement multiple interfaces (multiple inheritance of type). Used for full abstraction and defining contracts. Java 8+ allows default and static methods.",
            "abstract_vs_interface": "Abstract class: single inheritance, can have state (fields), concrete methods, constructors. Interface: multiple inheritance, no state (only constants), abstract methods (pre-Java 8), no constructors. Use abstract class for 'is-a' with shared code; interface for 'can-do' contracts.",
            "encapsulation_example": "class BankAccount { private double balance; public double getBalance() { return balance; } public void deposit(double amount) { if(amount>0) balance += amount; } public void withdraw(double amount) { if(amount>0 && amount<=balance) balance -= amount; } } — balance is protected; deposit/withdraw validate input.",
            "pojo_convention": "POJOs are simple classes with private fields, public getters/setters, and a no-arg constructor. They follow encapsulation and are used throughout Java (e.g., in frameworks like Spring, Hibernate).",
            "loose_coupling": "Encapsulation promotes loose coupling — classes interact through well-defined interfaces (public methods) without knowing internal details. This makes code easier to modify, test, and maintain."
        },
        "notable_figures": [
            "Edsger Dijkstra (1931–2002) — advocated information hiding and structured programming",
            "David Parnas (b. 1938) — introduced 'information hiding' (1972), a foundation of encapsulation",
            "Barbara Liskov (b. 1939) — data abstraction and the Liskov Substitution Principle",
            "James Gosling — designed Java's access modifiers and encapsulation model"
        ],
        "important_events": [
            "1972 — David Parnas published 'On the Criteria to Be Used in Decomposing Systems into Modules' (information hiding)",
            "1970s — Smalltalk popularised encapsulation with classes and objects",
            "1991 — Java introduced access modifiers (private, protected, public) for encapsulation",
            "2004 — Java 5 introduced the 'package-private' (default) access level formalisation",
            "2014 — Java 8 added default and static methods to interfaces"
        ],
        "worked_examples": [
            {"topic": "Encapsulation", "question": "Create an encapsulated class Student with private fields and public getters/setters.", "answer": "class Student { private String name; private int age; public String getName() { return name; } public void setName(String n) { name = n; } public int getAge() { return age; } public void setAge(int a) { if(a>0) age = a; } } — fields are private (protected); accessed via public methods. setAge validates input."},
            {"topic": "Abstract Class", "question": "Create an abstract class Shape with an abstract method draw() and a concrete class Circle that extends it.", "answer": "abstract class Shape { abstract void draw(); } class Circle extends Shape { void draw() { System.out.println('Drawing circle'); } } Shape s = new Circle(); s.draw(); // Output: 'Drawing circle'. Shape cannot be instantiated (abstract)."},
            {"topic": "Interface", "question": "Create an interface Drawable with a method draw() and classes Circle and Square that implement it.", "answer": "interface Drawable { void draw(); } class Circle implements Drawable { public void draw() { System.out.println('Drawing circle'); } } class Square implements Drawable { public void draw() { System.out.println('Drawing square'); } } Drawable d = new Circle(); d.draw(); // 'Drawing circle'."},
            {"topic": "Data Hiding", "question": "Why are fields declared private in a well-encapsulated class? What is the alternative?", "answer": "Private fields prevent direct access/modification from outside, protecting data integrity. Access is controlled via public getters/setters (with validation). Alternative: public fields (bad — no control, breaks encapsulation)."},
            {"topic": "Abstract vs Interface", "question": "When would you use an abstract class vs an interface? Give examples.", "answer": "Use abstract class for 'is-a' with shared code (Animal → Dog, Cat share eat()). Use interface for 'can-do' contracts (Runnable, Comparable). Abstract: single inheritance, can have state. Interface: multiple inheritance, no state (pre-Java 8)."}
        ],
        "exercises": [
            {"question": "Define abstraction and encapsulation. How do they differ?", "answer": "Abstraction hides complexity (shows only essential features). Encapsulation bundles data and methods and restricts access. Abstraction is a design concept; encapsulation is an implementation mechanism."},
            {"question": "What is data hiding? How is it achieved in Java?", "answer": "Data hiding restricts access to internal data. Achieved using the private access modifier; data is accessed through public getters/setters."},
            {"question": "What are the four access modifiers in Java? State their scope.", "answer": "private (within class), default/package (within package), protected (package + subclasses), public (everywhere)."},
            {"question": "What is a getter and setter? Why use them?", "answer": "Getter returns a private field's value; setter sets it. They provide controlled access, validation, and data protection (encapsulation)."},
            {"question": "What is an abstract class? Can it be instantiated?", "answer": "An abstract class is declared with 'abstract' and may have abstract methods. It cannot be instantiated (new AbstractClass() is illegal). Subclasses must implement abstract methods."},
            {"question": "What is an interface? How is it different from an abstract class?", "answer": "An interface has abstract methods (and constants). A class can implement multiple interfaces (multiple inheritance). Abstract class: single inheritance, can have state/concrete methods. Interface: no state (pre-Java 8), multiple inheritance."},
            {"question": "Write a program to create an encapsulated class BankAccount with deposit and withdraw (with validation).", "answer": "class BankAccount { private double balance; public void deposit(double a) { if(a>0) balance+=a; } public void withdraw(double a) { if(a>0 && a<=balance) balance-=a; } public double getBalance() { return balance; } } — balance is private; deposit/withdraw validate."},
            {"question": "What is the benefit of encapsulation? Give two examples.", "answer": "Benefits: data protection, flexibility (change internal code without affecting users), validation, maintainability. Examples: BankAccount (balance protected), Student (age validated in setter)."},
            {"question": "Can an interface have a constructor? Why?", "answer": "No. Interfaces cannot be instantiated, so they don't need constructors. They define contracts (methods), not implementation."},
            {"question": "What is a POJO? What conventions does it follow?", "answer": "POJO (Plain Old Java Object) is a simple class with private fields, public getters/setters, and a no-arg constructor. Follows encapsulation; used in frameworks."}
        ],
        "key_facts": [
            "Abstraction hides complexity; encapsulation hides data. Both are pillars of OOP.",
            "David Parnas introduced 'information hiding' in 1972, foundational to encapsulation.",
            "Private fields + public getters/setters is the standard encapsulation pattern.",
            "An abstract class cannot be instantiated but can have concrete methods.",
            "A class can implement multiple interfaces but extend only one class.",
            "Java 8 added default and static methods to interfaces (reducing the need for abstract classes in some cases).",
            "Encapsulation promotes loose coupling and high cohesion (good design).",
            "POJOs are the building blocks of Java applications (used in Spring, Hibernate, etc.)."
        ],
        "enriched_topics": [
            {
                "topic": "Abstraction vs Encapsulation — Complementary Concepts",
                "sub_topic": "Understanding the Two Pillars of OOP",
                "detailed_content": "Abstraction and encapsulation are complementary OOP concepts that work together. Abstraction is about DESIGN — it focuses on what an object does, hiding the complexity of how. It is achieved by identifying essential features and ignoring non-essential details (e.g., a Car has start(), stop() — you don't need to know the engine internals). Encapsulation is about IMPLEMENTATION — it bundles data and methods into a class and restricts access to internal data (e.g., Car's engine is private; you interact via start()/stop()). Analogy: a TV — abstraction is the remote (buttons for functions); encapsulation is the sealed case (you can't touch the circuits). Abstraction reduces complexity by providing a simple interface; encapsulation protects data and allows internal changes without affecting users. Both improve maintainability, reusability, and flexibility. In practice: use abstract classes/interfaces for abstraction (define what); use private fields + public methods for encapsulation (control how). They are often used together: an abstract class (abstraction) with private fields (encapsulation).",
                "key_concepts": ["abstraction", "encapsulation", "information hiding", "interface", "implementation", "complexity", "data protection"],
                "formulas": [],
                "examples": ["TV remote: abstraction (buttons) + encapsulation (sealed circuits)", "Car: abstract start()/stop() + encapsulated engine (private)", "Abstract class Shape (abstraction) with private fields (encapsulation)"],
                "experiment": "Create a class with public fields (no encapsulation) and one with private fields + getters/setters (encapsulation). Modify the internal representation (e.g., change how area is calculated) — the encapsulated version doesn't break external code; the public-field version does. Create an abstract class and interface to show abstraction. Discuss how they work together."
            },
            {
                "topic": "Access Modifiers and Data Hiding",
                "sub_topic": "Controlling Visibility in Java",
                "detailed_content": "Java has four access levels that control visibility: (1) private — accessible only within the same class. Used for fields to enforce encapsulation. (2) default (package-private, no modifier) — accessible within the same package. Used for package-internal classes. (3) protected — accessible within the package AND by subclasses (even in other packages). Used for fields/methods meant to be inherited. (4) public — accessible from anywhere. Used for the class's public API. Best practice: make fields private, methods public (getters/setters). Use protected for inheritance hooks. Use default for package-internal helpers. Avoid public fields (breaks encapsulation). The access level determines coupling: tighter access (private) = lower coupling = better design. Access modifiers are a key part of encapsulation — they enforce data hiding and controlled access. Remember: constructors can also have access modifiers (private constructor = Singleton pattern).",
                "key_concepts": ["private", "default", "protected", "public", "access level", "visibility", "encapsulation"],
                "formulas": [],
                "examples": ["private int balance; — only accessible in the class", "protected void method() — accessible in package + subclasses", "public class — accessible everywhere"],
                "experiment": "Create classes in the same and different packages. Test access: private (only same class), default (same package), protected (package + subclass), public (anywhere). Try to access a private field from another class (compile error). This demonstrates access control and its role in encapsulation."
            },
            {
                "topic": "Abstract Classes and Interfaces — Choosing the Right Tool",
                "sub_topic": "Designing for Abstraction",
                "detailed_content": "Abstract classes and interfaces both achieve abstraction but serve different purposes. Abstract class: use when classes share a common 'is-a' relationship AND common code/fields. It can have abstract methods (no body) and concrete methods (with body), instance fields, and constructors. A class extends only ONE abstract class (single inheritance). Example: abstract class Animal { String name; abstract void speak(); void eat() { ... } } — Dog and Cat share name and eat(), but speak() differs. Interface: use when classes share a 'can-do' capability but not necessarily a common ancestor. It has abstract methods (implicitly public) and constants (public static final). Since Java 8, interfaces can have default and static methods. A class can implement MULTIPLE interfaces (multiple inheritance of type). Example: interface Flyable { void fly(); } — Bird, Plane, Superman all implement Flyable. Java 8+ default methods: interface can provide a default implementation (reduces need for abstract classes). Decision: use abstract class for 'is-a' with shared state/code; use interface for 'can-do' contracts and multiple inheritance. Modern Java often uses interfaces with default methods for flexibility.",
                "key_concepts": ["abstract class", "interface", "is-a", "can-do", "single inheritance", "multiple inheritance", "default method", "contract"],
                "formulas": [],
                "examples": ["Abstract: Animal → Dog, Cat (share name, eat; differ in speak)", "Interface: Flyable → Bird, Plane, Superman (all can fly)", "Java 8+: interface with default method (no need for abstract class)"],
                "experiment": "Create an abstract class Animal with a concrete eat() and abstract speak(). Create Dog and Cat subclasses. Create an interface Flyable with a default method glide(). Create Bird and Plane implementing Flyable. Compare: abstract class for shared state; interface for capability. Discuss when to use each."
            }
        ]
    },
    {
        "id": 8,
        "title": "Static and Final Keywords",
        "definitions": {
            "static keyword": "A modifier that belongs to the class rather than to any object instance. Static members (variables, methods, blocks) are shared across all objects of the class.",
            "static variable (class variable)": "A variable declared static. Only one copy exists, shared by all objects. Accessed via ClassName.variable.",
            "static method (class method)": "A method declared static. Can be called without creating an object. Cannot access non-static (instance) members directly.",
            "static block": "A block of code that runs once when the class is loaded (before main). Used for static initialisation.",
            "static import": "Imports static members of a class so they can be used without the class name (e.g., import static java.lang.Math.*; then sqrt(4) instead of Math.sqrt(4)).",
            "final variable": "A variable whose value cannot be changed after initialisation (constant). Must be initialised at declaration or in constructor.",
            "final method": "A method that cannot be overridden by subclasses.",
            "final class": "A class that cannot be inherited (no subclass).",
            "blank final variable": "A final variable not initialised at declaration. Must be initialised in the constructor (for instance) or static block (for static).",
            "static context": "The context of a class (not an object). Static methods/blocks are in static context; they cannot access non-static members.",
            "nested class": "A class defined inside another class. Static nested classes don't have access to outer instance members; non-static (inner) classes do.",
            "Singleton pattern": "A design pattern ensuring only one instance of a class exists (private constructor + static getInstance() method).",
            "utility class": "A class with only static methods and constants (e.g., Math, Collections). Cannot be instantiated (private constructor).",
            "class variable vs instance variable": "Class variable (static) — one copy, shared. Instance variable (non-static) — one copy per object."
        },
        "key_concepts": {
            "static_basics": "static members belong to the class, not objects. Only one copy of a static variable exists (shared). Static methods can be called without an object: ClassName.method(). Static context cannot access non-static members (no 'this').",
            "static_variable": "One copy shared by all objects. Example: class Counter { static int count; } — all Counter objects share the same count. Useful for tracking total objects, constants, shared data. Accessed: Counter.count.",
            "static_method": "Can be called without an object. Cannot access instance variables/methods (no 'this'). Can access static members. Example: Math.sqrt(), Arrays.sort(). Main method is static (called by JVM without creating an object).",
            "static_block": "Runs once when the class is loaded (before main). Used to initialise static variables. Example: static { count = 0; }. Multiple static blocks run in order. Cannot access non-static members.",
            "static_vs_instance": "Static: class-level, one copy, shared, no 'this'. Instance: object-level, one per object, has 'this'. Static methods can't call instance methods directly (need an object reference).",
            "final_variable": "Value cannot change after initialisation. Must be initialised at declaration or in constructor (blank final). Used for constants: final double PI = 3.14159;.",
            "final_method": "Cannot be overridden. Used to prevent subclasses from changing critical behavior. Example: Object.getClass() is final.",
            "final_class": "Cannot be extended. Used for security and immutability. Example: String, Integer, Math are final.",
            "blank_final": "Final variable not initialised at declaration. For instance: initialised in every constructor. For static: initialised in static block. Ensures all objects have the value set.",
            "static_context_restriction": "Static methods/blocks are in 'static context' — they don't have access to 'this' or instance members. They can only access static members directly. To access instance members, need an object reference.",
            "utility_class_pattern": "Classes like Math have only static methods/constants. Made non-instantiable with a private constructor: private Math() { throw new UnsupportedOperationException(); }. All members are static.",
            "singleton_pattern": "Ensures one instance: private constructor, private static instance, public static getInstance() { if(instance==null) instance=new Singleton(); return instance; }. Used for configuration, connection pools, logging."
        },
        "notable_figures": [
            "James Gosling — designed Java's static/final model",
            "Joshua Bloch (b. 1961) — authored 'Effective Java', popularised Singleton and utility class patterns",
            "Doug Lea (b. 1952) — concurrent programming, static utilities in java.util.concurrent"
        ],
        "important_events": [
            "1995 — Java introduced static and final keywords",
            "2004 — Java 5 added static import",
            "2014 — Java 8 allowed private static methods in interfaces"
        ],
        "worked_examples": [
            {"topic": "Static Variable", "question": "Create a class Counter with a static variable count that tracks the number of objects created. Write the code.", "answer": "class Counter { static int count; Counter() { count++; } } class Test { public static void main(String[] a) { new Counter(); new Counter(); new Counter(); System.out.println(Counter.count); } } Output: 3 (count is shared, incremented per object)."},
            {"topic": "Static Method", "question": "Why can't a static method access instance variables? Give an example.", "answer": "Static methods belong to the class, not objects. They don't have 'this' or access to instance variables (which belong to objects). Example: class A { int x; static void show() { System.out.println(x); } } — compile error (non-static variable x cannot be referenced from a static context)."},
            {"topic": "Final Variable", "question": "Create a class with a final variable PI and try to change it. What happens?", "answer": "class Circle { final double PI = 3.14159; } Circle c = new Circle(); // c.PI = 3.14; — compile error (PI is final, cannot be reassigned). Final variables are constants."},
            {"topic": "Final Class", "question": "What happens if you try to extend a final class? Give an example.", "answer": "class Math { ... } is final. class MyMath extends Math { ... } — compile error (cannot inherit from final Math). Final classes cannot be subclassed (used for security/immutability)."},
            {"topic": "Static Block", "question": "What is the output? class A { static { System.out.println('Static block'); } public static void main(String[] a) { System.out.println('Main'); } }", "answer": "Output: 'Static block' then 'Main'. The static block runs when the class is loaded (before main). Static blocks initialise static variables."}
        ],
        "exercises": [
            {"question": "What is the use of the static keyword? Give two examples.", "answer": "static belongs to the class, not objects. Used for shared variables (Counter.count), utility methods (Math.sqrt()), and static blocks (initialisation)."},
            {"question": "What is the difference between static and instance variables?", "answer": "Static variable: one copy, shared by all objects, class-level. Instance variable: one copy per object, object-level."},
            {"question": "Why can't a static method access instance variables?", "answer": "Static methods belong to the class (no object). Instance variables belong to objects. Static context has no 'this' or object reference, so it can't access instance members directly."},
            {"question": "What is a static block? When does it run?", "answer": "A static block runs once when the class is loaded (before main). Used to initialise static variables."},
            {"question": "What is a final variable? Can it be changed?", "answer": "A final variable's value cannot be changed after initialisation (constant). Must be initialised at declaration or in constructor (blank final)."},
            {"question": "What is a final method? Why use it?", "answer": "A final method cannot be overridden by subclasses. Used to protect critical behavior from being changed."},
            {"question": "What is a final class? Name two final classes in Java.", "answer": "A final class cannot be inherited. Examples: String, Integer, Math, Double (all wrapper classes)."},
            {"question": "What is a blank final variable? How is it initialised?", "answer": "A final variable not initialised at declaration. Instance: initialised in every constructor. Static: initialised in a static block."},
            {"question": "What is the Singleton pattern? How is it implemented?", "answer": "Ensures only one instance of a class. Private constructor, private static instance, public static getInstance() { if null, create; return instance; }."},
            {"question": "What is a utility class? How is it made non-instantiable?", "answer": "A class with only static methods/constants (e.g., Math). Made non-instantiable with a private constructor (throw exception if called)."}
        ],
        "key_facts": [
            "static members belong to the class; instance members belong to objects.",
            "Only one copy of a static variable exists, shared by all objects.",
            "Static methods cannot access non-static members directly (no 'this').",
            "Static blocks run once at class loading (before main).",
            "Final variables are constants (value cannot change).",
            "Final classes (String, Integer, Math) cannot be subclassed.",
            "The main method must be static (JVM calls it without creating an object).",
            "Static import (Java 5+) allows using static members without the class name."
        ],
        "enriched_topics": [
            {
                "topic": "The Singleton Pattern — One Instance Only",
                "sub_topic": "Controlling Object Creation",
                "detailed_content": "The Singleton pattern ensures a class has only one instance and provides a global point of access. Implementation: (1) Private constructor — prevents external instantiation. (2) Private static instance — the single object (null initially). (3) Public static getInstance() — returns the instance, creating it if null (lazy initialisation). Example: class Singleton { private static Singleton instance; private Singleton() {} public static Singleton getInstance() { if(instance==null) instance = new Singleton(); return instance; } } Usage: Singleton s1 = Singleton.getInstance(); Singleton s2 = Singleton.getInstance(); s1 == s2 (true, same object). Variants: eager initialisation (create at class load), thread-safe (synchronized or double-checked locking), enum singleton (Java 5+, immune to reflection/serialization attacks). Uses: configuration managers, connection pools, logging, thread pools. Caution: singletons can cause tight coupling and testing difficulties. Modern design prefers dependency injection over singletons.",
                "key_concepts": ["singleton", "private constructor", "getInstance", "lazy initialisation", "thread safety", "global access", "design pattern"],
                "formulas": [],
                "examples": ["Singleton s1 = Singleton.getInstance(); Singleton s2 = Singleton.getInstance(); s1 == s2 (true)", "Configuration manager — one instance holds app settings", "Database connection pool — one manager controls all connections"],
                "experiment": "Implement a Singleton class with a private constructor and getInstance() method. Create two references: Singleton s1 = Singleton.getInstance(); Singleton s2 = Singleton.getInstance(); Print s1 == s2 (true, same object). Try to create a new object with 'new Singleton()' — it fails (private constructor). This proves only one instance exists."
            },
            {
                "topic": "Static Context and the 'this' Keyword",
                "sub_topic": "Understanding Class vs Object Scope",
                "detailed_content": "Static context (static methods and blocks) belongs to the class, not any object. Therefore, static context has no 'this' reference (this refers to the current object, which doesn't exist in static context). Rules: (1) Static methods can access only static members (variables, methods) directly. (2) To access instance members from a static method, you need an object reference: obj.instanceVar, obj.instanceMethod(). (3) 'this' cannot be used in static methods (compile error). (4) Static blocks run once at class load; instance blocks run per object. Example: class A { int x; static int y; static void show() { System.out.println(y); // OK (static) System.out.println(x); // ERROR (non-static from static) } void display() { System.out.println(x); // OK (instance) System.out.println(y); // OK (static accessible from instance) } } Key insight: static → class scope; non-static → object scope. Static methods are like 'class functions'; instance methods are 'object functions'. Understanding this distinction prevents common errors ('non-static variable cannot be referenced from a static context').",
                "key_concepts": ["static context", "this", "class scope", "object scope", "instance member", "static member", "access rule"],
                "formulas": [],
                "examples": ["static void show() { System.out.println(x); } — ERROR (x is non-static)", "static void show() { A a = new A(); System.out.println(a.x); } — OK (via object)", "void display() { System.out.println(y); } — OK (static accessible from instance)"],
                "experiment": "Create a class with static and instance variables/methods. Try to access instance members from a static method (compile error). Access static members from an instance method (OK). Access instance members via an object reference from a static method (OK). This demonstrates static vs instance scope and the 'this' restriction."
            },
            {
                "topic": "Final — Immutability and Protection",
                "sub_topic": "Using final for Constants, Protection, and Security",
                "detailed_content": "The final keyword has three uses: (1) final variable — constant (value cannot change after initialisation). Must be initialised at declaration or in constructor (blank final). Example: final double PI = 3.14159; (2) final method — cannot be overridden (protects behavior). Example: Object.getClass() is final. (3) final class — cannot be inherited (security/immutability). Example: String, Integer, Math. Benefits: (1) Constants: final variables are self-documenting (PI is clearly a constant). (2) Protection: final methods prevent subclasses from breaking critical behavior. (3) Security: final classes (String) prevent subclassing attacks. (4) Performance: JVM can optimise final variables (inlining). Blank final: instance blank final must be set in every constructor; static blank final in a static block. Final parameters cannot be reassigned in the method (useful for lambdas/inner classes — must be effectively final). Immutability: classes like String are final + all fields final, making them immutable (thread-safe, secure as map keys). Modern practice: use final for variables you don't change (clarity), final methods/classes when you want to prevent modification.",
                "key_concepts": ["final variable", "final method", "final class", "constant", "immutability", "blank final", "security"],
                "formulas": [],
                "examples": ["final double PI = 3.14159; — constant", "final void show() { ... } — cannot be overridden", "class String { ... } is final — cannot be subclassed", "Blank final: final int x; initialised in constructor"],
                "experiment": "Create a final variable and try to reassign it (compile error). Create a final method in a superclass and override it in a subclass (compile error). Extend a final class (compile error). Create a blank final variable and initialise it in the constructor. This demonstrates all three uses of final."
            }
        ]
    },
    {
        "id": 9,
        "title": "Exception Handling",
        "definitions": {
            "Exception": "A runtime event that disrupts normal program flow. An object representing an error condition, thrown when something goes wrong.",
            "Exception handling": "The mechanism to handle runtime errors gracefully using try, catch, finally, throw, and throws keywords.",
            "try block": "A block of code that may throw an exception. Must be followed by catch and/or finally.",
            "catch block": "A block that handles a specific exception thrown in the try block. Parameters specify the exception type.",
            "finally block": "A block that always executes (whether or not an exception occurs). Used for cleanup (closing resources).",
            "throw keyword": "Used to explicitly throw an exception object.",
            "throws keyword": "Used in method signature to declare that a method may throw specified exceptions.",
            "RuntimeException": "Unchecked exceptions (e.g., ArithmeticException, NullPointerException, ArrayIndexOutOfBoundsException). No need to declare/handle.",
            "Checked exception": "Exceptions checked at compile time (e.g., IOException, SQLException). Must be handled or declared with throws.",
            "Throwable": "The root of the exception hierarchy. Has two main subclasses: Error and Exception.",
            "Error": "Serious problems (e.g., OutOfMemoryError, StackOverflowError) that applications should not try to catch.",
            "Stack trace": "A report of the call stack at the time an exception was thrown, showing the sequence of method calls.",
            "multicatch": "A single catch block that handles multiple exception types (Java 7+): catch (A e | B e).",
            "try-with-resources": "Automatically closes resources (Java 7+). Syntax: try (Resource r = new Resource()) { ... }.",
            "custom exception": "A user-defined exception class extending Exception (checked) or RuntimeException (unchecked).",
            "exception hierarchy": "Throwable → Error, Exception → RuntimeException (unchecked) and other checked exceptions."
        },
        "key_concepts": {
            "try_catch_finally": "try contains risky code; catch handles the exception; finally always runs (cleanup). Structure: try { ... } catch (ExceptionType e) { ... } finally { ... }. finally is optional but recommended for resource cleanup.",
            "exception_hierarchy": "Throwable is the root. Error (serious, unrecoverable — don't catch) and Exception (recoverable). Exception splits into RuntimeException (unchecked: ArithmeticException, NPE, ArrayIndexOutOfBounds) and checked exceptions (IOException, SQLException).",
            "checked_vs_unchecked": "Checked: compiler forces handling (IOException). Unchecked (RuntimeException): compiler doesn't force handling (NPE, ArithmeticException). Checked = external problems (files, network); unchecked = programming errors.",
            "catch_order": "Catch specific exceptions before general ones. Catching Exception first prevents specific catches from executing. Multicatch (Java 7+) handles multiple types in one block.",
            "throw_vs_throws": "throw: explicitly throw an exception object (inside method). throws: declare exceptions in method signature (method may throw them). throw is a statement; throws is part of the method declaration.",
            "finally_purpose": "Finally always executes (even if try returns or exception propagates). Used for cleanup: closing files, DB connections, releasing locks. Exception: if JVM crashes or System.exit(), finally may not run.",
            "custom_exceptions": "Extend Exception (checked) or RuntimeException (unchecked). Example: class InvalidAgeException extends Exception { InvalidAgeException(String m) { super(m); } }. Throw when validating input.",
            "try_with_resources": "Java 7+ automatically closes resources implementing AutoCloseable. try (FileInputStream f = new FileInputStream(...)) { ... } — f closes automatically. Prevents resource leaks.",
            "exception_propagation": "If an exception is not caught, it propagates up the call stack. The JVM searches for a matching catch; if none, the program terminates (with stack trace).",
            "best_practices": "Catch specific exceptions, not generic Exception. Use finally for cleanup (or try-with-resources). Don't ignore exceptions (empty catch). Log exceptions. Use custom exceptions for domain errors. Don't use exceptions for normal flow control."
        },
        "notable_figures": [
            "James Gosling — designed Java's exception handling model",
            "Bill Joy — contributed to Java's design including exception handling",
            "Joshua Bloch — authored 'Effective Java', guidelines on exception handling"
        ],
        "important_events": [
            "1995 — Java introduced try/catch/finally/throw/throws",
            "2004 — Java 5 added generics and enhanced exception handling",
            "2007 — Java 7 added try-with-resources and multicatch"
        ],
        "worked_examples": [
            {"topic": "try-catch", "question": "Write a program that handles ArithmeticException when dividing by zero.", "answer": "try { int a = 10/0; } catch (ArithmeticException e) { System.out.println('Cannot divide by zero'); } Output: 'Cannot divide by zero'. The exception is caught and handled gracefully."},
            {"topic": "finally block", "question": "What is the output? try { System.out.println('try'); } finally { System.out.println('finally'); }", "answer": "Output: 'try' then 'finally'. Finally always executes, even if no exception occurs."},
            {"topic": "throw keyword", "question": "How do you throw a custom exception? Give an example.", "answer": "throw new ExceptionType('message'); Example: if(age<18) throw new InvalidAgeException('Age must be 18+'); Creates and throws the exception object."},
            {"topic": "throws keyword", "question": "What is the difference between throw and throws?", "answer": "throw: throws an exception object (inside method body). throws: declares exceptions in method signature (may throw them). throw is a statement; throws is part of the method declaration."},
            {"topic": "Custom Exception", "question": "Create a custom checked exception and use it.", "answer": "class InvalidAgeException extends Exception { InvalidAgeException(String m) { super(m); } } class Test { static void check(int age) throws InvalidAgeException { if(age<18) throw new InvalidAgeException('Minor'); } }"}
        ],
        "exercises": [
            {"question": "What is an exception? Why is exception handling important?", "answer": "An exception is an event that disrupts normal program flow. Exception handling prevents crashes, allows graceful error recovery, and separates error code from normal code."},
            {"question": "What are the try, catch, and finally blocks? Explain their roles.", "answer": "try: contains risky code. catch: handles specific exceptions. finally: always executes (cleanup). finally runs whether or not an exception occurs."},
            {"question": "Differentiate between checked and unchecked exceptions. Give examples.", "answer": "Checked: compiler forces handling (IOException, SQLException). Unchecked (RuntimeException): not forced (ArithmeticException, NullPointerException, ArrayIndexOutOfBoundsException)."},
            {"question": "What is the difference between throw and throws?", "answer": "throw: explicitly throws an exception object (statement). throws: declares exceptions in method signature (may throw them)."},
            {"question": "What is the purpose of the finally block? When does it not execute?", "answer": "Finally always executes for cleanup (closing resources). It doesn't run if the JVM crashes, System.exit() is called, or the process is killed."},
            {"question": "What is the exception hierarchy in Java? Name the root class.", "answer": "Throwable is the root. Subclasses: Error (serious problems) and Exception (recoverable). Exception splits into RuntimeException (unchecked) and checked exceptions."},
            {"question": "What is a custom exception? When would you create one?", "answer": "A user-defined exception extending Exception (checked) or RuntimeException (unchecked). Created for domain-specific errors (e.g., InvalidAgeException, InsufficientFundsException)."},
            {"question": "What is try-with-resources? What problem does it solve?", "answer": "Java 7+ feature that automatically closes resources (AutoCloseable). Prevents resource leaks (unclosed files/connections). Syntax: try (Resource r = ...) { ... }."},
            {"question": "Can we have a try block without a catch block? Explain.", "answer": "Yes, try can be followed by only finally (no catch). The finally still runs. But if an exception occurs and isn't caught, it propagates after finally executes."},
            {"question": "What is multicatch? Give an example.", "answer": "Java 7+ feature to handle multiple exception types in one catch block: catch (ArithmeticException | ArrayIndexOutOfBoundsException e) { ... }. Reduces code duplication."}
        ],
        "key_facts": [
            "Throwable is the root of the exception hierarchy.",
            "Error represents serious problems (OutOfMemoryError); don't catch Errors.",
            "RuntimeException is unchecked; checked exceptions must be handled or declared.",
            "Finally always executes (except on System.exit() or JVM crash).",
            "Java 7 added try-with-resources and multicatch.",
            "Custom exceptions extend Exception (checked) or RuntimeException (unchecked).",
            "The stack trace shows the call sequence when an exception is thrown.",
            "Good practice: catch specific exceptions, not generic Exception."
        ],
        "enriched_topics": [
            {
                "topic": "Checked vs Unchecked Exceptions — Design Decision",
                "sub_topic": "When to Force Handling",
                "detailed_content": "Java distinguishes checked (compile-time) and unchecked (runtime) exceptions. Checked exceptions (IOException, SQLException) represent recoverable conditions outside the program's control (file not found, network failure). The compiler forces handling (try-catch or throws), ensuring developers address them. Unchecked exceptions (RuntimeException: NPE, ArithmeticException, ArrayIndexOutOfBounds) represent programming errors (bugs) that should be fixed, not caught. The compiler doesn't force handling. Design rule: use checked exceptions for conditions the caller can reasonably recover from; use unchecked for programming errors. Overusing checked exceptions leads to excessive try-catch blocks and cluttered code. Joshua Bloch's guideline: use unchecked exceptions for programming errors; checked for recoverable conditions. Modern Java (8+) leans toward unchecked exceptions (e.g., Optional instead of null, Streams). The choice affects API design and caller responsibility.",
                "key_concepts": ["checked exception", "unchecked exception", "RuntimeException", "recoverable", "programming error", "API design", "compiler enforcement"],
                "formulas": [],
                "examples": ["IOException (checked) — file may not exist, caller can handle", "NullPointerException (unchecked) — bug, should fix the code", "SQLException (checked) — database may be down, caller can retry"],
                "experiment": "Create a method that reads a file (throws IOException — checked, must handle/declare). Create a method that divides numbers (throws ArithmeticException — unchecked, no declaration needed). Observe the compiler forces handling for checked but not unchecked. Discuss which approach is better for different scenarios."
            },
            {
                "topic": "try-with-Resources — Automatic Resource Management",
                "sub_topic": "Preventing Resource Leaks",
                "detailed_content": "Before Java 7, resources (files, connections) had to be closed in a finally block, which was error-prone and verbose. try-with-resources (Java 7+) automatically closes resources that implement AutoCloseable. Syntax: try (ResourceType r = new ResourceType()) { // use r } — r is closed automatically at the end (even if an exception occurs). Multiple resources: try (FileInputStream f = ...; FileOutputStream o = ...) { ... }. The resource's close() is called in reverse order of declaration. Suppressed exceptions: if both the try block and close() throw exceptions, the close() exception is 'suppressed' (accessible via e.getSuppressed()). Benefits: concise, prevents leaks, handles exceptions during close. Works with files (FileInputStream, BufferedReader), JDBC (Connection, Statement), streams. Modern best practice: always use try-with-resources for I/O and DB operations. The AutoCloseable interface has a single method: void close() throws Exception.",
                "key_concepts": ["try-with-resources", "AutoCloseable", "automatic close", "resource leak", "suppressed exception", "finally alternative"],
                "formulas": [],
                "examples": ["try (BufferedReader br = new BufferedReader(...)) { br.readLine(); } — auto-closes", "Multiple: try (Connection c = ...; Statement s = ...) { ... }", "Suppressed exception: close() exception added to e.getSuppressed()"],
                "experiment": "Create a program that reads a file with try-with-resources vs traditional try-finally. Compare code length and correctness. Intentionally throw an exception in the try block and observe the resource closes automatically. Demonstrate suppressed exceptions by throwing in both try and close()."
            },
            {
                "topic": "Exception Propagation and the Call Stack",
                "sub_topic": "How Uncaught Exceptions Travel",
                "detailed_content": "When an exception is thrown and not caught in the current method, it propagates up the call stack to the caller method. The JVM searches for a matching catch block; if found, it handles it; if not, it continues up. If no method handles it, the JVM prints the stack trace and terminates the program. Example: methodA() calls methodB() which calls methodC(); if methodC() throws an exception and only methodA() catches it, the exception propagates C → B → A. The stack trace shows the sequence: methodC line X, methodB line Y, methodA line Z. Understanding propagation helps debug: the stack trace points to where the error originated. Best practice: catch exceptions at the appropriate level (don't catch too early or too late). Uncaught exceptions in threads call the thread's uncaught exception handler. The root cause (most specific exception) is accessible via e.getCause(). Propagation is automatic for unchecked exceptions; checked exceptions must be declared (throws) to propagate.",
                "key_concepts": ["propagation", "call stack", "uncaught exception", "stack trace", "root cause", "exception handler", "termination"],
                "formulas": [],
                "examples": ["methodC throws → propagates to methodB → methodA catches", "Stack trace: Exception in thread 'main' at methodC(File.java:10)...", "e.getCause() returns the underlying exception"],
                "experiment": "Create methods A, B, C where C throws an exception and A catches it. Call A from main. Observe the exception propagates C→B→A. Add a stack trace print (e.printStackTrace()). Modify to catch in B instead. Discuss how propagation helps locate errors."
            }
        ]
    },
    {
        "id": 10,
        "title": "File I/O Handling",
        "definitions": {
            "File": "A named location on disk that stores data (text, binary). Represented by the java.io.File class.",
            "File I/O": "Reading from and writing to files using Java's I/O classes.",
            "Stream": "A sequence of data (bytes or characters) flowing from a source to a destination. Input stream (read), output stream (write).",
            "Byte stream": "Handles raw bytes (8-bit). Classes: InputStream, OutputStream. For binary data (images, audio).",
            "Character stream": "Handles characters (16-bit Unicode). Classes: Reader, Writer. For text data.",
            "InputStream": "Abstract class for reading byte data. Subclasses: FileInputStream, BufferedInputStream.",
            "OutputStream": "Abstract class for writing byte data. Subclasses: FileOutputStream, BufferedOutputStream.",
            "Reader": "Abstract class for reading character data. Subclasses: FileReader, BufferedReader.",
            "Writer": "Abstract class for writing character data. Subclasses: FileWriter, BufferedWriter.",
            "FileReader": "Reads characters from a file (convenience class for byte stream + encoding).",
            "FileWriter": "Writes characters to a file.",
            "BufferedReader": "Reads text efficiently with a buffer. Has readLine() to read a line of text.",
            "BufferedWriter": "Writes text efficiently with a buffer. Has newLine() to write a line separator.",
            "FileInputStream": "Reads bytes from a file.",
            "FileOutputStream": "Writes bytes to a file.",
            "Serialization": "Converting an object to a byte stream (to save to file or transmit). Requires implements Serializable.",
            "Deserialization": "Reconstructing an object from a byte stream.",
            "Serializable": "A marker interface (no methods) that indicates a class can be serialised.",
            "Path": "Java NIO (7+) representation of a file path (java.nio.file.Path).",
            "Files class": "Java NIO utility class (java.nio.file.Files) with static methods for file operations."
        },
        "key_concepts": {
            "stream_types": "Two types: byte streams (InputStream/OutputStream) for binary data; character streams (Reader/Writer) for text. Byte = 8-bit raw; char = 16-bit Unicode. Use character streams for text files.",
            "reading_text": "FileReader + BufferedReader: BufferedReader br = new BufferedReader(new FileReader('file.txt')); String line = br.readLine(); // reads one line. Loop until readLine() returns null.",
            "writing_text": "FileWriter + BufferedWriter: BufferedWriter bw = new BufferedWriter(new FileWriter('file.txt')); bw.write('text'); bw.newLine(); bw.close().",
            "reading_bytes": "FileInputStream: FileInputStream fis = new FileInputStream('file.bin'); int b = fis.read(); // reads one byte. Loop until read() returns -1.",
            "writing_bytes": "FileOutputStream: FileOutputStream fos = new FileOutputStream('file.bin'); fos.write(byteArray); fos.close().",
            "buffering": "Buffered streams (BufferedReader, BufferedWriter, BufferedInputStream, BufferedOutputStream) use an internal buffer for efficiency (fewer disk accesses). Always wrap file streams in buffered streams for performance.",
            "closing_resources": "Always close streams after use (br.close(), bw.close()). Use try-with-resources (Java 7+) to auto-close: try (BufferedReader br = ...) { ... }. Prevents resource leaks.",
            "file_operations": "File class methods: exists(), createNewFile(), delete(), renameTo(), isFile(), isDirectory(), length(), list(). File object represents a file/directory path.",
            "exception_handling": "File I/O throws IOException (checked). Must handle with try-catch or declare with throws. Common: FileNotFoundException (file not found), IOException (read/write error).",
            "java_nio": "Java 7+ NIO (New I/O) provides java.nio.file.Files and Paths for simpler file operations: Files.readAllLines(Paths.get('file.txt')), Files.write(Paths.get('file.txt'), lines), Files.copy(), Files.move(), Files.delete(). More concise than old I/O."
        },
        "notable_figures": [
            "James Gosling — designed Java's I/O model",
            "Joshua Bloch — contributed to java.io and java.nio.file design",
            "Brian Goetz — led Java NIO.2 (java.nio.file) design in Java 7"
        ],
        "important_events": [
            "1995 — Java introduced java.io (File, InputStream, OutputStream, Reader, Writer)",
            "2004 — Java 5 added generics to I/O collections",
            "2007 — Java 7 added java.nio.file (Files, Paths) and try-with-resources"
        ],
        "worked_examples": [
            {"topic": "Reading a Text File", "question": "Write a program to read a text file line by line.", "answer": "try (BufferedReader br = new BufferedReader(new FileReader('input.txt'))) { String line; while((line = br.readLine()) != null) { System.out.println(line); } } catch (IOException e) { e.printStackTrace(); } Reads each line until EOF (null)."},
            {"topic": "Writing a Text File", "question": "Write a program to write text to a file.", "answer": "try (BufferedWriter bw = new BufferedWriter(new FileWriter('output.txt'))) { bw.write('Hello, File!'); bw.newLine(); bw.write('Second line'); } catch (IOException e) { e.printStackTrace(); } Writes text with line separators."},
            {"topic": "File Class", "question": "How do you check if a file exists and get its size? Use the File class.", "answer": "File f = new File('data.txt'); if(f.exists()) { System.out.println('Size: ' + f.length() + ' bytes'); } else { System.out.println('File not found'); }"},
            {"topic": "Byte Stream", "question": "Write a program to copy a binary file (e.g., image).", "answer": "try (FileInputStream fis = new FileInputStream('src.jpg'); FileOutputStream fos = new FileOutputStream('dest.jpg')) { int b; while((b = fis.read()) != -1) { fos.write(b); } } catch (IOException e) { e.printStackTrace(); } Copies byte by byte."},
            {"topic": "Java NIO Files", "question": "How do you read all lines of a file using Java NIO?", "answer": "List<String> lines = Files.readAllLines(Paths.get('file.txt')); for (String line : lines) System.out.println(line); One-line read. Also: Files.write(Paths.get('file.txt'), lines) to write."}
        ],
        "exercises": [
            {"question": "What is a stream? Differentiate between byte and character streams.", "answer": "A stream is a sequence of data. Byte stream (InputStream/OutputStream) handles raw 8-bit bytes (binary). Character stream (Reader/Writer) handles 16-bit Unicode characters (text)."},
            {"question": "How do you read a text file line by line in Java? Write the code.", "answer": "try (BufferedReader br = new BufferedReader(new FileReader('file.txt'))) { String line; while((line = br.readLine()) != null) { System.out.println(line); } } catch (IOException e) { e.printStackTrace(); }"},
            {"question": "How do you write text to a file? Write the code.", "answer": "try (BufferedWriter bw = new BufferedWriter(new FileWriter('file.txt'))) { bw.write('text'); bw.newLine(); } catch (IOException e) { e.printStackTrace(); }"},
            {"question": "What is the purpose of BufferedReader and BufferedWriter?", "answer": "They add buffering for efficient I/O (fewer disk accesses). BufferedReader has readLine(); BufferedWriter has newLine(). Always wrap file streams in buffered streams for performance."},
            {"question": "Why should you close streams? How does try-with-resources help?", "answer": "Closing releases system resources (file handles). Try-with-resources (Java 7+) auto-closes streams at the end of the block, preventing leaks even if an exception occurs."},
            {"question": "What exception is thrown by file I/O operations? How do you handle it?", "answer": "IOException (checked). Handle with try-catch or declare with throws in the method signature."},
            {"question": "What is the File class? Name four of its methods.", "answer": "File represents a file/directory path. Methods: exists(), createNewFile(), delete(), length(), isFile(), isDirectory(), renameTo(), list()."},
            {"question": "What is serialization? What interface must a class implement?", "answer": "Serialization converts an object to a byte stream (to save/transmit). The class must implement the Serializable interface (a marker interface)."},
            {"question": "How do you read all lines of a file using Java NIO? Write the code.", "answer": "List<String> lines = Files.readAllLines(Paths.get('file.txt')); Iterate over lines. Also: Files.write(Paths.get('file.txt'), lines) to write all lines."},
            {"question": "What is the difference between FileReader and FileInputStream?", "answer": "FileReader reads characters (16-bit Unicode, for text). FileInputStream reads bytes (8-bit, for binary). Use FileReader for text files, FileInputStream for binary files."}
        ],
        "key_facts": [
            "Java has two stream types: byte (InputStream/OutputStream) and character (Reader/Writer).",
            "BufferedReader.readLine() reads a line of text; returns null at EOF.",
            "BufferedWriter.newLine() writes the platform-specific line separator.",
            "Always close streams (or use try-with-resources) to prevent resource leaks.",
            "File I/O throws IOException (checked exception).",
            "Java 7 added java.nio.file (Files, Paths) for simpler file operations.",
            "Serialization requires the class to implement Serializable (marker interface).",
            "FileReader/FileWriter are convenience classes for character-based file I/O."
        ],
        "enriched_topics": [
            {
                "topic": "Byte Streams vs Character Streams — Choosing the Right One",
                "sub_topic": "Binary vs Text I/O",
                "detailed_content": "Java I/O has two parallel hierarchies: byte streams (InputStream/OutputStream) and character streams (Reader/Writer). Byte streams handle raw 8-bit bytes — use for binary data (images, audio, video, serialized objects, executable files). Key classes: FileInputStream, FileOutputStream, BufferedInputStream, BufferedOutputStream. Character streams handle 16-bit Unicode characters — use for text files (source code, documents, CSV, JSON). Key classes: FileReader, FileWriter, BufferedReader, BufferedWriter, InputStreamReader, OutputStreamWriter. The choice matters: reading a text file with a byte stream gives bytes (need to decode); reading a binary file with a character stream corrupts data (encoding issues). Conversion: InputStreamReader/OutputStreamWriter bridge byte and character streams (add encoding). Example: new BufferedReader(new InputStreamReader(new FileInputStream('file.txt'), 'UTF-8')). Best practice: character streams for text, byte streams for binary. NIO (Files.readAllBytes, Files.readAllLines) simplifies both.",
                "key_concepts": ["byte stream", "character stream", "binary", "text", "encoding", "InputStreamReader", "UTF-8"],
                "formulas": [],
                "examples": ["Binary: FileInputStream for images/audio", "Text: FileReader/BufferedReader for .txt/.csv/.json", "Bridge: new InputStreamReader(fis, 'UTF-8') for encoded text"],
                "experiment": "Read a text file with FileReader (correct) and with FileInputStream (bytes, need decoding). Read an image with FileInputStream (correct) and with FileReader (corrupted). Compare outputs. Demonstrate InputStreamReader for encoding. Discuss when to use each stream type."
            },
            {
                "topic": "Buffered I/O — Performance Optimization",
                "sub_topic": "Why Buffering Matters",
                "detailed_content": "Buffered streams (BufferedReader, BufferedWriter, BufferedInputStream, BufferedOutputStream) dramatically improve I/O performance by reducing the number of disk accesses. Without buffering, each read() or write() call interacts with the disk (slow). With buffering, data is read/written in chunks (default 8KB buffer) to memory, and disk accesses happen in bulk. Example: reading a file char by char without buffer = N disk accesses; with BufferedReader = N/8192 accesses. Always wrap file streams in buffered streams: new BufferedReader(new FileReader('file.txt')) instead of new FileReader('file.txt'). Benefits: faster I/O, fewer system calls, better throughput. BufferedWriter.newLine() writes the platform line separator. BufferedReader.readLine() reads a full line (convenient for text). For very large files, consider streaming (process line by line) rather than loading all into memory. NIO's Files class also uses internal buffering. Rule of thumb: always buffer file I/O unless there's a specific reason not to.",
                "key_concepts": ["buffering", "performance", "disk access", "chunk", "throughput", "BufferedReader", "BufferedWriter"],
                "formulas": [],
                "examples": ["new BufferedReader(new FileReader(f)) — buffered (fast)", "new FileReader(f) — unbuffered (slow for many reads)", "Default buffer size: 8192 chars/bytes"],
                "experiment": "Read a large file (100MB) with and without buffering. Time both. Observe the buffered version is significantly faster (fewer disk accesses). Demonstrate readLine() convenience. Discuss buffer size trade-offs (larger = fewer accesses but more memory)."
            },
            {
                "topic": "Java NIO.2 — Modern File Operations",
                "sub_topic": "Simpler, More Powerful File Handling",
                "detailed_content": "Java 7 introduced NIO.2 (java.nio.file) with Files, Paths, and Path classes for simpler, more powerful file operations. Key methods: Files.readAllLines(Paths.get('file.txt')) — read all lines to a List; Files.write(Paths.get('file.txt'), lines) — write a List of lines; Files.readAllBytes(Paths.get('file')) — read all bytes; Files.copy(src, dest, StandardCopyOption.REPLACE_EXISTING) — copy; Files.move(src, dest) — move/rename; Files.delete(Paths.get('file')) — delete; Files.exists(Paths.get('file')) — check; Files.createDirectories(Paths.get('dir/subdir')) — create nested dirs; Files.lines(Paths.get('file')) — stream lines (memory-efficient for large files). Benefits: concise (one-liners), handles exceptions better, supports symbolic links, file attributes, and watch services. Path is platform-independent (handles / and \\). Files.lines() returns a Stream (Java 8+) for functional processing. NIO.2 is the modern preferred approach for most file operations, replacing verbose old I/O code.",
                "key_concepts": ["NIO.2", "Files", "Paths", "Path", "readAllLines", "write", "copy", "move", "stream"],
                "formulas": [],
                "examples": ["Files.readAllLines(Paths.get('file.txt')) — one-line read", "Files.copy(src, dest, REPLACE_EXISTING) — copy file", "Files.lines(Paths.get('big.txt')).forEach(System.out::println) — stream processing"],
                "experiment": "Use Files class to: create a file, write lines, read lines, copy, move, and delete. Compare the concise NIO code with verbose old I/O (BufferedReader/BufferedWriter). Demonstrate Files.lines() for large files (memory-efficient). Discuss advantages of NIO.2."
            }
        ]
    },
    {
        "id": 11,
        "title": "Arrays (1D and 2D)",
        "definitions": {
            "Array": "A fixed-size collection of elements of the same type, stored in contiguous memory locations. Accessed by index (0-based).",
            "1D array": "A linear array with one dimension (a list of elements). Example: int[] arr = new int[5];",
            "2D array": "An array of arrays (matrix/table) with rows and columns. Example: int[][] mat = new int[3][4];",
            "Index": "The position of an element in an array (0-based). First element is at index 0; last at length-1.",
            "Array length": "The number of elements in an array. Property: arr.length (1D); arr.length for rows, arr[0].length for columns (2D).",
            "ArrayIndexOutOfBoundsException": "Thrown when accessing an invalid index (negative or >= length). A RuntimeException.",
            "Row": "A horizontal collection in a 2D array. mat[i] is the i-th row.",
            "Column": "A vertical collection in a 2D array. mat[i][j] is element at row i, column j.",
            "Jagged array": "A 2D array where rows have different lengths. Example: int[][] jag = { {1,2}, {3,4,5} }.",
            "Array initialization": "Creating and assigning values to an array. Static: int[] a = {1,2,3}; Dynamic: int[] a = new int[5];",
            "Enhanced for loop": "for-each loop to iterate over arrays: for (int x : arr) { ... }. Simpler than indexed for.",
            "Arrays class": "java.util.Arrays utility class with static methods: sort(), binarySearch(), fill(), toString(), equals().",
            "Sorting": "Arranging array elements in order (ascending/descending). Arrays.sort() uses dual-pivot quicksort.",
            "Searching": "Finding an element in an array. Linear search (check each) or binary search (divide and conquer, requires sorted array).",
            "Contiguous memory": "Array elements are stored in adjacent memory locations, enabling index-based access (arr[i] = base + i*size).",
            "Fixed size": "Array size is fixed at creation; cannot grow or shrink (unlike ArrayList)."
        },
        "key_concepts": {
            "array_declaration": "Type[] name = new Type[size]; Example: int[] arr = new int[5]; Creates an array of 5 ints (default 0). Static init: int[] arr = {1,2,3,4,5};",
            "array_indexing": "0-based indexing. arr[0] is first, arr[length-1] is last. Accessing arr[-1] or arr[length] throws ArrayIndexOutOfBoundsException.",
            "array_length": "arr.length gives the number of elements (final field, not a method). For 2D: arr.length = rows; arr[0].length = columns (if rectangular).",
            "1d_operations": "Traverse: for(int i=0; i<arr.length; i++) { ... }. Enhanced: for(int x : arr) { ... }. Sum, max, min, search, sort all done by iterating.",
            "2d_declaration": "Type[][] name = new Type[rows][cols]; Example: int[][] mat = new int[3][4]; 3 rows, 4 columns. Static: int[][] mat = { {1,2}, {3,4} }.",
            "2d_traversal": "Nested loops: for(int i=0; i<mat.length; i++) for(int j=0; j<mat[i].length; j++) { ... }. i = row, j = column. Access: mat[i][j].",
            "array_initialization": "Static (compile-time): int[] a = {1,2,3}; Dynamic (runtime): int[] a = new int[5] (all 0). 2D: int[][] m = new int[3][4] (all 0) or { {1,2}, {3,4,5} } (jagged).",
            "arrays_utility": "java.util.Arrays: sort(arr) — ascending; binarySearch(arr, key) — find index (sorted array); fill(arr, val) — set all; toString(arr) — print; equals(a1, a2) — compare; copyOf(arr, len) — copy/resize.",
            "linear_search": "Check each element sequentially. O(n) time. Works on unsorted arrays. Returns index or -1 if not found. Example: for(int i=0; i<arr.length; i++) if(arr[i]==key) return i; return -1;",
            "sorting_arrays": "Arrays.sort(arr) sorts in ascending order (dual-pivot quicksort, O(n log n)). For descending: sort then reverse, or use Integer[] with Collections.reverseOrder(). Custom sort with Comparator.",
            "jagged_arrays": "2D arrays where rows have different lengths. int[][] jag = { {1,2,3}, {4,5}, {6} }; jag[0].length=3, jag[1].length=2. Useful for irregular data (e.g., adjacency lists).",
            "array_limitations": "Fixed size (can't grow/shrink), homogeneous (same type), no bounds checking at creation (only at access). Use ArrayList for dynamic size."
        },
        "notable_figures": [
            "John Backus (1924–2007) — led FORTRAN team, introduced array concepts in programming",
            "James Gosling — designed Java's array model",
            "Joshua Bloch — implemented java.util.Arrays utility methods"
        ],
        "important_events": [
            "1957 — FORTRAN introduced arrays in programming",
            "1995 — Java introduced arrays with bounds checking (ArrayIndexOutOfBoundsException)",
            "2004 — Java 5 added enhanced for loop (for-each) for arrays",
            "2004 — java.util.Arrays gained parallelSort() and other methods"
        ],
        "worked_examples": [
            {"topic": "1D Array", "question": "Create an int array of size 5, fill it with values, and print the sum.", "answer": "int[] arr = {10,20,30,40,50}; int sum = 0; for(int x : arr) sum += x; System.out.println('Sum: ' + sum); Output: Sum: 150."},
            {"topic": "2D Array", "question": "Create a 3x3 matrix and print all elements.", "answer": "int[][] mat = { {1,2,3}, {4,5,6}, {7,8,9} }; for(int i=0; i<mat.length; i++) { for(int j=0; j<mat[i].length; j++) System.out.print(mat[i][j] + ' '); System.out.println(); } Prints the 3x3 matrix."},
            {"topic": "Linear Search", "question": "Write a linear search to find an element in an array.", "answer": "int linearSearch(int[] arr, int key) { for(int i=0; i<arr.length; i++) if(arr[i]==key) return i; return -1; } Returns index or -1 if not found."},
            {"topic": "Arrays.sort", "question": "How do you sort an array in ascending order? What about descending?", "answer": "Ascending: Arrays.sort(arr). Descending: Arrays.sort(arr) then reverse, or Integer[] arr = ...; Arrays.sort(arr, Collections.reverseOrder());"},
            {"topic": "2D Array Sum", "question": "Write a program to find the sum of all elements in a 2D array.", "answer": "int sum = 0; for(int[] row : mat) for(int x : row) sum += x; System.out.println('Sum: ' + sum); Iterates all rows and columns."}
        ],
        "exercises": [
            {"question": "What is an array? What are its characteristics?", "answer": "An array is a fixed-size collection of same-type elements in contiguous memory. Characteristics: fixed size, 0-based index, homogeneous, fast access by index."},
            {"question": "How do you declare and initialise a 1D array? Give two ways.", "answer": "Dynamic: int[] arr = new int[5]; Static: int[] arr = {1,2,3,4,5};"},
            {"question": "What is the index of the first and last element? What happens if you access an invalid index?", "answer": "First: index 0. Last: index length-1. Invalid index (negative or >= length) throws ArrayIndexOutOfBoundsException."},
            {"question": "How do you declare a 2D array? How do you access an element?", "answer": "int[][] mat = new int[3][4]; Element at row i, col j: mat[i][j]. mat.length = rows; mat[0].length = columns."},
            {"question": "Write a program to find the largest element in an array.", "answer": "int max = arr[0]; for(int x : arr) if(x > max) max = x; System.out.println('Max: ' + max); Iterates and tracks the maximum."},
            {"question": "What is the difference between linear search and binary search?", "answer": "Linear: checks each element (O(n)), works on unsorted. Binary: divides and conquers (O(log n)), requires sorted array."},
            {"question": "How do you sort an array using java.util.Arrays? How to sort in descending?", "answer": "Ascending: Arrays.sort(arr). Descending: sort then reverse, or use Integer[] with Collections.reverseOrder()."},
            {"question": "What is a jagged array? Give an example.", "answer": "A 2D array where rows have different lengths. Example: int[][] jag = { {1,2,3}, {4,5}, {6} }; jag[0].length=3, jag[1].length=2."},
            {"question": "What is the enhanced for loop? When would you use it?", "answer": "for (Type x : arr) { ... } iterates over all elements without an index. Use when you don't need the index (simpler, less error-prone)."},
            {"question": "Name four methods of java.util.Arrays. What do they do?", "answer": "sort(arr) — sort ascending; binarySearch(arr, key) — find index; fill(arr, val) — set all elements; toString(arr) — return string representation; equals(a1, a2) — compare arrays."}
        ],
        "key_facts": [
            "Arrays are 0-based indexed (first element at index 0).",
            "Array size is fixed at creation (cannot grow/shrink).",
            "arr.length gives the number of elements (not a method, a field).",
            "Accessing an invalid index throws ArrayIndexOutOfBoundsException.",
            "2D arrays are arrays of arrays (mat[i] is the i-th row).",
            "Arrays.sort() uses dual-pivot quicksort (O(n log n)).",
            "Binary search requires a sorted array (O(log n)).",
            "java.util.Arrays provides sort, binarySearch, fill, toString, equals."
        ],
        "enriched_topics": [
            {
                "topic": "Memory Layout of Arrays",
                "sub_topic": "How Arrays Are Stored in Memory",
                "detailed_content": "Arrays are stored in contiguous (adjacent) memory locations. When you create int[] arr = new int[5], Java allocates 5 consecutive memory slots (each 4 bytes for int, so 20 bytes total). The array variable holds a reference (address) to the first element (base address). Element access arr[i] is computed as: address = base + (i * element_size). This is why array access is O(1) (constant time) — the address is calculated directly. For 2D arrays (int[][] mat = new int[3][4]), Java creates an array of 3 references, each pointing to a separate 1D array of 4 ints. The rows may not be contiguous with each other (each row is a separate object). For primitive arrays, elements are stored directly; for object arrays (String[]), the array stores references to objects (objects are elsewhere in heap). Contiguous storage enables cache locality (faster access) and index arithmetic. Limitation: fixed size (can't resize without creating a new array and copying). Understanding memory layout helps with performance (cache-friendly access patterns) and explains why arrays are fast for indexed access but slow for insertion/deletion (shifting elements).",
                "key_concepts": ["contiguous memory", "base address", "index arithmetic", "O(1) access", "cache locality", "reference array", "heap"],
                "formulas": ["address(arr[i]) = base + (i × element_size)"],
                "examples": ["int[] arr = new int[5] — 20 bytes contiguous (4 bytes each)", "arr[3] address = base + (3 × 4) = base + 12", "String[] arr — stores 5 references; String objects elsewhere in heap"],
                "experiment": "Create an int array and print System.identityHashCode() of the array and elements (for object arrays). Observe contiguous storage for primitives. Create a 2D array and print the references of each row — observe they are separate objects. Discuss how memory layout affects performance (cache) and access time (O(1) for index, O(n) for search)."
            },
            {
                "topic": "Linear vs Binary Search — Algorithm Comparison",
                "sub_topic": "Finding Elements Efficiently",
                "detailed_content": "Searching finds an element's position in an array. Linear search checks each element sequentially: for(int i=0; i<arr.length; i++) if(arr[i]==key) return i; return -1;. Time complexity: O(n) (worst case checks all n elements). Works on unsorted arrays. Simple but slow for large data. Binary search repeatedly divides the sorted array in half: compare key with middle; if key < mid, search left half; if key > mid, search right half. Time complexity: O(log n) (halves the search space each step). Requires a SORTED array. For n=1,000,000: linear = up to 1,000,000 comparisons; binary = ~20 comparisons. Binary search implementation: int low=0, high=arr.length-1; while(low<=high) { int mid=(low+high)/2; if(arr[mid]==key) return mid; else if(arr[mid]<key) low=mid+1; else high=mid-1; } return -1; Java's Arrays.binarySearch() implements this. Choice: linear for small/unsorted; binary for large/sorted. Binary search is a divide-and-conquer algorithm, foundational to many efficient algorithms.",
                "key_concepts": ["linear search", "binary search", "O(n)", "O(log n)", "sorted array", "divide and conquer", "time complexity"],
                "formulas": ["Linear: O(n) comparisons", "Binary: O(log n) comparisons", "Binary halves search space each step"],
                "examples": ["Linear: check 1,000,000 elements worst case", "Binary: ~20 comparisons for 1,000,000 elements", "Arrays.binarySearch(arr, key) — built-in binary search"],
                "experiment": "Implement linear and binary search. Test on a sorted array of 1000 elements. Time both for finding the last element. Observe binary is much faster. Try binary search on an unsorted array (gives wrong results — must sort first). Discuss time complexity and when to use each."
            },
            {
                "topic": "2D Arrays — Matrices and Applications",
                "sub_topic": "Working with Rows and Columns",
                "detailed_content": "2D arrays represent matrices (tables) with rows and columns. Declaration: int[][] mat = new int[rows][cols]. Access: mat[i][j] = element at row i, column j. Traversal requires nested loops: outer loop for rows (i), inner for columns (j). Common operations: (1) Sum all elements: nested loop adding each. (2) Transpose: swap rows and columns (matT[j][i] = mat[i][j]). (3) Matrix addition: add corresponding elements (C[i][j] = A[i][j] + B[i][j]). (4) Matrix multiplication: dot product of rows and columns (C[i][j] = sum of A[i][k]*B[k][j]). (5) Find row/column with max sum. Applications: games (tic-tac-toe, chess board), image processing (pixels), adjacency matrices (graphs), spreadsheets, puzzles (Sudoku). Jagged arrays (rows of different lengths) model irregular data (e.g., each student's different number of test scores). Memory: 2D array is an array of 1D arrays (each row is a separate object). Performance: row-major traversal (i then j) is cache-friendly (contiguous access).",
                "key_concepts": ["2D array", "matrix", "row", "column", "nested loop", "transpose", "multiplication", "adjacency matrix"],
                "formulas": ["mat[i][j] — row i, column j", "Transpose: matT[j][i] = mat[i][j]", "Multiply: C[i][j] = Σ A[i][k] × B[k][j]"],
                "examples": ["Tic-tac-toe: 3x3 char array", "Image: 2D array of pixel values", "Adjacency matrix: graph connections", "Sudoku: 9x9 int array"],
                "experiment": "Create a 3x3 matrix. Implement: print, sum all, find max, transpose, and matrix addition. Demonstrate row-major vs column-major traversal (time both for large matrices — row-major is faster due to cache). Discuss applications (games, images, graphs)."
            }
        ]
    },
    {
        "id": 12,
        "title": "Binary Search and Linear Search",
        "definitions": {
            "Searching": "The process of finding a specific element (key) in a collection of data (array, list).",
            "Key": "The value being searched for in the data collection.",
            "Linear search (sequential search)": "A search algorithm that checks each element sequentially from start to end until the key is found or the end is reached.",
            "Binary search": "A search algorithm that repeatedly divides a sorted array in half, comparing the key with the middle element to eliminate half the search space each step.",
            "Time complexity": "A measure of how the running time of an algorithm grows with input size (expressed in Big-O notation).",
            "Big-O notation": "A mathematical notation describing the upper bound of an algorithm's time/space complexity (e.g., O(n), O(log n)).",
            "Best case": "The minimum time an algorithm takes (e.g., key is at the first position in linear search).",
            "Worst case": "The maximum time an algorithm takes (e.g., key is at the end or not present).",
            "Average case": "The expected time an algorithm takes over all possible inputs.",
            "Sorted array": "An array whose elements are arranged in order (ascending or descending). Required for binary search.",
            "Divide and conquer": "An algorithm design paradigm that divides a problem into smaller subproblems, solves each, and combines (binary search uses this).",
            "Search space": "The portion of the array currently being considered (shrinks in binary search).",
            "Midpoint (mid)": "The middle index of the search space in binary search: mid = (low + high) / 2.",
            "Iteration": "A single pass through a loop. Linear search may iterate up to n times; binary search up to log₂n times.",
            "Recursion": "A method that calls itself. Binary search can be implemented iteratively or recursively.",
            "Return value": "The index of the found element, or -1 (convention) if not found."
        },
        "key_concepts": {
            "linear_search_algorithm": "Check each element from index 0 to n-1. If arr[i] == key, return i. If loop ends without finding, return -1. Pseudocode: for i=0 to n-1: if arr[i]==key return i; return -1. Simple, works on unsorted arrays.",
            "linear_search_complexity": "Best case: O(1) (key at first position). Worst case: O(n) (key at end or absent). Average case: O(n/2) ≈ O(n). Space: O(1). Suitable for small or unsorted arrays.",
            "binary_search_algorithm": "Requires sorted array. Set low=0, high=n-1. While low<=high: mid=(low+high)/2; if arr[mid]==key return mid; if arr[mid]<key low=mid+1; else high=mid-1. Return -1 if not found. Eliminates half the search space each step.",
            "binary_search_complexity": "Best case: O(1) (key at middle). Worst/average: O(log n) (halves search space each step). Space: O(1) iterative, O(log n) recursive (call stack). Much faster than linear for large sorted arrays.",
            "comparison": "Linear: O(n), works on unsorted, simple. Binary: O(log n), requires sorted, faster for large data. For n=1,000,000: linear up to 1,000,000 comparisons; binary ~20. Choose linear for small/unsorted; binary for large/sorted.",
            "binary_search_requirement": "Array MUST be sorted (ascending or descending) before binary search. If unsorted, sort first (O(n log n)) or use linear search. Sorting cost may not be worth it for one-time search on small data.",
            "mid_calculation": "mid = (low + high) / 2 (integer division). For very large arrays, use mid = low + (high - low) / 2 to avoid integer overflow (when low+high exceeds Integer.MAX_VALUE).",
            "iterative_vs_recursive": "Iterative binary search uses a loop (low, high, mid). Recursive binary search calls itself with updated low/high. Both have same time complexity O(log n). Iterative uses O(1) space; recursive uses O(log n) stack space.",
            "return_convention": "Return the index of the found element (0-based). Return -1 if not found (convention, since valid indices are 0 to n-1). Java's Arrays.binarySearch() returns index or (-(insertion point) - 1) if not found.",
            "applications": "Linear: small lists, unsorted data, one-time search. Binary: large sorted databases, dictionaries, phone books, finding elements in sorted arrays, algorithmic problems (finding boundaries, peak elements).",
            "big_o_explained": "O(n) means time grows linearly with n (double n → double time). O(log n) means time grows logarithmically (double n → add one step). O(1) is constant (independent of n). Binary search's O(log n) is why it's so fast for large data.",
            "edge_cases": "Empty array (return -1 immediately). Single element (check it). Key smaller than all / larger than all (binary search terminates quickly). Duplicate elements (binary search may return any matching index). Negative numbers (work if sorted)."
        },
        "notable_figures": [
            "John Mauchly & J. Presper Eckert (1940s) — early computing, search algorithms",
            "Donald Knuth (b. 1938) — 'The Art of Computer Programming', analysed search algorithms rigorously",
            "Tony Hoare (b. 1934) — developed Quicksort; contributed to search/sort algorithm analysis",
            "Hans Peter Luhn (1896–1966) — early work on searching and information retrieval"
        ],
        "important_events": [
            "1946 — John Mauchly described binary search in early computing literature",
            "1962 — Donald Knuth published comprehensive analysis of search algorithms (TAOCP Vol 3)",
            "1959 — Tony Hoare published Quicksort (related to efficient searching/sorting)",
            "1995 — Java's Arrays.binarySearch() provided a standard binary search implementation"
        ],
        "worked_examples": [
            {"topic": "Linear Search", "question": "Write a linear search function. What is its time complexity?", "answer": "int linearSearch(int[] arr, int key) { for(int i=0; i<arr.length; i++) if(arr[i]==key) return i; return -1; } Time: O(n) worst case (checks all n elements). Works on unsorted arrays."},
            {"topic": "Binary Search", "question": "Write a binary search for a sorted array. What is its time complexity?", "answer": "int binarySearch(int[] arr, int key) { int low=0, high=arr.length-1; while(low<=high) { int mid=(low+high)/2; if(arr[mid]==key) return mid; else if(arr[mid]<key) low=mid+1; else high=mid-1; } return -1; } Time: O(log n). Requires sorted array."},
            {"topic": "Trace Binary Search", "question": "Trace binary search for key=7 in sorted array [1,3,5,7,9,11,13].", "answer": "low=0, high=6, mid=3, arr[3]=7 == key → found at index 3. One comparison! (Best case). For key=11: mid=3 (7<11) → low=4; mid=5 (11==11) → found at index 5. Two comparisons."},
            {"topic": "Complexity Comparison", "question": "For an array of 1,000,000 elements, how many comparisons in worst case for linear vs binary search?", "answer": "Linear: up to 1,000,000 comparisons (O(n)). Binary: up to ~20 comparisons (log₂1,000,000 ≈ 20, O(log n)). Binary is ~50,000× faster in the worst case."},
            {"topic": "Binary Search Requirement", "question": "Can you use binary search on an unsorted array? What must you do first?", "answer": "No. Binary search requires a sorted array. You must sort it first (Arrays.sort(), O(n log n)) or use linear search. For one-time search on small data, linear may be better (sorting cost > search savings)."}
        ],
        "exercises": [
            {"question": "What is linear search? Write its algorithm.", "answer": "Linear search checks each element sequentially. Algorithm: for i=0 to n-1: if arr[i]==key return i; return -1. Time: O(n)."},
            {"question": "What is binary search? What is its main requirement?", "answer": "Binary search repeatedly divides a sorted array in half. Requirement: the array must be sorted. Time: O(log n)."},
            {"question": "Compare the time complexity of linear and binary search.", "answer": "Linear: O(n) (worst case checks all n). Binary: O(log n) (halves search space each step). Binary is much faster for large sorted arrays."},
            {"question": "Trace binary search for key=5 in [1,3,5,7,9].", "answer": "low=0, high=4, mid=2, arr[2]=5 == key → found at index 2. One comparison (best case)."},
            {"question": "Why can't binary search be used on an unsorted array? What happens if you try?", "answer": "Binary search assumes the array is sorted to eliminate half the space. On unsorted data, it gives incorrect results (may miss the key or return wrong index). Sort first or use linear search."},
            {"question": "Write a recursive binary search function.", "answer": "int binarySearch(int[] arr, int low, int high, int key) { if(low>high) return -1; int mid=(low+high)/2; if(arr[mid]==key) return mid; else if(arr[mid]<key) return binarySearch(arr, mid+1, high, key); else return binarySearch(arr, low, mid-1, key); }"},
            {"question": "What is the best, worst, and average case for linear search?", "answer": "Best: O(1) (key at first position). Worst: O(n) (key at end or absent). Average: O(n/2) ≈ O(n)."},
            {"question": "What is the best, worst, and average case for binary search?", "answer": "Best: O(1) (key at middle). Worst/average: O(log n) (halves search space each step)."},
            {"question": "For n=1,048,576 (2²⁰), how many comparisons in worst case for each search?", "answer": "Linear: 1,048,576 comparisons (O(n)). Binary: 20 comparisons (log₂2²⁰ = 20, O(log n)). Binary is ~52,000× faster."},
            {"question": "When would you choose linear search over binary search? Explain.", "answer": "Linear search for: (1) small arrays (overhead of sorting not worth it), (2) unsorted arrays (no sorting needed), (3) one-time search on unsorted data. Binary search for: large sorted arrays, repeated searches on the same sorted data."}
        ],
        "key_facts": [
            "Linear search checks each element one by one (O(n)).",
            "Binary search halves the search space each step (O(log n)).",
            "Binary search requires a sorted array.",
            "For n=1,000,000: linear up to 1,000,000 comparisons; binary ~20.",
            "Big-O: O(n) grows linearly; O(log n) grows logarithmically.",
            "Binary search can be implemented iteratively or recursively.",
            "Java's Arrays.binarySearch() implements binary search (returns index or negative insertion point).",
            "Donald Knuth's 'The Art of Computer Programming' is the definitive reference on search algorithms."
        ],
        "enriched_topics": [
            {
                "topic": "Big-O Notation and Algorithm Analysis",
                "sub_topic": "Measuring Algorithm Efficiency",
                "detailed_content": "Big-O notation describes how an algorithm's running time (or space) grows as input size n increases. It focuses on the dominant term and ignores constants. O(1) — constant time (independent of n, e.g., array access arr[i]). O(log n) — logarithmic (halves each step, e.g., binary search). O(n) — linear (grows with n, e.g., linear search). O(n log n) — linearithmic (e.g., efficient sorts like mergesort, quicksort). O(n²) — quadratic (e.g., bubble sort, nested loops). For search: linear is O(n), binary is O(log n). Why it matters: for large n, O(log n) is vastly better than O(n). Example: n=1 billion — linear up to 1 billion steps; binary only ~30 steps. Big-O gives the worst-case upper bound; best/average case may differ. Understanding Big-O helps choose the right algorithm: for small data, simplicity matters; for large data, efficiency dominates. Donald Knuth rigorously analysed these algorithms, establishing the field of algorithm analysis.",
                "key_concepts": ["Big-O", "time complexity", "O(1)", "O(log n)", "O(n)", "O(n²)", "worst case", "algorithm analysis"],
                "formulas": ["O(1) < O(log n) < O(n) < O(n log n) < O(n²) (by growth rate)"],
                "examples": ["Array access arr[i] — O(1)", "Binary search — O(log n)", "Linear search — O(n)", "Bubble sort — O(n²)"],
                "experiment": "Implement linear and binary search. Time both for arrays of size 1000, 10000, 100000, 1000000 (sorted). Plot time vs n. Observe linear grows linearly; binary grows logarithmically (nearly flat). Discuss Big-O and why binary dominates for large n."
            },
            {
                "topic": "Binary Search Variants and Applications",
                "sub_topic": "Beyond Simple Element Finding",
                "detailed_content": "Binary search is more than finding an element — it's a powerful technique for solving many problems on sorted data. Variants: (1) Lower bound — find the first element ≥ key (useful for duplicates). (2) Upper bound — find the first element > key. (3) Finding a peak — an element greater than its neighbors. (4) Finding the square root — binary search on the answer space. (5) Searching in a rotated sorted array — find the pivot first. (6) Finding the insertion point — where to insert to keep sorted (Java's Arrays.binarySearch returns -(insertion point)-1). Applications: dictionaries (find a word), phone books, database indexing (B-trees use binary search principles), finding boundaries in monotonic functions, competitive programming (binary search on answer). The key insight: binary search works on any MONOTONIC predicate (a condition that goes from false to true). Example: find the smallest x such that f(x) ≥ target. This generalisation makes binary search applicable far beyond arrays. Mastering binary search is essential for algorithmic problem-solving.",
                "key_concepts": ["lower bound", "upper bound", "peak finding", "rotated array", "insertion point", "monotonic predicate", "binary search on answer"],
                "formulas": ["Lower bound: first index where arr[i] >= key", "Insertion point: -(return value) - 1 (from Arrays.binarySearch)"],
                "examples": ["Find first occurrence of duplicate: lower bound variant", "Find sqrt(2) to 6 decimal places: binary search on [0,2]", "Find insertion point in sorted array for a new element"],
                "experiment": "Implement lower bound and upper bound variants. Test on an array with duplicates [1,2,2,2,3,4]. Find first and last occurrence of 2. Implement binary search on answer: find the smallest x where x² ≥ 100. Discuss how binary search generalises to monotonic predicates."
            },
            {
                "topic": "Search Algorithm Performance in Practice",
                "sub_topic": "Real-World Considerations",
                "detailed_content": "Choosing a search algorithm depends on data size, sorted status, and access patterns. For small arrays (<50 elements), linear search is often faster in practice despite O(n) — lower overhead, better cache locality, no sorting cost. For large sorted arrays, binary search dominates (O(log n)). For repeated searches on the same data, sort once (O(n log n)) then binary search each time (O(log n) each) — total O(n log n + k log n) for k searches, better than k × O(n) linear. For dynamic data (frequent insertions/deletions), balanced trees (BST, AVL, Red-Black) or hash tables (O(1) average) may be better. Java's HashMap gives O(1) average lookup (hashing); TreeMap gives O(log n) (balanced BST). Real databases use B-trees/B+ trees (disk-optimised binary search variants). Caching and indexing speed up searches. Understanding trade-offs: linear (simple, unsorted, small), binary (sorted, large, static), hashing (dynamic, O(1) average), trees (sorted + dynamic, O(log n)). The right choice depends on the specific use case.",
                "key_concepts": ["cache locality", "overhead", "repeated search", "hash table", "BST", "B-tree", "indexing", "trade-offs"],
                "formulas": ["k searches on sorted data: O(n log n) sort + k × O(log n) binary", "k searches unsorted: k × O(n) linear"],
                "examples": ["Small array (<50): linear search faster (lower overhead)", "Large sorted, repeated searches: sort + binary", "HashMap: O(1) average lookup; TreeMap: O(log n)"],
                "experiment": "Compare linear vs binary search timing for small (10), medium (1000), and large (1,000,000) arrays. Test single search vs 1000 searches. Observe: for small arrays, difference is negligible; for large arrays with many searches, binary wins. Discuss when to sort first vs use linear."
            }
        ]
    }
]

# Build complete JSON
data = {
    "metadata": {
        "board": "ICSE",
        "class": 10,
        "subject": "Computer Applications",
        "textbook": "Concise Computer Applications - Selina Publishers",
        "academic_year": "2026-27",
        "data_type": "complete",
        "total_chapters": len(CHAPTERS),
        "description": "ICSE Class 10 Computer Applications complete dataset with definitions, key concepts, notable figures, important events, worked examples, exercises, key facts, and enriched topics for all chapters.",
        "enriched_topics_added": sum(len(c.get("enriched_topics", [])) for c in CHAPTERS),
        "enrichment_date": "2026-12-04"
    },
    "chapters": CHAPTERS
}

with open(OUT / "icse_class10_computer_applications_complete.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

rag_rows = []
for ch in CHAPTERS:
    for term, definition in ch.get("definitions", {}).items():
        rag_rows.append({"chapter": ch["title"], "topic": term, "sub_topic": "Definition", "detailed_content": definition, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})
    for key, val in ch.get("key_concepts", {}).items():
        rag_rows.append({"chapter": ch["title"], "topic": key.replace("_", " ").title(), "sub_topic": "Key Concept", "detailed_content": val, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})
    for ex in ch.get("worked_examples", []):
        rag_rows.append({"chapter": ch["title"], "topic": ex.get("topic", ""), "sub_topic": "Worked Example", "detailed_content": f"Q: {ex.get('question', '')}\nA: {ex.get('answer', '')}", "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})
    for ex in ch.get("exercises", []):
        rag_rows.append({"chapter": ch["title"], "topic": "Exercise", "sub_topic": "Practice Question", "detailed_content": f"Q: {ex.get('question', '')}\nA: {ex.get('answer', '')}", "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})
    for fact in ch.get("key_facts", []):
        rag_rows.append({"chapter": ch["title"], "topic": "Key Fact", "sub_topic": "Fact", "detailed_content": fact, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})

with open(OUT / "icse_class10_computer_applications_rag.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(rag_rows)

enriched_rows = []
for ch in CHAPTERS:
    for et in ch.get("enriched_topics", []):
        enriched_rows.append({"chapter": ch["title"], "topic": et.get("topic", ""), "sub_topic": et.get("sub_topic", ""), "detailed_content": et.get("detailed_content", ""), "key_concepts": "; ".join(et.get("key_concepts", [])), "formulas": "; ".join(et.get("formulas", [])), "examples": "; ".join(et.get("examples", [])), "experiment": et.get("experiment", "")})

with open(OUT / "icse_class10_computer_applications_enriched_rag.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["chapter", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

print(f"Generated {len(CHAPTERS)} chapters")
print(f"Complete JSON: {OUT / 'icse_class10_computer_applications_complete.json'}")
print(f"RAG CSV rows: {len(rag_rows)}")
print(f"Enriched RAG CSV rows: {len(enriched_rows)}")
