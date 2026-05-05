
import sqlite3
import os

# Connect to database

db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'eviction_prevention.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create tenants table
cursor.execute('''
               CREATE TABLE IF NOT EXISTS tenants (
               tenant_id INTEGER PRIMARY KEY AUTOINCREMENT,
               first_name TEXT NOT NULL,
               last_name TEXT NOT NULL,
               email TEXT,
               phone TEXT,
               address TEXT,
               city TEXT,
               state TEXT,
               zip_code TEXT,
               created_at TIMESTAP DEFAULT CURRENT_TIMESTAMP
               )
               ''')

# Create landlords table

cursor.execute('''
               CREATE TABLE IF NOT EXISTS landlords (
               landlord_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               email TEXT,
               phone TEXT,
               property_address TEXT,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               )
               ''')

# Create cases table

cursor.execute('''
               CREATE TABLE IF NOT EXISTS cases(
               case_id INTEGER PRIMARY KEY AUTOINCREMENT,
               tenant_id INTEGER,
               landlord_id INTEGER,
               case_number TEXT UNIQUE,
               filing_date DATE,
               case_type TEXT,
               status TEXT DEFAULT 'open',
               risk_score REAL,
               notes TEXT,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
               FOREIGN KEY (tenant_id) REFERENCES tenants (tenant_id),
               FOREIGN KEY (landlord_id) REFERENCES landlords (landlord_id)
               )
               ''')

# Create court_documents table

cursor.execute('''
               CREATE TABLE IF NOT EXISTS court_documents (
               document_id INTEGER PRIMARY KEY AUTOINCREMENT,
               case_id INTEGER,
               document_type TEXT,
               file_name TEXT,
               raw_text TEXT,
               nlp_summary TEXT,
               sentiment_score REAL,
               uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
               FOREIGN KEY (case_id) REFERENCES cases (case_id)
               )
               ''')

#Save and close
conn.commit()
conn.close()

print("Database and tables created successfully")