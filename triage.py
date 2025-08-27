from agents import Agent, ModelSettings, enable_verbose_stdout_logging
from funtion import fetch_weather
from my_agents import cricket_agent, football_agent 
enable_verbose_stdout_logging()

triage_agent = Agent(
    name="SportsRouter",
    instructions="You are an agent who assists the users",
    handoffs=[cricket_agent, football_agent],
    tools=[fetch_weather],
    model_settings=ModelSettings(
    temperature=0.9,  
    max_tokens=500
    )
)


