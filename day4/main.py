
import pandas as pd

data = pd.read_csv("C:\\Users\\Sowmya\\Downloads\\internship\\day4\\students.csv")

print("Original Data:")
print(data)

# Find missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Replace missing numerical values with averages
data["math score"] = data["math score"].fillna(data["math score"].mean())
data["reading score"] = data["reading score"].fillna(data["reading score"].mean())
data["writing score"] = data["writing score"].fillna(data["writing score"].mean())

# Replace missing text values with the most common value
for column in data.columns:
    if data[column].dtype == "object":
        data[column] = data[column].fillna(data[column].mode()[0])

# Display cleaned data
print("\nCleaned Data:")
print(data)

# Check missing values again
print("\nMissing Values After Cleaning:")
print(data.isnull().sum())

# Add a derived column
data["Total_Marks"] = (
    data["math score"] +
    data["reading score"] +
    data["writing score"]
)

print("\nData with Total Marks:")
print(data)

# Question 1: Average math marks by gender
print("\n1. Average Math Marks by Gender:")
print(data.groupby("gender")["math score"].mean())

# Question 2: Students scoring above 80 in maths
print("\n2. Students scoring above 80 in Maths:")
print(data[data["math score"] > 80])

# Question 3: Number of students by gender
print("\n3. Number of Students by Gender:")
print(data.groupby("gender")["math score"].count())

# Question 4: Highest reading score by gender
print("\n4. Highest Reading Score by Gender:")
print(data.groupby("gender")["reading score"].max())

# Question 5: Average writing marks by test preparation course
print("\n5. Average Writing Marks by Test Preparation Course:")
print(data.groupby("test preparation course")["writing score"].mean())

# Save cleaned data
data.to_csv("clean.csv", index=False)

print("\nCleaned data saved successfully!")
