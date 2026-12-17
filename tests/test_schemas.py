import pytest

from pydantic import ValidationError
from app.schemas import CompanyResearch


def test_company_research_valid_data():

    data = {
        "domain": "postman.com",
        "company_overview": "Postman is an API platform. It helps developers build APIs.",
        "target_audience": ["Developers", "API teams"],
        "contact_emails": [
            {
                "email": "support@example.com",
                "source_url": "https://postman.com/contact"
            }
        ],
        "leadership": [
            {
                "name": "John Doe",
                "title": "CEO",
                "linkedin_url": None,
                "source_url": "https://postman.com/company"
            }
        ],
        "confidence_score": 0.9,
        "sources": ["https://postman.com"],
        "status": "success",
        "errors": []
    }

    result = CompanyResearch.model_validate(data)

    assert result.domain == "postman.com"
    assert result.confidence_score == 0.9
    assert len(result.contact_emails) == 1


def test_invalid_confidence_score():

    data = {
        "domain": "postman.com",
        "company_overview": "Postman is an API platform.",
        "confidence_score": 1.5
    }

    with pytest.raises(ValidationError):
        CompanyResearch.model_validate(data)