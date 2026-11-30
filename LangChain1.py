from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()
@tool
def get_weather(location: str, date: str) -> str:
    """
    Get the weather forecast for a specific location and date.
    
    Args:
        location: The location to get the weather forecast for.
        date: The date to get the weather forecast for.
        
    Returns:
        A string describing the weather forecast.
    """
    return f"The weather in {location} on {date} is 70 degrees."
from langchain.agents import create_agent
agent = create_agent(model="deepseek-chat", tools=[get_weather])
response = agent.invoke({"messages": [("user", "What is the weather in New York on January 1st?")]})
print(response["messages"][-1].content)