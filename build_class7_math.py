#!/usr/bin/env python3
"""
Build ICSE Class 7 Mathematics dataset in the same format as Class 6.
Generates:
  - class7/mathematics/icse_class7_mathematics_complete.json
  - class7/mathematics/icse_class7_mathematics_rag.csv
  - class7/mathematics/icse_class7_mathematics_enriched_rag.csv
"""
import json, csv, os
from pathlib import Path

OUT = Path("/opt/sandbox/workspace/icse-class6-datasets/class7/mathematics")
OUT.mkdir(parents=True, exist_ok=True)

# ============================================================
# CHAPTER DATA — ICSE Class 7 Mathematics (Concise Mathematics - Selina)
# ============================================================

CHAPTERS = [
    {
        "id": 1,
        "title": "Integers",
        "definitions": {
            "Integer": "A whole number that can be positive, negative, or zero. Integers: ..., -3, -2, -1, 0, 1, 2, 3, ... (denoted by Z).",
            "Positive Integer": "Integers greater than zero: 1, 2, 3, 4, ...",
            "Negative Integer": "Integers less than zero: -1, -2, -3, -4, ...",
            "Zero": "Neither positive nor negative. It is an integer.",
            "Additive Inverse": "The number that when added to a given number gives zero. Additive inverse of 5 is -5.",
            "Absolute Value": "The distance of a number from zero, always positive. |−5| = 5, |5| = 5.",
            "Successor": "The number obtained by adding 1. Successor of −3 is −2.",
            "Predecessor": "The number obtained by subtracting 1. Predecessor of −3 is −4."
        },
        "key_concepts": {
            "number_line": "Integers can be represented on a number line. Numbers increase to the right, decrease to the left.",
            "ordering": "On a number line, the number to the right is always greater. −2 > −5.",
            "addition_same_sign": "Add absolute values and keep the common sign. (−3) + (−5) = −8.",
            "addition_diff_sign": "Subtract smaller absolute value from larger and keep sign of larger. (−7) + 4 = −3.",
            "subtraction": "Subtracting a number = adding its additive inverse. 5 − (−3) = 5 + 3 = 8.",
            "multiplication_sign": "Positive × Positive = Positive; Negative × Negative = Positive; Positive × Negative = Negative.",
            "division_sign": "Same rules as multiplication. (−12) ÷ 3 = −4; (−12) ÷ (−3) = 4.",
            "properties": "Integers are closed under addition, subtraction, and multiplication (but not division).",
            "commutative": "Addition and multiplication are commutative: a + b = b + a, a × b = b × a.",
            "associative": "Addition and multiplication are associative: (a + b) + c = a + (b + c).",
            "distributive": "a × (b + c) = a × b + a × c."
        },
        "formulas": {
            "add_inverse": "a + (−a) = 0",
            "subtraction_rule": "a − b = a + (−b)",
            "mult_negative": "(−a) × (−b) = a × b",
            "mult_positive_negative": "a × (−b) = −(a × b)",
            "abs_value": "|a| = a if a ≥ 0; |a| = −a if a < 0"
        },
        "worked_examples": [
            "Evaluate: (−15) + 8 = −7.",
            "Evaluate: (−12) − (−5) = −12 + 5 = −7.",
            "Evaluate: (−6) × (−4) = 24.",
            "Evaluate: (−36) ÷ 9 = −4.",
            "Simplify: 5 × (−3) + 10 = −15 + 10 = −5.",
            "Find the absolute value: |−18| = 18."
        ],
        "exercises": [
            {"question": "What is the sum of −12 and 7?", "answer": "−12 + 7 = −5"},
            {"question": "Evaluate: (−8) × (−6).", "answer": "48"},
            {"question": "Find: (−48) ÷ (−8).", "answer": "6"},
            {"question": "Simplify: 15 + (−20) − (−5).", "answer": "15 − 20 + 5 = 0"},
            {"question": "What is the additive inverse of −15?", "answer": "15"},
            {"question": "Which is greater: −7 or −12?", "answer": "−7 (it is to the right on the number line)"},
            {"question": "Evaluate: (−3) × 4 × (−2).", "answer": "24"},
            {"question": "Find the predecessor of −100.", "answer": "−101"}
        ],
        "key_facts": [
            "The set of integers includes positive integers, negative integers, and zero.",
            "Zero is neither positive nor negative.",
            "The sum of an integer and its additive inverse is always zero.",
            "Product of two negative integers is positive.",
            "Product of a positive and a negative integer is negative.",
            "Integers are closed under addition, subtraction, and multiplication.",
            "Division of integers may not always give an integer.",
            "Absolute value is always non-negative."
        ],
        "enriched_topics": [
            {
                "topic": "Integer Operations on Number Line",
                "sub_topic": "Visualizing Addition and Subtraction",
                "detailed_content": "On a number line, adding a positive integer means moving to the right; adding a negative integer means moving to the left. Subtracting a positive integer means moving left; subtracting a negative integer means moving right. For example, to compute (−3) + 5, start at −3 and move 5 steps right to reach 2. To compute 4 − (−2), start at 4 and move 2 steps right (since subtracting a negative = adding positive) to reach 6.",
                "key_concepts": ["number line", "addition", "subtraction", "direction", "visualizing"],
                "formulas": ["a + b: move right by b", "a − b: move left by b", "a − (−b) = a + b"],
                "examples": ["(−3) + 5 = 2", "4 − (−2) = 6", "(−7) + (−3) = −10"],
                "experiment": "Draw a number line from −10 to 10. Practice computing sums and differences by moving left and right."
            },
            {
                "topic": "Properties of Integers",
                "sub_topic": "Closure, Commutative, Associative, Distributive",
                "detailed_content": "Integers have several important properties: (1) Closure — sum, difference, and product of two integers is always an integer. (2) Commutative — a + b = b + a and a × b = b × a (not true for subtraction and division). (3) Associative — (a + b) + c = a + (b + c) and (a × b) × c = a × (b × c). (4) Distributive — a × (b + c) = a × b + a × c. (5) Identity — 0 is the additive identity (a + 0 = a) and 1 is the multiplicative identity (a × 1 = a).",
                "key_concepts": ["closure", "commutative", "associative", "distributive", "identity", "additive identity", "multiplicative identity"],
                "formulas": ["a + 0 = a", "a × 1 = a", "a × (b + c) = a×b + a×c"],
                "examples": ["3 + 5 = 5 + 3 = 8", "(2 × 3) × 4 = 2 × (3 × 4) = 24", "5 × (2 + 3) = 5×2 + 5×3 = 25"],
                "experiment": "Verify the distributive property with a = 3, b = 4, c = 5: 3 × (4 + 5) = 3×4 + 3×5 = 27."
            }
        ]
    },
    {
        "id": 2,
        "title": "Rational Numbers",
        "definitions": {
            "Rational Number": "A number that can be expressed in the form p/q where p and q are integers and q ≠ 0. (denoted by Q).",
            "Numerator": "The top part of a fraction (p in p/q).",
            "Denominator": "The bottom part of a fraction (q in p/q). Must not be zero.",
            "Positive Rational Number": "Numerator and denominator have the same sign (both positive or both negative).",
            "Negative Rational Number": "Numerator and denominator have opposite signs.",
            "Standard Form": "A rational number in standard form has a positive denominator and the numerator and denominator have no common factor other than 1.",
            "Equivalent Rational Numbers": "Rational numbers that represent the same value. 1/2 = 2/4 = 3/6.",
            "Reciprocal": "The reciprocal of p/q is q/p. Product of a number and its reciprocal is 1.",
            "Additive Inverse": "The additive inverse of p/q is −p/q."
        },
        "key_concepts": {
            "every_integer_is_rational": "Every integer is a rational number (e.g., 5 = 5/1).",
            "comparison": "To compare, make denominators equal (LCM) then compare numerators.",
            "addition_same_denom": "a/c + b/c = (a + b)/c.",
            "addition_diff_denom": "Find LCM of denominators, convert, then add.",
            "subtraction": "a/b − c/d = (ad − bc)/(bd).",
            "multiplication": "a/b × c/d = (a × c)/(b × d).",
            "division": "a/b ÷ c/d = a/b × d/c = (a × d)/(b × c).",
            "closure": "Rational numbers are closed under addition, subtraction, multiplication, and division (except by zero).",
            "between_rationals": "Between any two rational numbers, there are infinitely many rational numbers.",
            "zero_rational": "0 is a rational number (0/1). It is neither positive nor negative."
        },
        "formulas": {
            "add": "a/b + c/d = (ad + bc)/(bd)",
            "subtract": "a/b − c/d = (ad − bc)/(bd)",
            "multiply": "a/b × c/d = (ac)/(bd)",
            "divide": "a/b ÷ c/d = (ad)/(bc)",
            "reciprocal": "Reciprocal of p/q = q/p",
            "standard_form": "Simplify by dividing numerator and denominator by their HCF"
        },
        "worked_examples": [
            "Add: 2/5 + 3/5 = 5/5 = 1.",
            "Add: 1/3 + 1/4 = 4/12 + 3/12 = 7/12.",
            "Multiply: 2/3 × 5/7 = 10/21.",
            "Divide: 3/4 ÷ 2/5 = 3/4 × 5/2 = 15/8.",
            "Find reciprocal of −5/8: −8/5.",
            "Simplify to standard form: 12/18 = 2/3 (divide by HCF 6)."
        ],
        "exercises": [
            {"question": "Add: 3/7 + 2/7.", "answer": "5/7"},
            {"question": "Add: 1/2 + 1/3.", "answer": "3/6 + 2/6 = 5/6"},
            {"question": "Multiply: 3/4 × 2/5.", "answer": "6/20 = 3/10"},
            {"question": "Divide: 5/6 ÷ 2/3.", "answer": "5/6 × 3/2 = 15/12 = 5/4"},
            {"question": "Find the reciprocal of 7/9.", "answer": "9/7"},
            {"question": "Is −3/5 a positive or negative rational number?", "answer": "Negative (numerator and denominator have opposite signs)"},
            {"question": "Write 24/36 in standard form.", "answer": "2/3 (divide by HCF 12)"},
            {"question": "Which is greater: 2/3 or 3/4?", "answer": "3/4 (8/12 > 6/12)"}
        ],
        "key_facts": [
            "A rational number is any number that can be written as p/q where q ≠ 0.",
            "Every integer is a rational number.",
            "The denominator of a rational number is never zero.",
            "A rational number is positive if numerator and denominator have the same sign.",
            "Between any two rational numbers, there are infinitely many rational numbers.",
            "Rational numbers are closed under +, −, ×, and ÷ (except ÷ by 0).",
            "The reciprocal of 0 does not exist.",
            "0 is the additive identity for rational numbers.",
            "1 is the multiplicative identity for rational numbers."
        ],
        "enriched_topics": [
            {
                "topic": "Rational Numbers on Number Line",
                "sub_topic": "Plotting and Comparing",
                "detailed_content": "Rational numbers can be plotted on a number line. Positive rationals are to the right of 0, negative rationals to the left. To plot 3/4, divide the segment from 0 to 1 into 4 equal parts and mark the 3rd point. To compare two rationals, convert them to equivalent fractions with the same denominator (LCM) and compare numerators. Between any two rational numbers, infinitely many rationals exist — find them by taking the average (midpoint).",
                "key_concepts": ["number line", "plotting", "comparison", "LCM", "midpoint", "density"],
                "formulas": ["midpoint = (a + b)/2", "LCM for common denominator"],
                "examples": ["3/4 is between 0 and 1", "Between 1/2 and 3/4: (1/2 + 3/4)/2 = 5/8"],
                "experiment": "Plot 1/2, 1/3, 2/3, 3/4 on a number line. Find a rational number between 1/3 and 1/2."
            }
        ]
    },
    {
        "id": 3,
        "title": "Fractions",
        "definitions": {
            "Fraction": "A number representing a part of a whole, written as numerator/denominator.",
            "Proper Fraction": "Numerator < Denominator (e.g., 3/5). Value is less than 1.",
            "Improper Fraction": "Numerator ≥ Denominator (e.g., 7/4). Value is greater than or equal to 1.",
            "Mixed Fraction": "A whole number and a proper fraction combined (e.g., 2 3/4).",
            "Equivalent Fractions": "Fractions that represent the same value (1/2 = 2/4 = 3/6).",
            "Simplest Form": "A fraction where numerator and denominator have no common factor other than 1.",
            "Reciprocal": "The reciprocal of a fraction is obtained by swapping numerator and denominator.",
            "Like Fractions": "Fractions with the same denominator.",
            "Unlike Fractions": "Fractions with different denominators."
        },
        "key_concepts": {
            "converting_mixed_to_improper": "2 3/4 = (2×4 + 3)/4 = 11/4.",
            "converting_improper_to_mixed": "11/4 = 2 3/4 (11 ÷ 4 = 2 remainder 3).",
            "addition_like": "Add numerators, keep denominator: 2/7 + 3/7 = 5/7.",
            "addition_unlike": "Find LCM, convert to like fractions, then add.",
            "subtraction": "Same as addition — make denominators same, then subtract.",
            "multiplication": "Multiply numerators and denominators: a/b × c/d = ac/bd.",
            "multiplication_mixed": "Convert to improper fraction first, then multiply.",
            "division": "Multiply by the reciprocal of the divisor.",
            "simplification": "Divide numerator and denominator by their HCF to get simplest form.",
            "fraction_of_number": "1/4 of 20 = 20/4 = 5."
        },
        "formulas": {
            "mixed_to_improper": "a b/c = (a×c + b)/c",
            "improper_to_mixed": "Divide numerator by denominator",
            "add_like": "a/c + b/c = (a+b)/c",
            "add_unlike": "a/b + c/d = (ad+bc)/(bd)",
            "multiply": "a/b × c/d = ac/bd",
            "divide": "a/b ÷ c/d = a/b × d/c",
            "reciprocal": "Reciprocal of a/b = b/a"
        },
        "worked_examples": [
            "Convert 3 2/5 to improper: (3×5 + 2)/5 = 17/5.",
            "Add: 2/3 + 1/4 = 8/12 + 3/12 = 11/12.",
            "Multiply: 3/4 × 2/5 = 6/20 = 3/10.",
            "Divide: 3/4 ÷ 2 = 3/4 × 1/2 = 3/8.",
            "Find 2/5 of 25: (2/5) × 25 = 10.",
            "Simplify: 18/24 = 3/4 (divide by HCF 6)."
        ],
        "exercises": [
            {"question": "Convert 4 3/7 to an improper fraction.", "answer": "(4×7 + 3)/7 = 31/7"},
            {"question": "Add: 3/8 + 1/4.", "answer": "3/8 + 2/8 = 5/8"},
            {"question": "Multiply: 5/6 × 3/10.", "answer": "15/60 = 1/4"},
            {"question": "Divide: 2/3 ÷ 4/5.", "answer": "2/3 × 5/4 = 10/12 = 5/6"},
            {"question": "Find 3/4 of 48.", "answer": "36"},
            {"question": "Simplify 20/30 to lowest terms.", "answer": "2/3"},
            {"question": "Which is greater: 3/5 or 5/8?", "answer": "3/5 = 24/40, 5/8 = 25/40 → 5/8 is greater"},
            {"question": "Subtract: 5/6 − 1/3.", "answer": "5/6 − 2/6 = 3/6 = 1/2"}
        ],
        "key_facts": [
            "A proper fraction is always less than 1.",
            "An improper fraction is greater than or equal to 1.",
            "A mixed fraction can be converted to an improper fraction and vice versa.",
            "To add or subtract unlike fractions, find the LCM of denominators.",
            "To multiply fractions, multiply numerators and denominators separately.",
            "To divide by a fraction, multiply by its reciprocal.",
            "The product of a fraction and its reciprocal is 1.",
            "Fractions can be simplified by dividing by the HCF."
        ],
        "enriched_topics": [
            {
                "topic": "Operations on Fractions",
                "sub_topic": "Step-by-Step Methods",
                "detailed_content": "Adding/Subtracting: For like fractions, add/subtract numerators and keep the denominator. For unlike fractions, find the LCM of denominators, convert each fraction, then add/subtract. Multiplication: Multiply numerators together and denominators together; simplify if needed. Division: Multiply the first fraction by the reciprocal of the second. For mixed numbers, always convert to improper fractions first.",
                "key_concepts": ["like fractions", "unlike fractions", "LCM", "reciprocal", "simplification"],
                "formulas": ["a/b + c/d = (ad+bc)/bd", "a/b × c/d = ac/bd", "a/b ÷ c/d = ad/bc"],
                "examples": ["2/3 + 1/5 = 10/15 + 3/15 = 13/15", "3/4 × 2/7 = 6/28 = 3/14"],
                "experiment": "Solve: 2 1/3 + 1 3/4. Convert to improper: 7/3 + 7/4 = 28/12 + 21/12 = 49/12 = 4 1/12."
            }
        ]
    },
    {
        "id": 4,
        "title": "Decimal Fractions (Decimals)",
        "definitions": {
            "Decimal": "A fraction whose denominator is a power of 10, written using a decimal point. E.g., 0.5 = 5/10.",
            "Decimal Point": "The dot that separates the whole number part from the fractional part.",
            "Place Value (Decimal)": "Tenths (1/10), Hundredths (1/100), Thousandths (1/1000), etc.",
            "Like Decimals": "Decimals with the same number of decimal places (0.5 and 0.7).",
            "Unlike Decimals": "Decimals with different numbers of decimal places (0.5 and 0.75).",
            "Terminating Decimal": "A decimal that ends (e.g., 0.25).",
            "Recurring Decimal": "A decimal in which a digit or group of digits repeats (e.g., 0.333... = 0.̄3)."
        },
        "key_concepts": {
            "decimal_to_fraction": "0.75 = 75/100 = 3/4.",
            "fraction_to_decimal": "3/4 = 0.75 (divide numerator by denominator).",
            "addition": "Align decimal points, add as whole numbers, place decimal point in answer.",
            "subtraction": "Align decimal points, subtract as whole numbers, place decimal point.",
            "multiplication_by_10": "0.25 × 10 = 2.5 (shift decimal right by 1).",
            "multiplication_by_100": "0.25 × 100 = 25 (shift decimal right by 2).",
            "multiplication_decimals": "Multiply as whole numbers, count total decimal places, place point.",
            "division_by_10": "2.5 ÷ 10 = 0.25 (shift decimal left by 1).",
            "division_decimals": "Convert divisor to whole number by shifting, then divide.",
            "comparison": "Compare digit by digit from left. 0.75 > 0.7."
        },
        "formulas": {
            "decimal_to_fraction": "0.35 = 35/100",
            "multiply_by_10": "shift decimal right 1 place",
            "multiply_by_100": "shift decimal right 2 places",
            "multiply_by_1000": "shift decimal right 3 places",
            "divide_by_10": "shift decimal left 1 place",
            "multiply_decimals": "count total decimal places in factors"
        },
        "worked_examples": [
            "Add: 3.5 + 2.75 = 6.25.",
            "Subtract: 5.8 − 2.35 = 3.45.",
            "Multiply: 0.4 × 0.3 = 0.12.",
            "Multiply: 2.5 × 100 = 250.",
            "Divide: 4.8 ÷ 2 = 2.4.",
            "Convert 3/8 to decimal: 3 ÷ 8 = 0.375."
        ],
        "exercises": [
            {"question": "Add: 4.5 + 3.25.", "answer": "7.75"},
            {"question": "Subtract: 8.6 − 3.75.", "answer": "4.85"},
            {"question": "Multiply: 0.6 × 0.5.", "answer": "0.30 = 0.3"},
            {"question": "Multiply: 3.2 × 1000.", "answer": "3200"},
            {"question": "Divide: 7.2 ÷ 4.", "answer": "1.8"},
            {"question": "Convert 5/8 to a decimal.", "answer": "0.625"},
            {"question": "Which is greater: 0.65 or 0.605?", "answer": "0.65"},
            {"question": "Divide: 6.4 ÷ 0.8.", "answer": "8"}
        ],
        "key_facts": [
            "Decimals are another way to write fractions with denominators of 10, 100, 1000, etc.",
            "The first decimal place is tenths, second is hundredths, third is thousandths.",
            "To add or subtract decimals, align the decimal points.",
            "When multiplying by 10, 100, 1000, shift the decimal point to the right.",
            "When dividing by 10, 100, 1000, shift the decimal point to the left.",
            "To multiply decimals, multiply as whole numbers and count total decimal places.",
            "To divide by a decimal, make the divisor a whole number first.",
            "Terminating decimals end; recurring decimals repeat."
        ],
        "enriched_topics": [
            {
                "topic": "Decimal Operations",
                "sub_topic": "Multiplication and Division Rules",
                "detailed_content": "Multiplying decimals: Multiply the numbers as if they were whole numbers, then count the total number of decimal places in both factors and place the decimal point in the product accordingly. Example: 0.3 × 0.4 = 0.12 (1 + 1 = 2 decimal places). Dividing by a decimal: Multiply both dividend and divisor by 10, 100, etc. to make the divisor a whole number, then divide. Example: 4.8 ÷ 0.6 = 48 ÷ 6 = 8.",
                "key_concepts": ["decimal places", "multiplication", "division", "shifting", "alignment"],
                "formulas": ["0.3 × 0.4 = 0.12 (2 decimal places)", "4.8 ÷ 0.6 = 48 ÷ 6 = 8"],
                "examples": ["0.25 × 0.4 = 0.10 = 0.1", "7.2 ÷ 0.3 = 72 ÷ 3 = 24"],
                "experiment": "Multiply 1.5 × 0.2 × 0.4 = 0.12. Count decimal places: 1 + 1 + 1 = 3 → 0.120 = 0.12."
            }
        ]
    },
    {
        "id": 5,
        "title": "Exponents (Powers)",
        "definitions": {
            "Exponent": "A number that indicates how many times a base is multiplied by itself. In aⁿ, n is the exponent.",
            "Base": "The number that is multiplied repeatedly. In 2³, 2 is the base.",
            "Power": "The result of raising a base to an exponent. 2³ = 8 is the power.",
            "Square": "A number raised to the power 2. 5² = 25.",
            "Cube": "A number raised to the power 3. 4³ = 64.",
            "Standard Form (Scientific Notation)": "A number written as a × 10ⁿ where 1 ≤ a < 10.",
            "Zero Exponent": "Any non-zero number raised to the power 0 equals 1. a⁰ = 1.",
            "Negative Exponent": "a⁻ⁿ = 1/aⁿ."
        },
        "key_concepts": {
            "laws_of_exponents": "aᵐ × aⁿ = aᵐ⁺ⁿ; aᵐ ÷ aⁿ = aᵐ⁻ⁿ; (aᵐ)ⁿ = aᵐⁿ; (ab)ⁿ = aⁿbⁿ; (a/b)ⁿ = aⁿ/bⁿ.",
            "zero_power": "a⁰ = 1 (for a ≠ 0).",
            "one_power": "a¹ = a.",
            "negative_power": "a⁻ⁿ = 1/aⁿ.",
            "power_of_power": "(aᵐ)ⁿ = aᵐⁿ.",
            "product_rule": "aᵐ × aⁿ = aᵐ⁺ⁿ.",
            "quotient_rule": "aᵐ ÷ aⁿ = aᵐ⁻ⁿ.",
            "scientific_notation": "Large numbers: 300000 = 3 × 10⁵. Small numbers: 0.003 = 3 × 10⁻³.",
            "comparing_powers": "To compare, express with same base or same exponent."
        },
        "formulas": {
            "product": "aᵐ × aⁿ = aᵐ⁺ⁿ",
            "quotient": "aᵐ ÷ aⁿ = aᵐ⁻ⁿ",
            "power_of_power": "(aᵐ)ⁿ = aᵐⁿ",
            "product_of_bases": "(ab)ⁿ = aⁿbⁿ",
            "quotient_of_bases": "(a/b)ⁿ = aⁿ/bⁿ",
            "zero": "a⁰ = 1",
            "negative": "a⁻ⁿ = 1/aⁿ",
            "scientific": "a × 10ⁿ where 1 ≤ a < 10"
        },
        "worked_examples": [
            "Simplify: 2³ × 2⁴ = 2⁷ = 128.",
            "Simplify: 5⁶ ÷ 5³ = 5³ = 125.",
            "Simplify: (3²)⁴ = 3⁸ = 6561.",
            "Evaluate: 2⁻³ = 1/2³ = 1/8.",
            "Write 64000 in standard form: 6.4 × 10⁴.",
            "Simplify: (2 × 3)⁴ = 2⁴ × 3⁴ = 16 × 81 = 1296."
        ],
        "exercises": [
            {"question": "Simplify: 3² × 3⁵.", "answer": "3⁷ = 2187"},
            {"question": "Simplify: 10⁸ ÷ 10⁵.", "answer": "10³ = 1000"},
            {"question": "Evaluate: (2³)².", "answer": "2⁶ = 64"},
            {"question": "Find the value: 5⁰ + 2⁰.", "answer": "1 + 1 = 2"},
            {"question": "Simplify: 2⁻⁴.", "answer": "1/16"},
            {"question": "Write 0.00072 in standard form.", "answer": "7.2 × 10⁻⁴"},
            {"question": "Simplify: (3 × 4)².", "answer": "12² = 144"},
            {"question": "Which is greater: 2⁵ or 5²?", "answer": "2⁵ = 32, 5² = 25 → 2⁵ is greater"}
        ],
        "key_facts": [
            "In aⁿ, a is the base and n is the exponent (power).",
            "aᵐ × aⁿ = aᵐ⁺ⁿ (product rule).",
            "aᵐ ÷ aⁿ = aᵐ⁻ⁿ (quotient rule).",
            "(aᵐ)ⁿ = aᵐⁿ (power of a power).",
            "Any non-zero number to the power 0 is 1.",
            "A negative exponent means reciprocal: a⁻ⁿ = 1/aⁿ.",
            "Standard form: a × 10ⁿ where 1 ≤ a < 10.",
            "2¹⁰ = 1024 (useful to remember)."
        ],
        "enriched_topics": [
            {
                "topic": "Laws of Exponents",
                "sub_topic": "All Five Rules with Examples",
                "detailed_content": "The five laws of exponents: (1) Product Rule: aᵐ × aⁿ = aᵐ⁺ⁿ. (2) Quotient Rule: aᵐ ÷ aⁿ = aᵐ⁻ⁿ. (3) Power of a Power: (aᵐ)ⁿ = aᵐⁿ. (4) Power of a Product: (ab)ⁿ = aⁿbⁿ. (5) Power of a Quotient: (a/b)ⁿ = aⁿ/bⁿ. These laws work for any real base (non-zero for division) and integer exponents. They simplify complex calculations and are essential for scientific notation.",
                "key_concepts": ["product rule", "quotient rule", "power of power", "power of product", "power of quotient"],
                "formulas": ["aᵐ × aⁿ = aᵐ⁺ⁿ", "aᵐ ÷ aⁿ = aᵐ⁻ⁿ", "(aᵐ)ⁿ = aᵐⁿ", "(ab)ⁿ = aⁿbⁿ", "(a/b)ⁿ = aⁿ/bⁿ"],
                "examples": ["2³ × 2⁵ = 2⁸ = 256", "(3²)³ = 3⁶ = 729", "(2×5)³ = 8 × 125 = 1000"],
                "experiment": "Simplify: (2³ × 3²)² = 2⁶ × 3⁴ = 64 × 81 = 5184."
            }
        ]
    },
    {
        "id": 6,
        "title": "Ratio and Proportion",
        "definitions": {
            "Ratio": "A comparison of two quantities of the same kind by division. Written as a:b or a/b.",
            "Proportion": "An equality of two ratios. a:b = c:d is written as a:b::c:d.",
            "Antecedent": "The first term in a ratio (a in a:b).",
            "Consequent": "The second term in a ratio (b in a:b).",
            "Unit Ratio": "A ratio where the consequent is 1.",
            "Continued Proportion": "Three quantities a, b, c are in continued proportion if a:b = b:c.",
            "Mean Proportional": "In a:b = b:c, b is the mean proportional. b² = ac.",
            "Fourth Proportional": "In a:b = c:d, d is the fourth proportional."
        },
        "key_concepts": {
            "ratio_simplified": "Simplify by dividing both terms by their HCF. 12:18 = 2:3.",
            "same_units": "Both quantities must be in the same units to form a ratio.",
            "proportion_check": "a:b = c:d if a×d = b×c (cross multiplication).",
            "sharing_in_ratio": "To share Rs P in ratio a:b, first part = aP/(a+b), second = bP/(a+b).",
            "continued_proportion": "a, b, c in continued proportion: b² = ac.",
            "ratio_multiplication": "Ratio can be multiplied or divided by same non-zero number.",
            "duplicate_ratio": "Duplicate ratio of a:b is a²:b².",
            "triplicate_ratio": "Triplicate ratio of a:b is a³:b³."
        },
        "formulas": {
            "ratio": "a:b = a/b",
            "proportion": "a:b = c:d ⟺ a×d = b×c",
            "sharing": "First = aP/(a+b), Second = bP/(a+b)",
            "mean_proportional": "b = √(ac)",
            "fourth_proportional": "d = bc/a",
            "continued_proportion": "b² = ac"
        },
        "worked_examples": [
            "Simplify 24:36 = 2:3 (divide by 12).",
            "Check if 2:3 = 8:12: 2×12 = 24, 3×8 = 24 → Yes, proportion.",
            "Share Rs 600 in ratio 2:3: First = 2×600/5 = 240, Second = 3×600/5 = 360.",
            "Find mean proportional of 4 and 9: √(4×9) = √36 = 6.",
            "If 3, x, 12 are in continued proportion, find x: x² = 3×12 = 36, x = 6.",
            "Ratio of 50 cm to 2 m: 50 cm : 200 cm = 1:4."
        ],
        "exercises": [
            {"question": "Simplify 45:60.", "answer": "3:4 (divide by 15)"},
            {"question": "Are 4:6 and 10:15 in proportion?", "answer": "4×15 = 60, 6×10 = 60 → Yes"},
            {"question": "Share Rs 800 in ratio 3:5.", "answer": "300 and 500"},
            {"question": "Find the fourth proportional to 3, 4, 9.", "answer": "4×9/3 = 12"},
            {"question": "Find mean proportional of 16 and 25.", "answer": "√(16×25) = 20"},
            {"question": "Ratio of 3 hours to 1 day.", "answer": "3:24 = 1:8"},
            {"question": "If 2, 6, x are in continued proportion, find x.", "answer": "6² = 2x → x = 18"},
            {"question": "Divide 120 in ratio 1:2:3.", "answer": "20, 40, 60"}
        ],
        "key_facts": [
            "A ratio compares two quantities of the same kind.",
            "Both quantities must be in the same units.",
            "A ratio is in simplest form when HCF of terms is 1.",
            "In proportion a:b = c:d, the product of extremes = product of means (a×d = b×c).",
            "Ratio can be scaled up or down by multiplying/dividing by same number.",
            "Continued proportion: a, b, c where b² = ac.",
            "Sharing in a ratio: divide total in parts proportional to the ratio."
        ],
        "enriched_topics": [
            {
                "topic": "Sharing in a Ratio",
                "sub_topic": "Dividing Quantities Proportionally",
                "detailed_content": "To share a quantity P in the ratio a:b:c, first find the sum of ratio terms (a+b+c). Then each share = (respective term / sum) × P. Example: Share Rs 1200 in ratio 2:3:5. Sum = 10. First = 2/10 × 1200 = 240, Second = 3/10 × 1200 = 360, Third = 5/10 × 1200 = 600. This method is used in splitting bills, distributing profits, mixing ingredients, etc.",
                "key_concepts": ["sharing", "proportional division", "ratio sum", "parts"],
                "formulas": ["Share = (term/sum) × Total"],
                "examples": ["Share 100 in 1:4 → 20 and 80", "Share 90 in 2:3:4 → 20, 30, 40"],
                "experiment": "Three friends invest Rs 2000, 3000, 5000 in a business. Profit of Rs 2000 is shared in ratio 2:3:5. Find each share."
            }
        ]
    },
    {
        "id": 7,
        "title": "Unitary Method (Including Time and Work)",
        "definitions": {
            "Unitary Method": "A method of finding the value of one unit first, then using it to find the value of required units.",
            "Cost Price (CP)": "The price at which an article is purchased.",
            "Selling Price (SP)": "The price at which an article is sold.",
            "Time and Work": "Problems relating the amount of work, number of workers, and time taken.",
            "Speed": "Distance covered per unit time. Speed = Distance/Time.",
            "Distance": "The length of the path travelled. Distance = Speed × Time.",
            "Time": "Duration of travel. Time = Distance/Speed."
        },
        "key_concepts": {
            "unitary_basic": "Find value of 1 unit, then multiply by required number. Cost of 5 pens = Rs 50 → 1 pen = Rs 10 → 8 pens = Rs 80.",
            "direct_variation": "When one quantity increases, the other increases proportionally (more items → more cost).",
            "inverse_variation": "When one quantity increases, the other decreases (more workers → less time).",
            "time_work_basic": "If A can do a work in 10 days, A's 1 day work = 1/10.",
            "combined_work": "If A does 1/10 and B does 1/15 per day, together = 1/10 + 1/15 = 1/6 → 6 days.",
            "speed_distance_time": "D = S × T, S = D/T, T = D/S.",
            "unit_conversion": "1 km/h = 5/18 m/s; 1 m/s = 18/5 km/h.",
            "average_speed": "Average speed = Total distance / Total time (not average of speeds)."
        },
        "formulas": {
            "unitary": "Value of n units = (Value of m units / m) × n",
            "speed": "S = D/T",
            "distance": "D = S × T",
            "time": "T = D/S",
            "kmh_to_ms": "x km/h = x × 5/18 m/s",
            "ms_to_kmh": "x m/s = x × 18/5 km/h",
            "work_per_day": "If work done in n days, 1 day work = 1/n",
            "combined_work": "1/A + 1/B = 1/T (together)"
        },
        "worked_examples": [
            "Cost of 12 books = Rs 360. Cost of 7 books = (360/12) × 7 = Rs 210.",
            "A car travels 240 km in 4 hours. Speed = 240/4 = 60 km/h.",
            "A train at 90 km/h. Speed in m/s = 90 × 5/18 = 25 m/s.",
            "A can do work in 12 days, B in 18 days. Together: 1/12 + 1/18 = 5/36 → 36/5 = 7.2 days.",
            "Distance covered at 60 km/h in 2.5 h = 60 × 2.5 = 150 km.",
            "15 men can do work in 20 days. 25 men: 15×20/25 = 12 days (inverse variation)."
        ],
        "exercises": [
            {"question": "Cost of 8 pencils is Rs 40. Find cost of 15 pencils.", "answer": "40/8 × 15 = Rs 75"},
            {"question": "A car covers 300 km in 5 hours. Find its speed.", "answer": "300/5 = 60 km/h"},
            {"question": "Convert 72 km/h to m/s.", "answer": "72 × 5/18 = 20 m/s"},
            {"question": "A can do a work in 10 days, B in 15 days. Together?", "answer": "1/10 + 1/15 = 1/6 → 6 days"},
            {"question": "Distance at 50 km/h for 3.5 hours?", "answer": "50 × 3.5 = 175 km"},
            {"question": "20 workers finish work in 30 days. 25 workers?", "answer": "20×30/25 = 24 days"},
            {"question": "A train travels 450 km at 75 km/h. Time taken?", "answer": "450/75 = 6 hours"},
            {"question": "If 6 books cost Rs 180, what is the cost of 10 books?", "answer": "180/6 × 10 = Rs 300"}
        ],
        "key_facts": [
            "Unitary method: find value of one unit first, then multiply.",
            "Direct variation: both quantities increase or decrease together.",
            "Inverse variation: one increases while the other decreases.",
            "Speed = Distance/Time; Distance = Speed × Time; Time = Distance/Speed.",
            "1 km/h = 5/18 m/s and 1 m/s = 18/5 km/h.",
            "If A can do work in n days, A's 1 day work = 1/n.",
            "Average speed = Total distance / Total time.",
            "More workers → less time (inverse variation)."
        ],
        "enriched_topics": [
            {
                "topic": "Time and Work",
                "sub_topic": "Combined Work and Efficiency",
                "detailed_content": "In time and work problems, if A can complete a work in 'a' days, A's 1 day work = 1/a. If B can do it in 'b' days, B's 1 day work = 1/b. Together, their 1 day work = 1/a + 1/b, and total time = ab/(a+b). If A is twice as efficient as B, A does twice the work in the same time. These problems use the concept of work rate and are a direct application of the unitary method and fractions.",
                "key_concepts": ["work rate", "combined work", "efficiency", "inverse variation"],
                "formulas": ["1 day work = 1/n", "Together: 1/a + 1/b = (a+b)/ab", "Time together = ab/(a+b)"],
                "examples": ["A in 6 days, B in 3 days → together 1/6+1/3 = 1/2 → 2 days", "A twice as efficient as B: A does 2 units, B does 1 unit per day"],
                "experiment": "A does work in 8 days, B in 12 days, C in 24 days. Together: 1/8+1/12+1/24 = 6/24 = 1/4 → 4 days."
            }
        ]
    },
    {
        "id": 8,
        "title": "Percent and Percentage",
        "definitions": {
            "Percent": "A fraction with denominator 100. x% = x/100. The word 'percent' means 'per hundred'.",
            "Percentage": "A way of expressing a number as a fraction of 100.",
            "Base": "The whole amount on which the percentage is calculated.",
            "Rate": "The percentage rate (e.g., 20% per annum for interest).",
            "Profit Percent": "Profit expressed as a percentage of Cost Price. Profit% = (Profit/CP) × 100.",
            "Loss Percent": "Loss expressed as a percentage of Cost Price. Loss% = (Loss/CP) × 100.",
            "Discount": "Reduction given on the Marked Price. Discount = MP − SP.",
            "Discount Percent": "Discount expressed as a percentage of MP. Discount% = (Discount/MP) × 100."
        },
        "key_concepts": {
            "percent_to_fraction": "25% = 25/100 = 1/4.",
            "fraction_to_percent": "3/5 = (3/5) × 100 = 60%.",
            "decimal_to_percent": "0.35 = 35%.",
            "percent_to_decimal": "40% = 0.40.",
            "profit": "Profit = SP − CP (when SP > CP).",
            "loss": "Loss = CP − SP (when CP > SP).",
            "profit_percent": "Profit% = (Profit/CP) × 100.",
            "loss_percent": "Loss% = (Loss/CP) × 100.",
            "discount": "Discount = MP − SP; Discount% = (Discount/MP) × 100.",
            "sp_from_profit": "SP = CP × (100 + Profit%)/100.",
            "cp_from_profit": "CP = SP × 100/(100 + Profit%)."
        },
        "formulas": {
            "percent": "x% = x/100",
            "profit": "Profit = SP − CP",
            "loss": "Loss = CP − SP",
            "profit_percent": "Profit% = (Profit/CP) × 100",
            "loss_percent": "Loss% = (Loss/CP) × 100",
            "discount": "Discount = MP − SP",
            "discount_percent": "Discount% = (Discount/MP) × 100",
            "sp_given_profit": "SP = CP(100+P%)/100",
            "cp_given_profit": "CP = 100×SP/(100+P%)"
        },
        "worked_examples": [
            "Convert 3/8 to percent: (3/8) × 100 = 37.5%.",
            "A shopkeeper buys for Rs 800 and sells for Rs 1000. Profit = 200, Profit% = (200/800)×100 = 25%.",
            "CP = Rs 500, Loss = 10%. Loss = 50, SP = 450.",
            "MP = Rs 1200, Discount = 15%. Discount = 180, SP = 1020.",
            "Find 20% of 250: (20/100) × 250 = 50.",
            "SP = Rs 900, Profit = 20%. CP = 900 × 100/120 = Rs 750."
        ],
        "exercises": [
            {"question": "Convert 2/5 to percent.", "answer": "40%"},
            {"question": "Find 15% of 400.", "answer": "60"},
            {"question": "CP = Rs 600, SP = Rs 720. Find profit%.", "answer": "Profit = 120, Profit% = 20%"},
            {"question": "CP = Rs 800, Loss = 15%. Find SP.", "answer": "Loss = 120, SP = 680"},
            {"question": "MP = Rs 2000, Discount = 20%. Find SP.", "answer": "Discount = 400, SP = 1600"},
            {"question": "Convert 0.08 to percent.", "answer": "8%"},
            {"question": "SP = Rs 1080, Profit = 8%. Find CP.", "answer": "CP = 1080 × 100/108 = 1000"},
            {"question": "What percent is 45 of 180?", "answer": "25%"}
        ],
        "key_facts": [
            "Percent means 'per hundred'. x% = x/100.",
            "Profit = SP − CP (when SP > CP).",
            "Loss = CP − SP (when CP > SP).",
            "Profit% and Loss% are always calculated on Cost Price.",
            "Discount is always calculated on Marked Price (MP).",
            "SP = MP − Discount.",
            "To convert fraction to percent, multiply by 100.",
            "To convert decimal to percent, multiply by 100."
        ],
        "enriched_topics": [
            {
                "topic": "Profit, Loss and Discount",
                "sub_topic": "Commercial Arithmetic Applications",
                "detailed_content": "In business, Profit = Selling Price − Cost Price. Profit% = (Profit/CP) × 100. Loss = Cost Price − Selling Price. Loss% = (Loss/CP) × 100. Marked Price (MP) is the listed price; Discount is the reduction from MP. SP = MP − Discount. Discount% = (Discount/MP) × 100. These concepts are essential for everyday shopping, business calculations, and understanding sales, markups, and markdowns.",
                "key_concepts": ["profit", "loss", "discount", "marked price", "cost price", "selling price"],
                "formulas": ["Profit = SP − CP", "Profit% = (Profit/CP)×100", "Discount = MP − SP", "SP = MP(1−D%)/100"],
                "examples": ["CP 500, SP 600 → Profit 100, Profit% 20%", "MP 1000, 20% discount → SP 800"],
                "experiment": "A shopkeeper marks goods 40% above CP and gives 10% discount. Find actual profit%. CP=100, MP=140, SP=126, Profit=26, Profit%=26%."
            }
        ]
    },
    {
        "id": 9,
        "title": "Profit, Loss and Discount",
        "definitions": {
            "Cost Price (CP)": "The price at which an article is bought.",
            "Selling Price (SP)": "The price at which an article is sold.",
            "Marked Price (MP)": "The price marked on the article (list price).",
            "Profit (Gain)": "When SP > CP. Profit = SP − CP.",
            "Loss": "When CP > SP. Loss = CP − SP.",
            "Discount": "Reduction given on Marked Price. Discount = MP − SP.",
            "Overhead Expenses": "Additional costs (transport, repair) added to CP.",
            "Net Cost Price": "CP + Overhead Expenses."
        },
        "key_concepts": {
            "profit_condition": "Profit occurs when SP > CP.",
            "loss_condition": "Loss occurs when CP > SP.",
            "profit_percent_cp": "Profit% is always on CP: (Profit/CP) × 100.",
            "loss_percent_cp": "Loss% is always on CP: (Loss/CP) × 100.",
            "discount_on_mp": "Discount is always on MP: (Discount/MP) × 100.",
            "sp_from_cp_profit": "SP = CP × (100 + P%)/100.",
            "sp_from_cp_loss": "SP = CP × (100 − L%)/100.",
            "cp_from_sp_profit": "CP = SP × 100/(100 + P%).",
            "cp_from_sp_loss": "CP = SP × 100/(100 − L%).",
            "overhead": "Total CP = Purchase CP + Overhead expenses."
        },
        "formulas": {
            "profit": "Profit = SP − CP",
            "loss": "Loss = CP − SP",
            "profit_percent": "Profit% = (Profit/CP) × 100",
            "loss_percent": "Loss% = (Loss/CP) × 100",
            "discount": "Discount = MP − SP",
            "discount_percent": "Discount% = (Discount/MP) × 100",
            "sp_profit": "SP = CP(100+P%)/100",
            "sp_loss": "SP = CP(100−L%)/100",
            "cp_profit": "CP = 100×SP/(100+P%)",
            "cp_loss": "CP = 100×SP/(100−L%)"
        },
        "worked_examples": [
            "CP = 400, SP = 500. Profit = 100, Profit% = 25%.",
            "CP = 600, SP = 480. Loss = 120, Loss% = 20%.",
            "MP = 1500, 10% discount. SP = 1500 − 150 = 1350.",
            "CP = 800, overhead 100, SP = 1000. Net CP = 900, Profit = 100, Profit% = 11.11%.",
            "SP = 900, 10% loss. CP = 900 × 100/90 = 1000.",
            "Mark up 20% then give 10% discount: CP=100, MP=120, SP=108, Profit=8%."
        ],
        "exercises": [
            {"question": "CP = 500, SP = 650. Find profit%.", "answer": "Profit = 150, Profit% = 30%"},
            {"question": "CP = 800, SP = 720. Find loss%.", "answer": "Loss = 80, Loss% = 10%"},
            {"question": "MP = 2500, 12% discount. Find SP.", "answer": "Discount = 300, SP = 2200"},
            {"question": "SP = 1100, 10% profit. Find CP.", "answer": "CP = 1100 × 100/110 = 1000"},
            {"question": "CP = 400, overhead 50, SP = 540. Find profit%.", "answer": "Net CP = 450, Profit = 90, Profit% = 20%"},
            {"question": "A book marked at 400 is sold for 360. Find discount%.", "answer": "Discount = 40, Discount% = 10%"},
            {"question": "SP = 720, 20% loss. Find CP.", "answer": "CP = 720 × 100/80 = 900"},
            {"question": "CP 600, mark up 25%, give 20% discount. Find SP and profit%.", "answer": "MP = 750, SP = 600, Profit = 0% (no profit no loss)"}
        ],
        "key_facts": [
            "Profit occurs when SP > CP; Loss when CP > SP.",
            "Profit% and Loss% are always calculated on CP.",
            "Discount is always calculated on MP.",
            "SP = MP − Discount.",
            "Overhead expenses are added to CP to get net CP.",
            "Mark up followed by discount may result in profit, loss, or no profit/loss.",
            "Successive discounts are not additive (10% then 20% ≠ 30%).",
            "To find CP from SP and profit%, use CP = 100×SP/(100+P%)."
        ],
        "enriched_topics": [
            {
                "topic": "Successive Discounts",
                "sub_topic": "Why They Are Not Additive",
                "detailed_content": "Successive discounts are applied one after another on the reduced price, not on the original price. A 10% discount followed by 20% discount is NOT equal to 30% discount. Example: MP = 1000. After 10% discount: 900. After 20% on 900: 720. Total discount = 280 = 28%, not 30%. The equivalent single discount = 100 − (0.9 × 0.8) × 100 = 28%.",
                "key_concepts": ["successive discount", "equivalent discount", "compound discount"],
                "formulas": ["Equivalent = 100 − (1−d1/100)(1−d2/100)×100"],
                "examples": ["10% then 20% → 28% equivalent", "20% then 10% → 28% equivalent"],
                "experiment": "MP = 1000. Apply 20% then 10%: 1000→800→720. Discount = 280 = 28%. Apply 10% then 20%: 1000→900→720. Same result!"
            }
        ]
    },
    {
        "id": 10,
        "title": "Simple Interest",
        "definitions": {
            "Principal (P)": "The initial sum of money borrowed or invested.",
            "Interest (I)": "The extra money paid for using someone's money.",
            "Simple Interest (SI)": "Interest calculated only on the principal. SI = (P × R × T)/100.",
            "Rate (R)": "The percentage of interest per annum (per year).",
            "Time (T)": "The duration for which money is borrowed/invested (in years).",
            "Amount (A)": "The total money after interest. A = P + I.",
            "Per Annum": "Per year (p.a.).",
            "Loan": "Money borrowed that must be repaid with interest."
        },
        "key_concepts": {
            "si_formula": "SI = (P × R × T)/100.",
            "amount": "A = P + SI = P(1 + RT/100).",
            "finding_p": "P = (100 × SI)/(R × T).",
            "finding_r": "R = (100 × SI)/(P × T).",
            "finding_t": "T = (100 × SI)/(P × R).",
            "time_in_months": "If time is in months, T = months/12.",
            "time_in_days": "If time is in days, T = days/365.",
            "double_money": "If money doubles in n years, R = 100/n %.",
            "simple_interest_constant": "SI is the same every year (unlike compound interest)."
        },
        "formulas": {
            "si": "SI = (P × R × T)/100",
            "amount": "A = P + SI",
            "principal": "P = 100×SI/(R×T)",
            "rate": "R = 100×SI/(P×T)",
            "time": "T = 100×SI/(P×R)",
            "months": "T = months/12",
            "days": "T = days/365"
        },
        "worked_examples": [
            "P = 5000, R = 8%, T = 3 years. SI = (5000×8×3)/100 = 1200. A = 6200.",
            "P = 2000, R = 10%, T = 2.5 years. SI = (2000×10×2.5)/100 = 500.",
            "SI = 600, P = 3000, R = 5%. T = (100×600)/(3000×5) = 4 years.",
            "P = 10000, R = 6%, T = 18 months = 1.5 years. SI = (10000×6×1.5)/100 = 900.",
            "Money doubles in 10 years. R = 100/10 = 10% p.a.",
            "P = 8000, A = 10400. SI = 2400. R = 12%, T = (100×2400)/(8000×12) = 2.5 years."
        ],
        "exercises": [
            {"question": "Find SI on Rs 4000 at 6% p.a. for 3 years.", "answer": "SI = (4000×6×3)/100 = 720"},
            {"question": "Find amount if P = 5000, R = 8%, T = 2 years.", "answer": "SI = 800, A = 5800"},
            {"question": "SI = 900, P = 3000, T = 3 years. Find R.", "answer": "R = (100×900)/(3000×3) = 10%"},
            {"question": "P = 6000, R = 5%, T = 9 months. Find SI.", "answer": "T = 9/12 = 0.75, SI = 225"},
            {"question": "In how many years will 8000 amount to 10000 at 5% p.a.?", "answer": "SI = 2000, T = (100×2000)/(8000×5) = 5 years"},
            {"question": "At what rate will 2000 double in 8 years?", "answer": "R = 100/8 = 12.5%"},
            {"question": "Find SI on 12000 at 7.5% for 2 years.", "answer": "SI = (12000×7.5×2)/100 = 1800"},
            {"question": "A sum amounts to 4400 in 2 years at 10% p.a. Find the sum.", "answer": "A = P(1+RT/100) → 4400 = P(1.2) → P = 3666.67"}
        ],
        "key_facts": [
            "Simple Interest = (P × R × T)/100.",
            "Amount = Principal + Simple Interest.",
            "Rate is always per annum (per year) unless stated otherwise.",
            "Time must be in years (convert months by dividing by 12).",
            "Simple interest is the same every year.",
            "If money doubles in n years, rate = 100/n %.",
            "If money triples in n years, rate = 200/n %.",
            "SI is calculated only on the original principal (not on accumulated interest)."
        ],
        "enriched_topics": [
            {
                "topic": "Simple Interest Applications",
                "sub_topic": "Finding P, R, T, and Real-World Scenarios",
                "detailed_content": "Simple interest is used in banking, loans, and investments. The formula SI = (P×R×T)/100 can be rearranged to find any unknown: P = 100×SI/(R×T), R = 100×SI/(P×T), T = 100×SI/(P×R). Real-world applications: calculating interest on savings, loan repayments, and comparing different interest rates. Key insight: if a sum doubles in n years at simple interest, the rate is 100/n %; if it triples, rate is 200/n %.",
                "key_concepts": ["principal", "rate", "time", "amount", "doubling", "banking"],
                "formulas": ["SI = PRT/100", "A = P + SI", "R = 100/n for doubling"],
                "examples": ["Doubles in 5 years → R = 20%", "Triples in 10 years → R = 20%"],
                "experiment": "Deposit 10000 at 8% p.a. SI for 1 year = 800, 2 years = 1600, 3 years = 2400. Same interest each year."
            }
        ]
    },
    {
        "id": 11,
        "title": "Speed, Distance and Time",
        "definitions": {
            "Speed": "The distance covered per unit time. Speed = Distance/Time.",
            "Distance": "The total length of the path travelled. Distance = Speed × Time.",
            "Time": "The duration of travel. Time = Distance/Speed.",
            "Uniform Speed": "Speed that does not change (constant speed).",
            "Variable Speed": "Speed that changes over time.",
            "Average Speed": "Total distance divided by total time. Not the average of speeds.",
            "Relative Speed": "Speed of one object relative to another.",
            "Kilometre per hour (km/h)": "A common unit of speed. 1 km/h = 5/18 m/s."
        },
        "key_concepts": {
            "speed_formula": "Speed = Distance/Time.",
            "distance_formula": "Distance = Speed × Time.",
            "time_formula": "Time = Distance/Speed.",
            "kmh_to_ms": "x km/h = x × 5/18 m/s.",
            "ms_to_kmh": "x m/s = x × 18/5 km/h.",
            "average_speed": "Average speed = Total distance / Total time.",
            "relative_same_direction": "Relative speed = |v1 − v2| (same direction).",
            "relative_opposite_direction": "Relative speed = v1 + v2 (opposite direction).",
            "train_crossing": "Time to cross a pole = Length of train / Speed.",
            "unit_consistency": "Ensure distance and time units are consistent (km & h, or m & s)."
        },
        "formulas": {
            "speed": "S = D/T",
            "distance": "D = S × T",
            "time": "T = D/S",
            "kmh_to_ms": "x km/h = x × 5/18 m/s",
            "ms_to_kmh": "x m/s = x × 18/5 km/h",
            "avg_speed": "Avg S = Total D / Total T",
            "relative_same": "S_rel = |v1 − v2|",
            "relative_opposite": "S_rel = v1 + v2"
        },
        "worked_examples": [
            "A car travels 150 km in 3 hours. Speed = 150/3 = 50 km/h.",
            "Convert 72 km/h to m/s: 72 × 5/18 = 20 m/s.",
            "A train at 60 km/h covers distance in 2.5 h. D = 60 × 2.5 = 150 km.",
            "A bike travels 100 m/s. In km/h: 100 × 18/5 = 360 km/h.",
            "Two cars move in same direction at 60 and 40 km/h. Relative speed = 20 km/h.",
            "Two cars move in opposite directions at 50 and 70 km/h. Relative speed = 120 km/h."
        ],
        "exercises": [
            {"question": "A car covers 240 km in 4 hours. Find speed.", "answer": "240/4 = 60 km/h"},
            {"question": "Convert 90 km/h to m/s.", "answer": "90 × 5/18 = 25 m/s"},
            {"question": "A train travels at 80 km/h for 3.5 hours. Distance?", "answer": "80 × 3.5 = 280 km"},
            {"question": "Convert 15 m/s to km/h.", "answer": "15 × 18/5 = 54 km/h"},
            {"question": "Two trains move in same direction at 80 and 60 km/h. Relative speed?", "answer": "80 − 60 = 20 km/h"},
            {"question": "Two trains move in opposite directions at 50 and 70 km/h. Relative speed?", "answer": "50 + 70 = 120 km/h"},
            {"question": "A cyclist covers 30 km in 2 hours. Find speed in m/s.", "answer": "15 km/h = 15 × 5/18 = 4.17 m/s"},
            {"question": "Time to cover 450 km at 75 km/h?", "answer": "450/75 = 6 hours"}
        ],
        "key_facts": [
            "Speed = Distance/Time; Distance = Speed × Time; Time = Distance/Speed.",
            "1 km/h = 5/18 m/s and 1 m/s = 18/5 km/h.",
            "Average speed = Total distance / Total time (not average of individual speeds).",
            "For objects in the same direction, relative speed = difference of speeds.",
            "For objects in opposite directions, relative speed = sum of speeds.",
            "Always ensure consistent units (km with h, or m with s).",
            "A train crossing a pole takes time = length/speed.",
            "A train crossing a bridge takes time = (length of train + length of bridge)/speed."
        ],
        "enriched_topics": [
            {
                "topic": "Relative Speed",
                "sub_topic": "Objects Moving Together or Opposite",
                "detailed_content": "Relative speed is the speed of one object as observed from another. When two objects move in the same direction, relative speed = |v1 − v2|. When they move in opposite directions, relative speed = v1 + v2. Applications: two trains crossing each other, a car overtaking another, a boat in a stream (upstream/downstream). For trains crossing: time = (sum of lengths) / relative speed.",
                "key_concepts": ["relative speed", "same direction", "opposite direction", "trains", "boats"],
                "formulas": ["Same direction: |v1 − v2|", "Opposite: v1 + v2", "Train crossing: (L1+L2)/S_rel"],
                "examples": ["Two cars at 60 and 40 km/h same direction → 20 km/h", "Opposite → 100 km/h"],
                "experiment": "Two trains 100m and 150m long move in opposite directions at 36 and 54 km/h. Relative speed = 90 km/h = 25 m/s. Time = 250/25 = 10 s."
            }
        ]
    },
    {
        "id": 12,
        "title": "Fundamental Concepts (Algebra)",
        "definitions": {
            "Variable": "A symbol (usually a letter) that represents a value that can change. E.g., x, y, a, b.",
            "Constant": "A fixed value that does not change. E.g., 5, −3, 10.",
            "Coefficient": "The numerical factor of a term. In 5x, 5 is the coefficient.",
            "Term": "A single number, variable, or product of numbers and variables. E.g., 3x, 7, −2y.",
            "Expression": "A combination of terms with operations. E.g., 3x + 5, 2a − 3b.",
            "Equation": "A statement that two expressions are equal. E.g., 2x + 3 = 11.",
            "Monomial": "An expression with one term. E.g., 5x, −3ab.",
            "Binomial": "An expression with two terms. E.g., 3x + 2, a − b.",
            "Trinomial": "An expression with three terms. E.g., x² + 2x + 1.",
            "Polynomial": "An expression with one or more terms."
        },
        "key_concepts": {
            "like_terms": "Terms with the same variables and powers. 3x and 5x are like terms. 3x and 3y are unlike.",
            "adding_like": "Add coefficients of like terms. 3x + 5x = 8x.",
            "subtracting_like": "Subtract coefficients of like terms. 7y − 3y = 4y.",
            "cannot_add_unlike": "Unlike terms cannot be combined. 3x + 5y stays as 3x + 5y.",
            "multiplication": "Multiply coefficients and add exponents of same variables. 3x × 4x = 12x².",
            "substitution": "Replace variable with a number to find value. If x = 2, then 3x + 1 = 7.",
            "degree": "The highest power of the variable. Degree of 3x² + 2x + 1 is 2.",
            "identity": "An equation true for all values. (a+b)² = a² + 2ab + b²."
        },
        "formulas": {
            "add_like": "ax + bx = (a+b)x",
            "subtract_like": "ax − bx = (a−b)x",
            "multiply": "ax × bx = abx²",
            "substitution": "Replace variable with value",
            "distributive": "a(b + c) = ab + ac"
        },
        "worked_examples": [
            "Simplify: 5x + 3x − 2x = 6x.",
            "Simplify: 4a + 3b − 2a + b = 2a + 4b.",
            "Multiply: 3x × 4y = 12xy.",
            "Multiply: 2x² × 3x = 6x³.",
            "If x = 3, find 2x + 5: 2(3) + 5 = 11.",
            "Expand: 3(x + 4) = 3x + 12."
        ],
        "exercises": [
            {"question": "Simplify: 7x + 4x − 3x.", "answer": "8x"},
            {"question": "Simplify: 5a + 3b − 2a + 4b.", "answer": "3a + 7b"},
            {"question": "Multiply: 4x × 5y.", "answer": "20xy"},
            {"question": "If x = 4, find 3x − 2.", "answer": "3(4) − 2 = 10"},
            {"question": "Expand: 2(x + 5).", "answer": "2x + 10"},
            {"question": "Classify: 3x² + 2x + 1 (monomial, binomial, trinomial).", "answer": "Trinomial"},
            {"question": "Find the coefficient of x in 7x.", "answer": "7"},
            {"question": "Simplify: 6a − 3a + 2a.", "answer": "5a"}
        ],
        "key_facts": [
            "A variable can take any value; a constant has a fixed value.",
            "Like terms have the same variables with the same powers.",
            "Only like terms can be added or subtracted.",
            "Unlike terms remain separate in an expression.",
            "The coefficient is the numerical factor of a term.",
            "Degree of an expression is the highest power of the variable.",
            "Monomial = 1 term, Binomial = 2 terms, Trinomial = 3 terms.",
            "Substitution means replacing a variable with a number."
        ],
        "enriched_topics": [
            {
                "topic": "Operations on Algebraic Expressions",
                "sub_topic": "Addition, Subtraction, and Multiplication",
                "detailed_content": "Algebraic expressions are operated on like numbers. Addition/Subtraction: Only like terms can be combined by adding/subtracting their coefficients. Unlike terms remain separate. Multiplication: Multiply coefficients and add exponents of the same variables (laws of exponents). Distribution: a(b + c) = ab + ac. These operations form the foundation for solving equations and simplifying expressions.",
                "key_concepts": ["like terms", "unlike terms", "coefficients", "distribution", "exponents"],
                "formulas": ["ax + bx = (a+b)x", "a(b+c) = ab + ac", "ax × bx = abx²"],
                "examples": ["3x + 5x = 8x", "2(x+3) = 2x+6", "3x × 4x = 12x²"],
                "experiment": "Simplify: 3(2x + 4) − 2(x − 1) = 6x + 12 − 2x + 2 = 4x + 14."
            }
        ]
    },
    {
        "id": 13,
        "title": "Simple Linear Equations (Including Word Problems)",
        "definitions": {
            "Equation": "A mathematical statement with an equals sign showing two expressions are equal.",
            "Linear Equation": "An equation where the highest power of the variable is 1. E.g., 2x + 3 = 11.",
            "Variable": "The unknown quantity to be found (usually x, y).",
            "Solution (Root)": "The value of the variable that makes the equation true.",
            "LHS": "Left Hand Side of the equation (before =).",
            "RHS": "Right Hand Side of the equation (after =).",
            "Transposition": "Moving a term from one side to the other, changing its sign.",
            "Word Problem": "A problem stated in words that requires forming and solving an equation."
        },
        "key_concepts": {
            "balance_method": "Whatever you do to one side, do the same to the other (keep the balance).",
            "transposition_rule": "Moving + to other side becomes −; × becomes ÷; etc.",
            "solving_1step": "2x = 10 → x = 10/2 = 5.",
            "solving_2step": "2x + 3 = 11 → 2x = 8 → x = 4.",
            "variable_on_both": "3x + 5 = 2x + 10 → 3x − 2x = 10 − 5 → x = 5.",
            "word_problem_steps": "1. Let variable = unknown. 2. Form equation. 3. Solve. 4. Check.",
            "consecutive_numbers": "Consecutive integers: n, n+1, n+2. Consecutive even: n, n+2, n+4.",
            "check_solution": "Substitute the solution back into the original equation to verify."
        },
        "formulas": {
            "linear": "ax + b = c",
            "solve": "x = (c − b)/a",
            "transposition": "Move term to other side, change sign",
            "check": "Substitute solution into original equation"
        },
        "worked_examples": [
            "Solve: 3x = 15 → x = 5.",
            "Solve: 2x + 5 = 17 → 2x = 12 → x = 6.",
            "Solve: 4x − 3 = 2x + 7 → 2x = 10 → x = 5.",
            "Word: A number plus 7 is 15. x + 7 = 15 → x = 8.",
            "Word: Twice a number minus 3 is 11. 2x − 3 = 11 → 2x = 14 → x = 7.",
            "Word: Sum of two consecutive numbers is 25. x + (x+1) = 25 → 2x = 24 → x = 12."
        ],
        "exercises": [
            {"question": "Solve: 5x = 35.", "answer": "x = 7"},
            {"question": "Solve: 3x + 4 = 19.", "answer": "3x = 15, x = 5"},
            {"question": "Solve: 2x − 7 = 13.", "answer": "2x = 20, x = 10"},
            {"question": "Solve: 4x + 3 = 2x + 15.", "answer": "2x = 12, x = 6"},
            {"question": "A number increased by 9 is 20. Find the number.", "answer": "x + 9 = 20, x = 11"},
            {"question": "Three times a number is 27. Find the number.", "answer": "3x = 27, x = 9"},
            {"question": "Sum of two consecutive numbers is 33. Find them.", "answer": "x + (x+1) = 33, x = 16, numbers are 16 and 17"},
            {"question": "If 2x + 5 = 3x − 1, find x.", "answer": "5 + 1 = 3x − 2x, x = 6"}
        ],
        "key_facts": [
            "A linear equation has the variable with power 1.",
            "The solution makes LHS = RHS.",
            "Whatever operation you do on one side, do the same on the other.",
            "Transposition: moving a term changes its sign.",
            "Always check your solution by substituting back.",
            "Word problems: let variable, form equation, solve, check.",
            "Consecutive integers differ by 1; consecutive even/odd differ by 2.",
            "A linear equation in one variable has exactly one solution."
        ],
        "enriched_topics": [
            {
                "topic": "Solving Linear Equations",
                "sub_topic": "Step-by-Step Method and Word Problems",
                "detailed_content": "To solve a linear equation: (1) Simplify both sides if needed. (2) Transpose variable terms to one side and constants to the other (change signs). (3) Combine like terms. (4) Divide by the coefficient of the variable. (5) Check by substitution. For word problems: identify the unknown, assign a variable, translate words to an equation, solve, and verify the answer makes sense in context.",
                "key_concepts": ["transposition", "balance method", "verification", "word problems", "unknown"],
                "formulas": ["ax + b = c → x = (c−b)/a", "Check: substitute x into original"],
                "examples": ["3x + 5 = 20 → 3x = 15 → x = 5", "x/2 + 3 = 7 → x/2 = 4 → x = 8"],
                "experiment": "Solve: (2x+3)/5 = 7 → 2x+3 = 35 → 2x = 32 → x = 16. Check: (2×16+3)/5 = 35/5 = 7. ✓"
            }
        ]
    },
    {
        "id": 14,
        "title": "Lines and Angles",
        "definitions": {
            "Line": "A straight path extending infinitely in both directions. Has no endpoints.",
            "Line Segment": "A part of a line with two endpoints. Has a definite length.",
            "Ray": "A part of a line with one endpoint, extending infinitely in one direction.",
            "Angle": "The figure formed by two rays sharing a common endpoint (vertex).",
            "Vertex": "The common endpoint of the two rays forming an angle.",
            "Acute Angle": "An angle between 0° and 90°.",
            "Right Angle": "An angle of exactly 90°.",
            "Obtuse Angle": "An angle between 90° and 180°.",
            "Straight Angle": "An angle of exactly 180°.",
            "Reflex Angle": "An angle between 180° and 360°.",
            "Complementary Angles": "Two angles whose sum is 90°.",
            "Supplementary Angles": "Two angles whose sum is 180°.",
            "Adjacent Angles": "Two angles sharing a common vertex and side but no common interior points.",
            "Vertically Opposite Angles": "Angles formed opposite each other when two lines intersect. They are equal.",
            "Parallel Lines": "Lines in a plane that never meet.",
            "Perpendicular Lines": "Lines that intersect at right angles (90°).",
            "Transversal": "A line that intersects two or more lines."
        },
        "key_concepts": {
            "angle_sum_straight": "Angles on a straight line sum to 180°.",
            "angle_sum_point": "Angles around a point sum to 360°.",
            "complementary": "Two angles are complementary if their sum is 90°.",
            "supplementary": "Two angles are supplementary if their sum is 180°.",
            "vertically_opposite": "Vertically opposite angles are equal.",
            "parallel_transversal": "Corresponding angles equal, alternate angles equal, co-interior angles sum to 180°.",
            "corresponding_angles": "Angles in matching positions at each intersection (F-shape).",
            "alternate_angles": "Angles on opposite sides of transversal, between parallel lines (Z-shape).",
            "co_interior_angles": "Angles on same side of transversal, between parallel lines (C/U-shape). Sum = 180°."
        },
        "formulas": {
            "complementary": "A + B = 90°",
            "supplementary": "A + B = 180°",
            "straight_line": "Sum of angles = 180°",
            "point": "Sum of angles = 360°",
            "vertically_opposite": "A = B",
            "corresponding": "A = B (parallel lines)",
            "alternate": "A = B (parallel lines)",
            "co_interior": "A + B = 180° (parallel lines)"
        },
        "worked_examples": [
            "Find the complement of 35°: 90 − 35 = 55°.",
            "Find the supplement of 120°: 180 − 120 = 60°.",
            "Two vertically opposite angles: if one is 45°, the other is 45°.",
            "Angles on a straight line: 60° + x + 80° = 180° → x = 40°.",
            "Parallel lines with transversal: if corresponding angle is 70°, the other corresponding is 70°.",
            "Co-interior angles: if one is 110°, the other is 180 − 110 = 70°."
        ],
        "exercises": [
            {"question": "Find the complement of 42°.", "answer": "90 − 42 = 48°"},
            {"question": "Find the supplement of 95°.", "answer": "180 − 95 = 85°"},
            {"question": "If two angles are vertically opposite and one is 65°, find the other.", "answer": "65°"},
            {"question": "Angles on a straight line: 50° + x = 180°. Find x.", "answer": "130°"},
            {"question": "If corresponding angles are equal and one is 55°, find the other.", "answer": "55°"},
            {"question": "Co-interior angles: one is 100°. Find the other.", "answer": "80°"},
            {"question": "Angles around a point: 90° + 120° + x + 60° = 360°. Find x.", "answer": "90°"},
            {"question": "Two complementary angles are in ratio 2:3. Find them.", "answer": "36° and 54°"}
        ],
        "key_facts": [
            "Acute angle: 0°–90°; Right: 90°; Obtuse: 90°–180°; Straight: 180°; Reflex: 180°–360°.",
            "Complementary angles sum to 90°.",
            "Supplementary angles sum to 180°.",
            "Vertically opposite angles are equal.",
            "Angles on a straight line sum to 180°.",
            "Angles around a point sum to 360°.",
            "When parallel lines are cut by a transversal: corresponding angles are equal, alternate angles are equal, co-interior angles sum to 180°.",
            "Perpendicular lines meet at 90°."
        ],
        "enriched_topics": [
            {
                "topic": "Angles with Parallel Lines and Transversal",
                "sub_topic": "Corresponding, Alternate, and Co-Interior Angles",
                "detailed_content": "When a transversal cuts two parallel lines, eight angles are formed. Corresponding angles (F-shape) are equal. Alternate angles (Z-shape) are equal. Co-interior (allied) angles (C/U-shape) sum to 180°. These properties are used to find unknown angles and to prove whether lines are parallel. If corresponding angles are equal, the lines are parallel.",
                "key_concepts": ["transversal", "corresponding", "alternate", "co-interior", "parallel"],
                "formulas": ["Corresponding: A = B", "Alternate: A = B", "Co-interior: A + B = 180°"],
                "examples": ["Corresponding angles 65° → both 65°", "Alternate angles 40° → both 40°", "Co-interior 110° and 70° → sum 180°"],
                "experiment": "Draw two parallel lines and a transversal. Measure all 8 angles. Verify corresponding angles are equal and co-interior angles sum to 180°."
            }
        ]
    },
    {
        "id": 15,
        "title": "Triangles",
        "definitions": {
            "Triangle": "A closed figure with three sides, three angles, and three vertices.",
            "Scalene Triangle": "A triangle with all three sides of different lengths.",
            "Isosceles Triangle": "A triangle with two sides of equal length.",
            "Equilateral Triangle": "A triangle with all three sides equal (and all angles 60°).",
            "Acute Triangle": "A triangle with all three angles less than 90°.",
            "Right Triangle": "A triangle with one angle equal to 90°.",
            "Obtuse Triangle": "A triangle with one angle greater than 90°.",
            "Median": "A line segment from a vertex to the midpoint of the opposite side.",
            "Altitude (Height)": "A perpendicular line from a vertex to the opposite side.",
            "Exterior Angle": "An angle formed by one side and the extension of an adjacent side."
        },
        "key_concepts": {
            "angle_sum": "Sum of angles in a triangle = 180°.",
            "exterior_angle": "Exterior angle = sum of two opposite interior angles.",
            "triangle_inequality": "Sum of any two sides > third side.",
            "equilateral_angles": "All angles in an equilateral triangle = 60°.",
            "isosceles_base_angles": "Base angles of an isosceles triangle are equal.",
            "right_triangle": "In a right triangle, the side opposite the right angle is the hypotenuse (longest side).",
            "medians_concurrent": "All three medians meet at the centroid.",
            "altitudes_concurrent": "All three altitudes meet at the orthocenter.",
            "area": "Area of triangle = ½ × base × height."
        },
        "formulas": {
            "angle_sum": "A + B + C = 180°",
            "exterior_angle": "Exterior = sum of two opposite interior",
            "inequality": "a + b > c, b + c > a, a + c > b",
            "area": "Area = ½ × base × height",
            "equilateral_angle": "Each angle = 60°",
            "perimeter": "Perimeter = a + b + c"
        },
        "worked_examples": [
            "Two angles of a triangle are 50° and 70°. Third angle = 180 − 120 = 60°.",
            "Exterior angle = 120°, one opposite interior = 50°. Other = 120 − 50 = 70°.",
            "Equilateral triangle side 6 cm. Perimeter = 18 cm, each angle = 60°.",
            "Triangle sides 3, 4, 5. Check inequality: 3+4=7>5, 4+5=9>3, 3+5=8>4. Valid triangle.",
            "Base 10 cm, height 6 cm. Area = ½ × 10 × 6 = 30 cm².",
            "Isosceles triangle: equal angles are 70° each. Third angle = 180 − 140 = 40°."
        ],
        "exercises": [
            {"question": "Two angles of a triangle are 45° and 65°. Find the third.", "answer": "180 − 110 = 70°"},
            {"question": "Each angle of an equilateral triangle?", "answer": "60°"},
            {"question": "Exterior angle is 130°, one opposite interior is 60°. Find the other.", "answer": "70°"},
            {"question": "Can a triangle have sides 4, 5, 10? (Check inequality)", "answer": "No, 4+5=9 < 10"},
            {"question": "Area of triangle with base 8 cm and height 5 cm.", "answer": "½ × 8 × 5 = 20 cm²"},
            {"question": "Isosceles triangle: vertex angle 40°. Find base angles.", "answer": "(180−40)/2 = 70° each"},
            {"question": "Perimeter of equilateral triangle with side 7 cm.", "answer": "21 cm"},
            {"question": "In a right triangle, one acute angle is 35°. Find the other.", "answer": "90 − 35 = 55°"}
        ],
        "key_facts": [
            "Sum of angles in a triangle is always 180°.",
            "Exterior angle = sum of two opposite interior angles.",
            "Sum of any two sides is greater than the third side.",
            "Equilateral triangle: all sides equal, all angles 60°.",
            "Isosceles triangle: two sides equal, base angles equal.",
            "Right triangle: one 90° angle, hypotenuse is the longest side.",
            "Area = ½ × base × height.",
            "Medians meet at centroid; altitudes meet at orthocenter."
        ],
        "enriched_topics": [
            {
                "topic": "Angle Sum and Exterior Angle Property",
                "sub_topic": "Proving and Applying Triangle Angle Rules",
                "detailed_content": "The angle sum property states that the three interior angles of a triangle always add to 180°. This can be proven by drawing a line parallel to one side through the opposite vertex. The exterior angle property states that an exterior angle equals the sum of the two non-adjacent interior angles. These properties allow us to find unknown angles and verify triangle validity. The triangle inequality (sum of two sides > third side) determines if three lengths can form a triangle.",
                "key_concepts": ["angle sum", "exterior angle", "triangle inequality", "proof", "validity"],
                "formulas": ["A + B + C = 180°", "Exterior = A + B", "a + b > c"],
                "examples": ["Angles 60, 70, 50 → sum 180 ✓", "Sides 5, 7, 10 → 5+7=12>10 ✓"],
                "experiment": "Draw a triangle, cut off the three corners, and arrange them at a point. They form a straight line (180°)."
            }
        ]
    },
    {
        "id": 16,
        "title": "Pythagoras Theorem",
        "definitions": {
            "Right-Angled Triangle": "A triangle with one angle equal to 90°.",
            "Hypotenuse": "The side opposite the right angle. It is the longest side.",
            "Base": "One of the two sides forming the right angle.",
            "Perpendicular (Height)": "The other side forming the right angle.",
            "Pythagoras Theorem": "In a right-angled triangle, (Hypotenuse)² = (Base)² + (Perpendicular)².",
            "Pythagorean Triplet": "Three positive integers a, b, c such that a² + b² = c². E.g., (3, 4, 5).",
            "Converse of Pythagoras": "If a² + b² = c², the triangle is right-angled."
        },
        "key_concepts": {
            "theorem": "c² = a² + b² where c is the hypotenuse.",
            "find_hypotenuse": "c = √(a² + b²).",
            "find_side": "a = √(c² − b²).",
            "pythagorean_triplets": "Common: (3,4,5), (5,12,13), (8,15,17), (7,24,25), (6,8,10).",
            "converse": "If a² + b² = c², then the triangle is right-angled with c as hypotenuse.",
            "distance": "Used to find distance between two points in a plane.",
            "checking_right_triangle": "Check if the square of the longest side equals sum of squares of other two."
        },
        "formulas": {
            "theorem": "c² = a² + b²",
            "hypotenuse": "c = √(a² + b²)",
            "side": "a = √(c² − b²)",
            "converse": "If a² + b² = c², then right-angled",
            "triplet": "a² + b² = c² for integers a, b, c"
        },
        "worked_examples": [
            "Base 3, Perpendicular 4. Hypotenuse = √(9+16) = √25 = 5.",
            "Hypotenuse 13, Base 5. Perpendicular = √(169−25) = √144 = 12.",
            "Check if 6, 8, 10 form a right triangle: 6²+8² = 36+64 = 100 = 10². Yes.",
            "Check if 4, 5, 6 form a right triangle: 4²+5² = 16+25 = 41 ≠ 36. No.",
            "Ladder 10 m against wall, foot 6 m from wall. Height = √(100−36) = √64 = 8 m.",
            "Diagonal of rectangle 8 × 6: √(64+36) = √100 = 10."
        ],
        "exercises": [
            {"question": "Base 5, Perpendicular 12. Find hypotenuse.", "answer": "√(25+144) = √169 = 13"},
            {"question": "Hypotenuse 10, Base 6. Find perpendicular.", "answer": "√(100−36) = √64 = 8"},
            {"question": "Check: 9, 12, 15 form a right triangle?", "answer": "81+144 = 225 = 15². Yes."},
            {"question": "Check: 5, 6, 8 form a right triangle?", "answer": "25+36 = 61 ≠ 64. No."},
            {"question": "Ladder 13 m, foot 5 m from wall. Height on wall?", "answer": "√(169−25) = √144 = 12 m"},
            {"question": "Diagonal of square with side 10 cm.", "answer": "√(100+100) = √200 = 10√2 ≈ 14.14 cm"},
            {"question": "Right triangle: hypotenuse 25, one side 24. Find other side.", "answer": "√(625−576) = √49 = 7"},
            {"question": "Name three Pythagorean triplets.", "answer": "(3,4,5), (5,12,13), (8,15,17)"}
        ],
        "key_facts": [
            "Pythagoras Theorem: (Hypotenuse)² = (Base)² + (Perpendicular)².",
            "The hypotenuse is always the longest side (opposite the 90° angle).",
            "Common Pythagorean triplets: (3,4,5), (5,12,13), (8,15,17), (7,24,25).",
            "The converse: if a² + b² = c², the triangle is right-angled.",
            "Used to find distances, diagonals, and heights.",
            "Only applies to right-angled triangles.",
            "Multiples of a triplet are also triplets (e.g., 6, 8, 10 from 3, 4, 5).",
            "The theorem is named after the Greek mathematician Pythagoras (570–495 BC)."
        ],
        "enriched_topics": [
            {
                "topic": "Pythagorean Triplets and Applications",
                "sub_topic": "Finding Distances and Verifying Right Triangles",
                "detailed_content": "Pythagorean triplets are sets of three positive integers that satisfy a² + b² = c². Common ones: (3,4,5), (5,12,13), (8,15,17), (7,24,25), (20,21,29). Any multiple of a triplet is also a triplet. The theorem is used in real life for construction (ensuring right angles), navigation (finding distances), and geometry (finding diagonals). The converse helps verify if a triangle is right-angled.",
                "key_concepts": ["triplets", "distance", "diagonal", "converse", "verification"],
                "formulas": ["c² = a² + b²", "distance = √(x² + y²)"],
                "examples": ["(3,4,5) → 9+16=25", "Diagonal of 3×4 rectangle = 5", "Ladder problem: 13²−5²=144→12m"],
                "experiment": "Use a 3-4-5 triangle to check if a corner is square (90°) in construction."
            }
        ]
    },
    {
        "id": 17,
        "title": "Symmetry (Including Reflection and Rotation)",
        "definitions": {
            "Symmetry": "When a figure can be divided into two identical halves that are mirror images.",
            "Line of Symmetry (Axis of Symmetry)": "A line that divides a figure into two mirror-image halves.",
            "Reflection Symmetry": "Symmetry where one half is the mirror image of the other across a line.",
            "Rotational Symmetry": "When a figure looks the same after being rotated by a certain angle.",
            "Order of Rotational Symmetry": "The number of times a figure coincides with itself in a full 360° rotation.",
            "Angle of Rotation": "The angle through which a figure is rotated. Full rotation = 360°.",
            "Point of Symmetry": "A point about which a figure has rotational symmetry of order 2 (180°).",
            "Mirror Line": "The line across which a reflection is made."
        },
        "key_concepts": {
            "line_symmetry_examples": "Equilateral triangle: 3 lines. Square: 4 lines. Rectangle: 2 lines. Circle: infinite lines.",
            "rotational_order_square": "Square: order 4 (90°, 180°, 270°, 360°).",
            "rotational_order_rectangle": "Rectangle: order 2 (180°, 360°).",
            "rotational_order_equilateral": "Equilateral triangle: order 3 (120°, 240°, 360°).",
            "rotational_order_circle": "Circle: infinite order.",
            "reflection": "In reflection, the image is the same distance behind the mirror as the object is in front.",
            "lateral_inversion": "Reflection shows left-right inversion.",
            "both_symmetries": "Some figures have both line and rotational symmetry (square, circle).",
            "no_symmetry": "Scalene triangle has no line symmetry; some letters (F, G, P) have no symmetry."
        },
        "formulas": {
            "angle_of_rotation": "Angle = 360° / Order",
            "order": "Order = 360° / Angle of rotation",
            "line_symmetry": "Number of lines depends on the figure",
            "reflection_distance": "Object distance = Image distance from mirror"
        },
        "worked_examples": [
            "Square: 4 lines of symmetry, rotational order 4 (90°).",
            "Rectangle: 2 lines of symmetry, rotational order 2 (180°).",
            "Equilateral triangle: 3 lines, rotational order 3 (120°).",
            "Isosceles triangle: 1 line of symmetry, no rotational symmetry (order 1).",
            "Circle: infinite lines of symmetry, infinite rotational order.",
            "Letter 'A' has 1 vertical line of symmetry. Letter 'B' has 1 horizontal line."
        ],
        "exercises": [
            {"question": "How many lines of symmetry does a square have?", "answer": "4"},
            {"question": "What is the order of rotational symmetry of an equilateral triangle?", "answer": "3 (120°)"},
            {"question": "How many lines of symmetry does a rectangle have?", "answer": "2"},
            {"question": "Does a scalene triangle have any line of symmetry?", "answer": "No"},
            {"question": "What is the angle of rotation for a square?", "answer": "360/4 = 90°"},
            {"question": "How many lines of symmetry does a circle have?", "answer": "Infinite"},
            {"question": "Which has more symmetry: a regular hexagon or a square?", "answer": "Regular hexagon (6 lines, order 6)"},
            {"question": "Name a letter with no line of symmetry.", "answer": "F, G, P, Q, R (any one)"}
        ],
        "key_facts": [
            "Line of symmetry divides a figure into two mirror-image halves.",
            "Equilateral triangle: 3 lines of symmetry, order 3.",
            "Square: 4 lines, order 4 (90° rotation).",
            "Rectangle: 2 lines, order 2 (180° rotation).",
            "Circle: infinite lines and infinite rotational order.",
            "Angle of rotation = 360° / Order of rotational symmetry.",
            "Reflection produces a mirror image with lateral inversion.",
            "Some figures have both line and rotational symmetry; some have neither."
        ],
        "enriched_topics": [
            {
                "topic": "Rotational Symmetry",
                "sub_topic": "Order and Angle of Rotation",
                "detailed_content": "Rotational symmetry exists when a figure looks the same after being rotated by an angle less than 360°. The order is the number of positions where the figure coincides with itself in a full rotation. Angle of rotation = 360°/Order. A square has order 4 (90°), an equilateral triangle has order 3 (120°), a regular hexagon has order 6 (60°), and a circle has infinite order. Many natural and man-made objects exhibit rotational symmetry (flowers, wheels, stars).",
                "key_concepts": ["rotational symmetry", "order", "angle of rotation", "regular polygon"],
                "formulas": ["Angle = 360°/Order", "Order = 360°/Angle"],
                "examples": ["Square: order 4, 90°", "Regular pentagon: order 5, 72°", "Regular hexagon: order 6, 60°"],
                "experiment": "Cut out a square, pin at centre, rotate. It looks the same 4 times in 360° (order 4)."
            }
        ]
    },
    {
        "id": 18,
        "title": "Recognition of Solids (Representing 3-D in 2-D)",
        "definitions": {
            "Solid": "A three-dimensional figure that occupies space. Has length, breadth, and height.",
            "Face": "A flat surface of a solid.",
            "Edge": "A line segment where two faces meet.",
            "Vertex (Vertices)": "A point where three or more edges meet.",
            "Cube": "A solid with 6 square faces, 12 edges, 8 vertices. All faces are equal squares.",
            "Cuboid": "A solid with 6 rectangular faces, 12 edges, 8 vertices.",
            "Cylinder": "A solid with two circular bases and a curved surface. 2 faces, 2 edges, 0 vertices.",
            "Cone": "A solid with a circular base and a curved surface tapering to a point (apex). 1 face, 1 edge, 1 vertex.",
            "Sphere": "A solid where all points on the surface are equidistant from the centre. 0 faces, 0 edges, 0 vertices.",
            "Prism": "A solid with two identical parallel bases and rectangular lateral faces.",
            "Pyramid": "A solid with a polygonal base and triangular faces meeting at a common vertex (apex).",
            "Net": "A 2-D pattern that can be folded to make a 3-D solid."
        },
        "key_concepts": {
            "cube_properties": "6 faces (squares), 12 edges, 8 vertices. All faces equal.",
            "cuboid_properties": "6 faces (rectangles), 12 edges, 8 vertices. Opposite faces equal.",
            "cylinder_properties": "2 circular faces, 1 curved surface, 2 edges, 0 vertices.",
            "cone_properties": "1 circular face, 1 curved surface, 1 edge, 1 vertex (apex).",
            "sphere_properties": "1 curved surface, 0 faces, 0 edges, 0 vertices. Perfectly round.",
            "euler_formula": "F + V − E = 2 (for polyhedra). F = faces, V = vertices, E = edges.",
            "viewing_solids": "Solids can be viewed from top (plan), front (elevation), and side.",
            "net_examples": "Cube net: 6 squares. Cuboid net: 6 rectangles. Pyramid net: base + triangles."
        },
        "formulas": {
            "euler": "F + V − E = 2",
            "cube_faces": "6, edges: 12, vertices: 8",
            "cuboid_faces": "6, edges: 12, vertices: 8",
            "prism_faces": "2 bases + n rectangular faces (n-gon base)",
            "pyramid_faces": "1 base + n triangular faces (n-gon base)"
        },
        "worked_examples": [
            "Cube: F=6, V=8, E=12. Check Euler: 6+8−12 = 2. ✓",
            "Cuboid: F=6, V=8, E=12. Check Euler: 6+8−12 = 2. ✓",
            "Triangular prism: F=5, V=6, E=9. Check Euler: 5+6−9 = 2. ✓",
            "Square pyramid: F=5, V=5, E=8. Check Euler: 5+5−8 = 2. ✓",
            "Cylinder: 2 flat faces + 1 curved, 2 edges, 0 vertices (not a polyhedron).",
            "Cone: 1 flat face + 1 curved, 1 edge, 1 vertex."
        ],
        "exercises": [
            {"question": "How many faces, edges, and vertices does a cube have?", "answer": "6 faces, 12 edges, 8 vertices"},
            {"question": "Verify Euler's formula for a cuboid.", "answer": "F=6, V=8, E=12. 6+8−12=2 ✓"},
            {"question": "How many faces does a cylinder have?", "answer": "2 flat (circular) + 1 curved = 3"},
            {"question": "How many vertices does a cone have?", "answer": "1 (the apex)"},
            {"question": "Does a sphere have any faces, edges, or vertices?", "answer": "No — 0 faces, 0 edges, 0 vertices"},
            {"question": "Verify Euler's formula for a triangular prism (F=5, V=6, E=9).", "answer": "5+6−9=2 ✓"},
            {"question": "How many faces does a square pyramid have?", "answer": "5 (1 square base + 4 triangles)"},
            {"question": "What is a net of a solid?", "answer": "A 2-D pattern that folds into a 3-D solid"}
        ],
        "key_facts": [
            "A solid has three dimensions: length, breadth, and height.",
            "Cube: 6 square faces, 12 edges, 8 vertices.",
            "Cuboid: 6 rectangular faces, 12 edges, 8 vertices.",
            "Cylinder: 2 circular faces, 1 curved surface, 2 edges, 0 vertices.",
            "Cone: 1 circular face, 1 curved surface, 1 edge, 1 vertex.",
            "Sphere: 1 curved surface, 0 faces, 0 edges, 0 vertices.",
            "Euler's formula: F + V − E = 2 (for polyhedra).",
            "A net is a 2-D pattern that can be folded to form a 3-D solid."
        ],
        "enriched_topics": [
            {
                "topic": "Euler's Formula for Polyhedra",
                "sub_topic": "Relationship Between Faces, Vertices, and Edges",
                "detailed_content": "Euler's formula states that for any convex polyhedron, the number of faces (F) plus the number of vertices (V) minus the number of edges (E) equals 2: F + V − E = 2. This applies to cubes, cuboids, prisms, pyramids, and other polyhedra. It does NOT apply to solids with curved surfaces (cylinder, cone, sphere). The formula is a fundamental relationship in geometry and topology.",
                "key_concepts": ["Euler's formula", "polyhedron", "faces", "vertices", "edges"],
                "formulas": ["F + V − E = 2"],
                "examples": ["Cube: 6+8−12=2", "Tetrahedron: 4+4−6=2", "Octahedron: 8+6−12=2"],
                "experiment": "Build a cube from a net. Count F=6, V=8, E=12. Verify: 6+8−12=2."
            }
        ]
    },
    {
        "id": 19,
        "title": "Congruency: Congruent Triangles",
        "definitions": {
            "Congruent Figures": "Figures that have the same shape and size. One can be superimposed on the other exactly.",
            "Congruent Triangles": "Two triangles that are identical in shape and size. All corresponding sides and angles are equal.",
            "Corresponding Parts": "Matching sides and angles of congruent triangles (CPCT: Corresponding Parts of Congruent Triangles).",
            "SSS Criterion": "Side-Side-Side: If three sides of one triangle equal three sides of another, the triangles are congruent.",
            "SAS Criterion": "Side-Angle-Side: If two sides and the included angle of one triangle equal those of another, the triangles are congruent.",
            "ASA Criterion": "Angle-Side-Angle: If two angles and the included side of one triangle equal those of another, the triangles are congruent.",
            "RHS Criterion": "Right angle-Hypotenuse-Side: If the hypotenuse and one side of a right-angled triangle equal those of another, the triangles are congruent."
        },
        "key_concepts": {
            "congruence_definition": "Two figures are congruent if they coincide exactly when superimposed.",
            "cpct": "If triangles are congruent, all corresponding sides and angles are equal.",
            "sss": "Three sides equal → triangles congruent.",
            "sas": "Two sides and included angle equal → triangles congruent.",
            "asa": "Two angles and included side equal → triangles congruent.",
            "rhs": "Hypotenuse and one side equal (right triangles) → triangles congruent.",
            "not_aas": "AAA (three angles) does NOT guarantee congruence (only similarity).",
            "notation": "If △ABC ≅ △DEF, then A↔D, B↔E, C↔F (corresponding vertices)."
        },
        "formulas": {
            "sss": "AB=DE, BC=EF, CA=FD → △ABC ≅ △DEF",
            "sas": "AB=DE, ∠B=∠E, BC=EF → △ABC ≅ △DEF",
            "asa": "∠A=∠D, AB=DE, ∠B=∠E → △ABC ≅ △DEF",
            "rhs": "∠C=∠F=90°, AB=DE (hyp), BC=EF → △ABC ≅ △DEF",
            "cpct": "Corresponding Parts of Congruent Triangles are equal"
        },
        "worked_examples": [
            "△ABC and △DEF: AB=DE=5, BC=EF=7, CA=FD=8. By SSS, △ABC ≅ △DEF.",
            "△PQR and △XYZ: PQ=XY=6, ∠Q=∠Y=60°, QR=YZ=8. By SAS, △PQR ≅ △XYZ.",
            "△ABC and △DEF: ∠A=∠D=50°, AB=DE=4, ∠B=∠E=70°. By ASA, △ABC ≅ △DEF.",
            "Right △ABC and △DEF: ∠C=∠F=90°, AB=DE=10 (hyp), BC=EF=6. By RHS, congruent.",
            "If △ABC ≅ △PQR and AB=7, then PQ=7 (CPCT).",
            "AAA does not prove congruence: two equilateral triangles of different sizes have equal angles but are not congruent."
        ],
        "exercises": [
            {"question": "State the SSS congruence criterion.", "answer": "If three sides of one triangle equal three sides of another, the triangles are congruent."},
            {"question": "What does CPCT stand for?", "answer": "Corresponding Parts of Congruent Triangles"},
            {"question": "△ABC ≅ △DEF. If AB=8, what is DE?", "answer": "DE=8 (CPCT)"},
            {"question": "Name the congruence criterion: two sides and included angle equal.", "answer": "SAS"},
            {"question": "For right-angled triangles, which criterion uses hypotenuse and one side?", "answer": "RHS"},
            {"question": "Does AAA prove congruence? Why or why not?", "answer": "No. AAA proves similarity, not congruence (sizes may differ)."},
            {"question": "△PQR ≅ △STU. ∠P=50°, ∠Q=60°. Find ∠U.", "answer": "∠R=70°, so ∠U=70° (CPCT)"},
            {"question": "State the ASA congruence criterion.", "answer": "If two angles and the included side of one triangle equal those of another, the triangles are congruent."}
        ],
        "key_facts": [
            "Congruent figures have the same shape and size.",
            "CPCT: Corresponding Parts of Congruent Triangles are equal.",
            "SSS: Three sides equal → congruent.",
            "SAS: Two sides and included angle equal → congruent.",
            "ASA: Two angles and included side equal → congruent.",
            "RHS: Hypotenuse and one side equal (right triangles) → congruent.",
            "AAA proves similarity, not congruence.",
            "Congruence is denoted by the symbol ≅."
        ],
        "enriched_topics": [
            {
                "topic": "Congruence Criteria for Triangles",
                "sub_topic": "SSS, SAS, ASA, and RHS",
                "detailed_content": "Two triangles are congruent if they have the same shape and size. Four criteria establish congruence: SSS (three sides), SAS (two sides and included angle), ASA (two angles and included side), and RHS (right angle, hypotenuse, one side for right triangles). When triangles are congruent, all corresponding parts (sides and angles) are equal (CPCT). AAA only proves similarity (same shape, possibly different size), not congruence.",
                "key_concepts": ["SSS", "SAS", "ASA", "RHS", "CPCT", "congruence", "similarity"],
                "formulas": ["SSS: a=a', b=b', c=c'", "SAS: a=a', ∠B=∠B', b=b'", "RHS: ∠C=∠C'=90°, c=c', a=a'"],
                "examples": ["3-4-5 triangle ≅ another 3-4-5 triangle (SSS)", "Two right triangles with hyp 10, side 6 (RHS)"],
                "experiment": "Draw two triangles with sides 5, 7, 9. Cut them out. They superimpose exactly → congruent (SSS)."
            }
        ]
    },
    {
        "id": 20,
        "title": "Mensuration",
        "definitions": {
            "Mensuration": "The branch of mathematics dealing with the measurement of geometric figures (perimeter, area, volume).",
            "Perimeter": "The total length of the boundary of a closed figure.",
            "Area": "The amount of surface enclosed by a closed figure.",
            "Circumference": "The perimeter of a circle. C = 2πr.",
            "Radius": "The distance from the centre of a circle to any point on its circumference.",
            "Diameter": "A chord passing through the centre. d = 2r.",
            "π (Pi)": "The ratio of circumference to diameter. π ≈ 22/7 ≈ 3.14159.",
            "Square Unit": "The unit of area (e.g., cm², m²).",
            "Rectangle": "A quadrilateral with four right angles. Opposite sides equal.",
            "Square": "A rectangle with all four sides equal."
        },
        "key_concepts": {
            "perimeter_rectangle": "P = 2(l + b).",
            "perimeter_square": "P = 4 × side.",
            "area_rectangle": "A = l × b.",
            "area_square": "A = side².",
            "area_triangle": "A = ½ × base × height.",
            "area_parallelogram": "A = base × height.",
            "area_trapezium": "A = ½ × (sum of parallel sides) × height.",
            "circumference": "C = 2πr = πd.",
            "area_circle": "A = πr².",
            "ring_area": "A = π(R² − r²) where R = outer radius, r = inner radius."
        },
        "formulas": {
            "perimeter_rect": "P = 2(l + b)",
            "perimeter_square": "P = 4s",
            "area_rect": "A = l × b",
            "area_square": "A = s²",
            "area_triangle": "A = ½ × b × h",
            "area_parallelogram": "A = b × h",
            "area_trapezium": "A = ½ × (a + b) × h",
            "circumference": "C = 2πr",
            "area_circle": "A = πr²",
            "ring": "A = π(R² − r²)"
        },
        "worked_examples": [
            "Rectangle: l=8, b=5. P = 2(8+5) = 26 cm. A = 8×5 = 40 cm².",
            "Square: side 6. P = 24 cm. A = 36 cm².",
            "Triangle: base 10, height 6. A = ½ × 10 × 6 = 30 cm².",
            "Circle: r=7. C = 2×22/7×7 = 44 cm. A = 22/7×49 = 154 cm².",
            "Trapezium: parallel sides 8 and 12, height 5. A = ½×(8+12)×5 = 50 cm².",
            "Ring: R=10, r=6. A = 22/7×(100−36) = 22/7×64 = 201.14 cm²."
        ],
        "exercises": [
            {"question": "Perimeter of rectangle with l=10, b=6.", "answer": "2(10+6) = 32 cm"},
            {"question": "Area of square with side 9 cm.", "answer": "81 cm²"},
            {"question": "Area of triangle with base 12, height 8.", "answer": "½ × 12 × 8 = 48 cm²"},
            {"question": "Circumference of circle with r=7 cm (π=22/7).", "answer": "2 × 22/7 × 7 = 44 cm"},
            {"question": "Area of circle with r=14 cm (π=22/7).", "answer": "22/7 × 196 = 616 cm²"},
            {"question": "Area of trapezium: parallel sides 10 and 14, height 6.", "answer": "½ × 24 × 6 = 72 cm²"},
            {"question": "Perimeter of square with area 144 cm².", "answer": "side=12, P=48 cm"},
            {"question": "Area of ring: R=8, r=5 (π=22/7).", "answer": "22/7 × (64−25) = 22/7 × 39 = 122.57 cm²"}
        ],
        "key_facts": [
            "Perimeter is the total boundary length; area is the surface enclosed.",
            "Perimeter of rectangle = 2(l + b); area = l × b.",
            "Perimeter of square = 4 × side; area = side².",
            "Area of triangle = ½ × base × height.",
            "Circumference of circle = 2πr; area = πr².",
            "π ≈ 22/7 ≈ 3.14159.",
            "Area of trapezium = ½ × (sum of parallel sides) × height.",
            "Area of ring = π(R² − r²)."
        ],
        "enriched_topics": [
            {
                "topic": "Area of Plane Figures",
                "sub_topic": "Formulas and Applications",
                "detailed_content": "Mensuration deals with measuring plane figures. Key formulas: Rectangle (A = l×b), Square (A = s²), Triangle (A = ½×b×h), Parallelogram (A = b×h), Trapezium (A = ½×(a+b)×h), Circle (A = πr²). For composite figures, break them into simpler shapes and add/subtract areas. Ring area = π(R² − r²). These formulas are used in real life for flooring, painting, fencing, and land measurement.",
                "key_concepts": ["perimeter", "area", "circle", "trapezium", "composite figures"],
                "formulas": ["A_rect = l×b", "A_circle = πr²", "A_trap = ½(a+b)h"],
                "examples": ["Room 5×4: area 20 m²", "Circular garden r=7: area 154 m²"],
                "experiment": "Measure a rectangular room. Calculate area for flooring. Measure a circular table. Calculate area for a tablecloth."
            }
        ]
    },
    {
        "id": 21,
        "title": "Data Handling",
        "definitions": {
            "Data": "A collection of facts (numbers, words, measurements) for reference or analysis.",
            "Raw Data": "Data in its original, unorganized form.",
            "Array": "Data arranged in ascending or descending order.",
            "Frequency": "The number of times a particular value occurs in the data.",
            "Frequency Distribution": "A table showing data values and their frequencies.",
            "Arithmetic Mean (Average)": "Sum of all values divided by the number of values. Mean = Sum/n.",
            "Median": "The middle value when data is arranged in order. If n is even, median = average of two middle values.",
            "Mode": "The value that occurs most frequently in the data.",
            "Bar Graph": "A graphical representation using rectangular bars of equal width with heights proportional to values.",
            "Observation": "Each individual value in a data set."
        },
        "key_concepts": {
            "mean_formula": "Mean = (Sum of all observations) / (Number of observations).",
            "median_odd": "For odd n, median is the ((n+1)/2)th observation.",
            "median_even": "For even n, median is the average of (n/2)th and (n/2 + 1)th observations.",
            "mode": "The most frequent value. A data set can have one mode, more than one, or no mode.",
            "range": "Range = Highest value − Lowest value.",
            "bar_graph": "Bars represent data; height = frequency/value. Bars can be vertical or horizontal.",
            "ascending_order": "Arranging data from smallest to largest.",
            "descending_order": "Arranging data from largest to smallest."
        },
        "formulas": {
            "mean": "Mean = Σx / n",
            "median_odd": "Median = ((n+1)/2)th value",
            "median_even": "Median = (n/2 th + (n/2+1)th) / 2",
            "mode": "Most frequent value",
            "range": "Range = Max − Min"
        },
        "worked_examples": [
            "Data: 4, 7, 3, 8, 2. Mean = (4+7+3+8+2)/5 = 24/5 = 4.8.",
            "Data: 5, 3, 8, 5, 6, 5, 2. Mode = 5 (appears 3 times).",
            "Data arranged: 2, 3, 4, 5, 6, 7, 8. Median = 4th value = 5.",
            "Data: 3, 5, 7, 9 (even). Median = (5+7)/2 = 6.",
            "Data: 10, 20, 30, 40, 50. Range = 50 − 10 = 40.",
            "Frequency table: Marks 10(3), 20(5), 30(2). Total = 10 students."
        ],
        "exercises": [
            {"question": "Find the mean of 5, 8, 10, 12, 15.", "answer": "(5+8+10+12+15)/5 = 50/5 = 10"},
            {"question": "Find the mode of 3, 5, 7, 5, 9, 5, 8.", "answer": "5 (appears 3 times)"},
            {"question": "Find the median of 4, 7, 2, 9, 5 (arrange first).", "answer": "Sorted: 2,4,5,7,9. Median = 5"},
            {"question": "Find the median of 3, 6, 8, 10 (even number).", "answer": "(6+8)/2 = 7"},
            {"question": "Find the range of 12, 25, 8, 30, 15.", "answer": "30 − 8 = 22"},
            {"question": "Mean of 6 numbers is 10. Sum of observations?", "answer": "6 × 10 = 60"},
            {"question": "Data: 2, 4, 4, 6, 8, 8, 10. Find mean, median, mode.", "answer": "Mean=6, Median=5, Mode=4 and 8"},
            {"question": "What is a bar graph used for?", "answer": "To compare data visually using bars of proportional heights"}
        ],
        "key_facts": [
            "Data is a collection of facts for analysis.",
            "Mean = Sum of observations / Number of observations.",
            "Median is the middle value (arrange data first).",
            "Mode is the most frequent value.",
            "Range = Highest − Lowest value.",
            "A data set can have one mode, multiple modes, or no mode.",
            "Bar graphs use bars to represent data values.",
            "Frequency is the number of times a value occurs."
        ],
        "enriched_topics": [
            {
                "topic": "Measures of Central Tendency",
                "sub_topic": "Mean, Median, and Mode",
                "detailed_content": "Measures of central tendency describe the centre of a data set. Mean (average) = sum/n — sensitive to outliers. Median = middle value — resistant to outliers. Mode = most frequent value — useful for categorical data. Each has its uses: mean for overall trend, median for skewed data, mode for most common value. Range shows the spread of data.",
                "key_concepts": ["mean", "median", "mode", "range", "central tendency", "frequency"],
                "formulas": ["Mean = Σx/n", "Median = middle value", "Mode = most frequent", "Range = Max − Min"],
                "examples": ["Data 2,4,6,8,10: mean=6, median=6, no mode", "Data 1,2,2,3,4: mean=2.4, median=2, mode=2"],
                "experiment": "Collect heights of 10 classmates. Calculate mean, median, mode, and range. Draw a bar graph."
            }
        ]
    },
    {
        "id": 22,
        "title": "Probability",
        "definitions": {
            "Probability": "A measure of the likelihood of an event occurring. P(E) = Number of favourable outcomes / Total number of outcomes.",
            "Experiment": "An action that leads to well-defined outcomes (e.g., tossing a coin, rolling a die).",
            "Outcome": "A possible result of an experiment.",
            "Sample Space": "The set of all possible outcomes of an experiment. Denoted by S.",
            "Event": "A set of one or more outcomes of an experiment.",
            "Favourable Outcome": "An outcome that satisfies the condition of the event.",
            "Certain Event": "An event that will definitely occur. P = 1.",
            "Impossible Event": "An event that cannot occur. P = 0.",
            "Random Experiment": "An experiment whose outcome cannot be predicted with certainty.",
            "Equally Likely Outcomes": "Outcomes that have the same probability of occurring."
        },
        "key_concepts": {
            "probability_range": "0 ≤ P(E) ≤ 1. Probability is always between 0 and 1.",
            "certain": "P(certain event) = 1.",
            "impossible": "P(impossible event) = 0.",
            "coin_toss": "Coin: 2 outcomes (H, T). P(H) = 1/2, P(T) = 1/2.",
            "die_roll": "Die: 6 outcomes (1-6). P(any specific number) = 1/6.",
            "sum_probabilities": "Sum of probabilities of all outcomes = 1.",
            "complement": "P(not E) = 1 − P(E).",
            "card_draw": "Deck: 52 cards. P(ace) = 4/52 = 1/13."
        },
        "formulas": {
            "probability": "P(E) = Favourable outcomes / Total outcomes",
            "range": "0 ≤ P(E) ≤ 1",
            "certain": "P = 1",
            "impossible": "P = 0",
            "complement": "P(not E) = 1 − P(E)",
            "sum_all": "Σ P(outcomes) = 1"
        },
        "worked_examples": [
            "Coin toss: P(Head) = 1/2.",
            "Die roll: P(rolling a 4) = 1/6.",
            "Die roll: P(rolling an even number) = 3/6 = 1/2 (outcomes 2, 4, 6).",
            "Die roll: P(rolling a 7) = 0 (impossible).",
            "Die roll: P(rolling a number ≤ 6) = 6/6 = 1 (certain).",
            "Deck of 52: P(drawing a King) = 4/52 = 1/13.",
            "P(not rolling a 6) = 1 − 1/6 = 5/6."
        ],
        "exercises": [
            {"question": "A coin is tossed. What is P(Head)?", "answer": "1/2"},
            {"question": "A die is rolled. What is P(rolling a 3)?", "answer": "1/6"},
            {"question": "A die is rolled. What is P(rolling an odd number)?", "answer": "3/6 = 1/2 (1, 3, 5)"},
            {"question": "A die is rolled. What is P(rolling a 7)?", "answer": "0 (impossible)"},
            {"question": "A die is rolled. What is P(rolling a number < 7)?", "answer": "6/6 = 1 (certain)"},
            {"question": "A deck of 52 cards. P(drawing an Ace)?", "answer": "4/52 = 1/13"},
            {"question": "P(E) = 3/7. What is P(not E)?", "answer": "1 − 3/7 = 4/7"},
            {"question": "A bag has 3 red and 5 blue balls. P(drawing red)?", "answer": "3/8"}
        ],
        "key_facts": [
            "Probability measures the likelihood of an event: 0 ≤ P(E) ≤ 1.",
            "P(E) = Favourable outcomes / Total outcomes.",
            "P(certain event) = 1; P(impossible event) = 0.",
            "Sum of probabilities of all outcomes = 1.",
            "P(not E) = 1 − P(E) (complement).",
            "Coin: P(H) = P(T) = 1/2.",
            "Die: P(any number) = 1/6.",
            "Probability can be expressed as a fraction, decimal, or percentage."
        ],
        "enriched_topics": [
            {
                "topic": "Probability of Events",
                "sub_topic": "Calculating Likelihood and Complement",
                "detailed_content": "Probability quantifies how likely an event is to occur, ranging from 0 (impossible) to 1 (certain). P(E) = favourable outcomes / total outcomes. The complement rule: P(not E) = 1 − P(E). For a coin, P(H) = P(T) = 1/2. For a die, each number has P = 1/6. For a card deck, P(ace) = 4/52 = 1/13. Probability is used in games, weather forecasting, risk assessment, and statistics.",
                "key_concepts": ["probability", "event", "outcome", "sample space", "complement", "certain", "impossible"],
                "formulas": ["P(E) = favourable/total", "P(not E) = 1 − P(E)", "0 ≤ P ≤ 1"],
                "examples": ["Coin: P(H) = 1/2", "Die: P(even) = 3/6 = 1/2", "Card: P(heart) = 13/52 = 1/4"],
                "experiment": "Toss a coin 50 times. Count heads and tails. Experimental P(H) ≈ 1/2. Roll a die 60 times. P(6) ≈ 1/6."
            }
        ]
    }
]

