# RTN Supply Scout Agent

An intelligent business development pipeline manager for RTN (Reclaim Tribal Nations) that processes research, manages ClickUp tasks, and automates outreach workflows.

## Overview

The RTN Supply Scout Agent streamlines business development operations by:

- **Processing Research**: Automatically extracting structured data from Claude for Chrome research outputs
- **Managing Pipelines**: Creating and updating tasks in ClickUp across three key pipelines
- **Generating Reports**: Identifying stalled opportunities and pipeline metrics
- **Drafting Outreach**: Creating personalized emails in Todd's voice (warm, direct, relationship-first)

## Features

### Three Pipeline Management
1. **WA Supply Pipeline** - Washington State supplier prospects
2. **Tribe Guide Pipeline** - Potential consultants and advisors
3. **LinkedIn Leads** - Leads from LinkedIn research

### Automated Research Processing
- Parses operator research, LinkedIn profiles, and Tribe Guide candidates
- Extracts contact information (email, phone, LinkedIn, website)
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
   The default list IDs are already configured:
   - WA Supply Pipeline: `901802192084`
   - Tribe Guide Pipeline: `901814522275`
   - LinkedIn Leads: `901814328470`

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

WA Supply initial outreach:

```bash
python src/agent.py email wa_supply_initial \
  --contact-name "John Smith" \
  --company "Acme Coffee Roasters"
```

Follow-up email:

```bash
python src/agent.py email wa_supply_followup \
  --contact-name "John Smith" \
  --company "Acme Coffee Roasters"
```

Tribe Guide outreach:

```bash
python src/agent.py email tribe_guide_initial \
  --contact-name "Jane Doe" \
  --expertise "Economic Development"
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
python src/agent.py report --pipeline wa_supply
```

Export to file:

```bash
python src/agent.py report --format markdown --output report.md
python src/agent.py report --format json --output report.json
```

#### 4. View Stalled Opportunities

```bash
python src/agent.py stalled wa_supply
python src/agent.py stalled tribe_guide
python src/agent.py stalled linkedin_leads
```

#### 5. Get Action Items

```bash
python src/agent.py actions wa_supply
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
    "wa_supply_initial",
    contact_name="John Smith",
    company_name="Acme Corp"
)

# Generate report
report = agent.generate_pipeline_report(format="markdown")

# Get stalled opportunities
stalled = agent.get_stalled_opportunities("wa_supply")

# Get action items
actions = agent.get_action_items("wa_supply")
```

## Research Text Format

The parser looks for structured information in research text. Here are examples:

### Operator Research Example

```
Company: Pacific Northwest Coffee Roasters
Contact: Sarah Johnson
Email: sarah@pnwcoffee.com
Phone: (206) 555-1234
LinkedIn: linkedin.com/in/sarahjohnson
Website: pnwcoffee.com
Location: Seattle, WA
Category: Food & Beverage
Capacity: 50,000 lbs/month

Notes: Family-owned coffee roaster with strong sustainability focus.
Interested in tribal partnerships. Currently supplies 3 regional chains.
```

### Tribe Guide Candidate Example

```
Candidate: Michael Chen
Email: mchen@consulting.com
LinkedIn: linkedin.com/in/michaelchen
Expertise: Economic Development, Grant Writing, Strategic Planning
Availability: Immediate
Geographic: Pacific Northwest

Notes: 15 years experience in tribal economic development.
Previously worked with 8 tribes. Strong track record with federal grants.
```

### LinkedIn Lead Example

```
Name: Jennifer Williams
Company: Northwest Manufacturing Inc.
Title: VP of Operations
Location: Tacoma, WA
LinkedIn: linkedin.com/in/jenniferwilliams

Notes: Decision maker for supplier relationships.
Company has stated commitment to working with tribal businesses.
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
> "Hi Sarah, I came across your work and wanted to reach out. I'm Todd with RTN - we work with Washington tribes to build economic opportunities. Would you be open to a quick conversation?"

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

Internal use only - RTN (Reclaim Tribal Nations)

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
