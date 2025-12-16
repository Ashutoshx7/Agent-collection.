import os 
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from groq import Groq
import openai
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


openai.api_key=os.getenv("OPENAI_API_KEY")
groq_api_key=os.getenv("GROQ_API_KEY")
groq_api_key
load_dotenv()
parser=StrOutputParser()

model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)


from langchain_core.messages import HumanMessage, SystemMessage

messages=[
    SystemMessage(content="translate the following into french"),
    HumanMessage(content=" KARN SINGH IS AN ARTIST/ENGINEER")
]


output=model.invoke(messages)
parser.invoke(output)

#### chain lcel like langchain parser 
chain=model | parser
chain.invoke(messages)



generic_templates="Translates the  following int {langauge}"
promt=ChatPromptTemplate.from_messages(
    [{"system",generic_templates},("user","{text}")]
)


result=promt.invoke({"language":"French","text":"hello"})
result.to_messages


chain=promt|model|parser
chain.invoke({"language":"French","text":"hello"})