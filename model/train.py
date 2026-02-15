'''
It will:
Load dataset.csv
Extract feature columns
Train Random Forest model
Save trained model as:
'''

import os
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


BASE_DIR = os.path.dirname(__file__)

DATASET_PATH = os.path.join(
    BASE_DIR,
    "..",
    "data",
    "processed",
    "dataset.csv"
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "password_model.pkl"
)


def train():
    print("Loading dataset...")

    df = pd.read_csv(DATASET_PATH)

    # Features to use
    X = df[
        [
            "length",
            "lowercase",
            "uppercase",
            "digits",
            "special",
            "entropy",
            "has_lower",
            "has_upper",
            "has_digit",
            "has_special"
        ]
    ]

    # Labels
    y = df["label"]

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    print("Training model...")

    model = RandomForestClassifier(
        n_estimators=100, #100 decision trees
        random_state=42   #for reproducibility
    )

    #high entropy → strong
    #low entropy → weak
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)

    #accuracy range = (0 -> 1)
    accuracy = accuracy_score(y_test, y_pred)

    print("Accuracy:", accuracy)

    # Save model to given path  
    joblib.dump(model, MODEL_PATH)

    print("Model saved:", MODEL_PATH)


if __name__ == "__main__":
    train()

'''
Why Random Forest:

• handles non-linear patterns
• handles mixed features well
• high accuracy
• fast prediction
• robust to noise
• works great for tabular data

'''