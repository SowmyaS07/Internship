
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load Dataset
diabetes = load_diabetes()

df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df["target"] = diabetes.target

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

# 2. Features (X) and Target (y)
X = df.drop("target", axis=1)
y = df["target"]

print("\nInput Features:")
print(X.head())

print("\nTarget Values:")
print(y.head())

# 3. Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# 4. Linear Regression Model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Predict values
y_pred = model.predict(X_test)

# 5. Model Evaluation
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
r2 = r2_score(y_test, y_pred)

print("\nLinear Regression Results")
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R-squared:", r2)

# 6. Baseline Model (Always predicts training mean)
baseline = DummyRegressor(strategy="mean")

baseline.fit(X_train, y_train)

baseline_pred = baseline.predict(X_test)

baseline_mae = mean_absolute_error(y_test, baseline_pred)
baseline_rmse = mean_squared_error(y_test, baseline_pred) ** 0.5
baseline_r2 = r2_score(y_test, baseline_pred)

print("\nBaseline Model Results")
print("MAE:", baseline_mae)
print("RMSE:", baseline_rmse)
print("R-squared:", baseline_r2)

# 7. Polynomial Regression (Degree 2)
poly_model = make_pipeline(
    PolynomialFeatures(degree=2),
    LinearRegression()
)

poly_model.fit(X_train, y_train)

poly_pred = poly_model.predict(X_test)

print("\nPolynomial Regression Results")
print("MAE:", mean_absolute_error(y_test, poly_pred))
print("RMSE:", mean_squared_error(y_test, poly_pred) ** 0.5)
print("R-squared:", r2_score(y_test, poly_pred))

# 8. Predicted vs Actual Plot
plt.scatter(y_test, y_pred)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red"
)

plt.title("Actual vs Predicted Values")
plt.xlabel("Actual Values")
plt.ylabel("Predicted Values")
plt.show()

# 9. Model Comparison
print("\nModel Comparison")
print("Linear Regression MAE:", mae)
print("Baseline MAE:", baseline_mae)

print("\nLinear Regression RMSE:", rmse)
print("Baseline RMSE:", baseline_rmse)

print("\nLinear Regression R2:", r2)
print("Baseline R2:", baseline_r2)
