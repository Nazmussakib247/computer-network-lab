import socket
import sys
import time


def ping(host="127.0.0.1", port=6000, count=10, timeout=1.0):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(timeout)
    rtts = []
    lost = 0

    for seq in range(1, count + 1):
        message = "ping {} {}".format(seq, time.time())
        start = time.perf_counter()
        sock.sendto(message.encode(), (host, port))
        try:
            data, _ = sock.recvfrom(1024)
            rtt = (time.perf_counter() - start) * 1000
            rtts.append(rtt)
            print("Reply from {}: seq={} time={:.3f} ms".format(host, seq, rtt))
        except socket.timeout:
            lost += 1
            print("Request timed out: seq={}".format(seq))

    sock.close()
    return summary(count, lost, rtts)


def summary(sent, lost, rtts):
    result = {
        "sent": sent,
        "received": sent - lost,
        "loss_percent": lost * 100.0 / sent if sent else 0.0,
    }
    if rtts:
        result["min"] = min(rtts)
        result["max"] = max(rtts)
        result["avg"] = sum(rtts) / len(rtts)
    return result


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    stats = ping(port=port)
    print("\nPackets: sent={}, received={}, loss={:.0f}%".format(
        stats["sent"], stats["received"], stats["loss_percent"]))
    if "avg" in stats:
        print("RTT min/avg/max = {:.3f}/{:.3f}/{:.3f} ms".format(
            stats["min"], stats["avg"], stats["max"]))
