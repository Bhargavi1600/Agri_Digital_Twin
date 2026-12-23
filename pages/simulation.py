# import streamlit as st
# import pandas as pd
# import plotly.express as px

# from engine.digital_twin import predict_yield, predict_demand
# from engine.sustainability import calculate_sustainability


# def show():

#     st.title("🔮 Agricultural Digital Twin Simulation")

#     st.markdown("""
#     Simulate future agricultural outcomes using AI-based forecasting under evolving climate conditions.
#     """)

#     # =========================
#     # CLEAN INPUT UI (NO SLIDERS)
#     # =========================
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         rainfall = st.number_input("🌧 Rainfall (mm)", min_value=0.0, value=200.0)

#     with col2:
#         temperature = st.number_input("🌡 Temperature (°C)", min_value=0.0, value=25.0)

#     with col3:
#         pesticides = st.number_input("🧪 Pesticides Usage", min_value=0.0, value=20.0)

#     years = st.number_input("📅 Simulation Years", min_value=3, max_value=10, value=5)

#     st.divider()

#     # =========================
#     # RUN SIMULATION
#     # =========================
#     if st.button("🚀 Run Simulation"):

#         results = []

#         for i in range(int(years)):

#             # -------------------------
#             # CLIMATE DRIFT MODEL
#             # -------------------------
#             rain_i = rainfall - (i * 5)        # rainfall slowly decreases
#             temp_i = temperature + (i * 0.3)   # temperature increases
#             pest_i = pesticides                # constant

#             data = {
#                 "rainfall": rain_i,
#                 "temperature": temp_i,
#                 "pesticides": pest_i
#             }

#             # -------------------------
#             # ML PREDICTIONS
#             # -------------------------
#             yield_pred = predict_yield(data)
#             demand_pred = predict_demand(data)
#             sustainability = calculate_sustainability(data)

#             results.append({
#                 "Year": i + 1,
#                 "Rainfall": rain_i,
#                 "Temperature": temp_i,
#                 "Yield": yield_pred,
#                 "Demand": demand_pred,
#                 "Sustainability": sustainability
#             })

#         df = pd.DataFrame(results)

#         # =========================
#         # VISUALIZATION
#         # =========================
#         st.subheader("📊 Simulation Results Over Time")

#         fig1 = px.line(df, x="Year", y="Yield", markers=True, title="Yield Forecast")
#         st.plotly_chart(fig1, use_container_width=True)

#         fig2 = px.line(df, x="Year", y="Demand", markers=True, title="Demand Forecast")
#         st.plotly_chart(fig2, use_container_width=True)

#         fig3 = px.line(df, x="Year", y="Sustainability", markers=True, title="Sustainability Forecast")
#         st.plotly_chart(fig3, use_container_width=True)

#         # =========================
#         # INSIGHT SECTION
#         # =========================
#         st.subheader("💡 Simulation Insight")

#         st.success(f"""
#         📉 Final Year Yield: {df['Yield'].iloc[-1]:.2f}  
#         📦 Final Year Demand: {df['Demand'].iloc[-1]:.2f}  
#         🌱 Final Sustainability: {df['Sustainability'].iloc[-1]:.2f}  
#         """)

#         st.dataframe(df)



import streamlit as st
import pandas as pd
import plotly.express as px

from engine.digital_twin import predict_yield, predict_demand
from engine.sustainability import calculate_sustainability
from utils.translator import t


def show():

    # =========================
    # 🌐 LANGUAGE
    # =========================
    lang = st.session_state.get("lang", "en")

    # =========================
    # 🧠 HEADER
    # =========================
    st.title(t("🔮 Agricultural Digital Twin Simulation", lang))

    st.markdown(t(
        "Simulate future agricultural outcomes using AI-based forecasting under evolving climate conditions.",
        lang
    ))

    # =========================
    # 📥 INPUT UI
    # =========================
    col1, col2, col3 = st.columns(3)

    with col1:
        rainfall = st.number_input(t("🌧 Rainfall (mm)", lang), min_value=0.0, value=200.0)

    with col2:
        temperature = st.number_input(t("🌡 Temperature (°C)", lang), min_value=0.0, value=25.0)

    with col3:
        pesticides = st.number_input(t("🧪 Pesticides Usage", lang), min_value=0.0, value=20.0)

    years = st.number_input(
        t("📅 Simulation Years", lang),
        min_value=3,
        max_value=10,
        value=5
    )

    st.divider()

    # =========================
    # 🚀 RUN SIMULATION
    # =========================
    if st.button(t("🚀 Run Simulation", lang)):

        results = []

        for i in range(int(years)):

            # -------------------------
            # 🌍 CLIMATE DRIFT MODEL
            # -------------------------
            rain_i = rainfall - (i * 5)
            temp_i = temperature + (i * 0.3)
            pest_i = pesticides

            data = {
                "rainfall": rain_i,
                "temperature": temp_i,
                "pesticides": pest_i
            }

            # -------------------------
            # 🤖 ML PREDICTIONS
            # -------------------------
            yield_pred = predict_yield(data)
            demand_pred = predict_demand(data)
            sustainability = calculate_sustainability(data)

            results.append({
                "Year": i + 1,
                "Rainfall": rain_i,
                "Temperature": temp_i,
                "Yield": yield_pred,
                "Demand": demand_pred,
                "Sustainability": sustainability
            })

        df = pd.DataFrame(results)

        # =========================
        # 📊 VISUALIZATION
        # =========================
        st.subheader(t("📊 Simulation Results Over Time", lang))

        fig1 = px.line(df, x="Year", y="Yield", markers=True,
                       title=t("Yield Forecast", lang))
        st.plotly_chart(fig1, use_container_width=True)

        fig2 = px.line(df, x="Year", y="Demand", markers=True,
                       title=t("Demand Forecast", lang))
        st.plotly_chart(fig2, use_container_width=True)

        fig3 = px.line(df, x="Year", y="Sustainability", markers=True,
                       title=t("Sustainability Forecast", lang))
        st.plotly_chart(fig3, use_container_width=True)

        # =========================
        # 💡 INSIGHTS
        # =========================
        st.subheader(t("💡 Simulation Insight", lang))

        st.success(f"""
{t("Final Year Yield", lang)}: {df['Yield'].iloc[-1]:.2f}  
{t("Final Year Demand", lang)}: {df['Demand'].iloc[-1]:.2f}  
{t("Final Sustainability", lang)}: {df['Sustainability'].iloc[-1]:.2f}  
""")

        st.dataframe(df)