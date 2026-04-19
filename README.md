# 🎭 Face Detection & Recognition System

A real-time face detection and recognition system that identifies known individuals via webcam and sends automated **email** and **WhatsApp** alerts with timestamp and geolocation data.

---

## ✨ Features

- 🔍 **Real-time face detection** using webcam feed
- 🧠 **Face recognition** against a database of known persons
- 📧 **Email alerts** when a new face is detected
- 💬 **WhatsApp notifications** with detection details
- 📍 **Geolocation tagging** via IP-based location lookup
- 📋 **CSV logging** of all detection events with timestamps

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| `opencv-python` | Video capture & image processing |
| `face_recognition` | Face encoding & matching |
| `numpy` | Numerical operations |
| `requests` | Geolocation API calls |
| `pywhatkit` | WhatsApp messaging |
| `smtplib` / `ssl` | Email notifications |

---

## 📁 Project Structure

```
face-recognition-system/
│
├── PERSONS/                  # Folder containing known person images
│   ├── John_Doe.jpg
│   ├── Jane_Smith.png
│   └── ...
│
├── DATABASENOTES.csv         # Auto-generated detection log
├── main.py                   # Main application script
├── requirements.txt          # Python dependencies
├── .gitignore                # Files to exclude from Git
└── README.md                 # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/face-recognition-system.git
cd face-recognition-system
```

### 2. Install dependencies

> ⚠️ `face_recognition` requires `dlib`. On Windows, it's easiest via a pre-built wheel.

```bash
pip install -r requirements.txt
```

### 3. Add known persons
Place `.jpg` or `.png` images of known individuals in the `PERSONS/` folder.
Name each file after the person (e.g., `John_Doe.jpg`) — the filename becomes the display name.

### 4. Configure credentials

Open `main.py` and update the following variables in the `SendEmail()` function:

```python
email_sender   = 'your_email@gmail.com'
email_password = 'your_app_password'       # Gmail App Password (not your login password)
email_receiver = 'receiver_email@gmail.com'
```

And in `Whatsappmessage()`:
```python
phone_no = "+91XXXXXXXXXX"   # Recipient's WhatsApp number with country code
```

> 💡 For Gmail, generate an **App Password** from your Google Account → Security → 2-Step Verification → App Passwords.

### 5. Create the CSV log file
```bash
echo "Name,Time,Location" > DATABASENOTES.csv
```

### 6. Run the application
```bash
python main.py
```

Press **`Q`** to quit the webcam window.

---

## 🔐 Security Warning

> ⚠️ **Never commit credentials to GitHub.**

This project currently stores email credentials directly in the source code. Before pushing to GitHub, move them to environment variables:

```python
import os
email_sender   = os.environ.get("EMAIL_SENDER")
email_password = os.environ.get("EMAIL_PASSWORD")
```

Set them in your terminal:
```bash
# Linux/macOS
export EMAIL_SENDER="your_email@gmail.com"
export EMAIL_PASSWORD="your_app_password"

# Windows
set EMAIL_SENDER=your_email@gmail.com
set EMAIL_PASSWORD=your_app_password
```

---

## 📊 Detection Log Format

Detections are saved in `DATABASENOTES.csv`:

```
Name,Time,Location
JOHN_DOE,14:32:10,Hyderabad
JANE_SMITH,09:15:44,Mumbai
```

---

## 🚀 How It Works

1. Loads images from `PERSONS/` and generates face encodings
2. Captures live webcam frames and detects faces
3. Compares detected faces against known encodings
4. On a match — draws a bounding box with the name
5. If the person isn't already logged today — sends email + WhatsApp alert and logs to CSV

---

## 📄 License

This project is open-source under the [MIT License](LICENSE).
