# RTN Supply Scout Agent

An intelligent business development pipeline manager for RTN (Resort to Nature) that processes tourism operator research, manages ClickUp tasks, and automates partnership outreach workflows.

## Overview

The RTN Supply Scout Agent streamlines tourism partnership development operations by:

- **Processing Research**: Automatically extracting structured data from tourism operator research
- **Managing Pipelines**: Creating and updating tasks in ClickUp across three key pipelines
- **Generating Reports**: Identifying stalled opportunities and pipeline metrics
- **Drafting Outreach**: Creating personalized emails in Todd's voice (warm, direct, relationship-first)

## Features

### Three Pipeline Management
1. **WA Tourism Pipeline** - Western Australia tourism operator prospects
2. **Partnership Guide Pipeline** - Potential consultants and advisors
3. **LinkedIn Leads** - Leads from LinkedIn research

### Automated Research Processing
- Parses tourism operator research, LinkedIn profiles, and Partnership Guide candidates
- Extracts contact information, qualification scores, sustainability metrics
- Auto-detects research type
- Creates structured ClickUp tasks automatically

### Smart Email Generation
- Initial outreach templates
- Follow-up sequences
- LinkedIn connection messages
- Meeting requests
- Thank you emails
- All in Todd's authentic voice

### Pipeline Reporting
- Identify stalled opportunities by status
- Track key metrics (total opportunities, by status, by priority)
- Generate action items with recommendations
- Export in text, markdown, or JSON formats

## Installation

### Prerequisites
- Python 3.8+
- ClickUp account with API access
- ClickUp API token

### Setup

1. **Clone and navigate to project:**
```bash
cd rtn-supply-scout
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables:**
```bash
cp .env.example .env
# Edit .env and add your ClickUp API token
```

4. **Update configuration:**
Edit `config/config.yaml` and:
- Set your ClickUp team ID
- Update custom field IDs (see ClickUp Configuration section below)
- Adjust stalled thresholds as needed

## Configuration

### ClickUp API Setup

1. **Get your API token:**
   - Go to ClickUp Settings → Apps
   - Generate an API token
   - Add to `.env` file: `CLICKUP_API_TOKEN=your_token_here`

2. **Find your List IDs:**
   Update the list IDs in `config/config.yaml` for your workspace:
   - WA Tourism Pipeline
   - Partnership Guide Pipeline
   - LinkedIn Leads

3. **Configure Custom Fields (Optional):**
   If you want to use custom fields, find their IDs in ClickUp:
   - Open a list → Click on a task → Settings → Custom Fields
   - Copy field IDs and update `config/config.yaml`

### Configuration File Structure

The `config/config.yaml` file contains:
- ClickUp API settings and pipeline list IDs
- Custom field mappings
- Task status definitions
- Research parser keywords
- Email outreach settings
- Reporting thresholds and metrics

## Usage

### Command Line Interface

The agent provides a CLI for all operations:

#### 1. Process Research

Process a research file and create a ClickUp task:

```bash
python src/agent.py process research.txt
```

Process without creating a task (parse only):

```bash
python src/agent.py process research.txt --no-task
```

Specify research type explicitly:

```bash
python src/agent.py process research.txt --type operator
python src/agent.py process research.txt --type tribe_guide
python src/agent.py process research.txt --type linkedin
```

#### 2. Generate Outreach Emails

WA Tourism initial outreach:

```bash
python src/agent.py email wa_tourism_initial \
  --contact-name "Sarah Mitchell" \
  --company "Swan Valley Tours"
```

Follow-up email:

```bash
python src/agent.py email wa_tourism_followup \
  --contact-name "Sarah Mitchell" \
  --company "Swan Valley Tours"
```

Partnership Guide outreach:

```bash
python src/agent.py email partnership_guide_initial \
  --contact-name "Jane Doe" \
  --expertise "Sustainable Tourism"
```

LinkedIn connection message:

```bash
python src/agent.py email linkedin_connection \
  --contact-name "John Smith"
```

Meeting request:

```bash
python src/agent.py email meeting_request \
  --contact-name "John Smith" \
  --purpose "discuss partnership opportunities"
```

#### 3. Generate Pipeline Reports

Full report across all pipelines:

```bash
python src/agent.py report
```

Specific pipeline report:

```bash
python src/agent.py report --pipeline wa_tourism
```

Export to file:

```bash
python src/agent.py report --format markdown --output report.md
python src/agent.py report --format json --output report.json
```

#### 4. View Stalled Opportunities

```bash
python src/agent.py stalled wa_tourism
python src/agent.py stalled partnership_guide
python src/agent.py stalled linkedin_leads
```

#### 5. Get Action Items

```bash
python src/agent.py actions wa_tourism
```

### Python API

You can also use the agent programmatically:

```python
from src.agent import SupplyScoutAgent

# Initialize agent
agent = SupplyScoutAgent()

# Process research
result = agent.process_research(research_text, create_task=True)

# Generate email
email = agent.generate_outreach_email(
    "wa_tourism_initial",
    contact_name="Sarah Mitchell",
    company_name="Swan Valley Tours"
)

# Generate report
report = agent.generate_pipeline_report(format="markdown")

