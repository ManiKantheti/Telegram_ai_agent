# tools/email_tool.py

import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

def send_email(to, subject, body):

    msg = EmailMessage()
    msg["From"] = os.getenv("EMAIL")
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(
                os.getenv("EMAIL"),
                os.getenv("EMAIL_PASSWORD")
            )
            server.send_message(msg)

        return "Email sent successfully."

    except Exception as e:
        return f"Email failed: {str(e)}"