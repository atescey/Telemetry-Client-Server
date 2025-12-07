import socket

def start_text_sender(host="192.168.1.2", port=6000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    print("Metin gönderici hazır. Çıkmak için Ctrl+C")

    while True:
        msg = input("Gönderilecek metin: ")
        sock.sendto(msg.encode("utf-8"), (host, port))

if __name__ == "__main__":
    start_text_sender()
