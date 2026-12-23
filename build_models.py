"""Train smaller models that fit Render's free plan. Same data, features, target and
file names as models/train_yield.py and models/train_demand.py, which are unchanged."""
import pickle

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

from models.data_preprocessing import load_and_merge, feature_engineering

df = feature_engineering(load_and_merge())
df["demand"] = (df["hg/ha_yield"] * 1.2
                + df["average_rain_fall_mm_per_year"] * 0.3
                - df["pesticides_tonnes"] * 0.2)

base = ["average_rain_fall_mm_per_year", "avg_temp", "pesticides_tonnes"]
for name, features, target in [("yield", base, "hg/ha_yield"),
                               ("demand", base + ["hg/ha_yield"], "demand")]:
    model = RandomForestRegressor(n_estimators=40, min_samples_leaf=2, random_state=42)
    model.fit(df[features], df[target])
    with open(f"models/{name}_model.pkl", "wb") as f:
        pickle.dump(model, f)
    with open(f"models/{name}_features.pkl", "wb") as f:
        pickle.dump(features, f)
    if name == "demand":
        with open("models/demand_mse.pkl", "wb") as f:
            pickle.dump(mean_squared_error(df[target], model.predict(df[features])), f)
    print(f"saved {name} model")
