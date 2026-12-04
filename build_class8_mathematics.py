#!/usr/bin/env python3
"""Build comprehensive ICSE Class 8 Mathematics dataset matching existing format."""
import json, csv, os

BASE = "/opt/sandbox/workspace/icse-class6-datasets"
OUT = f"{BASE}/class8/mathematics"
os.makedirs(OUT, exist_ok=True)

chapters = [
    {
        "id": 1,
        "title": "Rational Numbers",
        "definitions": {
            "Rational Number": "A number that can be expressed in the form p/q, where p and q are integers and q ≠ 0. Denoted by Q.",
            "Numerator": "The top part of a fraction (p in p/q).",
            "Denominator": "The bottom part of a fraction (q in p/q, q ≠ 0).",
            "Positive Rational Number": "A rational number where numerator and denominator are both positive or both negative.",
            "Negative Rational Number": "A rational number where either numerator or denominator is negative.",
            "Standard Form": "A rational number in standard form has a positive denominator and the numerator and denominator have no common factor other than 1.",
            "Equivalent Rational Numbers": "Rational numbers that represent the same value, e.g., 1/2 = 2/4 = 3/6.",
            "Reciprocal": "The reciprocal of p/q is q/p. The product of a number and its reciprocal is 1."
        },
        "key_concepts": {
            "closure": "Rational numbers are closed under addition, subtraction, and multiplication.",
            "commutative": "Addition and multiplication of rational numbers are commutative: a + b = b + a, a × b = b × a.",
            "associative": "Addition and multiplication are associative: (a + b) + c = a + (b + c).",
            "distributive": "Multiplication is distributive over addition: a × (b + c) = a × b + a × c.",
            "identity_add": "0 is the additive identity: a + 0 = a.",
            "identity_mult": "1 is the multiplicative identity: a × 1 = a.",
            "inverse_add": "The additive inverse of a is −a: a + (−a) = 0.",
            "inverse_mult": "The multiplicative inverse (reciprocal) of a/b is b/a: (a/b) × (b/a) = 1.",
            "density": "Between any two rational numbers, there are infinitely many rational numbers.",
            "representation": "Rational numbers can be represented on a number line."
        },
        "formulas": {
            "add": "a/b + c/d = (ad + bc) / bd",
            "sub": "a/b − c/d = (ad − bc) / bd",
            "mult": "a/b × c/d = ac / bd",
            "div": "a/b ÷ c/d = a/b × d/c = ad / bc",
            "reciprocal": "Reciprocal of a/b = b/a",
            "standard_form": "p/q = (p÷k)/(q÷k) where k = HCF of p and q"
        },
        "worked_examples": [
            "Add: 2/3 + 5/4 = (8 + 15)/12 = 23/12.",
            "Subtract: 3/4 − 1/2 = (3 − 2)/4 = 1/4.",
            "Multiply: 2/5 × 3/7 = 6/35.",
            "Divide: 3/4 ÷ 2/5 = 3/4 × 5/2 = 15/8.",
            "Find the reciprocal of −3/7: reciprocal = −7/3.",
            "Simplify: 2/3 of 9/4 = 2/3 × 9/4 = 18/12 = 3/2."
        ],
        "exercises": [
            {"question": "What is a rational number?", "answer": "A number that can be expressed in the form p/q, where p and q are integers and q ≠ 0."},
            {"question": "Add: 3/5 + 2/7.", "answer": "(21 + 10)/35 = 31/35"},
            {"question": "Multiply: 4/9 × 3/8.", "answer": "12/72 = 1/6"},
            {"question": "Divide: 5/6 ÷ 2/3.", "answer": "5/6 × 3/2 = 15/12 = 5/4"},
            {"question": "Find the reciprocal of 7/9.", "answer": "9/7"},
            {"question": "What is the additive inverse of −5/8?", "answer": "5/8"},
            {"question": "Simplify: 2/3 + 1/4 − 1/6.", "answer": "(8 + 3 − 2)/12 = 9/12 = 3/4"},
            {"question": "Is zero a rational number? Explain.", "answer": "Yes, 0 = 0/1, so it is a rational number."}
        ],
        "key_facts": [
            "Every integer is a rational number (e.g., 5 = 5/1).",
            "Zero is a rational number but has no reciprocal.",
            "Rational numbers are closed under addition, subtraction, and multiplication.",
            "Division by zero is undefined.",
            "Between any two rational numbers, there are infinitely many rational numbers.",
            "The reciprocal of a positive rational number is positive; of a negative is negative."
        ],
        "enriched_topics": [
            {
                "topic": "Finding Rational Numbers Between Two Rational Numbers",
                "sub_topic": "The Density Property of Rational Numbers",
                "detailed_content": "Between any two rational numbers a and b (where a < b), there exist infinitely many rational numbers. To find one rational number between a and b, we can take their average: (a + b)/2. To find more, we can express both with a common denominator and find numbers in between. For example, between 1/2 and 3/4, we can write them as 2/4 and 3/4, then find 5/8 (the average). We can continue this process indefinitely, showing that rational numbers are dense on the number line.",
                "key_concepts": ["density", "average", "common denominator", "number line", "infinitely many"],
                "formulas": ["(a + b)/2 = rational number between a and b"],
                "examples": ["Between 1/2 and 3/4: (1/2 + 3/4)/2 = 5/8", "Between 2/3 and 3/4: (2/3 + 3/4)/2 = 17/24"],
                "experiment": "Find 5 rational numbers between 1/3 and 1/2 by using the average method repeatedly."
            }
        ]
    },
    {
        "id": 2,
        "title": "Powers and Exponents",
        "definitions": {
            "Exponent": "The small number written above and to the right of a base, indicating how many times the base is multiplied by itself.",
            "Base": "The number that is being multiplied by itself in an exponential expression.",
            "Power": "The result of raising a base to an exponent; also refers to the exponent itself.",
            "Square": "A number raised to the power 2 (e.g., 5² = 25).",
            "Cube": "A number raised to the power 3 (e.g., 5³ = 125).",
            "Scientific Notation": "A way of writing very large or very small numbers as a × 10ⁿ, where 1 ≤ a < 10.",
            "Zero Exponent": "Any non-zero number raised to the power 0 equals 1 (a⁰ = 1).",
            "Negative Exponent": "A negative exponent indicates the reciprocal: a⁻ⁿ = 1/aⁿ."
        },
        "key_concepts": {
            "product_rule": "aᵐ × aⁿ = aᵐ⁺ⁿ (when multiplying same bases, add exponents).",
            "quotient_rule": "aᵐ ÷ aⁿ = aᵐ⁻ⁿ (when dividing same bases, subtract exponents).",
            "power_of_power": "(aᵐ)ⁿ = aᵐⁿ (raise a power to a power, multiply exponents).",
            "power_of_product": "(ab)ⁿ = aⁿbⁿ.",
            "power_of_quotient": "(a/b)ⁿ = aⁿ/bⁿ.",
            "zero_exponent": "a⁰ = 1 (for a ≠ 0).",
            "negative_exponent": "a⁻ⁿ = 1/aⁿ.",
            "scientific_notation": "Used to express very large or small numbers compactly.",
            "expanded_form": "Numbers can be written in expanded form using exponents of 10.",
            "comparison": "To compare numbers in scientific notation, compare the powers of 10 first."
        },
        "formulas": {
            "product": "aᵐ × aⁿ = aᵐ⁺ⁿ",
            "quotient": "aᵐ ÷ aⁿ = aᵐ⁻ⁿ",
            "power_of_power": "(aᵐ)ⁿ = aᵐⁿ",
            "power_of_product": "(ab)ⁿ = aⁿbⁿ",
            "power_of_quotient": "(a/b)ⁿ = aⁿ/bⁿ",
            "zero": "a⁰ = 1 (a ≠ 0)",
            "negative": "a⁻ⁿ = 1/aⁿ",
            "scientific": "N = a × 10ⁿ, where 1 ≤ a < 10"
        },
        "worked_examples": [
            "Simplify: 2³ × 2⁴ = 2⁷ = 128.",
            "Simplify: 5⁶ ÷ 5² = 5⁴ = 625.",
            "Simplify: (3²)³ = 3⁶ = 729.",
            "Evaluate: 4⁻² = 1/4² = 1/16.",
            "Express 36000 in scientific notation: 3.6 × 10⁴.",
            "Simplify: (2 × 3)⁴ = 2⁴ × 3⁴ = 16 × 81 = 1296."
        ],
        "exercises": [
            {"question": "Simplify: 3² × 3⁵.", "answer": "3⁷ = 2187"},
            {"question": "Evaluate: 2⁻³.", "answer": "1/2³ = 1/8"},
            {"question": "Simplify: (4²)³.", "answer": "4⁶ = 4096"},
            {"question": "Express 0.00045 in scientific notation.", "answer": "4.5 × 10⁻⁴"},
            {"question": "Simplify: 7⁰ + 5⁰.", "answer": "1 + 1 = 2"},
            {"question": "Find the value: (2/3)⁻².", "answer": "(3/2)² = 9/4"},
            {"question": "Simplify: 10⁵ ÷ 10³.", "answer": "10² = 100"},
            {"question": "Express 64 as a power of 2.", "answer": "2⁶"}
        ],
        "key_facts": [
            "Any non-zero number raised to the power 0 is 1.",
            "A negative exponent means taking the reciprocal.",
            "Scientific notation is used for very large or very small numbers.",
            "The product rule: add exponents when multiplying same bases.",
            "The quotient rule: subtract exponents when dividing same bases.",
            "The power of a power rule: multiply exponents."
        ],
        "enriched_topics": [
            {
                "topic": "Scientific Notation and Its Applications",
                "sub_topic": "Expressing Large and Small Numbers",
                "detailed_content": "Scientific notation is a way of writing numbers that are too large or too small to be conveniently written in decimal form. A number in scientific notation is written as a × 10ⁿ, where 1 ≤ a < 10 and n is an integer. For large numbers, n is positive; for small numbers, n is negative. For example, the speed of light is 3 × 10⁸ m/s, and the size of a red blood cell is about 7 × 10⁻⁶ m. Scientific notation makes calculations easier and comparisons clearer.",
                "key_concepts": ["scientific notation", "large numbers", "small numbers", "powers of 10", "applications"],
                "formulas": ["N = a × 10ⁿ, 1 ≤ a < 10"],
                "examples": ["Speed of light = 3 × 10⁸ m/s", "Mass of electron = 9.1 × 10⁻³¹ kg"],
                "experiment": "Convert the distance from Earth to Sun (150,000,000 km) and the size of a virus (0.0000001 m) into scientific notation."
            }
        ]
    },
    {
        "id": 3,
        "title": "Powers and Exponents (Advanced) — Squares, Square Roots, Cubes, Cube Roots",
        "definitions": {
            "Perfect Square": "A number that is the square of an integer (e.g., 1, 4, 9, 16, 25).",
            "Square Root": "A number that, when multiplied by itself, gives the original number. √25 = 5.",
            "Perfect Cube": "A number that is the cube of an integer (e.g., 1, 8, 27, 64, 125).",
            "Cube Root": "A number that, when multiplied by itself three times, gives the original number. ∛27 = 3.",
            "Prime Factorization": "Expressing a number as a product of its prime factors.",
            "Pythagorean Triplet": "Three natural numbers a, b, c such that a² + b² = c² (e.g., 3, 4, 5).",
            "Radical Sign": "The symbol √ used to denote a square root.",
            "Radicand": "The number under the radical sign."
        },
        "key_concepts": {
            "square_property": "A perfect square always has an even number of each prime factor.",
            "square_root_methods": "Square roots can be found by prime factorization, division method, or estimation.",
            "cube_property": "A perfect cube has each prime factor appearing in groups of three.",
            "cube_root_methods": "Cube roots can be found by prime factorization or estimation.",
            "pythagorean_triplets": "Common triplets: (3,4,5), (5,12,13), (8,15,17), (7,24,25).",
            "pattern_squares": "Squares of numbers ending in 5: (10n+5)² = 100n(n+1) + 25.",
            "negative_squares": "The square of a negative number is positive.",
            "cube_negative": "The cube of a negative number is negative."
        },
        "formulas": {
            "square": "a² = a × a",
            "square_root": "√(a²) = |a|",
            "cube": "a³ = a × a × a",
            "cube_root": "∛(a³) = a",
            "pythagoras": "a² + b² = c²",
            "square_ending_5": "(10n + 5)² = 100n(n+1) + 25",
            "product_sqrt": "√(a × b) = √a × √b",
            "quotient_sqrt": "√(a/b) = √a / √b"
        },
        "worked_examples": [
            "Find √144: 144 = 12², so √144 = 12.",
            "Find ∛216: 216 = 6³, so ∛216 = 6.",
            "Is 144 a perfect square? 144 = 2⁴ × 3² = (2² × 3)² = 12². Yes.",
            "Find the square of 25: 25² = 625.",
            "Check if (6, 8, 10) is a Pythagorean triplet: 6² + 8² = 36 + 64 = 100 = 10². Yes.",
            "Find √0.04: √0.04 = 0.2."
        ],
        "exercises": [
            {"question": "Find √225.", "answer": "15 (since 15² = 225)"},
            {"question": "Find ∛343.", "answer": "7 (since 7³ = 343)"},
            {"question": "Is 196 a perfect square? Find its square root.", "answer": "Yes, 196 = 14², so √196 = 14"},
            {"question": "Find the square of 35.", "answer": "35² = 1225"},
            {"question": "Is (8, 15, 17) a Pythagorean triplet?", "answer": "Yes, 8² + 15² = 64 + 225 = 289 = 17²"},
            {"question": "Find ∛−125.", "answer": "−5 (since (−5)³ = −125)"},
            {"question": "Find the smallest number by which 72 must be multiplied to get a perfect square.", "answer": "2 (72 × 2 = 144 = 12²)"},
            {"question": "Find √1.44.", "answer": "1.2"}
        ],
        "key_facts": [
            "A perfect square always ends in 0, 1, 4, 5, 6, or 9.",
            "The square of an even number is even; of an odd number is odd.",
            "A perfect cube can end in any digit.",
            "The cube of a negative number is negative.",
            "Pythagorean triplets satisfy a² + b² = c².",
            "Every perfect square has an even number of each prime factor."
        ],
        "enriched_topics": [
            {
                "topic": "Pythagorean Triplets and Their Patterns",
                "sub_topic": "Generating Pythagorean Triplets",
                "detailed_content": "A Pythagorean triplet consists of three positive integers a, b, c such that a² + b² = c². For any natural number m > 1, the numbers (2m, m²−1, m²+1) form a Pythagorean triplet. For example, if m = 2, we get (4, 3, 5); if m = 3, we get (6, 8, 10). Common triplets include (3,4,5), (5,12,13), (8,15,17), (7,24,25), and (20,21,29). These are useful in geometry, construction, and navigation.",
                "key_concepts": ["Pythagorean triplet", "generating formula", "geometry", "right triangle", "patterns"],
                "formulas": ["(2m, m²−1, m²+1) for m > 1", "a² + b² = c²"],
                "examples": ["m=2: (4, 3, 5)", "m=3: (6, 8, 10)", "m=4: (8, 15, 17)"],
                "experiment": "Generate 5 Pythagorean triplets using the formula (2m, m²−1, m²+1) for m = 2, 3, 4, 5, 6."
            }
        ]
    },
    {
        "id": 4,
        "title": "Compounding and Simple Interest",
        "definitions": {
            "Principal (P)": "The initial amount of money borrowed or invested.",
            "Interest (I)": "The extra money paid on a loan or earned on an investment.",
            "Simple Interest (SI)": "Interest calculated only on the principal for the entire period.",
            "Compound Interest (CI)": "Interest calculated on the principal and accumulated interest.",
            "Rate (R)": "The percentage of interest charged or earned per year.",
            "Time (T)": "The duration for which money is borrowed or invested (in years).",
            "Amount (A)": "The total money at the end, i.e., Principal + Interest.",
            "Compounding Frequency": "How often interest is compounded (annually, half-yearly, quarterly)."
        },
        "key_concepts": {
            "si_formula": "Simple Interest is calculated only on the original principal.",
            "ci_formula": "Compound Interest is calculated on the principal plus accumulated interest.",
            "difference": "CI > SI for the same principal, rate, and time (for time > 1 year).",
            "half_yearly": "When compounded half-yearly, rate becomes R/2 and time becomes 2T.",
            "quarterly": "When compounded quarterly, rate becomes R/4 and time becomes 4T.",
            "growth": "Compound interest leads to exponential growth of money.",
            "depreciation": "The same formula applies to depreciation (decrease in value) with a negative rate.",
            "population": "Compound interest formula can be used for population growth."
        },
        "formulas": {
            "si": "SI = (P × R × T) / 100",
            "amount_si": "A = P + SI = P(1 + RT/100)",
            "ci_annual": "A = P(1 + R/100)ⁿ",
            "ci": "CI = A − P = P(1 + R/100)ⁿ − P",
            "ci_half_yearly": "A = P(1 + R/200)²ⁿ",
            "ci_quarterly": "A = P(1 + R/400)⁴ⁿ",
            "depreciation": "A = P(1 − R/100)ⁿ",
            "population_growth": "Pₙ = P(1 + R/100)ⁿ"
        },
        "worked_examples": [
            "Find SI on ₹5000 at 8% for 3 years: SI = (5000 × 8 × 3)/100 = ₹1200.",
            "Find CI on ₹4000 at 10% for 2 years: A = 4000(1.1)² = 4840; CI = 4840 − 4000 = ₹840.",
            "Find the amount on ₹2000 at 5% compounded half-yearly for 1 year: A = 2000(1 + 2.5/100)² = 2101.25.",
            "A machine depreciates at 10% per year. Value after 2 years: 10000(0.9)² = ₹8100.",
            "Population of a town is 10000. If it grows at 5% per year, population after 3 years: 10000(1.05)³ = 11576.",
            "Find CI on ₹10000 at 12% for 1 year compounded quarterly: A = 10000(1 + 3/100)⁴ = 11255.09; CI = 1255.09."
        ],
        "exercises": [
            {"question": "Find the simple interest on ₹6000 at 7% for 2 years.", "answer": "SI = (6000 × 7 × 2)/100 = ₹840"},
            {"question": "Find the compound interest on ₹5000 at 10% for 2 years.", "answer": "A = 5000(1.1)² = 6050; CI = 6050 − 5000 = ₹1050"},
            {"question": "Find the amount on ₹8000 at 5% compounded annually for 3 years.", "answer": "A = 8000(1.05)³ = 9261"},
            {"question": "Find SI and CI on ₹4000 at 10% for 2 years. What is the difference?", "answer": "SI = 800; CI = 840; Difference = ₹40"},
            {"question": "A sum amounts to ₹6655 at 10% CI for 3 years. Find the principal.", "answer": "P = 6655/(1.1)³ = 5000"},
            {"question": "Find the CI on ₹10000 at 8% for 1 year compounded half-yearly.", "answer": "A = 10000(1.04)² = 10816; CI = 816"},
            {"question": "The population of a town is 20000. It increases at 4% per year. Find the population after 2 years.", "answer": "20000(1.04)² = 21632"},
            {"question": "A car costs ₹500000. It depreciates at 15% per year. Find its value after 2 years.", "answer": "500000(0.85)² = 361250"}
        ],
        "key_facts": [
            "Simple interest is calculated only on the principal.",
            "Compound interest is calculated on principal plus accumulated interest.",
            "For the same P, R, T: CI > SI (when T > 1 year).",
            "When compounded half-yearly, rate is halved and time is doubled.",
            "The CI formula can be used for population growth and depreciation.",
            "Compound interest leads to exponential growth."
        ],
        "enriched_topics": [
            {
                "topic": "Difference Between Simple and Compound Interest",
                "sub_topic": "Understanding the Growth Patterns",
                "detailed_content": "For the first year, SI and CI are always equal. The difference arises from the second year onwards because CI is calculated on the accumulated amount (principal + previous interest), while SI is always on the original principal. For 2 years, the difference is: CI − SI = P(R/100)². For example, on ₹10000 at 10% for 2 years: SI = 2000, CI = 2100, difference = 100 = 10000 × (10/100)². This difference grows with time and rate, demonstrating the power of compounding.",
                "key_concepts": ["SI vs CI", "difference formula", "compounding effect", "exponential growth", "first year equality"],
                "formulas": ["Difference (2 years) = P(R/100)²", "CI − SI for 2 years"],
                "examples": ["P=10000, R=10%, T=2: SI=2000, CI=2100, Diff=100", "P=5000, R=20%, T=2: SI=2000, CI=2200, Diff=200"],
                "experiment": "Compare SI and CI on ₹10000 at different rates (5%, 10%, 15%, 20%) for 2 years and observe the pattern in the difference."
            }
        ]
    },
    {
        "id": 5,
        "title": "Algebraic Expressions and Identities",
        "definitions": {
            "Algebraic Expression": "A combination of constants and variables connected by mathematical operations (+, −, ×, ÷).",
            "Term": "A part of an expression separated by + or − signs.",
            "Coefficient": "The numerical factor of a term (e.g., in 5x, 5 is the coefficient).",
            "Variable": "A symbol (usually a letter) that represents an unknown value.",
            "Constant": "A fixed value that does not change.",
            "Monomial": "An expression with one term (e.g., 3x, 5xy).",
            "Binomial": "An expression with two terms (e.g., x + y, 3a − 2b).",
            "Trinomial": "An expression with three terms (e.g., x² + 2x + 1).",
            "Polynomial": "An expression with one or more terms.",
            "Like Terms": "Terms with the same variables and powers (e.g., 3x and 5x)."
        },
        "key_concepts": {
            "addition_subtraction": "Only like terms can be added or subtracted.",
            "multiplication": "To multiply monomials, multiply coefficients and add exponents of same variables.",
            "distributive": "a(b + c) = ab + ac (distributive property).",
            "identity_1": "(a + b)² = a² + 2ab + b².",
            "identity_2": "(a − b)² = a² − 2ab + b².",
            "identity_3": "(a + b)(a − b) = a² − b² (difference of squares).",
            "identity_4": "(x + a)(x + b) = x² + (a + b)x + ab.",
            "degree": "The degree of a polynomial is the highest power of the variable.",
            "value": "To find the value of an expression, substitute the given values of variables."
        },
        "formulas": {
            "identity1": "(a + b)² = a² + 2ab + b²",
            "identity2": "(a − b)² = a² − 2ab + b²",
            "identity3": "(a + b)(a − b) = a² − b²",
            "identity4": "(x + a)(x + b) = x² + (a + b)x + ab",
            "identity5": "(a + b + c)² = a² + b² + c² + 2ab + 2bc + 2ca",
            "cube1": "(a + b)³ = a³ + 3a²b + 3ab² + b³",
            "cube2": "(a − b)³ = a³ − 3a²b + 3ab² − b³",
            "mult_mon": "xᵐ × xⁿ = xᵐ⁺ⁿ"
        },
        "worked_examples": [
            "Expand (2x + 3)²: = (2x)² + 2(2x)(3) + 3² = 4x² + 12x + 9.",
            "Expand (5x − 2)²: = (5x)² − 2(5x)(2) + 2² = 25x² − 20x + 4.",
            "Simplify (3x + 4)(3x − 4): = (3x)² − 4² = 9x² − 16.",
            "Expand (x + 3)(x + 5): = x² + (3+5)x + 3×5 = x² + 8x + 15.",
            "Find the value of (a + b)² when a = 2, b = 3: (2+3)² = 25.",
            "Multiply 3x² by 4x³: 3x² × 4x³ = 12x⁵."
        ],
        "exercises": [
            {"question": "Expand (x + 4)².", "answer": "x² + 8x + 16"},
            {"question": "Expand (2a − 3)².", "answer": "4a² − 12a + 9"},
            {"question": "Simplify (3x + 5)(3x − 5).", "answer": "9x² − 25"},
            {"question": "Expand (x + 2)(x + 7).", "answer": "x² + 9x + 14"},
            {"question": "Find the value of (a + b)² when a = 3, b = 4.", "answer": "(3+4)² = 49"},
            {"question": "Multiply 5x³ by 2x⁴.", "answer": "10x⁷"},
            {"question": "Simplify: 3x + 5x − 2x.", "answer": "6x"},
            {"question": "Add: (2x² + 3x − 1) + (x² − 2x + 4).", "answer": "3x² + x + 3"}
        ],
        "key_facts": [
            "Only like terms can be added or subtracted.",
            "Standard identities simplify algebraic calculations.",
            "The degree of a polynomial is the highest power of the variable.",
            "Monomials, binomials, and trinomials are types of polynomials.",
            "Coefficients are the numerical factors of terms.",
            "Identities are true for all values of the variables."
        ],
        "enriched_topics": [
            {
                "topic": "Standard Algebraic Identities and Their Applications",
                "sub_topic": "Using Identities for Quick Calculations",
                "detailed_content": "Standard algebraic identities are powerful tools for simplifying calculations. For example, to find 103², we can write it as (100 + 3)² = 100² + 2(100)(3) + 3² = 10000 + 600 + 9 = 10609. Similarly, 98² = (100 − 2)² = 10000 − 400 + 4 = 9604. The identity (a + b)(a − b) = a² − b² is useful for mental math: 51 × 49 = (50 + 1)(50 − 1) = 2500 − 1 = 2499. These identities save time and reduce errors in calculations.",
                "key_concepts": ["identities", "mental math", "simplification", "quick calculation", "applications"],
                "formulas": ["(a + b)² = a² + 2ab + b²", "(a − b)² = a² − 2ab + b²", "(a + b)(a − b) = a² − b²"],
                "examples": ["103² = (100+3)² = 10609", "98² = (100−2)² = 9604", "51 × 49 = (50+1)(50−1) = 2499"],
                "experiment": "Use identities to calculate 97², 104², 63 × 57, and 99 × 101 without a calculator."
            }
        ]
    },
    {
        "id": 6,
        "title": "Factorisation",
        "definitions": {
            "Factorisation": "The process of expressing an algebraic expression as a product of its factors.",
            "Factor": "A quantity that divides another quantity exactly.",
            "Common Factor": "A factor common to all terms of an expression.",
            "Prime Factor": "A factor that is a prime number.",
            "Perfect Square Trinomial": "A trinomial that is the square of a binomial (e.g., x² + 6x + 9 = (x+3)²).",
            "Difference of Squares": "An expression of the form a² − b², which factors as (a+b)(a−b).",
            "Quadratic Trinomial": "A trinomial of the form ax² + bx + c.",
            "Grouping": "A method of factorisation by grouping terms."
        },
        "key_concepts": {
            "common_factor": "Take out the HCF of all terms as a common factor.",
            "grouping": "Group terms to find common factors in each group.",
            "difference_squares": "a² − b² = (a + b)(a − b).",
            "perfect_square": "a² + 2ab + b² = (a + b)²; a² − 2ab + b² = (a − b)².",
            "quadratic": "To factorise x² + bx + c, find two numbers whose sum is b and product is c.",
            "splitting_middle": "For ax² + bx + c, split the middle term into two terms.",
            "identity_methods": "Use standard identities for factorisation.",
            "check": "Always verify by multiplying the factors to get the original expression."
        },
        "formulas": {
            "common": "ab + ac = a(b + c)",
            "diff_squares": "a² − b² = (a + b)(a − b)",
            "perfect_square1": "a² + 2ab + b² = (a + b)²",
            "perfect_square2": "a² − 2ab + b² = (a − b)²",
            "quadratic1": "x² + (a+b)x + ab = (x + a)(x + b)",
            "quadratic2": "ax² + bx + c (split middle term)",
            "cube_sum": "a³ + b³ = (a + b)(a² − ab + b²)",
            "cube_diff": "a³ − b³ = (a − b)(a² + ab + b²)"
        },
        "worked_examples": [
            "Factorise: 6x + 9 = 3(2x + 3).",
            "Factorise: x² − 16 = (x + 4)(x − 4).",
            "Factorise: x² + 6x + 9 = (x + 3)².",
            "Factorise: x² + 5x + 6 = (x + 2)(x + 3).",
            "Factorise: 2x² + 7x + 3 = (2x + 1)(x + 3).",
            "Factorise: a³ − 8 = (a − 2)(a² + 2a + 4)."
        ],
        "exercises": [
            {"question": "Factorise: 12x + 18.", "answer": "6(2x + 3)"},
            {"question": "Factorise: x² − 25.", "answer": "(x + 5)(x − 5)"},
            {"question": "Factorise: x² + 10x + 25.", "answer": "(x + 5)²"},
            {"question": "Factorise: x² + 7x + 12.", "answer": "(x + 3)(x + 4)"},
            {"question": "Factorise: 2x² + 5x + 3.", "answer": "(2x + 3)(x + 1)"},
            {"question": "Factorise: a² − 49.", "answer": "(a + 7)(a − 7)"},
            {"question": "Factorise: x² − 14x + 49.", "answer": "(x − 7)²"},
            {"question": "Factorise: 3x² − 12.", "answer": "3(x² − 4) = 3(x + 2)(x − 2)"}
        ],
        "key_facts": [
            "Factorisation is the reverse of multiplication.",
            "Always look for a common factor first.",
            "Difference of squares: a² − b² = (a + b)(a − b).",
            "Perfect square trinomials: a² ± 2ab + b² = (a ± b)².",
            "To factorise x² + bx + c, find two numbers with sum b and product c.",
            "Always verify factorisation by multiplying the factors."
        ],
        "enriched_topics": [
            {
                "topic": "Factorisation of Quadratic Trinomials",
                "sub_topic": "Splitting the Middle Term",
                "detailed_content": "To factorise a quadratic trinomial ax² + bx + c, we split the middle term bx into two terms whose coefficients multiply to ac and add to b. For example, to factorise 2x² + 7x + 3: ac = 2 × 3 = 6, and we need two numbers that multiply to 6 and add to 7. These are 6 and 1. So, 2x² + 7x + 3 = 2x² + 6x + x + 3 = 2x(x + 3) + 1(x + 3) = (2x + 1)(x + 3). This method works for all quadratic trinomials.",
                "key_concepts": ["quadratic", "splitting middle term", "ac method", "grouping", "factorisation"],
                "formulas": ["ax² + bx + c: find p, q such that p + q = b, pq = ac"],
                "examples": ["2x² + 7x + 3: split as 6x + x → (2x+1)(x+3)", "3x² + 10x + 8: split as 6x + 4x → (3x+4)(x+2)"],
                "experiment": "Factorise 6x² + 11x + 4 and 12x² + 7x − 10 by splitting the middle term."
            }
        ]
    },
    {
        "id": 7,
        "title": "Linear Equations in One Variable",
        "definitions": {
            "Equation": "A mathematical statement that two expressions are equal (contains an = sign).",
            "Linear Equation": "An equation where the highest power of the variable is 1.",
            "Variable": "A symbol (usually a letter) representing an unknown value.",
            "Solution": "The value of the variable that makes the equation true.",
            "LHS": "Left Hand Side of the equation (before the = sign).",
            "RHS": "Right Hand Side of the equation (after the = sign).",
            "Transposition": "Moving a term from one side of the equation to the other (changing its sign).",
            "Word Problem": "A problem stated in words that requires forming and solving an equation."
        },
        "key_concepts": {
            "balance": "An equation remains balanced if we perform the same operation on both sides.",
            "transposition_rule": "When a term is moved from one side to the other, its sign changes.",
            "solving_steps": "Simplify both sides, transpose variables to one side and constants to the other, then solve.",
            "verification": "Always substitute the solution back into the original equation to verify.",
            "word_problem_steps": "Read carefully, define the variable, form the equation, solve, and check.",
            "linear_form": "A linear equation in one variable has the form ax + b = 0.",
            "unique_solution": "A linear equation in one variable has exactly one solution.",
            "application": "Linear equations are used to solve real-world problems."
        },
        "formulas": {
            "general_form": "ax + b = 0",
            "solution": "x = −b/a",
            "transposition_add": "If x + a = b, then x = b − a",
            "transposition_sub": "If x − a = b, then x = b + a",
            "transposition_mult": "If ax = b, then x = b/a",
            "transposition_div": "If x/a = b, then x = ab"
        },
        "worked_examples": [
            "Solve: 2x + 5 = 13 → 2x = 8 → x = 4.",
            "Solve: 3x − 7 = 2x + 5 → x = 12.",
            "Solve: (x/2) + 3 = 7 → x/2 = 4 → x = 8.",
            "Solve: 5(x − 2) = 3(x + 4) → 5x − 10 = 3x + 12 → 2x = 22 → x = 11.",
            "The sum of two numbers is 45. One is 15 more than the other. Find the numbers: x + (x+15) = 45 → x = 15, numbers are 15 and 30.",
            "A number when multiplied by 4 and increased by 7 gives 27: 4x + 7 = 27 → x = 5."
        ],
        "exercises": [
            {"question": "Solve: 3x + 7 = 22.", "answer": "3x = 15 → x = 5"},
            {"question": "Solve: 5x − 3 = 2x + 12.", "answer": "3x = 15 → x = 5"},
            {"question": "Solve: (2x/3) = 8.", "answer": "2x = 24 → x = 12"},
            {"question": "Solve: 4(x + 3) = 28.", "answer": "x + 3 = 7 → x = 4"},
            {"question": "The sum of two consecutive numbers is 47. Find them.", "answer": "x + (x+1) = 47 → x = 23; numbers are 23 and 24"},
            {"question": "Solve: 2(3x − 1) = 5x + 4.", "answer": "6x − 2 = 5x + 4 → x = 6"},
            {"question": "If 7 times a number is 56, find the number.", "answer": "7x = 56 → x = 8"},
            {"question": "The perimeter of a rectangle is 50 cm. If the length is 15 cm, find the breadth.", "answer": "2(15 + b) = 50 → b = 10 cm"}
        ],
        "key_facts": [
            "A linear equation in one variable has exactly one solution.",
            "The equation remains balanced if the same operation is done on both sides.",
            "Transposition changes the sign of the term.",
            "Always verify the solution by substitution.",
            "Linear equations are used to solve many real-world problems.",
            "The general form is ax + b = 0."
        ],
        "enriched_topics": [
            {
                "topic": "Solving Linear Equations — Step by Step",
                "sub_topic": "Systematic Approach to Equation Solving",
                "detailed_content": "To solve a linear equation systematically: (1) Simplify both sides by removing brackets and combining like terms. (2) Transpose all variable terms to one side and constant terms to the other (changing signs). (3) Combine like terms. (4) Divide both sides by the coefficient of the variable. (5) Verify by substituting the solution back. For word problems: (1) Read carefully and identify the unknown. (2) Represent the unknown by a variable. (3) Form the equation from the given conditions. (4) Solve the equation. (5) Check if the answer makes sense.",
                "key_concepts": ["systematic solving", "transposition", "verification", "word problems", "step by step"],
                "formulas": ["ax + b = c → x = (c − b)/a"],
                "examples": ["3x + 5 = 20 → 3x = 15 → x = 5", "2(x − 3) = 4 → x − 3 = 2 → x = 5"],
                "experiment": "Solve 5(2x − 3) − 3(3x − 7) = 5 using the systematic approach and verify."
            }
        ]
    },
    {
        "id": 8,
        "title": "Mensuration — Area and Perimeter",
        "definitions": {
            "Perimeter": "The total length of the boundary of a closed figure.",
            "Area": "The amount of surface enclosed by a closed figure.",
            "Rectangle": "A quadrilateral with four right angles and opposite sides equal.",
            "Square": "A rectangle with all four sides equal.",
            "Triangle": "A three-sided polygon.",
            "Trapezium": "A quadrilateral with one pair of parallel sides.",
            "Parallelogram": "A quadrilateral with both pairs of opposite sides parallel.",
            "Rhombus": "A parallelogram with all four sides equal.",
            "Circle": "A set of points equidistant from a fixed point (centre).",
            "Radius": "The distance from the centre to any point on the circle."
        },
        "key_concepts": {
            "rectangle_perimeter": "Perimeter = 2(length + breadth).",
            "rectangle_area": "Area = length × breadth.",
            "square_perimeter": "Perimeter = 4 × side.",
            "square_area": "Area = side².",
            "triangle_area": "Area = ½ × base × height.",
            "parallelogram_area": "Area = base × height.",
            "trapezium_area": "Area = ½ × (sum of parallel sides) × height.",
            "rhombus_area": "Area = ½ × d₁ × d₂ (product of diagonals).",
            "circle_circumference": "Circumference = 2πr = πd.",
            "circle_area": "Area = πr²."
        },
        "formulas": {
            "rect_perimeter": "P = 2(l + b)",
            "rect_area": "A = l × b",
            "sq_perimeter": "P = 4s",
            "sq_area": "A = s²",
            "tri_area": "A = ½ × b × h",
            "para_area": "A = b × h",
            "trap_area": "A = ½ × (a + b) × h",
            "rhombus_area": "A = ½ × d₁ × d₂",
            "circle_circumference": "C = 2πr = πd",
            "circle_area": "A = πr²"
        },
        "worked_examples": [
            "Find the area of a rectangle with l = 12 cm, b = 8 cm: A = 12 × 8 = 96 cm².",
            "Find the perimeter of a square with side 7 cm: P = 4 × 7 = 28 cm.",
            "Find the area of a triangle with base 10 cm and height 6 cm: A = ½ × 10 × 6 = 30 cm².",
            "Find the area of a trapezium with parallel sides 8 cm and 12 cm, height 5 cm: A = ½ × (8+12) × 5 = 50 cm².",
            "Find the circumference of a circle with radius 7 cm: C = 2 × 22/7 × 7 = 44 cm.",
            "Find the area of a circle with radius 14 cm: A = 22/7 × 14² = 616 cm²."
        ],
        "exercises": [
            {"question": "Find the area of a rectangle with length 15 cm and breadth 10 cm.", "answer": "A = 15 × 10 = 150 cm²"},
            {"question": "Find the perimeter of a square with side 9 cm.", "answer": "P = 4 × 9 = 36 cm"},
            {"question": "Find the area of a triangle with base 12 cm and height 8 cm.", "answer": "A = ½ × 12 × 8 = 48 cm²"},
            {"question": "Find the area of a parallelogram with base 10 cm and height 6 cm.", "answer": "A = 10 × 6 = 60 cm²"},
            {"question": "Find the area of a trapezium with parallel sides 6 cm and 10 cm, height 4 cm.", "answer": "A = ½ × (6+10) × 4 = 32 cm²"},
            {"question": "Find the circumference of a circle with diameter 14 cm.", "answer": "C = π × 14 = 44 cm"},
            {"question": "Find the area of a circle with radius 21 cm.", "answer": "A = 22/7 × 21² = 1386 cm²"},
            {"question": "Find the area of a rhombus with diagonals 10 cm and 24 cm.", "answer": "A = ½ × 10 × 24 = 120 cm²"}
        ],
        "key_facts": [
            "Perimeter is the total length of the boundary.",
            "Area is the amount of surface enclosed.",
            "The area of a triangle is half the area of a parallelogram with the same base and height.",
            "The area of a trapezium is half the product of the sum of parallel sides and the height.",
            "The area of a rhombus is half the product of its diagonals.",
            "π (pi) ≈ 22/7 or 3.14159."
        ],
        "enriched_topics": [
            {
                "topic": "Area of Combined Figures",
                "sub_topic": "Finding Areas of Complex Shapes",
                "detailed_content": "To find the area of a combined (composite) figure, divide it into simpler shapes (rectangles, triangles, circles, etc.), find the area of each, and add or subtract as needed. For example, a figure made of a rectangle and a semicircle on top: find the area of the rectangle and the semicircle separately, then add them. For a figure with a hole (like a path around a garden), find the area of the outer figure and subtract the area of the inner figure. This technique is useful in real-world applications like finding the area of a garden with a path, or a room with a window.",
                "key_concepts": ["combined figures", "decomposition", "addition", "subtraction", "applications"],
                "formulas": ["Total Area = Sum of individual areas", "Area of path = Outer area − Inner area"],
                "examples": ["Rectangle + semicircle: A = lw + ½πr²", "Path around garden: A = (L+2w)(B+2w) − LB"],
                "experiment": "Find the area of a garden 30 m × 20 m with a 2 m wide path running inside along the boundary."
            }
        ]
    },
    {
        "id": 9,
        "title": "Mensuration — Volume and Surface Area of Solids",
        "definitions": {
            "Solid": "A three-dimensional figure that occupies space.",
            "Volume": "The amount of space occupied by a solid.",
            "Surface Area": "The total area of all the faces/surfaces of a solid.",
            "Cube": "A solid with 6 square faces, 12 edges, and 8 vertices.",
            "Cuboid": "A solid with 6 rectangular faces, 12 edges, and 8 vertices.",
            "Cylinder": "A solid with two circular bases and a curved surface.",
            "Cone": "A solid with a circular base and a curved surface tapering to a point (vertex).",
            "Sphere": "A solid where all points on the surface are equidistant from the centre.",
            "Hemisphere": "Half of a sphere.",
            "Edge": "A line segment where two faces meet."
        },
        "key_concepts": {
            "cube_volume": "Volume = side³.",
            "cube_sa": "Total SA = 6 × side²; Lateral SA = 4 × side².",
            "cuboid_volume": "Volume = length × breadth × height.",
            "cuboid_sa": "Total SA = 2(lb + bh + hl); Lateral SA = 2h(l + b).",
            "cylinder_volume": "Volume = πr²h.",
            "cylinder_sa": "Total SA = 2πr(r + h); Curved SA = 2πrh.",
            "cone_volume": "Volume = ⅓πr²h.",
            "cone_sa": "Total SA = πr(r + l); Curved SA = πrl (l = slant height).",
            "sphere_volume": "Volume = 4/3πr³.",
            "sphere_sa": "Surface Area = 4πr²."
        },
        "formulas": {
            "cube_vol": "V = a³",
            "cube_sa": "TSA = 6a²",
            "cube_lsa": "LSA = 4a²",
            "cuboid_vol": "V = l × b × h",
            "cuboid_sa": "TSA = 2(lb + bh + hl)",
            "cuboid_lsa": "LSA = 2h(l + b)",
            "cylinder_vol": "V = πr²h",
            "cylinder_csa": "CSA = 2πrh",
            "cylinder_sa": "TSA = 2πr(r + h)",
            "cone_vol": "V = ⅓πr²h",
            "cone_csa": "CSA = πrl",
            "cone_sa": "TSA = πr(r + l)",
            "sphere_vol": "V = 4/3πr³",
            "sphere_sa": "SA = 4πr²",
            "hemisphere_vol": "V = 2/3πr³",
            "hemisphere_sa": "TSA = 3πr²",
            "slant_height": "l = √(r² + h²)"
        },
        "worked_examples": [
            "Find the volume of a cube with side 5 cm: V = 5³ = 125 cm³.",
            "Find the TSA of a cuboid with l=10, b=5, h=4: TSA = 2(50 + 20 + 40) = 220 cm².",
            "Find the volume of a cylinder with r=7, h=10: V = 22/7 × 49 × 10 = 1540 cm³.",
            "Find the CSA of a cone with r=3, l=5: CSA = 22/7 × 3 × 5 = 47.14 cm².",
            "Find the volume of a sphere with r=6: V = 4/3 × 22/7 × 216 = 905.14 cm³.",
            "Find the volume of a hemisphere with r=7: V = 2/3 × 22/7 × 343 = 718.67 cm³."
        ],
        "exercises": [
            {"question": "Find the volume of a cube with side 6 cm.", "answer": "V = 6³ = 216 cm³"},
            {"question": "Find the TSA of a cuboid with l=8, b=6, h=4 cm.", "answer": "TSA = 2(48 + 24 + 32) = 208 cm²"},
            {"question": "Find the volume of a cylinder with r=7 cm and h=12 cm.", "answer": "V = 22/7 × 49 × 12 = 1848 cm³"},
            {"question": "Find the CSA of a cone with r=7 cm and l=10 cm.", "answer": "CSA = 22/7 × 7 × 10 = 220 cm²"},
            {"question": "Find the volume of a sphere with r=3.5 cm.", "answer": "V = 4/3 × 22/7 × 42.875 = 179.67 cm³"},
            {"question": "Find the volume of a hemisphere with r=14 cm.", "answer": "V = 2/3 × 22/7 × 2744 = 5749.33 cm³"},
            {"question": "Find the LSA of a cube with side 10 cm.", "answer": "LSA = 4 × 100 = 400 cm²"},
            {"question": "A cuboid has volume 240 cm³, length 8 cm, breadth 5 cm. Find its height.", "answer": "h = 240/(8×5) = 6 cm"}
        ],
        "key_facts": [
            "Volume measures the space occupied by a solid.",
            "Surface area is the total area of all faces.",
            "A cube has 6 equal square faces.",
            "The slant height of a cone: l = √(r² + h²).",
            "The volume of a cone is ⅓ of the volume of a cylinder with the same base and height.",
            "A sphere has the maximum volume for a given surface area."
        ],
        "enriched_topics": [
            {
                "topic": "Conversion of Solids and Combined Solids",
                "sub_topic": "Volume Conservation and Composite Shapes",
                "detailed_content": "When a solid is melted and recast into another shape, the volume remains constant. For example, if a metallic sphere is melted and recast into a cylinder, the volume of the sphere equals the volume of the cylinder. Combined solids (like a cylinder with a cone on top, or a hemisphere on a cylinder) are common in real life (test tubes, tents, buildings). To find the total surface area of a combined solid, we add the curved surface areas of the individual parts (excluding the base where they join). To find the volume, we add the volumes of all parts.",
                "key_concepts": ["volume conservation", "recasting", "combined solids", "CSA addition", "applications"],
                "formulas": ["V₁ = V₂ (when recasting)", "Total Volume = Sum of individual volumes"],
                "examples": ["Sphere → Cylinder: 4/3πr³ = πR²H", "Cylinder + Cone (tent): CSA = 2πrh + πrl"],
                "experiment": "A metallic sphere of radius 6 cm is melted and recast into a cylinder of radius 4 cm. Find the height of the cylinder."
            }
        ]
    },
    {
        "id": 10,
        "title": "Direct and Inverse Variations",
        "definitions": {
            "Direct Variation": "Two quantities vary directly if an increase in one causes a proportional increase in the other (x ∝ y).",
            "Inverse Variation": "Two quantities vary inversely if an increase in one causes a proportional decrease in the other (x ∝ 1/y).",
            "Constant of Variation": "The constant ratio (k) in direct variation or the constant product (k) in inverse variation.",
            "Proportion": "An equation stating that two ratios are equal.",
            "Unitary Method": "A method of finding the value of one unit first, then the required number of units.",
            "Time and Work": "A problem type involving the relationship between workers, time, and work done.",
            "Time and Distance": "A problem type involving the relationship between speed, time, and distance.",
            "Ratio": "A comparison of two quantities by division."
        },
        "key_concepts": {
            "direct_relation": "In direct variation, x/y = k (constant). If x increases, y increases proportionally.",
            "inverse_relation": "In inverse variation, xy = k (constant). If x increases, y decreases proportionally.",
            "direct_examples": "More articles cost more; more distance at same speed takes more time.",
            "inverse_examples": "More workers finish work in less time; more speed means less time for same distance.",
            "work_formula": "Work = Rate × Time; Man-days = constant for a given work.",
            "combined": "Some problems involve both direct and inverse variation (e.g., work ∝ men × time).",
            "solving": "Set up the proportion and solve for the unknown.",
            "application": "Direct and inverse variations are used in many real-world scenarios."
        },
        "formulas": {
            "direct": "x/y = k or x₁/y₁ = x₂/y₂",
            "inverse": "xy = k or x₁y₁ = x₂y₂",
            "work": "Work = Rate × Time",
            "man_days": "M₁D₁ = M₂D₂ (for same work)",
            "speed": "Speed = Distance/Time",
            "combined_work": "W ∝ M × D × H"
        },
        "worked_examples": [
            "If 5 books cost ₹200, find the cost of 8 books (direct): 5/200 = 8/x → x = 320.",
            "If 12 men can do a work in 15 days, how many days will 20 men take? (inverse): 12×15 = 20×d → d = 9.",
            "A car travels 150 km in 3 hours. How far in 5 hours? (direct): 150/3 = x/5 → x = 250 km.",
            "If 8 workers build a wall in 10 days, how many workers are needed to build it in 5 days? (inverse): 8×10 = w×5 → w = 16.",
            "If 4 pipes fill a tank in 6 hours, how long will 6 pipes take? (inverse): 4×6 = 6×t → t = 4 hours.",
            "The cost of 15 kg rice is ₹450. Find the cost of 25 kg (direct): 15/450 = 25/x → x = 750."
        ],
        "exercises": [
            {"question": "If 6 notebooks cost ₹180, find the cost of 10 notebooks.", "answer": "6/180 = 10/x → x = 300"},
            {"question": "15 men can complete a work in 20 days. How many days will 25 men take?", "answer": "15×20 = 25×d → d = 12 days"},
            {"question": "A car covers 240 km in 4 hours. How far will it cover in 7 hours?", "answer": "240/4 = x/7 → x = 420 km"},
            {"question": "If 10 pipes fill a tank in 8 hours, how long will 16 pipes take?", "answer": "10×8 = 16×t → t = 5 hours"},
            {"question": "5 kg of sugar costs ₹200. Find the cost of 12 kg.", "answer": "5/200 = 12/x → x = 480"},
            {"question": "18 workers can build a wall in 12 days. How many workers are needed to build it in 9 days?", "answer": "18×12 = w×9 → w = 24"},
            {"question": "A train travels 300 km in 5 hours. How long will it take to travel 480 km?", "answer": "300/5 = 480/t → t = 8 hours"},
            {"question": "If 4 oxen graze a field in 15 days, how many oxen will graze it in 10 days?", "answer": "4×15 = o×10 → o = 6"}
        ],
        "key_facts": [
            "In direct variation, the ratio x/y is constant.",
            "In inverse variation, the product xy is constant.",
            "Direct: both quantities increase or decrease together.",
            "Inverse: one increases while the other decreases.",
            "Man-days (M × D) is constant for a given amount of work.",
            "These concepts are widely used in everyday life."
        ],
        "enriched_topics": [
            {
                "topic": "Time, Work, and Wages",
                "sub_topic": "Combined Work Problems",
                "detailed_content": "In work problems, the amount of work done is directly proportional to the number of workers and the time they work. If A can do a work in 'a' days, A's 1 day's work = 1/a. If A and B work together, their combined 1 day's work = 1/a + 1/b. The time taken together = 1/(1/a + 1/b) = ab/(a+b). For example, if A can do a work in 10 days and B in 15 days, together they do 1/10 + 1/15 = 1/6 of the work in 1 day, so they finish in 6 days. Wages are distributed in the ratio of work done.",
                "key_concepts": ["work rate", "combined work", "1 day's work", "wages", "efficiency"],
                "formulas": ["1 day's work = 1/a", "Together: ab/(a+b) days", "Wages ∝ Work done"],
                "examples": ["A in 10 days, B in 15 days: together = 6 days", "A in 6, B in 12: together = 4 days"],
                "experiment": "A can do a work in 12 days. With B's help, they finish it in 8 days. In how many days can B alone do the work?"
            }
        ]
    },
    {
        "id": 11,
        "title": "Percentage, Profit, Loss and Discount",
        "definitions": {
            "Percentage": "A fraction with denominator 100, denoted by %.",
            "Profit": "When Selling Price (SP) > Cost Price (CP).",
            "Loss": "When Selling Price (SP) < Cost Price (CP).",
            "Cost Price (CP)": "The price at which an article is bought.",
            "Selling Price (SP)": "The price at which an article is sold.",
            "Marked Price (MP)": "The price marked on the article before discount.",
            "Discount": "A reduction given on the Marked Price (MP − SP).",
            "Overhead Expenses": "Additional costs like transport, repair, etc., added to CP."
        },
        "key_concepts": {
            "profit_formula": "Profit = SP − CP (when SP > CP).",
            "loss_formula": "Loss = CP − SP (when CP > SP).",
            "profit_percent": "Profit% = (Profit/CP) × 100.",
            "loss_percent": "Loss% = (Loss/CP) × 100.",
            "sp_from_cp": "SP = CP(1 + Profit%/100) or SP = CP(1 − Loss%/100).",
            "cp_from_sp": "CP = SP × 100/(100 + Profit%) or CP = SP × 100/(100 − Loss%).",
            "discount_formula": "Discount = MP − SP; Discount% = (Discount/MP) × 100.",
            "sp_from_mp": "SP = MP(1 − Discount%/100).",
            "overhead": "Total CP = Purchase CP + Overhead expenses."
        },
        "formulas": {
            "profit": "Profit = SP − CP",
            "loss": "Loss = CP − SP",
            "profit_percent": "Profit% = (Profit/CP) × 100",
            "loss_percent": "Loss% = (Loss/CP) × 100",
            "sp_profit": "SP = CP(100 + P%)/100",
            "sp_loss": "SP = CP(100 − L%)/100",
            "cp_profit": "CP = SP × 100/(100 + P%)",
            "cp_loss": "CP = SP × 100/(100 − L%)",
            "discount": "Discount = MP − SP",
            "discount_percent": "Discount% = (Discount/MP) × 100",
            "sp_from_mp": "SP = MP(100 − D%)/100"
        },
        "worked_examples": [
            "CP = ₹500, SP = ₹600. Profit = 600 − 500 = ₹100. Profit% = (100/500)×100 = 20%.",
            "CP = ₹800, SP = ₹720. Loss = 800 − 720 = ₹80. Loss% = (80/800)×100 = 10%.",
            "MP = ₹1000, Discount = 15%. SP = 1000 × (100−15)/100 = ₹850.",
            "SP = ₹540 at 20% profit. CP = 540 × 100/120 = ₹450.",
            "A shopkeeper buys for ₹400, spends ₹50 on transport, sells for ₹600. CP = 450, Profit = 150, Profit% = 33.33%.",
            "MP = ₹2000, SP = ₹1800. Discount = 200. Discount% = (200/2000)×100 = 10%."
        ],
        "exercises": [
            {"question": "CP = ₹600, SP = ₹750. Find profit and profit%.", "answer": "Profit = 150; Profit% = 25%"},
            {"question": "CP = ₹1200, SP = ₹1080. Find loss and loss%.", "answer": "Loss = 120; Loss% = 10%"},
            {"question": "MP = ₹1500, Discount = 20%. Find SP.", "answer": "SP = 1500 × 80/100 = ₹1200"},
            {"question": "SP = ₹900 at 12.5% profit. Find CP.", "answer": "CP = 900 × 100/112.5 = ₹800"},
            {"question": "A shopkeeper buys for ₹500, spends ₹50 on transport, sells for ₹700. Find profit%.", "answer": "CP = 550, Profit = 150, Profit% = 27.27%"},
            {"question": "MP = ₹2500, SP = ₹2200. Find discount%.", "answer": "Discount = 300; Discount% = 12%"},
            {"question": "Find SP if CP = ₹800 and profit = 15%.", "answer": "SP = 800 × 115/100 = ₹920"},
            {"question": "Find CP if SP = ₹630 and loss = 10%.", "answer": "CP = 630 × 100/90 = ₹700"}
        ],
        "key_facts": [
            "Profit occurs when SP > CP; Loss when SP < CP.",
            "Profit% and Loss% are always calculated on CP.",
            "Discount is always calculated on MP.",
            "Overhead expenses are added to CP.",
            "SP = CP + Profit or SP = CP − Loss.",
            "These concepts are essential for everyday shopping and business."
        ],
        "enriched_topics": [
            {
                "topic": "Successive Discounts and Combined Profit/Loss",
                "sub_topic": "Multiple Discounts and Overall Profit/Loss",
                "detailed_content": "When two successive discounts are given (e.g., 10% and 20%), they are NOT added. Instead, apply them one after the other. For MP = 1000, discounts 10% then 20%: after 10% discount, price = 900; after 20% discount, price = 900 × 0.8 = 720. The single equivalent discount = 28% (not 30%). Similarly, when two articles are sold at the same SP, one at x% profit and another at x% loss, there is always an overall loss of (x/10)² %. For example, selling two watches at ₹1000 each, one at 10% profit and another at 10% loss, results in a 1% overall loss.",
                "key_concepts": ["successive discounts", "equivalent discount", "combined profit/loss", "no net gain/loss trap"],
                "formulas": ["Equivalent discount = x + y − xy/100", "Overall loss% = (x/10)² when same SP"],
                "examples": ["10% + 20% = 28% (not 30%)", "10% profit + 10% loss = 1% loss"],
                "experiment": "Find the single equivalent discount for successive discounts of 20%, 10%, and 5% on MP = ₹2000."
            }
        ]
    },
    {
        "id": 12,
        "title": "Algebraic Fractions and Simplification",
        "definitions": {
            "Algebraic Fraction": "A fraction where the numerator and/or denominator are algebraic expressions.",
            "Numerator": "The top part of a fraction.",
            "Denominator": "The bottom part of a fraction (cannot be zero).",
            "Simplification": "Reducing a fraction to its lowest terms by cancelling common factors.",
            "LCM": "Least Common Multiple; the smallest common multiple of two or more expressions.",
            "HCF": "Highest Common Factor; the largest common factor of two or more expressions.",
            "Improper Fraction": "A fraction where the numerator has a higher degree than the denominator.",
            "Proper Fraction": "A fraction where the numerator has a lower degree than the denominator."
        },
        "key_concepts": {
            "simplification": "Factorise numerator and denominator, then cancel common factors.",
            "addition_subtraction": "Find LCM of denominators, convert to like fractions, then add/subtract numerators.",
            "multiplication": "Multiply numerators and denominators, then simplify.",
            "division": "Multiply by the reciprocal of the divisor.",
            "restriction": "The denominator cannot be zero; identify values that make it zero.",
            "factorisation": "Factorisation is key to simplifying algebraic fractions.",
            "common_denominator": "Use LCM to find a common denominator.",
            "check": "Always check the final answer for further simplification."
        },
        "formulas": {
            "simplify": "a/b = (a÷k)/(b÷k) where k = HCF(a, b)",
            "add": "a/b + c/d = (ad + bc)/bd",
            "sub": "a/b − c/d = (ad − bc)/bd",
            "mult": "a/b × c/d = ac/bd",
            "div": "a/b ÷ c/d = a/b × d/c = ad/bc",
            "reciprocal": "Reciprocal of a/b = b/a"
        },
        "worked_examples": [
            "Simplify: (x² − 4)/(x + 2) = (x+2)(x−2)/(x+2) = x − 2.",
            "Simplify: (6x²y)/(9xy²) = 2x/3y.",
            "Add: 1/x + 2/y = (y + 2x)/xy.",
            "Subtract: 3/a − 2/b = (3b − 2a)/ab.",
            "Multiply: (2x/3) × (9/4x) = 18x/12x = 3/2.",
            "Divide: (x²/y) ÷ (x/y²) = (x²/y) × (y²/x) = xy."
        ],
        "exercises": [
            {"question": "Simplify: (x² − 9)/(x + 3).", "answer": "(x+3)(x−3)/(x+3) = x − 3"},
            {"question": "Simplify: (12a²b)/(18ab²).", "answer": "2a/3b"},
            {"question": "Add: 2/x + 3/y.", "answer": "(2y + 3x)/xy"},
            {"question": "Subtract: 5/a − 3/b.", "answer": "(5b − 3a)/ab"},
            {"question": "Multiply: (3x/4) × (8/9x).", "answer": "24x/36x = 2/3"},
            {"question": "Divide: (a²/b) ÷ (a/b²).", "answer": "ab"},
            {"question": "Simplify: (x² − 4x + 4)/(x − 2).", "answer": "(x−2)²/(x−2) = x − 2"},
            {"question": "Simplify: (a² − b²)/(a + b).", "answer": "(a+b)(a−b)/(a+b) = a − b"}
        ],
        "key_facts": [
            "The denominator of a fraction cannot be zero.",
            "Factorisation is essential for simplifying algebraic fractions.",
            "To add/subtract, find the LCM of denominators.",
            "To divide, multiply by the reciprocal.",
            "Always simplify to the lowest terms.",
            "Check for restrictions (values that make denominator zero)."
        ],
        "enriched_topics": [
            {
                "topic": "Complex Algebraic Fractions",
                "sub_topic": "Nested Fractions and Advanced Simplification",
                "detailed_content": "Complex algebraic fractions have fractions in the numerator or denominator. To simplify, first simplify the numerator and denominator separately, then divide. For example, (1/x + 1/y)/(1/x − 1/y) = ((x+y)/xy)/((y−x)/xy) = (x+y)/(y−x). Another technique is to multiply numerator and denominator by the LCM of all small denominators. For instance, (1/a + 1/b)/(1/a − 1/b) × ab/ab = (b+a)/(b−a). These techniques are useful in higher mathematics and physics.",
                "key_concepts": ["complex fractions", "nested fractions", "LCM method", "simplification", "advanced"],
                "formulas": ["(1/x + 1/y)/(1/x − 1/y) = (x+y)/(y−x)"],
                "examples": ["(1/2 + 1/3)/(1/2 − 1/3) = (5/6)/(1/6) = 5", "(a/b + b/a)/(a/b − b/a) = (a²+b²)/(a²−b²)"],
                "experiment": "Simplify (1/(x+1) + 1/(x−1))/(1/(x+1) − 1/(x−1)) and verify for x = 2."
            }
        ]
    },
    {
        "id": 13,
        "title": "Geometry — Lines, Angles, and Triangles",
        "definitions": {
            "Point": "A precise location in space, represented by a dot.",
            "Line": "A straight path extending infinitely in both directions.",
            "Line Segment": "A part of a line with two endpoints.",
            "Ray": "A part of a line with one endpoint, extending infinitely in one direction.",
            "Angle": "The figure formed by two rays sharing a common endpoint (vertex).",
            "Acute Angle": "An angle less than 90°.",
            "Right Angle": "An angle equal to 90°.",
            "Obtuse Angle": "An angle greater than 90° but less than 180°.",
            "Straight Angle": "An angle equal to 180°.",
            "Reflex Angle": "An angle greater than 180° but less than 360°."
        },
        "key_concepts": {
            "complementary": "Two angles are complementary if their sum is 90°.",
            "supplementary": "Two angles are supplementary if their sum is 180°.",
            "vertically_opposite": "Vertically opposite angles are equal.",
            "parallel_lines": "Lines that never meet; corresponding and alternate angles are equal.",
            "transversal": "A line that intersects two or more lines.",
            "triangle_sum": "The sum of angles in a triangle is 180°.",
            "exterior_angle": "An exterior angle of a triangle equals the sum of the two opposite interior angles.",
            "triangle_types": "Triangles can be classified by sides (scalene, isosceles, equilateral) or angles (acute, right, obtuse).",
            "pythagoras": "In a right triangle, a² + b² = c² (c = hypotenuse).",
            "congruence": "Two triangles are congruent if they have the same shape and size (SSS, SAS, ASA, RHS)."
        },
        "formulas": {
            "angle_sum_triangle": "A + B + C = 180°",
            "exterior_angle": "Exterior angle = sum of two opposite interior angles",
            "pythagoras": "a² + b² = c²",
            "complementary": "A + B = 90°",
            "supplementary": "A + B = 180°",
            "angle_sum_quad": "Sum of angles in a quadrilateral = 360°",
            "isosceles": "Base angles of an isosceles triangle are equal",
            "equilateral": "Each angle of an equilateral triangle = 60°"
        },
        "worked_examples": [
            "In a triangle, two angles are 50° and 60°. Find the third: 180 − 50 − 60 = 70°.",
            "Find the complement of 35°: 90 − 35 = 55°.",
            "Find the supplement of 120°: 180 − 120 = 60°.",
            "In a right triangle, one acute angle is 30°. The other is 60° (90 − 30).",
            "Find the hypotenuse of a right triangle with legs 3 and 4: c = √(9+16) = 5.",
            "Two parallel lines are cut by a transversal. If one corresponding angle is 70°, the other is also 70°."
        ],
        "exercises": [
            {"question": "In a triangle, two angles are 45° and 75°. Find the third angle.", "answer": "180 − 45 − 75 = 60°"},
            {"question": "Find the complement of 42°.", "answer": "90 − 42 = 48°"},
            {"question": "Find the supplement of 135°.", "answer": "180 − 135 = 45°"},
            {"question": "In a right triangle, one angle is 90° and another is 45°. Find the third.", "answer": "180 − 90 − 45 = 45°"},
            {"question": "Find the hypotenuse of a right triangle with legs 6 and 8.", "answer": "c = √(36+64) = 10"},
            {"question": "Two angles are supplementary. If one is 110°, find the other.", "answer": "180 − 110 = 70°"},
            {"question": "Each angle of an equilateral triangle is?", "answer": "60°"},
            {"question": "The exterior angle of a triangle is 120°. If one opposite interior angle is 50°, find the other.", "answer": "120 − 50 = 70°"}
        ],
        "key_facts": [
            "The sum of angles in a triangle is always 180°.",
            "The sum of angles in a quadrilateral is 360°.",
            "Complementary angles add to 90°; supplementary angles add to 180°.",
            "Vertically opposite angles are equal.",
            "In a right triangle, the side opposite the right angle is the hypotenuse.",
            "Congruent triangles have the same shape and size."
        ],
        "enriched_topics": [
            {
                "topic": "Properties of Triangles and Congruence",
                "sub_topic": "Triangle Congruence Criteria",
                "detailed_content": "Two triangles are congruent if they have exactly the same shape and size. There are four main criteria: SSS (Side-Side-Side): all three sides equal; SAS (Side-Angle-Side): two sides and the included angle equal; ASA (Angle-Side-Angle): two angles and the included side equal; RHS (Right angle-Hypotenuse-Side): for right triangles, the hypotenuse and one side equal. Congruent triangles have equal corresponding sides and angles. This concept is fundamental in geometry and is used to prove many theorems.",
                "key_concepts": ["congruence", "SSS", "SAS", "ASA", "RHS"],
                "formulas": ["SSS, SAS, ASA, RHS criteria"],
                "examples": ["△ABC ≅ △DEF if AB=DE, BC=EF, AC=DF (SSS)", "Right triangles with hyp=5, side=3 are congruent (RHS)"],
                "experiment": "Draw two triangles with sides 3, 4, 5 cm. Are they congruent? Verify using SSS criterion."
            }
        ]
    },
    {
        "id": 14,
        "title": "Construction of Quadrilaterals and Symmetry",
        "definitions": {
            "Quadrilateral": "A polygon with four sides, four vertices, and four angles.",
            "Square": "A quadrilateral with all sides equal and all angles 90°.",
            "Rectangle": "A quadrilateral with opposite sides equal and all angles 90°.",
            "Parallelogram": "A quadrilateral with both pairs of opposite sides parallel and equal.",
            "Rhombus": "A parallelogram with all sides equal.",
            "Trapezium": "A quadrilateral with exactly one pair of parallel sides.",
            "Kite": "A quadrilateral with two pairs of adjacent equal sides.",
            "Symmetry": "A figure has symmetry if it can be mapped onto itself by a reflection or rotation.",
            "Line of Symmetry": "A line that divides a figure into two identical halves.",
            "Order of Rotational Symmetry": "The number of times a figure maps onto itself in a full 360° rotation."
        },
        "key_concepts": {
            "angle_sum_quad": "The sum of angles in a quadrilateral is 360°.",
            "parallelogram_props": "Opposite sides equal and parallel; opposite angles equal; diagonals bisect each other.",
            "rectangle_props": "All properties of parallelogram + diagonals are equal.",
            "rhombus_props": "All properties of parallelogram + all sides equal + diagonals perpendicular.",
            "square_props": "All properties of rectangle and rhombus.",
            "construction_steps": "Quadrilaterals can be constructed using ruler and compass with given measurements.",
            "line_symmetry": "Regular polygons have as many lines of symmetry as sides.",
            "rotational_symmetry": "A square has rotational symmetry of order 4; a rectangle has order 2.",
            "kite_props": "One diagonal is the perpendicular bisector of the other; one pair of opposite angles equal.",
            "trapezium_props": "One pair of parallel sides; base angles supplementary."
        },
        "formulas": {
            "quad_angle_sum": "A + B + C + D = 360°",
            "parallelogram_area": "A = base × height",
            "rhombus_area": "A = ½ × d₁ × d₂",
            "trapezium_area": "A = ½ × (a + b) × h",
            "regular_polygon_angle": "Each interior angle = (n−2)×180/n",
            "exterior_angle_regular": "Each exterior angle = 360/n",
            "diagonals_parallelogram": "Diagonals bisect each other",
            "rotational_order_square": "Order 4 (90° rotation)"
        },
        "worked_examples": [
            "In a quadrilateral, three angles are 80°, 100°, and 90°. Find the fourth: 360 − 270 = 90°.",
            "Find each angle of a regular hexagon: (6−2)×180/6 = 120°.",
            "Find the number of sides of a regular polygon with each exterior angle 45°: 360/45 = 8 sides.",
            "Area of a rhombus with diagonals 10 cm and 24 cm: ½ × 10 × 24 = 120 cm².",
            "Area of a trapezium with parallel sides 8 cm and 12 cm, height 5 cm: ½ × 20 × 5 = 50 cm².",
            "A square has rotational symmetry of order 4 (maps onto itself at 90°, 180°, 270°, 360°)."
        ],
        "exercises": [
            {"question": "In a quadrilateral, three angles are 70°, 110°, and 80°. Find the fourth.", "answer": "360 − 260 = 100°"},
            {"question": "Find each interior angle of a regular pentagon.", "answer": "(5−2)×180/5 = 108°"},
            {"question": "Find the number of sides of a regular polygon with each exterior angle 30°.", "answer": "360/30 = 12 sides"},
            {"question": "Find the area of a rhombus with diagonals 12 cm and 16 cm.", "answer": "½ × 12 × 16 = 96 cm²"},
            {"question": "Find the area of a trapezium with parallel sides 10 cm and 14 cm, height 6 cm.", "answer": "½ × 24 × 6 = 72 cm²"},
            {"question": "What is the order of rotational symmetry of a rectangle?", "answer": "2 (at 180° and 360°)"},
            {"question": "How many lines of symmetry does a square have?", "answer": "4"},
            {"question": "In a parallelogram, one angle is 70°. Find the other angles.", "answer": "70°, 110°, 110° (opposite angles equal, adjacent supplementary)"}
        ],
        "key_facts": [
            "The sum of angles in a quadrilateral is 360°.",
            "A square has 4 lines of symmetry and rotational symmetry of order 4.",
            "A rectangle has 2 lines of symmetry and rotational symmetry of order 2.",
            "The diagonals of a parallelogram bisect each other.",
            "The diagonals of a rhombus are perpendicular bisectors of each other.",
            "Regular polygons have equal sides and equal angles."
        ],
        "enriched_topics": [
            {
                "topic": "Symmetry in Nature and Art",
                "sub_topic": "Line and Rotational Symmetry in the Real World",
                "detailed_content": "Symmetry is found everywhere in nature and art. Butterflies, flowers, and snowflakes exhibit line symmetry. Stars, flowers, and wheels show rotational symmetry. In art and architecture, symmetry creates balance and beauty — consider the Taj Mahal (line symmetry) or a mandala (rotational symmetry). Regular polygons have the highest degree of symmetry: a regular n-gon has n lines of symmetry and rotational symmetry of order n. Understanding symmetry helps in design, crystallography, biology, and physics.",
                "key_concepts": ["line symmetry", "rotational symmetry", "regular polygons", "nature", "art"],
                "formulas": ["Regular n-gon: n lines of symmetry, order n rotational"],
                "examples": ["Butterfly: 1 line of symmetry", "Snowflake: 6 lines, order 6 rotational", "Taj Mahal: line symmetry"],
                "experiment": "Find 5 objects in your home with line symmetry and 5 with rotational symmetry. Draw their lines/order."
            }
        ]
    },
    {
        "id": 15,
        "title": "Data Handling and Statistics",
        "definitions": {
            "Data": "A collection of facts, such as numbers, words, or measurements.",
            "Raw Data": "Data in its original, unorganized form.",
            "Frequency": "The number of times a particular value occurs in a data set.",
            "Mean": "The average of a data set (sum of values / number of values).",
            "Median": "The middle value when data is arranged in order.",
            "Mode": "The value that occurs most frequently in a data set.",
            "Range": "The difference between the highest and lowest values.",
            "Bar Graph": "A graphical representation using rectangular bars.",
            "Histogram": "A bar graph for continuous data with no gaps between bars.",
            "Pie Chart": "A circular graph showing proportions of a whole."
        },
        "key_concepts": {
            "mean_formula": "Mean = (Sum of all values) / (Number of values).",
            "median_odd": "For odd number of values, median is the middle value.",
            "median_even": "For even number of values, median is the average of the two middle values.",
            "mode": "The most frequent value; a data set can have one, more than one, or no mode.",
            "range": "Range = Maximum value − Minimum value.",
            "grouped_data": "For grouped data, use class marks to find the mean.",
            "bar_graph": "Used for comparing discrete categories.",
            "histogram": "Used for continuous data; bars touch each other.",
            "pie_chart": "Shows how parts relate to the whole (360° total).",
            "probability": "Probability = (Favorable outcomes) / (Total outcomes)."
        },
        "formulas": {
            "mean": "Mean = Σx / n",
            "median_odd": "Median = value at position (n+1)/2",
            "median_even": "Median = (value at n/2 + value at n/2+1) / 2",
            "mode": "Most frequent value",
            "range": "Range = Max − Min",
            "grouped_mean": "Mean = Σ(f×x) / Σf",
            "pie_angle": "Angle = (Value/Total) × 360°",
            "probability": "P(E) = Favorable/Total"
        },
        "worked_examples": [
            "Find the mean of 5, 8, 10, 12, 15: (5+8+10+12+15)/5 = 50/5 = 10.",
            "Find the median of 3, 7, 9, 12, 15: middle value = 9.",
            "Find the median of 4, 6, 8, 10: (6+8)/2 = 7.",
            "Find the mode of 2, 3, 3, 5, 7, 3, 8: mode = 3 (appears 3 times).",
            "Find the range of 10, 25, 15, 30, 20: 30 − 10 = 20.",
            "In a pie chart, if 40% of people prefer tea, the angle = 40/100 × 360 = 144°."
        ],
        "exercises": [
            {"question": "Find the mean of 10, 15, 20, 25, 30.", "answer": "(10+15+20+25+30)/5 = 100/5 = 20"},
            {"question": "Find the median of 5, 8, 12, 15, 20, 25.", "answer": "(12+15)/2 = 13.5"},
            {"question": "Find the mode of 4, 6, 6, 8, 9, 6, 10.", "answer": "6 (appears 3 times)"},
            {"question": "Find the range of 12, 25, 18, 30, 22, 15.", "answer": "30 − 12 = 18"},
            {"question": "The mean of 4 numbers is 15. Three numbers are 10, 18, 20. Find the fourth.", "answer": "Total = 60; 4th = 60 − 48 = 12"},
            {"question": "In a pie chart, 25% prefer football. Find the angle.", "answer": "25/100 × 360 = 90°"},
            {"question": "Find the mean of 5, 10, 15, 20, 25, 30.", "answer": "105/6 = 17.5"},
            {"question": "A die is thrown. What is the probability of getting an even number?", "answer": "3/6 = 1/2"}
        ],
        "key_facts": [
            "The mean is affected by extreme values (outliers).",
            "The median is the middle value; it is not affected by outliers.",
            "The mode is the most frequent value; there can be more than one mode.",
            "The range is the simplest measure of spread.",
            "A pie chart's total angle is 360°.",
            "Probability ranges from 0 (impossible) to 1 (certain)."
        ],
        "enriched_topics": [
            {
                "topic": "Measures of Central Tendency — Choosing the Right One",
                "sub_topic": "Mean, Median, and Mode in Real Life",
                "detailed_content": "Choosing the right measure of central tendency depends on the data. The mean is best for symmetric data without outliers. The median is better for skewed data or data with outliers (e.g., income data). The mode is useful for categorical data (e.g., most popular color). For example, in a company where most earn ₹30,000 but the CEO earns ₹5,000,000, the mean salary is misleadingly high; the median gives a better picture. Understanding when to use each measure is crucial for accurate data interpretation.",
                "key_concepts": ["mean", "median", "mode", "outliers", "skewed data"],
                "formulas": ["Mean = Σx/n", "Median = middle value", "Mode = most frequent"],
                "examples": ["Income data: median is better than mean", "Test scores: mean is usually appropriate"],
                "experiment": "Collect the ages of 10 people in your family. Find mean, median, and mode. Which best represents the 'typical' age?"
            }
        ]
    },
    {
        "id": 16,
        "title": "Probability",
        "definitions": {
            "Probability": "A measure of the likelihood of an event occurring, ranging from 0 to 1.",
            "Event": "A set of outcomes of an experiment.",
            "Sample Space": "The set of all possible outcomes of an experiment.",
            "Favorable Outcome": "An outcome that satisfies the condition of the event.",
            "Certain Event": "An event that will definitely happen (probability = 1).",
            "Impossible Event": "An event that will never happen (probability = 0).",
            "Random Experiment": "An experiment whose outcome cannot be predicted with certainty.",
            "Equally Likely": "Outcomes that have the same probability of occurring.",
            "Complementary Event": "The event that an event does NOT occur (P(not E) = 1 − P(E)).",
            "Trial": "A single performance of a random experiment."
        },
        "key_concepts": {
            "probability_formula": "P(E) = (Number of favorable outcomes) / (Total number of outcomes).",
            "range": "0 ≤ P(E) ≤ 1 for any event E.",
            "certain": "P(certain event) = 1.",
            "impossible": "P(impossible event) = 0.",
            "complement": "P(not E) = 1 − P(E).",
            "sum_all": "The sum of probabilities of all outcomes in the sample space is 1.",
            "coin_toss": "A fair coin has P(head) = P(tail) = 1/2.",
            "die_roll": "A fair die has P(any number) = 1/6.",
            "card_draw": "A deck has 52 cards; P(any specific card) = 1/52.",
            "independent": "Events are independent if one does not affect the other."
        },
        "formulas": {
            "probability": "P(E) = n(E) / n(S)",
            "complement": "P(not E) = 1 − P(E)",
            "sum_prob": "Σ P(outcomes) = 1",
            "certain": "P(certain) = 1",
            "impossible": "P(impossible) = 0",
            "coin": "P(head) = 1/2, P(tail) = 1/2",
            "die": "P(any face) = 1/6",
            "card": "P(any card) = 1/52"
        },
        "worked_examples": [
            "A die is thrown. P(getting a 4) = 1/6.",
            "A coin is tossed. P(getting a head) = 1/2.",
            "A bag has 3 red and 5 blue balls. P(drawing red) = 3/8.",
            "A card is drawn from a deck. P(getting a king) = 4/52 = 1/13.",
            "P(getting an even number on a die) = 3/6 = 1/2 (outcomes: 2, 4, 6).",
            "P(not getting a 6 on a die) = 1 − 1/6 = 5/6."
        ],
        "exercises": [
            {"question": "A die is thrown. What is the probability of getting a 3?", "answer": "1/6"},
            {"question": "A coin is tossed. What is the probability of getting a tail?", "answer": "1/2"},
            {"question": "A bag has 4 red, 3 blue, and 3 green balls. P(drawing blue) = ?", "answer": "3/10"},
            {"question": "A card is drawn from a deck. P(getting a heart) = ?", "answer": "13/52 = 1/4"},
            {"question": "A die is thrown. P(getting an odd number) = ?", "answer": "3/6 = 1/2 (outcomes: 1, 3, 5)"},
            {"question": "P(not getting a 5 on a die) = ?", "answer": "1 − 1/6 = 5/6"},
            {"question": "A box has 10 bulbs, 2 of which are defective. P(drawing a good bulb) = ?", "answer": "8/10 = 4/5"},
            {"question": "What is the probability of getting a number greater than 4 on a die?", "answer": "2/6 = 1/3 (outcomes: 5, 6)"}
        ],
        "key_facts": [
            "Probability ranges from 0 (impossible) to 1 (certain).",
            "The sum of probabilities of all outcomes is 1.",
            "P(not E) = 1 − P(E).",
            "A fair coin has equal probability of head and tail.",
            "A fair die has equal probability for each face.",
            "Probability is used in weather forecasting, games, and risk assessment."
        ],
        "enriched_topics": [
            {
                "topic": "Experimental vs Theoretical Probability",
                "sub_topic": "Understanding the Difference",
                "detailed_content": "Theoretical probability is calculated using the formula P(E) = favorable/total, assuming all outcomes are equally likely. Experimental (empirical) probability is based on actual experiments: P(E) = (number of times E occurred) / (total number of trials). For example, the theoretical probability of getting a head is 1/2, but if you toss a coin 100 times and get 53 heads, the experimental probability is 53/100 = 0.53. As the number of trials increases, the experimental probability approaches the theoretical probability (Law of Large Numbers).",
                "key_concepts": ["theoretical probability", "experimental probability", "law of large numbers", "trials", "convergence"],
                "formulas": ["Theoretical: P(E) = n(E)/n(S)", "Experimental: P(E) = trials of E / total trials"],
                "examples": ["Theoretical P(head) = 1/2", "Experimental P(head) after 100 tosses = 53/100"],
                "experiment": "Toss a coin 50 times. Record heads and tails. Compare experimental probability with theoretical (1/2)."
            }
        ]
    }
]

