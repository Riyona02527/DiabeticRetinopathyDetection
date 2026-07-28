# A PROJECT REPORT
ON

## AI BASED PREDICTION OF HIGH BLOOD SUGAR FROM EYE PHOTOGRAPHS

---

### ABSTRACT

Diabetes is one of the most widespread chronic diseases in the world, and early detection plays a critical role in preventing serious complications such as vision loss, nerve damage, kidney failure, and cardiovascular disorders. Traditional blood sugar testing methods are invasive, painful, and require laboratory equipment or needles, which makes many individuals hesitant to undergo regular screening. With the rise of artificial intelligence and advancements in medical imaging, researchers have discovered that the human eye—especially the retina—contains important visual indicators that reflect changes associated with high blood sugar levels. Subtle abnormalities such as blood vessel dilation, color variations, and early microvascular damage can often be detected in eye photographs before noticeable symptoms appear.

This project, titled “AI Based Prediction of High Blood Sugar From Eye Photographs”, proposes a simple, non-invasive early-screening system that uses artificial intelligence to analyze eye images and classify them as either Normal or Possible High Sugar Level. The system applies image preprocessing techniques such as green channel extraction and CLAHE contrast enhancement to highlight retinal structures, followed by a deep learning model trained using transfer learning to identify patterns associated with high glucose levels. A lightweight model like MobileNetV2 makes the solution efficient and suitable for deployment on everyday devices.

The project also includes a user-friendly web interface developed using Flask, enabling users to upload an eye photograph and instantly receive a prediction. Although this system is not intended to replace clinical diagnosis or laboratory testing, it serves as an accessible and painless preliminary screening tool that can encourage early detection and increase awareness. The solution is especially valuable for rural areas, health camps, and low-resource environments where regular medical testing may not be available. This project demonstrates the potential of AI-driven, non-invasive technologies to support healthcare by offering fast, low-cost, and widely accessible early-warning systems.

---

### TABLE OF CONTENTS

| CHAPTER No. | TITLE | PAGE No. |
| :--- | :--- | :--- |
| **1** | **INTRODUCTION** | **1** |
| 1.1 | Problem Statement | 1 |
| 1.2 | Existing System | 2 |
| 1.3 | Proposed System | 3 |
| 1.4 | Objective | 4 |
| **2** | **LITERATURE SURVEY** | **5** |
| **3** | **SOFTWARE REQUIREMENT ANALYSIS** | **8** |
| 3.1 | Programming Language | 8 |
| 3.2 | Libraries and Dependencies | 8 |
| **4** | **SYSTEM REQUIREMENT SPECIFICATION** | **10** |
| 4.1 | Functional Overview | 11 |
| 4.2 | Operating Environment | 12 |
| 4.3 | Functional Requirements | 12 |
| 4.4 | Non-functional Requirements | 13 |
| 4.5 | Performance Requirements | 13 |
| **5** | **SYSTEM DESIGN** | **14** |
| 5.1 | Architecture Diagram | 15 |
| 5.2 | Data Flow Diagram | 17 |
| 5.2.1 | Use Case Diagram | 18 |
| **6** | **SYSTEM IMPLEMENTATION** | **20** |
| 6.1 | Technology Used | 21 |
| 6.2 | Database Design | 21 |
| 6.3 | Interface Design | 22 |
| **7** | **TESTING** | **24** |
| 7.1 | Testing Strategies | 26 |
| 7.2 | Testing Cases | 28 |
| **8** | **RESULT AND DISCUSSIONS** | **31** |
| 8.1 | Landing Page | 32 |
| 8.2 | Prediction Result | 33 |
| **9** | **CONCLUSION AND FUTURE SCOPE** | **34** |
| | **REFERENCES** | **36** |

---

### CHAPTER 1
### INTRODUCTION

