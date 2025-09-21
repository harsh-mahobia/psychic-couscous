#used to run chains in Parallel Mode


from langchain_core.runnables import RunnableLambda, RunnableParallel

def add_one(x: int) -> int:
    return x + 1

def mul_two(x: int) -> int:
    return x * 2

def mul_three(x: int) -> int:
    return x * 3

runnable_1 = RunnableLambda(add_one)
runnable_2 = RunnableLambda(mul_two)
runnable_3 = RunnableLambda(mul_three)

#using LCEL (pipe syntax)

sequence = runnable_1 | {  
    "mul_two": runnable_2,
    "mul_three": runnable_3,
}

#Or equivalently:
# sequence = runnable_1 | RunnableParallel(
#     {"mul_two": runnable_2, "mul_three": runnable_3}
# )
# Also equivalently:
# sequence = runnable_1 | RunnableParallel(
#     mul_two=runnable_2,
#     mul_three=runnable_3,
# )

print(sequence.invoke(1))

print(sequence.batch([1, 2, 3]))




# await sequence.ainvoke(1)
# await sequence.abatch([1, 2, 3])