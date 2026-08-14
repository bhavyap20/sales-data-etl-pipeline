import pandas as pd
import mysql.connector

# Load processed data
df = pd.read_csv("data/processed/cleaned_sales.csv")

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhavya@20",
    database="sales_db"
)

print("Connected to MySQL successfully!")
# Create cursor
cursor = connection.cursor()

# Create sales table
create_table_query = """
CREATE TABLE IF NOT EXISTS sales (
    row_id INT,
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(150),
    segment VARCHAR(50),
    country VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code INT,
    region VARCHAR(50),
    product_id VARCHAR(50),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name VARCHAR(255),
    sales DECIMAL(12,4),
    quantity INT,
    discount DECIMAL(5,2),
    profit DECIMAL(12,4),
    shipping_days INT,
    sales_per_unit DECIMAL(12,4),
    order_year INT,
    order_month INT,
    order_month_name VARCHAR(20)
)
"""

cursor.execute(create_table_query)

print("Sales table created successfully!")
# Insert data into sales table
insert_query = """
INSERT INTO sales (
    row_id, order_id, order_date, ship_date, ship_mode,
    customer_id, customer_name, segment, country, city,
    state, postal_code, region, product_id, category,
    sub_category, product_name, sales, quantity, discount,
    profit, shipping_days, sales_per_unit, order_year,
    order_month, order_month_name
)
VALUES (
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s
)
"""

# Convert DataFrame rows into tuples
data = [tuple(row) for row in df.itertuples(index=False, name=None)]

# Insert all records
cursor.executemany(insert_query, data)

# Save changes
connection.commit()

print(f"{cursor.rowcount} records inserted successfully!")

# Close connection
cursor.close()
connection.close()

print("MySQL connection closed.")
print("LOAD stage completed successfully!")