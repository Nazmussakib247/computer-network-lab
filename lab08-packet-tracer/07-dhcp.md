# DHCP Server on a Router

## Topology
```
PC0, PC1, PC2 ---- Switch0 ---- R1 Gig0/0 (192.168.50.1/24)
```

## Router
```
R1(config)# interface gig0/0
R1(config-if)# ip address 192.168.50.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# ip dhcp excluded-address 192.168.50.1 192.168.50.10
R1(config)# ip dhcp pool LAN50
R1(dhcp-config)# network 192.168.50.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.50.1
R1(dhcp-config)# dns-server 8.8.8.8
```

On each PC: Desktop > IP Configuration > DHCP.

## Verification
```
R1# show ip dhcp binding
R1# show ip dhcp pool
PC0> ipconfig /all
PC0> ipconfig /renew
```

## DHCP relay (when the server is on another network)
On the router interface facing the clients:
```
R2(config)# interface gig0/0
R2(config-if)# ip helper-address 10.0.0.1
```

## Notes
- DHCP uses four messages: Discover, Offer, Request, Acknowledge (DORA). This
  can be seen step by step in Simulation mode.
- Excluded addresses are kept for the router, servers and printers with static
  IPs.
- If a PC gets an address starting with 169.254, it did not reach the DHCP
  server.