Diabetes is one of the most widespread chronic diseases affecting millions of people worldwide, and the number of patients continues to rise rapidly due to lifestyle changes, genetic factors, and unhealthy habits. High blood sugar, when not detected early, can lead to severe complications such as kidney damage, nerve damage, heart stroke, and vision loss (Diabetic Retinopathy). Despite the importance of early diagnosis, many individuals avoid frequent testing because current methods such as glucometers and laboratory blood tests require pricking the finger or drawing blood, which is painful, invasive, and sometimes costly.

Recent advancements in Artificial Intelligence (AI) and image processing have made it possible to use non-invasive methods for health prediction. The human eye is one of the best indicators of internal health, as changes in blood vessels and retinal tissues reflect early signs of high sugar levels. Deep learning models can analyze these patterns and identify abnormalities that may not be visible to the human eye. This project, titled “AI Based Prediction of High Blood Sugar From Eye Photographs,” aims to use simple eye images to predict possible high sugar levels in a fast, painless, and accessible way. Although it does not replace medical diagnosis, this system provides a useful early screening tool for awareness and preventive healthcare.

#### 1.1 Problem Statement
High blood sugar or hyperglycemia often goes undetected because most individuals avoid regular blood tests due to the invasive nature of existing methods and the need for medical facilities. Traditional testing techniques require blood samples through finger pricking or laboratory procedures, which can be uncomfortable and inconvenient for many people, especially those living in rural or low-resource areas. As a result, many individuals remain unaware of their diabetic condition until serious complications appear. Research shows that high blood sugar levels cause subtle changes in the eye, particularly in retinal blood vessels, which can be captured through simple eye photographs. However, there is currently no common, accessible, or non-invasive system that uses AI to analyze eye images and identify early signs of high sugar levels. Therefore, the key problem addressed in this project is the absence of an easy, painless, and cost-effective method to detect signs of high blood sugar using non-invasive eye photographs.

#### 1.2 Existing System
The current systems for detecting high blood sugar mainly rely on invasive methods such as glucometers and laboratory blood tests. Glucometers require finger pricking to obtain a drop of blood, which many people find uncomfortable or painful. Laboratory tests like FBS, RBS, and HbA1c provide accurate results but require visiting hospitals or diagnostic centers, trained technicians, and proper medical equipment, making them less convenient for frequent screening.

Advanced options such as Continuous Glucose Monitoring (CGM) devices offer continuous tracking but are expensive and require a sensor to be inserted under the skin. This makes CGM unsuitable for general public use, especially in rural or economically weaker areas. Retinal imaging systems used in eye hospitals can detect diabetic complications, but they require costly fundus cameras and specialists, which limits their use to advanced diagnosis rather than early sugar detection.

Overall, existing systems are invasive, costly, and difficult to access for many individuals. Because of these drawbacks, people often avoid regular testing, which leads to delayed diagnosis and higher risk of complications. This highlights the need for a non-invasive, simple, and affordable method to screen for high blood sugar using easily obtainable data such as eye photographs.

#### 1.3 Proposed System
The proposed system introduces a non-invasive, AI-driven method to predict possible high blood sugar levels using photographs of the retina. Unlike traditional methods that require blood samples, needles, or laboratory equipment, this system processes the eye image through advanced preprocessing techniques such as green channel extraction, CLAHE enhancement, and normalization to highlight retinal features that correlate with elevated glucose levels.

A deep learning model, trained on eye images, analyzes subtle patterns in the retina such as color changes, blood vessel variations, and microvascular abnormalities that typically occur when sugar levels are high. Users can upload an eye photograph through a user-friendly web interface, after which the model classifies the image as either "Normal" or "Possible High Sugar Level". The system aims to make early screening more accessible, especially in remote or resource-limited areas where people lack access to regular medical testing. By offering a painless, affordable, and fast method for preliminary detection, the proposed solution encourages individuals to monitor their health more frequently and seek medical advice when necessary.

