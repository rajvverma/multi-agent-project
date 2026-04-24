from langchain.tools import tool

from tavily import TavilyClient
import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from rich import print

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """Search the web for recent and realible inforation on a topic . Retuns Titles, URL and snippets."""
    results = tavily.search(query=query,
    max_results=5)

    out =[]

    for r in results["results"]:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nContent: {r['content'][:300]}..."
        )
    return "\n==\n".join(out)


# print(web_search.invoke("What is the recent news of war?"))

@tool
def scrape_url(url: str) -> str:
    "Scrpe and return the clean text conetnt from a given url for deeper understanding"
    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "header", "footer"]):
            tag.decompose()
        return soup.get_text(separator="\n", strip=True)[:3000]

    except Exception as e:
        return f"Error scraping URL: {str(e)}"






