# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import pickle
# from models.data_preprocessing import load_and_merge, feature_engineering


# def show():

#     # =========================
#     # HEADER
#     # =========================
#     # st.markdown("""
#     # <div style="text-align:center; padding:15px;">
#     #     <h1 style="color:#1f7a4f; font-size:42px;">🌾 AI Agriculture Digital Twin</h1>
#     #     <p style="font-size:18px; color:gray;">
#     #     “Transforming agriculture with intelligence, simulation, and sustainability-driven AI systems.”
#     #     </p>
#     # </div>
#     # """, unsafe_allow_html=True)

#     # =========================
#     # LOAD DATA
#     # =========================
#     try:
#         df = feature_engineering(load_and_merge())
#     except Exception as e:
#         st.error("❌ Data loading failed")
#         st.exception(e)
#         return

#     df = df.copy()

#     # =========================
#     # LOAD MSE (IMPORTANT ADDITION)
#     # =========================
#     try:
#         demand_mse = pickle.load(open("models/demand_mse.pkl", "rb"))
#     except:
#         demand_mse = None

#     # =========================
#     # KPI SECTION
#     # =========================
#     st.markdown("### 📊 Key Performance Indicators")

#     col1, col2, col3 = st.columns(3)

#     col1.metric("🌾 Avg Yield", f"{df['yield'].mean():.2f}")

#     col2.metric(
#         "📦 Demand Model MSE",
#         f"{demand_mse:.2f}" if demand_mse else "Not Available"
#     )

#     if "rainfall" in df.columns:
#         col3.metric("🌧 Avg Rainfall", f"{df['rainfall'].mean():.2f}")
#     else:
#         col3.metric("🌧 Avg Rainfall", "N/A")

#     st.markdown("---")

#     # =========================
#     # TREND ANALYSIS
#     # =========================
#     st.subheader("📈 Agricultural Yield Trends")

#     yearly = df.groupby("year", as_index=False)["yield"].mean()

#     fig = px.line(
#         yearly,
#         x="year",
#         y="yield",
#         markers=True,
#         template="plotly_dark"
#     )

#     st.plotly_chart(fig, use_container_width=True)

#     # =========================
#     # CORRELATION
#     # =========================
#     st.subheader("🔬 Feature Correlation Analysis")

#     numeric_df = df.select_dtypes(include=["number"])

#     if numeric_df.shape[1] > 1:
#         corr = numeric_df.corr()

#         fig2 = px.imshow(
#             corr,
#             text_auto=True,
#             color_continuous_scale="RdBu_r"
#         )

#         st.plotly_chart(fig2, use_container_width=True)

#     # =========================
#     # INSIGHTS
#     # =========================
#     st.markdown("### 💡 Key Insights")

#     st.success("""
#     ✔ Yield depends on rainfall and temperature  
#     ✔ Pesticide usage impacts agricultural efficiency  
#     ✔ Digital twin enables simulation before real farming decisions  
#     ✔ AI improves planning and sustainability
#     """)


import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
from models.data_preprocessing import load_and_merge, feature_engineering


def show():

    # =========================
    # 🌐 GET GLOBAL LANGUAGE
    # =========================
    lang = st.session_state.get("lang", "en")

    # =========================
    # 🌐 LANGUAGE TEXT
    # =========================
    if lang == "te":
        kpi_title = "📊 కీలక పనితీరు సూచికలు"
        avg_yield_txt = "🌾 సగటు దిగుబడి"
        mse_txt = "📦 డిమాండ్ మోడల్ లోపం (MSE)"
        rainfall_txt = "🌧 సగటు వర్షపాతం"
        trend_txt = "📈 వ్యవసాయ దిగుబడి ధోరణులు"
        corr_txt = "🔬 ఫీచర్ సంబంధ విశ్లేషణ"
        insight_txt = "💡 ముఖ్యమైన అవగాహనలు"

        insights = """
✔ దిగుబడి వర్షపాతం మరియు ఉష్ణోగ్రతపై ఆధారపడి ఉంటుంది  
✔ పురుగుమందుల వినియోగం వ్యవసాయ సామర్థ్యాన్ని ప్రభావితం చేస్తుంది  
✔ డిజిటల్ ట్విన్ నిజమైన వ్యవసాయం ముందు సిమ్యులేషన్ చేయడానికి సహాయపడుతుంది  
✔ AI ప్రణాళిక మరియు సస్టైనబిలిటీని మెరుగుపరుస్తుంది
"""
    else:
        kpi_title = "📊 Key Performance Indicators"
        avg_yield_txt = "🌾 Avg Yield"
        mse_txt = "📦 Demand Model MSE"
        rainfall_txt = "🌧 Avg Rainfall"
        trend_txt = "📈 Agricultural Yield Trends"
        corr_txt = "🔬 Feature Correlation Analysis"
        insight_txt = "💡 Key Insights"

        insights = """
✔ Yield depends on rainfall and temperature  
✔ Pesticide usage impacts agricultural efficiency  
✔ Digital twin enables simulation before real farming decisions  
✔ AI improves planning and sustainability
"""

    # =========================
    # 📊 LOAD DATA
    # =========================
    try:
        df = feature_engineering(load_and_merge())
    except Exception as e:
        st.error("❌ Data loading failed")
        st.exception(e)
        return

    df = df.copy()

    # =========================
    # 📦 LOAD MODEL MSE
    # =========================
    try:
        demand_mse = pickle.load(open("models/demand_mse.pkl", "rb"))
    except:
        demand_mse = None

    # =========================
    # 📊 KPI SECTION
    # =========================
    st.markdown(f"### {kpi_title}")

    col1, col2, col3 = st.columns(3)

    col1.metric(avg_yield_txt, f"{df['yield'].mean():.2f}")

    col2.metric(
        mse_txt,
        f"{demand_mse:.2f}" if demand_mse else "N/A"
    )

    if "rainfall" in df.columns:
        col3.metric(rainfall_txt, f"{df['rainfall'].mean():.2f}")
    else:
        col3.metric(rainfall_txt, "N/A")

    st.markdown("---")

    # =========================
    # 📈 TREND ANALYSIS
    # =========================
    st.subheader(trend_txt)

    yearly = df.groupby("year", as_index=False)["yield"].mean()

    fig = px.line(
        yearly,
        x="year",
        y="yield",
        markers=True,
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    # =========================
    # 🔬 CORRELATION HEATMAP
    # =========================
    st.subheader(corr_txt)

    numeric_df = df.select_dtypes(include=["number"])

    if numeric_df.shape[1] > 1:
        corr = numeric_df.corr()

        fig2 = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu_r"
        )

        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Not enough numeric data for correlation")

    # =========================
    # 💡 INSIGHTS
    # =========================
    st.markdown(f"### {insight_txt}")

    st.success(insights)