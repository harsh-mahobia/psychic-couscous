# Runnable lambda is used to change any python callable into Runnable 
# this generally used for preprocessing, Trigger ExternalAPI, Query Database, 
# RunnableLambda is GLUE CODE

from langchain_core.runnables import (
    RunnableLambda,
    RunnableParallel,
    RunnablePassthrough,
    RunnableSequence
)
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

prompt = PromptTemplate.from_template("Hi generate A Poem on life of rich peoples")
parser = StrOutputParser()
llm = ChatOpenAI(
    base_url = "http://127.0.0.1:1234/v1",
    api_key = "not-needed",
    model = "google_gemma-3-270m-it",
)


def process(x : str):
    arr = x.split()
    return len(arr)

    
    
r_lambda = RunnableLambda(process)

poem = RunnableSequence(prompt, llm, parser)

parallel = RunnableParallel({
    'original': RunnablePassthrough(), # Original LLM output
    'number_of_words' :  r_lambda
})

chain = RunnableSequence(
    poem,
    parallel,
)

print(chain.invoke({}))

# {'original': 'completion', 'parsed': 'noitelpmoc'}