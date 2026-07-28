import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.optimizers import Adam
import cv2
import numpy as np
import os

# ----------------------------
# Preprocessing Function
# ----------------------------
def preprocess_image(path):
    img = cv2.imread(path)
    if img is None:
        return None
    
    # Use GREEN channel (best for retina)
    green = img[:,:,1]

    # Apply CLAHE (Enhance blood vessels)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(green)

    # Resize + normalize
    enhanced = cv2.resize(enhanced, (224,224))
    enhanced = enhanced.astype("float32") / 255.0

    # Convert 1 channel → 3 channels
    enhanced = np.expand_dims(enhanced, axis=-1)
    enhanced = np.repeat(enhanced, 3, axis=-1)

    return enhanced

# Keras wrapper
def preprocess_array(img):
    temp = "temp.jpg"
    cv2.imwrite(temp, img)
    return preprocess_image(temp)

# ----------------------------
# Dataset
# ----------------------------
train_path = "dataset/train"
test_path  = "dataset/test"

datagen = ImageDataGenerator(
    preprocessing_function=lambda x: preprocess_array(x),
    rotation_range=20,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode="nearest"
)

train_set = datagen.flow_from_directory(
    train_path,
    target_size=(224,224),
    batch_size=8,
    class_mode="binary"
)
print("Class Indices:", train_set.class_indices)

test_set = datagen.flow_from_directory(
    test_path,
    target_size=(224,224),
    batch_size=8,
    class_mode="binary"
)

# ----------------------------
# Model
# ----------------------------
base = MobileNetV2(weights="imagenet", include_top=False, input_shape=(224,224,3))

# Unfreeze the last block of the base model for fine-tuning
base.trainable = True
for layer in base.layers[:-20]:
    layer.trainable = False

x = GlobalAveragePooling2D()(base.output)
x = tf.keras.layers.Dropout(0.5)(x)
out = Dense(1, activation="sigmoid")(x)

model = Model(inputs=base.input, outputs=out)

# Use a lower learning rate for fine-tuning
model.compile(optimizer=Adam(1e-4), loss="binary_crossentropy", metrics=["accuracy"])

# ----------------------------
# Train
# ----------------------------
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint

os.makedirs("model", exist_ok=True)

callbacks = [
    EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True, verbose=1),
    ReduceLROnPlateau(monitor='val_loss', factor=0.2, patience=3, min_lr=1e-6, verbose=1),
    ModelCheckpoint("model/diabetic_model.h5", monitor='val_accuracy', save_best_only=True, verbose=1)
]

history = model.fit(
    train_set, 
    validation_data=test_set, 
    epochs=30, 
    callbacks=callbacks
)

print("MODEL SAVED SUCCESSFULLY (Best model saved via checkpoint)")
