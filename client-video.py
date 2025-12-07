import socket
import cv2
import pickle
import struct

SERVER_IP = "192.168.1.10"
PORT = 6000

cap = cv2.VideoCapture(0)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, PORT))

print("[VIDEO CLIENT] Sending video...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    data = pickle.dumps(frame)
    size = struct.pack("Q", len(data))

    client_socket.sendall(size + data)

cap.release()
client_socket.close()
