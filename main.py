import csv
import datetime
import time

from model.student import Student
from service.certificate_generator import CertificateGenerator
from service.email_service import EmailService

def load_students(csv_path) -> list[Student]:
    students = []
    with open(csv_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            student = Student(
                roll_no=row['roll_no'],
                name=row['student_name'],
                stream=row['stream']
            )
            students.append(student)

    return students


def main():
    year = str(datetime.datetime.now().year)
    generator = CertificateGenerator(
        template_path='utils/template.docx',
        output_dir=year
    )

    email_service = EmailService()

    try:
        email_service.connect()
        students = load_students('utils/details.csv')
        for student in students:
            docx_path = generator.generate_docx(student)
            pdf_path = generator.convert_to_pdf(docx_path)
            email_service.send_email(student, pdf_path)

            time.sleep(1)

    except Exception as e:
        print(f"Error: {e}")

    finally:
        email_service.close()
        generator.cleanup_docx()

if __name__ == "__main__":
    main()