import os
from dotenv import load_dotenv
from crewai_tools import SerperDevTool

load_dotenv()

def test_search():
    search_tool = SerperDevTool()
    try:
        result = search_tool._run("salesforce.com company overview")
        print("Search Result Success:")
        print(result[:500])
    except Exception as e:
        print(f"Search failed with error: {e}")

if __name__ == "__main__":
    test_search()
