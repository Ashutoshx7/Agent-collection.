import os 

from dotenv import load_dotenv
from langchain_groq import  ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

groq_api_key=os.getenv("GROQ_API_KEY")
model=ChatGroq(model="llama-3.1-8b-instant" ,groq_api_key=groq_api_key)

response=model.invoke([HumanMessage(content="hi my name is karn singh i am learning ai and i am liking estiamte a time to become an ai engineer if i putthon 3 horss a day")])

print(response.content)