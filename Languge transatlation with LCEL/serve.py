from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers  import StrOutputParser
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langserve import add_routes
import uvicorn


load_dotenv()

groq_api_key=os.getenv("Groq_api_key")
model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)

system_template="traslate the following int {language}"
prompt_template=ChatPromptTemplate.from_messages({
    ("system",system_template),
    ("user","{text}")
})


##create chain

parser=StrOutputParser( )
chain=prompt_template|model|parser

## app definition
app=FastAPI(Title="langchain server",
            version="1.0",
            description="a simple api server using langchain")
add_routes(
    app ,
    chain,
    path="/chain"
);
if __name__ =="__main__":

    uvicorn.run(app,host="localhost",port=8000)