import socket

pong = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

pong.bind(("", 8888))

pong.listen(10)

message = "Pong"

conn, addr = pong.accept()

while conn:
    info = conn.recv(1024)

    conn.send(message.encode())

    print(f"{info.decode()}\n")
