# Dynamic Routing with RIP v2

Same topology as static routing, with a third router added.

```
LAN1 -- R1 ---- R2 ---- R3 -- LAN3
               |
              LAN2
```

| Network | Address |
|---------|---------|
| LAN1 | 192.168.1.0/24 |
| LAN2 | 192.168.2.0/24 |
| LAN3 | 192.168.3.0/24 |
| R1-R2 | 10.1.1.0/30 |
| R2-R3 | 10.1.1.4/30 |

Interfaces are configured first as in the static routing lab (remove any
static routes).

## Configuration (example on R2)
```
R2(config)# router rip
R2(config-router)# version 2
R2(config-router)# no auto-summary
R2(config-router)# network 192.168.2.0
R2(config-router)# network 10.0.0.0
R2(config-router)# passive-interface gig0/0
```
R1 and R3 are the same, with their own connected networks.

## Verification
```
R2# show ip route          (RIP routes are marked with R, AD 120)
R2# show ip protocols
R2# debug ip rip           (undebug all to stop)
```

## Notes
- RIP uses hop count as the metric, maximum 15 hops.
- `network` takes the classful network, so 10.1.1.0 and 10.1.1.4 are both
  covered by `network 10.0.0.0`.
- `no auto-summary` is needed for subnets of the same major network.
- `passive-interface` stops sending updates to the LAN where there are no
  routers.
- Updates are sent every 30 seconds, so convergence is slow when a link fails.
