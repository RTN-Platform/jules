"""Email Outreach Templates Module

Generate outreach emails in Todd's voice: warm, direct, relationship-first.
"""

import logging
from typing import Dict, Optional
from datetime import datetime


logger = logging.getLogger(__name__)


class EmailTemplateGenerator:
    """Generator for outreach email templates"""

    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize email template generator.

        Args:
            config: Configuration dictionary
        """
        self.config = config or {}
        self.signature = self.config.get("email_outreach", {}).get(
            "signature",
            "Cheers,\nTodd Murray\nResort to Nature"
        )

    def generate_wa_tourism_initial_outreach(
        self,
        contact_name: str,
        company_name: str,
        specific_strength: Optional[str] = None,
        specific_opportunity: Optional[str] = None
    ) -> str:
        """
        Generate initial outreach email for WA Tourism operator prospects.

        Args:
            contact_name: Name of the contact
            company_name: Name of the company
            specific_strength: Specific strength to highlight
            specific_opportunity: Specific opportunity area to mention

        Returns:
            Email text
        """
        subject = f"Creating Legendary Experiences in {company_name.split()[0]} – Partnership Opportunity"

        greeting = f"Hi {contact_name.split()[0]}," if contact_name else "Hi there,"

        # Opening line
        opening = f"I've had a chance to explore {company_name}'s offerings, and I've got to say – you've built something genuinely impressive."

        # Specific strength acknowledgment
        strength_line = ""
        if specific_strength:
            strength_line = f" {specific_strength}. That's the real deal."

        # Opportunity positioning
        opportunity_line = ""
        if specific_opportunity:
            opportunity_line = f"\n\nLooking at your setup, I see a real opportunity: {specific_opportunity}. That's where the real differentiation happens."
        else:
            opportunity_line = "\n\nHere's what caught my attention: You've nailed the experience side. But I think there's a bigger opportunity ahead – one that could set you apart in a way that really matters."

        body = f"""{greeting}

{opening}{strength_line}

I run Resort to Nature, a network of tourism operators who are intentionally building experiences that are good for people and for the places they visit. We work with operators like you who want to lead the conversation on responsible, regenerative tourism. Think sustainability, authentic cultural partnerships, and experiences that guests remember because they made a real difference.{opportunity_line}

I'm not suggesting you change what's working. I'm suggesting you deepen it.

Would you be open to a quick chat? I'd love to understand your vision for where {company_name} heads next and explore whether a partnership makes sense. No pressure – just a conversation between operators who care about what they do.

Let me know a good time.

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    # Legacy alias for backwards compatibility
    def generate_wa_supply_initial_outreach(self, *args, **kwargs):
        """Legacy method - redirects to tourism outreach"""
        return self.generate_wa_tourism_initial_outreach(*args, **kwargs)

    def generate_wa_tourism_followup(
        self,
        contact_name: str,
        company_name: str,
        last_interaction: Optional[str] = None,
        days_since_contact: Optional[int] = None
    ) -> str:
        """
        Generate follow-up email for WA Tourism operator prospects.

        Args:
            contact_name: Name of the contact
            company_name: Name of the company
            last_interaction: Description of last interaction
            days_since_contact: Number of days since last contact

        Returns:
            Email text
        """
        subject = f"Following up - {company_name}"
        greeting = f"Hi {contact_name.split()[0]}," if contact_name else "Hi there,"

        # Context based on last interaction
        if last_interaction:
            context = f"\n\nI wanted to follow up on {last_interaction}."
        elif days_since_contact:
            context = f"\n\nI reached out about {days_since_contact} days ago and wanted to check back in."
        else:
            context = "\n\nI wanted to follow up on my earlier message."

        body = f"""{greeting}

I know you're busy.{context}

I think there's real potential for what Resort to Nature could bring to {company_name} – from sustainability frameworks to Indigenous partnerships to connecting with conscious travelers who specifically seek out experiences aligned with their values.

Do you have 15 minutes this week or next for a quick call?

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    # Legacy alias for backwards compatibility
    def generate_wa_supply_follow_up(self, *args, **kwargs):
        """Legacy method - redirects to tourism followup"""
        return self.generate_wa_tourism_followup(*args, **kwargs)

    def generate_partnership_guide_initial_outreach(
        self,
        candidate_name: str,
        expertise_area: str,
        specific_project: Optional[str] = None,
        referral_source: Optional[str] = None
    ) -> str:
        """
        Generate initial outreach email for Partnership Guide candidates.

        Args:
            candidate_name: Name of the candidate
            expertise_area: Their area of expertise
            specific_project: Specific project to mention
            referral_source: Who referred them

        Returns:
            Email text
        """
        subject = f"Partnership Guide opportunity - {expertise_area}"
        greeting = f"Hi {candidate_name.split()[0]},"

        # Referral opening
        if referral_source:
            opening = f"{referral_source} suggested I reach out to you."
        else:
            opening = "Your background caught my attention."

        # Project context
        project_line = ""
        if specific_project:
            project_line = f"\n\nWe're currently working with {specific_project}, and your expertise in {expertise_area} would be valuable."

        body = f"""{greeting}

{opening}

I'm Todd with Resort to Nature. We run a Partnership Guide program that connects tourism operators with experienced professionals who can help them navigate sustainability transitions, Indigenous partnerships, and authentic tourism development.{project_line}

Your experience in {expertise_area} aligns well with what several of our operator partners are looking for. Would you be interested in learning more about how you could contribute?

