# Provisional Degree Automation

Generate provisional degree certificates from a DOCX template and automatically email them to students.

---

## Setup

Install dependencies:

```bash
pip install python-docx python-dotenv
```

---

## Project Structure

```bash
AutoDegree/
│
├── main.py
├── services/
│   ├── email_service.py
│   ├── certificate_generator.py
│
├── models/
│   └── student.py
│
├── utils/
│   ├── details.csv
│   └── template.docx
```

---

## Template

Place your DOCX template inside:

```bash
utils/template.docx
```

Use placeholders inside the document:

```text
{{NAME}}
{{ROLL_NO}}
{{STREAM}}
```

Example:

```text
This is to certify that {{NAME}} bearing roll number
{{ROLL_NO}} from {{STREAM}} has successfully completed
the degree requirements.
```

You can check the sample template for reference.

---

## CSV Format

Student data should be stored in:

```bash
utils/details.csv
```

Required fields:

```csv
roll_no,student_name,stream
101,John Doe,CSE
102,Jane Smith,ECE
103,Alex Brown,MECH
```

---

## Environment Variables

Create a `.env` file:

```env
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_gmail_app_password
```

---

## Gmail App Password

Google SMTP does not allow normal Gmail passwords.

You need to generate an App Password.

### Step 1

Enable 2-Step Verification:

https://myaccount.google.com/security

### Step 2

Open:

https://myaccount.google.com/apppasswords

### Step 3

Generate a password for:

```text
Mail → Other
```

Use the generated password in `.env`.

---

## Run

```bash
python main.py
```

---

## Output

Generated certificates are saved inside:

```bash
2026/
```

Example:

```bash
2026/CSE-101-John_Doe-provisional_degree.docx
```

Each student also receives their certificate as an email attachment.

---