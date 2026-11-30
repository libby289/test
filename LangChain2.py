
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
model=init_chat_model(model="deepseek-chat")
response=model.invoke("你是谁")
print(response)