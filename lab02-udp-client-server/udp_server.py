import random
import socket
import sys


def create_server(host="127.0.0.1", port=6000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((host, port))
    return sock


def serve(sock, loss_rate=0.0, max_packets=None):
    # loss_rate is used to simulate packet loss, e.g. 0.3 drops about 30%
    count = 0
    while max_packets is None or count < max_packets:
        data, addr = sock.recvfrom(1024)
        count += 1
        if random.random() < loss_rate:
            print("Dropped packet from", addr)
            continue
        sock.sendto(data.upper(), addr)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    loss = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    server = create_server(port=port)
    print("UDP server on port", port, "with loss rate", loss)
    try:
        serve(server, loss_rate=loss)
    except KeyboardInterrupt:
        print("\nServer stopped")
    finally:
        server.close()
