
# DNS Server
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(('localhost', 12345))

print("DNS Server is running...")

dns_records = {
    "google.com": "142.250.183.14",
    "youtube.com": "142.250.184.14",
    "amazon.com": "205.251.242.103"
}

while True:
    domain, address = server.recvfrom(1024)
    domain = domain.decode()

    ip = dns_records.get(domain, "IP Address Not Found")

    server.sendto(ip.encode(), address)
