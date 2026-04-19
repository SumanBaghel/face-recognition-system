import cv2
import numpy as np
import face_recognition
import os
from datetime import datetime
from email.message import EmailMessage
import ssl
import smtplib
import requests
import pywhatkit as py

# ---------------------------------------------------------------------------
# Configuration — set these as environment variables, never hardcode secrets
# ---------------------------------------------------------------------------
EMAIL_SENDER   = os.environ.get("EMAIL_SENDER", "your_email@gmail.com")
EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD", "your_app_password")
EMAIL_RECEIVER = os.environ.get("EMAIL_RECEIVER", "receiver_email@gmail.com")
WHATSAPP_NUMBER = os.environ.get("WHATSAPP_NUMBER", "+91XXXXXXXXXX")  # with country code

# ---------------------------------------------------------------------------
# Load known persons from the PERSONS/ folder
# ---------------------------------------------------------------------------
PATH = 'PERSONS'
images = []
personNames = []

myList = os.listdir(PATH)
for filename in myList:
    curImg = cv2.imread(f'{PATH}/{filename}')
    images.append(curImg)
    personNames.append(os.path.splitext(filename)[0])

# ---------------------------------------------------------------------------
# Geolocation via IP
# ---------------------------------------------------------------------------
try:
    ip_request = requests.get('https://get.geojs.io/v1/ip.json', timeout=5)
    ipAdd = ip_request.json()['ip']
    geo_request = requests.get(f'https://get.geojs.io/v1/ip/geo/{ipAdd}.json', timeout=5)
    loc = geo_request.json().get('city', 'Unknown')
except Exception:
    loc = 'Unknown'

# ---------------------------------------------------------------------------
# Face encoding
# ---------------------------------------------------------------------------
def findEncodings(images):
    encodeList = []
    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        encodeList.append(encode)
    return encodeList

# ---------------------------------------------------------------------------
# Logging & notifications
# ---------------------------------------------------------------------------
def markData(name):
    with open('DATABASENOTES.csv', 'r+') as f:
        myDataList = f.readlines()
        nameList = [line.split(',')[0] for line in myDataList]
        if name not in nameList:
            SendEmail(name)
            Whatsappmessage(name)
            now = datetime.now()
            dtString = now.strftime('%H:%M:%S')
            f.writelines(f'\n{name},{dtString},{loc}')

def SendEmail(name):
    now = datetime.now()
    subject = 'Face Detected'
    body = f'{name} detected on {now.strftime("%Y-%m-%d %H:%M:%S")} at {loc}'

    em = EmailMessage()
    em['From'] = EMAIL_SENDER
    em['To'] = EMAIL_RECEIVER
    em['Subject'] = subject
    em.set_content(body)

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
        smtp.login(EMAIL_SENDER, EMAIL_PASSWORD)
        smtp.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, em.as_string())

def Whatsappmessage(name):
    now = datetime.now()
    py.sendwhatmsg_instantly(
        phone_no=WHATSAPP_NUMBER,
        message=f'{name} detected on {now.strftime("%Y-%m-%d %H:%M:%S")} at {loc}',
        tab_close=True,
    )

# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------
encodeListKnown = findEncodings(images)
print('Encoding Complete')

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        break

    imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)

    facesCurFrame = face_recognition.face_locations(imgS)
    encodesCurFrame = face_recognition.face_encodings(imgS, facesCurFrame)

    for encodeFace, faceLoc in zip(encodesCurFrame, facesCurFrame):
        matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
        faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)
        matchIndex = np.argmin(faceDis)

        if matches[matchIndex]:
            name = personNames[matchIndex].upper()
            y1, x2, y2, x1 = [v * 4 for v in faceLoc]
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.rectangle(img, (x1, y2 - 35), (x2, y2), (0, 255, 0), cv2.FILLED)
            cv2.putText(img, name, (x1 + 6, y2 - 6),
                        cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)
            markData(name)

    cv2.imshow('Webcam', img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