# Get stalled opportunities
stalled = agent.get_stalled_opportunities("wa_tourism")

# Get action items
actions = agent.get_action_items("wa_tourism")
```

## Research Text Format

The parser looks for structured information in research text. Here are examples:

### Tourism Operator Research Example

```
Company: Swan Valley Tours
Contact: Operations Manager
Email: info@swanvalleytours.com.au
Phone: +61 8 9274 1199
Website: swanvalleytours.com.au
Location: Lathlain, Western Australia
Years in Operation: 23+ years (established 2001)
Price Range: $95-$209 per adult

Qualification Score: 72/100
- Authenticity & Uniqueness: 72%
- Sustainability Practices: 56%
- Online Presence Quality: 90%
- Operational Maturity: 93%
- Strategic Fit for RTN: 53%

Experience Types: Wine tours, food tastings, river cruises, cultural heritage tours
Sustainability: No visible certifications, coach-based efficiency
Awards: National Awards, Sir David Brand Award 2022

Notes: Established family business now part of Brilliant Travels/SeaLink WA.
Strong operational track record but sustainability gap presents partnership opportunity.
No Indigenous partnerships visible - major opportunity for RTN collaboration.
```

### Partnership Guide Candidate Example

```
Candidate: Michael Chen
Email: mchen@consulting.com
LinkedIn: linkedin.com/in/michaelchen
Expertise: Sustainable Tourism, Indigenous Partnerships, Eco-Certification
Availability: Immediate
Geographic: Australia & Pacific

Notes: 15 years experience in sustainable tourism development.
Previously worked with 8 tourism operators on eco-certifications.
Strong track record with Indigenous cultural tourism integration.
```

### LinkedIn Lead Example

```
Name: Jennifer Williams
Company: Adventure Tourism Group
Title: VP of Partnerships
Location: Perth, Western Australia
LinkedIn: linkedin.com/in/jenniferwilliams

Notes: Decision maker for partnership relationships.
Company has stated commitment to sustainable tourism practices.
```

## Project Structure

```
rtn-supply-scout/
├── config/
│   └── config.yaml           # Main configuration file
├── src/
│   ├── __init__.py
│   ├── agent.py              # Main agent and CLI
│   ├── clickup_api.py        # ClickUp API integration
│   ├── research_parser.py    # Research text parser
│   ├── email_templates.py    # Email generation
│   └── pipeline_reporter.py  # Reporting and analytics
├── templates/
│   └── (future email templates)
├── tests/
│   └── (future test files)
├── .env.example              # Environment variables template
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Email Voice Guide

All generated emails follow Todd's authentic voice:

**Characteristics:**
- Warm and personable
- Direct and concise
- Relationship-first approach
- No corporate jargon
- Respectful of time
- Mission-focused

**Examples:**

❌ **Not Todd's voice:**
> "I hope this email finds you well. I wanted to reach out regarding a potential synergistic partnership opportunity that could provide mutual value creation..."

✅ **Todd's voice:**
> "Hi Sarah, I've had a chance to explore your offerings, and I've got to say – you've built something genuinely impressive. I run Resort to Nature, a network of tourism operators building experiences that are good for people and for the places they visit. Would you be open to a quick chat?"

## Reporting Metrics

The reporter tracks:

- **Total Opportunities**: Count by pipeline
- **By Status**: Distribution across statuses
- **By Priority**: High/Medium/Low breakdown
- **Stalled Opportunities**: Tasks exceeding status thresholds
- **Average Age**: How long tasks stay in pipeline
- **Oldest/Newest Tasks**: Tracking extremes

### Stalled Thresholds (Default)

- New Lead: 7 days
- Researching: 14 days
- Contacted: 21 days
- In Discussion: 30 days
- Proposal Sent: 14 days
- Negotiating: 30 days

## Troubleshooting

### ClickUp API Errors

**Error: "Invalid token"**
- Verify your API token in `.env`
- Check that the token hasn't expired
- Ensure the token has proper permissions

**Error: "List not found"**
- Verify list IDs in `config/config.yaml`
- Ensure your API token has access to these lists

### Research Parser Issues

**Contact information not extracted:**
- Ensure contact info follows common formats (see examples above)
- Check that URLs include domain extensions
- Phone numbers should be in US format

**Wrong research type detected:**
- Explicitly specify type with `--type` flag
- Add relevant keywords to your research text
- Update keyword lists in `config/config.yaml`

## Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black src/
```

### Linting

```bash
flake8 src/
mypy src/
```

## Contributing

This is an internal RTN tool. For questions or suggestions, contact Todd.

## License

Internal use only - RTN (Resort to Nature)

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review configuration settings
3. Check ClickUp API documentation: https://clickup.com/api
4. Contact Todd

## Future Enhancements

Potential additions:
- [ ] Automated email sending via SMTP
- [ ] Integration with calendar for scheduling
- [ ] CRM synchronization
- [ ] AI-powered research summarization
- [ ] Slack notifications for stalled tasks
- [ ] Weekly digest reports
- [ ] Custom field automation
- [ ] Bulk import from CSV

## Version History

**v0.1.0** - Initial release
- Core pipeline management
- Research parsing
- Email generation
- Pipeline reporting
