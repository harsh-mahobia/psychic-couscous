# Here some part of Chat System is dynamic such as Chat Bot Role.
# proper Error handeling is also done
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
import sys

model_name = "liquid/lfm2-1.2b"
model = ChatOpenAI(
    base_url="http://localhost:1234/v1",   
    api_key="not-needed",                
    model= model_name,
    temperature=0.7,
)

#connection error handeling
try:
    response = model.invoke([HumanMessage(content="ping")])
    print("Model is working fine")
except Exception as e:
    print("Model check failed")
    print("Error:", str(e))
    sys.exit(1)    

#initial message to llm so that it can reply to user
prompt = ChatPromptTemplate.from_messages([
    ("system", "Your Role is to chat is {role} and greet like one.")
])



chat_role_input = str(input("Role of the ChatBot: "))
role_system_message = prompt.invoke({"role" : chat_role_input}).to_messages()[0]

chat_history = [
 role_system_message,
 SystemMessage(content="Always use short and clear sentence to talk, not more than 20 words")
]

model_output = model.invoke(chat_history)
print("AI : ", model_output.content)
chat_history.append(model_output)

while True :
    user_input = input('You : ')
    if(user_input.strip().lower() == 'exit') :
        print("Pleasure Talking To You!")
        break
    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)
    model_output = result.content
    print("AI : ", model_output)
    chat_history.append(AIMessage(content=model_output))
    
 
 
 
"""
1. Done proper Error handeling for model connectivity
2. Proper Model Invoke Feature
3. Capability of basic ChatBot
"""