"""Research Parser Module

Extracts structured data from Claude for Chrome research outputs,
including operator research, LinkedIn profiles, and Tribe Guide candidates.
"""

import re
import logging
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime


logger = logging.getLogger(__name__)


@dataclass
class ContactInfo:
    """Contact information structure"""
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    linkedin: Optional[str] = None
    website: Optional[str] = None
    title: Optional[str] = None
    company: Optional[str] = None


@dataclass
class TourismOperatorResearch:
    """Tourism operator research structure"""
    company_name: str
    contact_info: ContactInfo
    qualification_score: Optional[int] = None
    authenticity_score: Optional[int] = None
    sustainability_score: Optional[int] = None
    online_presence_score: Optional[int] = None
    operational_maturity_score: Optional[int] = None
    strategic_fit_score: Optional[int] = None
    experience_types: List[str] = None
    years_in_operation: Optional[str] = None
    price_range: Optional[str] = None
    sustainability_certifications: Optional[str] = None
    indigenous_partnerships: Optional[str] = None
    awards_credentials: Optional[str] = None
    location: Optional[str] = None
    research_notes: str = ""
    source: str = "Operator Research"
    priority: str = "Medium"
    tags: List[str] = None

    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.experience_types is None:
            self.experience_types = []

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        data = asdict(self)
        data['contact_info'] = asdict(self.contact_info)
        return data


# Legacy alias for backwards compatibility
OperatorResearch = TourismOperatorResearch


@dataclass
class PartnershipGuideCandidate:
    """Partnership Guide candidate structure"""
    candidate_name: str
    contact_info: ContactInfo
    expertise: List[str]
    availability: Optional[str] = None
    geographic_focus: Optional[str] = None
    research_notes: str = ""
    source: str = "Partnership Guide Research"
    priority: str = "Medium"
    tags: List[str] = None

    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.expertise is None:
            self.expertise = []

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        data = asdict(self)
        data['contact_info'] = asdict(self.contact_info)
        return data


# Legacy alias for backwards compatibility
TribeGuideCandidate = PartnershipGuideCandidate


@dataclass
class LinkedInLead:
    """LinkedIn lead structure"""
    lead_name: str
    profile_url: str
    company: str
    title: Optional[str] = None
    location: Optional[str] = None
    research_notes: str = ""
    source: str = "LinkedIn Research"
    priority: str = "Medium"
    tags: List[str] = None

    def __post_init__(self):
        if self.tags is None:
            self.tags = []

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return asdict(self)


