

# demostrating runnable parallel and runnable sequence - using 2 different models for the same query


from transformers import pipeline
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_openai import ChatOpenAI
from langchain.schema.runnable import RunnableSequence, RunnableLambda, RunnableParallel


parser = StrOutputParser()

model1 = ChatOpenAI(
    base_url = "http://127.0.0.1:1234/v1",
    model = "google_gemma-3-270m-it",
    api_key="not-needed",                 
    temperature=0.7,
)

model2 = ChatOpenAI(
    base_url = "http://127.0.0.1:1234/v1",
    model = "qwen2-500m-instruct",
    api_key="not-needed",              
    temperature=0.7,
)



prompt = PromptTemplate(
    template = "Hey generate a summary on the best work of Willam Shakespeare"
)




parallel_chain = RunnableParallel({
    "google/gemma" : RunnableSequence(prompt, model1, parser),
    "alibaba/qwen" : RunnableSequence(prompt, model2, parser)
})


result = parallel_chain.invoke({})

print(result["google/gemma"])
print(result["alibaba/qwen"])
