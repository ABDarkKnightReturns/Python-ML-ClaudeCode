"""
==============================================
  Student Performance Predictor
  Using Scikit-learn, XGBoost, Pandas, Numpy, Matplotlib
  Developed using Claude Code + Anaconda (Vibe_Coding env)
==============================================
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix
)
from xgboost import XGBClassifier
import warnings
warnings.filterwarnings('ignore')
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ── 1. Generate Sample Dataset ─────────────────────────────────────────────────
print("=" * 55)
print("   Student Performance Predictor")
print("=" * 55)

np.random.seed(42)
n_students = 500

data = {
    "study_hours":     np.round(np.random.uniform(1, 10, n_students), 1),
    "attendance_pct":  np.round(np.random.uniform(50, 100, n_students), 1),
    "prev_score":      np.round(np.random.uniform(40, 100, n_students), 1),
    "sleep_hours":     np.round(np.random.uniform(4, 9, n_students), 1),
    "assignments_done":np.random.randint(0, 11, n_students),
}

df = pd.DataFrame(data)

# Target: Pass (1) or Fail (0) based on weighted score
score = (
    df["study_hours"]      * 3.0 +
    df["attendance_pct"]   * 0.3 +
    df["prev_score"]       * 0.5 +
    df["sleep_hours"]      * 1.5 +
    df["assignments_done"] * 2.0 +
    np.random.normal(0, 5, n_students)   # noise
)
df["result"] = (score > score.median()).astype(int)

# ── 2. Exploratory Data Analysis ──────────────────────────────────────────────
print("\n[Dataset Overview]")
print("-" * 40)
print(f"  Total Students : {len(df)}")
print(f"  Features       : {list(df.columns[:-1])}")
print(f"  Pass           : {df['result'].sum()} ({df['result'].mean()*100:.1f}%)")
print(f"  Fail           : {(df['result']==0).sum()} ({(df['result']==0).mean()*100:.1f}%)")
print("\n[First 5 Rows]")
print(df.head().to_string(index=False))

print("\n[Statistical Summary]")
print(df.describe().round(2).to_string())

# ── 3. Feature / Label Split ──────────────────────────────────────────────────
X = df.drop("result", axis=1)
y = df["result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

print(f"\n[Train/Test Split]: {len(X_train)} train | {len(X_test)} test")

# ── 4. Train Three Models ──────────────────────────────────────────────────────
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Random Forest":       RandomForestClassifier(n_estimators=100, random_state=42),
    "XGBoost":             XGBClassifier(n_estimators=100, random_state=42,
                                         eval_metric='logloss'),
}

results = {}
print("\n[Training Models...]")
print("-" * 40)

for name, model in models.items():
    if name == "Logistic Regression":
        model.fit(X_train_sc, y_train)
        preds = model.predict(X_test_sc)
    else:
        model.fit(X_train, y_train)
        preds = model.predict(X_test)

    acc = accuracy_score(y_test, preds)
    results[name] = {"model": model, "preds": preds, "accuracy": acc}
    print(f"  OK  {name:<25} Accuracy: {acc*100:.2f}%")

# ── 5. Best Model Details ──────────────────────────────────────────────────────
best_name = max(results, key=lambda k: results[k]["accuracy"])
best      = results[best_name]

print(f"\n[Best Model]: {best_name}  ({best['accuracy']*100:.2f}%)")
print("\n📄  Classification Report:")
print(classification_report(y_test, best["preds"],
                             target_names=["Fail", "Pass"]))

# ── 6. Feature Importance (Random Forest) ─────────────────────────────────────
rf_model      = results["Random Forest"]["model"]
importances   = rf_model.feature_importances_
feature_names = X.columns.tolist()

# ── 7. Visualisations ─────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Student Performance Predictor — Results", fontsize=15, fontweight="bold")

# (a) Model Accuracy Comparison
ax = axes[0, 0]
names  = list(results.keys())
accs   = [results[n]["accuracy"] * 100 for n in names]
colors = ["#4C72B0", "#55A868", "#C44E52"]
bars   = ax.bar(names, accs, color=colors, edgecolor="white", linewidth=1.2)
ax.set_ylim(0, 110)
ax.set_title("Model Accuracy Comparison", fontweight="bold")
ax.set_ylabel("Accuracy (%)")
for bar, acc in zip(bars, accs):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f"{acc:.1f}%", ha="center", va="bottom", fontweight="bold")
ax.tick_params(axis='x', rotation=10)

# (b) Feature Importance
ax = axes[0, 1]
sorted_idx = np.argsort(importances)
ax.barh([feature_names[i] for i in sorted_idx],
        [importances[i] for i in sorted_idx],
        color="#55A868", edgecolor="white")
ax.set_title("Feature Importance (Random Forest)", fontweight="bold")
ax.set_xlabel("Importance Score")

# (c) Confusion Matrix (Best Model)
ax = axes[1, 0]
cm = confusion_matrix(y_test, best["preds"])
im = ax.imshow(cm, interpolation="nearest", cmap=plt.cm.Blues)
ax.set_title(f"Confusion Matrix — {best_name}", fontweight="bold")
ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
ax.set_xticklabels(["Fail", "Pass"]); ax.set_yticklabels(["Fail", "Pass"])
ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
for i in range(2):
    for j in range(2):
        ax.text(j, i, str(cm[i, j]), ha="center", va="center",
                color="white" if cm[i, j] > cm.max()/2 else "black",
                fontsize=14, fontweight="bold")

# (d) Study Hours vs Score scatter
ax = axes[1, 1]
colors_scatter = ["#C44E52" if r == 0 else "#55A868" for r in y]
ax.scatter(df["study_hours"], df["prev_score"], c=colors_scatter,
           alpha=0.5, edgecolors="none", s=30)
ax.set_xlabel("Study Hours / Day")
ax.set_ylabel("Previous Score")
ax.set_title("Study Hours vs Previous Score", fontweight="bold")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color="#55A868", label="Pass"),
                   Patch(color="#C44E52", label="Fail")])

plt.tight_layout()
output_path = r"C:\Users\abhis\ClaudeProjects\results.png"
plt.savefig(output_path, dpi=150, bbox_inches="tight")
print(f"\n[Chart saved] --> {output_path}")

# ── 8. Predict for a New Student ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("   Predict for a New Student")
print("=" * 55)
new_student = pd.DataFrame([{
    "study_hours":      7.5,
    "attendance_pct":   85.0,
    "prev_score":       72.0,
    "sleep_hours":      7.0,
    "assignments_done": 8,
}])

print(f"  Study Hours      : {new_student['study_hours'].values[0]}")
print(f"  Attendance       : {new_student['attendance_pct'].values[0]}%")
print(f"  Previous Score   : {new_student['prev_score'].values[0]}")
print(f"  Sleep Hours      : {new_student['sleep_hours'].values[0]}")
print(f"  Assignments Done : {new_student['assignments_done'].values[0]}/10")

xgb_model  = results["XGBoost"]["model"]
prediction = xgb_model.predict(new_student)[0]
proba      = xgb_model.predict_proba(new_student)[0]

print(f"\n  Prediction  : {'PASS' if prediction == 1 else 'FAIL'}")
print(f"  Confidence  : Pass={proba[1]*100:.1f}%  |  Fail={proba[0]*100:.1f}%")

print("\n" + "=" * 55)
print("   Program completed successfully!")
print("=" * 55)
