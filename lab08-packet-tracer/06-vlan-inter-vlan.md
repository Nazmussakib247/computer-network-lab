# VLAN and Inter-VLAN Routing (Router on a Stick)

## Topology
```
PC1 (VLAN 10) --\
PC2 (VLAN 10) ---- Switch1 ==trunk== R1 Gig0/0
PC3 (VLAN 20) ---/
PC4 (VLAN 20) --/
```

| VLAN | Name | Network | Gateway |
|------|------|---------|---------|
| 10 | STUDENT | 192.168.10.0/24 | 192.168.10.1 |
| 20 | FACULTY | 192.168.20.0/24 | 192.168.20.1 |

Switch ports: Fa0/1-2 in VLAN 10, Fa0/3-4 in VLAN 20, Gig0/1 trunk to router.

## Switch
```
Switch(config)# vlan 10
Switch(config-vlan)# name STUDENT
Switch(config-vlan)# vlan 20
Switch(config-vlan)# name FACULTY
Switch(config-vlan)# exit
Switch(config)# interface range fa0/1 - 2
Switch(config-if-range)# switchport mode access
Switch(config-if-range)# switchport access vlan 10
Switch(config-if-range)# interface range fa0/3 - 4
Switch(config-if-range)# switchport mode access
Switch(config-if-range)# switchport access vlan 20
Switch(config-if-range)# interface gig0/1
Switch(config-if)# switchport mode trunk
```

## Router (sub-interfaces)
```
R1(config)# interface gig0/0
R1(config-if)# no shutdown
R1(config-if)# interface gig0/0.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config-subif)# interface gig0/0.20
R1(config-subif)# encapsulation dot1Q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
```

## Verification
```
Switch# show vlan brief
Switch# show interfaces trunk
R1# show ip interface brief
PC1> ping 192.168.10.11     (same VLAN, works without the router)
PC1> ping 192.168.20.10     (different VLAN, goes through R1)
```

## Notes
- Without the router, PCs in different VLANs cannot talk even on the same
  switch, because each VLAN is a separate broadcast domain.
- The trunk carries frames for all VLANs with an 802.1Q tag.
- The physical router interface needs `no shutdown`; the sub-interfaces come up
  with it.
