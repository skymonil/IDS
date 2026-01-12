import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Load dataset
try:
    data = pd.read_csv("simple_ml_ids_dataset.csv")
except FileNotFoundError:
    print("Error: 'simple_ml_ids_dataset.csv' not found. Please ensure the file is in the same directory.")
    exit()

# Define the features we are using
feature_cols = ["duration", "failed_logins", "packet_rate"]

# Features and labels
X = data[feature_cols]
y = data["label"].map({"normal": 0, "attack": 1})

# Split data into training and testing sets (70% train, 30% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train ML model on training set
model = LogisticRegression()
model.fit(X_train, y_train)

# Evaluate model on test set
y_pred = model.predict(X_test)

# Calculate metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("--- Model Performance Evaluation ---")
print(f"Accuracy  : {accuracy:.2f}")
print(f"Precision : {precision:.2f}")
print(f"Recall    : {recall:.2f}")
print(f"F1-Score  : {f1:.2f}")

print("\n--- Network Intrusion Detection System ---")
print("Enter New Network Traffic Details:")

# Take user input with error handling
try:
    duration = float(input("Connection duration (seconds): "))
    failed_logins = int(input("Number of failed login attempts: "))
    packet_rate = float(input("Packet rate (packets/sec): "))

    # Prepare input for prediction as a DataFrame to avoid UserWarnings
    new_data_raw = [[duration, failed_logins, packet_rate]]
    new_traffic = pd.DataFrame(new_data_raw, columns=feature_cols)

    # Predict
    prediction = model.predict(new_traffic)

    # Output result
    if prediction[0] == 1:
        print("\n⚠️ Result: Intrusion Detected (ATTACK)")
    else:
        print("\n✅ Result: Traffic is NORMAL")

except ValueError:
    print("\n❌ Error: Please enter valid numeric values for the traffic details.")