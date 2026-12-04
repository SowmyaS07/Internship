import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_iris

# Load Iris dataset
iris = load_iris()

# Convert dataset into DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)

# Add target column
df["species"] = iris.target

# Display first 5 rows
print(df.head())
# 1. Check number of rows and columns
print("Shape:")
print(df.shape)

# 2. Get information about the dataset
print("\nDataset Information:")
print(df.info())

# 3. Get statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 4. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Check flower species count
print("\nSpecies Count:")
print(df["species"].value_counts())
# Line Chart
species_avg = df.groupby("species")["petal length (cm)"].mean()

plt.plot(species_avg.index, species_avg.values, marker="o")

plt.title("Average Petal Length by Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length")
plt.show()
# Bar Chart
species_avg = df.groupby("species")["sepal length (cm)"].mean()

plt.bar(species_avg.index, species_avg.values)

plt.title("Average Sepal Length by Species")
plt.xlabel("Species")
plt.ylabel("Average Sepal Length")
plt.show()
# Histogram
plt.hist(df["petal length (cm)"], bins=10)

plt.title("Distribution of Petal Length")
plt.xlabel("Petal Length")
plt.ylabel("Frequency")
plt.show()
# Scatter Plot
plt.scatter(df["petal length (cm)"], df["petal width (cm)"])

plt.title("Petal Length vs Petal Width")
plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.show()
# Correlation Table
correlation = df.drop("species", axis=1).corr()

print("Correlation Table:")
print(correlation)

# Correlation Heatmap
sns.heatmap(correlation, annot=True, cmap="coolwarm")

plt.title("Correlation Heatmap")
plt.show()
# Box Plot
plt.boxplot(df["sepal length (cm)"])

plt.title("Outlier Detection - Sepal Length")
plt.ylabel("Sepal Length")
plt.show()
# One-Hot Encoding
encoded_df = pd.get_dummies(df, columns=["species"])

print(encoded_df.head())