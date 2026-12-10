# 🌸 Iris Flower Dataset – Exploratory Data Analysis (EDA)

<p align="center">
  <b>Exploring, Visualizing and Understanding Data with Python</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas" alt="Pandas">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557c" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Seaborn-Statistical%20Plots-4c72b0" alt="Seaborn">
  <img src="https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E?logo=scikitlearn" alt="Scikit-learn">
</p>

---

## 📌 Project Overview

This project focuses on performing **Exploratory Data Analysis (EDA)** on the Iris Flower Dataset using Python.

The objective is to understand the dataset, identify patterns, visualize relationships between features, detect potential outliers, and prepare data for machine learning.

## 🎯 Objectives

- Understand the structure and characteristics of a dataset.
- Perform data exploration using Pandas.
- Visualize data using Matplotlib and Seaborn.
- Analyze relationships between numerical features.
- Identify potential outliers.
- Understand categorical encoding and feature scaling.
- Identify input features and target variables for prediction.

## 📊 Dataset Information

**Dataset:** Iris Flower Dataset (built into Scikit-learn)

| Attribute | Details |
|---|---|
| Total Records | 150 |
| Total Columns | 5 |
| Numerical Features | 4 |
| Target Variable | Species |
| Missing Values | 0 |
| Flower Categories | Setosa, Versicolor, Virginica |

### 🌿 Dataset Features

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal |
| Sepal Width | Width of the sepal |
| Petal Length | Length of the petal |
| Petal Width | Width of the petal |
| Species | Type of Iris flower |

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Dataset loading and feature scaling |

## 📈 Data Visualizations

The following visualizations were created to understand the dataset.

### 1. 📉 Line Chart
Displays the average petal length across different Iris species.

### 2. 📊 Bar Chart
Compares the average sepal length between flower species.

### 3. 📶 Histogram
Shows the distribution and frequency of petal length values.

### 4. 🔵 Scatter Plot
Visualizes the relationship between petal length and petal width.

### 5. 🔥 Correlation Heatmap
Displays the correlation between numerical features and helps identify strongly related variables.

### 6. 📦 Box Plot
Helps identify potential outliers in sepal length.

## 🔍 Exploratory Data Analysis Performed

- Dataset inspection using `head()`, `shape()`, `info()` and `describe()`.
- Missing-value analysis.
- Species frequency analysis.
- Correlation analysis.
- Outlier detection.
- Identification of categorical and numerical features.

## ⚙️ Data Preprocessing

**One-Hot Encoding:** Converted categorical species labels into numerical indicator columns.

**Feature Scaling:** Applied `StandardScaler` to standardize numerical features.

## 🤖 Machine Learning Preparation

The dataset was prepared to understand the basic structure of a classification problem.

- **Input Features (X):** Sepal length, sepal width, petal length and petal width.
- **Target Variable (y):** Iris flower species.

The objective is to predict the flower species based on its measurements.

## 📂 Project Structure

```text
day8/
│
├── eda.py
└── README.md
```

## ▶️ How to Run

### 1. Install Required Libraries

```bash
uv pip install pandas matplotlib seaborn scikit-learn
```

### 2. Run the Python File

```bash
python eda.py
```

## 🎓 Learning Outcomes

Through this practical, I learned:

- Fundamentals of Exploratory Data Analysis.
- Data inspection and statistical analysis using Pandas.
- Creating different charts using Matplotlib.
- Understanding correlation and data distributions.
- Detecting potential outliers.
- Encoding categorical data.
- Applying feature scaling.
- Preparing data for machine learning.

---

<p align="center">
  <b>🚀 Day 8 – Internship Learning Journey</b>
  <br>
  Learning Python, Data Analysis and Machine Learning step by step.
</p>
