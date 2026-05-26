import sqlite3

DB_NAME = "shop.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Дозволяє звертатися до колонок за назвами
    return conn

# Ініціалізація таблиць чистим SQL (Вимога 4)
with get_db_connection() as conn:
    conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL DEFAULT 'client',
        is_blocked INTEGER NOT NULL DEFAULT 0
    );
    """)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL DEFAULT 0
    );
    """)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        total_price REAL NOT NULL,
        status TEXT NOT NULL DEFAULT 'paid',
        FOREIGN KEY(user_id) REFERENCES users(id)
    );
    """)
    
    # Створюємо демо-користувачів, якщо таблиця порожня
    # Паролі для простоти залишаємо текстовими (або можна захешувати за бажанням)
    try:
        conn.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
        conn.execute("INSERT INTO users (username, password, role) VALUES ('user', 'user123', 'client')")
        conn.execute("INSERT INTO users (username, password, role) VALUES ('bad_user', 'user123', 'client')")
        conn.execute("INSERT INTO products (name, price, stock) VALUES ('Ноутбук', 25000.0, 5)")
        conn.execute("INSERT INTO products (name, price, stock) VALUES ('Смартфон', 12000.0, 10)")
        conn.commit()
    except sqlite3.IntegrityError:
        pass # Дані вже створені