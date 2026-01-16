import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.metrics import classification_report
import joblib

# =====================
# LOAD DATA
# =====================
train = pd.read_csv("data/splits/train.csv")
test  = pd.read_csv("data/splits/test.csv")

LABELS = [
    "M1","M2","M3","M4","M5","M6",
    "M7","M8","M9","M10","M11","M12"
]

# =====================
# VECTORIZE TEXT
# =====================
vectorizer = TfidfVectorizer(
    ngram_range=(1,3),      # improved
    max_features=30000,
    min_df=2
)

X_train = vectorizer.fit_transform(train["text"])
X_test  = vectorizer.transform(test["text"])

y_train = train[LABELS]
y_test  = test[LABELS]

# =====================
# MODEL
# =====================
model = OneVsRestClassifier(
    LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    )
)

# =====================
# TRAIN
# =====================
model.fit(X_train, y_train)

# =====================
# PROBABILITY PREDICTION
# =====================
y_prob = model.predict_proba(X_test)

# Per-label thresholds
thresholds = {
    "M1": 0.5,
    "M2": 0.5,
    "M6": 0.5,
    "M10": 0.5,
    "M11": 0.5,

    "M3": 0.3,
    "M4": 0.3,
    "M7": 0.3,
    "M9": 0.3,
    "M12": 0.3,

    "M5": 0.25,
    "M8": 0.25
}

# Apply thresholds
y_pred = np.zeros_like(y_prob)

for i, label in enumerate(LABELS):
    y_pred[:, i] = (y_prob[:, i] >= thresholds[label]).astype(int)

# =====================
# EVALUATION
# =====================
report = classification_report(y_test, y_pred, target_names=LABELS)
print(report)

with open("experiments/baseline_v1/baseline_v1_results.txt", "w") as f:
    f.write(report)

# =====================
# SAVE MODEL + VECTORIZER
# =====================
joblib.dump(model, "experiments/baseline_v1/model.pkl")
joblib.dump(vectorizer, "experiments/baseline_v1/vectorizer.pkl")

# =====================
# SAVE PROBABILITIES
# =====================
prob_df = pd.DataFrame(y_prob, columns=LABELS)
prob_df.to_csv(
    "experiments/baseline_v1/prediction_probs.csv",
    index=False
)
report = classification_report(y_test, y_pred)

with open("baseline_v1_results.txt", "w") as f:
    f.write(report)

print(report)
