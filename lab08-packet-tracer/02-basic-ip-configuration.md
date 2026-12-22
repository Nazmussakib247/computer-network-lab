# Basic Device and IP Configuration

## Topology
```
PC0 ---- Switch0 ---- Router0 (Gig0/0)
PC1 ----/
```

| Device | Interface | IP address | Mask | Gateway |
|--------|-----------|------------|------|---------|
| Router0 | Gig0/0 | 192.168.1.1 | 255.255.255.0 | - |
| PC0 | NIC | 192.168.1.10 | 255.255.255.0 | 192.168.1.1 |
| PC1 | NIC | 192.168.1.11 | 255.255.255.0 | 192.168.1.1 |

## PC
Desktop > IP Configuration > Static, then type the IP, mask and gateway.

## Router
```
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# no ip domain-lookup
R1(config)# enable secret class
R1(config)# line console 0
R1(config-line)# password cisco
R1(config-line)# login
R1(config-line)# exit
R1(config)# service password-encryption
R1(config)# banner motd #Authorized access only#
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# end
R1# copy running-config startup-config
```

## Switch management IP (optional)
```
Switch(config)# interface vlan 1
Switch(config-if)# ip address 192.168.1.2 255.255.255.0
Switch(config-if)# no shutdown
Switch(config-if)# exit
Switch(config)# ip default-gateway 192.168.1.1
```

## Verification
```
R1# show ip interface brief
R1# show running-config
PC0> ping 192.168.1.1
PC0> ping 192.168.1.11
```

## Notes
- Router interfaces are shut down by default, so `no shutdown` is needed.
- Use a straight-through cable between PC and switch, and between switch and
  router.
