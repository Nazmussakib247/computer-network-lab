import socket
import sys


def send_message(message, host="127.0.0.1", port=5000):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(message.encode())
        reply = sock.recv(1024)
    return reply.decode()


def interactive(host="127.0.0.1", port=5000):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        print("Connected to server. Type 'quit' to exit.")
        while True:
            msg = input("> ")
            if msg.strip().lower() == "quit":
                break
            if not msg:
                continue
            sock.sendall(msg.encode())
            print("Server:", sock.recv(1024).decode())


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    interactive(port=port)
