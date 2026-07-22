import streamlit as st
import csv
import matplotlib.pyplot as plt

DATA_FILE = "data/medicine_data.csv"

def doctor_dashboard():
    st.title("👨‍⚕️ Doctor Dashboard")

    with open(DATA_FILE, newline="") as f:
        data = list(csv.DictReader(f))

    taken = sum(1 for r in data if r["status"] == "Taken")
    not_taken = sum(1 for r in data if r["status"] == "Not Taken")

    st.metric("Total Medicines", len(data))
    st.metric("Taken", taken)
    st.metric("Not Taken", not_taken)

    # 📊 Pie Chart
    fig, ax = plt.subplots()
    ax.pie(
        [taken, not_taken],
        labels=["Taken", "Not Taken"],
        autopct="%1.1f%%",
        startangle=90
    )
    ax.set_title("Patient Medicine Status")

    st.pyplot(fig)

    st.subheader("📋 Patient Records")
    st.table(data)
