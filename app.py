import json
import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

from src.extractor import ResumeExtractor
from src.pdf_processor import extract_text_from_pdf
from src.preprocessor import clean_text

load_dotenv()


st.set_page_config(
    page_title="Structured Output Pipeline",
    page_icon="📄",
    layout="wide",
)


st.title("📄 Structured Output Extraction Pipeline")
st.write(
    "Turn messy resumes into validated structured data using "
    "Gemini and Pydantic."
)

st.divider()


# Check API key
if not os.getenv("GEMINI_API_KEY"):
    st.error(
        "GEMINI_API_KEY is missing. "
        "Please add it to your .env file."
    )
    st.stop()


uploaded_file = st.file_uploader(
    "Upload a resume PDF",
    type=["pdf"],
)


if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("🚀 Extract Structured Data"):

        try:
            # Save uploaded PDF temporarily.
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf",
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            # Step 1: Extract PDF text.
            with st.spinner("📖 Reading PDF..."):
                raw_text = extract_text_from_pdf(temp_path)

            # Step 2: Preprocess.
            with st.spinner("🧹 Cleaning text..."):
                cleaned_text = clean_text(raw_text)

            # Step 3: Gemini extraction.
            with st.spinner("🤖 Extracting structured data..."):
                extractor = ResumeExtractor()
                result = extractor.extract(cleaned_text)

            # Remove temporary file.
            os.unlink(temp_path)

            st.divider()

            st.subheader("✅ Structured Output")

            result_dict = result.model_dump()

            st.json(result_dict)

            st.divider()

            st.subheader("📋 Extracted Information")

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Name**")
                st.write(result.name or "Not found")

                st.write("**Email**")
                st.write(result.email or "Not found")

                st.write("**Phone**")
                st.write(result.phone or "Not found")

                st.write("**Job Title**")
                st.write(result.job_title or "Not found")

            with col2:
                st.write("**Company**")
                st.write(result.company or "Not found")

                st.write("**Experience**")
                if result.experience_years is not None:
                    st.write(
                        f"{result.experience_years} years"
                    )
                else:
                    st.write("Not found")

                st.write("**Skills**")
                st.write(", ".join(result.skills) or "None found")

                st.write("**Education**")
                st.write(
                    ", ".join(result.education)
                    or "None found"
                )

            st.divider()

            st.subheader("📥 Download JSON")

            json_data = json.dumps(
                result_dict,
                indent=4,
                ensure_ascii=False,
            )

            st.download_button(
                label="Download structured JSON",
                data=json_data,
                file_name="structured_resume.json",
                mime="application/json",
            )

            st.success(
                "Extraction and validation completed successfully!"
            )

        except Exception as exc:

            st.error(
                f"Something went wrong: {exc}"
            )