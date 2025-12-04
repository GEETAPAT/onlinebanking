import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pickle

# -------------------------------
# 1. Load Dataset
# -------------------------------
print("Loading dataset...")
df = pd.read_csv("loan_amount_prediction_dataset_v2.csv")

print("Dataset Loaded. Shape:", df.shape)

# -------------------------------
# 2. Handle Missing Values
# -------------------------------
print("Handling missing values...")
df = df.fillna(method="ffill")

# -------------------------------
# 3. Split Features & Target
# -------------------------------
print("Preparing features and target...")

if "Loan_Amount" not in df.columns:
    raise ValueError("Column 'Loan_Amount' NOT found in dataset!")

X = df.drop("Loan_Amount", axis=1)
y = df["Loan_Amount"]

# -------------------------------
# 4. Train-Test Split
# -------------------------------
print("Splitting dataset...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------------
# 5. Train Model
# -------------------------------
print("Training RandomForestRegressor model...")
model = RandomForestRegressor(
    n_estimators=300,
    random_state=42
)
model.fit(X_train, y_train)

# -------------------------------
# 6. Predictions
# -------------------------------
print("Predicting...")
y_pred = model.predict(X_test)

# -------------------------------
# 7. Evaluation
# -------------------------------
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
r2 = r2_score(y_test, y_pred)

print("\n=========== MODEL RESULTS ===========")
print("MAE  :", round(mae, 2))
print("MSE  :", round(mse, 2))
print("RMSE :", round(rmse, 2))
print("R² Score :", round(r2, 4))

# -------------------------------
# 8. SAVE MODEL AS .pkl
# -------------------------------
print("\nSaving model to loan_model.pkl ...")

with open("loan_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully as loan_model.pkl!")
