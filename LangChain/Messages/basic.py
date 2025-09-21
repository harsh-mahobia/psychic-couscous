
#Prompt can be of 2 types :
# 1. Text based
# 2. Multi-Modal (image, sound, video, text)


# A PromptTemplate in LangChain is a string template with placeholders (e.g., {variable}) that you fill dynamically to craft prompts for an LLM. It’s a key building block in standardizing and reusing prompts



from langchain_core.prompts import PromptTemplate


#Using from_template()
prompt = PromptTemplate.from_template("Tell me a {adjective} fact about {topic}")
result = prompt.format(adjective="funny", topic="zebras")
print(result)
# -> "Tell me a funny fact about zebras"



#using the contructor
prompt = PromptTemplate(
    partial_variables={"adjective" : "interesting"}, #default parameter
    input_variables=["adjective", "topic"], #validation
    validate_template = True,
    template="Tell me a {adjective} fact about {topic}"
)
result = prompt.invoke({"adjective" : "danger", "topic" : "lions"}) 
result = prompt.invoke({"topic" : "Lizard"}) 
print(result)


#.format() Returns a plain string after filling in placeholders.
#Output type: str
#Behavior: Does not integrate with the LangChain Runnable system.

#.invoke() Returns a PromptValue object (or other structured object, depending on the template type).
# Works seamlessly in chains because every Runnable (LLM, prompt, parser) uses .invoke() as the standard interface.
# Supports async versions: .ainvoke(), .abatch(), etc







'''
PromptTemplate inherits from LangChain’s Runnable interface, enabling features such as:

1. .invoke() – Run the template with given inputs.

2. .format_prompt() – Similar, outputting a PromptValue that wraps messages or text.

3. .partial() – Pre-fill some variables and leave others for later.

4. Batch methods: .abatch(), .abatch_as_completed() for async processing.'''

