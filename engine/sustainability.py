# import numpy as np

# def calculate_sustainability(data):

#     rainfall = data["rainfall"]
#     temp = data["temperature"]
#     pest = data["pesticides"]

#     # =========================
#     # NORMALIZATION (0–1 scale)
#     # =========================
#     rain_score = max(0, 1 - abs(rainfall - 200) / 300)
#     temp_score = max(0, 1 - abs(temp - 25) / 25)
#     pest_score = max(0, 1 - pest / 100)

#     # =========================
#     # ENVIRONMENTAL PRESSURE
#     # =========================
#     climate_risk = abs(temp - 25) / 25
#     pesticide_risk = pest / 100

#     # =========================
#     # FINAL SCORE
#     # =========================
#     score = (
#         0.35 * rain_score +
#         0.30 * temp_score +
#         0.25 * pest_score +
#         0.10 * (1 - climate_risk)
#     )

#     return float(np.clip(score * 100, 0, 100))


# # =========================
# # CLASSIFICATION (IMPORTANT)
# # =========================
# def sustainability_label(score):

#     if score >= 75:
#         return "🟢 High Sustainability"
#     elif score >= 50:
#         return "🟡 Medium Sustainability"
#     else:
#         return "🔴 Low Sustainability"



import numpy as np

# =========================
# 🌱 SUSTAINABILITY SCORE
# =========================
def calculate_sustainability(data):

    rainfall = data["rainfall"]
    temp = data["temperature"]
    pest = data["pesticides"]

    # =========================
    # NORMALIZATION (0–1 scale)
    # =========================
    rain_score = max(0, 1 - abs(rainfall - 200) / 300)
    temp_score = max(0, 1 - abs(temp - 25) / 25)
    pest_score = max(0, 1 - pest / 100)

    # =========================
    # ENVIRONMENTAL PRESSURE
    # =========================
    climate_risk = abs(temp - 25) / 25
    pesticide_risk = pest / 100

    # =========================
    # FINAL SCORE
    # =========================
    score = (
        0.35 * rain_score +
        0.30 * temp_score +
        0.25 * pest_score +
        0.10 * (1 - climate_risk)
    )

    return float(np.clip(score * 100, 0, 100))


# =========================
# 🌍 MULTI-LANGUAGE LABEL
# =========================
def sustainability_label(score, language="English"):

    if score >= 75:
        en = "🟢 High Sustainability"
        te = "🟢 అధిక సస్టైనబిలిటీ"

    elif score >= 50:
        en = "🟡 Medium Sustainability"
        te = "🟡 మధ్యస్థ సస్టైనబిలిటీ"

    else:
        en = "🔴 Low Sustainability"
        te = "🔴 తక్కువ సస్టైనబిలిటీ"

    # 🔥 Return based on language
    if language == "తెలుగు":
        return te
    else:
        return en