#### 1.4 Objective
The main objective of this project is to develop a non-invasive, AI-based screening system capable of predicting possible high blood sugar levels using eye photographs. In addition to this primary goal, the project focuses on analyzing how retinal features reflect early signs of elevated glucose levels and applying suitable preprocessing techniques to enhance important visual patterns in the eye.

The system aims to train a deep learning model that can accurately classify eye images into normal and high-sugar risk categories, thereby offering an alternative to traditional invasive testing methods. Another important objective is to design a simple, user-friendly web interface that allows users to easily upload eye images and obtain predictions instantly, making the technology accessible even to non-technical users. The project also intends to support early health awareness, particularly for individuals who avoid blood tests or live in remote regions with limited medical facilities.

---

### CHAPTER 2
### LITERATURE SURVEY

**1. Deep learning for diabetic-retinopathy detection from fundus images — Gulshan et al. (2016)**
Gulshan and colleagues demonstrated one of the first large-scale successes of convolutional neural networks (CNNs) for automated detection of diabetic retinopathy from retinal fundus photographs. Using a very large, clinically labeled dataset, they trained a CNN to classify images for referable diabetic retinopathy and validated its performance against multiple ophthalmologists. The study showed that a carefully trained CNN could reach sensitivity and specificity comparable to that of expert graders, proving that deep learning can reliably identify subtle retinal lesions such as microaneurysms and hemorrhages. The work established key practices now standard in medical imaging — large annotated datasets, transfer learning, rigorous validation, and clinician comparison — and provides direct evidence that retinal photographs contain visually detectable signals of diabetes-related microvascular damage.

**2. Retinal images predict systemic biomarkers and cardiovascular risk — Poplin et al. (2018)**
Poplin et al. demonstrated that deep learning applied to retinal fundus photographs can predict a range of systemic health indicators beyond eye disease, including patient age, blood pressure, and some cardiovascular risk factors. Their neural networks learned complex, distributed features from retinal vasculature and tissue that correlated with systemic physiology. Although their primary aim was cardiovascular screening, the key implication is directly relevant here: retinal images encode signals about whole-body vascular health and metabolic status. This finding supports the hypothesis that features visible in eye photographs (vessel shape, calibre, color/contrast patterns) can be predictive of metabolic markers, and it motivates attempts to infer blood-glucose–related risk from retinal appearance.

**3. Preprocessing and vessel-enhancement methods improve detection sensitivity — (Selected Studies, 2017–2022)**
A number of methodological studies have shown that preprocessing steps dramatically improve model performance on retinal tasks. Common, effective techniques include extracting the green channel (which best highlights vasculature), applying CLAHE (Contrast Limited Adaptive Histogram Equalization) to boost local contrast, illumination normalization to reduce camera/lighting variation, and vessel segmentation. Comparative studies show that combining vessel enhancement with CNN training increases sensitivity to microvascular changes and reduces false positives due to lighting or pigmentation differences. For the high-blood-sugar prediction task, these preprocessing methods are especially important because the predictive signals are subtle.

**4. Lightweight models and mobile deployment for screening — Recent work on MobileNet / Quantized CNNs (2019–2023)**
Researchers working on point-of-care and large-scale screening emphasize the need for compact, efficient models that run on smartphones or resource-limited devices. Studies adapting MobileNet, EfficientNet-lite, and quantized/pruned CNNs show that, with transfer learning and careful preprocessing, these compact architectures can approach the accuracy of larger networks while requiring far fewer FLOPs and memory. For an early-warning high-sugar screening tool, such designs are critical — they allow wide deployment (health camps, rural clinics) and low-latency feedback.

---

### CHAPTER 3
### SOFTWARE REQUIREMENT ANALYSIS

The "AI Based Prediction of High Blood Sugar From Eye Photographs" system requires specific software and libraries to function effectively. Below are the details of the software requirements:

#### 3.1 Programming Language
**Python 3.10** is used as the primary programming language because it supports machine learning, deep learning, and image processing tasks efficiently. It offers a rich set of libraries suited for AI model development and deployment.

