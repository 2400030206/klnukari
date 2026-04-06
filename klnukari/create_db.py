import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

# Connect to PostgreSQL server
conn = psycopg2.connect(
    user='postgres',
    password='Sathwik@739',
    host='localhost',
    port='5432'
)
conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)

# Create database
cursor = conn.cursor()
try:
    cursor.execute('CREATE DATABASE klnukari;')
    print("Database 'klnukari' created successfully!")
except psycopg2.errors.DuplicateDatabase:
    print("Database 'klnukari' already exists.")
except Exception as e:
    print(f"Error: {e}")
finally:
    cursor.close()
    conn.close()
