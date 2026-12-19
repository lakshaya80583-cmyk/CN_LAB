
# DNS Client
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

domain = input("Enter domain name: ")

client.sendto(domain.encode(), ('localhost', 12345))

ip, address = client.recvfrom(1024)

print("IP Address:", ip.decode())

client.close()
