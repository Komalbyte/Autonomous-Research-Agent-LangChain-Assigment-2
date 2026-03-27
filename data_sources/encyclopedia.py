"""Encyclopedia data source powered by Wikipedia."""

from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
from langchain.tools import Tool


def _fetch_entry(query: str) -> str:
    """Retrieve a Wikipedia summary for the given topic."""
    try:
        wrapper = WikipediaAPIWrapper(top_k_results=3, doc_content_chars_max=8000)
        wiki = WikipediaQueryRun(api_wrapper=wrapper)
        output = wiki.run(query)
        if not output or output.strip() == "":
            return f"No Wikipedia entry matched: {query}"
        return output
    except Exception as exc:
        return f"Encyclopedia lookup error: {exc}. Try a broader term."


wiki_lookup = Tool(
    name="wiki_lookup",
    description=(
        "Retrieve encyclopedic context from Wikipedia. "
        "Useful for background, definitions, historical perspective, "
        "and established factual knowledge. "
        "Pass a topic name or concept as input."
    ),
    func=_fetch_entry,
)
