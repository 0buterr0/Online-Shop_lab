import logging
from app.controllers import BaseController
# Імпортуємо з великої літери, як у структурі твого провідника:
from app.models.Product_dao import ProductDAO

class ProductController(BaseController):
    def catalog(self):
        # Якщо користувач не пройшов аутентифікацію - перенаправляємо на login
        if not self.session:
            self.redirect("/login")
            return
            
        products = ProductDAO.get_all()
        self.render("catalog.html", {"products": products})

    def add_product(self):
        if not self.session or self.session['user']['role'] != 'admin':
            self.redirect("/login")
            return

        data = self.get_post_data()
        name = data.get('name', [''])[0]
        price = float(data.get('price', ['0'])[0])
        stock = int(data.get('stock', ['0'])[0])

        if name and price > 0:
            ProductDAO.add(name, price, stock)
            logging.info(f"Адмін додав новий товар: {name}")

        self.redirect("/")