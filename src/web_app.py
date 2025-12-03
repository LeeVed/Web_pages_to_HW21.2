import os
from http.server import BaseHTTPRequestHandler
from http.server import HTTPServer
from typing import Any

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):
    """
    Специальный класс для обработки входящих запросов
    """

    def do_GET(self) -> None:
        """Метод для обработки входящих GET-запросов"""
        try:
            # абсолютный путь к корню проекта
            current_dir = os.path.dirname(os.path.abspath(__file__))  # папка src
            project_root = os.path.dirname(current_dir)  # поднимаемся на уровень выше
            html_file_path = os.path.join(project_root, "templates", "contacts.html")

            # Читаем HTML-контент
            html_content = self.read_html(html_file_path)

            # Отправляем ответ
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(bytes(html_content, "utf-8"))

        except FileNotFoundError:
            self.send_error(404, f"File not found: {html_file_path}")
        except Exception as e:
            self.send_error(500, f"Internal server error: {str(e)}")

    def read_html(self, file_path: Any) -> str:
        """Чтение содержимого из HTML-файла"""
        with open(file_path, "r", encoding="utf-8") as file_html:
            return file_html.read()


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Server started http://{hostName}:{serverPort}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")
