from crewai import Task, Agent , Crew , Process
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import task,agent,crew, CrewBase
from crewai import LLM
from dotenv import load_dotenv
import os
from pydantic import BaseModel , Field

class StructuredOutput(BaseModel):
    output : str = Field(default="")


load_dotenv()

llm = LLM(
    model="openrouter/mistralai/devstral-2512:free",
    base_url="https://openrouter.ai/api/v1",
    api_key = os.getenv("OPENAI_API_KEY")
)

@CrewBase
class MarketResearchCrew():

    agents : list[BaseAgent]
    tasks : list[Task]

    #Configurations of agents and tasks
    agents_config="config/agents.yaml"
    tasks_config="config/tasks.yaml"

    @agent
    def market_research_analyst(self) -> Agent:
        return Agent(
            config= self.agents_config["market_research_analyst"],
            llm=llm
        )
    
    @agent
    def competitive_intelligence_analyst(self) -> Agent:
        return Agent(
            config = self.agents_config["competitive_intelligence_analyst"],
            llm=llm
        )
    
    @agent
    def customer_insights_researcher(self) -> Agent:
        return Agent(
            config = self.agents_config["customer_insights_researcher"],
            llm = llm
        )
    
    @agent
    def product_strategy_advisor(self) -> Agent:
        return Agent(
            config = self.agents_config["product_strategy_advisor"],
            llm = llm
        )
    
    @agent
    def business_analyst(self) -> Agent:
        return Agent(
            config = self.agents_config["business_analyst"],
            llm = llm
        )
    
    @task
    def market_research_task(self) -> Task:
        return Task(
            config = self.tasks_config["market_research_task"],
            output_pydantic = StructuredOutput
        )
    
    @task
    def competitive_intelligence_task(self) -> Task:
        return Task(
            config = self.tasks_config["competitive_intelligence_task"],
            output_pydantic = StructuredOutput
        )
    
    @task
    def customer_insights_task(self) -> Task:
        return Task(
            config = self.tasks_config["customer_insights_task"],
            output_pydantic = StructuredOutput
        
        )
    
    @task
    def product_strategy_task(self) -> Task:
        return Task(
            config = self.tasks_config["product_strategy_task"],
            output_pydantic = StructuredOutput
        )
    
    @task
    def business_analysis_task(self) -> Task:
        return Task(
            config = self.tasks_config["business_analysis_task"],
            output_pydantic = StructuredOutput
        )
    
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process = Process.sequential,
            verbose = True,
            llm = llm
        )