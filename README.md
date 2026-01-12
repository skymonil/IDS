Machine Learning Intrusion Detection System (IDS)

A Python-based Intrusion Detection System that uses a Logistic Regression model to classify network traffic as "Normal" or an "Attack" based on connection duration, failed login attempts, and packet rates.

Features

Machine Learning Classification: Uses scikit-learn's Logistic Regression.

Data Evaluation: Automatically splits data into training and testing sets to calculate Accuracy, Precision, Recall, and F1-Score.

Interactive Interface: Allows users to input real-time network traffic details for instant classification.

Robust Error Handling: Handles missing datasets and invalid user inputs gracefully.

Prerequisites

Python 3.12+

pandas

scikit-learn

Setup Instructions

Create a Virtual Environment:

python -m venv venv


Activate the Environment:

Windows: .\venv\Scripts\activate

macOS/Linux: source venv/bin/activate

Install Dependencies:

pip install pandas scikit-learn


Dataset:
Ensure simple_ml_ids_dataset.csv is located in the root directory. The dataset should contain the columns: duration, failed_logins, packet_rate, and label.

Usage

Run the main script to evaluate the model and start the detection interface:

python model.py


Input Parameters

Connection duration: Total time of the connection in seconds.

Failed login attempts: Integer count of failed logins.

Packet rate: Number of packets transmitted per second.

Model Evaluation

The script outputs the following metrics upon execution:

Accuracy: Overall correctness of the model.

Precision: Accuracy of the "Attack" predictions.

Recall: Ability of the model to find all "Attack" instances.

F1-Score: The harmonic mean of Precision and Recall.

File Structure

ids_script.py: The main application logic.

simple_ml_ids_dataset.csv: Training and testing data.

.gitignore: Rules for ignoring unnecessary files (like venv/ and __pycache__/).

README.md: Project documentation.