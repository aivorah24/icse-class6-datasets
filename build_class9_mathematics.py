#!/usr/bin/env python3
"""Build comprehensive ICSE Class 9 Mathematics dataset matching existing format.
Textbook: Selina Concise Mathematics - 9 (ICSE)
28 chapters across 8 units."""
import json, csv, os

BASE = "/opt/sandbox/workspace/icse-class6-datasets"
OUT = f"{BASE}/class9/mathematics"
os.makedirs(OUT, exist_ok=True)

chapters = [
    {
        "id": 1,
        "title": "Rational and Irrational Numbers",
        "definitions": {
            "Rational Number": "A number that can be expressed in the form p/q, where p and q are integers and q ≠ 0. Denoted by Q.",
            "Irrational Number": "A number that cannot be expressed in the form p/q (p, q integers, q ≠ 0). It is a non-terminating, non-recurring decimal. Denoted by Q'.",
            "Real Number": "A number that is either rational or irrational. The set of all real numbers is denoted by R.",
            "Natural Numbers": "Counting numbers 1, 2, 3, ... Denoted by N.",
            "Whole Numbers": "Natural numbers including zero: 0, 1, 2, 3, ... Denoted by W.",
            "Integers": "Whole numbers and their negatives: ..., -2, -1, 0, 1, 2, ... Denoted by Z.",
            "Surds": "Irrational numbers of the form √n where n is a positive rational number that is not a perfect square.",
            "Pure Surd": "A surd having only a rational factor of 1, e.g., √3, √7.",
            "Mixed Surd": "A surd having a rational factor other than 1, e.g., 2√3, 5√2.",
            "Like Surds": "Surds that have the same irrational factor, e.g., 2√5 and 7√5.",
            "Unlike Surds": "Surds that have different irrational factors, e.g., √3 and √5."
        },
        "key_concepts": {
            "closure_rational": "Rational numbers are closed under +, −, × (but not ÷ by 0).",
            "closure_irrational": "Irrational numbers are NOT closed under +, −, ×, ÷.",
            "sum_rational_irrational": "Rational + Irrational = Irrational.",
            "product_rational_irrational": "Rational (≠0) × Irrational = Irrational.",
            "density": "Between any two real numbers, there are infinitely many rational and irrational numbers.",
            "number_line": "Every real number corresponds to a unique point on the number line.",
            "rationalisation": "Multiplying numerator and denominator by the conjugate to remove surds from the denominator.",
            "laws_of_indices": "Rules for manipulating surds: √a × √b = √(ab), √a ÷ √b = √(a/b).",
            "conjugate": "The conjugate of a + √b is a − √b; their product is rational."
        },
        "formulas": {
            "sqrt_mult": "√a × √b = √(ab)",
            "sqrt_div": "√a ÷ √b = √(a/b)",
            "sqrt_sq": "(√a)² = a",
            "conjugate_prod": "(a + √b)(a − √b) = a² − b",
            "rationalise": "1/(a + √b) = (a − √b)/(a² − b)",
            "sqrt_sum_sq": "(√a + √b)² = a + b + 2√(ab)"
        },
        "worked_examples": [
            "Simplify: √12 + √27 = 2√3 + 3√3 = 5√3.",
            "Rationalise: 1/(√3 + 1) = (√3 − 1)/((√3 + 1)(√3 − 1)) = (√3 − 1)/2.",
            "Simplify: √50 − √18 = 5√2 − 3√2 = 2√2.",
            "Multiply: √6 × √15 = √90 = 3√10.",
            "Show that √2 is irrational: Assume √2 = p/q (in lowest terms); leads to contradiction.",
            "Simplify: (2 + √3)(2 − √3) = 4 − 3 = 1."
        ],
        "exercises": [
            {"question": "Define a rational number.", "answer": "A number expressible as p/q where p, q are integers and q ≠ 0."},
            {"question": "Give an example of an irrational number.", "answer": "√2, √3, π, or 0.101101110... (non-terminating, non-recurring)."},
            {"question": "Simplify: √48 + √75.", "answer": "4√3 + 5√3 = 9√3"},
            {"question": "Rationalise the denominator: 2/(√5 + √3).", "answer": "2(√5 − √3)/((√5 + √3)(√5 − √3)) = 2(√5 − √3)/2 = √5 − √3"},
            {"question": "Simplify: (√7 + √2)(√7 − √2).", "answer": "7 − 2 = 5"},
            {"question": "Is the sum of two irrational numbers always irrational? Give an example.", "answer": "No. √2 + (−√2) = 0, which is rational."},
            {"question": "Find one irrational number between 1 and 2.", "answer": "√2 ≈ 1.414 (or 1.1010010001...)"}
        ],
        "key_facts": [
            "√2 ≈ 1.41421356..., √3 ≈ 1.73205080..., π ≈ 3.14159265...",
            "Every rational number is a real number, but not every real number is rational.",
            "The decimal expansion of a rational number is either terminating or recurring.",
            "The decimal expansion of an irrational number is non-terminating and non-recurring.",
            "Zero is a rational number but not an irrational number.",
            "Surds are a subset of irrational numbers."
        ],
        "enriched_topics": [
            {
                "topic": "Rationalisation of Surds",
                "sub_topic": "Removing Surds from the Denominator",
                "detailed_content": "Rationalisation is the process of converting a fraction with an irrational denominator into an equivalent fraction with a rational denominator. This is done by multiplying both numerator and denominator by the rationalising factor (conjugate). For example, to rationalise 1/(√5 + √3), we multiply by (√5 − √3)/(√5 − √3). The denominator becomes (√5)² − (√3)² = 5 − 3 = 2, which is rational. This technique is essential for simplifying expressions and comparing surds.",
                "key_concepts": ["conjugate", "rationalising factor", "denominator", "equivalent fraction", "simplification"],
                "formulas": ["1/(√a + √b) = (√a − √b)/(a − b)"],
                "examples": ["1/(√3 + 1) = (√3 − 1)/2", "3/(√7 − √2) = 3(√7 + √2)/5"],
                "experiment": "Rationalise and simplify: 5/(√6 + √2), then verify by decimal approximation."
            }
        ]
    },
    {
        "id": 2,
        "title": "Compound Interest (Without Using Formula)",
        "definitions": {
            "Principal": "The initial sum of money borrowed or invested. Denoted by P.",
            "Interest": "The extra money paid or earned on the principal for its use.",
            "Simple Interest": "Interest calculated only on the original principal for each period.",
            "Compound Interest": "Interest calculated on the principal plus accumulated interest from previous periods.",
            "Amount": "The total money at the end of a period = Principal + Interest. Denoted by A.",
            "Rate of Interest": "The percentage of principal charged as interest for a period. Denoted by R%.",
            "Time": "The duration for which money is borrowed or invested. Denoted by T or n.",
            "Conversion Period": "The interval at which interest is calculated and added to the principal.",
            "Half-Yearly": "Interest calculated twice a year; rate becomes R/2%, periods become 2n.",
            "Quarterly": "Interest calculated four times a year; rate becomes R/4%, periods become 4n."
        },
        "key_concepts": {
            "ci_vs_si": "Compound interest grows faster than simple interest because interest earns interest.",
            "compounding": "Adding interest to principal at the end of each conversion period.",
            "half_yearly_compounding": "When compounded half-yearly, rate = R/2 and time = 2n.",
            "quarterly_compounding": "When compounded quarterly, rate = R/4 and time = 4n.",
            "difference_ci_si": "For 2 years, CI − SI = P(R/100)².",
            "difference_3yr": "For 3 years, CI − SI = P[R/100]²[3 + R/100].",
            "growth": "Compound interest leads to exponential growth of the investment.",
            "depreciation": "Value decreasing at compound rate: V = P(1 − R/100)ⁿ."
        },
        "formulas": {
            "si": "SI = P × R × T / 100",
            "amount_yearly": "A = P(1 + R/100)ⁿ",
            "ci": "CI = A − P = P(1 + R/100)ⁿ − P",
            "half_yearly": "A = P(1 + R/200)²ⁿ",
            "quarterly": "A = P(1 + R/400)⁴ⁿ",
            "diff_2yr": "CI − SI (2 yr) = P(R/100)²",
            "depreciation": "V = P(1 − R/100)ⁿ"
        },
        "worked_examples": [
            "Find CI on ₹5000 for 2 years at 8% p.a. compounded annually: A = 5000(1.08)² = 5000 × 1.1664 = ₹5832; CI = ₹832.",
            "Find the amount on ₹2000 for 1 year at 10% compounded half-yearly: A = 2000(1 + 5/100)² = 2000 × 1.1025 = ₹2205.",
            "Find CI on ₹8000 for 2 years at 5%: Year 1 interest = 400, Year 2 interest = 420; CI = ₹820.",
            "A machine depreciates at 10% p.a. If its present value is ₹20000, value after 2 years = 20000(0.9)² = ₹16200.",
            "Find the difference between CI and SI on ₹4000 for 2 years at 10%: Diff = 4000(0.10)² = ₹40.",
            "Find CI on ₹10000 for 1 year at 8% compounded half-yearly: A = 10000(1.04)² = ₹10816; CI = ₹816."
        ],
        "exercises": [
            {"question": "What is the difference between simple and compound interest?", "answer": "SI is calculated only on principal; CI is calculated on principal + accumulated interest."},
            {"question": "Find the amount on ₹3000 for 2 years at 10% p.a. compounded annually.", "answer": "A = 3000(1.10)² = ₹3630"},
            {"question": "Find CI on ₹5000 for 2 years at 6% p.a. compounded annually.", "answer": "A = 5000(1.06)² = 5618; CI = ₹618"},
            {"question": "Find the amount on ₹4000 for 1 year at 12% compounded half-yearly.", "answer": "A = 4000(1.06)² = ₹4494.40"},
            {"question": "What is the difference between CI and SI on ₹6000 for 2 years at 10%?", "answer": "Diff = 6000 × (0.10)² = ₹60"},
            {"question": "A sum becomes ₹4624 in 2 years at 8% CI. Find the principal.", "answer": "P = 4624/(1.08)² = ₹3963.27 (approx)"},
            {"question": "Find the CI on ₹20000 for 2 years at 5% compounded half-yearly.", "answer": "A = 20000(1.025)⁴ = ₹22076.25; CI = ₹2076.25"}
        ],
        "key_facts": [
            "Compound interest is also called 'interest on interest'.",
            "For the same principal, rate, and time, CI > SI (except for 1 year).",
            "When compounded annually, the conversion period is 1 year.",
            "Depreciation uses the same formula as CI but with a negative rate.",
            "The more frequent the compounding, the higher the final amount.",
            "Albert Einstein reportedly called compound interest 'the eighth wonder of the world'."
        ],
        "enriched_topics": [
            {
                "topic": "Difference Between CI and SI",
                "sub_topic": "Mathematical Relationship for 2 and 3 Years",
                "detailed_content": "For a principal P, rate R% p.a., and time 2 years: SI = 2PR/100, CI = P(1 + R/100)² − P = P[2R/100 + (R/100)²]. Therefore, CI − SI = P(R/100)². For 3 years: CI − SI = P(R/100)²[3 + R/100]. This relationship helps solve problems where the difference is given and we need to find P or R. Understanding this difference is crucial for financial literacy and comparing investment options.",
                "key_concepts": ["difference", "2 years", "3 years", "quadratic term", "financial comparison"],
                "formulas": ["CI − SI (2 yr) = P(R/100)²", "CI − SI (3 yr) = P(R/100)²(3 + R/100)"],
                "examples": ["If CI − SI = ₹25 on ₹2500 for 2 yr, then R = 10%", "For P=1000, R=10%, 3yr: Diff = 1000(0.01)(3.1) = ₹31"],
                "experiment": "Given CI − SI = ₹48 on a sum for 2 years at 8%, find the principal."
            }
        ]
    },
    {
        "id": 3,
        "title": "Compound Interest (Using Formula)",
        "definitions": {
            "Compound Interest Formula": "A = P(1 + R/100)ⁿ where A = amount, P = principal, R = rate, n = number of years.",
            "CI Formula": "CI = A − P = P(1 + R/100)ⁿ − P",
            "Half-Yearly Formula": "A = P(1 + R/200)²ⁿ",
            "Quarterly Formula": "A = P(1 + R/400)⁴ⁿ",
            "Variable Rate": "When the rate changes each year: A = P(1 + R₁/100)(1 + R₂/100)...",
            "Fractional Time": "For time like 2½ years: A = P(1 + R/100)² × (1 + R/200)",
            "Present Value": "The principal that will amount to a given sum: P = A/(1 + R/100)ⁿ",
            "Population Growth": "Pₙ = P₀(1 + R/100)ⁿ where P₀ is initial population.",
            "Bacteria Growth": "Same as population growth; used for exponential increase models.",
            "Appreciation": "Increase in value of an asset at compound rate."
        },
        "key_concepts": {
            "formula_advantage": "The formula method is faster for large time periods.",
            "variable_rate": "When rates differ each year, multiply separate factors.",
            "fractional_period": "For fractional years, compute compound part then simple interest for fraction.",
            "present_value": "Working backwards from amount to find principal.",
            "growth_decay": "Same formula applies to growth (positive R) and decay (negative R).",
            "comparison": "Compare investments by computing final amounts using the formula.",
            "doubling_time": "Time for a sum to double at CI can be estimated using the rule of 72.",
            "nominal_vs_effective": "Nominal rate is stated rate; effective rate accounts for compounding frequency."
        },
        "formulas": {
            "amount": "A = P(1 + R/100)ⁿ",
            "ci": "CI = P(1 + R/100)ⁿ − P",
            "half_yearly": "A = P(1 + R/200)²ⁿ",
            "quarterly": "A = P(1 + R/400)⁴ⁿ",
            "variable_rate": "A = P(1 + R₁/100)(1 + R₂/100)(1 + R₃/100)...",
            "fractional": "A = P(1 + R/100)ⁿ × (1 + (fraction × R/100))",
            "present_value": "P = A/(1 + R/100)ⁿ",
            "population": "Pₙ = P₀(1 + R/100)ⁿ"
        },
        "worked_examples": [
            "Find the amount on ₹10000 for 3 years at 10% p.a. compounded annually: A = 10000(1.10)³ = ₹13310.",
            "Find CI on ₹8000 for 2 years at 15% compounded half-yearly: A = 8000(1.075)⁴ = ₹10687.50; CI = ₹2687.50.",
            "Find the amount on ₹5000 for 2 years at 6% and 8% for successive years: A = 5000(1.06)(1.08) = ₹5724.",
            "Find the present value of ₹13310 due 3 years hence at 10%: P = 13310/(1.10)³ = ₹10000.",
            "Population of a town is 20000 and increases at 5% p.a. Population after 2 years = 20000(1.05)² = 22050.",
            "Find CI on ₹12000 for 1⅓ years at 10% compounded annually: A = 12000(1.10) × (1.0333) ≈ ₹13626."
        ],
        "exercises": [
            {"question": "Find the amount on ₹15000 for 3 years at 8% p.a. compounded annually.", "answer": "A = 15000(1.08)³ = ₹18895.68"},
            {"question": "Find CI on ₹6000 for 2 years at 10% compounded half-yearly.", "answer": "A = 6000(1.05)⁴ = ₹7293.04; CI = ₹1293.04"},
            {"question": "Find the amount on ₹4000 for 2 years at 5% and 10% for successive years.", "answer": "A = 4000(1.05)(1.10) = ₹4620"},
            {"question": "Find the present value of ₹8000 due 2 years hence at 10% p.a.", "answer": "P = 8000/(1.10)² = ₹6611.57"},
            {"question": "Population = 50000, grows at 4% p.a. Find population after 3 years.", "answer": "50000(1.04)³ = 56243 (approx)"},
            {"question": "At what rate will ₹2000 amount to ₹2420 in 2 years (CI)?", "answer": "2420 = 2000(1 + R/100)² → R = 10%"},
            {"question": "Find CI on ₹10000 for 1½ years at 10% compounded annually.", "answer": "A = 10000(1.10)(1.05) = ₹11550; CI = ₹1550"}
        ],
        "key_facts": [
            "The formula A = P(1 + R/100)ⁿ is the standard compound interest formula.",
            "For half-yearly compounding, double the periods and halve the rate.",
            "For quarterly compounding, quadruple the periods and quarter the rate.",
            "Variable rates require multiplying individual year factors.",
            "Population growth, bacteria growth, and appreciation all use the CI formula.",
            "Present value is the reverse calculation: P = A/(1 + R/100)ⁿ."
        ],
        "enriched_topics": [
            {
                "topic": "Population Growth and Decay Models",
                "sub_topic": "Applying Compound Interest to Real-World Scenarios",
                "detailed_content": "The compound interest formula is widely used beyond finance. Population growth follows Pₙ = P₀(1 + R/100)ⁿ where R is the growth rate. Similarly, bacteria growth, depreciation of machines, and appreciation of property all follow exponential models. For depreciation, the rate is negative: V = P(1 − R/100)ⁿ. Understanding these models helps in predicting future values in demography, biology, and economics. The key insight is that any quantity changing by a fixed percentage per period follows the compound interest pattern.",
                "key_concepts": ["population growth", "depreciation", "exponential model", "growth rate", "decay rate"],
                "formulas": ["Pₙ = P₀(1 + R/100)ⁿ", "V = P(1 − R/100)ⁿ"],
                "examples": ["Population 10000 at 3% growth for 5 years = 10000(1.03)⁵ ≈ 11593", "Machine worth ₹50000 depreciating 15% for 2 years = 50000(0.85)² = ₹36125"],
                "experiment": "A city has population 100000 growing at 2.5% p.a. Predict population after 10 years."
            }
        ]
    },
    {
        "id": 4,
        "title": "Expansions",
        "definitions": {
            "Expansion": "The process of removing brackets and simplifying an algebraic expression.",
            "Identity": "An equation that is true for all values of the variables, e.g., (a + b)² = a² + 2ab + b².",
            "Binomial": "An algebraic expression with two terms, e.g., (a + b).",
            "Trinomial": "An algebraic expression with three terms, e.g., (a + b + c).",
            "Square of a Binomial": "(a + b)² = a² + 2ab + b² and (a − b)² = a² − 2ab + b².",
            "Cube of a Binomial": "(a + b)³ = a³ + 3a²b + 3ab² + b³.",
            "Difference of Squares": "(a + b)(a − b) = a² − b².",
            "Sum of Cubes": "(a + b)(a² − ab + b²) = a³ + b³.",
            "Difference of Cubes": "(a − b)(a² + ab + b²) = a³ − b³.",
            "Perfect Square": "An expression that is the square of another expression."
        },
        "key_concepts": {
            "standard_identities": "Four key identities used for expansion and simplification.",
            "sign_rules": "Careful attention to signs when expanding (a − b)² vs (a + b)².",
            "middle_term": "In (a ± b)², the middle term is ±2ab.",
            "cube_expansion": "Cube expansion has 4 terms with coefficients 1, 3, 3, 1.",
            "substitution": "Complex expressions can be expanded by substituting parts with single variables.",
            "symmetry": "Many expansions are symmetric in their variables.",
            "verification": "Expansions can be verified by substituting numerical values.",
            "applications": "Expansions are used in factorisation, solving equations, and simplification."
        },
        "formulas": {
            "sq_sum": "(a + b)² = a² + 2ab + b²",
            "sq_diff": "(a − b)² = a² − 2ab + b²",
            "diff_sq": "(a + b)(a − b) = a² − b²",
            "cube_sum": "(a + b)³ = a³ + 3a²b + 3ab² + b³",
            "cube_diff": "(a − b)³ = a³ − 3a²b + 3ab² − b³",
            "triple_sum_sq": "(a + b + c)² = a² + b² + c² + 2ab + 2bc + 2ca",
            "sum_cubes_fact": "a³ + b³ = (a + b)(a² − ab + b²)",
            "diff_cubes_fact": "a³ − b³ = (a − b)(a² + ab + b²)"
        },
        "worked_examples": [
            "Expand (2x + 3)² = 4x² + 12x + 9.",
            "Expand (3a − 2b)² = 9a² − 12ab + 4b².",
            "Expand (x + 5)(x − 5) = x² − 25.",
            "Expand (2x + 1)³ = 8x³ + 12x² + 6x + 1.",
            "Expand (a + 2b + 3c)² = a² + 4b² + 9c² + 4ab + 12bc + 6ca.",
            "Simplify (x + 3)² − (x − 3)² = 12x."
        ],
        "exercises": [
            {"question": "Expand (3x + 4)².", "answer": "9x² + 24x + 16"},
            {"question": "Expand (5a − 2b)².", "answer": "25a² − 20ab + 4b²"},
            {"question": "Expand (2x + 3y)(2x − 3y).", "answer": "4x² − 9y²"},
            {"question": "Expand (x + 2)³.", "answer": "x³ + 6x² + 12x + 8"},
            {"question": "Expand (a + b + c)².", "answer": "a² + b² + c² + 2ab + 2bc + 2ca"},
            {"question": "Simplify (2x + 1)² − (2x − 1)².", "answer": "8x"},
            {"question": "Find the value of (103)² using expansion.", "answer": "(100 + 3)² = 10000 + 600 + 9 = 10609"}
        ],
        "key_facts": [
            "The coefficients in (a + b)² are 1, 2, 1.",
            "The coefficients in (a + b)³ are 1, 3, 3, 1 (Pascal's triangle).",
            "The difference of squares identity is (a + b)(a − b) = a² − b².",
            "Expansions are the reverse of factorisation.",
            "Standard identities save time in algebraic manipulation.",
            "The identity (a + b + c)² has 3 squared terms and 3 cross terms."
        ],
        "enriched_topics": [
            {
                "topic": "Pascal's Triangle and Binomial Expansion",
                "sub_topic": "Pattern of Coefficients in Expansions",
                "detailed_content": "Pascal's Triangle provides the coefficients for binomial expansions. Each row starts and ends with 1, and each interior number is the sum of the two numbers above it. Row 0: 1; Row 1: 1 1; Row 2: 1 2 1; Row 3: 1 3 3 1; Row 4: 1 4 6 4 1. These give the coefficients for (a + b)⁰, (a + b)¹, (a + b)², (a + b)³, (a + b)⁴ respectively. This pattern extends to higher powers and is fundamental in combinatorics and probability.",
                "key_concepts": ["pascal triangle", "binomial coefficients", "pattern", "combinatorics", "higher powers"],
                "formulas": ["(a + b)ⁿ coefficients from row n of Pascal's Triangle"],
                "examples": ["(a + b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴", "Row 5: 1 5 10 10 5 1"],
                "experiment": "Use Pascal's Triangle to expand (x + 1)⁵ and verify by direct multiplication."
            }
        ]
    },
    {
        "id": 5,
        "title": "Factorisation",
        "definitions": {
            "Factorisation": "The process of expressing an algebraic expression as a product of its factors.",
            "Factor": "An expression that divides another expression exactly.",
            "Common Factor": "A factor common to all terms of an expression, e.g., 3x in 3x + 6.",
            "Grouping": "A method of factorisation by grouping terms with common factors.",
            "Perfect Square Trinomial": "A trinomial that is the square of a binomial, e.g., x² + 6x + 9 = (x + 3)².",
            "Difference of Two Squares": "a² − b² = (a + b)(a − b).",
            "Quadratic Trinomial": "An expression of the form ax² + bx + c.",
            "Splitting the Middle Term": "Method to factorise quadratics by splitting bx into two terms.",
            "Remainder Theorem": "If p(x) is divided by (x − a), the remainder is p(a).",
            "Factor Theorem": "If p(a) = 0, then (x − a) is a factor of p(x)."
        },
        "key_concepts": {
            "common_factor_method": "Extract the HCF of all terms first.",
            "grouping_method": "Group terms to find common factors in each group.",
            "identity_method": "Use standard identities (diff of squares, perfect squares).",
            "splitting_method": "For ax² + bx + c, find two numbers whose product = ac and sum = b.",
            "remainder_theorem": "Quick way to find remainder without long division.",
            "factor_theorem": "Converts remainder theorem into a factorisation tool.",
            "cubic_factorisation": "Use factor theorem to find one factor, then divide.",
            "verification": "Always verify by expanding the factors."
        },
        "formulas": {
            "common": "ab + ac = a(b + c)",
            "diff_sq": "a² − b² = (a + b)(a − b)",
            "sq_sum": "a² + 2ab + b² = (a + b)²",
            "sq_diff": "a² − 2ab + b² = (a − b)²",
            "sum_cubes": "a³ + b³ = (a + b)(a² − ab + b²)",
            "diff_cubes": "a³ − b³ = (a − b)(a² + ab + b²)",
            "quadratic": "x² + (p+q)x + pq = (x + p)(x + q)",
            "remainder": "Remainder of p(x) ÷ (x − a) = p(a)"
        },
        "worked_examples": [
            "Factorise: 6x² + 9x = 3x(2x + 3).",
            "Factorise: x² − 16 = (x + 4)(x − 4).",
            "Factorise: x² + 6x + 9 = (x + 3)².",
            "Factorise: x² + 5x + 6 = (x + 2)(x + 3).",
            "Factorise: 2x² + 7x + 3 = (2x + 1)(x + 3).",
            "Factorise: x³ − 8 = (x − 2)(x² + 2x + 4)."
        ],
        "exercises": [
            {"question": "Factorise: 12x² − 18x.", "answer": "6x(2x − 3)"},
            {"question": "Factorise: 49x² − 36y².", "answer": "(7x + 6y)(7x − 6y)"},
            {"question": "Factorise: x² + 8x + 16.", "answer": "(x + 4)²"},
            {"question": "Factorise: x² + 7x + 12.", "answer": "(x + 3)(x + 4)"},
            {"question": "Factorise: 3x² + 10x + 8.", "answer": "(3x + 4)(x + 2)"},
            {"question": "Factorise: x³ + 27.", "answer": "(x + 3)(x² − 3x + 9)"},
            {"question": "Factorise: 2x² − 5x − 3.", "answer": "(2x + 1)(x − 3)"}
        ],
        "key_facts": [
            "Always look for a common factor first before applying other methods.",
            "A quadratic ax² + bx + c has two factors if the discriminant b² − 4ac is a perfect square.",
            "The factor theorem is powerful for factorising cubic polynomials.",
            "Difference of squares: only works when both terms are perfect squares and separated by minus.",
            "Perfect square trinomials: first and last terms are squares, middle is twice the product.",
            "Factorisation is the reverse process of expansion."
        ],
        "enriched_topics": [
            {
                "topic": "Factor Theorem and Cubic Polynomials",
                "sub_topic": "Finding Factors of Higher-Degree Polynomials",
                "detailed_content": "The Factor Theorem states that (x − a) is a factor of p(x) if and only if p(a) = 0. For cubic polynomials like x³ − 6x² + 11x − 6, we test possible values of a (factors of the constant term). Testing a = 1: p(1) = 1 − 6 + 11 − 6 = 0, so (x − 1) is a factor. Dividing gives x² − 5x + 6 = (x − 2)(x − 3). Thus x³ − 6x² + 11x − 6 = (x − 1)(x − 2)(x − 3). This method extends to any polynomial degree.",
                "key_concepts": ["factor theorem", "cubic", "polynomial division", "roots", "constant term"],
                "formulas": ["p(a) = 0 ⟺ (x − a) is a factor of p(x)"],
                "examples": ["x³ − 7x + 6 = (x − 1)(x − 2)(x + 3)", "2x³ − 3x² − 11x + 6 = (x − 3)(2x − 1)(x + 2)"],
                "experiment": "Use the factor theorem to factorise x³ − 3x² − 10x + 24."
            }
        ]
    },
    {
        "id": 6,
        "title": "Simultaneous Linear Equations (Including Problems)",
        "definitions": {
            "Simultaneous Equations": "A set of two or more equations with the same variables that must be satisfied together.",
            "Linear Equation": "An equation where the highest power of the variable is 1, e.g., 2x + 3y = 7.",
            "Consistent System": "A system with at least one solution.",
            "Inconsistent System": "A system with no solution (parallel lines).",
            "Independent System": "A system with exactly one unique solution (intersecting lines).",
            "Dependent System": "A system with infinitely many solutions (coincident lines).",
            "Substitution Method": "Solve one equation for one variable and substitute into the other.",
            "Elimination Method": "Add or subtract equations to eliminate one variable.",
            "Cross-Multiplication Method": "A formula-based method for solving two linear equations.",
            "Word Problem": "A real-world situation translated into simultaneous equations."
        },
        "key_concepts": {
            "two_variables": "Two equations are needed to solve for two unknowns.",
            "graphical_interpretation": "Solution is the point of intersection of two lines.",
            "unique_solution": "Lines intersect at one point when slopes are different.",
            "no_solution": "Parallel lines (same slope, different intercepts).",
            "infinite_solutions": "Coincident lines (same slope and intercept).",
            "substitution": "Good when one variable is easily isolated.",
            "elimination": "Good when coefficients can be easily matched.",
            "verification": "Always substitute the solution back into both equations."
        },
        "formulas": {
            "substitution": "Solve eq1 for x, substitute in eq2.",
            "elimination": "Multiply to match coefficients, then add/subtract.",
            "cross_mult": "x/(b₁c₂ − b₂c₁) = y/(c₁a₂ − c₂a₁) = 1/(a₁b₂ − a₂b₁)",
            "condition_unique": "a₁/a₂ ≠ b₁/b₂ (unique solution)",
            "condition_no_sol": "a₁/a₂ = b₁/b₂ ≠ c₁/c₂ (no solution)",
            "condition_inf": "a₁/a₂ = b₁/b₂ = c₁/c₂ (infinite solutions)",
            "sum_diff": "If sum = S and diff = D, then x = (S+D)/2, y = (S−D)/2"
        },
        "worked_examples": [
            "Solve: 2x + 3y = 12, x − y = 1. From eq2: x = y + 1. Sub: 2(y+1) + 3y = 12 → 5y = 10 → y = 2, x = 3.",
            "Solve: 3x + 2y = 11, 2x − 3y = 3. Multiply: 9x + 6y = 33, 4x − 6y = 6. Add: 13x = 39 → x = 3, y = 1.",
            "Sum of two numbers is 45, their difference is 7. Numbers: x = 26, y = 19.",
            "Solve: x/2 + y/3 = 3, x/3 + y/2 = 3. Solution: x = 3.6, y = 3.6.",
            "A fraction becomes 1/2 when 1 is added to numerator. When 3 is added to denominator, it becomes 1/3. Fraction = 3/7.",
            "Solve graphically: y = 2x + 1 and y = −x + 4. Intersection at (1, 3)."
        ],
        "exercises": [
            {"question": "Solve: 2x + y = 7, x − y = 2.", "answer": "x = 3, y = 1"},
            {"question": "Solve: 3x + 4y = 18, 2x − y = 5.", "answer": "x = 2.6, y = 0.2"},
            {"question": "The sum of two numbers is 50 and their difference is 10. Find the numbers.", "answer": "30 and 20"},
            {"question": "Solve: x + 2y = 8, 2x + 4y = 16.", "answer": "Infinitely many solutions (dependent)"},
            {"question": "Solve: 2x + 3y = 12, 4x + 6y = 20.", "answer": "No solution (inconsistent)"},
            {"question": "A two-digit number has digits summing to 9. If 27 is subtracted, digits reverse. Find the number.", "answer": "63"},
            {"question": "Solve: 5x − 2y = 19, 3x + 4y = 17.", "answer": "x = 3, y = 2"}
        ],
        "key_facts": [
            "Two distinct linear equations in two variables usually have a unique solution.",
            "Parallel lines have the same slope but different y-intercepts.",
            "Coincident lines have the same slope and same y-intercept.",
            "Word problems require defining variables and forming two equations.",
            "The cross-multiplication method is a quick formula-based approach.",
            "Always verify solutions by substituting into both original equations."
        ],
        "enriched_topics": [
            {
                "topic": "Word Problems on Simultaneous Equations",
                "sub_topic": "Translating Real-World Situations into Equations",
                "detailed_content": "Word problems require careful reading and variable definition. Common types: (1) Number problems (sum, difference, digits), (2) Age problems (past, present, future ages), (3) Mixture problems (concentrations, prices), (4) Distance-Speed-Time problems, (5) Geometry problems (angles, perimeters). Strategy: Define two variables, form two equations from the given conditions, solve using any method, and verify the answer makes sense in context. Practice with varied problem types builds algebraic thinking.",
                "key_concepts": ["word problems", "variable definition", "equation formation", "verification", "problem types"],
                "formulas": ["Distance = Speed × Time", "Percentage = (Part/Whole) × 100"],
                "examples": ["Age problem: Father is 3× son's age; in 12 years, 2×. Son = 12, Father = 36", "Mixture: 20% and 50% solutions to make 30% → ratio 2:1"],
                "experiment": "Create and solve a word problem about two trains traveling towards each other."
            }
        ]
    },
    {
        "id": 7,
        "title": "Indices (Exponents)",
        "definitions": {
            "Index/Exponent": "The small number written above and to the right of a base, showing how many times it is multiplied.",
            "Base": "The number being raised to a power.",
            "Power": "The result of raising a base to an exponent; also the exponent itself.",
            "Zero Index": "Any non-zero number raised to the power 0 equals 1 (a⁰ = 1).",
            "Negative Index": "A negative exponent gives the reciprocal: a⁻ⁿ = 1/aⁿ.",
            "Fractional Index": "a^(1/n) = ⁿ√a (nth root); a^(m/n) = (ⁿ√a)ᵐ.",
            "Square Root": "a^(1/2) = √a.",
            "Cube Root": "a^(1/3) = ³√a.",
            "Scientific Notation": "Writing numbers as a × 10ⁿ where 1 ≤ a < 10.",
            "Standard Form": "Same as scientific notation."
        },
        "key_concepts": {
            "product_law": "aᵐ × aⁿ = aᵐ⁺ⁿ.",
            "quotient_law": "aᵐ ÷ aⁿ = aᵐ⁻ⁿ.",
            "power_law": "(aᵐ)ⁿ = aᵐⁿ.",
            "product_power": "(ab)ⁿ = aⁿbⁿ.",
            "quotient_power": "(a/b)ⁿ = aⁿ/bⁿ.",
            "zero_law": "a⁰ = 1 (a ≠ 0).",
            "negative_law": "a⁻ⁿ = 1/aⁿ.",
            "fractional_law": "a^(1/n) = ⁿ√a.",
            "scientific_notation": "Used for very large and very small numbers.",
            "comparison": "To compare, express with same base or same exponent."
        },
        "formulas": {
            "product": "aᵐ × aⁿ = aᵐ⁺ⁿ",
            "quotient": "aᵐ ÷ aⁿ = aᵐ⁻ⁿ",
            "power_of_power": "(aᵐ)ⁿ = aᵐⁿ",
            "power_of_product": "(ab)ⁿ = aⁿbⁿ",
            "power_of_quotient": "(a/b)ⁿ = aⁿ/bⁿ",
            "zero": "a⁰ = 1 (a ≠ 0)",
            "negative": "a⁻ⁿ = 1/aⁿ",
            "fractional": "a^(m/n) = (ⁿ√a)ᵐ = ⁿ√(aᵐ)",
            "scientific": "N = a × 10ⁿ, 1 ≤ a < 10"
        },
        "worked_examples": [
            "Simplify: 2³ × 2⁵ = 2⁸ = 256.",
            "Simplify: 5⁷ ÷ 5⁴ = 5³ = 125.",
            "Simplify: (3²)⁴ = 3⁸ = 6561.",
            "Evaluate: 8^(2/3) = (³√8)² = 2² = 4.",
            "Simplify: 4⁻² = 1/4² = 1/16.",
            "Express 0.0000345 in scientific notation: 3.45 × 10⁻⁵."
        ],
        "exercises": [
            {"question": "Simplify: 3⁴ × 3².", "answer": "3⁶ = 729"},
            {"question": "Simplify: 10⁸ ÷ 10⁵.", "answer": "10³ = 1000"},
            {"question": "Evaluate: 27^(2/3).", "answer": "(³√27)² = 3² = 9"},
            {"question": "Simplify: (2x³)⁴.", "answer": "16x¹²"},
            {"question": "Evaluate: 16^(−1/2).", "answer": "1/√16 = 1/4"},
            {"question": "Express 5600000 in scientific notation.", "answer": "5.6 × 10⁶"},
            {"question": "Simplify: (a²b³)⁵.", "answer": "a¹⁰b¹⁵"}
        ],
        "key_facts": [
            "Any non-zero number to the power 0 is 1.",
            "A negative exponent means reciprocal.",
            "A fractional exponent a^(1/n) represents the nth root.",
            "Scientific notation makes very large/small numbers manageable.",
            "The laws of indices apply to positive, negative, and fractional exponents.",
            "0⁰ is undefined."
        ],
        "enriched_topics": [
            {
                "topic": "Fractional Exponents and Roots",
                "sub_topic": "Connecting Indices with Surds",
                "detailed_content": "Fractional exponents provide a bridge between indices and surds. The expression a^(1/n) means the nth root of a, written as ⁿ√a. For a^(m/n), we can either take the nth root first and then raise to power m, or raise to power m first and then take the nth root. For example, 8^(2/3) = (³√8)² = 2² = 4, or 8^(2/3) = ³√(8²) = ³√64 = 4. This connection allows us to use index laws for simplifying surd expressions and vice versa.",
                "key_concepts": ["fractional exponent", "nth root", "surd", "connection", "simplification"],
                "formulas": ["a^(1/n) = ⁿ√a", "a^(m/n) = (ⁿ√a)ᵐ"],
                "examples": ["16^(3/4) = (⁴√16)³ = 2³ = 8", "32^(2/5) = (⁵√32)² = 2² = 4"],
                "experiment": "Simplify: 64^(5/6) and verify using both methods (root first vs power first)."
            }
        ]
    },
    {
        "id": 8,
        "title": "Logarithms",
        "definitions": {
            "Logarithm": "If aˣ = N, then x = logₐN. The logarithm is the exponent to which the base must be raised to get N.",
            "Base": "The number a in logₐN; must be positive and ≠ 1.",
            "Common Logarithm": "Logarithm with base 10, written as log N (or log₁₀N).",
            "Natural Logarithm": "Logarithm with base e (≈ 2.718), written as ln N.",
            "Characteristic": "The integer part of a common logarithm.",
            "Mantissa": "The decimal part of a common logarithm (always positive).",
            "Antilogarithm": "The number whose logarithm is given; antilog(x) = 10ˣ.",
            "Log of 1": "logₐ1 = 0 for any base a.",
            "Log of Base": "logₐa = 1 for any base a.",
            "Log Table": "A table used to find logarithms and antilogarithms before calculators."
        },
        "key_concepts": {
            "log_exponent_relation": "Logarithm is the inverse of exponentiation.",
            "product_rule": "logₐ(MN) = logₐM + logₐN.",
            "quotient_rule": "logₐ(M/N) = logₐM − logₐN.",
            "power_rule": "logₐ(Mⁿ) = n logₐM.",
            "change_of_base": "logₐM = logᵦM / logᵦa.",
            "characteristic_mantissa": "log N = characteristic + mantissa.",
            "common_log": "Base 10 logarithms are most commonly used.",
            "applications": "Used in measuring earthquake intensity (Richter scale), sound (decibels), pH."
        },
        "formulas": {
            "definition": "aˣ = N ⟺ x = logₐN",
            "product": "logₐ(MN) = logₐM + logₐN",
            "quotient": "logₐ(M/N) = logₐM − logₐN",
            "power": "logₐ(Mⁿ) = n logₐM",
            "change_base": "logₐM = logᵦM / logᵦa",
            "log_1": "logₐ1 = 0",
            "log_base": "logₐa = 1",
            "antilog": "antilog(x) = 10ˣ",
            "characteristic": "For N > 1: characteristic = (number of digits − 1)"
        },
        "worked_examples": [
            "Find log₂8: 2³ = 8, so log₂8 = 3.",
            "Simplify: log 6 + log 4 = log 24.",
            "Simplify: log 100 − log 10 = log 10 = 1.",
            "Simplify: 2 log 3 + 3 log 2 = log 9 + log 8 = log 72.",
            "Find x: log₃x = 4 → x = 3⁴ = 81.",
            "Find the characteristic of log 3456: 3 (4 digits − 1)."
        ],
        "exercises": [
            {"question": "Find log₅125.", "answer": "3 (since 5³ = 125)"},
            {"question": "Simplify: log 2 + log 50.", "answer": "log 100 = 2"},
            {"question": "Simplify: 3 log 2 − log 4.", "answer": "log 8 − log 4 = log 2"},
            {"question": "Find x: log₂x = 5.", "answer": "x = 2⁵ = 32"},
            {"question": "Find the characteristic of log 78.3.", "answer": "1 (2 digits − 1)"},
            {"question": "Simplify: log 8 / log 2.", "answer": "log₂8 = 3"},
            {"question": "If log 2 = 0.3010, find log 8.", "answer": "3 × 0.3010 = 0.9030"}
        ],
        "key_facts": [
            "Logarithm is the inverse operation of exponentiation.",
            "Common logarithms (base 10) are used in most calculations.",
            "The characteristic of log N (N > 1) = number of digits in N − 1.",
            "The mantissa is always positive and found from log tables.",
            "logₐM = logᵦM / logᵦa (change of base formula).",
            "Logarithms convert multiplication into addition."
        ],
        "enriched_topics": [
            {
                "topic": "Real-World Applications of Logarithms",
                "sub_topic": "Logarithmic Scales in Science and Engineering",
                "detailed_content": "Logarithms are used in many scientific measurements. The Richter scale measures earthquake intensity logarithmically: each whole number increase represents a 10-fold increase in amplitude. The decibel scale measures sound intensity: dB = 10 log(I/I₀). The pH scale measures acidity: pH = −log[H⁺]. These logarithmic scales allow us to represent enormous ranges of values in manageable numbers. For example, the difference between a magnitude 6 and magnitude 9 earthquake is 1000 times in amplitude.",
                "key_concepts": ["Richter scale", "decibels", "pH", "logarithmic scale", "scientific applications"],
                "formulas": ["Richter: M = log₁₀(A/A₀)", "dB = 10 log₁₀(I/I₀)", "pH = −log₁₀[H⁺]"],
                "examples": ["Magnitude 7 earthquake is 100× stronger than magnitude 5", "pH 3 is 100× more acidic than pH 5"],
                "experiment": "Calculate how many times more intense a 8.0 earthquake is compared to a 5.0 earthquake."
            }
        ]
    },
    {
        "id": 9,
        "title": "Triangles (Congruence and Inequality)",
        "definitions": {
            "Triangle": "A polygon with three sides, three angles, and three vertices.",
            "Congruent Triangles": "Triangles that are identical in shape and size; all corresponding sides and angles are equal.",
            "SSS Rule": "If three sides of one triangle equal three sides of another, the triangles are congruent.",
            "SAS Rule": "If two sides and the included angle of one triangle equal those of another, they are congruent.",
            "ASA Rule": "If two angles and the included side of one triangle equal those of another, they are congruent.",
            "RHS Rule": "If the hypotenuse and one side of a right triangle equal those of another, they are congruent.",
            "CPCT": "Corresponding Parts of Congruent Triangles are equal.",
            "Triangle Inequality": "The sum of any two sides of a triangle is greater than the third side.",
            "Exterior Angle": "An angle formed by extending one side of a triangle; equals the sum of the two opposite interior angles.",
            "Median": "A line segment from a vertex to the midpoint of the opposite side."
        },
        "key_concepts": {
            "congruence_criteria": "SSS, SAS, ASA, AAS, RHS are the five congruence rules.",
            "cpct": "Once triangles are proven congruent, all corresponding parts are equal.",
            "inequality_theorem": "The greater side has the greater angle opposite to it, and vice versa.",
            "exterior_angle": "Exterior angle = sum of two opposite interior angles.",
            "triangle_sum": "Sum of interior angles = 180°.",
            "median_properties": "Medians meet at the centroid, which divides each median in 2:1 ratio.",
            "altitude": "Perpendicular from a vertex to the opposite side.",
            "bisector": "Angle bisector divides the opposite side in the ratio of adjacent sides."
        },
        "formulas": {
            "angle_sum": "∠A + ∠B + ∠C = 180°",
            "exterior_angle": "∠ext = ∠A + ∠B (opposite interior angles)",
            "inequality": "AB + BC > AC, AB + AC > BC, BC + AC > AB",
            "area": "Area = ½ × base × height",
            "heron": "Area = √[s(s−a)(s−b)(s−c)], s = (a+b+c)/2",
            "centroid": "Centroid divides median in ratio 2:1",
            "median_length": "mₐ = ½√(2b² + 2c² − a²)"
        },
        "worked_examples": [
            "Prove: If two sides of a triangle are equal, the angles opposite to them are equal (isosceles triangle theorem).",
            "In △ABC, ∠A = 50°, ∠B = 60°. Find ∠C: ∠C = 180° − 50° − 60° = 70°.",
            "Prove △ABC ≅ △DEF by SSS: AB = DE = 5, BC = EF = 7, AC = DF = 8.",
            "The exterior angle of a triangle is 110° and one opposite interior angle is 40°. Find the other: 110° − 40° = 70°.",
            "Can a triangle have sides 3, 4, 8? No, because 3 + 4 = 7 < 8 (violates triangle inequality).",
            "In a right triangle, if one leg is 3 and hypotenuse is 5, the other leg = √(25 − 9) = 4."
        ],
        "exercises": [
            {"question": "State the SSS congruence rule.", "answer": "If three sides of one triangle equal three sides of another, the triangles are congruent."},
            {"question": "In △ABC, ∠A = 40°, ∠B = 75°. Find ∠C.", "answer": "∠C = 65°"},
            {"question": "Can sides 5, 7, 13 form a triangle? Why/why not?", "answer": "No; 5 + 7 = 12 < 13."},
            {"question": "The exterior angle of a triangle is 125° and one opposite angle is 55°. Find the other.", "answer": "70°"},
            {"question": "State the RHS congruence rule.", "answer": "If hypotenuse and one side of a right triangle equal those of another, they are congruent."},
            {"question": "In an isosceles triangle, the vertex angle is 40°. Find the base angles.", "answer": "Each base angle = 70°"},
            {"question": "Find the area of a triangle with sides 3, 4, 5.", "answer": "Right triangle; Area = ½ × 3 × 4 = 6 sq units"}
        ],
        "key_facts": [
            "Sum of interior angles of a triangle = 180°.",
            "Exterior angle = sum of two opposite interior angles.",
            "The side opposite the larger angle is longer.",
            "SSS, SAS, ASA, AAS, and RHS are congruence criteria.",
            "AAA (angle-angle-angle) proves similarity, NOT congruence.",
            "The perpendicular from a point to a line is the shortest distance."
        ],
        "enriched_topics": [
            {
                "topic": "Triangle Congruence Proofs",
                "sub_topic": "Building Logical Arguments in Geometry",
                "detailed_content": "Proving triangle congruence is foundational to geometric reasoning. A proof typically: (1) Identify the two triangles, (2) List the given information, (3) State the congruence criterion used (SSS, SAS, ASA, AAS, RHS), (4) Conclude CPCT. For example, to prove the base angles of an isosceles triangle are equal, draw the median to the base, creating two triangles. By SSS (two equal sides + common median), the triangles are congruent, so the base angles (CPCT) are equal. This skill develops logical thinking essential for advanced geometry.",
                "key_concepts": ["proof structure", "congruence criterion", "CPCT", "logical reasoning", "isosceles theorem"],
                "formulas": ["SSS, SAS, ASA, AAS, RHS"],
                "examples": ["Prove: Diagonals of a parallelogram bisect each other", "Prove: Angle in a semicircle is 90°"],
                "experiment": "Prove that the medians of an equilateral triangle are equal using congruence."
            }
        ]
    },
    {
        "id": 10,
        "title": "Isosceles Triangles",
        "definitions": {
            "Isosceles Triangle": "A triangle with at least two equal sides. The equal sides are called legs; the third is the base.",
            "Equilateral Triangle": "A triangle with all three sides equal. All angles are 60°.",
            "Scalene Triangle": "A triangle with no two sides equal.",
            "Vertex Angle": "The angle between the two equal sides of an isosceles triangle.",
            "Base Angles": "The two equal angles opposite the equal sides in an isosceles triangle.",
            "Axis of Symmetry": "The line of symmetry in an isosceles triangle (from vertex to midpoint of base).",
            "Converse of Isosceles Theorem": "If two angles of a triangle are equal, the sides opposite them are equal.",
            "Equiangular Triangle": "A triangle with all three angles equal (each 60°); same as equilateral."
        },
        "key_concepts": {
            "base_angle_theorem": "Angles opposite equal sides are equal.",
            "converse": "Sides opposite equal angles are equal.",
            "equilateral_property": "All sides and all angles (60°) are equal.",
            "symmetry": "Isosceles triangle has one line of symmetry.",
            "altitude_bisector": "In an isosceles triangle, the altitude from the vertex bisects the base and the vertex angle.",
            "equilateral_height": "Height of equilateral triangle = (√3/2) × side.",
            "equilateral_area": "Area = (√3/4) × side².",
            "classification": "Triangles classified by sides (scalene, isosceles, equilateral) and angles (acute, right, obtuse)."
        },
        "formulas": {
            "base_angles": "If AB = AC, then ∠B = ∠C",
            "equilateral_angle": "Each angle = 60°",
            "equilateral_height": "h = (√3/2) × a",
            "equilateral_area": "A = (√3/4) × a²",
            "isosceles_area": "A = ½ × base × height",
            "vertex_angle": "Vertex angle = 180° − 2 × base angle",
            "base_from_vertex": "Base angle = (180° − vertex angle) / 2"
        },
        "worked_examples": [
            "In an isosceles triangle, the vertex angle is 40°. Find the base angles: (180° − 40°)/2 = 70° each.",
            "An isosceles triangle has base angles of 55° each. Find the vertex angle: 180° − 110° = 70°.",
            "Find the height of an equilateral triangle with side 10 cm: h = (√3/2) × 10 = 5√3 ≈ 8.66 cm.",
            "Find the area of an equilateral triangle with side 6 cm: A = (√3/4) × 36 = 9√3 ≈ 15.59 cm².",
            "Prove: In an equilateral triangle, all angles are 60°.",
            "If two angles of a triangle are 70° each, what type of triangle is it? Isosceles (sides opposite equal angles are equal)."
        ],
        "exercises": [
            {"question": "Define an isosceles triangle.", "answer": "A triangle with at least two equal sides."},
            {"question": "The vertex angle of an isosceles triangle is 100°. Find the base angles.", "answer": "40° each"},
            {"question": "Find the height of an equilateral triangle with side 8 cm.", "answer": "4√3 ≈ 6.93 cm"},
            {"question": "Find the area of an equilateral triangle with side 10 cm.", "answer": "25√3 ≈ 43.3 cm²"},
            {"question": "State the converse of the isosceles triangle theorem.", "answer": "If two angles are equal, the sides opposite them are equal."},
            {"question": "One angle of an isosceles triangle is 90°. Find the other two angles.", "answer": "45° each"},
            {"question": "If each equal side of an isosceles triangle is 5 cm and the base is 6 cm, find the perimeter.", "answer": "5 + 5 + 6 = 16 cm"}
        ],
        "key_facts": [
            "In an isosceles triangle, angles opposite equal sides are equal.",
            "An equilateral triangle is a special isosceles triangle where all three sides are equal.",
            "The altitude to the base of an isosceles triangle bisects the base and the vertex angle.",
            "Each angle of an equilateral triangle is 60°.",
            "Area of equilateral triangle = (√3/4) × a².",
            "Height of equilateral triangle = (√3/2) × a."
        ],
        "enriched_topics": [
            {
                "topic": "Properties of Isosceles and Equilateral Triangles",
                "sub_topic": "Angle-Side Relationships",
                "detailed_content": "In an isosceles triangle, the two equal sides are called legs and the third side is the base. The angle between the legs is the vertex angle, and the two angles at the base are equal (base angles). The altitude from the vertex to the base bisects both the base and the vertex angle, creating two congruent right triangles. In an equilateral triangle, all sides and angles are equal (each angle = 60°). The altitude, median, angle bisector, and perpendicular bisector from any vertex all coincide. The area formula (√3/4)a² and height formula (√3/2)a are derived using the Pythagorean theorem.",
                "key_concepts": ["isosceles", "equilateral", "vertex angle", "base angle", "altitude", "congruence", "Pythagorean theorem"],
                "formulas": ["Height = (√3/2) × a", "Area = (√3/4) × a²", "Base angle = (180° − vertex)/2"],
                "examples": ["Side 6 cm → Height = 3√3 ≈ 5.2 cm, Area = 9√3 ≈ 15.6 cm²", "Vertex 120° → Base angles = 30° each"],
                "experiment": "Draw an isosceles triangle with sides 7 cm, 7 cm, 5 cm. Measure the altitude to the base and verify it bisects the base."
            }
        ]
    },
    {
        "id": 11,
        "title": "Inequalities",
        "definitions": {
            "Inequality": "A mathematical statement that compares two expressions using symbols <, >, ≤, or ≥.",
            "Linear Inequality": "An inequality in one variable of the degree 1, e.g., 2x + 3 > 7.",
            "Solution Set": "The set of all values of the variable that make the inequality true.",
            "Replacement Set": "The set from which values of the variable are chosen.",
            "Replacement Set (Integers)": "When the replacement set is the set of integers ℤ.",
            "Replacement Set (Natural Numbers)": "When the replacement set is the set of natural numbers ℕ.",
            "Replacement Set (Whole Numbers)": "When the replacement set is the set of whole numbers 𝕎."
        },
        "key_concepts": {
            "greater_than": "a > b means a is strictly greater than b.",
            "less_than": "a < b means a is strictly less than b.",
            "greater_equal": "a ≥ b means a is greater than or equal to b.",
            "less_equal": "a ≤ b means a is less than or equal to b.",
            "addition_property": "Adding the same number to both sides of an inequality preserves the inequality.",
            "subtraction_property": "Subtracting the same number from both sides preserves the inequality.",
            "multiplication_positive": "Multiplying both sides by a positive number preserves the inequality.",
            "multiplication_negative": "Multiplying both sides by a negative number reverses the inequality.",
            "division_positive": "Dividing both sides by a positive number preserves the inequality.",
            "division_negative": "Dividing both sides by a negative number reverses the inequality."
        },
        "formulas": {
            "add": "If a > b, then a + c > b + c",
            "sub": "If a > b, then a − c > b − c",
            "mult_pos": "If a > b and c > 0, then ac > bc",
            "mult_neg": "If a > b and c < 0, then ac < bc",
            "div_pos": "If a > b and c > 0, then a/c > b/c",
            "div_neg": "If a > b and c < 0, then a/c < b/c"
        },
        "worked_examples": [
            "Solve 2x + 3 > 7: 2x > 4, x > 2. Solution set (natural numbers) = {3, 4, 5, ...}.",
            "Solve 3x − 5 ≤ 10: 3x ≤ 15, x ≤ 5. Solution set (whole numbers) = {0, 1, 2, 3, 4, 5}.",
            "Solve −2x > 6: x < −3 (inequality reversed). Solution set (integers) = {..., −6, −5, −4}.",
            "Solve 4 − 3x ≥ 1: −3x ≥ −3, x ≤ 1.",
            "Solve 5x + 2 < 17: 5x < 15, x < 3.",
            "Solve x/2 + 1 ≥ 4: x/2 ≥ 3, x ≥ 6."
        ],
        "exercises": [
            {"question": "Solve 3x + 2 > 11 for x ∈ ℕ.", "answer": "x > 3, so {4, 5, 6, ...}"},
            {"question": "Solve 2x − 4 ≤ 6 for x ∈ 𝕎.", "answer": "x ≤ 5, so {0, 1, 2, 3, 4, 5}"},
            {"question": "Solve −3x > 12 for x ∈ ℤ.", "answer": "x < −4, so {..., −7, −6, −5}"},
            {"question": "Solve 5 − 2x ≥ 1.", "answer": "x ≤ 2"},
            {"question": "Solve 4x/3 < 8.", "answer": "x < 6"},
            {"question": "Solve 7 − x > 2 for x ∈ ℕ.", "answer": "x < 5, so {1, 2, 3, 4}"},
            {"question": "Solve 2(x + 3) ≤ 10.", "answer": "x ≤ 2"},
            {"question": "Solve (x − 1)/2 > 3.", "answer": "x > 7"}
        ],
        "key_facts": [
            "Adding or subtracting the same number from both sides does not change the inequality sign.",
            "Multiplying or dividing by a positive number does not change the inequality sign.",
            "Multiplying or dividing by a negative number REVERSES the inequality sign.",
            "Strict inequalities (<, >) do not include the boundary value.",
            "Non-strict inequalities (≤, ≥) include the boundary value.",
            "The solution set depends on the replacement set chosen."
        ],
        "enriched_topics": [
            {
                "topic": "Solving Linear Inequalities with Number Line Representation",
                "sub_topic": "Graphical Solution of Inequalities",
                "detailed_content": "Linear inequalities can be solved using the same algebraic techniques as equations, with one critical difference: when multiplying or dividing both sides by a negative number, the inequality sign must be reversed. The solution is often represented on a number line. An open circle (○) is used for strict inequalities (<, >) to show the boundary is not included, while a closed circle (●) is used for non-strict inequalities (≤, ≥) to show the boundary is included. The arrow direction shows all values in the solution set. The replacement set (ℕ, 𝕎, or ℤ) restricts which values are valid solutions.",
                "key_concepts": ["number line", "open circle", "closed circle", "solution set", "replacement set", "reversal rule"],
                "formulas": ["x > a → open circle at a, arrow right", "x ≤ a → closed circle at a, arrow left"],
                "examples": ["x > 3 on number line: ○ at 3, arrow right", "x ≤ 5 on number line: ● at 5, arrow left"],
                "experiment": "Solve 2x − 3 < 7 and represent the solution on a number line for x ∈ ℤ. Mark the first 5 solution values."
            }
        ]
    },
    {
        "id": 12,
        "title": "Mid Point and Its Converse Including Intercept Theorem",
        "definitions": {
            "Mid Point": "The point that divides a line segment into two equal parts.",
            "Mid Point Theorem": "The line segment joining the mid points of two sides of a triangle is parallel to the third side and half its length.",
            "Converse of Mid Point Theorem": "The line drawn through the mid point of one side of a triangle parallel to another side bisects the third side.",
            "Intercept": "The portion of a line cut off between two other lines.",
            "Intercept Theorem": "If a set of parallel lines makes equal intercepts on one transversal, they make equal intercepts on any other transversal.",
            "Transversal": "A line that intersects two or more other lines.",
            "Trapezium Mid Point Theorem": "The line joining the mid points of the non-parallel sides of a trapezium is parallel to the parallel sides and equal to half their sum."
        },
        "key_concepts": {
            "midpoint_formula": "Mid point of (x₁, y₁) and (x₂, y₂) = ((x₁+x₂)/2, (y₁+y₂)/2).",
            "parallel": "The line joining mid points is parallel to the third side.",
            "half_length": "The line joining mid points is half the length of the third side.",
            "converse_application": "Used to prove that a line bisects the third side.",
            "intercept_equality": "Equal intercepts on one transversal → equal intercepts on all transversals.",
            "trapezium_property": "Mid line of trapezium = ½(sum of parallel sides)."
        },
        "formulas": {
            "midpoint": "M = ((x₁+x₂)/2, (y₁+y₂)/2)",
            "midsegment_triangle": "DE = ½ BC (where D, E are mid points of AB, AC)",
            "midsegment_trapezium": "MN = ½(AB + CD) (where M, N are mid points of non-parallel sides)",
            "intercept": "If AP = PQ = QB, then A'P' = P'Q' = Q'B' on any transversal"
        },
        "worked_examples": [
            "In △ABC, D and E are mid points of AB and AC. If BC = 10 cm, find DE: DE = ½ × 10 = 5 cm.",
            "Find the mid point of A(2, 4) and B(6, 8): M = ((2+6)/2, (4+8)/2) = (4, 6).",
            "In a trapezium, parallel sides are 8 cm and 12 cm. Find the mid line: ½(8+12) = 10 cm.",
            "D is the mid point of AB in △ABC. DE ∥ BC meets AC at E. If AE = 5 cm, find EC: EC = 5 cm (converse).",
            "Three parallel lines cut a transversal into equal segments of 4 cm each. On another transversal, the total length is 24 cm. Find each intercept: 24/3 = 8 cm.",
            "In △PQR, M and N are mid points of PQ and PR. If MN = 7 cm, find QR: QR = 2 × 7 = 14 cm."
        ],
        "exercises": [
            {"question": "State the Mid Point Theorem.", "answer": "The line joining mid points of two sides of a triangle is parallel to the third side and half its length."},
            {"question": "Find the mid point of (−3, 5) and (7, −1).", "answer": "(2, 2)"},
            {"question": "In △ABC, D, E are mid points of AB, AC. If DE = 6 cm, find BC.", "answer": "12 cm"},
            {"question": "Parallel sides of a trapezium are 10 cm and 16 cm. Find the mid line.", "answer": "13 cm"},
            {"question": "State the converse of the Mid Point Theorem.", "answer": "A line through the mid point of one side, parallel to another, bisects the third side."},
            {"question": "If three parallel lines make equal intercepts on one transversal, what about another?", "answer": "They make equal intercepts on any other transversal."},
            {"question": "D is mid point of AB, E is mid point of AC. DE = 4.5 cm. Find BC.", "answer": "9 cm"},
            {"question": "Find the mid point of (0, 0) and (10, 8).", "answer": "(5, 4)"}
        ],
        "key_facts": [
            "The Mid Point Theorem applies to any triangle regardless of its type.",
            "The line joining mid points creates a smaller triangle similar to the original with ratio 1:2.",
            "The converse of the Mid Point Theorem is used to prove bisection.",
            "The Intercept Theorem is fundamental in proving properties of parallel lines.",
            "The mid line of a trapezium is parallel to both parallel sides.",
            "Mid point coordinates are the averages of the endpoint coordinates."
        ],
        "enriched_topics": [
            {
                "topic": "Applications of the Mid Point Theorem in Coordinate Geometry",
                "sub_topic": "Combining Algebra and Geometry",
                "detailed_content": "The Mid Point Theorem bridges geometry and coordinate geometry. When vertices of a triangle are given as coordinates, the mid points can be found using the midpoint formula. This allows us to verify the Mid Point Theorem algebraically: the slope of the mid-segment equals the slope of the third side (proving parallelism), and the distance formula confirms the half-length relationship. The theorem extends to quadrilaterals: joining the mid points of any quadrilateral's sides forms a parallelogram (Varignon's theorem). These concepts are foundational for vector geometry and are widely used in engineering and computer graphics.",
                "key_concepts": ["coordinate geometry", "slope", "distance formula", "Varignon's theorem", "parallelogram", "vectors"],
                "formulas": ["Slope = (y₂−y₁)/(x₂−x₁)", "Distance = √((x₂−x₁)² + (y₂−y₁)²)"],
                "examples": ["A(0,0), B(4,0), C(0,6) → mid points (2,0), (0,3), (2,3) form a triangle with sides half of original", "Any quadrilateral's mid points form a parallelogram"],
                "experiment": "Draw any quadrilateral ABCD. Mark mid points of all four sides and join them. Measure to verify the resulting figure is a parallelogram."
            }
        ]
    },
    {
        "id": 13,
        "title": "Pythagoras Theorem",
        "definitions": {
            "Pythagoras Theorem": "In a right-angled triangle, the square of the hypotenuse equals the sum of squares of the other two sides.",
            "Hypotenuse": "The side opposite the right angle; the longest side of a right triangle.",
            "Perpendicular": "The side opposite to a given angle (other than the right angle).",
            "Base": "The side adjacent to a given angle (other than the hypotenuse).",
            "Pythagorean Triple": "A set of three positive integers (a, b, c) satisfying a² + b² = c².",
            "Converse of Pythagoras Theorem": "If the square of the longest side equals the sum of squares of the other two, the triangle is right-angled.",
            "Right Triangle": "A triangle with one angle equal to 90°."
        },
        "key_concepts": {
            "theorem_statement": "In right △ABC with ∠B = 90°, AC² = AB² + BC².",
            "converse": "If c² = a² + b², then the angle opposite c is 90°.",
            "triples": "Common triples: (3,4,5), (5,12,13), (8,15,17), (7,24,25), (20,21,29).",
            "application_diagonal": "Diagonal of rectangle = √(l² + b²).",
            "application_distance": "Distance between two points using right triangle.",
            "altitude_on_hypotenuse": "The altitude to the hypotenuse creates two smaller triangles similar to the original."
        },
        "formulas": {
            "theorem": "c² = a² + b² (c = hypotenuse)",
            "hypotenuse": "c = √(a² + b²)",
            "side": "a = √(c² − b²)",
            "diagonal_rectangle": "d = √(l² + b²)",
            "diagonal_cube": "d = a√3",
            "diagonal_cuboid": "d = √(l² + b² + h²)"
        },
        "worked_examples": [
            "A right triangle has legs 3 cm and 4 cm. Find the hypotenuse: √(9+16) = √25 = 5 cm.",
            "Hypotenuse = 13 cm, one leg = 5 cm. Find the other leg: √(169−25) = √144 = 12 cm.",
            "Find the diagonal of a rectangle 8 cm × 6 cm: √(64+36) = √100 = 10 cm.",
            "A ladder 10 m long reaches a window 8 m high. Find the distance of the foot from the wall: √(100−64) = √36 = 6 m.",
            "Check if (6, 8, 10) is a Pythagorean triple: 36 + 64 = 100 = 10². Yes.",
            "Find the diagonal of a cube with side 5 cm: 5√3 ≈ 8.66 cm."
        ],
        "exercises": [
            {"question": "State the Pythagoras Theorem.", "answer": "In a right triangle, the square of the hypotenuse equals the sum of squares of the other two sides."},
            {"question": "Find the hypotenuse of a right triangle with legs 6 cm and 8 cm.", "answer": "10 cm"},
            {"question": "The hypotenuse is 17 cm and one side is 8 cm. Find the other side.", "answer": "15 cm"},
            {"question": "Is (9, 12, 15) a Pythagorean triple?", "answer": "Yes, 81 + 144 = 225 = 15²"},
            {"question": "Find the diagonal of a square with side 10 cm.", "answer": "10√2 ≈ 14.14 cm"},
            {"question": "A tree breaks 5 m from the ground and the top touches the ground 12 m away. Find the original height.", "answer": "5 + 13 = 18 m"},
            {"question": "Find the distance between points (0,0) and (3,4).", "answer": "5 units"},
            {"question": "The diagonal of a rectangle is 25 cm and its length is 24 cm. Find the breadth.", "answer": "7 cm"}
        ],
        "key_facts": [
            "Pythagoras was a Greek mathematician (c. 570–495 BCE).",
            "The theorem only applies to right-angled triangles.",
            "Pythagorean triples can be scaled (e.g., 6-8-10 is 3-4-5 × 2).",
            "The converse is used to verify if a triangle is right-angled.",
            "The diagonal of a square with side a is a√2.",
            "The diagonal of a cube with side a is a√3."
        ],
        "enriched_topics": [
            {
                "topic": "Proofs and Applications of the Pythagoras Theorem",
                "sub_topic": "Geometric and Algebraic Proofs",
                "detailed_content": "The Pythagoras Theorem has numerous proofs. The classic geometric proof uses squares constructed on each side of a right triangle, showing the area of the square on the hypotenuse equals the sum of areas on the other two sides. An algebraic proof uses four congruent right triangles arranged in a square. The theorem has vast applications: calculating distances, designing buildings, navigation, computer graphics (distance between pixels), and even in Einstein's theory of relativity. Pythagorean triples have been studied for thousands of years; the Babylonians knew them over 1000 years before Pythagoras. The theorem generalizes to higher dimensions and is the basis of the Euclidean distance formula.",
                "key_concepts": ["geometric proof", "algebraic proof", "distance formula", "Euclidean geometry", "triple generation", "applications"],
                "formulas": ["Triple: a = m²−n², b = 2mn, c = m²+n²", "Distance = √((x₂−x₁)² + (y₂−y₁)²)"],
                "examples": ["m=2, n=1 → (3, 4, 5)", "m=3, n=2 → (5, 12, 13)"],
                "experiment": "Draw a right triangle with sides 5, 12, 13. Construct squares on each side and verify the areas satisfy the theorem."
            }
        ]
    },
    {
        "id": 14,
        "title": "Rectilinear Figures",
        "definitions": {
            "Polygon": "A closed plane figure bounded by straight line segments.",
            "Convex Polygon": "A polygon where all interior angles are less than 180°.",
            "Concave Polygon": "A polygon with at least one interior angle greater than 180°.",
            "Regular Polygon": "A polygon with all sides and all angles equal.",
            "Interior Angle": "An angle formed inside a polygon at a vertex.",
            "Exterior Angle": "An angle formed by one side and the extension of an adjacent side.",
            "Diagonal": "A line segment joining two non-adjacent vertices.",
            "Quadrilateral": "A polygon with four sides."
        },
        "key_concepts": {
            "sum_interior": "Sum of interior angles of an n-gon = (n−2) × 180°.",
            "sum_exterior": "Sum of exterior angles of any polygon = 360°.",
            "each_interior_regular": "Each interior angle of a regular n-gon = (n−2)×180°/n.",
            "each_exterior_regular": "Each exterior angle of a regular n-gon = 360°/n.",
            "diagonals": "Number of diagonals in an n-gon = n(n−3)/2.",
            "quadrilateral_sum": "Sum of angles of a quadrilateral = 360°.",
            "pentagon_sum": "Sum of angles of a pentagon = 540°.",
            "hexagon_sum": "Sum of angles of a hexagon = 720°."
        },
        "formulas": {
            "interior_sum": "S = (n−2) × 180°",
            "exterior_sum": "360°",
            "each_interior": "A = (n−2)×180°/n",
            "each_exterior": "E = 360°/n",
            "diagonals": "D = n(n−3)/2",
            "interior_exterior": "Interior + Exterior = 180°"
        },
        "worked_examples": [
            "Find the sum of interior angles of a hexagon: (6−2) × 180° = 720°.",
            "Find each angle of a regular pentagon: (5−2)×180°/5 = 108°.",
            "How many diagonals does a octagon have? 8(8−3)/2 = 20.",
            "Each exterior angle of a regular polygon is 30°. Find the number of sides: 360°/30° = 12.",
            "Find the number of sides if the sum of interior angles is 1080°: (n−2)×180 = 1080, n = 8.",
            "The angles of a quadrilateral are in ratio 2:3:4:6. Find them: 2x+3x+4x+6x = 360, x = 24; angles = 48°, 72°, 96°, 144°."
        ],
        "exercises": [
            {"question": "Find the sum of interior angles of a heptagon.", "answer": "(7−2)×180° = 900°"},
            {"question": "Each interior angle of a regular polygon is 144°. Find the number of sides.", "answer": "10"},
            {"question": "How many diagonals does a decagon have?", "answer": "10(10−3)/2 = 35"},
            {"question": "Find each exterior angle of a regular hexagon.", "answer": "360°/6 = 60°"},
            {"question": "The sum of interior angles is 1440°. Find n.", "answer": "10"},
            {"question": "Can a polygon have each exterior angle = 100°? Why/why not?", "answer": "No, 360/100 is not an integer."},
            {"question": "Find the number of sides if each interior angle is 160°.", "answer": "18"},
            {"question": "The angles of a quadrilateral are x, 2x, 3x, 4x. Find x.", "answer": "x = 36°; angles = 36°, 72°, 108°, 144°"}
        ],
        "key_facts": [
            "The sum of exterior angles of any polygon (convex) is always 360°.",
            "A regular polygon is both equilateral and equiangular.",
            "The minimum number of sides for a polygon is 3 (triangle).",
            "A diagonal connects two non-adjacent vertices.",
            "As the number of sides increases, each interior angle of a regular polygon increases.",
            "A convex polygon has all diagonals inside; a concave polygon has at least one outside."
        ],
        "enriched_topics": [
            {
                "topic": "Regular Polygons and Their Symmetry",
                "sub_topic": "Geometric Properties and Construction",
                "detailed_content": "Regular polygons have fascinating symmetry properties. A regular n-gon has n lines of symmetry and rotational symmetry of order n. As n increases, a regular polygon approaches a circle. The interior angle formula (n−2)×180°/n shows that as n → ∞, each angle approaches 180°, consistent with a circle. Only three regular polygons tessellate the plane: equilateral triangle (60°), square (90°), and regular hexagon (120°), because their interior angles divide 360° evenly. Regular polygons appear throughout nature (honeycombs, crystals) and human design (tiles, art, architecture). The relationship between interior and exterior angles (summing to 180°) is key to understanding polygon geometry.",
                "key_concepts": ["symmetry", "tessellation", "rotational symmetry", "circle limit", "construction", "nature"],
                "formulas": ["Lines of symmetry = n", "Rotational order = n", "Exterior angle = 360°/n"],
                "examples": ["Equilateral triangle tessellates (6×60°=360°)", "Regular pentagon does NOT tessellate (108° doesn't divide 360°)"],
                "experiment": "Draw regular polygons with 3, 4, 5, 6, 8, 10, 12 sides. Measure each interior angle and verify the formula. Try to tessellate the plane with each."
            }
        ]
    },
    {
        "id": 15,
        "title": "Construction of Polygons",
        "definitions": {
            "Construction": "Drawing geometric figures using only a compass and straightedge (ruler without markings).",
            "Equilateral Triangle": "A triangle with all three sides equal; each angle = 60°.",
            "Square": "A quadrilateral with all sides equal and all angles 90°.",
            "Regular Hexagon": "A hexagon with all sides and angles equal; each angle = 120°.",
            "Perpendicular Bisector": "A line that bisects a segment at 90°.",
            "Angle Bisector": "A line that divides an angle into two equal parts.",
            "Circumscribed Circle": "A circle passing through all vertices of a polygon."
        },
        "key_concepts": {
            "equilateral_construction": "Using compass to mark equal arcs from endpoints of a base.",
            "square_construction": "Constructing 90° angles at endpoints of a base.",
            "hexagon_construction": "Using the radius of a circle to mark six equal arcs.",
            "perpendicular_bisector": "Found by drawing arcs from both endpoints with equal radii.",
            "angle_bisector": "Found by drawing arcs from the vertex and then from intersection points.",
            "regular_polygon": "Can be constructed by dividing a circle into equal parts."
        },
        "formulas": {
            "equilateral_angle": "60°",
            "square_angle": "90°",
            "hexagon_angle": "120°",
            "hexagon_side": "Side = radius of circumscribed circle",
            "perp_bisector": "Equidistant from both endpoints",
            "angle_bisector": "Equidistant from both arms"
        },
        "worked_examples": [
            "Construct an equilateral triangle with side 5 cm: Draw base 5 cm, arcs of radius 5 cm from both ends, join intersection.",
            "Construct a square with side 4 cm: Draw base, 90° at each end, mark 4 cm, join.",
            "Construct a regular hexagon with side 3 cm: Draw circle radius 3 cm, mark 6 points using the radius.",
            "Construct a perpendicular bisector of a 6 cm segment: Arcs from both ends, join intersections.",
            "Construct a 60° angle: Draw an arc, mark the same radius on the arc, join to vertex.",
            "Construct a 90° angle: Construct 60° + 30° or use perpendicular bisector method."
        ],
        "exercises": [
            {"question": "What tools are used in geometric construction?", "answer": "Compass and straightedge (unmarked ruler)."},
            {"question": "Construct an equilateral triangle with side 6 cm. What is each angle?", "answer": "60°"},
            {"question": "How do you construct a 90° angle?", "answer": "Using perpendicular bisector or by bisecting 180°."},
            {"question": "Why does the hexagon construction work with the circle's radius?", "answer": "The side of a regular hexagon equals the radius of its circumscribed circle."},
            {"question": "Construct a square with diagonal 6 cm.", "answer": "Draw diagonal, perpendicular bisector, mark half-diagonal on both sides."},
            {"question": "How many steps to construct an equilateral triangle?", "answer": "3 main steps: base, two arcs, join."},
            {"question": "Construct a regular hexagon inscribed in a circle of radius 4 cm.", "answer": "Mark 6 points on circle using radius 4 cm."},
            {"question": "What is the angle of an equilateral triangle?", "answer": "60°"}
        ],
        "key_facts": [
            "Only a compass and unmarked straightedge are allowed in classical construction.",
            "An equilateral triangle has all angles 60°.",
            "A regular hexagon's side equals the radius of its circumscribed circle.",
            "Not all regular polygons are constructible (e.g., regular heptagon is not).",
            "Gauss proved a regular n-gon is constructible if n is a product of a power of 2 and distinct Fermat primes.",
            "Construction develops precision and understanding of geometric properties."
        ],
        "enriched_topics": [
            {
                "topic": "Classical Geometric Constructions and Their History",
                "sub_topic": "Compass and Straightedge Constructions",
                "detailed_content": "Geometric construction with compass and straightedge is one of the oldest mathematical activities, dating back to ancient Greece. The Greeks sought to construct all figures using only these two tools. While many polygons are constructible (triangle, square, pentagon, hexagon, 15-gon, 17-gon), some famous problems were proven impossible: doubling the cube, trisecting an arbitrary angle, and squaring the circle. Pierre Wantzel (1837) and Ferdinand von Lindemann (1882) proved these impossibilities. The constructible regular n-gons are those where n = 2^k × p₁ × p₂ × ... where pᵢ are distinct Fermat primes (3, 5, 17, 257, 65537). Gauss discovered the constructibility of the 17-gon at age 19. These constructions remain fundamental in teaching geometric reasoning.",
                "key_concepts": ["compass", "straightedge", "constructibility", "Fermat primes", "impossible constructions", "Gauss"],
                "formulas": ["Constructible n = 2^k × product of distinct Fermat primes", "Fermat prime = 2^(2^n) + 1"],
                "examples": ["Constructible: 3, 4, 5, 6, 8, 10, 12, 15, 16, 17", "Not constructible: 7, 9, 11, 13, 14, 18, 19, 21"],
                "experiment": "Construct a regular pentagon inscribed in a circle. Verify all sides and angles are equal by measurement."
            }
        ]
    },
    {
        "id": 16,
        "title": "Area Theorems (Proof and Use)",
        "definitions": {
            "Area": "The measure of the region enclosed by a plane figure.",
            "Parallelogram": "A quadrilateral with both pairs of opposite sides parallel.",
            "Trapezium": "A quadrilateral with exactly one pair of parallel sides.",
            "Between the Same Parallels": "Two figures sharing the same base and lying between the same parallel lines.",
            "Equal Areas": "Two figures have equal areas if they cover the same amount of region.",
            "Base and Height": "The base is any side; the height is the perpendicular distance from the base to the opposite side/vertex."
        },
        "key_concepts": {
            "parallelogram_area": "Area = base × height.",
            "triangle_area": "Area = ½ × base × height.",
            "trapezium_area": "Area = ½ × (sum of parallel sides) × height.",
            "same_base_same_parallels": "Parallelograms on the same base and between the same parallels have equal areas.",
            "triangle_half_parallelogram": "A triangle on the same base and between the same parallels as a parallelogram has half its area.",
            "medians_area": "A median divides a triangle into two triangles of equal area."
        },
        "formulas": {
            "parallelogram": "A = b × h",
            "triangle": "A = ½ × b × h",
            "trapezium": "A = ½ × (a + b) × h",
            "rhombus": "A = ½ × d₁ × d₂",
            "rectangle": "A = l × b",
            "square": "A = a²"
        },
        "worked_examples": [
            "Find the area of a parallelogram with base 10 cm and height 6 cm: 10 × 6 = 60 cm².",
            "Find the area of a triangle with base 8 cm and height 5 cm: ½ × 8 × 5 = 20 cm².",
            "Find the area of a trapezium with parallel sides 6 cm and 10 cm, height 4 cm: ½ × 16 × 4 = 32 cm².",
            "A parallelogram and a triangle are on the same base and between the same parallels. If the parallelogram's area is 40 cm², the triangle's area is 20 cm².",
            "Find the area of a rhombus with diagonals 12 cm and 16 cm: ½ × 12 × 16 = 96 cm².",
            "A median divides a triangle of area 36 cm² into two triangles. Each has area 18 cm²."
        ],
        "exercises": [
            {"question": "State the area theorem for parallelograms on the same base and between the same parallels.", "answer": "They have equal areas."},
            {"question": "Find the area of a parallelogram with base 12 cm and height 7 cm.", "answer": "84 cm²"},
            {"question": "A triangle and parallelogram are on the same base and between the same parallels. Parallelogram area = 50 cm². Find triangle area.", "answer": "25 cm²"},
            {"question": "Find the area of a trapezium with parallel sides 8 cm, 12 cm and height 5 cm.", "answer": "50 cm²"},
            {"question": "What does a median do to a triangle's area?", "answer": "Divides it into two equal areas."},
            {"question": "Find the area of a rhombus with diagonals 10 cm and 24 cm.", "answer": "120 cm²"},
            {"question": "Two triangles on the same base and between the same parallels have areas 30 cm² and x cm². Find x.", "answer": "30 cm²"},
            {"question": "Find the height of a parallelogram with area 72 cm² and base 9 cm.", "answer": "8 cm"}
        ],
        "key_facts": [
            "Parallelograms on the same base and between the same parallels have equal areas.",
            "A triangle on the same base and between the same parallels as a parallelogram has half the area.",
            "A median of a triangle divides it into two triangles of equal area.",
            "The area of a trapezium is half the product of the sum of parallel sides and the height.",
            "The area of a rhombus is half the product of its diagonals.",
            "These theorems are foundational for proving more complex area relationships."
        ],
        "enriched_topics": [
            {
                "topic": "Area Theorems and Their Applications in Proofs",
                "sub_topic": "Geometric Reasoning with Areas",
                "detailed_content": "Area theorems provide powerful tools for geometric proofs. The key principle is that figures on the same base and between the same parallels have equal areas. This is used to prove the Pythagoras Theorem, properties of medians, and relationships in quadrilaterals. The concept extends to the idea of 'equivalent' figures — different shapes with the same area. For example, a triangle can be transformed into a parallelogram of equal area by doubling it. These theorems are essential in surveying, architecture, and land measurement. The relationship between a triangle and parallelogram (1:2 ratio) is fundamental and appears in calculus (integration as area under curves).",
                "key_concepts": ["equivalent areas", "same base same parallels", "proof technique", "surveying", "transformation", "calculus connection"],
                "formulas": ["Triangle = ½ parallelogram (same base, same parallels)", "Area preserved under shearing"],
                "examples": ["Shearing a parallelogram preserves area", "Any triangle = half of a parallelogram with same base and height"],
                "experiment": "Draw a parallelogram and a triangle on the same base between the same parallels. Cut and rearrange to verify the 1:2 area ratio."
            }
        ]
    },
    {
        "id": 17,
        "title": "Circle",
        "definitions": {
            "Circle": "The set of all points in a plane equidistant from a fixed point (centre).",
            "Centre": "The fixed point from which all points on the circle are equidistant.",
            "Radius": "The distance from the centre to any point on the circle.",
            "Diameter": "A chord passing through the centre; twice the radius.",
            "Chord": "A line segment joining any two points on the circle.",
            "Arc": "A portion of the circumference of a circle.",
            "Sector": "The region bounded by two radii and an arc.",
            "Segment": "The region bounded by a chord and an arc.",
            "Tangent": "A line that touches the circle at exactly one point.",
            "Secant": "A line that intersects the circle at two points."
        },
        "key_concepts": {
            "radius_diameter": "Diameter = 2 × radius.",
            "circumference": "C = 2πr = πd.",
            "area": "A = πr².",
            "angle_at_centre": "The angle subtended by an arc at the centre is double the angle at any point on the remaining part.",
            "angle_in_same_segment": "Angles in the same segment are equal.",
            "angle_in_semicircle": "The angle in a semicircle is 90° (Thales' theorem).",
            "tangent_radius": "The tangent is perpendicular to the radius at the point of contact.",
            "equal_chords": "Equal chords subtend equal angles at the centre and are equidistant from the centre."
        },
        "formulas": {
            "circumference": "C = 2πr",
            "area": "A = πr²",
            "arc_length": "l = (θ/360°) × 2πr",
            "sector_area": "A = (θ/360°) × πr²",
            "chord_length": "c = 2r sin(θ/2)",
            "tangent_perp": "Tangent ⊥ Radius at point of contact"
        },
        "worked_examples": [
            "Find the circumference of a circle with radius 7 cm: 2 × (22/7) × 7 = 44 cm.",
            "Find the area of a circle with radius 10 cm: π × 100 = 314 cm².",
            "An arc subtends 60° at the centre. Find the angle at the circumference: 60°/2 = 30°.",
            "The angle in a semicircle is always 90°.",
            "A chord is 12 cm long and the radius is 10 cm. Find the distance from the centre: √(100−36) = 8 cm.",
            "Find the length of an arc subtending 90° at the centre of a circle with radius 14 cm: (90/360) × 2 × (22/7) × 14 = 22 cm."
        ],
        "exercises": [
            {"question": "Define a circle.", "answer": "The set of all points in a plane equidistant from a fixed point (centre)."},
            {"question": "Find the circumference of a circle with diameter 14 cm.", "answer": "44 cm"},
            {"question": "An arc subtends 80° at the centre. Find the angle at the circumference.", "answer": "40°"},
            {"question": "What is the angle in a semicircle?", "answer": "90°"},
            {"question": "Find the area of a circle with radius 21 cm.", "answer": "1386 cm²"},
            {"question": "A tangent makes what angle with the radius at the point of contact?", "answer": "90°"},
            {"question": "Find the arc length of 120° in a circle of radius 7 cm.", "answer": "14.67 cm"},
            {"question": "Two equal chords are drawn in a circle. What can you say about their distance from the centre?", "answer": "They are equidistant from the centre."}
        ],
        "key_facts": [
            "A circle has infinite lines of symmetry (any diameter).",
            "The angle at the centre is double the angle at the circumference subtended by the same arc.",
            "The angle in a semicircle is a right angle (Thales' theorem).",
            "Tangents from an external point to a circle are equal in length.",
            "Equal chords are equidistant from the centre.",
            "The perpendicular from the centre to a chord bisects the chord."
        ],
        "enriched_topics": [
            {
                "topic": "Circle Theorems and Their Proofs",
                "sub_topic": "Advanced Properties of Circles",
                "detailed_content": "Circle theorems form a rich body of geometric knowledge. The angle at the centre theorem (central angle = 2 × inscribed angle) is proved using isosceles triangles. Thales' theorem (angle in semicircle = 90°) is a special case. The alternate segment theorem states that the angle between a tangent and a chord equals the angle in the alternate segment. Cyclic quadrilaterals (vertices on a circle) have opposite angles summing to 180°. Power of a point theorem relates the products of segment lengths. These theorems have applications in engineering (gears, wheels), astronomy (orbits), and navigation. The circle is the only curve of constant width, making it ideal for wheels and manhole covers.",
                "key_concepts": ["central angle", "inscribed angle", "Thales' theorem", "cyclic quadrilateral", "alternate segment", "power of a point"],
                "formulas": ["Central = 2 × Inscribed", "Opposite angles of cyclic quad = 180°", "Tangent² = Secant × External"],
                "examples": ["Central 100° → Inscribed 50°", "Cyclic quad: 70° + 110° = 180°"],
                "experiment": "Draw a circle, mark a diameter, and any point on the circumference. Join to form a triangle. Measure the angle at the circumference — it should be 90°."
            }
        ]
    },
    {
        "id": 18,
        "title": "Statistics",
        "definitions": {
            "Statistics": "The science of collecting, organizing, analyzing, and interpreting data.",
            "Data": "A collection of facts, figures, or information collected for analysis.",
            "Primary Data": "Data collected directly by the investigator for the first time.",
            "Secondary Data": "Data obtained from existing sources (published records, reports).",
            "Variable": "A characteristic that can take different values.",
            "Frequency": "The number of times a particular value occurs in the data.",
            "Class Interval": "A range of values used to group data in a frequency distribution.",
            "Class Mark (Midpoint)": "The midpoint of a class interval = (Lower + Upper)/2."
        },
        "key_concepts": {
            "ungrouped_data": "Data presented as individual values without grouping.",
            "grouped_data": "Data presented in class intervals.",
            "frequency_table": "A table showing values and their frequencies.",
            "cumulative_frequency": "The running total of frequencies.",
            "less_than_type": "Cumulative frequency of 'less than' type adds frequencies up to each upper limit.",
            "more_than_type": "Cumulative frequency of 'more than' type adds frequencies from each lower limit.",
            "ogive": "A graph of cumulative frequency distribution.",
            "histogram": "A bar graph representing grouped data."
        },
        "formulas": {
            "class_mark": "x = (L + U)/2",
            "class_width": "h = U − L",
            "cumulative_freq": "CF = sum of frequencies up to that class",
            "relative_freq": "RF = frequency/total × 100%",
            "range": "R = Maximum − Minimum"
        },
        "worked_examples": [
            "Create a frequency table for: 3, 5, 3, 7, 5, 3, 8, 5, 3, 7. Frequency of 3 = 4, 5 = 3, 7 = 2, 8 = 1.",
            "Find the class mark of 10–20: (10+20)/2 = 15.",
            "For data 5, 8, 3, 9, 5, 7, 3, 5, find the range: 9 − 3 = 6.",
            "Construct a cumulative frequency table (less than type) for classes 0–10, 10–20, 20–30 with frequencies 5, 8, 7: CF = 5, 13, 20.",
            "Draw a histogram for grouped data with classes 0–10 (freq 4), 10–20 (freq 7), 20–30 (freq 5).",
            "Find the modal class for: 0–10 (3), 10–20 (8), 20–30 (5). Modal class = 10–20 (highest frequency)."
        ],
        "exercises": [
            {"question": "What is the difference between primary and secondary data?", "answer": "Primary is collected directly; secondary is from existing sources."},
            {"question": "Find the class mark of 20–30.", "answer": "25"},
            {"question": "What is a frequency distribution?", "answer": "A table showing data values and their frequencies."},
            {"question": "Find the range of: 12, 15, 8, 20, 10, 18.", "answer": "20 − 8 = 12"},
            {"question": "What is an ogive?", "answer": "A graph of cumulative frequency distribution."},
            {"question": "Construct a cumulative frequency (more than type) for classes 0–10 (5), 10–20 (8), 20–30 (7).", "answer": "CF: 20, 15, 7"},
            {"question": "What is the class width of 15–25?", "answer": "10"},
            {"question": "Define mode in statistics.", "answer": "The value that occurs most frequently in the data."}
        ],
        "key_facts": [
            "Statistics helps in making informed decisions based on data.",
            "Primary data is more reliable but time-consuming to collect.",
            "Grouped data is easier to analyze for large datasets.",
            "The class mark represents the entire class interval.",
            "Cumulative frequency is useful for finding medians graphically.",
            "An ogive can be used to find the median, quartiles, and percentiles."
        ],
        "enriched_topics": [
            {
                "topic": "Data Representation and Analysis",
                "sub_topic": "From Raw Data to Insights",
                "detailed_content": "Statistics transforms raw data into meaningful information. The process involves: collection, organization (frequency tables), representation (graphs, charts), analysis (measures of central tendency and dispersion), and interpretation. Graphical methods like histograms, frequency polygons, and ogives provide visual insights. The choice of representation depends on the data type and purpose. Bar graphs compare categories, histograms show distributions, pie charts show proportions, and line graphs show trends. Understanding data representation is crucial in the age of big data, where visualization helps communicate complex information clearly. Statistical literacy is essential for critical thinking and informed decision-making in everyday life.",
                "key_concepts": ["data collection", "frequency table", "histogram", "ogive", "frequency polygon", "data visualization"],
                "formulas": ["Class mark = (L+U)/2", "Cumulative frequency = running total"],
                "examples": ["Histogram for test scores", "Ogive for finding median"],
                "experiment": "Collect the heights of 20 students. Create a frequency table with class intervals, draw a histogram, and construct an ogive."
            }
        ]
    },
    {
        "id": 19,
        "title": "Mean and Median",
        "definitions": {
            "Mean": "The arithmetic average of a set of numbers; sum of values divided by the count.",
            "Median": "The middle value of a data set when arranged in order.",
            "Mode": "The value that occurs most frequently in a data set.",
            "Measures of Central Tendency": "Statistical measures that describe the center of a data set (mean, median, mode).",
            "Weighted Mean": "The mean where each value has a weight: Σ(fx)/Σf.",
            "Grouped Data Mean": "Mean calculated from grouped data using class marks.",
            "Ungrouped Data": "Individual data points not arranged in classes."
        },
        "key_concepts": {
            "mean_formula": "Mean = Σx/n (ungrouped) or Σfx/Σf (grouped).",
            "median_odd": "For odd n, median = value at position (n+1)/2.",
            "median_even": "For even n, median = average of values at positions n/2 and (n/2)+1.",
            "median_grouped": "Median = L + [(n/2 − CF)/f] × h for grouped data.",
            "mode_grouped": "Mode = L + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h for grouped data.",
            "empirical_relation": "Mode ≈ 3 × Median − 2 × Mean.",
            "outlier_effect": "The mean is affected by outliers; the median is resistant."
        },
        "formulas": {
            "mean_ungrouped": "x̄ = Σx/n",
            "mean_grouped": "x̄ = Σfx/Σf",
            "median_odd": "Position = (n+1)/2",
            "median_even": "Average of n/2 and (n/2+1)th values",
            "median_grouped": "L + [(n/2 − CF)/f] × h",
            "mode_grouped": "L + [(f₁−f₀)/(2f₁−f₀−f₂)] × h"
        },
        "worked_examples": [
            "Find the mean of 4, 8, 6, 5, 3: (4+8+6+5+3)/5 = 26/5 = 5.2.",
            "Find the median of 3, 7, 1, 9, 5: Arrange → 1, 3, 5, 7, 9. Median = 5 (middle).",
            "Find the median of 2, 4, 6, 8: (4+6)/2 = 5 (even count).",
            "Find the mean of grouped data: classes 0–10 (f=4), 10–20 (f=6), 20–30 (f=5). Class marks: 5, 15, 25. Mean = (20+90+125)/15 = 235/15 = 15.67.",
            "Find the mode of 2, 3, 3, 4, 5, 3, 6: Mode = 3 (appears 3 times).",
            "If Mean = 10 and Median = 12, estimate the Mode: 3(12) − 2(10) = 36 − 20 = 16."
        ],
        "exercises": [
            {"question": "Find the mean of 10, 20, 30, 40, 50.", "answer": "30"},
            {"question": "Find the median of 5, 3, 8, 1, 9, 4, 7.", "answer": "5 (arranged: 1,3,4,5,7,8,9)"},
            {"question": "Find the mode of 2, 4, 4, 6, 8, 4, 10.", "answer": "4"},
            {"question": "Find the mean of: 12, 15, 18, 21, 24.", "answer": "18"},
            {"question": "Find the median of 2, 6, 8, 10, 12, 14.", "answer": "(8+10)/2 = 9"},
            {"question": "If Mean = 8 and Median = 9, estimate the Mode.", "answer": "3(9) − 2(8) = 27 − 16 = 11"},
            {"question": "Which measure of central tendency is affected by outliers?", "answer": "Mean"},
            {"question": "Find the median class for: 0–10 (5), 10–20 (8), 20–30 (7), 30–40 (4).", "answer": "10–20 (n/2 = 12, CF just greater = 13)"}
        ],
        "key_facts": [
            "The mean uses all data values but is sensitive to outliers.",
            "The median is the middle value and is resistant to outliers.",
            "The mode is the most frequent value; a data set can have no mode, one mode, or multiple modes.",
            "For symmetric distributions, mean = median = mode.",
            "The empirical relation Mode ≈ 3Median − 2Mean holds for moderately skewed distributions.",
            "For grouped data, we use class marks to estimate the mean."
        ],
        "enriched_topics": [
            {
                "topic": "Choosing the Right Measure of Central Tendency",
                "sub_topic": "Practical Applications in Real-World Data",
                "detailed_content": "Choosing between mean, median, and mode depends on the data distribution and purpose. The mean is best for symmetric data without outliers (e.g., test scores in a normal distribution). The median is preferred for skewed data or data with outliers (e.g., income, house prices) because it's not distorted by extreme values. The mode is useful for categorical data (e.g., most popular product, most common shoe size). In economics, median income is reported instead of mean because a few very high incomes skew the mean. In education, mean scores are common. Understanding when to use each measure is crucial for accurate data interpretation. The relationship between them (empirical formula) helps identify skewness: if mean > median > mode, the distribution is right-skewed; if mean < median < mode, it's left-skewed.",
                "key_concepts": ["skewness", "outliers", "symmetric distribution", "categorical data", "income inequality", "data interpretation"],
                "formulas": ["Right-skewed: Mean > Median > Mode", "Left-skewed: Mean < Median < Mode", "Symmetric: Mean = Median = Mode"],
                "examples": ["Income data: use median (outliers)", "Test scores: use mean (symmetric)"],
                "experiment": "Collect salary data of 10 people. Calculate mean and median. Add one very high salary and recalculate. Observe how the mean changes more than the median."
            }
        ]
    },
    {
        "id": 20,
        "title": "Area and Perimeter of Plane Figures",
        "definitions": {
            "Perimeter": "The total length of the boundary of a plane figure.",
            "Area": "The amount of surface enclosed by a plane figure.",
            "Square": "A quadrilateral with all sides equal and all angles 90°.",
            "Rectangle": "A quadrilateral with opposite sides equal and all angles 90°.",
            "Triangle": "A three-sided polygon.",
            "Trapezium": "A quadrilateral with one pair of parallel sides.",
            "Rhombus": "A quadrilateral with all sides equal.",
            "Parallelogram": "A quadrilateral with both pairs of opposite sides parallel.",
            "Circle": "A set of points equidistant from a centre."
        },
        "key_concepts": {
            "square_perimeter": "P = 4a",
            "square_area": "A = a²",
            "rectangle_perimeter": "P = 2(l + b)",
            "rectangle_area": "A = l × b",
            "triangle_area": "A = ½ × b × h or Heron's formula",
            "parallelogram_area": "A = b × h",
            "trapezium_area": "A = ½ × (a + b) × h",
            "rhombus_area": "A = ½ × d₁ × d₂",
            "circle_circumference": "C = 2πr",
            "circle_area": "A = πr²"
        },
        "formulas": {
            "square_perimeter": "P = 4a",
            "square_area": "A = a²",
            "square_area_diag": "A = ½ × d²",
            "rectangle_perimeter": "P = 2(l + b)",
            "rectangle_area": "A = l × b",
            "triangle_area": "A = ½ × b × h",
            "herons_formula": "A = √[s(s−a)(s−b)(s−c)], s = (a+b+c)/2",
            "parallelogram_area": "A = b × h",
            "trapezium_area": "A = ½ × (a + b) × h",
            "rhombus_area": "A = ½ × d₁ × d₂",
            "circle_circumference": "C = 2πr",
            "circle_area": "A = πr²"
        },
        "worked_examples": [
            "Find the area and perimeter of a square with side 6 cm: A = 36 cm², P = 24 cm.",
            "Find the area of a rectangle 12 cm × 8 cm: A = 96 cm².",
            "Find the area of a triangle with base 10 cm and height 6 cm: A = 30 cm².",
            "Find the area of a trapezium with parallel sides 8 cm, 12 cm and height 5 cm: A = 50 cm².",
            "Find the area of a rhombus with diagonals 10 cm and 24 cm: A = 120 cm².",
            "Find the circumference and area of a circle with radius 7 cm: C = 44 cm, A = 154 cm²."
        ],
        "exercises": [
            {"question": "Find the area of a square with side 9 cm.", "answer": "81 cm²"},
            {"question": "Find the perimeter of a rectangle 15 cm × 10 cm.", "answer": "50 cm"},
            {"question": "Find the area of a triangle with base 14 cm and height 8 cm.", "answer": "56 cm²"},
            {"question": "Find the area of a trapezium with parallel sides 10 cm, 16 cm and height 6 cm.", "answer": "78 cm²"},
            {"question": "Find the area of a rhombus with diagonals 12 cm and 16 cm.", "answer": "96 cm²"},
            {"question": "Find the circumference of a circle with diameter 28 cm.", "answer": "88 cm"},
            {"question": "Find the area of a circle with radius 14 cm.", "answer": "616 cm²"},
            {"question": "The area of a square is 144 cm². Find its perimeter.", "answer": "48 cm"}
        ],
        "key_facts": [
            "The area of a square can also be found using its diagonal: A = ½d².",
            "Heron's formula gives the area of a triangle when all three sides are known.",
            "The area of a rhombus is half the product of its diagonals.",
            "For a given perimeter, a circle has the maximum area.",
            "The perimeter of a circle is called its circumference.",
            "π ≈ 22/7 or 3.14159..."
        ],
        "enriched_topics": [
            {
                "topic": "Heron's Formula and Its Applications",
                "sub_topic": "Area of Triangles Without Height",
                "detailed_content": "Heron's formula, named after Heron of Alexandria (c. 10–70 CE), calculates the area of a triangle when only the three sides are known, without needing the height. The formula uses the semi-perimeter s = (a+b+c)/2, and area = √[s(s−a)(s−b)(s−c)]. This is particularly useful in surveying where measuring heights is difficult but distances can be measured. The formula can be derived using the Pythagorean theorem and algebra. It generalizes to other polygons through triangulation. Heron's formula is numerically stable for 'thin' triangles when computed carefully. It's used in computer graphics, navigation, and land surveying.",
                "key_concepts": ["semi-perimeter", "surveying", "triangulation", "derivation", "numerical stability"],
                "formulas": ["s = (a+b+c)/2", "A = √[s(s−a)(s−b)(s−c)]"],
                "examples": ["Sides 3, 4, 5: s=6, A=√[6×3×2×1]=6", "Sides 5, 12, 13: s=15, A=√[15×10×3×2]=30"],
                "experiment": "Measure the three sides of a triangular plot. Use Heron's formula to find its area. Verify by measuring the height and using ½ × base × height."
            }
        ]
    },
    {
        "id": 21,
        "title": "Solids — Surface Area and Volume of 3D Solids",
        "definitions": {
            "Solid": "A three-dimensional figure that occupies space.",
            "Surface Area": "The total area of all the faces/surfaces of a solid.",
            "Volume": "The amount of space occupied by a solid.",
            "Cuboid": "A solid with 6 rectangular faces.",
            "Cube": "A solid with 6 square faces; all edges equal.",
            "Cylinder": "A solid with two circular bases and a curved surface.",
            "Cone": "A solid with a circular base and a curved surface tapering to a point (apex).",
            "Sphere": "A solid where all points on the surface are equidistant from the centre.",
            "Hemisphere": "Half of a sphere."
        },
        "key_concepts": {
            "cuboid_lsa": "Lateral Surface Area = 2h(l + b).",
            "cuboid_tsa": "Total Surface Area = 2(lb + bh + hl).",
            "cuboid_volume": "V = l × b × h.",
            "cube_tsa": "TSA = 6a².",
            "cube_volume": "V = a³.",
            "cylinder_tsa": "TSA = 2πr(r + h).",
            "cylinder_volume": "V = πr²h.",
            "cone_tsa": "TSA = πr(r + l) where l = slant height.",
            "cone_volume": "V = ⅓πr²h.",
            "sphere_tsa": "TSA = 4πr².",
            "sphere_volume": "V = ⁴⁄₃πr³."
        },
        "formulas": {
            "cuboid_lsa": "2h(l + b)",
            "cuboid_tsa": "2(lb + bh + hl)",
            "cuboid_volume": "l × b × h",
            "cuboid_diagonal": "√(l² + b² + h²)",
            "cube_tsa": "6a²",
            "cube_volume": "a³",
            "cube_diagonal": "a√3",
            "cylinder_lsa": "2πrh",
            "cylinder_tsa": "2πr(r + h)",
            "cylinder_volume": "πr²h",
            "cone_slant": "l = √(r² + h²)",
            "cone_lsa": "πrl",
            "cone_tsa": "πr(r + l)",
            "cone_volume": "⅓πr²h",
            "sphere_tsa": "4πr²",
            "sphere_volume": "⁴⁄₃πr³",
            "hemisphere_tsa": "3πr²",
            "hemisphere_volume": "⅔πr³"
        },
        "worked_examples": [
            "Find the volume of a cuboid 10 cm × 6 cm × 4 cm: V = 240 cm³.",
            "Find the TSA of a cube with side 5 cm: 6 × 25 = 150 cm².",
            "Find the volume of a cylinder with r = 7 cm, h = 10 cm: V = (22/7) × 49 × 10 = 1540 cm³.",
            "Find the volume of a cone with r = 6 cm, h = 8 cm: V = ⅓ × (22/7) × 36 × 8 = 301.7 cm³.",
            "Find the surface area of a sphere with r = 7 cm: 4 × (22/7) × 49 = 616 cm².",
            "Find the volume of a hemisphere with r = 3.5 cm: ⅔ × (22/7) × 42.875 = 89.83 cm³."
        ],
        "exercises": [
            {"question": "Find the volume of a cube with side 4 cm.", "answer": "64 cm³"},
            {"question": "Find the TSA of a cuboid 8 cm × 5 cm × 3 cm.", "answer": "158 cm²"},
            {"question": "Find the volume of a cylinder with r = 7 cm, h = 12 cm.", "answer": "1848 cm³"},
            {"question": "Find the slant height of a cone with r = 6 cm, h = 8 cm.", "answer": "10 cm"},
            {"question": "Find the volume of a cone with r = 3.5 cm, h = 12 cm.", "answer": "154 cm³"},
            {"question": "Find the surface area of a sphere with r = 14 cm.", "answer": "2464 cm²"},
            {"question": "Find the volume of a sphere with r = 3 cm.", "answer": "113.14 cm³"},
            {"question": "Find the diagonal of a cube with side 6 cm.", "answer": "6√3 ≈ 10.39 cm"}
        ],
        "key_facts": [
            "A cube is a special cuboid where all edges are equal.",
            "The volume of a cone is one-third the volume of a cylinder with the same base and height.",
            "The volume of a sphere is two-thirds the volume of the circumscribing cylinder.",
            "The slant height of a cone: l = √(r² + h²).",
            "A hemisphere has a curved surface area of 2πr² and total surface area of 3πr².",
            "Surface area measures the outer covering; volume measures the space inside."
        ],
        "enriched_topics": [
            {
                "topic": "Combination of Solids and Real-World Applications",
                "sub_topic": "Composite 3D Figures",
                "detailed_content": "Many real-world objects are combinations of basic solids: a tent (cone + cylinder), a capsule (cylinder + two hemispheres), a toy (cone on a hemisphere), a bucket (frustum of a cone). To find the surface area of a composite solid, we add the curved surface areas of the individual parts (excluding the hidden/joined surfaces). For volume, we simply add the volumes. These concepts are used in packaging, architecture, manufacturing, and design. The frustum of a cone (a cone with the top cut off) is common in buckets, glasses, and funnels. Understanding composite solids develops spatial reasoning and is essential in engineering and product design.",
                "key_concepts": ["composite solids", "frustum", "spatial reasoning", "packaging", "architecture", "manufacturing"],
                "formulas": ["TSA of composite = sum of CSA of parts (excluding joined faces)", "Volume = sum of individual volumes"],
                "examples": ["Tent: CSA(cone) + CSA(cylinder)", "Capsule: CSA(cylinder) + 2 × CSA(hemisphere)"],
                "experiment": "Take a cylindrical glass and a cone-shaped party hat. Measure their dimensions. Calculate the total surface area and volume if you join them at the base."
            }
        ]
    },
    {
        "id": 22,
        "title": "Trigonometrical Ratios",
        "definitions": {
            "Trigonometry": "The branch of mathematics dealing with the relationships between sides and angles of triangles.",
            "Sine (sin)": "sin θ = Perpendicular / Hypotenuse.",
            "Cosine (cos)": "cos θ = Base / Hypotenuse.",
            "Tangent (tan)": "tan θ = Perpendicular / Base = sin θ / cos θ.",
            "Cosecant (cosec)": "cosec θ = Hypotenuse / Perpendicular = 1/sin θ.",
            "Secant (sec)": "sec θ = Hypotenuse / Base = 1/cos θ.",
            "Cotangent (cot)": "cot θ = Base / Perpendicular = 1/tan θ.",
            "Hypotenuse": "The side opposite the right angle.",
            "Perpendicular (Opposite)": "The side opposite to angle θ.",
            "Base (Adjacent)": "The side adjacent to angle θ (not the hypotenuse)."
        },
        "key_concepts": {
            "sin_cos_range": "−1 ≤ sin θ ≤ 1 and −1 ≤ cos θ ≤ 1.",
            "tan_range": "tan θ can take any real value.",
            "reciprocal_identities": "cosec θ = 1/sin θ, sec θ = 1/cos θ, cot θ = 1/tan θ.",
            "quotient_identity": "tan θ = sin θ / cos θ, cot θ = cos θ / sin θ.",
            "pythagorean_identity": "sin²θ + cos²θ = 1.",
            "other_identities": "1 + tan²θ = sec²θ, 1 + cot²θ = cosec²θ.",
            "complementary": "sin(90°−θ) = cos θ, cos(90°−θ) = sin θ.",
            "signs_in_quadrants": "All positive in Q1; sin in Q2; tan in Q3; cos in Q4."
        },
        "formulas": {
            "sin": "sin θ = P/H",
            "cos": "cos θ = B/H",
            "tan": "tan θ = P/B",
            "cosec": "cosec θ = H/P",
            "sec": "sec θ = H/B",
            "cot": "cot θ = B/P",
            "pythagorean": "sin²θ + cos²θ = 1",
            "tan_sec": "1 + tan²θ = sec²θ",
            "cot_cosec": "1 + cot²θ = cosec²θ",
            "complementary_sin": "sin(90°−θ) = cos θ",
            "complementary_cos": "cos(90°−θ) = sin θ",
            "complementary_tan": "tan(90°−θ) = cot θ"
        },
        "worked_examples": [
            "In a right triangle, P = 3, B = 4, H = 5. Find sin θ = 3/5, cos θ = 4/5, tan θ = 3/4.",
            "If sin θ = 3/5, find cos θ: cos θ = √(1 − 9/25) = 4/5.",
            "Prove: sin²θ + cos²θ = 1. (3/5)² + (4/5)² = 9/25 + 16/25 = 1. ✓",
            "Find tan θ if sin θ = 5/13: cos θ = 12/13, tan θ = 5/12.",
            "Find sin(90° − 30°) = cos 30° = √3/2.",
            "If sec θ = 5/3, find tan θ: tan²θ = sec²θ − 1 = 25/9 − 1 = 16/9, tan θ = 4/3."
        ],
        "exercises": [
            {"question": "Define sin θ in a right triangle.", "answer": "sin θ = Perpendicular / Hypotenuse"},
            {"question": "If sin θ = 8/17, find cos θ.", "answer": "15/17"},
            {"question": "Prove: sin²θ + cos²θ = 1 for sin θ = 3/5, cos θ = 4/5.", "answer": "9/25 + 16/25 = 1"},
            {"question": "Find tan θ if sin θ = 1/2 and cos θ = √3/2.", "answer": "1/√3"},
            {"question": "Find sin(90° − 45°).", "answer": "cos 45° = 1/√2"},
            {"question": "If cos θ = 5/13, find sin θ and tan θ.", "answer": "sin θ = 12/13, tan θ = 12/5"},
            {"question": "Prove: 1 + tan²θ = sec²θ for tan θ = 3/4.", "answer": "1 + 9/16 = 25/16 = (5/4)² = sec²θ"},
            {"question": "Find cos(90° − 60°).", "answer": "sin 60° = √3/2"}
        ],
        "key_facts": [
            "sin θ and cos θ always lie between −1 and 1.",
            "tan θ = sin θ / cos θ.",
            "The three Pythagorean identities are fundamental: sin²θ + cos²θ = 1, 1 + tan²θ = sec²θ, 1 + cot²θ = cosec²θ.",
            "sin(90° − θ) = cos θ (complementary angles).",
            "cosec, sec, and cot are the reciprocals of sin, cos, and tan respectively.",
            "Trigonometry is used in navigation, engineering, physics, and astronomy."
        ],
        "enriched_topics": [
            {
                "topic": "Trigonometric Identities and Their Proofs",
                "sub_topic": "Building the Trigonometric Framework",
                "detailed_content": "Trigonometric identities are equations that hold true for all values of θ. The fundamental identity sin²θ + cos²θ = 1 comes directly from the Pythagorean theorem (P² + B² = H², dividing by H²). The other two identities (1 + tan²θ = sec²θ and 1 + cot²θ = cosec²θ) are derived by dividing the fundamental identity by cos²θ and sin²θ respectively. These identities allow us to simplify complex trigonometric expressions and solve equations. Complementary angle identities show the relationship between sin and cos, tan and cot. Understanding these identities is crucial for calculus, physics (wave motion, oscillations), and engineering (AC circuits, signal processing).",
                "key_concepts": ["identities", "Pythagorean theorem", "simplification", "wave motion", "AC circuits", "calculus"],
                "formulas": ["sin²θ + cos²θ = 1", "1 + tan²θ = sec²θ", "1 + cot²θ = cosec²θ"],
                "examples": ["sin²30° + cos²30° = 1/4 + 3/4 = 1", "1 + tan²45° = 1 + 1 = 2 = sec²45°"],
                "experiment": "Draw a right triangle with angle θ. Measure the sides. Calculate sin θ, cos θ, and verify sin²θ + cos²θ = 1."
            }
        ]
    },
    {
        "id": 23,
        "title": "Trigonometrical Ratios of Standard Angles",
        "definitions": {
            "Standard Angles": "Angles 0°, 30°, 45°, 60°, 90° whose trigonometric ratios have exact values.",
            "0° Angle": "sin 0° = 0, cos 0° = 1, tan 0° = 0.",
            "30° Angle": "sin 30° = 1/2, cos 30° = √3/2, tan 30° = 1/√3.",
            "45° Angle": "sin 45° = 1/√2, cos 45° = 1/√2, tan 45° = 1.",
            "60° Angle": "sin 60° = √3/2, cos 60° = 1/2, tan 60° = √3.",
            "90° Angle": "sin 90° = 1, cos 90° = 0, tan 90° = undefined.",
            "Exact Values": "Values expressed in surd form rather than decimals."
        },
        "key_concepts": {
            "sin_increasing": "sin θ increases from 0 to 1 as θ goes from 0° to 90°.",
            "cos_decreasing": "cos θ decreases from 1 to 0 as θ goes from 0° to 90°.",
            "tan_increasing": "tan θ increases from 0 to ∞ as θ goes from 0° to 90°.",
            "tan_90_undefined": "tan 90° is undefined (division by zero).",
            "cosec_sec_cot": "cosec θ = 1/sin θ, sec θ = 1/cos θ, cot θ = 1/tan θ.",
            "memorization": "sin values: 0, 1/2, 1/√2, √3/2, 1 (for 0°, 30°, 45°, 60°, 90°).",
            "cos_values": "cos values are the reverse of sin values."
        },
        "formulas": {
            "sin_table": "sin 0°=0, sin 30°=1/2, sin 45°=1/√2, sin 60°=√3/2, sin 90°=1",
            "cos_table": "cos 0°=1, cos 30°=√3/2, cos 45°=1/√2, cos 60°=1/2, cos 90°=0",
            "tan_table": "tan 0°=0, tan 30°=1/√3, tan 45°=1, tan 60°=√3, tan 90°=∞",
            "cosec_table": "cosec 0°=∞, cosec 30°=2, cosec 45°=√2, cosec 60°=2/√3, cosec 90°=1",
            "sec_table": "sec 0°=1, sec 30°=2/√3, sec 45°=√2, sec 60°=2, sec 90°=∞",
            "cot_table": "cot 0°=∞, cot 30°=√3, cot 45°=1, cot 60°=1/√3, cot 90°=0"
        },
        "worked_examples": [
            "Evaluate: sin 30° + cos 60° = 1/2 + 1/2 = 1.",
            "Evaluate: tan 45° × sin 60° = 1 × √3/2 = √3/2.",
            "Evaluate: sin²45° + cos²45° = (1/√2)² + (1/√2)² = 1/2 + 1/2 = 1.",
            "Evaluate: (sin 30° + cos 30°) − (sin 60° + cos 60°) = (1/2 + √3/2) − (√3/2 + 1/2) = 0.",
            "Evaluate: tan 60° × cot 60° = √3 × 1/√3 = 1.",
            "Evaluate: sec 0° + cosec 90° = 1 + 1 = 2."
        ],
        "exercises": [
            {"question": "Find the value of sin 30° + cos 30°.", "answer": "1/2 + √3/2 = (1+√3)/2"},
            {"question": "Evaluate: tan 45° + tan 60°.", "answer": "1 + √3"},
            {"question": "Find: sin 60° × cos 30° + sin 30° × cos 60°.", "answer": "3/4 + 1/4 = 1"},
            {"question": "Evaluate: 2 sin 45° × cos 45°.", "answer": "2 × 1/2 = 1"},
            {"question": "Find: sec 60° + cosec 30°.", "answer": "2 + 2 = 4"},
            {"question": "Evaluate: tan 30° × tan 60°.", "answer": "1/√3 × √3 = 1"},
            {"question": "Find: sin 0° + cos 0° + tan 0°.", "answer": "0 + 1 + 0 = 1"},
            {"question": "Evaluate: (1 − cos 60°)/(1 + cos 60°).", "answer": "(1 − 1/2)/(1 + 1/2) = 1/3"}
        ],
        "key_facts": [
            "sin 0° = 0 and sin 90° = 1.",
            "cos 0° = 1 and cos 90° = 0.",
            "tan 0° = 0 and tan 90° is undefined.",
            "sin 45° = cos 45° = 1/√2.",
            "sin 30° = cos 60° = 1/2.",
            "sin 60° = cos 30° = √3/2.",
            "tan 45° = 1.",
            "The values of sin increase and cos decrease as the angle increases from 0° to 90°."
        ],
        "enriched_topics": [
            {
                "topic": "Deriving Standard Angle Values",
                "sub_topic": "Geometric Construction of Trigonometric Values",
                "detailed_content": "The standard angle values can be derived geometrically. For 45°, use an isosceles right triangle with legs 1, 1 and hypotenuse √2. For 30° and 60°, use an equilateral triangle with side 2, bisected to create a 30-60-90 triangle with sides 1, √3, 2. These derivations show why the values involve √2 and √3. The pattern for sin values (0, 1/2, 1/√2, √3/2, 1) can be remembered as √0/2, √1/2, √2/2, √3/2, √4/2. Cos values are the reverse. This elegant pattern makes memorization easier. Understanding the geometric origin helps in recalling values under exam pressure and provides insight into the connection between geometry and trigonometry.",
                "key_concepts": ["geometric derivation", "isosceles right triangle", "30-60-90 triangle", "equilateral triangle", "memory pattern"],
                "formulas": ["sin θ = √n/2 for θ = 0°, 30°, 45°, 60°, 90° (n = 0, 1, 2, 3, 4)", "cos θ = sin(90°−θ)"],
                "examples": ["45°: isosceles right triangle → sin 45° = 1/√2", "30°: half equilateral triangle → sin 30° = 1/2"],
                "experiment": "Draw an equilateral triangle with side 4 cm. Bisect it to form two 30-60-90 triangles. Measure the sides and verify sin 30° = 1/2, sin 60° = √3/2."
            }
        ]
    },
    {
        "id": 24,
        "title": "Solution of Right Triangles",
        "definitions": {
            "Solution of Triangle": "Finding the unknown sides and angles of a triangle using given information.",
            "Right Triangle": "A triangle with one angle equal to 90°.",
            "Angle of Elevation": "The angle formed by the line of sight and the horizontal when looking up.",
            "Angle of Depression": "The angle formed by the line of sight and the horizontal when looking down.",
            "Line of Sight": "The straight line from the observer's eye to the object being viewed.",
            "Height and Distance": "Problems involving finding heights of objects or distances using trigonometry."
        },
        "key_concepts": {
            "solving_right_triangle": "Use trig ratios to find unknown sides/angles when some are given.",
            "angle_elevation": "Used when the object is above the horizontal.",
            "angle_depression": "Used when the object is below the horizontal; equal to the angle of elevation from the object.",
            "complementary_angles": "In a right triangle, the two acute angles are complementary (sum = 90°).",
            "pythagoras": "Can be used to find the third side when two sides are known.",
            "applications": "Finding heights of buildings, towers, mountains; distances across rivers; navigation."
        },
        "formulas": {
            "sin": "sin θ = P/H",
            "cos": "cos θ = B/H",
            "tan": "tan θ = P/B",
            "pythagoras": "H² = P² + B²",
            "angle_sum": "A + B = 90° (in a right triangle)",
            "elevation": "tan θ = height/distance",
            "depression": "angle of depression = angle of elevation"
        },
        "worked_examples": [
            "In a right triangle, if one angle is 30° and the hypotenuse is 10 cm, find the other sides: P = 10 × sin 30° = 5 cm, B = 10 × cos 30° = 5√3 cm.",
            "A tower casts a shadow 20 m long. The angle of elevation of the sun is 45°. Find the height of the tower: h = 20 × tan 45° = 20 m.",
            "From the top of a 50 m building, the angle of depression of a car is 30°. Find the distance of the car: d = 50/tan 30° = 50√3 ≈ 86.6 m.",
            "A ladder 15 m long leans against a wall making 60° with the ground. Find the height it reaches: h = 15 × sin 60° = 15√3/2 ≈ 13 m.",
            "The angle of elevation of a cloud from a point 10 m above a lake is 30° and the angle of depression of its reflection is 45°. Find the height of the cloud.",
            "If tan θ = 1, find θ: θ = 45°."
        ],
        "exercises": [
            {"question": "Define angle of elevation.", "answer": "The angle between the line of sight and the horizontal when looking up."},
            {"question": "A pole 10 m high casts a shadow 10√3 m long. Find the angle of elevation of the sun.", "answer": "30° (tan θ = 10/10√3 = 1/√3)"},
            {"question": "From a 20 m tall tower, the angle of depression of a car is 45°. Find the distance of the car.", "answer": "20 m"},
            {"question": "A ladder makes 30° with the ground and reaches 6 m up a wall. Find the length of the ladder.", "answer": "12 m (sin 30° = 6/L)"},
            {"question": "The angle of elevation of a cloud is 30° and its reflection in a lake is 60°. If the observation point is 10 m above the lake, find the height of the cloud.", "answer": "20 m"},
            {"question": "Two ships are on opposite sides of a lighthouse 100 m high. The angles of depression are 30° and 45°. Find the distance between the ships.", "answer": "100(1 + √3) ≈ 273.2 m"},
            {"question": "If sin θ = cos θ, find θ.", "answer": "45°"},
            {"question": "A tree breaks and the top touches the ground 10 m from the base at 30°. Find the height of the tree.", "answer": "20 m"}
        ],
        "key_facts": [
            "The angle of depression equals the angle of elevation from the object.",
            "In a right triangle, the two acute angles are complementary.",
            "Trigonometry is used to find heights and distances that are difficult to measure directly.",
            "The angle of elevation is always measured from the horizontal upward.",
            "The angle of depression is always measured from the horizontal downward.",
            "Applications include surveying, navigation, astronomy, and engineering."
        ],
        "enriched_topics": [
            {
                "topic": "Real-World Applications of Height and Distance",
                "sub_topic": "Trigonometry in Surveying and Navigation",
                "detailed_content": "Height and distance problems are among the most practical applications of trigonometry. Surveyors use theodolites to measure angles of elevation and depression to calculate heights of mountains, buildings, and distances across rivers or valleys. Navigators use trigonometry to determine positions at sea. Astronomers use parallax (a trigonometric method) to measure distances to stars. The principle is always the same: form a right triangle with the known and unknown quantities, then use trig ratios to solve. Modern GPS technology is based on trilateration, a generalization of these concepts. Understanding these applications shows how abstract mathematics solves real-world problems. The key is identifying the right triangle and the known angle and side.",
                "key_concepts": ["surveying", "navigation", "parallax", "trilateration", "theodolite", "GPS"],
                "formulas": ["height = distance × tan θ", "distance = height/tan θ", "slant distance = height/sin θ"],
                "examples": ["Finding the height of a mountain", "Determining the distance of a ship from a lighthouse"],
                "experiment": "Stand at a known distance from a building. Measure the angle of elevation to the top using a protractor and straw. Calculate the building's height and verify by counting floors."
            }
        ]
    },
    {
        "id": 25,
        "title": "Complementary Angles",
        "definitions": {
            "Complementary Angles": "Two angles whose sum is 90°.",
            "Complementary Angle Identities": "Trigonometric relationships between complementary angles.",
            "sin-complement": "sin(90° − θ) = cos θ.",
            "cos-complement": "cos(90° − θ) = sin θ.",
            "tan-complement": "tan(90° − θ) = cot θ.",
            "cosec-complement": "cosec(90° − θ) = sec θ.",
            "sec-complement": "sec(90° − θ) = cosec θ.",
            "cot-complement": "cot(90° − θ) = tan θ."
        },
        "key_concepts": {
            "complementary_sum": "If A + B = 90°, then A and B are complementary.",
            "sin_cos_pair": "sin and cos are complementary functions.",
            "tan_cot_pair": "tan and cot are complementary functions.",
            "sec_cosec_pair": "sec and cosec are complementary functions.",
            "proof": "In a right triangle, the two acute angles are complementary; the opposite side of one is the adjacent side of the other.",
            "application": "Used to simplify trigonometric expressions and prove identities."
        },
        "formulas": {
            "sin_comp": "sin(90° − θ) = cos θ",
            "cos_comp": "cos(90° − θ) = sin θ",
            "tan_comp": "tan(90° − θ) = cot θ",
            "cosec_comp": "cosec(90° − θ) = sec θ",
            "sec_comp": "sec(90° − θ) = cosec θ",
            "cot_comp": "cot(90° − θ) = tan θ"
        },
        "worked_examples": [
            "Prove: sin(90° − 30°) = cos 30° = √3/2.",
            "Prove: tan(90° − 45°) = cot 45° = 1.",
            "Evaluate: sin 60° × cos 30° + cos 60° × sin 30° = (√3/2)(√3/2) + (1/2)(1/2) = 3/4 + 1/4 = 1.",
            "Prove: (sin(90°−θ))/cos θ = 1. Since sin(90°−θ) = cos θ, the ratio = 1.",
            "Evaluate: cos 1° × cos 2° × ... × cos 89° × cos 90° = 0 (since cos 90° = 0).",
            "If sin A = cos B, prove A + B = 90°: sin A = sin(90°−B), so A = 90° − B, hence A + B = 90°."
        ],
        "exercises": [
            {"question": "State the complementary angle identity for sin.", "answer": "sin(90° − θ) = cos θ"},
            {"question": "Evaluate: sin 40° / cos 50°.", "answer": "1 (since sin 40° = cos 50°)"},
            {"question": "Prove: tan 1° × tan 2° × ... × tan 89° = 1.", "answer": "Pair tan θ × tan(90°−θ) = tan θ × cot θ = 1"},
            {"question": "If sin A = cos 30°, find A.", "answer": "A = 60°"},
            {"question": "Evaluate: (cos 70° / sin 20°) + (sin 70° / cos 20°).", "answer": "1 + 1 = 2"},
            {"question": "Prove: sec(90° − θ) × sin(90° − θ) = cosec θ × cos θ.", "answer": "cosec θ × cos θ = cosec θ × cos θ"},
            {"question": "If cos A = sin 45°, find A.", "answer": "A = 45°"},
            {"question": "Evaluate: sin 15° × cos 75° + cos 15° × sin 75°.", "answer": "sin²15° + cos²15° = 1"}
        ],
        "key_facts": [
            "Complementary angles sum to 90°.",
            "sin(90° − θ) = cos θ and cos(90° − θ) = sin θ.",
            "tan(90° − θ) = cot θ and cot(90° − θ) = tan θ.",
            "sec(90° − θ) = cosec θ and cosec(90° − θ) = sec θ.",
            "These identities are called 'co-function' identities.",
            "In a right triangle, the two acute angles are always complementary."
        ],
        "enriched_topics": [
            {
                "topic": "Co-Function Identities and Their Geometric Origin",
                "sub_topic": "Why Complementary Angles Work",
                "detailed_content": "The co-function identities arise from the geometry of right triangles. In a right triangle with acute angles A and B (where A + B = 90°), the side opposite A is adjacent to B, and vice versa. Therefore, sin A = opposite/hypotenuse = adjacent_B/hypotenuse = cos B. This geometric relationship explains why sin(90°−θ) = cos θ. The prefix 'co-' in cosine, cosecant, and cotangent indicates this complementary relationship: cosine = sine of the complement, etc. These identities are powerful tools for simplifying expressions, solving equations, and proving more complex identities. They also extend to the unit circle definition, where complementary angles correspond to reflections across the line y = x.",
                "key_concepts": ["co-function", "unit circle", "reflection", "geometric proof", "simplification", "identity proof"],
                "formulas": ["sin(90°−θ) = cos θ", "tan(90°−θ) = cot θ", "sec(90°−θ) = cosec θ"],
                "examples": ["sin 25° = cos 65°", "tan 10° = cot 80°"],
                "experiment": "Draw a right triangle with angle θ. Label the sides. Now look at the other acute angle (90°−θ). Verify that sin θ = cos(90°−θ) by comparing the ratios."
            }
        ]
    },
    {
        "id": 26,
        "title": "Co-ordinate Geometry",
        "definitions": {
            "Co-ordinate Geometry": "The study of geometry using a coordinate system.",
            "Cartesian Plane": "A plane with two perpendicular number lines (x-axis and y-axis).",
            "Origin": "The point (0, 0) where the axes intersect.",
            "Abscissa": "The x-coordinate of a point (distance from y-axis).",
            "Ordinate": "The y-coordinate of a point (distance from x-axis).",
            "Quadrants": "The four regions formed by the axes: I (+,+), II (−,+), III (−,−), IV (+,−).",
            "Co-ordinates": "The ordered pair (x, y) that locates a point in the plane."
        },
        "key_concepts": {
            "x_axis": "The horizontal number line.",
            "y_axis": "The vertical number line.",
            "quadrant_1": "Both x and y positive.",
            "quadrant_2": "x negative, y positive.",
            "quadrant_3": "Both x and y negative.",
            "quadrant_4": "x positive, y negative.",
            "point_on_x_axis": "y = 0, e.g., (3, 0).",
            "point_on_y_axis": "x = 0, e.g., (0, 5).",
            "origin": "Both coordinates are 0: (0, 0)."
        },
        "formulas": {
            "distance": "d = √[(x₂−x₁)² + (y₂−y₁)²]",
            "midpoint": "M = ((x₁+x₂)/2, (y₁+y₂)/2)",
            "section_internal": "P = ((mx₂+nx₁)/(m+n), (my₂+ny₁)/(m+n))",
            "slope": "m = (y₂−y₁)/(x₂−x₁)",
            "equation_line": "y = mx + c",
            "area_triangle": "A = ½|x₁(y₂−y₃) + x₂(y₃−y₁) + x₃(y₁−y₂)|"
        },
        "worked_examples": [
            "Plot the point A(3, 4). It is in Quadrant I.",
            "Find the distance between A(2, 3) and B(5, 7): d = √[(5−2)² + (7−3)²] = √(9+16) = 5.",
            "Find the mid point of A(1, 2) and B(5, 6): M = (3, 4).",
            "Find the slope of the line through (1, 2) and (3, 8): m = (8−2)/(3−1) = 3.",
            "Find the area of a triangle with vertices (0,0), (4,0), (0,3): A = ½|0(0−3) + 4(3−0) + 0(0−0)| = 6.",
            "In which quadrant does (−3, 5) lie? Quadrant II (x negative, y positive)."
        ],
        "exercises": [
            {"question": "In which quadrant does the point (−2, −5) lie?", "answer": "Quadrant III"},
            {"question": "Find the distance between (3, 4) and (3, 8).", "answer": "4 units"},
            {"question": "Find the mid point of (2, 5) and (6, 9).", "answer": "(4, 7)"},
            {"question": "What is the abscissa of the point (5, −3)?", "answer": "5"},
            {"question": "Find the slope of the line through (1, 1) and (4, 7).", "answer": "2"},
            {"question": "In which quadrant does (4, −2) lie?", "answer": "Quadrant IV"},
            {"question": "Find the distance of the point (3, 4) from the origin.", "answer": "5 units"},
            {"question": "What are the co-ordinates of the origin?", "answer": "(0, 0)"}
        ],
        "key_facts": [
            "The Cartesian plane was developed by René Descartes (1596–1650).",
            "The x-axis is horizontal; the y-axis is vertical.",
            "The order of co-ordinates matters: (x, y) ≠ (y, x) unless x = y.",
            "Points on the x-axis have y = 0; points on the y-axis have x = 0.",
            "The distance formula is derived from the Pythagorean theorem.",
            "Co-ordinate geometry connects algebra and geometry."
        ],
        "enriched_topics": [
            {
                "topic": "Applications of Co-ordinate Geometry",
                "sub_topic": "From Maps to Computer Graphics",
                "detailed_content": "Co-ordinate geometry is foundational to modern technology. GPS systems use coordinates to locate positions. Computer graphics render images using coordinates of pixels. Computer-aided design (CAD) uses coordinates for engineering drawings. Video games use coordinate systems for character movement. Robotics uses coordinates for precise positioning. The distance and midpoint formulas are used in navigation, surveying, and physics. The concept extends to 3D coordinates (x, y, z) for modeling in three dimensions. Understanding coordinates is essential for data science (scatter plots, data visualization), machine learning (feature spaces), and engineering. Descartes' insight of linking algebra and geometry revolutionized mathematics and enabled the development of calculus.",
                "key_concepts": ["GPS", "computer graphics", "CAD", "robotics", "data visualization", "3D coordinates"],
                "formulas": ["Distance = √[(x₂−x₁)² + (y₂−y₁)²]", "Midpoint = ((x₁+x₂)/2, (y₁+y₂)/2)"],
                "examples": ["GPS: latitude and longitude are coordinates", "Video game: character position (x, y) on screen"],
                "experiment": "Draw a Cartesian plane. Plot the points (1,1), (4,1), (4,4), (1,4). Join them to form a square. Calculate its side length and area using the distance formula."
            }
        ]
    },
    {
        "id": 27,
        "title": "Graphical Solution",
        "definitions": {
            "Graphical Method": "Solving equations by plotting their graphs and finding intersection points.",
            "Linear Equation in Two Variables": "An equation of the form ax + by + c = 0.",
            "Graph of a Line": "A straight line representing all solutions of a linear equation.",
            "Intersection Point": "The point where two lines cross; the solution of the system.",
            "Consistent System": "A system with at least one solution (lines intersect or coincide).",
            "Inconsistent System": "A system with no solution (parallel lines).",
            "Dependent System": "A system with infinitely many solutions (coincident lines)."
        },
        "key_concepts": {
            "plotting_line": "Find two points satisfying the equation and join them.",
            "x_intercept": "Where the line crosses the x-axis (y = 0).",
            "y_intercept": "Where the line crosses the y-axis (x = 0).",
            "slope_intercept_form": "y = mx + c, where m = slope, c = y-intercept.",
            "parallel_lines": "Same slope, different intercepts → no solution.",
            "coincident_lines": "Same slope and intercept → infinite solutions.",
            "intersecting_lines": "Different slopes → one unique solution."
        },
        "formulas": {
            "slope_intercept": "y = mx + c",
            "two_point_form": "y − y₁ = [(y₂−y₁)/(x₂−x₁)](x − x₁)",
            "x_intercept": "Set y = 0, solve for x",
            "y_intercept": "Set x = 0, solve for y",
            "parallel_condition": "m₁ = m₂",
            "perpendicular_condition": "m₁ × m₂ = −1"
        },
        "worked_examples": [
            "Solve graphically: x + y = 5 and x − y = 1. Plot both lines; they intersect at (3, 2). Solution: x = 3, y = 2.",
            "Plot the line y = 2x + 1. y-intercept = 1, slope = 2.",
            "Find the x and y intercepts of 2x + 3y = 6: x-int = 3, y-int = 2.",
            "Solve: 2x + y = 4 and 4x + 2y = 8. These are the same line (coincident) → infinite solutions.",
            "Solve: x + y = 3 and x + y = 5. Parallel lines → no solution.",
            "Find the area of the triangle formed by y = x, y = 0, and x = 4: vertices (0,0), (4,0), (4,4). Area = 8."
        ],
        "exercises": [
            {"question": "Solve graphically: x + y = 7 and x − y = 3.", "answer": "x = 5, y = 2"},
            {"question": "Find the y-intercept of y = 3x − 4.", "answer": "−4"},
            {"question": "Find the x-intercept of 2x + 5y = 10.", "answer": "5"},
            {"question": "Are the lines y = 2x + 1 and y = 2x − 3 parallel, perpendicular, or intersecting?", "answer": "Parallel (same slope)"},
            {"question": "Solve: 3x + 2y = 12 and 6x + 4y = 24.", "answer": "Infinite solutions (coincident lines)"},
            {"question": "Find the slope of the line through (1, 2) and (3, 8).", "answer": "3"},
            {"question": "Solve graphically: 2x − y = 1 and x + y = 5.", "answer": "x = 2, y = 3"},
            {"question": "What is the condition for two lines to be perpendicular?", "answer": "m₁ × m₂ = −1"}
        ],
        "key_facts": [
            "The graphical method gives an approximate solution; the algebraic method gives an exact solution.",
            "Two lines with the same slope are parallel.",
            "Two lines are perpendicular if the product of their slopes is −1.",
            "The intersection point of two lines is the solution of the system of equations.",
            "Coincident lines represent dependent equations with infinite solutions.",
            "Graphical methods are useful for visualizing relationships between variables."
        ],
        "enriched_topics": [
            {
                "topic": "Graphical Methods in Modern Applications",
                "sub_topic": "From Hand-Drawn Graphs to Digital Visualization",
                "detailed_content": "Graphical solution methods, while approximate, provide valuable visual insight into mathematical relationships. In economics, supply and demand curves intersect to determine equilibrium price and quantity. In physics, velocity-time graphs give displacement. In business, break-even analysis uses the intersection of cost and revenue lines. Modern software (Desmos, GeoGebra, MATLAB) has revolutionized graphing, allowing precise visualization and analysis. Graphical methods are essential in data science for understanding correlations, in machine learning for visualizing decision boundaries, and in engineering for system analysis. The concept of plotting data and finding patterns is fundamental to scientific inquiry. Even with computational tools, understanding the underlying graphical principles is crucial for interpreting results correctly.",
                "key_concepts": ["equilibrium", "break-even analysis", "data visualization", "decision boundary", "Desmos", "GeoGebra"],
                "formulas": ["Intersection = solution of system", "Parallel: m₁ = m₂", "Perpendicular: m₁m₂ = −1"],
                "examples": ["Supply = Demand → equilibrium", "Cost = Revenue → break-even point"],
                "experiment": "Plot y = 2x + 1 and y = −x + 4 on graph paper. Find their intersection point. Verify algebraically by solving the system."
            }
        ]
    },
    {
        "id": 28,
        "title": "Distance Formula",
        "definitions": {
            "Distance Formula": "The formula to find the distance between two points in a coordinate plane: d = √[(x₂−x₁)² + (y₂−y₁)²].",
            "Section Formula": "The formula to find a point dividing a line segment in a given ratio.",
            "Midpoint Formula": "The formula to find the middle point of a line segment.",
            "Collinear Points": "Points that lie on the same straight line.",
            "Equidistant": "At the same distance from a given point or line.",
            "Perpendicular Bisector": "The locus of points equidistant from two given points."
        },
        "key_concepts": {
            "distance_origin": "Distance of (x, y) from origin = √(x² + y²).",
            "distance_formula_derivation": "Derived from the Pythagorean theorem.",
            "section_internal": "Point dividing AB in ratio m:n internally.",
            "section_external": "Point dividing AB in ratio m:n externally.",
            "midpoint_special_case": "Midpoint is the section formula with m:n = 1:1.",
            "collinearity": "Three points are collinear if the sum of two distances equals the third.",
            "geometric_shapes": "Use distance formula to identify triangles, parallelograms, rhombus, etc."
        },
        "formulas": {
            "distance": "d = √[(x₂−x₁)² + (y₂−y₁)²]",
            "distance_origin": "d = √(x² + y²)",
            "section_internal": "P = ((mx₂+nx₁)/(m+n), (my₂+ny₁)/(m+n))",
            "section_external": "P = ((mx₂−nx₁)/(m−n), (my₂−ny₁)/(m−n))",
            "midpoint": "M = ((x₁+x₂)/2, (y₁+y₂)/2)",
            "centroid": "G = ((x₁+x₂+x₃)/3, (y₁+y₂+y₃)/3)"
        },
        "worked_examples": [
            "Find the distance between A(2, 3) and B(5, 7): d = √[(5−2)² + (7−3)²] = √(9+16) = 5.",
            "Find the distance of P(3, 4) from the origin: d = √(9+16) = 5.",
            "Find the point dividing A(2, 3) and B(8, 7) in ratio 2:1 internally: P = ((16+2)/3, (14+3)/3) = (6, 17/3).",
            "Find the mid point of A(−4, 2) and B(6, 8): M = (1, 5).",
            "Show that A(0,0), B(3,4), C(6,8) are collinear: AB = 5, BC = 5, AC = 10. AB + BC = AC. ✓",
            "Find the centroid of a triangle with vertices (1,2), (3,4), (5,6): G = (3, 4)."
        ],
        "exercises": [
            {"question": "Find the distance between (1, 2) and (4, 6).", "answer": "5 units"},
            {"question": "Find the distance of (−3, 4) from the origin.", "answer": "5 units"},
            {"question": "Find the mid point of (−2, 5) and (4, −1).", "answer": "(1, 2)"},
            {"question": "Find the point dividing (2, 3) and (6, 9) in ratio 1:2 internally.", "answer": "(10/3, 7)"},
            {"question": "Show that (0,0), (3,0), (0,4) form a right triangle.", "answer": "Sides 3, 4, 5; 3²+4²=5²"},
            {"question": "Find the centroid of a triangle with vertices (2,3), (4,5), (6,7).", "answer": "(4, 5)"},
            {"question": "Are (1,1), (2,2), (3,3) collinear? Justify.", "answer": "Yes, all lie on y = x"},
            {"question": "Find the distance between (a, 0) and (0, b).", "answer": "√(a² + b²)"}
        ],
        "key_facts": [
            "The distance formula is derived from the Pythagorean theorem.",
            "The distance of a point (x, y) from the origin is √(x² + y²).",
            "The midpoint formula is a special case of the section formula (1:1 ratio).",
            "Three points are collinear if the sum of two distances equals the third.",
            "The distance formula can be used to identify geometric shapes.",
            "The centroid of a triangle is the average of its vertices' coordinates."
        ],
        "enriched_topics": [
            {
                "topic": "Locus and the Distance Formula",
                "sub_topic": "Geometric Shapes Defined by Distance",
                "detailed_content": "The distance formula is the foundation of analytic geometry. A circle is defined as the locus of points equidistant from a centre: √[(x−h)² + (y−k)²] = r, giving (x−h)² + (y−k)² = r². The perpendicular bisector of a segment is the locus of points equidistant from the endpoints. Parabolas, ellipses, and hyperbolas (conic sections) are defined using distance relationships. The distance formula extends to 3D: d = √[(x₂−x₁)² + (y₂−y₁)² + (z₂−z₁)²]. In physics, it represents displacement. In machine learning, it's the basis of k-nearest neighbors and clustering algorithms. Understanding the distance formula opens the door to advanced geometry, calculus, and applied mathematics.",
                "key_concepts": ["locus", "circle equation", "conic sections", "3D distance", "clustering", "k-NN"],
                "formulas": ["Circle: (x−h)² + (y−k)² = r²", "3D distance: √[(x₂−x₁)² + (y₂−y₁)² + (z₂−z₁)²]"],
                "examples": ["Circle centre (2,3) radius 5: (x−2)² + (y−3)² = 25", "k-NN: find nearest points by distance"],
                "experiment": "Plot points that are 5 units from (0,0). You should get a circle. Verify by plotting (3,4), (4,3), (5,0), (0,5), (−3,4)."
            }
        ]
    }
]

# Build dataset
dataset = {
    "metadata": {
        "board": "ICSE",
        "class": 9,
        "subject": "Mathematics",
        "textbook": "Concise Mathematics - 9 (Selina Publishers)",
        "academic_year": "2026-27",
        "total_chapters": len(chapters),
        "enriched_topics_added": len(chapters)
    },
    "chapters": chapters
}

complete_path = f"{OUT}/icse_class9_mathematics_complete.json"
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

rag_path = f"{OUT}/icse_class9_mathematics_rag.csv"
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

enriched_path = f"{OUT}/icse_class9_mathematics_enriched_rag.csv"
with open(enriched_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chapter_id", "chapter_title", "topic", "sub_topic", "detailed_content", "key_concepts", "formulas", "examples", "experiment"])
    w.writeheader()
    w.writerows(enriched_rows)

print(f"✓ Complete JSON: {complete_path} ({os.path.getsize(complete_path)} bytes)")
print(f"✓ RAG CSV: {rag_path} ({os.path.getsize(rag_path)} bytes, {len(rag_rows)} rows)")
print(f"✓ Enriched CSV: {enriched_path} ({os.path.getsize(enriched_path)} bytes, {len(enriched_rows)} rows)")
print(f"✓ Total chapters: {len(chapters)}")
