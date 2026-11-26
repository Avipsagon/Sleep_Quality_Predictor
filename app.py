
import streamlit as st
import pandas as pd
import joblib

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Sleep Quality Predictor",
    page_icon="🌙",
    layout="wide"
)

# ==================================================
# 2. SESSION STATE
# ==================================================

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

if "reset_inputs" not in st.session_state:
    st.session_state.reset_inputs = False

if st.session_state.reset_inputs:
    st.session_state.age = 25
    st.session_state.occupation = "Doctor"
    st.session_state.bmi = "Normal"
    st.session_state.sleep_duration = 7.0
    st.session_state.stress = 5
    st.session_state.steps = 6000
    st.session_state.activity = 50
    st.session_state.reset_inputs = False

# ==================================================
# 3. LOAD MODEL
# ==================================================

model_data = joblib.load("sleep_quality_final_model.pkl")

model = model_data["model"]
features = model_data["features"]

# ==================================================
# 4. THEME SELECTOR
# ==================================================

st.sidebar.subheader("🎨 Appearance")

theme = st.sidebar.selectbox(
    "Choose Theme",
    ["Dark Mode", "Light Mode"]
)

if theme == "Dark Mode":
    bg_color = "#0B1020"
    card_color = "#171F35"
    text_color = "#F1F5F9"
    heading_color = "#C4B5FD"
    sidebar_color = "#11182B"
    border_color = "#29334D"
    accent_color = "#A78BFA"
    muted_color = "#AAB5CC"

else:
    bg_color = "#F8FAFC"
    card_color = "#FFFFFF"
    text_color = "#1E293B"
    heading_color = "#243B6B"
    sidebar_color = "#EEF2FF"
    border_color = "#DCE4F0"
    accent_color = "#2563EB"
    muted_color = "#64748B"

# ==================================================
# 5. CUSTOM CSS
# ==================================================

st.markdown(f"""
<style>

.stApp {{
    background-color: {bg_color};
    color: {text_color};
}}

[data-testid="stSidebar"] {{
    background-color: {sidebar_color};
}}

h1, h2, h3 {{
    color: {heading_color} !important;
}}

p, label, .stMarkdown {{
    color: {text_color};
}}

[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: {card_color};
    border: 1px solid {border_color};
    border-radius: 16px;
}}

[data-testid="stMetric"] {{
    background-color: {card_color};
    padding: 18px;
    border-radius: 14px;
    border: 1px solid {border_color};
}}

.stButton > button {{
    background: {accent_color};
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 20px;
    font-weight: bold;
    transition: 0.3s;
}}

.stButton > button:hover {{
    background: {heading_color};
    color: white;
    border: none;
}}

[data-testid="stDataFrame"] {{
    border: 1px solid {border_color};
    border-radius: 12px;
}}

hr {{
    border-color: {border_color};
}}

</style>
""", unsafe_allow_html=True)

# ==================================================
# 6. SIDEBAR
# ==================================================

