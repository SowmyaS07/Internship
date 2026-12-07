# Day 10 – Classification and Model Evaluation

## Overview
This project focuses on understanding classification algorithms and evaluating machine learning models using Scikit-learn.

The Iris dataset is used to train and compare four classification algorithms.

## Objectives
- Understand classification problems.
- Implement Logistic Regression.
- Implement Decision Tree.
- Implement Random Forest.
- Implement K-Nearest Neighbours (KNN).
- Evaluate models using performance metrics.
- Understand confusion matrix.
- Perform cross-validation.
- Apply hyperparameter tuning using GridSearchCV.

## Dataset
**Iris Dataset**

The Iris dataset contains 150 flower samples belonging to three species:
- Setosa
- Versicolor
- Virginica

It contains four numerical features:
- Sepal length
- Sepal width
- Petal length
- Petal width

## Algorithms Used

### 1. Logistic Regression
A classification algorithm that predicts the probability of a data point belonging to a particular class.

### 2. Decision Tree
A tree-based algorithm that makes decisions using conditions on input features.

### 3. Random Forest
An ensemble algorithm that combines multiple decision trees to improve prediction performance.

### 4. K-Nearest Neighbours (KNN)
A classification algorithm that predicts the class of a data point based on its nearest neighbouring data points.

## Model Evaluation Metrics

- **Accuracy:** Measures the percentage of correct predictions.
- **Precision:** Measures how many predicted positive results are actually positive.
- **Recall:** Measures how many actual positive results are correctly identified.
- **F1-Score:** Harmonic mean of precision and recall.

## Confusion Matrix
A confusion matrix compares actual labels with predicted labels and shows correct and incorrect classifications for each class.

## Cross-Validation
Cross-validation evaluates a model using different portions of the dataset.

In this project, 5-fold cross-validation is used to evaluate model performance.

## Hyperparameter Tuning
GridSearchCV is used to find suitable Random Forest parameters.

Parameters tested:
- n_estimators: 50, 100, 150
- max_depth: None, 2, 4, 6

## Imbalanced Data

Imbalanced data occurs when one class has significantly more samples than another class.

Example:
- 90% of samples belong to Class A.
- 10% of samples belong to Class B.

In such cases, accuracy alone can be misleading because a model may predict the majority class most of the time.

**Ways to handle imbalanced data:**
- Oversampling the minority class.
- Undersampling the majority class.
- Using class weights.
- Evaluating with precision, recall, and F1-score.

Note: The Iris dataset used in this project is balanced, so imbalanced-data handling is covered as a theoretical concept.

## Technologies Used
- Python
- Pandas
- Matplotlib
- Scikit-learn

## How to Run

Install the required libraries:

```bash
pip install pandas matplotlib scikit-learn
```

Run the Python file:

```bash
python classification.py
```

## Project Structure

```text
day10/
│
├── classification.py
├── README.md
└── requirements.txt
```

## Expected Output
- Classification models trained successfully.
- Predictions from all four models.
- Model comparison table.
- Best model based on F1-score.
- Confusion matrix visualization.
- Cross-validation scores.
- Best Random Forest parameters from GridSearchCV.
- Tuned model evaluation results.

## Conclusion
This project demonstrates how different classification algorithms can be trained and evaluated using Scikit-learn. It also introduces model comparison, cross-validation, confusion matrices, and hyperparameter tuning to understand how to evaluate and improve machine learning models.