#### 3.2 Libraries and Dependencies
The project requires the following major libraries:
*   **TensorFlow 2.10+ / Keras**: For training and loading the deep learning model.
*   **OpenCV 4.7**: For image preprocessing and enhancement (Green channel extraction, CLAHE).
*   **NumPy 1.26**: For numerical operations and array management.
*   **Pillow (PIL)**: For reading image formats.
*   **Flask 2.3**: For creating the web interface and hosting the model.
*   **Werkzeug**: File handling support for Flask.
*   **Matplotlib**: For plotting training history and confusion matrices during development.

#### 3.3 IDE/Development Environment
The development is carried out using **Visual Studio Code (VS Code)**. It is chosen because it supports Python extensions, virtual environments, and debugging.

#### 3.4 Operating System
The system is developed and tested on **Windows 11 (64-bit)**. The project is OS-independent and can also run on Windows 10, Linux, and macOS.

#### 3.5 Browser Compatibility
The web application is compatible with commonly used updated browsers:
*   Google Chrome
*   Mozilla Firefox
*   Microsoft Edge

#### 3.6 Hardware Requirements
Minimum hardware needed:
*   **Processor**: Dual-core (Intel i3 or equivalent)
*   **RAM**: 4–8 GB
*   **Storage**: 5 GB free
*   **GPU**: Optional (useful for faster training but not required for prediction)

#### 3.7 Dataset
The dataset consists of eye photographs collected from open-source retinal image repositories (e.g., Kaggle Diabetic Retinopathy dataset). The images are categorized into "Normal" and "High Sugar Level" (Diabetic Retinopathy) classes. All images are preprocessed using resizing and contrast enhancement to ensure consistent model training.

#### 3.8 Model Storage
The trained model is saved in `.h5` or `.keras` format and stored in the project’s `model/` folder for easy loading during prediction.

#### 3.9 Web Application Framework
The project uses **Flask** to run the web app, upload images, load the model, and show results through a browser.

---

### CHAPTER 4
### SYSTEM REQUIREMENT SPECIFICATION

The System Requirements Specification (SRS) describes all the software, hardware, functional, and non-functional requirements needed for the AI-based prediction system to operate effectively.

#### 4.1 Functional Overview
*   **Image Input**: Users upload an eye photograph through the web interface for analysis.
*   **Image Preprocessing**: The system enhances the image using resizing, green-channel extraction, and CLAHE to highlight retinal features.
*   **AI Model Processing**: A trained deep learning model (MobileNet/CNN) analyzes the eye image to detect patterns related to high blood sugar.
*   **Prediction Output**: The system classifies the result as "Normal" or "Possible High Sugar Level" and displays it to the user.
*   **Result Visualization**: The web interface clearly shows the prediction along with basic information or warnings if needed.
*   **Error Handling**: The system checks image format, size, and quality, and provides user-friendly error messages for invalid uploads.

#### 4.2 Operating Environment
The system operates in a web-based environment, hosted locally or on a cloud server. It requires a Python runtime environment with necessary libraries installed.

#### 4.3 Functional Requirements
**4.3.1 Input Requirements:**
*   The system must accept an eye photograph uploaded by the user in formats like JPG, PNG, or JPEG.
*   The uploaded image should be clear and properly focused.

**4.3.2 Process Requirements:**
*   The system must preprocess the uploaded image using resizing (e.g., to 224x224 pixels), green-channel extraction, and contrast enhancement.
*   The AI model should analyze the processed image and classify it using the trained deep learning model.

**4.3.3 Output Requirements:**
*   The system should display whether the user is "Normal" or "Possible High Sugar Level".
*   The output must appear clearly on the web page after prediction.

