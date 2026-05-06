import smtplib
import os
from email.mime.text import MIMEText

GMAIL_USER = os.environ["GMAIL_USER"]
GMAIL_PASSWORD = os.environ["GMAIL_APP_PASSWORD"]

def send_alert(analysis):
    msg = MIMEText(analysis)
    msg["Subject"] = "🚨 CI/CD Pipeline Failed - AI Analysis"
    msg["From"] = GMAIL_USER
    msg["To"] = GMAIL_USER

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(GMAIL_USER, GMAIL_PASSWORD)
        server.send_message(msg)
        print("Alert email sent! ✅")

if __name__ == "__main__":
    send_alert("Test alert from pipeline monitor!")
