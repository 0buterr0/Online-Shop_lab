import re
from app.controllers.auth_controller import AuthController
from app.controllers.product_controller import ProductController
from app.controllers.order_controller import OrderController

class Router:
    # Карта маршрутів: (Метод, Патерн_URL) -> (Контролер, Метод_контролера)
    routes = [
        ("GET",  r"^/$",                     ProductController, "catalog"),
        ("GET",  r"^/login$",                AuthController,    "login_page"),
        ("POST", r"^/login$",                AuthController,    "login"),
        ("GET",  r"^/logout$",               AuthController,    "logout"),
        ("POST", r"^/product/add$",          ProductController, "add_product"),
        ("POST", r"^/admin/block$",          AuthController,    "block_user"),
        ("POST", r"^/order/create$",         OrderController,   "create_order"),
        ("GET",  r"^/admin$",                AuthController,    "admin_page")
    ]

    @classmethod
    def handle_request(cls, handler, method):
        path = handler.path.split('?')[0] # Відсікаємо GET-параметри для роутингу
        
        for r_method, r_pattern, controller_cls, action in cls.routes:
            if r_method == method and re.match(r_pattern, path):
                # Створюємо екземпляр контролера і викликаємо потрібний екшн
                controller = controller_cls(handler)
                getattr(controller, action)()
                return
        
        # Якщо маршрут не знайдено — HTTP 404 (як на схемі в методичці)
        handler.send_response(404)
        handler.send_header("Content-type", "text/html; charset=utf-8")
        handler.end_headers()
        handler.wfile.write("<h1>Помилка 404: Сторінку не знайдено</h1>".encode("utf-8"))