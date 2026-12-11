# Setup

| Part | Task |
|------|------|
| A1 | Packet Tracer preferences and topology |
| A2 | Addressing and end devices |
| A3 | Secure the routers and switches |
| A4 | RIP routing |
| A5 | Connectivity tests |
| B1 | Enable the controller |
| B2 | Admin account and credential |
| B3 | CDP discovery |
| B4 | Devices, assurance and topology |
| C1 | Scope and policy |
| C2 | Network settings (DNS and NTP) |
| C3 | Verify on the devices |
| C4 | Northbound API |
| D | Testing |

---

## Part A1 - Preferences and topology

1. Set the Packet Tracer preferences from the assignment's appendix before you start (interface options such as device name labels and port labels).
2. Add 2 ISR4331 routers, 6 3650-24PS switches, the server, PCs, laptops, printer, smartphone, tablet, access point and the Network Controller. Packet Tracer must run IOS 16 or later on the routers and switches for the controller to manage them.
3. Cable as in the [diagram](../screenshots/01-network-diagram.png): each router to its distribution switch, distribution to access switches, the controller to `QC_QC_ASW1`.

## Part A2 - Addressing and end devices

Set the static addresses, gateway, DNS server `192.168.19.254` and domain `csn305.ca` on every end device ([../configs/end-devices.txt](../configs/end-devices.txt)).

## Part A3 - Secure the routers and switches

Open each device's CLI and paste its file from [../configs](../configs). Each one:

```
hostname ON_TO_DSW1
ip domain-name csn305.ca
ip default-gateway 192.168.19.1
interface vlan 1
 ip address 192.168.19.2 255.255.255.0
 no shutdown
enable secret <strong-password>
username csn305 secret <strong-password>
crypto key generate rsa modulus 2048
ip ssh version 2
line console 0
 password <strong-password>
 login
line vty 0 4
 transport input ssh
 login local
```

Exit to user mode and confirm that `enable` now asks for the password.

## Part A4 - RIP routing

On each router (already in the router files):

```
router rip
 version 2
 no auto-summary
 network 10.0.0.0
 network 172.16.0.0
 network 192.168.19.0
```

## Part A5 - Connectivity tests

From an Ontario PC ping a Quebec device, for example `ping 172.16.19.13` ([screenshot 2](../screenshots/02-ping-ontario-to-quebec.png)). Check the Packet Tracer topology for green link lights ([screenshot 3](../screenshots/03-packet-tracer-topology.png)).

## Part B1 - Enable the controller

1. **Options → Preferences → Miscellaneous → Enable External Access for Network Controller REST API**.
2. Open the controller's **Config** tab → **REAL WORLD → Controller**. Click **Access Enabled**. The status must read **Listening on port 58000**; change the port to `58000` if it shows another value.
3. From AdminPC ping `172.16.19.254` ([screenshot 4](../screenshots/04-adminpc-ping-controller.png)).

## Part B2 - Admin account and credential

1. In AdminPC's **Web Browser** open `http://172.16.19.254` and create the admin account (`csn305`).
2. **Provisioning → Credentials → + Credential**: username `csn305`, the same password as the SSH user, description `CSN305 Network Admin` ([screenshot 5](../screenshots/05-controller-credentials.png)).

## Part B3 - CDP discovery

**Discovery → + Discovery**: name `CSN305 Network`, type **CDP**, IP address `172.16.19.4` (`QC_QC_ASW1`, where the controller is attached), the credential from Part B2, other options default. Wait for **Complete** ([screenshot 6](../screenshots/06-controller-discovery.png)).

## Part B4 - Devices, assurance and topology

- **Network Device**: all eight devices show collection status **Managed** ([screenshot 7](../screenshots/07-controller-network-devices.png)).
- **Assurance**: no network issues are shown.
- **Assurance → Topology**: the two routers and six switches, no end devices ([screenshot 8](../screenshots/08-controller-topology.png)).

## Part C1 - Scope and policy

1. **Policy → QoS → + Scope**: name `CSN305_DHCP`.
2. Edit the scope (gear icon) and select the **six switches** (not the routers).
3. **+ Policy**: name `DHCP_Policy`, relevance **Business-Relevant**, protocol **DHCP**, scope `CSN305_DHCP`. Edit the policy and click **Apply** ([screenshot 9](../screenshots/09-controller-scope-and-policy.png)).
4. On a switch CLI run `show running-config` and scroll to the QoS policy that the controller added (it appears before the interface list).

## Part C2 - Network settings

**Policy → Network Settings**:

| Setting | Field | Value |
|---------|-------|-------|
| DNS | Domain name | `NewCSN305.ca` |
| DNS | IP address | `192.168.19.254` |
| NTP | Server IP | `192.168.19.254` |

Save each, click **Push Config** and confirm in the **Push All Network Settings** dialog ([screenshot 10](../screenshots/10-push-network-settings-and-switch-cli.png)). Enter the domain name in the **domain** field and the address in the **IP address** field.

## Part C3 - Verify on the devices

On a Toronto switch and on a router run `show running-config` and scroll to the policy lines added by the controller ([screenshot 10](../screenshots/10-push-network-settings-and-switch-cli.png), [11](../screenshots/11-router-running-config.png)).

## Part C4 - Northbound API

Open **API Docs** on the controller. The API that returns the number of network devices, filtered by IP address, MAC address, hostname and location name, is **`getNetworkDeviceCount`**. Its URL is:

```
http://<ip>:<port>/api/v1/network-device/count
```

[../scripts/get-network-device-count.py](../scripts/get-network-device-count.py) calls it.

## Part D - Testing

Run [verification.md](verification.md).
