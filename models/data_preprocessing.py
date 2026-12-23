# import pandas as pd
# import os

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# DATA_PATH = os.path.join(BASE_DIR, "data", "crop_data")


# # =========================
# # SAFE GROUPBY (ROBUST)
# # =========================
# def safe_groupby_mean(df, key="year"):
#     df = df.copy()

#     if key not in df.columns:
#         raise KeyError(f"Missing required column: {key}")

#     numeric_df = df.select_dtypes(include=["number"])
#     numeric_df[key] = df[key]

#     return numeric_df.groupby(key).mean().reset_index()


# # =========================
# # LOAD + MERGE
# # =========================
# def load_and_merge():

#     yield_df = pd.read_csv(os.path.join(DATA_PATH, "yield_df.csv"))
#     rainfall = pd.read_csv(os.path.join(DATA_PATH, "rainfall.csv"))
#     temp = pd.read_csv(os.path.join(DATA_PATH, "temp.csv"))
#     pesticides = pd.read_csv(os.path.join(DATA_PATH, "pesticides.csv"))

#     # -------------------------
#     # CLEAN COLUMN NAMES
#     # -------------------------
#     for df in [yield_df, rainfall, temp, pesticides]:
#         df.columns = df.columns.str.strip().str.lower()

#     # -------------------------
#     # STANDARDIZE YIELD DATA
#     # -------------------------
#     if "hg/ha_yield" in yield_df.columns:
#         yield_df["yield"] = yield_df["hg/ha_yield"]

#     elif "yield" not in yield_df.columns and "production" in yield_df.columns and "area" in yield_df.columns:
#         yield_df["yield"] = yield_df["production"] / (yield_df["area"] + 1)

#     # -------------------------
#     # STRICT FEATURE DETECTION (SAFE)
#     # -------------------------
#     def detect_value_column(df):
#         candidates = [c for c in df.columns if c not in ["year", "state", "crop"]]
#         if len(candidates) == 0:
#             raise ValueError("No numeric value column found")
#         return candidates[0]

#     rain_col = detect_value_column(rainfall)
#     temp_col = detect_value_column(temp)
#     pest_col = detect_value_column(pesticides)

#     rainfall = rainfall[["year", rain_col]].rename(columns={rain_col: "rainfall"})
#     temp = temp[["year", temp_col]].rename(columns={temp_col: "temperature"})
#     pesticides = pesticides[["year", pest_col]].rename(columns={pest_col: "pesticides"})

#     # -------------------------
#     # AGGREGATION (SAFE)
#     # -------------------------
#     rainfall = safe_groupby_mean(rainfall, "year")
#     temp = safe_groupby_mean(temp, "year")
#     pesticides = safe_groupby_mean(pesticides, "year")

#     # -------------------------
#     # MERGE PIPELINE
#     # -------------------------
#     df = yield_df.merge(rainfall, on="year", how="left")
#     df = df.merge(temp, on="year", how="left")
#     df = df.merge(pesticides, on="year", how="left")

#     return df


# # =========================
# # FEATURE ENGINEERING (RESEARCH-GRADE)
# # =========================
# def feature_engineering(df):

#     df = df.copy()

#     # SAFE FILL
#     df = df.ffill().bfill()

#     # -------------------------
#     # GUARANTEED TARGET
#     # -------------------------
#     if "yield" not in df.columns:
#         raise ValueError("Target column 'yield' not found after preprocessing")

#     # -------------------------
#     # CORE FEATURES (LOCKED FOR MODEL STABILITY)
#     # -------------------------
#     REQUIRED = ["rainfall", "temperature", "pesticides"]

#     for col in REQUIRED:
#         if col not in df.columns:
#             df[col] = 0  # fallback safety (prevents crashes)

#     # -------------------------
#     # ENGINEERED FEATURES
#     # -------------------------
#     df["climate_stress"] = df["rainfall"] / (df["temperature"] + 1)

#     df["input_efficiency"] = df["yield"] / (df["pesticides"] + 1)

