import socket
import threading

HOST = "0.0.0.0"      # listenn
PORT = 5000           # İstediğin bir port numarası

def handle_client(conn, addr):
    print(f"[BAĞLANDI] {addr}")
    while True:
        data = conn.recv(1024).decode("utf-8")
        if not data:
            break
        print(f"[MESAJ] {data}")

    conn.close()
    print("[BAĞLANTI KAPANDI]")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER ÇALIŞIYOR] {HOST}:{PORT}")
    print("[BEKLENİYOR...]")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

start_server()
