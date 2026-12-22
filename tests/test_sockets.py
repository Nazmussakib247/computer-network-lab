import hashlib
import os
import socket
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request

from tests import paths  # noqa: F401

import chat_server
import file_client
import file_server
import http_server
import tcp_client
import tcp_server
import udp_client
import udp_server


def start_thread(target, *args, **kwargs):
    t = threading.Thread(target=target, args=args, kwargs=kwargs, daemon=True)
    t.start()
    return t


class TestTCP(unittest.TestCase):
    def test_uppercase_reply(self):
        server = tcp_server.create_server(port=0)
        port = server.getsockname()[1]
        t = start_thread(tcp_server.serve, server, once=True)
        reply = tcp_client.send_message("hello network", port=port)
        t.join(2)
        server.close()
        self.assertEqual(reply, "HELLO NETWORK")


class TestUDP(unittest.TestCase):
    def test_ping_no_loss(self):
        server = udp_server.create_server(port=0)
        port = server.getsockname()[1]
        start_thread(udp_server.serve, server, 0.0, 5)
        stats = udp_client.ping(port=port, count=5, timeout=1.0)
        server.close()
        self.assertEqual(stats["received"], 5)
        self.assertEqual(stats["loss_percent"], 0.0)
        self.assertLessEqual(stats["min"], stats["avg"])

    def test_ping_all_lost(self):
        server = udp_server.create_server(port=0)
        port = server.getsockname()[1]
        start_thread(udp_server.serve, server, 1.0, 3)
        stats = udp_client.ping(port=port, count=3, timeout=0.2)
        server.close()
        self.assertEqual(stats["received"], 0)
        self.assertEqual(stats["loss_percent"], 100.0)

    def test_summary(self):
        s = udp_client.summary(4, 1, [1.0, 2.0, 3.0])
        self.assertEqual(s["loss_percent"], 25.0)
        self.assertEqual(s["avg"], 2.0)


class TestChat(unittest.TestCase):
    def connect(self, port, name):
        s = socket.create_connection(("127.0.0.1", port))
        s.settimeout(2)
        s.sendall((name + "\n").encode())
        return s, s.makefile("r", encoding="utf-8")

    def test_broadcast(self):
        server = chat_server.ChatServer(port=0)
        start_thread(server.serve_forever)
        try:
            a, fa = self.connect(server.port, "alice")
            time.sleep(0.2)
            b, fb = self.connect(server.port, "bob")
            self.assertEqual(fa.readline().strip(), "* bob joined the chat")

            a.sendall(b"hi bob\n")
            self.assertEqual(fb.readline().strip(), "alice: hi bob")

            b.sendall(b"/quit\n")
            self.assertEqual(fa.readline().strip(), "* bob left the chat")
            a.close()
            b.close()
        finally:
            server.stop()


class TestFileTransfer(unittest.TestCase):
    def test_send_file(self):
        data = os.urandom(50000)
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "sample.bin")
            with open(src, "wb") as f:
                f.write(data)
            save_dir = os.path.join(tmp, "received")

            server = file_server.create_server(port=0)
            port = server.getsockname()[1]
            t = start_thread(file_server.serve, server, save_dir, True)
            ok, reply = file_client.send_file(src, port=port)
            t.join(2)
            server.close()

            self.assertTrue(ok, reply)
            with open(os.path.join(save_dir, "sample.bin"), "rb") as f:
                self.assertEqual(hashlib.sha256(f.read()).digest(),
                                 hashlib.sha256(data).digest())


class TestHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = os.path.join(paths.ROOT, "lab07-http-server", "www")
        cls.server = http_server.create_server(port=0)
        cls.port = cls.server.getsockname()[1]
        start_thread(http_server.serve, cls.server, cls.root)

    @classmethod
    def tearDownClass(cls):
        cls.server.close()

    def url(self, path):
        return "http://127.0.0.1:{}{}".format(self.port, path)

    def test_index(self):
        with urllib.request.urlopen(self.url("/"), timeout=2) as r:
            self.assertEqual(r.status, 200)
            self.assertIn("text/html", r.headers["Content-Type"])
            self.assertIn(b"Hello from my socket HTTP server", r.read())

    def test_not_found(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(self.url("/missing.html"), timeout=2)
        self.assertEqual(ctx.exception.code, 404)

    def test_path_traversal_blocked(self):
        self.assertIsNone(http_server.resolve_path(self.root, "/../http_server.py"))
        self.assertIsNone(http_server.resolve_path(self.root, "/%2e%2e/http_server.py"))

    def test_method_not_allowed(self):
        req = urllib.request.Request(self.url("/"), data=b"x", method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req, timeout=2)
        self.assertEqual(ctx.exception.code, 405)


if __name__ == "__main__":
    unittest.main()
