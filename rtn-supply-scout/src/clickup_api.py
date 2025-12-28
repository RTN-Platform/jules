"""ClickUp API Integration Module

Handles all interactions with the ClickUp API for task management.
"""

import os
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import requests
from requests.exceptions import RequestException


logger = logging.getLogger(__name__)


class ClickUpAPIError(Exception):
    """Custom exception for ClickUp API errors"""
    pass


class ClickUpClient:
    """Client for interacting with ClickUp API"""

    def __init__(self, api_token: Optional[str] = None, config: Optional[Dict] = None):
        """
        Initialize ClickUp client.

        Args:
            api_token: ClickUp API token (defaults to CLICKUP_API_TOKEN env var)
            config: Configuration dictionary with ClickUp settings
        """
        self.api_token = api_token or os.getenv("CLICKUP_API_TOKEN")
        if not self.api_token:
            raise ValueError("ClickUp API token is required")

        self.config = config or {}
        self.base_url = self.config.get("clickup", {}).get(
            "api_base_url", "https://api.clickup.com/api/v2"
        )
        self.headers = {
            "Authorization": self.api_token,
            "Content-Type": "application/json"
        }

    def _make_request(
        self,
        method: str,
        endpoint: str,
        data: Optional[Dict] = None,
        params: Optional[Dict] = None
    ) -> Dict:
        """
        Make HTTP request to ClickUp API.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint path
            data: Request body data
            params: URL parameters

        Returns:
            Response data as dictionary

        Raises:
            ClickUpAPIError: If request fails
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=self.headers,
                json=data,
                params=params,
                timeout=30
            )
            response.raise_for_status()
            return response.json() if response.content else {}

        except RequestException as e:
            logger.error(f"ClickUp API request failed: {e}")
            raise ClickUpAPIError(f"API request failed: {e}") from e

    def create_task(
        self,
        list_id: str,
        name: str,
        description: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[int] = None,
        due_date: Optional[int] = None,
        assignees: Optional[List[int]] = None,
        tags: Optional[List[str]] = None,
        custom_fields: Optional[List[Dict]] = None
    ) -> Dict:
        """
        Create a new task in ClickUp.

        Args:
            list_id: ClickUp list ID
            name: Task name
            description: Task description
            status: Task status
            priority: Priority level (1=Urgent, 2=High, 3=Normal, 4=Low)
            due_date: Due date as Unix timestamp (milliseconds)
            assignees: List of user IDs to assign
            tags: List of tag names
            custom_fields: List of custom field values

        Returns:
            Created task data
        """
        task_data = {
            "name": name,
            "description": description or "",
            "status": status,
            "priority": priority,
            "due_date": due_date,
            "assignees": assignees or [],
            "tags": tags or []
        }

        # Remove None values
        task_data = {k: v for k, v in task_data.items() if v is not None}

        # Add custom fields if provided
        if custom_fields:
            task_data["custom_fields"] = custom_fields

        logger.info(f"Creating task '{name}' in list {list_id}")
        result = self._make_request("POST", f"list/{list_id}/task", data=task_data)
        logger.info(f"Task created successfully: {result.get('id')}")

        return result

    def update_task(
        self,
        task_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[int] = None,
        due_date: Optional[int] = None,
        assignees: Optional[List[int]] = None,
        custom_fields: Optional[List[Dict]] = None
    ) -> Dict:
        """
        Update an existing task.

        Args:
            task_id: ClickUp task ID
            name: Updated task name
            description: Updated description
            status: Updated status
            priority: Updated priority
            due_date: Updated due date
            assignees: Updated assignees list
            custom_fields: Updated custom fields

        Returns:
            Updated task data
        """
        task_data = {}

        if name is not None:
            task_data["name"] = name
        if description is not None:
            task_data["description"] = description
        if status is not None:
            task_data["status"] = status
        if priority is not None:
            task_data["priority"] = priority
        if due_date is not None:
            task_data["due_date"] = due_date
        if assignees is not None:
            task_data["assignees"] = {"add": assignees}
        if custom_fields is not None:
            task_data["custom_fields"] = custom_fields

        logger.info(f"Updating task {task_id}")
        result = self._make_request("PUT", f"task/{task_id}", data=task_data)
        logger.info(f"Task updated successfully")

        return result

    def get_task(self, task_id: str) -> Dict:
        """
        Get task details.

        Args:
            task_id: ClickUp task ID

        Returns:
            Task data
        """
        return self._make_request("GET", f"task/{task_id}")

    def get_list_tasks(
        self,
        list_id: str,
        archived: bool = False,
        page: int = 0,
        statuses: Optional[List[str]] = None,
        include_closed: bool = False
    ) -> List[Dict]:
        """
        Get all tasks in a list.

        Args:
            list_id: ClickUp list ID
            archived: Include archived tasks
            page: Page number for pagination
            statuses: Filter by specific statuses
            include_closed: Include closed tasks

        Returns:
            List of tasks
        """
        params = {
            "archived": str(archived).lower(),
            "page": page,
            "include_closed": str(include_closed).lower()
        }

        if statuses:
            params["statuses[]"] = statuses

        result = self._make_request("GET", f"list/{list_id}/task", params=params)
        return result.get("tasks", [])

    def add_task_comment(self, task_id: str, comment_text: str) -> Dict:
        """
        Add a comment to a task.

        Args:
            task_id: ClickUp task ID
            comment_text: Comment text

        Returns:
            Created comment data
        """
        comment_data = {
            "comment_text": comment_text
        }

        logger.info(f"Adding comment to task {task_id}")
        return self._make_request("POST", f"task/{task_id}/comment", data=comment_data)

    def set_custom_field(
        self,
        task_id: str,
        field_id: str,
        value: Any
    ) -> Dict:
        """
        Set a custom field value on a task.

        Args:
            task_id: ClickUp task ID
            field_id: Custom field ID
            value: Field value

        Returns:
            Response data
        """
        field_data = {
            "value": value
        }

        logger.info(f"Setting custom field {field_id} on task {task_id}")
        return self._make_request(
            "POST",
            f"task/{task_id}/field/{field_id}",
            data=field_data
        )

    def create_wa_supply_task(
        self,
        company_name: str,
        contact_info: Dict,
        research_notes: str,
        priority: str = "Medium",
        **kwargs
    ) -> Dict:
        """
        Create a task in the WA Supply Pipeline.

        Args:
            company_name: Name of the company
            contact_info: Dictionary with contact details (name, email, phone, etc.)
            research_notes: Research findings and notes
            priority: Priority level (High, Medium, Low)
            **kwargs: Additional custom fields

        Returns:
            Created task data
        """
        list_id = self.config.get("clickup", {}).get("pipelines", {}).get(
            "wa_tourism", {}
        ).get("list_id")

        if not list_id:
            raise ValueError("WA Tourism Pipeline list ID not configured")

        description = f"""
