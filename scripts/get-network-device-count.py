#!/usr/bin/env python3
##################################################
#  SDN Network Controller Lab
#  get-network-device-count.py - Northbound API client
#  Written by: Avraham Abel
##################################################
"""Query the Packet Tracer Network Controller REST API.

Gets a service ticket, then calls the getNetworkDeviceCount API
(GET /api/v1/network-device/count) and lists the managed devices.

The password is read from the environment, never from an argument:
    export CONTROLLER_PASSWORD='<strong-password>'
    python3 get-network-device-count.py 172.16.19.254
"""
import json
import os
import sys
import urllib.request

PORT = 58000
USER = os.environ.get("CONTROLLER_USER", "csn305")


def call(url, data=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["X-Auth-Token"] = token
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.load(resp)


def main():
    if len(sys.argv) != 2 or "CONTROLLER_PASSWORD" not in os.environ:
        print(__doc__)
        sys.exit(1)
    base = f"http://{sys.argv[1]}:{PORT}/api/v1"

    # 1. service ticket
    ticket = call(f"{base}/ticket", {"username": USER, "password": os.environ["CONTROLLER_PASSWORD"]})
    token = ticket["response"]["serviceTicket"]

    # 2. getNetworkDeviceCount
    count = call(f"{base}/network-device/count", token=token)
    print(f"Managed network devices: {count['response']}")

    # 3. device list
    devices = call(f"{base}/network-device", token=token)["response"]
    for d in devices:
        print(f"  {d.get('hostname', '?'):<14} {d.get('managementIpAddress', '?'):<16} {d.get('reachabilityStatus', '?')}")


if __name__ == "__main__":
    main()
