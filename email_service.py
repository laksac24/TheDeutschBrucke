import os
import smtplib

from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")

print("EMAIL:", EMAIL)
print("PASSWORD:", PASSWORD)

def send_email(receiver, subject, body, doctype):

    message = MIMEMultipart()

    message["From"] = EMAIL
    message["To"] = receiver
    message["Subject"] = subject

    message.attach(MIMEText(body, doctype))

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(EMAIL, PASSWORD)
        smtp.send_message(message)