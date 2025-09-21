#when ever the llm give a predefined formatted output then that is the Structured Output

"""
usecase : 
1. Feature Extraction pipeline from PDFs to database
2. Review System sentiment analysis to database
3. LLM + API Communication
4. Automated Terminal 
various others
"""


# 2 ways are possible to get Structured output
# 1. Some model are capable of stuctured data generation so give them a Schema
# 2. using some langchain methods

# for 1st type of output


#a. with_structured_output
#b. from typing import TypedDict -> it tells python which datatype a value should be
#c. using Pydantic to enforce structure of the output
