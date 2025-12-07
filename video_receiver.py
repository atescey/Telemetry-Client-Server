import cv2
import socket
import numpy as np

def start_video_receiver(host="0.0.0.0", port=5000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((host, port))

    while True:
        packet, _ = sock.recvfrom(65535)

        frame = cv2.imdecode(np.frombuffer(packet, np.uint8), cv2.IMREAD_COLOR)

        if frame is not None:
            cv2.imshow("Video Receiver", frame)

        if cv2.waitKey(1) == ord('q'):
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_video_receiver()
