  
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain.schema.runnable import RunnableParallel
from pydantic import BaseModel, Field



string_parser = StrOutputParser()
json_parser = JsonOutputParser()

model = ChatOpenAI(
    base_url = "http://127.0.0.1:1234/v1",
    model = "google/gemma-3-270m-it",
    api_key="not-needed",                 # some backends ignore this
    temperature=0.7,
)


class Quiz(BaseModel):
    que : str =  Field(description="Question")
    option1 : str = Field(description="option 1")
    option2 : str = Field(description="option 2")
    option3 : str = Field(description="option 3")
    option4 : str = Field(description="option 4")
    answer : str = Field(description="answer")

class MergedFormatClass(BaseModel):
    descrpt : str = Field(description="This must contain the brief notes")
    quizes : list[Quiz] = Field(description="It must contain list of all the quizes extracted from Json Input given by user")


template1 = PromptTemplate(
    template = "Generate a brief note on this topic {topic}\n {Format_Instruction}",
    input_variables = ["topic"],
    partial_variables = {"Format_Instruction" : "Return the output in the String format"},
    validate_template = True
)

template2 = PromptTemplate(
    template = "Generate some quiz on this topic {topic}\n {Format_Instruction}",
    input_variables = ["topic"],
    partial_variables = {"Format_Instruction" : json_parser.get_format_instructions()},
    validate_template = True
)


combine_template = PromptTemplate(
    template = "I've Written A breif note and quiz can you combine them properly\n Note : {notes} \n Quiz : {quiz}\n {Format_Instruction}",
    input_variables = ["notes", "quiz"],
    partial_variables = {"Format_Instruction" : "Return the output in the String format"},
    validate_template = True
)


parallel_chain = RunnableParallel({
    "notes" : template1 | model | string_parser,
    "quiz" : template2 | model | json_parser,
})


merge_model = model.with_structured_output(MergedFormatClass)
merge_chain = parallel_chain | combine_template | merge_model

result = merge_chain.invoke({"topic" : "India"}) # means a breif notes on India and some quizes

print(result.descrpt)
print(result.quizes)



