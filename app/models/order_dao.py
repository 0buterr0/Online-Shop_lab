from app.models import get_db_connection

class OrderDAO:
    @staticmethod
    def create_order(user_id, total_price):
        with get_db_connection() as conn:
            cursor = conn.execute("INSERT INTO orders (user_id, total_price) VALUES (?, ?)", (user_id, total_price))
            conn.commit()
            return cursor.lastrowid

    @staticmethod
    def get_by_user(user_id):
        with get_db_connection() as conn:
            rows = conn.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,)).fetchall()
            return [dict(r) for r in rows]