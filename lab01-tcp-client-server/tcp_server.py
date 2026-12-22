import socket
import sys


def create_server(host="127.0.0.1", port=5000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.listen(5)
    return sock


def handle_client(conn, addr):
    print("Connected by", addr)
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            text = data.decode()
            print("Received:", text)
            conn.sendall(text.upper().encode())
    print("Connection closed", addr)


def serve(sock, once=False):
    while True:
        conn, addr = sock.accept()
        handle_client(conn, addr)
        if once:
            break


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    server = create_server(port=port)
    print("TCP server listening on port", port)
    try:
        serve(server)
    except KeyboardInterrupt:
        print("\nServer stopped")
    finally:
        server.close()
