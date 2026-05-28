# AI Finger Detection using Computer Vision

Real-time finger counting system using webcam, MediaPipe, and OpenCV with voice feedback support.

---

## Overview

This project is a real-time computer vision application capable of detecting and counting fingers using a webcam. The system utilizes hand landmark tracking from MediaPipe and displays the detected finger count directly on screen with voice output support.

The application also includes:

* FPS monitoring
* Stabilized gesture detection
* Multi-hand support
* Real-time audio feedback

---

## Features

* Real-time hand tracking
* Finger counting using hand landmarks
* Multi-hand detection support
* Voice output for detected numbers
* FPS (Frame Per Second) monitoring
* Stabilized finger detection system
* Webcam-based interaction
* Clean UI overlay display

---

## Technologies Used

* Python
* OpenCV
* MediaPipe
* Pygame
* gTTS (Google Text-to-Speech)

---

## Project Structure

```text
AI_Finger_Detection/
│
├── audio/
│   ├── 0.mp3
│   ├── 1.mp3
│   ├── ...
│   └── 10.mp3
│
├── core/
│   ├── __init__.py
│   ├── hand_detector.py
│   ├── finger_counter.py
│   └── speech.py
│
├── screenshots/
│   └── demo.png
│
├── main.py
├── generate_audio.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/AsepNurArifin/AI_Finger_Detection.git
```

---

### 2. Navigate to Project Folder

```bash
cd AI_Finger_Detection
```

---

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

---

### 4. Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

Mac/Linux:

```bash
source .venv/bin/activate
```

---

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Generate Audio Files

Before running the application, generate the audio files:

```bash
python generate_audio.py
```

This will create voice files for numbers 0–10 inside the `audio/` folder.

---

## Run Application

```bash
python main.py
```

---

## Controls

| Key | Action           |
| --- | ---------------- |
| ESC | Exit Application |

---

## How It Works

1. Webcam captures real-time video frames.
2. MediaPipe detects hand landmarks.
3. Finger positions are analyzed.
4. Total visible fingers are counted.
5. Stabilization logic reduces noisy detection.
6. Voice feedback is played for detected numbers.
7. UI overlay displays finger count and FPS.

---

## Demo

Add your screenshot or GIF inside:

```text
screenshots/demo.png
```

Example:

* Real-time hand tracking
* Finger counting visualization
* FPS monitoring display
* Voice feedback interaction

---

## Future Improvements

* Custom gesture recognition
* Dynamic command system
* Better UI dashboard
* Gesture-based controls
* Deep learning gesture classification
* Mobile deployment support

---

## Requirements

Example dependencies:

```text
opencv-python
mediapipe
pygame
gtts
```

---

## Author

ARIFIN

Engineering Student — Computer Vision & AI Enthusiast

---

## License

This project is licensed under the MIT License.
