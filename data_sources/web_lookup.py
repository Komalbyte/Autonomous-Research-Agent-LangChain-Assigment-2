"""Web lookup data source using DuckDuckGo."""

from ddgs import DDGS
from langchain.tools import Tool


def _perform_lookup(query: str) -> str:
    """Run a DuckDuckGo query and return ranked results."""
    try:
        hits = DDGS().text(query, max_results=5)
        if not hits:
            return f"No results returned for query: {query}"

        lines = []
        for idx, hit in enumerate(hits, 1):
            title = hit.get("title", "Untitled")
            snippet = hit.get("body", "")
            url = hit.get("href", "")
            lines.append(f"[{idx}] {title}\n    {snippet}\n    Link: {url}")

        return "\n\n".join(lines)
    except Exception as exc:
        return f"Lookup failed: {exc}. Consider rephrasing your query."


web_lookup = Tool(
    name="web_lookup",
    description=(
        "Fetch real-time information from the internet via DuckDuckGo. "
        "Best for recent news, statistics, case studies, and trending topics. "
        "Pass a concise search phrase as input."
    ),
    func=_perform_lookup,
)
