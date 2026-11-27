import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Prediksi Dropout Siswa", page_icon="🎓", layout="wide")

@st.cache_resource
def load_model():
    model = joblib.load('model/model.joblib')
    feature_names = joblib.load('model/feature_names.joblib')
    return model, feature_names

model, feature_names = load_model()

st.title("🎓 Prediksi Dropout Siswa — Jaya Jaya Institut")
st.markdown("Aplikasi ini memprediksi apakah seorang siswa berpotensi **dropout** atau **graduate** berdasarkan data akademik dan demografinya.")

st.sidebar.header("📋 Input Data Siswa")

with st.sidebar:
    marital_status = st.selectbox("Marital Status", [1, 2, 3, 4, 5, 6], format_func=lambda x: {1: "Single", 2: "Married", 3: "Widower", 4: "Divorced", 5: "Facto Union", 6: "Legally Separated"}.get(x, str(x)))
    application_mode = st.number_input("Application Mode", min_value=1, max_value=57, value=17)
    application_order = st.slider("Application Order", 0, 9, 1)
    course = st.number_input("Course ID", min_value=1, max_value=9999, value=171)
    daytime_evening = st.selectbox("Attendance", [1, 0], format_func=lambda x: "Daytime" if x == 1 else "Evening")
    prev_qualification = st.number_input("Previous Qualification", min_value=1, max_value=43, value=1)
    prev_qualification_grade = st.number_input("Previous Qualification Grade", 0.0, 200.0, 120.0, step=0.1)
    nacionality = st.number_input("Nationality", min_value=1, max_value=109, value=1)
    mothers_qualification = st.number_input("Mother's Qualification", min_value=1, max_value=44, value=19)
    fathers_qualification = st.number_input("Father's Qualification", min_value=1, max_value=44, value=12)
    mothers_occupation = st.number_input("Mother's Occupation", min_value=0, max_value=194, value=5)
    fathers_occupation = st.number_input("Father's Occupation", min_value=0, max_value=194, value=9)
    admission_grade = st.number_input("Admission Grade", 0.0, 200.0, 127.0, step=0.1)
    displaced = st.selectbox("Displaced", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
    special_needs = st.selectbox("Educational Special Needs", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
    debtor = st.selectbox("Debtor", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
    tuition_up_to_date = st.selectbox("Tuition Fees Up to Date", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No")
    gender = st.selectbox("Gender", [1, 0], format_func=lambda x: "Male" if x == 1 else "Female")
    scholarship = st.selectbox("Scholarship Holder", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
    age = st.slider("Age at Enrollment", 17, 70, 20)
    international = st.selectbox("International", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")

st.sidebar.subheader("📚 Data Akademik Semester 1")
with st.sidebar:
    cu1_credited = st.number_input("1st Sem Credited", 0, 50, 0)
    cu1_enrolled = st.number_input("1st Sem Enrolled", 0, 50, 6)
    cu1_evaluations = st.number_input("1st Sem Evaluations", 0, 50, 6)
    cu1_approved = st.number_input("1st Sem Approved", 0, 50, 5)
    cu1_grade = st.number_input("1st Sem Grade", 0.0, 20.0, 12.0, step=0.1)
    cu1_without_eval = st.number_input("1st Sem Without Evaluations", 0, 20, 0)

st.sidebar.subheader("📚 Data Akademik Semester 2")
with st.sidebar:
    cu2_credited = st.number_input("2nd Sem Credited", 0, 50, 0)
    cu2_enrolled = st.number_input("2nd Sem Enrolled", 0, 50, 6)
    cu2_evaluations = st.number_input("2nd Sem Evaluations", 0, 50, 6)
    cu2_approved = st.number_input("2nd Sem Approved", 0, 50, 5)
    cu2_grade = st.number_input("2nd Sem Grade", 0.0, 20.0, 12.0, step=0.1)
    cu2_without_eval = st.number_input("2nd Sem Without Evaluations", 0, 20, 0)

st.sidebar.subheader("📊 Faktor Ekonomi")
with st.sidebar:
    unemployment_rate = st.number_input("Unemployment Rate", 0.0, 30.0, 10.8, step=0.1)
    inflation_rate = st.number_input("Inflation Rate", -5.0, 10.0, 1.4, step=0.1)
    gdp = st.number_input("GDP", -10.0, 10.0, 1.74, step=0.01)

input_data = pd.DataFrame([[
    marital_status, application_mode, application_order, course, daytime_evening,
    prev_qualification, prev_qualification_grade, nacionality,
    mothers_qualification, fathers_qualification, mothers_occupation, fathers_occupation,
    admission_grade, displaced, special_needs, debtor, tuition_up_to_date,
    gender, scholarship, age, international,
    cu1_credited, cu1_enrolled, cu1_evaluations, cu1_approved, cu1_grade, cu1_without_eval,
    cu2_credited, cu2_enrolled, cu2_evaluations, cu2_approved, cu2_grade, cu2_without_eval,
    unemployment_rate, inflation_rate, gdp
]], columns=feature_names)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Data Input Siswa")
    st.dataframe(input_data.T.rename(columns={0: "Value"}), use_container_width=True)

with col2:
    st.subheader("Hasil Prediksi")
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    if prediction == 1:
        st.error(f"⚠️ **DROPOUT** (Probabilitas: {probability[1]:.1%})")
        st.markdown("Siswa ini memiliki risiko tinggi untuk dropout. Disarankan untuk memberikan bimbingan khusus.")
    else:
        st.success(f"✅ **GRADUATE** (Probabilitas: {probability[0]:.1%})")
        st.markdown("Siswa ini diprediksi akan menyelesaikan pendidikannya dengan baik.")

    st.metric("Confidence", f"{max(probability):.1%}")
