import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import os

# Load data
df = pd.read_csv('data/soil_data.csv')

# Features and target
X = df[['pH', 'Moisture', 'Temperature', 'Nitrogen']]
y = df['SOC']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"R2 Score: {r2_score(y_test, y_pred):.2f}")
print(f"MSE: {mean_squared_error(y_test, y_pred):.4f}")

# Save model
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/soc_model.pkl')
print("Model saved!")