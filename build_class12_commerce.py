#!/usr/bin/env python3
"""ISC Class 12 Commerce dataset (CISCE ISC syllabus: business management).
Original study material — textbook text and exercises are not reproduced."""
from dataset_common import chapter as C, write_dataset

CHAPTERS = [
    C("Management: Nature, Principles and Functions", "Meaning, levels and functions of management; Fayol's principles and Taylor's scientific management.",
      k={"functions": "Planning, organising, staffing, directing and controlling.", "fayol": "14 principles including division of work, unity of command, scalar chain, esprit de corps.", "taylor": "Science not rule of thumb, harmony, cooperation, functional foremanship."},
      ex=[("Who is the father of scientific management?", "F.W. Taylor."), ("Name one Fayol principle.", "Unity of command."), ("Which function compares actual with standard?", "Controlling."), ("Levels of management?", "Top, middle and lower.")],
      et=[("Management", "Coordination", "Coordination is the essence of management, binding all functions.", ["coordination"], [], [])]),
    C("Human Resource Management", "Recruitment, selection, training, compensation and performance appraisal.",
      ex=[("Internal source of recruitment?", "Promotion/transfer."), ("Purpose of training?", "Improve skills and efficiency."), ("What is induction?", "Introducing a new employee to the job and organisation."), ("Name an appraisal method.", "360-degree feedback.")],
      et=[("HRM", "Motivation", "Maslow's hierarchy: physiological, safety, social, esteem, self-actualisation.", ["Maslow"], [], [])]),
    C("Business Communication", "Process, types, barriers and ways to improve communication.",
      ex=[("Name a formal channel.", "Downward communication from manager to staff."), ("What is grapevine?", "Informal communication."), ("Give a semantic barrier.", "Poorly expressed message."), ("How to improve communication?", "Clarify ideas and seek feedback.")],
      et=[("Communication", "Digital tools", "Email, video meetings and collaboration apps speed business communication.", ["digital"], [], [])]),
    C("Marketing", "Marketing concept, marketing mix (4Ps), branding, packaging, pricing, promotion and advertising.",
      ex=[("What are the 4Ps?", "Product, price, place, promotion."), ("Function of packaging?", "Protection and promotion."), ("Give an advantage of advertising.", "Reaches a large audience."), ("What is a brand?", "Name/symbol identifying a seller's product.")],
      et=[("Marketing", "Digital marketing", "Search, social media and influencer marketing target customers precisely.", ["digital marketing"], [], [])]),
    C("Financial Management and Stock Exchange", "Financial decisions, capital structure, working capital, stock exchange and SEBI.",
      ex=[("Name the three financial decisions.", "Investment, financing and dividend decisions."), ("Regulator of Indian securities market?", "SEBI."), ("What is working capital?", "Current assets minus current liabilities."), ("Name an Indian stock exchange.", "NSE / BSE.")],
      et=[("Finance", "Dematerialisation", "Shares held electronically in demat accounts reduce risk of loss and forgery.", ["demat"], [], [])]),
    C("Consumer Protection", "Consumer rights and responsibilities, Consumer Protection Act 2019, redressal machinery.",
      ex=[("Three tiers of redressal?", "District, State and National Commissions."), ("One consumer responsibility?", "Ask for a bill."), ("What is the CCPA?", "Central Consumer Protection Authority."), ("Give a consumer right.", "Right to safety.")],
      et=[("Consumers", "E-commerce rules", "Online sellers must display return policies and grievance officers under consumer law.", ["e-commerce"], [], [])]),
]

if __name__ == "__main__":
    write_dataset(12, "commerce", "Commerce", "ISC Commerce Class XII (CISCE syllabus)", CHAPTERS)
