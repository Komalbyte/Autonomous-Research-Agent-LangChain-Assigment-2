"""Configuration loader for the research pipeline."""

import os
from dotenv import load_dotenv

load_dotenv()

# Model settings
LLM_MODEL = os.getenv("LLM_MODEL", "google/gemini-2.0-flash-001")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.3"))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "4096"))

# API settings
API_KEY = os.getenv("OPENROUTER_API_KEY")
API_BASE = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

# Pipeline settings
MAX_STEPS = int(os.getenv("MAX_STEPS", "15"))
TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", "300"))

# Output settings
REPORTS_DIR = os.getenv("REPORTS_DIR", "reports")


def validate_config():
    """Ensure required configuration is present."""
    if not API_KEY:
        raise EnvironmentError(
            "Missing OPENROUTER_API_KEY. "
            "Create a .env file (see .env.example) and add your API key."
        )
