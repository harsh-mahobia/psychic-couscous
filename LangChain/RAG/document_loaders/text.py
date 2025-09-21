

"""
    NUMBER OF TEXT FILES = len(loader)
    loader = [
        Document(page_content = "", metadata={"page":0, "soorce":"text1.txt",...}),
        Document(page_content = "", metadata={"page":1, "soorce":"text2.txt",...})
    ]
"""





from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate


model = ChatOpenAI()

prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

loader = TextLoader('cricket.txt', encoding='utf-8')


print(type(docs))

print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)

chain = prompt | model | parser

print(chain.invoke({'poem':docs[0].page_content}))
