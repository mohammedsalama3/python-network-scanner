import ipaddress
import socket

from scapy.all import ARP, Ether, srp


# Only these common TCP ports will be checked.
PORTS = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    445: "SMB",
    3389: "Remote Desktop",
}


def discover_devices(network):
    """Use ARP to find devices on the local network."""
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request = ARP(pdst=network)

    packet = broadcast / arp_request

    answered, unanswered = srp(
        packet,
        timeout=3,
        verbose=False
    )

    devices = {}

    for sent_packet, reply in answered:
        devices[reply.psrc] = reply.hwsrc

    return devices


def get_hostname(ip):
    """Try to find a hostname using reverse DNS."""
    try:
        hostname, aliases, addresses = socket.gethostbyaddr(ip)
        return hostname
    except (socket.herror, socket.gaierror, OSError):
        return "Unknown"


def get_open_ports(ip):
    """Try a TCP connection to each port in PORTS."""
    open_ports = []

    for port, service in PORTS.items():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as connection:
            connection.settimeout(0.3)

            try:
                result = connection.connect_ex((ip, port))

                if result == 0:
                    open_ports.append(f"{port} ({service})")
            except OSError:
                pass

    return open_ports


def main():
    target = input(
        "Enter your lab network, for example 192.168.1.0/24: "
    ).strip()

    try:
        network = ipaddress.IPv4Network(target, strict=False)
    except ValueError:
        print("Invalid IPv4 network.")
        return

    # Keep Range small: at most a /24 network.
    if network.num_addresses > 256:
        print("Please choose a /24 or smaller network.")
        return

    print(f"\nDiscovering devices on {network}...\n")

    devices = discover_devices(str(network))

    if not devices:
        print("No devices replied to ARP.")
        return

    for ip in sorted(devices, key=ipaddress.IPv4Address):
        print(f"IP address : {ip}")
        print(f"MAC address: {devices[ip]}")
        print(f"PC name    : {get_hostname(ip)}")

        ports = get_open_ports(ip)
        print(f"Open ports : {', '.join(ports) if ports else 'None found'}")
        print("-" * 50)


if __name__ == "__main__":
    main()