import bluetooth
import time

server_socket = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
server_socket.bind(("", bluetooth.PORT_ANY))
server_socket.listen(1)

print("Waiting for connection...")
client_socket, address = server_socket.accept()
print(f"Connected to {address}")

try:
    while True:
        data = client_socket.recv(1024)
        if data:
            print("Received GPS data:", data.decode())

except:
    client_socket.close()
    server_socket.close()
