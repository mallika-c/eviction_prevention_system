
import sqlite3
import os

# Connect to database
db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'eviction_prevention.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print ("=" * 50)
print ("EVICTION PREVENTION SYSTEM - DATA INSIGHTS")
print ("=" * 50)

# Query 1: Highest risk tenants
print("\n1. TOP 10 HIGHEST RISK TENANTS")
print("-" * 50)

cursor.execute('''
    SELECT t.first_name, t.last_name, t.city, c.risk_score, c.case_type
    FROM tenants t
    JOIN cases c ON t.tenant_id = c.tenant_id
    WHERE c.status = 'open'
    ORDER BY c.risk_score DESC
    LIMIT 10
''')

results = cursor.fetchall()
for row in results:
    print(f"Name: {row[0]} {row[1]} | City: {row[2]} | Risk: {row[3]} | Case: {row[4]}")

# Query 2: Most common case type

print("\n2. CASE TYPE BREAKDOWN")
print("=" * 50)

cursor.execute('''
    SELECT case_type, COUNT(*) as total_cases,
    ROUND(COUNT(*) * 100/(SELECT COUNT(*) FROM cases), 2) as percentage
    FROM cases
    GROUP BY case_type
    ORDER BY total_cases DESC
''')

results = cursor.fetchall()
for row in results:
    print(f"Case Type:{row[0]} | Total: {row[1]} | Percentage: {row[2]}%")

# Query 3: NUMBER OF CASES FILED BY LANDLORDS

print("\n3. TOP 10 LANDLORDS WITH MOST FILINGS")
print("=" * 50)

cursor.execute('''
SELECT l.name, COUNT(*) as total_cases 
FROM landlords l
JOIN cases c ON l.landlord_id = c.landlord_id
GROUP BY l.name
ORDER BY total_cases DESC
LIMIT 10
''')

results = cursor.fetchall()
for row in results:
    print(f"Name: {row[0]} | Number of cases: {row[1]}")