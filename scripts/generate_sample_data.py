
import sqlite3
import os
from faker import Faker
import random
from datetime import date

fake = Faker()
random.seed(42)

# Connect to database
db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'eviction_prevention.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Generate 1000 tenants
tenants = []
for _ in range(1000):
    tenants.append((
        fake.first_name(),
        fake.last_name(),
        fake.email(),
        fake.phone_number(),
        fake.street_address(),
        fake.city(),
        fake.state_abbr(),
        fake.zipcode()
    ))

# Generate 200 landlords
landlords = []
for _ in range(200):
    landlords.append((
        fake.company(),
        fake.company_email(),
        fake.phone_number(),
        fake.address()
    ))

# Generate 1600 cases
case_types = ['Non-payment', 'Lease violation', 'No-fault', 'Property damage', 'Illegal activity']
statuses = ['open', 'closed', 'pending']

cases =[]
for i in range(1600):
    cases.append((
        random.randint(1, 1000),
        random.randint(1,200),
        f'EVT-{2024}-{str(i+10).zfill(4)}',
        fake.date_between(start_date=date(2023, 1, 1), end_date=date(2024, 12, 31)),
        random.choice(case_types),
        random.choice(statuses),
        round(random.uniform(0.1, 0.99), 2)
    ))

# Generate 1600 court documents
doc_types = ['Eviction Notice', 'Court Filing', 'Response Letter', 'Settlement Agreement', 'Judgement']
raw_texts = [
    'Tenant has failed to pay rent for {} months totaling ${}. Immediate vacate required.',
    'Tenant is {} months behind on rent totaling ${}. Final notice before court filing.',
    'Lease violation reported. Tenant has {} unauthorized occupants.',
    'Property damage estimated at ${}. Tenant has {} days to respond.',
    'No-fault eviction notice. Landlord requires possession within {} days.',
]

documents = []
for i in range(1600):
    template = random.choice(raw_texts)
    text = template.format(random.randint(1, 6), random.randint(500, 10000))
    documents.append((
        i+1,
        random.choice(doc_types),
        f'documents_{i+1}.pdf',
        text,
        None,
        None
    ))

# Insert all data
cursor.executemany('INSERT INTO tenants (first_name, last_name, email, phone, address, city, state, zip_code) VALUES(?, ?, ?, ?, ?, ?, ?, ?)', tenants)
cursor.executemany('INSERT INTO landlords (name, email, phone, property_address) VALUES (?, ?, ?, ?)', landlords)
cursor.executemany('INSERT INTO cases(tenant_id, landlord_id, case_number, filing_date, case_type, status, risk_score) VALUES (?, ?, ?, ?, ?, ?, ?)', cases)
cursor.executemany('INSERT INTO court_documents(case_id, document_type, file_name, raw_text, nlp_summary, sentiment_score) VALUES(?, ?, ?, ?, ?, ?)', documents)

conn.commit()
conn.close()

print("Large dataset generated successfully")
print("- 1000 tenants added")
print("- 200 landlords added")
print("- 1600 cases added")
print("- 1600 court documents added")
