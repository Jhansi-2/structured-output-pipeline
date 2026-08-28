from src.validator import validate_resume


def test_valid_resume():
    data = {
        "name": "John Smith",
        "email": "john.smith@gmail.com",
        "phone": "+91 9876543210",
        "job_title": "Software Developer",
        "company": "Tech Solutions",
        "experience_years": 3,
        "skills": ["Python", "Java", "SQL"],
        "education": ["B.Tech Computer Science"],
    }

    result = validate_resume(data)

    assert result.valid is True
    assert result.data is not None
    assert result.data.name == "John Smith"


def test_invalid_email():
    data = {
        "name": "John Smith",
        "email": "invalid-email",
        "phone": None,
        "job_title": None,
        "company": None,
        "experience_years": None,
        "skills": [],
        "education": [],
    }

    result = validate_resume(data)

    assert result.valid is False
    assert len(result.errors) > 0


def test_negative_experience():
    data = {
        "name": "John Smith",
        "email": "john@example.com",
        "phone": None,
        "job_title": None,
        "company": None,
        "experience_years": -5,
        "skills": [],
        "education": [],
    }

    result = validate_resume(data)

    assert result.valid is False
    assert len(result.errors) > 0


def test_document_with_no_target_fields():
    data = {
        "name": None,
        "email": None,
        "phone": None,
        "job_title": None,
        "company": None,
        "experience_years": None,
        "skills": [],
        "education": [],
    }

    result = validate_resume(data)

    assert result.valid is True
    assert result.data is not None
    assert result.data.name is None
    assert result.data.email is None
    assert result.data.phone is None
    assert result.data.job_title is None
    assert result.data.company is None
    assert result.data.experience_years is None
    assert result.data.skills == []
    assert result.data.education == []
