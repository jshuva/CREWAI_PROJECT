import os
import sys

# Add the src directory to the python path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from dotenv import load_dotenv
from market_research.crew import MarketResearchCrew

# Load environment variables
load_dotenv()

# Disable CrewAI telemetry to avoid 404 tracing errors
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["CREWAI_TELEMETRY"] = "0"

def run():
    """
    Run the crew.
    """
    # 1. User Input
    print("--- Market Research Crew ---")
    company_domain = input("Enter the company domain to research (e.g., google.com): ")
    
    if not company_domain:
        print("Error: Company domain is required.")
        return

    inputs = {
        'company_domain': company_domain
    }

    # Ensure output directory exists
    output_dir = os.path.join(os.getcwd(), 'output')
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    try:
        print(f"\nSearching and analyzing {company_domain}...\n")
        MarketResearchCrew().crew().kickoff(inputs=inputs)
        print(f"\nDone! Report generated in the 'output' directory.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run()
