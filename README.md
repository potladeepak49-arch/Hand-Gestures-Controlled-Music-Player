# 🎵 Hand Gesture Controlled Music Player

A computer vision-based music player controller that allows users to control media playback using **hand gestures** instead of a keyboard or mouse. The system uses a webcam to detect hand movements in real time and maps specific gestures to media control actions such as play/pause, next track, previous track, and volume adjustment.

---

## 📸 Demo
<img width="495" height="404" alt="image" src="https://github.com/user-attachments/assets/d5f7efa8-a360-46f1-a1d4-f2860a03289e" />
<img width="1831" height="859" alt="ChatGPT Image Jul 4, 2026, 11_28_41 AM" src="https://github.com/user-attachments/assets/4ad06bb6-2231-4421-b9e5-b8206ca05ce7" />


---
# 📖 Introduction

The Hand Gesture Controlled Music Player is a computer vision project developed using Python. The application captures live video from a webcam, detects hand landmarks using MediaPipe, identifies the number of fingers shown, and performs music player operations using keyboard automation.

The project eliminates the need for physical interaction with a keyboard or mouse while controlling multimedia applications, providing a simple touchless user experience.

---

# ✨ Features

* 🎥 Real-time hand tracking
* ✋ Finger counting using hand landmarks
* ▶️ Play/Pause music
* ⏭️ Next song
* ⏮️ Previous song
* 🔊 Increase volume
* 🔉 Decrease volume
* 💻 Works with any media player that supports keyboard shortcuts
* ⚡ Real-time performance

---

# 🛠 Technologies Used

| Technology | Purpose                 |
| ---------- | ----------------------- |
| Python     | Programming Language    |
| OpenCV     | Webcam video processing |
| MediaPipe  | Hand landmark detection |
| PyAutoGUI  | Keyboard automation     |
| NumPy      | Array operations        |

---

# 💡 Working Principle

The system follows these stages:

```
Webcam
      │
      ▼
Capture Video Frames
      │
      ▼
Detect Hand
      │
      ▼
Locate Hand Landmarks
      │
      ▼
Count Raised Fingers
      │
      ▼
Recognize Gesture
      │
      ▼
Execute Media Command
```

---

# ✋ Gesture Mapping

| Gesture             | Action        |
| ------------------- | ------------- |
| 👍 Thumb            | Volume Down   |
| 👍 + ☝️             | Previous Song |
| 👍 + ☝️ + ✌️        | Next Song     |
| 👍 + ☝️ + ✌️ + Ring | Volume Up     |
| ✋ Open Palm         | Play / Pause  |

---

# ▶️ How to Run

Open a terminal.

Run

```bash
python main.py
```

Allow webcam access.

Open any music player.

Show one of the supported hand gestures.

The application will automatically execute the corresponding media command.

---

# 📊 Project Workflow

```
Start Program
      │
      ▼
Initialize Webcam
      │
      ▼
Capture Frame
      │
      ▼
Convert BGR → RGB
      │
      ▼
Detect Hand
      │
      ▼
Extract Landmarks
      │
      ▼
Count Fingers
      │
      ▼
Identify Gesture
      │
      ▼
Perform Music Action
      │
      ▼
Display Frame
      │
      ▼
Repeat
```

---

# ⚠ Limitations

* Works best under good lighting conditions.
* Accuracy decreases if the hand is partially hidden.
* Supports only predefined gestures.
* Only one hand is processed efficiently.
* Background clutter may affect detection accuracy.

---

# 🚀 Future Improvements

* Support for custom gestures.
* Gesture-based playlist control.
* Voice and gesture combination.
* Multi-hand recognition.
* AI-based gesture learning.
* Mobile device support.
* Integration with Spotify and YouTube Music APIs.
* User-customizable gesture mappings.

---
is this enough tell me honesttly
