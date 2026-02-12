import os
import yaml
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Load environment variables
load_dotenv()

def run_market_research():
    # 1. User Input - Accept company domain
    company_domain = input("Enter the company domain to research (e.g., apple.com, salesforce.com): ")
    if not company_domain:
        print("Error: Company domain is required.")
        return

    # Load configurations
    with open('agents.yaml', 'r') as f:
        agents_config = yaml.safe_load(f)
    with open('tasks.yaml', 'r') as f:
        tasks_config = yaml.safe_load(f)

    # Initialize Tools
    search_tool = SerperDevTool()

    # Define Agents
    researcher = Agent(
        config=agents_config['researcher'],
        tools=[search_tool],
        verbose=True,
        allow_delegation=False
    )

    analyst = Agent(
        config=agents_config['analyst'],
        verbose=True,
        allow_delegation=False
    )

    # Define Tasks
    research_task = Task(
        config=tasks_config['research_task'],
        agent=researcher
    )

    # Formatting the description and expected output with the input
    research_task.description = research_task.description.format(company_domain=company_domain)

    analysis_task = Task(
        config=tasks_config['analysis_task'],
        agent=analyst
    )
    analysis_task.description = analysis_task.description.format(company_domain=company_domain)

    # Create Output Directory if it doesn't exist
    if not os.path.exists('output'):
        os.makedirs('output')

    # Define the Crew
    market_research_crew = Crew(
        agents=[researcher, analyst],
        tasks=[research_task, analysis_task],
        process=Process.sequential,
        verbose=True
    )

    # Kick off the crew
    print(f"\n--- Starting Market Research for {company_domain} ---\n")
    try:
        result = market_research_crew.kickoff(inputs={'company_domain': company_domain})
        print("\n--- Research Completed! ---\n")
        print(f"Report saved to: {tasks_config['analysis_task']['output_file']}")
        return result
    except Exception as e:
        print(f"An error occurred during crew execution: {e}")

if __name__ == "__main__":
    run_market_research()
