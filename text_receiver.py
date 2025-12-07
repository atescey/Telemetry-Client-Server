import socket

def start_text_receiver(host="0.0.0.0", port=6000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((host, port))

    print(f"Metin alıcı çalışıyor. Port: {port}")

    while True:
        msg, addr = sock.recvfrom(1024)
        print(f"[{addr}] {msg.decode('utf-8')}")

if __name__ == "__main__":
    start_text_receiver()
