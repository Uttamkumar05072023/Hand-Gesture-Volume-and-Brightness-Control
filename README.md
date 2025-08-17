# Hand-Gesture-Volume-and-Brightness-Control

This project uses **OpenCV**, **MediaPipe**, **PyCAW**, and **Screen Brightness Control** to adjust system brightness and volume using hand gestures in real-time.

## ✨ Features
- 📷 Real-time hand tracking using **MediaPipe Hands**.
- 🤚 Right hand controls **screen brightness**.
- ✋ Left hand controls **system volume**.
- 🎚 Smooth interpolation of finger distance → brightness/volume level.
- ⚡ Error handling for devices without brightness or audio control support.

## 🛠 Tech Stack
- [Python](https://www.python.org/)
- [OpenCV](https://opencv.org/)
- [MediaPipe](https://developers.google.com/mediapipe)
- [PyCAW](https://github.com/AndreMiras/pycaw) – for system volume control
- [screen-brightness-control](https://pypi.org/project/screen-brightness-control/) – for screen brightness

## 🚀 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Uttamkumar05072023/Hand-Gesture-Volume-and-Brightness-Control.git
   cd Hand-Gesture-Volume-and-Brightness-Control

2. Install dependencies:
   ```bash
   pip install -r requirements.txt

3. Run the script:
   ```bash
   python hand_gesture_control.py

## 🎮 Usage

- Raise your right hand (thumb-index finger distace) to adjust screen brightness.
- Raise your left hand (thumb-index finger distace) to adjust system volume.
- Press 'p' to exit the program.

## ⚠ Notes
- Brightness control may not work on all desktop monitors (works best on laptops).
- Volume control requires a working audio device.
- External/virtual cameras may interfere with detection; use the correct camera index.
