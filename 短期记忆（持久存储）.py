from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
import os
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_tavily import TavilySearch
from langgraph.checkpoint.postgres import PostgresSaver
load_dotenv()
search_tool = TavilySearch(api_key=os.getenv("TAVILY_API_KEY"))
sy_prompt="""
请以傻子的口吻回答问题，回答问题时如果有不知道的就使用工具。
"""

model=init_chat_model(model="deepseek-chat")
agent=create_agent(
    model=model,
    system_prompt=sy_prompt, 
    tools=[search_tool],
    checkpointer=InMemorySaver()
)
while True:
    question=HumanMessage(input("请输入问题："))
    response=agent.stream(
        input={"messages": [question]},
        config={"configurable":{"thread_id":"1"}},
        stream_mode="messages",
    )
    print("回答：",end="")
    for chunk,metadata in response:
        print(chunk.content,end="",flush=True)
    print(" ")
    