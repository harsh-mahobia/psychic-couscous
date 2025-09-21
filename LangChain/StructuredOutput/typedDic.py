#here we are using TypedDict from typing + with_structured_output()
#it tells the python which datatype should to used incompile time
#not validates at run time
#because the model is good at giving output in the predefined manner with_structured_output() can work fine



from typing import TypedDict, Annotated, Optional, Literal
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


class OuputFormat1(TypedDict):
    summary : Annotated[str, "A maximum 20 word summary about the input"]
    sentiment : Literal["pos", "neg"]
    about_writer : Annotated[str, "What is the thinking background of the writer"]
    missing_in_writing : Annotated[Optional[list[str]], "What he missed related to the story that can be added"]
    
# So here the about_writer and missing_in_writing is not working
# because TypedDict doesn't validates at the runtime the solution is pydantic

class OutputFormat2(TypedDict):
    president : Annotated[str, "The name of President of the country"]
    paragraph : Annotated[str, "About the President"]

sentiment_model = model.with_structured_output(OuputFormat1)
president_model = model.with_structured_output(OutputFormat2)


result = sentiment_model.invoke("The son read the entry aloud: Today my little son, aged three, was sitting on the sofa, and when he saw a crow, he asked me what it was. I told him, Its a crow, but he kept asking me the same question over and over. I answered him each time, and he was so happy. He asked me the same question ten more times, and I patiently answered him. But he never got angry.")

print(result)


# print(president_model.invoke("President of China"))