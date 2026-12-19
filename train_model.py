
import pandas as pd
import joblib

from pathlib import Path
from urllib.parse import urlparse

from sklearn.model_selection import GroupShuffleSplit
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# 1. Define file paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "phiusiil_urls.csv"
MODEL_PATH = BASE_DIR / "phishshield_model.pkl"


# 2. Load dataset
if not DATASET_PATH.exists():
    raise FileNotFoundError("Dataset file not found.")

df = pd.read_csv(DATASET_PATH)

print("Original dataset shape:", df.shape)


# 3. Validate dataset columns
required_columns = {"URL", "label"}

if not required_columns.issubset(df.columns):
    raise ValueError("Dataset must contain URL and label columns.")


# 4. Clean dataset
df = df.dropna(subset=["URL", "label"]).copy()

df["URL"] = df["URL"].astype(str).str.strip()

df = df[df["URL"] != ""]

df = df.drop_duplicates(subset=["URL"]).reset_index(drop=True)


# 5. Validate target labels
df["label"] = pd.to_numeric(df["label"], errors="coerce")

df = df.dropna(subset=["label"])

if not set(df["label"].unique()).issubset({0, 1}):
    raise ValueError("Labels must contain only 0 (Phishing) and 1 (Legitimate).")

df["label"] = df["label"].astype(int)

if df["label"].nunique() != 2:
    raise ValueError("Dataset must contain both classes.")


# 6. Extract hostnames safely
def extract_hostname(url):
    try:
        return urlparse(url).hostname or ""
    except ValueError:
        return ""


df["hostname"] = df["URL"].apply(extract_hostname)

df = df[df["hostname"] != ""].reset_index(drop=True)


# 7. Prepare input, target and groups
X = df["URL"]
y = df["label"]
groups = df["hostname"]

print("\nCleaned dataset shape:", df.shape)

print("\nDataset label distribution:")
print(y.value_counts().sort_index())


# 8. Split dataset by hostname
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=groups)
)

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]


# 9. Verify training and testing classes
if set(y_train.unique()) != {0, 1}:
    raise ValueError("Training set must contain both classes.")

if set(y_test.unique()) != {0, 1}:
    raise ValueError(
        "Testing set must contain both classes. "
        "Try another random_state or review the dataset."
    )


# 10. Verify hostname separation
train_hosts = set(groups.iloc[train_idx])
test_hosts = set(groups.iloc[test_idx])

overlap = train_hosts.intersection(test_hosts)

print("\nDATA SPLIT SUMMARY")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("Unique training hostnames:", len(train_hosts))
print("Unique testing hostnames:", len(test_hosts))

print("Hostname overlap:", len(overlap))

print("\nTraining label distribution:")
print(y_train.value_counts().sort_index())

print("\nTesting label distribution:")
print(y_test.value_counts().sort_index())


if overlap:
    raise ValueError("Hostname leakage detected!")


# 11. Create TF-IDF + Logistic Regression pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        analyzer="char",
        ngram_range=(3, 5),
        max_features=50000,
        sublinear_tf=True
    )),

    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])


# 12. Train model
print("\nTraining started...")

model.fit(X_train, y_train)

print("Training completed!")


# 13. Generate predictions
y_pred = model.predict(X_test)


# 14. Evaluate model
print("\nMODEL EVALUATION")

print("Accuracy:", accuracy_score(y_test, y_pred))

print("Phishing Precision:", precision_score(
    y_test, y_pred, pos_label=0, zero_division=0
))

print("Phishing Recall:", recall_score(
    y_test, y_pred, pos_label=0, zero_division=0
))

print("Phishing F1 Score:", f1_score(
    y_test, y_pred, pos_label=0, zero_division=0
))


print("\nClassification Report:")

print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Phishing (0)", "Legitimate (1)"],
    zero_division=0
))


print("Confusion Matrix:")

print(confusion_matrix(
    y_test,
    y_pred,
    labels=[0, 1]
))


# 15. Save trained model
joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
print("Model location:", MODEL_PATH)
