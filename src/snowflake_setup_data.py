import csv
import os
import snowflake.connector
from dotenv import load_dotenv

load_dotenv()


# create a connection to Snowflake
conn = snowflake.connector.connect(
    user=os.getenv("USERNAME"),
    password=os.getenv("PASSWORD"),
    account=os.getenv("ACCOUNT"),
    warehouse=os.getenv("WAREHOUSE"),
    database=os.getenv("DATABASE"),
    schema=os.getenv("SCHEMA"),
)

# create a cursor object
# A cursor is a database object that allows you to retrieve and manipulate data from a result set one row at a time.
# It acts as a pointer to the current row in the result set, allowing you to fetch, update, or delete data as needed.
# cursor is a temporary work area created in the database to hold the results of a query

cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS orders (
        order_id INT,
        customer_name STRING,
        amount FLOAT,
        country STRING
        ) """
)
cursor.execute(
    """
    INSERT INTO orders (order_id, customer_name, amount, country)
    VALUES
        (1, 'Alice', 250, 'USA'),
        (2, 'Bob', NULL, 'Canada'),
        (3, 'Charlie', 300, 'UK'),
        (4, 'David', 150, 'USA'),
        (5, 'Eva', NULL, 'Canada'),
        (6, 'Frank', 200, 'UK'),
        (7, 'Grace', 100, 'USA'),
        (8, 'Hannah', NULL, 'Canada'),
        (9, 'Ian', 350, 'UK'),
        (10, 'Jack', 400, 'USA')
    """
)
print("Tables created and data inserted successfully.")
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS CUSTOMER (
    CUSTOMER_ID NUMBER(38,0),
	FIRST_NAME VARCHAR(100),
	LAST_NAME VARCHAR(100),
	EMAIL VARCHAR(255),
	PHONE VARCHAR(20),
	ADDRESS VARCHAR(255),
	CITY VARCHAR(100),
	STATE VARCHAR(50),
	ZIP_CODE VARCHAR(10)
    )
    """
)

cursor.execute(
    """
    INSERT INTO CUSTOMER (CUSTOMER_ID, FIRST_NAME, LAST_NAME, EMAIL, PHONE, ADDRESS, CITY, STATE, ZIP_CODE)
    VALUES
        (1, 'John', 'Doe', 'john.doe@example.com', '123-456-7890', '123 Main St', 'New York', 'NY', '10001'),
        (2, 'Jane', 'Smith', 'jane.smith@example.com', '098-765-4321', '456 Oak Ave', 'Los Angeles', 'CA', '90210'),
        (3, 'Bob', 'Johnson', 'bob.johnson@example.com', '555-555-5555', '789 Pine Rd', 'Chicago', 'IL', '60601')
    """
)
print("Tables created and data inserted successfully.")

# print the results of a query with column names
cursor.execute("SELECT * FROM orders")
columns = [desc[0] for desc in cursor.description]
print(columns)
for row in cursor.fetchall():
    print(row)

cursor.execute("SELECT * FROM CUSTOMER")
columns = [desc[0] for desc in cursor.description]
print(columns)
for row in cursor.fetchall():
    print(row)

# save the results of a query to a CSV file
# save the csv file in data/raw folder
# and save table name as the csv file name
# with data rows in the csv file
output_file = "data/raw/orders.csv"
with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    for row in cursor.fetchall():
        writer.writerow(row)


cursor.close()
conn.close()
