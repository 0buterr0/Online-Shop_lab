import logging
from http.server import HTTPServer, BaseHTTPRequestHandler
from app.router import Router

# Налаштування логування (Вимога 4)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - [%(levelname)s] - %(message)s')

class LabHTTPServer(BaseHTTPRequestHandler):
    def do_GET(self):
        Router.handle_request(self, "GET")

    def do_POST(self):
        Router.handle_request(self, "POST")

if __name__ == "__main__":
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, LabHTTPServer)
    logging.info("Сервер інтернет-магазину запущено на http://localhost:8000")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        logging.info("Сервер зупинено.")