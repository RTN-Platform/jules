"""Tests for research parser module"""

import pytest
from src.research_parser import (
    ResearchParser,
    ContactInfo,
    OperatorResearch,
    TribeGuideCandidate,
    LinkedInLead
)


class TestContactInfoExtraction:
    """Test contact information extraction"""

    def test_extract_email(self):
        parser = ResearchParser()
        text = "Contact: john@example.com for more info"
        contact = parser.extract_contact_info(text)
        assert contact.email == "john@example.com"

    def test_extract_phone(self):
        parser = ResearchParser()
        text = "Call us at (206) 555-1234"
        contact = parser.extract_contact_info(text)
        assert contact.phone == "(206) 555-1234"

    def test_extract_linkedin(self):
        parser = ResearchParser()
        text = "Profile: linkedin.com/in/johnsmith"
        contact = parser.extract_contact_info(text)
        assert "linkedin.com/in/johnsmith" in contact.linkedin


class TestResearchTypeDetection:
    """Test research type auto-detection"""

    def test_detect_operator(self):
        parser = ResearchParser()
        text = "Company: Acme Corp\nBusiness owner looking for opportunities"
        result = parser.detect_research_type(text)
        assert result == "operator"

    def test_detect_tribe_guide(self):
        parser = ResearchParser()
        text = "Tribe Guide candidate with expertise in economic development"
        result = parser.detect_research_type(text)
        assert result == "tribe_guide"

    def test_detect_linkedin(self):
        parser = ResearchParser()
        text = "LinkedIn profile: linkedin.com/in/johnsmith"
        result = parser.detect_research_type(text)
        assert result == "linkedin"


class TestOperatorParsing:
    """Test operator research parsing"""

    def test_parse_operator_basic(self):
        parser = ResearchParser()
        text = """
        Company: Test Company
        Contact: John Smith
        Email: john@test.com
        Category: Technology
        """
        result = parser.parse_operator_research(text)

        assert isinstance(result, OperatorResearch)
        assert result.company_name == "Test Company"
        assert result.contact_info.name == "John Smith"
        assert result.contact_info.email == "john@test.com"
        assert result.product_category == "Technology"


class TestTribeGuideParsing:
    """Test Tribe Guide candidate parsing"""

    def test_parse_tribe_guide_basic(self):
        parser = ResearchParser()
        text = """
        Candidate: Jane Doe
        Email: jane@example.com
        Expertise: Economic Development, Grant Writing
        """
        result = parser.parse_tribe_guide_candidate(text)

        assert isinstance(result, TribeGuideCandidate)
        assert result.candidate_name == "Jane Doe"
        assert result.contact_info.email == "jane@example.com"
        assert len(result.expertise) > 0


class TestLinkedInParsing:
    """Test LinkedIn lead parsing"""

    def test_parse_linkedin_basic(self):
        parser = ResearchParser()
        text = """
        Name: Bob Johnson
        Company: Big Corp
        LinkedIn: linkedin.com/in/bobjohnson
        Title: CEO
        """
        result = parser.parse_linkedin_lead(text)

        assert isinstance(result, LinkedInLead)
        assert result.lead_name == "Bob Johnson"
        assert result.company == "Big Corp"
        assert "linkedin.com/in/bobjohnson" in result.profile_url

    def test_linkedin_requires_url(self):
        parser = ResearchParser()
        text = "Name: Bob Johnson\nCompany: Big Corp"

        with pytest.raises(ValueError, match="LinkedIn URL not found"):
            parser.parse_linkedin_lead(text)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
