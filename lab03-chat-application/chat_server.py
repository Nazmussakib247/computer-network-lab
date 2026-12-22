import socket
import sys
import threading


class ChatServer:
    def __init__(self, host="127.0.0.1", port=7000):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((host, port))
        self.sock.listen(10)
        self.port = self.sock.getsockname()[1]
        self.clients = {}
        self.lock = threading.Lock()
        self.running = True

    def broadcast(self, message, sender=None):
        data = (message + "\n").encode()
        with self.lock:
            targets = [c for c in self.clients if c is not sender]
        for conn in targets:
            try:
                conn.sendall(data)
            except OSError:
                self.remove(conn)

    def remove(self, conn):
        with self.lock:
            name = self.clients.pop(conn, None)
        try:
            conn.close()
        except OSError:
            pass
        return name

    def handle(self, conn):
        f = conn.makefile("r", encoding="utf-8")
        name = f.readline().strip() or "unknown"
        with self.lock:
            self.clients[conn] = name
        self.broadcast("* {} joined the chat".format(name), sender=conn)

        try:
            for line in f:
                msg = line.strip()
                if not msg:
                    continue
                if msg == "/quit":
                    break
                self.broadcast("{}: {}".format(name, msg), sender=conn)
        except OSError:
            pass

        if self.remove(conn) is not None:
            self.broadcast("* {} left the chat".format(name))

    def serve_forever(self):
        while self.running:
            try:
                conn, addr = self.sock.accept()
            except OSError:
                break
            t = threading.Thread(target=self.handle, args=(conn,), daemon=True)
            t.start()

    def stop(self):
        self.running = False
        self.sock.close()
        with self.lock:
            conns = list(self.clients)
        for c in conns:
            self.remove(c)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 7000
    server = ChatServer(port=port)
    print("Chat server running on port", server.port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down")
        server.stop()
