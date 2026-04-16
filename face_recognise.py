import cv2
import os
import numpy as np
from PIL import Image
import pickle

# Use OpenCV’s built-in haarcascade path for safety
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
cascade = cv2.CascadeClassifier(cascade_path)

# Create LBPH face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

def get_data():
    current_id = 0
    label_ids = {}
    face_train = []
    face_labels = []

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    image_dir = os.path.join(BASE_DIR, 'image_data')

    for root, dirs, files in os.walk(image_dir):
        for file in files:
            # Accept .png, .jpg, .jpeg files (case insensitive)
            if file.lower().endswith(("png", "jpg", "jpeg")):
                path = os.path.join(root, file)
                label = os.path.basename(root).lower()

                if label not in label_ids:
                    label_ids[label] = current_id
                    current_id += 1
                id_ = label_ids[label]

                # Open image, convert to grayscale
                pil_image = Image.open(path).convert("L")
                image_array = np.array(pil_image, "uint8")

                # Detect faces
                faces = cascade.detectMultiScale(image_array, scaleFactor=1.3, minNeighbors=5)

                for (x, y, w, h) in faces:
                    roi = image_array[y:y + h, x:x + w]
                    face_train.append(roi)
                    face_labels.append(id_)

    # Save labels dictionary for later use
    with open("labels.pickle", 'wb') as f:
        pickle.dump(label_ids, f)

    return face_train, face_labels

if __name__ == "__main__":
    faces, ids = get_data()
    if len(faces) == 0:
        print("No faces found. Please check your image data folder.")
        exit()

    recognizer.train(faces, np.array(ids))
    recognizer.save("trainer.yml")
    print("✅ Training complete!")
