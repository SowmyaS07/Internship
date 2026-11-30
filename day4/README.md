# 📊 Student Performance Data Analysis

## 📌 Project Overview
This project analyzes student performance using Python, NumPy, and Pandas. It uses a public student performance CSV dataset to clean data, calculate statistics, and extract useful insights.

## 🎯 Objectives
- Load a CSV dataset using Pandas.
- Identify and handle missing values.
- Create a derived column called `Total_Marks`.
- Perform data analysis using filtering and `groupby()`.
- Save the cleaned dataset as `clean.csv`.

## 🛠️ Technologies Used
- Python
- NumPy
- Pandas
- CSV

## 📂 Project Structure
```text
day4/
├── main.py
├── student.csv
├── clean.csv
└── README.md
```

## ⚙️ Features

1. **Data Loading:** Loads student performance data from a CSV file.
2. **Data Cleaning:** Identifies missing values and replaces missing numerical values with column averages and missing text values with the most common value.
3. **Derived Column:** Calculates total marks using maths, reading, and writing scores.
4. **Data Analysis:** Answers five questions using filtering and grouping.

## 📈 Analysis Performed
1. Average maths marks by gender.
2. Students scoring above 80 in maths.
3. Number of students by gender.
4. Highest reading score by gender.
5. Average writing marks by test preparation course.

## 💾 Output
The cleaned dataset is saved as `clean.csv`.

## 📚 Learning Outcomes
- Learned NumPy and Pandas basics.
- Practised CSV file handling.
- Understood missing-value handling.
- Learned filtering, grouping, and aggregation.
- Performed basic data analysis using Python.

## ▶️ How to Run

Install the required libraries:
```bash
uv pip install numpy pandas openpyxl
```

Run the program:
```bash
python main.py
```

---
**Day 4 – Internship Learning Tasks**