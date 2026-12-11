# Verification

| Part | Check |
|------|-------|
| 1 | Connectivity |
| 2 | SSH access |
| 3 | Controller |
| 4 | Policy and network settings |
| 5 | API |
| 6 | Final checklist |

## Part 1 - Connectivity

| Test | Expected |
|------|----------|
| ON-UserPC1 to `172.16.19.13` | 4 replies, TTL 126 ([screenshot 2](../screenshots/02-ping-ontario-to-quebec.png)) |
| ON-UserPC1 to `172.16.19.1` | 4 replies, TTL 254 |
| AdminPC to `172.16.19.254` | 4 replies ([screenshot 4](../screenshots/04-adminpc-ping-controller.png)) |
| `show ip route rip` on a router | the other site's network is learned |
| Packet Tracer links | all green |

## Part 2 - SSH access

From AdminPC (command prompt): `ssh -l csn305 192.168.19.2`. The device asks for the password. Telnet must be refused.

## Part 3 - Controller

| Check | Expected |
|-------|----------|
| Server status | Listening on port 58000 |
| Credentials page | one entry, `csn305`, `CSN305 Network Admin` |
| Discovery | `CSN305 Network` is **Complete** |
| Network Device | 8 devices, **Managed** |
| Assurance → Topology | 2 routers and 6 switches |

## Part 4 - Policy and network settings

| Check | Expected |
|-------|----------|
| Policy → QoS | scope `CSN305_DHCP` with 6 switches, policy `DHCP_Policy` (DHCP, Business-Relevant) |
| Switch `show running-config` | QoS policy lines added by the controller |
| After Push Config | DNS `NewCSN305.ca` and NTP `192.168.19.254` configured |

## Part 5 - API

```bash
CONTROLLER_PASSWORD='<strong-password>' python3 scripts/get-network-device-count.py 172.16.19.254
```

Expected: `Managed network devices: 8`.

## Part 6 - Final checklist

- [ ] Both routers and six switches named, addressed and SSH-only
- [ ] RIP learns both sites and WAN
- [ ] Controller enabled on port 58000
- [ ] Credential created, discovery complete
- [ ] 8 managed devices and the topology visible
- [ ] Scope and policy applied
- [ ] DNS and NTP pushed, policy lines visible on a switch and a router
