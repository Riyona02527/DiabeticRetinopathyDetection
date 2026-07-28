import cv2
import numpy as np
from tensorflow.keras.models import load_model
import sys

# ----------------------------
# Preprocessing Function
# ----------------------------
def preprocess_image(path):
    img = cv2.imread(path)
    if img is None:
        return None

    green = img[:,:,1]

    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(green)

    enhanced = cv2.resize(enhanced, (224,224))
    enhanced = enhanced.astype("float32") / 255.0

    enhanced = np.expand_dims(enhanced, axis=-1)
    enhanced = np.repeat(enhanced, 3, axis=-1)

    return enhanced

# ----------------------------
# Load Model
# ----------------------------
model = load_model("model/diabetic_model.h5")

# ----------------------------
# Predict
# ----------------------------
def predict(path):
    img = preprocess_image(path)
    if img is None:
        return "Error: Cannot read image"

    img = np.expand_dims(img, axis=0)
    pred = model.predict(img)[0][0]

    # Class 0 = HighSugar, Class 1 = Normal
    # Sigmoid output: close to 0 is Class 0, close to 1 is Class 1
    if pred < 0.5:
        return "Possible High Sugar Level"
    else:
        return "Normal"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python predict.py <image>")
    else:
        print(predict(sys.argv[1]))
