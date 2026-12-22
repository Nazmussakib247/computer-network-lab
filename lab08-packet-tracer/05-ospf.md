# Dynamic Routing with OSPF (Single Area)

Same three router topology and addresses as the RIP lab.

## Configuration
```
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# network 192.168.1.0 0.0.0.255 area 0
R1(config-router)# network 10.1.1.0 0.0.0.3 area 0
R1(config-router)# passive-interface gig0/0

R2(config)# router ospf 1
R2(config-router)# router-id 2.2.2.2
R2(config-router)# network 192.168.2.0 0.0.0.255 area 0
R2(config-router)# network 10.1.1.0 0.0.0.3 area 0
R2(config-router)# network 10.1.1.4 0.0.0.3 area 0
R2(config-router)# passive-interface gig0/0

R3(config)# router ospf 1
R3(config-router)# router-id 3.3.3.3
R3(config-router)# network 192.168.3.0 0.0.0.255 area 0
R3(config-router)# network 10.1.1.4 0.0.0.3 area 0
R3(config-router)# passive-interface gig0/0
```

## Verification
```
R1# show ip ospf neighbor   (state should be FULL)
R1# show ip route           (OSPF routes are marked with O, AD 110)
R1# show ip ospf interface brief
R1# show ip protocols
```

## Notes
- OSPF uses wildcard masks in the `network` command (wildcard = inverse of the
  subnet mask). The calculator in lab05 prints it.
- The process ID (1 here) is local to each router and does not need to match.
  The area must match.
- Cost is based on bandwidth, so OSPF prefers a faster path even with more hops,
  unlike RIP.
- OSPF is link state and converges much faster than RIP.
