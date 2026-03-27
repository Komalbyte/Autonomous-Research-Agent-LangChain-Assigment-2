# Research Pipeline

An automated topic-analysis tool that researches any subject via live web search and encyclopedia lookup, then outputs a structured Markdown report.

## How It Works

1. You provide a topic (e.g., "Impact of AI in Healthcare")
2. The pipeline orchestrator iteratively queries two data sources:
   - **Web Lookup** — DuckDuckGo for current news, stats, and real-world examples
   - **Encyclopedia** — Wikipedia for background, definitions, and historical context
3. A formatter assembles the raw output into a polished report with standard sections
4. The report is saved to `reports/`

## Quick Start

```bash
# 1. Clone & enter the project
git clone <repo-url> && cd research-pipeline

# 2. Create & activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your API key
cp .env.example .env
# Edit .env and paste your OpenRouter key

# 5. Run
python run.py "Your Topic Here"
```

## Project Layout

```
research-pipeline/
├── run.py                     # CLI entry point
├── pipeline/
│   ├── __init__.py
│   ├── config.py              # Environment & tuning variables
│   ├── orchestrator.py        # LangChain agent that coordinates research
│   └── formatter.py           # Converts raw output to Markdown report
├── data_sources/
│   ├── __init__.py
│   ├── web_lookup.py          # DuckDuckGo integration
│   └── encyclopedia.py        # Wikipedia integration
├── reports/                   # Generated reports land here
│   └── .gitkeep
├── requirements.txt
├── .env.example
└── .gitignore
```

## Report Sections

Every generated report includes:

| Section          | Purpose                                    |
| ---------------- | ------------------------------------------ |
| Introduction     | Context and scope of the topic             |
| Key Findings     | Main discoveries, data, and insights       |
| Challenges       | Limitations, risks, and open questions     |
| Future Outlook   | Emerging trends and predicted directions   |
| Conclusion       | Summary and closing thoughts               |

## Configuration

All settings live in `.env`:

```dotenv
OPENROUTER_API_KEY=sk-or-v1-...        # Required
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
LLM_MODEL=google/gemini-2.0-flash-001 # Any OpenRouter-compatible model
LLM_TEMPERATURE=0.3
MAX_STEPS=15
TIMEOUT_SECONDS=300
REPORTS_DIR=reports
```

## Example

```bash
python run.py "Climate Change and Renewable Energy"
```

Output: `reports/climate-change-and-renewable-energy.md`

## Dependencies

| Package             | Role                          |
| ------------------- | ----------------------------- |
| langchain           | Agent framework               |
| langchain-openai    | OpenAI-compatible LLM client  |
| langchain-community | DuckDuckGo & Wikipedia tools  |
| duckduckgo-search   | Web search backend            |
| ddgs                | DuckDuckGo search API         |
| wikipedia           | Wikipedia API client          |
| python-dotenv       | .env file loading             |
