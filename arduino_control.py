import cv2
import pickle
import serial
import time
import numpy as np

# Replace COM7 with your correct port
arduino = serial.Serial('COM7', 9600)
time.sleep(2)  # Let Arduino reset

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainner.yml")

cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

with open("labels.pickle", 'rb') as f:
    labels = pickle.load(f)
    labels = {v: k for k, v in labels.items()}

cap = cv2.VideoCapture(0)
last_sent = None

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = cascade.detectMultiScale(gray, scaleFactor=1.5, minNeighbors=5)

    detected = False

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        id_, conf = recognizer.predict(roi_gray)
        if conf < 80:
            name = labels[id_]
            cv2.putText(frame, name, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            detected = True
        else:
            cv2.putText(frame, "Unknown", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 255, 255), 2)

    if detected and last_sent != "ON":
        arduino.write(b'ON\n')
        last_sent = "ON"
    elif not detected and last_sent != "OFF":
        arduino.write(b'OFF\n')
        last_sent = "OFF"

    cv2.imshow("Face Recognition", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
