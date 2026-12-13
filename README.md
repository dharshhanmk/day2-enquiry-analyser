# Sri Kalki Enquiry Analyser

An AI tool that turns messy student enquiries (English, Tamil or Tanglish) into clean, structured data for a training institute's front desk.

## What it does
Paste an enquiry like:
> "Vanakkam, naan Karthik. Excel course join pannanum, weekend batch irukka? 9123456789"

and get:
```json
{ "name": "Karthik", "phone": "9123456789", "course": "Excel",
  "batch_preference": "weekend", "urgency": "medium", "language": "Tanglish" }
```

## How it works
- Google Gemini API with **structured output**: the model must reply in a fixed JSON schema
- **Pydantic** schema with strict values (`Literal`) and nullable fields
- System prompt plus nullable fields to **prevent hallucinated names or phone numbers**
- Low temperature (0.1) for consistent extraction

## Security
- API key stored in `.env`, excluded from Git with `.gitignore`
- Isolated cloud project for the API key

## Run it
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install google-genai python-dotenv pydantic
# create .env with GEMINI_API_KEY and GEMINI_MODEL
python analyser.py
```

## Next steps
Phone-number validation, a prompt-injection test suite, and saving results to MySQL.