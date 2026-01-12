# Machine Learning–Based Intrusion Detection System (ML-IDS)

## 📌 Overview
This project demonstrates a **simplified Machine Learning–based Intrusion Detection System (IDS)** created for academic purposes under the subject **Information Security**.

The goal of this project is to show **how Machine Learning can be used to classify network traffic as normal or malicious** using basic features and a lightweight ML algorithm.

This is a **conceptual and educational demonstration**, not a production-ready IDS.

---

## 🎯 Objectives
- To understand the role of Machine Learning in Intrusion Detection
- To demonstrate how network traffic can be classified using ML
- To evaluate IDS performance using standard metrics
- To simulate intrusion detection using user-provided traffic inputs

---

## 🧠 Approach
The system follows a simple ML-IDS workflow:

Dataset → Feature Selection → Model Training → Evaluation → Prediction


- Historical traffic data is used to train the ML model
- The model learns patterns of normal and attack traffic
- New traffic inputs are classified as **NORMAL** or **ATTACK**

---

## 📊 Dataset Description
The dataset used is a **small, synthetic CSV file** created for demonstration.

### Features Used:
| Feature | Description |
|------|------------|
| duration | Connection duration in seconds |
| failed_logins | Number of failed login attempts |
| packet_rate | Packets sent per second |
| label | Traffic type (normal / attack) |

📌 These features represent common indicators used in intrusion detection systems.

---

## 🤖 Machine Learning Algorithm
**Logistic Regression** is used for this project.

### Why Logistic Regression?
- Suitable for binary classification (normal vs attack)
- Simple and interpretable
- Works well with small datasets
- Low computational cost
- Commonly used as a baseline in IDS research

---

## 📈 Performance Evaluation
The model is evaluated using standard classification metrics:

- **Accuracy** – Overall correctness
- **Precision** – Reliability of intrusion alerts
- **Recall** – Ability to detect actual attacks
- **F1-Score** – Balance between precision and recall

These metrics are widely used in **Intrusion Detection Systems** to assess detection effectiveness.

---

## 🖥️ How the System Works
1. Load and preprocess the dataset
2. Split data into training and testing sets
3. Train the Logistic Regression model
4. Evaluate model performance
5. Accept new traffic parameters as user input
6. Predict whether the traffic is normal or an intrusion

---

## 🚀 How to Run the Project

### Prerequisites
- Python 3.x
- Required libraries:
  ```bash
  pip install pandas scikit-learn

Steps
Place simple_ml_ids_dataset.csv in the same directory as the Python script

Run the script:
python model.py
Enter network traffic details when prompted

View the intrusion detection result

⚠️ Important Note

This project is a conceptual demonstration created for academic presentation purposes.

It does not analyze real-time network packets

It does not replace real-world IDS solutions

Real IDS systems use large datasets, streaming traffic, and advanced models