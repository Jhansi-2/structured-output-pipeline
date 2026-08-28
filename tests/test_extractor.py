from src.extractor import ResumeExtractor


def test_extract_messy_resume():
    messy_resume = """
    
    NAME---   John Smith


    Software Developer @ Tech Solutions!!!

    EXPERIENCE : 3 years


    E-mail : john.smith@gmail.com
    PHONE : +91-9876543210


    SKILLS : Python,   Java, SQL!!!


    EDUCATION--- B.Tech in Computer Science
    
    
    """

    extractor = ResumeExtractor()

    result = extractor.extract(messy_resume)

    assert result.name == "John Smith"
    assert result.email == "john.smith@gmail.com"
    assert result.phone == "+91-9876543210"

    assert result.experience_years == 3.0

    assert "Python" in result.skills
    assert "Java" in result.skills
    assert "SQL" in result.skills

    assert "B.Tech in Computer Science" in result.education