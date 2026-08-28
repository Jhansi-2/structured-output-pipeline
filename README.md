# Structured Output Extraction Pipeline

An AI-powered pipeline that converts messy, unstructured resume text into **validated, structured data** using Google Gemini and Pydantic.

## 🚀 Overview

Resumes often contain inconsistent formatting, extra spaces, missing fields, unusual separators, and other forms of messy text.

This project processes that unstructured information through a reliable extraction pipeline:

```text
Resume PDF / Text
       ↓
PDF Text Extraction
       ↓
Text Preprocessing
       ↓
Gemini AI Extraction
       ↓
Structured JSON
       ↓
Pydantic Validation
       ↓
Validated Resume Data
```

The goal is to make AI-generated structured data more reliable by combining **preprocessing, schema validation, automated testing, and error handling**.

## ✨ Features

* 📄 Upload and process PDF resumes
* 🧹 Clean and normalize messy text
* 🤖 Extract structured information using Google Gemini
* 📦 Convert AI output into structured JSON
* ✅ Validate extracted data with Pydantic
* ⚠️ Detect invalid fields and validation errors
* 🧪 Automated tests using pytest
* 📥 Download extracted data as JSON
* 🖥️ Interactive Streamlit web interface

## 📋 Extracted Fields

The pipeline extracts:

* Name
* Email
* Phone
* Job title
* Company
* Years of experience
* Skills
* Education

## 🛠️ Tech Stack

| Technology    | Purpose                           |
| ------------- | --------------------------------- |
| Python        | Core programming language         |
| Google Gemini | AI-powered information extraction |
| Pydantic      | Schema definition and validation  |
| PyMuPDF       | PDF text extraction               |
| Streamlit     | Web interface                     |
| Pytest        | Automated testing                 |
| python-dotenv | Environment variable management   |

## 📁 Project Structure

```text
structured-output-pipeline/
│
├── app.py
├── README.md
├── requirements.txt
├── pytest.ini
├── .gitignore
│
├── sample_data/
│   └── sample_resume.txt
│
├── src/
│   ├── __init__.py
│   ├── extractor.py
│   ├── pdf_processor.py
│   ├── preprocessor.py
│   ├── schemas.py
│   └── validator.py
│
└── tests/
    ├── __init__.py
    ├── test_extractor.py
    ├── test_pdf_processor.py
    ├── test_preprocessor.py
    └── test_validator.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd structured-output-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows Git Bash:

```bash
source venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Configure Gemini API

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Never commit the `.env` file to GitHub.

The API key is loaded using `python-dotenv`.

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

Upload a resume PDF and click:

**Extract Structured Data**

## 🧪 Run Tests

Run the complete test suite:

```bash
pytest -v
```

The tests cover:

* AI extraction
* PDF text extraction
* Text preprocessing
* Valid structured data
* Invalid email validation
* Invalid experience validation

## 📊 Example Output

Input:

```text
NAME--- John Smith

Software Developer @ Tech Solutions!!!

EXPERIENCE : 3 years

E-mail : john.smith@gmail.com
PHONE : +91-9876543210

SKILLS : Python, Java, SQL!!!

EDUCATION--- B.Tech in Computer Science
```

Output:

```json
{
    "name": "John Smith",
    "email": "john.smith@gmail.com",
    "phone": "+91-9876543210",
    "job_title": "Software Developer",
    "company": "Tech Solutions",
    "experience_years": 3.0,
    "skills": [
        "Python",
        "Java",
        "SQL"
    ],
    "education": [
        "B.Tech in Computer Science"
    ]
}
```

## 🔍 Reliability Approach

The pipeline does not rely solely on the language model.

It uses multiple stages:

### 1. Preprocessing

Normalizes whitespace, line endings, separators, and unnecessary punctuation.

### 2. AI Extraction

Gemini identifies relevant information from the cleaned text.

### 3. Schema Validation

Pydantic validates the AI-generated output against the expected `ResumeData` schema.

### 4. Automated Testing

Pytest verifies the individual components and helps prevent regressions.

## 🎯 Use Cases

This approach can be extended to:

* Resume parsing
* Invoice extraction
* Customer information extraction
* Job application processing
* Document processing
* Form extraction
* Contract information extraction
* Business document automation

## 🔮 Future Improvements

* Support multiple document formats
* Add OCR for scanned PDFs
* Add confidence scores
* Add batch document processing
* Add extraction history
* Add downloadable CSV output
* Improve schema coverage
* Add structured-output evaluation metrics
* Deploy the application online

## 👩‍💻 Author

**Jhansi Sai Laxmi Kammari**

B.Tech Computer Science and Engineering Student

---

⭐ If you find this project useful, consider giving the repository a star.
