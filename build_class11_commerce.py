#!/usr/bin/env python3
"""ISC Class 11 Commerce dataset (CISCE ISC syllabus).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Business Environment and Nature of Business", "Concept of business, its objectives, business environment — internal and external, economic and non-economic.",
      d={"Business": "Economic activity of producing and exchanging goods and services for profit.", "Business environment": "All internal and external forces that affect a business."},
      k={"objectives": "Economic (profit, growth), social, human and national objectives.", "environment": "Economic, political, legal, social, technological and demographic factors."},
      ex=[("State one social objective of business.", "Supplying quality goods at fair prices."), ("Give an example of a technological factor.", "Digital payments."), ("Is profit the only objective of business?", "No; social and human objectives also matter."), ("What is internal environment?", "Factors within the firm such as policies and resources.")],
      et=[("Business", "Corporate social responsibility", "Companies above certain thresholds must spend 2% of average net profit on CSR under the Companies Act 2013.", ["CSR"], [], [])]),
    C("Forms of Business Organisation", "Sole proprietorship, partnership, LLP, cooperative society, joint stock company and their features.",
      k={"sole": "Single owner, unlimited liability, easy formation.", "partnership": "2 or more persons, profit sharing, unlimited liability (except LLP).", "company": "Separate legal entity, limited liability, perpetual succession.", "cooperative": "Voluntary association for mutual help, one member one vote."},
      ex=[("Which form has perpetual succession?", "Joint stock company."), ("Liability of a sole trader?", "Unlimited."), ("What is LLP?", "Limited liability partnership — partners have limited liability."), ("Principle of a cooperative?", "One member, one vote.")],
      et=[("Forms", "Choosing a form", "Capital needs, liability, control and continuity decide the most suitable form.", ["choice of form"], [], [])]),
    C("Business Services: Banking, Insurance, Communication and Transport", "Types of banks and their functions, e-banking, principles of insurance, communication and transport services.",
      k={"banking": "Commercial banks accept deposits and give loans; RBI is the central bank.", "insurance_principles": "Utmost good faith, insurable interest, indemnity, contribution, subrogation, proximate cause.", "e_banking": "NEFT, RTGS, IMPS, UPI."},
      ex=[("Which principle does not apply to life insurance?", "Indemnity."), ("Name India's central bank.", "Reserve Bank of India."), ("What is UPI?", "Unified Payments Interface for instant mobile transfers."), ("Give two functions of a commercial bank.", "Accepting deposits and lending.")],
      et=[("Services", "Financial inclusion", "Jan Dhan accounts, Aadhaar and mobile banking have widened access to banking.", ["inclusion"], [], [])]),
    C("Trade: Internal and International", "Wholesale and retail trade, types of retailers, e-commerce; international trade procedures.",
      k={"retail": "Itinerant (hawkers) and fixed-shop retailers (departmental stores, chain stores, supermarkets).", "export_procedure": "Order, IEC, letter of credit, shipment, customs clearance, realisation of payment."},
      ex=[("What is a chain store?", "Multiple shops owned by one organisation selling similar goods."), ("What is a letter of credit?", "Bank's guarantee of payment to the exporter."), ("Give one advantage of e-commerce.", "Convenience of 24×7 shopping."), ("Who is a wholesaler?", "Trader who buys in bulk from producers and sells to retailers.")],
      et=[("Trade", "Logistics", "Efficient warehousing and transport cut costs in both domestic and international trade.", ["logistics"], [], [])]),
    C("Sources of Business Finance", "Owner's and borrowed funds; shares, debentures, retained earnings, loans, trade credit.",
      k={"shares": "Equity shareholders are owners; preference shareholders get fixed dividend priority.", "debentures": "Borrowed capital with fixed interest.", "short_term": "Trade credit, bank overdraft, commercial paper."},
      ex=[("Who are the real owners of a company?", "Equity shareholders."), ("Is debenture interest a charge on profit?", "Yes."), ("Give a short-term source of finance.", "Trade credit."), ("What are retained earnings?", "Profits ploughed back into the business.")],
      et=[("Finance", "Capital structure", "Mix of equity and debt affects risk and returns of a firm.", ["capital structure"], [], [])]),
    C("Social Responsibility and Business Ethics", "Responsibility towards stakeholders, business ethics, consumer protection.",
      k={"stakeholders": "Owners, employees, consumers, government, community.", "consumer_rights": "Right to safety, information, choice, being heard, redressal and consumer education."},
      ex=[("Name the Act protecting consumers.", "Consumer Protection Act, 2019."), ("Give one consumer right.", "Right to be informed."), ("What is business ethics?", "Moral principles guiding business behaviour."), ("Responsibility towards employees?", "Fair wages and safe working conditions.")],
      et=[("Ethics", "Sustainable business", "Reducing waste and emissions balances profit with environmental responsibility.", ["sustainability"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(11, "commerce", "Commerce", "ISC Commerce Class XI (CISCE syllabus)", CHAPTERS)
