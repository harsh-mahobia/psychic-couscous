

# This is a good chatbot but the problem with this model is that It is not aware of the context, also there is no memory of it's own. 

from langchain_openai import ChatOpenAI


model = ChatOpenAI(
    base_url="http://localhost:1234/v1",   
    api_key="not-needed",                
    model="liquid/lfm2-1.2b",
    temperature=0.7,
)


while True :
    user_input = input('You : ')
    if(user_input.strip().lower() == 'exit') :
        break
    result = model.invoke(user_input)
    print("AI : ", result.content)
    
 