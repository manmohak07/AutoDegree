from email import encoders
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from docx2pdf import convert
from pathlib import Path
import csv
import datetime
import docx
import os
import smtplib
import time

now = datetime.datetime.now()
year = str(now.year)

os.makedirs(year, exist_ok=True)

try:
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()

    s.login(
        os.getenv('SENDER_EMAIL'),
        os.getenv('SENDER_PASSWORD')
    )

except Exception as e:
    print(f"SMTP setup failed: {e}")
    exit(1)

# Read Student details from CSV and process each student
with open('utils/details.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        msg = MIMEMultipart()
        msg['From'] = os.getenv('SENDER_EMAIL')
        msg['Subject'] = 'Provisional Degree Certificate'

        roll_no = row['roll_no']
        name = row['student_name']
        stream = row['stream']

        # fetch tempate
        doc = docx.Document('utils/template.docx')

        for para in doc.paragraphs:
            para.text = para.text.replace('{{NAME}}', name)
            para.text = para.text.replace('{{ROLL_NO}}', roll_no)
            para.text = para.text.replace('{{STREAM}}', stream)

        docx_filename = (
            f'{year}/{stream}-{roll_no}-{name}-provisional_degree.docx'
        )

        pdf_filename = (
            f'{year}/{stream}-{roll_no}-{name}-provisional_degree.pdf'
        )

        doc.save(docx_filename)
        convert(docx_filename, pdf_filename)

        receiver_email_id = (
            f'{stream}_{roll_no}_{name}@university.edu.in'
        )

        msg['To'] = receiver_email_id

        body = f""" Dear {name},

                    Please find attached your provisional degree certificate.

                    Best regards,
                    University Administration
                """

        msg.attach(MIMEText(body, 'plain'))

        # Attachment
        with open(pdf_filename, 'rb') as attachment:

            p = MIMEBase('application', 'octet-stream')

            p.set_payload(attachment.read())

            encoders.encode_base64(p)

            p.add_header(
                'Content-Disposition',
                f'attachment; filename={os.path.basename(pdf_filename)}'
            )

            msg.attach(p)

        try:
            s.sendmail(
                os.getenv('SENDER_EMAIL'),
                receiver_email_id,
                msg.as_string()
            )
            print(f"Sent to {receiver_email_id}")
        except Exception as e:
            print(f"Failed for {receiver_email_id}: {e}")

        time.sleep(1)
s.quit()

folder = Path(year)
for file in folder.glob('*.docx'):
    if file.is_file():
        file.unlink(missing_ok=True)  # Will not crash if the file is missing