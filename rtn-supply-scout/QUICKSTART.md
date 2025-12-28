# Quick Start Guide

Get up and running with RTN Supply Scout Agent in 5 minutes.

## 1. Install Dependencies

```bash
cd rtn-supply-scout
pip install -r requirements.txt
```

## 2. Configure API Token

```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your ClickUp API token
# Get your token from: ClickUp Settings → Apps → API Token
```

Edit `.env`:
```
CLICKUP_API_TOKEN=pk_your_token_here
```

## 3. Test with Sample Research

Try processing one of the example research files:

```bash
# Process operator research (creates ClickUp task)
python src/agent.py process examples/sample_operator_research.txt

# Process Tribe Guide research
python src/agent.py process examples/sample_tribe_guide_research.txt

# Process LinkedIn research
python src/agent.py process examples/sample_linkedin_research.txt
```

## 4. Generate an Outreach Email

```bash
python src/agent.py email wa_supply_initial \
  --contact-name "Sarah Johnson" \
  --operator-name "Ningaloo Discovery Tours"
```

## 5. View Pipeline Report

```bash
# Generate report for all pipelines
python src/agent.py report

# Generate markdown report
python src/agent.py report --format markdown

# Check specific pipeline
python src/agent.py report --pipeline wa_supply
```

## 6. Check for Stalled Opportunities

```bash
python src/agent.py stalled wa_supply
```

## Common Workflows

### Morning Routine: Check Pipeline Health

```bash
# Get full report
python src/agent.py report --format markdown --output daily_report.md

# Check what needs attention
python src/agent.py actions wa_supply
python src/agent.py actions tribe_guide
```

### Processing New Research from Claude for Chrome

1. Copy research output to a text file
2. Run: `python src/agent.py process research.txt`
3. Task automatically created in appropriate pipeline
4. Generate follow-up email if needed

### Following Up on Stalled Leads

```bash
# Find stalled opportunities
python src/agent.py stalled wa_supply

# Generate follow-up email
python src/agent.py email wa_supply_followup \
  --contact-name "Contact Name" \
  --operator-name "Operator Name"
```

## Tips

- **Parse-only mode**: Add `--no-task` to process research without creating a task
- **Auto-detect research type**: The parser will auto-detect operator, tribe guide, or linkedin research
- **Explicit type**: Use `--type operator` to force a specific research type
- **Email customization**: Use the Python API for more control over email generation

## Next Steps

- Review `README.md` for complete documentation
- Customize `config/config.yaml` for your needs
- Set up custom fields in ClickUp (optional)
- Explore Python API for advanced usage

## Troubleshooting

**"Invalid token" error:**
- Check your `.env` file has the correct token
- Verify token in ClickUp Settings → Apps

**"List not found" error:**
- Verify list IDs in `config/config.yaml`
- Ensure your token has access to these lists

**Research not parsing correctly:**
- Check example files in `examples/` folder
- Use structured format with clear labels (Company:, Contact:, etc.)
- Explicitly set type with `--type` flag if auto-detection fails

## Getting Help

- Check `README.md` for detailed documentation
- Review example files in `examples/` folder
- Check ClickUp API docs: https://clickup.com/api
