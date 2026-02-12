# Market Research Crew

A 2-agent CrewAI system designed to research a company and generate a strategic market research report.

## Features
- **Researcher Agent**: Senior Market Research Analyst that gathers company overview, products, market, news, and competitors using SerperDevTool.
- **Analyst Agent**: Strategic Business Analyst that produces an Executive Summary, SWOT Analysis, and Strategic Recommendations.
- **YAML Configuration**: Agents and Tasks are defined in YAML for clean separation of concerns.
- **Output**: Generates a detailed strategy report in Markdown format.

## Setup

1.  **Clone the repository**.
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure API Keys**:
    - Rename `.env` (already generated) and add your `SERPER_API_KEY` and `GOOGLE_API_KEY`.
    - You can get a Serper API key at [serper.dev](https://serper.dev/).
4.  **Run the Crew**:
    ```bash
    python src/market_research/main.py
    ```

## Project Structure
```text
crewai/
├── src/
│   └── market_research/
│       ├── config/
│       │   ├── agents.yaml      # Agent definitions
│       │   └── tasks.yaml       # Task definitions
│       ├── crew.py              # Crew logic and setup
│       └── main.py              # Entry point
├── output/                      # Generated reports
├── .env                         # API keys (Keep secret!)
├── pyproject.toml               # Project metadata
└── requirements.txt             # Dependencies
```
