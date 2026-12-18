import os
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = os.getenv("APP_VERSION", "v1")

def reponse(path):
    if path == "/health":
        return 200, "OK"
    if path == "/":
        return 200, f"Bonjour DevOps - version {VERSION}"
    return 404, "Introuvable"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code, texte = reponse(self.path)
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(texte.encode())

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
