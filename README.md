# Diabetic Retinopathy Detection Using Neural Network

This project detects Diabetic Retinopathy from retinal fundus images using
Neural Networks. Diabetic Retinopathy is a diabetes complication that can
cause vision loss if not detected early. The system helps in early diagnosis
using deep learning techniques.

---

## Technologies Used
- Python
- TensorFlow / Keras
- NumPy
- Pandas
- OpenCV
- Matplotlib
- Flask (optional – for web interface)

---

## Dataset
- Retinal fundus images dataset
- Images labeled into classes:
  - No Diabetic Retinopathy
  - Mild
  - Moderate
  - Severe
  - Proliferative Diabetic Retinopathy

Dataset source examples:
- Kaggle Diabetic Retinopathy Dataset
- APTOS 2019 Blindness Detection

---

## Model Used
- Convolutional Neural Network (CNN)
- Image preprocessing:
  - Resizing
  - Normalization
  - Data augmentation
- Model trained to classify retinal images into severity levels

---

## How to Run the Project

### 1. Install Dependencies
```bash
pip install -r requirements.txt
