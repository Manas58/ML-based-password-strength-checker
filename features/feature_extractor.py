import string
from features.entropy_calculator import calculate_entropy


def extract_features(password):
    features = {}

    features["length"] = len(password)
    features["lowercase"] = sum(1 for c in password if c.islower())
    features["uppercase"] = sum(1 for c in password if c.isupper())
    features["digits"] = sum(1 for c in password if c.isdigit())
    features["special"] = sum(1 for c in password if c in string.punctuation)
    features["entropy"] = calculate_entropy(password)
    features["has_lower"] = int(features["lowercase"] > 0)
    features["has_upper"] = int(features["uppercase"] > 0)
    features["has_digit"] = int(features["digits"] > 0)
    features["has_special"] = int(features["special"] > 0)

    return features


def features_to_vector(features):

    return [
        features["length"],
        features["lowercase"],
        features["uppercase"],
        features["digits"],
        features["special"],
        features["entropy"],
        features["has_lower"],
        features["has_upper"],
        features["has_digit"],
        features["has_special"]
    ]