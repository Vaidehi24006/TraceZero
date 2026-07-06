"""
====================================================
DLP Sensitive Detection Engine
====================================================
Loads the trained ML model and provides
hybrid detection using ML + Rule Engine.
"""

# ==========================================
# Import Libraries
# ==========================================

import re
import joblib
from pathlib import Path

print("Loading Detection Engine...")

# ==========================================
# Project Paths
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODELS_DIR = BASE_DIR / "models"

MODEL_PATH = MODELS_DIR / "nb_model.pkl"

VECTORIZER_PATH = MODELS_DIR / "vectorizer.pkl"

# ==========================================
# Load ML Model
# ==========================================

try:

    model = joblib.load(MODEL_PATH)

    print("✅ ML Model Loaded")

    vectorizer = joblib.load(VECTORIZER_PATH)

    print("✅ Vectorizer Loaded")

except Exception as e:

    raise RuntimeError(f"Failed to load ML resources: {e}")

print("🚀 Detection Engine Ready!")

# ==========================================
# Rule Engine
# ==========================================

RULE_PATTERNS = {

    "Password":
        r"(?i)(password|passwd|pwd)\s*[:=]\s*['\"]?.+['\"]?",

    "API Key":
        r"(?i)(api[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}['\"]?",

    "AWS Access Key":
        r"AKIA[0-9A-Z]{16}",

    "JWT Token":
        r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+",

    "Database URL":
        r"(jdbc:mysql|jdbc:postgresql|mongodb://|mysql://|postgresql://)",

    "Private Key":
        r"-----BEGIN (RSA|EC|OPENSSH|PRIVATE) KEY-----"

}


def rule_engine(text):

    matches = []

    for rule_name, pattern in RULE_PATTERNS.items():

        if re.search(pattern, text):

            matches.append(rule_name)

    return matches


print("✅ Rule Engine Loaded")

# ==========================================
# Hybrid Detection Engine
# ==========================================

def detect_sensitive_data(text):

    # -----------------------------
    # Rule Engine
    # -----------------------------

    matched_rules = rule_engine(text)

    # -----------------------------
    # ML Prediction
    # -----------------------------

    vector = vectorizer.transform([text])

    prediction = model.predict(vector)[0]

    confidence = model.predict_proba(vector).max() * 100

    # -----------------------------
    # Risk Score
    # -----------------------------

    risk_score = 0

    if prediction == 1:
        risk_score += 60

    risk_score += len(matched_rules) * 20

    risk_score = min(risk_score, 100)

    # -----------------------------
    # Return Analysis
    # -----------------------------

    return {

        "ml_prediction": prediction,

        "ml_confidence": round(confidence, 2),

        "rule_matches": matched_rules,

        "risk_score": risk_score,

        "prediction_label":
            "Source Code"
            if prediction == 1
            else "Normal Text"

    }


print("✅ Hybrid Detection Engine Loaded")

# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    sample = """
    password = "admin123"

    public class Hello {

        public static void main(String[] args){

            System.out.println("Hello");

        }

    }
    """

    result = detect_sensitive_data(sample)

    print("\n========== DLP RESULT ==========\n")

    for key, value in result.items():

        print(f"{key} : {value}")