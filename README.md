<div align="center">

```
███████╗ █████╗  ██████╗███████╗    ██████╗ ███████╗ ██████╗ ██████╗
██╔════╝██╔══██╗██╔════╝██╔════╝    ██╔══██╗██╔════╝██╔════╝██╔═══██╗
█████╗  ███████║██║     █████╗      ██████╔╝█████╗  ██║     ██║   ██║
██╔══╝  ██╔══██║██║     ██╔══╝      ██╔══██╗██╔══╝  ██║     ██║   ██║
██║     ██║  ██║╚██████╗███████╗    ██║  ██║███████╗╚██████╗╚██████╔╝
╚═╝     ╚═╝  ╚═╝ ╚═════╝╚══════╝    ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝
```

# 🎯 Real-Time Face Detection & Recognition System

### *See a face. Know the name. Send the alert — in milliseconds.*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()

</div>

---

## 🌟 What Is This?

This is a **production-ready, AI-powered surveillance and recognition system** that:

- 📸 Captures live webcam footage
- 🧠 Recognizes known faces using deep learning encodings
- 📍 Pinpoints the detection location via IP geolocation
- 📧 Fires an **email alert** the moment a known face appears
- 💬 Sends a **WhatsApp message** — instantly, automatically
- 📋 Logs every detection to a structured CSV database

> Built with computer vision, deep learning, and real-world automation — this isn't just a project, it's a complete intelligent system.

---

## 🎬 How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│   📷 Webcam Feed                                                │
│        │                                                        │
│        ▼                                                        │
│   🔍 Face Detection  ──►  No face found? Keep scanning.        │
│        │                                                        │
│        ▼                                                        │
│   🧬 Generate Face Encoding (128-point facial landmarks)        │
│        │                                                        │
│        ▼                                                        │
│   🗄️  Compare with Known Person Database                        │
│        │                                                        │
│        ├──► ✅ MATCH FOUND                                      │
│        │         │                                              │
│        │         ├── 📍 Get Location via IP                     │
│        │         ├── 📧 Send Email Alert                        │
│        │         ├── 💬 Send WhatsApp Message                   │
│        │         └── 📋 Log to CSV Database                     │
│        │                                                        │
│        └──► ❌ No Match — Display "Unknown"                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## ✨ Features at a Glance

| Feature | Description |
|---|---|
| 🎥 **Live Detection** | Real-time face detection via webcam using OpenCV |
| 🧠 **Deep Learning Recognition** | 128-dimension face encodings via `face_recognition` (dlib) |
| 📧 **Email Alerts** | Instant Gmail notification on detection |
| 💬 **WhatsApp Alerts** | Automated WhatsApp message with timestamp & location |
| 📍 **Geolocation** | IP-based city detection via GeoJS API |
| 📋 **CSV Logging** | Persistent log of every detection with name, time, location |
| 🔐 **Secure Credentials** | Email & phone via environment variables — no hardcoded secrets |
| ⚡ **Optimized Pipeline** | Frame resized to 25% for fast encoding, then scaled back for display |

---

## 🛠️ Tech Stack

```
┌─────────────────────────────────────────────────┐
│  CORE                                           │
│  ├── Python 3.8+                                │
│  ├── OpenCV          → Video capture & drawing  │
│  ├── face_recognition → AI face matching        │
│  └── NumPy           → Numerical ops            │
│                                                 │
│  NOTIFICATIONS                                  │
│  ├── smtplib / ssl   → Secure email via Gmail   │
│  └── pywhatkit       → WhatsApp automation      │
│                                                 │
│  LOCATION & NETWORKING                          │
│  └── requests        → GeoJS IP location API   │
└─────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
face-recognition-system/
│
├── 📂 PERSONS/                  ← Drop known face images here
│   ├── John_Doe.jpg
│   ├── Jane_Smith.png
│   └── ...
│
├── 📄 main.py                   ← Core application
├── 📄 requirements.txt          ← All dependencies
├── 📄 .gitignore                ← Keeps secrets & photos safe
├── 📄 DATABASENOTES.csv         ← Auto-generated detection log
└── 📄 README.md                 ← You are here
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- A working webcam
- Gmail account with **App Password** enabled
- WhatsApp installed and logged in on your machine

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/SumanBaghel/face-recognition-system.git
cd face-recognition-system
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ **Windows users:** `face_recognition` requires `dlib`. Install it via a pre-built wheel if you hit errors:
> ```bash
> pip install cmake
> pip install dlib
> pip install face_recognition
> ```

### 3️⃣ Add Known Faces

Drop `.jpg` or `.png` images into the `PERSONS/` folder.
Name each file after the person — that name is what gets displayed and logged.

```
PERSONS/
├── Suman_Baghel.jpg      →  Displayed as "SUMAN_BAGHEL"
├── John_Doe.png          →  Displayed as "JOHN_DOE"
```

### 4️⃣ Set Environment Variables

Never hardcode credentials. Set these before running:

```bash
# Linux / macOS
export EMAIL_SENDER="your_email@gmail.com"
export EMAIL_PASSWORD="your_gmail_app_password"
export EMAIL_RECEIVER="receiver@gmail.com"
export WHATSAPP_NUMBER="+91XXXXXXXXXX"

# Windows (Command Prompt)
set EMAIL_SENDER=your_email@gmail.com
set EMAIL_PASSWORD=your_gmail_app_password
set EMAIL_RECEIVER=receiver@gmail.com
set WHATSAPP_NUMBER=+91XXXXXXXXXX
```

> 💡 **Getting a Gmail App Password:**
> Google Account → Security → 2-Step Verification → App Passwords → Generate

### 5️⃣ Initialize the Log File

```bash
echo "Name,Time,Location" > DATABASENOTES.csv
```

### 6️⃣ Run the System

```bash
python main.py
```

Press **`Q`** to quit.

---

## 📊 Detection Log

Every new detection is appended to `DATABASENOTES.csv`:

```
Name,Time,Location
SUMAN_BAGHEL,09:14:32,Hyderabad
JOHN_DOE,13:47:05,Mumbai
```

No duplicate entries — once a person is logged in a session, they won't trigger a repeat alert.

---

## 🧠 How the AI Works

This system uses **dlib's ResNet-based face recognition model**, which:

1. Detects face bounding boxes using HOG + Linear SVM
2. Identifies 68 facial landmarks for alignment
3. Generates a **128-dimensional face embedding** (encoding)
4. Uses **Euclidean distance** to compare encodings — lower distance = better match

The threshold for a "match" is typically `0.6`. This gives a balance between accuracy and false-positive prevention.

---

## 🤝 Contributing

Contributions are welcome! Here's how:

```bash
# Fork the repo, then:
git checkout -b feature/your-feature-name
git commit -m "Add: your feature description"
git push origin feature/your-feature-name
# Open a Pull Request
```

---

<div align="center">

Made with ❤️ by [Suman Baghel](https://github.com/SumanBaghel)

⭐ **Star this repo if you found it useful!** ⭐

</div>
