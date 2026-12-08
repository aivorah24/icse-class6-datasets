#!/usr/bin/env python3
"""ISC Class 11 Accounts dataset (CISCE ISC syllabus).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Introduction to Accounting", "Meaning, objectives, users of accounting information, basic terms, accounting principles and concepts.",
      d={"Accounting": "Process of identifying, recording, classifying, summarising and communicating financial information.", "Asset": "Resource owned by the business with future benefit.", "Liability": "Amount owed to outsiders.", "Capital": "Owner's investment in the business."},
      k={"concepts": "Business entity, money measurement, going concern, accounting period, cost, dual aspect, revenue recognition, matching, accrual, conservatism, consistency, materiality.", "users": "Owners, management, creditors, investors, government."},
      ex=[("State the business entity concept.", "Business is separate from its owner."), ("What is the dual aspect concept?", "Every transaction has two equal aspects: debit and credit."), ("Which concept assumes the business will continue?", "Going concern."), ("Give one internal user.", "Management.")],
      et=[("Accounting", "Accounting standards", "Ind AS and AS issued by ICAI ensure uniformity and comparability of financial statements.", ["standards"], [], [])]),
    C("Accounting Equation and Rules of Debit and Credit", "Accounting equation, effect of transactions, rules of debit and credit.",
      f={"Accounting equation": "Assets = Liabilities + Capital"},
      k={"modern_rules": "Increase in assets and expenses: debit; increase in liabilities, capital and income: credit.", "traditional_rules": "Personal: debit receiver, credit giver; real: debit what comes in; nominal: debit expenses and losses, credit incomes and gains."},
      we=[("Equation", "Started business with cash ₹50,000; bought goods on credit ₹10,000. Show the equation.", "Assets (cash 50,000 + stock 10,000) = Liabilities (creditors 10,000) + Capital 50,000.")],
      ex=[("Effect of paying a creditor?", "Assets and liabilities both decrease."), ("Is drawings debited or credited?", "Debited."), ("Rent paid — which account is debited?", "Rent A/c."), ("What is a nominal account?", "Account of expenses, losses, incomes and gains.")],
      et=[("Rules", "Double entry", "Every debit has an equal credit, so total debits always equal total credits.", ["double entry"], [], [])]),
    C("Journal and Ledger", "Recording transactions in the journal, compound entries, posting to ledger and balancing.",
      d={"Journal": "Book of original entry recording transactions chronologically.", "Ledger": "Principal book containing all accounts.", "Narration": "Brief explanation below a journal entry."},
      we=[("Entry", "Purchased furniture for cash ₹5,000. Journalise.", "Furniture A/c Dr 5,000 To Cash A/c 5,000 (Being furniture purchased for cash)."),
          ("Entry", "Sold goods to Ravi on credit ₹8,000.", "Ravi A/c Dr 8,000 To Sales A/c 8,000.")],
      ex=[("What is posting?", "Transferring journal entries to ledger accounts."), ("What does a debit balance in a personal account indicate?", "The person is a debtor."), ("Journalise: withdrew cash for personal use ₹2,000.", "Drawings A/c Dr 2,000 To Cash A/c 2,000."), ("Why is a journal called a book of original entry?", "Transactions are first recorded there.")],
      et=[("Recording", "Compound entry", "When several accounts are affected, one compound entry records all debits and credits together.", ["compound entry"], [], [])]),
    C("Subsidiary Books and Cash Book", "Purchases, sales, returns books, journal proper; single, double and triple column cash books; petty cash book.",
      k={"books": "Purchases book records credit purchases of goods; sales book records credit sales; cash book records all cash transactions.", "contra": "Contra entries affect both cash and bank columns (marked 'C').", "imprest": "Petty cash under imprest system is restored to a fixed amount periodically."},
      ex=[("Which book records credit sales of goods?", "Sales book."), ("What is a contra entry?", "An entry affecting both cash and bank accounts."), ("Can the cash column show a credit balance?", "No."), ("What is an imprest amount?", "Fixed float given to the petty cashier.")],
      et=[("Cash book", "Discount columns", "Discount allowed is recorded on the debit side and discount received on the credit side of the triple column cash book.", ["discount"], [], [])]),
    C("Bank Reconciliation Statement", "Need for BRS, causes of difference between cash book and pass book, preparation.",
      k={"causes": "Cheques issued but not presented, cheques deposited but not cleared, bank charges, interest credited, direct deposits, errors."},
      we=[("BRS", "Cash book balance ₹10,000; cheques issued but not presented ₹2,000; bank charges ₹100. Find pass book balance.", "10,000 + 2,000 − 100 = ₹11,900.")],
      ex=[("Why is BRS prepared?", "To reconcile differences between cash book and pass book balances."), ("Effect of cheques deposited but not yet credited on pass book?", "Pass book shows a lower balance."), ("Is BRS part of the books of account?", "No, it is a statement."), ("What is an overdraft?", "Excess withdrawal over deposit allowed by the bank.")],
      et=[("BRS", "Detecting fraud", "Regular reconciliation detects errors and unauthorised transactions early.", ["internal control"], [], [])]),
    C("Trial Balance and Rectification of Errors", "Preparation of trial balance, types of errors, suspense account and rectification.",
      d={"Trial balance": "Statement of debit and credit balances of all ledger accounts to check arithmetical accuracy.", "Suspense account": "Temporary account to hold the difference in a trial balance."},
      k={"errors": "Errors of omission, commission, principle and compensating errors; some do not affect the trial balance."},
      ex=[("Give an error not disclosed by trial balance.", "Error of complete omission."), ("What is an error of principle?", "Treating capital expenditure as revenue or vice versa."), ("Purpose of suspense account?", "To temporarily balance the trial balance."), ("Is trial balance an account?", "No, a statement.")],
      et=[("Errors", "Rectifying entries", "Rectify by passing an entry that reverses the wrong effect and records the right one, through suspense if one side only was wrong.", ["rectification"], [], [])]),
    C("Depreciation, Provisions and Reserves", "Meaning and causes of depreciation, straight line and written down value methods, provisions and reserves.",
      d={"Depreciation": "Permanent decline in value of a fixed asset due to use, time or obsolescence.", "Provision": "Amount set aside for a known liability or loss.", "Reserve": "Appropriation of profit to strengthen the business."},
      f={"SLM": "Depreciation = (Cost − Scrap value) / Useful life", "WDV": "Depreciation = Book value × rate"},
      we=[("SLM", "Machine cost ₹1,00,000, scrap ₹10,000, life 9 years. Annual depreciation?", "(1,00,000 − 10,000)/9 = ₹10,000.")],
      ex=[("Which method gives equal depreciation each year?", "Straight line method."), ("Is a provision a charge on profit?", "Yes."), ("Give an example of a reserve.", "General reserve."), ("Cause of depreciation?", "Wear and tear.")],
      et=[("Depreciation", "Choosing a method", "WDV suits assets losing value faster early (vehicles); SLM suits assets with uniform use.", ["method choice"], [], [])]),
    C("Financial Statements of a Sole Proprietor", "Trading account, profit and loss account and balance sheet with adjustments.",
      k={"adjustments": "Closing stock, outstanding and prepaid expenses, accrued and advance income, depreciation, bad debts and provision for doubtful debts.", "gross_profit": "Gross profit = net sales − cost of goods sold."},
      f={"COGS": "Opening stock + Purchases + Direct expenses − Closing stock"},
      ex=[("Where is closing stock shown?", "Credit side of trading account and assets side of balance sheet."), ("Treatment of outstanding salary?", "Added to salary in P&L and shown as liability."), ("What is a balance sheet?", "Statement of financial position on a date."), ("Is carriage inwards a direct expense?", "Yes.")],
      et=[("Final accounts", "Marshalling", "Assets and liabilities can be arranged in order of liquidity or permanence in the balance sheet.", ["marshalling"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(11, "accounts", "Accounts", "ISC Accounts Class XI (CISCE syllabus)", CHAPTERS)