#     df["yield_risk_index"] = (
#         df["temperature"] * 0.4 +
#         df["pesticides"] * 0.3 +
#         (1 / (df["rainfall"] + 1)) * 0.3
#     )

#     return df



import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "crop_data")


# =========================
# SAFE GROUPBY (ROBUST)
# =========================
def safe_groupby_mean(df, key="year"):
    df = df.copy()

    if key not in df.columns:
        raise KeyError(f"Missing required column: {key}")

    numeric_df = df.select_dtypes(include=["number"]).copy()
    numeric_df[key] = df[key]

    return numeric_df.groupby(key).mean().reset_index()


# =========================
# LOAD + MERGE
# =========================
def load_and_merge():

    yield_df = pd.read_csv(os.path.join(DATA_PATH, "yield_df.csv"))
    rainfall = pd.read_csv(os.path.join(DATA_PATH, "rainfall.csv"))
    temp = pd.read_csv(os.path.join(DATA_PATH, "temp.csv"))
    pesticides = pd.read_csv(os.path.join(DATA_PATH, "pesticides.csv"))

    # -------------------------
    # CLEAN COLUMN NAMES
    # -------------------------
    for df in [yield_df, rainfall, temp, pesticides]:
        df.columns = df.columns.str.strip().str.lower()

    # -------------------------
    # STANDARDIZE YIELD DATA
    # -------------------------
    if "hg/ha_yield" in yield_df.columns:
        yield_df["yield"] = yield_df["hg/ha_yield"]

    elif "yield" not in yield_df.columns and "production" in yield_df.columns and "area" in yield_df.columns:
        yield_df["yield"] = yield_df["production"] / (yield_df["area"] + 1)

    # -------------------------
    # STRICT FEATURE DETECTION
    # -------------------------
    def detect_value_column(df):
        candidates = [c for c in df.columns if c not in ["year", "state", "crop"]]
        if len(candidates) == 0:
            raise ValueError("No numeric value column found")
        return candidates[0]

    rain_col = detect_value_column(rainfall)
    temp_col = detect_value_column(temp)
    pest_col = detect_value_column(pesticides)

    rainfall = rainfall[["year", rain_col]].rename(columns={rain_col: "rainfall"})
    temp = temp[["year", temp_col]].rename(columns={temp_col: "temperature"})
    pesticides = pesticides[["year", pest_col]].rename(columns={pest_col: "pesticides"})

    # -------------------------
    # AGGREGATION
    # -------------------------
    rainfall = safe_groupby_mean(rainfall, "year")
    temp = safe_groupby_mean(temp, "year")
    pesticides = safe_groupby_mean(pesticides, "year")

    # -------------------------
    # MERGE PIPELINE
    # -------------------------
    df = yield_df.merge(rainfall, on="year", how="left")
    df = df.merge(temp, on="year", how="left")
    df = df.merge(pesticides, on="year", how="left")

    return df


# =========================
# FEATURE ENGINEERING
# =========================
def feature_engineering(df):

    df = df.copy()

    # -------------------------
    # SAFE FILL
    # -------------------------
    df = df.ffill().bfill()

    # -------------------------
    # TARGET CHECK
    # -------------------------
    if "yield" not in df.columns:
        raise ValueError("Target column 'yield' not found after preprocessing")

    # -------------------------
    # CORE FEATURES
    # -------------------------
    REQUIRED = ["rainfall", "temperature", "pesticides"]

    for col in REQUIRED:
        if col not in df.columns:
            df[col] = 0  # fallback safety

    # -------------------------
    # ENGINEERED FEATURES
    # -------------------------
    df["climate_stress"] = df["rainfall"] / (df["temperature"] + 1)

    df["input_efficiency"] = df["yield"] / (df["pesticides"] + 1)

    df["yield_risk_index"] = (
        df["temperature"] * 0.4 +
        df["pesticides"] * 0.3 +
        (1 / (df["rainfall"] + 1)) * 0.3
    )

    return df