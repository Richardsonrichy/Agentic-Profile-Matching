from src.tools.requirement_extractor import (
    extract_requirements
)


def test_requirement_extraction():

    query = (
        "React developer with "
        "5 years experience and AWS"
    )

    result = extract_requirements(
        query
    )

    assert "React" in result["skills"]

    assert "AWS" in result["skills"]

    assert result["experience"] == 5

    print(
        "Requirement extraction test passed!"
    )


if __name__ == "__main__":

    test_requirement_extraction()