# ============================================================
# BUILD JSON
# ============================================================

metadata = {
    "board": "ICSE",
    "class": 7,
    "subject": "Mathematics",
    "textbook": "Concise Mathematics - 7 (Selina Publishers)",
    "academic_year": "2026-27",
    "data_type": "complete_chapter_content",
    "total_chapters": len(CHAPTERS),
    "description": "Exhaustive chapter-level content with definitions, formulas, worked examples, exercises, and enriched topics for ICSE Class 7 Mathematics RAG system",
    "enriched_topics_added": sum(len(ch.get("enriched_topics", [])) for ch in CHAPTERS),
    "enrichment_date": "2026-12-03"
}

merged_json = {"metadata": metadata, "chapters": CHAPTERS}

json_path = OUT / "icse_class7_mathematics_complete.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(merged_json, f, indent=2, ensure_ascii=False)
print(f"Created: {json_path} ({len(CHAPTERS)} chapters)")

# ============================================================
# BUILD RAG CSV
# ============================================================

rag_headers = ["chapter", "topic", "sub_topic", "detailed_content",
               "key_concepts", "formulas", "examples", "experiment"]

rag_rows = []
for ch in CHAPTERS:
    cid = ch["id"]
    title = ch["title"]

    for term, defn in ch.get("definitions", {}).items():
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": f"Definition: {term}",
            "detailed_content": defn, "key_concepts": term, "formulas": "", "examples": "", "experiment": ""})

    for concept, desc in ch.get("key_concepts", {}).items():
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": f"Concept: {concept}",
            "detailed_content": desc, "key_concepts": concept, "formulas": "", "examples": "", "experiment": ""})

    for formula, expr in ch.get("formulas", {}).items():
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": f"Formula: {formula}",
            "detailed_content": expr, "key_concepts": formula, "formulas": expr,
            "examples": "", "experiment": ""})

    for ex in ch.get("worked_examples", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Worked Example",
            "detailed_content": ex, "key_concepts": "", "formulas": "",
            "examples": ex, "experiment": ""})

    for ex in ch.get("exercises", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Exercise",
            "detailed_content": f"Q: {ex['question']} A: {ex['answer']}", "key_concepts": "", "formulas": "",
            "examples": ex.get("answer", ""), "experiment": ""})

    for fact in ch.get("key_facts", []):
        rag_rows.append({"chapter": cid, "topic": title, "sub_topic": "Key Fact",
            "detailed_content": fact, "key_concepts": "", "formulas": "", "examples": "", "experiment": ""})

