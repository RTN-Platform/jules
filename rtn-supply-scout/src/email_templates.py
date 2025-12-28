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
            "Todd Murray\nFounder, Resort to Nature\nThe World's Nature Travel Platform"
        )

    def generate_wa_supply_initial_outreach(
        self,
        contact_name: str,
        operator_name: str,
        region: Optional[str] = None,
        specific_hook: Optional[str] = None,
        mutual_connection: Optional[str] = None
    ) -> str:
        """
        Generate initial outreach email for WA operator prospects.

        Args:
            contact_name: Name of the contact
            operator_name: Name of the operator
            region: Western Australia region
            specific_hook: Specific aspect that caught attention
            mutual_connection: Mutual connection to reference

        Returns:
            Email text
        """
        subject = f"Connecting {operator_name} with nature travellers who value authenticity"

        greeting = f"Hi {contact_name.split()[0]}," if contact_name else "Hi there,"

        # Build opening line
        if mutual_connection:
            opening = f"{mutual_connection} mentioned I should connect with you."
        elif region and specific_hook:
            opening = f"I came across {operator_name} while researching standout nature experiences in {region}, and I was genuinely impressed by {specific_hook}."
        elif region:
            opening = f"I came across {operator_name} while researching nature experiences in {region}."
        else:
            opening = f"I came across {operator_name} and was impressed by what you offer."

        body = f"""{greeting}

{opening}

I'm Todd, founder of Resort to Nature. We're building a curated marketplace that connects discerning travellers with authentic, sustainable nature experiences across Western Australia. Rather than the typical OTA approach, we focus on quality over quantity – featuring operators who deliver genuinely memorable experiences.

{operator_name} looks like exactly the kind of partner we'd love to work with.

Would you be open to a quick conversation to explore whether there's a fit? I'd love to learn more about what makes your operation unique.

Warm regards,

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    def generate_wa_supply_follow_up(
        self,
        contact_name: str,
        operator_name: str,
        last_interaction: Optional[str] = None,
        days_since_contact: Optional[int] = None
    ) -> str:
        """
        Generate follow-up email for WA operator prospects.

        Args:
            contact_name: Name of the contact
            operator_name: Name of the operator
            last_interaction: Description of last interaction
            days_since_contact: Number of days since last contact

        Returns:
            Email text
        """
        subject = f"Following up - {operator_name}"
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

We're building out our curated collection of nature experiences and I think {operator_name} would be a fantastic addition. The travellers we're connecting with are looking for exactly the kind of authentic experiences you offer.

Do you have 15 minutes this week or next for a quick call?

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    def generate_tribe_guide_initial_outreach(
        self,
        candidate_name: str,
        expertise_area: str,
        specific_project: Optional[str] = None,
        referral_source: Optional[str] = None
    ) -> str:
        """
        Generate initial outreach email for Tribe Guide candidates.

        Args:
            candidate_name: Name of the candidate
            expertise_area: Their area of expertise
            specific_project: Specific project to mention
            referral_source: Who referred them

        Returns:
            Email text
        """
        subject = f"Tribe Guide opportunity - {expertise_area}"
        greeting = f"Hi {candidate_name.split()[0]},"

        # Referral opening
        if referral_source:
            opening = f"{referral_source} suggested I reach out to you."
        else:
            opening = "Your background caught my attention."

        # Project context
        project_line = ""
        if specific_project:
            project_line = f"\n\nWe're currently working on {specific_project}, and your expertise in {expertise_area} would be valuable."

        body = f"""{greeting}

{opening}

I'm Todd, founder of Resort to Nature. We're building a network of Tribe Guides – content creators, travel professionals, and local experts who help curate and promote authentic nature experiences across Western Australia.{project_line}

Your experience in {expertise_area} aligns well with what we're building. Would you be interested in learning more about how you could be part of this?

Happy to set up a quick call to discuss.

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    def generate_tribe_guide_follow_up(
        self,
        candidate_name: str,
        expertise_area: str,
        specific_need: Optional[str] = None
    ) -> str:
        """
        Generate follow-up email for Tribe Guide candidates.

        Args:
            candidate_name: Name of the candidate
            expertise_area: Their area of expertise
            specific_need: Specific tribal need to mention

        Returns:
            Email text
        """
        subject = f"Re: Tribe Guide opportunity"
        greeting = f"Hi {candidate_name.split()[0]},"

        need_line = ""
        if specific_need:
            need_line = f"\n\nWe're currently looking for someone who can help with {specific_need}, and I immediately thought of you."

        body = f"""{greeting}

Wanted to circle back on the Tribe Guide opportunity.{need_line}

Your {expertise_area} background would be perfect for helping travellers discover authentic nature experiences in Western Australia. The time commitment is flexible and you'd be part of building something meaningful in sustainable tourism.

Are you interested in exploring this further?

{self.signature}"""

        return {
            "subject": subject,
            "body": body
        }

    def generate_linkedin_connection_message(
        self,
        lead_name: str,
        common_ground: Optional[str] = None,
        reason: str = "expand my network in sustainable nature tourism"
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
            message = f"{greeting} I noticed {common_ground}. I'm building Resort to Nature, connecting travellers with authentic WA nature experiences. Would love to connect!"
        else:
            message = f"{greeting} I'm Todd, founder of Resort to Nature. We're curating authentic nature experiences in WA. I'd love to connect and learn about your work!"

        # Ensure message is under LinkedIn's 300 character limit
        if len(message) > 300:
            message = f"Hi {lead_name.split()[0]}, I'm Todd with Resort to Nature, curating WA nature experiences. Would love to connect!"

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

I'm founder of Resort to Nature – we're building a curated marketplace connecting travellers with authentic, sustainable nature experiences across Western Australia. {value_proposition}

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
