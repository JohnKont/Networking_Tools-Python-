import socket

def get_ip():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    return ip

def scan_ports(target, ports):
    print(f"\nScanning {target}...\n")

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"[OPEN] Port {port}")
        else:
            print(f"[CLOSED] Port {port}")

        s.close()

def main():
    print("=== Network Scanner Tool ===\n")

    print(f"Your IP: {get_ip()}")

    target = input("Enter target IP (default: 127.0.0.1): ") or "127.0.0.1"

    ports = [21, 22, 80, 443, 8000]

    scan_ports(target, ports)

if __name__ == "__main__":
    main()