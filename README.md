# 🧠🔌 AI-Based Face Recognition System with Arduino Control (IoT)

## 🚀 Project Overview

This project is an advanced **AI + IoT system** that performs real-time face recognition using computer vision and triggers hardware actions via an Arduino.

The system detects and recognizes faces through a webcam and sends signals to an Arduino to control external devices like LEDs or buzzers.


## 🎯 Key Features

* 🎥 Real-time face detection using OpenCV
* 🧠 Face recognition using trained model (LBPH)
* 📡 Arduino communication via Serial (USB)
* 🔌 Hardware control (LED/Buzzer)
* 📂 Dataset training and label mapping
* ⚡ Fast and efficient processing


## 🏗️ System Architecture

```
[ Webcam ]
     ↓
[ Face Detection (Haar Cascade) ]
     ↓
[ Face Recognition (LBPH Model) ]
     ↓
[ Python Script ]
     ↓
[ Serial Communication ]
     ↓
[ Arduino ]
     ↓
[ LED / Buzzer Output ]
```


## 🛠️ Technologies Used

### 💻 Software

* Python
* OpenCV
* NumPy
* PySerial

### 🔌 Hardware

* Arduino Uno
* USB Cable
* LED / Buzzer


## 📂 Project Structure

```
iot-project/
│── FaceControl/
│── image_data/
│
│── AccessTo_webcam.py
│── arduino_control.py
│── Face_identification.py
│── face_recognise.py
│── face_trainer.py
│
│── haarcascade_frontalface_default.xml
│── labels.pickle
│── trainer.yml
│
│── README.md
│── requirements.txt
```


## ## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/shirishacode/Face-Recognition-IoT-System.git
cd Face-Recognition-IoT-System
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Connect Arduino

* Connect Arduino via USB
* Upload Arduino code (for LED/Buzzer control)
* Select the correct COM port in Arduino IDE

---

### 4️⃣ Run the project (Execution Flow)

#### Step 1: Capture images

```bash
python AccessTo_webcam.py
```

#### Step 2: Train the model

```bash
python face_trainer.py
```

#### Step 3: Run recognition system

```bash
python face_recognise.py
```


## ▶️ How It Works

1. Webcam captures live video
2. Haar Cascade detects faces
3. LBPH model recognizes trained faces
4. Python sends signal via serial communication
5. Arduino receives signal and triggers output

---

## 📸 Output

* Recognized face displayed with name
* LED/Buzzer activated for authorized user

---

## 🔮 Future Enhancements

* 🌐 Web dashboard for monitoring
* 📱 Mobile app integration
* ☁️ Cloud-based face storage
* 🔐 Multi-user authentication system

---

## ⚠️ Challenges Faced

* Lighting variations affecting accuracy
* Serial communication synchronization
* Real-time processing optimization

---

## 👨‍💻 Author

**Your Name**
GitHub: https://github.com/shirishacode

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Show Your Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share with others

---

## 🙌 Acknowledgements

* OpenCV community
* Arduino platform
* AI & IoT learning resources
