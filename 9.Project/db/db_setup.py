# Creat table
from db.db_config import get_connection


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin(
            id SERIAL PRIMARY KEY,
            username VARCHAR(50) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL               
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            brand VARCHAR(50) NOT NULL,
            price DECIMAL(12, 2) NOT NULL,
            stock INT NOT NULL         
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers(
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            phone VARCHAR(20),
            email VARCHAR(100) UNIQUE,
            address VARCHAR(255)            
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices(
            id SERIAL PRIMARY KEY,
            customer_id INT REFERENCES customers(id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            total_amount DECIMAL(12, 2) NOT NULL          
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoice_details(
            id SERIAL PRIMARY KEY,
            invoice_id INT REFERENCES invoices(id),
            product_id INT REFERENCES products(id),
            quantity INT NOT NULL,
            unit_price DECIMAL(12, 2) NOT NULL           
        );
    """)

    connection.commit()
    cursor.close()
    connection.close()