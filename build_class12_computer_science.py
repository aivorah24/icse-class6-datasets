#!/usr/bin/env python3
"""ISC Class 12 Computer Science dataset (CISCE ISC syllabus; Java).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Boolean Algebra", "Propositional logic, Boolean laws, canonical SOP and POS forms, Karnaugh maps (3 and 4 variables).",
      d={"Minterm": "Product term containing every variable once.", "Maxterm": "Sum term containing every variable once.", "K-map": "Grid of cells representing minterms for simplification."},
      k={"grouping": "Group 1s (SOP) or 0s (POS) in powers of 2 — octets, quads, pairs; wrap-around allowed.", "duality": "Swap + and ·, 0 and 1 to get the dual."},
      we=[("K-map", "Simplify F(A,B,C) = Σ(0, 2, 4, 6).", "All cells with C = 0 → F = C′.")],
      ex=[("Canonical SOP has which terms?", "Minterms."), ("Dual of A + 0 = A?", "A · 1 = A."), ("Simplify A + A′B.", "A + B."), ("Cells in a 4-variable K-map?", "16.")],
      et=[("Boolean", "Don't care conditions", "Don't-care cells (X) can be treated as 1 or 0 to form larger groups.", ["don't care"], [], [])]),
    C("Computer Hardware: Logic Circuits", "Half and full adders, encoders, decoders, multiplexers.",
      k={"full_adder": "Sum = A ⊕ B ⊕ C; Carry = AB + BC + CA.", "decoder": "n inputs → 2ⁿ outputs.", "multiplexer": "Selects one of many inputs using select lines."},
      ex=[("Outputs of a 3-to-8 decoder?", "8."), ("Use of a multiplexer?", "Data selection/routing."), ("How many half adders make a full adder?", "Two (plus an OR gate)."), ("What is an encoder?", "Converts 2ⁿ inputs into n-bit code.")],
      et=[("Circuits", "Octal to binary encoder", "Eight input lines produce a 3-bit code identifying the active input.", ["encoder"], [], [])]),
    C("Arrays, Strings and Algorithms", "Arrays (1D/2D), strings, searching and sorting algorithms and their complexity.",
      k={"complexity": "Linear search O(n), binary search O(log n), bubble/selection/insertion O(n²).", "matrix": "Matrix operations with nested loops; transpose and multiplication."},
      ex=[("Best case of insertion sort?", "O(n) when already sorted."), ("Condition for binary search?", "Sorted array."), ("Output of \"COMPUTER\".substring(3, 6)?", "\"PUT\"."), ("What is Big-O?", "Upper bound on growth of running time.")],
      et=[("Algorithms", "Time vs space", "Some faster algorithms use more memory — choose based on constraints.", ["trade-off"], [], [])]),
    C("Recursion", "Recursive functions on numbers, strings and arrays; tracing recursion.",
      we=[("Recursion", "Write a recursive method to reverse a string.", "String rev(String s) { return s.isEmpty() ? s : rev(s.substring(1)) + s.charAt(0); }")],
      ex=[("Output of f(4) where f(n) = n == 0 ? 0 : n + f(n − 1)?", "10."), ("What is tail recursion?", "Recursive call is the last operation."), ("Recursion uses which data structure internally?", "Stack."), ("GCD recursively?", "gcd(a, b) = b == 0 ? a : gcd(b, a % b).")],
      et=[("Recursion", "Tower of Hanoi", "Moving n disks needs 2ⁿ − 1 moves using recursion.", ["Hanoi"], ["2ⁿ − 1"], [])]),
    C("Inheritance, Interfaces and Polymorphism", "Inheritance, super keyword, method overriding, abstract classes, interfaces and dynamic binding.",
      k={"overriding": "Subclass method with same signature replaces superclass behaviour; resolved at run time.", "abstract": "Abstract classes cannot be instantiated; interfaces declare methods for implementing classes.", "access": "private, default, protected, public."},
      ex=[("Keyword to call parent constructor?", "super."), ("Can Java support multiple inheritance of classes?", "No, only via interfaces."), ("Difference between overloading and overriding?", "Overloading: same name, different parameters (compile time); overriding: same signature in subclass (run time)."), ("Can an abstract class have constructors?", "Yes.")],
      et=[("OOP", "Dynamic dispatch", "A superclass reference calls the overriding subclass method at run time.", ["polymorphism"], [], [])]),
    C("Data Structures", "Stacks, queues (simple, circular, deque), linked lists and binary trees; infix, prefix, postfix conversions.",
      k={"stack": "LIFO — push, pop; used in recursion and expression evaluation.", "queue": "FIFO — enqueue, dequeue.", "trees": "Binary tree traversals: preorder, inorder, postorder; BST inorder gives sorted order."},
      we=[("Postfix", "Convert (A + B) * C to postfix.", "A B + C *.")],
      ex=[("What is overflow in a stack?", "Pushing onto a full stack."), ("Inorder of a BST gives?", "Sorted order."), ("Advantage of circular queue?", "Reuses empty space."), ("Degree of a leaf node?", "0.")],
      et=[("Data structures", "Linked list vs array", "Linked lists grow dynamically and insert easily; arrays allow random access.", ["comparison"], [], [])]),
    C("Complexity and Big O Notation", "Analysis of algorithms, best/average/worst case, common complexities.",
      ex=[("Complexity of nested loops each up to n?", "O(n²)."), ("Which grows faster: O(n log n) or O(n²)?", "O(n²)."), ("Worst case of linear search?", "O(n)."), ("What is constant time?", "O(1).")],
      et=[("Complexity", "Dominant term", "Drop constants and lower-order terms: 3n² + 5n + 2 is O(n²).", ["asymptotic"], [], [])]),
    C("Computer Networks and Cyber Ethics", "Network types and topologies, protocols, IP addressing, security threats and cyber laws.",
      k={"topologies": "Bus, star, ring, mesh, tree.", "protocols": "TCP/IP, HTTP, FTP, SMTP.", "security": "Firewalls, encryption, antivirus; threats such as malware and phishing."},
      ex=[("What does HTTP stand for?", "HyperText Transfer Protocol."), ("Which topology uses a central hub?", "Star."), ("What is encryption?", "Converting data to unreadable form without a key."), ("Name India's cyber law.", "IT Act, 2000.")],
      et=[("Networks", "HTTPS", "HTTPS uses TLS to encrypt traffic between browser and server.", ["TLS"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(12, "computer_science", "Computer Science", "ISC Computer Science Class XII (CISCE syllabus; Java)", CHAPTERS)
