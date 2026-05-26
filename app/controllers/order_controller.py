import logging
from app.controllers import BaseController
from app.models.Product_dao import ProductDAO
from app.models.order_dao import OrderDAO

class OrderController(BaseController):
    def create_order(self):
        if not self.session:
            self.redirect("/login")
            return

        user = self.session['user']
        data = self.get_post_data()
        product_id = data.get('product_id', [''])[0]

        product = ProductDAO.get_by_id(product_id)
        if product and product['stock'] > 0:
            # Оформлення замовлення (Клієнт купує та оплачує товар)
            OrderDAO.create_order(user['id'], product['price'])
            logging.info(f"Клієнт {user['username']} успішно оформив та оплатив товар: {product['name']}")
            self.redirect("/?success=1")
        else:
            self.redirect("/?error=out_of_stock")