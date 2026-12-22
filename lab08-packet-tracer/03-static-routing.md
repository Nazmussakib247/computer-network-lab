# Static Routing

## Topology
```
LAN1 ---- R1 ====== R2 ---- LAN2
     Gig0/0  Se0/0/0  Se0/0/0  Gig0/0
```

| Network | Address |
|---------|---------|
| LAN1 | 192.168.10.0/24 (R1 Gig0/0 = .1) |
| LAN2 | 192.168.20.0/24 (R2 Gig0/0 = .1) |
| R1-R2 link | 10.0.0.0/30 (R1 = 10.0.0.1, R2 = 10.0.0.2) |

## R1
```
R1(config)# interface gig0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# interface se0/0/0
R1(config-if)# ip address 10.0.0.1 255.255.255.252
R1(config-if)# clock rate 64000
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# ip route 192.168.20.0 255.255.255.0 10.0.0.2
```

## R2
```
R2(config)# interface gig0/0
R2(config-if)# ip address 192.168.20.1 255.255.255.0
R2(config-if)# no shutdown
R2(config-if)# interface se0/0/0
R2(config-if)# ip address 10.0.0.2 255.255.255.252
R2(config-if)# no shutdown
R2(config-if)# exit
R2(config)# ip route 192.168.10.0 255.255.255.0 10.0.0.1
```

A default route can be used instead on a stub router:
```
R2(config)# ip route 0.0.0.0 0.0.0.0 10.0.0.1
```

## Verification
```
R1# show ip route        (static routes are marked with S)
R1# ping 192.168.20.1
PC in LAN1> tracert 192.168.20.10
```

## Notes
- `clock rate` is only needed on the DCE end of the serial cable.
- A /30 gives exactly 2 usable addresses, which is enough for a point-to-point
  link.
- Every router needs a route back, otherwise ping fails even if one direction
  is correct.
