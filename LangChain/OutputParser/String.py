# pip install langchain langchain-huggingface transformers
from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os



from langchain_openai import ChatOpenAI

# Define the model
llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",   # custom endpoint
    api_key="not-needed",                 # some backends ignore this
    model="google/gemma-3-270m-it",
    temperature=0.7,
)


prompt1 = PromptTemplate.from_template(
    "What is the capital of {country}?"
)
prompt2 = PromptTemplate.from_template("Language used in {city}")

parser = StrOutputParser()

chain = prompt1 | llm | parser | prompt2 | llm | parser

print(chain.invoke({"country": "USA"}))
