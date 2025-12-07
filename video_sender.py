import cv2
import socket

def start_video_sender(host="192.168.1.2", port=5000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Video frame'i JPEG formatında sıkıştır
        _, encoded = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 40])
        data = encoded.tobytes()

        # Gönder
        sock.sendto(data, (host, port))

    cap.release()

if __name__ == "__main__":
    start_video_sender()
