# import streamlit as st
# import joblib
# import numpy as np
# #load model
# model = joblib.load("regression_modeljoblib")
# st.title("🎓 CGPA to package Predictor")
# st.write("Enter your CGPA to predict the expected package")
# cgpa=st.number_input(
#     "Enter Cgpa",
#     min_value=0.0,
#     max_value=10.0,
#     step=0.1
# )

# if st.button("Predict Package"):
#     input_data = np.array([[cgpa]])
#     prediction = model.predict(input_data)

#     predicted_package = prediction[0][0]
#     st.success(f"💼 Predicted Package: ₹ {predicted_package:.2f} LPA")



import streamlit as st
import joblib
import numpy as np
import plotly.graph_objects as go

# Page config
st.set_page_config(page_title="CGPA Predictor", page_icon="🎓", layout="wide")

# Load model
model = joblib.load("regression_model.joblib")

# ------------------ HEADER ------------------
st.markdown("""
    <h1 style='text-align: center; color: #2E86C1;'>🎓 CGPA to Package Predictor</h1>
    <p style='text-align: center; font-size:18px; color:gray;'>
    AI-powered prediction of placement packages based on academic performance
    </p>
""", unsafe_allow_html=True)

st.divider()

# ------------------ INPUT SECTION ------------------
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📊 Input")
    cgpa = st.slider(
        "Select your CGPA",
        0.0, 10.0, 7.0, 0.1
    )

with col2:
    st.markdown("### 📌 Current Status")
    st.metric("CGPA", f"{cgpa}")

# ------------------ PREDICTION ------------------
if st.button("🚀 Predict Package", use_container_width=True):

    input_data = np.array([[cgpa]])
    prediction = model.predict(input_data)
    predicted_package = prediction[0][0]

    st.divider()

    # ------------------ RESULT CARDS ------------------
    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("🎓 CGPA", f"{cgpa}")

    with c2:
        st.metric("💼 Predicted Package", f"₹ {predicted_package:.2f} LPA")

    with c3:
        readiness = int((cgpa / 10) * 100)
        st.metric("📊 Readiness Score", f"{readiness}%")

    st.divider()

    # ------------------ INTERACTIVE GRAPH ------------------
    st.markdown("### 📈 CGPA vs Package Trend")

    cgpa_range = np.linspace(0, 10, 100)
    predicted_range = model.predict(cgpa_range.reshape(-1, 1)).flatten()

    fig = go.Figure()

    # Prediction curve
    fig.add_trace(go.Scatter(
        x=cgpa_range,
        y=predicted_range,
        mode='lines',
        name='Prediction Curve',
        line=dict(width=4)
    ))

    # Highlight user point
    fig.add_trace(go.Scatter(
        x=[cgpa],
        y=[predicted_package],
        mode='markers+text',
        name='Your Prediction',
        text=[f"{predicted_package:.2f} LPA"],
        textposition="top center",
        marker=dict(size=12)
    ))

    fig.update_layout(
        xaxis_title="CGPA",
        yaxis_title="Package (LPA)",
        template="plotly_white",
        hovermode="x unified",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    # ------------------ PROGRESS BAR ------------------
    st.markdown("### 📊 Placement Readiness")
    st.progress(readiness)

# ------------------ FOOTER ------------------
st.divider()
st.markdown(
    "<p style='text-align:center; color:gray;'>🚀 Built with Streamlit | ML Project</p>",
    unsafe_allow_html=True
)
