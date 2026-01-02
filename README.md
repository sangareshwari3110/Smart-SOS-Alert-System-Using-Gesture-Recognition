# 🆘 Smart SOS Alert System Using Gesture Recognition

**Smart SOS Alert System** is a camera-enabled AI system that detects emergency gestures in real-time to trigger SOS alerts. The system recognizes a specific gesture sequence: **open palm → thumb in → fist**, ensuring reliable detection of emergency signals.

---

## ✨ Features

- 🎥 Real-time webcam detection
- 🖐️ Recognizes emergency gesture sequence: **open palm → thumb in → fist**
- ⏱️ Step-based detection with timeout for accuracy
- 🖼️ Displays countdown for gesture steps
- 🔴 Alerts when SOS gesture is successfully detected
- 🗄️ Outputs saved to **outputs/** folder (video/screenshots)
- Lightweight and easy to run on standard systems

---

## 🗂️ Project Structure

```
Smart-SOS-Alert/
│
├── sos.py                # Main gesture detection script
├── outputs/              # Folder containing output videos/screenshots
└── README.md             # Project documentation
```

---

## 🛠️ Technologies Used

- **Python 3.x**
- **OpenCV** – video capture & display
- **Mediapipe** – hand landmark detection and tracking
- **NumPy** – array processing

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/Smart-SOS-Alert.git
cd Smart-SOS-Alert
```

### 2️⃣ Create Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install opencv-python mediapipe numpy
```

---

## ▶️ How to Run

```bash
python sos.py
```

- Uses webcam feed for gesture detection
- Follow the gesture sequence to trigger SOS:
  1. Open Palm
  2. Thumb In
  3. Fist
- Alerts are displayed on screen and outputs can be saved in **outputs/**

---

## 🖼️ Detection Workflow

```
Webcam Feed → Mediapipe Hand Tracking → Gesture Classification → Step Sequence Validation → SOS Alert Display → Output Video/Screenshot
```

---

## 🚀 Future Enhancements

- Real-time alert notifications via **SMS / Email / App**
- Integration with **security systems / smart home devices**
- Support for **multiple hand gestures** for different emergency types
- AI-assisted **emergency response dashboard**

---

## 👩‍💻 Author

**Sangareshwari A**  
AI Engineer | Computer Vision | Gesture Recognition Systems

---

## ⭐ Support

If you like this project, please ⭐ star the repository!

---

## 📜 License

This project is intended for **educational, research, and safety-focused prototyping**.