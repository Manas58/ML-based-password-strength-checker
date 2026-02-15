'''
This file will:
• read weak passwords
• read strong passwords
• extract features
• assign labels
• save dataset.csv
'''

import os
import pandas as pd
from features.feature_extractor import extract_features


BASE = os.path.dirname(__file__)

WEAK_FILE = os.path.join(BASE, "..", "raw", "weak_pass.txt")
STRONG_FILE = os.path.join(BASE, "..", "raw", "strong_pass.txt")

OUTPUT = os.path.join(BASE, "dataset.csv")


def load_passwords(file, label):
    data = []

    with open(file, "r") as f:
        for line in f:
            password = line.strip()
            features = extract_features(password)
            features["password"] = password
            features["label"] = label
            data.append(features)

    return data


def build():
    weak = load_passwords(WEAK_FILE, 0)
    strong = load_passwords(STRONG_FILE, 1)

    df = pd.DataFrame(weak + strong)
    df.to_csv(OUTPUT, index=False)

    print("Dataset saved:", OUTPUT)


if __name__ == "__main__":
    build()