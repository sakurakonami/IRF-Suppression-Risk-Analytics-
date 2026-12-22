import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, classification_report
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / 'processed'
OUTPUTS_DIR = PROJECT_ROOT / 'outputs'
OUTPUTS_DIR.mkdir(exist_ok=True)

# Use only raw performance measures — no derived scores, no benchmark flags
SAFE_FEATURES = [
    'pressure_ulcer_sir',
    'falls_major_injury_sir',
    'dtc_rs_rate_pct',
    'ppr_obs_rate_pct',
]

df = pd.read_csv(PROCESSED_DIR / 'model_input.csv')
X = df[SAFE_FEATURES].fillna(0)
y = df['high_risk']

print("Using features:", SAFE_FEATURES)
print("Class balance:\n", y.value_counts())

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

lr = LogisticRegression(class_weight='balanced', max_iter=1000)
lr.fit(X_train, y_train)
lr_prob = lr.predict_proba(X_test)[:, 1]
print("Logistic Regression AUC:", round(roc_auc_score(y_test, lr_prob), 3))

rf = RandomForestClassifier(n_estimators=200, class_weight='balanced', random_state=42)
rf.fit(X_train, y_train)
rf_prob = rf.predict_proba(X_test)[:, 1]
print("Random Forest AUC:", round(roc_auc_score(y_test, rf_prob), 3))

cv = cross_val_score(rf, X, y, cv=5, scoring='roc_auc')
print("RF 5-fold CV AUC:", round(cv.mean(), 3), "+/-", round(cv.std(), 3))

joblib.dump(rf, OUTPUTS_DIR / 'model.pkl')

with open(OUTPUTS_DIR / 'model_report.txt', 'w') as f:
    f.write(f"Features: {SAFE_FEATURES}\n\n")
    f.write(f"RF AUC: {roc_auc_score(y_test, rf_prob):.4f}\n")
    f.write(f"CV AUC: {cv.mean():.4f} +/- {cv.std():.4f}\n\n")
    f.write(classification_report(y_test, rf.predict(X_test)))

print("Model saved to outputs/model.pkl")