import hashlib
import os
import socket
import struct
import sys

BUFFER = 4096


def recv_exact(conn, n):
    data = b""
    while len(data) < n:
        chunk = conn.recv(n - len(data))
        if not chunk:
            raise ConnectionError("connection closed before all data arrived")
        data += chunk
    return data


def receive_file(conn, save_dir):
    name_len = struct.unpack("!H", recv_exact(conn, 2))[0]
    name = recv_exact(conn, name_len).decode()
    size = struct.unpack("!Q", recv_exact(conn, 8))[0]

    # only keep the file name so a client cannot write outside save_dir
    name = os.path.basename(name) or "unnamed"
    path = os.path.join(save_dir, name)

    sha = hashlib.sha256()
    remaining = size
    with open(path, "wb") as f:
        while remaining > 0:
            chunk = conn.recv(min(BUFFER, remaining))
            if not chunk:
                raise ConnectionError("connection closed during transfer")
            f.write(chunk)
            sha.update(chunk)
            remaining -= len(chunk)

    digest = sha.hexdigest()
    conn.sendall("OK {}".format(digest).encode())
    return path, size, digest


def create_server(host="127.0.0.1", port=8000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.listen(5)
    return sock


def serve(sock, save_dir="received_files", once=False):
    os.makedirs(save_dir, exist_ok=True)
    while True:
        conn, addr = sock.accept()
        with conn:
            try:
                path, size, digest = receive_file(conn, save_dir)
                print("Saved {} ({} bytes) from {}".format(path, size, addr))
            except ConnectionError as e:
                print("Transfer failed:", e)
        if once:
            break


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = create_server(port=port)
    print("File server listening on port", port)
    try:
        serve(server)
    except KeyboardInterrupt:
        print("\nServer stopped")
    finally:
        server.close()
