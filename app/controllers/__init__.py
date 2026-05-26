from http.cookies import SimpleCookie
from jinja2 import Environment, FileSystemLoader
import urllib.parse

# Глобальне сховище сесій у пам'яті
SESSIONS = {}

# Налаштування шаблонізатора Jinja2 (Вимога 5)
jinja_env = Environment(loader=FileSystemLoader('app/templates'))

class BaseController:
    def __init__(self, handler):
        self.handler = handler
        self.cookies = self.parse_cookies()
        self.session = self.get_session()

    def parse_cookies(self):
        cookie_header = self.handler.headers.get('Cookie', '')
        cookie = SimpleCookie()
        cookie.load(cookie_header)
        return {k: v.value for k, v in cookie.items()}

    def get_session(self):
        session_id = self.cookies.get('session_id')
        return SESSIONS.get(session_id) if session_id else None

    def get_post_data(self):
        # Парсинг даних з HTTP Forms (Вимога 5 з Сучасних практик)
        content_length = int(self.handler.headers.get('Content-Length', 0))
        post_data = self.handler.rfile.read(content_length).decode('utf-8')
        return urllib.parse.parse_qs(post_data)

    def render(self, template_name, context=None):
        if context is None:
            context = {}
        # Додаємо поточного користувача у контекст шаблону
        context['current_user'] = self.session.get('user') if self.session else None
        
        template = jinja_env.get_template(template_name)
        content = template.render(context)
        
        self.handler.send_response(200)
        self.handler.send_header("Content-type", "text/html; charset=utf-8")
        self.handler.end_headers()
        self.handler.wfile.write(content.encode('utf-8'))

    def redirect(self, location, headers_callback=None):
        self.handler.send_response(302)
        self.handler.send_header('Location', location)
        if headers_callback:
            headers_callback()
        self.handler.end_headers()