# A simple chain that contains only prompts, model and parser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser



model = ChatOpenAI(
    base_url = "http://127.0.0.1:1234/v1",
    model = "google/gemma-3-270m-it",
    api_key="not-needed",                 # some backends ignore this
    temperature=0.7,
)


prompt = PromptTemplate(
    template = "Generate 3 interesting facts about {topic}, don't use markdown language",
    input_variables = ["topic"],
    validate_template = True
)

parser = StrOutputParser()
chain = prompt | model | parser  

result = chain.invoke({"topic" : "Animals"})
print(result)



