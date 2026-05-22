import http.server
import socketserver
import os
import mimetypes

os.chdir(os.path.join(os.path.dirname(__file__), '..', 'build', 'web'))

MIME_OVERRIDES = {
    '.js': 'text/javascript; charset=utf-8',
    '.html': 'text/html; charset=utf-8',
    '.json': 'application/json; charset=utf-8',
    '.css': 'text/css; charset=utf-8',
    '.svg': 'image/svg+xml',
    '.wasm': 'application/wasm',
}

class Handler(http.server.SimpleHTTPRequestHandler):
    def guess_type(self, path):
        base, ext = os.path.splitext(path)
        if ext.lower() in MIME_OVERRIDES:
            return MIME_OVERRIDES[ext.lower()]
        mime, _ = mimetypes.guess_type(path)
        if mime and mime.startswith('text/'):
            return f'{mime}; charset=utf-8'
        return mime or 'application/octet-stream'

    def end_headers(self):
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        self.send_header('Cross-Origin-Embedder-Policy', 'credentialless')
        super().end_headers()

    def log_message(self, format, *args):
        pass  # suppress logs

with socketserver.TCPServer(('0.0.0.0', 8090), Handler) as httpd:
    print('http://localhost:8090')
    httpd.serve_forever()
