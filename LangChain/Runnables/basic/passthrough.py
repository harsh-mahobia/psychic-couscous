# It will just give the orignal ouput
# usecase : When you have to process the data but also have to keep the orignal data somewhere in the program


from langchain_core.runnables import (
    RunnableLambda,
    RunnableParallel,
    RunnablePassthrough,
    RunnableSequence
)

runnable = RunnableParallel(
    origin=RunnablePassthrough(),
    modified=lambda x: x+1
)

print(runnable.invoke(1)) # {'origin': 1, 'modified': 2}


def fake_llm(prompt: str) -> str: # Fake LLM for the example
    return prompt

parallel = RunnableParallel({
    'original': RunnablePassthrough(), # Original LLM output
    'parsed': lambda text: text[::-1] #parsing output
})



chain = RunnableSequence(
    RunnableLambda(fake_llm),
    parallel,
)

print(chain.invoke('hello'))
# {'original': 'completion', 'parsed': 'noitelpmoc'}