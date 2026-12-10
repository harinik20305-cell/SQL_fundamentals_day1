import sqlite3
import pandas as pd

# Create in-memory sales database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Create sales table
cursor.execute('''
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
''')

# Insert sample sales data
cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?,?)", [
(1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
(2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
(3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
(4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
(5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
(6, 'Headphones', 'South', 8000, '2026-03-15', 4, 0.00),
(7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
(8, 'Laptop', 'East', 85000, '2026-01-20', 3, 0.10),
(9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
(10, 'Headphones', 'East', 8000, '2026-02-28', 8, 0.05),
(11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
(12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
])

conn.commit()

# WRITE 10 SELECT QUERIES

# 1. Display all sales
result = pd.read_sql("SELECT * FROM sales", conn)
print(result)

# 2. Find North region sales
result = pd.read_sql("SELECT * FROM sales WHERE region = 'North'", conn)
print(result)

# 3. Find sales above 50000
result = pd.read_sql("SELECT * FROM sales WHERE amount > 50000", conn)
print(result)

# 4. Use AND operator
result = pd.read_sql("SELECT * FROM sales WHERE region = 'South' AND amount > 30000", conn)
print(result)

# 5. Use OR operator
result = pd.read_sql("SELECT * FROM sales WHERE region = 'North' OR region = 'East'", conn)
print(result)

# 6. Use NOT operator
result = pd.read_sql("SELECT * FROM sales WHERE region NOT IN ('North', 'South')", conn)
print(result)

# 7. Use LIKE operator
result = pd.read_sql("SELECT * FROM sales WHERE product LIKE '%Phone%'", conn)
print(result)

# 8. Use IN operator
result = pd.read_sql("SELECT * FROM sales WHERE product IN ('Laptop', 'Tablet')", conn)
print(result)

# 9. Use BETWEEN operator
result = pd.read_sql("SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000", conn)
print(result)

# 10. Use IS NULL operator
result = pd.read_sql("SELECT * FROM sales WHERE discount IS NULL", conn)
print(result)

# EXPORT ONE RESULT TO CSV
north_sales = pd.read_sql("SELECT * FROM sales WHERE region = 'North'", conn)

north_sales.to_csv('north_sales.csv', index=False)

print("Exported to north_sales.csv")
