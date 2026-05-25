import os
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_classic.tools import Tool
from langchain_community.tools import DuckDuckGoSearchResults
import requests
from bs4 import BeautifulSoup

# Initialize tools
search = DuckDuckGoSearchResults()
wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())

def web_scraper(url: str) -> str:
    """Scrapes content from a given URL and returns the text."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        text = soup.get_text()
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        return text[:4000] # Limit to 4000 characters for token limits
    except Exception as e:
        return f"Error scraping {url}: {str(e)}"

# Custom Scraper Tool
scraper_tool = Tool(
    name="WebScraper",
    func=web_scraper,
    description="Useful for extracting text content from a specific URL for detailed analysis."
)

# Calculator tool using simple eval (careful with this in production, using numexpr for safety)
import numexpr
def calculator(expression: str) -> str:
    """Evaluates a mathematical expression."""
    try:
        return str(numexpr.evaluate(expression))
    except Exception as e:
        return f"Error evaluating expression: {str(e)}"

calc_tool = Tool(
    name="Calculator",
    func=calculator,
    description="Useful for performing mathematical calculations."
)

# DuckDB for querying local datasets
import duckdb
def query_database(query: str) -> str:
    """Queries a local DuckDB database."""
    try:
        conn = duckdb.connect(database='data/cogniscan.db', read_only=False)
        result = conn.execute(query).fetchall()
        conn.close()
        return str(result)
    except Exception as e:
        return f"Database error: {str(e)}"

db_tool = Tool(
    name="DatabaseQuery",
    func=query_database,
    description="Useful for querying local database datasets using SQL."
)

from pypdf import PdfReader
def read_pdf(file_path: str) -> str:
    """Reads and extracts text from a PDF file."""
    try:
        # Clean the file path (remove quotes the LLM might have added)
        clean_path = file_path.strip().strip("'").strip('"')
        
        if not os.path.exists(clean_path):
            return f"Error: File not found at {clean_path}. Please ensure the file was uploaded successfully."

        # Read PDF and safely extract text from pages. Some pages may return None.
        reader = PdfReader(clean_path)
        text_parts = []
        for page in reader.pages:
            try:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
            except Exception:
                # Skip pages that fail to extract
                continue

        text = "\n".join(text_parts)
        if not text:
            return "Error: PDF text extraction returned no text. The file may be scanned or have restricted permissions."

        return text[:10000]  # Limit to 10k characters
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

pdf_tool = Tool(
    name="PDFReader",
    func=read_pdf,
    description="Useful for reading text from a local PDF file path."
)

def get_all_tools():
    return [
        Tool(
            name="Search",
            func=search.run,
            description="Useful for searching the internet for current information."
        ),
        wikipedia,
        scraper_tool,
        calc_tool,
        db_tool,
        pdf_tool
    ]
