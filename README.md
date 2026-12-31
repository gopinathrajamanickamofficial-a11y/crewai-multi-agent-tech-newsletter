
# TechPulse AI – Multi-Agent Technology Newsletter Generator

## Project Overview

TechPulse AI is an Agentic AI application developed using CrewAI, where two specialized AI agents collaborate to research the latest technology news and generate a concise five-line newsletter.

The application uses OpenAI GPT-4o-mini for reasoning and content generation, and Serper API for real-time internet search.

## Key Features

- Multi-agent collaboration using CrewAI.
- Real-time technology news research using Serper API.
- Automated identification of the top 3 technology stories.
- Context sharing between Researcher and Writer agents.
- Sequential task execution and orchestration.
- Automated five-line newsletter generation.
- Source URLs for information traceability.
- Prompt-based search failure handling.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| CrewAI | Multi-agent orchestration |
| OpenAI GPT-4o-mini | Reasoning and content generation |
| Serper API | Real-time internet search |
| Python-dotenv | Environment variable management |
| Datetime | Dynamic date retrieval |

## Application Architecture

```mermaid
flowchart TD
    A[Start Application] --> B[CrewAI Orchestrator]
    B --> C[Agent 1 - Technology Researcher]
    C --> D[Serper Internet Search Tool]
    D --> E[Top 3 Technology Stories]
    E --> F[Context Sharing]
    F --> G[Agent 2 - Technical Writer]
    G --> H[Generate Five-Line Newsletter]
    H --> I[Display Final Output]
```

## AI Agents

### Agent 1 – Technology Researcher

- Searches the internet using SerperDevTool.
- Identifies the top 3 recent technology stories.
- Collects headlines, descriptions, publication dates and source URLs.
- Passes research findings to the Technical Writer agent.

### Agent 2 – Technical Writer

- Receives research findings from the Researcher agent.
- Summarizes the technology stories.
- Generates a concise five-line newsletter.
- Highlights the overall significance of the stories.

## CrewAI Concepts Implemented

| Concept | Implementation |
|---|---|
| LLM | GPT-4o-mini |
| Agents | Researcher and Writer |
| Tools | SerperDevTool |
| Tasks | Research and Newsletter Generation |
| Context Sharing | context=[techStories] |
| Process | Process.sequential |
| Crew | Multi-agent orchestration |
| Execution | crew.kickoff() |

## Project Structure

```text
crewai-multi-agent-tech-newsletter/
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### Step 1 – Clone the Repository

```bash
git clone <repository-url>
cd crewai-multi-agent-tech-newsletter
```

### Step 2 – Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3 – Install Dependencies

```bash
python -m pip install "crewai[tools]" python-dotenv
```

Alternatively, install using requirements.txt:

```bash
python -m pip install -r requirements.txt
```

### Step 4 – Configure API Keys

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
```

API keys can be obtained from:

- OpenAI: https://platform.openai.com/api-keys
- Serper: https://serper.dev

Do not commit the `.env` file to GitHub.

### Step 5 – Execute the Application

```bash
python main.py
```

## Application Workflow

1. Load API keys from the environment file.
2. Initialize the OpenAI LLM and Serper search tool.
3. Initialize the Researcher and Writer agents.
4. Define the research and newsletter generation tasks.
5. Assemble the agents and tasks into a Crew.
6. Execute the research task using internet search.
7. Pass the research output to the Writer agent.
8. Generate and display the final newsletter.

## Input

The application automatically initiates research for the top 3 recent technology stories. No manual user input is required.

## Sample Output

The following is an illustrative output format, not actual live news.

```text
1. Tech in 5 Lines
2. AI: A new advancement in generative AI technology.
3. Robotics: Innovations in autonomous robotic systems.
4. Quantum Computing: Progress in quantum research.
5. Why It Matters: These innovations could transform
   industries, improve productivity and accelerate
   digital transformation.
```

Actual output depends on the latest search results and API availability.

## Error Handling

The agents are instructed to report search failures instead of generating unverified news.

If Serper returns a 403 Unauthorized error, verify the API key and available search credits.

Prompt-based error handling is not guaranteed and can be enhanced with programmatic validation.

## Future Enhancements

- Streamlit-based user interface.
- User-defined news categories.
- Automated daily newsletter generation.
- Email newsletter delivery.
- Slack and Telegram integration.
- Fact-checking and Editorial Review agents.
- Newsletter storage in a database.
- LangSmith observability and monitoring.

## Learning Outcomes

- Understanding multi-agent Agentic AI architecture.
- Developing specialized agents using CrewAI.
- Integrating external tools with AI agents.
- Implementing task dependencies and context sharing.
- Orchestrating sequential multi-agent workflows.
- Generating content using real-time internet search.

## Conclusion

TechPulse AI demonstrates how specialized AI agents can collaborate to automate technology research and newsletter generation by combining LLM reasoning, external tools and multi-agent orchestration.
