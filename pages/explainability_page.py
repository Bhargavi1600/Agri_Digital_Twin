# def show():
#     import streamlit as st
#     import pandas as pd
#     import pickle
#     import shap
#     import matplotlib.pyplot as plt

#     # =========================
#     # HEADER
#     # =========================
#     st.title("🧠 AI Yield Explanation Dashboard")
#     st.markdown("### Understand *why* the predicted yield is high or low")

#     # =========================
#     # INPUTS
#     # =========================
#     st.markdown("## ⚙️ Input Parameters")

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         rain = st.number_input("🌧 Rainfall (mm)", 0.0, 500.0, 200.0)

#     with col2:
#         temp = st.number_input("🌡 Temperature (°C)", 0.0, 50.0, 25.0)

#     with col3:
#         pest = st.number_input("🧪 Pesticides", 0.0, 100.0, 20.0)

#     # =========================
#     # LOAD MODEL
#     # =========================
#     model = pickle.load(open("models/yield_model.pkl", "rb"))
#     features = pickle.load(open("models/yield_features.pkl", "rb"))

#     # =========================
#     # PREP DATA
#     # =========================
#     df = pd.DataFrame([{
#         "rainfall": rain,
#         "temperature": temp,
#         "pesticides": pest
#     }])

#     for f in features:
#         if f not in df.columns:
#             df[f] = 0

#     df = df[features]

#     # =========================
#     # PREDICTION
#     # =========================
#     prediction = model.predict(df)[0]

#     st.markdown("## 🌾 Prediction Result")
#     st.success(f"Predicted Yield: {round(prediction, 2)}")

#     # =========================
#     # SHAP EXPLANATION
#     # =========================
#     st.markdown("## 🧠 Why this yield?")

#     explainer = shap.Explainer(model, df)
#     shap_values = explainer(df)
#     impacts = shap_values.values[0]

#     for feature, impact in zip(df.columns, impacts):
#         if impact > 0:
#             st.write(f"✅ {feature} increased yield by {round(impact,2)}")
#         elif impact < 0:
#             st.write(f"⚠️ {feature} decreased yield by {round(abs(impact),2)}")

#     # =========================
#     # FEATURE TABLE
#     # =========================
#     shap_df = pd.DataFrame({
#         "Feature": df.columns,
#         "Impact": impacts
#     }).sort_values(by="Impact", ascending=False)

#     st.markdown("### 📊 Feature Contribution")
#     st.dataframe(shap_df)

#     # =========================
#     # VISUAL
#     # =========================
#     st.markdown("## 📉 Visual Breakdown")

#     fig = plt.figure()
#     shap.plots.waterfall(shap_values[0], show=False)
#     st.pyplot(fig)
#     plt.clf()

#     # =========================
#     # FINAL INSIGHT
#     # =========================
#     top_feature = shap_df.iloc[0]

#     st.markdown("## 💡 Final Insight")

#     if top_feature["Impact"] > 0:
#         st.success(f"Main reason for HIGH yield: {top_feature['Feature']}")
#     else:
#         st.error(f"Main reason for LOW yield: {top_feature['Feature']}")

#     # =========================
#     # 🚀 SUGGESTIONS (FIXED)
#     # =========================
#     st.markdown("## 🚀 Suggestions to Improve Yield")

#     suggestions = []

#     # Rainfall
#     if rain < 150:
#         suggestions.append("🌧 Increase irrigation — rainfall is too low.")
#     elif rain > 400:
#         suggestions.append("🌧 Reduce water exposure — excess rainfall may damage crops.")

#     # Temperature
#     if temp < 15:
#         suggestions.append("🌡 Temperature too low — use greenhouse.")
#     elif temp > 35:
#         suggestions.append("🌡 Temperature too high — use shading.")

#     # Pesticides
#     if pest < 10:
#         suggestions.append("🧪 Increase pesticide usage.")
#     elif pest > 60:
#         suggestions.append("🧪 Reduce pesticide usage.")

#     # SHAP-based
#     for feature, impact in zip(df.columns, impacts):
#         if impact < 0:
#             suggestions.append(f"⚠️ {feature} is negatively impacting yield.")

#     # OUTPUT
#     if suggestions:
#         for s in suggestions:
#             st.info(s)   # changed from warning
#     else:
#         st.success("All conditions are optimal. Maintain current practices.")

