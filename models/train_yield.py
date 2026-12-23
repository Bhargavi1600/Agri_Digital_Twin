# import pickle
# from sklearn.ensemble import RandomForestRegressor
# from models.data_preprocessing import load_and_merge, feature_engineering

# df = feature_engineering(load_and_merge())

# features = [
#     "average_rain_fall_mm_per_year",
#     "avg_temp",
#     "pesticides_tonnes"
# ]

# X = df[features]
# y = df["hg/ha_yield"]

# model = RandomForestRegressor(n_estimators=200, random_state=42)
# model.fit(X, y)

# pickle.dump(model, open("models/yield_model.pkl", "wb"))
# pickle.dump(features, open("models/yield_features.pkl", "wb"))




import pickle
from sklearn.ensemble import RandomForestRegressor
from models.data_preprocessing import load_and_merge, feature_engineering

# =========================
# LOAD + PREPROCESS DATA
# =========================
df = feature_engineering(load_and_merge())

# =========================
# FEATURES
# =========================
features = [
    "average_rain_fall_mm_per_year",
    "avg_temp",
    "pesticides_tonnes"
]

# Safety check
for col in features:
    if col not in df.columns:
        raise ValueError(f"Missing required feature: {col}")

X = df[features]
y = df["hg/ha_yield"]

# =========================
# TRAIN MODEL
# =========================
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

# =========================
# SAVE MODEL + FEATURES
# =========================
pickle.dump(model, open("models/yield_model.pkl", "wb"))
pickle.dump(features, open("models/yield_features.pkl", "wb"))

print("✅ Yield model saved successfully!")