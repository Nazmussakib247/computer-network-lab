# Lab 01: TCP Client-Server

## Aim
Write a TCP server and client using Python sockets. The client sends a line of
text and the server sends it back in uppercase.

## How it works
- Server: `socket()` -> `bind()` -> `listen()` -> `accept()` -> `recv()` / `sendall()`
- Client: `socket()` -> `connect()` -> `sendall()` -> `recv()`
- TCP is connection oriented, so the client and server keep one connection
  open until the client types `quit`.

## How to run
Open two terminals in this folder.

```
python tcp_server.py 5000
python tcp_client.py 5000
```

## What I learned
- The difference between the listening socket and the connected socket
  returned by `accept()`.
- `recv()` returning empty bytes means the other side closed the connection.
- Why `SO_REUSEADDR` is useful when restarting the server quickly.
