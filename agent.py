# pip install -qU langchain "langchain[anthropic]"
from langchain_ollama import ChatOllama
from langchain.agents import create_agent

import os
from dotenv import load_dotenv

load_dotenv()  # read .env variable

MODEL_NAME  =   os.getenv("MODEL_NAME")
TEMPERATURE =   float(os.getenv("TEMPERATURE","0.5"))
MAX_TURNS =     int(os.getenv("MAX_TURNS","5"))

# LLM
llm = ChatOllama(
    model=MODEL_NAME,
    temperature=0.7
)

# TOOL
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

# AGENT
agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

# Run the agent
response = agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather in Lahore"}]}
)

print(response["messages"][-1].content)
