from pathlib import Path
from docx2pdf import convert
import docx

from model.student import Student

class CertificateGenerator:
    def __init__(self, template_path: str, output_dir: str):
        self.template_path = template_path
        self.output_dir = Path(output_dir)

        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_docx(self, student: Student) -> Path:
        doc = docx.Document(self.template_path)

        for para in doc.paragraphs:
            para.text = para.text.replace('{{NAME}}', student.name)
            para.text = para.text.replace('{{ROLL_NO}}', student.roll_no)
            para.text = para.text.replace('{{STREAM}}', student.stream)

        safe_name = student.name.replace(" ", "-")

        docx_path = (
            self.output_dir /
            f"{student.stream}-{student.roll_no}-{safe_name}-provisional_degree.docx"
        )

        doc.save(docx_path)
        return docx_path

    def convert_to_pdf(self, docx_path: Path) -> Path:
        pdf_path = docx_path.with_suffix(".pdf")
        convert(str(docx_path), str(pdf_path))

        return pdf_path

    def cleanup_docx(self):
        for file in self.output_dir.glob("*.docx"):
            file.unlink(missing_ok=True)