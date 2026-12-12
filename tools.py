from langchain_core.tools import tool
from datetime import datetime


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers and return the result."""
    print("Multiplication tool called!")
    return a * b


@tool
def add(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    print("Addition tool called!")
    return a + b


@tool
def get_current_time() -> str:
    """Get the current local date and time."""
    print("Date and time tool called!")
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

from ddgs import DDGS


@tool
def web_search(query: str) -> str:
    """Search the internet for current information and news."""

    print("Web search tool called!")

    try:
        results = DDGS().text(query, max_results=5)

        if not results:
            return "No search results found."

        return "\n\n".join(
            f"Title: {r['title']}\n"
            f"Content: {r['body']}\n"
            f"Source: {r['href']}"
            for r in results
        )

    except Exception as e:
        return f"Search failed: {e}"