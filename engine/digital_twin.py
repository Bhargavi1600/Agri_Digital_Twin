# import pickle
# import pandas as pd

# # =========================
# # LOAD MODELS
# # =========================
# yield_model = pickle.load(open("models/yield_model.pkl", "rb"))
# yield_features = pickle.load(open("models/yield_features.pkl", "rb"))

# demand_model = pickle.load(open("models/demand_model.pkl", "rb"))
# demand_features = pickle.load(open("models/demand_features.pkl", "rb"))


# # =========================
# # 🌾 YIELD PREDICTION MODEL
# # =========================
# def predict_yield(data):

#     mapped = {
#         "average_rain_fall_mm_per_year": data["rainfall"],
#         "avg_temp": data["temperature"],
#         "pesticides_tonnes": data["pesticides"]
#     }

#     df = pd.DataFrame([mapped])
#     df = df[yield_features]

#     return float(yield_model.predict(df)[0])


# # =========================
# # 🌱 CROP RECOMMENDATION (RULE BASED)
# # =========================
# def recommend_crop(rainfall, temperature, pesticides):

#     if rainfall >= 300 and temperature >= 22:
#         return "Rice 🌾"

#     elif rainfall >= 200 and temperature >= 25:
#         return "Sugarcane 🌿"

#     elif rainfall < 120:
#         return "Millets 🌱"

#     elif pesticides > 50:
#         return "Cotton 🌼"

#     else:
#         return "Maize 🌽"


# # =========================
# # 📦 DEMAND PREDICTION MODEL
# # =========================
# def predict_demand(data):

#     # 🔥 STEP 1: derive yield automatically
#     yield_value = predict_yield(data)

#     # 🔥 STEP 2: prepare demand input
#     mapped = {
#         "average_rain_fall_mm_per_year": data["rainfall"],
#         "avg_temp": data["temperature"],
#         "pesticides_tonnes": data["pesticides"],
#         "hg/ha_yield": yield_value
#     }

#     df = pd.DataFrame([mapped])
#     df = df[demand_features]

#     return float(demand_model.predict(df)[0])



import pickle
import pandas as pd

# =========================
# LOAD MODELS
# =========================
yield_model = pickle.load(open("models/yield_model.pkl", "rb"))
yield_features = pickle.load(open("models/yield_features.pkl", "rb"))

demand_model = pickle.load(open("models/demand_model.pkl", "rb"))
demand_features = pickle.load(open("models/demand_features.pkl", "rb"))


# =========================
# 🌾 YIELD PREDICTION MODEL
# =========================
def predict_yield(data):

    mapped = {
        "average_rain_fall_mm_per_year": data["rainfall"],
        "avg_temp": data["temperature"],
        "pesticides_tonnes": data["pesticides"]
    }

    df = pd.DataFrame([mapped])
    df = df[yield_features]

    return float(yield_model.predict(df)[0])


# =========================
# 🌱 CROP RECOMMENDATION (MULTI-LANGUAGE)
# =========================
def recommend_crop(rainfall, temperature, pesticides, language="English"):

    if rainfall >= 300 and temperature >= 22:
        crop_en = "Rice 🌾"
        crop_te = "బియ్యం 🌾"

    elif rainfall >= 200 and temperature >= 25:
        crop_en = "Sugarcane 🌿"
        crop_te = "చెరకు 🌿"

    elif rainfall < 120:
        crop_en = "Millets 🌱"
        crop_te = "సజ్జలు 🌱"

    elif pesticides > 50:
        crop_en = "Cotton 🌼"
        crop_te = "పత్తి 🌼"

    else:
        crop_en = "Maize 🌽"
        crop_te = "మొక్కజొన్న 🌽"

    # 🔥 Return based on language
    if language == "తెలుగు":
        return crop_te
    else:
        return crop_en


# =========================
# 📦 DEMAND PREDICTION MODEL
# =========================
def predict_demand(data):

    # 🔥 STEP 1: derive yield automatically
    yield_value = predict_yield(data)

    # 🔥 STEP 2: prepare demand input
    mapped = {
        "average_rain_fall_mm_per_year": data["rainfall"],
        "avg_temp": data["temperature"],
        "pesticides_tonnes": data["pesticides"],
        "hg/ha_yield": yield_value
    }

    df = pd.DataFrame([mapped])
    df = df[demand_features]

    return float(demand_model.predict(df)[0])