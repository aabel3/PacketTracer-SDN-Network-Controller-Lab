# SDN Network Controller Lab in Cisco Packet Tracer

A hands-on **software-defined networking** lab in **Cisco Packet Tracer** that builds two **LAN sites** (Ontario and Quebec) joined by a **WAN** link, routes between them with **RIP**, secures every router and switch with **SSH**, and then manages the whole network from a **Packet Tracer Network Controller**: **CDP discovery**, a credential, a **managed device** inventory, a discovered **topology**, a **DHCP QoS policy** pushed to the switches, **DNS and NTP network settings**, and the **northbound REST API**.

![Tool](https://img.shields.io/badge/Tool-Cisco%20Packet%20Tracer-00A5CF)
![Controller](https://img.shields.io/badge/Controller-SDN%20Network%20Controller-1BA0D7)
![Routing](https://img.shields.io/badge/Routing-RIP%20and%20SSH-1565C0)

**Last updated:** December 10, 2026

---

## 📚 Project Objectives

- Build two LAN sites and a WAN with two **ISR4331** routers and six **3650-24PS** switches (IOS 16 or later, needed for the controller)
- Secure all devices: hostname, domain name, RSA key, enable password, console and **SSH-only** VTY lines with local users
- Route end to end with **RIP** and verify with `ping` between the sites
- Enable the controller's **REST API** (port `58000`), create the admin account and a **CLI credential**
- Run a **CDP discovery** and confirm all eight devices are **Managed**, then view the controller's topology
- Create a **scope** and a **DHCP QoS policy**, and push **DNS** and **NTP** network settings to the devices
- Understand the controller's **northbound API** and call `getNetworkDeviceCount`

---

## 🗺️ Network Topology

[![Network diagram](screenshots/01-network-diagram.png)](screenshots/01-network-diagram.png)

The Packet Tracer file is [packet-tracer/network-diagram.pkt](packet-tracer/network-diagram.pkt). Open it with Packet Tracer 8.x. Addressing is in [docs/topology.md](docs/topology.md).

---

## 📂 Repository Layout

```
PacketTracer-SDN-Network-Controller-Lab/
├── README.md
├── .gitignore
├── configs/
│   ├── routers/                 # ON_Router1.txt, QC_Router1.txt
│   ├── switches/                # six switch configs (SSH, VLAN 1)
│   ├── end-devices.txt          # static addresses, gateway, DNS
│   └── controller-settings.txt  # credential, discovery, policy, network settings
├── docs/
│   ├── topology.md              # addressing and device roles
│   ├── setup.md                 # step-by-step build (Parts A, B and C)
│   ├── concepts.md              # SDN architecture, CDP discovery, policies, REST API
│   ├── verification.md          # checks and expected results
│   └── troubleshooting.md
├── packet-tracer/
│   └── network-diagram.pkt      # the Packet Tracer lab file
├── scripts/
│   └── get-network-device-count.py   # northbound API client
└── screenshots/                 # 11 numbered screenshots (personal details redacted)
```

---

## 🧰 Requirements

- **Cisco Packet Tracer 8.x** (the lab used a version that includes the Network Controller)
- Devices: 2 ISR4331 routers, 6 3650-24PS switches, 1 server (DNS), 2 PCs/laptops in Ontario, 1 laptop, printer, smartphone and tablet in Quebec, 1 wireless access point and the Network Controller
- In Packet Tracer: **Options → Preferences → Miscellaneous → Enable External Access for Network Controller REST API**

---

## ⚙️ Setup

The full walkthrough is in [docs/setup.md](docs/setup.md). In short:

1. Build the topology and apply the addressing in [docs/topology.md](docs/topology.md).
2. Paste each file in [configs/switches](configs/switches) and [configs/routers](configs/routers) into the matching device's CLI. They set the hostname, SSH, VLAN 1 address and RIP.
3. Set the static addresses, gateway and DNS server on the end devices ([configs/end-devices.txt](configs/end-devices.txt)).
4. Check end-to-end connectivity with `ping` across the WAN.
5. Start the controller (**Access Enabled**, port `58000`), open `http://172.16.19.254` from AdminPC and create the admin account.
6. Create the credential, run the CDP discovery, then build the policy and network settings.

---

## 🖥️ Configuration

### Addressing

| Device | Interface | Address | Gateway |
|--------|-----------|---------|---------|
| ON_Router1 | Gi0/0/0 (WAN) | `10.0.0.1/30` | |
| ON_Router1 | Gi0/0/1 | `192.168.19.1/24` | |
| QC_Router1 | Gi0/0/0 (WAN) | `10.0.0.2/30` | |
| QC_Router1 | Gi0/0/1 | `172.16.19.1/16` | |
| Ontario switches | VLAN 1 | `192.168.19.2` to `.4` | `192.168.19.1` |
| Quebec switches | VLAN 1 | `172.16.19.2` to `.4` | `172.16.19.1` |
| DNSServer / AdminPC / ON-UserPC1 | FastEthernet0 | `192.168.19.254`, `.10`, `.11` | `192.168.19.1` |
| Quebec end devices | Fa0 / wireless | `172.16.19.10` to `.13` | `172.16.19.1` |
| Network Controller | Gi0 | `172.16.19.254/16` | `172.16.19.1` |

### Security baseline (every router and switch)

| Setting | Value |
|---------|-------|
| Domain name | `csn305.ca` |
| RSA key | 2048 bits, SSH version 2 |
| VTY lines | `transport input ssh`, `login local` |
| Local user | `csn305` |
| Passwords | placeholders in the repo (`<strong-password>`): at least 8 characters with a capital, a number and a symbol |

### Controller

| Item | Value |
|------|-------|
| REST API port | `58000` |
| Credential | `csn305`, description `CSN305 Network Admin` |
| Discovery | name `CSN305 Network`, type CDP, seed `172.16.19.4` |
| Scope / policy | `CSN305_DHCP` (the six switches) / `DHCP_Policy`, Business-Relevant, protocol DHCP |
| Network settings | DNS domain `NewCSN305.ca`, DNS server and NTP server `192.168.19.254` |

---

## ✅ Usage & Verification

Details and expected results are in [docs/verification.md](docs/verification.md).

From an Ontario PC (Command Prompt):

```
C:\> ping 172.16.19.13
Reply from 172.16.19.13: bytes=32 time=16ms TTL=126
...
Packets: Sent = 4, Received = 4, Lost = 0 (0% loss)
```

On the controller (`http://172.16.19.254`):

- **Network Device:** 8 devices, collection status **Managed**
- **Assurance → Topology:** both routers and all six switches
- **Policy → QoS:** scope `CSN305_DHCP`, policy `DHCP_Policy`

From a shell (northbound API):

```bash
export CONTROLLER_PASSWORD='<strong-password>'
python3 scripts/get-network-device-count.py 172.16.19.254
```

---

## 🔍 How It Works

1. **RIP** on both routers advertises `10.0.0.0`, `172.16.0.0` and `192.168.19.0`, so each site learns the other and traffic crosses the WAN.
2. **SSH** (RSA 2048, local user, VTY `transport input ssh`) lets the controller log in to each device.
3. The controller reaches the first switch (`172.16.19.4`) with the stored **credential**, then follows **CDP** neighbours to find every other device.
4. Discovered devices become **managed**. Their topology and health appear in the controller's dashboards.
5. A **policy** is applied to a **scope**. The controller turns it into QoS configuration and pushes it over SSH to the switches. **Network settings** (DNS and NTP) are pushed the same way.
6. External tools use the **northbound REST API** (`/api/v1/...`), for example `GET /api/v1/network-device/count`.

More background is in [docs/concepts.md](docs/concepts.md).

---

## 🖼️ Screenshots

| # | Screenshot | File |
|---|------------|------|
| 1 | Network topology diagram | [01-network-diagram.png](screenshots/01-network-diagram.png) |
| 2 | Pings from an Ontario PC to the Quebec network | [02-ping-ontario-to-quebec.png](screenshots/02-ping-ontario-to-quebec.png) |
| 3 | Packet Tracer topology, all links up | [03-packet-tracer-topology.png](screenshots/03-packet-tracer-topology.png) |
| 4 | AdminPC pings the Network Controller | [04-adminpc-ping-controller.png](screenshots/04-adminpc-ping-controller.png) |
| 5 | Controller CLI credential | [05-controller-credentials.png](screenshots/05-controller-credentials.png) |
| 6 | CDP discovery complete | [06-controller-discovery.png](screenshots/06-controller-discovery.png) |
| 7 | Network devices, all Managed | [07-controller-network-devices.png](screenshots/07-controller-network-devices.png) |
| 8 | Discovered topology | [08-controller-topology.png](screenshots/08-controller-topology.png) |
| 9 | Scope `CSN305_DHCP` and policy `DHCP_Policy` | [09-controller-scope-and-policy.png](screenshots/09-controller-scope-and-policy.png) |
| 10 | Push All Network Settings and switch CLI | [10-push-network-settings-and-switch-cli.png](screenshots/10-push-network-settings-and-switch-cli.png) |
| 11 | Router running configuration | [11-router-running-config.png](screenshots/11-router-running-config.png) |

Sensitive fields (names, IDs and the Packet Tracer window title with file path) are blacked out.

---

## 🔐 Security Notes

- All passwords in the docs and configs are placeholders. The `.pkt` is the original lab build and **contains the lab's own passwords**; change them if you reuse the build, and use strong, unique values in anything real.
- The lab reuses one password for the controller admin and for SSH "for simplicity". Use separate credentials in a real network.
- The controller UI and REST API run over plain `http` in Packet Tracer. Real controllers use HTTPS and token authentication.
- `enable secret` and `username ... secret` are used in the configs instead of plain `password`, which stores the value in clear text.

---

## 📖 References

- Cisco: Software-Defined Networking and network controller (APIC-EM style) documentation
- Cisco: CDP, SSH, RIP and QoS configuration guides for IOS-XE 16
- Cisco Packet Tracer documentation: Network Controller
