# Local Network Scanner (`scanner.py`)

A lightweight Python script to discover active devices on a local area network (LAN) using **ARP**, retrieve their IP address, MAC address, and hostname (via reverse DNS), and scan for commonly open TCP ports.

> **Disclaimer:** This tool is intended for educational purposes and authorized network administration (such as your own home or lab network) only. Do not scan networks you do not own or have explicit permission to test.

## Features

* **ARP Device Discovery:** Sends ARP broadcast packets via `Scapy` to detect live hosts on the local subnet.
* **Safe Subnet Validation:** Uses Python's `ipaddress` module to validate IPv4 CIDR input and limits scans to `/24` networks or smaller (max 256 addresses).
* **Hostname Resolution:** Attempts to resolve each device's hostname using reverse DNS lookup.
* **Common TCP Port Scan:** Checks the following widely used ports on each discovered host:
  * `22` (SSH)
  * `80` (HTTP)
  * `443` (HTTPS)
  * `445` (SMB)
  * `3389` (Remote Desktop)
* **Sorted Output:** Displays discovered devices sorted numerically by IPv4 address.

## Requirements

* **Python 3.7+**
* **Scapy**:
  ```bash
  pip install scapy
  ```
* **Privileges:** Sending raw ARP packets requires **Administrator** privileges on Windows (along with [Npcap](https://npcap.com/)) or **root/sudo** privileges on Linux and macOS.

## Usage

### Linux / macOS
```bash
sudo python3 scanner.py
```

### Windows
Open **Command Prompt** or **PowerShell** as **Administrator**, then run:
```bash
python scanner.py
```

When prompted, enter your target IPv4 lab network in CIDR notation (e.g., `192.168.1.0/24`):
```text
Enter your lab network, for example 192.168.1.0/24: 192.168.1.0/24
```

## Example Output

```text
Discovering devices on 192.168.1.0/24...

IP address : 192.168.1.1
MAC address: aa:bb:cc:dd:ee:ff
PC name    : router.local
Open ports : 80 (HTTP), 443 (HTTPS)
--------------------------------------------------
IP address : 192.168.1.15
MAC address: 11:22:33:44:55:66
PC name    : Unknown
Open ports : 22 (SSH)
--------------------------------------------------
```

## Code Overview

* `discover_devices(network)`: Broadcasts an ARP request across the subnet and maps responding IP addresses to their MAC addresses.
* `get_hostname(ip)`: Performs a reverse DNS lookup and returns `"Unknown"` if no hostname is found.
* `get_open_ports(ip)`: Attempts a TCP connection to each port defined in the `PORTS` dictionary.
* `main()`: Handles user input, validates the IPv4 network range, and prints formatted scan results.

## License

This project is open source and available under the [MIT License](LICENSE).