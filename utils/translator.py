def t(text, lang):
    translations = {
        "te": {

            # =========================
            # 🧠 EXPLAINABILITY PAGE
            # =========================
            "🧠 AI Yield Explanation Dashboard": "🧠 ఎఐ దిగుబడి వివరణ డ్యాష్‌బోర్డ్",
            "### Understand why the predicted yield is high or low": "### దిగుబడి ఎందుకు ఎక్కువ లేదా తక్కువగా ఉందో తెలుసుకోండి",

            "## ⚙️ Input Parameters": "## ⚙️ ఇన్‌పుట్ పరామితులు",
            "🌧 Rainfall (mm)": "🌧 వర్షపాతం (మిల్లీమీటర్లు)",
            "🌡 Temperature (°C)": "🌡 ఉష్ణోగ్రత (°C)",
            "🧪 Pesticides": "🧪 పురుగుమందులు",

            "## 🌾 Prediction Result": "## 🌾 అంచనా ఫలితం",
            "Predicted Yield": "అంచనా దిగుబడి",

            "## 🧠 Why this yield?": "## 🧠 ఈ దిగుబడి ఎందుకు వచ్చింది?",
            "increased yield by": "దిగుబడిని పెంచింది",
            "decreased yield by": "దిగుబడిని తగ్గించింది",

            "### 📊 Feature Contribution": "### 📊 లక్షణాల ప్రభావం",
            "## 📉 Visual Breakdown": "## 📉 విజువల్ విశ్లేషణ",

            "## 💡 Final Insight": "## 💡 తుది విశ్లేషణ",
            "Main reason for HIGH yield": "అధిక దిగుబడి కారణం",
            "Main reason for LOW yield": "తక్కువ దిగుబడి కారణం",

            "## 🚀 Suggestions to Improve Yield": "## 🚀 దిగుబడి పెంచడానికి సూచనలు",

            "Increase irrigation — rainfall is too low.": "వర్షపాతం తక్కువగా ఉంది — నీటి సరఫరా పెంచండి",
            "Reduce water exposure — excess rainfall may damage crops.": "వర్షపాతం ఎక్కువ — నీరు తగ్గించండి",

            "Temperature too low — use greenhouse.": "ఉష్ణోగ్రత తక్కువ — గ్రీన్‌హౌస్ ఉపయోగించండి",
            "Temperature too high — use shading.": "ఉష్ణోగ్రత ఎక్కువ — నీడ కల్పించండి",

            "Increase pesticide usage.": "పురుగుమందులు పెంచండి",
            "Reduce pesticide usage.": "పురుగుమందులు తగ్గించండి",

            "is negatively impacting yield.": "దిగుబడిపై ప్రతికూల ప్రభావం చూపుతోంది",

            "All conditions are optimal. Maintain current practices.": "అన్ని పరిస్థితులు సరైనవి — అలాగే కొనసాగించండి",

            # =========================
            # 📦 DEMAND PAGE
            # =========================
            "📦 Crop Demand Prediction System": "📦 పంట డిమాండ్ అంచనా వ్యవస్థ",
            "Predict crop demand using AI + yield simulation": "AI + దిగుబడి సిమ్యులేషన్ ఉపయోగించి డిమాండ్ అంచనా వేయండి",

            "🌾 Expected Yield": "🌾 అంచనా దిగుబడి",

            "🔮 Predict Demand": "🔮 డిమాండ్ అంచనా వేయండి",
            "📦 Predicted Crop Demand": "📦 అంచనా వేసిన పంట డిమాండ్",

            "📊 Model Mean Squared Error (MSE)": "📊 మోడల్ లోపం (MSE)",
            "📊 Analysis": "📊 విశ్లేషణ",

            "AI uses yield + climate + input features for demand prediction":
            "AI దిగుబడి + వాతావరణం + ఇన్‌పుట్ ఆధారంగా డిమాండ్ అంచనా వేస్తుంది",

            # =========================
            # 🔮 SIMULATION PAGE
            # =========================
            "🔮 Agricultural Digital Twin Simulation": "🔮 వ్యవసాయ డిజిటల్ ట్విన్ అనుకరణ",

            "Simulate future agricultural outcomes using AI-based forecasting under evolving climate conditions.":
            "మారుతున్న వాతావరణ పరిస్థితుల్లో భవిష్యత్ వ్యవసాయ ఫలితాలను అంచనా వేయండి",

            "📅 Simulation Years": "📅 అనుకరణ సంవత్సరాలు",
            "🚀 Run Simulation": "🚀 అనుకరణ ప్రారంభించండి",

            "📊 Simulation Results Over Time": "📊 కాలక్రమంలో ఫలితాలు",
            "💡 Simulation Insight": "💡 విశ్లేషణ",

            "Final Year Yield": "చివరి సంవత్సర దిగుబడి",
            "Final Year Demand": "చివరి సంవత్సర డిమాండ్",
            "Final Sustainability": "చివరి స్థిరత్వం",



            # =========================
            # 🌱 SUSTAINABILITY PAGE
            # =========================
            "🌱 Sustainability Index Dashboard": "🌱 స్థిరత్వ సూచిక డ్యాష్‌బోర్డ్",

            "Dataset not available": "డేటాసెట్ అందుబాటులో లేదు",

            "🌿 Sustainability Score": "🌿 స్థిరత్వ స్కోర్",

            "📊 Environmental Summary": "📊 పర్యావరణ సమగ్ర విశ్లేషణ",

            "🌧 Avg Rainfall": "🌧 సగటు వర్షపాతం",
            "🌡 Avg Temperature": "🌡 సగటు ఉష్ణోగ్రత",
            "🧪 Avg Pesticides": "🧪 సగటు పురుగుమందులు",

            """Sustainability is calculated using:
            - Climate stability (rainfall & temperature)
            - Chemical usage (pesticides)
            - Environmental stress index
            """:
            """స్థిరత్వం లెక్కించబడుతుంది:
            - వాతావరణ స్థిరత్వం (వర్షపాతం & ఉష్ణోగ్రత)
            - రసాయన వినియోగం (పురుగుమందులు)
            - పర్యావరణ ఒత్తిడి సూచిక
            """
        }
    }

    return translations.get(lang, {}).get(text, text)