#MessagesPlaceholder in LangChain is a special prompt component that lets you insert a list of messages dynamically into a chat prompt.

#It's different from a normal {variable} placeholder because it doesn’t just inject text — it injects entire chat messages (SystemMessage, HumanMessage, AIMessage, etc.) at runtime.

#basic usecases : customer support bot, Task Progress Bot


from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
import sys

model_name = "liquid/lfm2-1.2b"
model = ChatOpenAI(
    base_url="http://localhost:1234/v1",   
    api_key="not-needed",                
    model= model_name,
    temperature=0.7,
)


template = ChatPromptTemplate.from_messages([
    SystemMessage(content="You have to chat as a Customer Support Agent"),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    HumanMessage(content="{query}")
])

chat_history = []

with open('chat_history.txt') as f:
    chat_histoy.extend(f.readlines())


prompt = template.invoke({chat_history : chat_history, query : "What is the update of my order"})


print(chat_history)