metadata = {
    "board": "ICSE",
    "class": 8,
    "subject": "Mathematics",
    "textbook": "Concise Mathematics - 8 (Selina Publishers)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(chapters),
    "description": "Exhaustive chapter-level content with definitions, formulas, worked examples, exercises, and enriched topics for ICSE Class 8 Mathematics RAG system",
    "enriched_topics_added": len(chapters),
    "enrichment_date": "2026-12-03"
}

dataset = {"metadata": metadata, "chapters": chapters}

complete_path = f"{OUT}/icse_class8_mathematics_complete.json"
with open(complete_path, "w", encoding="utf-8") as f:
    json.dump(dataset, f, ensure_ascii=False, indent=2)

rag_rows = []
for ch in chapters:
    for term, defn in ch["definitions"].items():
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "definition", "term": term, "content": defn,
            "key_concepts": "; ".join(ch["key_concepts"].values()),
            "enriched_topic": ch["enriched_topics"][0]["topic"] if ch["enriched_topics"] else ""
        })
    for cid, cdesc in ch["key_concepts"].items():
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "key_concept", "term": cid, "content": cdesc,
            "key_concepts": "", "enriched_topic": ""
        })
    for fname, fexpr in ch.get("formulas", {}).items():
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "formula", "term": fname, "content": fexpr,
            "key_concepts": "", "enriched_topic": ""
        })
    for fig in ch.get("notable_figures", []):
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "notable_figure", "term": "", "content": fig,
            "key_concepts": "", "enriched_topic": ""
        })
    for ev in ch.get("important_events", []):
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "important_event", "term": "", "content": ev,
            "key_concepts": "", "enriched_topic": ""
        })
    for ex in ch["worked_examples"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "worked_example", "term": "", "content": ex,
            "key_concepts": "", "enriched_topic": ""
        })
    for q in ch["exercises"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "exercise", "term": q["question"], "content": q["answer"],
            "key_concepts": "", "enriched_topic": ""
        })
    for fact in ch["key_facts"]:
        rag_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "type": "key_fact", "term": "", "content": fact,
            "key_concepts": "", "enriched_topic": ""
        })

