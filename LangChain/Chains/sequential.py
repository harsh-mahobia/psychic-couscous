# A sequential chain has multiple prompts, model and parsers
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser


parser = StrOutputParser()

llm = ChatOpenAI(
    base_url = "http://127.0.0.1:1234/v1",
    model = "liquid/lfm2-1.2b",
    api_key="not-needed",                 # some backends ignore this
    temperature=0.7,
)


template1 = PromptTemplate(
    template = "Hi Tell me the Recipe of this dish name {dish_name} and don't use markdown language",
    input_variables = ['dish_name'],
    template_validation = True
)
template2 = PromptTemplate(
    template = "Hi, Tell me the ingredients used in this Recipie {recipie} and don't use markdown language",
    input_variables = ['recipie'],
    template_validation = True
)


sequential_chain = template1 | llm | parser | template2 | llm | parser

result = sequential_chain.invoke({"dish_name" : "Matar Panneer"})

print(result)

sequential_chain.get_graph().print_ascii()