#### 4.4 Non-Functional Requirements
*   **Performance**: The system must process the uploaded eye image and display the prediction result within 1–2 seconds.
*   **Reliability**: The system must produce consistent predictions when valid eye images are provided.
*   **Security**: User-uploaded images must not be stored permanently to ensure privacy.
*   **Scalability**: The web application should handle multiple users uploading images without performance issues.
*   **Maintainability**: The system should be easy to update with new models or improved preprocessing.

#### 4.5 Performance Requirements
The system must deliver quick and efficient performance. The uploaded eye image should be analyzed and classified within seconds. The AI model must maintain stable accuracy across different image qualities. The web interface should load quickly and remain responsive.

---

### CHAPTER 5
### SYSTEM DESIGN

The system design comprises three main components: input, processing, and output layers. The input layer allows users to upload retinal images. The processing layer leverages a pre-trained Deep Learning model (MobileNetV2) to analyze the images. The output layer displays the prediction.

#### 5.1 Architecture Diagram
The system is designed using a client-server architecture.

1.  **User Input**: Users upload an image via the Web Interface (HTML/CSS).
2.  **Web Server (Flask)**: Receives the image and passes it to the processing module.
3.  **Preprocessing Module**:
    *   Resizing
    *   Green Channel Extraction
    *   CLAHE (Contrast Limited Adaptive Histogram Equalization)
4.  **Inference Engine**: The pre-trained CNN model predicts the class.
5.  **Output**: The result is sent back to the user interface.

*(Note: In a real report, you would insert a diagram here showing User -> Web App -> Preprocessing -> Model -> Result)*

#### 5.2 Data Flow Diagram (DFD)
**Level 0: Context Diagram**
1.  **User**: Uploads Eye Image.
2.  **System**: Processes Image -> Predicts Condition.
3.  **Output**: Displays "Normal" or "High Sugar".

**Level 1: High-Level DFD**
1.  **Image Upload**: User selects file.
2.  **Validation**: System checks file type.
3.  **Preprocessing**: Image is converted to array, normalized, and enhanced.
4.  **Prediction**: Model generates probability score.
5.  **Result Generation**: Score is converted to class label.

#### 5.2.1 Use Case Diagram
**Actors**:
*   **User**: Uploads image, views result.
*   **System**: Validates image, processes image, predicts result.

**Use Cases**:
1.  **Upload Image**: User uploads a retina photo.
2.  **View Prediction**: User sees if the result is Normal or High Sugar.
3.  **Error Handling**: System shows error if image is invalid.

---

### CHAPTER 6
### SYSTEM IMPLEMENTATION

The implementation integrates Python, Flask, and TensorFlow to create a seamless solution.

#### 6.1 Technology Used
*   **Backend**: Python with Flask framework.
*   **Machine Learning**: TensorFlow/Keras for model training and inference.
*   **Image Processing**: OpenCV for manipulating retinal images.
*   **Frontend**: HTML5, CSS3 for a clean, responsive user interface.

#### 6.2 Database Design
For this version of the project, a traditional relational database is not strictly required as it is a prediction tool. However, if user history were to be stored:
*   **Users Table**: ID, Name, Age.
*   **Scans Table**: ScanID, UserID, ImagePath, PredictionResult, Timestamp.
*(Currently, the system operates in a stateless manner for privacy, processing images on-the-fly without permanent storage).*

#### 6.3 Interface Design
The interface is designed to be intuitive.
*   **HTML**: Structures the upload form and result display.
*   **CSS**: Styles the page for a professional medical look (clean whites, blues).
*   **Jinja2**: Used by Flask to dynamically insert the prediction result into the HTML page.

**Workflow**:
1.  User opens the home page.
2.  User clicks "Choose File" to select a retinal image.
3.  User clicks "Predict".
4.  The page reloads with the result displayed prominently.

---

### CHAPTER 7
### TESTING

Testing ensures that the system functions correctly and provides accurate recommendations.

