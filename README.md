# AI Company Research Agent

An AI-powered company research tool built with Python, Playwright, BeautifulSoup, Pydantic, and Groq.

The application automatically visits company websites, discovers relevant pages, extracts useful information, and generates structured company research reports.

## Features

- Research multiple company domains in one execution.
- Browser automation using Playwright.
- Automatic discovery of About, Team, Company, Contact, and Pricing pages.
- HTML cleaning using BeautifulSoup.
- AI-powered information extraction using Groq.
- Structured data validation using Pydantic.
- Extract company overview and target audience.
- Discover publicly available contact emails.
- Identify leadership names, titles, and LinkedIn URLs when available.
- Confidence scoring.
- Independent error handling for each company.
- Export results into JSON and CSV.
- Unit tests using pytest.

## Tech Stack

- Python
- Playwright
- BeautifulSoup4
- Groq API
- Pydantic
- pytest

## Project Structure

```text
Agents/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── browser.py
│   ├── crawler.py
│   ├── extractor.py
│   ├── schemas.py
│   └── llm.py
├── output/
│   ├── company_research.json
│   ├── company_research.csv
│   └── raw_pages.json
├── tests/
│   ├── test_crawler.py
│   ├── test_extractor.py
│   └── test_schemas.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/abhix2090/Ai-company-research-agent.git
cd Ai-company-research-agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright Chromium:

```bash
python -m playwright install chromium
```

## Environment Variables

Copy `.env.example` to `.env` and add your own Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Never upload your actual API key to GitHub.

## Run the Application

```bash
python -m app.main
```

The application researches the configured company domains and saves the results in the output directory.

## Run Tests

```bash
python -m pytest -v
```

## Sample Companies

- [Postman](https://www.postman.com)
- [Supabase](https://supabase.com)
- [Vapi](https://vapi.ai)

## Output

The application generates:

- `company_research.json` – structured company research.
- `company_research.csv` – spreadsheet-friendly research results.
- `raw_pages.json` – collected website page content.

Sample output files are included in the `output/` directory.

## Error Handling

The application handles website navigation failures, timeouts, and HTTP error responses. Each company is processed independently so one failed website does not interrupt the complete research run.

## AI Operations Confirmation

**Yes, I confirm that I am comfortable with the 50% AI and 50% Operations role split mentioned in the assignment.**

This project demonstrates an AI-focused workflow by combining browser automation, website data collection, content processing, LLM-based information extraction, and structured output generation.

The workflow automates repetitive company research tasks while maintaining human-reviewable structured results.

## Author

Abhishek Patel

GitHub: https://github.com/abhix2090

LinkedIn: https://www.linkedin.com/in/abhi2090/