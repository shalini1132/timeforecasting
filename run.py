import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
import matplotlib.pyplot as plt
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

# 1. Load dataset
df = pd.read_csv('time_series_dataset.csv')
target_col = 'energyconsumption'  # Change to your actual target column name
feature_cols = [col for col in df.columns if col not in ['date', target_col]]

# 2. Prepare feature/target arrays
X = df[feature_cols].values
y = df[target_col].values

# 3. Train/test split
train_split = int(len(df) * 0.8)
X_train, X_test = X[:train_split], X[train_split:]
y_train, y_test = y[:train_split], y[train_split:]

# 4. Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 5. Shape for LSTM: [samples, time_steps, features]
X_train_lstm = X_train_scaled.reshape((X_train_scaled.shape[0], 1, X_train_scaled.shape[1]))
X_test_lstm = X_test_scaled.reshape((X_test_scaled.shape[0], 1, X_test_scaled.shape[1]))

# 6. Build and train LSTM
model = Sequential()
model.add(LSTM(64, input_shape=(1, len(feature_cols))))
model.add(Dense(32, activation='relu'))
model.add(Dense(1))
model.compile(optimizer='adam', loss='mse')
model.fit(X_train_lstm, y_train, epochs=20, batch_size=32, verbose=1)

# 7. Predict and evaluate
y_pred = model.predict(X_test_lstm).flatten()
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
mae = mean_absolute_error(y_test, y_pred)
mape = np.mean(np.abs((y_test - y_pred) / (np.abs(y_test)+1e-8))) * 100

print(f"RMSE: {rmse:.4f}")
print(f"MAE: {mae:.4f}")
print(f"MAPE: {mape:.2f}%")

# 8. Plot predictions
plt.figure(figsize=(10, 5))
plt.plot(y_test, label='Actual')
plt.plot(y_pred, label='Predicted')
plt.legend()
plt.xlabel('Sample Index')
plt.ylabel('Energy Consumption')
plt.title('LSTM Prediction vs Actual')
plt.savefig('actual_vs_predicted.png')
plt.show()
