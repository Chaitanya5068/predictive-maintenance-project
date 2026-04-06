# 🚀 AI-Powered Predictive Maintenance System (ANN + LSTM + Streamlit)

<p align="center">
  <img src="https://img.shields.io/badge/Machine%20Learning-ANN%20%7C%20LSTM-blueviolet?style=for-the-badge">
  <img src="https://img.shields.io/badge/Framework-Streamlit-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/Deep%20Learning-TensorFlow-red?style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge">
</p>

---

## 🌟 Project Overview

This project presents an **intelligent Predictive Maintenance System** built using **Machine Learning and Deep Learning techniques**.

The system automatically identifies whether the uploaded dataset is for:
- **Failure Classification**, or
- **Remaining Useful Life (RUL) Prediction**

Based on this detection, it trains:
- **ANN (Artificial Neural Network)** for static sensor data  
- **LSTM (Long Short-Term Memory)** for time-series data  

With optimization techniques like **Adam Optimizer** and **Early Stopping**, the system achieves strong performance with:
- High Recall  
- High R² Score  
- Low RMSE  

An interactive **Streamlit interface** enables dataset upload, model training, and real-time predictions.

---

## 🎯 Objective

✔ Predict machine failure (classification)  
✔ Estimate Remaining Useful Life (RUL) (regression)  
✔ Support ANN and LSTM models  
✔ Enable real-time predictions via web UI  

---

## 🏗️ System Architecture

![Flowchart](https://github.com/user-attachments/assets/e52089b4-b49d-4305-9122-de6b60345064)

### 🔍 Architecture Highlights

- Automatic dataset detection (AI4I / NASA C-MAPSS)  
- ANN model for classification tasks  
- LSTM model for regression tasks  
- Streamlit-based interactive interface  
- Real-time prediction system  

---

## 🧠 Core Features

### 🔹 Dataset Auto-Detection
- Detects dataset type automatically  
- Switches between classification and regression  

---

### 🔹 ANN Model (Failure Classification)
- Multi-layer neural network  
- Adam optimizer  
- Early stopping  

---

### 🔹 LSTM Model (RUL Prediction)
- Handles sequential data  
- Learns temporal patterns  
- Predicts Remaining Useful Life  

---

### 🔹 Interactive Web Interface (Streamlit)
- Upload dataset  
- Train model  
- Real-time prediction using sliders  

---

### 🔹 Performance Metrics

| Task | Metrics |
|------|--------|
| Classification | Accuracy, Precision, Recall |
| Regression | R² Score, RMSE |

---

## ⚙️ Technologies Used

| Category | Tools |
|----------|------|
| Machine Learning / Deep Learning | TensorFlow, Keras |
| Data Processing | pandas, numpy |
| Visualization | matplotlib, seaborn |
| Web Deployment | Streamlit |
| Optimization | Adam Optimizer |

---

## 📁 Project Structure

```bash
predictive-maintenance-project/
│
├── app.py             # Streamlit application (ANN + LSTM logic)
├── requirements.txt  # Dependencies
└── README.md         # Documentation

```

## 🔄 Workflow
```bash

User → Upload Dataset → Auto Detection
                          ↓
        ┌─────────────────────────────┐
        │   Classification → ANN      │
        │   Regression → LSTM         │
        └─────────────────────────────┘
                          ↓
                  Model Training
                          ↓
                Performance Metrics
                          ↓
               Real-Time Predictions
```

## 🚀 Getting Started
🔹 Clone Repository
```bash
git clone https://github.com/yourusername/predictive-maintenance-project
```

🔹 Navigate to Directory
```bash
cd predictive-maintenance-project
```

🔹 Create Virtual Environment
```bash
python -m venv venv
```

🔹 Activate Environment
```bash
Windows: .\venv\Scripts\activate
Linux/macOS: source venv/bin/activate
```

🔹 Install Dependencies
```bash
pip install -r requirements.txt
```

🔹 Run Application
```bash
streamlit run app.py
```

🌐 Application URL
```bash
http://localhost:8501
```
---
## ▶️ Usage


🔹 Step 1 — Upload Dataset
     AI4I 2020 dataset (CSV)
     NASA C-MAPSS dataset (TXT)

🔹 Step 2 — Train Model
Click Train Predictive Model (Auto-Detect)

System performs:

Dataset identification

Preprocessing

Model training (ANN / LSTM)

Performance evaluation

🔹 Step 3 — Real-Time Prediction
Adjust sliders (temperature, vibration, speed, load)

Click:

  Predict Failure Risk

  Predict RUL

Results are displayed instantly on the dashboard.

---

## 📊 Sample Inputs & Outputs

Upload: AI4I_2020.csv

Upload: C-MAPSS_TRAIN_FD001.txt

Adjust sensor values

View predicted failure probability or RUL

---
## 📜 License

This project is licensed under the MIT License — free to use, modify, and distribute with proper credit.

---

## 👨‍💻 Author

## Chaitanya Bhosale

🔗 GitHub: https://github.com/Chaitanya5068

🔗 LinkedIn: https://www.linkedin.com/in/chaitanya-bhosale

---
