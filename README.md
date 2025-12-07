# README.md EN

## 📡 Ubiquiti-Based Communication System
This project is a simple server–client communication system developed for the **TEKNOFEST Fighting İHA Competition**. It enables text-based and video data transmission between two computers using Ubiquiti antennas.

---
## Folder Structure
```
Ubiquiti-Communication-System/
│
├── text-communication/       # Text-based communication
│   ├── server.py
│   ├── client.py
│
├── video-communication/      # Video streaming
│   ├── server-video.py
│   ├── client-video.py
│
├── requirements.txt
└── README.md
```

---
## Features
- Long‑range Ubiquiti communication
- Python socket‑based data transfer
- Real‑time text transmission
- Real‑time video streaming with OpenCV
- Suitable for UAV ↔ Ground Station communication
- Clean and modular structure
- Adaptable to Combat UAV telemetry systems

---
## Text Communication
**Run the Server:**
```
python3 server.py
```
**Run the Client:**
```
python3 client.py
```
Set the IP address inside `client.py` according to your Ubiquiti network.

---
## Video Communication
**Video Server:**
```
python3 server-video.py
```
**Video Client:**
```
python3 client-video.py
```
Frames are transmitted in real time using OpenCV.

---
## Ubiquiti Configuration
- PTP (Point-to-Point) mode
- Bridge mode

This setup ensures that both computers are on the same network and can communicate reliably.

---
## Purpose
To provide a simple software representation of the communication structure used in the Combat UAV competition.

---
## Libraries
The project uses Python’s built‑in libraries **socket**, **struct**, **pickle**, **threading**, and **time** for text‑based communication. For real‑time video streaming, it additionally uses **OpenCV (opencv-python)**. Text communication relies entirely on standard Python modules, while video transmission uses OpenCV for capturing, compressing, and decoding frames.
## Device
This project was tested using the **Ubiquiti Rocket 5AC Lite**, which provides stable and long-range PTP (Point-to-Point) communication.
Additionally, the system also utilized the **Alkatronik 12 dBi 39 cm Dual-Band SMA Antenna (2.4GHz / 5.8GHz)**, which improves signal strength and provides more stable RF performance over long distances.


-----------------------------------------------------------------------

# README.md TR

## 📡 Ubiquiti Tabanlı Haberleşme Sistemi 
Bu proje,TEKNOFEST Savaşan İHA Yarışması için geliştirilen basit bir server–client haberleşme sistemidir. İki bilgisayar arasında Ubiquiti antenler kullanarak metin tabanlı veri aktarımı yapılır.
## Klasör Yapısı
```
Ubiquiti-Communication-System/
│
├── text-communication/ # Metin tabanlı iletişim
│ ├── server.py
│ ├── client.py
│
├── video-communication/ # Görüntü aktarımı
│ ├── server-video.py
│ ├── client-video.py
│
├── requirements.txt
└── README.md
```
---
## Özellikler
- Ubiquiti ile uzun menzilli bağlantı
- Python socket tabanlı iletişim
- Gerçek zamanlı metin aktarımı
- - OpenCV ile gerçek zamanlı video
- UAV ↔ Yer istasyonu kullanımına uygun
- Temiz ve modüler yapı
- Savaşan İHA telemetrisi ve yer istasyonu haberleşmesine uyarlanabilir

---
## Metin Haberleşmesi
**Server çalıştır:**
```
python3 server.py
```
**Client çalıştır:**
```
python3 client.py
```
`client.py` içindeki IP, Ubiquiti ağına göre ayarlanır.

---
## Video Haberleşmesi
**Video Server:**
```
python3 server-video.py
```
**Video Client:**
```
python3 client-video.py
```
OpenCV ile kareler gerçek zamanlı aktarılır.
---
## Ubiquiti Yapılandırma
- PTP (Point‑to‑Point) yapı
- Bridge mode


Bu sayede iki bilgisayar aynı ağda olur ve sistem sorunsuz çalışır.

---
## Amaç
Savaşan İHA yarışmasında kullanılan gerçek haberleşme yapısının sade bir yazılım karşılığını sunmak.
## Kütüphaneler
Projede Python’ın dahili kütüphaneleri olan socket, struct, pickle, threading ve time kütüphanelerini metin tabanlı haberleşme için kullandım. Gerçek zamanlı video aktarımı için ise ek olarak OpenCV (opencv-python) kütüphanesini kullandım. Metin iletişimi tamamen standart Python kütüphaneleriyle çalışırken, görüntü aktarımı kare yakalama, sıkıştırma ve çözme işlemleri için OpenCV’den yararlandım.
## Cihaz
Bu proje, uzun menzilli ve kararlı PTP (Point-to-Point) haberleşme sağlayan **Ubiquiti Rocket 5AC Lite** cihazı kullanılarak test edilmiştir.
Ayrıca sistem, uzun mesafe kullanımda sinyal gücünü artıran ve daha kararlı RF performansı sağlayan **Alkatronik 12 dBi 39 cm Dual-Band SMA Anten (2.4GHz / 5.8GHz)** de kullanılmıştır.
