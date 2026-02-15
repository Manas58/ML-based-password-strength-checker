# 🔐 Password Strength Checker (ML-Powered)

A modern Password Strength Checker built using **Machine Learning, Flask, and a Web Interface**.  
It analyzes passwords using entropy, pattern detection, and a trained ML model to provide an accurate strength score and crack time estimate.

---

## 🚀 Features

- ✅ Machine Learning-based strength prediction (Random Forest)
- ✅ Entropy calculation (Shannon entropy)
- ✅ Pattern detection:
  - Common passwords
  - Sequential characters
  - Repetition patterns
- ✅ Crack time estimation
- ✅ Hybrid scoring system (ML + rule-based)
- ✅ Modern GUI with:
  - Dark mode toggle
  - Password visibility toggle
  - Strength meter bar
  - Color-coded strength feedback
- ✅ Secure backend validation

---

## 🧠 How It Works
```bash
Password → Feature Extraction → ML Model → Rule Engine → Final Score → Strength Classification → Crack Time Estimate
```

### Features extracted:

- Length
- Uppercase letters
- Lowercase letters
- Digits
- Special characters
- Entropy
- Character diversity

---

## 🏗️ Project Structure
```bash
password_strength_checker/
│
├── app.py                  # Flask backend
├── requirements.txt
├── README.md
│
├── model/
│ ├── train.py              # Train ML model
│ ├── predict.py            # Prediction engine
│ └── password_model.pkl
│
├── features/
│ ├── feature_extractor.py
│ └── entropy_calculator.py
│
├── utils/
│ ├── pattern_detector.py
│ ├── crack_time_estimator.py
│ └── password_generator.py
│
├── data/
│ ├── raw/
│ └── processed/
│
├── gui/
│ ├── templates/
│ │ └── index.html
│ └── static/
│   ├── css/
│   └── js/
│
└── tests/
```

---

## ⚙️ Installation

### 1. Clone repository
```bash
git clone https://github.com/Manas58/ML-based-password-strength-checker.git
cd password-strength-checker
```


### 2. Create virtual environment

Linux / WSL:
```bash
python -m venv pass-checker
source pass-checker/bin/activate
```

Windows:
```bash
pass-checker\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Train ML model
```bash
python -m model.train
```

### 5. Run application
```bash
python app.py
```

---

## 🧪 Example Output

| Password | Score | Strength | Crack Time |
|--------|------|---------|------------|
| 12345 | 3 | Weak | Instant |
| BlueSky99 | 56 | Medium | Hours |
| PythonLab@2026 | 86 | Strong | Millions of years |

---

## 🤖 Machine Learning Details

Algorithm used:
Random Forest Classifier

Features used:
length
lowercase
uppercase
digits
special characters
entropy
character diversity


---

## 🧰 Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML / CSS / JavaScript
- Machine Learning

---

## 👨‍💻 Author

Manas Gupta  

---

## 📜 License

Educational project.