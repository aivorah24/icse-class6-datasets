#!/usr/bin/env python3
"""ISC Class 11 Economics dataset (CISCE ISC syllabus: basic concepts, Indian economy, statistics).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Basic Concepts of Economics", "Meaning of economics, central problems, production possibility curve, opportunity cost, microeconomics and macroeconomics.",
      d={"Scarcity": "Limited resources relative to unlimited wants.", "Opportunity cost": "Value of the next best alternative foregone.", "PPC": "Curve showing maximum combinations of two goods producible with given resources and technology."},
      k={"central_problems": "What to produce, how to produce and for whom to produce.", "ppc_shape": "PPC is concave due to increasing marginal opportunity cost.", "micro_macro": "Micro studies individual units; macro studies the economy as a whole."},
      ex=[("Why does an economic problem arise?", "Because resources are scarce and have alternative uses."), ("What does a point inside the PPC show?", "Under-utilisation of resources."), ("What shifts the PPC outward?", "Growth in resources or technology."), ("Give an example of a macro variable.", "National income.")],
      et=[("Basics", "Positive vs normative", "Positive economics describes 'what is'; normative economics suggests 'what ought to be'.", ["positive", "normative"], [], [])]),
    C("Theory of Demand", "Demand, law of demand, demand curve, determinants, movement vs shift, elasticity of demand.",
      d={"Demand": "Quantity a consumer is willing and able to buy at a given price and time.", "Price elasticity": "% change in quantity demanded / % change in price."},
      k={"law": "Other things equal, quantity demanded falls as price rises.", "exceptions": "Giffen goods, Veblen goods, expectation of price rise.", "determinants": "Price, income, prices of related goods, tastes, expectations.",
         "elasticity_factors": "Availability of substitutes, nature of good, proportion of income, time period."},
      f={"Percentage method": "Ed = (ΔQ/Q) ÷ (ΔP/P)", "Total outlay": "Elastic if expenditure rises when price falls"},
      we=[("Elasticity", "Price falls from ₹10 to ₹8 and demand rises from 100 to 150 units. Find Ed.", "(50/100) ÷ (2/10) = 2.5 (elastic).")],
      ex=[("What causes a movement along the demand curve?", "Change in the good's own price."), ("What is a Giffen good?", "An inferior good whose demand rises with price."), ("Elasticity of demand for salt?", "Inelastic."),
          ("Effect of a rise in income on an inferior good?", "Demand falls."), ("Are tea and coffee complements or substitutes?", "Substitutes.")],
      et=[("Demand", "Cross elasticity", "Positive cross elasticity means substitutes; negative means complements.", ["cross elasticity"], [], [])]),
    C("Theory of Supply", "Supply, law of supply, determinants, movement vs shift, elasticity of supply.",
      d={"Supply": "Quantity a producer is willing to offer at a given price and time.", "Elasticity of supply": "% change in quantity supplied / % change in price."},
      k={"law": "Other things equal, quantity supplied rises with price.", "determinants": "Price, input costs, technology, taxes and subsidies, prices of other goods, goals of firm."},
      ex=[("Effect of better technology on supply?", "Supply curve shifts right."), ("Is supply of perishable goods elastic in the short run?", "No, inelastic."), ("What does a vertical supply curve show?", "Perfectly inelastic supply."), ("Effect of a tax on supply?", "Supply decreases (shifts left).")],
      et=[("Supply", "Market equilibrium", "Equilibrium price is where demand equals supply; shortages push prices up and surpluses push them down.", ["equilibrium"], [], [])]),
    C("Indian Economy: Features and Planning", "Features of the Indian economy at independence, economic planning, Five-Year Plans and NITI Aayog.",
      k={"colonial_legacy": "Stagnant agriculture, de-industrialisation, poor infrastructure, high poverty.", "planning_goals": "Growth, modernisation, self-reliance and equity.", "niti": "NITI Aayog replaced the Planning Commission in 2015."},
      ex=[("When did the First Five-Year Plan begin?", "1951."), ("What replaced the Planning Commission?", "NITI Aayog."), ("State one goal of planning.", "Self-reliance."), ("Feature of Indian economy at independence?", "Dependence on agriculture.")],
      et=[("Planning", "Mixed economy", "India adopted a mixed economy with public and private sectors coexisting.", ["mixed economy"], [], [])]),
    C("Economic Reforms since 1991 (LPG)", "Liberalisation, privatisation, globalisation; impact of reforms; GST and demonetisation (overview).",
      k={"causes": "Balance-of-payments crisis, high fiscal deficit, inflation.", "measures": "Delicensing, reduced tariffs, disinvestment, FDI liberalisation, financial sector reforms."},
      ex=[("What does LPG stand for?", "Liberalisation, privatisation, globalisation."), ("Why were reforms introduced in 1991?", "Due to a balance-of-payments crisis."), ("What is disinvestment?", "Selling government equity in public sector enterprises."), ("State one effect of globalisation.", "Increased foreign investment and trade.")],
      et=[("Reforms", "Critique", "Reforms raised growth but critics point to agrarian distress and widening inequality.", ["growth", "inequality"], [], [])]),
    C("Poverty, Unemployment and Human Capital", "Measures of poverty, causes, poverty alleviation programmes; types of unemployment; human capital formation.",
      d={"Poverty line": "Minimum income/consumption needed for basic needs.", "Disguised unemployment": "More people working than needed; marginal productivity zero.", "Human capital": "Stock of skills, education and health of people."},
      k={"programmes": "MGNREGA, PMAY, NRLM.", "unemployment_types": "Disguised, seasonal, structural, frictional, educated unemployment."},
      ex=[("Which type of unemployment is common in agriculture?", "Disguised and seasonal."), ("Name a rural employment scheme.", "MGNREGA."), ("How does education build human capital?", "It improves skills and productivity."), ("What is absolute poverty?", "Inability to meet basic needs.")],
      et=[("Development", "HDI", "The Human Development Index combines life expectancy, education and income.", ["HDI"], [], [])]),
    C("Statistics: Collection and Presentation of Data", "Primary and secondary data, sampling, classification, tables and diagrams.",
      d={"Primary data": "Data collected first-hand.", "Secondary data": "Data already collected by others.", "Sampling": "Selecting a part of the population for study."},
      k={"methods": "Census and sample methods; random and non-random sampling.", "presentation": "Tables, bar diagrams, pie charts, histograms, frequency polygons, ogives."},
      ex=[("Give one source of secondary data.", "Census of India reports."), ("What is a random sample?", "Each item has an equal chance of selection."), ("Name a diagram for parts of a whole.", "Pie chart."), ("What is an exclusive class interval?", "Upper limit excluded from the class.")],
      et=[("Statistics", "Sampling errors", "Sampling errors arise because a sample is not the whole population; larger samples reduce them.", ["errors"], [], [])]),
    C("Statistics: Measures of Central Tendency and Dispersion", "Mean, median, mode; range, quartile deviation, mean deviation, standard deviation; correlation and index numbers.",
      f={"Mean": "x̄ = Σfx/Σf", "SD": "σ = √(Σf(x − x̄)²/Σf)", "Coefficient of variation": "σ/x̄ × 100", "Karl Pearson": "r = Σdxdy/√(Σdx²Σdy²)", "Laspeyres index": "Σp₁q₀/Σp₀q₀ × 100"},
      ex=[("Which average is best for qualitative data?", "Median (or mode)."), ("Range of r?", "−1 to +1."), ("What does r = 0 indicate?", "No linear correlation."), ("Use of consumer price index?", "Measuring inflation and adjusting wages.")],
      et=[("Statistics", "Index numbers", "Index numbers compare changes over time; WPI and CPI track inflation in India.", ["CPI", "WPI"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(11, "economics", "Economics", "ISC Economics Class XI (CISCE syllabus)", CHAPTERS)
