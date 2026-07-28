import cv2
import numpy as np
from tensorflow.keras.models import load_model
import os

# ----------------------------
# Preprocessing Function (Must match training)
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
if not os.path.exists("model/diabetic_model.h5"):
    print("Model not found. Please wait for training to complete.")
    exit()

model = load_model("model/diabetic_model.h5")

# ----------------------------
# Test on Samples
# ----------------------------
def test_prediction(path, expected_label):
    img = preprocess_image(path)
    if img is None:
        print(f"Error: Cannot read image {path}")
        return

    img = np.expand_dims(img, axis=0)
    pred = model.predict(img)[0][0]
    
    # Logic from predict.py
    if pred < 0.5:
        result = "Possible High Sugar Level"
    else:
        result = "Normal"
        
    print(f"Image: {path}")
    print(f"Raw Prediction: {pred:.4f}")
    print(f"Result: {result}")
    print(f"Expected: {expected_label}")
    print("-" * 30)

# Get a sample from each class
high_sugar_dir = "dataset/test/HighSugar"
normal_dir = "dataset/test/Normal"

high_sugar_samples = os.listdir(high_sugar_dir)[:1]
normal_samples = os.listdir(normal_dir)[:1]

print("Running Verification...\n")

if high_sugar_samples:
    test_prediction(os.path.join(high_sugar_dir, high_sugar_samples[0]), "Possible High Sugar Level")
else:
    print("No High Sugar samples found for testing.")

if normal_samples:4
    test_prediction(os.path.join(normal_dir, normal_samples[0]), "Normal")
else:
    print("No Normal samples found for testing.")
