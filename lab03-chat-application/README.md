# Lab 03: Multi-Client Chat Application

## Aim
Make a chat room where many clients connect to one TCP server and every
message is sent to all the other clients.

## How it works
- The server starts a new thread for each client, so one slow client does not
  block the others.
- The first line a client sends is its name. After that every line is a chat
  message.
- A lock protects the shared list of clients because several threads use it.
- The client also uses two threads: one reads from the keyboard and one prints
  messages coming from the server.
- `/quit` leaves the chat.

## How to run
```
python chat_server.py 7000
python chat_client.py 7000     (run this in 2 or 3 terminals)
```

## What I learned
- Why a single threaded server can only talk to one client at a time.
- Using `threading.Lock` for shared data.
- Using newline as a simple message boundary on a TCP stream.
