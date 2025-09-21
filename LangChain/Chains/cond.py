from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_openai import ChatOpenAI
from langchain.schema.runnable import RunnableParallel, RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal

model = ChatOpenAI(
    base_url="http://127.0.0.1:1234/v1",
    model="google/gemma-3-270m-it",
    api_key="not_needed",
    temperature=0.7,
)

class FeedbackSentiment(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(
        description="give the Sentiment of the feedback text"
    )

string_parser = StrOutputParser()
pydantic_parser = PydanticOutputParser(pydantic_object=FeedbackSentiment)

feedback_text = "I had the most incredible dining experience at this restaurant! The food was absolutely delicious - every dish was perfectly prepared and beautifully presented. Our server was attentive, knowledgeable, and made excellent recommendations. The atmosphere was elegant yet comfortable. I can't wait to come back and try more items from their menu. Definitely a new favorite spot!"

# sentiment_model = model.with_structured_output(FeedbackSentiment)

sentiment_chain = PromptTemplate(
    template = "Classify the following feedback text as positive or negative. Just give the word. \nFeedback: {feedback_text} {format_instruction}",
    input_variables = ["feedback_text"],
    partial_variables = {"format_instruction" : pydantic_parser.get_format_instructions()}
    ) | model


template2 = PromptTemplate.from_template("The feedback is negative from the user. Generate an empathetic response. {feedback_text}")
template3 = PromptTemplate.from_template("The feedback is positive from the user. Generate a thankful and 'visit again' response.{feedback_text}")

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == 'positive', template3 | model | string_parser),
    (lambda x: x.sentiment == 'negative', template2 | model | string_parser),
    RunnableLambda(lambda x : "The Feedback is out of context")
)

# Combine the chains
result_chain = sentiment_chain | branch_chain

# Invoke the final chain
output = result_chain.invoke({"feedback_text": feedback_text})
print(output)