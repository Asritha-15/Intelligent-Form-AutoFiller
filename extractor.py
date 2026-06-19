import pdfplumber
from docx import Document
from PIL import Image
import pytesseract
import re
import spacy

nlp = spacy.load("en_core_web_sm")

# PDF Reader
def extract_pdf_text(pdf_file):
    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# DOCX Reader
def extract_docx_text(docx_file):

    doc = Document(docx_file)

    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


# Image OCR
def extract_image_text(image_file):

    image = Image.open(image_file)

    text = pytesseract.image_to_string(image)

    return text


# Name Extraction
def extract_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if (
            len(line.split()) >= 2
            and "@" not in line
            and "|" not in line
            and len(line) < 40
        ):
            return line

    return ""


# Email Extraction
def extract_email(text):

    emails = re.findall(
        r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
        text
    )

    return emails[0] if emails else ""


# Phone Extraction
def extract_phone(text):

    phones = re.findall(
        r'\d{10}',
        text
    )

    return phones[0] if phones else ""


# Skills Extraction
def extract_skills(text):

    skills_list = [
        "Java",
        "Python",
        "Machine Learning",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "React"
    ]

    found = []

    for skill in skills_list:

        if skill.lower() in text.lower():
            found.append(skill)

    return ", ".join(found)