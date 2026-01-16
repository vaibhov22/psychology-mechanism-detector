import joblib
import pandas as pd
from src.loop_engine import loop_engine
from src.technique_engine import technique_engine

# -----------------------------
# LOAD MODEL + VECTORIZER
# -----------------------------
model = joblib.load("experiments/baseline_v1/model.pkl")
vectorizer = joblib.load("experiments/baseline_v1/vectorizer.pkl")

LABELS = [
    "M1","M2","M3","M4","M5","M6",
    "M7","M8","M9","M10","M11","M12"
]

# -----------------------------
# MAIN PIPELINE FUNCTION
# -----------------------------
def run_pipeline(text):
    # 1. Vectorize
    X = vectorizer.transform([text])

    # 2. Predict probabilities
    probs = model.predict_proba(X)[0]

    # 3. Convert to dict
    mech_probs = dict(zip(LABELS, probs))

    # 4. Decide actions
    actions = loop_engine(mech_probs)

    # 5. Generate responses
    responses = technique_engine(actions)

    return {
        "mechanism_probabilities": mech_probs,
        "actions": actions,
        "responses": responses
    }
