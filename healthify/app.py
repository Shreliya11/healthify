"""import streamlit as st # type: ignore
import pandas as pd # type: ignore
import joblib  # type: ignore

model  = joblib.load("KKNN_heart.pkl")
scaler = joblib.load("scaler_heart.pkl")
expected_columns = joblib.load("columns.pkl")

st.title("Healtify")
st.markdown("Provide the details")

age = st.slider("age",18,100,40)
sex = st.selectbox("SEX",['M','F'])
chest_pain = st.selectbox("Chest Pain Type", ["ATA","NAP", "TA", "ASY"])
resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80,200,120)
cholesterol = st.number_input("Cholesterol (mg/dL)", 100,600,200)
fasting_bs = st.selectbox("Fasting blood sugar > 120 mg/dL", [0,1])
resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
max_hr = st.slider("MAx Heart Rate", 60 , 220,150)
exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y","N"])
oldpeak = st.slider("Oldpeak (ST Depression)", 0.0,0.6,1.0)
st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

if st.button("Predict"):
    raw_input = {
        'Age' : age,
        'RestingBP' : resting_bp,
        'Cholesterol' : cholesterol,
        'FastingBS' : fasting_bs,
        'MaxHR' : max_hr,
        'Oldpeak' : oldpeak,
        'Sex_' + sex:1,
        'ChestPainType_' + chest_pain:1,
        'RestingECG_' + resting_ecg:1,
        'ExerciseAngina_' + exercise_angina:1,
        'ST_Slope_' + st_slope:1
    }

    input_df = pd.DataFrame([raw_input])

    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[expected_columns]

    scaled_input = scaler.transform(input_df)
    prediction = model.predict(scaled_input)[0] 

    if prediction == 1:
        st.error("High Risk")
    else:
       st.success("Low Risk") """ 
    
import streamlit as st # type: ignore
import pandas as pd # type: ignore
import joblib  # type: ignore

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Healthify - Heart Health",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# 2. LOAD MODELS
# -----------------------------------------------------------------------------
# Using st.cache_resource to load models once and prevent reloading on every interaction
@st.cache_resource
def load_assets():
    try:
        model = joblib.load("KKNN_heart.pkl")
        scaler = joblib.load("scaler_heart.pkl")
        expected_columns = joblib.load("columns.pkl")
        return model, scaler, expected_columns
    except FileNotFoundError:
        st.error("Model files not found. Please ensure .pkl files are in the directory.")
        return None, None, None

model, scaler, expected_columns = load_assets()

# -----------------------------------------------------------------------------
# 3. SIDEBAR & HEADER
# -----------------------------------------------------------------------------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2966/2966486.png", width=100)
    st.title("Healtify")
    st.markdown("### Heart Disease Prediction")
    st.info(
        """
        This application uses a Machine Learning model (KNN) to assess the risk of heart disease based on clinical metrics.
        """
    )
    st.write("---")
    st.caption("© 2024 Healtify AI")

st.markdown(
    """
    <style>
    .main-header {font-size: 2.5rem; color: #FF4B4B; font-weight: 700;}
    .sub-text {font-size: 1.1rem; color: #555;}
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<p class="main-header">🫀 Healtify Diagnostics</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-text">Please provide the patient details below to generate a risk assessment.</p>', unsafe_allow_html=True)
st.divider()

# -----------------------------------------------------------------------------
# 4. INPUT FORM (UI ENHANCEMENT)
# -----------------------------------------------------------------------------
if model is not None:
    # We use a form so the page doesn't reload on every slider movement
    with st.form("health_form"):
        
        # Section 1: Patient Demographics
        st.subheader("👤 Patient Details")
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.slider("Age", 18, 100, 40)
        with col2:
            sex = st.selectbox("Sex", ['M', 'F'])

        st.markdown("---")

        # Section 2: Vitals & Blood Work
        st.subheader("📊 Vitals & Blood Work")
        c1, c2, c3 = st.columns(3)
        
        with c1:
            resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
            cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
        
        with c2:
            fasting_bs = st.selectbox("Fasting BS > 120 mg/dL", [0, 1], help="0: No, 1: Yes")
            max_hr = st.slider("Max Heart Rate", 60, 220, 150)

        with c3:
            resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
            exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"])

        st.markdown("---")

        # Section 3: Heart Specific Metrics
        st.subheader("💓 Advanced Cardiac Metrics")
        d1, d2, d3 = st.columns(3)

        with d1:
            chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
        with d2:
            # Note: I adjusted the slider max from 0.6 to 6.0 because 1.0 (default) cannot be > max
            oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
        with d3:
            st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

        # Submit Button
        st.write("")
        submit_btn = st.form_submit_button("Analyze Health Status", type="primary", use_container_width=True)

    # -----------------------------------------------------------------------------
    # 5. PREDICTION LOGIC
    # -----------------------------------------------------------------------------
    if submit_btn:
        with st.spinner("Processing medical records..."):
            # Raw Input Construction (Same logic as provided)
            raw_input = {
                'Age': age,
                'RestingBP': resting_bp,
                'Cholesterol': cholesterol,
                'FastingBS': fasting_bs,
                'MaxHR': max_hr,
                'Oldpeak': oldpeak,
                'Sex_' + sex: 1,
                'ChestPainType_' + chest_pain: 1,
                'RestingECG_' + resting_ecg: 1,
                'ExerciseAngina_' + exercise_angina: 1,
                'ST_Slope_' + st_slope: 1
            }

            input_df = pd.DataFrame([raw_input])

            # Column Alignment
            for col in expected_columns:
                if col not in input_df.columns:
                    input_df[col] = 0

            input_df = input_df[expected_columns]

            # Scaling and Prediction
            scaled_input = scaler.transform(input_df)
            prediction = model.predict(scaled_input)[0]
            
            # Probability (optional, if model supports it)
            try:
                probs = model.predict_proba(scaled_input)[0]
                confidence = f"{max(probs)*100:.1f}%"
            except:
                confidence = "N/A"

            # -----------------------------------------------------------------------------
            # 6. RESULTS DISPLAY
            # -----------------------------------------------------------------------------
            st.write("---")
            st.subheader("Diagnostic Results")

            if prediction == 1:
                # High Risk UI
                res_col1, res_col2 = st.columns([1, 4])
                with res_col1:
                    st.error("⚠️ HIGH RISK")
                with res_col2:
                    st.markdown(
                        f"""
                        <div style="background-color: #ffebee; padding: 20px; border-radius: 10px; border-left: 5px solid #ff4b4b;">
                            <h4 style="color: #b71c1c; margin:0;">High Probability of Heart Disease Detected</h4>
                            <p style="margin-top:10px;">The model predicts a high risk based on the provided clinical data. Immediate consultation with a cardiologist is recommended.</p>
                        </div>
                        """, 
                        unsafe_allow_html=True
                    )
            else:
                # Low Risk UI
                res_col1, res_col2 = st.columns([1, 4])
                with res_col1:
                    st.success("✅ LOW RISK")
                with res_col2:
                    st.balloons()
                    st.markdown(
                        f"""
                        <div style="background-color: #e8f5e9; padding: 20px; border-radius: 10px; border-left: 5px solid #4caf50;">
                            <h4 style="color: #1b5e20; margin:0;">Low Probability of Heart Disease Detected</h4>
                            <p style="margin-top:10px;">The model predicts a healthy heart profile based on the provided inputs. Continue maintaining a healthy lifestyle.</p>
                        </div>
                        """, 
                        unsafe_allow_html=True
                    )
