
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(('localhost', 12345))

print("UDP Server is waiting...")

while True:
    message, address = server.recvfrom(1024)

    print("Client:", message.decode())

    reply = "Message received by Server"

    server.sendto(reply.encode(), address)
