from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama #Whenever we need to third party integration tht will be available inside langchain_community. Ollama is thrid party configuration. Vector embedding is also a 3rd party.
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

##LangSmith tracking
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")

##Prompt Template

prompt=ChatPromptTemplate(
    [
        ("system","you are a helpful assistant. Please response to the user queries"),
        ("user","Question:{question}")
    ]
)

##streamlit framework

st.title('langchain Demo With LLAMA2 API')
input_text=st.text_input("Search the topic u want")

##ollama LLAma2 LLm
llm=Ollama(model="llama2")  #Open Source LLM model
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))