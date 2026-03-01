from flask import Flask, render_template, request, redirect, url_for
import pickle
import numpy as np
import pandas as pd
import subprocess

app = Flask(__name__)

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Input values from form
    features = [float(x) for x in request.form.values()]
    final_features = np.array([features])
    scaled_features = scaler.transform(final_features)
    prediction = model.predict(scaled_features)[0]
    probability = model.predict_proba(scaled_features)[0][1] * 100

    result_text = "Diabetic" if prediction == 1 else "NOT Diabetic"

    # Save data for dashboard (shared CSV)
    df = pd.DataFrame([features], columns=[
        "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
        "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"
    ])
    df["Prediction"] = result_text
    df["Probability"] = probability
    df.to_csv("shared_data.csv", index=False)

    return render_template('result.html',
                           result=result_text,
                           probability=round(probability, 2))

@app.route('/dashboard')
def dashboard():
    # Run Streamlit dashboard
    subprocess.Popen(["streamlit", "run", "dashboard_app.py"])
    return redirect("http://localhost:8501")

if __name__ == "__main__":
    app.run(debug=True)