class ResearchParser:
    """Parser for extracting structured data from research text"""

    # Email regex pattern
    EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

    # Phone regex pattern (US and international format)
    PHONE_PATTERN = r'(?:\+?[0-9]{1,3}[-.\s]?)?(?:\(?([0-9]{2,4})\)?[-.\s]?)?([0-9]{3,4})[-.\s]?([0-9]{4})'

    # LinkedIn URL pattern
    LINKEDIN_PATTERN = r'(?:https?://)?(?:www\.)?linkedin\.com/(?:in|company)/[\w-]+'

    # Website URL pattern
    WEBSITE_PATTERN = r'(?:https?://)?(?:www\.)?[\w\.-]+\.[\w]{2,}(?:/[\w\.-]*)*'

    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize parser.

        Args:
            config: Configuration dictionary
        """
        self.config = config or {}

    def extract_contact_info(self, text: str) -> ContactInfo:
        """
        Extract contact information from text.

        Args:
            text: Research text

        Returns:
            ContactInfo object
        """
        contact = ContactInfo()

        # Extract email
        email_match = re.search(self.EMAIL_PATTERN, text, re.IGNORECASE)
        if email_match:
            contact.email = email_match.group()

        # Extract phone - capture full match for international numbers
        phone_match = re.search(r'Phone:\s*([+\d\s\(\)-]+)', text, re.IGNORECASE)
        if phone_match:
            contact.phone = phone_match.group(1).strip()

        # Extract LinkedIn URL
        linkedin_match = re.search(self.LINKEDIN_PATTERN, text, re.IGNORECASE)
        if linkedin_match:
            url = linkedin_match.group()
            if not url.startswith('http'):
                url = f"https://{url}"
            contact.linkedin = url

        # Extract website (excluding LinkedIn)
        website_matches = re.finditer(self.WEBSITE_PATTERN, text, re.IGNORECASE)
        for match in website_matches:
            url = match.group()
            if 'linkedin.com' not in url.lower():
                if not url.startswith('http'):
                    url = f"https://{url}"
                contact.website = url
                break

        return contact

    def extract_name_from_context(self, text: str, context_keywords: List[str]) -> Optional[str]:
        """
        Extract a name near context keywords.

        Args:
            text: Text to search
            context_keywords: Keywords to search near (e.g., ['contact:', 'name:'])

        Returns:
            Extracted name or None
        """
        for keyword in context_keywords:
            pattern = rf'{keyword}\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None

    def parse_operator_research(self, text: str) -> TourismOperatorResearch:
        """
        Parse tourism operator research text.

        Args:
            text: Research text

        Returns:
            TourismOperatorResearch object
        """
        logger.info("Parsing tourism operator research")

        # Extract contact info
        contact_info = self.extract_contact_info(text)

        # Extract company name
        company_pattern = r'(?:Company|Business|Organization|Operator):\s*([^\n]+)'
        company_match = re.search(company_pattern, text, re.IGNORECASE)
        company_name = company_match.group(1).strip() if company_match else "Unknown Company"

        # Extract contact name
        name_pattern = r'(?:Contact|Name|Owner|Manager):\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
        name_match = re.search(name_pattern, text, re.IGNORECASE)
        if name_match:
            contact_info.name = name_match.group(1).strip()

        contact_info.company = company_name

        # Extract qualification scores
        qual_score_pattern = r'(?:Qualification Score|Overall Score):\s*(\d+)'
        qual_score_match = re.search(qual_score_pattern, text, re.IGNORECASE)
        qualification_score = int(qual_score_match.group(1)) if qual_score_match else None

        # Extract individual scores (convert percentages to integers)
        auth_pattern = r'Authenticity[^:]*:\s*(\d+)'
        sust_pattern = r'Sustainability[^:]*:\s*(\d+)'
        online_pattern = r'Online Presence[^:]*:\s*(\d+)'
        ops_pattern = r'Operational Maturity[^:]*:\s*(\d+)'
        fit_pattern = r'Strategic Fit[^:]*:\s*(\d+)'

        authenticity_score = int(re.search(auth_pattern, text, re.IGNORECASE).group(1)) if re.search(auth_pattern, text, re.IGNORECASE) else None
        sustainability_score = int(re.search(sust_pattern, text, re.IGNORECASE).group(1)) if re.search(sust_pattern, text, re.IGNORECASE) else None
        online_presence_score = int(re.search(online_pattern, text, re.IGNORECASE).group(1)) if re.search(online_pattern, text, re.IGNORECASE) else None
        operational_maturity_score = int(re.search(ops_pattern, text, re.IGNORECASE).group(1)) if re.search(ops_pattern, text, re.IGNORECASE) else None
        strategic_fit_score = int(re.search(fit_pattern, text, re.IGNORECASE).group(1)) if re.search(fit_pattern, text, re.IGNORECASE) else None

        # Extract location
        location_pattern = r'(?:Location|Address|Based in|Region):\s*([^\n]+)'
        location_match = re.search(location_pattern, text, re.IGNORECASE)
        location = location_match.group(1).strip() if location_match else None

        # Extract years in operation
        years_pattern = r'(?:Years in Operation|Established|Founded):\s*([^\n]+)'
        years_match = re.search(years_pattern, text, re.IGNORECASE)
        years_in_operation = years_match.group(1).strip() if years_match else None

        # Extract price range
        price_pattern = r'(?:Price Range|Pricing):\s*([^\n]+)'
        price_match = re.search(price_pattern, text, re.IGNORECASE)
        price_range = price_match.group(1).strip() if price_match else None

        # Extract experience types
        exp_pattern = r'(?:Experience Types|Experiences|Tours):\s*([^\n]+)'
        exp_match = re.search(exp_pattern, text, re.IGNORECASE)
        experience_types = []
        if exp_match:
            exp_text = exp_match.group(1)
            experience_types = [e.strip() for e in re.split(r'[,;]', exp_text) if e.strip()]

        # Extract sustainability certifications
        cert_pattern = r'(?:Sustainability|Certifications|Eco-certified):\s*([^\n]+)'
        cert_match = re.search(cert_pattern, text, re.IGNORECASE)
        sustainability_certifications = cert_match.group(1).strip() if cert_match else None

        # Extract Indigenous partnerships info
        indigenous_partnerships = "Unknown"
        if re.search(r'(?:No|❌).*Indigenous.*(?:partnership|visible|evident)|Indigenous.*(?:No visible|gap)', text, re.IGNORECASE):
            indigenous_partnerships = "No - Opportunity"
        elif re.search(r'Indigenous.*(?:partnership|collaboration|co-design|active)', text, re.IGNORECASE):
            indigenous_partnerships = "Yes - Active"

        # Extract awards/credentials
        awards_pattern = r'(?:Awards|Credentials|Certifications):\s*([^\n]+)'
        awards_match = re.search(awards_pattern, text, re.IGNORECASE)
        awards_credentials = awards_match.group(1).strip() if awards_match else None

        # Determine priority based on qualification score
        priority = "Medium"
        if qualification_score and qualification_score >= 80:
            priority = "High"
        elif qualification_score and qualification_score < 60:
            priority = "Low"

        # Extract tags
        tags = []
        if location and 'australia' in location.lower():
            tags.append('Western Australia')
        if experience_types:
            tags.extend(experience_types[:2])  # Add first 2 experience types

        return TourismOperatorResearch(
            company_name=company_name,
            contact_info=contact_info,
            qualification_score=qualification_score,
            authenticity_score=authenticity_score,
            sustainability_score=sustainability_score,
            online_presence_score=online_presence_score,
            operational_maturity_score=operational_maturity_score,
            strategic_fit_score=strategic_fit_score,
            experience_types=experience_types,
            years_in_operation=years_in_operation,
            price_range=price_range,
            sustainability_certifications=sustainability_certifications,
            indigenous_partnerships=indigenous_partnerships,
            awards_credentials=awards_credentials,
            location=location,
            research_notes=text,
            priority=priority,
            tags=tags
        )

    def parse_tribe_guide_candidate(self, text: str) -> PartnershipGuideCandidate:
        """
        Parse Partnership Guide candidate research text.

        Args:
            text: Research text from Claude

        Returns:
            PartnershipGuideCandidate object
        """
        logger.info("Parsing Partnership Guide candidate research")

        # Extract contact info
        contact_info = self.extract_contact_info(text)

        # Extract candidate name
        name_pattern = r'(?:Candidate|Name|Expert):\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
        name_match = re.search(name_pattern, text, re.IGNORECASE)
        candidate_name = name_match.group(1).strip() if name_match else "Unknown Candidate"
        contact_info.name = candidate_name

        # Extract expertise areas
        expertise = []
        expertise_pattern = r'(?:Expertise|Skills|Specialization|Areas?):\s*([^\n]+)'
        expertise_match = re.search(expertise_pattern, text, re.IGNORECASE)
        if expertise_match:
            expertise_text = expertise_match.group(1)
            # Split by common delimiters
            expertise = [e.strip() for e in re.split(r'[,;|]', expertise_text) if e.strip()]

        # Look for expertise keywords in the text
        expertise_keywords = [
            'sustainable tourism', 'indigenous partnerships', 'eco-certification',
            'tourism development', 'consulting', 'advisory', 'strategy',
            'cultural tourism', 'responsible tourism', 'regenerative tourism',
            'community tourism', 'accreditation'
        ]
        for keyword in expertise_keywords:
            if keyword in text.lower() and keyword not in [e.lower() for e in expertise]:
                expertise.append(keyword.title())

        # Extract availability
        availability_pattern = r'(?:Availability|Available):\s*([^\n]+)'
        availability_match = re.search(availability_pattern, text, re.IGNORECASE)
        availability = availability_match.group(1).strip() if availability_match else None

        # Extract geographic focus
        geo_pattern = r'(?:Geographic|Location|Region|Area):\s*([^\n]+)'
        geo_match = re.search(geo_pattern, text, re.IGNORECASE)
        geographic_focus = geo_match.group(1).strip() if geo_match else None

        # Determine priority
        priority = "Medium"
        if any(word in text.lower() for word in ['highly recommended', 'excellent fit', 'top candidate']):
            priority = "High"

        return PartnershipGuideCandidate(
            candidate_name=candidate_name,
            contact_info=contact_info,
            expertise=expertise,
            availability=availability,
            geographic_focus=geographic_focus,
            research_notes=text,
            priority=priority,
            tags=expertise[:3]  # Use first 3 expertise areas as tags
        )

    def parse_linkedin_lead(self, text: str) -> LinkedInLead:
        """
        Parse LinkedIn profile research text.

        Args:
            text: Research text from Claude

        Returns:
            LinkedInLead object
        """
        logger.info("Parsing LinkedIn lead research")

        # Extract LinkedIn URL (required)
        linkedin_match = re.search(self.LINKEDIN_PATTERN, text, re.IGNORECASE)
        if not linkedin_match:
            raise ValueError("LinkedIn URL not found in research text")

        profile_url = linkedin_match.group()
        if not profile_url.startswith('http'):
            profile_url = f"https://{profile_url}"

        # Extract name
        name_pattern = r'(?:Name|Profile|Contact):\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
        name_match = re.search(name_pattern, text, re.IGNORECASE)
        lead_name = name_match.group(1).strip() if name_match else "LinkedIn Lead"

        # Extract company
        company_pattern = r'(?:Company|Organization|Employer):\s*([^\n]+)'
        company_match = re.search(company_pattern, text, re.IGNORECASE)
        company = company_match.group(1).strip() if company_match else "Unknown Company"

        # Extract title
        title_pattern = r'(?:Title|Position|Role):\s*([^\n]+)'
        title_match = re.search(title_pattern, text, re.IGNORECASE)
        title = title_match.group(1).strip() if title_match else None

        # Extract location
        location_pattern = r'(?:Location|Based in|Area):\s*([^\n]+)'
        location_match = re.search(location_pattern, text, re.IGNORECASE)
        location = location_match.group(1).strip() if location_match else None

        # Determine priority
        priority = "Medium"
        if any(word in text.lower() for word in ['decision maker', 'c-level', 'founder', 'owner']):
            priority = "High"

        # Extract tags from title and company
        tags = []
        if title:
            tags.append(title.split()[0])  # First word of title
        if location:
            tags.append(location.split(',')[0].strip())  # First part of location

        return LinkedInLead(
            lead_name=lead_name,
            profile_url=profile_url,
            company=company,
            title=title,
            location=location,
            research_notes=text,
            priority=priority,
            tags=tags
        )

    def detect_research_type(self, text: str) -> str:
        """
        Detect the type of research based on content.

        Args:
            text: Research text

        Returns:
            Research type: 'operator', 'partnership_guide', or 'linkedin'
        """
        text_lower = text.lower()

        # Check for Partnership Guide indicators
        partnership_guide_keywords = ['partnership guide', 'consultant', 'advisor', 'expert', 'expertise', 'candidate']
        if any(keyword in text_lower for keyword in partnership_guide_keywords):
            # But not if it's clearly an operator
            if 'qualification score' not in text_lower and 'tourism operator' not in text_lower:
                return 'partnership_guide'

        # Check for LinkedIn indicators
        if 'linkedin.com' in text_lower and 'profile' in text_lower:
            return 'linkedin'

        # Default to operator research
        return 'operator'

    def parse_research(self, text: str, research_type: Optional[str] = None) -> Any:
        """
        Parse research text and return appropriate structure.

        Args:
            text: Research text
            research_type: Type of research ('operator', 'tribe_guide', 'linkedin')
                          If None, will auto-detect

        Returns:
            Appropriate research object
        """
        if research_type is None:
            research_type = self.detect_research_type(text)

        logger.info(f"Parsing research as type: {research_type}")

        if research_type == 'operator':
            return self.parse_operator_research(text)
        elif research_type in ['partnership_guide', 'tribe_guide']:  # Support both for backwards compatibility
            return self.parse_tribe_guide_candidate(text)
        elif research_type == 'linkedin':
            return self.parse_linkedin_lead(text)
        else:
            raise ValueError(f"Unknown research type: {research_type}")
