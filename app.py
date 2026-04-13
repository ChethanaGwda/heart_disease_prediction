import streamlit as st
import numpy as np
import pickle

# load model
model = pickle.load(open("model.pkl", "rb"))

st.title("❤️ Heart Disease Prediction System")

st.write("Enter patient medical details")

# Age
age = st.number_input(
    "Age",
    help="Enter age of person (years)"
)

# Gender
sex = st.selectbox(
    "Gender",
    ["Female","Male"],
    help="Select Male or Female"
)

# Chest pain
cp = st.selectbox(
    "Chest Pain Type",
    ["0 - Typical Angina (heart pain)",
     "1 - Atypical Angina",
     "2 - Non-anginal pain (not heart related)",
     "3 - Asymptomatic (no pain but problem)"]
)

# Blood pressure
trestbps = st.number_input(
    "Resting Blood Pressure",
    help="Normal range: 90 to 120"
)

# Cholesterol
chol = st.number_input(
    "Cholesterol level",
    help="Normal cholesterol should be below 200"
)

# Sugar
fbs = st.selectbox(
    "Fasting Blood Sugar > 120 ?",
    ["No","Yes"],
    help="Yes means sugar level is high"
)

# ECG
restecg = st.selectbox(
    "Rest ECG Result",
    ["0 - Normal",
     "1 - Minor heart issue",
     "2 - Heart muscle problem"]
)

# heart rate
thalach = st.number_input(
    "Maximum Heart Rate",
    help="Normal range: 60 to 200"
)

# exercise pain
exang = st.selectbox(
    "Exercise induced chest pain",
    ["No","Yes"]
)

# stress level
oldpeak = st.number_input(
    "Oldpeak (heart stress level)",
    help="Higher value means more stress on heart"
)

# slope
slope = st.selectbox(
    "Slope of heart graph",
    ["0 - Upsloping (normal)",
     "1 - Flat (medium risk)",
     "2 - Downsloping (high risk)"]
)

# vessels
ca = st.selectbox(
    "Number of major blood vessels",
    [0,1,2,3],
    help="More blockage increases heart risk"
)

# thal
thal = st.selectbox(
    "Thal test result",
    ["0 - Normal",
     "1 - Fixed defect",
     "2 - Reversible defect",
     "3 - Unknown"]
)

# convert values to model format
sex_val = 1 if sex=="Male" else 0
cp_val = int(cp[0])
fbs_val = 1 if fbs=="Yes" else 0
restecg_val = int(restecg[0])
exang_val = 1 if exang=="Yes" else 0
slope_val = int(slope[0])
thal_val = int(thal[0])

# prediction
if st.button("Predict"):

    input_data = np.array([[age,sex_val,cp_val,trestbps,chol,fbs_val,
                            restecg_val,thalach,exang_val,oldpeak,
                            slope_val,ca,thal_val]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠ Person has Heart Disease")
    else:
        st.success("✅ Person is Healthy")