st.sidebar.markdown(
    f"""
    <div style="background:{card_color}; padding:20px; border-radius:15px; border:1px solid {border_color}; text-align:center; margin-top:10px;">
        <div style="font-size:38px;">🌙</div>
        <h2 style="color:{heading_color}; margin:5px 0;">Sleep Predictor</h2>
        <p style="color:{muted_color}; font-size:13px;">Your personal sleep quality dashboard</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

st.sidebar.subheader("📌 Project Information")

with st.sidebar.container(border=True):
    st.markdown("**🤖 Machine Learning Model**")
    st.write("Decision Tree Classifier")

    st.markdown("**🎯 Prediction Target**")
    st.write("Quality of Sleep")

    st.markdown("**📊 Score Scale**")
    st.write("1–10")

    st.markdown("**📁 Project Type**")
    st.write("Machine Learning")

st.sidebar.divider()

st.sidebar.caption(
    "🌙 Sleep Quality Predictor | Academic Project"
)

# ==================================================
# 7. WELCOME BANNER
# ==================================================

welcome_banner = f"""
<div style="background:linear-gradient(120deg, {card_color}, {sidebar_color}); padding:35px; border-radius:20px; border:1px solid {border_color}; margin-bottom:25px;">
<div style="font-size:42px;">🌙</div>
<h1 style="color:{heading_color}; margin:8px 0; font-size:34px;">Sleep Quality Predictor</h1>
<p style="color:{text_color}; font-size:17px; margin-bottom:8px;">Understand your sleep. Improve your lifestyle.</p>
<p style="color:{muted_color}; font-size:14px; margin-bottom:0;">Discover your predicted sleep quality using machine learning and lifestyle information.</p>
</div>
"""

st.markdown(welcome_banner, unsafe_allow_html=True)

# ==================================================
# 8. PERSONAL DETAILS
# ==================================================

st.subheader("✨ Personal Details")

with st.container(border=True):

    st.caption("Tell us a little about yourself.")

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=25,
            key="age"
        )

    with col2:
        occupation = st.selectbox(
            "Occupation",
            [
                "Doctor",
                "Engineer",
                "Teacher",
                "Nurse",
                "Accountant",
                "Lawyer",
                "Scientist",
                "Software Engineer",
                "Manager",
                "Sales Representative",
                "Salesperson",
                "Other"
            ],
            key="occupation"
        )

    with col3:
        bmi_category = st.selectbox(
            "BMI Category",
            ["Normal", "Overweight", "Obese"],
            key="bmi"
        )

# ==================================================
# 9. SLEEP AND LIFESTYLE DETAILS
# ==================================================

st.subheader("🌿 Sleep & Lifestyle Information")

with st.container(border=True):

    st.caption("Enter your daily sleep and activity details.")

    col1, col2 = st.columns(2)

    with col1:
        sleep_duration = st.number_input(
            "Sleep Duration (hours)",
            min_value=0.0,
            max_value=24.0,
            value=7.0,
            step=0.5,
            key="sleep_duration"
        )

        stress = st.slider(
            "Stress Level",
            min_value=1,
            max_value=10,
            value=5,
            key="stress"
        )

    with col2:
        steps = st.number_input(
            "Daily Steps",
            min_value=0,
            max_value=30000,
            value=6000,
            step=500,
            key="steps"
        )

        activity = st.slider(
            "Physical Activity Level",
            min_value=0,
            max_value=100,
            value=50,
            key="activity"
        )

# ==================================================
# 10. PREDICTION
# ==================================================

st.divider()

st.subheader("🔮 Predict Your Sleep Quality")

st.write(
    "Click below to generate your sleep quality prediction."
)

if st.button("✨ Predict Sleep Quality", use_container_width=True):

    if sleep_duration < 1 or sleep_duration > 16:

        st.error(
            "Please enter a sleep duration between 1 and 16 hours."
        )

    else:

        input_data = {
            "Sleep Duration": sleep_duration,
            "Stress Level": stress,
            "Occupation_Doctor": 1 if occupation == "Doctor" else 0,
            "BMI Category_Normal": 1 if bmi_category == "Normal" else 0,
            "Daily Steps": steps,
            "Age": age,
            "Physical Activity Level": activity
        }

        input_df = pd.DataFrame([input_data])

        input_df = input_df[features]

        prediction = model.predict(input_df)[0]

        # Determine sleep category

        if prediction >= 9:
            category = "Excellent 🌟"
            message = "Excellent! Your predicted sleep quality is very good."
            result_color = "#16A34A"

        elif prediction >= 7:
            category = "Good 😊"
            message = "Good! Your predicted sleep quality is positive."
            result_color = "#2563EB"

        elif prediction >= 5:
            category = "Moderate 😐"
            message = "Moderate. There may be room to improve your sleep habits."
            result_color = "#D97706"

        else:
            category = "Poor 😴"
            message = "Your predicted sleep quality is low. Consider healthier sleep habits."
            result_color = "#DC2626"

        # Save prediction history

        st.session_state.prediction_history.append({
            "Age": age,
            "Sleep Duration": sleep_duration,
            "Stress Level": stress,
            "Predicted Sleep Quality": int(prediction)
        })

        # ------------------------------------------
        # ENHANCED RESULT DASHBOARD
        # ------------------------------------------

        st.divider()

        st.subheader("📊 Your Sleep Quality Result")

        score_percent = int(float(prediction) * 10)

        with st.container(border=True):

            result_html = f"""
<div style="background:linear-gradient(135deg,{card_color},{sidebar_color});border:1px solid {border_color};border-radius:18px;padding:30px 20px;text-align:center;">
<p style="color:{muted_color};font-size:13px;letter-spacing:2px;font-weight:600;margin-bottom:20px;">YOUR PREDICTED SLEEP QUALITY</p>
<div style="width:150px;height:150px;border-radius:50%;background:conic-gradient({result_color} {score_percent}%,{border_color} {score_percent}%);display:flex;align-items:center;justify-content:center;margin:0 auto 22px auto;">
<div style="width:122px;height:122px;border-radius:50%;background:{card_color};display:flex;flex-direction:column;align-items:center;justify-content:center;">
<span style="color:{result_color};font-size:42px;font-weight:800;line-height:1;">{prediction}</span>
<span style="color:{muted_color};font-size:13px;margin-top:5px;">OUT OF 10</span>
</div>
</div>
<h2 style="color:{result_color};font-size:30px;margin:5px 0 12px 0;">{category}</h2>
<p style="color:{text_color};font-size:15px;margin:0;">{message}</p>
</div>
"""

            st.markdown(
                result_html,
                unsafe_allow_html=True
            )

            st.markdown("")

            result_col1, result_col2 = st.columns(2)

            with result_col1:
                st.metric(
                    "Sleep Quality Score",
                    f"{prediction}/10"
                )

            with result_col2:
                st.metric(
                    "Sleep Duration",
                    f"{sleep_duration} hours"
                )

            st.caption(
                "The circular indicator represents your predicted score "
                "on a scale of 1 to 10."
            )

        st.caption(
            "This prediction is for educational purposes only "
            "and is not a medical diagnosis."
        )

# ==================================================
# 11. RESET INPUTS
# ==================================================

st.divider()

if st.button("🔄 Reset Inputs", use_container_width=True):
    st.session_state.reset_inputs = True
    st.rerun()

# ==================================================
# 12. ENHANCED PREDICTION HISTORY
# ==================================================

st.divider()

st.subheader("📜 Prediction History")

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    # Add category to each historical prediction

    def get_category(score):
        if score >= 9:
            return "Excellent 🌟"
        elif score >= 7:
            return "Good 😊"
        elif score >= 5:
            return "Moderate 😐"
        else:
            return "Poor 😴"

    history_df["Category"] = (
        history_df["Predicted Sleep Quality"].apply(get_category)
    )

    # ------------------------------------------
    # SUMMARY CARDS
    # ------------------------------------------

    st.caption("Your prediction activity at a glance.")

    total_predictions = len(history_df)

    average_score = round(
        history_df["Predicted Sleep Quality"].mean(), 2
    )

    highest_score = history_df[
        "Predicted Sleep Quality"
    ].max()

    summary_col1, summary_col2, summary_col3 = st.columns(3)

    with summary_col1:
        st.metric(
            "Total Predictions",
            total_predictions
        )

    with summary_col2:
        st.metric(
            "Average Score",
            f"{average_score}/10"
        )

    with summary_col3:
        st.metric(
            "Highest Score",
            f"{highest_score}/10"
        )

    # ------------------------------------------
    # HISTORY TABLE
    # ------------------------------------------

    st.subheader("📋 Previous Predictions")

    with st.container(border=True):

        st.caption(
            "Review your previous sleep quality predictions."
        )

        display_df = history_df[
            [
                "Age",
                "Sleep Duration",
                "Stress Level",
                "Predicted Sleep Quality",
                "Category"
            ]
        ]

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

    # ------------------------------------------
    # SCORE DISTRIBUTION CHART
    # ------------------------------------------

    st.subheader("📊 Sleep Quality Score Distribution")

    with st.container(border=True):

        chart_data = (
            history_df["Predicted Sleep Quality"]
            .value_counts()
            .sort_index()
        )

        chart_df = pd.DataFrame({
            "Number of Predictions": chart_data
        })

        st.bar_chart(
            chart_df,
            use_container_width=True,
            color=accent_color
        )

        st.caption(
            "This chart shows how frequently each sleep quality "
            "score has been predicted."
        )

    # ------------------------------------------
    # CLEAR HISTORY
    # ------------------------------------------

    st.divider()

    if st.button("🗑️ Clear History", use_container_width=True):

        st.session_state.prediction_history = []
        st.rerun()

else:

    st.info(
        "No prediction history available yet. "
        "Make a prediction first!"
    )

# ==================================================
# 13. FOOTER
# ==================================================

st.divider()

footer = f"""
<div style="background:{card_color}; border:1px solid {border_color}; border-radius:15px; padding:25px; text-align:center;">
<div style="font-size:30px;">🌙</div>
<h3 style="color:{heading_color}; margin:8px 0;">Sleep Quality Predictor</h3>
<p style="color:{muted_color}; font-size:14px;">Machine Learning Academic Project</p>
<p style="color:{muted_color}; font-size:12px;">Understand your sleep. Improve your lifestyle.</p>
</div>
"""

st.markdown(footer, unsafe_allow_html=True)
