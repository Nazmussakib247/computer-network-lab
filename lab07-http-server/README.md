# Lab 07: Simple HTTP Web Server

## Aim
Write a small web server with raw sockets that understands HTTP GET requests
and serves files from a folder.

## How it works
1. Accept a TCP connection on port 8080.
2. Read the request line, for example `GET /index.html HTTP/1.1`.
3. Find the file inside the `www` folder.
4. Send a status line, headers (`Content-Type`, `Content-Length`), a blank
   line and then the file.
5. Return `404 Not Found` if the file does not exist, `405` for methods other
   than GET and `400` for a broken request.

Each request is handled in its own thread. Paths that try to go outside the
`www` folder (like `/../secret.txt`) get a 404.

## How to run
```
python http_server.py 8080
```
Then open http://127.0.0.1:8080/ in a browser, or use
`curl -i http://127.0.0.1:8080/index.html`.

## What I learned
- The structure of an HTTP request and response.
- Why `Content-Length` and the empty line after the headers matter.
- How the browser shows the page from just a few lines of text over TCP.
