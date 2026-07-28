from flask import Flask, render_template, request
import cv2
import numpy as np
import os
from tensorflow.keras.models import load_model

app = Flask(__name__)
model = load_model("../model/diabetic_model.h5")

def predict_eye(path):
    img = cv2.imread(path)
    if img is None:
        return "Error: Cannot read image"
    
    # Preprocessing (Must match training)
    green = img[:,:,1]
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(green)
    enhanced = cv2.resize(enhanced, (224,224))
    enhanced = enhanced.astype("float32") / 255.0
    enhanced = np.expand_dims(enhanced, axis=-1)
    enhanced = np.repeat(enhanced, 3, axis=-1)
    
    img = np.expand_dims(enhanced, axis=0)
    prediction = model.predict(img)[0][0]
    
    # Logic: < 0.5 is High Sugar (Class 0), >= 0.5 is Normal (Class 1)
    return "Possible High Sugar Level" if prediction < 0.5 else "Normal"

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        file = request.files["image"]
        filepath = "static/uploaded.png"
        file.save(filepath)
        result = predict_eye(filepath)
    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run(debug=True)