def show():
    import streamlit as st
    import pandas as pd
    import pickle
    import shap
    import matplotlib.pyplot as plt
    from utils.translator import t

    # =========================
    # 🌐 LANGUAGE (FIXED)
    # =========================
    lang = st.session_state.get("lang", "en")

    # =========================
    # 🧠 HEADER
    # =========================
    st.title(t("🧠 AI Yield Explanation Dashboard", lang))
    st.markdown(t("### Understand why the predicted yield is high or low", lang))

    # =========================
    # ⚙️ INPUTS
    # =========================
    st.markdown(t("## ⚙️ Input Parameters", lang))

    col1, col2, col3 = st.columns(3)

    with col1:
        rain = st.number_input(t("🌧 Rainfall (mm)", lang), 0.0, 500.0, 200.0)

    with col2:
        temp = st.number_input(t("🌡 Temperature (°C)", lang), 0.0, 50.0, 25.0)

    with col3:
        pest = st.number_input(t("🧪 Pesticides", lang), 0.0, 100.0, 20.0)

    # =========================
    # 📦 LOAD MODEL
    # =========================
    model = pickle.load(open("models/yield_model.pkl", "rb"))
    features = pickle.load(open("models/yield_features.pkl", "rb"))

    # =========================
    # 📊 PREP DATA
    # =========================
    df = pd.DataFrame([{
        "average_rain_fall_mm_per_year": rain,
        "avg_temp": temp,
        "pesticides_tonnes": pest
    }])

    for f in features:
        if f not in df.columns:
            df[f] = 0

    df = df[features]

    # =========================
    # 🌾 PREDICTION
    # =========================
    prediction = model.predict(df)[0]

    st.markdown(t("## 🌾 Prediction Result", lang))
    st.success(f"{t('Predicted Yield', lang)}: {round(prediction, 2)}")

    # =========================
    # 🧠 SHAP EXPLANATION
    # =========================
    st.markdown(t("## 🧠 Why this yield?", lang))

    explainer = shap.Explainer(model, df)   # ✅ FIXED
    shap_values = explainer(df)
    impacts = shap_values.values[0]

    for feature, impact in zip(df.columns, impacts):
        if impact > 0:
            st.write(f"✅ {feature} {t('increased yield by', lang)} {round(impact,2)}")
        elif impact < 0:
            st.write(f"⚠️ {feature} {t('decreased yield by', lang)} {round(abs(impact),2)}")

    # =========================
    # 📊 FEATURE TABLE
    # =========================
    shap_df = pd.DataFrame({
        "Feature": df.columns,
        "Impact": impacts
    }).sort_values(by="Impact", ascending=False)

    st.markdown(t("### 📊 Feature Contribution", lang))
    st.dataframe(shap_df)

    # =========================
    # 📉 VISUAL
    # =========================
    st.markdown(t("## 📉 Visual Breakdown", lang))

    fig = plt.figure()
    shap.plots.waterfall(shap_values[0], show=False)
    st.pyplot(fig)
    plt.clf()

    # =========================
    # 💡 FINAL INSIGHT
    # =========================
    top_feature = shap_df.iloc[0]

    st.markdown(t("## 💡 Final Insight", lang))

    if top_feature["Impact"] > 0:
        st.success(f"{t('Main reason for HIGH yield', lang)}: {top_feature['Feature']}")
    else:
        st.error(f"{t('Main reason for LOW yield', lang)}: {top_feature['Feature']}")

    # =========================
    # 🚀 SUGGESTIONS
    # =========================
    st.markdown(t("## 🚀 Suggestions to Improve Yield", lang))

    suggestions = []

    if rain < 150:
        suggestions.append(t("Increase irrigation — rainfall is too low.", lang))
    elif rain > 400:
        suggestions.append(t("Reduce water exposure — excess rainfall may damage crops.", lang))

    if temp < 15:
        suggestions.append(t("Temperature too low — use greenhouse.", lang))
    elif temp > 35:
        suggestions.append(t("Temperature too high — use shading.", lang))

    if pest < 10:
        suggestions.append(t("Increase pesticide usage.", lang))
    elif pest > 60:
        suggestions.append(t("Reduce pesticide usage.", lang))

    for feature, impact in zip(df.columns, impacts):
        if impact < 0:
            suggestions.append(f"{feature} {t('is negatively impacting yield.', lang)}")

    if suggestions:
        for s in suggestions:
            st.info(s)
    else:
        st.success(t("All conditions are optimal. Maintain current practices.", lang))