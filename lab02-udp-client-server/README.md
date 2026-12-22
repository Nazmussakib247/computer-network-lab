# Lab 02: UDP Client-Server (UDP Ping)

## Aim
Build a simple ping program over UDP. The client sends 10 numbered messages,
waits at most one second for each reply, and prints the round trip time (RTT)
and the packet loss.

## How it works
- UDP has no connection, so there is no `listen()`, `accept()` or `connect()`.
  The server uses `recvfrom()` and replies with `sendto()` to the same address.
- UDP does not retransmit, so a lost packet is simply never answered. The
  client uses `settimeout()` to detect this.
- The server can drop packets on purpose (second argument) to see loss.

## How to run
```
python udp_server.py 6000 0.3
python udp_client.py 6000
```
The `0.3` makes the server drop about 30% of the packets.

## What I learned
- How TCP and UDP sockets differ in code.
- How to measure RTT and calculate packet loss percentage.
