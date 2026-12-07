
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris

from sklearn.model_selection import (
    train_test_split,
    cross_val_score,
    GridSearchCV
)

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# Step 1: Load Dataset

iris = load_iris()

X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = iris.target

print("First 5 Rows:")
print(X.head())

print("\nTarget Values:")
print(y[:5])

print("\nFlower Species:")
print(iris.target_names)


# Step 2: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)


# Step 3: Create Classification Models

models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ),

    "Decision Tree": DecisionTreeClassifier(random_state=42),

    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42
    ),

    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    )
}


# Step 4: Train Models

for name, model in models.items():
    model.fit(X_train, y_train)

    print(name, "trained successfully!")


# Step 5: Make Predictions

for name, model in models.items():
    y_pred = model.predict(X_test)

    print("\n", name)
    print("Predictions:", y_pred)


# Step 6: Evaluate Models

results = []

for name, model in models.items():

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(
        y_test, y_pred, average="weighted"
    )

    recall = recall_score(
        y_test, y_pred, average="weighted"
    )

    f1 = f1_score(
        y_test, y_pred, average="weighted"
    )

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1-Score": f1
    })


# Step 7: Compare Models

results_df = pd.DataFrame(results)

print("\nModel Comparison:")
print(results_df.round(3).to_string(index=False))


# Step 8: Select Best Model

best_model_name = results_df.loc[
    results_df["F1-Score"].idxmax(), "Model"
]

print("\nBest Model:", best_model_name)

best_model = models[best_model_name]


# Step 9: Confusion Matrix

y_pred = best_model.predict(X_test)

cm = confusion_matrix(y_test, y_pred)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names
)

display.plot(cmap="Blues")
plt.title("Confusion Matrix - " + best_model_name)
plt.show()


# Step 10: Cross Validation

print("\nCross Validation Scores:")

for name, model in models.items():

    scores = cross_val_score(
        model, X, y, cv=5, scoring="f1_weighted"
    )

    print(name, "Scores:", scores)
    print(name, "Average:", round(scores.mean(), 3))


# Step 11: Hyperparameter Tuning using GridSearchCV

parameter_grid = {
    "n_estimators": [50, 100, 150],
    "max_depth": [None, 2, 4, 6]
}

grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    parameter_grid,
    cv=5,
    scoring="f1_weighted"
)

grid_search.fit(X_train, y_train)

print("\nBest Parameters:", grid_search.best_params_)
print("Best Cross Validation Score:", round(grid_search.best_score_, 3))


# Step 12: Evaluate Tuned Model

best_tuned_model = grid_search.best_estimator_

tuned_pred = best_tuned_model.predict(X_test)

print("\nTuned Random Forest Results:")

print("Accuracy:", accuracy_score(y_test, tuned_pred))

print("F1-Score:", f1_score(
    y_test, tuned_pred, average="weighted"
))
