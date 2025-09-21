from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_openai import ChatOpenAI

# Define the model
model = ChatOpenAI(
    base_url="http://localhost:1234/v1",   # custom endpoint
    api_key="not-needed",                 # some backends ignore this
    model="google/gemma-3-270m-it",
    temperature=0.7,
)


parser = JsonOutputParser()

template1 = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

template2 = PromptTemplate(
    template='Give me differences between {topic1} and {topic2} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

print(parser.get_format_instructions())
string_parser = StrOutputParser()
# print(p.get_format_instructions())
chain1 = template1 | model | parser
chain2 = template2 | model | string_parser()
chain3 = template2 | model | parser

result = chain2.invoke({'topic1':'Car', 'topic2' : 'bike'})

print(result)
