from app.models import get_db_connection

class ProductDAO:
    @staticmethod
    def get_all():
        with get_db_connection() as conn:
            rows = conn.execute("SELECT * FROM products").fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def add(name, price, stock):
        with get_db_connection() as conn:
            conn.execute("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", (name, price, stock))
            conn.commit()
            
    @staticmethod
    def get_by_id(product_id):
        with get_db_connection() as conn:
            row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
            return dict(row) if row else None