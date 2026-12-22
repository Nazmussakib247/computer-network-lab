import mimetypes
import os
import socket
import sys
import threading
from urllib.parse import unquote


def build_response(status, body, content_type="text/html; charset=utf-8"):
    reasons = {200: "OK", 400: "Bad Request", 404: "Not Found", 405: "Method Not Allowed"}
    header = "HTTP/1.0 {} {}\r\n".format(status, reasons.get(status, ""))
    header += "Content-Type: {}\r\n".format(content_type)
    header += "Content-Length: {}\r\n".format(len(body))
    header += "Connection: close\r\n\r\n"
    return header.encode() + body


def error_page(status, text):
    body = "<html><body><h1>{} {}</h1></body></html>".format(status, text).encode()
    return build_response(status, body)


def resolve_path(root, url_path):
    url_path = unquote(url_path.split("?")[0])
    if url_path.endswith("/"):
        url_path += "index.html"
    root = os.path.abspath(root)
    full = os.path.abspath(os.path.join(root, url_path.lstrip("/")))
    # do not allow paths like /../../etc/passwd
    if full != root and not full.startswith(root + os.sep):
        return None
    return full


def handle_request(conn, root):
    with conn:
        request = conn.recv(4096).decode(errors="replace")
        if not request:
            return
        first_line = request.split("\r\n")[0]
        parts = first_line.split()
        if len(parts) != 3:
            conn.sendall(error_page(400, "Bad Request"))
            return

        method, path, _ = parts
        print(method, path)
        if method != "GET":
            conn.sendall(error_page(405, "Method Not Allowed"))
            return

        file_path = resolve_path(root, path)
        if file_path is None or not os.path.isfile(file_path):
            conn.sendall(error_page(404, "Not Found"))
            return

        with open(file_path, "rb") as f:
            body = f.read()
        ctype = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
        conn.sendall(build_response(200, body, ctype))


def create_server(host="127.0.0.1", port=8080):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.listen(10)
    return sock


def serve(sock, root, max_requests=None):
    handled = 0
    while max_requests is None or handled < max_requests:
        conn, _ = sock.accept()
        t = threading.Thread(target=handle_request, args=(conn, root), daemon=True)
        t.start()
        handled += 1


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    root = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "www")
    server = create_server(port=port)
    print("Serving {} at http://127.0.0.1:{}/".format(root, port))
    try:
        serve(server, root)
    except KeyboardInterrupt:
        print("\nServer stopped")
    finally:
        server.close()