#### 7.1 Testing Strategies
*   **Unit Testing**: Testing individual functions like `preprocess_image()` to ensure they return the correct array shape and values.
*   **Integration Testing**: Verifying that the Flask app correctly loads the trained model and that the image passes from the frontend to the model and back.
*   **Functional Testing**: Uploading known "Normal" and "High Sugar" images to verify the model outputs the correct classification.
*   **Performance Testing**: Measuring the time taken from upload to result display (Target: < 2 seconds).

#### 7.2 Test Cases

| Test Case ID | Test Objective | Test Steps | Expected Result |
| :--- | :--- | :--- | :--- |
| **TC-01** | Verify Image Upload | 1. Open App<br>2. Select JPG file<br>3. Click Predict | File is accepted and processed. |
| **TC-02** | Verify Invalid File | 1. Open App<br>2. Select PDF file<br>3. Click Predict | Error message: "Invalid file format". |
| **TC-03** | Verify Normal Prediction | 1. Upload known normal retina image<br>2. Click Predict | Result: "Normal". |
| **TC-04** | Verify High Sugar Prediction | 1. Upload known DR retina image<br>2. Click Predict | Result: "Possible High Sugar Level". |
| **TC-05** | Verify Response Time | 1. Upload image<br>2. Measure time | Result appears in < 2 seconds. |

---

### CHAPTER 8
### RESULT AND DISCUSSIONS

#### 8.1 Landing Page
The landing page is designed to be simple and clean. It features a clear title "AI Based High Blood Sugar Prediction" and a central upload area. Instructions are provided to guide the user to upload a clear image of the retina.

#### 8.2 Prediction Result
Upon uploading an image, the system processes it and displays the result.
*   **Case 1: Normal**: The system displays "Prediction: Normal" in green, indicating no signs of high blood sugar related damage were found.
*   **Case 2: High Sugar**: The system displays "Prediction: Possible High Sugar Level" in red, advising the user to consult a doctor for further clinical testing.

*(In a full report, you would paste screenshots of your actual web app here).*

---

### CHAPTER 9
### CONCLUSION AND FUTURE SCOPE

#### Conclusion
The "AI Based Prediction of High Blood Sugar From Eye Photographs" system effectively leverages deep learning to provide a non-invasive, accessible screening tool. By analyzing retinal images, the system can identify potential signs of high blood sugar, offering a painless alternative to frequent blood testing. With a user-friendly web interface and efficient processing, it serves as a valuable tool for early detection and awareness, particularly in underserved communities.

#### Future Scope
While the current system is effective for screening, there are several avenues for future improvement:
1.  **Add More Options**: We plan to expand the system to detect other eye-related conditions such as Glaucoma and Cataracts from the same images, making it a comprehensive eye-health screening tool.
2.  **Mobile Application**: Developing a native mobile app (Android/iOS) to allow users to take photos directly with their phone cameras (with suitable lens attachments) and get instant results.
3.  **Real-time Cloud Integration**: Storing user history and trends over time to track the progression of the condition.
4.  **Doctor Connect**: Adding a feature to directly connect users with ophthalmologists if a high-risk result is detected.
5.  **Improved Accuracy**: Incorporating larger and more diverse datasets to further improve the model's sensitivity and specificity across different demographics.

---

### REFERENCES

1.  Gulshan, V., et al. (2016). "Development and Validation of a Deep Learning Algorithm for Detection of Diabetic Retinopathy in Retinal Fundus Photographs." *JAMA*.
2.  Poplin, R., et al. (2018). "Prediction of cardiovascular risk factors from retinal fundus photographs via deep learning." *Nature Biomedical Engineering*.
3.  Kaggle Diabetic Retinopathy Detection Dataset. [Online]. Available: https://www.kaggle.com/c/diabetic-retinopathy-detection
4.  TensorFlow Documentation. [Online]. Available: https://www.tensorflow.org/
5.  Flask Documentation. [Online]. Available: https://flask.palletsprojects.com/
6.  OpenCV Documentation. [Online]. Available: https://opencv.org/
