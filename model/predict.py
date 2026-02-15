# from features.feature_extractor import extract_features
# from utils.pattern_detector import is_common, has_repetition, has_sequence
# from utils.crack_time_estimator import estimate_crack_time


# def calculate_score(password):
#     features = extract_features(password)

#     score = 0

#     length = features["length"]
#     entropy = features["entropy"]

#     # length scoring
#     if length >= 16:
#         score += 25
#     elif length >= 12:
#         score += 18
#     elif length >= 8:
#         score += 10
#     else:
#         score += 3

#     # character variety
#     score += features["has_lower"] * 8
#     score += features["has_upper"] * 10
#     score += features["has_digit"] * 10
#     score += features["has_special"] * 15

#     # entropy scoring
#     if entropy > 70:
#         score += 25
#     elif entropy > 50:
#         score += 18
#     elif entropy > 30:
#         score += 10
#     else:
#         score += 5

#     # penalties
#     if is_common(password):
#         score -= 40

#     if has_repetition(password):
#         score -= 15

#     if has_sequence(password):
#         score -= 15

#     score = max(score, 0) #round to 0 if negative 
#     score = min(score, 100) #round to 100 if above 100, if negative we already rounded to 0

#     return score, entropy


# def classify(score):
#     if score < 40:
#         return "Weak"
#     elif score < 70:
#         return "Medium"
#     else:
#         return "Strong"


# def predict_strength(password):

#     score, entropy = calculate_score(password)

#     strength = classify(score)

#     crack_time = estimate_crack_time(entropy)

#     return {
#         "password": password,
#         "score": score,
#         "entropy": entropy,
#         "strength": strength,
#         "crack_time": crack_time
#     }

'''
Add ML model to predict password strength based on features extracted from the password.
The ML model will be trained on a dataset of weak and strong passwords, and will learn to predict the strength of new passwords based on their features.
'''
import os
import joblib

from features.feature_extractor import extract_features, features_to_vector
from utils.crack_time_estimator import estimate_crack_time
from utils.pattern_detector import is_common, has_repetition, has_sequence


# Load ML model
BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "password_model.pkl"
)

model = joblib.load(MODEL_PATH)


# Rule-based scoring (secondary system)
def rule_score(password, features):
    score = 0

    length = features["length"]
    entropy = features["entropy"]

    # length scoring
    if length >= 16:
        score += 25
    elif length >= 12:
        score += 18
    elif length >= 8:
        score += 10
    else:
        score += 3

    # variety scoring
    score += features["has_lower"] * 8
    score += features["has_upper"] * 10
    score += features["has_digit"] * 10
    score += features["has_special"] * 15

    # entropy scoring
    if entropy > 70:
        score += 25
    elif entropy > 50:
        score += 18
    elif entropy > 30:
        score += 10
    else:
        score += 5

    # penalties
    if is_common(password):
        score -= 40
    if has_repetition(password):
        score -= 15
    if has_sequence(password):
        score -= 15

    score = max(score, 0)

    return min(score, 100)


# ML scoring (primary system)
def ml_score(features):

    vector = features_to_vector(features)
    probability = model.predict_proba([vector])[0][1] #returns probability of being strong (class 1)
    score = int(probability * 100)

    return score


# Combine ML + Rule score
def combined_score(password, features):
    r_score = rule_score(password, features)
    m_score = ml_score(features)
    final = int(0.6 * m_score + 0.4 * r_score)

    return final


# classify
def classify(score):
    if score < 40:
        return "Weak"
    elif score < 70:
        return "Medium"
    else:
        return "Strong"


# Main function
def predict_strength(password):
    features = extract_features(password)
    score = combined_score(password, features)
    entropy = features["entropy"]
    crack_time = estimate_crack_time(entropy)
    strength = classify(score)

    return {
        "password": password,
        "score": score,
        "entropy": entropy,
        "crack_time": crack_time,
        "strength": strength
    }