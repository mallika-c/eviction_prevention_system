
import sqlite3
import os
from datetime import date

# Connect to database
db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'eviction_prevention.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()


# Sample tenants
tenants = [
    ('Maria', 'Garcia', 'maria.garcia@email.com', '555-0101', '123 Oak St', 'Boston', 'MA', '02101'),
    ('James', 'Wilson', 'james.wilson@email.com', '555-0102', '456 Elm St', 'Boston', 'MA', '02102'),
    ('Aisha', 'Johnson', 'aisha.j@email.com', '555-0103', '789 Pine St', 'Boston', 'MA', '02103'),
    ('David', 'Lee', 'david.lee@email.com', '555-0104', '321 Maple Ave', 'Boston', 'MA', '02104'),
    ('Sofia', 'Martinez', 'sofia.m@email.com', '555-0105', '654 Cedar Rd', 'Boston', 'MA', '02105'),
]

# Sample landlords
landlords = [
    ('Greenfield Properties', 'contact@greenfield.com', '555-0201', '100 Business Park, Boston MA'),
    ('Harbor Housing LLC', 'info@harborhousing.com', '555-0202', '200 Commerce St, Boston MA'),
    ('Bay State Rentals', 'hello@baystate.com', '555-0203', '300 Trade Ave, Boston MA'),
]

# Sample cases
cases = [
    (1, 1, 'EVT-2024-001', date(2024, 1, 15), 'Non-payment', 'open', 0.85),
    (2, 1, 'EVT-2024-002', date(2024, 2, 3), 'Non-payment', 'open', 0.72),
    (3, 2, 'EVT-2024-003', date(2024, 2, 20), 'Lease violation', 'closed', 0.45),
    (4, 3, 'EVT-2024-004', date(2024, 3, 10), 'Non-payment', 'open', 0.91),
    (5, 3, 'EVT-2024-005', date(2024, 3, 28), 'No-fault', 'open', 0.60),
]

# Sample court documents
documents = [
    (1, 'Eviction Notice', 'notice_001.pdf', 'Tenant has failed to pay rent for 3 months totaling $4,500. Immediate vacate required.', None, None),
    (2, 'Eviction Notice', 'notice_002.pdf', 'Tenant is 2 months behind on rent totaling $3,200. Final notice before court filing.', None, None),
    (4, 'Court Filing', 'filing_004.pdf', 'Emergency eviction filing. Tenant owes $6,800 in unpaid rent over 4 months.', None, None),
    (5, 'Eviction Notice', 'notice_005.pdf', 'Landlord seeks possession of unit for personal use. 60 day notice provided to tenant.', None, None),
]

# Insert data
cursor.executemany('INSERT OR IGNORE INTO tenants (first_name, last_name, email, phone, address, city, state, zip_code) VALUES (?,?,?,?,?,?,?,?)', tenants)
cursor.executemany('INSERT OR IGNORE INTO landlords (name, email, phone, property_address) VALUES (?,?,?,?)', landlords)
cursor.executemany('INSERT OR IGNORE INTO cases (tenant_id, landlord_id, case_number, filing_date, case_type, status, risk_score) VALUES (?,?,?,?,?,?,?)', cases)
cursor.executemany('INSERT OR IGNORE INTO court_documents (case_id, document_type, file_name, raw_text, nlp_summary, sentiment_score) VALUES (?,?,?,?,?,?)', documents)

conn.commit()
conn.close()

print("Sample data inserted successfully")
print("- 5 tenants added")
print("- 3 landlords added")
print("- 5 cases added")
print("- 4 court documents added")