import socket
import time

ping = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ping.connect(("", 8888))

message = "Ping"

start_time, current_time = time.time(), time.time()
end_time = start_time + 30.0

while current_time <= end_time:

    ping.send(message.encode())

    info = ping.recv(1024)

    print(f"{info.decode()}\n")

    current_time = time.time()
