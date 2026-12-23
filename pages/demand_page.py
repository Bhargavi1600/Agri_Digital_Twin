# import streamlit as st
# import pickle
# from engine.digital_twin import predict_demand


# def show():

#     st.title("📦 Crop Demand Prediction System")
#     st.markdown("Predict crop demand using AI + yield simulation")

#     # =========================
#     # INPUT UI
#     # =========================
#     col1, col2 = st.columns(2)

#     with col1:
#         rainfall = st.number_input("🌧 Rainfall (mm)", 0.0, 500.0, 200.0)
#         temperature = st.number_input("🌡 Temperature (°C)", 0.0, 50.0, 25.0)

#     with col2:
#         pesticides = st.number_input("🧪 Pesticides Usage", 0.0, 100.0, 20.0)
#         yield_val = st.number_input("🌾 Expected Yield", 0.0, 10.0, 3.0)

#     st.divider()

#     # =========================
#     # DATA
#     # =========================
#     data = {
#         "rainfall": rainfall,
#         "temperature": temperature,
#         "pesticides": pesticides,
#         "yield": yield_val
#     }

#     # =========================
#     # LOAD MSE
#     # =========================
#     try:
#         mse = pickle.load(open("models/demand_mse.pkl", "rb"))
#     except:
#         mse = None

#     # =========================
#     # PREDICTION
#     # =========================
#     if st.button("🔮 Predict Demand"):

#         result = predict_demand(data)

#         st.success(f"📦 Predicted Crop Demand: {result:.2f}")

#         # =========================
#         # MODEL ACCURACY (MSE DISPLAY)
#         # =========================
#         if mse:
#             st.info(f"📊 Model Mean Squared Error (MSE): {mse:.2f}")

#         # =========================
#         # INSIGHT BOX
#         # =========================
#         st.markdown("### 📊 Analysis")

#         st.write(f"🌧 Rainfall: {rainfall} mm")
#         st.write(f"🌡 Temperature: {temperature} °C")
#         st.write(f"🧪 Pesticides: {pesticides}")
#         st.write(f"🌾 Yield input: {yield_val}")

#         st.success("AI uses yield + climate + input features for demand prediction")



def show():
    import streamlit as st
    import pickle
    from engine.digital_twin import predict_demand
    from utils.translator import t

    # =========================
    # 🌐 LANGUAGE (FIXED)
    # =========================
    lang = st.session_state.get("lang", "en")

    # =========================
    # 🧠 HEADER
    # =========================
    st.title(t("📦 Crop Demand Prediction System", lang))
    st.markdown(t("Predict crop demand using AI + yield simulation", lang))

    # =========================
    # 📥 INPUT UI
    # =========================
    col1, col2 = st.columns(2)

    with col1:
        rainfall = st.number_input(t("🌧 Rainfall (mm)", lang), 0.0, 500.0, 200.0)
        temperature = st.number_input(t("🌡 Temperature (°C)", lang), 0.0, 50.0, 25.0)

    with col2:
        pesticides = st.number_input(t("🧪 Pesticides Usage", lang), 0.0, 100.0, 20.0)
        yield_val = st.number_input(t("🌾 Expected Yield", lang), 0.0, 10.0, 3.0)

    st.divider()

    data = {
        "rainfall": rainfall,
        "temperature": temperature,
        "pesticides": pesticides,
        "yield": yield_val
    }

    # =========================
    # 📦 LOAD MSE
    # =========================
    try:
        mse = pickle.load(open("models/demand_mse.pkl", "rb"))
    except:
        mse = None

    # =========================
    # 🔮 PREDICTION
    # =========================
    if st.button(t("🔮 Predict Demand", lang)):

        result = predict_demand(data)

        st.success(f"{t('📦 Predicted Crop Demand', lang)}: {result:.2f}")

        if mse:
            st.info(f"{t('📊 Model Mean Squared Error (MSE)', lang)}: {mse:.2f}")

        st.markdown(f"### {t('📊 Analysis', lang)}")

        st.write(f"{t('🌧 Rainfall (mm)', lang)}: {rainfall}")
        st.write(f"{t('🌡 Temperature (°C)', lang)}: {temperature}")
        st.write(f"{t('🧪 Pesticides Usage', lang)}: {pesticides}")
        st.write(f"{t('🌾 Expected Yield', lang)}: {yield_val}")

        st.success(
            t("AI uses yield + climate + input features for demand prediction", lang)
        )