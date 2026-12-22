# Lab 05: Subnet and VLSM Calculator

## Aim
Write a subnet calculator using bitwise operations, without the `ipaddress`
module, so the steps are the same as doing it by hand.

## Features
- Network address, broadcast address, subnet mask, wildcard mask
- First and last usable host and the number of hosts
- Class of the address (A to E)
- Split a network into equal subnets (FLSM)
- VLSM: give the host count for each LAN and it assigns subnets, biggest first

## How to run
```
python subnet_calc.py 192.168.10.37/27
python subnet_calc.py 192.168.1.0/24 split 4
python subnet_calc.py 192.168.1.0/24 vlsm A=60 B=30 C=10 WAN=2
```

## Formulas used
- network = IP AND mask
- broadcast = network OR (NOT mask)
- usable hosts = 2^(32 - prefix) - 2
- for VLSM, block size is the smallest power of 2 where block - 2 >= hosts

## What I learned
- Converting dotted decimal to a 32 bit integer and back.
- Why VLSM wastes fewer addresses than equal size subnets.
- The wildcard mask is what OSPF and ACLs use in Cisco commands.
