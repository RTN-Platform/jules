"""Pipeline Reporting Module

Generate pipeline reports and identify stalled opportunities.
"""

import logging
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from collections import defaultdict
import json


logger = logging.getLogger(__name__)


class PipelineReporter:
    """Generate reports and analytics for business development pipelines"""

    def __init__(self, clickup_client, config: Optional[Dict] = None):
        """
        Initialize pipeline reporter.

        Args:
            clickup_client: ClickUpClient instance
            config: Configuration dictionary
        """
        self.clickup = clickup_client
        self.config = config or {}

        # Get stalled thresholds from config
        self.stalled_thresholds = self.config.get("reporting", {}).get(
            "stalled_thresholds",
            {
                "new_lead": 7,
                "researching": 14,
                "contacted": 21,
                "in_discussion": 30,
                "proposal_sent": 14,
                "negotiating": 30
            }
        )

    def get_pipeline_tasks(self, pipeline_name: str) -> List[Dict]:
        """
        Get all tasks from a specific pipeline.

        Args:
            pipeline_name: Name of the pipeline (wa_supply, tribe_guide, linkedin_leads)

        Returns:
            List of tasks
        """
        list_id = self.config.get("clickup", {}).get("pipelines", {}).get(
            pipeline_name, {}
        ).get("list_id")

        if not list_id:
            raise ValueError(f"Pipeline '{pipeline_name}' not configured")

        logger.info(f"Fetching tasks from {pipeline_name} pipeline")
        return self.clickup.get_list_tasks(list_id, include_closed=False)

    def calculate_task_age(self, task: Dict) -> int:
        """
        Calculate how many days a task has been in its current status.

        Args:
            task: Task dictionary

        Returns:
            Age in days
        """
        # Get the date the task entered current status
        status_history = task.get("status_history", [])

        if status_history:
            # Get the most recent status change
            latest_status_change = status_history[-1]
            date_changed = datetime.fromtimestamp(int(latest_status_change["date"]) / 1000)
        else:
            # Use task creation date
            date_created = datetime.fromtimestamp(int(task["date_created"]) / 1000)
            date_changed = date_created

        age = (datetime.now() - date_changed).days
        return age

    def identify_stalled_opportunities(self, pipeline_name: str) -> List[Dict]:
        """
        Identify opportunities that have been stalled in their current status.

        Args:
            pipeline_name: Name of the pipeline

        Returns:
            List of stalled tasks with details
        """
        tasks = self.get_pipeline_tasks(pipeline_name)
        stalled_tasks = []

        for task in tasks:
            status = task["status"]["status"].lower().replace(" ", "_")
            age = self.calculate_task_age(task)

            # Get threshold for this status (default to 30 days)
            threshold = self.stalled_thresholds.get(status, 30)

            if age > threshold:
                stalled_tasks.append({
                    "id": task["id"],
                    "name": task["name"],
                    "status": task["status"]["status"],
                    "age_days": age,
                    "threshold_days": threshold,
                    "url": task["url"],
                    "days_over_threshold": age - threshold,
                    "priority": task.get("priority", {}).get("priority", "none")
                })

        # Sort by days over threshold (most overdue first)
        stalled_tasks.sort(key=lambda x: x["days_over_threshold"], reverse=True)

        logger.info(f"Found {len(stalled_tasks)} stalled opportunities in {pipeline_name}")
        return stalled_tasks

    def generate_pipeline_summary(self, pipeline_name: str) -> Dict:
        """
        Generate a summary report for a pipeline.

        Args:
            pipeline_name: Name of the pipeline

        Returns:
            Summary dictionary
        """
        tasks = self.get_pipeline_tasks(pipeline_name)

        summary = {
            "pipeline": pipeline_name,
            "total_opportunities": len(tasks),
            "by_status": defaultdict(int),
            "by_priority": defaultdict(int),
            "stalled_count": 0,
            "average_age": 0,
            "oldest_task": None,
            "newest_task": None
        }

        total_age = 0
        oldest_age = 0
        newest_age = float('inf')

        for task in tasks:
            # Count by status
            status = task["status"]["status"]
            summary["by_status"][status] += 1

            # Count by priority
            priority = task.get("priority", {})
            if priority:
                priority_name = priority.get("priority", "none")
                summary["by_priority"][priority_name] += 1
            else:
                summary["by_priority"]["none"] += 1

            # Calculate age
            age = self.calculate_task_age(task)
            total_age += age

            if age > oldest_age:
                oldest_age = age
                summary["oldest_task"] = {
                    "name": task["name"],
                    "age_days": age,
                    "status": status,
                    "url": task["url"]
                }

            if age < newest_age:
                newest_age = age
                summary["newest_task"] = {
                    "name": task["name"],
                    "age_days": age,
                    "status": status,
                    "url": task["url"]
                }

        # Calculate average age
        if tasks:
            summary["average_age"] = total_age / len(tasks)

        # Count stalled opportunities
        stalled = self.identify_stalled_opportunities(pipeline_name)
        summary["stalled_count"] = len(stalled)
        summary["stalled_opportunities"] = stalled[:5]  # Top 5 most stalled

        # Convert defaultdicts to regular dicts
        summary["by_status"] = dict(summary["by_status"])
        summary["by_priority"] = dict(summary["by_priority"])

        return summary

    def generate_all_pipelines_report(self) -> Dict:
        """
        Generate a comprehensive report across all pipelines.

        Returns:
            Report dictionary
        """
        pipelines = ["wa_supply", "tribe_guide", "linkedin_leads"]
        report = {
            "generated_at": datetime.now().isoformat(),
            "pipelines": {},
            "total_opportunities": 0,
            "total_stalled": 0
        }

        for pipeline in pipelines:
            try:
                summary = self.generate_pipeline_summary(pipeline)
                report["pipelines"][pipeline] = summary
                report["total_opportunities"] += summary["total_opportunities"]
                report["total_stalled"] += summary["stalled_count"]
            except Exception as e:
                logger.error(f"Failed to generate report for {pipeline}: {e}")
                report["pipelines"][pipeline] = {"error": str(e)}

        return report

    def format_report_text(self, report: Dict) -> str:
        """
        Format report as readable text.

        Args:
            report: Report dictionary

        Returns:
            Formatted text report
        """
        lines = []
        lines.append("=" * 60)
        lines.append("RTN SUPPLY SCOUT - PIPELINE REPORT")
        lines.append("=" * 60)
        lines.append(f"Generated: {report['generated_at']}")
        lines.append("")

        lines.append(f"TOTAL OPPORTUNITIES: {report['total_opportunities']}")
        lines.append(f"TOTAL STALLED: {report['total_stalled']}")
        lines.append("")

        for pipeline_name, pipeline_data in report["pipelines"].items():
            if "error" in pipeline_data:
                lines.append(f"\n{pipeline_name.upper().replace('_', ' ')} - ERROR")
                lines.append(f"  {pipeline_data['error']}")
                continue

            lines.append("-" * 60)
            lines.append(f"{pipeline_name.upper().replace('_', ' ')} PIPELINE")
            lines.append("-" * 60)
            lines.append(f"Total Opportunities: {pipeline_data['total_opportunities']}")
            lines.append(f"Stalled Opportunities: {pipeline_data['stalled_count']}")
            lines.append(f"Average Age: {pipeline_data['average_age']:.1f} days")
            lines.append("")

            lines.append("BY STATUS:")
            for status, count in pipeline_data["by_status"].items():
                lines.append(f"  {status}: {count}")
            lines.append("")

            lines.append("BY PRIORITY:")
            for priority, count in pipeline_data["by_priority"].items():
                lines.append(f"  {priority}: {count}")
            lines.append("")

            if pipeline_data.get("oldest_task"):
                oldest = pipeline_data["oldest_task"]
                lines.append(f"OLDEST TASK: {oldest['name']}")
                lines.append(f"  Age: {oldest['age_days']} days")
                lines.append(f"  Status: {oldest['status']}")
                lines.append(f"  URL: {oldest['url']}")
                lines.append("")

            if pipeline_data.get("stalled_opportunities"):
                lines.append("TOP STALLED OPPORTUNITIES:")
                for stalled in pipeline_data["stalled_opportunities"]:
                    lines.append(f"  - {stalled['name']}")
                    lines.append(f"    {stalled['age_days']} days in '{stalled['status']}'")
                    lines.append(f"    ({stalled['days_over_threshold']} days over threshold)")
                    lines.append(f"    {stalled['url']}")
                lines.append("")

        lines.append("=" * 60)

        return "\n".join(lines)

    def format_report_markdown(self, report: Dict) -> str:
        """
        Format report as markdown.

        Args:
            report: Report dictionary

        Returns:
            Markdown formatted report
        """
        lines = []
        lines.append("# RTN Supply Scout - Pipeline Report")
        lines.append(f"\n**Generated:** {report['generated_at']}")
        lines.append(f"\n**Total Opportunities:** {report['total_opportunities']}")
        lines.append(f"**Total Stalled:** {report['total_stalled']}")

        for pipeline_name, pipeline_data in report["pipelines"].items():
            if "error" in pipeline_data:
                lines.append(f"\n## {pipeline_name.title().replace('_', ' ')} - Error")
                lines.append(f"\n{pipeline_data['error']}")
                continue

            lines.append(f"\n## {pipeline_name.title().replace('_', ' ')} Pipeline")
            lines.append(f"\n- **Total Opportunities:** {pipeline_data['total_opportunities']}")
            lines.append(f"- **Stalled:** {pipeline_data['stalled_count']}")
            lines.append(f"- **Average Age:** {pipeline_data['average_age']:.1f} days")

            lines.append("\n### By Status")
            for status, count in pipeline_data["by_status"].items():
                lines.append(f"- {status}: {count}")

            lines.append("\n### By Priority")
            for priority, count in pipeline_data["by_priority"].items():
                lines.append(f"- {priority}: {count}")

            if pipeline_data.get("stalled_opportunities"):
                lines.append("\n### Top Stalled Opportunities")
                for stalled in pipeline_data["stalled_opportunities"]:
                    lines.append(f"\n**[{stalled['name']}]({stalled['url']})**")
                    lines.append(f"- Status: {stalled['status']} ({stalled['age_days']} days)")
                    lines.append(f"- Over threshold by: {stalled['days_over_threshold']} days")
                    lines.append(f"- Priority: {stalled['priority']}")

        return "\n".join(lines)

    def export_report(
        self,
        report: Dict,
        format: str = "text",
        output_file: Optional[str] = None
    ) -> str:
        """
        Export report in specified format.

        Args:
            report: Report dictionary
            format: Output format ('text', 'markdown', 'json')
            output_file: Optional file path to save report

        Returns:
            Formatted report string
        """
        if format == "text":
            formatted = self.format_report_text(report)
        elif format == "markdown":
            formatted = self.format_report_markdown(report)
        elif format == "json":
            formatted = json.dumps(report, indent=2)
        else:
            raise ValueError(f"Unknown format: {format}")

        if output_file:
            with open(output_file, 'w') as f:
                f.write(formatted)
            logger.info(f"Report exported to {output_file}")

        return formatted

    def get_action_items(self, pipeline_name: str) -> List[Dict]:
        """
        Get recommended action items for a pipeline.

        Args:
            pipeline_name: Name of the pipeline

        Returns:
            List of action items
        """
        stalled = self.identify_stalled_opportunities(pipeline_name)
        action_items = []

        for task in stalled:
            action = {
                "task_id": task["id"],
                "task_name": task["name"],
                "status": task["status"],
                "age_days": task["age_days"],
                "url": task["url"],
                "recommended_actions": []
            }

            # Recommend actions based on status
            status_lower = task["status"].lower()

            if "new lead" in status_lower:
                action["recommended_actions"].append("Move to 'Researching' or begin outreach")
            elif "researching" in status_lower:
                action["recommended_actions"].append("Complete research and move to 'Outreach Pending'")
            elif "contacted" in status_lower or "outreach" in status_lower:
                action["recommended_actions"].append("Send follow-up email")
                action["recommended_actions"].append("Try alternative contact method")
            elif "discussion" in status_lower:
                action["recommended_actions"].append("Schedule next meeting")
                action["recommended_actions"].append("Send proposal if ready")
            elif "proposal" in status_lower:
                action["recommended_actions"].append("Follow up on proposal status")
                action["recommended_actions"].append("Offer to answer questions")
            elif "negotiating" in status_lower:
                action["recommended_actions"].append("Address outstanding concerns")
                action["recommended_actions"].append("Work toward close or disqualify")

            # Add general actions
            action["recommended_actions"].append(f"Add comment with status update")

            action_items.append(action)

        return action_items
