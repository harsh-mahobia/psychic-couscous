from pydantic import BaseModel, Field
from typing import  Optional
from langchain_openai import ChatOpenAI
"""
A very basic program to understand the details of an Advertisment script
"""

#structured output with pydantic because it enforces it's class detail to llm model
#also it validates and parse the data. ensures : 
#data we work with is correct, type-safe and structured
#using the BaseModel and Field
#Field can be used to add constraints(length, values), description, default values

class AdvFormatClass1(BaseModel):
    sentiment : str = Field(description="Just tell the Sentiment of this Advertisment Script")
    summary : str = Field(description="Summary of this news in 40 words")
    pros : Optional[list[str]] = Field(description="What can be possible positive impact on the public")
    cons : Optional[list[str]] = Field(description="What can be possible negative impact on the public")
    
    
model_name = "liquid/lfm2-1.2b"

llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",   
    api_key="not-needed",                
    model= model_name,
    temperature=0.7,
)


Model = llm.with_structured_output(AdvFormatClass1ormatClass1)

script = """
        [Opening Scene – A sunny afternoon, heatwaves outside]
    Narrator (warm, engaging voice):
    “This summer, don’t just survive the heat — conquer it!”

    [Cut to a modern living room — family enters, visibly exhausted. They switch on the AC. The room cools instantly.]
    Narrator:
    “Introducing the BreezeMax 4-Star Inverter AC — where powerful cooling meets intelligent savings.”

    [Visuals: Sleek design, digital display glowing softly.]
    Narrator:
    “With its energy-efficient 4-star rating, BreezeMax keeps your electricity bills light — while keeping your home ice-cool, even in 50°C heat.”

    [Cut to kids playing indoors, smiling parents watching.]
    Narrator:
    “Its advanced dust filter ensures clean, healthy air for your loved ones, and whisper-quiet operation lets you sleep peacefully through the night.”

    [Visual: Quick animation showing power-saving mode dropping electricity units.]
    Narrator:
    “And with Smart Turbo Cooling, feel the chill in seconds — without burning extra power.”

    [Closing Scene – Family enjoying chilled drinks together.]
    Narrator:
    “This summer, upgrade to comfort. Upgrade to BreezeMax — the smart 4-star AC made for Indian summers.”

    [Tagline on screen]:
    “BreezeMax — Cool More, Spend Less.”
"""


result = Model.invoke(script)


print(result.sentiment)
print(result.summary)
if(result.pros is not None and result.cons is not None):
    print(result.pros)
    print(result.cons)
    