rag_path = f"{OUT}/icse_class8_mathematics_rag.csv"
with open(rag_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "type", "term", "content", "key_concepts", "enriched_topic"])
    w.writeheader()
    w.writerows(rag_rows)

enriched_rows = []
for ch in chapters:
    for et in ch["enriched_topics"]:
        enriched_rows.append({
            "chapter_id": ch["id"], "chapter_title": ch["title"],
            "topic": et["topic"], "sub_topic": et["sub_topic"],
            "detailed_content": et["detailed_content"],
            "key_concepts": "; ".join(et["key_concepts"]),
            "formulas": "; ".join(et["formulas"]),
            "examples": "; ".join(et["examples"]),
            "experiment": et["experiment"]
        })

enriched_path = f"{OUT}/icse_class8_mathematics_enriched_rag.csv"
with open(enriched_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

print(f"✓ Complete JSON: {complete_path} ({os.path.getsize(complete_path)} bytes)")
print(f"✓ RAG CSV: {rag_path} ({os.path.getsize(rag_path)} bytes, {len(rag_rows)} rows)")
print(f"✓ Enriched CSV: {enriched_path} ({os.path.getsize(enriched_path)} bytes, {len(enriched_rows)} rows)")
print(f"✓ Total chapters: {len(chapters)}")
