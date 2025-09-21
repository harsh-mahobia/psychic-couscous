# Here solving the problem occured inside the cli_chatbot1.py
# PROBLEM : ChatBot was working stateless always gives output out of the context
# SOLUTION : ADDED a Dictionary based History data using builtIn langchain Role based messages
# There are many types of roles in messages class this is properly available in langchain_core.messages class 
# widly used are messages are : System, user, assistant
# There is also a problem with this approach that providing all the data to model is too much inefficient. -> the solution is compress, condensation etc.


from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

  
model = ChatOpenAI(
    base_url="http://localhost:1234/v1",   
    api_key="not-needed",                
    model="liquid/lfm2-1.2b",
    temperature=0.7,
)

chat_history = [
    SystemMessage(content="Think that you are a Science Professor and you have to greet and answer like one.")
]

 


while True :
    user_input = input('You : ')
    if(user_input.strip().lower() == 'exit') :
        break
    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)
    model_output = result.content
    print("AI : ", model_output)
    chat_history.append(AIMessage(content=model_output))
    
print(chat_history)