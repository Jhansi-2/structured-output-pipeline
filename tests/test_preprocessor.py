from src.preprocessor import clean_text


def test_clean_text():
    messy_text = """
    NAME---   John Smith


    E-mail : john@gmail.com!!!


    Skills: Python,   Java,    SQL!!!
    """

    result = clean_text(messy_text)

    assert "John Smith" in result
    assert "john@gmail.com" in result
    assert "Python, Java, SQL!" in result
    assert "\n\n\n" not in result


def test_empty_text():
    assert clean_text("") == ""


def test_whitespace_text():
    assert clean_text("   \n   \n   ") == ""