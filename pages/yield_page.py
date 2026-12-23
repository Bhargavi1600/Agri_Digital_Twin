# import streamlit as st
# from engine.digital_twin import predict_yield, recommend_crop


# def show():

#     st.title("🌾 Crop Yield & Recommendation System")

#     st.markdown("AI-powered system for yield prediction + crop suggestion")

#     # =========================
#     # INPUTS
#     # =========================
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         rain = st.number_input("🌧 Rainfall (mm)", 0.0, 500.0, 150.0)

#     with col2:
#         temp = st.number_input("🌡 Temperature (°C)", 0.0, 50.0, 21.0)

#     with col3:
#         pest = st.number_input("🧪 Pesticides", 0.0, 100.0, 2.0)

#     st.divider()

#     # =========================
#     # PREDICTION BUTTON
#     # =========================
#     if st.button("🚀 Predict"):

#         data = {
#             "rainfall": rain,
#             "temperature": temp,
#             "pesticides": pest
#         }

#         # 🔥 YIELD PREDICTION
#         yield_result = predict_yield(data)

#         # 🔥 CROP RECOMMENDATION (IMPORTANT FIX)
#         crop = recommend_crop(rain, temp, pest)

#         # =========================
#         # OUTPUT
#         # =========================
#         st.success(f"🌾 Predicted Yield: {round(yield_result, 2)}")

#         st.info(f"🌱 Recommended Crop: {crop}")

#         st.markdown("### 📌 Input Summary")

#         st.write(f"🌧 Rainfall: {rain} mm")
#         st.write(f"🌡 Temperature: {temp} °C")
#         st.write(f"🧪 Pesticides: {pest} tonnes")

def show():
    import streamlit as st
    from engine.digital_twin import predict_yield, recommend_crop
    from utils.translator import t

    # =========================
    # 🌐 GLOBAL LANGUAGE (FIXED)
    # =========================
    lang = st.session_state.get("lang", "en")

    # =========================
    # 🧠 TITLE
    # =========================
    st.title(t("🌾 Crop Yield & Recommendation System", lang))
    st.markdown(t(
        "AI-powered system for yield prediction + crop suggestion",
        lang
    ))

    # =========================
    # 📥 INPUTS
    # =========================
    col1, col2, col3 = st.columns(3)

    with col1:
        rain = st.number_input(t("🌧 Rainfall (mm)", lang), 0.0, 500.0, 150.0)

    with col2:
        temp = st.number_input(t("🌡 Temperature (°C)", lang), 0.0, 50.0, 21.0)

    with col3:
        pest = st.number_input(t("🧪 Pesticides", lang), 0.0, 100.0, 2.0)

    st.divider()

    # =========================
    # 🚀 PREDICTION
    # =========================
    if st.button(t("🚀 Predict", lang)):

        data = {
            "rainfall": rain,
            "temperature": temp,
            "pesticides": pest
        }

        # 🔥 MODEL
        yield_result = predict_yield(data)
        crop = recommend_crop(rain, temp, pest)

        # =========================
        # 📊 OUTPUT
        # =========================
        st.success(f"{t('🌾 Predicted Yield', lang)}: {round(yield_result, 2)}")

        st.info(f"{t('🌱 Recommended Crop', lang)}: {t(crop, lang)}")

        st.markdown(f"### {t('📌 Input Summary', lang)}")

        st.write(f"{t('🌧 Rainfall (mm)', lang)}: {rain} mm")
        st.write(f"{t('🌡 Temperature (°C)', lang)}: {temp} °C")
        st.write(f"{t('🧪 Pesticides', lang)}: {pest}")