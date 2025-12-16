import os 
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage,AIMessage

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
load_dotenv() 

groq_api_key = os.getenv("GROQ_API_KEY")
model = ChatGroq(model="llama-3.1-8b-instant", groq_api_key=groq_api_key)

response = model.invoke([
    HumanMessage(content="Hi, my name is karn i am a student learning applied ai and stuff /ai engineer")
])
print(response.content)

remember=model.invoke(
    [
    HumanMessage(content="hi cann u tell i only wanna learn appiled ai and stff"),
    AIMessage(content="hello karn  i  will guide on this good pathhh "),
      HumanMessage(content="hy what my name and what i do?")  ])

print(remember.content)

### message history
## here is the short defination for message history to wrap out model and make it stateful. this will keep ttrackk of input and outputs onf the ode ,sstore them in some datestore fute inteatuion will leoad those and pass them into the cahin as par ot the input

# Define a simple in-memory store for session histories
store = {}

def get_session_history(sessision_id:str)->BaseChatMessageHistory:
  if session_id not in store:
    store[sessision_id]=BaseChatMessageHistory()
    return store[sessision_id]