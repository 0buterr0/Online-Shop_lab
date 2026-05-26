import uuid
import logging
from app.controllers import BaseController, SESSIONS
from app.models.user_dao import UserDAO
from http.cookies import SimpleCookie

class AuthController(BaseController):
    def login_page(self):
        self.render("login.html")

    def login(self):
        data = self.get_post_data()
        username = data.get('username', [''])[0]
        password = data.get('password', [''])[0]

        user = UserDAO.get_by_username(username)
        
        if user and user['password'] == password:
            if user['is_blocked']:
                self.render("login.html", {"error": "Ви занесені до чорного списку (неплатник)!"})
                return
            
            # Генерація сесії (Вимога 6)
            session_id = str(uuid.uuid4())
            SESSIONS[session_id] = {"user": user}
            logging.info(f"Користувач {username} успішно увійшов у систему.")

            def set_cookie_header():
                cookie = SimpleCookie()
                cookie['session_id'] = session_id
                cookie['session_id']['path'] = '/'
                self.handler.send_header('Set-Cookie', cookie.output(header=''))

            self.redirect("/", set_cookie_header)
        else:
            self.render("login.html", {"error": "Неправильний логін або пароль"})

    def logout(self):
        session_id = self.cookies.get('session_id')
        if session_id in SESSIONS:
            del SESSIONS[session_id]
        
        def expire_cookie():
            cookie = SimpleCookie()
            cookie['session_id'] = ''
            cookie['session_id']['path'] = '/'
            cookie['session_id']['expires'] = 'Thu, 01 Jan 1970 00:00:00 GMT'
            self.handler.send_header('Set-Cookie', cookie.output(header=''))

        self.redirect("/login", expire_cookie)

    def admin_page(self):
        # Захист сторінки (Аутентифікація/Авторизація) -> Вимога 6
        if not self.session or self.session['user']['role'] != 'admin':
            self.redirect("/login")
            return
        
        clients = UserDAO.get_all_clients()
        self.render("admin.html", {"clients": clients})

    def block_user(self):
        if not self.session or self.session['user']['role'] != 'admin':
            self.redirect("/login")
            return

        data = self.get_post_data()
        user_id = data.get('user_id', [''])[0]
        action = data.get('action', [''])[0] # 'block' або 'unblock'

        is_blocked = 1 if action == 'block' else 0
        UserDAO.update_block_status(user_id, is_blocked)
        logging.info(f"Адміністратор змінив статус блокування користувача ID {user_id} на {is_blocked}")
        
        # Якщо забанили, видаляємо його активні сесії з пам'яті
        if is_blocked:
            for sid, sdata in list(SESSIONS.items()):
                if sdata['user']['id'] == int(user_id):
                    del SESSIONS[sid]

        self.redirect("/admin")