import socket

SERVER_IP = "192.168.1.10"   # Buraya server bilgisayarın IP adresi
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))

print("[BAĞLANDI] Server'a mesaj gönderebilirsin.\n")

while True:
    msg = input("Mesaj: ")
    client.send(msg.encode("utf-8"))
