# 📊 Diabetes Progression Prediction – Machine Learning with Regression

<p align="center">
  <b>Building and Evaluating Regression Models using Python and Scikit-learn</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas" alt="Pandas">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557c" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E?logo=scikitlearn" alt="Scikit-learn">
</p>

---

## 📌 Project Overview

This project focuses on building a Machine Learning regression model using Python and Scikit-learn to predict a quantitative measure of diabetes disease progression.

The project explores Linear Regression, Polynomial Regression, model evaluation metrics, baseline comparison and prediction visualization.

## 🎯 Objectives

- Understand features (X) and target (y).
- Perform train/test splitting.
- Build a Linear Regression model.
- Understand Polynomial Regression.
- Evaluate model performance using regression metrics.
- Compare the trained model with a simple baseline.
- Visualize actual and predicted values.
- Understand overfitting and underfitting.

## 📊 Dataset Information

**Dataset:** Diabetes Dataset (Scikit-learn built-in dataset)

| Attribute | Details |
|---|---|
| Total Records | 442 |
| Input Features | 10 |
| Target | Disease progression measure |
| Data Type | Numerical |
| Missing Values | None in the built-in dataset |

The dataset is loaded directly using Scikit-learn.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Scikit-learn | Machine Learning |

## ⚙️ Machine Learning Workflow

1. Dataset loading and exploration.
2. Feature and target separation.
3. Training and testing data splitting.
4. Linear Regression model training.
5. Prediction using `predict()`.
6. Model evaluation.
7. Baseline comparison.
8. Polynomial Regression.
9. Actual vs Predicted visualization.

## 📈 Models Implemented

### 1. Linear Regression
Uses a best-fit linear relationship to predict numerical values.

### 2. Polynomial Regression
Extends linear regression by adding polynomial combinations of input features to model more complex relationships.

### 3. Baseline Model
Uses the mean of the training target values as the prediction for every test sample.

## 📏 Evaluation Metrics

| Metric | Purpose |
|---|---|
| MAE | Mean Absolute Error |
| MSE | Mean Squared Error |
| RMSE | Root Mean Squared Error |
| R² | Measures how much variation in the target is explained by the model |

The Linear Regression model is compared against the baseline using test-set MAE, RMSE and R².

## 📉 Visualization

An Actual vs Predicted scatter plot is created to compare the model's predictions with actual test values.

Points closer to the diagonal reference line indicate more accurate predictions.

## 🧠 Important Concepts Learned

- Features and target variables.
- Training and testing datasets.
- Linear Regression.
- Polynomial Regression.
- Model training using `fit()`.
- Prediction using `predict()`.
- MAE, MSE, RMSE and R-squared.
- Overfitting and underfitting.
- Baseline model comparison.

## 📂 Project Structure

```text
day9/
│
├── regression.py
├── README.md
└── requirements.txt
```

## ▶️ How to Run

Install the required libraries:

```bash
uv pip install pandas matplotlib scikit-learn
```

Run the Python program:

```bash
python regression.py
```

## 🎓 Learning Outcome

Successfully explored regression techniques, trained Linear and Polynomial Regression models, evaluated their performance, compared predictions with a mean baseline and visualized actual versus predicted values.

---

<p align="center">
  <b>🚀 Day 9 – Internship Learning Journey</b>
  <br>
  Exploring Machine Learning and Predictive Analytics.
</p>