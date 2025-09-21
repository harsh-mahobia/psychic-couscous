#RunnableBranch is used when there is conditional need.abs
# it's like if else condition of Runnable


"""
    RunnableBranch(
        () -> tuple,
        (condition, Runnable/function),
        default : Runnable executable/ function
    )
    
    I've used this in Chains/cond, conditional :
    branch_chain = RunnableBranch(
        (lambda x: x.sentiment == 'positive', template3 | model | string_parser),
        (lambda x: x.sentiment == 'negative', template2 | model | string_parser),
        RunnableLambda(lambda x : "The Feedback is out of context")
    )
"""


"""USE-CASE"""

#Article Summarizer 
# if words are more than X : summarize else : RunnablePassthrough()

# an email parser forwarder
# there are various departments that have some user feedback work
# the system recieves and email
# NOW THE SYSTEM has to
# 1. classify email according to department
# 2. send it to respective deparment
