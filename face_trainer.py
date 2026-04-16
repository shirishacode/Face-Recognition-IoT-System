import cv2
import os
import numpy as np
from PIL import Image
import pickle
cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
recognizer = cv2.face.LBPHFaceRecognizer_create()
def get_data():
    current_id = 0
    label_ids = {}
    x_train = []
    y_labels = []
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    image_dir = os.path.join(BASE_DIR, "image_data")
    for root, dirs, files in os.walk(image_dir):
        for file in files:
            if file.endswith("jpg") or file.endswith("png"):
                path = os.path.join(root, file)
                label = os.path.basename(root).lower()
                if label not in label_ids:
                    label_ids[label] = current_id
                    current_id += 1
                id_ = label_ids[label]
                pil_image = Image.open(path).convert("L")  
                image_array = np.array(pil_image, "uint8")
                faces = cascade.detectMultiScale(image_array, scaleFactor=1.3, minNeighbors=5)
                for (x, y, w, h) in faces:
                    roi = image_array[y:y + h, x:x + w]
                    x_train.append(roi)
                    y_labels.append(id_)
    with open("labels.pickle", 'wb') as f:
        pickle.dump(label_ids, f)
    return x_train, y_labels
faces, ids = get_data()
recognizer.train(faces, np.array(ids))
recognizer.save("trainner.yml")
print("✅ Training completed!")
print("📂 'labels.pickle' and 'trainner.yml' have been created.")
input("Press Enter to exit...")
