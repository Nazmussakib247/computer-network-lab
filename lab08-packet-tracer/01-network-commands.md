# Basic Network Commands

## Aim
Get used to the common commands for checking a network, on a real PC and in
the Packet Tracer command prompt.

## Commands

| Command | Use |
|---------|-----|
| `ipconfig` / `ipconfig /all` | Show IP address, mask, gateway, MAC and DNS (Windows) |
| `ip addr` or `ifconfig` | Same on Linux |
| `ping 192.168.1.1` | Check if a host is reachable using ICMP echo |
| `ping -t` / `ping -n 10` | Ping continuously / a fixed number of times |
| `tracert google.com` | Show each router (hop) on the path (`traceroute` on Linux) |
| `nslookup google.com` | Ask DNS for the IP of a name |
| `arp -a` | Show the ARP table (IP to MAC mapping) |
| `netstat -an` | Show open ports and connections |
| `getmac` | Show MAC addresses (Windows) |

## Notes
- The first ping in Packet Tracer often times out because ARP has to run first.
- `tracert` works by sending packets with TTL 1, 2, 3, ... and each router that
  drops the packet sends back an ICMP Time Exceeded message.
- `netstat -an` is useful in labs 01 to 04 to see the server socket in the
  LISTEN state.
