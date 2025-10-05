import sqlite3

DATABASE_NAME = "knapsack_problems.db"

def connect():
    return sqlite3.connect(DATABASE_NAME)

def init_db():
    conn = connect()
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS problems (
        id INTEGER PRIMARY KEY,
        capacity INTEGER
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY,
        problem_id INTEGER,
        value INTEGER,
        weight INTEGER,
        FOREIGN KEY (problem_id) REFERENCES problems(id)
    )
    """)
    
    conn.commit()
    conn.close()

def add_problem(capacity, items):
    conn = connect()
    cursor = conn.cursor()
    
    cursor.execute("INSERT INTO problems (capacity) VALUES (?)", (capacity,))
    problem_id = cursor.lastrowid
    
    item_data = [(problem_id, item['value'], item['weight']) for item in items]
    cursor.executemany("INSERT INTO items (problem_id, value, weight) VALUES (?, ?, ?)", item_data)
    
    conn.commit()
    conn.close()
    return problem_id

def get_problem(problem_id):
    conn = connect()
    cursor = conn.cursor()
    
    cursor.execute("SELECT capacity FROM problems WHERE id = ?", (problem_id,))
    capacity = cursor.fetchone()[0]
    
    cursor.execute("SELECT value, weight FROM items WHERE problem_id = ?", (problem_id,))
    items_data = cursor.fetchall()
    
    conn.close()
    
    items = [{'value': v, 'weight': w} for v, w in items_data]
    return {'capacity': capacity, 'items': items}

def get_all_problem_ids():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM problems")
    ids = [row[0] for row in cursor.fetchall()]
    conn.close()
    return ids