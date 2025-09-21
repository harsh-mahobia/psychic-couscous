

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI

model_name = "liquid/lfm2-1.2b"
model = ChatOpenAI(
    base_url="http://localhost:1234/v1",   
    api_key="not-needed",                
    model= model_name,
    temperature=0.7,
)


print(model.invoke("Hello"))