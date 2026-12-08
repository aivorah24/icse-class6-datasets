#!/usr/bin/env python3
"""ISC Class 12 Economics dataset (CISCE ISC syllabus: microeconomics and macroeconomics).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Consumer Behaviour", "Utility analysis, law of diminishing marginal utility, consumer equilibrium, indifference curve analysis.",
      d={"Marginal utility": "Additional utility from one more unit.", "Indifference curve": "Combinations of two goods giving equal satisfaction.", "MRS": "Rate at which a consumer substitutes one good for another."},
      k={"equilibrium_cardinal": "MUx/Px = MUy/Py = MUm.", "equilibrium_ordinal": "Budget line tangent to the highest IC, MRS = Px/Py.", "ic_properties": "Downward sloping, convex, never intersect."},
      ex=[("Why is an IC convex?", "Diminishing MRS."), ("When is total utility maximum?", "When MU = 0."), ("What shifts the budget line?", "Change in income."), ("Can two ICs intersect?", "No.")],
      et=[("Consumer", "Price effect", "Price effect = substitution effect + income effect.", ["Slutsky"], [], [])]),
    C("Production and Costs", "Production function, law of variable proportions, returns to scale, cost concepts and curves.",
      k={"lvp": "Total product increases at increasing rate, then decreasing rate, then falls.", "costs": "TC = TFC + TVC; AC, AVC and MC are U-shaped; MC cuts AC at its minimum."},
      ex=[("Shape of AFC curve?", "Rectangular hyperbola."), ("Where does MC cut AVC?", "At its minimum."), ("What is a fixed cost?", "Cost that does not change with output."), ("Define returns to scale.", "Output change when all inputs change proportionately.")],
      et=[("Costs", "Economies of scale", "Large firms enjoy lower average costs through specialisation and bulk buying.", ["economies of scale"], [], [])]),
    C("Market Structures and Price Determination", "Revenue concepts, perfect competition, monopoly, monopolistic competition, oligopoly; equilibrium of firm.",
      k={"equilibrium": "Profit max at MR = MC with MC rising.", "perfect_competition": "Many sellers, homogeneous product, price taker, AR = MR.", "monopoly": "Single seller, price maker, downward AR."},
      ex=[("Shape of demand curve for a perfectly competitive firm?", "Horizontal."), ("Example of monopolistic competition?", "Toothpaste brands."), ("Condition for firm's equilibrium?", "MR = MC and MC cuts MR from below."), ("What is oligopoly?", "Few large sellers.")],
      et=[("Markets", "Price ceiling and floor", "Government sets maximum prices (rationing) or minimum support prices (farmers).", ["intervention"], [], [])]),
    C("National Income", "Circular flow, concepts (GDP, GNP, NNP, NDP), methods of measurement, real vs nominal.",
      f={"NNP at FC": "GNP at MP − depreciation − net indirect taxes", "GNP": "GDP + net factor income from abroad"},
      k={"methods": "Value-added, income and expenditure methods.", "precautions": "Avoid double counting; exclude transfer payments and second-hand goods."},
      ex=[("Which is national income?", "NNP at factor cost."), ("Are transfer payments included?", "No."), ("Real GDP is measured at?", "Constant prices."), ("What is the GDP deflator?", "Nominal GDP/Real GDP × 100.")],
      et=[("National income", "GDP and welfare", "GDP ignores income distribution, non-market work and environmental damage.", ["welfare"], [], [])]),
    C("Money and Banking", "Functions of money, commercial banks and credit creation, RBI and monetary policy instruments.",
      f={"Money multiplier": "1/CRR (or 1/LRR)"},
      k={"rbi_tools": "Repo rate, reverse repo, CRR, SLR, open market operations.", "credit_creation": "Banks create deposits from initial deposits subject to reserve ratio."},
      ex=[("If LRR is 20%, money multiplier?", "5."), ("Effect of raising repo rate?", "Reduces credit and inflation."), ("Primary function of money?", "Medium of exchange."), ("Who issues currency notes in India?", "RBI (₹1 notes by Government).")],
      et=[("Banking", "Digital currency", "RBI is piloting the e-rupee (CBDC).", ["CBDC"], [], [])]),
    C("Determination of Income and Employment", "Aggregate demand and supply, consumption and saving functions, investment multiplier, excess and deficient demand.",
      f={"Multiplier": "k = 1/(1 − MPC) = 1/MPS", "Equilibrium": "AD = AS or S = I"},
      ex=[("If MPC = 0.8, multiplier?", "5."), ("What is deficient demand?", "AD less than AS at full employment."), ("MPC + MPS?", "1."), ("Measure to correct inflationary gap?", "Raise taxes / reduce government spending.")],
      et=[("Macroeconomics", "Paradox of thrift", "If all save more, income may fall and total saving may not rise.", ["paradox"], [], [])]),
    C("Government Budget and Balance of Payments", "Budget components and deficits; foreign exchange rate; balance of payments.",
      k={"deficits": "Revenue deficit, fiscal deficit (borrowing requirement), primary deficit (fiscal deficit − interest).", "bop": "Current account (trade, invisibles) and capital account (FDI, loans).", "exchange_rate": "Flexible rates set by demand and supply of foreign currency."},
      ex=[("What does fiscal deficit indicate?", "Total borrowing requirement of government."), ("Effect of rupee depreciation on exports?", "Exports become cheaper, may rise."), ("Is income tax direct?", "Yes."), ("What is a trade deficit?", "Imports exceed exports of goods.")],
      et=[("Public finance", "Fiscal responsibility", "The FRBM Act targets reducing fiscal deficit to sustainable levels.", ["FRBM"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(12, "economics", "Economics", "ISC Economics Class XII (CISCE syllabus)", CHAPTERS)