Happy to set up a quick call to discuss.

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    # Legacy alias for backwards compatibility
    def generate_tribe_guide_initial_outreach(self, *args, **kwargs):
        """Legacy method - redirects to partnership guide outreach"""
        return self.generate_partnership_guide_initial_outreach(*args, **kwargs)

    def generate_partnership_guide_follow_up(
        self,
        candidate_name: str,
        expertise_area: str,
        specific_need: Optional[str] = None
    ) -> str:
        """
        Generate follow-up email for Partnership Guide candidates.

        Args:
            candidate_name: Name of the candidate
            expertise_area: Their area of expertise
            specific_need: Specific operator need to mention

        Returns:
            Email text
        """
        subject = f"Re: Partnership Guide opportunity"
        greeting = f"Hi {candidate_name.split()[0]},"

        need_line = ""
        if specific_need:
            need_line = f"\n\nOne of our tourism operator partners just expressed a need for {specific_need}, and I immediately thought of you."

        body = f"""{greeting}

Wanted to circle back on the Partnership Guide opportunity.{need_line}

Your {expertise_area} background would make a real difference for operators working to build more sustainable and culturally authentic tourism experiences. The time commitment is flexible and the work is meaningful.

Are you interested in exploring this further?

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    # Legacy alias for backwards compatibility
    def generate_tribe_guide_follow_up(self, *args, **kwargs):
        """Legacy method - redirects to partnership guide followup"""
        return self.generate_partnership_guide_follow_up(*args, **kwargs)

    def generate_linkedin_connection_message(
        self,
        lead_name: str,
        common_ground: Optional[str] = None,
        reason: str = "expand my network in tribal economic development"
    ) -> str:
        """
        Generate LinkedIn connection request message.

        Args:
            lead_name: Name of the lead
            common_ground: Common interest or connection
            reason: Reason for connecting

        Returns:
            Connection message text (max 300 chars for LinkedIn)
        """
        greeting = f"Hi {lead_name.split()[0]},"

        if common_ground:
            message = f"{greeting} I noticed {common_ground}. I work with Resort to Nature building sustainable tourism partnerships. Would love to connect!"
        else:
            message = f"{greeting} I'm Todd with Resort to Nature. We support sustainable tourism operators in WA. I'd love to connect and learn about your work!"

        # Ensure message is under LinkedIn's 300 character limit
        if len(message) > 300:
            message = f"Hi {lead_name.split()[0]}, I'm Todd with Resort to Nature working on sustainable tourism partnerships. Would love to connect!"

        return message

    def generate_linkedin_follow_up_message(
        self,
        lead_name: str,
        company: str,
        value_proposition: str
    ) -> str:
        """
        Generate LinkedIn follow-up message after connection is accepted.

        Args:
            lead_name: Name of the lead
            company: Their company
            value_proposition: What you can offer

        Returns:
            Message text
        """
        greeting = f"Hi {lead_name.split()[0]},"

        body = f"""{greeting}

Thanks for connecting!

I work with Resort to Nature - we're building a network of tourism operators committed to sustainable, culturally authentic experiences. {value_proposition}

I'd love to learn more about {company} and explore if there are ways we could work together. Open to a quick call?

{self.signature}"""

        return body

    def generate_warm_introduction_request(
        self,
        introducer_name: str,
        target_name: str,
        target_company: str,
        reason: str
    ) -> str:
        """
        Generate email requesting a warm introduction.

        Args:
            introducer_name: Person making the introduction
            target_name: Person you want to meet
            target_company: Target's company
            reason: Why you want to connect

        Returns:
            Email text
        """
        subject = f"Introduction request - {target_name}"
        greeting = f"Hi {introducer_name.split()[0]},"

        body = f"""{greeting}

Hope you're doing well!

I'm trying to connect with {target_name} at {target_company}. {reason}

Would you be comfortable making an introduction? No pressure if the timing isn't right.

I can send you a blurb to forward if that's easier.

Thanks for considering!

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    def generate_thank_you_email(
        self,
        contact_name: str,
        what_for: str,
        next_steps: Optional[str] = None
    ) -> str:
        """
        Generate thank you email.

        Args:
            contact_name: Name of the contact
            what_for: What you're thanking them for
            next_steps: Optional next steps

        Returns:
            Email text
        """
        subject = "Thank you"
        greeting = f"Hi {contact_name.split()[0]},"

        next_steps_line = ""
        if next_steps:
            next_steps_line = f"\n\n{next_steps}"

        body = f"""{greeting}

Thanks for {what_for}. I really appreciate it.{next_steps_line}

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    def generate_meeting_request(
        self,
        contact_name: str,
        purpose: str,
        duration: str = "15-20 minutes",
        urgent: bool = False
    ) -> str:
        """
        Generate meeting request email.

        Args:
            contact_name: Name of the contact
            purpose: Purpose of the meeting
            duration: Expected duration
            urgent: Whether this is time-sensitive

        Returns:
            Email text
        """
        subject = f"Quick call - {purpose}"
        greeting = f"Hi {contact_name.split()[0]},"

        urgency_line = ""
        if urgent:
            urgency_line = "\n\nThis is a bit time-sensitive, so I wanted to reach out directly."

        body = f"""{greeting}

I'd like to set up a quick call about {purpose}.{urgency_line}

It should only take {duration}. Do you have availability this week or next?

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    def customize_template(
        self,
        template: Dict[str, str],
        customizations: Dict[str, str]
    ) -> Dict[str, str]:
        """
        Customize an email template with specific details.

        Args:
            template: Email template dict with 'subject' and 'body'
            customizations: Dict of placeholder replacements

        Returns:
            Customized email dict
        """
        customized = {}

        for key, value in template.items():
            customized_value = value
            for placeholder, replacement in customizations.items():
                customized_value = customized_value.replace(f"{{{placeholder}}}", replacement)
            customized[key] = customized_value

        return customized
