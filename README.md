# Computer Network Lab

**Nazmus Sakib**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/nazmussakib247)

My Computer Networks lab work from coursework at NUBT Khulna. It has socket
programming labs in Python and my notes for the Cisco Packet Tracer labs.

## Labs

| No. | Lab | What it covers |
|-----|-----|----------------|
| 01 | [TCP client-server](lab01-tcp-client-server) | Basic TCP sockets, server replies in uppercase |
| 02 | [UDP client-server (ping)](lab02-udp-client-server) | UDP sockets, RTT, timeout and packet loss |
| 03 | [Chat application](lab03-chat-application) | Multi-client chat server with threads |
| 04 | [File transfer](lab04-file-transfer) | Sending files over TCP with a header and SHA-256 check |
| 05 | [Subnet calculator](lab05-subnet-calculator) | Subnetting, FLSM and VLSM with bitwise operations |
| 06 | [Error detection](lab06-error-detection) | Parity, Internet checksum, CRC, Hamming (7,4) |
| 07 | [HTTP server](lab07-http-server) | A small web server built on raw sockets |
| 08 | [Packet Tracer](lab08-packet-tracer) | IP config, static routing, RIP, OSPF, VLAN, DHCP |

Each lab folder has its own README with the aim, how to run it and what I
learned.

## Requirements
- Python 3.8 or newer
- Only the standard library is used, so there is nothing to install
- Cisco Packet Tracer for lab 08

## Running the tests
From the repository root:

```
python -m unittest -v
```

The tests start the servers on a free local port, connect the clients to them
and check the results. The subnet calculator is also compared with Python's
`ipaddress` module.

## Repository structure
```
computer-network-lab/
├── lab01-tcp-client-server/
├── lab02-udp-client-server/
├── lab03-chat-application/
├── lab04-file-transfer/
├── lab05-subnet-calculator/
├── lab06-error-detection/
├── lab07-http-server/
├── lab08-packet-tracer/
└── tests/
```
