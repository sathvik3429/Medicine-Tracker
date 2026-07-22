import streamlit as st
import csv
import smtplib
from email.message import EmailMessage

DATA_FILE = "data/medicine_data.csv"

# 🔴 REAL EMAIL FUNCTION
def send_email_notification(to_email, medicine, time_slot):
    sender_email = "sathvikrudrarapu@gmail.com"        # 🔴 PASTE YOUR GMAIL
    app_password = "qqqcocvigjolhpqy"  # 🔴 PASTE APP PASSWORD HERE

    msg = EmailMessage()
    msg["Subject"] = "💊 Medicine Reminder Alert"
    msg["From"] = sender_email
    msg["To"] = to_email
    msg.set_content(
        f"""
Hello,

This is a reminder to take your medicine.

Medicine: {medicine}
Time: {time_slot}

Please take it on time.

- Medicine Tracker System
        """
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, app_password)
        server.send_message(msg)

def read_data():
    with open(DATA_FILE, newline="") as f:
        return list(csv.DictReader(f))

def write_data(rows):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def patient_dashboard():
    st.title("🧑‍⚕️ Patient Dashboard")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    data = read_data()
    patient_rows = [r for r in data if r["patient_id"] == patient_id]

    if not patient_rows:
        st.error("Patient not found")
        return

    for i, row in enumerate(patient_rows):
        with st.container():
            st.subheader(f"💊 {row['medicine_name']} ({row['time_slot']})")
            st.write(f"Status: **{row['status']}**")

            col1, col2 = st.columns(2)

            if col1.button("✅ Taken", key=f"taken_{i}"):
                row["status"] = "Taken"
                write_data(data)
                st.success("Status updated")

            if col2.button("📧 Send Email Reminder", key=f"mail_{i}"):
                try:
                    send_email_notification(
                        row["email"],
                        row["medicine_name"],
                        row["time_slot"]
                    )
                    st.success("Email sent successfully!")
                except Exception as e:
                    st.error(f"Email failed: {e}")
