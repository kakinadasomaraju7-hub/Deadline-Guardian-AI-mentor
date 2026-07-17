import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

# ======================================
# Load Dataset
# ======================================

data = pd.read_csv("dataset.csv")

print("\nDataset Loaded Successfully!\n")

print(data.head())

# ======================================
# Encode Categorical Columns
# ======================================

encoders = {}

categorical_columns = [
    "priority",
    "difficulty"
]

for column in categorical_columns:

    encoder = LabelEncoder()

    data[column] = encoder.fit_transform(data[column])

    encoders[column] = encoder

# ======================================
# Features
# ======================================

X = data[
    [
        "hours_left",
        "priority",
        "difficulty",
        "estimated_hours",
        "completed_tasks",
        "pending_tasks",
        "study_hours_per_day"
    ]
]

# ======================================
# Target
# ======================================

y = data["deadline_missed"]

# ======================================
# Split Dataset
# ======================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ======================================
# Train Model
# ======================================

model = RandomForestClassifier(

    n_estimators=200,

    random_state=42

)

model.fit(X_train, y_train)

# ======================================
# Test Model
# ======================================

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\n==============================")
print("Model Accuracy :", round(accuracy * 100, 2), "%")
print("==============================\n")

print(classification_report(y_test, predictions))

# ======================================
# Save Model
# ======================================

joblib.dump(model, "model.pkl")

joblib.dump(encoders, "encoders.pkl")

print("✅ model.pkl created successfully")

print("✅ encoders.pkl created successfully")

print("\nTraining Completed Successfully!")