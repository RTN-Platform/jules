"""RTN Supply Scout Agent

Main agent script for managing business development pipelines.
"""

import os
import sys
import logging
import argparse
from typing import Dict, Optional
import yaml
from pathlib import Path
from dotenv import load_dotenv

from clickup_api import ClickUpClient, ClickUpAPIError
from research_parser import ResearchParser
from email_templates import EmailTemplateGenerator
from pipeline_reporter import PipelineReporter

# Load environment variables from .env file
load_dotenv()


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SupplyScoutAgent:
    """Main agent for RTN Supply Scout operations"""

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize the Supply Scout agent.

        Args:
            config_path: Path to configuration file
        """
        # Load configuration
        if config_path is None:
            config_path = Path(__file__).parent.parent / "config" / "config.yaml"

        self.config = self._load_config(config_path)

        # Initialize components
        self.clickup = ClickUpClient(config=self.config)
        self.parser = ResearchParser(config=self.config)
        self.email_generator = EmailTemplateGenerator(config=self.config)
        self.reporter = PipelineReporter(self.clickup, config=self.config)

        logger.info("Supply Scout Agent initialized")

    def _load_config(self, config_path: str) -> Dict:
        """
        Load configuration from YAML file.

        Args:
            config_path: Path to config file

        Returns:
            Configuration dictionary
        """
        try:
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f)
            logger.info(f"Configuration loaded from {config_path}")
            return config
        except Exception as e:
            logger.error(f"Failed to load configuration: {e}")
            raise

    def process_research(
        self,
        research_text: str,
        research_type: Optional[str] = None,
        create_task: bool = True
    ) -> Dict:
        """
        Process research text and optionally create a ClickUp task.

        Args:
            research_text: Research text from Claude for Chrome
            research_type: Type of research (operator, tribe_guide, linkedin)
            create_task: Whether to create a ClickUp task

        Returns:
            Processing result with task details
        """
        logger.info("Processing research input")

        try:
            # Parse research
            research = self.parser.parse_research(research_text, research_type)
            logger.info(f"Research parsed as type: {type(research).__name__}")

            result = {
                "success": True,
                "research_type": type(research).__name__,
                "data": research.to_dict() if hasattr(research, 'to_dict') else research,
                "task": None
            }

            # Create ClickUp task if requested
            if create_task:
                task = self._create_task_from_research(research)
                result["task"] = {
                    "id": task["id"],
                    "name": task["name"],
                    "url": task["url"]
                }
                logger.info(f"Task created: {task['id']}")

            return result

        except Exception as e:
            logger.error(f"Failed to process research: {e}")
            return {
                "success": False,
                "error": str(e)
            }

    def _create_task_from_research(self, research) -> Dict:
        """
        Create appropriate ClickUp task based on research type.

        Args:
            research: Parsed research object

        Returns:
            Created task data
        """
        research_type = type(research).__name__

        if research_type in ["TourismOperatorResearch", "OperatorResearch"]:
            return self.clickup.create_wa_supply_task(
                company_name=research.company_name,
                contact_info=research.contact_info.__dict__,
                research_notes=research.research_notes,
                priority=research.priority,
                tags=research.tags,
                source=research.source
            )

        elif research_type in ["PartnershipGuideCandidate", "TribeGuideCandidate"]:
            return self.clickup.create_tribe_guide_task(
                candidate_name=research.candidate_name,
                contact_info=research.contact_info.__dict__,
                expertise=research.expertise,
                research_notes=research.research_notes,
                priority=research.priority,
                source=research.source
            )

        elif research_type == "LinkedInLead":
            return self.clickup.create_linkedin_lead_task(
                lead_name=research.lead_name,
                profile_url=research.profile_url,
                company=research.company,
                research_notes=research.research_notes,
                priority=research.priority,
                tags=research.tags
            )

        else:
            raise ValueError(f"Unknown research type: {research_type}")

    def generate_outreach_email(
        self,
        email_type: str,
        **kwargs
    ) -> Dict:
        """
        Generate an outreach email.

        Args:
            email_type: Type of email to generate
            **kwargs: Email-specific parameters

        Returns:
            Email dictionary with subject and body
        """
        logger.info(f"Generating {email_type} email")

        try:
            if email_type == "wa_supply_initial":
                email = self.email_generator.generate_wa_supply_initial_outreach(**kwargs)
            elif email_type == "wa_supply_followup":
                email = self.email_generator.generate_wa_supply_follow_up(**kwargs)
            elif email_type == "tribe_guide_initial":
                email = self.email_generator.generate_tribe_guide_initial_outreach(**kwargs)
            elif email_type == "tribe_guide_followup":
                email = self.email_generator.generate_tribe_guide_follow_up(**kwargs)
            elif email_type == "linkedin_connection":
                message = self.email_generator.generate_linkedin_connection_message(**kwargs)
                email = {"subject": "LinkedIn Connection", "body": message}
            elif email_type == "linkedin_followup":
                message = self.email_generator.generate_linkedin_follow_up_message(**kwargs)
                email = {"subject": "Following up", "body": message}
            elif email_type == "meeting_request":
                email = self.email_generator.generate_meeting_request(**kwargs)
            elif email_type == "thank_you":
                email = self.email_generator.generate_thank_you_email(**kwargs)
            else:
                raise ValueError(f"Unknown email type: {email_type}")

            logger.info("Email generated successfully")
            return email

        except Exception as e:
            logger.error(f"Failed to generate email: {e}")
            raise

    def generate_pipeline_report(
        self,
        pipeline: Optional[str] = None,
        format: str = "text",
        output_file: Optional[str] = None
    ) -> str:
        """
        Generate pipeline report.

        Args:
            pipeline: Specific pipeline name, or None for all pipelines
            format: Output format (text, markdown, json)
            output_file: Optional file to save report

        Returns:
            Formatted report
        """
        logger.info(f"Generating pipeline report (format: {format})")

        try:
            if pipeline:
                # Generate single pipeline summary
                summary = self.reporter.generate_pipeline_summary(pipeline)
                report = {
                    "generated_at": summary.get("generated_at", ""),
                    "pipelines": {pipeline: summary},
                    "total_opportunities": summary["total_opportunities"],
                    "total_stalled": summary["stalled_count"]
                }
            else:
                # Generate all pipelines report
                report = self.reporter.generate_all_pipelines_report()

            formatted = self.reporter.export_report(report, format, output_file)

            logger.info("Report generated successfully")
            return formatted

        except Exception as e:
            logger.error(f"Failed to generate report: {e}")
            raise

    def get_stalled_opportunities(self, pipeline: str) -> list:
        """
        Get stalled opportunities for a pipeline.

        Args:
            pipeline: Pipeline name

        Returns:
            List of stalled opportunities
        """
        logger.info(f"Identifying stalled opportunities in {pipeline}")
        return self.reporter.identify_stalled_opportunities(pipeline)

    def get_action_items(self, pipeline: str) -> list:
        """
        Get recommended action items for a pipeline.

        Args:
            pipeline: Pipeline name

        Returns:
            List of action items
        """
        logger.info(f"Getting action items for {pipeline}")
        return self.reporter.get_action_items(pipeline)


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="RTN Supply Scout Agent - Business Development Pipeline Manager"
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Process research command
    process_parser = subparsers.add_parser('process', help='Process research text')
    process_parser.add_argument('input_file', help='Path to research text file')
    process_parser.add_argument(
        '--type',
        choices=['operator', 'tribe_guide', 'linkedin'],
        help='Type of research (auto-detect if not specified)'
    )
    process_parser.add_argument(
        '--no-task',
        action='store_true',
        help='Parse only, do not create ClickUp task'
    )

    # Generate email command
    email_parser = subparsers.add_parser('email', help='Generate outreach email')
    email_parser.add_argument(
        'email_type',
        choices=[
            'wa_supply_initial', 'wa_supply_followup',
            'tribe_guide_initial', 'tribe_guide_followup',
            'linkedin_connection', 'linkedin_followup',
            'meeting_request', 'thank_you'
        ],
        help='Type of email to generate'
    )
    email_parser.add_argument('--contact-name', required=True, help='Contact name')
    email_parser.add_argument('--company', help='Company name')
    email_parser.add_argument('--expertise', help='Expertise area')
    email_parser.add_argument('--purpose', help='Purpose of meeting/contact')

    # Report command
    report_parser = subparsers.add_parser('report', help='Generate pipeline report')
    report_parser.add_argument(
        '--pipeline',
        choices=['wa_supply', 'tribe_guide', 'linkedin_leads'],
        help='Specific pipeline (all pipelines if not specified)'
    )
    report_parser.add_argument(
        '--format',
        choices=['text', 'markdown', 'json'],
        default='text',
        help='Output format'
    )
    report_parser.add_argument('--output', help='Output file path')

    # Stalled opportunities command
    stalled_parser = subparsers.add_parser('stalled', help='List stalled opportunities')
    stalled_parser.add_argument(
        'pipeline',
        choices=['wa_supply', 'tribe_guide', 'linkedin_leads'],
        help='Pipeline to check'
    )

    # Action items command
    actions_parser = subparsers.add_parser('actions', help='Get recommended action items')
    actions_parser.add_argument(
        'pipeline',
        choices=['wa_supply', 'tribe_guide', 'linkedin_leads'],
        help='Pipeline to check'
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # Initialize agent
    try:
        agent = SupplyScoutAgent()
    except Exception as e:
        logger.error(f"Failed to initialize agent: {e}")
        sys.exit(1)

    # Execute command
    try:
        if args.command == 'process':
            with open(args.input_file, 'r') as f:
                research_text = f.read()

            result = agent.process_research(
                research_text,
                research_type=args.type,
                create_task=not args.no_task
            )

            if result['success']:
                print(f"✓ Research processed successfully")
                print(f"Type: {result['research_type']}")
                if result['task']:
                    print(f"Task created: {result['task']['url']}")
            else:
                print(f"✗ Error: {result['error']}")
                sys.exit(1)

        elif args.command == 'email':
            email_kwargs = {'contact_name': args.contact_name}
            if args.company:
                email_kwargs['company_name'] = args.company
                email_kwargs['company'] = args.company
            if args.expertise:
                email_kwargs['expertise_area'] = args.expertise
            if args.purpose:
                email_kwargs['purpose'] = args.purpose

            email = agent.generate_outreach_email(args.email_type, **email_kwargs)
            print(f"\nSubject: {email['subject']}")
            print(f"\n{email['body']}\n")

        elif args.command == 'report':
            report = agent.generate_pipeline_report(
                pipeline=args.pipeline,
                format=args.format,
                output_file=args.output
            )
            if not args.output:
                print(report)
            else:
                print(f"Report saved to {args.output}")

        elif args.command == 'stalled':
            stalled = agent.get_stalled_opportunities(args.pipeline)
            print(f"\nStalled opportunities in {args.pipeline}:")
            print(f"Total: {len(stalled)}\n")
            for item in stalled:
                print(f"- {item['name']}")
                print(f"  Status: {item['status']} ({item['age_days']} days)")
                print(f"  {item['url']}\n")

        elif args.command == 'actions':
            actions = agent.get_action_items(args.pipeline)
            print(f"\nRecommended actions for {args.pipeline}:")
            print(f"Total: {len(actions)}\n")
            for item in actions:
                print(f"- {item['task_name']}")
                print(f"  Status: {item['status']} ({item['age_days']} days)")
                for action in item['recommended_actions']:
                    print(f"    → {action}")
                print(f"  {item['url']}\n")

    except Exception as e:
        logger.error(f"Command failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
