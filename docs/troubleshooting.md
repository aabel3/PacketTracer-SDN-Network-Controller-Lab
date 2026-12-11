# Troubleshooting

| Part | Problem |
|------|---------|
| 1 | Pings between the sites fail |
| 2 | Controller status is "Disabled in Preferences" |
| 3 | Discovery finds no devices |
| 4 | Devices show a collection status other than Managed |
| 5 | Switch commands rejected |
| 6 | Policy lines not visible |

## Part 1 - Pings between the sites fail

Check each segment: end device to its gateway, router to router (`10.0.0.0/30`), then end to end. Make sure `router rip` advertises all three networks on both routers and the interfaces are `no shutdown`. Check `show ip route`.

## Part 2 - Controller disabled in preferences

Enable **Options → Preferences → Miscellaneous → Enable External Access for Network Controller REST API**, then use **Access Enabled** on the controller's Config tab.

## Part 3 - Discovery finds no devices

Use the VLAN 1 address of the switch the controller is attached to (`172.16.19.4`) as the seed. Confirm the credential matches the SSH user and password on the devices, and that `ip domain-name`, the RSA key and `transport input ssh` are set. CDP is on by default; do not disable it on trunk links.

## Part 4 - Not Managed

Wait for the discovery to finish and refresh the page. If a device stays unmanaged, test `ssh -l csn305 <device-ip>` from AdminPC.

## Part 5 - Switch commands rejected

Commands such as `ip domain-name` and `show running-config` only work in **privileged** mode and global configuration mode. Run `enable` first (and `configure terminal` for configuration). An `% Invalid input detected` message after typing a configuration command at the `>` prompt means the switch is still in user mode (see [screenshot 10](../screenshots/10-push-network-settings-and-switch-cli.png)).

## Part 6 - Policy lines not visible

The controller adds the QoS configuration near the top of `show running-config`, before the interface list. Scroll up to that section (or use `show running-config | section policy`). The policy only applies to the switches that are in the scope.
