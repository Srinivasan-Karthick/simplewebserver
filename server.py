from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path


# Define a custom request handler
class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":

            # Send successful response
            self.send_response(200)

            # Set content type
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()

            # Read index.html and send it to the browser
            html = Path("index.html").read_text(encoding="utf-8")
            self.wfile.write(html.encode("utf-8"))

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"404 Not Found")


# Start the server
server_address = ('127.0.0.1', 8000)
httpd = HTTPServer(server_address, MyHandler)
print("My webserver is running...")
httpd.serve_forever()