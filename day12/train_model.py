
import io
import zipfile
import urllib.request
from pathlib import Path

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

from day12.text_utils import clean_text


# Step 1: Download SMS Spam Dataset

url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"

print("Downloading dataset...")

with urllib.request.urlopen(url, timeout=30) as response:
    zip_data = response.read()

with zipfile.ZipFile(io.BytesIO(zip_data)) as dataset_zip:
    file_name = next(
        name for name in dataset_zip.namelist()
        if name.endswith("SMSSpamCollection")
    )

    with dataset_zip.open(file_name) as file:
        df = pd.read_csv(
            file,
            sep="\t",
            header=None,
            names=["label", "message"]
        )


# Step 2: Explore Dataset

print("\nFirst 5 Messages:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nSpam and Ham Counts:")
print(df["label"].value_counts())


# Step 3: Separate Features and Labels

X = df["message"]
y = df["label"]


# Step 4: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Step 5: Create Pipeline

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        preprocessor=clean_text,
        tokenizer=str.split,
        token_pattern=None,
        lowercase=False
    )),
    ("classifier", MultinomialNB())
])


# Step 6: Train Model

print("\nTraining Model...")

model.fit(X_train, y_train)

print("Model Trained Successfully!")


# Step 7: Make Predictions

y_pred = model.predict(X_test)


# Step 8: Evaluate Model

print("\nModel Evaluation")

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test, y_pred, pos_label="spam", zero_division=0
)

recall = recall_score(
    y_test, y_pred, pos_label="spam", zero_division=0
)

f1 = f1_score(
    y_test, y_pred, pos_label="spam", zero_division=0
)

print("Accuracy:", round(accuracy, 3))
print("Precision:", round(precision, 3))
print("Recall:", round(recall, 3))
print("F1 Score:", round(f1, 3))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# Step 9: Save Model

model_path = Path(__file__).resolve().parent / "spam_model.joblib"

joblib.dump(model, model_path)

print("\nModel saved successfully!")
print("Saved at:", model_path)
