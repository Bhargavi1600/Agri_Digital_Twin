# import streamlit as st
# from models.data_preprocessing import load_and_merge, feature_engineering
# from engine.sustainability import calculate_sustainability, sustainability_label


# def show():

#     st.title("🌱 Sustainability Index Dashboard")

#     df = feature_engineering(load_and_merge())

#     if df.empty:
#         st.error("Dataset not available")
#         return

#     # =========================
#     # REAL AVERAGE SCENARIO
#     # =========================
#     data = {
#         "rainfall": df["rainfall"].mean() if "rainfall" in df else 0,
#         "temperature": df["temperature"].mean() if "temperature" in df else 0,
#         "pesticides": df["pesticides"].mean() if "pesticides" in df else 0
#     }

#     # =========================
#     # SCORE
#     # =========================
#     score = calculate_sustainability(data)
#     label = sustainability_label(score)

#     # =========================
#     # DISPLAY
#     # =========================
#     st.metric("🌿 Sustainability Score", f"{score:.2f} / 100")
#     st.success(label)

#     # =========================
#     # INSIGHTS
#     # =========================
#     st.subheader("📊 Environmental Summary")

#     st.write("🌧 Avg Rainfall:", round(data["rainfall"], 2))
#     st.write("🌡 Avg Temperature:", round(data["temperature"], 2))
#     st.write("🧪 Avg Pesticides:", round(data["pesticides"], 2))

#     st.info("""
#     Sustainability is calculated using:
#     - Climate stability (rainfall & temperature)
#     - Chemical usage (pesticides)
#     - Environmental stress index
#     """)

def show():
    import streamlit as st
    from models.data_preprocessing import load_and_merge, feature_engineering
    from engine.sustainability import calculate_sustainability, sustainability_label
    from utils.translator import t

    # =========================
    # 🌐 LANGUAGE (FIXED)
    # =========================
    lang = st.session_state.get("lang", "en")

    # =========================
    # 🌱 HEADER
    # =========================
    st.title(t("🌱 Sustainability Index Dashboard", lang))

    df = feature_engineering(load_and_merge())

    if df.empty:
        st.error(t("Dataset not available", lang))
        return

    # =========================
    # 📊 REAL DATA AVG
    # =========================
    data = {
        "rainfall": df["rainfall"].mean() if "rainfall" in df else 0,
        "temperature": df["temperature"].mean() if "temperature" in df else 0,
        "pesticides": df["pesticides"].mean() if "pesticides" in df else 0
    }

    # =========================
    # 🌿 SCORE
    # =========================
    score = calculate_sustainability(data)
    label = sustainability_label(score)

    # =========================
    # 📈 DISPLAY
    # =========================
    st.metric(t("🌿 Sustainability Score", lang), f"{score:.2f} / 100")
    st.success(t(label, lang))   # ✅ FIXED

    # =========================
    # 📊 INSIGHTS
    # =========================
    st.subheader(t("📊 Environmental Summary", lang))

    st.write(f"{t('🌧 Avg Rainfall', lang)}: {round(data['rainfall'], 2)}")
    st.write(f"{t('🌡 Avg Temperature', lang)}: {round(data['temperature'], 2)}")
    st.write(f"{t('🧪 Avg Pesticides', lang)}: {round(data['pesticides'], 2)}")

    st.info(t("""
Sustainability is calculated using:
- Climate stability (rainfall & temperature)
- Chemical usage (pesticides)
- Environmental stress index
""", lang))