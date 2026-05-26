import unittest
from app.router import Router
from app.controllers.product_controller import ProductController
from app.controllers.auth_controller import AuthController

class TestRouterMapping(unittest.TestCase):
    def test_routes_exist(self):
        # Перевіримо, чи існують у нашому кастомному роутері базові шляхи
        path_patterns = [r_pattern for _, r_pattern, _, _ in Router.routes]
        
        self.assertIn(r"^/$", path_patterns)
        self.assertIn(r"^/login$", path_patterns)
        self.assertIn(r"^/admin$", path_patterns)

if __name__ == '__main__':
    unittest.main()