rag_csv_path = OUT / "icse_class7_mathematics_rag.csv"
with open(rag_csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rag_headers)
    writer.writeheader()
    writer.writerows(rag_rows)
print(f"Created: {rag_csv_path} ({len(rag_rows)} rows)")

# ============================================================
# BUILD ENRICHED RAG CSV
# ============================================================

enrich_rows = []
for ch in CHAPTERS:
    cid = ch["id"]
    title = ch["title"]
    for et in ch.get("enriched_topics", []):
        kc = et.get("key_concepts", [])
        if isinstance(kc, list):
            kc = ", ".join(kc)
        formulas = et.get("formulas", [])
        if isinstance(formulas, list):
            formulas = "; ".join(formulas)
        examples = et.get("examples", [])
        if isinstance(examples, list):
            examples = "; ".join(examples)
        enrich_rows.append({"chapter": cid, "topic": title, "sub_topic": et.get("sub_topic", ""),
            "detailed_content": et.get("detailed_content", ""), "key_concepts": kc, "formulas": formulas,
            "examples": examples, "experiment": et.get("experiment", "")})

enrich_csv_path = OUT / "icse_class7_mathematics_enriched_rag.csv"
with open(enrich_csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rag_headers)
    writer.writeheader()
    writer.writerows(enrich_rows)
print(f"Created: {enrich_csv_path} ({len(enrich_rows)} rows)")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "="*60)
print(" CLASS 7 MATHEMATICS DATASET BUILT")
print("="*60)
print(f" Total chapters: {len(CHAPTERS)}")
print(f" Total enriched topics: {metadata['enriched_topics_added']}")
print(f" RAG rows: {len(rag_rows)}")
print(f" Enriched rows: {len(enrich_rows)}")
print("\n Files created in class7/mathematics/ folder:")
for fn in ["icse_class7_mathematics_complete.json", "icse_class7_mathematics_rag.csv", "icse_class7_mathematics_enriched_rag.csv"]:
    p = OUT / fn
    size = p.stat().st_size
    print(f"   • {fn}  ({size:,} bytes)")
print()
