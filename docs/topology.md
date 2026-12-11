# Topology

![Topology](../screenshots/01-network-diagram.png)

## Devices

| Device | Model | Role | Address |
|--------|-------|------|---------|
| ON_Router1 | ISR4331 | Ontario edge router | `10.0.0.1/30`, `192.168.19.1/24` |
| QC_Router1 | ISR4331 | Quebec edge router | `10.0.0.2/30`, `172.16.19.1/16` |
| ON_TO_DSW1 | 3650-24PS | Ontario distribution switch | VLAN 1 `192.168.19.2/24` |
| ON_MI_ASW1 | 3650-24PS | Ontario access switch | VLAN 1 `192.168.19.3/24` |
| ON_MA_ASW2 | 3650-24PS | Ontario access switch | VLAN 1 `192.168.19.4/24` |
| QC_MT_DSW1 | 3650-24PS | Quebec distribution switch | VLAN 1 `172.16.19.2/16` |
| QC_MT_ASW1 | 3650-24PS | Quebec access switch | VLAN 1 `172.16.19.3/16` |
| QC_QC_ASW1 | 3650-24PS | Quebec access switch, controller attached | VLAN 1 `172.16.19.4/16` |
| DNSServer | Server-PT | DNS, domain `csn305.ca` | `192.168.19.254` |
| AdminPC | PC-PT | Administration, runs the controller browser | `192.168.19.10` |
| ON-UserPC1 | Laptop-PT | Ontario user | `192.168.19.11` |
| QC-UserLT1 | Laptop-PT | Quebec user | `172.16.19.10` |
| QC-PR1 | Printer-PT | Quebec printer | `172.16.19.11` |
| QC-SP1, QC-TB1 | Smartphone, tablet | Wireless clients | `172.16.19.12`, `.13` |
| CSN305 Network Controller | Network Controller | SDN controller | `172.16.19.254/16` |

## Networks

| Network | Prefix | Notes |
|---------|--------|-------|
| WAN | `10.0.0.0/30` | between the routers |
| Ontario | `192.168.19.0/24` | green circle in the diagram |
| Quebec | `172.16.19.0/16` | yellow circle in the diagram |

The third octet `19` is the lab's `XX` value in the addressing table.

## Naming

IOS hostnames use underscores (`ON_TO_DSW1`), as the controller shows in [screenshot 7](../screenshots/07-controller-network-devices.png). The assignment table writes the names with hyphens and calls the Quebec router `QC-Router2`; this repo uses the names the devices actually reported.
