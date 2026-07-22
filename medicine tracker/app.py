import streamlit as st
from patient_dashboard import patient_dashboard
from doctor_dashboard import doctor_dashboard

st.set_page_config(
    page_title="Medicine Tracker",
    page_icon="💊",
    layout="wide"
)

st.sidebar.title("💊 Medicine Tracker")
role = st.sidebar.radio("Login As", ["Patient", "Doctor"])

st.markdown(
    "<h1 style='text-align:center;color:#2E86C1;'>Medicine Reminder & Tracking System</h1>",
    unsafe_allow_html=True
)

if role == "Patient":
    patient_dashboard()
else:
    doctor_dashboard()
