from app.models import get_db_connection

class UserDAO:
    @staticmethod
    def get_by_username(username):
        with get_db_connection() as conn:
            # Чистий SQL CRUD запит (Вимога 4)
            row = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
            return dict(row) if row else None

    @staticmethod
    def get_all_clients():
        with get_db_connection() as conn:
            rows = conn.execute("SELECT * FROM users WHERE role = 'client'").fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def update_block_status(user_id, is_blocked):
        with get_db_connection() as conn:
            conn.execute("UPDATE users SET is_blocked = ? WHERE id = ?", (int(is_blocked), user_id))
            conn.commit()