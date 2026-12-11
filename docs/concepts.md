# Concepts

| Part | Topic |
|------|-------|
| 1 | SDN controller architecture |
| 2 | CDP discovery |
| 3 | Scopes and policies |
| 4 | Network settings |
| 5 | Northbound REST API |

## Part 1 - SDN controller architecture

| Plane | What it does | In this lab |
|-------|--------------|-------------|
| Application / northbound | Apps and scripts talk to the controller through REST APIs | The controller's API Docs, Python scripts |
| Control | The controller holds the network view and decides policy | The Packet Tracer Network Controller |
| Southbound | The controller talks to devices | SSH and CDP to the routers and switches |
| Data | Devices forward traffic | ISR4331 routers and 3650 switches |

Instead of configuring each device by hand, the operator describes the intent once on the controller and the controller pushes the configuration.

## Part 2 - CDP discovery

**Cisco Discovery Protocol** lets directly connected Cisco devices announce themselves. The controller logs in to the seed device (`172.16.19.4`) with the stored credential, reads its CDP neighbours, logs in to those, and repeats until it has found the whole network. This is why the devices must be reachable by SSH with the controller's credential.

## Part 3 - Scopes and policies

A **scope** is a group of devices that a policy applies to (here `CSN305_DHCP`: the six switches). A **policy** states how a type of traffic is treated: `DHCP_Policy` marks DHCP as **Business-Relevant**, which the controller turns into QoS configuration on the switches. It only works on IOS-XE devices, so the controller shows a note about that.

## Part 4 - Network settings

DNS, NTP, AAA, NetFlow and syslog settings are defined once on the controller and pushed to all managed devices with **Push Config**.

## Part 5 - Northbound REST API

The API Docs list calls by HTTP method (GET, POST, PUT, DELETE). A typical flow is: `POST /api/v1/ticket` with the admin user to get a service ticket, then `GET /api/v1/network-device/count` (`getNetworkDeviceCount`) or `GET /api/v1/network-device` with the ticket in the `X-Auth-Token` header.
