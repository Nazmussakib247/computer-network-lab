import socket
import sys
import threading


def receive_loop(sock):
    f = sock.makefile("r", encoding="utf-8")
    try:
        for line in f:
            print(line.rstrip())
    except OSError:
        pass
    print("Disconnected from server")


def main(host="127.0.0.1", port=7000):
    name = input("Your name: ").strip() or "guest"
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    sock.sendall((name + "\n").encode())

    t = threading.Thread(target=receive_loop, args=(sock,), daemon=True)
    t.start()

    print("Type messages and press Enter. /quit to leave.")
    try:
        while True:
            msg = input()
            sock.sendall((msg + "\n").encode())
            if msg == "/quit":
                break
    except (KeyboardInterrupt, EOFError):
        sock.sendall(b"/quit\n")
    finally:
        sock.close()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 7000
    main(port=port)
