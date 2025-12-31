import os
import psycopg2
from flask import Flask, jsonify
import time

app = Flask(__name__)

# ------------------------------------------------
# Function to create a database connection
# ------------------------------------------------
def get_db_connection():
    """
    Creates and returns a PostgreSQL database connection
    using environment variables provided by docker-compose.
    """
    conn = psycopg2.connect(
        host=os.environ['DB_HOST'],       # Database service name from docker-compose
        database=os.environ['DB_NAME'],   # Database name
        user=os.environ['DB_USER'],       # Database username
        password=os.environ['DB_PASS']    # Database password
    )
    return conn

# ------------------------------------------------
# Initialize database: create table and insert sample data
# This runs only once when the container starts
# ------------------------------------------------
def init_db():
    conn = get_db_connection()
    cur = conn.cursor()

    # Create table if it does not exist
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            price INTEGER
        );
    """)

    # Check if table already has data
    cur.execute('SELECT COUNT(*) FROM products;')

    # Insert default records only if table is empty
    if cur.fetchone()[0] == 0:
        cur.execute('INSERT INTO products (name, price) VALUES (%s, %s)', ('Gaming Laptop', 2500))
        cur.execute('INSERT INTO products (name, price) VALUES (%s, %s)', ('iPhone 15', 1200))
        cur.execute('INSERT INTO products (name, price) VALUES (%s, %s)', ('Docker T-Shirt', 25))
        conn.commit()

    cur.close()
    conn.close()

# ------------------------------------------------
# Give the database time to start before initializing
# ------------------------------------------------
time.sleep(5)

try:
    init_db()
except Exception as e:
    print("Database is not ready yet:", e)

# ------------------------------------------------
# API Endpoint: Get all products
# ------------------------------------------------
@app.route('/products')
def get_products():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('SELECT * FROM products;')
    products = cur.fetchall()

    cur.close()
    conn.close()

    # Convert database records into JSON format
    products_list = []
    for p in products:
        products_list.append({
            "id": p[0],
            "name": p[1],
            "price": p[2]
        })

    return jsonify(products_list)

# ------------------------------------------------
# Start the Flask web server
# ------------------------------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
