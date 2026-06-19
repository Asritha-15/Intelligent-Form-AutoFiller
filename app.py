import streamlit as st
import pandas as pd
import os

from extractor import *

st.title("Intelligent Form Auto-Filler")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx", "png", "jpg", "jpeg"]
)

if uploaded_file:

    file_name = uploaded_file.name

    # Extract Text
    if file_name.endswith(".pdf"):
        text = extract_pdf_text(uploaded_file)

    elif file_name.endswith(".docx"):
        text = extract_docx_text(uploaded_file)

    else:
        text = extract_image_text(uploaded_file)

    # Extract Information
    name = extract_name(text)
    email = extract_email(text)
    phone = extract_phone(text)
    skills = extract_skills(text)

    # Auto Filled Form
    st.subheader("Auto Filled Form")

    name = st.text_input(
        "Name",
        value=name
    )

    email = st.text_input(
        "Email",
        value=email
    )

    phone = st.text_input(
        "Phone",
        value=phone
    )

    skills = st.text_input(
        "Skills",
        value=skills
    )

    # Submit Button
    if st.button("Submit"):

        file_path = "data/submissions.xlsx"

        new_row = {
            "Name": name,
            "Email": email,
            "Phone": phone,
            "Skills": skills
        }

        if os.path.exists(file_path):

            existing = pd.read_excel(file_path)

            updated = pd.concat(
                [existing, pd.DataFrame([new_row])],
                ignore_index=True
            )

        else:

            updated = pd.DataFrame([new_row])

        updated.to_excel(
            file_path,
            index=False
        )

        st.success("Form Submitted Successfully!")

