import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

"""
This file is for evaluation after you manually label predictions.

Create a CSV file named:
outputs/evaluation_labels.csv

Required columns:
actual,predicted

Example:
actual,predicted
Correct Posture,Correct Posture
Incorrect Posture,Correct Posture
Incorrect Posture,Incorrect Posture
"""

def main():
    file_path = "outputs/evaluation_labels.csv"

    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print("File not found:", file_path)
        print("Create the file first using the format shown in this script.")
        return

    y_true = df["actual"]
    y_pred = df["predicted"]

    print("Accuracy:", accuracy_score(y_true, y_pred))
    print("Precision:", precision_score(y_true, y_pred, average="weighted", zero_division=0))
    print("Recall:", recall_score(y_true, y_pred, average="weighted", zero_division=0))
    print("F1-Score:", f1_score(y_true, y_pred, average="weighted", zero_division=0))
    print("\nClassification Report:\n")
    print(classification_report(y_true, y_pred, zero_division=0))


if __name__ == "__main__":
    main()
