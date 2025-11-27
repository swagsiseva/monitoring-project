from http.server import BaseHTTPRequestHandler, HTTPServer


class SimpleHandler(BaseHTTPRequestHandler):
        #обработчик HTTP запросов.


    def do_GET(self):
        # отправляем клиенту HTTP код 200
        self.send_response(200)

        # называем тип возвращаемого содержимого
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        # возвращаем строку "Hello World!"
        self.wfile.write(b"Hello World!")


def run():
    """
    запуск HTTP сервера на порту 8080.
    сервер работает бесконечно (serve_forever)
    """
    server = HTTPServer(("0.0.0.0", 8080), SimpleHandler)
    print("Server running on port 8080 ")
    server.serve_forever()


if __name__ == "__main__":
    run()
