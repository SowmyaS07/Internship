
import joblib

from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split


# Step 1: Load Dataset
iris = load_iris()

X = iris.data
y = iris.target


# Step 2: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)


# Step 3: Create Pipeline
model = make_pipeline(
    StandardScaler(),
    RandomForestClassifier(n_estimators=100, random_state=42)
)


# Step 4: Train Model
model.fit(X_train, y_train)


# Step 5: Check Accuracy
accuracy = model.score(X_test, y_test)
print("Model Accuracy:", accuracy)


# Step 6: Save Model
joblib.dump(model, "day11/model.joblib")

print("Model saved successfully!")
