# Lab 04: File Transfer over TCP

## Aim
Send any file (text, image, pdf) from a client to a server over TCP and check
that the received copy is the same as the original.

## Protocol
TCP is a byte stream with no message boundaries, so I added a small header
before the file data:

| Field       | Size     |
|-------------|----------|
| name length | 2 bytes  |
| file name   | variable |
| file size   | 8 bytes  |
| file data   | size     |

Numbers are packed in network byte order (`!` in `struct`). After saving the
file the server replies with `OK <sha256>`, and the client compares it with
its own hash.

## How to run
```
python file_server.py 8000
python file_client.py some_file.pdf 8000
```
Received files go into `received_files/`.

## What I learned
- `recv(n)` can return fewer than n bytes, so a loop is needed to read an
  exact amount.
- Sending the file size first lets the server know when the file ends.
- Using a hash to verify the transfer.
- Taking only the base name of the file to avoid saving outside the folder.
