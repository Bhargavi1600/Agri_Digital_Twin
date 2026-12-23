# import pickle
# import numpy as np
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import mean_squared_error
# from models.data_preprocessing import load_and_merge, feature_engineering

# df = feature_engineering(load_and_merge())

# # =========================
# # CREATE TARGET (SIMULATION)
# # =========================
# df["demand"] = (
#     df["hg/ha_yield"] * 1.2 +
#     df["average_rain_fall_mm_per_year"] * 0.3 -
#     df["pesticides_tonnes"] * 0.2
# )

# # =========================
# # FEATURES
# # =========================
# features = [
#     "average_rain_fall_mm_per_year",
#     "avg_temp",
#     "pesticides_tonnes",
#     "hg/ha_yield"
# ]

# X = df[features]
# y = df["demand"]

# # =========================
# # TRAIN MODEL
# # =========================
# model = RandomForestRegressor(n_estimators=200, random_state=42)
# model.fit(X, y)

# # =========================
# # PREDICT + MSE
# # =========================
# y_pred = model.predict(X)
# mse = mean_squared_error(y, y_pred)

# print("📊 Demand Model MSE:", mse)

# # =========================
# # SAVE
# # =========================
# pickle.dump(model, open("models/demand_model.pkl", "wb"))
# pickle.dump(features, open("models/demand_features.pkl", "wb"))
# pickle.dump(mse, open("models/demand_mse.pkl", "wb"))



import pickle
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from models.data_preprocessing import load_and_merge, feature_engineering

# =========================
# LOAD + PREPROCESS DATA
# =========================
df = feature_engineering(load_and_merge())

# =========================
# CREATE TARGET (SIMULATION)
# =========================
df["demand"] = (
    df["hg/ha_yield"] * 1.2 +
    df["average_rain_fall_mm_per_year"] * 0.3 -
    df["pesticides_tonnes"] * 0.2
)

# =========================
# FEATURES
# =========================
features = [
    "average_rain_fall_mm_per_year",
    "avg_temp",
    "pesticides_tonnes",
    "hg/ha_yield"
]

# Safety check
for col in features:
    if col not in df.columns:
        raise ValueError(f"Missing required feature: {col}")

X = df[features]
y = df["demand"]

# =========================
# TRAIN MODEL
# =========================
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

# =========================
# PREDICT + MSE
# =========================
y_pred = model.predict(X)
mse = mean_squared_error(y, y_pred)

print("📊 Demand Model MSE:", mse)

# =========================
# SAVE MODEL + METADATA
# =========================
pickle.dump(model, open("models/demand_model.pkl", "wb"))
pickle.dump(features, open("models/demand_features.pkl", "wb"))
pickle.dump(mse, open("models/demand_mse.pkl", "wb"))

print("✅ Demand model saved successfully!")