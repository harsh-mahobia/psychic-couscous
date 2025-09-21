

#Runnable Sequence is a simple sequential chain where all the inputs are Runnables executes one after another. which means that one's output will be the input others

from langchain_core.runnables import RunnableLambda, RunnableSequence

def add_one(x: int) -> int:
    return x + 1

def mul_two(x: int) -> int:
    return x * 2

runnable_1 = RunnableLambda(add_one)
runnable_2 = RunnableLambda(mul_two)
sequence = runnable_1 | runnable_2 #using LCEL (pipe syntax)

# Or equivalently:
# sequence = RunnableSequence(first=runnable_1, last=runnable_2)



print(sequence.invoke(1))
print(sequence.batch([1, 2, 3]))


# sequence.ainvoke(1)
# sequence.abatch([1, 2, 3])