# Import required libraries for environment configuration
# and CrewAI agent development
from dotenv import load_dotenv
from crewai import LLM, Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Load environment variables from the .env file,
# including the OpenAI API key
load_dotenv()

llm = LLM(model="gpt-4o-mini") # initiating LLM
searchTool = SerperDevTool() # Initiating Searper Tool

# Agent Researcher utilizing the Search Tool 
researcher = Agent( 
    role = "You are a technology Researcher",
    goal = " Find top 3 technology releated stories",
    backstory = "You are a leading technology Researcher with over 15 years of experience.",
    tools = [searchTool],
    llm = llm,
    verbose = True
)

# Agent Writer taking the context from Researcher Agent
writer = Agent(
    role = "You are a technical writer",
    goal = " Write technical news letter",
    backstory = "You are a leading technology writer with over 15 years of experience.",
    llm = llm,
    verbose = True
)

techStories = Task(
    description=f"Find 3 top technology stories",
    expected_output="A list of exactly 3 top technology stories with detailed description not exceeding 100 words",
    agent=researcher
)

newsLetter = Task(
    description=f"Create a news letter",
    expected_output="Five line (with line break for each line with number) news letter with details of 3 stories , first line says Tech in 5 lines and last line should say why it matters ",
    agent=writer,
    context=[techStories]
)

newsCrew = Crew(
    agents = [researcher, writer],
    tasks = [techStories, newsLetter],
    process= Process.sequential,
    verbose = True
)

finalnewsLetter = newsCrew.kickoff()

print(finalnewsLetter.raw)