**Company:** {company_name}

**Contact Information:**
- Name: {contact_info.get('name', 'N/A')}
- Email: {contact_info.get('email', 'N/A')}
- Phone: {contact_info.get('phone', 'N/A')}
- LinkedIn: {contact_info.get('linkedin', 'N/A')}
- Website: {contact_info.get('website', 'N/A')}

**Research Notes:**
{research_notes}

**Source:** {kwargs.get('source', 'Claude for Chrome')}
        """.strip()

        # Map priority to ClickUp priority number
        priority_map = {"High": 2, "Medium": 3, "Low": 4}
        priority_num = priority_map.get(priority, 3)

        return self.create_task(
            list_id=list_id,
            name=f"{company_name} - {contact_info.get('name', 'New Lead')}",
            description=description,
            status="New Lead",
            priority=priority_num,
            tags=kwargs.get('tags', [])
        )

    def create_tribe_guide_task(
        self,
        candidate_name: str,
        contact_info: Dict,
        expertise: List[str],
        research_notes: str,
        priority: str = "Medium",
        **kwargs
    ) -> Dict:
        """
        Create a task in the Tribe Guide Pipeline.

        Args:
            candidate_name: Name of the candidate
            contact_info: Dictionary with contact details
            expertise: List of expertise areas
            research_notes: Research findings and notes
            priority: Priority level
            **kwargs: Additional custom fields

        Returns:
            Created task data
        """
        list_id = self.config.get("clickup", {}).get("pipelines", {}).get(
            "partnership_guide", {}
        ).get("list_id")

        if not list_id:
            raise ValueError("Tribe Guide Pipeline list ID not configured")

        description = f"""
**Candidate:** {candidate_name}

**Contact Information:**
- Email: {contact_info.get('email', 'N/A')}
- Phone: {contact_info.get('phone', 'N/A')}
- LinkedIn: {contact_info.get('linkedin', 'N/A')}

**Expertise Areas:**
{', '.join(expertise)}

**Research Notes:**
{research_notes}

**Source:** {kwargs.get('source', 'Claude for Chrome')}
        """.strip()

        priority_map = {"High": 2, "Medium": 3, "Low": 4}
        priority_num = priority_map.get(priority, 3)

        return self.create_task(
            list_id=list_id,
            name=f"Tribe Guide Candidate - {candidate_name}",
            description=description,
            status="New Lead",
            priority=priority_num,
            tags=expertise
        )

    def create_linkedin_lead_task(
        self,
        lead_name: str,
        profile_url: str,
        company: str,
        research_notes: str,
        priority: str = "Medium",
        **kwargs
    ) -> Dict:
        """
        Create a task in the LinkedIn Leads pipeline.

        Args:
            lead_name: Name of the lead
            profile_url: LinkedIn profile URL
            company: Company name
            research_notes: Research findings
            priority: Priority level
            **kwargs: Additional custom fields

        Returns:
            Created task data
        """
        list_id = self.config.get("clickup", {}).get("pipelines", {}).get(
            "linkedin_leads", {}
        ).get("list_id")

        if not list_id:
            raise ValueError("LinkedIn Leads list ID not configured")

        description = f"""
**Lead:** {lead_name}
**Company:** {company}
**LinkedIn:** {profile_url}

**Research Notes:**
{research_notes}

**Source:** LinkedIn Research
        """.strip()

        priority_map = {"High": 2, "Medium": 3, "Low": 4}
        priority_num = priority_map.get(priority, 3)

        return self.create_task(
            list_id=list_id,
            name=f"{lead_name} - {company}",
            description=description,
            status="New Lead",
            priority=priority_num,
            tags=kwargs.get('tags', [])
        )
