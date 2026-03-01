import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#  Page Config
st.set_page_config(page_title="Diabetes Health Dashboard", layout="wide")

#  Background Styling (Gradient)
page_bg = """
<style>
.stApp {
    background: linear-gradient(to right, #ff9a9e, #fad0c4, #fad0c4);
    color: black;
}
h1, h2, h3, h4 {
    color: white;
    text-align: center;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

#  Dashboard Title
st.markdown("<h1>🏥 Diabetes Health Dashboard</h1>", unsafe_allow_html=True)

#  Load dynamic values from CSV
df_input = pd.read_csv("shared_data.csv")

# Order same as Home form
parameters = [
    "Pregnancies", "Glucose", "Blood Pressure", "Skin Thickness",
    "Insulin", "BMI", "Diabetes Pedigree Function", "Age"
]

your_values = [
    df_input["Pregnancies"].values[0],
    df_input["Glucose"].values[0],
    df_input["BloodPressure"].values[0],
    df_input["SkinThickness"].values[0],
    df_input["Insulin"].values[0],
    df_input["BMI"].values[0],
    df_input["DiabetesPedigreeFunction"].values[0],
    df_input["Age"].values[0],
]

# Normal ranges for each parameter
normal_ranges = [
    "0-10", "70-140", "80-120", "10-50",
    "15-276", "18.5-24.9", "0-1.5", "20-60"
]

#  Status calculate
status = []
for val, rng in zip(your_values, normal_ranges):
    low, high = map(float, rng.split("-"))
    if low <= val <= high:
        status.append("✅ Normal")
    else:
        status.append("⚠ Out of Range")

#  Detailed Parameters Table
df = pd.DataFrame({
    "Parameter": parameters,
    "Your Value": your_values,
    "Normal Range": normal_ranges,
    "Status": status
})

st.subheader("📋 Detailed Parameters")

#  Table Styling
def color_status(val):
    color = "green" if "✅" in val else "red"
    return f"color: {color}; font-weight: bold;"

styled_df = df.style.set_table_styles(
    [
        {"selector": "th", "props": [
            ("background-color", "#ff9800"),
            ("color", "white"),
            ("font-size", "14px"),
            ("font-weight", "bold"),
            ("text-align", "center"),
            ("border", "1px solid black")
        ]}
    ]
).applymap(color_status, subset=["Status"])


col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.dataframe(styled_df, use_container_width=True, height=280)

#  Charts Section
st.subheader("📊 Charts & Analysis")

chart_type = st.radio("Choose Chart Type:", ["Bar Chart", "Pie Chart", "Histogram"], horizontal=True)

colA, colB, colC = st.columns([1,2,1])
with colB:
    if chart_type == "Bar Chart":
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.bar(parameters, your_values, color="skyblue")
        plt.xticks(rotation=45, fontsize=8)
        plt.ylabel("Values", fontsize=8)
        st.pyplot(fig)

    elif chart_type == "Pie Chart":
        fig, ax = plt.subplots(figsize=(3.5, 3.5))
        ax.pie(your_values, labels=parameters, autopct="%1.1f%%", startangle=90, textprops={'fontsize': 7})
        st.pyplot(fig)

    elif chart_type == "Histogram":
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.hist(your_values, bins=5, color="purple", edgecolor="black")
        plt.xlabel("Values", fontsize=8)
        plt.ylabel("Frequency", fontsize=8)
        st.pyplot(fig)

# ⬅ Go Back Box
st.markdown(
    """
    <div style='border:2px solid #4CAF50; padding:15px; border-radius:10px; 
                background-color:#e8f5e9; text-align:center; margin-top:20px;'>
        <h4>⬅ Want to go back?</h4>
        <a href="http://127.0.0.1:5000/" target="_self">
            <button style="padding:10px 20px; border:none; border-radius:8px; 
                           background-color:#4CAF50; color:white; font-size:16px; cursor:pointer;'>
                ⬅ Go Back to Home
            </button>
        </a>
    </div>
    """,
    unsafe_allow_html=True
)#  Charts Section finish

# ⬅ Responsive Blue Box (Appears at Bottom, Not Fixed)
st.markdown(
    """
    <style>
    .go-home-box {
        margin: 20px auto;
        display: inline-block;
        border: 2px solid #2196F3;
        padding: 12px 22px;
        border-radius: 12px;
        background-color: #2196F3;
        text-align: center;
        color: white;
        font-size: 16px;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease-in-out;
    }
    .go-home-box:hover {
        background-color: #0b79d0;
        border-color: #0b79d0;
        transform: scale(1.05);
    }
    </style>

    <div style="text-align:center;">
        <div class="go-home-box">
            <a href="http://127.0.0.1:5000/" target="_self" style="text-decoration:none; color:white;">
                ⬅ Go Back to Home
            </a>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
