import hashlib
import os
import socket
import struct
import sys

BUFFER = 4096


def send_file(path, host="127.0.0.1", port=8000):
    name = os.path.basename(path).encode()
    size = os.path.getsize(path)
    sha = hashlib.sha256()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(struct.pack("!H", len(name)) + name + struct.pack("!Q", size))
        with open(path, "rb") as f:
            while True:
                chunk = f.read(BUFFER)
                if not chunk:
                    break
                sock.sendall(chunk)
                sha.update(chunk)
        reply = sock.recv(1024).decode()

    local_hash = sha.hexdigest()
    ok = reply == "OK " + local_hash
    return ok, reply


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python file_client.py <file> [port]")
        sys.exit(1)
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
    ok, reply = send_file(sys.argv[1], port=port)
    if ok:
        print("File sent, SHA-256 matched on server")
    else:
        print("Problem with transfer, server said:", reply)
