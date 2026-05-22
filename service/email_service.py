import os
import smtplib

from email import encoders
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase

from model.student import Student

class EmailService:
    def __init__(self):
        self.sender_email = os.getenv("SENDER_EMAIL")
        self.sender_password = os.getenv("SENDER_PASSWORD")
        self.smtp = None

    def connect(self):
        self.smtp = smtplib.SMTP('smtp.gmail.com', 587)
        self.smtp.starttls()
        self.smtp.login(
            self.sender_email,
            self.sender_password
        )

    def send_email(self, student: Student, pdf_path):
        msg = MIMEMultipart()

        msg['From'] = self.sender_email
        msg['To'] = student.email
        msg['Subject'] = 'Provisional Degree Certificate'

        body = f""" 
                    Dear {student.name},

                    Please find attached your provisional degree certificate.

                    Best regards,
                    University Administration
                """

        msg.attach(MIMEText(body, 'plain'))

        with open(pdf_path, 'rb') as attachment:
            p = MIMEBase('application', 'octet-stream')
            p.set_payload(attachment.read())

            encoders.encode_base64(p)

            p.add_header(
                'Content-Disposition',
                f'attachment; filename={pdf_path.name}'
            )
            msg.attach(p)

        self.smtp.sendmail(
            self.sender_email,
            student.email,
            msg.as_string()
        )

        print(f"Sent to {student.email}")

    def close(self):
        if self.smtp:
            self.smtp.quit()