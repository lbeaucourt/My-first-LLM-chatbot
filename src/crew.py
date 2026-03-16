from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from dotenv import load_dotenv
import os

load_dotenv()

if os.getenv("MODEL") is None:
	raise ValueError("Please set the MODEL environment variable.")
else :
	if os.getenv("BASE_URL") is None:
		llm = LLM(model=os.getenv("MODEL"), api_key=os.getenv("MODEL_API_KEY"))
	else:
		llm = LLM(model=os.getenv("MODEL"), base_url=os.getenv("BASE_URL"))

@CrewBase
class MyCrew:

	agents_config = 'config/agents.yaml'
	tasks_config = 'config/generation_tasks.yaml'

	@agent
	def generator(self) -> Agent:
		return Agent(
			config=self.agents_config['generator'],
			verbose=False,
			llm=llm
		)

	@task
	def python_generation(self) -> Task:
		return Task(
			config=self.tasks_config['python_generation'],
			agent=self.generator()
		)

	@crew
	def crew(self) -> Crew:
		return Crew(
			agents=[self.generator()],
			tasks=[self.python_generation()],
			process=Process.sequential,
			verbose=False,
		)