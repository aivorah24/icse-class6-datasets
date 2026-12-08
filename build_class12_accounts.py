#!/usr/bin/env python3
"""ISC Class 12 Accounts dataset (CISCE ISC syllabus).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Partnership: Fundamentals", "Partnership deed, provisions in absence of deed, profit and loss appropriation account, interest on capital and drawings, fixed and fluctuating capitals, guarantee of profit.",
      k={"no_deed": "Equal profit sharing, no interest on capital, 6% p.a. interest on partners' loans, no salary.", "capitals": "Fixed capital method uses separate current accounts."},
      f={"Interest on drawings (equal monthly, beginning)": "Total × rate × 6.5/12", "Interest on drawings (end of month)": "Total × rate × 5.5/12"},
      ex=[("Interest on partner's loan in absence of deed?", "6% p.a."), ("Where is interest on capital shown?", "Debit side of P&L Appropriation A/c."), ("What is a partnership deed?", "Written agreement of partnership terms."), ("Average period for equal drawings at middle of each month?", "6 months.")],
      et=[("Partnership", "Past adjustments", "Errors in earlier appropriations are corrected through partners' capital accounts by a single adjustment entry.", ["adjustment"], [], [])]),
    C("Goodwill", "Nature, factors affecting, methods of valuation — average profit, super profit, capitalisation.",
      f={"Average profit": "Goodwill = average profit × number of years' purchase", "Super profit": "Super profit = average profit − normal profit", "Capitalisation": "Goodwill = capitalised value of average profit − net assets"},
      we=[("Super profit", "Average profit ₹60,000, normal profit ₹40,000; goodwill at 3 years' purchase?", "Super profit 20,000 × 3 = ₹60,000.")],
      ex=[("Is goodwill a fictitious asset?", "No, it is intangible."), ("Name one factor affecting goodwill.", "Location."), ("When is goodwill valued?", "On change in profit ratio, admission, retirement or death."), ("What is normal profit?", "Capital employed × normal rate of return.")],
      et=[("Goodwill", "Hidden goodwill", "If a new partner's capital implies a higher firm value than net assets, the difference is hidden goodwill.", ["hidden goodwill"], [], [])]),
    C("Reconstitution: Admission, Retirement and Death of a Partner", "New and sacrificing/gaining ratios, revaluation account, treatment of goodwill and reserves, capital adjustment, settlement of retiring/deceased partner.",
      f={"Sacrificing ratio": "Old ratio − New ratio", "Gaining ratio": "New ratio − Old ratio"},
      ex=[("Who compensates for goodwill on admission?", "New partner to sacrificing partners."), ("Purpose of revaluation account?", "Record changes in values of assets and liabilities."), ("Who pays retiring partner's goodwill share?", "Gaining partners."), ("How are accumulated reserves treated?", "Distributed to old partners in old ratio.")],
      et=[("Reconstitution", "Executor's account", "Amount due to a deceased partner is transferred to the executor's account.", ["executor"], [], [])]),
    C("Dissolution of Partnership Firm", "Modes of dissolution, realisation account, settlement of accounts.",
      ex=[("Which account records sale of assets on dissolution?", "Realisation account."), ("Order of payment on dissolution?", "Outside liabilities, partners' loans, capital, then surplus."), ("Is dissolution of partnership same as dissolution of firm?", "No."), ("Who bears realisation loss?", "Partners in profit ratio.")],
      et=[("Dissolution", "Garner vs Murray", "Deficiency of an insolvent partner is borne by solvent partners in capital ratio (where applicable).", ["insolvency"], [], [])]),
    C("Company Accounts: Shares and Debentures", "Issue of shares at par/premium, calls in arrears/advance, forfeiture and reissue; issue and redemption of debentures.",
      ex=[("Where is securities premium shown?", "Under Reserves and Surplus."), ("What is forfeiture?", "Cancellation of shares for non-payment of calls."), ("Can a company issue shares at a discount?", "Only sweat equity, under law."), ("What is a debenture?", "Acknowledgement of debt with fixed interest.")],
      et=[("Company", "Over-subscription", "Excess applications are rejected, refunded or allotted pro rata.", ["pro rata"], [], [])]),
    C("Analysis of Financial Statements", "Comparative and common-size statements, accounting ratios, cash flow statement.",
      f={"Current ratio": "Current assets/current liabilities", "Quick ratio": "Quick assets/current liabilities", "Debt–equity": "Long-term debt/equity", "Net profit ratio": "Net profit/revenue × 100", "Inventory turnover": "COGS/average inventory"},
      ex=[("Ideal current ratio?", "2:1."), ("Ideal quick ratio?", "1:1."), ("Cash flow from operating activities includes?", "Cash from sales and payments to suppliers."), ("Is depreciation added back in indirect method?", "Yes.")],
      et=[("Analysis", "Limitations of ratios", "Ratios ignore qualitative factors and inflation and depend on accounting policies.", ["limitations"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(12, "accounts", "Accounts", "ISC Accounts Class XII (CISCE syllabus)", CHAPTERS)
